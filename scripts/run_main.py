"""Executa em sequência a bateria principal calibrada (main-unit e main-weighted) e suas análises."""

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
    parser.add_argument("--tag", default="v1", help="Subpasta de saída em results/main/ (padrão: v1)")
    parser.add_argument("--workers", type=int, default=None)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    py = sys.executable
    batches = [
        ("main-unit", ROOT / "experiments/configs/main-unit.json", ROOT / "results/main" / f"main-unit-{args.tag}", "600.0"),
        ("main-weighted", ROOT / "experiments/configs/main-weighted.json", ROOT / "results/main" / f"main-weighted-{args.tag}", "300.0"),
    ]

    for _, cfg, out_dir, tau in batches:
        cmd = [py, ROOT / "scripts/run_campaign.py", "--config", cfg, "--output-dir", out_dir]
        if args.workers is not None:
            cmd.extend(["--workers", str(args.workers)])
        if args.limit is not None:
            cmd.extend(["--limit", str(args.limit)])
        if args.dry_run:
            cmd.append("--dry-run")
        run_step(cmd)

        if not args.dry_run:
            run_step([py, ROOT / "scripts/analyze_results.py", "--input-dir", out_dir, "--tau", tau])


if __name__ == "__main__":
    main()
