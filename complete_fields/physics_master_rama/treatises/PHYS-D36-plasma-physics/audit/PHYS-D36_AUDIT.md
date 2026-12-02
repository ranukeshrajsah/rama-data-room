---
title: "PHYS-D36 PLASMA PHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/audit/PHYS-D36_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (Stage 4 / S4)"
scope_reviewed: "`installments/PHYS-D36-Inst-01.md` … `Inst-10.md` (all 10 files, 74,742 words), `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, `00_metadata.json`, `MASTER_DIRECTIVE.md`, `BLUEPRINT.md`, `standards/STANDARDS_ADDENDUM.md`."
method: "full structural coverage check against the 15-part/348-leaf TOC; exhaustive `[D36-Bnn]` citation extraction and cross-check against `plan/BIBLIOGRAPHY.md`; line-by-line verification of every worked numerical example (Inst-01 §1.1.5, Inst-02 §3.4.6, Inst-03 §4.5.6, Inst-04 §5.7, Inst-05 §6.6, Inst-06 §7.5, Inst-07 closure example, Inst-08 probe example, Inst-09 Hall-reconnection example, Inst-10 §12.1 gyro-Bohm estimate); spot verification of governing-equation statements, constants tables, and h"
---
# PHYS-D36 PLASMA PHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (Stage 4 / S4)
**Scope reviewed:** `installments/PHYS-D36-Inst-01.md` … `Inst-10.md` (all 10 files, 74,742 words), `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, `00_metadata.json`, `MASTER_DIRECTIVE.md`, `BLUEPRINT.md`, `standards/STANDARDS_ADDENDUM.md`.
**Method:** full structural coverage check against the 15-part/348-leaf TOC; exhaustive `[D36-Bnn]` citation extraction and cross-check against `plan/BIBLIOGRAPHY.md`; line-by-line verification of every worked numerical example (Inst-01 §1.1.5, Inst-02 §3.4.6, Inst-03 §4.5.6, Inst-04 §5.7, Inst-05 §6.6, Inst-06 §7.5, Inst-07 closure example, Inst-08 probe example, Inst-09 Hall-reconnection example, Inst-10 §12.1 gyro-Bohm estimate); spot verification of governing-equation statements, constants tables, and historical claims.

---

## A. Scientific accuracy report

The treatise is scientifically sound at the level of physics: the model hierarchy, ordering parameters, mode taxonomy, confinement phenomenology, fusion/ICF criteria, and space-plasma material are all correctly presented, and evidence levels (A–E) are applied consistently and honestly. No fabricated sources were found. All findings below are numerical/formula-level defects concentrated in worked examples, one equation block, and one constants table — none invalidates the treatise's conclusions.

**A-1 (MAJOR). Inst-05 §6.6 worked example — magnetotail Sweet–Parker/Hall reconnection.**
- Problem: with B₀ = 30 nT, n = 5×10⁵ m⁻³ the text computes v_A = **2.9×10⁵ m/s**; the correct value is v_A = 30×10⁻⁹/√(μ₀·5×10⁵·1.67×10⁻⁷...) = **9.3×10⁵ m/s ≈ 930 km/s** (the stated arithmetic, √(1.05×10⁻²⁴) ≈ 3.24×10⁻¹⁴, actually yields ~9.3×10⁵; the quoted 2.9×10⁵ corresponds to ~B = 10 nT at this density — the plasma-sheet parameters used in the parenthetical). The error propagates: S should be ~3×10¹⁵ (not 9.7×10¹⁴), the Sweet–Parker rate ~6×10⁻⁸ (not 1.0×10⁻⁷), the Sweet–Parker reconnection time ~4×10⁵ yr (not ~1.4×10⁵ yr), and the Hall reconnection time ~23 min (not 75 min).
- Scientific significance: the worked example's entire point is the *quantitative* failure of Sweet–Parker; the qualitative conclusion is unchanged (rate still ~7 orders below observed; Hall still ~tens of minutes), but every number in the calculation is wrong and inconsistent with the treatise's own Inst-09 example, which for similar magnetotail parameters yields v_A = 1380 km/s.
- Severity: **MAJOR**.
- Recommended correction: recompute Steps 1–4 with v_A ≈ 9.3×10⁵ m/s (lobe values) or switch parameters to a self-consistent plasma-sheet set; update S, both rates, both timescales, and the d_i value.
- Verification source needed: NRL Plasma Formulary (B71) scaling v_A = 2.18×10¹¹ B[G]/√n[cm⁻³] cm/s; MMS/Geotail magnetotail parameter surveys (B31/B43).

- **A-1b (MODERATE).** Same section: d_i = c/ω_pi stated as **4.8×10⁵ m** for n = 5×10⁵ m⁻³; correct value is ≈ 3.2×10⁵ m (ω_pi ≈ 9.3×10² rad/s). The parenthetical plasma-sheet check (B ~ 10 nT, n ~ 1 cm⁻³ → "v_A ~ 100 km/s") is also low by ~2× (correct ≈ 218 km/s).

**A-2 (MAJOR). Inst-06 §7.5 worked example — Troyon β-limit check.**
- Problem: the text defines **β_N = β_t·a/B_T** and computes 0.029×2.0/5.3 ≈ 0.011. The Troyon normalized beta is β_N = β_t[%]·a·B_T/I_p (β as a percentage, I_p in MA) = 2.9×2.0×5.3/15 ≈ **2.0**, or in fraction form β_N = β_t·a·B_T/I_p·(1/0.01) — the written formula omits B_T's correct placement and I_p entirely. The accompanying unit-check line ("dimensionless·m/T = dimensionless … β_t in %") is dimensionally wrong (m/T is not dimensionless) and the subsequent claim that "ITER operates at β_N ~ 2–3%" conflates β_N (~2–3, dimensionless) with percent.
- Scientific significance: the conclusion ("comfortably below the Troyon limit ~3.5") happens to be right for the wrong reasons; the displayed formula and arithmetic are incorrect and would mislead a reader implementing the check. Note Part 13.6's dimensionless-parameter catalog gives the *correct* definition (β_N = β_t/(I_p/aB_T)) — the two are inconsistent with each other.
- Severity: **MAJOR**.
- Recommended correction: replace with β_N = β_t[%]·a·B_T/I_p ≈ 2.0; fix the unit check and the "2–3%" phrasing.
- Verification source needed: Troyon et al. 1984 (B81); Freidberg/Wesson (B46/B48).

**A-3 (MAJOR). Inst-04 §5.3.3 — cold-plasma dielectric tensor / Appleton–Hartree block.**
- Problem: the Stix-parameter relations as printed are incorrect: `u` is defined as ω_ce/ω (the Stix convention is u² = ω_pe²/ω²-type plasma-frequency parameter), `P = S − u²` does not reproduce the parallel dielectric element, and `N² = P²/(S − u²)` is not the Appleton–Hartree dispersion relation for arbitrary θ (the correct quartic is N⁴ − N²[S sin²θ + P(1+cos²θ)] + PS = 0, equivalently the tan²θ form). As written, the block mixes incompatible definitions and would not yield R/L cutoffs or the correct parallel/perpendicular limits.
- Scientific significance: this is the only place the magnetized-plasma wave-propagation law is stated; readers cannot recover the correct Appleton–Hartree equation or the accessibility structure of §5.3.5 from it.
- Severity: **MAJOR** (misrepresented governing equation).
- Recommended correction: restate with standard Stix definitions (R, L, S, D, P; u² = Σ ω_ps²/ω²; N² = RL/S at θ = 0/π etc.) or replace with the Appleton–Hartree quartic; verify against Stix (B50).
- Verification source needed: Stix *Waves in Plasmas* (B50) §1; Gurnett & Bhattacharjee (B41).

**A-4 (MAJOR). Inst-10 §13.4 constants table — Alfvén-speed engineering formula.**
- Problem: `v_A = 2.18×10¹⁶ B[G]/√(n_i[cm⁻³]A) cm/s`. The correct coefficient is ≈ **2.18×10¹¹** (for B in gauss, n in cm⁻³, result in cm/s): for B = 1 G, n = 1 cm⁻³ the tabulated formula returns ~2×10¹⁴ m/s, violating causality; the correct value is ~2.2×10⁹ m/s. The error is a factor 10⁵.
- Scientific significance: this is the treatise's quick-reference constants table (cross-referenced by Part 13 and the NRL-Formulary-style usage in Part 1); a wrong formula by five orders of magnitude is a real defect in the technical archive, even though the same quantity is computed correctly in every worked example.
- Severity: **MAJOR** (incorrect reference formula) — arguably MODERATE since confined to one table cell; classified MAJOR because the table is the archival authority.
- Recommended correction: change coefficient to 2.18×10¹¹ (or restate in SI: v_A[m/s] ≈ 2.18×10⁶ B[T]/√(n[m⁻³]·A·1.67×10⁻²⁷... ) and re-derive; verify against B71.
- Verification source needed: NRL Plasma Formulary (B71) Alfvén-speed entry.

**A-5 (MODERATE). Inconsistent ion-sound-speed definition.**
- Inst-02 §3.4.2 and Inst-06 §7.5 use c_s = √(k_B(T_e+T_i)/m_i); Inst-04 §5.3.4 uses c_s = √((k_BT_e + 3k_BT_i)/m_i). Both are defensible (the latter is the adiabatic-ion form); the treatise never flags the convention difference, and §5.7's numerical example (which follows the first form) would differ by √(ratio) at T_e ~ T_i.
- Severity: **MODERATE**. Recommended correction: adopt one definition, state the assumption, and note the alternative.

**A-6 (MODERATE). Substorm-model attributions conflict with the treatise's own bibliography audit.**
- Inst-05 §6.5.4 attributes onset models to "Nagy (1971)", "Lui (1996)", "Baker (1996)". `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` explicitly ruled the "Nagy 1971" and "Lui 1996" citations **unverified — do not cite**, noting Lui's canonical synthesis is 1991 (added as B91) and Baker's NENL review is B92. The installment cites only textbooks B43/B64 for these attributions and keeps the unverified dates.
- Severity: **MODERATE** (historical-attribution accuracy). Recommended correction: cite B91 (Lui 1991) and B92 (Baker 1996); drop or hedge the Nagy 1971 attribution per the gap audit.

**A-7 (MODERATE). Bennett pinch relation given with two different constants.**
- Inst-01 §2.2.3 writes μ₀I²/(8π²a²) ≈ 2nk_B(T_e+T_i) (order-unity factors acknowledged); Inst-05 §6.4.4 writes "I² = 8πNk_BT/μ₀". Substituting N = πa²n into the Inst-01 form gives I² = 16πNk_BT/μ₀ — a factor ~2 discrepancy that is not flagged. Both are "Bennett relation" presentations; a reader cannot tell which constant is intended.
- Severity: **MODERATE** (internal inconsistency). Recommended correction: state one SI form (e.g., I² = (8π/μ₀)·... with explicit geometric/profile factor) and note the factor-of-order-unity convention dependence in both places.

**A-8 (MINOR). Inst-03 §4.5.6 group velocity.** v_g quoted ≈ 1.7×10⁷ m/s; correct evaluation of v_g = 3ω_pe²λ_D²k/ω at kλ_D = 1 gives ≈ 3.5×10⁷ m/s (factor ~2 low). Qualitative point (v_g < v_ph, dispersive packet) unaffected.

**A-9 (MINOR). Ion-gyroradius convention drift.** Inst-02 §3.4.6 reports ρ_i ≈ 2.6 mm (v_ti = √(k_BT/m_i) convention); Inst-04 §5.3.2 and Inst-06 §7.5 report ρ_i ≈ 3.7 mm (v_th = √(2k_BT/m_i)). Both correct under their conventions but never reconciled; the ε-ordering discussion uses each interchangeably.

**A-10 (MINOR). Part 15 §15.5 citation-status summary is internally inconsistent.** It claims 93 cited keys "all except B40, B49, B68, B73, B75" and lists B73 as named-but-uncited "not bracketed". Actual count is **94**: B73 *is* bracketed-cited at Inst-10 §12.1 (`src: [D36-B73], [D36-B96]`). The uncited set is {B40, B49, B68, B75}.

**A-11 (MINOR). Inst-08 probe worked example realism.** I_es = 0.60 A through a 5 mm × 1 mm probe is physically unrealistic (probe currents are typically mA; 0.6 A would destroy the tip/heating-wise impossible in the stated 20 eV plasma); the resulting n_e = 3.2×10¹⁷ m⁻³ is then described as a typical "edge/SOL density", which is on the low side for tokamak SOLs (~10¹⁸–10¹⁹ m⁻³). The arithmetic itself is correct and all unit checks pass; the example is internally consistent but not experimentally plausible. Consider rescaling to I_es ~ mA (n_e ~ 10¹⁸–10¹⁹ m⁻³) or flagging the idealization.

**A-12 (MINOR). Inst-09 conclusion magnitude.** "~10⁷ over Sweet–Parker" — the computed ratio 0.072/2.4×10⁻⁸ ≈ 3×10⁶; order-of-magnitude claim mildly overstated (still ~10⁷ vs geometric estimate is defensible reading, but the SP comparison is ~3×10⁶).

**A-13 (MINOR). Cross-reference notation.** Inst-05 §6.2.3 cites energetic-particle acceleration to "(§18, §43)" — ambiguous section notation; should read (D18, D43) per corpus ID convention.

**A-14 (MINOR). NIF yield phrasing.** Inst-04 §5.5.4 says NIF "target gain ~1.5–1.9 … with yields approaching the ~5 MJ scale" and Part 2/13 state ~3.15 MJ for the Dec-2022 shot and "several megajoules" for later shots. The 3.15 MJ figure for the ignition shot is correct; later-campaign yields (through the 2026 cutoff) should carry the specific-shot citation or a range hedge — currently asserted without a key for the upper end.

## B. Mathematical integrity report

- **Verified correct:** Bohm–Gross/Langmuir dispersion derivation and worked example (Inst-03 §4.5.6, aside from the v_g slip A-8); guiding-center drift worked example (Inst-04 §5.7 — v_th, Ω_i, ρ_i, v_∇B = v_c ≈ 0.33 km/s, v_E = 0.33 m/s, ε ≈ 1.2×10⁻³ all verified); Debye/plasma-frequency unit checks (Inst-01 §1.1.5 — λ_D ≈ 23.5 µm tokamak core, ≈ 9.8 m solar wind, f_pe ≈ 90 GHz / 20 kHz, Λ ≈ 10⁶ all verified); JET-scale parameter set (Inst-02 §3.4.6 — ρ_i, d_i, v_A, c_s, β ≈ 1.3%, f_pe ≈ 64 GHz verified); ITER Lawson worked example (Inst-07 — triple product 3.7×10²¹ keV·s·m⁻³, P_fus ≈ 650 MW flat-profile estimate, P_α fraction 3.5/17.6, Q = 10, engineering gain ~1.1 — arithmetic verified); Langmuir-probe worked example (Inst-08 — T_e = 20 eV, v̄_e, n_e = 3.19×10¹⁷ m⁻³, I_is ≈ 21 mA, V_f ≈ −57 V, λ_D ≈ 59 µm — all arithmetic verified); Hall-reconnection worked example (Inst-09 — d_i = 719 km, d_e = 16.8 km, v_A = 1380 km/s, S = 1.7×10¹⁵, SP rate 2.4×10⁻⁸, Hall rate 0.072 — all arithmetic verified); gyro-Bohm estimate (Inst-10 §12.1 — c_s, Ω_i, ρ_s, χ ≈ 5.1 m²/s verified).
- **Errors found:** A-1/A-1b (Inst-05 §6.6: v_A ~3× low, d_i ~1.5× high, propagating S/rates/times), A-2 (Inst-06 §7.5: Troyon β_N formula), A-3 (Inst-04 §5.3.3: Stix/Appleton–Hartree block), A-4 (Inst-10 §13.4: v_A formula coefficient), A-8 (Inst-03: v_g factor 2).
- **Dimensional consistency:** all worked examples carry explicit unit checks; the only dimensional failure is the β_N unit-check in A-2 (m/T claimed dimensionless) and the §13.4 v_A formula in A-4 (which cannot even produce the right units in practice).
- **Derivation validity:** the order-unity caveats (Bennett constant, Braginskii ~20% coefficient convention-dependence) are appropriately hedged except where A-7's two presentations conflict.

## C. Coverage and completeness report

- **Structural coverage:** all 15 parts present; heading audit confirms every TOC leaf topic (§§1.1–15.5, ~348 leaves) has a corresponding section. Part 10's documented over-allocation (~2,500 words over TOC) is real and correctly recorded in `00_metadata.json` and TOC ACTUAL MAPPING.
- **Depth compression (documented, now confirmed):** Part 7b compressed 35 leaf topics into ~8,051 words — §§7.4.6–7.4.9, 7.6–7.8, and 7.7 are survey-level with cross-references to D31–D34/D37/D39, consistent with the RECONNAISSANCE authoritative-home rulings but thinner than the blueprint's Part-7 weight. Parts 3 and 5 were also delivered compressed vs allocation; coverage is complete but at reduced depth.
- **Gaps identified (moderate):** neoclassical-transport treatment is one subsection (§5.4.2) for a subject with three regimes; RF heating/current-drive physics is one subsection (§10.1.5) despite its engineering centrality to steady-state; energetic-particle (alpha) physics is distributed rather than consolidated; relativistic/extended-MHD boundary (radiation-reaction, GR-MHD) is mentioned only in passing; the dielectric-tensor error (A-3) leaves §5.3.3/§5.3.5 weaker than intended.
- **Cross-domain integration:** the authoritative-home table (§1.2.3), cross-reference map (§13.10), and boundary deferrals are explicit and consistent with BLUEPRINT §4; Part 11 comparative analysis covers all 8 TOC items.
- **No missing fundamental topics found** at the level of the TOC; the domain map in RECONNAISSANCE §6 covers the subdiscipline inventory (kinetics, MHD, waves, confinement, diagnostics, space, complex/quantum plasmas, applications).

## D. Source verification report

- **Citation resolution:** exhaustive extraction found **94 unique `[D36-Bnn]` keys** cited across the installments. All resolve to `plan/BIBLIOGRAPHY.md` entries B1–B98. **No dangling citations.** Uncited defined keys: B40 (Fitzpatrick), B49 (Miyamoto), B68 (Dendy), B75.
- **B75 void status: VERIFIED.** `plan/BIBLIOGRAPHY.md` entry 75 is an explicit "omit; replace if uncertain" placeholder; Inst-10 §15.3 prints "**VOID — no bibliographic entry** … never confirmed as a real publication. No key B75 exists; do not cite." Correct and compliant.
- **B71–B80 Stage-2 flags:** carried correctly — Inst-10 §15.3 marks B71–B80 for venue verification; B74's unverified title is flagged in both plan and §15.3; B6/B93/B98 page-range flags carried.
- **Named-but-uncited B40/B49/B68/B73:** B40/B49/B68 are retained-but-uncited and listed in §15.5 — compliant. B73 is actually bracket-cited (§12.1), so §15.5's "not bracketed" note and its 93-count are wrong (see A-10).
- **B81–B98 gap-fill:** all resolve; spot checks of new primaries (Troyon PPCF 26:209–233, Wagner PRL 49:1408, Parker JGR 62:509, Neugebauer & Snyder Science 138:1095, Van Allen & Frank Nature 183:430, Artsimovich NF 12:215, Loureiro PoP 14:100703, Lazarian & Vishniac ApJ 517:700, Kowal ApJ 700:63, Shibata & Tanuma EPS 53:473, Lui JGR 96:1849, Baker JGR 101:12975, Lysak & Song JGR 108, Pfirsch & Schlüter MPI report, Klinger NF 59:112004, IPB98 Chapter 2 NF 39:2175, Greenwald NF 28:2199, Maggi PPCF 63) match the verified records in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`. No fabricated references detected.
- **Known unresolved source items (carried, not introduced):** B71–B80 venue verification; B6/B93/B98 page ranges; B74 needs repoint-or-drop decision; B75 permanently void; "Nagy 1971"/"Lui 1996"/"Hasegawa 1976"/"Sonnerup 1979"/"Mandt et al. 1994" remain unverified per the gap audit (see A-6 for the residual in-text attributions).
- **Citation-claim fit:** spot-checked citations support their claims; the gap-fill pattern (B81–B98 cited precisely where named) is good practice. One soft spot: B33 (Esarey) cited for "autoresonance" mechanism in §6.2.4 — the claim is broader than the source's scope (laser-plasma accelerator review); acceptable as context but not a derivation source.

