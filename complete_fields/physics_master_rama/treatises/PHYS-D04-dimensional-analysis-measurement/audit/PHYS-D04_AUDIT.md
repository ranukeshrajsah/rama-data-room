---
title: "PHYS-D04 — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D04-dimensional-analysis-measurement/audit/PHYS-D04_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
auditor_role: "independent reviewer per `standards/AUDIT_PROMPT.md` (S4). The auditor did not write the installments; findings are based on direct reading of all eight installments, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `00_metadata.json`, and recomputation of every worked example whose numbers could be checked by hand or by script."
date: "2026-11-24 · **Research cutoff:** 2026-11-24 · **Scope:** treatise prose complete (Parts 1–15 across Inst-01–08; 51,398 words vs 60,000 target)."
---
# PHYS-D04 — INDEPENDENT SCIENTIFIC AUDIT

**Auditor role:** independent reviewer per `standards/AUDIT_PROMPT.md` (S4). The auditor did not write the installments; findings are based on direct reading of all eight installments, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `00_metadata.json`, and recomputation of every worked example whose numbers could be checked by hand or by script.

**Date:** 2026-11-24 · **Research cutoff:** 2026-11-24 · **Scope:** treatise prose complete (Parts 1–15 across Inst-01–08; 51,398 words vs 60,000 target).

---

## A. Scientific accuracy report

Overall accuracy is high: the definitional material (SI defining equations, exact constants, coherence, VIM/GUM formulations, mise en pratique) is correct and well-sourced; historical narrative (Delambre–Méchain, Metre Convention, IPK, Kibble balance lineage, XRCD/Avogadro Project) is accurate at the level claimed; phenomenon descriptions (Johnson–Nyquist, shot noise, Josephson, QHE, Allan deviation, ITS-90, redshift) are correct. Errors found are concentrated in (i) one institutional roster, (ii) a renumbered archive index, (iii) worked-example arithmetic.

**MAJOR-1 — CIPM Consultative Committee roster is wrong/incomplete (two locations).**
- *Location:* Inst-01 §2.9 (lines ~175) and Inst-08 §13.10 (lines ~475–485).
- *Problem:* Inst-01 §2.9 lists ten CCs but with garbled attributions: "CCU (Ionizing Radiation)" — CCU is the Consultative Committee for *Units*; ionizing radiation is CCEMRW. It invents "CCEMW (Electromagnetism)" duplicating CCEM, and never names CCEMRW or CCTF correctly in context. Inst-08 §13.10 lists only nine CCs and **omits CCTF (time and frequency)** — the committee governing the second.
- *Significance:* the committee system is this domain's institutional spine; a wrong roster propagates into Part 11/12 institutional claims.
- *Severity:* MAJOR. *Correction:* errata supplies the correct ten-member roster. *Verification source:* current CIPM list at bipm.org (carried flag resolves).

**MAJOR-2 — Part 13 equation index silently renumbers the E-series.**
- *Location:* Inst-08 §13.2 vs catalogs in Inst-04 §5.9 (E1–E23), Inst-05 (E24–E33), Inst-06 (E34–E44), Inst-07 (E45–E54).
- *Problem:* §13.2 presents "E1–E33" with meanings that *contradict* the established numbering — e.g., index E19 = buoyancy-corrected mass while Part 5's E19 = least-squares normal equations; index E10 = Buckingham count while Part 5's E10 = Kibble balance identity; index E16 = Josephson voltage while Part 4's catalog had E30 = Josephson voltage. In-text citations such as "§5.7/E21", "E10", "E34–E44" now resolve ambiguously or wrongly. The archive note admits the shorthand but does not repair the collision.
- *Significance:* the equation catalog is the treatise's cross-reference spine; a reader following E-numbers across installments gets wrong equations.
- *Severity:* MAJOR. *Correction:* errata declares §13.2's list an "archive index" that must be read with distinct labels (or be ignored for numbering); recommends reissue of the index with A-series labels.

