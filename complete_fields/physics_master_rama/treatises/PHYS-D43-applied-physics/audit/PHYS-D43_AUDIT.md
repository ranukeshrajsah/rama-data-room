---
title: "PHYS-D43 APPLIED PHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/audit/PHYS-D43_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor role:** independent reviewer (did not write the installments)"
scope: "all 12 installments (Parts 1–15, §1.1–§15.4), plan/ files, `00_metadata.json`, `standards/AUDIT_PROMPT.md`, `MASTER_DIRECTIVE.md`, `BLUEPRINT.md`, `standards/STANDARDS_ADDENDUM.md`"
method: "full read of Inst-07–Inst-12 (phenomena, applications, advanced topics, archive/bibliography); targeted reads of Inst-01–Inst-06 focusing on all worked examples, equation catalogs, and continuity records; independent re-computation of every worked example and numeric claim; citation cross-check of every B-key against `plan/BIBLIOGRAPHY.md`."
---
# PHYS-D43 APPLIED PHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor role:** independent reviewer (did not write the installments)
**Scope:** all 12 installments (Parts 1–15, §1.1–§15.4), plan/ files, `00_metadata.json`, `standards/AUDIT_PROMPT.md`, `MASTER_DIRECTIVE.md`, `BLUEPRINT.md`, `standards/STANDARDS_ADDENDUM.md`
**Method:** full read of Inst-07–Inst-12 (phenomena, applications, advanced topics, archive/bibliography); targeted reads of Inst-01–Inst-06 focusing on all worked examples, equation catalogs, and continuity records; independent re-computation of every worked example and numeric claim; citation cross-check of every B-key against `plan/BIBLIOGRAPHY.md`.

---

## A. Scientific accuracy report

**No CRITICAL scientific errors found.** Every worked example re-computed was arithmetically correct (see B). Qualitative physics is sound throughout: the Stribeck/regime logic, GW real-area result, subsurface shear maxima, Blok flash temperature, Lamb/LMP conventions, corrosion mechanism taxonomy, aeroelastic flutter/divergence/VIV/galloping treatments, vehicle weight transfer, bearing fault frequencies, and AM fatigue defect-driven approach are all correctly stated and properly Level-tagged. The epistemic discipline (Level A–E tags, validity flags, "illustrative" worked-example labeling) is unusually good.

**Findings:**

