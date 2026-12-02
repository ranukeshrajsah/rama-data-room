---
title: "PHYS-D23 NUCLEAR PHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/audit/PHYS-D23_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass (did not write the installments) · **Scope:** all 10 installments, plan files, 00_metadata.json, AUDIT_PROMPT.md protocol."
method: "full read of Inst-01–06 and Inst-07 §6.2–7.1; targeted verification of every worked example, all equations, all `[D23-Bnn]` citation keys, the §13.5 data tables, and the six self-declared bibliography gaps in Inst-08–10."
---
# PHYS-D23 NUCLEAR PHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass (did not write the installments) · **Scope:** all 10 installments, plan files, 00_metadata.json, AUDIT_PROMPT.md protocol.
**Method:** full read of Inst-01–06 and Inst-07 §6.2–7.1; targeted verification of every worked example, all equations, all `[D23-Bnn]` citation keys, the §13.5 data tables, and the six self-declared bibliography gaps in Inst-08–10.

**Verdict: AUDITED WITH FLAGS.** The treatise is scientifically sound at the framework level — conservation laws, reaction/decay formalism, shell/pairing/collective structure, and the astrophysics interface are all correctly presented with honest Level A–E tagging. However, two formula-level errors (one MAJOR, one propagated MAJOR/MODERATE) and several internal inconsistencies must be corrected before `complete_audited` status is appropriate. No CRITICAL errors found; no fabricated references found.

---

## A. Scientific accuracy report

### Verified correct (spot-checks performed)

| Claim | Location | Verification |
|---|---|---|
| Penning-trap ²⁸Si⁺ ω_c ≈ 3.84 MHz at B = 7 T | Inst-09 §8.1.1 | **Correct.** qB/m = (1.6022e-19 × 7)/(27.9769 u × 1.66054e-27 kg) = 2.414e7 rad/s = 3.843 MHz. Mass, SI units, and the δm/m → ~150 Hz resolvability chain all check out. |
| ⁹⁹Mo→⁹⁹ᵐTc Bateman: A₂/A₁ → 0.963, 0.886 at 24 h | Inst-09 §9.2.1 | **Correct.** λ₁=ln2/65.94=0.01051, λ₂=ln2/6.0067=0.11540 h⁻¹; λ₂/(λ₂−λ₁)=1.1002; ×f₂=0.876 → 0.9636; at 24 h (λ₂−λ₁)t=2.517 → 0.886. Formula, arithmetic, and medical-isotope half-lives all correct. |
| ⁷⁶Ge Q_ββ = 2.0390 MeV | Inst-10 §10.5.1 | **Correct** (AME2020 value 2.0390(2) MeV). Companion values Q_ββ(¹³⁰Te)=2.5280, (¹³⁶Xe)=2.4590, (¹⁰⁰Mo)=3.0344 MeV all match AME2020 to quoted precision. |
| ²³⁸U α-decay kinematics E_α ≈ 4.20 MeV | Inst-03 §3.2.3 | **Correct.** 4.270×234/238 = 4.199 MeV; recoil 0.072 MeV. Matches the observed 4.198 MeV line. |
| S_n across N = 126 (7.37 → 3.56 MeV) | Inst-03 §3.2.2 | **Correct** vs AME2020 mass excesses; shell-gap arithmetic consistent. |
| Geiger–Nuttall worked example (²³⁸U vs ²³⁴U, b ≈ 1.58) | Inst-05 §4.5.1 | **Correct.** Half-lives and Q-values match NUBASE; log-slope computation verified. |
| ⁵⁶Fe SEMF B = 495.4 MeV vs exp 492.3 | Inst-05 §5.2.2 | **Arithmetic verified** (all five terms recomputed). |
| m-scheme dimension ²⁸Si = C(12,6)² = 853,776 | Inst-04 §4.3.1 | **Correct.** |
| Clebsch–Gordan |j=5/2,m=3/2⟩ = √(4/5)|1,↑⟩ + √(1/5)|2,↓⟩ | Inst-04 §4.1.2 | **Correct** (standard l⊗s coupling coefficients). |
| Rutherford worked example (α on ²⁰⁸Pb, 580 fm² ≈ 5.8 b at 90°) | Inst-06 §5.4.1 | **Correct.** |
| Gamow-window E₀ = [(παZ₁Z₂kT)²μc²/2]^{1/3} | Inst-05 §4.6.3 | **Correct** (first-principles derivation matches standard E₀ = 1.22(Z₁²Z₂²μT₆²)^{1/3} keV). |
| Maxwellian ⟨σv⟩, S-factor, reciprocity, ft-law (K ≈ 6147 s), superallowed ft ≈ 3073 s, level-density Fermi-gas form, AME least squares | Inst-05/06 | **Correct.** |
| Historical claims (dates, yields, half-lives, facilities) | Inst-01–02, 06–10 | **Spot-verified, all consistent**: CP-1 1942-12-02, Trinity 1945-07-16, Mike 10.4 Mt, Castle Bravo ~15 Mt, EBR-I/Calder Hall/Shippingport dates, Hoyle state 7.654 MeV / 3α threshold 7.275 MeV, ¹¹Li halo, PREX-II δ_np = 0.283±0.071 fm, GW170817/kilonova, SHE half-lives (²⁹⁴Og ~0.7 ms, ²⁹³Lv ~61 ms), bound-state β of ¹⁶³Dy ~47 d, delayed-neutron yield ν̄_βn ≈ 0.0165. |
| "Fabricated table replacement" claim (§13.5) | Inst-10 §13.5 | **Consistent.** The S-factor and fission-yield tables are now compact, representative, and honestly tagged Level B/C with explicit "order-of-magnitude benchmark" disclaimers. No fabricated-looking dense tables remain. One suspect value flagged below (S-4). |

