---
title: "PHYS-D44 — ERRATA 01 (dated corrections)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/installments/PHYS-D44-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Authority:** `standards/STANDARDS_ADDENDUM.md` S4 and `standards/AUDIT_PROMPT.md` — corrections are issued as dated errata installments; **the installment prose is not silently edited**. This document is authoritative: wherever an installment contradicts an entry below, the entry below governs. Source audit: `audit/PHYS-D44_AUDIT.md` (ERRATA E1–E11). Severity labels follow the audit."
---
# PHYS-D44 — ERRATA 01 (dated corrections)

**Date:** 2026-11-24 · **Authority:** `standards/STANDARDS_ADDENDUM.md` S4 and `standards/AUDIT_PROMPT.md` — corrections are issued as dated errata installments; **the installment prose is not silently edited**. This document is authoritative: wherever an installment contradicts an entry below, the entry below governs. Source audit: `audit/PHYS-D44_AUDIT.md` (ERRATA E1–E11). Severity labels follow the audit.

**Reading convention.** "Original claim" quotes the installment text (line numbers refer to the files as audited on 2026-11-24). "Correction" gives the replacement value/formula with enough derivation to verify. "Evidence" gives the verification level per the treatise's A–D scheme. "Affected file" lists every installment whose prose must be read through this erratum.

---

## E1 — CRITICAL — Matter-wave Sagnac phase formula (three locations + two propagations)

**Original claims.**

- `PHYS-D44-Inst-04.md` §4.10 (~line 187): "in the Sagnac geometry the enclosed spacetime area gives φ_Sagnac = 4π **Ω**·**A**/(λ_dB c) with λ_dB = h/(mv) the atomic de Broglie wavelength — equivalent forms of the same rotation sensitivity (Level B…)". The same wrong form is repeated in the installment's EQUATIONS DOCUMENTED summary (~line 338: `φ_Sagnac = 4πΩ·A/(λ_dB c)`).
- `PHYS-D44-Inst-05.md` §5.9 (~line 235): "Sagnac area phase φ_Sagnac = 4π**Ω**·**A**/(λ_dB c)".
- `PHYS-D44-Inst-07.md` §7.5 (~line 142): "φ_rot = 4πAΩ/(λ_L c) — the same Sagnac formula as optical ring lasers but with the enclosed area A = v_r T²". Worked Example D44-7.5 (~lines 146–152): λ_L = 780 nm, v_r = 1.18×10⁻² m·s⁻¹, "A = v_r T² = 2.95×10⁻³ m²", and a resulting rotation phase of order 10⁻⁸–10⁻⁹ rad with a derived sensitivity "1 nrad → 6×10⁻⁶ rad/s". Figure D44-7.5's caption repeats "φ_rot ∝ AΩ/λc".
- Propagated copies: `PHYS-D44-Inst-08.md` §8.x (~line 148) applies the §7.5 formula to Coriolis compensation of atom interferometers; `PHYS-D44-Inst-02.md` (~line 383) states the *optical* Sagnac phase as "φ_Sagnac = 4πA·Ω/λc²" (see AO-1 below — that form is also nonstandard).

**Why it is wrong.**

1. For a light-pulse (Mach–Zehnder) atom interferometer the rotation phase is the Coriolis term already stated correctly in §4.10's preceding sentence:

   **φ_rot = 2 k_eff·(Ω × v) T²**

   where v is the atomic velocity component transverse to k_eff, T the interrogation time, and k_eff ≈ 2k_L for counter-propagating Raman/Bragg beams (Level A; Kasevich & Chu, PRL 66, 1731 (1991) [B34]; Cronin, Schmiedmayer & Pritchard, RMP 81, 1051 (2009) [B75]; Barrett & Bouyer review, arXiv:1603.03246). This is *not* "the same formula as optical ring lasers": the optical Sagnac phase 8πAΩ/(λc) applies to photons in a physical loop; the matter-wave version is a Coriolis/spacetime-area phase of a freely falling atom, with the enclosed area set by the atomic trajectories rather than by a cavity perimeter.