| # | Section | Problem | Significance | Severity |
|---|---------|---------|--------------|----------|
| A1 | Inst-06 §7-equivalent rainflow example (Inst-07 §6.4 "rainflow counting + Miner worked example") | The 5-point history [100, −60, 120, −40, 80] MPa does **not** yield "three closed cycles plus a residue" of ranges 160/180/120 under ASTM E1049 rainflow. Correct counting: the 160-MPa range (100↔−60) closes; the 180-MPa range (−60↔120) never closes (largest range → residue); the 120-MPa range becomes a residue half-cycle. Result: ~1 closed cycle + residue half-cycles, not 3 closed cycles. | Worked example teaches an incorrect application of the flagship cycle-counting algorithm the treatise cites as ASTM E1049. Damage conclusion (D≈10⁻¹⁰, negligible) is unaffected because all ranges give ~10¹⁰-cycle lives, but the counting is wrong. Author already self-flagged it as "simplified." | **MODERATE** |
| A2 | Inst-10 §9.3 energy applications | Diesel-cycle efficiency formula is garbled: "η_Diesel = 1 − (r^(γ−1)(ρ^γ − 1))/(γ(ρ − 1)r^(γ−1)...) in closed form" — malformed expression with embedded ellipsis. Correct form: η_D = 1 − (1/r^{γ−1})·(ρ^γ−1)/(γ(ρ−1)), ρ = cutoff ratio. | A corrupted formula in the printed text; the Otto formula given beside it is correct. | **MODERATE** |
| A3 | Inst-10 §10.3 + Fig. 10.3.1 caption | The Hamrock–Dowson correlation quoted (H_c = 2.65·G*^0.54·U^0.7·W^−0.13) is the canonical **minimum** film-thickness correlation, not central film thickness. Central film thickness uses H_c ≈ 3.06·G*^0.56·U^0.69·W^−0.10. With the stated inputs the correct h_min ≈ 0.107 µm (as computed) but h_c ≈ 0.165 µm — a ~55% difference. | Mislabels which film thickness is predicted; the regime-map placement (mixed/full-film boundary) is unaffected. | **MODERATE** |
| A4 | Inst-12 §12.11 grid-integration boundary | "Renewable generation (wind, solar, hydro) is dominated by power-electronics interfaces rather than rotating machinery" — overgeneralization: wind turbines and hydroelectric generators ARE rotating machinery with synchronous/asynchronous generators; only PV and battery storage are inverter-dominated. | Boundary subsection contains a categorically wrong generalization. | **MINOR** |
| A5 | Inst-12 §13.7 timeline | (i) "1956: J-integral Rice 1968" groups a 1968 result under the 1956 bullet; (ii) "1955: Den Hartog vibrations [B35]" — bibliography B35 is Den Hartog *Mechanical Vibrations* 4th ed. 1956 (first ed. 1928); (iii) "Gantt 1910 [B9]" — B9 is Archard's wear paper; Gantt is **B109**. | Three citation/date slips in the archive timeline. | **MINOR** |
| A6 | Inst-09 §9.2 pressure-vessel worked example | von Mises from σ_θ=75, σ_L=37.5 MPa: √(75² − 75·37.5 + 37.5²) = 64.95 MPa, text says ~65.8 MPa (~1.3% high). | Trivial numeric slip; safety-factor conclusion unchanged. | **MINOR** |
| A7 | Inst-09 §9.1 continuity record | States ISO 281 example gives "~450,000 h @1500 rpm"; correct value (and the value in both the installment text and `00_metadata.json`) is ~7,500 h (676×10⁶ rev ÷ 90,000 rev/h). | Internal inconsistency between continuity record and installment/metadata; metadata is correct. | **MINOR** |
| A8 | Inst-11 §10.5 AM-fatigue worked example | Critical crack size used inconsistently: a_c = 5×10⁻³ m in the integration bounds but the computed K_c-based value 5.7×10⁻³ m in the parenthetical (the 13.2 term in the final arithmetic corresponds to 5.7e-3, not 5.0e-3). Final N_f ≈ 5.5×10⁴ unchanged to shown precision. | Internal inconsistency, no effect on result. | **MINOR** |
| A9 | Inst-09 §8.7 Weibull worked example | B10 stated ≈ 3.4×10⁵ cycles; recomputing from the stated β≈2.3, η≈9.6×10⁵ gives ≈3.6×10⁵ cycles. β/η are "median-rank estimates" from a synthetic dataset, so this is within fitting tolerance. | Marginal numeric looseness. | **MINOR** |
| A10 | Inst-06 creep-fatigue/Larson–Miller worked example | Claims the °R-vs-K convention error gives "~10²² in predicted hours"; correct exponent error is ~10^19.2 (ratio 10^{(30240−16800)/700}). Order-of-magnitude argument intact. | Overstated error factor. | **MINOR** |
| A11 | Inst-10 §9.7 bearing fault worked example | "6310 bearing (n = 8 balls, d = 19.5 mm, D = 80 mm)" — catalog 6310 geometry (50×110×27 mm) should be verified; typical 6310 uses ~10 balls of ~15–16 mm. The frequency arithmetic is internally consistent for the stated parameters. | Parameter provenance unverified; frequencies correct given the inputs. | **MINOR** |
| A12 | Inst-10 §10.11 maglev | LSM thrust-per-unit-length expression F′ ≈ (3/2)·poles·I·B·cosδ mixes pole-pair conventions; acceptable as an order-of-magnitude field-theory statement (Level A/B flagged). | Convention ambiguity only. | **MINOR** |

## B. Mathematical integrity report

All worked examples independently re-derived; **all arithmetic verified correct** unless listed above:

