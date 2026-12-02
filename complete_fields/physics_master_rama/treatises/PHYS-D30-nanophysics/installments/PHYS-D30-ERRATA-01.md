---
title: "PHYS-D30 — ERRATA 01 (dated corrections)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D30-nanophysics/installments/PHYS-D30-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Authority:** `standards/STANDARDS_ADDENDUM.md` §S4 and `standards/AUDIT_PROMPT.md` — corrections are issued as a dated errata installment; **the audited installment prose, plan files, and bibliography are not silently edited**. This document is authoritative: wherever an installment, continuity record, archive table, or bibliography entry contradicts an entry below, the entry below governs until a future dated revision pass. Source audit: `audit/PHYS-D30_AUDIT.md` (ERRATA ERR-1 th"
---
# PHYS-D30 — ERRATA 01 (dated corrections)

**Date:** 2026-11-24 · **Authority:** `standards/STANDARDS_ADDENDUM.md` §S4 and `standards/AUDIT_PROMPT.md` — corrections are issued as a dated errata installment; **the audited installment prose, plan files, and bibliography are not silently edited**. This document is authoritative: wherever an installment, continuity record, archive table, or bibliography entry contradicts an entry below, the entry below governs until a future dated revision pass. Source audit: `audit/PHYS-D30_AUDIT.md` (ERRATA ERR-1 through ERR-11).

**Reading convention.** "Original claim" quotes or locates the audited text. "Correction" gives the replacement value/formula/disposition with enough derivation or verification to check it. "Evidence" gives the epistemic level per the treatise's A–E scheme and source class. "Affected file" lists every file whose text must be read through this erratum.

---

## ERR-1 — MODERATE — Worked Example D30-WE-5 Thouless-energy conversion (factor of 10)

**Original claim.** `installments/PHYS-D30-Inst-05.md`, Worked Example D30-WE-5 (~lines 254–266): with `B_c = 0.5 mT`, `D = 0.05 m²/s`, the text computes `L_φ ≈ 2.9 μm`, `τ_φ ≈ 165 ps`, then states `E_T = ħD/L_φ² = 6.38 × 10⁻²⁵ J = 0.40 μeV` and `E_T/k_B = 4.6 mK ≪ T = 100 mK`. The same wrong values are repeated in the SESSION CONTINUITY RECORD (~lines 329–330).

**Correction.** Keep `L_φ` and `τ_φ`; correct only the energy conversion:

`L_φ² = h/(eB_c) = 8.271 × 10⁻¹² m²`, `L_φ = 2.876 μm`, `τ_φ = L_φ²/D = 1.654 × 10⁻¹⁰ s ≈ 165 ps`.

`E_T = ħD/L_φ² = (1.054571817 × 10⁻³⁴ J·s)(0.05 m²/s)/(8.271 × 10⁻¹² m²) = 6.375 × 10⁻²⁵ J`.

Converting with CODATA 2022 exact constants (`e`, `k_B`):

- `E_T/e = 6.375 × 10⁻²⁵ / 1.602176634 × 10⁻¹⁹ = 3.979 × 10⁻⁶ eV ≈ 3.98 μeV` (not 0.40 μeV).
- `E_T/k_B = 6.375 × 10⁻²⁵ / 1.380649 × 10⁻²³ = 0.04617 K ≈ 46 mK` (not 4.6 mK).

The qualitative conclusion survives but is marginal rather than strong: `E_T/k_B ≈ 46 mK < T = 100 mK` (ratio ≈0.46), so the sample is still in the diffusive/weak-localization regime with `L_φ < L`, but the thermal window is only about a factor of two larger than the Thouless scale — do **not** read the original `≪` as established.

**Derivation/verification.** Arithmetic recomputed from the installment's own `L_φ²`; formula `E_T = ħD/L²` is the standard diffusive Thouless scale (Level A formula; Level B for the illustrative device parameters).

**Evidence:** Level A for constants/conversion; Level B for the GaAs-2DEG parameter set and the order-unity `B_c ~ Φ_0/L_φ²` geometric prefactor.

**Affected files:** `installments/PHYS-D30-Inst-05.md` (WE-5 body and SESSION CONTINUITY RECORD equation summary). No later installment repeats the numeric value; `installments/PHYS-D30-Inst-09.md` §13.3/§13.5 archive entries for `E_Th = ħD/L²` are formula-only and remain correct.

