---
title: "PHYS-D41 — ERRATA-01 (dated correction notes)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Authority:** `audit/PHYS-D41_AUDIT.md` §E findings register and §F recommended corrections (ERRATA items 1–9; findings E-1–E-12)."
protocol: "per `standards/STANDARDS_ADDENDUM.md` S4, corrections to audited content are applied as dated correction notes — **no installment prose has been silently rewritten**. Each item below gives: original claim + location → correct value with derivation/verification → evidence level → affected file(s). Items marked \"PROSE UNCHANGED\" mean the correct value is recorded here and in metadata; the installment text stands as audited and should be cleaned at the next authorized revision pass."
---
# PHYS-D41 — ERRATA-01 (dated correction notes)

**Date:** 2026-11-24 · **Authority:** `audit/PHYS-D41_AUDIT.md` §E findings register and §F recommended corrections (ERRATA items 1–9; findings E-1–E-12).
**Protocol:** per `standards/STANDARDS_ADDENDUM.md` S4, corrections to audited content are applied as dated correction notes — **no installment prose has been silently rewritten**. Each item below gives: original claim + location → correct value with derivation/verification → evidence level → affected file(s). Items marked "PROSE UNCHANGED" mean the correct value is recorded here and in metadata; the installment text stands as audited and should be cleaned at the next authorized revision pass.

---

## ERRATA-01.1 — E-2 (MAJOR): uranium fission cross-section mislabel in Inst-15 reference archive

**Original claim / location:**
- `installments/PHYS-D41-Inst-15.md` §13.2 equation index (line ~92): `ε(He-3) = 1 − e^(−nσL); σ(²³⁴U fission) = 585 b` — attributes the 585 b value to ²³⁴U fission.
- `installments/PHYS-D41-Inst-15.md` §13.5 detector conventions (line ~174): `²³⁵U thermal fission 585 b, ²³⁸U 2.7 b` — the ²³⁸U figure is ambiguous: 2.7 b is the thermal **capture** cross section σ_γ, not fission.

**Correct values (verified against standard nuclear data, ENDF/B-VIII.0-class / NNDC):**
- σ_f(²³⁵U, thermal, E_n ≈ 0.0253 eV) ≈ **584–585 b** — the value quoted is correct but belongs to ²³⁵U.
- σ_f(²³⁴U, thermal) ≈ **0.28 b** (ENDF-class value; quoted for completeness — verify against ENDF/B-VIII.0 before any future reuse; the treatise does not otherwise use ²³⁴U).
- ²³⁸U: thermal σ_f ≈ **0** (fission is threshold-suppressed); the fast-fission threshold is ≈ **1.4 MeV** (σ_f onset ~1.1–1.4 MeV depending on definition/tabulation — ENDF fission threshold ≈ 1.1 MeV, commonly quoted fast-fission threshold 1.4 MeV; flag Level B pending exact ENDF lookup). The quoted **2.7 b** is σ_γ(²³⁸U, thermal) ≈ 2.68 b — radiative capture, which is why ²³⁸U is a fertile/fissionable *parent* (²³⁸U(n,γ)²³⁹U → ²³⁹Pu) rather than a thermal fissile fuel.

**Derivation/verification:** 585 b is the canonical thermal fission cross section of ²³⁵U (e.g., σ_f,th = 584.3 b in ENDF/B-VIII.0); ²³⁸U has a sub-barrier fission threshold and its thermal cross section is dominated by capture (2.7 b). No calculation is needed — this is reference-archive nuclear data that must be exact.

**Evidence level:** Level A nuclear data (ENDF/NNDC standard values); the ~1.4 MeV threshold figure is Level B pending an exact ENDF/B-VIII.0 retrieval.

**Affected files:** `installments/PHYS-D41-Inst-15.md` (§13.2 row; §13.5 sentence). **PROSE UNCHANGED** — this erratum is the correction of record; recommended future edit: §13.2 row should read `σ_f(²³⁵U, thermal) = 585 b` and §13.5 should read `²³⁵U σ_f = 585 b; ²³⁸U σ_γ = 2.7 b (thermal capture; σ_f ≈ 0 below ~1.4 MeV threshold)`.

