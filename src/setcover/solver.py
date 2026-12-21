"""SCIP direto. A referência é usada somente para classificar eventos observados."""

import math
from pathlib import Path
from time import perf_counter, process_time

from pyscipopt import Eventhdlr, Model, SCIP_EVENTTYPE, quicksum

from .resources import get_peak_rss_bytes
from .solution import check_problem, verify

PARAMETERS = {
    "parallel/maxnthreads": 1, "lp/threads": 1, "timing/clocktype": 2,
    "limits/time": 5.0, "limits/memory": 2048.0,
    "limits/gap": 0.0, "limits/absgap": 0.0,
    "numerics/feastol": 1e-6, "numerics/dualfeastol": 1e-7,
    "randomization/randomseedshift": 0, "randomization/permutationseed": 0,
    "randomization/lpseed": 0,
}


def observation(value=None, reason=None):
    return {"value": value, "missing_reason": reason if value is None else None}


def normalize_status(native, has_solution):
    if native == "timelimit":
        return "timeout_with_solution" if has_solution else "timeout_without_solution"
    return {"optimal": "optimal", "memlimit": "memory_limit", "userinterrupt": "interrupted",
            "infeasible": "unexpected_infeasible", "unbounded": "unbounded",
            "inforunbd": "infeasible_or_unbounded"}.get(native, "other_limit_or_unknown")


def finite_bound(model, value):
    return observation(value) if math.isfinite(value) and not model.isInfinity(abs(value)) else observation(reason="infinite_bound")


class Incumbents(Eventhdlr):
    def __init__(self, matrix, costs, variables, sink):
        self.matrix, self.costs, self.variables = matrix, costs, variables
        self.events, self.errors, self.sink = [], [], sink
        self.origin = None
        self.callback_s = 0.0

    def eventinit(self):
        self.model.catchEvent(SCIP_EVENTTYPE.BESTSOLFOUND, self)

    def eventexit(self):
        self.model.dropEvent(SCIP_EVENTTYPE.BESTSOLFOUND, self)

    def eventexec(self, event):
        # Never propagate a Python exception across SCIP's C callback boundary.
        callback_start = perf_counter()
        try:
            internal = self.model.getSolvingTime()
            wall = perf_counter() - self.origin
            sol = self.model.getBestSol()
            if sol is None:
                raise ValueError("BESTSOLFOUND sem solução recuperável")
            certificate = verify(self.matrix, self.costs,
                                 [self.model.getSolVal(sol, x) for x in self.variables],
                                 self.model.getSolObjVal(sol))
            row = {"type": "BESTSOLFOUND", "internal_s": internal, "wall_s": wall,
                   "stage": self.model.getStageName(), "certificate": certificate,
                   "dual_bound": finite_bound(self.model, self.model.getDualbound())}
            self.events.append(row)
            if self.sink:
                self.sink(row)
        except Exception as exc:
            self.errors.append(f"{type(exc).__name__}: {exc}")
            self.model.interruptSolve()
        finally:
            self.callback_s += perf_counter()-callback_start


def solve(matrix, costs, reference_cost, directory, *, overrides=None, event_sink=None):
    start = perf_counter()
    model = Model("scp-engineering")
    try:
        return _solve(model, matrix, costs, reference_cost, directory, start=start, overrides=overrides, event_sink=event_sink)
    finally:
        model.setLogfile(None)
        model.freeProb()