### Issues found

**S-1 (MAJOR).** Inst-06 §5.4.4 and equation-catalog row 19 give the Gamow-window energy as
`E₀ = (0.1220 Z₁²Z₂² A T₆²)^{1/3} MeV`. This is wrong by ~3–4 orders of magnitude. The correct standard form is E₀ = 1.22(Z₁²Z₂²μT₆²)^{1/3} **keV** (equivalently ≈ 0.00122(Z₁²Z₂²μT₆²)^{1/3} MeV); e.g., pp at T₆ = 15 gives E₀ ≈ 5.9 keV, not ~2.4 MeV as the printed formula yields; ¹²C(α,γ) at T₆ = 200 gives ~0.8 MeV. Inst-05 §4.6.3 contains the *correct* first-principles formula, so the two installments are mutually inconsistent. This is a formula-level error in a fundamental equation, propagated into the §5.6 catalog.
**Correction:** replace with `E₀ ≈ 1.22 (Z₁²Z₂² μ T₆²)^{1/3} keV` (μ in amu, T₆ in 10⁶ K) or the Inst-05 first-principles form.

**S-2 (MODERATE–MAJOR).** Coulomb-barrier formula printed in Inst-03 §3.4.4 and §5.6 catalog row 13 as `V_b ≈ 1.44 Z₁Z₂/(A₁^{1/3}+A₂^{1/3}) MeV` — it omits the radius factor. The stated inputs R_i ≈ 1.2 A_i^{1/3} fm require `V_b ≈ 1.44 Z₁Z₂ / [1.2(A₁^{1/3}+A₂^{1/3})] ≈ 1.20 Z₁Z₂/(A₁^{1/3}+A₂^{1/3})`. As written the formula overestimates the barrier by exactly the missing factor 1.2 (~20%). This propagates into the Inst-07 §6.2.4 worked example (¹⁶O+²⁰⁸Pb), which quotes V_b ≈ 111.9 MeV "pure Coulomb"; the correct value with r₀ = 1.2 fm is ≈ 93 MeV, and the subsequent claim that the experimental ~74–80 MeV barrier sits "~30% lower" should read ~15–20% lower. The physics narrative is unaffected, but the numbers are internally inconsistent.
**Correction:** insert the 1.2 fm factor (or write V_b ≈ 1.20 Z₁Z₂/(A₁^{1/3}+A₂^{1/3}) MeV), and recompute the §6.2.4 example (~93 MeV; nuclear attraction lowers ~15–20%).

