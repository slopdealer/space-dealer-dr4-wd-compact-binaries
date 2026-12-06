"""Public reproduction helper for Space Dealer AS-012.
Recomputes summary metrics, companion-mass suppression counts, and Mann-Whitney/Spearman
eccentricity tests directly from data/dr4_wd_649_rederived_catalog.csv.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "dr4_wd_649_rederived_catalog.csv", dtype={"source_id": str})
dark_clean = df[df["is_dark_degenerate"] & (df["solution_type"] == "Orbital") & (df["significance"] >= 10) & (df["tuwe"].fillna(1) < 1.3) & (df["fM"] < 5.0)]
hi_e = dark_clean[dark_clean["M2_da_point"] >= 1.25]["eccentricity"].dropna()
lo_e = dark_clean[dark_clean["M2_da_point"] < 0.85]["eccentricity"].dropna()
_, p_mwu = stats.mannwhitneyu(hi_e, lo_e, alternative="greater")
rho, p_rho = stats.spearmanr(dark_clean["M2_da_point"].dropna(), dark_clean.loc[dark_clean["M2_da_point"].notna(), "eccentricity"])
bias = df["delta_M2_vs_gaia065"].dropna()
out = {
    "n_wd_orbits": int(len(df)),
    "n_m2_null": int(df["nss_m2"].isna().sum()),
    "n_ruwe_null": int(df["ruwe"].isna().sum()),
    "n_suppressed_ge_0p20": int((bias >= 0.20).sum()),
    "n_dark_gold_non_bh": int(len(dark_clean)),
    "med_e_heavy": round(float(hi_e.median()), 4),
    "med_e_light": round(float(lo_e.median()), 4),
    "mwu_p": round(float(p_mwu), 4),
    "spearman_rho": round(float(rho), 4),
    "spearman_p": round(float(p_rho), 4),
}
print(json.dumps(out, indent=2))