## E. Missing topics and sections

- No entire TOC section is missing. Residual depth gaps (MODERATE): (i) neoclassical transport deserves its own fuller subsection given its role in §5.5.3/§7.4.3; (ii) RF wave physics (ICRH/ECRH/LHCD accessibility, mode conversion) is under-covered relative to its importance in Part 10; (iii) energetic-particle physics (alpha-driven modes, fast-ion transport) would benefit from consolidation; (iv) extended-MHD/radiation-reaction boundary and relativistic-MHD validity are only sketched; (v) sheath/edge-transport-barrier physics relies on §7.4.7–7.4.8 survey treatment — acceptable given authoritative-home deferrals but noted.
- No missing *fundamental* topics at TOC granularity; the 20-item AUDIT_PROMPT checklist was applied (see findings A-1–A-14 for items 3–13; items 1–2, 14–20 produce the coverage/source notes above and no additional defects).

## F. Recommended corrections (ERRATA — dated correction notes, not prose rewrites)

Corrections are issued as dated errata against the installment files; the original prose is preserved per audit protocol.

**ERRATUM-1 (2026-11-24) — Inst-05 §6.6:** v_A for B₀ = 30 nT, n = 5×10⁵ m⁻³ is 9.3×10⁵ m/s (not 2.9×10⁵); d_i ≈ 3.2×10⁵ m (not 4.8×10⁵); consequent S ≈ 3×10¹⁵, Sweet–Parker rate ≈ 6×10⁻⁸, SP time ≈ 4×10⁵ yr, Hall time ≈ 23 min. Conclusions unchanged. *(Resolves A-1/A-1b.)*
**ERRATUM-2 (2026-11-24) — Inst-06 §7.5:** Troyon check should read β_N = β_t[%]·a·B_T/I_p ≈ 2.0 (not β_t·a/B_T ≈ 0.011); remove the invalid m/T dimensionless claim; β_N is ~2–3 (not "%"). *(Resolves A-2.)*
**ERRATUM-3 (2026-11-24) — Inst-04 §5.3.3:** the Stix/Appleton–Hartree display is incorrect; restore standard definitions (u² plasma-frequency term, P, S, R, L, D) and the correct N²(θ) relation, or substitute the Applemann–Hartree quartic. *(Resolves A-3.)*
**ERRATUM-4 (2026-11-24) — Inst-10 §13.4:** v_A engineering coefficient corrected to ≈ 2.18×10¹¹ cm/s per (G·cm^{3/2}) — i.e., v_A[cm/s] = 2.18×10¹¹·B[G]/√(n[cm⁻³]·A). *(Resolves A-4.)*
**ERRATUM-5 (2026-11-24) — convention notes:** adopt c_s = √(k_B(T_e+γ_iT_i)/m_i) with γ_i = 3 stated once (Inst-04 §5.3.4 vs Inst-02/06 forms); unify ρ_i thermal-speed convention or footnote the difference; reconcile Bennett-relation constant (16π vs 8π) with explicit profile-factor note; fix §15.5 cited count to 94 and remove B73 from the uncited list; adopt B91/B92 for substorm-model attributions and hedge/drop "Nagy 1971" per the gap audit; optionally rescale the Inst-08 probe currents to mA for realism.
*(Resolves A-5–A-14.)*

## G. Final readiness assessment

- **Verdict: `audited_with_flags`.** The treatise is scientifically accurate in substance, structurally complete (all 15 parts, ~348 leaves), citation-clean (94/94 keys resolve; B75 properly voided; gap-fill verified), and honest about evidence levels. It is **not yet `complete_audited`** because four MAJOR defects (A-1, A-2, A-3, A-4) and several MODERATE items require correction or explicit waiver.
- **Path to COMPLETE:** apply ERRATUM-1–4 (worked-example recomputation, dielectric-tensor fix, v_A formula fix) — all are mechanical corrections with verified replacement values; issue ERRATUM-5 convention/consistency fixes; optionally address A-5–A-7 depth items as waivers-with-justification if prose changes are deferred. Once errata are applied (or the parent elects to waive with justification per AUDIT_PROMPT §Output), `00_metadata.json` status may advance to `complete_audited`.
- **No CRITICAL findings.** No fabricated sources, no invalid derivations, no theory/observation conflation, no unsupported Level-A claims detected.
