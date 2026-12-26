from pathlib import Path
import json
import tempfile
import unittest
from unittest.mock import patch

from setcover.factorial import generate
from setcover.runner import run, sha_file
from setcover.solution import exhaustive, greedy
from setcover.solver import Incumbents, normalize_status, solve

CONFIG = {"m": 6, "n": 8, "k": 3, "rho": 0.5, "seed": 20261104}


class SolverTests(unittest.TestCase):
    def solve_case(self, matrix, costs, overrides=None):
        g = greedy(matrix, costs)["certificate"]["cost"] if all(map(any, matrix)) else None
        with tempfile.TemporaryDirectory() as directory:
            return solve(matrix, costs, g, directory, overrides=overrides)

    def test_objective_against_enumeration(self):
        cases = [([[1]], [1]), ([[1, 1, 0], [0, 0, 1]], [1]*3),
                 ([[1, 1, 0], [0, 1, 1], [1, 0, 1]], [1]*3), ([[0, 0]], [1, 1])]
        for rho in (0, 0.5):
            r = generate(dict(CONFIG, rho=rho))
            cases.append((r["matrix"], r["costs"]))
        for matrix, costs in cases:
            with self.subTest(matrix=matrix):
                result = self.solve_case(matrix, costs)
                exact = exhaustive(matrix, costs)["objective"]
                self.assertEqual(result["U_final"]["value"], exact)
                self.assertEqual(result["native_status"], "infeasible" if exact is None else "optimal")
                self.assertFalse(result["integrity_errors"])

    def test_presolve_and_search_events_and_clocks(self):
        r = generate(CONFIG)
        result = self.solve_case(r["matrix"], r["costs"])
        stages = {e["stage"] for e in result["events"]}
        self.assertIn("PRESOLVING", stages)
        self.assertIn("SOLVING", stages)
        self.assertLessEqual(result["T_first"]["value"], result["T_G"]["value"])
        self.assertLessEqual(result["T_G"]["value"], result["T_P"]["value"])
        for e in result["events"]:
            self.assertLessEqual(e["wall_s"], result["solve_wall_s"])
            self.assertGreaterEqual(e["internal_s"], 0)
        # Internal clock quality is assessed separately by scripts/check_clock.py.
        self.assertLessEqual(result["T_G_wall"]["value"], result["T_P_wall"]["value"])

    def test_real_interrupt_and_timeout_with_incumbent(self):
        original = Incumbents.eventexec
        for stop, expected in (("interrupt", "interrupted"), ("time", "timeout_with_solution")):
            def eventexec(handler, event):
                original(handler, event)
                if stop == "interrupt":
                    handler.model.interruptSolve()
                else:
                    handler.model.setParam("limits/time", 0.0)
            with self.subTest(stop=stop), patch.object(Incumbents, "eventexec", eventexec):
                result = self.solve_case([[1, 1, 0], [0, 1, 1], [1, 0, 1]], [1]*3)
                self.assertEqual(result["status"], expected)
                self.assertIsNotNone(result["final_solution"])

    def test_real_internal_memory_limit(self):
        result = self.solve_case([[1, 1, 0], [0, 1, 1], [1, 0, 1]], [1]*3, {"limits/memory": 0.0})
        self.assertEqual(result["status"], "memory_limit")

    def test_callback_failure_is_not_timeout(self):
        with tempfile.TemporaryDirectory() as directory:
            def broken_sink(event):
                raise OSError("injected write failure")
            result = solve([[1, 1]], [1, 1], 1, directory, event_sink=broken_sink)
        self.assertEqual(result["status"], "instrumentation_failure")
        self.assertTrue(result["integrity_errors"])

    def test_timeout_without_solution_real_solver(self):
        result = self.solve_case([[1, 1]], [1, 1], {"limits/time": 0.0})
        self.assertEqual(result["status"], "timeout_without_solution")
        self.assertIsNone(result["T_first"]["value"])
        self.assertIsNone(result["T_P"]["value"])

    def test_status_mapping_does_not_turn_failures_into_timeout(self):
        for native, has_sol, expected in (("timelimit", True, "timeout_with_solution"),
                                         ("memlimit", False, "memory_limit"),
                                         ("userinterrupt", True, "interrupted"),
                                         ("infeasible", False, "unexpected_infeasible")):
            self.assertEqual(normalize_status(native, has_sol), expected)

    def test_runner_hashes_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)/"first"
            result = run(CONFIG, output)
            self.assertEqual(result["status"], "optimal")
            manifest = json.loads((output/"completion.json").read_text(encoding="utf-8"))
            for name, sha in manifest["sha256_files"].items():
                self.assertEqual(sha_file(output/name), sha)
            original = (output/"result.json").read_bytes()
            with self.assertRaises(FileExistsError):
                run(CONFIG, output)
            self.assertEqual((output/"result.json").read_bytes(), original)

    def test_failures_are_saved_and_retry_is_linked(self):
        for exception, status in ((RuntimeError("injected"), "error"), (MemoryError(), "memory_limit"), (KeyboardInterrupt(), "interrupted")):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as tmp:
                with patch("setcover.runner.generate", side_effect=exception):
                    first = run(CONFIG, Path(tmp)/"first")
                self.assertEqual(first["status"], status)
                second = run(CONFIG, Path(tmp)/"second", previous_attempt=first["attempt_id"], retry_reason="injected engineering failure")
                self.assertEqual(second["previous_attempt"], first["attempt_id"])
                self.assertTrue((Path(tmp)/"first"/"result.json").is_file())

    def test_generation_failure_persisted_without_solver(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run(dict(CONFIG, k=1), Path(tmp)/"bad")
            self.assertEqual(result["status"], "generation_failed")
            self.assertFalse((Path(tmp)/"bad"/"solver.log").exists())
