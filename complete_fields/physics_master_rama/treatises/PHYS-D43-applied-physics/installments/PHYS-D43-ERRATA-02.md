---
title: "PHYS-D43 APPLIED PHYSICS — ERRATA INSTALLMENT 02"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/installments/PHYS-D43-ERRATA-02.md
document_type: treatise
last_reviewed: 2026-11-30
installment_type: "dated errata / post-re-audit corrections (not new prose content)"
date_issued: 2026-11-24
basis: "`audit/PHYS-D43_REAUDIT.md` (residual findings §A/§D) + `standards/STANDARDS_ADDENDUM.md` S4"
disposition: "all six residual findings resolved — ERR-16 through ERR-21 below. Each correction was independently re-derived before issue. Original installment prose and ERRATA-01 text are NOT edited; this installment supersedes the specific ERRATA-01 entries it names."
---
# PHYS-D43 APPLIED PHYSICS — ERRATA INSTALLMENT 02

**Installment type:** dated errata / post-re-audit corrections (not new prose content)
**Date issued:** 2026-11-24
**Basis:** `audit/PHYS-D43_REAUDIT.md` (residual findings §A/§D) + `standards/STANDARDS_ADDENDUM.md` S4
**Disposition:** all six residual findings resolved — ERR-16 through ERR-21 below. Each correction was independently re-derived before issue. Original installment prose and ERRATA-01 text are NOT edited; this installment supersedes the specific ERRATA-01 entries it names.

---


![PHYS-D43 Applied Physics: Solar cell I–V and power curve (diode equation)](assets/plots/solar_cell.png) <!-- asset:PHYS-D43-solar_cell.png -->
## Corrections

### ERR-16 (MODERATE; supersedes ERR-01 counting) — Inst-07 §6.4 rainflow result

- **ERRATA-01 claim (wrong):** "1 closed 160-MPa cycle + residue half-cycles 180/160/120 MPa."
- **ASTM-exact result:** the open 5-point history [100, −60, 120, −40, 80] MPa contains **no repeated extremum, so no closed cycle can form**. E1049 yields **four half-cycles, zero closed cycles**, one per consecutive range: 160 MPa (mean 20, 100↔−60), 180 MPa (mean 30, −60↔120), 160 MPa (mean 40, 120↔−40), 120 MPa (mean 20, −40↔80).
- **Damage re-check (unchanged):** half-cycles count ×0.5 in Miner summation; with σ_a = range/2 = 80/90/80/60 MPa against the illustrative Basquin curve, **D ≈ 10⁻¹⁰** — the sub-critical-levels conclusion stands.
- **Evidence level:** Level A (E1049 step-through independently re-verified; residue = entire open history).
- **Affected:** `installments/PHYS-D43-Inst-07.md` §6.4; ERRATA-01 §A ERR-01 (superseded by this entry).

### ERR-17 (MODERATE; supersedes ERR-02 numeric check) — Inst-10 §9.3 Diesel/Otto comparison

- **ERR-02 formula stands:** η_D = 1 − (1/r^{γ−1})·(ρ^γ − 1)/(γ(ρ−1)) is correct, including the ρ→1 Otto limit.
- **ERRATA-01 numeric check was wrong:** for r = 18, ρ = 2, γ = 1.4 — 18^{0.4} = 3.178 (1/r^{γ−1} = 0.3147), (2^{1.4}−1)/(1.4) = 1.1707 → **η_Diesel ≈ 0.632**; **η_Otto = 1 − 18^{−0.4} ≈ 0.685**. ERRATA-01's "≈0.53 vs ≈0.48" used a wrong reciprocal and cutoff factor. The conclusion is unchanged and strengthened: at identical compression ratio Diesel is less efficient than Otto (heat rejection during constant-pressure expansion is larger); the ~45 % real-world diesel figure remains consistent.
- **Evidence level:** Level A (recomputed; closed-form verified against heat-balance derivation).
- **Affected:** `installments/PHYS-D43-Inst-10.md` §9.3; ERRATA-01 §A ERR-02 (superseded).

### ERR-18 (MINOR; closes ERR-03 metadata residual) — Hamrock–Dowson equation strings

