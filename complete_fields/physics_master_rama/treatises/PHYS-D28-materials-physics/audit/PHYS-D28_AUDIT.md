---
title: "PHYS-D28 MATERIALS PHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D28-materials-physics/audit/PHYS-D28_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (the auditor did not write the document) · **Scope:** all 8 installments (`installments/PHYS-D28-Inst-01.md` … `Inst-08.md`), `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `00_metadata.json`, `MASTER_DIRECTIVE.md`, `BLUEPRINT.md`, `standards/STANDARDS_ADDENDUM.md`."
method: "full read of all 8,858 lines of installment prose; every worked example re-derived with unit checks; every inline `[Bn]` citation key checked against `plan/BIBLIOGRAPHY.md` (53 entries); TOC allocation vs delivered word count reconciled against the ACTUAL MAPPING table; boundary claims checked against Part 11's own boundary map."
---
# PHYS-D28 MATERIALS PHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (the auditor did not write the document) · **Scope:** all 8 installments (`installments/PHYS-D28-Inst-01.md` … `Inst-08.md`), `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `00_metadata.json`, `MASTER_DIRECTIVE.md`, `BLUEPRINT.md`, `standards/STANDARDS_ADDENDUM.md`.

**Method:** full read of all 8,858 lines of installment prose; every worked example re-derived with unit checks; every inline `[Bn]` citation key checked against `plan/BIBLIOGRAPHY.md` (53 entries); TOC allocation vs delivered word count reconciled against the ACTUAL MAPPING table; boundary claims checked against Part 11's own boundary map.

---

## A. Scientific accuracy report

Overall the treatise is unusually careful for its genre: every empirical claim carries a Level A–E flag, contested hypotheses (HEA "core effects", metallic-glass structure, hydrogen-embrittlement mechanism) are explicitly labeled hypotheses/open problems rather than asserted as laws, and the misconception catalog (§3.14) is scientifically correct. Specific findings:

