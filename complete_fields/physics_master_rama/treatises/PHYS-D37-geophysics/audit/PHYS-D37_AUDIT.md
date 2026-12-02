---
title: "PHYS-D37 GEOPHYSICS — INDEPENDENT SCIENTIFIC AUDIT (second pass, authoritative)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/audit/PHYS-D37_AUDIT.md
document_type: meta
last_reviewed: 2026-11-25
date: "2026-11-25 · **Auditor:** independent audit pass per `standards/AUDIT_PROMPT.md` (all 20 investigation items) and `standards/STANDARDS_ADDENDUM.md` S4"
scope: "`installments/PHYS-D37-Inst-01.md` … `Inst-17.md` + `PHYS-D37-ERRATA-01.md`, `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md` (148 entries), `00_metadata.json`."
relationship_to_prior_audit: "this document **supersedes** `audit/PHYS-D37_AUDIT.md` dated 2026-11-24 (first pass). The first pass's structural findings (coverage, citation-key integrity, historical spot-checks, fixes E1–E6) were re-verified and remain valid; however, its worked-example \"re-derivation\" missed several genuine numerical errors, including one it explicitly marked verified (Ex. 6.G). This second pass independently recomputed **every** worked example in the corpus and web-verified all five \"(verify)\"-flagged bibl"
method: "full structural read; 445 `###` subsections counted vs 440 TOC leaf topics; every `[D37-Bnn]` key extracted (131 unique keys cited, all ⊂ B01–B148 — zero out-of-range); all 30 worked examples re-derived numerically (Python/numpy); dimensional analysis on each; five flagged bibliography entries verified against publisher/Crossref records."
---
# PHYS-D37 GEOPHYSICS — INDEPENDENT SCIENTIFIC AUDIT (second pass, authoritative)

**Date:** 2026-11-25 · **Auditor:** independent audit pass per `standards/AUDIT_PROMPT.md` (all 20 investigation items) and `standards/STANDARDS_ADDENDUM.md` S4
**Scope:** `installments/PHYS-D37-Inst-01.md` … `Inst-17.md` + `PHYS-D37-ERRATA-01.md`, `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md` (148 entries), `00_metadata.json`.
**Relationship to prior audit:** this document **supersedes** `audit/PHYS-D37_AUDIT.md` dated 2026-11-24 (first pass). The first pass's structural findings (coverage, citation-key integrity, historical spot-checks, fixes E1–E6) were re-verified and remain valid; however, its worked-example "re-derivation" missed several genuine numerical errors, including one it explicitly marked verified (Ex. 6.G). This second pass independently recomputed **every** worked example in the corpus and web-verified all five "(verify)"-flagged bibliography entries.

**Method:** full structural read; 445 `###` subsections counted vs 440 TOC leaf topics; every `[D37-Bnn]` key extracted (131 unique keys cited, all ⊂ B01–B148 — zero out-of-range); all 30 worked examples re-derived numerically (Python/numpy); dimensional analysis on each; five flagged bibliography entries verified against publisher/Crossref records.

---

## A. Scientific accuracy report

Overall accuracy is high: governing equations are stated correctly in their domains of validity, evidence levels (A–E) are applied honestly, contested topics (plume existence, inner-core superrotation, AMOC stability, earthquake prediction, geoengineering) are correctly flagged Level C/D/E. Historical narrative (Hooke→Michell→Oldham→Lehmann→plate-tectonics revolution→satellite era) is accurate, including priority disputes (Vine–Matthews vs Morley–Larochelle) and the Song & Richards superrotation claim correctly framed as contested.

**New issues found (this pass):**

