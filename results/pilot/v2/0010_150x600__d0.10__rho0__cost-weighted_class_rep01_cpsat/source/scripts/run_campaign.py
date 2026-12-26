"""Orquestrador determinístico de campanhas (piloto e principal) para SCIP e OR-Tools CP-SAT."""

import argparse
import csv
import json
import random
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from setcover.factorial import derive_seed  # noqa: E402
from setcover.resources import capture_resources  # noqa: E402
from setcover.runner import THREAD_VARIABLES, run  # noqa: E402


def build_schedule(campaign):
    phase = campaign["phase"]
    master = campaign["master_seed"]
    jobs = []
    for rep in range(1, campaign["replicates"] + 1):
        block = []
        for size in campaign["sizes"]:
            m, n = size["m"], size["n"]
            for d in campaign["densities"]:
                k = round(d * m)
                for rho in campaign["rhos"]:
                    for regime in campaign["cost_regimes"]:
                        cell_id = f"{size['name']}__d{d:.2f}__rho{rho}__cost-{regime['name']}"
                        seed = derive_seed(master, phase, size["name"], cell_id, rep)
                        cfg = {"m": m, "n": n, "k": k, "rho": rho, "seed": seed, "cost_mode": regime["cost_mode"]}
                        if regime["cost_mode"] != "unit":
                            cfg["cost_min"] = regime.get("cost_min", 1)
                            cfg["cost_max"] = regime.get("cost_max", 100)
                        block.append({
                            "phase": phase,
                            "size": size["name"],
                            "density": d,
                            "rho": rho,
                            "cost_regime": regime["name"],
                            "replicate": rep,
                            "cell_id": cell_id,
                            "config": cfg,
                        })
        order_rng = random.Random(derive_seed(master, phase, "order", "block", rep))
        order_rng.shuffle(block)
        jobs.extend(block)
    return jobs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=None, help="Sobrescreve workers/threads do arquivo de config")
    parser.add_argument("--time-limit", type=float, default=None, help="Sobrescreve time_limit_s do arquivo de config")
    parser.add_argument("--limit", type=int, default=None, help="Executa apenas os primeiros N blocos de instância")
    parser.add_argument("--dry-run", action="store_true", help="Gera apenas o manifesto de agenda sem executar solvers")
    args = parser.parse_args()

    campaign = json.loads(args.config.read_text(encoding="utf-8"))
    workers = int(args.workers if args.workers is not None else campaign.get("workers", 8))
    time_limit = float(args.time_limit if args.time_limit is not None else campaign["time_limit_s"])
    schedule = build_schedule(campaign)
    if args.limit is not None:
        schedule = schedule[: args.limit]

    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = args.output_dir / "campaign_manifest.json"
    if manifest_path.exists():
        raise FileExistsError(f"Manifesto já existe e não será sobrescrito: {manifest_path}")

    initial_resources = capture_resources(
        workers=workers,
        time_limit_s=time_limit,
        memory_limit_mb=2048.0,
        thread_vars=THREAD_VARIABLES,
    )
    (args.output_dir / "campaign_resources.json").write_text(
        json.dumps(initial_resources, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    manifest_path.write_text(
        json.dumps({
            "campaign": campaign,
            "effective_workers": workers,
            "effective_time_limit_s": time_limit,
            "initial_resources": initial_resources,
            "total_instances": len(schedule),
            "schedule": schedule,
        }, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    if args.dry_run:
        print(json.dumps({
            "status": "dry_run_ok",
            "total_instances": len(schedule),
            "workers": workers,
            "time_limit_s": time_limit,
            "manifest": str(manifest_path),
        }))
        return

    rows = []
    for idx, job in enumerate(schedule, start=1):
        for backend in campaign["backends"]:
            run_dir = args.output_dir / f"{idx:04d}_{job['cell_id']}_rep{job['replicate']:02d}_{backend}"
            res = run(
                job["config"],
                run_dir,
                mode=campaign["phase"],
                backend=backend,
                workers=workers,
                time_limit=time_limit,
            )
            rows.append({
                "index": idx,
                "cell_id": job["cell_id"],
                "size": job["size"],
                "density": job["density"],
                "rho": job["rho"],
                "cost_regime": job["cost_regime"],
                "replicate": job["replicate"],
                "backend": backend,
                "status": res["status"],
                "U_final": res.get("U_final", {}).get("value"),
                "L_final": res.get("L_final", {}).get("value"),
                "T_G_wall": res.get("T_G_wall", {}).get("value"),
                "T_P_wall": res.get("T_P_wall", {}).get("value"),
                "solve_wall_s": res.get("solve_wall_s"),
                "run_dir": str(run_dir),
            })
            print(f"[{idx}/{len(schedule)}] {backend} {job['cell_id']} rep={job['replicate']} -> {res['status']}")

    csv_path = args.output_dir / "campaign_summary.csv"
    if rows:
        with csv_path.open("x", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
