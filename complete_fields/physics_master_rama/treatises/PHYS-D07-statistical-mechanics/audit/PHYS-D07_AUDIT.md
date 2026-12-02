---
title: "PHYS-D07 STATISTICAL MECHANICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D07-statistical-mechanics/audit/PHYS-D07_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent review pass (post-installments)"
scope: "installments/PHYS-D07-Inst-01..09.md (53,271 words, `wc -w`), plan/ files, 00_metadata.json"
standard: "standards/AUDIT_PROMPT.md — 20 investigation areas, severity scale CRITICAL/MAJOR/MODERATE/MINOR"
---
# PHYS-D07 STATISTICAL MECHANICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent review pass (post-installments)
**Scope:** installments/PHYS-D07-Inst-01..09.md (53,271 words, `wc -w`), plan/ files, 00_metadata.json
**Standard:** standards/AUDIT_PROMPT.md — 20 investigation areas, severity scale CRITICAL/MAJOR/MODERATE/MINOR

---

## A. Scientific accuracy report

Overall the treatise is scientifically sound: ensemble theory, quantum statistics, linear response, fluctuation theorems, critical scaling, and stochastic thermodynamics are stated correctly at Level-A/B/C grading. The physics narrative is accurate and appropriately hedged. However, **two worked examples contain quantitative errors that change results by orders of magnitude or ~10³**, and several smaller numerical slips were found on recomputation. No fundamental conceptual errors (no wrong laws, no fabricated physics) were found.

**Verified correct (recomputed):**
- Sackur–Tetrode Ar at 298 K/1 atm → S_m ≈ 154.7 J/mol·K (exp ≈ 154.8) — Inst-04 §5.2 ✓
- Ideal-gas μ ≈ −40 kJ/mol — Inst-04 §5.3 ✓
- Planck spectrum at 300 K: ν_max ≈ 17.6 THz, u ≈ 6.13×10⁻⁶ J/m³ — Inst-04 §5.4 ✓
- Johnson–Nyquist 1 kΩ/300 K → 4.07 nV/√Hz; 10 kΩ/1 kHz → 407 nV rms — Inst-04 §5.5, Inst-07 §8.5 ✓
- 3D Ising exponents satisfy all four scaling relations to ~0.1% — Inst-04 §5.7 ✓
- BGK viscosity air ≈ 7.35×10⁻⁵ vs exp 1.85×10⁻⁵ Pa·s (documented ~4× overestimate) — Inst-05 §6.3 ✓
- Fermi energy of metal ≈ 7.8 eV — Inst-05 §6.2 ✓
- BEC T_c for ⁸⁷Rb at n=10²⁰ m⁻³ ≈ 400 nK — Inst-06 §7.2 ✓
- Compressibility sum rule water: δn/n ≈ 1.4×10⁻⁶ — Inst-06 §7.4 ✓
- Air transport (λ=61 nm, η≈1.2×10⁻⁵, κ≈0.020, D≈9.6×10⁻⁶) — Inst-06 §7.5 ✓
- NESS entropy production copper rod ≈ 33 mW/K — Inst-07 §7.6 ✓
- Kramers escape ΔU=40k_BT → k≈0.15 s⁻¹ — Inst-07 §7.7 ✓
- Perrin N_A ≈ 1.2×10²⁴ (factor ~2 of modern, errors acknowledged) — Inst-07 §8.2 ✓
- Jarzynski verification: βW≈362, e^{−20}≈2×10⁻⁹ trajectories needed — Inst-07 §8.6 ✓
- Debye length fusion plasma ≈ 21.8 µm — Inst-08 §9.1 ✓
- Si carrier stats (p=10⁴ cm⁻³, E_F−E_i=0.357 eV) — Inst-08 §9.2 ✓
- Flory–Huggins N=100: φ_c=0.091, χ_c=0.605 — Inst-08 §9.5 ✓
- Landauer CPU limit ≈ 28.7 nW — Inst-08 §9.6 ✓
- Metropolis acceptances 0.368/0.905/4.5×10⁻⁵ — Inst-08 §9.7 ✓
- ε-expansion ν: 0.583 (1st), 0.540 (2nd) vs exact 0.630 — Inst-08 §10.4 ✓
- Coin-flip rate function I(0.7)=0.367 — Inst-08 §10.7 ✓
- Entanglement entropy Ising c=1/2: S_A=0.77 (L=100a), 1.53 (L=10⁴a) — Inst-08 §10.10 ✓
- van der Waals CO₂: T_c=303.9 K, P_c=73.0 atm vs exp 304.1 K/72.9 atm — Inst-06 §7.3 ✓