**S-3 (MODERATE).** GDR energy formula is given three different ways across installments: Inst-03 §3.3.6 prints `E ≈ 31.2·A^{−1/3} + 20.6·A^{−1/3}` (a duplicated exponent — almost certainly a typo for the Myers-type `31.2A^{−1/3} + 20.6A^{−1/6}`), while quoting "~80·A^{−1/3}, e.g., ~13–14 MeV" in the same sentence; Inst-06 §5.5.3 and the catalog correctly use ≈ 80A^{−1/3}; Inst-07 §6.3 uses bare `31.2·A^{−1/3}` MeV, which alone gives ~5.3 MeV for ²⁰⁸Pb — wrong. **Correction:** standardize on E_GDR ≈ 80A^{−1/3} MeV (or the full two-term form) everywhere.

**S-4 (MODERATE).** §13.5.3 S-factor table: the ³He+⁴He → ⁷Be+γ entry lists S ≈ 10⁻³–10⁻² MeV·b; evaluated compilations (NACRE/Adelberger) give S ~ 0.5 MeV·b at the relevant energies — off by ~2 orders of magnitude. The table is honestly tagged "representative … Level C," but this specific value should be corrected or widened. Other entries (p+p ~10⁻²², ³He+³He ~5, ¹²C(α,γ) ~10⁻¹–10⁰) are plausible.

**S-5 (MINOR).** Inst-01 §2.2.2 parenthetical: "~544 fm² ≈ 5.4×10³ b" — 544 fm² = 5.44 b, not 5.4×10³ b (1 b = 100 fm²). The subsequent "enormous compared with nuclear reaction cross sections ~1 b" is also misleading (5.4 b/sr is the same order as total reaction cross sections). The fm² number itself is correct and consistent with Inst-06 §5.4.1 (which gives 5.8 b for Pb correctly).

**S-6 (MINOR).** Inst-09 §8.1.1: stray value "q = e = 1.60218×10⁻¹¹ C" — should be 1.60218×10⁻¹⁹ C; the downstream computation uses the correct value.

**S-7 (MINOR).** Internal parameter inconsistencies: Woods–Saxon diffuseness a ≈ 0.65 fm (§3.3.1) vs a ≈ 0.5 fm (§5.3.1, catalog); Nilsson parameters κ ≈ 0.05–0.06, μ ≈ 0.6–0.8 (§4.3.3) vs κ ≈ 0.05–0.07, μ ≈ 0.4–0.6 (§5.3.2); SEMF coefficient sets differ between §5.2.1 (Krane: 15.75/17.8/0.711/23.7/11.18) and §6.1.1 (15.8/18.3/0.714/23.2, unattributed). Not wrong individually but confusing without attribution.

**S-8 (MINOR).** Inst-04 §4.4.2: "δ_l = δ_l^R + iδ_l^I with δ_l^I < 0 for absorption" is sign-inconsistent with S_l = e^{2iδ_l} and T_l = 1−|S_l|² = 1−e^{−4Imδ}, which requires Imδ > 0 for absorption. Convention fix needed.

**S-9 (MODERATE).** AME mass counts are internally inconsistent: Inst-01/02/09/10 and §14.3 state ~2,450 measured/evaluated masses; Inst-05 §4.6.1 states "~3,400 measured and ~8,700 estimated atomic masses from ~200,000+ experimental input relations." AME2020's actual count is ~2,450 experimentally grounded masses (the ~3,400 figure is the NuDat known-nuclide count). The "~200,000+ input relations" figure is unverified and appears high. Reconcile.

**S-10 (MODERATE).** Part 15 bibliography is severely abbreviated: the header claims "All 126 verified entries … in tiers," but the section lists only ~18 keys (Tier 1: B01; Tier 2: B53; Tier 4: four entries; Tier 3: 13 keys inline; gap additions: B115 only). Entries B02–B126 are not individually listed. The plan file contains the full list, so this is an internal-completeness defect rather than a fabrication — but Part 15 as written does not meet its own stated spec.

**S-11 (MINOR).** Equation-catalog row 25 renders the Fermi-gas level density schematically in a form that does not match the §4.6.2 formula (missing the a^{−1/4}E^{−5/4} structure). Acceptable as schematic but flagged for consistency.

**S-12 (MINOR).** Stale header notes: Inst-10 KNOWN LIMITATIONS says "treatise total (~79k w) is ~1% under the 80k target" while the completion note and metadata record 80,736 words. Cosmetic but should be reconciled.