---


![PHYS-D30 Nanophysics and Mesoscopic Physics: Particle-in-a-box E_n ∝ 1/L² (quantum dot)](assets/plots/quantum_dot.png) <!-- asset:PHYS-D30-quantum_dot.png -->
## ERR-2 — MODERATE — Worked Example D30-WE-7 doubly-clamped beam constant and propagated sensitivity

**Original claim.** `installments/PHYS-D30-Inst-07.md`, Worked Example D30-WE-7 (~lines 332–338) and SESSION CONTINUITY RECORD (~line 359): for a doubly-clamped Si beam (`L = 5 μm`, `w = 300 nm`, `t = 100 nm`, `ρ = 2330 kg/m³`, `E = 170 GPa`, `m_eff = 1.75 × 10⁻¹⁶ kg`) the text uses `β_1² = 9.87`, prints prefactor `6.28 × 10⁴ m⁻¹`, obtains `f_0 ≈ 155 MHz`, then `N_cyc ≈ 1.55 × 10⁸`, `σ_f/f_0 ≈ 8.0 × 10⁻⁹`, `Δm_min ≈ 2.8 × 10⁻²⁴ kg` (~1700 `m_H`).

**Correction.** Two independent errors are present: (i) `9.87 = π²` is the pinned–pinned fundamental constant, not the doubly-clamped one; (ii) even with `9.87` the printed prefactor is a factor of ten too large (`6.28 × 10³ m⁻¹`, giving `f_0 ≈ 15.5 MHz`). The correct doubly-clamped calculation is:

For a uniform doubly-clamped Euler–Bernoulli beam, `f_n = (β_n L)²/(2πL²) · √(EI/ρA)`. The fundamental root of `cos(βL)cosh(βL) = 1` is `β_1L = 4.7300408`, so `(β_1L)² = 22.3733`. With `I = wt³/12`, `A = wt`, `√(EI/ρA) = t√(E/12ρ) = 2.466 × 10⁻⁴ m²/s`:

`f_0 = [22.3733/(2π(5 × 10⁻⁶ m)²)] · (1 × 10⁻⁷ m) · 2466 m/s ≈ 3.51 × 10⁷ Hz ≈ 35 MHz`.

Equivalently, in the installment's notation, use `(β_1L)² = 22.37` (or `β_1² = 22.37/L²`) and prefactor `≈1.42 × 10⁴ m⁻¹` — the audit's "correct prefactor" is this value; the original `6.28 × 10⁴ m⁻¹` was wrong by ~4.4× from the correct boundary condition and by an additional factor of ten from the arithmetic slip relative to the pinned–pinned value.

Propagated values for `τ = 1 s`, `Q = 10⁴`:

- `N_cyc = f_0 τ ≈ 3.51 × 10⁷`.
- `σ_f/f_0 ≈ 1/(Q√N_cyc) ≈ 1/(10⁴ · √(3.51 × 10⁷)) ≈ 1.7 × 10⁻⁸`.
- `Δm_min = 2m_eff(σ_f/f_0) ≈ 2(1.75 × 10⁻¹⁶)(1.69 × 10⁻⁸) ≈ 5.9 × 10⁻²⁴ kg` (about `3.5 × 10³ m_H`; the original ~1700-`m_H` conversion is superseded).

The order-of-magnitude mass-sensitivity conclusion survives: the corrected `Δm_min` is worse by only ~2.1×, and a ~23-zeptogram lysozyme-scale mass still gives `Δf/f_0 ~ 6.6 × 10⁻⁸`, above the corrected `1.7 × 10⁻⁸` resolution at `τ = 1 s`.

**Derivation/verification.** Recomputed from Euler–Bernoulli beam theory; the doubly-clamped fundamental eigenvalue `β_1L = 4.730` is standard (Level A formula; Level B for the assumed `Q`, geometry, and noise model).

**Evidence:** Level A for beam eigenvalue and formula; Level B for `Q = 10⁴`, `m_eff = m/2`, and the thermomechanical noise model.