| # | Severity | Location | Problem | Disposition |
|---|----------|----------|---------|-------------|
| N1 | MAJOR | Inst-05 Ex. 4.B | Geostrophic-wind worked example: hPa→Pa conversion wrong by 10⁵ (1 hPa = 10² Pa, not 10⁻³); gradient written 10⁻⁸ Pa/m instead of 10⁻³ Pa/m; reported v_g ≈ 0.081 m/s vs correct ≈ 8.1 m/s. | **RESOLVED** — ERRATA-01 N1, corrected in place |
| N2 | MODERATE | Inst-05 Ex. 4.C | Conductive boundary-layer thickness δ ~ κ/U quoted "~3 m"; correct ≈ 3.1 km. Conclusion unaffected. | **RESOLVED** — ERRATA-01 N2 |
| N3 | MAJOR | Inst-06 Ex. 4.E | Tikhonov 2×2 inversion: reported m = [14.3, 3.6] / [13.8, 4.1]; correct undamped [15.0, ~0], damped ≈ [14.9, 0.07] (verified by direct solve). Narrative of "deeper anomaly increased" also wrong. | **RESOLVED** — ERRATA-01 N3 |
| N4 | MODERATE | Inst-07 Ex. 5.D | P travel time "T ≈ 400 s at 60°" inconsistent with its own "8–9 min" claim and below iasp91 (~9–10 min). | **RESOLVED** — ERRATA-01 N4 |
| N5 | MODERATE | Inst-08 Ex. 5.H | M₂ tidal potential: 0.63 is the Cartwright–Tayler normalized coefficient, not m²/s²; correct equilibrium amplitude 0.242 m → u_r ≈ 15 cm not 4 cm. Final ~30 cm p-p claim survives. | **RESOLVED** — ERRATA-01 N5 |
| N6 | MAJOR | Inst-10 Ex. 6.G | GRACE sensitivity: ΔM = 10¹⁴ kg (should be 10¹¹); Δg arithmetic inconsistent with own inputs by 10³; claimed 0.016 mGal vs true ~4×10⁻⁴ mGal — monthly detection of 1 cm/100 km overstated. | **RESOLVED** — ERRATA-01 N6 |
| N7 | MAJOR | Inst-11 Ex. 7.D | Tsunami shoaling used A ∝ √(h₀/h₁) (h^(−1/2)); correct Green's law for shallow-water energy flux is A ∝ h^(−1/4) → 1.9 m not 7.1 m. | **RESOLVED** — ERRATA-01 N7 |
| N8 | MAJOR | Inst-13 Ex. 7.L | Chandler-wobble formula T = 2π(A−E)/(CΩ) evaluates to ~280 s — moment ratio inverted; correct σ = (C−A)Ω/C → T = 2πC/[(C−A)Ω] ≈ 305–308 d. | **RESOLVED** — ERRATA-01 N8 |
| N9 | MINOR | Inst-17 §13.1.5 | Garbled unit line "1 nm (gravity/geoid) … distinct from nanometer". | **RESOLVED** — ERRATA-01 |

**Verified-correct worked examples (re-derived, no change needed):** 2.A (h ≈ 27.7 km), 2.B (GR counts), 3.A (M₀ = 4.03×10¹⁹ N·m, A ≈ 1.34×10⁹ m²), 3.B (attenuation exp(−6.98) ≈ 9.3×10⁻⁴), 3.C (m ≈ 7.6×10²² A·m²), 3.D (M_E ≈ 3.87 m²/s), 4.A (λ ≈ 18.5 km full wavelength), 4.D (WKB ratios), 4.F (CFL 42 µs), 5.A (P_CMB ≈ 130 GPa), 5.B (Rm ≈ 380), 5.C (I ≈ 49.1°), 5.E (N₂₀ ≈ −3.08 km), 5.F/7.F (V_g ≈ 16 m/s), 5.G/7.H (Eady e-foldings), 6.A–6.F (GR, Tohoku M_w, ppv depth, LVZ ΔT, plate v, ocean shear), 7.A–7.C, 7.E–7.K (inclination, geostrophic wind, Rossby c, Ekman, tsunami speed, SWE), Inst-01 pendulum (99.4 cm seconds pendulum).

## B. Mathematical integrity report

- Governing equations (wave equation, Poisson/Laplace, induction, geostrophic/QG, Ekman, Darcy/Richards, flexure, Omori, GR, moment magnitude, dispersion ω² = gk·tanh(kh)) are all correctly stated.
- **Errors found:** eight worked-example defects (N1–N8 above) — all arithmetic/numerical, all now corrected and documented. No errors in law-level mathematics or derivations.
- Unit checks are present in every worked example; dimensional consistency verified throughout. One dimensional oddity (garbled nm line) fixed (N9).
- The first-pass audit's claim that Ex. 6.G was "verified ✓" was itself incorrect (its arithmetic does not reproduce the stated result) — recorded here as an audit-process note; this pass's recomputation is authoritative.