2. The de Broglie "compact" form quoted in §4.10/§5.9 divides by λ_dB·c. The correct denominator is **λ_dB·v_dB = h/m** — a velocity-independent constant — giving φ = 4πΩ·A/(λ_dB·v_dB) = (2m/ℏ)Ω·A (see derivation below). Using λ_dB·c understates the phase by ~v_dB/c ~ 10⁻⁸ for the relevant atomic velocities.
3. Inst-07's version uses the *optical* wavelength λ_L = 780 nm where the matter-wave scale is required — wrong by ~10¹⁰. Its area "A = v_r T²" has units m·s, not m²: the true enclosed area of a Mach–Zehnder is A ~ v_r·v⊥·T² (recoil separation × transverse travel), i.e. the Coriolis form above with the identification 2k_eff v⊥T² = (2m/ℏ)Ω·A.
4. The worked-example result (~10⁻⁸–10⁻⁹ rad) and the derived sensitivity ("1 nrad → 6×10⁻⁶ rad/s") are correspondingly wrong by orders of magnitude; the correct Earth-rotation phase in a fountain geometry is of order 10⁻¹–10¹ rad (phase wraps many fringes — which is precisely why rotation compensation in §8.x matters).

**Corrected derivation (for the errata record).**

For counter-propagating Raman beams, the laser phase imprinted on the atom is φ_laser = k_eff·z, and the atom's trajectory z(t) in the rotating frame acquires a Coriolis displacement δz = (Ω×v)_∥ t². The interferometer phase is the second difference of the laser phase sampled at the three pulses (t = 0, T, 2T):

φ_rot = k_eff·[δz(0) − 2δz(T) + δz(2T)] = 2 k_eff·(Ω×v) T².

Equivalently, with the recoil velocity v_r = ℏk_eff/(2m) and transverse velocity v⊥, the two arms enclose area A = 2v_r·v⊥·T² (units m² ✓), and since ℏk_eff = 2mv_r:

(2m/ℏ) Ω·A = (2m/ℏ) Ω·2v_r v⊥ T² = 2 k_eff·(Ω×v⊥) T²  ✓

Compact de Broglie check: λ_dB·v_dB = (h/mv)·v = h/m, so 4πΩ·A/(λ_dB·v_dB) = 4πΩ·A·m/h = (2m/ℏ)Ω·A ✓ — the h/m form is exact and velocity-independent; λ_dB·c is wrong by the factor c/v_dB.

**Corrected Worked Example (replaces D44-7.5).** Consider the same ⁸⁷Rb fountain parameters: T = 0.5 s, k_eff = 1.61×10⁷ m⁻¹, Earth's rotation rate Ω_E = 7.29×10⁻⁵ rad/s. Take the transverse velocity v⊥ = 1 mm·s⁻¹ (characteristic horizontal drift of a fountain cloud; scale linearly for other geometries):

φ_rot = 2·(1.61×10⁷)·(7.29×10⁻⁵)·(1×10⁻³)·(0.25) ≈ **0.59 rad**

(≈0.44 rad after projecting Ω onto the horizontal plane at mid-latitudes; ~6 rad if v⊥ = 10 mm·s⁻¹ — i.e. the phase is of order unity to tens of radians and wraps many fringes, not 10⁻⁹ rad.) Phase-to-rate conversion: δΩ = δφ/(2k_eff·v⊥·T²); with shot-noise δφ = 10⁻³ rad (N = 10⁶, C = 0.3 gives δφ ≈ 3×10⁻³, same order): δΩ ≈ 10⁻³/(2·1.61×10⁷·1×10⁻³·0.25) ≈ **1.2×10⁻⁷ rad·s⁻¹ per shot** for v⊥ = 1 mm·s⁻¹; for v⊥ = 1.18×10⁻² m·s⁻¹ (recoil-scale transverse velocity) δΩ ≈ 1×10⁻⁸ rad·s⁻¹. The original "1 nrad → 6×10⁻⁶ rad/s" figure is corrected to δΩ ≈ 10⁻¹⁴–10⁻¹³ rad·s⁻¹ per nrad shot — i.e. atom interferometers are ~10⁸ *more* rotation-sensitive than the erroneous text implied.

