---
title: "PHYS-D43 APPLIED PHYSICS — ERRATA INSTALLMENT 01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/installments/PHYS-D43-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
installment_type: "dated errata / audit corrections (not new prose content)"
date_issued: 2026-11-24
basis: "`audit/PHYS-D43_AUDIT.md` (ERR recommendations F1–F13; findings A1–A12; coverage gaps C1–C5) + `standards/STANDARDS_ADDENDUM.md` S4 (no silent edits — all corrections recorded here as dated notes)"
disposition: "ERR-01 through ERR-13 applied; coverage gaps C1–C3 resolved by dated supplement paragraphs (§E below) with residual depth limitations noted; C4–C5 confirmed as documented compressions. Bibliography extended to B190 via `plan/BIBLIOGRAPHY.md` and `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (second pass)."
reading_convention: "each entry gives *original claim / location* → *correction* → *derivation/verification* → *evidence level* → *affected file*. Original installment prose is NOT edited (S4); this installment is the authoritative correction layer."
---
# PHYS-D43 APPLIED PHYSICS — ERRATA INSTALLMENT 01

**Installment type:** dated errata / audit corrections (not new prose content)
**Date issued:** 2026-11-24
**Basis:** `audit/PHYS-D43_AUDIT.md` (ERR recommendations F1–F13; findings A1–A12; coverage gaps C1–C5) + `standards/STANDARDS_ADDENDUM.md` S4 (no silent edits — all corrections recorded here as dated notes)
**Disposition:** ERR-01 through ERR-13 applied; coverage gaps C1–C3 resolved by dated supplement paragraphs (§E below) with residual depth limitations noted; C4–C5 confirmed as documented compressions. Bibliography extended to B190 via `plan/BIBLIOGRAPHY.md` and `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (second pass).

**Reading convention:** each entry gives *original claim / location* → *correction* → *derivation/verification* → *evidence level* → *affected file*. Original installment prose is NOT edited (S4); this installment is the authoritative correction layer.

---


![PHYS-D43 Applied Physics: Solar cell I–V and power curve (diode equation)](assets/plots/solar_cell.png) <!-- asset:PHYS-D43-solar_cell.png -->
## A. Accuracy errata

### ERR-01 (MODERATE) — Inst-07 §6.4 rainflow + Miner worked example

- **Original claim:** the 5-point history [100, −60, 120, −40, 80] MPa "yields three closed cycles plus a residue: approximately cycles of range 160 MPa, 180 MPa, and 120 MPa."
- **Correct counting (ASTM E1049 / Downing–Socie):** treating all five points as turning points —
  - 100→−60 (range 160, down): the following excursion −60→120 (range 180) exceeds it, so the **160-MPa range closes as ONE closed cycle**.
  - −60→120 (range 180, up): the largest range in the history → **residue**, never closes.
  - 120→−40 (range 160, down): following range 120 < 160 → residue half-cycle.
  - −40→80 (range 120, up): terminal point → residue half-cycle.
  - **Result: 1 closed cycle (range 160 MPa) + residue half-cycles 180/160/120 MPa.** The claimed "3 closed cycles" is wrong; the 180-MPa "cycle" and the 120-MPa "cycle" do not close.
- **Damage re-check:** with the illustrative Basquin curve σ_a = 800·N_f^{−0.09}: closed cycle σ_a = 80 MPa → N_f ≈ 1.3×10¹¹; residue half-cycles (counted ×0.5) at σ_a = 90/80/60 MPa → N_f ~10¹⁰–10¹². D ≈ 10⁻¹⁰, **unchanged** — the conclusion (sub-critical stress levels) stands.
- **Evidence level:** Level A (ASTM E1049 algorithm verified by hand-counting; audit independently confirmed).
- **Affected file:** `installments/PHYS-D43-Inst-07.md` §6.4 (line ~77) and the continuity-record self-flag at line ~361.
- **Note:** the installment's own "simplified" disclaimer is hereby upgraded to a confirmed procedure error; use this correction, not the original counting, in any downstream use.

### ERR-02 (MODERATE) — Inst-10 §9.3 Diesel-cycle efficiency formula

- **Original claim:** "η_Diesel = 1 − (r^(γ−1)(ρ^γ − 1))/(γ(ρ − 1)r^(γ−1)...) in closed form" — malformed expression containing an embedded ellipsis and wrong structure.
- **Correct form:** with compression ratio r, cutoff ratio ρ = V₃/V₂, and γ = c_p/c_v:

  η_D = 1 − (1/r^{γ−1}) · (ρ^γ − 1) / (γ(ρ − 1))

- **Verification:** heat rejection Q_out = c_v·T₁·r^{γ−1}·(ρ^γ − 1)/(ρ − 1) against net work input gives exactly the quoted factor; limit ρ→1 recovers the Otto result η = 1 − r^{1−γ} (constant-pressure heat addition vanishes), and for ρ = 2, r = 18, γ = 1.4: η_D = 1 − (1/18^{0.4})·(2^{1.4}−1)/(1.4·1) ≈ 1 − 0.337·0.639 ≈ 0.53 vs ideal Otto 0.48 — the stated ~45 % real-diesel efficiency remains consistent. The Otto formula printed beside it was already correct.
- **Evidence level:** Level A (standard air-standard-cycle result; Cengel B137).
- **Affected file:** `installments/PHYS-D43-Inst-10.md` §9.3 (line ~38) and the Part-9 summary line ~224.

### ERR-03 (MODERATE) — Inst-10 §10.3 + Fig. 10.3.1 Hamrock–Dowson label

- **Original claim:** "Hamrock–Dowson **central** film thickness H_c = 2.65·G*^0.54·U^0.7·W^{−0.13}" → computed h ≈ 0.107 µm.
- **Correction:** the coefficients 2.65 / 0.54 / 0.70 / −0.13 are the canonical **minimum** film-thickness correlation (line contact):

  H_min = h_min/R = 2.65·G*^{0.54}·U^{0.70}·W^{−0.13}

  The **central** film thickness correlation is H_c = h_c/R ≈ 3.06·G*^{0.56}·U^{0.69}·W^{−0.10}.
- **Recomputed values** (stated inputs G* = 5060, U = 4.35×10⁻¹², W = 0.0109, R = 20 mm): h_min ≈ 0.107 µm (as computed) and h_c ≈ 0.165 µm — the ~55 % difference matters for Λ = h/σ regime classification.
- **Action:** read "H_c = 2.65..." as H_min/h_min everywhere it appears; where "central film thickness" was intended use the 3.06/0.56/0.69/−0.10 form. Figure 10.3.1's regime-map placement (Λ boundary) is unaffected at order-of-magnitude level but should be annotated that the quoted correlation predicts h_min.
- **Evidence level:** Level A (Hamrock–Dowson correlation forms; B42/B43).
- **Affected files:** `installments/PHYS-D43-Inst-10.md` §10.3 worked example (line ~200), §10.10 summary (line ~224), and `00_metadata.json` equation entry "Hamrock-Dowson H_c=2.65*G*^0.54..." (relabel to H_min; add H_c coefficients).

### ERR-04 (MODERATE) — Bibliography B166–B190 + waivers

- **Action taken:** 25 new entries B166–B190 appended to `plan/BIBLIOGRAPHY.md` (22 verified primaries incl. Rosenthal 1941/1946, EN 1011-2:2001+A1:2003, ISO 21940, Lundberg–Palmgren 1947/1952, Elber 1970, Hasofer–Lind 1974, Kalker 1990, WLF 1955, Eyring 1935, Meeker & Escobar 1998/2021, Dallard et al. 2001, Sarpkaya 2004, Forrester–Ewins FMM 2004, EBC/CMAS reviews, MIL-A-8870C(AS)/ARP4754A; 3 standard-suite entries B188–B190 covering ISO 281/6336/230/1101/12181/12944/13528, ISO 5725/17025/7206 + ASTM F2077, and API 1104/579/580/581/650/620, ASME V&V 10/20, IEC 62061/ISO 26262, SAE J3016, MIL-STD-810, FAR/CS-25+AC 25.571, ASTM E74/E83/E1012/E739/E1789/D2266/D4172/B117/G31/G48/G61/G102/Z1.4).
- **Notable verification outcomes:** Dallard venue corrected (The Structural Engineer 79(22) + J. Bridge Eng. 6(6), not "Engineering Structures"); Lundberg–Palmgren Acta Polytech. originals are 1947 (ball) / 1952 (roller) with the English J. Appl. Mech. condensation in 1949; "De Haller 1963" not pinned → Lieblein NACA RM L50E01a (1953) added as verified substitute; Soderberg added as B178 (optional, 1929/30 dating noted).
- **Waivers recorded** in `plan/BIBLIOGRAPHY.md` and `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (second pass): IEA edition-unpinned, ABS/ESC patents, vague German sintering text, instrument trade names, Hunt 1973 / Klein-Summer-Pacejka 1953 / Brennan 2008 (prior substitutes stand), Prandtl disk (subsumed by B131).
- **Evidence level:** Level A for verified entries; B/C caveats noted inline for entries pending page-level re-verification (B173, B175, B176).
- **Affected files:** `plan/BIBLIOGRAPHY.md`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, `00_metadata.json` (references field).

