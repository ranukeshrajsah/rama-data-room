---
title: "PHYS-D15 — ERRATA 01 (2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D15-modern-quantum-optics/installments/PHYS-D15-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
original_incorrect: "\"for a fiber with γ = 2 W⁻¹m⁻¹, P₀ = 1 kW, β₂ = −20 fs²/m (anomalous at 1.55 µm): Ω_M = √(2×2×1000/20×10⁻³⁰) = √(4×10³²) ≈ 2×10¹⁶ s⁻¹ → frequency shift Δν = Ω_M/2π ≈ 3.2 THz.\""
errors: "(i) γ = 2 W⁻¹m⁻¹ (= 2000 W⁻¹km⁻¹) exceeds typical highly-nonlinear fiber values by ~2–3 orders of magnitude; (ii) β₂ = −20 fs²/m misstates fiber GVD — at 1.55 µm, β₂ ≈ −20 ps²/km = −2×10⁻²⁶ s²/m (equivalently −20 fs²/mm); (iii) unit conversion error: the computed Ω_M ≈ 2×10¹⁶ rad/s corresponds to Δν ≈ 3.2×10¹⁵ Hz ≈ 3.2 PHz, not 3.2 THz."
corrected_worked_example: "take γ = 0.01 W⁻¹m⁻¹ (10 W⁻¹km⁻¹, highly-nonlinear fiber, Level B), P₀ = 1 kW, β₂ = −2×10⁻²⁶ s²/m. Then"
---
# PHYS-D15 — ERRATA 01 (2026-11-24)

*Issued per audit `audit/PHYS-D15_AUDIT.md` (findings A1–A6). Per S4 protocol, installment prose is NOT silently rewritten; corrections are recorded here and supersede the cited passages.*

## E1 — Inst-06 §7.7 modulation-instability worked example (MAJOR — supersedes printed values)

**Original (incorrect):** "for a fiber with γ = 2 W⁻¹m⁻¹, P₀ = 1 kW, β₂ = −20 fs²/m (anomalous at 1.55 µm): Ω_M = √(2×2×1000/20×10⁻³⁰) = √(4×10³²) ≈ 2×10¹⁶ s⁻¹ → frequency shift Δν = Ω_M/2π ≈ 3.2 THz."

**Errors:** (i) γ = 2 W⁻¹m⁻¹ (= 2000 W⁻¹km⁻¹) exceeds typical highly-nonlinear fiber values by ~2–3 orders of magnitude; (ii) β₂ = −20 fs²/m misstates fiber GVD — at 1.55 µm, β₂ ≈ −20 ps²/km = −2×10⁻²⁶ s²/m (equivalently −20 fs²/mm); (iii) unit conversion error: the computed Ω_M ≈ 2×10¹⁶ rad/s corresponds to Δν ≈ 3.2×10¹⁵ Hz ≈ 3.2 PHz, not 3.2 THz.

**Corrected worked example:** take γ = 0.01 W⁻¹m⁻¹ (10 W⁻¹km⁻¹, highly-nonlinear fiber, Level B), P₀ = 1 kW, β₂ = −2×10⁻²⁶ s²/m. Then

	Ω_M = √(2γP₀/|β₂|) = √(2 × 0.01 × 10³ / 2×10⁻²⁶) = √(10²⁷) ≈ 3.2×10¹³ rad/s,
	Δν = Ω_M/2π ≈ 5.0×10¹² Hz ≈ 5 THz,

consistent with observed modulation-instability sideband offsets in the few-THz range for kW-class pulses in highly-nonlinear fiber (Level C; parameters schematic). Unit check: γP₀ [W⁻¹m⁻¹·W = m⁻¹] / |β₂| [s²/m] = s⁻² → Ω_M in s⁻¹ (rad/s) ✓.


![PHYS-D15 Modern and Quantum Optics: Rabi oscillations P_e(t)=sin²(Ωt/2)](assets/plots/rabi.png) <!-- asset:PHYS-D15-rabi.png -->

