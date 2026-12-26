"""Executa em sequência os dois sub-experimentos de recalibração (unitário e ponderado) e suas análises."""

import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def run_step(cmd):
    print(">>>", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run([str(c) for c in cmd], cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", default="v1", help="Subpasta de saída em results/pilot/ (padrão: v1)")
    parser.add_argument("--workers", type=int, default=None)
    parser.add_argument("--time-limit", type=float, default=None)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    py = sys.executable
    batches = [
        ("recal-unit", ROOT / "experiments/configs/recal-unit.json", ROOT / "results/pilot" / f"recal-unit-{args.tag}"),
        ("recal-weighted", ROOT / "experiments/configs/recal-weighted.json", ROOT / "results/pilot" / f"recal-weighted-{args.tag}"),
    ]

    for name, cfg, out_dir in batches:
        cmd = [py, ROOT / "scripts/run_campaign.py", "--config", cfg, "--output-dir", out_dir]
        if args.workers is not None:
            cmd.extend(["--workers", str(args.workers)])
        if args.time_limit is not None:
            cmd.extend(["--time-limit", str(args.time_limit)])
        if args.limit is not None:
            cmd.extend(["--limit", str(args.limit)])
        if args.dry_run:
            cmd.append("--dry-run")
        run_step(cmd)

        if not args.dry_run:
            tau = str(args.time_limit if args.time_limit is not None else 300.0)
            run_step([py, ROOT / "scripts/analyze_results.py", "--input-dir", out_dir, "--tau", tau])


if __name__ == "__main__":
    main()
