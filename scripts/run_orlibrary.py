"""Executa validação externa nas instâncias da OR-Library com SCIP e OR-Tools CP-SAT."""

import argparse
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from setcover.cpsat_solver import solve as solve_cpsat  # noqa: E402
from setcover.orlibrary import load_orlibrary_file  # noqa: E402
from setcover.resources import capture_resources  # noqa: E402
from setcover.runner import THREAD_VARIABLES  # noqa: E402
from setcover.solution import greedy  # noqa: E402
from setcover.solver import solve as solve_scip  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=ROOT / "data/raw/orlibrary")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results/external/orlibrary")
    parser.add_argument("--time-limit", type=float, default=300.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--backends", nargs="+", choices=("scip", "cpsat"), default=["scip", "cpsat"])
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--resume", action="store_true", help="Reaproveita execuções já concluídas com result.json")
    args = parser.parse_args()

    files = sorted(p for p in args.input_dir.glob("*.txt") if p.is_file())
    if args.limit is not None:
        files = files[: args.limit]
    if not files:
        print(json.dumps({"status": "no_files_found", "input_dir": str(args.input_dir)}))
        return

    args.output_dir.mkdir(parents=True, exist_ok=True)
    res_file = args.output_dir / "external_resources.json"
    if not res_file.exists():
        res_file.write_text(
            json.dumps(capture_resources(workers=args.workers, time_limit_s=args.time_limit, memory_limit_mb=2048.0, thread_vars=THREAD_VARIABLES), indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    rows = []
    for idx, path in enumerate(files, start=1):
        inst = load_orlibrary_file(path)
        ref = greedy(inst["matrix"], inst["costs"])
        g_cost = ref["certificate"]["cost"]

        for backend in args.backends:
            run_dir = args.output_dir / f"{inst['name']}_{backend}"
            result_json = run_dir / "result.json"
            if args.resume and result_json.is_file():
                res = json.loads(result_json.read_text(encoding="utf-8"))
            else:
                if args.resume and run_dir.exists():
                    import shutil
                    shutil.rmtree(run_dir)
                run_dir.mkdir(parents=True, exist_ok=False)
                if backend == "scip":
                    res = solve_scip(
                        inst["matrix"],
                        inst["costs"],
                        g_cost,
                        run_dir,
                        overrides={"limits/time": args.time_limit, "parallel/maxnthreads": args.workers, "lp/threads": args.workers},
                    )
                else:
                    res = solve_cpsat(
                        inst["matrix"],
                        inst["costs"],
                        g_cost,
                        run_dir,
                        overrides={"max_time_in_seconds": args.time_limit, "num_workers": args.workers},
                    )
                result_json.write_text(
                    json.dumps({"instance_name": inst["name"], "G": g_cost, **res}, indent=2, default=str),
                    encoding="utf-8",
                )
            rows.append({
                "name": inst["name"],
                "m": inst["m"],
                "n": inst["n"],
                "density": inst["descriptors"]["density"],
                "G": g_cost,
                "backend": backend,
                "status": res["status"],
                "U_final": res["U_final"]["value"],
                "L_final": res["L_final"]["value"],
                "T_G_wall": res["T_G_wall"]["value"],
                "T_P_wall": res["T_P_wall"]["value"],
                "solve_wall_s": res["solve_wall_s"],
            })
            print(f"[{idx}/{len(files)}] {inst['name']} ({backend}) -> {res['status']} U={res['U_final']['value']} G={g_cost}")

    csv_path = args.output_dir / "external_summary.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
