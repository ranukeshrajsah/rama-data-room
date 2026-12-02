---
title: "PHYS-D41 EXPERIMENTAL PHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/audit/PHYS-D41_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (auditor did not write the installments)"
scope_audited: "all 15 installments (106,218 words cumulative, `wc -w`-verified), `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, `00_metadata.json`, `MASTER_DIRECTIVE.md`, `BLUEPRINT.md`, `standards/AUDIT_PROMPT.md`."
note_on_spot_check_targets: "the commissioning brief cited several worked examples by installment number that do not exist at those locations. The actual worked examples were located and audited instead; mapping is given in §A.3. No TG-51/D_w example exists anywhere in the treatise (clinical dosimetry is correctly deferred to D40/IAEA TRS-398 [D41-B50]); no τ_s = 10 µs deadtime example exists (actual examples: Inst-02 §3.3 τ = 250 µs Geiger; Inst-04 §4.4 τ = 1 µs scintillation); no \"PE resolution 2.0 keV @ 662 keV\" example "
---
# PHYS-D41 EXPERIMENTAL PHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (auditor did not write the installments)
**Scope audited:** all 15 installments (106,218 words cumulative, `wc -w`-verified), `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, `00_metadata.json`, `MASTER_DIRECTIVE.md`, `BLUEPRINT.md`, `standards/AUDIT_PROMPT.md`.
**Note on spot-check targets:** the commissioning brief cited several worked examples by installment number that do not exist at those locations. The actual worked examples were located and audited instead; mapping is given in §A.3. No TG-51/D_w example exists anywhere in the treatise (clinical dosimetry is correctly deferred to D40/IAEA TRS-398 [D41-B50]); no τ_s = 10 µs deadtime example exists (actual examples: Inst-02 §3.3 τ = 250 µs Geiger; Inst-04 §4.4 τ = 1 µs scintillation); no "PE resolution 2.0 keV @ 662 keV" example exists (actual: Inst-09 §8.9 HPGe U(k=2) ≈ 3.0 keV @ 662 keV); the S = 0.1/day, B = 10/day rare-event example is in Inst-14 §12.5, not Inst-12; the systematic-floor sensitivity example is Inst-13 §11.2/§11.3 Worked Example 11.1, not Inst-13-as-briefed.

---

## A. Scientific accuracy report

### A.1 Method

All worked examples and inline numerical checks in Inst-01–Inst-14 were located (grep for "Worked Example"/"worked check") and recomputed independently, including unit checks. Citation keys [D41-Bnn] were extracted corpus-wide and resolved against `plan/BIBLIOGRAPHY.md` (entries 1–79; B-numbers map positionally to list entries — verified: B24 = Lutz et al., B29 = Knoll, B45 = GUM, B50 = IAEA TRS-398, B56 = DPHEP, B74 = IEEE 1241, B79 = Birks).

### A.2 Worked-example verification results

| Example | Location | Result |
|---|---|---|
| Michelson–Morley fringe shift ΔN ≈ 0.37 | Inst-01 §2.x Ex 2.1 | PASS — 2Lv²/(c²λ) = 0.369; units and 1887 narrative correct |
| Cavendish torsion-balance amplification | Inst-01 Ex 2.2 | PASS (order-of-magnitude, Level C flagged) |
| Geiger deadtime τ = 250 µs, r_obs = 2×10³ → r_true = 4×10³ s⁻¹ | Inst-02 §3.3 Ex 3.1 | PASS primary; **FAIL on paralyzable cross-check — see E-1** |
| Fisher information Poisson rate I = T/r, σ = 0.527 s⁻¹ | Inst-03 §4.x Ex 4.1 | PASS |
| Pendulum g propagation u(g) = 1.356×10⁻⁴ m/s² | Inst-03 Ex 4.2 | PASS — derivatives, units, covariance discussion correct |
| Johnson-noise ENC ≈ 402 e⁻ | Inst-04 §4.9 Ex 4.3 | PASS — v_n = 12.9 µV, Q_n = 6.4×10⁻¹⁷ C |
| Non-paralyzable deadtime 8.5×10⁵ cps @ τ = 1 µs → 5.67×10⁶ | Inst-04 §4.11 Ex 4.4 | PASS — inversion, forward check, and the *correct* paralyzable-max-rate argument (1/eτ = 3.7×10⁵ < r_obs) |
| Trials factor 5σ over 10⁶ windows → p_global ≈ 0.25, z ≈ 0.67σ | Inst-04 §4.13 Ex 4.5 | PASS |
| 14-bit ADC quantization: Δ = 0.305 mV, SNR_q = 86.0 dB, OSR → ~113 dB | Inst-04 §5.2 Ex 5.1 | PASS (effective bits ≈ 18.8, text says ~18.6 — trivial rounding, ignored) |
| Silicon depletion W ≈ 805 µm, V_fd ≈ 69.6 V, Q ≈ 245 fC, σ_E/E ≈ 0.028% | Inst-05 §5.4 Ex 5.1 | PASS numerically; **idealization caveat — see E-5** |
| Calorimeter resolution budget (18.0% / 3.5% / 1.13% at 1/10/100 GeV) | Inst-05 §5.9 Ex 5.2 | PASS — quadrature sums and crossover E* = 2.25 GeV correct |
| LHC IP spot size 14.9 µm, divergence 27 µrad, brightness 5.6×10⁴ | Inst-06 §5.10 Ex 6.1 | PASS — γ = 7463, ε = 4.02×10⁻¹⁰ m·rad, product-rule check consistent |
| LHe boil-off 24 mg/s, 0.191 cm³/s, 16.5 L/day (~3.3%/day on 500 L) | Inst-06 §5.12 Ex 6.3 | PASS — all three stages unit-checked; Kapitza inline check (2 mK/µW) correct |
| Bayesian Gamma(9, 3600) credible interval [1.14, 4.38]×10⁻³ s⁻¹ | Inst-07 §6.7 Ex 7.1 | PASS final values; **garbled editing remnant in part (d) — see E-3** |
| Cherenkov in water n = 1.33: γ_thr = 1.517, T_thr = 0.264 MeV, θ_max = 41.2°, yield ≈ 210 ph/cm | Inst-08 §7.1 Ex 8.1 | PASS — 1−1/n² = 0.4347, 490·sin²θ ≈ 212 consistent with Frank–Tamm class value |
| PMT single-photoelectron Q = 0.168 pC | Inst-08 §7.4 inline | PASS with notation caveat — see E-8 |
| ⁶⁰Co activity 1 mg → 4.19×10¹⁰ Bq ≈ 1.13 Ci | Inst-09 §8.7 Ex 8.1 | PASS — matches ~1.1 Ci/mg rule-of-thumb |
| HPGe calibration E = 0.10002·ch − 0.1 keV, u_c ≈ 1.5 keV, U(k=2) ≈ 3.0 keV @ 662 keV, Compton edge ≈ 478 keV | Inst-09 §8.9 Ex 8.2 | PASS — all arithmetic and the Compton-edge formula verified |
| TOF π/K at 2 GeV/c, L = 2 m → Δt ≈ 184 ps | Inst-10 §8.10 Ex 8.3 | PASS — 1/β values, σ_t ≲ 31 ps reasoning consistent |
| Solenoid quench U = 5 kJ, τ = 2 s, V = 50 V, P = 5 kW | Inst-10 §8.13 Ex 8.4 | PASS |
| Molecular-flow aperture C ≈ 9.3 L/s, S_eff ≈ 1.65 L/s | Inst-10 §8.14 Ex 8.5 | PASS — series conductance arithmetic correct |
| Vibration isolation f₀ = 2 Hz, k ≈ 79 kN/m, T ≈ 0.04 @ 10 Hz | Inst-10 §8.17 Ex 8.6 | PASS |
| ALARA dose falloff 2 mSv/h → 20 µSv/h, budgets 50 h / 1000 h | Inst-10 §8.18 Ex 8.7 | PASS |
| NaI(Tl) 140.5 keV resolution floor FWHM ≈ 10.2% | Inst-11 §9.1 Ex 9.1 | PASS — N_pe ≈ 534, 2.355·4.3% ≈ 10.1% (text 10.2%, fine) |
| Kibble balance P_mech = 4.90 mW vs P_elec = 5.00 mW (~2%) | Inst-11 §9.6 Ex 9.2 | PASS |
| TES ΔE ≈ 2.355·√(4k_BT²C) = 5.5 eV (C = 1 pJ/K, T = 50 mK, α = 100) | Inst-12 §10.3 Ex 10.1 | PASS — arithmetic 8.76×10⁻¹⁹ J = 5.46 eV verified; α-approximation honestly flagged Level B |
| ³He tube ε = 1−e^(−nσL) = 99.5% (4 atm, 10 cm, σ = 5333 b) | Inst-12 §10.11 Ex 10.2 | PASS — n = 9.79×10²⁵ m⁻³, nσL = 5.22, 1−e^−5.22 = 0.9946; cross section is correct Level-A thermal value |
| Rare-event discrimination floor: t = 9B/S² = 9000 d → t' = 111 d | Inst-14 §12.5 | PASS — including the 9× systematic-ratio observation |
| Systematic-floor sensitivity A (0.51%) vs B (1.00%) | Inst-13 §11.2/§11.3 Ex 11.1 | PASS — quadrature arithmetic correct |

### A.3 Verdict on scientific accuracy

No CRITICAL errors found. The physics is sound throughout: the correct deadtime/paralyzable treatment appears in Inst-04 even though Inst-02's cross-check contradicts it; all constants, cross sections (³He 5333 b, ¹⁰B 3840 b, ⁶Li 940 b, ²³⁵U 585 b, Compton edge formula, Bethe–Bloch form, Town­send M = e^{αd}, Birks' law, Highland θ₀, Frank–Tamm yield, calorimeter a⊕b⊕c/E, emittance/Twiss relations, vacuum conductance, dilution-fridge and TES scaling) are stated correctly at the level claimed. Evidence-level tagging (A–E) is applied consistently and the Level B/C typical-class caveats are honest. One MAJOR factual error and several MODERATE/MINOR items are catalogued in §E.

## B. Mathematical integrity report

- Derivations shown are valid: Bethe–Bloch stated with constant K = 0.307075 MeV·mol⁻¹·cm² (correct); Klein–Nishina/Compton edge correct; GUM propagation law with covariance term correct; Fisher-information/CR-bound evaluation for Poisson rate correct (I = T/r, Var = r/T); χ²/dof, Wilks, CLs, Feldman–Cousins correctly characterized; queueing (M/M/1, M/D/1, Little's law, ρ → 1 divergence) correct; non-paralyzable/paralyzable deadtime formulas correct in Inst-04 and Inst-13's recipe table.
- **E-1 (Inst-02 §3.3, Worked Example 3.1):** the paralyzable cross-check asserts a solution r_true ≈ 3.4×10³ s⁻¹ for r_obs = 2.0×10³ s⁻¹, τ = 250 µs. This is impossible: the paralyzable model's maximum observable rate is 1/(eτ) = 1/(2.718×2.5×10⁻⁴) ≈ 1.47×10³ s⁻¹ < r_obs. There is no paralyzable solution; the correct conclusion — which Inst-04 Ex 4.4 reaches properly — is that the paralyzable model is *ruled out* by the observation. Severity: **MODERATE** (a false numeric claim inside a worked example; primary result unaffected).
- **E-3 (Inst-07 §6.7, Worked Example 7.1(d)):** contains an editing remnant — "gives approximately [8.9/3600, 15.8/3600]·... i.e., [2.47×10⁻³·..." — whose lower value (2.47×10⁻³) contradicts the correct Garwood derivation immediately following ([9.6×10⁻⁴, 4.38×10⁻³]). The final stated interval is correct; the stray text is wrong. Severity: **MODERATE** (editorial-mathematical artifact; must be cleaned).
- Dimensional consistency: unit checks are present and correct in essentially every worked example; no dimensional inconsistencies found.
- **E-10 (Inst-04 §5.2, Ex 5.1):** effective in-band bits quoted "~18.6"; 113.0 dB / 6.02 ≈ 18.8 bits. Trivial; noted only for completeness. Severity: **MINOR**.

## C. Coverage and completeness report

- **All 15 parts delivered.** Parts 1–12 map to Inst-01–14 exactly per TOC_AND_ALLOCATION ACTUAL MAPPING; Parts 13–15 delivered (compressed) in Inst-15. Every planned subsection §§x.y in the TOC exists in the installments; no planned section was silently dropped.
- **Compressed Parts 13–15:** documented in Inst-14/15 headers and `00_metadata.json`. Consequences: (i) glossary is ~110 grouped terms vs ~300 planned — Part 3 §§3.1–3.10 remains the definitional authority, so the loss is lookup convenience, not content; (ii) §13.8 "statistical tables" are recipes + pointers to standard texts rather than printed χ²/Poisson tables — defensible for a 106k-word monograph; (iii) equation index = Table 5.1 (25 entries) + practice-level table — adequate but thinner than "all tagged equations" ambition.
- **Coverage verdict:** complete for the TOC as written; the compression is disclosed, not concealed. No missing fundamental or specialized topics identified within the D41 boundary; domain-specific material is correctly deferred (D04/D05/D15/D20/D22/D23/D25/D40/D42/D44/D45 cross-refs consistent with BLUEPRINT §4.1 and RECONNAISSANCE boundary table).
- **Word count:** 106,218 vs planned 75,000 and MASTER_DIRECTIVE maximum target 100,000 — ~6% over the directive ceiling. The overage is documented and justified in `00_metadata.json` (target_revision_note) and Inst-14/15 headers; administratively acceptable but should be reflected in any corpus-level index. Severity: **MINOR**.

## D. Source verification report

- **Key resolution:** every in-text [D41-Bnn] key resolves to a real entry in `plan/BIBLIOGRAPHY.md` (B1–B79); no orphan keys; no keys > B79; no fabricated DOIs observed in the plan file (the 2026-11-24 additions B71–B79 carry verified DOIs).
- **[D41-B24] waiver:** the Inst-15 §15.2 waiver is **adjudicated APPROVED**. The bibliography entry (Lutz et al., NIM A 273 (1988) 511–516) could not be verified; Inst-15's documentation of the failed verification (real Lutz-era papers exist at other pages of NIM A 273) is credible and consistent with the metadata record since Inst-03. The treatise cites the silicon-detector era via verified texts instead (B33/B34/B36). **Recommended action:** mark entry 24 "WAIVED — unverifiable" in `plan/BIBLIOGRAPHY.md` itself (currently unmarked there, contradicting §15.2's claim that "the bibliography entry is marked WAIVED"), or replace with the confirmed-real Richter & Lutz MIDEM 1999 tutorial as §15.2 suggests. Severity of current state: **MINOR**.
- **Uncited bibliography entries:** B4 (Galileo, *Discorsi*) and B5 (Newton, *Opticks*) are discussed by name in Part 2 and listed in Part 15 but carry no in-text key anywhere. B24 is waived by design. Severity: **MINOR**.
- **Residual named-uncited register (Inst-15 §15.3):** ~15 categories of real, correctly-identified literature (accelerator/facility TDRs, LGAD/ML-trigger papers, standards detail — IEC 62244, ISO/IEC 17025, ISO 14644, ASTM E595, 10 CFR 20/IAEA SSR, ECSS/NASA-STD — metrology detail — Kibble-balance primaries, Lounasmaa, ENSDF/CIPM-K/BIPM-SIR, quantum formalism — QND/cavity-QED, Wilkinson-2016 FAIR) remain named-but-uncited. **Adjudication: WAIVE at this stage.** The register is honest, the claims are correctly hedged ("named, not cited"), and nothing in the prose depends on these keys for correctness. Recommend a future bibliography-maintenance pass add the highest-value subset as B80+ (suggested priority: Lounasmaa *Cryogenics*; Wilkinson et al. 2016 FAIR, arXiv:1611.07686 — already DOI-verified at Inst-14; ISO/IEC 17025:2017; IEC 62244; ASTM E595; one LHC/HL-LHC DAQ TDR; NIST-4/BIPM Kibble papers). Severity: **MINOR** (bibliographic completeness, not accuracy).
- **Bibliography adequacy:** 79 verified entries across four tiers adequately supports a methodology treatise; primary sources for landmark experiments are present and correctly attributed (Bacon, Boyle, Hooke, Cavendish, Michelson–Morley, Rutherford, Geiger–Marsden, Millikan, Cockcroft–Walton, Frisch–Petry, Glaser, Nygren, Boyle–Smith, Irwin, Gol'tsman, Natarajan). Historical attributions checked: Millikan selective-data caveat (§2.12) is honest; Geiger-counter credit handled correctly.

## E. Findings register (severity-classified)

| # | Location | Finding | Severity |
|---|---|---|---|
| E-1 | Inst-02 §3.3, Worked Example 3.1 (paralyzable cross-check) | Claims a paralyzable solution r_true ≈ 3.4×10³ s⁻¹ exists for r_obs = 2.0×10³ s⁻¹, τ = 250 µs; none exists (max observable paralyzable rate 1/eτ ≈ 1.47×10³ s⁻¹). Correct conclusion: paralyzable model ruled out — as Inst-04 Ex 4.4 states properly. | MODERATE |
| E-2 | Inst-15 §13.2 equation index; §13.5 units/conventions | "σ(²³⁴U fission) = 585 b" mislabels the isotope — 585 b is ²³⁵U thermal fission (ENDF ≈ 584 b); ²³⁴U σ_f,th ≈ 0.28 b (verify vs ENDF/B-VIII). Separately, "²³⁸U 2.7 b" in §13.5 is the thermal *capture* cross section; ²³⁸U thermal fission is threshold-suppressed (~0). Reference-archive nuclear data must be exact. | **MAJOR** |
| E-3 | Inst-07 §6.7, Worked Example 7.1(d) | Editing remnant "[8.9/3600, 15.8/3600]·... i.e., [2.47×10⁻³·..." contradicts the correct Garwood interval [9.6×10⁻⁴, 4.38×10⁻³] derived in the same paragraph. Final interval is correct. | MODERATE |
| E-4 | Inst-11 §9.1, Worked Example 9.1 parenthetical | "(the 1.6% floor vs ~6% real for HPGe...)" misattributes the NaI(Tl) photostatistics figures to HPGe; HPGe class resolution is ~0.1–0.2% (correctly stated in §9.2 of the same installment). Should read NaI(Tl)/scintillator. | MINOR |
| E-5 | Inst-05 §5.4, Worked Example 5.1 | 5.5 MeV α assumed to "deposit its full energy uniformly" through a 300 µm Si detector; α range in Si ≈ 20–30 µm and deposition follows the Bragg curve (§5.3). Numbers are internally consistent; the uniform-deposition idealization is physically loose (flagged Level B, but worth a caveat). | MINOR |
| E-6 | Inst-15 §15.2 vs plan/BIBLIOGRAPHY.md entry 24 | §15.2 states the B24 entry "is marked WAIVED"; the plan file entry carries only "verify exact pagination at drafting" — no waiver mark. Documentation inconsistency. | MINOR |
| E-7 | plan/BIBLIOGRAPHY.md entries 4, 5 | Galileo *Discorsi* (B4) and Newton *Opticks* (B5) discussed in Part 2 but never cited by key. | MINOR |
| E-8 | Inst-08 §7.4 inline check | "~3.4 mV·μs-scale pulse" notation is ambiguous (mV·µs reads as an area); value is self-consistent only for a ~ns-scale PMT pulse (Q·R = 8.4×10⁻¹² V·s). Clarify wording. | MINOR |
| E-9 | Inst-15 §13.1 | Glossary ~110 grouped terms vs ~300 planned; Part 13 compression documented. Acceptable, but the archive's lookup value is reduced. | MODERATE (documented compression; borderline MINOR) |
| E-10 | Inst-04 §5.2, Ex 5.1 | "~18.6 bits" should be ~18.8 (113.0/6.02). | MINOR |
| E-11 | 00_metadata.json / corpus level | 106,218 words exceeds MASTER_DIRECTIVE 100k maximum target by ~6%; revision documented but corpus index should carry the note. | MINOR |
| E-12 | Inst-15 §15.3 register | ~15 categories of named-uncited literature; adjudicated WAIVED for this stage (see §D). | MINOR |

## F. Recommended corrections (ERRATA list — apply as dated correction notes; do not rewrite installment prose)

1. **E-1:** in Inst-02 §3.3 Worked Example 3.1, replace the paralyzable cross-check sentence with: "r_obs = 2.0×10³ s⁻¹ exceeds the paralyzable model's maximum observable rate 1/(eτ) ≈ 1.47×10³ s⁻¹, so the paralyzable model is ruled out — the two models are discriminated by whether r_obs exceeds 1/(eτ), as worked in Inst-04 §4.11." (Or add a footnote/erratum line; do not silently edit.)
2. **E-2:** in Inst-15 §13.2, correct "σ(²³⁴U fission) = 585 b" → "σ_f(²³⁵U, thermal) = 585 b" (and verify ²³⁴U value against ENDF before quoting); in §13.5 clarify "²³⁸U 2.7 b" as capture σ_γ (thermal fission ≈ 0, threshold ~1.1 MeV).
3. **E-3:** delete the garbled remnant in Inst-07 Ex 7.1(d) between "construction) gives approximately" and "— evaluated via the same chi-square limits".
4. **E-4:** Inst-11 Ex 9.1 — change "for HPGe" → "for NaI(Tl)".
5. **E-6:** add "WAIVED — pagination unverifiable (Inst-15 §15.2)" to plan/BIBLIOGRAPHY.md entry 24, or substitute Richter & Lutz, MIDEM 1999.
6. **E-7:** add [D41-B4] and [D41-B5] keys at the Galileo/Opticks mentions in Inst-01/Inst-02 Part-2 text (one-word additions).
7. **E-8/E-10:** wording/rounding touch-ups in Inst-08 §7.4 and Inst-04 §5.2.
8. **E-5:** optional one-clause caveat in Inst-05 Ex 5.1 noting the α range ≪ thickness and uniform-deposition idealization.
9. **E-9/E-11/E-12:** no prose change required; record in metadata/audit trail.

## G. Final readiness assessment

- **Scientific accuracy:** sound; one MAJOR factual error (isotope mislabel in the reference archive, E-2) and one MODERATE mathematical artifact (E-1) plus one MODERATE editorial-mathematical remnant (E-3).
- **Mathematical integrity:** strong — all load-bearing formulas verified; errors are localized.
- **Coverage:** complete vs TOC; Parts 13–15 compression disclosed.
- **Sources:** 79 verified keys, all resolving; B24 waiver approved; residual register waived with documented disposition.
- **Verdict: `audited_with_flags`.** The treatise is scientifically sound and ready for use, but per AUDIT_PROMPT the `complete_audited` status requires CRITICAL/MAJOR issues resolved or explicitly waived — E-2 (MAJOR) is unresolved. Applying ERRATA items 1–4 (E-1, E-2, E-3, E-4) is a small, mechanical fix; after those dated correction notes are entered, the treatise qualifies for `complete_audited`. No installment prose rewrite is required or recommended.