| # | Sev | Location | Finding |
|---|-----|----------|---------|
| A1 | MODERATE | Inst-03 §5.3, worked example | **Al–Cu eutectic composition mislabeled.** Text states the terminal eutectic forms "when C_L reaches the eutectic composition (~5.65 wt% Cu at 548 °C for Al–Cu)." The Al–Cu eutectic liquid composition is ≈33 wt% Cu at 548 °C; **5.65 wt% is the maximum solubility of Cu in solid α-Al** (terminal solid solubility), a different quantity. The Scheil arithmetic itself (C_L = 7.1 wt% at f_L = 0.5) is correct and is unaffected. Requires erratum. |
| A2 | MODERATE | Inst-07 §9.2, worked example | **Unit-conversion slip in LiCoO₂ capacity.** "Q = 96,485 C/mol / (3.6 × 0.097871 kg/mol) = 96,485/0.351936 ≈ 274 Ah/kg." The displayed quotient is ≈2.74×10⁵, which equals 274 Ah/kg only after an unstated ÷1000. The stated unit check ("dividing by 3.6 converts C/kg to Ah/kg") is wrong — the standard formula Q[mAh/g] = F[C/mol]/(3.6·M[g/mol]) requires M in g/mol (=97.871), or equivalently ÷3600 with M in kg/mol. Final answer (≈274 Ah/kg ≈ 274 mAh/g) is correct; the derivation as written is dimensionally muddled. Same sloppiness is echoed in `00_metadata.json` equations entry and Inst-08 §13.12. |
| A3 | MODERATE | Inst-07 §9.6, worked example | **Decimal error in TBC heat-flux result.** "q = 1.5×1000/3.0×10⁻⁴ ≈ 5.0×10⁶ W/m² = **0.5 MW/m²**" — 5.0×10⁶ W/m² = **5.0 MW/m²**, not 0.5 MW/m² (factor of 10). The W/m² value is correct and matches `00_metadata.json` ("~5.0 MW/m²"); only the MW conversion line is wrong. |
| A4 | MINOR | Inst-02 §3.14 worked example | **Hall–Petch extrapolation arithmetic.** d = 20 nm gives k_y·d^(−1/2) = 0.71×7071 ≈ 5,020 MPa, so σ_y ≈ 5,090 MPa — the text states 7,090 MPa (off by ~2,000 MPa). The qualitative conclusion (formula fails near breakdown) is unchanged. |
| A5 | MINOR | Inst-02 §2.1 / Inst-08 §13.8 | **Wootz/Damascus dating inconsistency.** §2.1 dates wootz ingots "by ~300 BCE, possibly earlier"; the Part-13 timeline entry says "~1200 BCE: Damascus/wootz steel." Reconcile (the 1200 BCE entry conflates Damascus *swords* — medieval — with wootz *ingots* — ~300 BCE). |
| A6 | MINOR | Inst-06 §7.11.2 | **Kirkendall year.** "Smigelskas and Kirkendall (1946)" — the canonical publication is *Trans. AIME* 171 (1947) 130–142. 1946 is the approximate experimental date; cite 1947. |
| A7 | MINOR | Inst-01 §1.5.2 & Inst-02 §2.10.1 | **Unsupported combinatorial estimate.** "~10²⁰ possible equiatomic compositions on a 1 at.% grid" for a 5-component system is flagged Level A citing [B13]. The correct count of 5-component compositions at 1 at.% resolution is C(104,4) ≈ 4.6×10⁶ (≈4×10¹⁰ at 0.1 at.%); 10²⁰ is not derivable at this resolution and is unsupported by the cited source. Re-derive or soften to "astronomical." |
| A8 | MINOR | Inst-08 §13.6 | **Diamond-cubic table row ambiguous.** "Diamond cubic | C | cubic, a≈3.567 Å | 4 | Si, Ge, diamond" — 3.567 Å is the lattice parameter of *carbon*; Si and Ge have a ≈ 5.431 Å and 5.658 Å. The row conflates the prototype's parameter with its examples. |
| A9 | MINOR | Inst-08 §13.10 | SpringerMaterials and ASM International listed in the databases directory with no `[Bn]` key — acceptable for institutions, but inconsistent with the corpus citation convention used everywhere else. |
| A10 | INFO | Various | Historical/scientific spot checks that PASSED: Fe–C diagram values (peritectic ~1493 °C, eutectic 1147 °C/4.3 wt% C, eutectoid 727 °C/0.77 wt%, 2.11 wt% solubility limit); Hume-Rothery e/a values (3/2, 21/13, 7/4); IUCr 1992 crystal redefinition; Nobel years (graphene 2010, quasicrystals 2011, 1986 Dehmelt/Paul/Paul); Berzelius chronology; Bessemer/Thomas/Siemens–Martin/Hall–Héroult/Darby/Cort/Huntsman process history; zirconia transformation-toughening ~4% volume expansion; LiCoO₂ molar mass 97.871 g/mol; PZT d₃₃ range; Terfenol-D strain; Al 6061-T6 and Ti-6Al-4V property-table values — all correct or appropriately Level-flagged. |

**Theory-vs-observation check:** no theory/observation confusions found. Where phenomenological correlations are used (Hall–Petch, Larson–Miller, WLF, Fleischer/Labusch, rule-of-mixtures), they are explicitly labeled as constitutive models/correlations, not laws (§14.3 item 4 states this correctly).

## B. Mathematical integrity report

All worked examples re-derived independently:

