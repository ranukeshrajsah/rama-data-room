---
title: "PHYS-D44 — RE-AUDIT (post-ERRATA-01)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/audit/PHYS-D44_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Auditor:** independent re-audit pass per `standards/AUDIT_PROMPT.md` · **Scope:** `installments/PHYS-D44-ERRATA-01.md` disposition of audit ERRATA E1–E11 + AO-1–AO-3, against `audit/PHYS-D44_AUDIT.md`, all affected installment locations, and `00_metadata.json`."
method: "(i) verified every flagged original claim exists at the cited location in the installments (prose intentionally unedited per S4 — the errata document is authoritative); (ii) independently recomputed every corrected number in ERRATA-01; (iii) checked the errata's own internal consistency (derivations, unit checks, cross-references); (iv) spot-verified the one item the errata itself flags for primary-source confirmation (CSAC/B41); (v) confirmed coverage observations AO-2/AO-3."
---
# PHYS-D44 — RE-AUDIT (post-ERRATA-01)

**Date:** 2026-11-24 · **Auditor:** independent re-audit pass per `standards/AUDIT_PROMPT.md` · **Scope:** `installments/PHYS-D44-ERRATA-01.md` disposition of audit ERRATA E1–E11 + AO-1–AO-3, against `audit/PHYS-D44_AUDIT.md`, all affected installment locations, and `00_metadata.json`.

**Method:** (i) verified every flagged original claim exists at the cited location in the installments (prose intentionally unedited per S4 — the errata document is authoritative); (ii) independently recomputed every corrected number in ERRATA-01; (iii) checked the errata's own internal consistency (derivations, unit checks, cross-references); (iv) spot-verified the one item the errata itself flags for primary-source confirmation (CSAC/B41); (v) confirmed coverage observations AO-2/AO-3.

---

## 1. Errata disposition table

| Erratum | Severity | Errata disposition | Re-audit verdict |
|---|---|---|---|
| E1 Sagnac matter-wave formula | CRITICAL | Corrected to Coriolis form φ_rot = 2k_eff·(Ω×v)T² ≡ (2m/ℏ)Ω·A, A = 2v_r·v⊥·T²; de Broglie denominator fixed to λ_dB·v_dB = h/m (velocity-independent); D44-7.5 recomputed; 5 files listed | **RESOLVED — verified** (see §2) |
| E2 Redshift 0.47 Hz | MAJOR | → 0.47 mHz | **RESOLVED — verified** |
| E3 Gradiometer 10³ + relabel | MAJOR | → 8×10⁻⁸ rad; milli-Eötvös relabel; detectability inverted correctly | **RESOLVED — verified** |
| E4 Dual-comb resolution | MAJOR | δν_opt = f_rep/N; 2 kHz needs N=5×10⁴ → ~25 s | **RESOLVED — verified** |
| E5 2021 Nobel | MAJOR | 2021 dropped; 2018 + 2024–2025 (B99) retained | **RESOLVED** |
| E6 HHG order | MODERATE | ≈27 → ≈22 | **RESOLVED — verified** |
| E7 Ca⁺ linewidth | MODERATE | Γ/2π 4.6→~22 MHz; n̄→O(1–5) | **RESOLVED — verified** |
| E8 "Maiman-class" | MODERATE | Relabel as large Q-switched ruby system | **RESOLVED** |
| E9 CSAC stability | MODERATE | ~3×10⁻¹¹ @1 s, floor ~10⁻¹²/day; drift 0.78 km/day | **RESOLVED — independently consistent** (see §4 caveat) |
| E10 Citation keys | MODERATE | Key-mapping table; waivers documented; B100+ recommended | **WAIVED — documented**; B100+ deferrable (§5) |
| E11 Minors + B91 | MINOR | All sub-items corrected or waiver-documented | **RESOLVED / WAIVED** |
| AO-1 Optical Sagnac λc² | (additional) | → 8πAΩ/(λc) round-trip; add atom-AI disclaimer | **RESOLVED** |
| AO-2 §10.11 BaF | (additional) | Confirmed present | **RESOLVED** |
| AO-3 §13.2 index | (additional) | No wrong Sagnac row in index; Inst-04 summary line covered by E1 | **RESOLVED** |

---

## 2. E1 (CRITICAL) — independent verification

The errata's corrected physics was recomputed from scratch:

- **Coriolis form:** φ_rot = 2k_eff·(Ω×v⊥)T² = 2×(1.61×10⁷)×(7.29×10⁻⁵)×(1×10⁻³)×(0.25) = **0.587 rad ≈ 0.59 rad** — the errata's headline number is correct. (Errata rounds to 0.59; exact value 0.587.)
- **Area identification:** v_r = ℏk_eff/(2m) = 5.9×10⁻³ m/s for ⁸⁷Rb; A = 2v_r·v⊥·T² = 2.95×10⁻⁶ m² (correct m² units). Check: (2m/ℏ)Ω·A = (2×1.44×10⁻²⁵/1.055×10⁻³⁴)×7.29×10⁻⁵×2.95×10⁻⁶ = 0.587 rad — **the two forms are exactly equivalent**, as claimed.
- **De Broglie compact form:** λ_dB·v_dB = (h/mv)·v = h/m, velocity-independent; 4πΩ·A/(λ_dB·v_dB) = (2m/ℏ)Ω·A ✓. The λ_dB·c denominator is wrong by c/v ~ 10⁸, matching the audit's finding.
- **Sensitivity figures:** δΩ = δφ/(2k_eff·v⊥·T²): for δφ = 10⁻³, v⊥ = 1 mm/s → 1.24×10⁻⁷ rad/s ✓; per-nrad range 10⁻¹⁴–10⁻¹³ rad/s across the stated v⊥ range ✓. The "10⁸ more sensitive" claim is consistent with the ~10 orders-of-magnitude correction.
- **Physical reasonableness:** Earth's-rotation phase of order unity in a fountain geometry is correct — rotation phases wrap fringes, which is exactly why §8.x Coriolis compensation exists. The original ~10⁻⁸ rad was indeed ~10 orders too small.
- **Formula lineage:** Level A attribution to Kasevich & Chu [B34] / Cronin et al. [B75] is correct.

**Affected-location check:** all five locations verified present with the original (wrong) text, now governed by the erratum: Inst-04 §4.10 line 187 + EQUATIONS line 338; Inst-05 §5.9 line 235; Inst-07 §7.5 lines 142/146–152/267/307/311–314; Inst-08 lines 148/228/330; Inst-02 line 383 (AO-1). The erratum correctly notes the *optical* ring-laser formula 8πAΩ/(λc) elsewhere (Inst-09 §9.3, §13.x index) is unaffected.

**Verdict: E1 is correctly and completely corrected.**

## 3. E2–E8 spot verification (arithmetic independently recomputed)