---

## B. Minor errata

### ERR-05 (MINOR) — Inst-12 §13.7 timeline slips

- **Original:** "1956: J-integral Rice 1968"; "1955: Den Hartog vibrations [B35]"; "Gantt 1910 [B9]".
- **Corrections:** (i) Rice's J-integral paper is 1968 (B127) — it belongs in a 1968 entry, not under 1956; (ii) Den Hartog *Mechanical Vibrations* 4th ed. is **1956** (first ed. 1928) — the 1955 year is wrong (B35); (iii) Gantt's *Work, Wages and Profits* (1910) is **B109**, not B9 (B9 is Archard 1953).
- **Evidence:** Level A (bibliography keys + publication records).
- **Affected file:** `installments/PHYS-D43-Inst-12.md` §13.7.

### ERR-06 (MINOR) — Inst-09 §9.1 continuity record ISO 281 life

- **Original:** continuity record states "~450,000 h @1500 rpm" for the 6209 bearing example (C = 35.1 kN, P = 4.0 kN).
- **Correct:** L10 = (35.1/4.0)³ ≈ 676×10⁶ rev; at 1500 rpm = 90,000 rev/h → **≈ 7,500 h** — matching the installment text and `00_metadata.json` equation entry. The continuity-record figure was a transcription error.
- **Evidence:** Level A (arithmetic; both other sources agree).
- **Affected file:** `installments/PHYS-D43-Inst-09.md` continuity record (line ~125).

