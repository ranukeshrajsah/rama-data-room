---
title: "PHYSICS DOMAIN 28 — MATERIALS PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D28-materials-physics/installments/PHYS-D28-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D28
department: "VI — Condensed Matter and Materials Physics"
domain_number: 28
domain_title: Materials Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise target; this errata is unbudgeted correction material)"
actual_word_count: "3,576 (this installment only, wc -w; treatise total"
---
# PHYSICS DOMAIN 28 — MATERIALS PHYSICS

```
DOCUMENT ID:            PHYS-D28
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          28
DOMAIN TITLE:           Materials Physics
DOCUMENT TYPE:          Errata and Corrections
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise target; this errata is unbudgeted correction material)
ACTUAL WORD COUNT:      3,576 (this installment only, wc -w; treatise total
                        unchanged at 64,689 across Inst-01–08)
COMPLETION STATUS:      AUDIT CORRECTIONS — RE-AUDIT PENDING
ACADEMIC LEVEL:         Graduate monograph
PREREQUISITE KNOWLEDGE: All prior installments of this treatise; audit/PHYS-D28_AUDIT.md Sections A–G
PRIMARY SUBJECTS:       Corrections to Installments 01–08 per independent audit PHYS-D28_AUDIT.md
RELATED DOMAINS:        PHYS-D26, PHYS-D27, PHYS-D09, PHYS-D30, PHYS-D42, PHYS-D43
MATHEMATICAL REQUIREMENTS: Phase-rule counting, radius-ratio geometry, unit analysis, diffusion/kinetics arithmetic
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        audit/PHYS-D28_AUDIT.md (2026-11-24); Massalski ASM Alloy Phase Diagrams (B37);
                        Takeuchi & Inoue Mater. Trans. 46 (2005) (B39); Smigelskas & Kirkendall Trans. AIME 171 (1947)
SECONDARY SOURCES:      Shannon, Acta Cryst. A32 (1976) (ionic radii); CODATA 2022 / IUPAC CIAAW (B45/B46)
KNOWN LIMITATIONS:      Prior installment prose is NOT rewritten; this errata is authoritative wherever it
                        conflicts with Inst-01–08. One metadata-field fix was applied to Inst-05's header
                        word-count placeholder (see ERR-11). Re-audit required before status promotion.
NEXT INSTALLMENT:       Optional Part-3/Part-8 expansion errata (ERR-15); then re-audit per
                        standards/AUDIT_PROMPT.md
```

**Errata ID:** ERRATA-01 · **Scope:** all errata items E1–E15 of `audit/PHYS-D28_AUDIT.md` (Section F) plus the applicable MINOR findings A4–A9 and B1–B5 · **Date of corrections:** 2026-11-24.

---


![PHYS-D28 Materials Physics: Structural steel stress–strain curve](assets/plots/material_curve.png) <!-- asset:PHYS-D28-material_curve.png -->
## 1. Purpose and convention

This installment records every correction required by the independent audit of PHYS-D28 (audit file `audit/PHYS-D28_AUDIT.md`, dated 2026-11-24, verdict **AUDITED_WITH_FLAGS**). The audited installments `PHYS-D28-Inst-01.md` through `PHYS-D28-Inst-08.md` are **not modified in their scientific prose**: they remain as the historical record of what was written. Where an installment and this errata conflict, **this errata is authoritative** (standards S4: corrections are dated notes, never silent edits). Each entry below gives: the audit finding/errata ID, the affected file and section, the original claim, the correction, the evidence, and the severity resolved.

Severity classes follow the audit: CRITICAL / MAJOR / MODERATE / MINOR / INFO. All E-items E1–E15 and all MINOR/INFO-level findings of Sections A and B are dispositioned below; none is deferred silently.

---

## 2. Correction entries

### ERR-01 (audit A1 / errata E1 — MODERATE): Al–Cu eutectic composition in Inst-03 §5.3

**Affected:** `PHYS-D28-Inst-03.md`, §5.3 (worked Scheil example), prose near the sentence beginning "the last liquid solidifies at the eutectic temperature."

**Original claim (verbatim).** "...the terminal eutectic that forms when C_L reaches the eutectic composition (~5.65 wt% Cu at 548 °C for Al–Cu)."

