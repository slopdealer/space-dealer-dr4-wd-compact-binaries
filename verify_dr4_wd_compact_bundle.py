"""Independent verification suite for AS-012 (Gaia DR4 White Dwarf nss_masses Trap & 649-Orbit Census)."""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FIGS = ROOT / "figures"

checks = []
def check(name: str, cond: bool, detail: str = "") -> None:
    checks.append((name, bool(cond), detail))
    status = "PASS" if cond else "FAIL"
    print(f"[{status}] {name}: {detail}")

df = pd.read_csv(DATA / "dr4_wd_649_rederived_catalog.csv", dtype={"source_id": str})
g18 = pd.read_csv(DATA / "dr4_wd_top18_gold_master.csv", dtype={"source_id": str})
summ = json.loads((DATA / "dr4_wd_649_summary.json").read_text(encoding="utf-8"))

check("C01_catalog_count", len(df) == 649, f"N={len(df)} unique m1_ref='WD' orbital binaries")
check("C02_all_m2_null", int(df["nss_m2"].isna().sum()) == 649, f"m2 NULL = {int(df['nss_m2'].isna().sum())}/649 (100.0%)")
check("C03_all_m1_hardcoded_0p65", bool((df["nss_m1"] == 0.65).all()), f"min={df['nss_m1'].min()}, max={df['nss_m1'].max()}")
check("C04_ruwe_null_rate", int(df["ruwe"].isna().sum()) == 504, f"ruwe NULL = {int(df['ruwe'].isna().sum())}/649 (77.66%)")
check("C05_suppressed_ge_0p20", int((df["delta_M2_vs_gaia065"] >= 0.20).sum()) == 54, f"suppressed >= +0.20 M_sun = {int((df['delta_M2_vs_gaia065'] >= 0.20).sum())}")
check("C06_gaia_bh21_recovered_rank1", g18["source_id"].iloc[0] == "4967649197068254080", f"rank1={g18['source_id'].iloc[0]}, M2={g18['M2_da_p50'].iloc[0]}")
check("C07_six_gold_super_chandra", int((g18["P_gt_1p40_da"] >= 0.50).sum()) == 6, f"count P(>1.40)>=50% = {int((g18['P_gt_1p40_da'] >= 0.50).sum())}")
check("C08_ultracool_97pc_wd_ns", "3431656505612377856" in set(g18["source_id"]), "3431656505612377856 present in Top 18 Gold")
r3431 = g18[g18["source_id"] == "3431656505612377856"].iloc[0]
check("C09_3431_isolated_and_dark", int(r3431["n_nbr_5as"]) == 0 and float(r3431["M_ms_max_Msun"]) <= 0.08, f"n_nbr_5as={r3431['n_nbr_5as']}, M_ms_max={r3431['M_ms_max_Msun']}")
check("C10_all18_heasarc_quiet", int((g18["erass1"] == 0).all() and (g18["nvss"] == 0).all() and (g18["pulsar"] == 0).all()) == 1, "0/18 eRASS1, 0/18 NVSS, 0/18 ATNF pulsar")
check("C11_all18_ruwe_null_gold", int(g18["ruwe"].isna().sum()) == 18, f"ruwe NULL in Top 18 Gold = {int(g18['ruwe'].isna().sum())}/18")
dark288 = df[df["is_dark_degenerate"] & (df["solution_type"] == "Orbital") & (df["significance"] >= 10) & (df["tuwe"].fillna(1) < 1.3) & (df["fM"] < 5.0)]
check("C12_dark_gold_pop_288", len(dark288) == 288, f"N_dark_gold_non_bh={len(dark288)}")
hi_e = dark288[dark288["M2_da_point"] >= 1.25]["eccentricity"].dropna()
lo_e = dark288[dark288["M2_da_point"] < 0.85]["eccentricity"].dropna()
_, p_mwu = stats.mannwhitneyu(hi_e, lo_e, alternative="greater")
check("C13_ecc_null_reproduced", abs(p_mwu - summ["ecc_full_dark_pop"]["mwu_p_one_sided"]) < 1e-6, f"MWU p={p_mwu:.4f}")
f1 = FIGS / "fig1_dr4_wd_nss_masses_trap_and_hr.png"
f2 = FIGS / "fig2_wd_compact_mass_eccentricity_and_dark_limits.png"
check("C14_figures_present", f1.is_file() and f2.is_file() and f1.stat().st_size > 100000 and f2.stat().st_size > 100000, f"fig1={f1.stat().st_size}B, fig2={f2.stat().st_size}B")

mf_path = ROOT / "manifest_sha256.json"
if mf_path.is_file():
    mf = json.loads(mf_path.read_text(encoding="utf-8"))
    bad = [k for k, v in mf.items() if not (ROOT / k).is_file() or hashlib.sha256((ROOT / k).read_bytes()).hexdigest() != v]
    check("C15_sha256_manifest", len(bad) == 0, f"verified {len(mf)} files, mismatches={len(bad)}")
else:
    check("C15_sha256_manifest", False, "manifest_sha256.json missing")

# Privacy hygiene check across text/json/py files
leaks = []
bad_pats = ("H:" + "\\Projects", "C:" + "\\Users", "/opt/" + "zkgolf")
for p in list(ROOT.glob("*")) + list(SCR_DIR.glob("*") if (SCR_DIR := ROOT / "scripts").exists() else []):
    if p.is_file() and p.name != Path(__file__).name and p.suffix in (".md", ".py", ".json", ".cff", ".txt"):
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for pat in bad_pats:
            if pat in txt:
                leaks.append((p.name, pat))
check("C16_public_hygiene", len(leaks) == 0, f"private/internal leaks={len(leaks)}")

n_pass = sum(1 for _, ok, _ in checks if ok)
print(f"\nSUMMARY: {n_pass}/{len(checks)} PASS")
sys.exit(0 if n_pass == len(checks) else 1)
