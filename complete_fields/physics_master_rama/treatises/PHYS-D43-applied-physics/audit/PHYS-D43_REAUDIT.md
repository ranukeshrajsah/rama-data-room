---
title: "PHYS-D43 APPLIED PHYSICS — POST-ERRATA RE-AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/audit/PHYS-D43_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
re_audit_date: "2026-11-24 · **Auditor role:** independent reviewer (did not write installments or ERRATA-01)"
scope: "`installments/PHYS-D43-ERRATA-01.md`, `audit/PHYS-D43_AUDIT.md`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` second pass, `plan/BIBLIOGRAPHY.md` B166–B190, `00_metadata.json`, and spot-checks of affected installment sections."
method: "re-derived the disputed calculations independently; applied the ASTM E1049 rainflow procedure to the 5-point history; re-verified the corrected Diesel and Hamrock–Dowson expressions numerically; spot-checked the requested B166–B190 additions against publisher/DOI/catalog records; checked metadata consistency (`wc -w` recount = 91,261 for the 12 prose installments; ERRATA-01 = 2,667 words)."
---
# PHYS-D43 APPLIED PHYSICS — POST-ERRATA RE-AUDIT

**Re-audit date:** 2026-11-24 · **Auditor role:** independent reviewer (did not write installments or ERRATA-01)
**Scope:** `installments/PHYS-D43-ERRATA-01.md`, `audit/PHYS-D43_AUDIT.md`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` second pass, `plan/BIBLIOGRAPHY.md` B166–B190, `00_metadata.json`, and spot-checks of affected installment sections.
**Method:** re-derived the disputed calculations independently; applied the ASTM E1049 rainflow procedure to the 5-point history; re-verified the corrected Diesel and Hamrock–Dowson expressions numerically; spot-checked the requested B166–B190 additions against publisher/DOI/catalog records; checked metadata consistency (`wc -w` recount = 91,261 for the 12 prose installments; ERRATA-01 = 2,667 words).

---

## Verdict

**NOT ready for `complete_audited`.** The errata installment is the correct mechanism under S4 and most entries are properly dispositioned, but the re-audit found residual defects inside the correction layer itself:

1. **ERR-01 recount is still not ASTM-exact** — the 5-point history yields **four half-cycles and no closed cycle** under the E1049 procedure, not "1 closed 160-MPa cycle + residue."
2. **ERR-02 formula is correct, but its numerical verification is wrong** — for r = 18, ρ = 2, γ = 1.4 the corrected Diesel efficiency is ≈0.632 and Otto ≈0.685, not ≈0.53 vs ≈0.48.
3. **ERR-04 bibliography additions contain two miscited/false entries** — **B180** and **B185** do not match the works their DOIs/titles/pages claim.
4. **Metadata equation index was not fully reconciled** — several `00_metadata.json` equation strings still state the pre-errata rainflow count, B10, von Mises, and Hamrock–Dowson label.

Recommended status remains **`audited_with_flags`** pending a short ERRATA-02 / metadata patch. No CRITICAL physics error was found in the treatise body; the blockers are correction-layer accuracy and source-integrity issues.

---

## A. Errata disposition table

| Entry | Disposition | Re-audit result |
|---|---|---|
| ERR-01 rainflow | Partial | Correction direction is right (original "3 closed cycles" is wrong) but the replacement count is not ASTM-exact. Independent E1049 step-through of [100, −60, 120, −40, 80] MPa gives half-cycles at ranges **160 (mean 20), 180 (mean 30), 160 (mean 40), 120 (mean 20)**; no full cycle closes for this open history. Damage conclusion unchanged (D ~10⁻¹⁰). Needs wording fix. |
| ERR-02 Diesel formula | Partial | Correct closed form verified: η_D = 1 − (1/r^{γ−1})(ρ^γ−1)/(γ(ρ−1)). However the errata's worked check is numerically wrong: r=18, ρ=2, γ=1.4 → η_D ≈ **0.632**, Otto η ≈ **0.685** (errata says ≈0.53 vs ≈0.48). Formula OK; example must be corrected. |
| ERR-03 Hamrock–Dowson | Applied, metadata residual | Relabel is correct: 2.65/0.54/0.70/−0.13 is H_min; central form 3.06/0.56/0.69/−0.10 gives h_c ≈ **0.165 µm** vs h_min ≈ **0.106 µm**. But `00_metadata.json` still contains the old "H_c=2.65… h~0.107 um" string. |
| ERR-04 B166–B190 | Partial | Most requested primaries verified (see §C). **B180 and B185 are miscited/false as written** and must be corrected or marked DO-NOT-CITE. |
| ERR-05 timeline/key slips | Applied | Corrections are accurate (Rice 1968, Den Hartog 1956/first ed. 1928, Gantt = B109 not B9). Original Inst-12 prose remains unchanged per S4; errata is authoritative. |
| ERR-06 ISO 281 life | Applied | 676×10⁶ rev ÷ 90,000 rev/h ≈ 7,511 h; continuity-record "~450,000 h" is a transcription error. Errata correction verified. |
| ERR-07 von Mises | Applied | √(75² −75·37.5 +37.5²) = 64.95 ≈ 65.0 MPa. Original still says 65.8; metadata equation string also still says 65.8. |
| ERR-08 a_c inconsistency | Applied | Using a_c ≈5.7×10⁻³ m makes the "13.2" term consistent; N_f≈5.5×10⁴ unchanged. |
| ERR-09 renewables | Applied | Correction is correct: wind/hydro are rotating machinery; PV/storage are inverter-dominated. |
| ERR-10 6310 parameters | Applied as caveat | Frequencies are internally correct for stated n,d,D; catalog 6310 geometry is inconsistent, so "generic bearing" treatment is appropriate. |
| ERR-11 Larson–Miller | Applied | Error factor ≈10^19.2 (10^{(30240−16800)/700} ≈1.58×10¹⁹), not ~10²². |
| ERR-12 Weibull B10 | Applied, metadata residual | B10 ≈3.6×10⁵ from β=2.3, η=9.6×10⁵; metadata still says B10~3.4e5. |
| ERR-13 maglev | Waived correctly | Order-of-magnitude pole-convention ambiguity only; no correction needed. |
| ERR-14 Fig. 10.3.1 | Applied via ERR-03 | Caption should be read as H_min; regime placement unaffected at stated precision. |
| ERR-15 metadata/continuity | Partial | Word count verified (91,261 prose words; Inst-10 =7,241 by `wc -w`; ERRATA-01 =2,667 separate). `references` updated to B1–B190 and TOC staleness documented. Residual: `equations` and `open_problems` still contain pre-errata/stale strings. |

## B. Coverage-gap dispositions

- **C1 fluid power:** dated supplement paragraph present and substantially correct at compressed level. One formula/units caveat: the pneumatic adiabatic expression should be framed as work per stroke/volume (p₁V₁/(γ−1)[1−(p₂/p₁)^{(γ−1)/γ}]) rather than as a force "γpA/(γ−1)"; recommend a one-line clarification in ERRATA-02.
- **C2 composite/adhesive joints:** acceptable compressed supplement (lamination theory, delamination/VCCT, adhesive shear-lag, bolted-joint cross-ref). No blocking error found.
- **C3 gear-mesh dynamics:** acceptable compressed supplement (parametric mesh stiffness, transmission error, sidebands, critical speeds, phasing). No blocking error found.
- **C4–C5:** documented compressions/waivers are consistent with the audit guidance; acceptable.

## C. B166–B190 spot-check results

| Key(s) | Result |
|---|---|
| B166 Rosenthal | PASS — Welding Journal 20(4) 1941 and Trans. ASME 68(8) 1946, 849–865 verified. |
| B167 Lieblein NACA RM L50E01a | PASS as verified substitute for unpinned "De Haller 1963." |
| B168 EN 1011-2:2001+A1:2003 | PASS — CEN/BSI/NEN catalogs confirm arc welding of ferritic steels. |
| B169 ISO 21940 | PASS with clarification — ISO 21940-11 supersedes ISO 1940-1; ISO 21940-32 replaces ISO 8821:1989 (editorial); Part 12 replaces ISO 11342, not ISO 8821. Wording should be tightened. |
| B170 Lundberg–Palmgren | PASS — Acta Polytechnica 1947/1952 and J. Appl. Mech. 16(2) 1949 condensation verified. |
| B171 Elber | PASS — Eng. Fracture Mech. 2(1) 1970, 37–45, DOI 10.1016/0013-7944(70)90028-7. |
| B172 Hasofer–Lind | PASS — J. Eng. Mech. Div. 100(1) 1974, 111–121, DOI 10.1061/JMCEA3.0001848. |
| B173 Stroh/Petch | PASS with caveat — Stroh Adv. Phys. 6 (1957) and Petch JISI 174 (1953) are real classic citations; page-level quotation still advised. |
| B174 Nabarro–Herring/Coble | PASS at standard-citation level; Coble DOI verified. |
| B175 Macdonald PDM | Caveat acceptable — real PDM literature exists (e.g., J. Electrochem. Soc. 139 (1992) 3434–3449); the specific "142 (1995), 2996–3000" citation was not confirmed and should be corrected or generalized. |
| B176 Scanlan/Tomko | PASS — J. Eng. Mech. Div. 97(6) 1971, 1717–1737, DOI 10.1061/JMCEA3.0001526 verified. |
| B177 Kingman | PASS — Proc. Cambridge Phil. Soc. 57 (1961) 902–904 verified. |
| B178 Soderberg | Marginal — entry is explicitly optional and contested-attribution context is cited; acceptable only if kept optional. |
| B179 Dallard | PASS — The Structural Engineer 79(22) 2001 and J. Bridge Eng. 6(6) 412–417 verified; audit's venue correction was right. |
| **B180 Sarpkaya** | **FAIL** — entry miscites the work. "Vortex-Induced Vibrations: A Selective Review" is Sarpkaya, J. Appl. Mech. 46(2) 1979, 241–258. The cited J. Fluids & Structures 19 (2004) paper is actually "A critical review of the intrinsic nature of vortex-induced vibrations," 19(4):389–447, DOI 10.1016/j.jfluidstructs.2004.02.005. The DOI/pages/title in B180 do not correspond to a real single work. Must be corrected or split into the two real papers. |
| **B185 Forrester–Ewins FMM** | **FAIL** — DOI 10.1115/1.1643913 is **Feiner & Griffin**, "Mistuning Identification of Bladed Disks Using a Fundamental Mistuning Model—Part I: Theory," J. Turbomachinery 126(1):150–158 (2004); Part II is 159–165, DOI 10.1115/1.1643914. The FMM itself originates with Feiner & Griffin 2002 (J. Turbomachinery 124(4):597–605, DOI 10.1115/1.1508384). B185's author names, pages 356–366/367–376, and attribution are wrong. Correct to Feiner & Griffin (or find/verify the intended Forrester–Ewins work before citing). |
| B186 EBC/CMAS | PASS — npj Materials Degradation 4 (2020) DOI 10.1038/s41529-019-0075-4 and Int. Mater. Rev. 66(7) (2021) DOI 10.1080/09506608.2020.1824414 verified. |
| B187 MIL-A-8870C(AS)/ARP4754A | PASS — MIL-A-8870C(AS) 25 Mar 1993 and SAE ARP4754A (2010; superseded by ARP4754B in 2023) verified. Note ARP4754A is now historical; cite edition carefully. |
| B188 ISO suite | PASS spot-check — ISO 281:2007, ISO 6336, ISO 230, ISO 1101/12181, ISO 12944, ISO 13528 designations confirmed. |
| B189 ISO/IEC suite | PASS — ISO/IEC 17025, ISO 5725, ISO 7206, ASTM F2077 confirmed. |
| B190 industry suite | PASS spot-check — API 1104/579/580/581/650/620, ASME V&V 10-2019 and V&V 20-2009, IEC 62061/ISO 26262, SAE J3016, MIL-STD-810G/H, FAR 25.571/AC 25.571-1D, and ASTM calibration/corrosion/sampling designations confirmed. |

## D. Required corrections before promotion

1. **ERRATA-02 (or dated correction note):**
   - Fix ERR-01 wording to the ASTM-exact result: four half-cycles (two at range 160 MPa, one at 180 MPa, one at 120 MPa), zero closed cycles for the open 5-point history; damage conclusion unchanged.
   - Fix ERR-02 numeric check: η_Diesel ≈0.632 and η_Otto ≈0.685 for r=18, ρ=2, γ=1.4 (or choose parameters that illustrate the intended comparison).
   - Correct B180 to the real Sarpkaya papers (1979 J. Appl. Mech. selective review and/or 2004 JFS critical review with correct DOI/pages).
   - Correct B185 authorship/pages/DOI to Feiner & Griffin 2004 (or verify the intended Forrester–Ewins citation before use).
   - Tighten B169 (ISO 21940-32/ISO 8821; Part 12/ISO 11342), B175 (replace unconfirmed 1995 citation), B187 (ARP4754A superseded by ARP4754B), and the C1 pneumatic-work formula/units caveat.
2. **Metadata patch:** update `00_metadata.json` equation strings for rainflow, Weibull B10, von Mises, Hamrock–Dowson H_min/H_c, and the 6310 caveat; refresh `open_problems` to remove items now resolved by B166–B190/waivers; append this re-audit outcome to `audit.summary`/`last_revised` while keeping `status = audited_with_flags` until the above land.
3. **Optional:** add B166–B190 to the Part-15 tiered index at the next Part-15 touch-up (already noted as residual in ERRATA-01 §D).

## E. Final readiness assessment

The treatise remains scientifically strong and the audit's original MODERATE/MINOR findings were the right targets. However, the errata layer introduced new source-integrity defects (B180/B185) and two correction-layer numerical/procedural inaccuracies (ERR-01, ERR-02 example). Because bibliography accuracy is a core corpus requirement, these should be fixed before promotion. **Do not set `complete_audited` yet**; after ERRATA-02/metadata patch, a focused re-check of only the corrected entries should suffice.
