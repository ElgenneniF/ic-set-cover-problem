"""Análise comparativa da validação externa na OR-Library (SCIP vs OR-Tools CP-SAT)."""

import argparse
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

from analyze_results import df_to_markdown, restricted_time


def orlib_family(name):
    if name.startswith("scpnre"):
        return "NRE"
    if name.startswith("scpnrf"):
        return "NRF"
    if name.startswith("scpa"):
        return "A"
    if name.startswith("scpb"):
        return "B"
    if name.startswith("scpc"):
        return "C"
    if name.startswith("scpd"):
        return "D"
    if name.startswith("scp4"):
        return "4"
    if name.startswith("scp5"):
        return "5"
    if name.startswith("scp6"):
        return "6"
    return "other"


FAMILY_ORDER = ["4", "5", "6", "A", "B", "C", "D", "NRE", "NRF"]


def analyze_external(input_dir, tau=300.0):
    input_dir = Path(input_dir)
    csv_path = input_dir / "external_summary.csv"
    df = pd.read_csv(csv_path)

    df["family"] = df["name"].map(orlib_family)
    yp_vals, dp_vals, yg_vals, dg_vals = [], [], [], []
    for _, row in df.iterrows():
        yp, dp = restricted_time(row.get("T_P_wall"), tau)
        yg, dg = restricted_time(row.get("T_G_wall"), tau)
        yp_vals.append(yp)
        dp_vals.append(dp)
        yg_vals.append(yg)
        dg_vals.append(dg)
    df["Y_P"] = yp_vals
    df["delta_P"] = dp_vals
    df["Y_G"] = yg_vals
    df["delta_G"] = dg_vals
    df["G_over_U"] = df["G"] / df["U_final"]

    fam_rows = []
    for fam in FAMILY_ORDER:
        sub_f = df[df["family"] == fam]
        if sub_f.empty:
            continue
        for backend in ("scip", "cpsat"):
            g = sub_f[sub_f["backend"] == backend]
            if g.empty:
                continue
            yp = g["Y_P"].to_numpy(dtype=float)
            yg = g["Y_G"].to_numpy(dtype=float)
            fam_rows.append({
                "family": fam,
                "m": int(g["m"].iloc[0]),
                "n": int(g["n"].iloc[0]),
                "density_mean": float(g["density"].mean()),
                "backend": backend,
                "n_inst": len(g),
                "target_rate": float(g["delta_G"].mean()),
                "proof_rate": float(g["delta_P"].mean()),
                "Y_G_mean": float(np.mean(yg)),
                "Y_P_mean": float(np.mean(yp)),
                "Y_P_median": float(np.median(yp)),
                "Y_P_max": float(np.max(yp)),
                "G_over_U_mean": float(g["G_over_U"].mean()),
            })
    fam_df = pd.DataFrame(fam_rows)

    pivot = df.pivot_table(index="name", columns="backend", values="Y_P", aggfunc="first").dropna()
    scip = pivot["scip"].to_numpy(dtype=float)
    cpsat = pivot["cpsat"].to_numpy(dtype=float)
    diff = scip - cpsat

    paired_df = pd.DataFrame([{
        "paired_instances": len(pivot),
        "scip_optimal": int(np.sum(df[df["backend"] == "scip"]["status"] == "optimal")),
        "cpsat_optimal": int(np.sum(df[df["backend"] == "cpsat"]["status"] == "optimal")),
        "scip_mean_s": float(np.mean(scip)),
        "cpsat_mean_s": float(np.mean(cpsat)),
        "scip_median_s": float(np.median(scip)),
        "cpsat_median_s": float(np.median(cpsat)),
        "scip_faster_count": int(np.sum(diff < -1e-6)),
        "cpsat_faster_count": int(np.sum(diff > 1e-6)),
        "tie_count": int(np.sum(np.abs(diff) <= 1e-6)),
    }])

    eps = 1e-6
    best = np.minimum(np.maximum(scip, eps), np.maximum(cpsat, eps))
    r_scip = np.where(scip >= tau - 1e-9, np.inf, np.maximum(scip, eps) / best)
    r_cpsat = np.where(cpsat >= tau - 1e-9, np.inf, np.maximum(cpsat, eps) / best)
    prof_rows = []
    for r in (1.0, 1.25, 1.5, 2.0, 4.0, 8.0, 16.0):
        prof_rows.append({
            "ratio_tau": r,
            "scip_fraction": float(np.mean(r_scip <= r)),
            "cpsat_fraction": float(np.mean(r_cpsat <= r)),
        })
    prof_df = pd.DataFrame(prof_rows)

    out_dir = input_dir / "analysis"
    out_dir.mkdir(parents=True, exist_ok=True)
    fam_df.to_csv(out_dir / "orlibrary_by_family.csv", index=False)
    paired_df.to_csv(out_dir / "orlibrary_paired.csv", index=False)
    prof_df.to_csv(out_dir / "orlibrary_profile.csv", index=False)

    report = "\n".join([
        f"# Análise de Validação Externa — OR-Library (tau = {tau} s)",
        "",
        f"Fonte: `{csv_path}` · Execuções totais: **{len(df)}** (55 instâncias × 2 solvers)",
        "",
        "## 1. Desempenho por Conjunto da OR-Library",
        "",
        df_to_markdown(fam_df),
        "",
        "## 2. Comparação Pareada SCIP vs OR-Tools CP-SAT",
        "",
        df_to_markdown(paired_df),
        "",
        "## 3. Performance Profile (Dolan & Moré, 2002)",
        "",
        df_to_markdown(prof_df),
        "",
    ])
    (out_dir / "orlibrary_report.md").write_text(report, encoding="utf-8")
    return {"output_dir": str(out_dir), "total_runs": len(df)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=Path("results/external/orlibrary-v1"))
    parser.add_argument("--tau", type=float, default=300.0)
    args = parser.parse_args()
    print(json.dumps(analyze_external(args.input_dir, tau=args.tau), indent=2))


if __name__ == "__main__":
    main()