### ERR-07 (MINOR) — Inst-09 §9.2 pressure-vessel von Mises

- **Original:** σ_vm ≈ 65.8 MPa from σ_θ = 75, σ_L = 37.5 MPa.
- **Correct:** √(75² − 75·37.5 + 37.5²) = √(5625 − 2812.5 + 1406.25) = √4218.75 ≈ **64.95 ≈ 65.0 MPa** (~1.3 % high in original). Safety-factor conclusion (~3.8) unchanged.
- **Evidence:** Level A (recomputed).
- **Affected file:** `installments/PHYS-D43-Inst-09.md` §9.2 (lines ~78, ~128).

### ERR-08 (MINOR) — Inst-11 §10.5 AM-fatigue a_c inconsistency

- **Original:** integration bounds use a_c = 5×10⁻³ m but the parenthetical K_c-based value is 5.7×10⁻³ m; the "13.2" term in the final arithmetic corresponds to 5.7×10⁻³ (1/√5.7e-3 ≈ 13.2), not 5.0×10⁻³ (which would give ~14.1).
- **Correction:** use **a_c ≈ 5.7×10⁻³ m** consistently (K_c ≈ 60 MPa√m estimate); N_f ≈ 5.5×10⁴ unchanged to shown precision.
- **Evidence:** Level A (internal consistency + recomputation).
- **Affected file:** `installments/PHYS-D43-Inst-11.md` §10.5 worked example (line ~52).