| Example (location) | Recomputed | Verdict |
|---|---|---|
| GW real-area: A_r = W/(τ·N) = 500/(200e6·1e6) = 2.5 mm², ratio 0.025 on 100 mm² (Inst-07 §6.3) | identical | PASS |
| Rainflow+Miner miniature (Inst-07 §6.4) | counting procedure wrong (A1); damage arithmetic itself consistent | FAIL (procedure) |
| Hertz ball/flat: a=0.253 mm, p₀=3.7 GPa (Inst-02) | a=2.53e-4 m, p₀=3.73 GPa | PASS |
| Weibull bearing R(5000h)=0.779, t₉₅≈2266 h, mean≈8863 h (Inst-02) | identical | PASS |
| Grashof 40+120 ≤ 100+90 (Inst-02) | 160 ≤ 190 ✓ | PASS |
| Basquin/torsion worked example (Inst-01) | τ=16T/πd³, σ_vm=√3τ consistent | PASS |
| Transmissibility T(ζ=0.1, r=5)≈0.059; Paris N_f≈6.5e6; affinity Q/H/P doubling (Inst-03) | 0.0589; 0.045/(6.9e-12·10³)=6.52e6; Q×2, H×4, P×8 | PASS |
| Eddy-current skin depth f≈10.1 kHz Al (Inst-04) | f=ρ/(πμδ²)=1.013e4 Hz | PASS |
| MRR=120 cm³/min, P=8.0 kW (Inst-04); Taylor VTⁿ check (Inst-06) | identical; T(200)=19.7 min vs stated 19.5 | PASS (rounding) |
| Availability A₁=0.9976, ideal standby A₂≈0.999994 (Inst-04); series train 0.99719→0.999992 (Inst-06) | identical | PASS |
| Edge-crack K_I=29.8 MPa√m, G=4.04 kJ/m² (Inst-06) | 29.78; 4.03 | PASS |
| Larson–Miller LMP 16800 K vs 30240 °R; exponent-error claim (Inst-06) | LMP values correct; error factor overstated (A10) | PASS w/ A10 |
| Stern–Geary CR=0.404 mm/yr (Inst-06) | 0.4038 | PASS |
| Scheil C_L=30.4 wt% vs lever 17.8 wt% (Inst-06) | identical | PASS |
| t_8/5=6.83 s bead-on-plate (Inst-06) | 6.83 s | PASS |
| Euler stage work 50 kJ/kg, η_t=0.38/0.60 consistency check (Inst-06) | Δh_s=132 kJ/kg; ratios identical | PASS |
| ε-NTU Q=50.7 kW, LMTD cross-check identical (Inst-06) | identical | PASS |
| Solidification shrinkage 40 L/m³ @4% (Inst-08) | 0.04 m³ = 40 L | PASS |
| AM E_v = 200/(1000·0.10·0.03) = 66.7 J/mm³ (Inst-08/10) | units J/s ÷ mm³/s = J/mm³; value exact | PASS |
| Vehicle ΔW = 1200·8·0.5/2.6 = 1846 N (±923 N/axle) (Inst-08) | exact | PASS |
| Standby hidden-failure pair unavailability λT/2=0.036 → 1.3e-3 (Inst-08) | 0.036²=1.30e-3 | PASS |
| Springback 3σ_yR/(Et) = 4.5% (Inst-08) | exact | PASS (coefficient Level C flagged) |
| Weibull fatigue fit β≈2.3, η≈9.6e5, B10≈3.4e5 (Inst-09) | B10≈3.6e5 (A9) | PASS w/ A9 |
| Richardson σ∞≈291.3 MPa, errors 7.1%/2.3% (Inst-09) | exact | PASS |
| GUM u_c=√30.44≈5.5 MPa, U=11 MPa (Inst-09) | exact | PASS |
| Arrhenius AF=e^{2.94}≈19; 500 h@85 °C→~1.18 yr (Inst-09) | AF=18.9; 500·19/8760≈1.08 yr (stated ~1.18 — service-temp interpretation differs slightly) | PASS (approx) |
| ISO 281 L10=(35.1/4)³≈676e6 rev ≈7500 h @1500 rpm (Inst-09) | 676e6 rev; 7,511 h | PASS (continuity record wrong — A7) |
| V-belt F₁≈2005 N, F₂≈755 N (Inst-09) | F₁−F₂=1250, ratio e^{0.977}=2.66 → F₂=755, F₁=2006 | PASS |
| Thin-wall vessel σ_θ=75, σ_L=37.5 MPa, σ_vm≈65.8 (Inst-09) | σ_vm=64.95 (A6) | PASS w/ A6 |
| Brake fade ½·1500·27.8²=0.58 MJ, ΔT=36 °C (Inst-10) | 579.6 kJ; 5.80e5/16000=36.3 °C | PASS |
| Orifice Q=7.95 L/s (Inst-10) | 0.62·1.963e-3·6.532=7.95e-3 m³/s | PASS |
| Bearing fault freqs BPFO 90.75/BPFI 149.25/BSF 57.87/FTF 11.34 Hz (Inst-10) | all four recomputed exactly | PASS (params A11) |
| Hamrock–Dowson h≈0.107 µm (Inst-10) | arithmetic exact; but formula is H_min not H_c (A3) | PASS w/ A3 |
| AM fatigue ΔK₀=9.73 MPa√m → N_f≈5.5e4 (Inst-11) | ΔK=1.12·400·√(π·150e-6)=9.73; N_f=799·(81.65−13.25)=54.7e3 | PASS (a_c inconsistency A8) |
| Cryogenic thermal stress ~480 MPa (Inst-11) | 70e9·23e-6·200/0.67=4.8e8 Pa | PASS |
| FORM β≈3.5 ↔ p_f≈2e-4 (Inst-11) | Φ(−3.5)=2.3e-4 | PASS |
| Conversion 1 kJ/m²≈5.71 in·lbf/in², ksi√in↔MPa√m (Inst-12 §13.5) | verified exact | PASS (self-flagged anyway) |

