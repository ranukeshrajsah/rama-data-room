---
title: "PHYS-D08 — ERRATA 02: §7.14.3 Boiling and Condensation Preview (dated supplement)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/installments/PHYS-D08-ERRATA-02.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Basis:** `audit/PHYS-D08_AUDIT.md` item E5 and `installments/PHYS-D08-ERRATA-01.md` §E5 · **Authority:** per `standards/STANDARDS_ADDENDUM.md` §S4 this is a dated supplement, **not** a silent edit to audited prose; it is authoritative for §7.14.3 \"Boiling and condensation preview\" until a revision pass inserts it into `installments/PHYS-D08-Inst-08.md` §7.14. `plan/TOC_AND_ALLOCATION.md` (~lines 139, 680) specifies the leaf under \"7.14 Cavitation and phase change.\""
---
# PHYS-D08 — ERRATA 02: §7.14.3 Boiling and Condensation Preview (dated supplement)

**Date:** 2026-11-24 · **Basis:** `audit/PHYS-D08_AUDIT.md` item E5 and `installments/PHYS-D08-ERRATA-01.md` §E5 · **Authority:** per `standards/STANDARDS_ADDENDUM.md` §S4 this is a dated supplement, **not** a silent edit to audited prose; it is authoritative for §7.14.3 "Boiling and condensation preview" until a revision pass inserts it into `installments/PHYS-D08-Inst-08.md` §7.14. `plan/TOC_AND_ALLOCATION.md` (~lines 139, 680) specifies the leaf under "7.14 Cavitation and phase change."

## §7.14.3 Boiling and condensation preview

(≈330-word preview supplement; detail deferred to D06 thermodynamics and D39 combustion/thermal domains, per the TOC leaf spec.)

**The boiling curve.** Heating a surface immersed in saturated liquid produces the classical **boiling curve**: with increasing wall superheat ΔT_sat = T_wall − T_sat the flux passes from single-phase natural convection into **nucleate boiling** — vapor embryos in surface cavities grow, detach, and are replaced — rising steeply until the **critical heat flux (CHF)**, beyond which a stable vapor film blankets the surface and flux *falls* with superheat (**film/transition boiling**) until radiation dominates again (Level A physics; Level B quantitative maps; [D08-B75]). CHF is a Taylor–Helmholtz instability limit of the vapor–liquid interface; the Zuber–Kutateladze correlation gives q″_max ≈ K·h_fg·ρ_v^{1/2}·[σg(ρ_l − ρ_v)]^{1/4} with K ≈ 0.131 (Zuber) or ≈ 0.16 (Kutateladze) — a Level B engineering fit on a Level A dimensional basis ([D08-B75], [D08-B44]). For water at 1 atm (h_fg ≈ 2.26 MJ/kg, ρ_v ≈ 0.60 kg/m³, σ ≈ 0.059 N/m): q″_max ≈ 0.14 × 2.26e6 × 0.77 × 4.85 ≈ **1.2–1.4 MW/m²**, the accepted CHF for water at atmospheric pressure within the correlation's ±20–30% scatter (Level B).

**Pool versus flow boiling.** The curve above describes **pool boiling**, where buoyancy supplies liquid. In **flow boiling** the imposed through-flow adds a convective term in the single-phase regime and lowers the CHF, since vapor must escape against the bulk flow; flow-boiling CHF correlations rest on the same interfacial-instability physics, and **dryout** — local film-boiling reversion — is the design-limiting event in thermal-hydraulics (Level B; [D08-B75], [D08-B44]).

**Condensation.** Condensation is the reverse phase change under the §7.13 interfacial framework. **Filmwise condensation** forms a continuous draining film: Nusselt's film theory gives δ(x) ∝ x^{1/4} on a vertical plate, hence h ∝ x^{−1/4} locally and h̄ ∝ L^{−1/4} averaged — a weak mode, only a few kW/(m²·K) for steam at 1 atm (Level A for the ideal film; Level B for real films; [D08-B75]). **Dropwise condensation** on hydrophobic, low-surface-energy coatings nucleates discrete drops that coalesce and shed, sustaining coefficients ~5–10× higher — the Young-equation/contact-angle wetting physics of §7.13.3 ([D08-B62], [D08-B75]). Both modes share the capillary-balance framework of meniscus rise and Marangoni flow, with latent heat h_fg as the energy term ([D08-B62], [D08-B75]).

**Connection to cavitation.** Boiling and cavitation (§7.14.1–7.14.2) are the two faces of the vapor-pressure boundary: cavitation is vapor *formation* by pressure drop below p_v at fixed temperature; boiling is phase change by temperature rise at fixed pressure. The Rayleigh collapse dynamics of §7.14.2 (τ ≈ 0.915 R_max √(ρ/(p_∞−p_v)), [D08-B123]) govern the violent **condensation-shock** collapses accompanying CHF excursions and flow-boiling instabilities (Level A mechanism; Level B systems; [D08-B75]).

*Deferral:* nucleate-boiling correlations (Rohsenow), CHF look-up-table methods, and two-phase regime maps are omitted; they belong to D39 and D06.

---


![PHYS-D08 Fluid Mechanics and Hydrodynamics: Poiseuille pipe flow u(r)=2ū(1−r²/R²)](assets/plots/poiseuille.png) <!-- asset:PHYS-D08-poiseuille.png -->
## Disposition

**E5 → RESOLVED via this supplement (2026-11-24).** The TOC leaf "boiling and condensation preview" is satisfied by the dated §7.14.3 text above (~330 words covering the boiling curve, Zuber–Kutateladze CHF with worked estimate, pool-vs-flow boiling, Nusselt film and dropwise condensation, and the cavitation connection). All citations resolve to existing keys in `plan/BIBLIOGRAPHY.md` (B44, B62, B75, B123). Installment prose unchanged per §S4; insert into Inst-08 §7.14 on the next revision pass. **Ready for re-audit** of `audit/PHYS-D08_AUDIT.md`.
