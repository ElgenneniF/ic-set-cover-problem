"""Executa a suíte e preserva log, código de saída e hashes sem sobrescrever."""
import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import subprocess
import sys
from time import perf_counter

from setcover.runner import provenance, write_json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    started = datetime.now(timezone.utc).isoformat()
    start = perf_counter()
    with (args.output/"unittest.log").open("xb") as log:
        p = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
                           stdout=log, stderr=subprocess.STDOUT, env=env)
    write_json(args.output/"execution.json", {"started_utc": started, "wall_s": perf_counter()-start,
               "exit_code": p.returncode, "python": sys.version, "source": provenance()})
    print(f"Test exit code: {p.returncode}; evidence: {args.output}")
    raise SystemExit(p.returncode)


if __name__ == "__main__":
    main()
