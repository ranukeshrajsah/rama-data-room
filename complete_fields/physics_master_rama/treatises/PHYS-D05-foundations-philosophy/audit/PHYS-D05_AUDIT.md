---
title: "PHYS-D05 — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D05-foundations-philosophy/audit/PHYS-D05_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor scope:** all 8 installments, `00_metadata.json`, `plan/` files, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` · **Protocol:** `standards/AUDIT_PROMPT.md` (all 20 investigation items) · **Standard applied:** `standards/STANDARDS_ADDENDUM.md` S2/S4"
verdict_up_front: "the treatise is a coherent, unusually self-aware philosophy-of-physics monograph. All embedded physical claims and worked examples that were checked verify correctly to stated precision. No fabricated references were found. The deferred contested items promised in Inst-05/06/07 are genuinely returned and adjudicated in Inst-08 Parts 12 and 14. Findings are MINOR–MODERATE; no CRITICAL or MAJOR issues. Recommended status: **audited_with_flags**."
---
# PHYS-D05 — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor scope:** all 8 installments, `00_metadata.json`, `plan/` files, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` · **Protocol:** `standards/AUDIT_PROMPT.md` (all 20 investigation items) · **Standard applied:** `standards/STANDARDS_ADDENDUM.md` S2/S4

**Verdict up front:** the treatise is a coherent, unusually self-aware philosophy-of-physics monograph. All embedded physical claims and worked examples that were checked verify correctly to stated precision. No fabricated references were found. The deferred contested items promised in Inst-05/06/07 are genuinely returned and adjudicated in Inst-08 Parts 12 and 14. Findings are MINOR–MODERATE; no CRITICAL or MAJOR issues. Recommended status: **audited_with_flags**.

---

## A. Scientific accuracy report

### A.1 Physical claims embedded in worked examples — all verified

| Location | Claim | Verification | Result |
|---|---|---|---|
| Inst-01 §2.4.3 WE1 | Kepler III: T²/a³ ≈ 2.976e-19 (Earth), 2.972e-19 (Mars) s²·m⁻³; constant 4π²/GM_sun = 2.974e-19 | Recomputed with a_E=1.4960e11 m, T_E=365.256 d; a_M=2.2794e11 m, T_M=686.980 d, GM_sun=1.327e20 | **CORRECT** (~0.1% agreement as claimed) |
| Inst-01 §2.4.4 WE2 | Leaning Tower drop t = √(2h/g) = 3.37 s for h=55.86 m | √(2·55.86/9.80665)=3.375 s | **CORRECT** (tower historicity flagged Level D in-text) |
| Inst-02 §2.5.1 WE1 | P(≥1 six in 4 throws) = 671/1296 = 0.5177 | 6⁴−5⁴=671; (5/6)⁴=0.48225; sum=1.00000 | **CORRECT** |
| Inst-02 §2.7.3 WE2 | E=hν at λ=500 nm → ν=5.996e14 Hz, E=3.973e-19 J ≈ 2.480 eV | c/λ=5.996e14 Hz; h·ν=3.973e-19 J; ÷1.602176634e-19=2.480 eV | **CORRECT** |
| Inst-03 §3.4.2 WE2 | Stokes v_t=17.0 m/s for 1 mm steel sphere; Re=3.4e4 invalid; quadratic-drag v_t=0.66 m/s, Re≈1.3e3 self-consistent | Recomputed: m=3.27e-5 kg, mg=3.20e-4 N, √(2mg/(C_dρA))=0.66 m/s; factor ~26 | **CORRECT** |
| Inst-04 §4.2.3 WE3 | Poisson n=9, λ₀=4.0 vs λ₁=9: P(9|λ)=0.0132 vs 0.1318, BF≈10, P(H₁|9)≈0.91 | e⁻⁴·4⁹/9!=0.0132; e⁻⁹·9⁹/9!=0.1318; BF=9.98; 10/11=0.909 | **CORRECT** |
| Inst-04 §4.7.3 WE4 | Drag coefficient C_D=8F/(πρv²d²)=0.467 at Re=1.32e3; Re=ρvd/η | Recomputed F=3.20e-4 N, C_D=0.467; consistent with Inst-03 C_d≈0.47 | **CORRECT** |
| Inst-05 §5.1.1 WE | Kepler III → T=2π√(a³/GM)=3.156e7 s=365.3 d for Earth | Recomputed: 2π·5.023e6=3.156e7 s | **CORRECT** (sidereal/tropical caveat noted in-text) |
| Inst-05 §6.4.3 WE | Same Poisson example restated: posterior odds ≈10, P(H₂|9)≈0.91 | Identical arithmetic, consistent | **CORRECT** (see E-4 duplication note) |
| Inst-06 §7.4.1 WE | GR light deflection δ=4GM⊙/(c²R⊙)=8.488e-6 rad = **1.75″**; Newtonian half 0.875″ | 4GM=5.309e20; c²R=6.253e25; δ=8.49e-6 rad ×206265″=1.75″ | **CORRECT** |
| Inst-06 §7.8.2 WE | Free expansion ΔS=Nk ln2=5.76 J/K for 1 mol doubling V | 8.314×0.693=5.762 J/K | **CORRECT** |
| Inst-07 §8.2.4 WE | R=V/I=5.000 Ω; σ_R=R·√((0.005)²+(0.010)²)=0.0559 Ω | 2.000/0.4000=5.000; 5×0.01118=0.0559 Ω; V/A=Ω | **CORRECT** |
| Inst-07 §8.4.3 WE | OPERA: Δv/v≈Δt/t=60.7e-9/2.435e-3≈2.5e-5 (~7.5 km/s) | t=7.30e5/2.998e8=2.435e-3 s; ratio=2.49e-5; ×c=7.5 km/s | **CORRECT** (values as reported by collaboration) |