**Affected files:** `installments/PHYS-D30-Inst-07.md` (WE-7 body and SESSION CONTINUITY RECORD worked-example summary). `installments/PHYS-D30-Inst-09.md` archive tables contain only the general sensitivity relations (`Δm = 2m_eff Δf/f_0`, `σ_f/f_0 ~ 1/(Q√N_cyc)`), which remain correct.

---

## ERR-3 — MODERATE — Fock–Darwin spectrum missing radial factor and absolute angular momentum

**Original claim.** `installments/PHYS-D30-Inst-04.md` §5.4.2 (~line 216) gives

`E_{n,m} = ħΩ(n + m + 1) + (ħω_c/2)m`, `Ω = √(ω_0² + ω_c²/4)`, `ω_c = eB/m*`,

and repeats `E_{n,m} = ħΩ(n+m+1) + (ħω_c/2)m` in the SESSION CONTINUITY RECORD equation summary (~line 379). `installments/PHYS-D30-Inst-09.md` §13.3 equation index (~line 174) gives a related but still incomplete form `E_{n,m} = ħω_0(2n+|m|+1) + mħω_c/2`.

**Correction.** For a 2D isotropic parabolic dot `V(r) = ½m*ω_0²r²` in perpendicular field `B`, with radial quantum number `n_r = 0,1,2,…` and signed angular-momentum quantum number `m = 0,±1,±2,…`, the exact single-particle spectrum is

`E_{n_r,m} = ħΩ(2n_r + |m| + 1) + (ħω_c/2)m`,
`Ω = √(ω_0² + ω_c²/4)`, `ω_c = eB/m*`.

At `B = 0`, `Ω = ω_0` and `E = ħω_0(2n_r + |m| + 1)`; the shell index is `N = 2n_r + |m|`, with shell degeneracy `N+1`, reproducing the stated artificial-atom shell structure. The `|m|` is required because states `±m` are degenerate at `B = 0`; the factor of 2 on `n_r` is required by the 2D radial oscillator algebra. The `(ħω_c/2)m` term is the orbital (not Zeeman) effect; if `m` is defined for the electron charge convention `ω_c = eB/m*`, the sign of the linear term follows that convention and should be stated explicitly.

**Derivation/verification.** Standard Fock–Darwin solution of the 2D harmonic oscillator in a perpendicular magnetic field (Level A). The `B = 0` reduction was checked against the `(n_r,m)` degeneracy count `N+1`.

**Evidence:** Level A for the spectrum; Level B for the device-context discussion in §5.4.2.

**Affected files:** `installments/PHYS-D30-Inst-04.md` (§5.4.2 body and SESSION CONTINUITY RECORD equation summary); `installments/PHYS-D30-Inst-09.md` (§13.3 equation index entry — replace `ħω_0(2n+|m|+1)` by `ħΩ(2n_r+|m|+1)` and adopt the `n_r,m` convention). `installments/PHYS-D30-Inst-09.md` §13.2 glossary already names the Fock–Darwin spectrum without printing the erroneous formula.

---

## ERR-4 — MODERATE — Fano factor confused with the partition-noise numerator

**Original claims.** `installments/PHYS-D30-Inst-04.md` §5.2.4 (~line 138) writes the correct definition `F = Σ_n T_n(1 − T_n) / Σ_n T_n` but then says "at the step midpoints `F ≈ 1/4` for a single spin-degenerate channel." `installments/PHYS-D30-Inst-05.md` §7.1.3 (~line 212) says partitioned streams exhibit suppressed shot noise `F = T(1−T)` reaching `F = 1/4` at `T = 1/2` ("Poissonian maximum for a single channel"). The Inst-05 SESSION CONTINUITY RECORD (~line 321) repeats `F = T(1−T), max 1/4 at T=1/2`.

**Correction.** The Fano factor is the normalized ratio

`F = Σ_n T_n(1 − T_n) / Σ_n T_n`,

so for one spin-degenerate channel at transmission `T` (equivalently two identical spin channels with transmission `T`), `F = 1 − T`. Therefore:

- At `T = 1/2`, `F = 1/2`, not `1/4`.
- `T(1 − T) = 1/4` is only the unnormalized partition-noise numerator for that channel; it is not the Fano factor.
- The Poissonian limit is `F → 1` as `T ≪ 1` (uncorrelated rare transmission), while `F → 0` as `T → 1`. The maximum possible value of the normalized single-channel Fano factor is therefore approached in the tunnel limit, not at `T = 1/2`.

