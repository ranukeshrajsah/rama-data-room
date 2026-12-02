---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM — ERRATA 01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
version: 2.1-ERRATA-01
date: 2026-11-24
applies_to: "PHYS-D11-Inst-02.md, PHYS-D11-Inst-09.md, PHYS-D11-Inst-10.md,"
---
# PHYSICS DOMAIN 11 — ELECTROMAGNETISM — ERRATA 01

```
DOCUMENT ID:            PHYS-D11
DOCUMENT TYPE:          Errata installment (S4 protocol — corrections to audited prose)
VERSION:                2.1-ERRATA-01
DATE:                   2026-11-24
APPLIES TO:             PHYS-D11-Inst-02.md, PHYS-D11-Inst-09.md, PHYS-D11-Inst-10.md,
                        PHYS-D11-Inst-12.md
AUDIT REFERENCE:        audit/PHYS-D11_AUDIT.md (findings F1–F6)
STATUS:                 Corrections supersede the cited passages; original
                        installment prose is retained unmodified per S4.
```

This errata installment dispositions all findings of `audit/PHYS-D11_AUDIT.md`. Per the S4 protocol, the original installment files are **not** edited; the corrected text below supersedes the identified passages wherever they are cited.

---


![PHYS-D11 Electromagnetism: RC charge & RL current step response](assets/plots/rc_rl.png) <!-- asset:PHYS-D11-rc_rl.png -->
## ERRATA-01 §1 — Correction to Inst-02 capacitor-energy worked example

**Supersedes:** Inst-02, worked example "energy in a capacitor's gap (preview of field energy)" (~line 189).

**Corrected text:**

> Parallel-plate capacitor: plate area A = 0.01 m², separation d = 1 mm, V = 100 V in vacuum. E = V/d = 10⁵ V m⁻¹; energy density u = ½ε₀E² = ½(8.854×10⁻¹²)(10¹⁰) ≈ 4.43×10⁻² J m⁻³; gap volume Ad = 10⁻⁵ m³, so total field energy U = u·Ad = 4.43×10⁻⁷ J — matching ½CV² with C = ε₀A/d = 8.85×10⁻¹¹ F (½·8.85×10⁻¹¹·10⁴ = 4.43×10⁻⁷ J). This confirms the field-energy interpretation: the stored energy resides in the field in the gap, not on the plates (Level B). [Audit finding F1: original text stated 4.43×10⁻⁵ J — a factor-100 arithmetic error; the correct value is 4.43×10⁻⁷ J.]

---

## ERRATA-01 §2 — Correction to Inst-09 §9.8 Friis link-budget worked example

**Supersedes:** Inst-09 §9.8, worked example "Friis link budget with unit audit" (line 79).

**Corrected text:**

> A Wi-Fi access point: P_t = 20 dBm = 0.1 W, G_t = G_r = 3 dBi ≈ 2.0, λ = 0.125 m (2.4 GHz), R = 10 m. P_r = P_tG_tG_rλ²/(4πR)² = 0.1×2×2×(0.125)²/(4π×10)² = 0.00625/15791 ≈ 4.0×10⁻⁷ W ≈ −34 dBm — still a strong, easily receivable signal (typical receiver sensitivity ~−90 dBm; the link has ~56 dB of margin). Unit check: [λ²/(4πR)²] dimensionless; power ratio ✓. Sanity: the 1/R² spreading is why cell towers are tall and base stations dense — every doubling of range quarters the received power (Level A; Friis equation → D12). [Audit finding F2: original text miscomputed (4π×10)² as 1256.6 instead of 15791, giving 5×10⁻⁶ W ≈ −23 dBm; correct result is ≈4.0×10⁻⁷ W ≈ −34 dBm.]

---

## ERRATA-01 §3 — Clean derivation replacing Inst-09 §10.4 Kelvin-image worked example

**Supersedes:** Inst-09 §10.4, worked example "charge near grounded sphere with unit audit" (line 157). The original contained drafting artifacts ("wait —"); the physics was correct but the presentation is replaced by this clean version.

**Corrected text:**