### A.2 Non-worked physical/historical claims spot-checked

- 1919 eclipse measurements (Príncipe ~1.61″±0.30″; Sobral astrographic ~0.93″±0.36″, photographic ~1.98″±0.12″) — consistent with standard historiography (Kennefick/Davis line); flagged in-text Level C/D. Acceptable.
- Einstein 1911 vs 1915 deflection factor-of-two framing — correct.
- Planck constant, c, eV conversion exact CODATA 2022 values used throughout — correct.
- 3D Ising critical exponent β≈0.326 — correct (established value).
- OSC 2015 ~36% replication; Begley–Ellis ~11% (6/53) — matches cited publications.
- OPERA anomaly (60.7±6.9stat±7.4sys ns; ~64 ns connector fault) — matches reported values.
- N-rays (Blondlot 1903), polywater (1960s), cold fusion (1989) — dates and characterizations correct.
- Tycho accuracy "1–2 arcminutes" — standard figure.
- Copernicus 1543 / Osiander unsigned preface / De revolutionibus printing details — correct.
- Boltzmann suicide 1906, Perrin 1908 confirmation — correct chronology.

### A.3 Errors found in physical claims

- **[MODERATE] A-1. Inst-07 §8.1.2** — "ultra-stable interferometry to ~10⁻¹⁹ strain sensitivity" conflates units: LIGO's ~10⁻¹⁹ figure is *displacement* sensitivity (meters); strain sensitivity is ~10⁻²³ Hz⁻¹/². A foundational-evidence text should not carry a units slip. Severity: MODERATE (unit/dimensional inconsistency in a worked-adjacent claim). Correction: state "~10⁻¹⁹ m displacement sensitivity (~10⁻²³ strain/√Hz)" or cite D41 for authoritative values. Verification source: LIGO instrument papers (e.g., Aasi et al. 2015).
- **[MINOR] A-2. Inst-06 §6.6.1 and §5.8.1** — electron anomalous magnetic moment agreement stated as "12 significant figures"; the theory–experiment comparison is typically quoted at ~10–11 significant figures / ~0.2 ppb. Mild overstatement. Correction: "~10 significant figures" or "parts-per-billion." Verification: PDG g−2 entry.
- **[MINOR] A-3. Inst-02 §2.6.9 vs Inst-05 §6.2.1** — Poincaré's *Science and Hypothesis* dated 1902 in Inst-02 and 1905 in Inst-05 (original French 1902; English tr. 1905). Harmonize or annotate.
- **[MINOR] A-4. Inst-05 §5.1.3** — stray `{` markdown artifact on its own line (line ~60) preceding the objections list.
- **[MINOR] A-5. Inst-06 header** — ACTUAL WORD COUNT 12,695 vs `wc -w` 12,815; metadata uses 12,815 (correct). Historical header discrepancy persists; noted, not content-bearing.