![PHYS-D15 Modern and Quantum Optics: Slab waveguide TE₀ profile](assets/diagrams/waveguide_profile.svg) <!-- asset:PHYS-D15-waveguide_profile.svg -->
## E2 — Inst-05 §6.7 HHG harmonic-range estimate (MODERATE — supersedes printed range)

**Original:** "for 800 nm light at 10¹⁴ W/cm² (U_p ≈ 6 eV), the cutoff reaches ~30–40 harmonics (~50–60 eV)."

**Correction:** with U_p ≈ 6.0 eV (verified: U_p[eV] ≈ 9.33×10⁻¹⁴·I[W/cm²]·λ²[µm] = 9.33×10⁻¹⁴×10¹⁴×0.64 ≈ 6.0) and I_p ≈ 15.8 eV (Ar), the cutoff is E_cut ≈ 15.8 + 3.2×6.0 ≈ 35 eV ≈ **22nd–23rd harmonic** at 800 nm (ℏω₁ = 1.55 eV). The printed "30–40 harmonics (~50–60 eV)" corresponds to I ≈ 2×10¹⁴ W/cm² or a lower-I_p gas (e.g., Xe, I_p ≈ 12.1 eV). Both regimes are experimentally routine; the printed sentence should be read as the higher-intensity/lower-I_p case.

## E3 — Inst-02 §2.12.2 pulse-duration claim (MINOR)

**Original:** "a 50-nm bandwidth at 600 nm supports ~20-fs pulses."

**Correction:** Δν = cΔλ/λ² ≈ (3×10⁸)(5×10⁻⁸)/(6×10⁻⁷)² ≈ 4.2×10¹³ Hz; Δt_min = 0.44/Δν ≈ 10.5 fs for Gaussian TBP 0.44 (intensity convention ~0.315 → ~7.5 fs). The transform-limited duration is ~10 fs, not ~20 fs; the printed value under-claims by ~2× (conservative direction, no physics error).

## E4 — Inst-02 §2.15 author list (MINOR)

**Original:** "Udem, Holzwarth, Hänsch, Witte, and Hänsch's octave-spanning Ti:sapphire comb (1999)."

**Correction:** the 1999 Optics Letters 24, 881 paper is authored by **T. Udem, R. Holzwarth, and T. W. Hänsch** only. Remove "Witte" and the duplicated "Hänsch."

## E5 — Inst-02 §2.18 Kelly/CPA conflation (MINOR)

**Original:** "more significantly, S. M. J. Kelly's 1991–1992 work on soliton mode-locking anticipated key aspects of CPA's pulse dynamics."

**Correction:** Kelly's work concerns soliton mode-locking in lasers (master-equation stability analysis), not CPA pulse dynamics; CPA (Strickland–Mourou 1985) is a linear-filter amplification technique independent of soliton mode-locking theory. The historical-priority discussion should concern CPA's own antecedents (CPA was proposed by Strickland & Mourou; related stretch/compress ideas existed earlier in classified laser-fusion work) and the separate soliton-mode-locking literature. The printed sentence conflates two distinct topics.

## E6 — Header word-count fields (MINOR, informational)

The `ACTUAL WORD COUNT` header fields of Inst-07, -08, -09, -10, -11 state ~5,500 / ~6,000 / ~3,500 / ~2,800 / ~3,000; measured `wc -w` values are 2,599 / 2,843 / 3,370 / 3,344 / 2,317. `00_metadata.json` `actual_words` (52,370) is authoritative; header fields were estimates written before `wc -w` verification.

## Bibliography flags (carried, not errors)

Six entries remain `[verify]` in `plan/BIBLIOGRAPHY.md`: B28 (Kelly 2nd citation), B46 (Udem page), B50 (Lugiato–Gatti vol/pages), B79 (Charron edition), B90 (Grangier details), B95 (Bertolotti edition). All are metadata-level; none support load-bearing quantitative claims. Resolution deferred to final bibliography pass.