**What was wrong.** 5.65 wt% Cu is the **maximum terminal solid solubility of Cu in α-Al** at the eutectic temperature — the composition of the α phase at the eutectic isotherm, not the liquid. The Al-rich terminal eutectic in the Al–Cu system is L → (Al) + Al₂Cu at ≈548 °C with a **liquid composition of ≈33 wt% Cu** (Massalski ASM assessment; the liquid lies between the α solvus (~5.65 wt% Cu) and the Al₂Cu stoichiometry, ~33.3 wt% Cu). The two quantities are routinely conflated because they occur at the same temperature.

**Corrected statement.** "...the terminal eutectic that forms when C_L reaches the eutectic liquid composition (~33 wt% Cu at 548 °C for Al–Cu; note 5.65 wt% is the maximum Cu solubility in solid α-Al at the same temperature, a different quantity)."

**Evidence.** Standard Al–Cu phase diagram (Massalski, *Binary Alloy Phase Diagrams*, ASM; cited as [B37]). **Unaffected:** the Scheil arithmetic itself (C_L = C₀·f_L^(k−1) = 7.1 wt% at f_L = 0.5 for C₀ = 4 wt%, k = 0.17) was independently re-derived and is correct — the worked example still demonstrates microsegregation toward the eutectic; only the quoted eutectic composition was wrong. **Severity resolved: MODERATE.**

### ERR-02 (audit B1 / errata E2 — MODERATE): radius-ratio formula in Inst-04 §6.1.2

**Affected:** `PHYS-D28-Inst-04.md`, §6.1.2, paragraph introducing the critical radius ratios.

**Original claim (verbatim).** "r₊/r₋ = 1 / [2 sin(π/N)] − 1 ... equivalently r₊/r₋ = (1 − sin(π/N))/sin(π/N)"

**What was wrong.** Two independent defects. (i) The two forms are **not equivalent**: for N = 4 they give 1/(2 sin 45°) − 1 = 0.7071 − 1 = **−0.293** (a negative, physically meaningless radius ratio) versus (1 − sin 45°)/sin 45° = **+0.414**. They cannot both be correct. (ii) The second (planar-ring) form yields critical values N=3→0.155, N=4→0.414, N=6→1.00, N=8→2.41 that **do not reproduce the tabulated polyhedral critical values** (0.225 for CN3/CN4, 0.414 for CN4/CN6, 0.732 for CN6/CN8, 1.000 for CN8/CN12), because the true geometries are the tetrahedron, octahedron, and cube — three-dimensional polyhedra in which anion–anion contacts involve edges/faces, not a planar ring.

**Corrected statement.** The displayed formulas should be **removed**. The correct statement is: the critical radius ratios tabulated in §6.1.2 follow from exact polyhedral geometry — for each coordination polyhedron (triangle N=3, tetrahedron N=4, octahedron N=6, cube N=8, cuboctahedron N=12), the limiting ratio is the value at which the central cation simultaneously touches the N surrounding anions and the anions touch each other along the polyhedron's edges; the standard results are r₊/r₋ = 0.155 (N=3), 0.225 (N=4), 0.414 (N=6), 0.732 (N=8), 1.000 (N=12). For example, the octahedral value r₊/r₋ = √2 − 1 ≈ 0.414 follows from the cation touching six anions at octahedron vertices while anion–anion edge contact is maintained. The planar-ring formula is a different (incorrect-for-this-table) construction and should not be presented as equivalent.

**Evidence.** Direct substitution check (N = 4 counterexample above); standard radius-ratio tables (Shannon radii context, [B28] as cited; e.g., any solid-state chemistry text). The tabulated values themselves are the correct standard results and are **retained**. The MgO worked example (r₊/r₋ = 0.514 → octahedral → rocksalt) is unaffected and remains correct. **Severity resolved: MODERATE.**

### ERR-03 (audit A2 / errata E3 — MODERATE): LiCoO₂ capacity derivation in Inst-07 §9.2

**Affected:** `PHYS-D28-Inst-07.md`, §9.2, "Worked example — specific capacity of LiCoO₂"; echoed in `00_metadata.json` equations entry; cross-referenced in `PHYS-D28-Inst-08.md` §13.12.