## B. Mathematical integrity report

**B1 (MAJOR). Inst-08 §10.9 — Kibble–Zurek exponent wrong.** Text uses exponent −1.6 for τ_Q in n_defect ∝ τ_Q^{−dν/(1+zν)}. For d=3, ν=0.671, z=2 the correct exponent is 3ν/(1+zν) = 2.013/2.342 = **0.859**, not 1.6. Recomputed density: n ~ (10⁻¹⁰)⁻³(2.17×10⁶)^{−0.859} ≈ 1×10³⁰ × 3.6×10⁻⁶ ≈ **3.6×10²⁴ m⁻³** (vs printed ~4×10¹⁹). The printed number is off by ~10⁵. The formula statement itself is correct; the substitution is wrong.

**B2 (MODERATE). Inst-08 §10.6 — critical slowing down arithmetic wrong by ~10³.** τ = τ₀|t|^{−zν}, zν ≈ 2.02×0.630 = 1.273, τ₀ ~ 10⁻¹² s. At t=10⁻³: τ ≈ 10⁻¹²×6575 ≈ **6.6 ns** (printed "~6 µs"). At t=10⁻⁶: τ ≈ **43 µs** (printed "~6 ms"). Formula correct; numerical evaluation wrong.

**B3 (MODERATE). Inst-05 §6.5 — mean first-passage time formula garbled.** The displayed expression for ⟨T⟩ of the OU process is dimensionally inconsistent and internally incoherent (mixes erfc inverse with algebraic factors); the concluding "⟨T⟩≈53/θ" cannot be reproduced from it. Correct statement: MFPT is the integral T(x₀)=D⁻¹∫₀^{x₀}dy e^{θy²/2D}∫_y^∞ dz e^{−θz²/2D}, with Kramers asymptotic T ~ (ω_aω_b/2πγ)⁻¹e^{βΔU} for barrier escape. Needs replacement.

**B4 (MINOR). Inst-07 §8.4 — Debye lattice specific heat of Cu at 10 K.** Text uses prefactor 194.4 instead of 12π⁴/5 = 233.8, obtaining 51.7 mJ/mol·K; correct value ≈ (233.8)(8.314)(10/315)³ ≈ **62 mJ/mol·K**. Consequent ratios (~12%, ~13×) shift slightly (correct ~10%, ~11×).

**B5 (MINOR). Inst-07 §8.3 — CO₂ correlation lengths ~5% low.** At ΔT=0.1 K: printed 14.8 nm, correct ≈15.6 nm; at ΔT=0.01 K: printed 63 nm, correct ≈67 nm (ξ₀=1.0 Å, ν=0.630).

**B6 (MINOR). Inst-06 §7.1 — Debye C_V of Cu at 30 K.** Printed "≈0.03×24.94≈0.75 J/mol·K"; correct C_V = (12π⁴/5)R(T/Θ_D)³ = 233.8×8.314×(30/315)³ ≈ **1.68 J/mol·K** (ratio to 3R is 0.067, not 0.03).

**B7 (MODERATE). Inst-04 §5.5 — Green–Kubo σ and κ lack volume convention.** As written, σ=(k_BT)⁻¹∫⟨J(0)J(t)⟩dt and κ=(k_BT²)⁻¹∫⟨J_Q(0)J_Q(t)⟩dt are dimensionally ambiguous: the correlator must be specified as total-current-per-volume (giving S/m, W/(m·K)) or the formulas need explicit V factors (σ = (V/k_BT)∫⟨j(0)j(t)⟩dt for current density j). Not wrong physics, but a units/normalization ambiguity in a flagship formula section.

**B8 (MINOR). Inst-09 §13.8 — XY 2D table entry malformed.** Cell reads "β = 1/8? No — BKT transition" — informal and confusing; should state the BKT essential-singularity behavior (no power-law β in 2D XY; correlation length diverges exponentially).

## C. Coverage and completeness report