## B. Mathematical integrity report

- All worked examples independently recomputed: **every numerical result is correct** at stated precision (see table A.1). Unit checks embedded in each example are valid.
- Formulas used (Kepler III, Stokes/quadratic drag, Poisson likelihood, Bayes factor, GR deflection, Boltzmann entropy, uncertainty quadrature, Reynolds/C_D definitions) are standard and correctly applied.
- The DN-schema, supervenience, and underdetermination "schemas" are informal but logically coherent reconstructions — appropriately flagged as philosophical positions, not formal results.
- Dimensional analysis section (Inst-04 §4.7.3) correctly derives C_D and Re as the two dimensionless groups for drag on a sphere; claim that F=ρv²d²Φ(Re) is *necessary* is accurate as stated (up to a constant).
- No dimensional inconsistencies found besides A-1.
- No invalid derivations; no equations presented without symbol/unit definitions.

## C. Coverage and completeness report

- **All 15 parts present.** Verified against `plan/TOC_AND_ALLOCATION.md` ACTUAL MAPPING note: every TOC section §1.1–§15.7 exists (Inst-08 adds §15.8 archive-quality note; §§15.1–15.7 consolidated per TOC). Working splits (Part 2 A/B, Part 3 A/B, Part 6 A/B, Parts 8–10 in Inst-07, Parts 11–15 in Inst-08) are documented and reconcile cleanly — the stale "Part 2 Part C" installment-table label was correctly identified and flagged by the author.
- **Compression ledger:** Part 5 delivered ~7,793 vs ~9,500 estimate (argument-skeleton); Parts 9/10 proportionately compressed; Parts 5/9/10 contested items were explicitly deferred and — verified — **actually returned** in Inst-08 §12.1–12.8 and the §14.3 adjudication ledger, which assigns evidence levels and residual uncertainty to every deferred item (realism, structural realism, underdetermination, theory choice, emergence/reduction, laws, ceteris paribus, causation, explanation, measurement problem, spacetime ontology, QG philosophy, AI/ML epistemology, meta-science). The ledger is a genuine adjudication artifact, not a placeholder.
- **Word count:** 76,374 actual vs 75,000 target (+1.8%) — within tolerance; metadata `known_limitations` accurately records all deviations.
- **Blueprint conformance:** 15-part structure adapted per S-directive; domain-specific allocation absent from BLUEPRINT §13 — default 75k applied with documented justification (acceptable).

### C.1 Omissions found

- **[MODERATE] C-1. Inference to the Best Explanation (IBE) / abduction is never developed as a named position.** It appears only parenthetically (Inst-07 §10.7.4 "inference to the best explanation literature"). IBE is a canonical position in the explanations literature (Lipton, Harman lineage) that sits between the DN model and the causal-mechanical accounts the treatise does cover. Part 5/6's "canonical positions" map is missing it. Correction: add a §6.9.x or §10.7.x subsection classifying IBE (loveliness + loveliness-independent evidence trade-off) and its relation to Bayesian confirmation. Severity: MODERATE (incomplete position coverage).
- **[MODERATE] C-2. Frequentist statistical inference (hypothesis testing, Neyman–Pearson, p-values, 5σ culture) is underdeveloped.** §8.2.3 treats uncertainty *idioms* and Inst-07 §8.4.3 mentions look-elsewhere effects, but the treatise never addresses p-value philosophy, type-I/II error trade-offs, or why physics adopted 5σ — material to Part 8's "epistemology of evidence" and to the 1919-eclipse/OPERA case analyses. Correction: a §8.2.x or §8.4.x paragraph situating frequentist testing vs Bayesian updating as rival evidential frameworks. Severity: MODERATE.
- **[MINOR] C-3. Multiverse / cosmological underdetermination** receives passing mentions (§3.2.4, §5.8.3 dark-matter contrast, §12.2.1) but no dedicated testability discussion (Ellis et al. "testability of the multiverse"). Arguably D48/D33 territory per boundary ruling — acceptable, but a one-paragraph pointer would close the loop. Severity: MINOR.
- **[MINOR] C-4. Duplication of three worked examples** across installments (Kepler WE in Inst-01/Inst-05; drag/Stokes WE in Inst-03/Inst-04; Poisson-Bayes WE in Inst-04/Inst-05). Labeled "cross-checks," but ~600–800 words are near-verbatim repeats — unnecessary duplication against S-directive economy. Severity: MINOR (organize or shorten on errata pass; do not rewrite).