| Example | Location | Verdict |
|---------|----------|---------|
| Cu FCC density ρ = nM/(Nₐa³) → 8.94 vs 8.96 g/cm³ | Inst-01 §1.5.1 | ✓ correct (a³ = 4.724×10⁻²³ cm³, mass = 4.221×10⁻²² g, ρ = 8.935) |
| Hall–Petch d = 20 µm → 229 MPa; d = 2 µm → 572 MPa | Inst-02 §3.14 | ✓ correct; extrapolation slip in A4 |
| Bragg Cu(111), Cu Kα → 2θ = 43.30° | Inst-03 §5.1 | ✓ correct (d = 2.087 Å, sin θ = 0.3691) |
| Scheil Al–4%Cu, k = 0.17, f_L = 0.5 → 7.1 wt% | Inst-03 §5.3 | ✓ arithmetic correct; interpretation error in A1 |
| C in γ-Fe diffusion D = 2.9×10⁻¹¹ m²/s at 1273 K | Inst-03 §5.6 | ✓ correct (exp(−13.42) = 1.47×10⁻⁶; √(Dt) = 0.32 mm/h consistent) |
| MgO radius-ratio → octahedral/rocksalt | Inst-04 §6.1.2 | ✓ result correct (0.514 in 0.414–0.732); **formula problem below** |
| Phantom-network rubber modulus → E ≈ 0.7 MPa | Inst-04 §6.7.3 | ✓ correct (ν_e = 1.12×10²⁶ m⁻³, G = 2.3×10⁵ Pa) |
| Schmid factor [100] FCC → τ_RSS = 33.3 MPa | Inst-05 §7.1.2 | ✓ correct (cos²54.7° = 0.333) |
| Larson–Miller LMP = 873.15×24 = 20,956 K | Inst-05 §7.4.4 | ✓ correct; second check 823.15×24.699 = 20,332 ✓ |
| Critical fiber length l_c = 0.525 mm | Inst-06 §7.9.2 | ✓ correct (3000×7/40 µm); factor-of-2 convention honestly flagged |
| Faraday corrosion 10 µA/cm² → 0.116 mm/yr | Inst-06 §7.12 | ✓ correct (0.10 A/m², 2.894×10⁻⁸ kg/m²·s, ÷7850 → 0.116 mm/yr) |
| LiCoO₂ capacity → ~274 Ah/kg | Inst-07 §9.2 | ✓ answer correct; presentation error A2 |
| TBC heat flux → 5.0×10⁶ W/m² | Inst-07 §9.6 | ✓ value correct; MW conversion error A3 |
| Hall–Petch Part-13 example → ~340 MPa | Inst-08 §13.4 | ✓ correct (0.60×316.2 + 150) |

**Mathematical errors found:**

| # | Sev | Location | Finding |
|---|-----|----------|---------|
| B1 | MODERATE | Inst-04 §6.1.2, radius-ratio geometry | **Two "equivalent" formulas that are neither equivalent nor correct against the table.** The text gives r₊/r₋ = 1/[2 sin(π/N)] − 1 *"equivalently"* (1 − sin(π/N))/sin(π/N). For N = 4 these give −0.293 and +0.414 respectively — they are not equal. Moreover the second form yields N=3→0.155, N=4→0.414, N=6→1.00, N=8→2.41 — the *planar-ring* results, which do **not** reproduce the tabulated critical values 0.225 (CN3/CN4), 0.414 (CN4/CN6), 0.732 (CN6/CN8), 1.000 (CN8/CN12), because the true polyhedral geometries (tetrahedron, octahedron, cube) differ from the planar ring. The table itself is the correct standard result; the displayed formula is wrong or at minimum mislabeled as equivalent. Needs erratum: state the correct derivation per coordination polyhedron or drop the formula and cite the geometric construction. |
| B2 | MINOR | Inst-03 §4.3.2 | Phase-rule counting parenthetical is imprecise: "at fixed T (or in condensed systems where pressure effects are negligible) F = C − P + 1" conflates two different reductions. Correct statements: F = C − P + 2 (variable T, P); F = C − P + 1 (variable T, fixed P — the condensed-phase convention used everywhere else in the treatise); F = C − P (both fixed). The result as used is right; the parenthetical should be tightened. |
| B3 | MINOR | Inst-08 §13.2, equation index | **E13 inconsistency:** index lists "Δτ ∝ c^{2/3} (Fleischer/Labusch)" while §5.8 of Inst-03 states Δσ ≈ M·k·√c (c^{1/2}) for weak obstacles. Fleischer's weak-obstacle result is c^{1/2}-like; Labusch's strong-obstacle treatment gives a different concentration dependence. The two renderings should be reconciled. |
| B4 | MINOR | Inst-08 §13.2 E25 vs Inst-04 §6.7.3 / Inst-06 §7.8.4 | Phantom-network modulus appears in three forms: G = (1 − 2/f)νk_BT (§6.7.3, correct), G = ν_e k_BT with ν_e = "effective network chain density" (§7.8.4, consistent if ν_e absorbs the front factor), and E25 "G = ν_e k_BT" (§13.2). Not contradictory once definitions are aligned, but the symbol ν_e is used for two slightly different quantities — add a clarifying note. |
| B5 | MINOR | Inst-08 §13.2 E40 | Shear-lag σ_f(x) ≈ σ_f[1 − exp(−x/δ)] is a plausible exponential build-up form but is not the standard shear-lag solution (which is typically σ_f(x) = σ_f[1 − exp(−x/δ)·(1 + ...)] or expressed via cosh/sinh for finite lengths). Acceptable as a schematic "form"; flagged for completeness. |
| B6 | INFO | Inst-03 §4.8.1 | Flory exponent statement "⟨R²⟩ ~ N^{6/5}, ν ≈ 3/5" is correct for good solvent (R ~ N^ν with ν = 3/5, so ⟨R²⟩ ~ N^{6/5} ✓). Melt ν = 1/2 ✓. Reptation D ~ N⁻², τ ~ N³ ✓ standard. |
| B7 | INFO | Inst-04 §6.9.2 | ΔS_conf for equiatomic 5-component = R ln 5 = 13.38 J/mol·K ✓; TΔS at 1000 K ≈ 13.4 kJ/mol ✓. |

