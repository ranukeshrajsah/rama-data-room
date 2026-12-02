---
title: "PHYS-D44 — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/audit/PHYS-D44_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (S4) · **Scope:** all 12 installments (Parts 1–15), `plan/` artifacts, `00_metadata.json`"
documents_audited: "`installments/PHYS-D44-Inst-01.md` … `PHYS-D44-Inst-12.md` (82,417 words cumulative vs 75,000 target, +9.9%); `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md` (incl. ACTUAL MAPPING note), `plan/BIBLIOGRAPHY.md` (99 entries); `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`; `00_metadata.json`."
method: "full structural check of all 15 parts against the TOC leaf tree; targeted recomputation of every worked example flagged in the audit brief plus additional examples found by grep (24 worked examples audited); formula-by-formula check of the equation catalog (§5.16, §13.2); citation-key extraction across all installments; bibliography entries spot-verified against known literature (~35 entries checked in detail, rest plausibility-checked); history/Nobel claims checked against Nobel records."
---
# PHYS-D44 — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (S4) · **Scope:** all 12 installments (Parts 1–15), `plan/` artifacts, `00_metadata.json`

**Documents audited:** `installments/PHYS-D44-Inst-01.md` … `PHYS-D44-Inst-12.md` (82,417 words cumulative vs 75,000 target, +9.9%); `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md` (incl. ACTUAL MAPPING note), `plan/BIBLIOGRAPHY.md` (99 entries); `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`; `00_metadata.json`.

**Method:** full structural check of all 15 parts against the TOC leaf tree; targeted recomputation of every worked example flagged in the audit brief plus additional examples found by grep (24 worked examples audited); formula-by-formula check of the equation catalog (§5.16, §13.2); citation-key extraction across all installments; bibliography entries spot-verified against known literature (~35 entries checked in detail, rest plausibility-checked); history/Nobel claims checked against Nobel records.

---

## A. Scientific accuracy report

### A.1 Verified correct (spot-checks passed)

| Worked example / claim | Location | Result |
|---|---|---|
| Q-switched ruby: 300 J / 15 ns → 20 GW | Inst-07 D44-7.1 | Arithmetic ✓ (see A.2.7 for the 300 J attribution caveat) |
| HHG cutoff: U_p = 9.33e-14·I·λ² = 5.97 eV; E_c = I_p+3.17U_p = 34.7 eV → 35.7 nm | Inst-04 D44-4.7, Inst-07 D44-7.10, Inst-10 D44-10.1 | ✓ correct (U_p constant, 3.17 coefficient, wavelength conversion all verified) |
| Fiber mode-matching w₀ ≈ 1.9 µm | Inst-08 D44-8.2 | ✓ arithmetic correct |
| Clock comb: δν/ν = 10⁻¹⁸ → Δν = 0.43 mHz | Inst-08 D44-8.5 | ✓ correct |
| GPS: 1 ns → δR = 0.30 m | Inst-09 D44-9.1 | ✓ correct |
| SQL vs HL: σ_y ≈ 3.7e-19 vs ~4e-22 | Inst-11 D44-12.2 | ✓ correct |
| Balmer Hα from R_∞ | Inst-01 D44-2.1 | ✓ |
| Na T_D = 235 µK, T_r = 1.2 µK | Inst-02 D44-2.3 | ✓ |
| Comb reconstruction ν_opt = n·f_rep+f_ceo+f_beat | Inst-02 D44-2.4 | ✓ |
| Scattering rate R_sc = Γ/4 at s=1; T_D = 146 µK (Rb) | Inst-03 D44-4.1 | ✓ |
| Lamb–Dicke η ≈ 0.28 (⁸⁸Sr⁺, 1 MHz, 422 nm) | Inst-03 D44-4.2 | ✓ |
| Atom gravimeter φ = k_eff g T² ≈ 3.95e5 rad; δg ≈ 8 µGal/shot | Inst-04 D44-4.6 | ✓ |
| HHG at 2e14 W/cm² → E_c ≈ 53.5 eV, order ~34.5 | Inst-04 D44-4.7 | ✓ |
| Effusion flux Φ ≈ 1.9e19 s⁻¹ | Inst-04 D44-4.8 | ✓ |
| Cavity: FSR=300 MHz, ℱ≈312, Δν_cav≈0.96 MHz, Q≈5.9e8 | Inst-05 D44-5.6 | ✓ |
| Paul trap: q≈0.24, ν_sec≈1.7 MHz, η≈0.14 (Ca⁺) | Inst-05 D44-5.10 | ✓ arithmetic (see A.2.6 for linewidth nit) |
| BEC: T_c ≈ 450 nK, μ/k_B ≈ 13 µK, R_TF ≈ 2.5 µm | Inst-06 D44-6.6 | ✓ |
| Efimov spectrum E_n = E_*e^{−2πn/s₀}, e^{2π/s₀}≈515, 22.7 size ratio | Inst-06 §6.8 | ✓ (Inst-02 loose wording — A.2.8) |
| Casimir pressure 1.3e-3 N/m² at 1 µm | Inst-05 §5.15 | ✓ |
| BBO coherence length ≈ 15 µm | Inst-05 D44-5.13 | ✓ internally consistent (Sellmeier indices Level B) |