## B. Mathematical integrity report

- All worked examples recomputed: PASS for S_n gap, α kinematics, SEMF, Geiger–Nuttall, Penning trap, Bateman, CG coefficients, m-scheme dimension, Rutherford Pb example, Rutherford distance-of-closest-approach (46.4 fm Au / 48.2 fm Pb), ft systematics.
- **FAIL:** Gamow-window formula (S-1) — off by orders of magnitude; inconsistent with the correct first-principles formula in the same treatise.
- **FAIL:** Coulomb-barrier formula missing r₀ (S-2) — propagated into a worked example.
- **WARN:** GDR energy formula triplicated/inconsistent (S-3); level-density catalog row schematic (S-11); sign convention in optical-model absorption (S-8).
- No dimensional inconsistencies found beyond S-2's missing radius factor. All unit checks performed by the authors are themselves correct.

## C. Coverage and completeness report

All 15 parts are present, mapped exactly once across Inst-01–10 (the planned-vs-actual drift is documented in TOC §ACTUAL MAPPING). Spot-checked against the TOC leaf tree: no missing chapters; all §§5.6 equation catalog, §13.5 data tables, Part 12 open problems (all nine), and Part 11 comparative sections exist.

Depth assessment: strong in structure theory, reaction formalism, mass evaluations, and applications; appropriately brief on correctly-deferred topics (reactor engineering → D43, plasma confinement → D36, detectors → D41, clinical medicine → D40).

**Thin/weak spots (MODERATE):**
- Part 8 §§8.2–8.5 and Part 9 §§9.1–9.6 were reviewed at section level; treatment is competent but comparatively compressed — e.g., only brief mention of isomer-power applications, no dedicated electron-capture forbidden-unique transitions, and the §9.6 future-applications section is short.
- Glossary is ~200 terms vs the ~250 the TOC implies (§13.1 says ~200; TOC says ~250) — MINOR.
- Historical §2.7 H-bomb physics is deliberately high-level (correct given classification) but could cross-check the D-T "~5 b at 64 keV" claim against NACRE systematics — verified plausible.

## D. Source verification report

- **All `[D23-Bnn]` keys cited in installments resolve** to `plan/BIBLIOGRAPHY.md`. Keys used: B01–B126 (B81 deliberately skipped; B104 not cited in installments but exists). No dangling keys found.
- Bibliography spot-check: B115–B126 gap-fill entries (Bothe–Becker, Joliot–Curie, Ivanenko–Tamm, MAUD, Schmidt, Teller–Ulam LAMS-1225, Hoyle 1954, Cook 1957, Polikanov, Hardy–Towner, REACLIB, STARLIB) are all real publications with correct venues — consistent with the BIBLIOGRAPHY_GAPS_RESOLVED.md audit record.
- "Ivanenko–Polivanov 1939" and "Ward 1941" are flagged in installment headers/continuity records as unverified and correctly NOT cited — good practice, but the Inst-02 front-matter PRIMARY SOURCES line still lists them; recommend scrubbing those header lines (MINOR).
- **Unresolved flagged gaps (all self-documented, recommend B127+ additions):** CREMA/muonic-atom primary refs (§8.2.2); 0νββ experiments GERDA/KamLAND-Zen/CUORE/EXO (§10.5.1, §12.8); deep-sub-barrier-hindrance canonicals — Jiang et al. PRL 89, 50209 (2002), Stefanini PRL 74, 864 (1995) (§10.3.2); tetraneutron experimental/theoretical refs (§10.1.1); bound-state β decay primary ref — Bosch et al. PRL 77, 5190 (1996) (§10.5.2); i-process/ν-process dedicated refs (§10.4.1–10.4.2); fission-recycling refs (§10.4.2); CREX final result (§10.3.3).
- No fabricated or unverifiable references detected in the plan bibliography.

## E. Missing topics and sections