For a QPC step midpoint where one channel is near `T = 1/2` and the remaining channels are essentially fully transmitting or fully reflecting, use the full sum; do not quote `1/4` as `F`.

**Derivation/verification.** Direct substitution into the Landauer–Büttiker shot-noise formula `S_I = 2eIF` (Level A). The distinction between numerator `T(1−T)` and normalized `F` is algebraic, not model-dependent.

**Evidence:** Level A for the formula and the `T = 1/2` evaluation.

**Affected files:** `installments/PHYS-D30-Inst-04.md` (§5.2.4 and SESSION CONTINUITY RECORD equation summary); `installments/PHYS-D30-Inst-05.md` (§7.1.3 and SESSION CONTINUITY RECORD equation summary). `installments/PHYS-D30-Inst-09.md` §13.3 already gives the correct normalized formula `F = ΣT_n(1−T_n)/ΣT_n`; no archive change is required beyond reading the prose through this erratum.

---

## ERR-5 — MODERATE — Cross-domain boundary-label errata in Inst-08 (D29/D49 and sequencing/stochastic labels)

**Original claims.** `installments/PHYS-D30-Inst-08.md` contains multiple inconsistent boundary labels:

- §11.3.2 (~line 73): nanopore sequencing pipelines are called "D38/D49 territory."
- §11.5.1 (~line 97): "Classical chaos theory (D29)" and "the general theory of dynamical systems stays in D29."
- §11.5.2 (~line 101): "Generic stochastic modeling (D06/D07)."
- §11.6.1 boundary table (~lines 118, 122): "Nanopore sequencing, bioinformatics | D38/D49" and "Classical chaos, nonlinear dynamics | D29."
- Figure D30-14 caption (~line 136): middle ring lists "D29 nonlinear dynamics."
- SESSION CONTINUITY RECORD (~line 258): "D29 (classical chaos, nonlinear dynamics); D49 (bioinformatics, sequencing pipelines)."

**Correction.** Per `plan/RECONNAISSANCE.md` §6 and the ratified blueprint, the authoritative homes are:

- Formal chaos theory, classical nonlinear dynamics, KAM/attractors, and general dynamical-systems theory → **D49** (Nonlinear Dynamics & Chaos Theory). **D29 is Superconductivity & Superfluidity**, not chaos.
- Nanopore sequencing applications and bioinformatics pipelines → **D38/D40/D43** as assigned by the audit (biophysics/medical/applied boundaries). D49 is not the sequencing home.
- Generic stochastic modeling (Langevin/Fokker–Planck classical noise) → the unqualified "D06/D07" pair is withdrawn. If a boundary label is retained, use **D07** for nonequilibrium statistical mechanics/stochastic processes, with **D42** reserved for computational implementation; D06 is not independently justified for generic stochastic modeling.

`installments/PHYS-D30-Inst-09.md` §13.9 already carries the corrected archive mapping (`Formal chaos theory, KAM, attractors | D49`; `Superconductivity fundamentals | D29`). This erratum extends that correction to every Inst-08 instance listed above, including Figure D30-14 and the continuity record.

**Derivation/verification.** Checked against `plan/RECONNAISSANCE.md` §6 domain assignments and the Inst-09 §13.9 authoritative-home table (Level A for the boundary convention; Level B for application-specific routing).

**Evidence:** Level A for the D29/D49 domain identities; Level B for the sequencing/stochastic routing where multiple adjacent domains share the topic.

**Affected files:** `installments/PHYS-D30-Inst-08.md` (§11.3.2, §11.5.1, §11.5.2, §11.6.1, Figure D30-14 caption, SESSION CONTINUITY RECORD). `installments/PHYS-D30-Inst-09.md` §13.9 is verified correct and requires no silent edit.

---

## ERR-6 — MODERATE — Part-3 depth decision: formal waiver recorded

**Original situation.** Part 3 was allocated 8,500 words but delivered approximately 4,500 words of prose (about −59% of allocation). The deficit was flagged repeatedly in continuity records (Inst-03 through Inst-09). Audit coverage found all planned Part-3 leaf topics present, with deeper conceptual treatment re-treated in Parts 6–7.

