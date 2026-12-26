"""OR-Tools CP-SAT direto. A referência gulosa é usada somente para classificar eventos."""

import importlib.metadata
import math
from pathlib import Path
from time import perf_counter, process_time

from ortools.sat.python import cp_model

from .resources import get_peak_rss_bytes
from .solution import check_problem, verify
from .solver import observation

PARAMETERS = {
    "num_workers": 1,
    "max_time_in_seconds": 5.0,
    "random_seed": 0,
    "relative_gap_limit": 0.0,
    "absolute_gap_limit": 0.0,
    "log_search_progress": True,
}


def normalize_status(native_code, has_solution):
    if native_code == cp_model.OPTIMAL:
        return "optimal"
    if native_code == cp_model.FEASIBLE:
        return "timeout_with_solution"
    if native_code == cp_model.UNKNOWN:
        return "timeout_without_solution"
    if native_code == cp_model.INFEASIBLE:
        return "unexpected_infeasible"
    return "error"


def finite_bound(value):
    if value is None or not math.isfinite(value) or abs(value) >= 1e18:
        return observation(reason="infinite_bound")
    return observation(float(value))


class Incumbents(cp_model.CpSolverSolutionCallback):
    """Captura incumbentes do CP-SAT e valida cada solução fora do solver."""

    def __init__(self, matrix, costs, variables, sink, origin):
        super().__init__()
        self.matrix, self.costs, self.variables = matrix, costs, variables
        self.events, self.errors, self.sink = [], [], sink
        self.origin = origin
        self.callback_s = 0.0

    def on_solution_callback(self):
        cb_start = perf_counter()
        try:
            wall = perf_counter() - self.origin
            certificate = verify(
                self.matrix,
                self.costs,
                [self.value(v) for v in self.variables],
                self.objective_value,
            )
            row = {
                "type": "BESTSOLFOUND",
                "internal_s": None,
                "wall_s": wall,
                "stage": "SOLVING",
                "certificate": certificate,
                "dual_bound": finite_bound(self.best_objective_bound),
            }
            self.events.append(row)
            if self.sink:
                self.sink(row)
        except Exception as exc:
            self.errors.append(f"{type(exc).__name__}: {exc}")
            self.stop_search()
        finally:
            self.callback_s += perf_counter() - cb_start


def solve(matrix, costs, reference_cost, directory, *, overrides=None, event_sink=None):
    start = perf_counter()
    check_problem(matrix, costs)
    directory = Path(directory)
    parameters = dict(PARAMETERS, **(overrides or {}))

    model = cp_model.CpModel()
    variables = [model.new_bool_var(f"x_{j}") for j in range(len(costs))]
    for i, row in enumerate(matrix):
        model.add(sum(variables[j] for j, a in enumerate(row) if a) >= 1).with_name(f"cover_{i}")
    model.minimize(sum(c * variables[j] for j, c in enumerate(costs)))

    solver = cp_model.CpSolver()
    for key, value in parameters.items():
        setattr(solver.parameters, key, value)

    log_lines = []
    solver.log_callback = log_lines.append
    build_s = perf_counter() - start

    origin = perf_counter()
    handler = Incumbents(matrix, costs, variables, event_sink, origin)
    cpu_start = process_time()
    native_code = solver.solve(model, handler)
    solve_wall_s = perf_counter() - origin
    cpu_s = process_time() - cpu_start
    native_name = solver.status_name(native_code)

    (directory / "solver.log").write_text("\n".join(log_lines) + ("\n" if log_lines else ""), encoding="utf-8")

    validation_start = perf_counter()
    has_solution = native_code in (cp_model.OPTIMAL, cp_model.FEASIBLE)
    final = None
    if has_solution:
        final = verify(
            matrix,
            costs,
            [solver.value(v) for v in variables],
            solver.objective_value,
        )
    validation_s = perf_counter() - validation_start

    events = handler.events
    first = next(iter(events), None)
    target = (
        next((e for e in events if e["certificate"]["cost"] <= reference_cost), None)
        if reference_cost is not None
        else None
    )
    first_reason = "instrumentation_failure" if final else "not_reached"
    target_reason = (
        "instrumentation_failure"
        if final and reference_cost is not None and final["cost"] <= reference_cost
        else "not_reached"
    )

    lower = finite_bound(solver.best_objective_bound) if has_solution or native_code == cp_model.UNKNOWN else observation(reason="bounds_unavailable")
    upper = observation(final["cost"]) if final else observation(reason="no_solution")
    gap = None if upper["value"] is None or lower["value"] is None else upper["value"] - lower["value"]

    integrity = list(handler.errors)
    if gap is not None and gap < -1e-6:
        integrity.append("inconsistent_bounds")
    if native_code == cp_model.OPTIMAL and reference_cost is not None and target is None:
        integrity.append("missing_target_event_at_optimal_termination")
    if target and target["wall_s"] > solve_wall_s + 1e-6:
        integrity.append("event_after_termination")

    return {
        "backend": "cpsat",
        "native_status": native_name,
        "status": "instrumentation_failure" if integrity else normalize_status(native_code, has_solution),
        "integrity_errors": integrity,
        "final_solution": final,
        "events": events,
        "T_first": observation(first["wall_s"]) if first else observation(reason=first_reason),
        "T_G": observation(target["wall_s"]) if target else observation(reason=target_reason),
        "T_P": observation(solve_wall_s) if native_code == cp_model.OPTIMAL and final else observation(reason="not_reached"),
        "T_first_wall": observation(first["wall_s"]) if first else observation(reason=first_reason),
        "T_G_wall": observation(target["wall_s"]) if target else observation(reason=target_reason),
        "T_P_wall": observation(solve_wall_s) if native_code == cp_model.OPTIMAL and final else observation(reason="not_reached"),
        "endpoint_clock": "external_monotonic_perf_counter",
        "callback_total_s": handler.callback_s,
        "U_final": upper,
        "L_final": lower,
        "gap_abs": observation(gap, "bounds_unavailable"),
        "gap_rel": observation(None if gap is None else gap / max(1, abs(upper["value"])), "bounds_unavailable"),
        "build_s": build_s,
        "solve_wall_s": solve_wall_s,
        "solve_internal_s": observation(solver.wall_time),
        "process_cpu_s": cpu_s,
        "validation_s": validation_s,
        "nodes": observation(reason="paradigm_specific"),
        "lp_iterations": observation(reason="paradigm_specific"),
        "cpsat_branches": solver.num_branches,
        "cpsat_conflicts": solver.num_conflicts,
        "original_variables": len(costs),
        "original_constraints": len(matrix),
        "peak_rss_bytes": get_peak_rss_bytes(),
        "ortools_version": importlib.metadata.version("ortools"),
        "requested_parameters": parameters,
    }