def _solve(model, matrix, costs, reference_cost, directory, *, start, overrides=None, event_sink=None):
    check_problem(matrix, costs)
    directory = Path(directory)
    model.setLogfile(str(directory / "solver.log"))
    model.printVersion()
    model.printExternalCodeVersions()
    parameters = dict(PARAMETERS, **(overrides or {}))
    for key, value in parameters.items():
        model.setParam(key, value)
    variables = [model.addVar(name=f"x_{j}", vtype="B", obj=c) for j, c in enumerate(costs)]
    for i, row in enumerate(matrix):
        model.addCons(quicksum(variables[j] for j, a in enumerate(row) if a) >= 1, name=f"cover_{i}")
    model.setMinimize()
    model.writeParams(str(directory / "effective.set"), onlychanged=False, verbose=False)
    model.writeProblem(str(directory / "model.cip"), verbose=False)
    handler = Incumbents(matrix, costs, variables, event_sink)
    model.includeEventhdlr(handler, "incumbents", "Original-space validated incumbent events")
    build_s = perf_counter() - start
    handler.origin = perf_counter()
    cpu_start = process_time()
    model.optimize()
    solve_wall_s = perf_counter() - handler.origin
    cpu_s = process_time() - cpu_start
    internal_s = model.getSolvingTime()
    native = str(model.getStatus())
    validation_start = perf_counter()
    sol = model.getBestSol()
    final = None if sol is None else verify(matrix, costs, [model.getSolVal(sol, x) for x in variables], model.getSolObjVal(sol))
    validation_s = perf_counter()-validation_start
    events = handler.events
    first = next(iter(events), None)
    target = next((e for e in events if e["certificate"]["cost"] <= reference_cost), None) if reference_cost is not None else None
    first_reason = "instrumentation_failure" if final else "not_reached"
    target_reason = "instrumentation_failure" if final and reference_cost is not None and final["cost"] <= reference_cost else "not_reached"
    lower = finite_bound(model, model.getDualbound())
    upper = observation(final["cost"]) if final else observation(reason="no_solution")
    gap = None if upper["value"] is None or lower["value"] is None else upper["value"]-lower["value"]
    integrity = list(handler.errors)
    if gap is not None and gap < -1e-6:
        integrity.append("inconsistent_bounds")
    if native == "optimal" and reference_cost is not None and target is None:
        integrity.append("missing_target_event_at_optimal_termination")
    if target and target["wall_s"] > solve_wall_s + 1e-6:
        integrity.append("event_after_termination")
    model.writeStatistics(str(directory / "statistics.txt"))
    result = {
        "backend": "scip",
        "native_status": native, "status": "instrumentation_failure" if integrity else normalize_status(native, final is not None),
        "integrity_errors": integrity, "final_solution": final, "events": events,
        "T_first": observation(first["wall_s"]) if first else observation(reason=first_reason),
        "T_G": observation(target["wall_s"]) if target else observation(reason=target_reason),
        "T_P": observation(solve_wall_s) if native == "optimal" and final else observation(reason="not_reached"),
        "T_first_wall": observation(first["wall_s"]) if first else observation(reason=first_reason),
        "T_G_wall": observation(target["wall_s"]) if target else observation(reason=target_reason),
        "T_P_wall": observation(solve_wall_s) if native == "optimal" and final else observation(reason="not_reached"),
        "T_first_internal": observation(first["internal_s"]) if first else observation(reason=first_reason),
        "T_G_internal": observation(target["internal_s"]) if target else observation(reason=target_reason),
        "T_P_internal": observation(internal_s) if native == "optimal" and final else observation(reason="not_reached"),
        "endpoint_clock": "external_monotonic_perf_counter",
        "callback_total_s": handler.callback_s,
        "U_final": upper, "L_final": lower,
        "gap_abs": observation(gap, "bounds_unavailable"),
        "gap_rel": observation(None if gap is None else gap/max(1, abs(upper["value"])), "bounds_unavailable"),
        "gap_native": finite_bound(model, model.getGap()),
        "build_s": build_s, "solve_wall_s": solve_wall_s, "solve_internal_s": internal_s,
        "process_cpu_s": cpu_s, "validation_s": validation_s,
        "nodes": model.getNNodes(), "lp_iterations": model.getNLPIterations(),
        "original_variables": len(costs), "original_constraints": len(matrix),
        "transformed_variables_final": model.getNVars(), "transformed_constraints_final": model.getNConss(),
        "presolve_s": observation(model.getPresolvingTime()),
        "peak_rss_bytes": get_peak_rss_bytes(),
        "scip_version": ".".join(str(f()) for f in (model.getMajorVersion, model.getMinorVersion, model.getTechVersion)),
        "requested_parameters": parameters,
    }
    return result