### ERR-09 (MINOR) — Inst-12 §12.11 renewables overgeneralization

- **Original:** "Renewable generation (wind, solar, hydro) is dominated by power-electronics interfaces rather than rotating machinery."
- **Correct:** **wind turbines and hydroelectric generators ARE rotating machinery** with synchronous/asynchronous generators, gearboxes, and rotating-component fatigue/aeroelastic concerns (§9.5–9.7 physics applies to their generators and drivetrains); only **PV and battery storage** are inverter-dominated. The grid-interface point stands for all sources at the point of interconnection, but the rotating-machinery claim is wrong for wind/hydro.
- **Evidence:** Level A.
- **Affected file:** `installments/PHYS-D43-Inst-12.md` §12.11 (line ~115).

### ERR-10 (MINOR) — Inst-10 §9.7 6310 bearing parameters

- **Original:** "6310 bearing (n = 8 balls, d = 19.5 mm, D = 80 mm)".
- **Status:** catalog 6310 geometry is 50×110×27 mm; typical ball complement for this size is ~10 balls of ~15–16 mm — the stated n = 8, d = 19.5, D = 80 is **not consistent with catalog 6310**. The fault-frequency arithmetic is internally correct for the stated parameters (BPFO 90.75 / BPFI 149.25 / BSF 57.87 / FTF 11.34 Hz verified), but the bearing designation should be treated as generic or re-verified against a datasheet.
- **Action:** treat as a generic bearing example; do not cite as "6310" without datasheet verification.
- **Evidence:** Level B (catalog geometry knowledge; frequencies Level A given inputs).
- **Affected file:** `installments/PHYS-D43-Inst-10.md` §9.7 (line ~96).

### ERR-11 (MINOR) — Inst-06 Larson–Miller convention-error factor

- **Original:** "an error of ~10²² in predicted hours."
- **Correct:** the °R-vs-K convention error gives ~10^19.2 in predicted hours — ratio = 10^{(30240−16800)/700} ≈ 10^{19.2} (LMP values 16800 K vs 30240 °R, C + log t_r = 24).
- **Evidence:** Level A (recomputed exponent).
- **Affected file:** `installments/PHYS-D43-Inst-06.md` §5.7 worked example (line ~77) and metadata equation note.

### ERR-12 (MINOR) — Inst-09 §8.7 Weibull B10 (audit A9)

- **Original:** B10 ≈ 3.4×10⁵ cycles.
- **Correct:** from stated β ≈ 2.3, η ≈ 9.6×10⁵: B10 = η·(ln(1/0.9))^{1/β} = 9.6e5·(0.10536)^{0.4348} ≈ **3.6×10⁵ cycles** — within median-rank fitting tolerance of the synthetic dataset; treat 3.4–3.6×10⁵ as the consistent range.
- **Evidence:** Level B (fitted parameters are estimates).
- **Affected file:** `installments/PHYS-D43-Inst-09.md` §8.7 + `00_metadata.json` equation entry "B10~3.4e5".

### ERR-13 (MINOR) — Inst-10 §10.11 maglev thrust expression (audit A12)

- **Original:** F′ ≈ (3/2)·poles·I·B·cosδ mixes pole-pair vs pole conventions.
- **Disposition:** acceptable as an order-of-magnitude field-theory statement (already Level A/B flagged); no correction required — noted for completeness so re-audit does not re-flag.
- **Evidence:** Level C (convention ambiguity only).
- **Affected file:** `installments/PHYS-D43-Inst-10.md` §10.11.

### ERR-14 (MINOR) — Inst-10 Fig. 10.3.1 annotation

- Covered under ERR-03: figure annotation should read "H_min = 2.65·G*^0.54·U^0.7·W^−0.13 (minimum film thickness)"; regime boundaries unchanged.
- **Affected file:** `installments/PHYS-D43-Inst-10.md` Fig. 10.3.1 caption.

