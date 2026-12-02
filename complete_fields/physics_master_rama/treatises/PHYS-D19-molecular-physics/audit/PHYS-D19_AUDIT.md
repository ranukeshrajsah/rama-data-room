---
title: "PHYS-D19 MOLECULAR PHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D19-molecular-physics/audit/PHYS-D19_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass (AUDIT_PROMPT.md protocol) · **Scope:** `installments/PHYS-D19-Inst-01.md` … `PHYS-D19-Inst-10.md`, `plan/` (RECONNAISSANCE, TOC_AND_ALLOCATION, BIBLIOGRAPHY), `00_metadata.json`, MASTER_DIRECTIVE.md, BLUEPRINT.md, standards/STANDARDS_ADDENDUM.md."
inputs_verified: "10 installments, all 15 parts claimed present; `wc -w` totals consistent with metadata `actual_words = 77,679` (+3.6% vs 75,000 target, within the 50k–100k directive band; deviation documented in TOC_AND_ALLOCATION \"ACTUAL MAPPING\")."
---
# PHYS-D19 MOLECULAR PHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass (AUDIT_PROMPT.md protocol) · **Scope:** `installments/PHYS-D19-Inst-01.md` … `PHYS-D19-Inst-10.md`, `plan/` (RECONNAISSANCE, TOC_AND_ALLOCATION, BIBLIOGRAPHY), `00_metadata.json`, MASTER_DIRECTIVE.md, BLUEPRINT.md, standards/STANDARDS_ADDENDUM.md.

**Inputs verified:** 10 installments, all 15 parts claimed present; `wc -w` totals consistent with metadata `actual_words = 77,679` (+3.6% vs 75,000 target, within the 50k–100k directive band; deviation documented in TOC_AND_ALLOCATION "ACTUAL MAPPING").

---

## A. Scientific accuracy report

### A.1 Worked-example verification (all spot-checks recomputed independently)