**Dimensional analysis:** clean throughout; SI-primary with explicit unit checks on every worked example; flagged conventions (Paris C in MPa√m, Larson–Miller °R-vs-K trap, LMP C≈20) are correctly documented as traps rather than errors.

## C. Coverage and completeness report

**All 15 parts and all 189 sections (§1.1–§15.4) are present** per `00_metadata.json` and verified in the installments. TOC coverage check:

- Parts 1–12: complete against TOC section lists. Part 8 delivered §8.13 (measurement uncertainty) beyond the TOC's §8.1–8.12 — an expansion, not a gap.
- Part 9: §§9.1–9.12 all present.
- Part 10: TOC listed §§10.1–10.15; installments deliver §§10.1–10.17 (17 sections — §10.16 functional AM and §10.17 UQ added beyond TOC). Expansion, not a gap; TOC should be updated.
- Part 13 compressed per efficiency directive: glossary ~160–180 terms vs TOC's ~250 (documented in KNOWN LIMITATIONS and continuity record); equation index delegates per-equation detail to `00_metadata.json` (~90 entries covering Parts 5–11); data tables are order-of-magnitude ranges. **MODERATE** deviation — acceptable but the glossary and Part-15 depth reductions should be recorded as deliberate scope decisions (they are).
- Part 15: tiered index of all B1–B165 correctly keyed and condensed rather than re-keyed — all citations resolve.

**Omissions vs TOC/reconnaissance scope (candidate findings):**

| # | Topic | Status | Severity |
|---|-------|--------|----------|
| C1 | **Fluid-power hydraulics/pneumatics** — promised in RECON §2 scope ("hydraulic/pneumatic systems") and Part-3 machine vocabulary; no dedicated section found (only orifice-flow example + seal/labyrinth physics). | Missing subdiscipline. | **MODERATE** |
| C2 | **Composite/sandwich/adhesive/bolted-joint physics** — promised in RECON §2.19 and TOC 9.x; bolted joints get VDI 2230 treatment (§9.1), adhesive/composite only via BVID mention (§9.2) and Jones/Daniel citations. No laminate/delamination mechanics section. | Thin coverage of a promised branch. | **MODERATE** |
| C3 | **Gear dynamics** (mesh stiffness, sidebands, transmission error) — promised in RECON scope and §3.1 vocabulary; §9.1 covers gear *fatigue* (ISO 6336) and §9.7 gear-mesh *monitoring* sidebands, but mesh-stiffness dynamics itself is not developed. | Partial. | **MODERATE** |
| C4 | Ship stability/seakeeping and drone/VTOL rotor dynamics — compressed to one paragraph each (§9.4) with bibliography flags; consistent with word-budget compression but flagged. | Documented compression. | **MINOR** |
| C5 | Wind-tunnel/aero testing practice, robotics/manipulator kinematics, NDT of additive parts beyond CT mention — peripheral to core scope. | Minor. | **MINOR** |