No invalid derivations, no dimensional inconsistencies beyond A2/B1, no fabricated mathematics. Equations catalog (E1–E23 in §5.13) and consolidated index (E1–E40 in §13.2) are mutually consistent except B3/B4 noted above.

## C. Coverage and completeness report

All 15 TOC parts are present; every planned subsection (§§1.1–15) has corresponding prose. Reconciled word counts: **64,689 vs 75,000 target (86.3%, −10,311)**. Shortfall distribution vs TOC allocation:

| Part | Allocated | Delivered (est.) | Status |
|------|-----------|------------------|--------|
| 3 Concepts | 8,500 | ~2,600 (survey depth, 14 subsections × ~190–350 w) | compressed |
| 4 Math | 7,500 | ~3,900 (within Inst-03, shared with Part 5) | compressed |
| 5 Laws/Eqs | 8,000 | ~3,400 | compressed |
| 6 Frameworks | 7,000 | 6,828 | on plan |
| 7 Phenomena | 10,000 | ~13,283 (Inst-05 6,197 + Inst-06 portion) | on/over plan |
| 8 Characterization | 5,500 | ~3,000 | compressed |
| 9–10 Apps/Advanced | 10,000 | 7,151 | compressed ~2,850 |
| 11–15 | 7,500 | 9,925 | over plan |

**Compression assessment:** The compressed parts are compressed *uniformly* — every planned subsection exists with correct content at survey-plus depth, with explicit level flags. The author correctly identified and disclosed all shortfalls in continuity records and `parts_note`. **Decision:** the compression does **not** block COMPLETE status because (a) no planned subsection is absent, (b) all quantitative claims carry verification flags, and (c) depth is honestly labeled. However, **two expansion errata installments are recommended as OPTIONAL-but-valuable**: (i) Part 3 to full depth (it is the terminology backbone and is currently the thinnest part relative to its 8,500-word allocation); (ii) Part 8 characterization depth (instrument physics is safety-critical for downstream corpus use). Parts 4–5/9–10 compression is acceptable at survey-plus depth given Parts 6–7 provide the applied depth.