**Original claim (verbatim).** "Q = 96,485 C/mol / (3.6 × 0.097871 kg/mol) = 96,485 / 0.351936 ≈ **274 Ah/kg**" followed by "Unit check: C/mol ÷ kg/mol = C/kg; dividing by 3.6 converts C/kg to Ah/kg (since 1 Ah = 3600 C)."

**What was wrong.** The displayed arithmetic is dimensionally muddled. 96,485/0.351936 ≈ 2.74×10⁵, which equals 274 Ah/kg only after an unstated ÷1000. Moreover "dividing by 3.6 converts C/kg to Ah/kg" is wrong: 1 Ah = 3600 C, so C→Ah requires ÷3600, not ÷3.6. The formula Q = F/(3.6·M) is the standard one **only when M is in g/mol and Q is wanted in mAh/g** — the unit bookkeeping in the installment mixed kg/mol with Ah/kg.

**Corrected statement.** With M = 97.871 **g/mol** (IUPAC weights; [B46]):

  Q[mAh/g] = F[C/mol] / (3.6 × M[g/mol]) = 96,485 / (3.6 × 97.871) = 96,485 / 352.336 ≈ **273.9 mAh/g ≈ 273.9 Ah/kg**

(equivalently, with M in kg/mol: Q[Ah/kg] = F/(3600 × M[kg/mol]) = 96,485/(3600 × 0.097871) ≈ 273.9 Ah/kg). The numerical answer (~274 Ah/kg ≈ 274 mAh/g) was correct; only the derivation as printed was wrong. The `00_metadata.json` equations entry has been corrected to this form; §13.12's pointer text ("Q = F/(3.6M)") should be read with M in g/mol per this erratum.

**Evidence.** Standard battery-capacity formula (e.g., any electrochemistry reference); CODATA F = 96,485.33212 C/mol exact per mole of electrons ([B45]). **Severity resolved: MODERATE.**

### ERR-04 (audit A3 / errata E4 — MODERATE): TBC heat-flux MW conversion in Inst-07 §9.6

**Affected:** `PHYS-D28-Inst-07.md`, §9.6 ("Worked example — heat flux through a TBC").

**Original claim (verbatim).** "q = 1.5 W/m·K × 1,000 K / 3.0×10⁻⁴ m ≈ **5.0×10⁶ W/m²** = 0.5 MW/m²."

**What was wrong.** 5.0×10⁶ W/m² = **5.0 MW/m²**, not 0.5 MW/m² — a factor-of-10 error in the unit conversion only. The W/m² value itself is correct and matches the §9.6 header summary ("~5.0 MW/m²") and `00_metadata.json` ("~5.0 MW/m²").

**Corrected statement.** "...≈ **5.0×10⁶ W/m²** = **5.0 MW/m²** (since 1 MW/m² = 10⁶ W/m²)."

**Evidence.** Direct unit conversion; audit re-derivation confirmed the W/m² result. **Severity resolved: MODERATE.**

### ERR-05 (audit A4 / errata E5 — MINOR): Hall–Petch extrapolation arithmetic in Inst-02

**Affected:** `PHYS-D28-Inst-02.md`, Hall–Petch worked example (§3.14-area worked example; prose near "at d = 20 nm the formula would predict").

**Original claim (verbatim).** "at d = 20 nm the formula would predict σ_y ≈ 70 + 0.71×(1/√(2×10⁻⁸)) = 70 + 0.71×7071 = 7090 MPa — physically unrealistic, signaling the approach of the inverse regime."

**What was wrong.** Arithmetic slip: 0.71 × 7071 ≈ 5,020 MPa, so σ_y ≈ 70 + 5,020 = **5,090 MPa**, not 7,090 MPa. (The intermediate d^(−1/2) = 7071 m^(−1/2) is correct.)

**Corrected statement.** "...σ_y ≈ 70 + 0.71×7071 ≈ 70 + 5,020 = **5,090 MPa** — still physically unrealistic as a yield stress, signaling the approach of the inverse regime."

**Evidence.** Direct recomputation; the qualitative conclusion (formula fails near the breakdown regime, ~10–20 nm) is unchanged. **Severity resolved: MINOR.**

