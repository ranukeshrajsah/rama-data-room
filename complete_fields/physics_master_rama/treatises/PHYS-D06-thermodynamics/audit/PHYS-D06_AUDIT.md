---
title: "PHYS-D06 THERMODYNAMICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/audit/PHYS-D06_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent review pass (standards/AUDIT_PROMPT.md protocol) · **Scope:** all 10 installments (61,401 words), plan/ files, 00_metadata.json."
---
# PHYS-D06 THERMODYNAMICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent review pass (standards/AUDIT_PROMPT.md protocol) · **Scope:** all 10 installments (61,401 words), plan/ files, 00_metadata.json.

## Inputs reviewed

- `installments/PHYS-D06-Inst-01.md` … `PHYS-D06-Inst-10.md` (10 files, 61,401 words total per `wc -w`)
- `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `plan/RECONNAISSANCE.md` (bibliography + TOC in full; recon at metadata level)
- `00_metadata.json` (status `installments_complete_audit_pending`, version 0.3)
- Citation-key cross-check: all `[D06-Bnn]` keys used in installments map to entries 1–55 of plan/BIBLIOGRAPHY.md; no invented keys, no fabricated DOIs found.

## Investigation results (20-point checklist, condensed)

1. **Missing fundamental topics** — none found; all TOC parts 1–15 covered (Part 2 split A/B, Part 7 split a/b, Part 10 split a/b across installments, all tracked in metadata).
2. **Missing specialized subdisciplines** — none at treatise level; boundary routing to D07/D08/D16–D50 is consistently flagged.
3. **Incorrect physical explanations** — one quantitative error (F1 below); narrative physics verified sound.
4. **Mathematical errors** — F1 (factor-10³ arithmetic slip in a worked example). All other recomputed examples verified correct (see §B).
5. **Invalid derivations** — none found; derivations checked (Carnot bound, Clausius–Clapeyron integration, vdW critical constants, CNT barrier, fluctuation theorems) are valid.
6. **Dimensional inconsistencies** — none found; worked examples carry explicit unit checks throughout.
7. **Incorrect assumptions** — none found; idealizations (air-standard cycles, constant-L Clapeyron) are explicitly labeled Level B.
8. **Misrepresented laws** — none; second-law statements, third-law scope, and negative-temperature claims correctly bounded.
9. **Unsupported scientific claims** — engineering figures (efficiencies, COPs) appropriately leveled A/B; flagged C/D items (caloric viability, relativistic temperature, quantum thermodynamics) honestly graded.
10. **Fabricated/unverifiable references** — none; all 55 bibliography entries are real works. Named inline citations lacking keys noted as F4.
11. **Historical inaccuracies** — none found; Joule 4.159 J/cal (~0.7% error), Andrews 304.2 K, Cailletet/Wróblewski 1883, Giauque Nobel 1949 all check out.
12. **Missing experimental evidence** — adequate; experiments catalogued with levels (Bérut Landauer verification Level B, fluctuation-theorem single-molecule work Level B).
13. **Theory/observation confusion** — none; ITS-90 correctly described as realization not definition.
14. **Unclear terminology** — glossary (Inst-10 §13.1) resolves; some section-numbering drift (F5).
15. **Unnecessary duplication** — minor: negative-temperature material appears in both §7.10.1 (Inst-06) and §10.7 (Inst-08); justified as preview→depth structure, acceptable.
16. **Inadequate advanced material** — Parts 10–12 appropriately survey-level with home-domain routing; consistent with blueprint.
17. **Missing open problems** — seven documented (§12.1–12.7); adequate.
18. **Missing interdisciplinary relationships** — Part 11 comparative analysis + cross-reference apparatus thorough.
19. **Inadequate bibliography** — F4: real gaps (stochastic thermodynamics, information geometry, AMO/ultracold, thermodynamic geometry); 55 entries otherwise strong and all cited keys verified.
20. **Inconsistencies with other corpus documents** — none detected at treatise level; domain-boundary routing consistent with AGENTS.md conventions.

---

## A. Scientific accuracy report

**Verified sound:** Carnot bound and derivation (Inst-01 §2.9: 1−300/800 = 0.625 ✓); Clausius–Clapeyron altitude example (Inst-06 worked example 7.1: T_sat(70 kPa) ≈ 362.9 K vs IAPWS ~363.0 K ✓); ideal-gas throttling entropy (Inst-06 ex. 7.2: S_gen = R ln 10 = 19.14 J/mol·K, exergy ≈ 5.74 kJ/mol ✓); heat-pump COP example (Inst-05 §7.4.5: COP_HP = 8.66, S_gen = 1.38 W/K ✓); Otto cycle (Inst-05: 1−10^{−0.4} = 0.602 ✓); vdW CO₂ critical constants (Inst-04: T_c = 302.5 K vs 304.13 K exp., p_c = 7.33 vs 7.377 MPa, v_c error ~37% — all correct, error analysis accurate ✓); heat-conduction entropy production (Inst-04: 0.833 W/K for 1 kW, 400→300 K ✓); Landauer energy (Inst-04: 2.871×10⁻²¹ J/bit at 300 K ✓); fuel-cell efficiency ~83% vs HHV (Inst-07 ✓); CNT ice-nucleation barrier (Inst-08: ΔG** ≈ 3.6×10⁻¹⁸ J ≈ 993 k_BT at −10 °C, r* ≈ 5.4 nm — recomputed and confirmed ✓).

**One error found (F1, MAJOR):** Inst-08 §10.7.2 worked example computes the spin temperature for a 1% population inversion as ≈ −205 K. Recomputation: T_spin = −ΔE/(k_B·ln(p_u/p_l)) = −2.822×10⁻²⁶ J/(1.380649×10⁻²³ J/K × ln 1.01) = −2.822×10⁻²⁶/(1.3737×10⁻²⁵) ≈ **−0.21 K**, not −205 K — an arithmetic slip of factor ~10³. The physics narrative (inversion → negative T; |T| small ↔ weak inversion) is correct; only the number is wrong. The same wrong value appears in Inst-08 Appendix B ("Spin temperature for 1% inversion ≈ −205 K") and the interpretive sentence "|T_spin| ~ hundreds of kelvin negative corresponds to ~1% inversion" is likewise off by 10³ (it is ~0.2 K, consistent with NMR spin-temperature practice — the conclusion direction is unchanged).

**Secondary numerical imprecision (F2, MODERATE):** Inst-08 §10.10.2 quotes the CNT barrier at the homogeneous freezing limit as "~65 k_BT". Recomputing at ΔT = 38–40 K supercooling gives ΔG** ≈ 2.3–2.5×10⁻¹⁹ J ≈ **70–77 k_BT** (at 233–235 K). The qualitative conclusion (barrier low enough for measurable homogeneous rates near the spinodal) is unchanged; the specific figure is ~20% low.

## B. Mathematical integrity report

All displayed equations checked for internal consistency: sign convention (Q→system, W→on system) applied uniformly; Legendre-dual potential relations correct; Maxwell relations correctly stated; van 't Hoff, Nernst, Clausius–Clapeyron, phase rule, Euler/Gibbs–Duhem all correct; fluctuation-theorem statements (Crooks, Jarzynski, Evans–Searles, integral FT) correctly transcribed; CNT formulas ΔG(r), r* = 2γ/|Δg_v|, ΔG** = 16πγ³/(3Δg_v²) correct; Fisher metric definition correct; Tolman–Ehrenfest and Bekenstein–Hawking formulas correct. The single mathematical defect is F1's arithmetic (formula itself correct, evaluation wrong). No dimensional errors found.

## C. Coverage and completeness report

All 15 TOC parts present and substantively treated. Part 2 covered in two installments (A: Inst-01 §2.1–2.9; B: Inst-02 §2.10–2.21). Part 7 split Inst-05 (7a) / Inst-06 (7b). Part 10 split Inst-07 (10.1–10.5) / Inst-08 (10.6–10.11). Parts 13–15 in Inst-10. **Total 61,401 words vs 75,000 target (82%)** — within the ~50k–100k acceptance band but below target: Parts 11–12 (2,918 w vs ~4,500 allocated) and the table-dense Parts 13–15 ran leaner than estimated. Glossary contains ~230 terms (vs ~250 specified) and the equation index 75 grouped relations (vs ~120 specified) — both adequate but below nominal spec (F3).

## D. Source verification report

All 55 bibliography entries are real, correctly attributed works; citation keys map cleanly (verified programmatically). Tier structure appropriate. **Gaps (F4):** no dedicated references for stochastic thermodynamics (Seifert), information geometry/Fisher–Rao, ultracold-atom AMO experiments, or thermodynamic (Ruppeiner/Weinhold) geometry; several inline named citations lack keys (Curzon & Ahlborn 1975; Bérut et al. 2012; Purcell & Pound 1951; Braun et al. 2013; Einstein 1910 fluctuation theory; Ott 1963; Sagawa–Ueda). All were flagged inline as gaps; none fabricated. Recommendation: add ~6 entries at next bibliography maintenance.

## E. Missing topics and sections

None blocking. Noted absences are deliberate boundary routings (documented): microscopic derivations → D07, transport → D08, critical exponents → D26, quantum foundations → D20/D24, black-hole interior → D34/D46. Bibliography gaps in §D are the only concrete omissions.

## F. Recommended corrections

- **F1 (MAJOR):** Correct the spin-temperature worked example in Inst-08 §10.7.2 and Appendix B: T_spin ≈ −0.21 K (not −205 K) for 1% inversion; adjust interpretive sentence accordingly. → handled by ERRATA-01 per S4 protocol (no silent rewrite).
- **F2 (MODERATE):** Correct "~65 k_BT" → "~70–77 k_BT" in Inst-08 §10.10.2. → ERRATA-01.
- **F3 (MODERATE):** Word-count shortfall vs 75k target; glossary/equation-index counts below spec. Acceptable within band; recommend noting in metadata (done) rather than padding.
- **F4 (MODERATE):** Bibliography gaps — schedule additions; no key renumbering needed (append B56+).
- **F5 (MINOR):** Section-numbering drift: Inst-01 §2.6–2.9 are reorganized subsections colliding with TOC numbering (TOC §2.6 = Helmholtz lives in Inst-02 §2.11); Inst-01 §2.10 "Boundary" vs Inst-02 §2.10 "Gibbs" is a same-number/different-content collision; Part 2 subsections run §2.10–2.21 vs TOC §2.10–2.13; Part 3 closes at §3.15 vs TOC §3.12. Internal cross-references remain unambiguous; flag for index-stage normalization.
- **F6 (MINOR):** Inst-08 "excess population ≈ 6.8 ppm" — the Boltzmann-factor deviation is 6.8 ppm; the upper–lower population *difference* is ~3.4 ppm (tanh(x/2)). Clarify wording in errata.
- **F7 (MINOR):** Inst-10 §13.7 scientist table contains marginal/context entries (Laplace "context", Lazare Carnot) and approximate ordering — editorial only.

## G. Final readiness assessment

**Scientifically ready with flags.** No CRITICAL findings; one MAJOR quantitative error (F1) and one MODERATE numerical imprecision (F2), both localized to Inst-08 worked examples and correctable by errata without disturbing the treatise's structure. Coverage is complete (all TOC parts), citations are verified, and evidence-level discipline is consistently applied. Disposition: corrections issued as `installments/PHYS-D06-ERRATA-01.md`; residual items (F3–F7) are documented waivers/notes, not blockers. Recommended status after errata + reaudit: `complete_audited`.