### ERR-15 (MINOR) — Metadata/continuity residuals

- **TOC installment table** in `plan/TOC_AND_ALLOCATION.md` remains stale (pre-Inst-01 allocation; Part 10 delivered §§10.1–10.17 vs TOC §§10.1–10.15; §8.13 added beyond TOC; Part-13 compression documented). **Disposition:** documented as a known plan-document deviation; no content correction needed. Recorded in `00_metadata.json` notes.
- **`actual_words` off-by-4 resolved:** `wc -w` recount of the 12 installment files totals **91,261**, matching `00_metadata.json.actual_words`. The audit's 91,257 was the sum of the *stale per-installment word fields* (Inst-10 recorded 7,237 vs actual 7,241). Corrected: Inst-10 `words` updated to 7,241; `actual_words` confirmed correct at 91,261.
- **`references` field** updated to B1–B190.
- **Affected file:** `00_metadata.json`, `plan/TOC_AND_ALLOCATION.md` (documented only).

---

## C. Coverage-gap dispositions (ERR-12 audit item)

Per audit guidance, C1–C3 are resolved by **dated supplement paragraphs** (same compressed level as Parts 13–15) rather than open waivers — each gap gets a bounded physics summary now, with deep treatment explicitly deferred. C4–C5 remain documented compressions.

### C1 supplement — Fluid-power hydraulics & pneumatics (2026-11-24)

The treatise's machine vocabulary (§3.1) and energy applications (§9.3) cover the fluid end (pumps/fans/compressors, orifice flow, cavitation) but not positive-displacement fluid power. **Supplement:** hydraulic/pneumatic systems are the *actuation* counterpart of the *prime-mover* coverage — physics is dominated by (i) **compressibility**: hydraulic oil bulk modulus ~1.4–1.7 GPa (nearly incompressible → stiffness-dominated systems, water-hammer pressure waves c ≈ √(K/ρ) ≈ 1200–1400 m/s); air is ~10⁴× more compliant → pneumatic systems are stiffness/spring-dominated with adiabatic exponent γ ≈ 1.4 governing p–V work; (ii) **positive-displacement machines**: gear/vane/piston pumps deliver near-constant flow Q ≈ displacement × speed with pressure set by load (unlike centrifugal affinity laws); pneumatic actuators trade the pressure×area force F = pA against compressibility lag and the F = γpA/(γ−1)·[1−(p₂/p₁)^{(γ−1)/γ}] adiabatic work bound; (iii) **valve/orifice metering**: turbulent orifice flow (the §9.3 orifice equation already in-corpus) plus compressible-flow corrections for pneumatic valves; (iv) **sealing physics**: leakage ∝ clearance³ (labyrinth/turbulent) and elastomer compression-set — the same clearance-cubed physics as §3.1 labyrinth seals; (v) **system dynamics**: hydraulic resonance (bulk modulus + fluid inertia + load mass → quarter-wave/Helmholtz modes ~10–500 Hz) and water hammer (Joukowsky Δp = ρcΔv) are the dominant failure drivers; pneumatic systems add adiabatic heating/cooling and moisture freezing. **Evidence:** Level A/B for the physics; Level C for component-specific ratings. **Deferred:** detailed valve-flow coefficients, proportional-valve spool dynamics, and filtration/contamination life models — boundary to fluid-power specialist literature; flagged for a future supplement if the corpus revisits actuation systems.

### C2 supplement — Composite/sandwich/adhesive/bolted-joint physics (2026-11-24)