**Evidence:** Level A for the formula and corrected scaling (primary literature above); Level B for the specific numerical illustration (v⊥ is geometry-dependent; order-of-magnitude is robust).

**Affected files:** `PHYS-D44-Inst-04.md` (§4.10 text + EQUATIONS DOCUMENTED line), `PHYS-D44-Inst-05.md` (§5.9), `PHYS-D44-Inst-07.md` (§7.5 text, D44-7.5, Figure D44-7.5 caption, WORKED EXAMPLES summary), `PHYS-D44-Inst-08.md` (Coriolis-compensation paragraph quoting the §7.5 formula), `PHYS-D44-Inst-02.md` (line ~383 — see AO-1). Optical ring-laser/FORS formulas elsewhere (§9.3 line ~98, §13.x index "Sagnac φ = 8πAΩ/(λc) (RLG)") are *correct for photons* and are unaffected.

---


![PHYS-D44 Atomic, Molecular and Optical Experimental Physics: Detector output: dark counts + calibration pulses](assets/plots/dark_counts.png) <!-- asset:PHYS-D44-dark_counts.png -->
## E2 — MAJOR — Gravitational-redshift worked example off by 10³

**Original claim.** `PHYS-D44-Inst-09.md` Worked Example D44-9.2 (~line 90): "a clock pair at ν ≈ 4.3×10¹⁴ Hz (Sr) separated by Δh = 1 cm produces Δν = ν × 1.1×10⁻¹⁸ ≈ 0.47 Hz".

**Correction.** Δν = 4.3×10¹⁴ × 1.1×10⁻¹⁸ = 4.7×10⁻⁴ Hz = **0.47 mHz**, not 0.47 Hz. The fractional coefficient (~1.1×10⁻¹⁶ per metre, hence 1.1×10⁻¹⁸ for 1 cm) and the conclusion that 1 cm height resolution requires ~10⁻¹⁸ fractional comparison are both correct and unchanged; only the absolute beat frequency was wrong by 10³. The companion summary line (~line 221, "1 cm height ↔ ~0.47 Hz at Sr") must read ~0.47 mHz.

**Evidence:** Level A (arithmetic verified: 4.3e14 × 1.1e-18 = 4.73e-4 Hz).