- **E2:** 4.3×10¹⁴ × 1.1×10⁻¹⁸ = 4.73×10⁻⁴ Hz = **0.47 mHz** ✓ (original "0.47 Hz" was 10³ high; Inst-09 lines 90, 221 confirmed as flagged).
- **E3:** coefficient k_eff·L·T² = 1.6×10⁷×0.5×0.01 = 8×10⁴ rad per s⁻²; ×10⁻¹² → **8×10⁻⁸ rad** ✓; 1 Eötvös = 10⁻⁹ s⁻² → 10⁻¹² s⁻² is milli-Eötvös ✓; realistic 10⁻⁸ s⁻² → 8×10⁻⁴ rad, marginally detectable vs Δφ~10⁻³ ✓. Detectability inversion correctly restated (Inst-09 lines 94, 102, 223 confirmed).
- **E4:** δν_opt = f_rep/N; N = 5×10⁴ for 2 kHz → T = N/Δf_rep = 25 s ✓. Cross-checks: Δf_rep = 10 Hz → 83 min for 2 kHz ✓; δν = 10 Hz → N = 10⁷ → ~11.6 days at 10 Hz, ~1.4 h at 2 kHz ✓. The inversion (Δf_rep sets update rate; f_rep sets per-shot optical resolution) is physically correct per Cundiff & Ye [B71].
- **E5:** Nobel records confirm 2021 = Manabe/Hasselmann/Parisi (climate/complex systems) — correctly dropped; 2018 (Ashkin; Strickland–Mourou) and 2024–2025 (B99) retained. Inst-12 line 105 confirmed as flagged.
- **E6:** 34.7 eV / 1.55 eV = 22.4 → **H22** ✓ (Inst-04's ~34th harmonic at 2×10¹⁴ W/cm² remains consistent).
- **E7:** n̄ ≈ Γ/(4ω_sec) = 22 MHz/(4×1.7 MHz) ≈ 3.2 → "O(1–5)" ✓; resolved-sideband conclusion unchanged. (Ca⁺ 397 nm Γ/2π ≈ 20–23 MHz is the correct value; 4.6 MHz was indeed wrong.)
- **E8:** Maiman's ruby (~1 cm × 11 cm rod, ~1 J output) vs ~300 J stored/20 GW — correctly relabeled as a large laboratory Q-switched system. Historical claim accurate.
- **E9:** recomputed drift: σ_y = 3×10⁻¹¹ × 86400 s = 2.6 µs/day → δR = c·δt ≈ 0.78 km/day ✓ (vs original 2.6 km/day at 10⁻¹⁰). See §4 for the B41 caveat.
- **E11a:** NEP 3.6×10⁻¹¹ W/√Hz → equivalent input ~36 pW (not 72) ✓; 1 mW at 800 nm → 4.0×10¹⁵ photons/s ✓.

## 4. E9 residual verification note (CSAC/B41)

The errata recommends "~3×10⁻¹¹ at 1 s, floor ~10⁻¹² (day)" and asks for verification against B41 (Schwindt et al., PRL 105, 143001 (2010), "Chip-Scale Atomic Clock with 10⁻¹² Level Stability"). Independent literature check: the NIST CSAC program reports short-term instabilities of ~3–6×10⁻¹¹/√τ at 1 s (Knapke/Schwindt devices; the "10⁻¹² level" in the title refers to the best achieved stability at longer integration, ~10³ s, not at 1 s). The errata's ~3×10⁻¹¹@1 s figure is therefore **consistent with the primary literature**; the original table value "3×10⁻¹² at 1 s" remains ~10× optimistic. **Residual:** the §13.6 table still prints the original figure — governed by the erratum; flagged Level B pending any future prose revision. Non-blocking.

## 5. E10 / B100+ decision

The key-mapping table is correct and the waivers are honest: (a) boson-sampling/supremacy keys (Arute 2019, Zhong 2020, Aaronson–Arkhipov 2011) genuinely absent; (b) ACME/HfF⁺ eEDM entries genuinely absent; (c) EO-comb recitation to [B71] acceptable; (d) the 1975 beam row is dubious as stated (B16 is 1982) — waiver documents "correct or remove at next pass"; (e) gradiometer units row remains nonstandard in §13.6 — waiver documents the correct units.

**Decision: B100+ keys may be DEFERRED.** The claims are real science at correctly-flagged Levels A/B/C; the missing keys are primary-source precision issues, not fabrication. Adding B100–B102 (supremacy/boson-sampling, ACME eEDM, EO-comb review) plus fixing the two §13.6/§13.7 rows is recommended at the next prose revision, but does not block `complete_audited` — all are MODERATE-or-lower with documented waivers per AUDIT_PROMPT.md.

## 6. AO items

- **AO-1:** Inst-02 line 383 confirmed — "φ_Sagnac = 4πA·Ω/λc²" is dimensionally wrong (λc² → units s/m). Errata's correction to 8πAΩ/(λc) round-trip is the standard ring-interferometer phase ✓. Additionally the line's claim "the atom-interferometer analog uses k_eff instead of k" is now explicitly disclaimed via E1 — correct, since the matter-wave Sagnac is a Coriolis/spacetime-area phase, not a k-substitution.
- **AO-2:** §10.11 exists in Inst-10 (lines 162–168) and explicitly covers ¹³⁷BaF parity violation, flagged Level C/D "proposed but undemonstrated"; Inst-11 line 138 cross-references it. **Coverage confirmed — resolved.**
- **AO-3:** §13.2 equation index (Inst-11 line 168+) contains no erroneous Sagnac row; the only lingering wrong de Broglie form is Inst-04 line 338's summary echo, explicitly covered by E1's affected-file list. **Resolved.**

## 7. Final readiness assessment

Per AUDIT_PROMPT.md, `complete_audited` requires CRITICAL and MAJOR issues resolved or explicitly waived with justification.

- **E1 (CRITICAL):** resolved — correct formula, correct worked-example number (independently verified 0.59 rad), complete affected-file coverage including both propagations (§8.x Coriolis compensation, Inst-02 optical form).
- **E2–E5 (MAJOR):** all resolved with verified corrections issued through the protocol-mandated dated-errata mechanism.
- **E6–E11 + AO-1–AO-3:** resolved or waiver-documented; remaining items are MINOR table-label/citation-key polish deferred to a future prose revision.
- **Bibliography:** unchanged (99 keys, all cited, all verified genuine); B100+ deferral documented above.
- **No new errors introduced:** the errata document itself was checked line-by-line; its derivations, unit checks, and arithmetic are all correct.

**VERDICT: PASS — promote to `complete_audited`.**

**Documented residuals for the next revision pass (non-blocking):**
1. §13.6 table rows still print pre-errata values (CSAC 3×10⁻¹²@1s; gradiometer g/√Hz units; eEDM citation keys) — governed by ERRATA-01 E9/E10.
2. §13.7 1975 atomic-beam row dubious — E10-d recommends correction/removal.
3. Inst-04 §4.10/Inst-05 §5.9 hedge wording may remain; formulas now fixed by E1.
4. E11 editorial items (§5.12 "Recompute:" digression; §2.5.1 parallel loose Efimov wording) — cosmetic.
5. B100–B102 bibliography additions deferred (see §5).
6. E9's "verify vs B41" caveat: partially discharged by this re-audit's literature check; recommend final confirmation if the table is ever revised in prose.