### ERR-06 (audit B3 / errata E6 — MINOR): E13 concentration exponent in Inst-08 §13.2

**Affected:** `PHYS-D28-Inst-08.md`, §13.2 equation index, entry E13.

**Original claim (verbatim, index).** "| E13 | Solid-solution strengthening | Δτ ∝ c^{2/3} (Fleischer/Labusch) | §5.8 |"

**What was wrong.** The index conflates two relations. The governing text (§5.8 of Inst-03) states Δσ ≈ M·k·c^(1/2) for Fleischer **weak** obstacles and a different, unspecified concentration function for Labusch **strong** obstacles. Fleischer's weak-obstacle result carries a c^{1/2}-like dependence; the Labusch strong-obstacle treatment gives a different concentration dependence — c^{2/3} is not the Fleischer/Labusch joint result.

**Corrected statement (index entry should read).** "| E13 | Solid-solution strengthening | Δσ ≈ M·k·c^{1/2} (Fleischer, weak obstacles); Labusch strong-obstacle form differs — see §5.8 | §5.8 |"

**Evidence.** Inst-03 §5.8 prose (verbatim formulas quoted above); Fleischer 1963 / Labusch 1970 treatments as summarized there [Level C; semi-empirical]. **Severity resolved: MINOR.**

### ERR-07 (audit B4 — MINOR): phantom-network modulus symbol ν_e in Inst-08 §13.2 E25 vs Inst-04 §6.7.3 / Inst-06 §7.8.4

**Affected:** `PHYS-D28-Inst-08.md` §13.2 entry E25; `PHYS-D28-Inst-04.md` §6.7.3; `PHYS-D28-Inst-06.md` §7.8.4.

**Original claim.** Three renderings coexist: G = (1 − 2/f)νk_BT (§6.7.3, correct phantom-network form), G = ν_e k_BT with ν_e = "effective network chain density" (§7.8.4), and E25 "G = ν_e k_BT" (§13.2). Not contradictory, but ν_e is used for two slightly different quantities.

**Corrected statement / clarifying note.** The three forms are consistent once definitions are aligned: in §6.7.3, ν is the total chain density and (1 − 2/f) is the phantom-network front factor (f = junction functionality); in §7.8.4 and E25, ν_e is the *elastically effective* chain density, i.e., ν_e ≡ (1 − 2/f)ν for a perfect phantom network, so G = ν_e k_BT is the same equation with the front factor absorbed into the definition of ν_e. Readers should treat ν_e (effective) and (1 − 2/f)ν (total × front factor) as interchangeable only under the perfect-phantom assumption; real networks add trapped-entanglement corrections (Level B). No numerical results are affected.

**Evidence.** Phantom-network theory (James & Guth; Flory); the worked example in §6.7.3 (E ≈ 0.7 MPa for the stated network) is unaffected. **Severity resolved: MINOR.**

### ERR-08 (audit B5 — MINOR/INFO): shear-lag E40 form in Inst-08 §13.2

**Affected:** `PHYS-D28-Inst-08.md`, §13.2 entry E40 ("σ_f(x) ≈ σ_f[1 − exp(−x/δ)] form").

**Disposition.** Recorded for completeness per audit: the exponential build-up is a plausible schematic "form," not the standard shear-lag solution (which is normally expressed via cosh/sinh for finite-length fibers or with additional terms). The index entry already hedges with "form." **Recommended reading:** treat σ_f(x) = σ_f[1 − exp(−x/δ)] as an order-of-magnitude illustration of load-transfer length δ; quantitative use requires the full shear-lag ODE solution. No correction to numbers; flagged so downstream users do not cite it as exact. **Severity: MINOR (flag only).**

### ERR-09 (audit A6 / errata E7 — MINOR): Kirkendall citation year in Inst-06 §7.11.2

**Affected:** `PHYS-D28-Inst-06.md`, §7.11.2.

**Original claim (verbatim).** "...first demonstrated in Cu–Zn brass couples by Smigelskas and Kirkendall (1946)..."

**Correction.** The canonical publication is Smigelskas & Kirkendall, *Trans. AIME* **171** (1947) 130–142. 1946 is the approximate experimental date; the citable year is **1947**.

