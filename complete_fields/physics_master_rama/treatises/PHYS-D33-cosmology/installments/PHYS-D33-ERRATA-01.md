---
title: "PHYS-D33 COSMOLOGY — ERRATA 01 (dated corrections)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D33-cosmology/installments/PHYS-D33-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Protocol:** S4 — corrections are recorded here; installment prose was amended in place during the pre-audit verification pass and is documented transparently below. No silent rewrites: each change is listed with location, original error, and correction."
---
# PHYS-D33 COSMOLOGY — ERRATA 01 (dated corrections)

**Date:** 2026-11-24 · **Protocol:** S4 — corrections are recorded here; installment prose was amended in place during the pre-audit verification pass and is documented transparently below. No silent rewrites: each change is listed with location, original error, and correction.

## E-01 — Worked example 5.A (Inst-04): CPL distance-modulus numbers corrected

- **Location:** `installments/PHYS-D33-Inst-04.md`, §"Worked example 5.A", CPL branch.
- **Original error:** The CPL (w₀ = −0.9, wₐ = −0.3) integral was quoted as ∫₀¹ dz/E(z) ≈ 0.7798, d_L ≈ 6681 Mpc, μ ≈ 44.13, with a claim of ~0.07 mag fainter SNe. Numerical recomputation (trapezoidal, Δz = 0.001) gives ∫ ≈ 0.7643, d_L ≈ 6547 Mpc, μ ≈ 44.08 — i.e., ~0.02 mag *brighter*, not 0.07 mag fainter.
- **Correction applied:** CPL values replaced with the recomputed numbers; the interpretive sentence rewritten (sub-percent distance changes at current constraint levels). The ΛCDM branch (∫ ≈ 0.7714, d_L ≈ 6608 Mpc, μ ≈ 44.10) was verified correct and is unchanged.
- **Verification:** independent numerical integration of E(z) = √[Ω_m(1+z)³ + Ω_DE,0(1+z)^{3(1+w₀+wₐ)}e^{−3wₐz/(1+z)}].


![PHYS-D33 Cosmology: Scale factor a(t) — matter+Λ CDM](assets/plots/scale_factor.png) <!-- asset:PHYS-D33-scale_factor.png -->
## E-02 — Worked example 7.1 (Inst-05): radiation-era energy-density unit conversion corrected

- **Location:** `installments/PHYS-D33-Inst-05.md`, §"Worked example 7.1".
- **Original error:** The natural-units→SI conversion of ρ_r was incorrect by ~2 orders of magnitude: 1 MeV⁴ was mis-evaluated, producing ρ_r ≈ 4.2×10²⁴ J/m³ and a mass-equivalent density of 4.6×10⁹ kg/m³ (which confused energy density with mass density). The resulting H ≈ 5×10⁴ s⁻¹ and t ≈ 10⁻⁵ s were wrong by ~8 orders of magnitude.
- **Correction applied:** ρ_r = 3.537×10⁻⁴ MeV⁴ → 3.0×10¹⁹ J/m³ → ρ/c² ≈ 3.4×10² kg/m³ → H ≈ 4.4×10⁻⁴ s⁻¹ → t ≈ 1.1×10³ s, consistent with the BBN epoch within the expected accuracy of a single-instant estimate. Unit check added explicitly.
- **Verification:** 1 MeV⁴ = (1.602×10⁻¹³ J)⁴/(ħc)³ = 8.58×10²² J m⁻³ with ħc = 1.973×10⁻²⁵ J·m; H² = 8πGρ/c² evaluated in SI.

## E-03 — Part 15 citation-format normalization (Inst-10)

- **Location:** `installments/PHYS-D33-Inst-10.md`, Part 15 §§15.1–15.4.
- **Original issue:** bibliography archive entries were tagged `[Bnn]` instead of the treatise-standard `[D33-Bnn]`.
- **Correction applied:** all `[Bnn]` tags in Part 15 normalized to `[D33-Bnn]`; verified that all cited keys resolve to `plan/BIBLIOGRAPHY.md` entries 1–135.

## E-04 — Worked example 7.2 (Inst-05): ⁴He-yield derivation cleaned

- **Location:** `installments/PHYS-D33-Inst-05.md`, §"Worked example 7.2".
- **Original issue:** the intermediate algebra line was garbled (contained a literal "..." placeholder).
- **Correction applied:** replaced with a clean derivation Y_p = 2r/(1+r); final result (r = 1/7 → Y_p = 0.25) was already correct and is unchanged.

*No other corrections. All other worked examples (EdS age t₀ = 9.67 Gyr; EdS distance at z = 1; growth factor D(0.5)/D(1) ≈ 0.612; σ₈/S₈; distance-modulus table) were recomputed during the audit and verified correct.*