**Decision.** **Formal waiver — accept Part 3 at condensed depth.** Rationale: (i) every planned leaf topic in §§3.1–3.6 is covered; (ii) the missing depth is conceptual/derivational rather than topical, and the same frameworks are developed at greater depth in Parts 6–7; (iii) total treatise length remains within the corpus target tolerance; (iv) silently padding Part 3 would violate the no-silent-padding principle. No separate Part-3 expansion installment is scheduled by this erratum.

If corpus policy later requires strict allocation parity, a future optional expansion installment of roughly +5,000 words may be commissioned as a separate dated installment; it is not a condition of the current audit disposition.

**Evidence:** Level B scheduling/documentation decision; coverage assessment from `audit/PHYS-D30_AUDIT.md` §E.

**Affected files:** `00_metadata.json` (known-limitations wording updated); this erratum is the controlling decision record. No installment prose is changed.

---

## ERR-7 — MINOR — STM/tunneling decay constant `κ` needs an effective-mass qualifier

**Original claim.** `installments/PHYS-D30-Inst-04.md` §5.3.2 (~line 170) writes `κ = √(2m*φ)/ħ` and then says "`κ ≈ 0.1 Å⁻¹` for typical `φ ~ 1–5 eV` barriers" without stating the effective mass.

**Correction.** `κ` is mass-dependent: `κ = √(2m*φ)/ħ`. For GaAs-like semiconductor barriers with `m* ≈ 0.067m_e` and `φ ≈ 1–5 eV`, `κ ≈ 0.13–0.30 Å⁻¹` (often rounded to ~0.1–0.3 Å⁻¹). For free-electron/vacuum/molecular barriers (`m* ≈ m_e`), the same formula gives `κ ≈ 0.5–1.2 Å⁻¹`; e.g. `φ ≈ 4 eV` gives `κ ≈ 1.0 Å⁻¹ = 10 nm⁻¹`, consistent with the STM value already stated in `installments/PHYS-D30-Inst-02.md` §2.6.1 and `installments/PHYS-D30-Inst-05.md` continuity record.

**Derivation/verification.** Evaluated `√(2m*φ)/ħ` for `m* = 0.067m_e` and `m* = m_e` over `φ = 1–5 eV` (Level A formula/arithmetic; Level B for the "typical barrier" ranges).

**Evidence:** Level A for the formula and numerical evaluation; Level B for representative barrier heights/masses.

**Affected files:** `installments/PHYS-D30-Inst-04.md` (§5.3.2). `installments/PHYS-D30-Inst-02.md` §2.6.1 and `installments/PHYS-D30-Inst-05.md` continuity record already use the free-electron/vacuum scale and remain correct.

---

## ERR-8 — MINOR — Molecular decay-constant ranges harmonized (`κ` vs `β` and backbone dependence)

**Original claims.** The treatise uses two related but not identical decay constants with inconsistent ranges:

- `installments/PHYS-D30-Inst-02.md` §3.5 (~line 150): `T ∝ e^{−2κd}` with `κ ~ 1–3 nm⁻¹` (i.e. `κ ≈ 0.1–0.3 Å⁻¹` amplitude decay, or `β = 2κ ≈ 0.2–0.6 Å⁻¹` conductance decay).
- `installments/PHYS-D30-Inst-06.md` §7.6.1 (~line 91): `G(L) = G_0 e^{−βL}` with `β ~ 0.5–1.2 Å⁻¹` saturated and `β ~ 0.1–0.4 Å⁻¹` conjugated.
- `installments/PHYS-D30-Inst-07.md` §9.2.1 (~line 59): `β ~ 0.1 Å⁻¹` conjugated to `β ~ 0.3–0.5 Å⁻¹` saturated.
- `installments/PHYS-D30-Inst-09.md` §13.2 glossary (~line 122): `β` "~0.1 Å⁻¹ conjugated, ~1 Å⁻¹ saturated."

**Correction.** Do not force a single universal number; harmonize notation and quote backbone-dependent ranges. For conductance decay written as `G(L) ∝ e^{−βL}`:

- conjugated `π` systems: `β ≈ 0.1–0.4 Å⁻¹`;
- saturated alkyl chains: `β ≈ 0.3–1.2 Å⁻¹`;
- all values are Level B and depend on backbone, anchor chemistry, electrode material, energy alignment, and measurement method.

