"""Análise estatística acadêmica para experimentos SCP/WSCP (SCIP vs OR-Tools CP-SAT).

Implementa:
- Resumo descritivo por célula, regime de custo e solver (média, mediana, Q1/Q3, censura).
- Tempos restritos ao horizonte tau: Y_E = min(T_E, tau).
- Contrastes pré-especificados H1r (I_P) e H2r (C = Delta_P - Delta_G) com bootstrap estratificado.
- Comparação pareada SCIP vs CP-SAT e Perfis de Desempenho (Dolan & Moré, 2002).
"""

import argparse
import csv
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd


def df_to_markdown(df):
    if df.empty:
        return "_Sem dados._"
    cols = list(df.columns)
    lines = [
        "| " + " | ".join(str(c) for c in cols) + " |",
        "| " + " | ".join("---" for _ in cols) + " |",
    ]
    for _, row in df.iterrows():
        vals = []
        for c in cols:
            v = row[c]
            if isinstance(v, float):
                vals.append(f"{v:.4f}" if not math.isnan(v) else "nan")
            else:
                vals.append(str(v))
        lines.append("| " + " | ".join(vals) + " |")
    return "\n".join(lines)


def restricted_time(value, tau):
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return float(tau), 0
    v = float(value)
    if v > tau:
        return float(tau), 0
    return v, 1


def summarize_cells(df, tau):
    records = []
    group_cols = ["size", "cost_regime", "backend", "density", "rho"]
    for keys, g in df.groupby(group_cols, sort=True):
        size, regime, backend, density, rho = keys
        yp = g["Y_P"].to_numpy(dtype=float)
        yg = g["Y_G"].to_numpy(dtype=float)
        records.append({
            "size": size,
            "cost_regime": regime,
            "backend": backend,
            "density": density,
            "rho": rho,
            "n_runs": len(g),
            "target_rate": float(g["delta_G"].mean()),
            "proof_rate": float(g["delta_P"].mean()),
            "Y_G_mean": float(np.mean(yg)),
            "Y_G_median": float(np.median(yg)),
            "Y_G_q25": float(np.percentile(yg, 25)),
            "Y_G_q75": float(np.percentile(yg, 75)),
            "Y_P_mean": float(np.mean(yp)),
            "Y_P_median": float(np.median(yp)),
            "Y_P_q25": float(np.percentile(yp, 25)),
            "Y_P_q75": float(np.percentile(yp, 75)),
            "W_mean": float(np.mean(yp - yg)),
        })
    return pd.DataFrame(records)


def _compute_contrasts_from_means(cells_map):
    # cells_map[(d, rho)] -> (mean_Y_P, mean_Y_G)
    ds = sorted({d for d, _ in cells_map})
    if len(ds) != 2:
        return None
    d_low, d_high = ds[0], ds[1]
    required = [(d_low, 0.0), (d_low, 0.5), (d_high, 0.0), (d_high, 0.5)]
    if any(k not in cells_map for k in required):
        return None

    delta_p_low = cells_map[(d_low, 0.5)][0] - cells_map[(d_low, 0.0)][0]
    delta_p_high = cells_map[(d_high, 0.5)][0] - cells_map[(d_high, 0.0)][0]
    delta_g_low = cells_map[(d_low, 0.5)][1] - cells_map[(d_low, 0.0)][1]
    delta_g_high = cells_map[(d_high, 0.5)][1] - cells_map[(d_high, 0.0)][1]

    delta_p = 0.5 * (delta_p_low + delta_p_high)
    delta_g = 0.5 * (delta_g_low + delta_g_high)
    i_p = delta_p_high - delta_p_low
    c_h2r = delta_p - delta_g
    return {
        "Delta_P": float(delta_p),
        "Delta_G": float(delta_g),
        "I_P_H1r": float(i_p),
        "C_H2r": float(c_h2r),
    }


def bootstrap_contrasts(df, n_boot=2000, seed=20261104):
    rng = np.random.default_rng(seed)
    rows = []
    for (size, regime, backend), sub in df.groupby(["size", "cost_regime", "backend"], sort=True):
        cells = {}
        for (d, rho), g in sub.groupby(["density", "rho"]):
            cells[(float(d), float(rho))] = (g["Y_P"].to_numpy(dtype=float), g["Y_G"].to_numpy(dtype=float))

        point_means = {k: (float(np.mean(v[0])), float(np.mean(v[1]))) for k, v in cells.items()}
        point = _compute_contrasts_from_means(point_means)
        if point is None:
            continue

        boot_vals = {k: [] for k in ("Delta_P", "Delta_G", "I_P_H1r", "C_H2r")}
        for _ in range(n_boot):
            b_means = {}
            for k, (yp, yg) in cells.items():
                idx = rng.integers(0, len(yp), size=len(yp))
                b_means[k] = (float(np.mean(yp[idx])), float(np.mean(yg[idx])))
            res = _compute_contrasts_from_means(b_means)
            for m_key in boot_vals:
                boot_vals[m_key].append(res[m_key])

        row = {"size": size, "cost_regime": regime, "backend": backend, "n_boot": n_boot}
        for m_key, vals in boot_vals.items():
            arr = np.array(vals, dtype=float)
            row[m_key] = point[m_key]
            row[f"{m_key}_ci95_low"] = float(np.percentile(arr, 2.5))
            row[f"{m_key}_ci95_high"] = float(np.percentile(arr, 97.5))
            if m_key in ("I_P_H1r", "C_H2r"):
                row[f"{m_key}_ci975_low"] = float(np.percentile(arr, 1.25))
                row[f"{m_key}_ci975_high"] = float(np.percentile(arr, 98.75))
        rows.append(row)
    return pd.DataFrame(rows)