### A.2 Errors found

**A.2.1 — CRITICAL — Sagnac phase formula for light-pulse atom interferometers is wrong (systematic, three locations).**
- Inst-07 §7.5 (text + Worked Example D44-7.5): states φ_rot = 4πAΩ/(λ_L c) "the same Sagnac formula as optical ring lasers", with λ_L = 780 nm and "enclosed area A = v_rT² = 2.95×10⁻³ m²".
- Inst-04 §4.10 and Inst-05 §5.9 repeat a variant: φ_Sagnac = 4πΩ·A/(λ_dB c) with λ_dB = h/(mv).
- **Problem:** For matter waves the Sagnac phase is Φ = 4πEAΩ/(hc²) with E = Mc², i.e. φ = (2m/ℏ)·Ω·A = 4πΩ·A/(λ_dB·v_dB) — the correct compact de Broglie form divides by λ_dB·v_dB = h/m, **not** λ_dB·c (error factor v/c ~ 10⁻⁸ for thermal atoms). Inst-07's version uses the *optical* wavelength λ_L where the matter-wave scale (Compton/de Broglie) is required — wrong by ~10¹⁰. Additionally, "A = v_r T²" has units m·s, not m² (the physical enclosed area of a Mach–Zehnder is set by recoil separation × atomic travel ~ v_r·v·T²; equivalently the rotation phase is the Coriolis term φ = 2k_eff·(Ω×v)T², which §4.10 states correctly in the preceding sentence). The correct order-of-magnitude phase for Earth's rotation in this geometry is ~10⁻¹–10⁰ rad (Coriolis form), not 7.9×10⁻⁹ rad; the derived sensitivity claim ("1 nrad → 6×10⁻⁶ rad/s") is correspondingly wrong by orders of magnitude.
- **Significance:** This is the flagship rotation-sensing formula of the domain; it is reproduced in three installments, one of them a numbered worked example.
- **Severity:** CRITICAL.
- **Correction:** Replace with the Coriolis form φ_rot = 2k_eff·(Ω×v)T² (or equivalently φ = (2m/ℏ)Ω·A with a correctly-defined area A ~ v_r v T²); recompute D44-7.5; align §4.10/§5.9 wording. Verification source: Kasevich & Chu PRL 66, 1731 (1991) [B34]; Cronin et al. RMP 81, 1051 (2009) [B75]; Barrett/Bouyer review (arXiv 1603.03246).

**A.2.2 — MAJOR — Gravitational-redshift worked example is off by 10³.** Inst-09 D44-9.2: "Δh = 1 cm produces Δν = ν × 1.1×10⁻¹⁸ ≈ 0.47 Hz". With ν = 4.3×10¹⁴ Hz, Δν = 4.3e14 × 1.1e-18 = 4.7×10⁻⁴ Hz = **0.47 mHz**, not 0.47 Hz. The fractional coefficient and the "requires ~10⁻¹⁸ comparison" conclusion are correct; only the absolute beat frequency is wrong. **Severity:** MAJOR (worked-example arithmetic). **Correction:** 0.47 Hz → 0.47 mHz.