For the WKB transmission form `T ∝ e^{−2κd}`, `κ` is the amplitude/decay wavevector and `β = 2κ`; Inst-02's `κ ~ 1–3 nm⁻¹` therefore corresponds to `β ~ 0.2–0.6 Å⁻¹`, overlapping the lower/mid part of the ranges above rather than contradicting them. Inst-09's "~1 Å⁻¹ saturated" should be read as a rounded representative value inside the `0.3–1.2 Å⁻¹` saturated range.

**Derivation/verification.** Unit conversion `1 nm⁻¹ = 0.1 Å⁻¹`; `β = 2κ` for `G ∝ T ∝ e^{−2κL}`. The spread is real in the molecular-junction literature and is flagged explicitly rather than silently averaged.

**Evidence:** Level B for all quoted ranges (molecule/contact/method dependent); Level A for the `β = 2κ` WKB relation.

**Affected files:** `installments/PHYS-D30-Inst-02.md` (§3.5), `installments/PHYS-D30-Inst-06.md` (§7.6.1), `installments/PHYS-D30-Inst-07.md` (§9.2.1), `installments/PHYS-D30-Inst-09.md` (§13.2 glossary entry — read "~1 Å⁻¹ saturated" through this erratum's range).

---

## ERR-9 — MINOR — Historical coverage supplement: quantum Hall discovery and Laughlin theory

**Original gap.** The Part-2 historical narrative moves from early semiconductor/mesoscopic foundations to the 1985 Aharonov–Bohm experiments and 1988 QPC quantization without naming the 1980 integer quantum Hall discovery or Laughlin's 1983 theory, despite later use of QHE metrology and edge-transport physics (§8.3, §9.4, §10.4).

**Correction / adopted supplement.** Insert the following dated coverage note into the Part-2 historical narrative (recommended anchor: `installments/PHYS-D30-Inst-01.md` §2.4, immediately before or after the Landauer/Büttiker–AB–single-electron framing):

> In 1980, von Klitzing, Dorda, and Pepper discovered the integer quantum Hall effect in Si MOSFETs, showing Hall resistance quantized as `R_H = R_K/ν` with `R_K = h/e²` and launching resistance metrology; Laughlin's 1983 theory explained the fractional quantum Hall effect as an incompressible quantum fluid with fractionally charged excitations. These results precede the 1985 AB experiments and 1988 QPC quantization and supply the edge-state/metrology context used later in the treatise.

When this note is promoted into installment prose at the next revision pass, add bibliography keys for the primary records (recommended: B85 = von Klitzing, Dorda & Pepper, *Phys. Rev. Lett.* 45, 494–497 (1980); B86 = Laughlin, *Phys. Rev. Lett.* 50, 1395–1398 (1983)). Until those keys are added, this erratum entry is the controlling historical citation.

**Derivation/verification.** Canonical historical record; dates and journal references are Level A. The fractional-QHE theory is included because the treatise later treats QHE metrology and edge transport.

**Evidence:** Level A for the historical facts and primary references.

**Affected files:** `installments/PHYS-D30-Inst-01.md` and/or `installments/PHYS-D30-Inst-02.md` (Part-2 history); `installments/PHYS-D30-Inst-09.md` §13.6/§13.8 may cross-reference the supplement at next revision.

---

## ERR-10 — MINOR — Bibliography author typo and propagated spellings

**Original claims.** `plan/BIBLIOGRAPHY.md` entry 19 (~line 25) reads "Binning, G.; Quate, C. F.; Gerber, Ch." The same misspelling propagates to `installments/PHYS-D30-Inst-02.md` (~line 22 header and ~line 68 §2.6.2), `installments/PHYS-D30-Inst-09.md` (~line 375 landmark-experiments table), and `00_metadata.json` (~line 479 experiments list, "Binning-Quate-Gerber AFM 1986").

**Correction.** The AFM inventors are **Binnig**, Quate, and Gerber. Correct spelling everywhere:

- `plan/BIBLIOGRAPHY.md` entry 19: "Binnig, G.; Quate, C. F.; Gerber, Ch."
- Inst-02 header and §2.6.2: "Binnig–Quate–Gerber" / "Binnig, Quate, and Gerber."
- Inst-09 landmark table: "Binnig, Quate & Gerber 1986."
- `00_metadata.json` experiments: "Binnig-Quate-Gerber AFM 1986."

Audit also recommends a mechanical volume/page recheck of all 84 bibliography entries at the next revision; entry B20 pages 524–527 were verified correct. This erratum records the confirmed typo and the recommendation; it does not claim that the full recheck has been performed.

**Derivation/verification.** Author spelling is a bibliographic fact (Level A); the propagated instances were found by a domain-wide `Binning|Binnig` search during errata preparation.

**Evidence:** Level A for the corrected name; Level B pending for the recommended full volume/page recheck.

**Affected files:** `plan/BIBLIOGRAPHY.md`, `installments/PHYS-D30-Inst-02.md`, `installments/PHYS-D30-Inst-09.md`, `00_metadata.json`. The metadata experiments entry is corrected in this pass because metadata is being updated anyway; all other instances remain governed by this dated note.

---

## ERR-11 — MINOR — Optional coverage additions adopted as dated supplements

**Original gaps.** (i) Graphene is discussed through tight-binding Dirac dispersion and as the parent of carbon nanotubes, but is not named as a low-dimensional transport platform in §7.7; (ii) §10.9.4 surveys lithography/self-assembly/bottom-up synthesis but does not name nanoimprint lithography.

**Correction / adopted supplements.**

1. **Graphene (low-dimensional coverage).** Add the following naming sentence to the low-dimensional nanostructures discussion (recommended anchor: `installments/PHYS-D30-Inst-06.md` §7.7.3 or the end of §7.7.2): "Graphene — a single honeycomb layer of carbon — is the limiting 2D Dirac material: its tight-binding bands are linear near the K/K′ points, its carriers behave as massless Dirac fermions with Klein tunneling and pseudospin, and it exhibits the anomalous integer quantum Hall effect with half-integer-shifted plateaus (spin/valley degeneracy accounted); detailed band theory remains boundary D27, while mesoscopic transport/interference manifestations are D30." Evidence: Level A for established graphene physics; Level B for device-specific transport claims. When promoted to prose, add a verified graphene bibliography key (e.g., a standard review such as Castro Neto et al. 2009 or Peres review) as B87+.

2. **Nanoimprint lithography (fabrication limits).** Add the following clause to `installments/PHYS-D30-Inst-07.md` §10.9.4: "Nanoimprint lithography — mechanical pattern transfer from a mold into resist — provides a high-throughput, sub-10 nm-capable patterning route complementary to e-beam/EUV and self-assembly, limited by residual layer, template wear, and registration; process engineering remains D43." Evidence: Level B; cite [D30-B42] for the lithography/fabrication survey context.

**Derivation/verification.** Coverage check against audit §C/C2/C3; the graphene statement is restricted to established results already implicit in the treatise's tight-binding/Dirac discussion.

**Evidence:** Level A for graphene's established Dirac/QHE physics; Level B for nanoimprint as a representative fabrication route.

**Affected files:** `installments/PHYS-D30-Inst-06.md` (§7.7), `installments/PHYS-D30-Inst-07.md` (§10.9.4); `installments/PHYS-D30-Inst-08.md` §11.3 boundary table already routes fabrication process engineering to D43 and requires no change.

---

## Documented deviations affirmed (non-errata)

- **Part-3 depth deficit:** formally waived under ERR-6; coverage complete, depth re-treated in Parts 6–7.
- **Glossary size:** Part 13 delivers ~100 core glossary terms versus ~280 TOC-projected terms. This remains a documented deviation, not an error; the archive is a retrieval aid and cross-references the derivations.
- **Bibliography breadth:** 84 keys remain intentionally broad; audit found no fabricated references, and the recommended volume/page recheck is recorded under ERR-10.
- **Inst-09 self-correction:** §13.9 already corrected the primary D29→D49 chaos label; ERR-5 extends the correction to the remaining Inst-08 instances.

**Errata status:** ERR-1 through ERR-11 are dispositioned above. Treatise status remains `audited_with_flags`; this errata installment records that corrections have been applied and the treatise is ready for independent re-audit. No claim of re-audit is made here.