---


![PHYS-D41 Experimental Physics: Photon counts per 50 ms bin (Poisson λ=8)](assets/plots/photon_stats.png) <!-- asset:PHYS-D41-photon_stats.png -->
## ERRATA-01.2 — E-1 (MODERATE): impossible paralyzable deadtime solution in Inst-02 Worked Example 3.1

**Original claim / location:** `installments/PHYS-D41-Inst-02.md` §3.3, Worked Example 3.1, *Cross-check* paragraph (line ~214): "for r_obs·τ = 0.5 the paralyzable solution gives r_true ≈ 3.4×10³ s⁻¹ (Level C, numerical root)."

**Why the claim is impossible:** For the paralyzable model r_obs = r_true·exp(−r_true·τ), the observable rate has a maximum at r_true = 1/τ, giving r_obs,max = 1/(e·τ). With τ = 250 μs = 2.50×10⁻⁴ s:

r_obs,max = 1/(e·τ) = 1/(2.71828 × 2.50×10⁻⁴ s) = **1.47×10³ s⁻¹** < r_obs = 2.0×10³ s⁻¹.

No real r_true satisfies r_obs = r_true·e^(−r_true·τ) — the equation has no solution (direct check: r_true = 3.4×10³ gives r_obs = 3400·e^(−0.85) ≈ 1.45×10³ s⁻¹ ≠ 2.0×10³; the true maximum 1.47×10³ occurs at r_true = 1/τ = 4.0×10³ s⁻¹). The correct conclusion — already reached properly in Inst-04 §4.11 Worked Example 4.4 — is that the paralyzable model is **ruled out** by the observation, which is exactly how the two deadtime models are discriminated: r_obs exceeding 1/(eτ) proves non-paralyzable behavior.

**Corrected cross-check text (per audit §F.1, for use at next revision):** "r_obs = 2.0×10³ s⁻¹ exceeds the paralyzable model's maximum observable rate 1/(eτ) ≈ 1.47×10³ s⁻¹, so the paralyzable model is ruled out — the two models are discriminated by whether r_obs exceeds 1/(eτ), as worked in Inst-04 §4.11."

**Evidence level:** Level A mathematics. The primary non-paralyzable result (r_true = 4.00×10³ s⁻¹, dead fraction 0.50) is unaffected and verified.

**Affected files:** `installments/PHYS-D41-Inst-02.md` (§3.3 Ex 3.1); cross-reference `installments/PHYS-D41-Inst-04.md` §4.11 Ex 4.4 (correct, unchanged). **PROSE UNCHANGED.**

---

## ERRATA-01.3 — E-3 (MODERATE): garbled editing remnant in Inst-07 Worked Example 7.1(d)

**Original claim / location:** `installments/PHYS-D41-Inst-07.md` §6.7, Worked Example 7.1(d) (line ~177): the sentence begins "(Garwood/exact construction) gives approximately [8.9/3600, 15.8/3600]·... i.e., [2.47×10⁻³·... — evaluated via the same chi-square limits..." — a corrupted fragment whose intermediate values (2.47×10⁻³ lower edge etc.) are wrong.

**Correct values:** The Garwood/exact 95% interval for N = 8 counts in T = 3600 s is

[0.5·χ²_{0.025,2N}/T, 0.5·χ²_{0.975,2(N+1)}/T] = [0.5×6.91/3600, 0.5×31.53/3600] = **[9.6×10⁻⁴, 4.38×10⁻³] s⁻¹** — the value stated later in the same paragraph and confirmed by the audit.

**Correction:** delete the remnant text between "gives approximately" and "— evaluated via the same chi-square limits" (audit §F.3). The final stated interval [9.6×10⁻⁴, 4.38×10⁻³] s⁻¹ is correct and stands.

**Evidence level:** Level A mathematics (chi-square Poisson interval identity; χ²₁₆,₀.₀₂₅ = 6.91, χ²₁₈,₀.₉₇₅ = 31.53 standard table values).

**Affected files:** `installments/PHYS-D41-Inst-07.md` (§6.7 Ex 7.1(d)). **PROSE UNCHANGED** — flagged for cleanup at next authorized revision; the erratum records that the remnant is erroneous and the correct interval.