RECON §2.19 promised this branch; bolted joints received VDI 2230 treatment (§9.1) and adhesive/composite appeared only via citations (Jones B85, Daniel & Ishai B86, Adams & Wake B87, Bickford B88). **Supplement:** the unifying physics is *anisotropic, layered load paths with weak interfaces*. (i) **Laminate mechanics:** classical lamination theory — ply stiffness Q̄ transformed by angle, ABD matrix coupling extension–bending; failure via Tsai–Wu/Hill tensor criteria or progressive-ply-degradation; sandwich cores add shear-dominated behavior (thin faces carry membrane stress, core carries transverse shear — core shear modulus, not face strength, often limits design); (ii) **Delamination:** the signature failure — energy-release-rate fracture mechanics (VCCT/virtual crack closure) at ply interfaces; barely-visible-impact-damage (BVID, already §9.2) is the certification driver because impact damage is internal; (iii) **Adhesive joints:** load transfer by shear-lag along the bondline; joint strength governed by adhesive shear modulus/strength, surface preparation, and peel stresses at ends — the physics is a shear-lag differential equation with a characteristic load-transfer length ~√(Et·t_a/G_a); creep/aging and moisture plasticization degrade the adhesive (Level B, Adams & Wake); (iv) **Bolted joints:** covered by §9.1 — preload, load-introduction factor, embedding relaxation, fatigue at first engaged thread. **Evidence:** Level A for laminate theory and fracture mechanics; Level B for adhesive durability. **Deferred:** progressive-failure solvers, cohesive-zone delamination implementation, and bonded-joint certification practice — flagged for specialist supplement.

### C3 supplement — Gear-mesh dynamics (2026-11-24)

Gear *fatigue rating* (ISO 6336, §9.1) and gear-mesh *monitoring* (sidebands, TSA, §9.7) are covered; the dynamic mesh itself was thin. **Supplement:** the physics is **parametric excitation by time-varying mesh stiffness** — each tooth pair's stiffness k_m(t) varies periodically within the mesh cycle (stiffness drops when load is shared by fewer tooth pairs, rising at the single-pair contact point); combined with transmission error e(t) (manufacturing/assembly deviations) it drives the dynamic mesh force F_m(t) = k_m(t)·(e(t) + δ(t)) — the classic single-DOF lumped model (Ozguven & Houpert lineage; Tu, Lin & Toung). Consequences: (i) **mesh-frequency harmonics** at f_m = z·f_shaft and sidebands at f_m ± k·f_shaft (already used diagnostically in §9.7 — now sourced: sidebands arise from amplitude/phase modulation of mesh harmonics by shaft-rate once-per-rev effects); (ii) **critical speeds** where mesh-order excitation crosses a torsional/lateral natural frequency — the gear-analog of §7.12 rotor criticals; (iii) **profile modifications** (tip relief, crowning) exist to reduce k_m(t) ripple and transmission-error excitation — stiffness shaping as vibration control; (iv) **planetary/epicyclic** sets add phasing (consecutive planets share load → partial cancellation of mesh excitation). **Evidence:** Level A for the parametric-excitation mechanism; Level B for design rules-of-thumb. **Deferred:** full multi-DOF lumped-parameter models, nonlinear backlash models, and planetary phasing optimization — specialist literature flagged.

### C4–C5 disposition

- **C4** (ship stability/seakeeping, drone/VTOL rotor dynamics): confirmed documented compressions — one paragraph each with bibliography flags; consistent with the 12-installment word budget. **Waived as scope decision**; reopen only if a maritime/UAS supplement is commissioned.
- **C5** (wind-tunnel practice, robotics kinematics, AM-part NDT): peripheral to core scope. **Waived** as scope decision.

---

## D. Bibliography status

B1–B190 now complete in `plan/BIBLIOGRAPHY.md`; verification record in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (both passes). All inline "flagged for Part 15" notes in installments now resolve to a B-key or a documented waiver. Part-15 tiered index (Inst-12 §15) covers B1–B165; **B166–B190 should be added to the index at the next Part-15 touch-up** — noted as a residual minor item.

## E. Status after this errata

All ERR-01–ERR-15 and coverage dispositions applied. No CRITICAL issues ever existed; the three MODERATE accuracy items are corrected here; bibliography gap closed; metadata reconciled. **Ready for re-audit** per S4; expected outcome: promote `audited_with_flags` → audited/complete.