**MAJOR-3 — §13.2 index formula E4 is arithmetically wrong.**
- *Location:* Inst-08 §13.2, entry "E4 — Kibble balance mass equation: m = (n₁n₂f₁f₂/v)·(h/4g)".
- *Problem:* the established relation (E10 in Part 5, E34 in Part 8, derived in Inst-03 §4.4 and Inst-05 §6.7) is m = n₁n₂f₁f₂h/(2gv). The index's h/(4g) factor is off by 2.
- *Severity:* MAJOR (wrong displayed equation in the archive). *Correction:* errata.

**MAJOR-4 — Inst-07 §10.2 Monte-Carlo worked example does not reproduce.**
- *Location:* Inst-07 §10.2 "Worked example — MCM vs LPU on a nonlinear measurement model" (y = ln x, x̄ = 1.25, u(x) = 0.10).
- *Problem:* independent recomputation (M = 2×10⁶, NumPy) gives E[ln x] ≈ 0.2200 (text claims ≈0.2227), sd ≈ 0.0806 (claims ≈0.0792 — actually *larger* than LPU's 0.0800, not smaller), 95% percentiles ≈ [0.0527, 0.3690] (claims ≈[0.0649, 0.3850]), and the output is *left*-skewed (claims "right-skewed"). Figure 6 repeats the wrong percentiles [0.065, 0.385]. The qualitative lesson (Jensen gap, asymmetric intervals, domain truncation) survives, but every stated number is wrong.
- *Severity:* MAJOR. *Correction:* errata supplies recomputed values and the corrected skew direction; the conceptual argument is unchanged.

**MAJOR-5 — Inst-05 §6.2 resistance-budget arithmetic error (factor 10).**
- *Location:* Inst-05 §6.2 worked example, y = V/I, V = 0.500 000 V, I = 100.000 mA, u(V) = 10 µV, u(I) = 1 µA.
- *Problem:* the text's own first line gives the correct c_V·u(V) = 10 × 10 µV = 100 µΩ = 1.0×10⁻⁴ Ω, but its "consistent units" recomputation writes "= 10 × 10⁻⁵ = 1.0×10⁻³ Ω" — arithmetically false (10×10⁻⁵ = 10⁻⁴) and self-contradictory. Recomputed correctly: c_V·u(V) = 1.0×10⁻⁴ Ω, c_I·u(I) = 5.0×10⁻⁵ Ω, u_c = √(1e-8 + 2.5e-9) ≈ 1.12×10⁻⁴ Ω — not the stated 1.001×10⁻³ Ω.
- *Severity:* MAJOR (wrong result in a worked example). *Correction:* errata.

**MODERATE findings:**

- **M-1 — Inst-06 §8.5 density-difference contribution internally inconsistent.** The text computes c_{Δρ} ≈ 0.018 mg per (kg/m³), states u(Δρ) = 100 kg/m³, then reports ≈0.0018 mg and ≈0.004 mg contributions — i.e., it multiplied by ~0.1, not 100. Correct arithmetic gives ~1.8 mg per the stated u, which would dominate u_c; the example is self-inconsistent either way (Level B illustrative numbers, but the arithmetic does not close). Errata notes the discrepancy and the self-consistent resolution (u(Δρ) ≈ 0.1–1 kg/m³ for hydrostatically characterized densities, giving the tabulated ~0.002–0.02 mg contributions).
- **M-2 — Inst-05 §7.2 shot-noise comparison off by 10×.** "At I = 1 mA shot noise would dominate by ~4× (5.66 µV vs 0.129 µV)": correct shot-noise voltage is 0.566 µV (√(2e·1e-3·1e3)·1kΩ). The ~4× dominance claim is right; the absolute figure is wrong. Errata.
- **M-3 — Inst-06 §8.1 ampere realization pathway misstated.** "The ampere … is realized through the watt-balance/Kibble chain and through single-electron pumps." The Kibble balance realizes *mass* in terms of electrical power; the ampere is realized through the Josephson–quantum-Hall impedance chain (V and Ω → I) and, prospectively, single-electron pumps. Errata.
- **M-4 — Inst-01 §2.7 ITS-90 date wrong.** "1995: CCT fixed the International Temperature Scale T90" — ITS-90 was adopted by the CCT in 1990 (published 1991). Errata.
- **M-5 — Inst-02 §3.3 candela row marks K_cd approximate.** "photometric K_cd ≈ 683 lm/W" — K_cd = 683 lm·W⁻¹ is exact by definition; should be "=". Errata.
- **M-6 — Inst-04 §5.2 "worked example — coherence check" is unfinished prose.** The passage asks whether kg·m·s⁻²·A is coherent, trails off ("force per unit…"), and never completes its own question; it then verifies unrelated facts (J = N·m, W·h, hp). Quality/clarity defect; errata supplies the intended check.
- **M-7 — Inst-01 Parts 1–2 carry no [D04-Bnn] citation keys and only ~3 explicit Level tags.** Parts 3–15 follow the S2 convention; Parts 1–2 rely on author-date prose. Content is correct, but the evidence-tagging convention is inconsistently applied. Errata records the mapping.
- **M-8 — Word-count shortfall.** 51,398 words vs 60,000 target (~86%). All 15 parts and all planned sections are covered; installments ran compact (Inst-01/04 ~4.5–4.7k vs ~5.4–9.6k estimates). Structural shortfall, not an omission — dispositioned as accepted-with-justification in §G, with optional expansion noted.
- **M-9 — Minor: citation-key padding inconsistent** ([D04-B4] vs canonical [D04-B04] appear mixed); Φ(−12.5) stated ≈4×10⁻³⁶ (actual ≈3×10⁻³⁶, underflows in double precision — immaterial); glossary ~200 terms vs ~250 planned.

**Carried/archival flags (all now dispositioned in errata or bibliography):** Mars Climate Orbiter report citation; OIML/ILAC-G8 decision-rule texts; Barenblatt monograph; ASME V&V 10/20; IAU 2015 resolution text; ITTC friction-line correlations; LIGO squeezing figures; Fermilab g−2 release; Hooge relation primary source; DCC framework document; CCT/CCPR working-group documents; CODATA 2022 adjustment currency; Quinn Metrologia 56 page; drag-crisis Re citation gap; SUP-03 nonexistence (forward reference); CIPM roster (resolved by MAJOR-1 correction, subject to annual drift).

## B. Mathematical integrity report

All recomputable worked examples were recomputed:

| Example | Location | Result |
|---|---|---|
| Pendulum T = 2π√(L/g) = 2.00607 s; budget → u = 5.01×10⁻⁴ s, U = 1.0×10⁻³ s | Inst-02 §3.11 | **VERIFIED** |
| Same budget + Welch–Satterthwaite ν_eff ≈ 9, k = 2.26, U ≈ 1.13×10⁻³ s | Inst-03 §4.5 | **VERIFIED** |
| Density ρ = m/V fractional propagation → ρ = (2.500 ± 0.013) g·cm⁻³ | Inst-03 §4.7 | **VERIFIED** |
| Taylor–Sedov R ≈ 138 m for Trinity parameters | Inst-03 §4.2 | **VERIFIED** (arithmetic correct; ξ₀ ≈ 1.03 Level B as tagged) |
| Froude ship scaling Re_m/Re_p ≈ 2.8×10⁻³ | Inst-03 §4.10 | **VERIFIED** |
| Gauge-block budget u_c ≈ 6.7×10⁻⁷ m, U ≈ 1.3×10⁻⁶ m | Inst-04 §5.8 | **VERIFIED** |
| Johnson–Nyquist 0.129 µV; shot 0.0566 µV; quadrature 0.141 µV | Inst-05 §7.2 | **VERIFIED** |
| Resistance y = V/I budget | Inst-05 §6.2 | **FAILED — MAJOR-5** |
| 1/f vs shot at 1 mA | Inst-05 §7.2 | **FAILED — MODERATE M-2** |
| 1 kg mass budget u_c = 0.024 mg | Inst-06 §8.5 | **INCONSISTENT — MODERATE M-1** |
| Wind-tunnel Re restoration Re_m ≈ 5.8×10⁵, deficit ~35× | Inst-07 §10.4 | **VERIFIED** |
| MCM ln-example statistics | Inst-07 §10.2 | **FAILED — MAJOR-4** |
| SI constants table (K_J, R_K, σ, b, G, α⁻¹, m_e, m_p, R_∞, ħc) | Inst-08 §13.4–13.5 | **VERIFIED** against CODATA 2018/SI Brochure |
| Conversion tables (cgs, imperial, Btu, psi, lbf) | Inst-08 §13.5 | **VERIFIED** |
| Redshift 1.1×10⁻¹⁸/cm; GPS 0.30 m/ns; Kelvin wake 19.47° = arcsin(1/3) | throughout | **VERIFIED** |

Dimensional homogeneity checks embedded in the prose are correct; no dimensional inconsistencies found in stated relations. The Buckingham π count logic (including the θ₀ dimensionless-quantity subtlety in Inst-03 §4.2) is handled correctly and is a genuine strength.

## C. Coverage and completeness report

All 15 TOC parts are present with every planned section (§§x.1–x.10/11 per part). Part 13's archive is complete in structure (glossary, equation/symbol indexes, constants table, conversions, formula sheet, instrument table, budget template, timeline, institutional directory, landmark data). No fundamental topic from the TOC is missing. Weaknesses are depth/compression: Part 13 glossary ~200 vs ~250 terms; equation index compromised by MAJOR-2; several Part 13 landmark figures are Level B/C order-of-magnitude values pending currency check against CODATA 2022. Coverage verdict: **complete with documented compression**.

## D. Source verification report

All 46 bibliography keys resolve; spot-verification of Tier-1/3 entries (Buckingham 1917 PNAS 3:112–116; Darwin 1922 Phil. Trans. A 221:113–127; Bridgman 1922; Sedov 1959; Langhaar 1951; Hunt 1999; Freeman J. Appl. Mech. 74 (2007) 131–148; Brand Trans. ASME 54 (1932) 161–245; Robinson & Schlamminger RMP 89 (2017) 035009; Newell et al. Metrologia 51 (2014) R21–R39; Andreas PRL 106 (2011) 150801; Mohr et al. RMP 93 (2021) 025010; Stock Metrologia 54 (2017) 41–51; Ludlow RMP 87 (2015) 637–701; Steiner EPJD 71 (2017) 123; Josephson Phys. Lett. 1 (1962) 251–253; von Klitzing RMP 58 (1986) 519–531) found **no fabricated references**. Quinn Metrologia 56 (2019) 040001 page flag persists (real article, page detail unverified). Errata appends B47–B54 (Barenblatt, NASA MIB report, ILAC-G8, ASME V&V 20, Hooge, LIGO squeezing, Fermilab g−2 PRL, JCGM 104/500) to convert the outside-bibliography flags into citable keys. IAU-2015 resolution-number precision and CODATA-2022-adjustment currency remain flagged rather than invented.

## E. Missing topics and sections

None material. Optional enrichments (not required): a dedicated section on covariance-aware key-comparison statistics beyond JCGM 106 pointers; expanded treatment of OIML legal-metrology classes (deferred to SUP-03 by design); the CCTF committee's time/frequency realization details (folded into the roster correction).

## F. Recommended corrections

All applied via `installments/PHYS-D04-ERRATA-01.md` (dated 2026-11-24) and `plan/BIBLIOGRAPHY.md` appendices B47–B54: (1) correct CC roster in §2.9/§13.10; (2) declare §13.2 an archive index with non-colliding labels; (3) fix E4 Kibble formula; (4) replace §10.2 MCM statistics with recomputed values; (5) fix §6.2 resistance budget (u_c ≈ 1.12×10⁻⁴ Ω); (6) correct 1 mA shot-noise figure (0.566 µV); (7) correct ampere realization pathway; (8) ITS-90 → 1990; (9) K_cd exact; (10) repair/annotate §5.2 coherence-check; (11) record Parts 1–2 citation-key mapping; (12) resolve or carry remaining bibliographic flags.

## G. Final readiness assessment

**No CRITICAL findings.** Five MAJOR findings, all dispositioned by errata corrections that are verifiable by the reader (recomputed values supplied). MODERATE findings corrected or explicitly justified (word-count shortfall accepted: treatise prose-complete, compact allocation documented). Residual risks are bibliographic-currency items (CODATA 2022 adjustment, CIPM roster drift, IAU resolution numbering) that cannot be eliminated by internal editing and are recorded as flags. **Recommendation: status `complete_audited` with residual flags carried in `00_metadata.json`.**