---

## ERRATA-01.4 — E-4 (MINOR): HPGe/NaI misattribution in Inst-11 Worked Example 9.1

**Original claim / location:** `installments/PHYS-D41-Inst-11.md` §9.1, Worked Example 9.1 closing parenthetical (line ~91): "(the 1.6% floor vs ~6% real for HPGe: nonuniform light collection and PMT gain spread dominate the remainder)".

**Correct attribution:** the 1.6%-floor-vs-~6%-real figures are the **NaI(Tl) / scintillator** photostatistics comparison (NaI(Tl) 1 MeV → N_pe ≈ 4×10³ → σ_stat ≈ 1.6% floor vs ~6% real resolution). HPGe class resolution is ~0.1–0.2% FWHM (correctly stated in §9.2 of the same installment) and has no optical/PMT stage. The parenthetical should read "for NaI(Tl)" (or "for scintillators").

**Evidence level:** Level B typical-class figures; arithmetic verified in audit §A.2 (FWHM ≈ 10.2% at 140.5 keV PASS).

**Affected files:** `installments/PHYS-D41-Inst-11.md` (§9.1 Ex 9.1). **PROSE UNCHANGED** — correction recorded here; recommended edit per audit §F.4.

---

## ERRATA-01.5 — E-5 (MINOR): α-particle uniform-deposition idealization, Inst-05 Ex 5.1

**Original claim / location:** `installments/PHYS-D41-Inst-05.md` §5.4, Worked Example 5.1: a 5.5 MeV α is treated as depositing its full energy uniformly through a 300 µm Si detector.

**Issue:** the α range in silicon is ≈ 20–30 µm (Bragg-curve deposition, §5.3 of the same installment), far less than 300 µm; the uniform-deposition idealization is physically loose. All quoted numbers are internally consistent and the example is honestly flagged Level B.

**Disposition:** documented; optional one-clause caveat ("α range ≪ detector thickness; deposition follows the Bragg curve — uniform-deposition idealization") recommended for next revision. **PROSE UNCHANGED.** Evidence level: Level B (flagged).

---

## ERRATA-01.6 — E-6 / plan entry 24: B24 waiver now marked in plan/BIBLIOGRAPHY.md

**Original issue:** Inst-15 §15.2 stated "the bibliography entry is marked WAIVED" but `plan/BIBLIOGRAPHY.md` entry 24 carried only "verify exact pagination at drafting" — a documentation inconsistency.

**Resolution applied 2026-11-24:** entry 24 in `plan/BIBLIOGRAPHY.md` now carries an explicit "**WAIVED — pagination unverifiable**" mark citing the audit-approved waiver (NIM A 273 (1988) Lutz-era papers confirmed at other pages; pp. 511–516 unconfirmable; never cited; era anchored via B33/B34/B36). Alternative disposition per audit §D — substitute Richter & Lutz, MIDEM 1999 — remains available but is not required; the WAIVED mark is now consistent across §15.2, §15.3, and the plan file. **RESOLVED.**

---

## ERRATA-01.7 — E-7 (MINOR): B4/B5 never cited by key

**Original issue:** Galileo, *Discorsi* (B4) and Newton, *Opticks* (B5) are discussed by name (Part-2 history headers/source lists; Inst-15 §15.1 timeline and §15.1 registry line naming "Galileo [B4], Newton [B5]") but carry no in-text [D41-B4]/[D41-B5] key.

**Disposition:** MINOR bibliographic completeness gap. Audit §F.6 recommends one-word key additions at the Galileo/Opticks mentions (Inst-01/Inst-02 Part-2 text and/or Inst-15 §15.1 timeline). Because this requires prose edits, it is recorded here as a pending one-word correction rather than applied silently. B4/B5 remain registered, verified entries. **PENDING — documented, no prose change.**

---

## ERRATA-01.8 — E-8 (MINOR): ambiguous pulse notation, Inst-08 §7.4