| Location | Claim | Independent check | Verdict |
|---|---|---|---|
| Inst-01 §1.6.1 | CO B = h/(8π²μr_e²) ≈ 57.9 GHz ≈ 1.931 cm⁻¹ | Recomputed: 57.92 GHz, 1.9321 cm⁻¹ (integer masses 12/16) | PASS (0.04% vs quoted "~0.02%" — rounding only) |
| Inst-01 §1.6.1 | LJ r_min = 2^{1/6}σ ≈ 1.122σ, Ar σ=3.4 Å → 3.82 Å | 2^{1/6}=1.1225, ×3.4=3.82 Å | PASS |
| Inst-02 §3.6.1 | HCl k = μω² ≈ 516 N/m = 5.16 mdyn/Å | Recomputed: 516.6 N/m | PASS |
| Inst-02 §3.6.1 | DCl isotope check ν̃(DCl)/ν̃(HCl) ≈ √(μ_HCl/μ_DCl) ≈ 0.717 → ν̃ ≈ 2091 cm⁻¹ | √(0.980/1.904)=0.717 ✓, but 0.717×ω_e(2990.9)=2146 cm⁻¹, not 2091 — the observed 2090.9 cm⁻¹ is the *fundamental* ν₀ = ω_e − 2ω_ex_e, a different quantity (see E-03) | PARTIAL — like-for-like mismatch |
| Inst-03 §4.7.1 | CO B_e = 1.9313, B_0 = 1.92253 cm⁻¹; J=1→0 at 115.28 GHz; D correction ~0.7 MHz | B_e recomputed from r_e=1.1283 Å: 1.9314 cm⁻¹ ✓; 2B_0·c = 115.272 GHz ✓; −4D_0 ≈ 2.4e-5 cm⁻¹ ≈ 0.73 MHz ✓ | PASS |
| Inst-04 §5.7.4 | H+H₂ TST estimate "few×10⁻¹⁸ cm³/s … ~10⁻¹⁵" vs "measured thermal rate ~10⁻¹²–10⁻¹⁰ cm³/s" | Arithmetic internally consistent (exp(−0.45eV/kT)=2.8e-8, k_BT/h=6.21e12). The quoted *measured* range appears ~1–2 orders too high — literature thermal rate of H+H₂ at 300 K is ~10⁻¹³–10⁻¹⁴ cm³/s (tunneling-dominated); Level C flag is appropriate but the comparison figure should be verified | FLAG (see E-06) |
| Inst-06 §7.3.5 | NH₃ inversion Δν̃ ≈ 0.79 cm⁻¹ → ν = c·Δν̃ ≈ 23.7 GHz ≈ maser 23.87 GHz | c·0.79 = 23.68 GHz ✓; however the text labels this "the J = K = 1 inversion transition used by the ammonia maser" — the maser actually uses the **J=K=3** inversion doublet at 23.870 GHz; J=K=1 lies at ~23.69 GHz (see E-02) | PARTIAL — quantum-number mislabel |
| Inst-06 §7.1.1 | Ethane barrier ~12 kJ/mol ≈ 1000 cm⁻¹; butane gauche–anti ~3.8 kJ/mol ≈ 0.9 kcal/mol | 12 kJ/mol ≈ 1003 cm⁻¹ ✓; 3.8 kJ/mol = 0.908 kcal/mol ✓ (Level B flags present) | PASS |
| Inst-07 §8.7.3 | CO J=1→0: ν = 115.27 GHz; Δν_D ≈ 270 kHz at 300 K; γ_L ≈ 0.07 cm⁻¹/atm → 2.1 GHz; ratio ~10⁴ | Recomputed Δν_D = 270.2 kHz ✓; 0.07 cm⁻¹·atm⁻¹ × c = 2.10 GHz ✓; ratio 2.1e9/2.7e5 ≈ 7.8×10³ ≈ 10⁴ ✓ | PASS |
| Inst-08 §9.1 | CO₂ ν₃ Doppler width at 296 K: Δν̃_D ≈ 4.4×10⁻³ cm⁻¹ ≈ 130 MHz vs Lorentz ~0.1 cm⁻¹ (~25×) | Recomputed √(8ln2·kT/mc²) = 1.86×10⁻⁶, Δν̃_D = 4.36×10⁻³ cm⁻¹ = 130.8 MHz ✓; 0.1/0.0044 ≈ 23–25× ✓ | PASS |
| Inst-09 §10.7.3 | 10⁻¹⁸ clock: ν̃ = 2170 cm⁻¹ → ν = 65.1 THz; Δν = 65 µHz; τ ~ 2400 s | ν = 6.505×10¹³ Hz = 65.05 THz ✓; Δν = 65.05 µHz ✓; τ = 1/(2πΔν) = 2453 s ≈ 2400 s ✓ | PASS |
| Inst-10 §13.1 | CO B_e worked example = 1.9314 cm⁻¹ vs spectroscopic 1.9313 (0.005%) | Recomputed with stated isotopic masses: 1.93136 cm⁻¹ ✓ | PASS |

### A.2 Other scientific checks

- §5.2.1 Kratzer/Dunham constants, Watson Hamiltonian structure, Dunham coefficient identifications (Y_10≈ω_e, Y_01≈B_e, Y_11≈−α_e, Y_02≈−D_e) — correct.
- §5.1.2 BO expansion, diagonal BO correction ∝1/M, nonadiabatic coupling divergence near conical intersections — correct.
- §5.5 LJ/Morse/Buckingham forms, combining rules, C₆ dispersion scaling — correct.
- §5.7 TST k = κ(k_BT/h)(Q‡/Q)e^(−ΔE‡/kT), RRKM k(E) = N‡/(hρ), Landau–Teller — correct statements at stated depth.
- §6.1 VB/MO/QTAIM/Hückel frameworks, §6.2 PES ladder, §6.3 effective Hamiltonians/Hund's cases, §6.4 dynamics frameworks — conceptually sound.
- §7.1–7.3 structure/bonding/rovibrational phenomena, §7.4–7.7 electronic/scattering/complex/precision phenomena, Parts 9–12 — phenomenology accurate at Level B/C tagging.
- Part 13 constants/tables and Part 14 synthesis — internally consistent.