**Corrected statement.** "...by Smigelskas and Kirkendall (1947; *Trans. AIME* 171, 130–142)..."

**Evidence.** Standard citation; the effect's physics description (marker velocity v = (D_A − D_B)·dc_A/dx/c₀) is unaffected. **Severity resolved: MINOR.**

### ERR-10 (audit A5 / errata E8 — MINOR): wootz/Damascus dating inconsistency

**Affected:** `PHYS-D28-Inst-01.md` Part 2 §2.1 (note: the audit cited "Inst-02 §2.1"; the Part-2 §2.1 prose physically resides in Inst-01, lines ~444–456) versus `PHYS-D28-Inst-08.md` §13.8 timeline.

**Original claims.** Inst-01 §2.1: wootz ingots "produced in India and Sri Lanka (by ~300 BCE, possibly earlier; *Level B*)". Inst-08 §13.8 timeline: "**~1200 BCE:** Damascus/wootz steel (lost technology, §2.1)."

**What was wrong.** The two statements date different objects. Wootz **ingots** (crucible steel produced in India/Sri Lanka) date to ~300 BCE or earlier. **Damascus swords** are medieval blades (roughly 3rd–18th century CE) forged from wootz or pattern-welded steel. The ~1200 BCE date conflates the two and is roughly a millennium too early for wootz itself (it coincides with the Late Bronze Age collapse discussed elsewhere in §2.1 — a different event).

**Corrected statement (timeline entry should read).** "- **~300 BCE (possibly earlier):** wootz steel ingots, India/Sri Lanka (lost technology; §2.1). Damascus swords are medieval fabrications from wootz or pattern-welded steel (see §2.1 distinction)."

**Evidence.** Inst-01 §2.1's own text ("by ~300 BCE, possibly earlier", "Level B"); standard histories of wootz/Damascus steel. The Inst-01 prose is correct and needs no change; only the Part-13 timeline compressed it incorrectly. **Severity resolved: MINOR.**

### ERR-11 (audit — / errata E11 — MINOR): Inst-05 word-count placeholders

**Affected:** `PHYS-D28-Inst-05.md`, header field "ACTUAL WORD COUNT" (line ~14) and footer field "APPROXIMATE WORD COUNT" (line ~755).

**What was wrong.** Both fields contained the literal string `WORDCOUNT_PLACEHOLDER` instead of a verified count.

**Correction applied.** Both fields now read **6,197 words** — the value verified by `wc -w` in the 2026-11-24 audit and recorded in `00_metadata.json` (`word_count_verified`). This is the only installment file touched by this errata; it is a metadata-field fix, not a prose edit, and is recorded here per S4.

**Note (related, unflagged by audit).** Header word-count fields elsewhere are stale relative to `wc -w`: Inst-07 header says 7,600 vs verified 7,151; Inst-08 header says ~7,500 vs verified 9,925. These were not in the audit's errata list; readers should rely on `00_metadata.json` `word_count_verified` as authoritative. **Severity resolved: MINOR.**

### ERR-12 (audit B2 / errata E12 — MINOR): phase-rule parenthetical in Inst-03 §4.3.2

**Affected:** `PHYS-D28-Inst-03.md`, §4.3.2.

**Original claim (verbatim).** "...gives F = C − P + 2 at variable T, P; at fixed T (or in condensed systems where pressure effects are negligible) F = C − P + 1."

**What was wrong.** The parenthetical conflates two different reductions. "At fixed T" and "pressure effects negligible" are different conditions: fixing T alone gives F = C − P; fixing P alone (the condensed-phase convention) gives F = C − P + 1; fixing both gives F = C − P.

**Corrected statement.** "...gives F = C − P + 2 at variable T and P; F = C − P + 1 at variable T with P fixed (the condensed-phase convention used throughout this treatise); and F = C − P when both T and P are fixed."

**Evidence.** Gibbs phase-rule counting (B01); all applications in §5.2 use the fixed-P convention and are correct as written. **Severity resolved: MINOR.**

### ERR-13 (audit A9 — MINOR): uncited databases in Inst-08 §13.10

**Affected:** `PHYS-D28-Inst-08.md`, §13.10 databases table.