**A.2.3 — MAJOR — Atom-interferometer gradiometer worked example is off by 10³ and mislabels the signal size.** Inst-09 D44-9.3: coefficient φ/(∂g/∂z) = k_eff·L·T² = 8×10⁴ s², so a gradient of 10⁻¹² s⁻² gives φ = 8×10⁻⁸ rad, not the stated 8×10⁻⁵ rad. Moreover "10⁻¹² s⁻² (typical crustal signal at ~100 m depth)" and the earlier "~10⁻¹² s⁻² (Eötvös-class)" label (§9.3 text) are wrong by ~10³–10⁴: 1 Eötvös = 10⁻⁹ s⁻², so 10⁻¹² s⁻² is milli-Eötvös — below current state of the art — while typical crustal gravity gradients are ~10⁻⁸–10⁻⁶ s⁻². The detectability conclusion ("detectable with 10⁶ atoms at Δφ~10⁻³ in a single shot") is also inverted: 8×10⁻⁸ ≪ 10⁻³. With a realistic 10⁻⁸ s⁻² gradient, φ ≈ 8×10⁻⁴ rad — marginally detectable, which is the correct physics. **Severity:** MAJOR. **Correction:** fix arithmetic, relabel the gradient magnitude, restate detectability.

**A.2.4 — MAJOR — Dual-comb spectral resolution claim is inverted.** Inst-10 §10.3 text and Worked Example D44-10.3: "interferogram lasts T = 1/Δf_rep = 0.5 ms, giving spectral resolution δν ≈ Δf_rep = 2 kHz … The comb tooth spacing f_rep = 100 MHz does not limit resolution … only Δf_rep does." **Problem:** in dual-comb spectroscopy the RF resolution of one interferogram is 1/T = Δf_rep, but the optical-to-RF down-conversion factor is Δf_rep/f_rep, so the *optical* resolution per interferogram is δν_opt = f_rep (= 100 MHz, the comb tooth spacing). Reaching δν = 2 kHz requires averaging N ≈ f_rep/δν ≈ 5×10⁴ interferograms (~25 s at 2 kHz rate), not 0.5 ms. The "2000× speed advantage" and "δν = 10 Hz at Δf_rep = 10 Hz" claims inherit the same error. **Severity:** MAJOR. **Correction:** state resolution ≈ f_rep per shot (or f_rep/N after N-period coherent averaging); cite Cundiff & Ye [B71] correctly. Verification: dual-comb reviews (e.g., Picqué & Hänsch, Nat. Photon. 2019; Newbury et al.).

**A.2.5 — MAJOR — Historical error in Part 14: 2021 Nobel mischaracterized.** Inst-12 §14.4: "The 2018/2021 prizes in adjacent quantum technology ([D44-B91], [D44-B99])". The 2021 Physics Prize (Manabe, Hasselmann, Parisi — climate modeling and complex systems) is **not** quantum technology or AMO-adjacent in the sense used; only 2018 (Ashkin tweezers; Strickland–Mourou CPA) qualifies, plus 2024–2025 per B99. **Severity:** MAJOR (factual historical error in synthesis). **Correction:** remove or correct the 2021 reference.

**A.2.6 — MODERATE — Ca⁺ Doppler-cooling estimate uses a wrong linewidth.** Inst-05 D44-5.10: "Doppler cooling reaches n̄ ~ Γ/(4ω_sec) ≈ 4.6 MHz/(6.8 MHz) ~ O(1)". The Ca⁺ 397 nm S₁/₂–P₁/₂ linewidth is Γ/2π ≈ 20–23 MHz, not 4.6 MHz (4.6 MHz is closer to the 866 nm D₃/₂ repump or a mis-typed value). The conclusion (n̄ ~ O(1)) is unchanged with the correct Γ. **Severity:** MODERATE. **Correction:** use Γ/2π ≈ 22 MHz → n̄ ≈ 3–5.

**A.2.7 — MODERATE — "Maiman-class" 300 J stored energy attribution.** Inst-07 D44-7.1 calls E_stored ≈ 300 J "the Maiman-class pulse energy, [D44-B12]". Maiman's 1960 ruby laser was a small rod (~1 cm × 11 cm) with output energies of order ~1 J and far smaller stored inversion energy; ~300 J stored / ~20 GW is characteristic of large laboratory Q-switched ruby systems, not the first laser. The arithmetic is internally consistent but the historical anchoring overstates the demonstration. **Severity:** MODERATE. **Correction:** either relabel as a generic large Q-switched ruby or use documented Maiman parameters.

