# Revision Note / Changelog

## v3 — Module 5 Greeks extension
Added notebook Sections 9–14:
- **Greeks:** analytic delta, gamma, vega, theta and rho with explicit units: vega per 1 volatility point, theta per calendar day, rho per 1 percentage point. Both per-share and per-contract (x100) values are shown.
- **Validation:** central finite differences on the course `crr()` American price (bumps: S ±1%, σ ±0.01, T ±1 day, r ±10 bp), with a gamma diagnosis table. The validation tests were not changed; any gap is reported and explained.
- **Approximations:** delta-only and delta-gamma estimates for ±2/5/10% stock moves, plus a five-factor estimate, each compared with full CRR repricing.
- **Combined dashboard:** `docs/dashboard.html`, the course Module 4 dashboard (copied unchanged) with the Module 5 Greeks section and the memo appended underneath, all on one link. The course's protected `docs/index.html` is unchanged.
- **Memo** exported to `MEMO.md`.
- **Decision memo**, generated from the computed results.

## v2 — Model improvement
Inputs changed in `data/company_inputs.csv` (the protected CRR function and validation tests are unchanged):
1. `exercise_style`: european → **american**. Listed AXP equity options are American-style, so v1 priced the wrong contract.
2. `risk_free_rate`: 0.0467 → **0.0462**. The 1-year Treasury par yield is semiannual-compounded, but `crr()` uses `exp(r·dt)`, so the rate is converted to continuous compounding: r = 2·ln(1 + 0.0467/2) = 0.0462.
3. `lattice_steps`: 200 → **500**, chosen from the course convergence check at 25–500 steps.

**Why it improved the model:** the value now reflects the contract's actual exercise right and a consistent compounding convention, at a lattice size where the price has converged. CRR value: $36.17 (v1) → $36.06 (v2), using the observed 2026-12-08 quote and implied volatility.
**Affected:** assumptions (exercise style, rate), the CRR output, the convergence check and the dashboard values.

## v1 — Initial model
AXP Dec 17 2027 $330 call (valuation date 2026-12-08, S = $310.11, IV 32.19%, bid/ask 31.30/32.25): European exercise, quoted par yield, 200 steps. Inputs kept unchanged in `data/company_inputs_v1_original.csv`.
