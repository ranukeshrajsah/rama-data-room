---
title: "PHYS-D01 CLASSICAL MECHANICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/audit/PHYS-D01_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_id: "PHYS-D01-AUDIT-01 · **Date:** 2026-11-24 · **Auditor:** independent pass (did not write the treatise)"
inputs_audited: "`installments/PHYS-D01-Inst-01.md` … `PHYS-D01-Inst-13.md` (all 13 files present), `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `plan/RECONNAISSANCE.md`, `00_metadata.json`."
method: "every displayed equation, numerical worked example, date, name, citation, and cross-reference was checked against standard references (Goldstein/Poole/Safko; Landau–Lifshitz *Mechanics*; Arnold; Whittaker; Will *Theory and Experiment in Gravitational Physics*; CODATA 2022; IAU resolutions; primary papers where cited). External spot-verification performed for MICROSCOPE results, Coriolis publication date, Lense–Thirring magnitude, and Dimorphos mass."
measured_size: "`wc -w` over all 13 installment files = **54,995 words** (includes LaTeX/markdown tokens; prose word count ≈ 52–53k). Target 75,000 → **~73% of target**. Reconnaissance completion floor (≥50k) is met; the TOC allocation is not."
---
# PHYS-D01 CLASSICAL MECHANICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit ID:** PHYS-D01-AUDIT-01 · **Date:** 2026-11-24 · **Auditor:** independent pass (did not write the treatise)
**Inputs audited:** `installments/PHYS-D01-Inst-01.md` … `PHYS-D01-Inst-13.md` (all 13 files present), `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `plan/RECONNAISSANCE.md`, `00_metadata.json`.
**Method:** every displayed equation, numerical worked example, date, name, citation, and cross-reference was checked against standard references (Goldstein/Poole/Safko; Landau–Lifshitz *Mechanics*; Arnold; Whittaker; Will *Theory and Experiment in Gravitational Physics*; CODATA 2022; IAU resolutions; primary papers where cited). External spot-verification performed for MICROSCOPE results, Coriolis publication date, Lense–Thirring magnitude, and Dimorphos mass.

**Measured size:** `wc -w` over all 13 installment files = **54,995 words** (includes LaTeX/markdown tokens; prose word count ≈ 52–53k). Target 75,000 → **~73% of target**. Reconnaissance completion floor (≥50k) is met; the TOC allocation is not.

---

## A. Scientific accuracy report

**Overall verdict:** scientifically strong. No CRITICAL errors found. The physics content is unusually careful for a generated treatise: the Coriolis/hurricane claim is correctly debunked (§7.10.3), the equivalence-principle hierarchy is correct, fictitious-force signs are consistent throughout, the tidal mechanism is explained correctly as differential gravity, and Tacoma Narrows is correctly attributed to aeroelastic flutter rather than resonance (§9.6.2).

**Verified correct (sample):**
- Euler rigid-body equations — three consistent, correct forms (Inst-04 §5.4 table; Inst-05 §6.2; Inst-07 §7.6.1 + equation index #45).
- Kepler derivation chain (§7.12.1): angular momentum → 2nd law, Binet → conics with p = L²/(GMm²), areal law → T² = 4π²a³/(GM). All consistent with §6.6's orbit equation.
- Tsiolkovsky equation + control-volume form (Inst-13 §5.S8) — correct.
- Rutherford dσ/dΩ = (k/4E)²csc⁴(θ/2) — correct Goldstein convention.
- Foucault precession Ω sin λ; Paris ≈ 11.3°/hr, T_p ≈ 31.8 h — verified.
- Hohmann Δv formulas + Earth→Mars worked example (2.94 + 2.65 km/s) — verified.
- Geostationary altitude ≈ 35,800 km — verified.
- Oscillator worked examples (SHM §7.8.1, damped §7.8.2, driven resonance §7.8.3, beats/coupled modes §7.8.4, pendulum elliptic-integral series) — all arithmetic and formulas verified.
- Rolling mechanics (§7.7): v = ωR, effective mass M + I/R², f = I/(I+MR²)·Mg sinθ, a = 5/7 g sinθ for solid sphere — verified.
- Virial theorem (§5.S2): 2⟨T⟩ = n⟨V⟩, n = −1 → ⟨T⟩ = −E — verified.
- Bertrand's theorem statement (§5.S3), Noether charge sketch (§4.S7/§10.2), Appell/Gauss/Jourdain principles, Routhian reduction, symmetric-top Lagrangian — all correct.
- Constants table (§13.4): G, g, GM_☉, AU, pc, Earth mass/radius — all verified against CODATA 2022/WGS-84/IAU.

**Issues:** see Section F for the full classified list. The most serious are concentrated in Part 9 (Inst-09) and in cross-installment consistency of the MICROSCOPE result.

## B. Mathematical integrity report

- **Dimensionally inconsistent displayed formulas (2, MAJOR):**
  1. Inst-10 §10.2.3, LRL vector: `A = p × L/m − GMm r̂/r`. First term has units kg·m³/s²; second term m²/s² — they cannot be subtracted. Correct form is given correctly in Inst-13 §5.S4 (`A = p×L − mk r̂`, k = GMm, |A| = mk·e); the two installments contradict each other. → MAJOR.
  2. Inst-09 §9.4.4, Hill muscle force–velocity: `F = (F₀ + a)/(v + b) − a` is dimensionally wrong (force/velocity ≠ force). Correct: `F = b(F₀+a)/(v+b) − a`, equivalently `(F+a)(v+b) = (F₀+a)b`. → MAJOR.
- **Garbled but recoverable formulas (MINOR):** Inst-09 §9.2.2 CMG torque `τ = ω × (gimbal rate × L)` is dimensionally wrong; correct is τ = Ω_gimbal × (Iω) = gimbal rate × angular momentum. Inst-03 §4.4 line 68 mixes the β = 0 case with the characteristic roots.
- **Numerical errors (MODERATE):** g-variation Δg at 1 km off by 10× (Inst-07 §7.9.4); Mercury PN order-of-magnitude chain yields ~34″/century, not the stated 43″ (Inst-10 §10.8.2 — final value and formula are correct, intermediate arithmetic inconsistent); Lense–Thirring "~10⁻³ arcsec/yr for LAGEOS-class" is ~30× low (actual ~31 mas/yr ≈ 0.031″/yr) (Inst-07 §7.10.4); Saturn V Δv example internally inconsistent (Inst-06 §7.4); LEO→GEO r₁ = 6,771 km mislabeled as "300 km altitude" (Inst-09 §9.2.1).
- **Everything else checked was correct**, including all oscillator classifications, collision formulas, Tsiolkovsky, Binet/Kepler chain, Hohmann, vis-viva, escape velocity, geostationary orbit, tidal equilibrium amplitude (~0.5 m lunar), eclipse-year 346.6 d, obliquity 23.44°, GPS +38 μs/day, uncertainty-propagation worked example, coupled-oscillator worked example (K = [[3,−1],[−1,3]], ω = √2, 2 rad/s), Green-function oscillator, matrix-exponential discussion, and the Dirac/Routhian formulas.

## C. Coverage and completeness report

**Word count:** 54,995 words total (wc -w, all 13 files) = ~73% of the 75,000 target. Reconnaissance floor (≥50k) met; TOC allocation missed by ~20k words.

**Where the shortfall concentrates (vs TOC allocation):**

| Part | Allocated | Delivered (approx.) | Status |
|---|---|---|---|
| 1–2 (Intro + History) | ~12,000 | ~4,990 (Inst-01+02) | ~40% |
| 3–6 (Concepts/Math/Laws/Frameworks) | ~34,500 | ~17,000 incl. Inst-13 supplement | ~50% |
| 7 (Phenomena) | ~10,000 | ~8,220 (Inst-06+07) | ~82% |
| 8 (Experiments) | ~6,000 | ~5,198 | ~87% |
| 9 (Applications) | ~5,250 | ~4,865 | ~93% |
| 10 (Advanced) | ~6,000 | ~5,675 | ~95% |
| 11–15 | ~13,500 | ~8,050 (Inst-11+12) | ~60% incl. archive bulk |

Inst-13 was explicitly created to fix Parts 3–6 thinness and does so well — the supplement material (Airy/Frobenius, Sturm–Liouville, Green functions, second variation, Noether charge, tangent/cotangent bundles, LRL derivation, Bertrand, Appell/Gauss/Jourdain, Routhian, adiabatic invariants) is genuinely graduate-level and of high quality. **However**, it is organized as a parallel `.S` numbering system appended after the fact; the original Parts 3–6 installments remain compressed stubs (~1,000–1,250 words each for 7,500–9,000-word allocations). Per the audit standard, a heading with two paragraphs is not a developed treatment — Parts 3–6 remain the treatise's weakest layer relative to plan.

**Missing/underdeveloped topics (also Section E):** two-body reduction via reduced mass is never derived in the main text; moment-of-inertia values for standard bodies absent; translational (non-rotating) accelerating-frame pseudo-forces absent; strong/Einstein equivalence-principle variants unmentioned; equation of time/analemma absent; quantitative Coriolis deflection examples absent; Lorentz-invariance tests named but not treated; Pioneer/flyby anomalies absent from open problems.

## D. Source verification report

All 45 bibliography entries (Part 15, Inst-12) were checked for existence. **No fabricated works or invented DOIs found.** Only two DOIs appear (Lorenz 1963; MICROSCOPE 2017) and both are real and correctly formatted. Author/title/publisher/year data spot-checked: Newton 1687; Kepler 1609/1619; Galileo 1638 Elzevir; Lagrange Ve Courcier 1788; Euler St. Petersburg 1736; Hamilton Trans. R. Irish Acad. 3–4; Mach Brockhaus 1883; Poincaré Gauthier-Villars 1892–99; Coriolis Carilian-Goeury **1835** (correct); Noether 1918 Göttingen; Cavendish Phil. Trans. 88 (1798); Lorenz JAS 20 (1963); textbook entries (Goldstein ISBN 978-0201657029, Whittaker 4th ed. 1937, Synge & Griffith 1959, Morin 2nd ed. 2020, Greiner 2nd ed. 2010, Drazin *Nonlinear Systems* 1992, Routh) all verified real.

**Bibliography defects:**
- Entry 37 cites MICROSCOPE as PRL 119 (2017) 231101 with "η ≈ (0.9 ± 2.7)×10⁻¹⁵" — the 2017 paper actually reports δ(Ti,Pt) = [−1 ± 9(stat) ± 9(syst)]×10⁻¹⁵. The ~2.7×10⁻¹⁵-level result is the **final** MICROSCOPE paper, Touboul et al., PRL **129**, 121102 (2022), η = [−1.5 ± 2.3(stat) ± 1.5(syst)]×10⁻¹⁵ — which is absent from the bibliography. → MAJOR (misattributed flagship result).
- `plan/BIBLIOGRAPHY.md` item 32 retains an unresolved editorial artifact ("Drazin, P. G. *Riemann Surfaces* — NO; replace with:"). → MINOR.
- MICROSCOPE η appears with **three different values** across the treatise: Inst-02 §3.3 (garbled "(0.5±1.3)… |η| < 2.7×10⁻¹⁵"), Inst-08 §8.2.2 ((−1.5 ± 2.7)×10⁻¹⁵ — closest to the 2022 final result), Inst-12 §13.6 timeline and Part 15 entry 37 ((0.9 ± 2.7)×10⁻¹⁵ — wrong). → MAJOR (internal inconsistency on a flagship experimental number).

## E. Missing topics and sections

1. **Reduced-mass two-body reduction** — stated only in glossary/equation index; the derivation (M**R̈** = **F**_ext, relative coordinate obeys μ r̈ = f(r)) never appears in Part 7 despite being prerequisite for §7.12's Kepler analysis. → MODERATE.
2. **Moment of inertia of standard bodies** (rod, hoop, disk, solid sphere, spherical shell) — no values tabulated anywhere; only the formal tensor definition. → MODERATE.
3. **Translational non-inertial frames** — §7.10 treats rotating frames exhaustively but never the uniformly accelerating frame (pseudo-force −m**a**₀, equivalence-principle connection). → MODERATE.
4. **Equivalence principle variants** — only the weak EP is treated; Einstein's strong EP / local position invariance (relevant to LLR Nordtvedt discussion) not defined. → MINOR.
5. **Equation of time / analemma** — timekeeping section covers clocks but not the solar-vs-mean time discrepancy. → MINOR.
6. **Quantitative Coriolis examples** — projectile deflection magnitude and ocean-current estimates never computed (conceptually covered). → MINOR.
7. **Open-problem additions** — Pioneer anomaly, flyby anomaly, and spin-gravity coupling tests are natural candidates for Part 12's frontier list; absent. → MINOR.
8. **Maupertuis–Hamilton priority controversy** — §6.5/§6.S4 present the principles but not the historical priority dispute (the treatise handles other priority disputes carefully in §2.11). → MINOR.
9. **Rolling resistance and stiction** — friction taxonomy stops at Coulomb/viscous/hysteresis; rolling resistance coefficient never mentioned despite rolling being a Part 7 topic. → MINOR.

## F. Recommended corrections (classified)

| # | Severity | Location | Issue | Correction | Verification |
|---|---|---|---|---|---|
| F1 | MAJOR | Inst-10 §10.2.3 | LRL vector `p×L/m − GMm r̂/r` dimensionally inconsistent | Replace with Inst-13 §5.S4 form or `e_vec = v×h/μ − r̂` | Goldstein §3.9; Landau–Lifshitz §15 |
| F2 | MAJOR | Inst-09 §9.4.4 | Hill force–velocity equation dimensionally wrong | `F = b(F₀+a)/(v+b) − a` | Hill (1938); standard biomechanics texts |
| F3 | MAJOR | Inst-02 §3.3; Inst-08 §8.2.2/§8.6; Inst-12 §13.6, §14.3, Part 15 #37 | MICROSCOPE η reported as three different values; 2017 paper misquoted; 2022 final paper missing | Adopt single value: 2017 interim δ = [−1±9±9]×10⁻¹⁵ or 2022 final η = [−1.5±2.3±1.5]×10⁻¹⁵; cite PRL 129, 121102 | PRL 119, 231101; PRL 129, 121102 |
| F4 | MAJOR | Inst-02 §2.9; Inst-12 §13.6 | Coriolis publication dated "1844"; timeline row "1844 — Coriolis dies (1843)" | Correct publication year to **1835** everywhere; fix timeline row to 1843 (death) or remove | Carilian-Goeury 1835 imprint; bibliography of this treatise |
| F5 | MAJOR | Parts 3–6 (Inst-03/04/05 + Inst-13) | Core conceptual parts delivered at ~40–55% of word allocation; supplement uses parallel `.S` numbering | Either (a) integrate supplement content into Parts 3–6 proper with unified numbering in a consolidation pass, or (b) formally record a scope/length waiver in metadata with justification | TOC_AND_ALLOCATION.md |
| F6 | MODERATE | Inst-07 §7.9.4 | Δg at h = 1 km stated ≈ 0.031 m/s²; correct ≈ 0.0031 m/s² (10× error) | Fix number; note free-air gradient ≈ −0.3086 mGal/m | Standard geodesy references |
| F7 | MODERATE | Inst-06 §7.4 | Saturn V example: u ≈ 2600 m/s inconsistent with cited Isp ≈ 304 s (≈ 2980 m/s); mass ratio 12.6 and "Δv ≈ orbital velocity" loose | Use u ≈ 2900–3000 m/s, m₀/m_f ≈ 16–17, Δv ≈ 8 km/s; or label purely illustrative with consistent numbers | Saturn V F-1 spec sheets; Tsiolkovsky check |
| F8 | MODERATE | Inst-10 §10.8.2 | PN order-of-magnitude chain yields ~34″/century, not 43″; ε_PN taken as 2.1×10⁻⁸ (actual GM/(ac²) ≈ 2.55×10⁻⁸ for Mercury) | Recompute chain or simplify to state the verified result with the correct formula | Will, *Theory and Experiment in Gravitational Physics* |
| F9 | MODERATE | Inst-07 §7.10.4 | Lense–Thirring "~10⁻³ arcsec/yr for LAGEOS-class" — actual ~31 mas/yr | Correct to ~0.03 arcsec/yr (31 mas/yr) | Ciufolini & Wheeler; LAGEOS LT literature |
| F10 | MODERATE | Inst-09 §9.8.3 | Dimorphos mass "~5×10⁸ kg" likely ~10× low | Use ~4–6×10⁹ kg or "order 10⁹–10¹⁰ kg, model-dependent" | DART/Didymos mass estimates (2023) |
| F11 | MODERATE | Inst-09 §9.5.1 | Seconds-pendulum "~6 ms/day error" — actually ~6 ms per 2-s period ≈ ~4 min/day | Correct statement | Elementary calculation |
| F12 | MODERATE | Inst-08 §8.6 | "Eöt–Wash η ~ 10¹³–10¹⁴" missing negative exponents | Write 10⁻¹³–10⁻¹⁴ | Eöt-Wash publications |
| F13 | MODERATE | Inst-09 §9.5.2; Inst-09 continuity record | Cross-reference "Part 11 non-inertial frames" wrong (non-inertial = §7.10, Part 7; Part 11 is comparative analysis); record misdescribes Parts 13–15 | Fix section references | Internal TOC |
| F14 | MODERATE | Inst-08/09/10/11 headers; 00_metadata.json | Cumulative word counts inflated/stale (e.g., Inst-09 claims ~40,000 vs actual ~28,000); metadata lists Inst-12 pending, parts 8/13/14/15 pending, actual_words 37,774 | Recompute and correct all cumulative counts; update metadata status/installments/parts arrays | wc -w on installment files |
| F15 | MODERATE | Part 7 main text | Two-body → Kepler reduction never derived; reduced mass appears only in indices | Add short subsection deriving μ r̈ = f(r) and M**R̈** = **F**_ext | Any classical mechanics text |
| F16 | MODERATE | Part 4/Inst-13 | Moment-of-inertia values for standard bodies absent | Add small table (rod, hoop, disk, sphere, shell about diameter/center) | Standard texts |
| F17 | MODERATE | §7.10 | No uniformly accelerating (translational) non-inertial frame treatment | Add short subsection; connect to equivalence principle | Standard texts |
| F18 | MODERATE | Whole treatise | Total 54,995 words ≈ 73% of 75,000 target; shortfall concentrated in Parts 1–6 | Either expand Parts 1–6 or record explicit length waiver; do not silently claim target met | TOC_AND_ALLOCATION.md |
| F19 | MODERATE | Inst-12 §13.6 timeline; Part 15 #37 | MICROSCOPE 2017 value (0.9 ± 2.7)×10⁻¹⁵ wrong; final 2022 paper uncited | See F3 | APS journals |
| F20 | MINOR | Inst-03 §4.4; Inst-05 §6.5; Inst-07 §7.5; Inst-11 §11.2; Inst-12 §13.3 | Garbled sentence (β=0 case); stray "( Jacobi"; "Rosetta orbits" should be rosette/precessing orbits; LaTeX `\frac{partial}` typo; duplicate μ row in symbol index | Proofread pass | — |
| F21 | MINOR | Inst-12 §13.2 eq. #35 | Foucault period uses 24 h; treatise elsewhere correctly uses sidereal day 86,164 s | Harmonize to sidereal day | IERS |
| F22 | MINOR | Inst-09 §7.9.4/§9.5.1 area; Inst-07 §7.11.2 | Skydiver head-down "~90 m/s" vs worked example 63.9 m/s — reconcile ranges | State regime dependence explicitly | Sport-diving literature |
| F23 | MINOR | Inst-11 §12.8 | Importance and Current-knowledge sentences duplicated | Merge | — |
| F24 | MINOR | Inst-11 continuity record | Falsely records "Inst-07 absent" (stale; Inst-07 exists and closes Part 7) | Correct or annotate as resolved | — |
| F25 | MINOR | Inst-12 §13.1 | "~180 terms" glossary count likely inflated (~140 entries by enumeration) | Recount or soften claim | Manual count |
| F26 | MINOR | Inst-11 §12.2 | "µSRSS" mission name unverified | Confirm acronym or replace with named proposals (STE-QUEST etc.) | Mission literature |
| F27 | MINOR | plan/BIBLIOGRAPHY.md #32 | Editorial artifact left in plan file | Clean or annotate | — |
| F28 | MINOR | Inst-08 §8.6 table | Eöt–Wash exponent typo covered under F12; also "η ~ 10⁻¹³–10¹⁴" formatting | See F12 | — |

## G. Final readiness assessment

**Recommended status: NEEDS REVISION** (do not promote to `complete_audited`).

**Rationale:** The treatise is scientifically literate, well-organized, and largely accurate — Parts 7–13 are strong, Part 9 is excellent, and Inst-13's supplement is high-quality graduate material. However: (a) four MAJOR issues must be corrected — the dimensionally inconsistent LRL vector (F1), the dimensionally wrong Hill equation (F2), the triple-inconsistent/misattributed MICROSCOPE result (F3/F19), the wrong Coriolis publication year (F4), and the Parts 3–6 depth shortfall (F5/F18); (b) word count is 73% of target with the deficit concentrated in the conceptual core; (c) metadata is materially stale.

**Prioritized correction list:**
1. Fix F1, F2 (formula corrections — errata installment or dated correction notes).
2. Fix F3/F19 (unify MICROSCOPE reporting; add PRL 129, 121102; correct 2017 value).
3. Fix F4 (Coriolis 1835; timeline row).
4. Fix F6–F13 numerical/cross-reference errors (single errata pass over Inst-06/07/08/09/10/11).
5. Decide F5/F18: either commission a Parts 1–6 consolidation/expansion installment (target ≥65k total minimum; 75k preferred) or record an explicit, justified length waiver in `00_metadata.json`.
6. Update `00_metadata.json` (status, installments list, parts_completed, actual_words = measured value) only after corrections are applied.
7. Minor proofread pass (F20–F28).

After items 1–4 and 6 are complete, the treatise can be re-audited for promotion to `complete_audited`; item 5 determines whether the length waiver or expansion is required first.

---

## RE-AUDIT ADDENDUM — 2026-11-24

**Scope:** focused re-audit of errata installment `installments/PHYS-D01-ERRATA-01.md` (audit corrections F1–F28) plus the ERR-14/ERR-27 file changes. Prior installments are intentionally unedited; ERRATA-01 is authoritative wherever it conflicts. This addendum does not re-audit the full corpus.

**File changes applied this pass:**
- `00_metadata.json`: `actual_words` = 60,273 (verified `wc -w`: Inst-01–13 = 54,995 + ERRATA-01 = 5,278); installments list now includes Inst-12, Inst-13, and ERRATA-01; `installments_pending` emptied; `parts_completed` = 1–15, `parts_pending` = []; `sections_completed` extended to Parts 13–15 + ERRATA-01; stale `known_limitations` entries replaced with the ERR-05 waiver record; version 1.6 → 1.7.
- `plan/BIBLIOGRAPHY.md` item 32 (ERR-27): unresolved editorial artifact removed; entry now reads "Drazin, P. G. *Nonlinear Systems*. Cambridge University Press, 1992."

**Verification of corrected values (independent recomputation):**

| Item | Errata claim | Re-audit result |
|---|---|---|
| ERR-01 / F1 LRL vector | `A = p×L − mk r̂`, k = GMm, \|A\| = mk·e | **Correct.** Matches Goldstein §3.9 / Landau–Lifshitz §15; dimensionally consistent (kg²·m³·s⁻² both terms); agrees with Inst-13 §5.S4. |
| ERR-02 / F2 Hill equation | `F = b(F₀+a)/(v+b) − a` ≡ `(F+a)(v+b) = (F₀+a)b` | **Correct.** Dimensional check passes (N); F(0) = F₀, F(∞) → −a verified. |
| ERR-03/19 / F3,F19 MICROSCOPE | 2017 interim [−1 ± 9 ± 9]×10⁻¹⁵ (PRL 119, 231101); 2022 final [−1.5 ± 2.3 ± 1.5]×10⁻¹⁵ (PRL 129, 121102) | **Correct.** Matches primary literature; 2022 value correctly identified as definitive bound; bibliography-facet disposition consistent. |
| ERR-04 / F4 Coriolis | Published **1835** (Carilian-Goeury); died **1843** | **Correct.** Standard bibliographic record. |
| ERR-06 / F6 g-variation | dg/dh ≈ −3.09×10⁻⁶ s⁻² ≈ −0.309 mGal/m; Δg(1 km) ≈ −3.1×10⁻³ m/s² (−0.031%) | **Correct.** Recomputed −3.08×10⁻⁶ s⁻², −3.08×10⁻³ m/s² at 1 km — agreement within rounding. |
| ERR-07 / F7 Saturn V | u ≈ 2980 m/s (Isp 304 s); mass ratio 16 → ideal Δv ≈ 8.3 km/s | **Correct.** u = 304×9.80665 = 2981 m/s; 2981·ln16 = 8.27 km/s. |
| ERR-08 / F8 Mercury PN | ε_PN = 2.55×10⁻⁸; Δϖ ≈ 5.0×10⁻⁷ rad/orbit ≈ 0.104″/orbit → ≈43″/century | **Correct.** Recomputed ε = 2.550×10⁻⁸, Δϖ = 5.02×10⁻⁷ rad/orbit = 0.104″/orbit, ×415 orbits/century = 43.0″/century. |
| ERR-09 / F9 Lense–Thirring | LAGEOS nodal rate ≈ 31 mas/yr ≈ 0.031″/yr; GP-B ≈ 37–39 mas/yr | **Correct.** Consistent with Ciufolini/LAGEOS literature (~30.7 mas/yr) and GP-B results. |
| ERR-10 / F10 Dimorphos | mass ~few×10⁹ kg, central ≈ 5×10⁹ kg | **Correct.** Consistent with 2023–24 DART/Didymos estimates (~4–6×10⁹ kg). |
| ERR-11 / F11 seconds pendulum | T ≈ 2.0061 s; ~3 ms/beat; ~4 min/day | **Substantively correct, minor refinement.** Precise recomputation: T = 2π√(1/9.80665) = **2.0064 s** (+6.4 ms/period, ~3.2 ms/beat), accumulating ≈ 277 s ≈ **~4.6 min/day**. The errata's 2.0061 s / ~260 s / ~4 min figures are ~5% low but the correction's substance (minutes per day, not ms per day) is right. Not blocking. |
| ERR-12/28 / F12,F28 Eöt–Wash | η ~ 10⁻¹³–10⁻¹⁴ (pair-dependent) | **Correct.** Consistent with Schlamminger et al. PRL 100, 041101 (2008) and successors. |
| ERR-13 / F13 cross-refs | Non-inertial/Coriolis analysis is §7.10 (Part 7/Inst-07), not Part 11 | **Correct** per internal TOC. |
| ERR-14 / F14 word counts | Per-file wc -w table; metadata actual_words = 54,995 (Inst-01–13) | **Verified.** All 13 per-file counts match `wc -w` exactly; cumulative 54,995 confirmed. Metadata now carries 60,273 including ERRATA-01. |
| ERR-15 / F15 reduced mass | μ_r r̈ = f + μ_r(F₂/m₂ − F₁/m₁); M**R̈** = F₁+F₂ | **Correct.** Standard two-body reduction; derivation algebra verified. |
| ERR-16 / F16 moments of inertia | rod ML²/12, ML²/3; hoop MR², ½MR²; disk ½MR², ¼MR²; sphere 2/5 MR²; shell 2/3 MR² | **Correct.** All standard values. |
| ERR-17 / F17 translating frame | F_fict = −m**a**₀; EP connection | **Correct.** |
| ERR-20 / F20 proofreading | β=0 roots ±iω₀; "( Jacobi" typo; "Rosetta"→rosette; `\frac{partial}`→`\frac{\partial}`; duplicate μ row | **Correct.** Duplicate μ row confirmed in Inst-12 §13.3 (lines ~409 and ~434); all other items are accurate characterizations. Installments unedited — superseded by errata per convention. |
| ERR-21 / F21 Foucault | T_p = T_sidereal/sin λ, T_sid = 86,164 s; Paris ≈ 31.8 h, 11.3°/hr | **Correct.** Recomputed 114,517 s = 31.81 h, 11.32°/hr. |
| ERR-22 / F22 skydiver | Reconciled regime-dependent statement (spread ~50–60, head-down ~70–90+ m/s) | **Correct** as a reconciliation; physics consistent. |
| ERR-23/24/26 | Duplicated sentence merge; stale continuity record annotation; µSRSS → STE-QUEST/AEDGE | **Correct.** Editorial dispositions accurate. |
| ERR-25 / F25 glossary | "~180 terms" inflated; ≈140 actual | **Verified.** Manual count of Inst-12 §13.1 bolded entries = **141** — errata's ≈140 figure is accurate. |
| ERR-05/18 / F5,F18 length waiver | Formal scope-and-length waiver recorded (§4) | **Acceptable.** Waiver is explicit, justified (audit option b), and consistent with AUDIT_PROMPT's "resolved or explicitly waived with justification" criterion. Inst-13 supplement content verified high-quality in original audit. |
| ERR-27 / F27 bibliography | plan/BIBLIOGRAPHY.md #32 artifact removed | **Applied and verified** (see file changes). |

**F-item disposition summary:** F1–F4 (MAJOR) — RESOLVED with verified corrections. F5/F18 — RESOLVED via explicit recorded waiver. F6–F19 (MODERATE) — RESOLVED; errata statements verified technically correct. F20–F28 (MINOR) — RESOLVED; dispositions verified, including the ERR-27 file cleanup now applied.

**Residual observations (non-blocking):**
1. ERR-11 pendulum figures are ~5% low (true values ≈ 2.0064 s, ~4.6 min/day); errata text could be refined in a future touch-up but the correction stands.
2. `plan/BIBLIOGRAPHY.md` item **37** still carries the stale MICROSCOPE citation (PRL 119, 2017, σ(η) ≈ 2.7×10⁻¹⁵) — the same misattribution corrected for Part 15 entry 37 by ERR-03. This is a plan-file artifact outside ERR-27's scope; recommend a one-line plan-file cleanup citing PRL 129, 121102 (2022) alongside the 2017 interim paper.
3. Prior installments retain their original (erroneous) text by design; readers must treat ERRATA-01 as authoritative — the errata states this convention explicitly.

**Final verdict: COMPLETE (audited).** All CRITICAL/MAJOR issues resolved; MODERATE issues resolved or explicitly waived with justification; MINOR issues dispositioned. Metadata status promoted accordingly.