**Omissions check (audit items 1–2):** No fundamental topic from the TOC is missing. Genuine *subdiscipline-level* gaps worth noting (not errors — scope choices): no dedicated treatment of **electrical/thermal transport phenomena beyond thermoelectrics** (thermal conductivity mechanisms — phonon vs electron transport — are mentioned only in passing); **magnetic materials physics** is thin (only magnetostriction + recording media; no ferromagnetism domain theory beyond §7.10.3 — acceptable given D26/D27 boundary but worth noting); **optical properties** (band gap engineering is touched but no optical-properties section). These are consistent with the treatise's boundary rulings but should be recorded as known scope limitations.

**Open problems (item 17):** Part 12 delivers 15 consolidated problems with evidence classification — exceeds requirement.

## D. Source verification report

**Citation keys:** every `[Bn]` key used in installments resolves to `plan/BIBLIOGRAPHY.md`. Keys used: B01–B53 (all 53). **No fabricated or unresolvable citations found.** The bibliography itself was spot-verified against known literature: B01 Gibbs (Trans. Conn. Acad. 1873–78 ✓), B02 Bessemer memoir 1868 ✓, B03 Hall patent 400,664 (1886 filed/1889 granted ✓) & Héroult French patent 141,871 (1886 ✓), B04 Wilm DRP 148,259 (1906 ✓), B05 Guinier–Preston J. Phys. Radium 9 (1938) ✓, B06 Hall Proc. Phys. Soc. B 64 (1951) ✓, B07 Petch JISI 174 (1953) ✓, B08/B09 Orowan & Taylor 1934 ✓, B10 Turnbull–Klement JAP 29 (1958) ✓, B11 Duwez JAP 31 (1960) ✓, B12 Shechtman PRL 53 (1984) 1951–53 ✓, B13 Yeh AEM 6 (2004) ✓, B14 Cantor ISIJ 46 (2006) ✓, B15 Novoselov Science 306/Nature 438 ✓, B16 Kojima JACS 131 (2009) 6050 ✓, B17 Naguib Adv. Mater. 23 (2011) ✓, B18 Jain APL Mater. 1 (2013) ✓, B19 Ostwald Z. Phys. Chem. 22 (1897) ✓, B20 Sorby JISI 3 (1864) ✓, B21 Roberts-Austen Phil. Trans. A ✓, B37 Massalski ASM ✓, B38 Miracle–Senkov Acta Mater. 122 (2017) ✓, B39 Takeuchi–Inoue Mater. Trans. 46 (2005) ✓, B40 Green Nat. Mater. 13 (2014) ✓, B41 Geim–Novoselov Nat. Mater. 6 (2007) ✓, B42 Curtarolo CMS 58 (2012) ✓, B43 Saal JOM 65 (2013) ✓, B44 Choudhary npj Comput. Mater. 6 (2020) ✓. Tier-2 textbooks all real editions. Tier-3/4 entries real.

**Bibliography gaps (item 19):** No dedicated phase-field/kinetic-theory text, no dedicated MLIP review paper (MLIPs cited only via database keys B42–B44), no dedicated thermoelectric or battery review beyond Green et al. Minor — acceptable for survey depth, recommend adding 2–4 keys in a bibliography erratum.

**Unverifiable parameters:** honestly flagged — C-in-γ-Fe D₀/Q (Level C), Al–Cu partition coefficient k = 0.17 (Level C), Takeuchi–Inoue λ = D_T/(u·ΔT) form (see F2 below), Hall–Petch constants (Level C), all §13.7 property tables (Level C). Flagging practice is exemplary; the *λ-parameter* is the one item where the stated form may be misattributed — see E2.

## E. Missing topics and sections

Against the TOC: none missing. Beyond TOC, noted as scope limitations: transport-property physics beyond thermoelectrics; ferromagnetism/magnetic-domain theory (boundary to D26); optical-properties formalism. All defensible under the Part-11 boundary map.

## F. Recommended corrections — ERRATA LIST

**Required before COMPLETE (errata installment or dated correction notes):**

