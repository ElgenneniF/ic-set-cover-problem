"""Exemplo auditável de engenharia, deliberadamente limitado a m<=12, n<=20."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
from time import perf_counter
import traceback
import uuid

from .factorial import generate, validate
from .resources import capture_resources
from .solution import greedy

THREAD_VARIABLES = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")


def write_json(path, record):
    with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(record, stream, indent=2, ensure_ascii=False, allow_nan=False)
        stream.write("\n")


def sha_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def provenance():
    root = Path(__file__).resolve().parents[2]
    def git(*args):
        p = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, encoding="utf-8")
        return p.stdout if p.returncode == 0 else None
    paths = [*root.glob("src/setcover/*.py"), *root.glob("tests/*.py"),
             *root.glob("scripts/*.py"),
             *root.glob("experiments/configs/*.json"), *root.glob("requirements*.txt"),
             root / "ExperimentalDesign.md"]
    return {"head": git("rev-parse", "HEAD"), "status": git("status", "--porcelain"),
            "diff": git("diff", "HEAD", "--", "src", "tests", "experiments", "requirements.txt"),
            "files": {str(p.relative_to(root)): sha_file(p) for p in paths}}


def _merge_overrides(backend, workers, time_limit, overrides):
    merged = dict(overrides or {})
    if workers is not None:
        if backend == "scip":
            merged.setdefault("parallel/maxnthreads", int(workers))
            merged.setdefault("lp/threads", int(workers))
        else:
            merged.setdefault("num_workers", int(workers))
    if time_limit is not None:
        key = "limits/time" if backend == "scip" else "max_time_in_seconds"
        merged.setdefault(key, float(time_limit))
    return merged or None


def run(config, output, *, previous_attempt=None, retry_reason=None, overrides=None, mode="engineering", backend="scip", workers=1, time_limit=None):
    start = perf_counter()
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    attempt_id = str(uuid.uuid4())
    effective_overrides = _merge_overrides(backend, workers, time_limit, overrides)
    initial = {"schema_version": 2, "purpose": mode, "backend": backend, "workers": int(workers),
               "attempt_id": attempt_id,
               "previous_attempt": previous_attempt, "retry_reason": retry_reason,
               "started_utc": datetime.now(timezone.utc).isoformat(), "user_timezone": "America/Sao_Paulo",
               "config": config, "state": "started"}
    write_json(output / "attempt.json", initial)
    result = dict(initial)
    timings = {}
    try:
        if mode not in ("engineering", "pilot", "main"):
            raise ValueError("mode deve ser 'engineering', 'pilot' ou 'main'")
        if backend not in ("scip", "cpsat"):
            raise ValueError("backend deve ser 'scip' ou 'cpsat'")
        if (previous_attempt is None) != (retry_reason is None):
            raise ValueError("Nova tentativa vinculada exige ID anterior e motivo")
        if mode == "engineering" and (config["m"] > 12 or config["n"] > 20):
            raise ValueError("Executor restrito à engenharia: m<=12 e n<=20")
        for name in THREAD_VARIABLES:
            os.environ[name] = str(int(workers))
        write_json(output / "source.json", provenance())
        # Preserve the exact sources, including untracked implementation files.
        root = Path(__file__).resolve().parents[2]
        source_dir = output / "source"
        for relative in json.loads((output / "source.json").read_text(encoding="utf-8"))["files"]:
            destination = source_dir / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            with destination.open("xb") as stream:
                stream.write((root / relative).read_bytes())
        eff_time = (effective_overrides or {}).get("limits/time" if backend == "scip" else "max_time_in_seconds", 5.0)
        write_json(output / "environment.json", capture_resources(
            workers=workers,
            time_limit_s=eff_time,
            memory_limit_mb=2048.0 if backend == "scip" else None,
            thread_vars=THREAD_VARIABLES,
        ))
        instance = generate(config, timings=timings)
        write_json(output / "instance.json", instance)
        if instance["status"] != "generated":
            result.update(status="generation_failed", reason=instance["reason"])
        else:
            load_start = perf_counter()
            loaded = json.loads((output / "instance.json").read_text(encoding="utf-8"))
            validate(loaded)
            timings["load_s"] = perf_counter()-load_start
            ref_start = perf_counter()
            reference = greedy(instance["matrix"], instance["costs"])
            timings["reference_s"] = perf_counter()-ref_start
            write_json(output / "reference.json", reference)
            if backend == "scip":
                from .solver import solve
            else:
                from .cpsat_solver import solve
            with (output / "events.jsonl").open("x", encoding="utf-8") as stream:
                def sink(event):
                    stream.write(json.dumps(event, allow_nan=False) + "\n")
                    stream.flush()
                result.update(solve(instance["matrix"], instance["costs"], reference["certificate"]["cost"],
                                    output, overrides=effective_overrides, event_sink=sink))
            result.update(instance_id="sha256:"+instance["sha256"], instance_sha256=instance["sha256"], reference_sha256=reference["sha256"])
    except KeyboardInterrupt:
        result.update(status="interrupted", exception="KeyboardInterrupt")
    except MemoryError:
        result.update(status="memory_limit", exception="Python MemoryError")
    except Exception as exc:
        result.update(status="error", exception=f"{type(exc).__name__}: {exc}", traceback=traceback.format_exc())
    result["external_timings"] = timings
    result["ended_utc"] = datetime.now(timezone.utc).isoformat()
    write_start = perf_counter()
    write_json(output / "result.json", result)
    write_s = perf_counter()-write_start
    hashes = {str(p.relative_to(output)): sha_file(p) for p in output.rglob("*") if p.is_file()}
    write_json(output / "completion.json", {"attempt_id": attempt_id, "sha256_files": hashes,
               "result_write_s": write_s, "total_wall_s_before_completion_write": perf_counter()-start,
               "completion_write_s": {"value": None, "missing_reason": "self_measurement_not_possible"}})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mode", choices=("engineering", "pilot", "main"), default="engineering")
    parser.add_argument("--backend", choices=("scip", "cpsat"), default="scip")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--time-limit", type=float, default=None)
    parser.add_argument("--previous-attempt")
    parser.add_argument("--retry-reason")
    args = parser.parse_args()
    result = run(json.loads(args.config.read_text(encoding="utf-8")), args.output,
                 previous_attempt=args.previous_attempt, retry_reason=args.retry_reason,
                 mode=args.mode, backend=args.backend, workers=args.workers, time_limit=args.time_limit)
    print(json.dumps({"status": result["status"], "output": str(args.output)}, ensure_ascii=False))
    if result["status"] not in ("optimal", "timeout_with_solution", "timeout_without_solution"):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
