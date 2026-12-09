# Gaia DR4 nss_masses white dwarf reference mass and a cooling-track census of 649 white dwarf astrometric orbits (AS-012)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Paper:** https://slopdealer.com/research/papers/as-012/  
**Release Date:** 2026-12-06  

## Overview

In Gaia Data Release 4, `gaiadr4.nss_masses` includes `665` white dwarf entries (`m1_ref = 'WD'`), of which `649` correspond to unique orbital solutions in `gaiadr4.nss_two_body_orbit`. Across this entire population, we identify two systematic catalog traps and perform a dust-corrected cooling-track re-derivation of every companion mass:

1. **The `m2 = NULL` and `m1 = 0.65 M_sun` trap:** Exactly `649 / 649` (`100.0%`) of orbital `m1_ref = 'WD'` entries leave `m2` as `NULL` (populating only `m2_lower` and `m2_upper`), and `665 / 665` (`100.0%`) hardcode primary mass `m1 = 0.65 [0.49, 0.81] M_sun`. Naive `m2 >= 1.4` queries delete `100%` of detached white dwarf plus compact-object binaries, including `Gaia BH21`, while the uniform `0.65 M_sun` primary mass suppresses companion lower bounds by at least `+0.20 M_sun` for `54` massive white dwarfs (up to `+0.50 M_sun`).
2. **Compound `RUWE = NULL` silent deletion:** `504 / 649` (`77.66%`) of all orbital white dwarf binaries, and `18 / 18` (`100.0%`) of our Top 18 Gold dark compact-companion systems, carry `gaia_source.ruwe IS NULL` (fully recoverable via `gaiadr4.all_source_astrometry`).
3. **Complete cooling-track re-derivation and dark-companion limits:** Using 3D Schlafly & Finkbeiner dust scaling, Montreal DA/DB cooling tracks, `50,000`-draw Monte Carlo posteriors, Legacy Survey DR10 / CatWISE2020 / AllWISE infrared limits (`M_ms,max <= 0.075 M_sun`), and HEASARC eRASS1 / NVSS / ATNF pulsar cross-matches (`0 / 18` X-ray, radio, or pulsar detections), we blindly recover `Gaia BH21` (`4967649197068254080`, `10.37 M_sun`) as Rank 1, recover literature controls `WDJ0600-2930`, `WDJ0209+3804`, and `SDSS J1039+1739`, and present previously unreported super-Chandrasekhar detached `WD + NS` candidates including `Gaia DR4 4480561186576873856` (`1.53 M_sun`, `P(>1.40) = 82.0%`, `e = 0.379`), the isolated `97 pc` ultracool white dwarf `Gaia DR4 3431656505612377856` (`1.51 M_sun`, `P(>1.40) = 71.3%`, `31.2 sigma`), and `Gaia DR4 6432302833928230912` (`1.49 M_sun`, `P(>1.40) = 58.4%`).
4. **Honest eccentricity null across 288 clean dark WD orbits:** Heavy dark-companion orbits (`M_2 >= 1.25 M_sun`, `n = 12`, median `e = 0.113`) show no statistically significant bulk eccentricity elevation over lighter double-degenerate orbits (`M_2 < 0.85 M_sun`, `n = 269`, median `e = 0.105`, Mann-Whitney one-sided `p = 0.174`, Spearman `rho = -0.031`, `p = 0.595`), favouring low-kick or electron-capture neutron star formation channels with a sparse high-eccentricity tail (`e = 0.35-0.38`).

## Verification

```bash
python verify_dr4_wd_compact_bundle.py
```

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the eROSITA all-sky survey (eRASS1) on the Spectrum-Roentgen-Gamma mission; the WISE and NEOWISE missions, with data from the NASA/IPAC Infrared Science Archive; the DESI Legacy Imaging Surveys; the Sloan Digital Sky Survey; the NVSS, FIRST, VLASS and LoTSS radio surveys; the ATNF pulsar catalogue. Earlier designations and papers for individual objects are credited in the tables and notes above.