**A.2.8 — MODERATE — Harmonic order misquote.** Inst-10 D44-10.1: 34.7 eV cutoff "harmonic order ≈ 27". 34.7 eV / 1.55 eV (800 nm) ≈ **22** (H22). Inst-04 D44-4.7's ~34th harmonic at 2×10¹⁴ W/cm² is correct — the two examples are consistent with each other only if the order is recomputed; the Inst-10 figure is wrong. **Severity:** MODERATE. **Correction:** ≈27 → ≈22.

**A.2.9 — MODERATE — CSAC stability figure likely overstated.** Inst-13.6 table and Inst-09 §9.1: "CSAC ~3×10⁻¹² at 1 s" / "σ_y ~ 10⁻¹⁰/day-class". The Schwindt et al. 2010 CSAC [B41] demonstrated ~3×10⁻¹¹/√τ-class short-term stability with a flicker floor near ~10⁻¹² over a day; "3×10⁻¹² at 1 s" appears ~10–30× too good. **Severity:** MODERATE. **Correction:** verify against B41; likely ~1–3×10⁻¹¹ at 1 s.

**A.2.10 — MINOR — Photodiode NEP worked example small slips.** Inst-05 D44-5.14: NEP = 3.6×10⁻¹¹ W/√Hz is correct, but "~72 pW/√Hz-equivalent" should be ~36 pW, and "1 mW signal (2×10¹⁵ photons/s)" at 800 nm is ~4×10¹⁵ photons/s. **Severity:** MINOR.

**A.2.11 — MINOR — Citation mismatches.** (a) Inst-09 §9.4 cites [D44-B80] (Hadfield detector review) and [D44-B50] (HOM) for "2019 Google quantum-supremacy and photonic boson-sampling" — neither is the relevant primary source; (b) Inst-13.6 eEDM row (ThO |d_e| ≲ 10⁻²⁹ e·cm) cites [B23] (KRb molecules) and [B68] (Bernath textbook) — the ACME result has no bibliography entry; (c) Inst-10 §10.3 cites [D44-B98] (Okoshi self-heterodyne linewidth) for electro-optic combs; (d) Inst-13.7 "1975 first collimated atomic beam (Phillips–Metcalf precursor)" is a dubious landmark cited to [B16] (the 1982 Zeeman-slower paper); (e) §13.6 "Gravity gradiometer ~10⁻⁸–10⁻⁹ g/√Hz" uses nonstandard units for a gradiometer. **Severity:** MINOR–MODERATE (group as MODERATE for the missing primary sources).

**A.2.12 — MINOR — B91 (Nobel archives) used as generic historical source.** Throughout Parts 1–2, [D44-B91] is cited for non-Nobel technical/historical claims (Franck–Hertz mechanism, Hall 1966 saturated absorption, molasses temperatures, BEC "first" details). Nobel records verify laureate attributions only; the scientific claims need B1–B18 or reviews. The treatment is transparent about this in §15.2.4, but individual citations are stretched. **Severity:** MINOR.

**A.2.13 — MINOR — Terminology looseness.** (a) Inst-02 §2.7.4 pairs Efimov energy ladder e^{−2πn/s₀} with "scaling factor ~22.7" — 22.7 is the length/scattering-length ratio; the energy ratio is ~515 (Inst-06 §6.8 states this correctly); (b) Inst-02 "Bell Labs/TPD" for Hall's 1966 work is an odd affiliation string; (c) "²²⁹Th direct laser excitation demonstrated in 2019" — the 2019 claim was subsequently contested/re-refined (properly flagged C/D in the text); (d) §4.10/§5.9 Sagnac "Level B; conventions vary" hedge does not excuse the λ_dB·c formula (see A.2.1). **Severity:** MINOR.

## B. Mathematical integrity report

- All displayed equations in §5.1–§5.16 and the §13.2 equation index were checked for dimensional consistency and standard form: Rabi frequency, scattering rate, Doppler force/friction, Lamb–Dicke parameter, evaporative-cooling scaling, dipole-trap AC Stark shift, lattice Hubbard parameters, comb equations, Allan variance, AI phase, Mathieu equation and secular frequency, effusion flux, transform limit, HHG cutoff, SHG sinc² efficiency, NEP, Casimir force, Yukawa potential, Eötvös parameter — **all dimensionally correct and convention-consistent**.
- Two formula-level defects: (i) the Sagnac matter-wave form (A.2.1 — the only CRITICAL item); (ii) §5.12's inline "Recompute:" digression in D44-5.12 is a messy self-correction left in the text (correct conclusion, sloppy presentation — MINOR editorial).
- Numerical coefficients verified: U_p = 9.33×10⁻¹⁴·I·λ² eV; T_c = (ℏω̄/k_B)(N/1.202)^{1/3}; μ = (ℏω̄/2)(15Na_s/a_ho)^{2/5}; ω_sec ≈ qΩ_RF/(2√2); Γ = π·√R/(1−R); Casimir π²ℏc/240d⁴ — all correct.
- Unit-check discipline is good throughout: nearly every worked example carries an explicit unit check, and the checks themselves are correct (except where the underlying number is wrong, A.2.2–A.2.4).