All 15 TOC parts are covered with the planned section structure (§§1.1–15). **However, actual word count is 53,271 vs 75,000 target (~29% under).** Per-installment shortfalls concentrate in Inst-05 (4,734 vs ~7,500 planned for Part 6) and Inst-06 (3,318 vs ~4,500 for Part 7A). Depth is adequate for a monograph-introductory treatise but several Part-6/7 topics (Mori–Zwanzig detail, liquid-state theory, dynamic RG) are thinner than the TOC's advanced-topic allocation implies. No TOC section is missing entirely.

## D. Source verification report

Bibliography contains 95 entries [D07-B01]–[D07-B95], all real and correctly cited. **No invented keys or DOIs found.** However, **several in-text references lack bibliography keys** (bibliography gaps, not fabrications): Debye (1912), Landauer (1961), Szilard, Bennett, Ramsey (1956), Purcell (1951), Einstein (1907 specific heat), Mori (1965), Zwanzig (1961 paper), Hohenberg–Halperin, Parisi, Sinai (1963/1970), Chernov–Sinai, Bohigas–Giannoni–Schmit, Lieb–Liniger, Percus–Yevick, Bustamante–Liphardt–Ritort (2005), Zurek, de Gennes, Lieb, Simon, Ketterle-group reviews (partially covered by B93/B94). These are flagged as gaps; none are presented with fake keys.

## E. Missing topics and sections

No TOC-mandated section is absent. Gaps relative to best practice (MODERATE):
- Liquid-state theory (Percus–Yevick, DFT, integral equations) mentioned only in passing.
- Dynamic RG / mode-coupling detail thin (Part 10.6 is one page-equivalent).
- Conformal bootstrap results quoted without derivation context (acceptable at this level).
- No dedicated treatment of linear irreversible thermodynamics beyond Onsager examples (acceptable — flagged to D06 boundary).
- Relativistic/statistical mechanics and quantum field theory at finite T deferred without explicit section (covered implicitly in Part 10.10/12).

## F. Recommended corrections (→ PHYS-D07-ERRATA-01.md)

| # | Severity | Location | Correction |
|---|----------|----------|------------|
| F1 | MAJOR | Inst-08 §10.9 | Replace Kibble–Zurek exponent −1.6 with 0.859 and recompute n ≈ 3.6×10²⁴ m⁻³ (order-of-magnitude estimate; state τ₀ assumption) |
| F2 | MODERATE | Inst-08 §10.6 | Correct critical-slowing numbers: ~6.6 ns at t=10⁻³, ~43 µs at t=10⁻⁶ |
| F3 | MODERATE | Inst-05 §6.5 | Replace garbled MFPT formula with correct integral form + Kramers asymptotic |
| F4 | MODERATE | Inst-04 §5.5 | Clarify Green–Kubo correlator convention (per-unit-volume) for σ, κ |
| F5 | MINOR | Inst-07 §8.4 | Correct Cu lattice C_V at 10 K to ≈62 mJ/mol·K; adjust ratios |
| F6 | MINOR | Inst-07 §8.3 | Correct CO₂ ξ values to ≈15.6 nm / ≈67 nm |
| F7 | MINOR | Inst-06 §7.1 | Correct Cu Debye C_V at 30 K to ≈1.68 J/mol·K |
| F8 | MINOR | Inst-08 §10.8 | RCP for monodisperse hard spheres ≈0.64 (not 0.58–0.60) |
| F9 | MINOR | Inst-09 §13.8 | Fix XY 2D table entry (BKT essential singularity) |
| F10 | MINOR | multiple | Record §3.11 numbering duplication (already documented in continuity records) |
| F11 | MODERATE | plan/BIBLIOGRAPHY.md | Add bibliography-gap note for uncited references (Debye, Landauer, Ramsey, etc.) — do NOT fabricate entries |
| F12 | MODERATE | metadata/TOC | Record 53,271-word actual vs 75,000 target shortfall |

## G. Final readiness assessment

**Verdict: scientifically sound treatise draft with two quantitative errors requiring errata (F1, F2-class) and minor numerical slips.** No CRITICAL findings (no wrong laws, no fabricated sources, no invalid derivations of central results). After errata disposition, status may advance to `complete_audited` with recorded residuals: (i) ~29% word-count shortfall vs target, (ii) bibliography gaps for ~15 named references, (iii) §3.11 numbering duplication deferred to archive pass.

*End of audit.*