**Original state.** SpringerMaterials and ASM International are listed with citation key "—" while every other database carries a `[Bn]` key. The audit judged this acceptable for institutions but inconsistent with corpus citation convention.

**Disposition.** Recorded; no factual error. If strict convention compliance is desired, add institutional-citation keys (e.g., "SpringerMaterials, Springer Nature; ASM International, Materials Park, OH") as a `[Bn]`-style reference in a future bibliography erratum (cf. ERR-14). **Severity: MINOR (consistency note only).**

### ERR-14 (audit A7 / errata E13 — MINOR→OPTIONAL applied as correction note): "~10²⁰ compositions" estimate

**Affected:** `PHYS-D28-Inst-01.md` §1.5 ("~10²⁰ possible equiatomic compositions on a 1 at.% grid"); `PHYS-D28-Inst-02.md` §2.10.1 ("estimated at ~10²⁰ compositions for a 5-component system on a 1 at.% grid [B13; *Level A* for the combinatorial estimate]").

**What was wrong.** For a 5-component system at 1 at.% resolution, the number of distinct compositions is C(104,4) ≈ **4.6×10⁶** (compositions of 100 units into 5 parts). At 0.1 at.% resolution it is C(1004,4) ≈ 4×10¹⁰. 10²⁰ is not derivable at either resolution and is unsupported by [B13] (Yeh et al. 2004, which does not contain this estimate). The "Level A" flag on the Inst-02 instance is also too strong — the estimate was Level C at best.

**Corrected statement.** The design-space claim survives; only the number was wrong. Corrected: "for a five-component alloy there are ~4.6×10⁶ distinct equiatomic-grid compositions at 1 at.% resolution (and ~4×10¹⁰ at 0.1 at.%), before considering heat treatments, thermomechanical processing, and microstructural variants — still an astronomical combinatorial space that trial-and-error alone cannot saturate." Alternatively soften to "astronomical" without a number.

**Evidence.** Stars-and-bars count C(n+k−1, k−1); audit derivation. The qualitative argument (inverse design cannot be solved by enumeration) is unchanged. **Severity resolved: MINOR.**

### ERR-15 (audit — / errata E9 — MINOR): diamond-cubic row in Inst-08 §13.6

**Affected:** `PHYS-D28-Inst-08.md`, §13.6 crystal-structure quick table.

**Original claim (verbatim row).** "| Diamond cubic | C | cubic, a≈3.567 Å | 4 | Si, Ge, diamond | §3.3 |"

**What was wrong.** Ambiguous row: a ≈ 3.567 Å is the lattice parameter of **carbon** (diamond); Si and Ge have a ≈ 5.431 Å and 5.658 Å respectively. The row conflates the prototype's parameter with its examples.

**Corrected row.** "| Diamond cubic | C | cubic, a≈3.567 Å (C); Si a≈5.431 Å; Ge a≈5.658 Å | 4 | diamond (C), Si, Ge | §3.3 |"

**Evidence.** Standard lattice parameters (CODATA/IUPAC-consistent; Level B values). **Severity resolved: MINOR.**

### ERR-16 (audit E10 — MINOR, flagged for verification): Takeuchi–Inoue λ parameter attribution

**Affected:** `PHYS-D28-Inst-07.md` §10.3 ("the λ-parameter λ = D_T/(u·ΔT) comparing thermal and solute diffusion coefficients"); `PHYS-D28-Inst-08.md` §13.2 entry E39 ("λ = D_T/(uΔT); δ; ΔH_mix; Ω = T_mΔS_mix/ΔH_mix"); echoed in `00_metadata.json` equations entry.

**What was flagged.** The canonical Takeuchi–Inoue glass-forming criteria (B39; Mater. Trans. 46, 2005) are the **atomic-size difference δ (or Δr/r), the mixing enthalpy ΔH_mix, and the mixing-entropy parameter (ΔS_mix or Ω = T_mΔS_mix/ΔH_mix)** — three composition-based screens. The expression λ = D_T/(u·ΔT) is a kinetic ratio (diffusivity vs interface-velocity × undercooling) that does not appear in the standard T–I criterion set; its attribution to Takeuchi–Inoue is **unverified** and possibly misattributed (it resembles kinetic parameters from solidification theory rather than the T–I screens).