## C. Coverage and completeness report

- **All 15 parts present**, every TOC section number 1.1–15.2 realized as a heading in the installments. Verified against `00_metadata.json` `sections_completed` (122 leaf sections) and the TOC tree.
- **Part-13-pulled-forward deviation:** Part 13 (§§13.1–13.12) was delivered inside Installment 11 rather than Installment 12. Assessment: **acceptable boundary drift, not a scope loss** — the content exists, is complete (glossary, equation index, symbol index, CODATA table, units, instrument tables, timeline, scientists, experiments, facilities, textbooks, data tables), and the deviation is documented in three places (TOC ACTUAL MAPPING, Inst-11 SCR, Inst-12 header note). Installment 12 covers Parts 14–15 completely within its word envelope.
- **Word count:** 82,417 vs 75,000 target (+9.9%) — over target is permitted by the directive; no padding detected in sampled sections.
- **Coverage gaps (minor):** TOC leaf items that are thin or arguably under-covered on inspection: §10.11 molecular parity violation (¹³⁷BaF mentioned in TOC but only implicitly covered — verify); several Part-8 apparatus subsections are compact relative to their importance (e.g., §8.11 molecular cooling ~2 pages for a large subfield); Bell-test "device-independent randomness" (§7.8.4) is brief. None rises above MODERATE.
- **Duplication:** minimal; the §4.x→§5.x→§6.x layering (definition → catalog → model) is intentional per the template and is cross-referenced, not duplicated verbatim.

## D. Source verification report

- **Citation audit claim verified:** extraction of `[D44-Bnn]` keys across all 12 installments returns exactly **99 unique keys, B1–B99, all cited** — the Inst-12 §15.1 claim is TRUE.
- **Bibliography quality:** spot-verified ~35 entries against known literature — Franck–Hertz, Stern–Gerlach, Rabi, Ramsey, Bloch/Purcell NMR, Townes maser, Schawlow–Townes, Maiman, Javan, Ashkin (1970/1985), Phillips–Metcalf, Chu molasses, Raab MOT, Cornell–Wieman/Ketterle BEC, DeMarco–Jin, Greiner Mott, Ni KRb, Ospelkaus STIRAP, Monroe CNOT, Aspect/Clauser–Freedman/Hensen Bell tests, Udem comb, Strickland–Mourou CPA, Paul/Hentschel attosecond, Kasevich–Chu, Katori magic wavelength, Rosenband, Huntemann, Schwindt CSAC, McGuirk gradiometer, Touboul MICROSCOPE, Lamoreaux Casimir, Myers tritium, Endres tweezers, Browaeys Rydberg, Gaebler Be⁺, Wu squeezing, Hong HOM, Budker magnetometry, plus gap-fill B96–B99 — **all real, correctly attributed, venue/year accurate**. The "DOIs omitted where unsure" policy is followed. **No fabricated references found.**
- **Citation precision issues:** see A.2.11–A.2.12 (wrong keys for boson-sampling/eEDM/EO-comb claims; B91 stretched beyond its Nobel-archive scope). MODERATE overall — no fabricated citations, but ~4 claims lack an appropriate key.
- **Carried flags:** the metadata/Inst-12 flag list (entanglement-enhanced metrology D; quantum repeaters D; photon-mass D; ²²⁹Th clock C/D; Majorana/fermionic FQH/space combs/macroscopic superpositions D; Efimov non-identical C; Mott U/J B; Bertsch ξ B/C; Schawlow–Townes prefactor B; anomalous ion heating B) is **accurately and consistently carried** through every installment's continuity record and is scientifically honest — these are genuine open problems, correctly leveled.

## E. Missing topics and sections

