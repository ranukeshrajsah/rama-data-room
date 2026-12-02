---
title: "PHYS-D37 GEOPHYSICS — ERRATA INSTALLMENT 01 (dated corrections)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-25
date: "2026-11-25 · **Basis:** second-pass independent audit `audit/PHYS-D37_AUDIT.md` (findings N1–N8, B-1, B-2)"
protocol: "S4 — corrections are documented here; the corresponding installment prose was corrected **in place** on 2026-11-25 with inline \"*(Corrected 2026-11-25 per ERRATA-01 …)*\" markers at each site. No silent edits: every change is listed below with original → corrected content."
---
# PHYS-D37 GEOPHYSICS — ERRATA INSTALLMENT 01 (dated corrections)

**Date:** 2026-11-25 · **Basis:** second-pass independent audit `audit/PHYS-D37_AUDIT.md` (findings N1–N8, B-1, B-2)
**Protocol:** S4 — corrections are documented here; the corresponding installment prose was corrected **in place** on 2026-11-25 with inline "*(Corrected 2026-11-25 per ERRATA-01 …)*" markers at each site. No silent edits: every change is listed below with original → corrected content.

This errata supersedes nothing in `audit/PHYS-D37_ERRATA_2026-11-24.md` (that pass's corrections E1–E6 remain in force and were re-verified in this audit).

---


![PHYS-D37 Geophysics: P-wave travel time vs epicentral distance (simplified)](assets/plots/seismic_travel.png) <!-- asset:PHYS-D37-seismic_travel.png -->
## Mathematical / scientific corrections

| # | File / location | Problem | Correction applied |
|---|-----------------|---------|--------------------|
| N1 | `PHYS-D37-Inst-05.md`, Worked example 4.B (geostrophic wind) | Pressure-gradient conversion wrong: "1 hPa/100 km = 10⁻³ Pa/10⁵ m = 10⁻⁸ Pa·m⁻¹" and result v_g ≈ 0.081 m/s — off by ~10²–10⁵; even the intermediate value was internally inconsistent. | Corrected: 1 hPa/100 km = 10² Pa/10⁵ m = 10⁻³ Pa·m⁻¹; v_g = 10⁻³/(1.2 × 1.031×10⁻⁴) ≈ **8.1 m/s**; interpretation rewritten. |
| N2 | `PHYS-D37-Inst-05.md`, Worked example 4.C (conductive boundary-layer thickness) | δ ~ κ/U quoted as "~3 m"; κ/U = 10⁻⁶/3.2×10⁻¹⁰ = 3.1×10³ m ≈ 3 km — factor 10³ error. | Corrected to ≈3 km; conclusion (boundary layers thickened to tens of km by melting/phase transitions) unchanged. |
| N3 | `PHYS-D37-Inst-06.md`, Worked example 4.E (Tikhonov damping, 2×2 inverse) | Reported undamped m = [14.3, 3.6] and damped [13.8, 4.1] (×10⁹ kg) — both wrong; true undamped solution is [15.0, ~0] (G·[15,0] = [30,12] exactly) and damped (ε=0.1) is ≈[14.94, 0.07]. The claimed "deeper anomaly increased" narrative was also incorrect for this well-conditioned problem. | Recomputed values inserted; interpretation corrected to note damping matters only for ill-conditioned/noisy problems. Verified numerically (numpy). |
| N4 | `PHYS-D37-Inst-07.md`, Worked example 5.D (P travel time at 60°) | Claimed T ≈ 400 s "consistent with ~8–9 min" — internally inconsistent (400 s = 6.7 min) and below the iasp91 P time at 60° (~9–10 min). | Softened to T of order 5–6×10² s, consistent with ~9–10 min teleseismic P arrivals. |
| N5 | `PHYS-D37-Inst-08.md`, Worked example 5.H (solid Earth tide, M₂) | Used "V_tide ≈ 0.63 m²/s² (the Doodson constant for M₂)" — 0.63 is the Cartwright–Tayler *normalized* coefficient, not the potential in m²/s². Correct M₂ equilibrium amplitude ≈0.242 m → V/g ≈0.242 m, V ≈2.4 m²/s²; u_r ≈ h₂·0.242 ≈ 0.15 m, not 0.039 m. | Rewritten with correct normalization; ~30 cm peak-to-peak total conclusion retained (M₂ ≈15 cm + S₂ ≈7 cm + diurnal/long-period constituents). |
| N6 | `PHYS-D37-Inst-10.md`, Worked example 6.G (GRACE mass-change sensitivity) | ΔM = 10¹⁴ kg — arithmetic error (should be 10¹¹ kg); Δg = GΔM/R² evaluated to 1.6×10⁻⁷ but their own inputs give 1.64×10⁻¹⁰ m/s²; claimed 0.016 mGal overstates the true signal (~4×10⁻⁴ mGal via the proper surface-mass formula 2πGΔσ) by ~2 orders of magnitude; monthly detection of a 1-cm/100-km signal is marginal, not routine. | Rewritten: ΔM = 10¹¹ kg, Δσ = 10 kg/m², Δg ~ 4×10⁻⁹ m/s² ~ 4×10⁻⁴ mGal; interpretation now correctly states detection requires larger regions/longer averaging. |
| N7 | `PHYS-D37-Inst-11.md`, Worked example 7.D (tsunami shoaling) | Used A₁ = A₀√(h₀/h₁), an incorrect h^(−1/2) scaling; correct shallow-water energy-flux conservation (Green's law) gives A ∝ h^(−1/4). | Corrected: A₁ = A₀(h₀/h₁)^{1/4} = 0.5×200^{1/4} ≈ 1.9 m; run-up discussion reframed (shoaling ×~4, then run-up/bathymetric focusing ×2–4). |
| N8 | `PHYS-D37-Inst-13.md`, Worked example 7.L (Chandler wobble) | Printed formula T = 2π(A−E)/(CΩ) is wrong as written (evaluates to ~280 s, not 305 d — moment ratio inverted). | Corrected to σ = (C−A)Ω/C, T = 2πC/[(C−A)Ω] ≈ 305–308 d rigid; ~433 d observed. Quoted values were already correct. |

## Bibliographic corrections (`plan/BIBLIOGRAPHY.md`)

| # | Entry | Problem | Correction applied |
|---|-------|---------|--------------------|
| B-1 | B13 (Morley & Larochelle) | Cited as *GJRAS* 9 (1965) 273–279, "Paleomagnetism as a key to some problems of tectonics in Alaska and western Canada" — incorrect venue/title/pages. | Corrected to: Morley & Larochelle, "Palaeomagnetism as a Means of Dating Geological Events," in Osborne (ed.), *Geochronology in Canada*, RSC Special Publications 8, Univ. Toronto Press, 1964, pp. 39–51 (verified via publisher records 2026-11-25). |
| B-2 | B32 (Chambers & Willis) | Cited as *Ocean Modelling* 34 (2010) 73–81, "A global evaluation of ocean tides from GRACE" — wrong journal, pages, and title. | Corrected to: Chambers & Willis, "A Global Evaluation of Ocean Bottom Pressure from GRACE, OMCT, and Steric-Corrected Altimetry," *J. Atmos. Oceanic Technol.* 27 (2010), 1395–1402, DOI:10.1175/2010JTECHO738.1 (verified 2026-11-25). |

## Verification notes ("(verify)" dispositions)

- **B07 (Revelle 1937/1939):** attenuation/viscosity work confirmed as real and correctly characterized in Inst-02 §2.3.7; exact venue/page citation (Proc. R. Soc. A 160 (1937); BSSA 29 (1939) 371–386) could not be independently confirmed in this pass — **flag retained**; claims remain cited conservatively at Level B/C.
- **B13:** corrected per B-1 above (flag resolved).
- **B32:** corrected per B-2 above (flag resolved).
- **B33 (Landerer & Swenson 2012, WRR 48:W04531, DOI:10.1029/2011WR011453):** **verified** — annotation added.
- **B35 (Altamimi et al. 2016, JGR Solid Earth 121:6109–6131, DOI:10.1002/2016JB013098):** **verified** — annotation added.

## Minor correction

- **N9** — `PHYS-D37-Inst-17.md` §13.1.5 unit conversions: garbled line "1 nm (gravity/geoid) = 10⁻⁹ m (distinct from nanometer — flagged)" replaced with a correct statement (nm = nanometre = 10⁻⁹ m; geoid products report metres).