**Disposition.** Treat λ = D_T/(u·ΔT) as **Level D pending verification against B39**; where cited as a "Takeuchi–Inoue parameter" (Inst-07 §10.3, Inst-08 E39, metadata), readers should substitute the verified criteria: δ = atomic-size difference, ΔH_mix < 0, ΔS_mix large / Ω criterion. The surrounding physics statements (T_rg = T_g/T_m as a glass-forming criterion) are correct and unaffected. **Action for next revision:** check B39 directly; if λ is confirmed absent from T–I, strike it from E39 and the metadata equation entry. **Severity: MINOR (attribution flag).**

### ERR-17 (audit E14 — OPTIONAL, recorded as recommendation): bibliography additions

**Disposition.** The audit recommends adding 2–4 keys: a phase-field/kinetic-theory text (e.g., Provatas & Elder, *Phase-Field Methods in Materials Science and Engineering*), an MLIP review (beyond the database keys B42–B44), and a dedicated thermoelectrics review (beyond Green et al. 2014 [B40]). Not applied in this errata — would require new B54+ entries in `plan/BIBLIOGRAPHY.md` and Part-15 consolidation. Recorded so it is not lost. **Severity: OPTIONAL.**

### ERR-18 (audit E15 — OPTIONAL, recorded as recommendation): expansion installments

**Disposition.** The audit recommends (non-blocking) expansion errata installments for **Part 3** (terminology backbone, thinnest relative to its 8,500-word allocation) and **Part 8** (characterization depth, safety-critical for downstream corpus use). Not commissioned here; recorded per `plan/TOC_AND_ALLOCATION.md` ACTUAL MAPPING note. **Severity: OPTIONAL.**

---

## 3. Audit items requiring no correction (recorded for completeness)

| Audit item | Verdict |
|------------|---------|
| A10 — historical/scientific spot checks (Fe–C diagram values, Hume-Rothery e/a, IUCr 1992, Nobel years, process history, zirconia ~4% expansion, LiCoO₂ molar mass, PZT d₃₃, Terfenol-D, Al 6061-T6, Ti-6Al-4V) | PASSED — no action |
| B6 — Flory exponents (⟨R²⟩ ~ N^{6/5}, ν = 3/5 good solvent; melt ν = 1/2; reptation D ~ N⁻², τ ~ N³) | PASSED — no action |
| B7 — HEA ΔS_conf = R ln 5 = 13.38 J/mol·K for equiatomic 5-component | PASSED — no action |
| All 12 other worked examples in audit Section B table (Cu density, Bragg, Scheil, C-in-γ-Fe diffusion, MgO radius-ratio result, phantom-network modulus, Schmid factor, Larson–Miller, critical fiber length, Faraday corrosion, Hall–Petch Part-13) | VERIFIED CORRECT — no action |
| Theory-vs-observation check (audit Section A) | No confusions found |
| Citation-key check: all `[Bn]` keys resolve to `plan/BIBLIOGRAPHY.md` (B01–B53) | PASSED — no fabricated citations |

## 4. Status after this errata

All four MODERATE items (E1–E4) and all applicable MINOR items (E5–E12, plus A9/B4/B5 findings) are dispositioned above. E13 (10²⁰ estimate) is applied as a correction note (ERR-14). E14–E15 are OPTIONAL recommendations recorded, not executed. Per the audit's recommended path (issue errata covering E1–E12 → then set status), the treatise status moves from `audited_with_flags` to **errata applied, ready for re-audit**; promotion to `complete_audited` awaits the Stage-9 re-audit per `standards/AUDIT_PROMPT.md`.

## 5. Session continuity record

- **2026-11-24:** ERRATA-01 created covering audit `PHYS-D28_AUDIT.md` findings E1–E15 and MINOR items A4–A9, B1–B5. No installment prose rewritten except the Inst-05 header/footer word-count placeholder (metadata field, ERR-11). `00_metadata.json` updated: errata reference added, LiCoO₂ equation entry corrected (ERR-03), status set to errata-applied pending re-audit. Outstanding: optional Part-3/Part-8 expansion installments (ERR-18), bibliography additions (ERR-17), λ-attribution verification against B39 (ERR-16), re-audit.
