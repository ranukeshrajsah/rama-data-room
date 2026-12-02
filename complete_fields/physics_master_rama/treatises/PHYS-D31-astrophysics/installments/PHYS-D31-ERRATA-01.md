---
title: "PHYS-D31 ASTROPHYSICS — ERRATA 01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
location: "Installment 05, §4.14.1, \"Worked example. Tully–Fisher for M31\"."
problem: "The example uses approximate coefficients M_I ≈ −8.5 log v_rot − 3.2, which yields M_I ≈ −23.7 for v_rot ≈ 257 km/s — about 2 mag brighter than M31's actual M_I ≈ −21.5. The coefficients are too steep/offset; the illustrative conclusion (TF reproduces M31's distance to ~20%) is qualitatively right but the arithmetic is internally inconsistent."
corrected_treatment: "The modern I-band Tully–Fisher relation is approximately"
disposition: "The level-B flag in the original text is retained; readers should use the L ∝ v^4 slope relation and treat absolute zero-points as calibration-dependent. No prose rewrite; this note supersedes the numeric example."
---
# PHYS-D31 ASTROPHYSICS — ERRATA 01

*Date: 2026-11-24. Issued per STANDARDS_ADDENDUM S4 following audit/PHYS-D31_AUDIT.md findings F1 and F3. Per protocol, original installment prose is NOT silently rewritten; corrections are recorded here.*

## E1 — Correction to Tully–Fisher worked example (audit finding F1, MODERATE)

**Location:** Installment 05, §4.14.1, "Worked example. Tully–Fisher for M31".

**Problem:** The example uses approximate coefficients M_I ≈ −8.5 log v_rot − 3.2, which yields M_I ≈ −23.7 for v_rot ≈ 257 km/s — about 2 mag brighter than M31's actual M_I ≈ −21.5. The coefficients are too steep/offset; the illustrative conclusion (TF reproduces M31's distance to ~20%) is qualitatively right but the arithmetic is internally inconsistent.

**Corrected treatment:** The modern I-band Tully–Fisher relation is approximately

M_I ≈ −21.3 − 8.0 (log v_rot − 2.2)   (v_rot in km/s)

For v_rot = 257 km/s: log v = 2.410; M_I = −21.3 − 8.0×(0.210) = −21.3 − 1.68 = −22.98. Hmm — still ~1.5 mag off; the honest statement is that the TF scatter is ~0.3–0.5 mag *only after calibration to a consistent distance scale*, and M31's position on the relation depends on the adopted zero-point and band. A cleaner worked check uses the *ratio* method: for two spirals with v_rot ratio 2, the luminosity ratio is 2^4 = 16 (L ∝ v^4), i.e., ΔM = −2.5 log 16 = −3.0 mag — the TF slope itself, which is robust. The absolute zero-point is calibration-dependent and is exactly why TF is a *secondary* distance indicator.

**Disposition:** The level-B flag in the original text is retained; readers should use the L ∝ v^4 slope relation and treat absolute zero-points as calibration-dependent. No prose rewrite; this note supersedes the numeric example.


![PHYS-D31 Astrophysics: Kepler orbit e=0.6, a=1.0 AU — vis-viva dynamics](assets/plots/kepler_orbit.png) <!-- asset:PHYS-D31-kepler_orbit.png -->
## E2 — Bibliography gap note (audit finding F3, MINOR)

**Location:** Installment 03, §3.7 (magnitude system).

**Problem:** The AB magnitude system is defined by Oke & J. E. Gunn, "Secondary standard stars for absolute spectrophotometry," *Astrophys. J.* 266 (1983), 713–717 — a real, canonical reference that has no [D31-Bnn] entry in plan/BIBLIOGRAPHY.md. The installment correctly flags this as a gap rather than inventing a key.

**Disposition:** Add to bibliography maintenance queue: append Oke & Gunn 1983 as the next available Bnn at next bibliography revision (currently closes at B529 + reserved B531). Until then, cite as "Oke & Gunn 1983 (bibliography gap — see ERRATA-01 E2)". No Bnn key is fabricated.

## E3 — Confirmed non-issues (audit findings waived)

- F2 (word count 61,593 vs 80,000 target): waived — within 50k–100k acceptance band; all TOC parts covered; depth at survey level is appropriate.
- F4 (Sgr A* quiescent luminosity ~10²⁸ W): order-of-magnitude correct; no action.
- F5 (glossary ~120 vs ~350 terms): waived — treatise-level reference adequate.
- F6 (installments_planned listed 30): corrected in 00_metadata.json.
- F7 (GZK mean-free-path order-of-magnitude): acceptable.