def paired_solver_comparison(df, tau, metric="Y_P"):
    pivot = df.pivot_table(
        index=["size", "cost_regime", "density", "rho", "replicate"],
        columns="backend",
        values=metric,
        aggfunc="first",
    ).dropna()

    if "scip" not in pivot.columns or "cpsat" not in pivot.columns or pivot.empty:
        return pd.DataFrame(), pd.DataFrame()

    scip = pivot["scip"].to_numpy(dtype=float)
    cpsat = pivot["cpsat"].to_numpy(dtype=float)
    diff = scip - cpsat

    summary = pd.DataFrame([{
        "metric": metric,
        "paired_instances": len(pivot),
        "scip_mean": float(np.mean(scip)),
        "cpsat_mean": float(np.mean(cpsat)),
        "scip_median": float(np.median(scip)),
        "cpsat_median": float(np.median(cpsat)),
        "scip_faster_count": int(np.sum(diff < -1e-6)),
        "cpsat_faster_count": int(np.sum(diff > 1e-6)),
        "tie_count": int(np.sum(np.abs(diff) <= 1e-6)),
    }])

    # Dolan & Moré (2002) Performance Profile
    eps = 1e-6
    best = np.minimum(np.maximum(scip, eps), np.maximum(cpsat, eps))
    r_scip = np.where(scip >= tau - 1e-9, np.inf, np.maximum(scip, eps) / best)
    r_cpsat = np.where(cpsat >= tau - 1e-9, np.inf, np.maximum(cpsat, eps) / best)

    ratios = sorted({1.0, 1.25, 1.5, 2.0, 4.0, 8.0, 16.0})
    prof_rows = []
    for r in ratios:
        prof_rows.append({
            "ratio_tau": r,
            "scip_fraction": float(np.mean(r_scip <= r)),
            "cpsat_fraction": float(np.mean(r_cpsat <= r)),
        })
    return summary, pd.DataFrame(prof_rows)


def analyze(input_dir, tau, n_boot=2000, seed=20261104):
    input_dir = Path(input_dir)
    csv_path = input_dir / "campaign_summary.csv"
    if not csv_path.is_file():
        raise FileNotFoundError(f"Arquivo não encontrado: {csv_path}")

    df = pd.read_csv(csv_path)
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

    out_dir = input_dir / "analysis"
    out_dir.mkdir(parents=True, exist_ok=True)

    cell_df = summarize_cells(df, tau)
    contrasts_df = bootstrap_contrasts(df, n_boot=n_boot, seed=seed)
    paired_df, profile_df = paired_solver_comparison(df, tau, metric="Y_P")

    cell_df.to_csv(out_dir / "cell_summary.csv", index=False)
    contrasts_df.to_csv(out_dir / "contrasts_h1r_h2r.csv", index=False)
    paired_df.to_csv(out_dir / "paired_scip_vs_cpsat.csv", index=False)
    profile_df.to_csv(out_dir / "performance_profile.csv", index=False)

    report_lines = [
        f"# Relatório de Análise Estatística (tau = {tau} s)",
        "",
        f"Fonte: `{csv_path}` · Total de execuções: **{len(df)}**",
        "",
        "## 1. Resumo por Célula",
        "",
        df_to_markdown(cell_df),
        "",
        "## 2. Contrastes Pré-Especificados (H1r e H2r)",
        "",
        df_to_markdown(contrasts_df)
        if not contrasts_df.empty
        else "_Células insuficientes (exige cruzamento 2x2 de densidade e rho) para estimar I_P e C._",
        "",
        "## 3. Comparação Pareada SCIP vs OR-Tools CP-SAT",
        "",
        df_to_markdown(paired_df)
        if not paired_df.empty
        else "_Sem pares completos SCIP/CP-SAT disponíveis._",
        "",
        "## 4. Performance Profile (Dolan & Moré, 2002)",
        "",
        df_to_markdown(profile_df)
        if not profile_df.empty
        else "_Sem dados para perfil de desempenho._",
        "",
    ]
    (out_dir / "analysis_report.md").write_text("\n".join(report_lines), encoding="utf-8")
    return {
        "output_dir": str(out_dir),
        "total_runs": len(df),
        "cells": len(cell_df),
        "contrasts": len(contrasts_df),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--tau", type=float, required=True, help="Horizonte comum (ex: 120 piloto, 600 principal)")
    parser.add_argument("--n-boot", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20261104)
    args = parser.parse_args()

    summary = analyze(args.input_dir, args.tau, n_boot=args.n_boot, seed=args.seed)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