- ERR-03's relabel is confirmed correct and the `00_metadata.json` equation index has now been patched in this pass: the line-contact entry reads **H_min = 2.65·G*^0.54·U^0.70·W^{−0.13}** with computed h_min ≈ 0.107 µm, and a companion entry gives the **central** form **H_c = 3.06·G*^0.56·U^0.69·W^{−0.10}** → h_c ≈ 0.165 µm. Fig. 10.3.1 reads as minimum-film-thickness correlation; Λ regime placement unaffected at stated precision.
- **Evidence level:** Level A (correlation forms + recomputation: h_min 0.106 µm, h_c 0.165 µm at G* = 5060, U = 4.35×10⁻¹², W = 0.0109, R = 20 mm).

### ERR-19 (MODERATE; ERR-04 residual) — B180 Sarpkaya miscitation corrected

- **Original B180 was false:** "Vortex-Induced Vibrations: A Selective Review," J. Fluids & Structures 19 (2004), 123–147, DOI 10.1016/j.jfluidstructs.2004.05.002 — no such single work exists.
- **Corrected entry (two real papers):**
  1. Sarpkaya, T., *"Vortex-Induced Vibrations: A Selective Review,"* **J. Applied Mechanics 46(2) (1979), 241–258**, DOI 10.1115/1.3424537.
  2. Sarpkaya, T., *"A Critical Review of the Intrinsic Nature of Vortex-Induced Vibrations,"* **J. Fluids and Structures 19(4) (2004), 389–447**, DOI 10.1016/j.jfluidstructs.2004.02.005.
- `plan/BIBLIOGRAPHY.md` B180 and `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` row updated. The 2004 paper is the correct primary for the "intrinsic nature"/lock-in debate; the 1979 review covers Scruton-number/VIV fundamentals.
- **Evidence level:** Level A (publisher/DOI records verified independently).

### ERR-20 (MODERATE; ERR-04 residual) — B185 authorship/DOI corrected

- **Original B185 was miscited:** DOI 10.1115/1.1643913 is **Feiner & Griffin**, not "Forrester & Ewins"; pages are 150–158/159–165, not 356–366/367–376.
- **Corrected entry:** Feiner, D. M.; Griffin, J. H., *"Mistuning Identification of Bladed Disks Using a Fundamental Mistuning Model — Part I: Theory,"* J. Turbomachinery 126(1) (2004), 150–158, DOI 10.1115/1.1643913; *"Part II: Application,"* 126(1) (2004), 159–165, DOI 10.1115/1.1643914. **FMM origin:** Feiner & Griffin, *"A Fundamental Model of Mistuning for a Single Family of Modes,"* J. Turbomachinery 124(4) (2002), 597–605, DOI 10.1115/1.1508384.
- `plan/BIBLIOGRAPHY.md` B185 and the gaps file updated. If a Forrester–Ewins mistuning work is ever needed, it must be separately verified before citation.
- **Evidence level:** Level A (ASME DOI records verified).

### ERR-21 (MINOR) — Re-audit editorial tightenings + metadata patch

- **B169** wording tightened: ISO 21940-32 replaces ISO 8821:1989; Part 12 replaces ISO 11342. **B175** generalized (unconfirmed 1995 pin removed; representative J. Electrochem. Soc. 139 (1992), 3434–3449 retained). **B187** annotated: SAE ARP4754A superseded by ARP4754B (2023) — cite edition at point of use. All applied in `plan/BIBLIOGRAPHY.md`.
- **C1 formula caveat:** the pneumatic adiabatic expression in ERRATA-01 §C1 should be read as work per unit swept volume, p₁V₁/(γ−1)·[1 − (p₂/p₁)^{(γ−1)/γ}] (J/m³ per stroke basis), not as a force term; the companion F = γpA/(γ−1)·[1−(p₂/p₁)^{(γ−1)/γ}] applies only with the corresponding pressure×area normalization. No physics change.
- **`00_metadata.json` patched:** equation strings corrected for rainflow (4 half-cycles, no closed cycle), Weibull B10 (~3.6×10⁵), von Mises (~65.0 MPa), Hamrock–Dowson (H_min/H_c split), and the 6310 generic-bearing caveat added; `open_problems` refreshed to mark bibliography flags resolved by B166–B190; ERRATA-02 appended to the installments record; status kept **`audited_with_flags`** with note "ERRATA-02 applied, ready for focused re-check."
- **Evidence level:** Level A/B per item.

---

## Status after this errata

All re-audit residuals dispositioned: ERR-01 recount corrected to the ASTM-exact four-half-cycle result; ERR-02 numeric example corrected (η_D ≈ 0.632, η_O ≈ 0.685); B180/B185 replaced with verified real citations; metadata equation/open_problems strings reconciled. Per re-audit §E, a **focused re-check of only the corrected entries** should suffice before promotion to `complete_audited`.
