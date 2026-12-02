---
title: "PHYS-D27 — ERRATA 01 (dated 2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D27-solid-state/installments/PHYS-D27-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
location: "`installments/PHYS-D27-Inst-06.md`, worked example \"Derivation of the Debye T³ law\", Step 3, Eq. (W.6.2)."
error: The intermediate expression reads
correction: "The prefactor must be **9N** k_B, because the Debye density of states for all three acoustic polarizations is g(ω) = 9Nω²/ω_D³ (normalized to ∫g dω = 3N modes). The corrected chain is:"
verification: "recomputed independently — 9 × 4π⁴/15 = 12π⁴/5 = 233.78. [Level A]"
---
# PHYS-D27 — ERRATA 01 (dated 2026-11-24)

Issued per STANDARDS_ADDENDUM §S4 following `audit/PHYS-D27_AUDIT.md`. Installment prose is not silently rewritten; corrections are recorded here.

## E-1 (MODERATE) — Inst-06 worked example W.6.2 prefactor error

**Location:** `installments/PHYS-D27-Inst-06.md`, worked example "Derivation of the Debye T³ law", Step 3, Eq. (W.6.2).

**Error:** The intermediate expression reads

C_V = 3Nk_B (T/θ_D)³ ∫₀^∞ dx x⁴ eˣ/(eˣ−1)² dx

and Step 4 evaluates the integral as 4π⁴/15, yielding 3Nk_B × 4π⁴/15 = 4π⁴/5 ≈ 77.9 — inconsistent with the stated final result 12π⁴/5 ≈ 233.8.

**Correction:** The prefactor must be **9N** k_B, because the Debye density of states for all three acoustic polarizations is g(ω) = 9Nω²/ω_D³ (normalized to ∫g dω = 3N modes). The corrected chain is:

C_V = 9Nk_B (T/θ_D)³ ∫₀^∞ dx x⁴ eˣ/(eˣ−1)² dx = 9Nk_B (T/θ_D)³ × (4π⁴/15) = (12π⁴/5)Nk_B (T/θ_D)³. ✓

The Step-1 text "g(ω) = 3Nω²/ω_D³ … (per polarization; ×3 for three polarizations gives 3N total modes)" should be read as: per-polarization DOS is 3Nω²/ω_D³ and the total is 9Nω²/ω_D³. The final result Eq. (W.6.3), Eq. (5.4), and the Cu numerical check (0.0482 J/mol·K at 10 K) are all correct and unchanged.

**Verification:** recomputed independently — 9 × 4π⁴/15 = 12π⁴/5 = 233.78. [Level A]

## E-2 (MINOR) — Inst-10 §9.1.1 unattributed naming

**Location:** `installments/PHYS-D27-Inst-10.md`, §9.1.1.

**Note:** "(MOSFET, Kahng & Atwater 1960)" names a historical attribution with no bibliography key. Treat as a bibliography gap: either add a Tier-4 entry (e.g., Kahng & Atwater, "Silicon-silicon dioxide field induced devices," BSTJ 40 (1961) 813–822) at the next bibliography revision, or accept the attribution as common knowledge. No [D27-Bnn] citation was fabricated.

## E-3 (MINOR) — VERIFY-flagged keys in flagged contexts

Inst-04 §3.7.3 cites [D27-B155] annotated "(VERIFY — excluded)"; Inst-11 §13.8 lists [D27-B175] with "[VERIFY: stable URL]". Both are transparently flagged and do not assert the entries as verified sources; clean up when the five VERIFY entries (B80, B83, B84, B155, B175) are resolved against a catalog.

## E-4 (already applied during audit) — Inst-10 §9.2.2 citation fix

[B27-B83] (Schooley et al., VERIFY-flagged) was replaced by [D27-B188], [D27-B190], [D27-B196], [D27-B200]. This was a citation-key correction, not a prose rewrite; recorded here for the audit trail.