**Affected file:** `PHYS-D44-Inst-09.md` (D44-9.2 + §13.x summary echo in Inst-09's own continuity block ~line 221).

---

## E3 — MAJOR — Gradiometer worked example off by 10³; gradient magnitude mislabeled; detectability inverted

**Original claims.** `PHYS-D44-Inst-09.md` §9.3 text (~line 94): gradiometers "measure ∂g/∂z at ~10⁻¹² s⁻² (Eötvös-class) sensitivity". Worked Example D44-9.3 (~line 102): "a gradient of 10⁻¹² s⁻² (typical crustal signal at ~100 m depth) gives φ ≈ 8×10⁻⁵ rad — detectable with ~10⁶ atoms at shot-noise Δφ ~ 10⁻³ rad in a single shot". Summary echo ~line 223 repeats "10⁻¹² s⁻² gradient → φ ≈ 8×10⁻⁵ rad".

**Correction.** The coefficient is correct: φ = k_eff·(∂g/∂z)·L·T² = 1.6×10⁷ × 0.5 × 0.01 = **8×10⁴ rad per (s⁻²)**. Therefore:

- A gradient of 10⁻¹² s⁻² gives φ = 8×10⁴ × 10⁻¹² = **8×10⁻⁸ rad**, not 8×10⁻⁵ rad (10³ error).
- 10⁻¹² s⁻² is **not** "Eötvös-class": 1 Eötvös = 10⁻⁹ s⁻², so 10⁻¹² s⁻² is milli-Eötvös — below the best demonstrated atom-gradiometer sensitivity, i.e. a *frontier* rather than "typical crustal" signal. Typical crustal gravity gradients at ~100 m depth are ~10⁻⁸–10⁻⁶ s⁻².
- Detectability conclusion inverted: 8×10⁻⁸ ≪ Δφ ~ 10⁻³, so a 10⁻¹² s⁻² gradient is **not** single-shot detectable with 10⁶ atoms. With a realistic crustal gradient of 10⁻⁸ s⁻², φ ≈ 8×10⁴ × 10⁻⁸ = **8×10⁻⁴ rad**, which *is* marginally detectable at Δφ ~ 10⁻³ — the correct physics statement. State-of-the-art sensitivity claims should be re-leveled to Level B with the corrected units (see also E10-e on the §13.6 units entry).

**Evidence:** Level A for the arithmetic and the Eötvös conversion (1 E = 10⁻⁹ s⁻²); Level B for the "typical crustal" gradient range (survey-dependent, order-of-magnitude).

**Affected file:** `PHYS-D44-Inst-09.md` (§9.3 text, D44-9.3, summary echoes ~lines 217–223); cross-reference `PHYS-D44-Inst-11.md` §13.6 gradiometer row (E10-e).

---

## E4 — MAJOR — Dual-comb spectral resolution claim inverted

**Original claims.** `PHYS-D44-Inst-10.md` §10.3 (~line 96): "the interferogram duration T = 1/Δf_rep sets the spectral resolution δν ≈ Δf_rep, giving kHz-to-MHz resolution in microseconds of acquisition"; Figure D44-10.1 caption (~line 100): "spectral resolution δν = Δf_rep, acquisition window 1/Δf_rep". Worked Example D44-10.3 (~line 102): "f_rep ≈ 100 MHz and Δf_rep = 2 kHz: the interferogram lasts T = 1/Δf_rep = 0.5 ms, giving spectral resolution δν ≈ Δf_rep = 2 kHz … a 2000× speed advantage … at Δf_rep = 10 Hz, T = 0.1 s and δν = 10 Hz … The comb tooth spacing f_rep = 100 MHz does not limit resolution … only Δf_rep does." EQUATIONS DOCUMENTED (~line 258) and WORKED EXAMPLES summary (~lines 263–264) repeat "δν ≈ Δf_rep".

**Correction.** In dual-comb spectroscopy the RF-domain resolution of one interferogram period is indeed 1/T = Δf_rep, but the optical spectrum is recovered by down-conversion with factor Δf_rep/f_rep: each comb tooth's neighborhood is mapped into one RF bin. The *optical* resolution obtainable from N coherently averaged interferogram periods is

**δν_opt = f_rep / N**,  with N = number of averaged periods = T_meas·Δf_rep,

equivalently δν_opt = f_rep/(T_meas·Δf_rep). A single 0.5 ms interferogram (N = 1) resolves only to **f_rep = 100 MHz** — the comb tooth spacing — not 2 kHz. Reaching δν = 2 kHz requires N = f_rep/δν = 5×10⁴ periods, i.e. T_meas ≈ 25 s at a 2 kHz acquisition rate (or ~83 min if the same N is taken at Δf_rep = 10 Hz with 0.1 s periods). Likewise, δν = 10 Hz requires N = 10⁷ periods — ~11.6 days at Δf_rep = 10 Hz, or ~1.4 h at Δf_rep = 2 kHz. The "2000× speed advantage over a scanning spectrometer" claim and the "only Δf_rep does [limit resolution]" sentence are therefore backwards as written: Δf_rep sets the *acquisition/update rate* (and the RF-domain resolution), while f_rep sets the per-shot optical resolution; sub-f_rep resolution is bought with coherent averaging time, not with a short interferogram. (Level A; Cundiff & Ye RMP 75, 325 (2003) [B71]; dual-comb reviews e.g. Picqué & Hänsch, Nat. Photon. 13, 146 (2019); Newbury et al.)

**Affected file:** `PHYS-D44-Inst-10.md` (§10.3 text, Figure D44-10.1 caption, D44-10.3, EQUATIONS DOCUMENTED, WORKED EXAMPLES summary).

---

## E5 — MAJOR — 2021 Nobel mischaracterized in Part 14

**Original claim.** `PHYS-D44-Inst-12.md` §14.4 (~line 105): "The 2022 Nobel Prize to Aspect, Clauser, and Zeilinger ([D44-B91]) and the 2018/2021 prizes in adjacent quantum technology ([D44-B91], [D44-B99] for 2024–2025 laureate verification) bracket this era's recognition."

**Correction.** The 2021 Physics Prize (Syukuro Manabe, Klaus Hasselmann, Giorgio Parisi — climate modeling and complex systems) is **not** quantum technology or AMO-adjacent. The qualifying adjacent prizes are: **2018** (Arthur Ashkin — optical tweezers/optical trapping; Gérard Mourou & Donna Strickland — chirped-pulse amplification — both squarely within this treatise's scope) and **2024–2025** per [B99] (2025: Clarke/Devoret/Martinis Josephson-junction macroscopic quantum mechanics — superconducting-qubit technology at the D44/D24 boundary). Read "the 2018/2021 prizes" as "the 2018 prize (and the 2024–2025 prizes per B99)"; 2021 should be dropped or, if the timeline intends completeness, noted as an unrelated prize year.

**Evidence:** Level A (Nobel records; B91/B99).

**Affected file:** `PHYS-D44-Inst-12.md` (§14.4).

---

## E6 — MODERATE — HHG harmonic order misquote

**Original claim.** `PHYS-D44-Inst-10.md` D44-10.1 (~line 80): cutoff E_c ≈ 34.7 eV → "(harmonic order ≈ 27)".

**Correction.** Driving photon energy at 800 nm is 1.55 eV; 34.7/1.55 ≈ 22.4 → **harmonic order ≈ 22 (H22)**. Consistent with Inst-04 D44-4.7's ~34th harmonic at the higher intensity 2×10¹⁴ W/cm² (E_c ≈ 53.5 eV → 53.5/1.55 ≈ 34.5). The Inst-10 figure was a misquote; the Inst-04 figure stands.

**Evidence:** Level A (arithmetic).

**Affected file:** `PHYS-D44-Inst-10.md` (D44-10.1).

---

## E7 — MODERATE — Ca⁺ Doppler-cooling linewidth

**Original claim.** `PHYS-D44-Inst-05.md` D44-5.10 (~line 255): "Doppler cooling reaches n̄ ~ Γ/(4ω_sec) ≈ 4.6 MHz/(6.8 MHz) ~ O(1)".

**Correction.** The Ca⁺ 397 nm S₁/₂–P₁/₂ linewidth is Γ/2π ≈ **20–23 MHz** (commonly quoted ~22 MHz), not 4.6 MHz (4.6 MHz is nearer the 866 nm D₃/₂ repump or a mis-typed value). With ν_sec = 1.7 MHz: n̄ ≈ Γ/(4ω_sec) = 22 MHz/(4×1.7 MHz) ≈ **3–4** — the conclusion "n̄ ~ O(1)" and the subsequent resolved-sideband claim are unchanged.

**Evidence:** Level A (NIST/Steck-style compiled Ca⁺ data; the arithmetic is convention-independent since Γ and ω_sec enter as a ratio).

**Affected file:** `PHYS-D44-Inst-05.md` (D44-5.10).

---

## E8 — MODERATE — "Maiman-class" 300 J stored energy attribution

**Original claim.** `PHYS-D44-Inst-07.md` D44-7.1 (~lines 80, 84): "stored inversion energy E_stored ≈ 300 J (the Maiman-class pulse energy, [D44-B12])" and "the stored-energy figure is the documented Maiman result, [D44-B12]".

**Correction.** Maiman's 1960 ruby laser used a small rod (~1 cm diameter × ~11 cm) with output energies of order ~1 J; ~300 J stored inversion energy dumped in ~15 ns (→ ~20 GW) characterizes **large laboratory Q-switched ruby systems**, not the first laser. The pulse-energy arithmetic (300 J / 15 ns = 20 GW) is internally correct; only the historical anchoring is overstated. Relabel as "a representative large Q-switched ruby system" or substitute documented Maiman parameters (~1 J output, much smaller stored energy).

**Evidence:** Level A for the historical correction (Maiman, Nature 187, 493 (1960) [B12]; standard laser-history references); Level B for the "large laboratory system" characterization.

**Affected file:** `PHYS-D44-Inst-07.md` (D44-7.1 and its closing Level note).

---

## E9 — MODERATE — CSAC stability figure likely overstated

**Original claims.** `PHYS-D44-Inst-11.md` §13.6 instrument table (~line 262): "CSAC | Frequency stability | ~3×10⁻¹² at 1 s | A [B41]". `PHYS-D44-Inst-09.md` §9.1 (~lines 76–78): "~3×10⁻¹⁰/day-class stability" and D44-9.1 uses "a commercial CSAC drifting at σ_y ~ 10⁻¹⁰".

**Correction.** Schwindt et al. 2010 [B41] demonstrated short-term stability of order **~1–3×10⁻¹¹ at 1 s** (τ^-1/2-class) with a flicker floor approaching ~10⁻¹² over a day — the table value "3×10⁻¹² at 1 s" is ~10–30× too good. Recommended replacement: "~3×10⁻¹¹ at 1 s, floor ~10⁻¹² (day)". The Inst-09 "~10⁻¹⁰/day-class" wording is conservative rather than wrong, but D44-9.1's worked drift (σ_y·τ = 10⁻¹⁰×86400 s ≈ 8.6 µs/day → δR ≈ 2.6 km/day) should be re-leveled: with σ_y ≈ 3×10⁻¹¹ the same arithmetic gives δt ≈ 2.6 µs/day → δR ≈ 0.78 km/day — the qualitative conclusion (CSACs are holdover devices, not standalone navigation clocks) is unchanged.

**Evidence:** Level A for the demonstrated order-of-magnitude (verify against B41 primary data before final sign-off); Level B for the day-floor figure.

**Affected files:** `PHYS-D44-Inst-11.md` (§13.6 table), `PHYS-D44-Inst-09.md` (§9.1 text + D44-9.1 drift numbers).

---

## E10 — MODERATE — Citation-key mismatches (key-mapping table)

The audit found ~4 claims lacking an appropriate bibliography key (plus one units error). Per S4 no installment prose is edited; the mapping below is the authoritative citation correction. Two resolutions are possible at the next revision pass: (i) add new bibliography keys B100+ for the missing primary sources, or (ii) accept the waiver documented here. **Waiver status: documented — claims remain Level A/B as flagged in-text; the missing keys are recorded for the bibliography maintainer.**

| # | Claim (location) | Cited keys | Problem | Correct source / recommended key | Status |
|---|---|---|---|---|---|
| a | 2019 Google quantum supremacy + photonic boson sampling (`PHYS-D44-Inst-09.md` §9.4 ~line 110) | [D44-B80] Hadfield SNSPD review; [D44-B50] Hong–Ou–Mandel | Neither is the relevant primary source | Arute et al., *Nature* **574**, 505 (2019) (Sycamore supremacy); Zhong et al., *Science* **369**, 594 (2020) (Jiuzhang boson sampling); Aaronson & Arkhipov, *Theory Comput.* **9**, 143 (2011) (boson-sampling complexity) | Waiver documented; recommend new keys (e.g., B100, B101, B102) |
| b | eEDM / ThO \|d_e\| ≲ 10⁻²⁹ e·cm (`PHYS-D44-Inst-11.md` §13.6 ~line 265 and §13.x open-problems ~line 138) | [D44-B23] KRb molecules; [D44-B68] Bernath textbook | ACME result has no bibliography entry | Baron et al. (ACME), *Science* **343**, 269 (2014); Roussy et al., *Science* **381**, 46 (2023) (HfF⁺ improved bound) | Waiver documented; recommend new key |
| c | Electro-optic frequency combs (`PHYS-D44-Inst-10.md` §10.3 ~line 94) | [D44-B98] Okoshi self-heterodyne linewidth | Wrong subfield — B98 anchors laser linewidth measurement, not EO combs | Cundiff & Ye [B71] covers combs generally; add an EO-comb-specific review (e.g., a dedicated electro-optic comb review/paper) or recite to [B71] alone | Waiver documented; recite to B71 acceptable |
| d | "1975 first collimated atomic beam (Phillips–Metcalf precursor)" (`PHYS-D44-Inst-11.md` §13.7 timeline ~line 290) | [D44-B16] Phillips & Metcalf 1982 Zeeman slower | Landmark is dubious as stated; B16 is a 1982 paper | Atomic/molecular beam physics is anchored by Ramsey's *Molecular Beams* [B64] and Scoles [B65]; Rabi's molecular-beam resonance [B3]–[B5] is the documented 1939–1950 lineage. Recommend deleting the row or replacing with the Ramsey/Rabi milestones | Waiver documented; row should be corrected or removed |
| e | "Gravity gradiometer ~10⁻⁸–10⁻⁹ g/√Hz" (`PHYS-D44-Inst-11.md` §13.6 ~line 263) | [D44-B42] McGuirk gradiometer | Nonstandard units — a gradiometer measures ∂g/∂z, not g | Relabel as gradient sensitivity ~10⁻⁸–10⁻⁹ s⁻²/√Hz (Eötvös-class units) or ~10⁻³–10⁻⁴ E/√Hz depending on convention; verify against B42 before final sign-off | Correction required at next pass |

**Affected files:** `PHYS-D44-Inst-09.md` (§9.4), `PHYS-D44-Inst-10.md` (§10.3), `PHYS-D44-Inst-11.md` (§13.6, §13.7, §12.x open-problems text ~line 138).

---

## E11 — MINOR — Terminology, arithmetic slips, and B91 citation stretch

**(a) Photodiode NEP slips** — `PHYS-D44-Inst-05.md` D44-5.14 (~line 307): NEP = 3.6×10⁻¹¹ W/√Hz is correct, but "~72 pW/√Hz-equivalent" should be **~36 pW** (NEP/ℜ already in optical power; the 2× factor was double-counted), and "1 mW signal (2×10¹⁵ photons/s)" at 800 nm is **~4×10¹⁵ photons/s** (E_photon = hc/λ ≈ 2.48×10⁻¹⁹ J → 10⁻³/2.48×10⁻¹⁹ ≈ 4.0×10¹⁵). **Evidence:** Level A arithmetic. **Affected:** Inst-05 (D44-5.14).

**(b) Efimov scaling-factor wording** — `PHYS-D44-Inst-02.md` §2.7.4 (~line 125): "binding energies form a geometric ladder E_n = E_0·exp(−2πn/s₀), with scaling factor ~22.7". The number 22.7 is the **length/scattering-length** ratio e^{π/s₀}; the energy ratio is e^{2π/s₀} ≈ **515** (correctly stated in Inst-06 §6.8). Correction: "energy scaling factor ~515 (22.7 in length)". **Evidence:** Level A. **Affected:** Inst-02 (§2.7.4; check §2.5.1 for a parallel loose wording flagged in the audit).

**(c) "Bell Labs/TPD" affiliation** — `PHYS-D44-Inst-02.md` (~line 50): "demonstrated by John Hall at Bell Labs/TPD in 1966". Odd affiliation string; Hall's 1966 saturated-absorption work is associated with Bell Telephone Laboratories (later Bell Labs). Minor wording fix. **Evidence:** Level A (historical record). **Affected:** Inst-02.

**(d) §4.10/§5.9 "Level B; conventions vary" hedge** — does not excuse the λ_dB·c formula; see E1. The hedge itself may remain for sign conventions, but the formula is now fixed by E1.

**(e) B91 (Nobel archives) citation stretch — waiver documented.** [D44-B91] is the Nobel Prize archive and legitimately verifies laureate attributions (Franck–Hertz-era prizes, 2001 cooling prize, 2005 comb prize, 2018/2022 prizes). It is *stretched* where cited for non-Nobel technical claims (Franck–Hertz mechanism details, Hall 1966 saturated absorption, molasses temperatures, BEC "first" details). Recommended key-mapping for the named cases:

| Claim | Location | Currently co-cited | Correct primary/review key |
|---|---|---|---|
| Franck–Hertz quantized energy loss | Inst-02 §2.x | [B91] | [B1] Franck & Hertz 1914 |
| Hall 1966 saturated absorption | Inst-02 ~line 50, ~line 282 | [B91] | No dedicated key; use [B69] (PDH tutorial context) or add Hall's saturated-absorption paper as a new key |
| Molasses/sub-Doppler temperatures | Inst-02 ~line 85 | [B91], [B54] | [B17] Chu 1985, [B54] Metcalf & van der Straten |
| BEC "first" details | Inst-02/Inst-12 | [B91] | [B19] Cornell–Wieman, [B20] Ketterle |
| Laureate attributions (all) | throughout | [B91], [B99] | Correct as-is — this is B91's proper scope |

**Waiver:** B91 citations for laureate verification stand; technical claims should rely on the co-cited technical keys (which are present in most cases). No silent edits; remap at the next revision pass.

**(f) §5.12 "Recompute:" digression** — `PHYS-D44-Inst-05.md` D44-5.12 contains a messy self-correction left in the text (correct conclusion, sloppy presentation). Editorial cleanup recommended at next pass; no scientific error.

---

## Additional observations (outside E1–E11, recorded for the re-audit)

- **AO-1 — Optical Sagnac form in Inst-02 (~line 383):** "φ_Sagnac = 4πA·Ω/λc² for an optical interferometer" is dimensionally nonstandard (λc² gives wrong units). The standard ring-interferometer Sagnac *phase* is Δφ = 8πAΩ/(λc) for a round trip (equivalently 4πAΩ/(λc) one-way); Inst-09 §9.3 line ~98 and the §13.x index correctly use 8πAΩ/(λc) for ring lasers. Recommend correcting the Inst-02 formula to 8πAΩ/(λc) (round-trip) and clarifying "the atom-interferometer analog is NOT obtained by substituting k_eff for k — see ERRATA E1".
- **AO-2 — §10.11 molecular parity violation:** audit section E noted TOC leaf §10.11 (¹³⁷BaF) should be confirmed present or explicitly deferred; Inst-11 ~line 138 does mention "¹³⁷BaF parity violation is proposed but undemonstrated … Level C/D; flagged". Confirm §10.11's own subsection exists in the installment covering Part 10 or record an explicit deferral.
- **AO-3 — §13.2 equation index:** the audit recommended a short addendum to the §13.2 equation index for the corrected Sagnac/Coriolis entries; Inst-11's index contains no Sagnac row, so the only fix needed is ensuring no installment summary line continues to print the wrong de Broglie form (Inst-04 ~line 338 — covered by E1).

---

## Errata application log

| Erratum | Severity | Status | Applied by |
|---|---|---|---|
| E1 Sagnac matter-wave formula | CRITICAL | Documented — authoritative correction issued; prose unchanged per S4 | This installment, 2026-11-24 |
| E2 Redshift 0.47 Hz→mHz | MAJOR | Documented | This installment |
| E3 Gradiometer 10³ + relabel | MAJOR | Documented | This installment |
| E4 Dual-comb resolution | MAJOR | Documented | This installment |
| E5 2021 Nobel | MAJOR | Documented | This installment |
| E6 HHG order ≈22 | MODERATE | Documented | This installment |
| E7 Ca⁺ linewidth ~22 MHz | MODERATE | Documented | This installment |
| E8 "Maiman-class" relabel | MODERATE | Documented | This installment |
| E9 CSAC ~3×10⁻¹¹ @1 s | MODERATE | Documented (verify vs B41) | This installment |
| E10 Citation keys | MODERATE | Waivers documented; new keys B100+ recommended | This installment |
| E11 Minor items + B91 waiver | MINOR | Documented | This installment |

**Next step:** re-audit pass against this errata document; only then may `00_metadata.json` status advance to `complete_audited`.