- No TOC-mandated section is missing. Minor thin spots: §10.11 parity-violation in molecules (¹³⁷BaF per TOC) should be confirmed present or explicitly deferred; Rydberg-atom *spectroscopy/tweezer* coverage leans on B47 review rather than primary experiments; microwave-frequency AMO (cavity QED with Rydberg atoms, circuit-QED boundary) is appropriately deferred to D24/D27 but a pointer paragraph would help.
- No CRITICAL or MAJOR coverage omissions found.

## F. Recommended corrections (ERRATA)

| # | Severity | Location | Correction |
|---|---|---|---|
| E1 | CRITICAL | Inst-04 §4.10; Inst-05 §5.9; Inst-07 §7.5 + D44-7.5 | Replace Sagnac formula with φ = 2k_eff·(Ω×v)T² / (2m/ℏ)Ω·A; fix de Broglie form to λ_dB·v_dB; recompute D44-7.5 (order ~10⁻¹–10⁰ rad for Earth rotation); remove "same formula as optical ring lasers" claim for the atom version |
| E2 | MAJOR | Inst-09 D44-9.2 | 0.47 Hz → 0.47 mHz |
| E3 | MAJOR | Inst-09 D44-9.3 + §9.3 text | φ = 8×10⁻⁵ → 8×10⁻⁸ rad for 10⁻¹² s⁻²; relabel gradient (~10⁻⁸–10⁻⁶ s⁻² crustal; 10⁻¹² s⁻² is sub-Eötvös frontier); fix detectability sentence |
| E4 | MAJOR | Inst-10 §10.3 + D44-10.3 | Resolution ≈ f_rep per interferogram; δν = Δf_rep·(f_rep/Δf_rep)… i.e. optical resolution = f_rep/N after N periods; 2 kHz needs ~25 s averaging; fix "only Δf_rep does" sentence |
| E5 | MAJOR | Inst-12 §14.4 | Remove/correct "2021 prizes in adjacent quantum technology" |
| E6 | MODERATE | Inst-10 D44-10.1 | harmonic order ≈27 → ≈22 |
| E7 | MODERATE | Inst-05 D44-5.10 | Γ(Ca⁺ 397) 4.6 MHz → ~20–23 MHz; n̄ estimate → O(1–5) |
| E8 | MODERATE | Inst-07 D44-7.1 | 300 J "Maiman-class" → relabel as large Q-switched ruby system |
| E9 | MODERATE | Inst-11 §13.6 + Inst-09 | CSAC 3×10⁻¹²@1s → verify vs B41 (~1–3×10⁻¹¹) |
| E10 | MODERATE | Inst-09 §9.4; Inst-11 §13.6; Inst-10 §10.3; Inst-11 §13.7 | Fix citation keys for boson-sampling, eEDM, EO-comb, 1975 beam claim; add primary sources if scope allows |
| E11 | MINOR | Inst-05 D44-5.14; Inst-02 §2.7.4/§2.5.1; Inst-04 §4.10 hedge | pW/photon-rate slips; Efimov 22.7-vs-515 wording; "Bell Labs/TPD" |

## G. Final readiness assessment

**Verdict: `audited_with_flags` — NOT ready for `complete_audited`.**

The treatise is structurally complete, well-organized, honestly leveled, and its bibliography is genuine and fully cited — a strong draft. However, the audit found **1 CRITICAL** (systematic Sagnac-phase formula error across three installments, including a numbered worked example whose result is wrong by ~10 orders of magnitude) and **4 MAJOR** issues (two 10³-level worked-example arithmetic errors, an inverted dual-comb resolution claim, and a 2021-Nobel historical error). Per AUDIT_PROMPT.md, `complete_audited` requires CRITICAL and MAJOR issues resolved or explicitly waived with justification — none are waivable; all have concrete corrections.

**Recommended path:** apply ERRATA E1–E5 as a dated errata installment (the protocol requires corrections as new installments/correction notes, never silent edits — consistent with the Inst-06 §6.0 precedent), then E6–E10, re-run the citation audit, and only then update `00_metadata.json` status to `complete_audited`. Estimated effort: one focused errata installment (~1,500–2,500 words) covering E1–E10 plus a short addendum to §13.2 equation index.

**Metadata action taken:** status set to `audited_with_flags` (see `00_metadata.json`); `audit_notes` field added pointing to this report.
