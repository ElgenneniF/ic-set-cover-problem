"""Sonda de relógio: atraso artificial explícito em um único solve minúsculo."""
import argparse
from pathlib import Path
from time import perf_counter, sleep

from pyscipopt import Model, SCIP_EVENTTYPE
from setcover.runner import write_json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    model = Model("clock-probe-only")
    model.setLogfile(str(args.output/"solver.log"))
    model.setParam("timing/clocktype", 2)
    model.setParam("limits/time", 5.0)
    x = model.addVar(vtype="B", obj=1)
    model.addCons(x >= 1)
    samples = []
    def probe(m, event):
        if samples:
            return
        for _ in range(13):
            samples.append({"external_s": perf_counter()-start, "internal_s": m.getSolvingTime()})
            sleep(0.1)
    model.attachEventHandlerCallback(probe, [SCIP_EVENTTYPE.BESTSOLFOUND])
    start = perf_counter()
    model.optimize()
    data = {"purpose": "clock_probe_artificial_delay_not_performance", "samples": samples,
            "solve_wall_s": perf_counter()-start, "solve_internal_s": model.getSolvingTime(),
            "native_status": str(model.getStatus())}
    model.setLogfile(None)
    model.freeProb()
    write_json(args.output/"clock.json", data)


if __name__ == "__main__":
    main()
