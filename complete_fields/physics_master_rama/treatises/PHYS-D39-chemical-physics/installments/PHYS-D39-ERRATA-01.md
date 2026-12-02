---
title: "PHYS-D39 — ERRATA 01 (2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D39-chemical-physics/installments/PHYS-D39-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
problem: "The worked example solves λ_b² + ζλ_b − ω_b² = 0 with ζ = 0.5ω_b but evaluates the discriminant incorrectly as √(0.25+1)ω_b instead of √(0.25+4)ω_b."
corrected_calculation: "λ_b = ω_b(−0.5 + √4.25)/2 = 0.781ω_b, so κ_GH = λ_b/ω_b = **0.781** (printed: 0.309). With the parabolic-barrier quantum correction κ_para = u/[2 sin(u/2)] = 1.287 (u = hcν̃_b/k_BT = 2.40 at 300 K, ν̃_b = 500 cm⁻¹ — this part was correct), the total transmission coefficient is κ ≈ 0.781 × 1.287 ≈ **1.005 ≈ 1.0** (printed: ≈0.40)."
corrected_conclusion: "Grote–Hynes friction suppression (κ_GH = 0.781) and parabolic-barrier tunneling enhancement (κ_para = 1.287) nearly cancel, giving κ ≈ 1 — the rate is close to the bare TST value for these parameters. The printed claim that \"friction reduces the rate to 40% of TST while tunneling enhances it back partially\" is wrong; friction and tunneling *compensate* here. The governing equations (λ_b = ω_b²/[λ_b+ζ̂(λ_b)], κ_GH = λ_b/ω_b, κ_para = u/[2 sin(u/2)]) are correctly stated and unaffected."
verification: "independent recomputation 2026-11-24 (audit/PHYS-D39_AUDIT.md §B-1)."
---
# PHYS-D39 — ERRATA 01 (2026-11-24)

*Per S4 protocol: corrections are issued as errata; installment prose is NOT silently rewritten. Apply these corrections when reading the cited sections.*

## E-01 (MAJOR) — Inst-10 §10.1 "quantum Kramers crossover" worked example

**Problem:** The worked example solves λ_b² + ζλ_b − ω_b² = 0 with ζ = 0.5ω_b but evaluates the discriminant incorrectly as √(0.25+1)ω_b instead of √(0.25+4)ω_b.

**Corrected calculation:** λ_b = ω_b(−0.5 + √4.25)/2 = 0.781ω_b, so κ_GH = λ_b/ω_b = **0.781** (printed: 0.309). With the parabolic-barrier quantum correction κ_para = u/[2 sin(u/2)] = 1.287 (u = hcν̃_b/k_BT = 2.40 at 300 K, ν̃_b = 500 cm⁻¹ — this part was correct), the total transmission coefficient is κ ≈ 0.781 × 1.287 ≈ **1.005 ≈ 1.0** (printed: ≈0.40).

**Corrected conclusion:** Grote–Hynes friction suppression (κ_GH = 0.781) and parabolic-barrier tunneling enhancement (κ_para = 1.287) nearly cancel, giving κ ≈ 1 — the rate is close to the bare TST value for these parameters. The printed claim that "friction reduces the rate to 40% of TST while tunneling enhances it back partially" is wrong; friction and tunneling *compensate* here. The governing equations (λ_b = ω_b²/[λ_b+ζ̂(λ_b)], κ_GH = λ_b/ω_b, κ_para = u/[2 sin(u/2)]) are correctly stated and unaffected.

**Verification:** independent recomputation 2026-11-24 (audit/PHYS-D39_AUDIT.md §B-1).


![PHYS-D39 Chemical Physics: Arrhenius rate constant vs temperature](assets/plots/arrhenius.png) <!-- asset:PHYS-D39-arrhenius.png -->
## E-02 (MINOR) — Inst-07 §7.14 "diffusion-limited rate in water" worked example

**Problem:** The unit-conversion text states "×10⁻³ for m³→dm³." The correct factor is **×10³** (1 m³ = 1000 dm³).

**Corrected chain:** k_D = 4π(D_A+D_B)R = 2.01×10⁻¹⁷ m³ s⁻¹ per pair; ×N_A = 1.21×10⁷ m³ mol⁻¹ s⁻¹; ×10³ (m³→dm³) = 1.21×10¹⁰ dm³ mol⁻¹ s⁻¹ = **1.21×10¹⁰ M⁻¹s⁻¹** — the final result is unchanged and correct; only the stated intermediate conversion factor was wrong.

**Verification:** independent recomputation 2026-11-24 (audit/PHYS-D39_AUDIT.md §B-2).

## E-03 (MINOR, informational) — Inst-07 §7.11 KIE worked example

Recomputation gives k_H/k_D = 4.11 vs printed 4.12 — rounding-level discrepancy; no correction required beyond noting the value is 4.11 to three significant figures.

---

*All other worked examples in the treatise were recomputed and verified in audit/PHYS-D39_AUDIT.md §B. Bibliography keys all verified (132/132 present, zero fabricated citations). TOC coverage: 172/172 chapters.*
