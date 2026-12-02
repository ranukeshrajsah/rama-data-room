---
title: "PHYS-D09 — DATED ERRATA"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D09-continuum-mechanics/installments/PHYS-D09-ERRATA-2026-11-24.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Basis:** `audit/PHYS-D09_AUDIT.md` findings A-1 through A-4, F-1 through F-4."
---
# PHYS-D09 — DATED ERRATA

**Date:** 2026-11-24 · **Basis:** `audit/PHYS-D09_AUDIT.md` findings A-1 through A-4, F-1 through F-4.
Per S4, corrections are issued as this dated errata file; original installment text is preserved as the audited artifact.

---

## ERRATA-1 (MAJOR) — Inst-11 §10.3 radial-return worked example

**Location:** `installments/PHYS-D09-Inst-11.md`, §10.3, "Worked example — radial return for von Mises with unit audit."

**Problem:** The uniaxial update uses denominator `2G + H` and stress update `σ_new = σ_trial − 2GΔλ`. For uniaxial stress under J₂/von Mises plasticity, the elastic stiffness relating the axial stress to the plastic strain increment is **E** (Young's modulus), not 2G — because the lateral elastic strains adjust to maintain the uniaxial stress state (σ_yy = σ_zz = 0). The correct scalar system is:

  σ_new = σ_trial − E·Δλ,   σ_y,new = σ_y0 + H·Δλ   →   Δλ = (σ_trial − σ_y0)/(E + H)

**Corrected numbers** (σ_trial = 300 MPa, σ_y0 = 250 MPa, E = 200 GPa, H = 2 GPa):

  Δλ = 50×10⁶ / (200×10⁹ + 2×10⁹) = 50×10⁶ / 2.02×10¹¹ = **2.48×10⁻⁴**
  σ_new = 300×10⁶ − 200×10⁹ × 2.48×10⁻⁴ = 300×10⁶ − 49.5×10⁶ = **250.5 MPa**
  Check: σ_y0 + HΔλ = 250×10⁶ + 2×10⁹ × 2.48×10⁻⁴ = 250×10⁶ + 0.496×10⁶ = 250.5 MPa ✓
  Δε_11^p = Δλ = 2.48×10⁻⁴; unit check unchanged (Δλ dimensionless = plastic strain).

**Note:** the original printed Δλ = 3.21×10⁻⁴ and σ_new = 250.6 MPa were internally self-consistent but followed from the incorrect `2G + H` denominator; all downstream numbers in that paragraph should be read with the corrected values above. The multiaxial radial-return algorithm description (closest-point projection, consistent tangent) is unaffected — only this scalar worked example's algebra was wrong.

**Verification source:** Simo & Hughes, *Computational Inelasticity*; Lubliner, *Plastic Theory* [D09-B57] — standard uniaxial J₂ return-map result.

---


![PHYS-D09 Continuum Mechanics and Elasticity: Structural steel stress–strain curve](assets/plots/stress_strain.png) <!-- asset:PHYS-D09-stress_strain.png -->
## ERRATA-2 (MODERATE) — Inst-11 §10.1 cavitation worked example

**Location:** Inst-11 §10.1, "Worked example — cavitation energetics with unit audit."

**Problem:** The surface-energy term in the dimensional analysis is malformed ("2γ·4πa²/L³·L²...").

**Correction:** The energy comparison should read: elastic energy relieved by cavitation scales as ~μλ²·V_relief where V_relief is the volume of highly stretched material relaxed by the cavity; cavity-wall elastic energy ~μλ²·a³·(a/L)²-type geometric factor; surface energy cost = γ·A_cavity = γ·4πa² (for a spherical cavity of radius a). The transition occurs when μλ²·(relieved volume) ≈ γ·4πa² + (cavity wall elastic energy). For soft gels (μ ~ 0.1–1 MPa, γ ~ 0.01–0.05 J/m²), cavitation pressures of order MPa are recovered — the order-of-magnitude conclusion stands. The garbled expression should be read as the schematic scaling it was intended to be; no quantitative result in the example depended on the malformed term.

---

## ERRATA-3 (MODERATE) — Inst-11 §10.4 creep worked example

**Location:** Inst-11 §10.4, "Worked example — Norton creep of a turbine blade with unit audit."

**Problem:** The illustrative Norton constants (A = 2×10⁻²⁰ h⁻¹MPa⁻ⁿ, n = 6, Q = 400 kJ/mol at σ = 200 MPa, T = 1173 K) produce ε̇ ≈ 2×10⁻²⁴ h⁻¹ — physically meaningless — before the text re-frames them as "Level D illustrative."

**Correction:** Treat the constant set as schematic only. For an internally consistent representative result: IN718 at T = 650°C (923 K), σ = 600 MPa gives steady-state creep rates of order 10⁻⁸–10⁻⁷ h⁻¹ (i.e., ~0.01–0.1% strain per 1000 h) for typical Norton parameters A ~ 10⁻²⁰–10⁻¹⁹ h⁻¹MPa⁻ⁿ with n ≈ 5–7 and Q ≈ 300–400 kJ/mol (values vary by heat-treatment condition — Level B). The *qualitative* conclusions drawn in the example — σⁿ sensitivity (10% stress → ~1.7× creep rate at n = 6) and temperature dominance (50°C → ~5× rate at Q = 400 kJ/mol) — remain valid and are the intended content of the example. The arithmetic slip is confined to the first constant set.

---

## ERRATA-4 (MINOR) — Inst-11 §10.2 tungsten example

**Location:** Inst-11 §10.2, "Worked example — cubic stiffness matrix."

**Problem:** The sentence "E_111 is lower (~400 GPa for W? actually for W E_111 ≈ 409 GPa? — typical W: E ~ 400 GPa polycrystalline...)" contains an unresolved mid-sentence hedge.

**Correction:** Read as: single-crystal tungsten has E_100 ≈ 410 GPa and E_111 ≈ 400 GPa (directional variation ~2–3%, consistent with Zener ratio A ≈ 1); polycrystalline tungsten averages E ≈ 400–411 GPa. All values Level B representative; the pedagogical point (anisotropy enters through c44 ≠ (c11−c12)/2) is unaffected.

---

## ERRATA-5 (MINOR) — Installment header word counts

**Location:** Inst-11 header ("cumulative ~70,100"), Inst-12 header/continuity ("~77,200").

**Correction:** Actual final wc -w totals: Inst-11 = 7,693; Inst-12 = 8,268; corpus cumulative = **79,175 words** across 12 installments (target 75,000 — exceeded). `00_metadata.json` already reflects 79,175.

---

*End of errata. Reaudit per `standards/AUDIT_PROMPT.md` → `audit/PHYS-D09_REAUDIT.md`.*