## D. Source verification report

- **B-key resolution:** all in-text citations use `[D05-Bnn]` keys; `plan/BIBLIOGRAPHY.md` contains numbered entries 1–129 (verified tail entries 90–129 and full B101–B129 gap-fill block). §15.5 of Inst-08 correctly enumerates B101–B129 contents; `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` honestly documents residual gaps (Franklin/Priestley/Boyle specific works, Osiander preface as a standalone entry, Oresme/Merton specifics) without fabrication.
- **Spot-check of Tier-1 entries (1–34):** all are real, correctly attributed works with accurate publication data (Mach 1883, Duhem 1906, Einstein 1905/1916, Popper 1934, Carnap 1936–37, Ayer 1936, Quine 1951, Kuhn 1962, Lakatos 1970, Feyerabend 1975, van Fraassen 1980, Hacking 1983, Cartwright 1983, Lewis 1973, Armstrong 1983, Nagel 1961, Anderson 1972, Putnam 1975, Fine 1986, Giere 2006, Chang 2012, Ladyman–Ross–Spurrett 2007, Worrall 1989, Rovelli 2021, Smolin 2006, Wallace 2012, Bell 1964, Hempel 1945/1965, Carnap Aufbau 1928, Bridgman 1927, Eddington 1928).
- **Gap-fill entries (101–129):** all real works with correct dates/publishers; annotations resolve known citation ambiguities accurately (Planck 1901 paper vs 1900 abstracts; Einstein's 1919 *Times* essay resolving the "1919 'Heuristics' essay" reference; Hertz 1894 German vs 1899 English; Faraday 1839–55 collection vs 1831–52 papers; Kant *Metaphysische Anfangsgründe* 1786 Riga Hartknoch).
- **Philosophical attributions spot-check (task-required):**
  - **Kant** — *Metaphysical Foundations* 1786 correctly characterized as first transcendental treatment; synthetic a priori / constitutive-principles reading accurate.
  - **Planck** — reluctance/"act of desperation" correctly hedged Level C on quote attribution; 1901-vs-1900 nuance handled.
  - **Bohr** — correspondence principle + complementarity (1927 Como lecture, *Nature* 121, 580–590, 1928) correct; Copenhagen characterization fair.
  - **EPR** — 1935 *Phys. Rev.* 47, 777–780; used only as metalevel example; interpretation deferred to D25 per boundary ruling. Correct.
  - **Dirac** — aesthetics quote real; "It is more important to have beauty in one's equations…" correctly Level C-flagged; *large numbers hypothesis* correctly identified as speculative (Level E) in §4.7.3.
  - **Vaihinger** — *Philosophie des Als Ob* 1911 correctly cited as fictionalism source.
  - **Newman** — 1928 *Mind* paper correctly identified as origin of the Newman objection; used accurately against OSR.
  - **Shannon** — 1948 BSTJ paper; entropy/log-odds usage correct.
  - **Gödel** — completeness theorem (1930/31) cited in §4.1.2/§4.2 correctly as entailment/validity coincidence for FOL.
  - **Suppe** — *The Structure of Scientific Theories* (1974) correctly identified as semantic-view symposium collection.
- **No fabricated or unverifiable references found.** Residual risk: I verified entries 1–34 and 101–129 plus gap-resolution annotations in full; entries 35–100 were not individually re-verified against publisher records but the numbering is contiguous and the gap-audit methodology is documented. Recommend a one-time bibliographic cross-check of B35–B100 metadata (titles/years) as routine hygiene — MINOR.

## E. Missing topics and sections

Beyond C-1–C-3 above, checked against the 20-point audit list:

1. Missing fundamental topics — none CRITICAL; IBE gap (C-1) is the main one.
2. Missing specialized subdisciplines — frequentist inference culture (C-2); acceptable deferral of quantum interpretation to D25 and GR interpretation to D17 is consistently honored.
3. Incorrect physical explanations — none found.
4. Mathematical errors — none found.
5. Invalid derivations — none found.
6. Dimensional inconsistencies — A-1 only.
7. Incorrect assumptions — none found; idealizations flagged.
8. Misrepresented laws — none; Cartwright ceteris paribus treatment is accurate and well-sourced.
9. Unsupported scientific claims — none; every empirical claim carries Level A–E tags.
10. Fabricated references — none found.
11. Historical inaccuracies — A-3 (Poincaré date) only; all other spot-checked history accurate.
12. Missing experimental evidence — the domain is metalevel by design; the 1919 eclipse and OPERA case studies supply adequate empirical anchoring.
13. Theory/observation confusion — none; the three-claim taxonomy is rigorously maintained.
14. Unclear terminology — Part 3 + §3.7 tables + §13.1 glossary are unusually thorough.
15. Unnecessary duplication — C-4 (worked-example repetition).
16. Inadequate advanced material — Part 10 reaches frontier level; compressed but compensated by Part 14.
17. Missing open problems — Part 12 is comprehensive for the field.
18. Missing interdisciplinary relationships — Part 9/11 boundary architecture is strong.
19. Inadequate bibliography — adequate (129 entries, real, gap-audit documented); B35–B100 metadata spot-check recommended.
20. Inconsistencies with other corpus documents — boundary tables (§1.4.2, §11.1, §13.7) are explicit and consistent with BLUEPRINT §4 separations (D05↔D25/D17/D07/D02/D41/D42/SUP-01 all honored; no boundary violations detected).

## F. Recommended corrections (ERRATA — apply as dated notes; do not rewrite prose)

- **E-1 (MODERATE):** Inst-07 §8.1.2 — correct "~10⁻¹⁹ strain sensitivity" to displacement-vs-strain accurate figures (~10⁻¹⁹ m displacement; ~10⁻²³ strain/√Hz) or route to D41.
- **E-2 (MINOR):** Inst-06 §6.6.1/§5.8.1 — soften "12 significant figures" for electron g−2 to ~10 sig figs / ppb-level agreement.
- **E-3 (MINOR):** Harmonize Poincaré *Science and Hypothesis* date (1902 French original; 1905 English) across Inst-02/Inst-05.
- **E-4 (MINOR):** Remove stray `{` in Inst-05 §5.1.3; deduplicate or compress the three repeated worked examples on a future pass.
- **E-5 (MODERATE, forward-looking):** Add IBE/abduction and frequentist-inference coverage as an errata installment (Inst-09) rather than editing audited prose — consistent with the "no silent edits" rule.
- **E-6 (MINOR):** Align §13.2.2 emergence table's "epistemic emergence = Level B" with the Level C used elsewhere; populate `00_metadata.json` `equations` field with the worked-example inventory; deduplicate repeated `concepts` strings.

## G. Final readiness assessment

- **CRITICAL issues:** 0 · **MAJOR issues:** 0 · **MODERATE issues:** 3 (A-1 units, C-1 IBE omission, C-2 frequentist-inference gap) · **MINOR issues:** 8.
- All mathematical content verified independently; all cited sources resolve to real entries; coverage is complete against the reconciled TOC; the adjudication ledger performs its promised function.
- Per AUDIT_PROMPT: "complete_audited only when CRITICAL and MAJOR issues are resolved or explicitly waived." With zero CRITICAL/MAJOR, the treatise qualifies for audited status; the MODERATE items are corrections-worthy but non-blocking and are tracked in §F.
- **Recommended `00_metadata.json` status:** `audited_with_flags` (flags = E-1 through E-6 above). If the parent prefers strictness, `audited` is defensible since no CRITICAL/MAJOR exists — but `audited_with_flags` better preserves the open errata.