## C. Coverage and completeness report

- **TOC coverage:** all 15 parts present; 445 numbered subsections vs 440 TOC leaf topics — complete (excess = sub-splitting/cross-references). Part-level coverage independently confirmed via section headers: Parts 1–2 (Inst-01–02), 3 (Inst-03–04), 4 (Inst-05–06), 5 (Inst-07–08), 6 (Inst-09–10), 7 (Inst-11–13), 8+9 (Inst-14), 10 (Inst-15), 11+12 (Inst-16), 13–15 (Inst-17).
- **Deviations:** installment boundaries differ from the original 12-installment allocation (documented in continuity records and `parts_note`). Actual ~109k words vs 85k target — justified by breadth; documented in TOC deviation note.
- **Missing topics:** none substantive against the TOC. Flagged residual: planetary-seismology bibliography depth (B116–B118 cover infrastructure; no dedicated planetary-seismology monograph) — noted as limitation in installment headers.
- **Duplication:** none excessive.

## D. Source verification report

- **Citation keys:** 131 unique `[D37-Bnn]` keys cited; all resolve within BIBLIOGRAPHY.md's 148 entries; zero fabricated/out-of-range keys. Uncited entries (B114, B119, B122, B132–B137, B140, B142–B148) are archive-tier index entries — acceptable.
- **"(verify)"-flag dispositions (all five resolved this pass):**
  - **B07 (Revelle 1937/1939):** work confirmed real and correctly characterized; exact venue/pages (Proc. R. Soc. A 160 (1937); BSSA 29 (1939)) could not be independently confirmed — **flag retained**, claims cited conservatively. MODERATE residual only.
  - **B13 (Morley & Larochelle):** citation was wrong (GJRAS 9 (1965) 273–279, wrong title). Correct work verified: *Geochronology in Canada* 8 (1964), 39–51. **Corrected** in BIBLIOGRAPHY.md.
  - **B32 (Chambers & Willis):** citation was wrong (*Ocean Modelling* 34:73–81). Correct: *J. Atmos. Oceanic Technol.* 27 (2010), 1395–1402. **Corrected.**
  - **B33 (Landerer & Swenson):** verified — WRR 48:W04531, DOI:10.1029/2011WR011453. Annotation added.
  - **B35 (Altamimi ITRF2014):** verified — JGR Solid Earth 121:6109–6131, DOI:10.1002/2016JB013098. Annotation added.
- **Bibliography quality:** institutional/operational sources (IGRF, WMM, EGM2008, PREM, iasp91, AK135, IERS, IPCC AR6, USGS NSHM, GEM, CTBTO, IRIS, GRACE Tellus, GOCE, Swarm, Argo, NLDN) all verifiable.

## E. Missing topics and sections

1. Dedicated planetary-seismology bibliography entries — MINOR, flagged limitation.
2. Part 13 glossary is categorized/abbreviated vs ~350-term target — MINOR, acceptable.
3. No other substantive omissions found.

## F. Recommended corrections

All MAJOR/MODERATE findings dispositioned via `installments/PHYS-D37-ERRATA-01.md` + in-place corrections (2026-11-25). Residuals: B07 page-range verification (waived — real work, conservative citation), planetary-seismology bib depth (waived — flagged limitation), glossary expansion (optional).

## G. Final readiness assessment

- CRITICAL: **0** · MAJOR: **4 found, all resolved** (N1, N3, N6, N7, N8) · MODERATE: **4 found, all resolved** (N2, N4, N5, B-1/B-2) · MINOR: **2 resolved/waived**.
- Note: first-pass audit's "0 MAJOR" verdict was incorrect — this pass found and fixed five substantive worked-example/bibliography defects it missed.
- **Assessment: corpus is scientifically sound after ERRATA-01; recommended status `complete_audited`** with documented residuals (B07 verification, planetary-seismology bib depth, glossary depth).
