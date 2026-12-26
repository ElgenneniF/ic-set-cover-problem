"""Piloto exploratório da MIPLIB 2017 via thserra/MIPLIBing (tag 'set_covering')."""

import argparse
import csv
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("results/external/miplib2017"))
    parser.add_argument("--status", choices=("all", "easy", "hard", "open"), default="all")
    args = parser.parse_args()

    try:
        from MIPLIBing import Libraries, MIPLIBing, Status
    except ImportError:
        print(json.dumps({
            "status": "missing_dependency",
            "package": "MIPLIBing",
            "install_hint": "pip install MIPLIBing",
        }, indent=2))
        raise SystemExit(1)

    mip = MIPLIBing(library=Libraries.MIPLIB2017_Collection, verbose=False)
    status_filter = None if args.status == "all" else getattr(Status, args.status)
    instances = mip.get_instances(tags=["set_covering"], with_status=status_filter)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for inst in instances:
        rows.append({
            "name": getattr(inst, "name", str(inst)),
            "status": str(getattr(inst, "status", "unknown")),
            "variables": getattr(inst, "variables", None),
            "binaries": getattr(inst, "binaries", None),
            "constraints": getattr(inst, "constraints", None),
            "tags": ",".join(getattr(inst, "tags", []) or []),
            "primal_bound": getattr(inst, "primal_bound", None),
            "dual_bound": getattr(inst, "dual_bound", None),
        })

    (args.output_dir / "miplib_set_covering_inventory.json").write_text(
        json.dumps({"total": len(rows), "instances": rows}, indent=2),
        encoding="utf-8",
    )
    if rows:
        with (args.output_dir / "miplib_set_covering_inventory.csv").open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)

    print(json.dumps({"status": "ok", "total_set_covering": len(rows), "output_dir": str(args.output_dir)}))


if __name__ == "__main__":
    main()