**Original claim / location:** `installments/PHYS-D41-Inst-08.md` §7.4 inline check (and echoed in `00_metadata.json` equations): "Q≈0.168 pC ≈3.4 mV·μs on 50 Ω" — "mV·μs" reads as an area; the value is self-consistent only for a ~ns-scale PMT pulse (Q·R = 8.4×10⁻¹² V·s across ~1 ns → ~8.4 mV, order-consistent).

**Disposition:** wording/rounding touch-up recommended ("~mV-scale pulse on 50 Ω for ns-scale PMT pulses"). No numerical error. **PROSE UNCHANGED** — same ambiguity retained in the metadata equations string; noted for the next revision pass.

---

## ERRATA-01.9 — E-10 (MINOR): effective-bits rounding, Inst-04 Ex 5.1

**Original claim / location:** `installments/PHYS-D41-Inst-04.md` §5.2, Worked Example 5.1: "effective bits ≈ 18.6" (113.0 dB in-band SNR).

**Correct value:** 113.0 dB / 6.02 dB-per-bit ≈ **18.8 bits**. Trivial rounding slip; all other arithmetic verified. **PROSE UNCHANGED** — recorded here.

---

## ERRATA-01.10 — E-9 / E-11 / E-12 (MINOR cluster): documented compressions and counts

- **E-9 — Glossary compression:** Inst-15 §13.1 glossary is ~110 grouped terms vs ~300 planned. Documented compression (Parts 13–15 executed compressed per Inst-13/14/15 headers and metadata `target_revision_note`). Part 3 §§3.1–3.10 remains the definitional authority; loss is lookup convenience, not content. **No change required; recorded.**
- **E-11 — Word count:** 106,218 words vs MASTER_DIRECTIVE 100k maximum — ~6% over ceiling. Overage documented since Inst-13/14 and in metadata; corpus-level index should carry the note. **Recorded in metadata; no change.**
- **E-12 — Residual named-uncited register:** Inst-15 §15.3 ~15 categories adjudicated WAIVED for this stage by the audit (§D); B80+ additions recommended for a future bibliography-maintenance pass (priority: Lounasmaa *Cryogenics*; Wilkinson et al. 2016 FAIR arXiv:1611.07686; ISO/IEC 17025:2017; IEC 62244; ASTM E595; one LHC/HL-LHC DAQ TDR; NIST-4/BIPM Kibble papers). **Disposition recorded; no change.**

---

## ERRATA-01.11 — Summary of dispositions

| Finding | Severity | Disposition |
|---|---|---|
| E-1 deadtime impossibility (Inst-02 Ex 3.1) | MODERATE | Corrected value + derivation recorded; prose unchanged |
| E-2 uranium cross-section mislabel (Inst-15 §13.2/§13.5) | **MAJOR** | Correct cross-sections recorded with verification basis; prose unchanged |
| E-3 Garwood remnant (Inst-07 Ex 7.1(d)) | MODERATE | Correct interval recorded; deletion flagged for revision |
| E-4 HPGe/NaI misattribution (Inst-11 Ex 9.1) | MINOR | Correct attribution recorded; prose unchanged |
| E-5 α idealization (Inst-05 Ex 5.1) | MINOR | Documented; optional caveat deferred |
| E-6 / B24 waiver mark | MINOR | **RESOLVED** — plan/BIBLIOGRAPHY.md entry 24 marked WAIVED |
| E-7 B4/B5 uncited | MINOR | Pending one-word key additions; documented |
| E-8 mV·μs notation (Inst-08 §7.4) | MINOR | Documented; touch-up deferred |
| E-9 glossary ~110/~300 | MODERATE→borderline MINOR | Documented compression; no change |
| E-10 18.6→18.8 bits (Inst-04 Ex 5.1) | MINOR | Recorded; prose unchanged |
| E-11 106k vs 100k ceiling | MINOR | Documented; corpus-index note |
| E-12 §15.3 register | MINOR | WAIVED by audit; B80+ backlog recorded |

**Status after this errata:** all audit findings E-1–E-12 have dated correction notes of record; `status` remains `audited_with_flags` pending re-audit. Per audit §G, the treatise qualifies for `complete_audited` once the audit confirms these corrections (ERRATA items 1–4 were the gating fixes; all are now documented).