**Duplication:** acceptable; Part 5 equation catalog vs Parts 6–7 framework/phenomena layering is deliberate and cross-referenced. Part 13 glossary duplicates Part 3 vocabulary by design (lookup vs narrative).

## D. Source verification report

**All in-text B-key citations resolve to real entries in `plan/BIBLIOGRAPHY.md` B1–B165** — verified key-by-key for the Tier-1/2/3 indices in Inst-12 §15.1 (B1–B110 numbering correct; B107–B165 gap-fill numbering matches the additions list in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`). No fabricated references found; contested attributions (Goodman/Sodeberg via B124/B125) are flagged inline. The prior gap-resolution audit (2026-11-24) already verified B111–B165 by web search and explicitly lists unverified items as DO-NOT-CITE — none were cited.

**Carried gap list disposition (the ~35 Part-15 flags).** Decision framework: (a) standards cited by designation in prose (ASTM/ISO/ASME/VDI/IEC/API/FAR/SAE numbers) are verifiable by their numbers alone and do not strictly require bibliography entries, but the treatise's own convention adds them; (b) flagged *primary literature* (papers, named reports, books) DO require B-entries or waivers.

**RECOMMENDED ADDITIONS (errata batch B166–B190):**
- Primaries: Rosenthal moving-heat-source papers (1941/1946); De Haller W2/W1 criterion (1963); EN 1011-2 welding procedure standard; ISO 21940 series (renumbered ISO 1940/8821 lineage); Lundberg–Palmgren bearing-life papers (1947/1952); Elber crack closure (1970); Hasofer–Lind FORM (1974); Stroh/Petch cleavage models; Nabarro–Herring/Coble creep diffusion; point-defect passive-film model (Macdonald); Scanlan bridge-deck aeroelastic model; Kingman queueing approximation; Soderberg 1930 (or waive via B125); Dallard et al. Millennium Bridge (2001, Eng. Struct.); Bures/Sarpkaya VIV references; Kalker wheel–rail contact (1990); WLF (1955); Eyring (1935); Meeker & Escobar ALT text; FMM bladed-disk mistuning review; EBC/CMAS literature; MIL-A-8870 (or ARP4754A).
- Standards/designations to add as entries (they recur dozens of times): ISO 281; ISO 6336; ASTM E8/E23/E139/E74/E83/E1012/E739/E1789; ASTM D2266/D4172; ASTM B117/G31/G48/G61/G102; ASTM Z1.4; API 1104/579/580/581/650/620; ISO 230-2/-4; ISO 1101/12181; ISO 12944; ISO 5725/13528/17025(IEC); ASME V&V 10/20; ASME VIII-2; IEC 62061/ISO 26262; SAE J3016; FAR/CS-25 + AC 25.571; MIL-STD-810; UL product-safety (e.g., UL 61010/UL 508); ISO 7206/ASTM F2077.

**WAIVERS (acceptable to leave un-entered):** IEA Wind TCP reports (edition unpinned — cite generically); ABS/ESC patents (no patent numbers documented); "Sintering Theory and Practice" vague German text; instrument trade names (Renishaw QC20-W, Taylor-Hobson Talyrond — practice references, cite as instruments); NREL ATB already B165; Prandtl disk theory (subsumed by B131); "Hunt 1973" (substituted B135); "Klein/Summer/Pacejka 1953" (unverified, Pacejka B19/B71 suffices); "Brennan 2008 MEMS" (substituted B149).

**Severity:** the gap list is real and self-documented but the prose flags every instance inline — **MODERATE** (should be resolved via one errata bibliography installment before COMPLETE, or formally waived).

## E. Missing topics and sections

See C1–C5. Beyond those, the 12 open problems (Part 12) are well-chosen and match the treatise's weakest areas; cross-domain consistency table (§11.10) correctly maps boundaries. No missing *part*; two missing *subdisciplines* (fluid power, composite joint/laminate physics) and one thin area (gear dynamics).

## F. Recommended corrections (ERRATA list)

No installment prose was edited (per protocol). Recommended dated errata installment or correction notes:

1. **ERR-01 (MODERATE):** Inst-07 §6.4 — replace or annotate the rainflow worked example with correct ASTM E1049 counting for the 5-point history (1 closed 160-MPa cycle + residue half-cycles at 160/120 MPa), or replace with a history that actually produces 3 closed cycles. Note that the damage conclusion is unchanged.
2. **ERR-02 (MODERATE):** Inst-10 §9.3 — repair the garbled Diesel efficiency formula: η_D = 1 − (1/r^{γ−1})(ρ^γ − 1)/(γ(ρ−1)) with ρ the cutoff ratio; delete the "..." placeholder.
3. **ERR-03 (MODERATE):** Inst-10 §10.3 + Fig. 10.3.1 — relabel H_c = 2.65·G*^0.54·U^0.7·W^−0.13 as the **minimum** film thickness h_min (correct H-D line-contact form); optionally add the central-film coefficients 3.06/0.56/0.69/−0.10 giving h_c ≈ 0.165 µm; adjust figure annotation.
4. **ERR-04 (MODERATE):** Add B166–B190 bibliography errata entries per Section D (primaries + recurring standards); record waivers for the remainder.
5. **ERR-05 (MINOR):** Inst-12 §13.7 timeline — fix "J-integral Rice 1968" bullet grouping, Den Hartog date (1928/1956 per B35), and "Gantt 1910 [B9]"→[B109].
6. **ERR-06 (MINOR):** Inst-09 continuity record — correct "~450,000 h" to "~7,500 h" for the ISO 281 example.
7. **ERR-07 (MINOR):** Inst-09 §9.2 — von Mises 65.8→65.0 MPa (or recompute with σ_r retained).
8. **ERR-08 (MINOR):** Inst-11 §10.5 — reconcile a_c = 5×10⁻³ vs 5.7×10⁻³ in the worked example.
9. **ERR-09 (MINOR):** Inst-12 §12.11 — correct the renewables claim: wind/hydro are rotating machinery; only PV/storage are inverter-dominated.
10. **ERR-10 (MINOR):** Inst-10 §9.7 — verify 6310 bearing catalog geometry (n, d, D) against a bearing datasheet.
11. **ERR-11 (MINOR):** Inst-06 Larson–Miller example — change "~10²²" to "~10^19" predicted-hours error.
12. **ERR-12 (MODERATE, coverage):** Decide disposition of C1–C3: either a short errata/appendix installment covering fluid-power systems, composite joint/laminate physics, and gear-mesh dynamics at the same compressed level as Parts 13–15, or a documented scope waiver noting these as boundary/omission decisions.
13. **ERR-13 (MINOR, metadata):** `00_metadata.json` actual_words = 91,261 vs sum of installment word counts = 91,257 (Δ4 — recount method difference; reconcile). `references` field still describes the pre-B165 bibliography (flagged in BIBLIOGRAPHY_GAPS_RESOLVED §Notes). TOC installment table remains stale (documented).

## G. Final readiness assessment

**Verdict: audited_with_flags — ready for COMPLETE (audited) status once ERR-01 through ERR-04 are applied or explicitly waived.**

- Scientific accuracy: strong. Zero CRITICAL; three MODERATE accuracy items (rainflow procedure, Diesel formula, H-D label) — all localized, all correctable by errata without touching installment prose.
- Mathematical integrity: excellent — 30+ worked examples independently verified; every arithmetic result correct except the noted marginal cases.
- Coverage: all 15 parts/189 sections present; compressed Parts 13–15 documented; three MODERATE coverage gaps (fluid power, composite joints, gear dynamics) need waiver-or-appendix decision.
- Sources: no fabrications; all B-keys resolve; the Part-15 flag list needs one bounded errata bibliography batch (B166+) plus documented waivers.
- The treatise's self-flagging discipline (Level tags, "illustrative," "verify before Part 15") means most residual uncertainty is already disclosed rather than hidden.

**Recommended status:** `audited_with_flags` now; promote to `audited`/complete_audited after ERR-01–ERR-04 land (ERR-05–ERR-13 may ride along or be waived).

---
*End of audit. Corrections per STANDARDS_ADDENDUM S4 must be applied as dated errata installments or correction notes — never silent edits.*