- **E1 (MODERATE):** Inst-03 §5.3 — correct the Al–Cu eutectic statement: eutectic liquid ≈ 33 wt% Cu at 548 °C; 5.65 wt% is maximum Cu solubility in α-Al.
- **E2 (MODERATE):** Inst-04 §6.1.2 — fix the radius-ratio formula: the two displayed forms are not equivalent and the planar-ring form does not reproduce the tabulated polyhedral critical values. Replace with per-polyhedron derivation or remove formula, keep table.
- **E3 (MODERATE):** Inst-07 §9.2 — correct the LiCoO₂ capacity derivation: use Q[mAh/g] = F/(3.6·M[g/mol]) with M = 97.871 g/mol (or ÷3600 with kg/mol); fix the "3.6 converts C/kg to Ah/kg" claim. Same fix needed in `00_metadata.json` equations entry and Inst-08 §13.12 reference.
- **E4 (MODERATE):** Inst-07 §9.6 — correct "5.0×10⁶ W/m² = 0.5 MW/m²" → 5.0 MW/m².
- **E5 (MINOR):** Inst-02 §3.14 — fix d = 20 nm Hall–Petch extrapolation: σ_y ≈ 5,090 MPa (not 7,090).
- **E6 (MINOR):** Inst-08 §13.2 — reconcile E13 concentration exponent (c^{1/2} per §5.8 vs c^{2/3} in index).
- **E7 (MINOR):** Inst-06 §7.11.2 — Kirkendall citation year 1946 → 1947.
- **E8 (MINOR):** Inst-02 §2.1 vs Inst-08 §13.8 — reconcile wootz/Damascus dating (~300 BCE ingots vs ~1200 BCE swords).
- **E9 (MINOR):** Inst-08 §13.6 — clarify diamond-cubic row lattice parameter belongs to C prototype (Si a = 5.431 Å, Ge a = 5.658 Å).
- **E10 (MINOR):** Inst-04 §6.9.2 / Inst-07 §10.3 / Inst-08 E39 — verify the Takeuchi–Inoue λ = D_T/(u·ΔT) parameter against B39; the standard T-I criteria are Δr (atomic-size difference), ΔH_mix, and mixing-entropy/period parameters — the diffusivity-ratio λ may be misattributed.
- **E11 (MINOR):** Inst-05 header — `ACTUAL WORD COUNT: WORDCOUNT_PLACEHOLDER` literal remains in file header; replace with verified count.
- **E12 (MINOR):** Inst-03 §4.3.2 — tighten phase-rule parenthetical (F = C − P at fixed T,P; F = C − P + 1 at fixed P).
- **E13 (OPTIONAL):** Inst-01 §1.5.2 / Inst-02 §2.10.1 — soften or re-derive the "~10²⁰ compositions" estimate.
- **E14 (OPTIONAL):** Add 2–4 bibliography keys (phase-field text, MLIP review, thermoelectrics review) — bibliography erratum.
- **E15 (OPTIONAL):** Expansion errata installments for Part 3 and Part 8 depth (recommended, not blocking).

## G. Final readiness assessment

- **CRITICAL issues:** none found.
- **MAJOR issues:** none found (all errors are isolated, non-fundamental, and Level-flagged where consequential).
- **MODERATE issues:** 4 (A1 eutectic composition, A2 capacity-formula units, A3 TBC MW/m², B1 radius-ratio formula) — all correctable by errata without rewriting prose.
- **MINOR issues:** ~8, all errata-eligible.

**Verdict: AUDITED_WITH_FLAGS.** The treatise is scientifically sound, honest about uncertainty, and structurally complete. The four MODERATE items are real errors requiring correction but none undermine a foundational claim. Per AUDIT_PROMPT.md, `complete_audited` status is appropriate **after** the E1–E4 errata are applied (or explicitly waived). Recommended path: (1) issue `PHYS-D28-Inst-09-ERRATA.md` covering E1–E12; (2) optionally commission Part-3/Part-8 expansion installments; (3) then set status `complete_audited`.

`00_metadata.json` status updated to `audited_with_flags`; `actual_words` unchanged (no prose corrections made by this audit).