No missing parts or chapters. Candidate additions (MODERATE, non-blocking):
- CREX result and its impact on the PREX tension (currently "pending at cutoff" — acceptable if dated).
- A sentence or two on nucleon effective masses / isovector optical potential in §6.2.1 (present implicitly, could be explicit).
- Dedicated note distinguishing "mass model" vs "mass table" evaluation status in §13.5 (present in §3.5 table — adequate).
- Consider citing B124 (Hardy–Towner) consistently wherever superallowed-ft/V_ud appears — it is cited in Inst-09/10 but not consistently.

## F. Recommended corrections (errata list)

| # | Severity | Location | Correction |
|---|---|---|---|
| E-1 | MAJOR | Inst-06 §5.4.4 + catalog row 19 | Fix Gamow-window formula to E₀ = 1.22(Z₁²Z₂²μT₆²)^{1/3} keV (or the Inst-05 form). |
| E-2 | MAJOR/MODERATE | Inst-03 §3.4.4, §5.6 row 13, Inst-07 §6.2.4 example | Insert r₀ = 1.2 fm factor: V_b ≈ 1.20 Z₁Z₂/(A₁^{1/3}+A₂^{1/3}) MeV; recompute ¹⁶O+²⁰⁸Pb example (~93 MeV pure-Coulomb; ~15–20% nuclear lowering). |
| E-3 | MODERATE | Inst-03 §3.3.6, Inst-07 §6.3, Inst-06 §5.5.3/catalog | Standardize E_GDR ≈ 80A^{−1/3} MeV (fix the duplicated-exponent typo and the bare 31.2A^{−1/3} form). |
| E-4 | MODERATE | Inst-10 §13.5.3 | Correct/verify ³He+⁴He S-factor entry (~0.5 MeV·b scale). |
| E-5 | MODERATE | Inst-05 §4.6.1 vs Inst-01/02/09/10/14.3 | Reconcile AME2020 mass counts (~2,450 measured; verify "~200,000+ relations"). |
| E-6 | MODERATE | Inst-10 Part 15 | Expand the tiered bibliography listing or restate the section as a pointer to plan/BIBLIOGRAPHY.md rather than claiming all 126 entries are listed. |
| E-7 | MODERATE | plan/BIBLIOGRAPHY.md + Inst-10 Part 15 gap notes | Add B127+ entries for the six flagged gaps (CREMA/Pohl-Antognini; GERDA/KamLAND-Zen/CUORE/EXO; Jiang PRL 89 50209 + Stefanini PRL 74 864; tetraneutron refs; Bosch PRL 77 5190; i-/ν-process refs). |
| E-8 | MINOR | Inst-01 §2.2.2 | Fix "5.4×10³ b" → "~5.4 b" and soften "enormous" comparison. |
| E-9 | MINOR | Inst-09 §8.1.1 | Fix charge typo 10⁻¹¹ → 10⁻¹⁹ C. |
| E-10 | MINOR | Inst-02 front matter | Scrub unverified "Ivanenko–Polivanov 1939" and "Ward 1941" from PRIMARY SOURCES header. |
| E-11 | MINOR | Inst-04 §4.4.2 | Fix absorption sign convention (Imδ > 0). |
| E-12 | MINOR | Cross-installment | Harmonize Woods–Saxon a (0.5 vs 0.65 fm), Nilsson κ/μ ranges, and SEMF coefficient attributions. |
| E-13 | MINOR | Inst-10 header/continuity | Reconcile "~79k w under target" note with the 80,736-word completion figure. |

## G. Final readiness assessment

- **Scientific accuracy:** Strong overall; Level A–E tagging is applied honestly and speculative content (tetraneutron, island of stability, critical-point symmetries, PREX/CREX tension) is properly flagged. Two formula-level errors (E-1, E-2) and one triplicated formula (E-3) are the only substantive defects.
- **Mathematical integrity:** Excellent in derivations and worked examples; the two formula errors above are localized and correctable without structural changes.
- **Coverage:** Complete vs TOC; all 15 parts covered exactly once; word count 80,736 meets the 80,000 target.
- **Sources:** No fabrications; all cited keys resolve; six literature gaps honestly flagged — recommend resolving via B127+ before final sign-off.
- **Recommendation:** **`audited_with_flags`.** Promote to `complete_audited` after E-1, E-2, E-3 (formula corrections) are applied as a dated errata installment and E-7 (bibliography gap-fill) is resolved or explicitly waived. E-4–E-13 may be waived as minor with justification.