**Issues found:** see §F (E-01…E-08). No CRITICAL errors. One MAJOR localized mathematical error (Hückel benzene eigenvalues). Several MODERATE items requiring correction or verification.

## B. Mathematical integrity report

- Dimensional consistency: excellent throughout; unit checks shown in every worked example; wavenumber-vs-frequency convention stated and applied correctly (cm⁻¹ × c = Hz verified numerically in three independent places).
- Derivations: BO factorization, GF/Wilson eigenproblem, avoided-crossing V±(R), Landau–Zener P_LZ, Fortrat parabola, RRKM/TST formulas — all correctly stated with validity flags.
- **B-01 (MAJOR):** Inst-04 §5.4.3 states benzene's Hückel π levels as "α ± β, ±√3β (doubly degenerate)". The correct Hückel spectrum of benzene is α+2β (nondegenerate), α+β (doubly degenerate), α−β (doubly degenerate), α−2β. The printed values (in particular ±√3β) do not correspond to benzene; the correct closed-shell-of-6 statement survives, but the eigenvalue list is wrong. *Correction:* replace with the standard benzene level scheme; cite Hückel B13.
- **B-02 (MODERATE):** Inst-04 §5.6.1 Einstein-A working formula "A_{ul}[s⁻¹] = 2.0261×10⁻⁶ ν̃³[cm⁻¹]·|μ_ul|²[D²]/(2J_l+1)". Independent SI derivation gives prefactor ≈ 3.14×10⁻⁷ for A = K·ν̃³·|μ|²[D²] with the isotropic/degeneracy convention used here — the printed 2.0261×10⁻⁶ appears ~6.5× too large (verified against CO J=1→0: computed 7.45×10⁻⁸ s⁻¹, consistent with the treatise's own "10⁻⁷–10⁻⁸" claim elsewhere). *Correction:* re-derive the prefactor against Bernath/Bunker–Jensen and restate with explicit degeneracy convention.
- **B-03 (MINOR):** Inst-03 §4.2.1 "H₂'s triplet (ortho) vs singlet (para) nuclear-spin states correlate with odd vs even J" — correct; but Inst-04 §5.2.3's parenthetical justification contradicts it: "para-H₂ has I=0, symmetric spin, and even J for the antisymmetric electronic ground state". Errors: (i) para-H₂'s I=0 spin function is *antisymmetric* (singlet), not symmetric; (ii) the X¹Σ_g⁺ electronic ground state is *symmetric* under nuclear exchange. The final assignments (para→even J, ortho→odd J, 3:1 ratio) are correct, but the stated symmetry reasoning is internally inconsistent. *Correction:* rewrite the parenthetical; the correct chain is electronic(+) × vibrational(+) × rotational(−1)^J × nuclear-spin(∓) = antisymmetric total.
- **B-04 (MINOR):** Inst-04 §5.7.4 arithmetic is internally consistent but the quoted measured-rate range for H+H₂ (10⁻¹²–10⁻¹⁰ cm³/s) appears high by ~1–2 orders; verify against D39/Steinfeld before reuse.
- Equation catalog (Inst-04 §5.8, E1–E40 in Inst-10 §13.3): consistent symbols and flags; no dimensional errors found in spot-check.

## C. Coverage and completeness report

All 15 parts present per plan/TOC_AND_ALLOCATION.md mapping; every planned section leaf in the TOC tree (§§1.1–15.4) is instantiated — verified against installment headers:

- Part 1 §§1.1–1.7 ✓ · Part 2 §§2.1–2.7 ✓ · Part 3 §§3.1–3.7 (+3.6.1 worked example) ✓ · Part 4 §§4.1–4.7 ✓ · Part 5 §§5.1–5.8 ✓ · Part 6 §§6.1–6.5 ✓ · Part 7 §§7.1–7.7 (split Inst-06/07) ✓ · Part 8 §§8.1–8.7 ✓ · Part 9 §§9.1–9.5 ✓ · Part 10 §§10.1–10.7 (split Inst-08/09) ✓ · Part 11 §11.1–11.2 ✓ · Part 12 §§12.1–12.8 (all eight open problems) ✓ · Part 13 §§13.1–13.8 ✓ · Part 14 §§14.1–14.5 ✓ · Part 15 §§15.1–15.4 ✓.

**Deviations from plan:**

- **C-01 (MODERATE):** Part 13 glossary. Plan §13.1 specifies "~300 terms"; delivered glossary (§13.2.1–13.2.4) contains ~60–75 defined terms in four groups. The treatise's own §13.1 acknowledges this. Coverage of core vocabulary is adequate, but the shortfall vs the plan's stated ~300 (and vs Part-13 directive expectations for a "substantial technical reference repository") is the single largest coverage gap. *Recommendation:* either expand the glossary in a Part-13 errata installment or formally document the reduction in TOC_AND_ALLOCATION.
- **C-02 (MINOR):** Symbol index (~28 grouped entries) is thin relative to the ~150+ symbols used across equations; equation index (E1–E40) is adequate.
- **C-03 (MINOR):** Installment metadata headers in Inst-01–09 still read "IN PROGRESS" and stale bibliography counts ("86/94 entries" vs final 112); cosmetic only — superseded by 00_metadata.json.
- No missing fundamental topics vs the plan; deferrals to D18/D20/D21/D26–28/D30/D31/D36–42/D44/D48–50 are explicit and consistent with BLUEPRINT §4.1 authoritative-home rules.

## D. Source verification report

- **D-01:** Every in-text `[D19-Bnn]` key used in installments (B01–B97 observed) resolves to a real numbered entry in `plan/BIBLIOGRAPHY.md` (B01–B112 incl. Addenda 1–2). Spot-checks of landmark citations (Avogadro 1811 J. Phys. 73:58–76; Heitler–London Z. Phys. 44:455–472; Born–Oppenheimer Ann. Phys. 84:457–484; Kratzer Z. Phys. 3:289–307; Kroto Nature 318:162; Ni Science 322:231; Shuman Nature 467:820; Bethlem PRL 84:5744; Dyall & Fægri ISBN) are accurate and appropriately tiered. No fabricated references found.
- **D-02 (MINOR → erratum):** [D19-B41] archival pointer (BIBLIOGRAPHY.md entry 41) cites Kekulé's Berichte paper as "Berichte der deutschen chemischen Gesellschaft 3, 1334–1434". The correct page range for the German version of the 1865 benzene paper is **~1305–1307** (Ber. Dtsch. Chem. Ges. 3, 1870); "1334–1434" is inconsistent with both the paper's length and Addendum B93's verified citation (BSCF 3 (1865) 98–110). *Adjudication:* the erratum is confirmed — amend B41's page range to 1305–1307 and cross-reference B93; the B93 entry itself is verified correct. Severity MINOR (archival pointer only; no installment prose depends on the page range).
- **D-03:** Residual gaps are honestly recorded (Inst-10 §15.3 items i–viii): QED-correction primaries, dedicated cluster-spectroscopy reviews, ultracold species beyond KRb/NaK/NaRb, subsequent Efimov experiments, fullerene follow-on, molecular-clock primaries, constant-variation datasets, and the B41 erratum — all with justification (deferred to D41/D44/D26/D30 or Level-D caution). Acceptable as documented limitations.
- **D-04:** Citation convention is applied uniformly (Level A–E + source class); B87–B94 gap-fill primaries are now cited in Part 2 text (Inst-02 §2.7).

## E. Missing topics and sections

- E-01: Glossary depth (see C-01) — the only material shortfall vs plan.
- E-02: Ammonia maser transition mislabeled J=K=1 (actual: J=K=3, 23.870 GHz) — Inst-06 §7.3.5 and Fig 7.1 caption. MODERATE; the physics is right, the quantum numbers are wrong.
- E-03: Hückel benzene eigenvalue list — Inst-04 §5.4.3. MAJOR.
- E-04: para-H₂ symmetry reasoning — Inst-04 §5.2.3. MODERATE.
- E-05: Einstein-A prefactor — Inst-04 §5.6.1. MODERATE (verify).
- E-06: H+H₂ measured-rate comparison figure — Inst-04 §5.7.4. MODERATE (verify).
- E-07: HCl isotope ω_e/ν₀ mixing — Inst-02 §3.6.1. MINOR.
- E-08: [D19-B41] page-range erratum — BIBLIOGRAPHY.md. MINOR.
- No missing experimental evidence categories: Part 8 covers instruments, beam sources, databases, line shapes, metrology; uncertainty and Level tags are applied throughout.

## F. Recommended corrections (priority order)

1. **E-03 (MAJOR):** Correct Inst-04 §5.4.3 benzene Hückel spectrum to α+2β, α±β (×2), α−2β. Requires dated errata installment (no silent edits).
2. **E-02 (MODERATE):** Correct Inst-06 §7.3.5/Fig 7.1 to attribute the 23.87 GHz maser line to the J=K=3 inversion transition; J=K=1 (~23.69 GHz) may be retained as the illustrative Δν̃≈0.79 cm⁻¹ member.
3. **E-04 (MODERATE):** Fix the para/ortho-H₂ symmetry parenthetical in Inst-04 §5.2.3 (antisymmetric I=0 spin for para; symmetric X¹Σ_g⁺ electronic state).
4. **E-05 (MODERATE):** Re-derive and restate the Einstein-A prefactor in Inst-04 §5.6.1 with explicit degeneracy convention; cross-check against Bernath.
5. **E-06 (MODERATE):** Verify the quoted H+H₂ thermal rate range in Inst-04 §5.7.4 against D39-level sources.
6. **C-01 (MODERATE):** Expand Part-13 glossary toward plan (~300 terms) via errata installment, or document the reduction.
7. **E-08 (MINOR):** Issue dated correction note for [D19-B41] (Berichte pp. 1305–1307; cross-ref B93).
8. **E-07, C-02, C-03 (MINOR):** HCl isotope wording; enrich symbol index; refresh stale installment metadata headers at next revision.

## G. Final readiness assessment

- **Scientific accuracy:** Strong. All nine independently recomputed worked examples pass or pass with flagged caveats; constants, formulas, and level-tagging are reliable. One localized mathematical error (Hückel benzene) and three moderate items need correction.
- **Mathematical integrity:** Sound; dimensional analysis exemplary; derivations honest about approximation limits.
- **Coverage:** Complete against the TOC — all 15 parts, all planned subsections, all eight open problems, full neighbor-domain table. Word count 77,679 (+3.6%) documented and within tolerance.
- **Bibliography:** All cited keys resolve; no fabrication detected; gap ledger and residual-gap record exemplary.
- **Verdict:** **audited_with_flags.** Not ready for `complete_audited` until the MAJOR (E-03) is corrected and MODERATE items E-02/E-04/E-05 are resolved or explicitly waived. All corrections are small, localized, and suitable for a single errata installment plus dated correction notes — no structural rewrite required.

*ERRATA list (consolidated):*
- ERR-01 (MAJOR): Inst-04 §5.4.3 — benzene Hückel π eigenvalues incorrect.
- ERR-02 (MODERATE): Inst-06 §7.3.5 — NH₃ maser transition mislabeled J=K=1 (should be J=K=3).
- ERR-03 (MODERATE): Inst-04 §5.2.3 — para-H₂ spin/electronic symmetry labels wrong.
- ERR-04 (MODERATE): Inst-04 §5.6.1 — Einstein-A prefactor 2.0261×10⁻⁶ requires verification (~6.5× discrepancy vs independent derivation).
- ERR-05 (MODERATE): Inst-04 §5.7.4 — measured H+H₂ rate range likely overstated; verify.
- ERR-06 (MODERATE): Part 13 glossary ~60–75 terms vs planned ~300 — expand or document.
- ERR-07 (MINOR): Inst-02 §3.6.1 — HCl isotope example conflates ω_e and ν₀.
- ERR-08 (MINOR): BIBLIOGRAPHY.md [D19-B41] — Kekulé Berichte page range 1334–1434 → ~1305–1307; cross-ref B93.
- ERR-09 (MINOR): Stale installment metadata headers (Inst-01–09) and thin symbol index.