> **Worked example — charge near grounded sphere with unit audit.** A point charge q = 1 µC sits at r₀ = 2a outside a grounded conducting sphere of radius a = 5 cm. The Kelvin image construction gives: image charge q′ = −q·a/r₀ = −0.5 µC at r′ = a²/r₀ = 2.5 cm (inside the sphere on the same radial line), plus central charge q″ = +q·a/r₀ = +0.5 µC at the sphere's center. The potential outside the sphere is φ = (1/4πε₀)[q/|**r**−**r**₀| + q′/|**r**−**r**′| + q″/r]. The induced surface charge on the sphere integrates to Q_ind = −q·a/r₀ = −0.5 µC — not −q. Sanity checks: as r₀ → ∞ the induced charge → 0 (a distant charge barely polarizes the sphere); as r₀ → a⁺ the induced charge → −q (a charge at the surface induces its full image); and Q_ind is independent of where on the surface one integrates because the sphere is an equipotential. This is the standard grounded-sphere result: the sphere does *not* carry −q unless the external charge sits on its surface [D11-B25] (Level A). Unit check: all charges in coulombs, distances in metres — the 1/4πε₀ prefactor carries the units.

---

## ERRATA-01 §4 — Clean derivation replacing Inst-10 §10.8 gauge-invariance worked example

**Supersedes:** Inst-10 §10.8, worked example "gauge invariance check with unit audit" (line 92). The original contained drafting artifacts ("let me check"); the algebra was correct. This is the clean version.

**Corrected text:**

> **Worked example — gauge invariance check with unit audit.** Let χ(**r**,t) = χ₀ cos(**k**·**r** − ωt) with χ₀ having units of V·s (required so that ∇χ has the units of **A** = V·s m⁻¹). Under the gauge transformation V′ = V − ∂χ/∂t, **A**′ = **A** + ∇χ:
>
> ∂χ/∂t = χ₀ω sin(**k**·**r** − ωt), so V′ = V − χ₀ω sin θ (θ ≡ **k**·**r** − ωt);
> ∇χ = −χ₀**k** sin θ, so **A**′ = **A** − χ₀**k** sin θ.
>
> The induced change in **E** is Δ**E** = −∇(V′−V) − ∂(**A**′−**A**)/∂t = ∇(χ₀ω sin θ) + ∂(χ₀**k** sin θ)/∂t. Now ∇(sin θ) = **k** cos θ and ∂(sin θ)/∂t = −ω cos θ, giving Δ**E** = χ₀ω**k** cos θ − χ₀ω**k** cos θ = 0 → **E**′ = **E** ✓. The induced change in **B** is Δ**B** = ∇×(**A**′−**A**) = ∇×(∇χ) = 0 identically (curl of a gradient vanishes) → **B**′ = **B** ✓. The potentials changed; the measurable fields did not — gauge invariance verified explicitly (Level A).

---

## ERRATA-01 §5 — Correction to Inst-12 §13.1 glossary count

**Supersedes:** Inst-12 §13.1 header claim "(~250 terms)".

**Correction:** The glossary contains approximately **220 terms** grouped into 16 categories (fundamental quantities; fields; potentials; sources and multipoles; electrostatics; magnetostatics; induction and dynamics; Maxwell equations; waves and radiation; matter response; measurement and metrology; applications; advanced). The count claim is corrected to "~220 terms"; no content is affected. [Audit finding F5: MINOR.]

---

## ERRATA-01 §6 — Citation-format note (no correction required)

**Finding F6 (MINOR):** Some in-text citations use unpadded keys (`D11-B1`, `D11-B3`, `D11-B6`, `D11-B8`) while others use padded keys (`D11-B01`, `D11-B03`, `D11-B06`, `D11-B08`). Both forms unambiguously map to the same entries in `plan/BIBLIOGRAPHY.md` (entries 1–54). **Disposition:** noted for style consistency in any future edition; no scientific content affected; no edit required.

---

## ERRATA DISPOSITION SUMMARY

| Audit finding | Severity | Disposition |
|---|---|---|
| F1 capacitor energy 100× error | MAJOR | Corrected in ERRATA-01 §1 |
| F2 Friis link budget ~11 dB error | MAJOR | Corrected in ERRATA-01 §2 |
| F3 §10.4 drafting artifacts | MODERATE | Clean derivation in ERRATA-01 §3 |
| F4 §10.8 drafting artifacts | MODERATE | Clean derivation in ERRATA-01 §4 |
| F5 glossary count ~250→~220 | MINOR | Corrected in ERRATA-01 §5 |
| F6 citation padding | MINOR | Noted, no action (ERRATA-01 §6) |

All findings dispositioned. No CRITICAL findings existed; both MAJOR findings are corrected above with verified arithmetic.

---

*End of Errata 01. Original installments retained per S4; this file is the authoritative correction layer.*
