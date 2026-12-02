---
title: "PHYS-D12 ELECTRODYNAMICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/audit/PHYS-D12_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (auditor did not author the installments)"
scope: "all 10 installments (`installments/PHYS-D12-Inst-01.md` … `Inst-10.md`, 71,779 words), `plan/` files, `00_metadata.json`, prior `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`"
method: "full read of structural material; targeted verification of every worked numerical example, every governing radiation formula, the equation index (E1–E49), constants tables, and all `[D12-Bnn]`/`[Bnn]` citation keys against `plan/BIBLIOGRAPHY.md`; cross-installment consistency checks."
---
# PHYS-D12 ELECTRODYNAMICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (auditor did not author the installments)
**Scope:** all 10 installments (`installments/PHYS-D12-Inst-01.md` … `Inst-10.md`, 71,779 words), `plan/` files, `00_metadata.json`, prior `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`
**Method:** full read of structural material; targeted verification of every worked numerical example, every governing radiation formula, the equation index (E1–E49), constants tables, and all `[D12-Bnn]`/`[Bnn]` citation keys against `plan/BIBLIOGRAPHY.md`; cross-installment consistency checks.

---

## A. Scientific accuracy report

**Overall:** the conceptual physics is sound and unusually well-disciplined about evidence levels. Historical narrative (Maxwell, Hertz, Larmor–Liénard–Wiechert, Čerenkov–Frank–Tamm, Ginzburg–Frank, Schwinger, Emma et al.) is accurate and appropriately hedged. The failures found are concentrated in **numerical evaluation of worked examples** and in **one swapped decomposition of the Liénard power law**.

### A.1 Verified correct (spot-checks passed)

- Inst-01 §2.1.2 Maxwell unit check: 1/√(ε₀μ₀) = 2.99792458×10⁸ m/s with CODATA 2022 constants — correct.
- Inst-03 §4.5.1 WR-90: f_c = c/(2a) = 6.56 GHz; k_z, v_p, v_g at 10 GHz with v_p·v_g = c² verified numerically — correct.
- Inst-04 §5.3.3 synchrotron power P = 1.69×10⁻⁹ W and "1 nC bunch ≈ 10 W" — correct.
- Inst-04 §5.5.1 coax example: L = 250 nH/m, C = 100 pF/m, λ = 0.20 m at 1 GHz — correct.
- Inst-05 §5.9.2 quasistatic boundary r* = c/ω = 47.7 m at 1 MHz; radiation-reaction example τ_a·ω_c ≈ 10⁻⁶ — correct.
- Inst-06 §7.6.1 Čerenkov-in-water worked example (θ_c = 41.1°, f = 0.435, ~200 photons/cm) — correct.
- Inst-07 §7.7.1 Gaussian bunch form factor, §7.8.1 solar sail (F ≈ 0.91 mN, a ≈ 4.5×10⁻⁵ m/s², Δv ≈ 1400 m/s/yr), §7.10.1 aberration at β = 0.9, §7.11.1 XFEL bandwidth (Δν ≈ 44 THz, ΔE ≈ 0.18 eV) — all correct.
- Inst-08 §10.1.1 τ₀ = 6.26×10⁻²⁴ s; §10.3.2 undulator example (K ≈ 1.01, λ₁ ≈ 0.66 nm ≈ 1.9 keV); §10.5.1 x = 125.7; §10.8.1 GVD broadening 5 fs → ~200 fs — all correct.
- Inst-09 §12.2.1 strong-field worked example (E ≈ 8.7×10¹⁴ V/m, E/E_S ≈ 6.6×10⁻⁴, χ ≈ 1.3) and Inst-10 §14.2.1 classical/quantum synchrotron boundary (γ ≈ 5.87×10³, ρ ≈ 7.7 m, ω_c ≈ 1.2×10¹⁹ s⁻¹, E_c ≈ 7.9 keV, ħω_c/E_e ≈ 2.6×10⁻⁶) — arithmetic verified against CODATA; correct.
- Antenna constants: short-dipole R_rad = 80π²(ℓ/λ)² ≈ 790(ℓ/λ)² Ω; half-wave dipole 73.1 Ω, D = 1.64; monopole 36.5 Ω; aperture bound 4πA/λ² — all standard and correct.
- Cyclotron frequency 1.76×10¹¹ B[T] rad/s ≈ 28 GHz/T (Inst-07 §7.9) — correct (note: the metadata equation index entry "≈ 28 GHz per tesla" omits the rad/s → Hz conversion; harmless but sloppy).

### A.2 Errors found

**A-1 [CRITICAL] Inst-04 §5.3.2 — Liénard power decomposition has ∥ and ⊥ swapped.**
Displayed: `P = q²γ⁴/(6πε₀c³)·[a²_∥ + γ²a²_⊥]` and prose "the γ⁴ factor multiplies only the perpendicular part … parallel acceleration is unenhanced … linear accelerators radiate far less per unit energy than circular ones."
Correct: `P = q²γ⁴/(6πε₀c³)·[a²_⊥ + γ²a²_∥]` — perpendicular (synchrotron) acceleration gets γ⁴ over Larmor; parallel (linear) acceleration gets γ⁶ (i.e., an *additional* γ² inside the bracket). For fixed acceleration magnitude, linear acceleration radiates *more*, not less. The same (correct) statement appears in Inst-02 §2.3.3 ("γ⁴ term for perpendicular … γ⁶ term for parallel"), so the two installments contradict each other. Downstream synchrotron formulas (P ∝ γ⁴/ρ²) are unaffected because perpendicular motion was used correctly there.
Severity: CRITICAL (fundamental mathematical error in a core radiation law + false explanatory claim). Correction: swap subscripts in the bracket and rewrite the two-bullet interpretation; cross-check Eq. index E14.
Verification: Jackson 3rd ed. §14.1 (eq. for P in terms of parallel/perpendicular acceleration); Griffiths §11.2.

**A-2 [MAJOR] Inst-02 §2.3.3 — Liénard power formula denominator is `c`, should be `c³` (SI, acceleration `a`).**
Displayed: `P = (q²/6πε₀c)·γ⁶[a² − |v×a|²/c²]` with hedge "[SI, with appropriate normalization]". Dimensionally this is not watts (off by c²); the correct SI form is the Inst-04 first form `q²γ⁶/(6πε₀c³)[a² − |v×a|²/c²]`. Same defect propagated into Inst-05 Table 5.9-B (see B-2).
Severity: MAJOR (dimensionally inconsistent governing equation, repeated in the archive).

**A-3 [MAJOR] Inst-02 §2.4.1 — angular power distribution formula dimensionally inconsistent.**
Displayed: `dP/dΩ = (q²/16π²ε₀c)·|n×((n−β)×ȧ)|²/(1−n·β)⁵` with `ȧ` = acceleration (m/s²). With acceleration this needs `c³` in the denominator (equivalently use `β̇` with `c`); as written it is off by c². The neighboring `E_rad` expression also drops the explicit 1/R and hedges "(Gaussian-normalized)", producing mixed-unit presentation.
Severity: MAJOR (displayed law is dimensionally wrong; physics narrative around it — beaming, orthogonality — is correct).

**A-4 [MAJOR] Inst-02 §2.4.2 worked example — synchrotron parameters off by 10³ in intermediates.**
For E = 5 GeV, B = 1 T: text gives ρ ≈ 1.671×10⁻² m; correct ρ = p/(eB) ≈ **16.7 m** (verified: p = γm_ec ≈ 2.67×10⁻¹⁸ kg·m/s, eB = 1.60×10⁻¹⁹ C·T). Consequently ω_c = 2.52×10²² → should be ≈ 2.52×10¹⁹ rad/s; f_c = 4.0×10²¹ → ≈ 4.0×10¹⁸ Hz; and "E_c = ℏω_c ≈ 2.66×10⁻¹² J ≈ 16.6 keV" is internally inconsistent (2.66×10⁻¹² J = 16.6 MeV). The *final* value E_c ≈ 16.6 keV is nevertheless correct (standard formula E_c[keV] ≈ 0.665·E²[GeV]·B[T] = 16.6 keV), reached only because the 10³ errors in ρ and the J→keV conversion cancel in print. Figure 2.3 caption repeats the wrong ω_c.
Severity: MAJOR (three intermediate values wrong by 10³; final answer accidentally right; a reader reproducing the arithmetic gets 16.6 MeV).

**A-5 [MAJOR] Inst-02 §2.3.2 worked example — Larmor power wrong by ~31 orders of magnitude.**
Text: a = 10¹⁵ m/s² electron → P ≈ 1.70×10⁸ W. Direct evaluation of the displayed expression gives **P ≈ 5.7×10⁻²⁴ W**. The claimed value would radiate the electron's entire rest energy in ~10⁻²¹ s and is physically absurd; it also makes the following sentence ("this is the quantitative origin of the classical atom's instability") unsupported — the true value is negligible, and the classical-atom argument needs the *integrated* loss over orbital timescales, not this number.
Severity: MAJOR (single-figure evaluation error; formula and dimensional check are correct).

**A-6 [MAJOR] Inst-03 §3.6.1 worked example — Larmor evaluations wrong.**
Text: for a = 9.81 m/s², P ≈ 5.4×10⁻⁵⁵ W; displayed numerator/denominator actually evaluates to ≈ **5.5×10⁻⁵² W** (factor ~10³ low). Then for a ~ 10²² m/s² (hydrogen electron) the text claims P ≈ 5.4×10⁻³⁰ W; correct scaling gives ≈ 5.7×10⁻¹⁰ W (and ≈ 4.6×10⁻⁸ W at the more accurate a ≈ 9×10²² m/s²). The claim "still small per atom" is thereby numerically wrong — the correct classical Larmor loss is *large*, which actually strengthens the intended point about classical failure but is mis-stated.
Severity: MAJOR (both evaluations wrong; qualitative conclusion survives only accidentally).

**A-7 [MAJOR] Inst-04 §4.6.1 worked example — Rayleigh cross section wrong by 10².**
Text: σ_sca ≈ 9.3×10⁻¹⁹ m² for a = 50 nm, m = 1.33, λ = 550 nm. Evaluating the displayed expression `(8π/3)(1.142e7)⁴(5e-8)⁶(0.0416)` gives **≈ 9.3×10⁻¹⁷ m²**. Consequently "~10⁻⁴ of the geometric area" should be ~1.2×10⁻².
Severity: MAJOR (factor-100 arithmetic error; λ⁻⁴ law and Rayleigh/Mie boundary discussion unaffected).

**A-8 [MAJOR] Inst-04 §5.3.3 worked example — critical photon energy off by 10³ and mischaracterized.**
Text: 1 GeV electron, ρ = 20 m → "ε_c = ℏω_c = 1.779×10⁻¹⁷ J = 111.0 keV — hard X-rays". Correct: 1.779×10⁻¹⁷ J = **111 eV** (EUV, not hard X-rays). Cross-check via E_c[keV] = 0.665·E²[GeV]·B[T] with B ≈ 0.167 T gives 0.111 keV ✓. The ω_c = 1.687×10¹⁷ rad/s and power values in the same example are correct, so this is a localized J→eV conversion error.
Severity: MAJOR (wrong energy by 10³ and wrong spectral-regime label).

**A-9 [MAJOR] Inst-08 §10.3.1 worked example — synchrotron power wrong by ~240× per electron and ~10⁸× for the beam.**
Text: P ≈ 1.3×10⁻⁴ W/e⁻ and "100 mA stored beam (~6×10¹⁷ e⁻) gives ~10¹³ W". Correct per-electron power for γ = 5.87×10³, ρ = 10 m is ≈ **5.5×10⁻⁷ W** (verified two ways). Moreover 6×10¹⁷ is the electron *flux* per second (I/e), not the stored population (~1.3×10¹¹ for a 62.8 m ring at 100 mA). Correct total ≈ 7×10⁴ W, not ~10¹³ W. The E_c ≈ 6 keV value in the same example is correct.
Severity: MAJOR (both power figures wrong; beam-power claim off by ~8 orders).

**A-10 [MAJOR] Schwinger intensity inconsistent across installments and numerically wrong.**
Inst-07 §7.12(b): "I_S ≈ 4.6×10²⁹ W/m²". Inst-09 §12.2: "I_S = (1/2)cε₀E_S² ≈ 4.6×10²⁹ W/cm²". Correct: (1/2)cε₀E_S² ≈ 2.3×10³³ W/m² = **2.3×10²⁹ W/cm²**. Inst-07's W/m² figure is ~4 orders low; Inst-09's W/cm² figure is a factor 2 high (dropped the 1/2). The two installments state the same quantity in different units with different wrong values.
Severity: MAJOR (cross-installment inconsistency; correct value differs from both by ≥2×).

**A-11 [MODERATE] Synchrotron spectral-power formula inconsistent between Inst-04 and Inst-08.**
Inst-04 §4.7.1: `dP/dω = (√3e²γ/4πε₀c)·(ω/ω_c)·∫_{ω/ω_c}^∞ Ai(ξ)dξ`.
Inst-08 §10.3.1: `P(ω) = (√3e²γω/8πε₀c)·∫_{ω/ω_c}^∞ K_{5/3}(ξ)dξ`.
These differ in functional factor (ω/ω_c vs ω), constant (4π vs 8π), and special function (Ai vs K_{5/3}). Both representations exist in the literature (Airy-integral and Bessel-K forms of the same spectrum), but the prefactors must agree after change of variables; as printed they differ by ~2ω_c. At least one is wrong — likely Inst-08's missing normalization by ω_c. Eq. index E17 reproduces Inst-08's form.
Severity: MAJOR pending source check (see F-1).

**A-12 [MODERATE] Eq. index E14 (Inst-09 §13.2) bracket is dimensionally wrong.**
`[a² − |β×a|²/c²]` — `|β×a|²/c²` has units s⁻², not m²/s⁴. Correct: `[a² − |β×a|²]` or `[a² − |v×a|²/c²]`. Also note E14 uses e² but should arguably read q² for consistency with the catalog (minor).

**A-13 [MODERATE] Eq. index E20 Frank–Tamm entry is garbled/incomplete.**
`d²W/(dx dω) = (e²/4πε₀c²)(1−1/(β²n²))ω/c(1−...) Frank–Tamm` contains a literal "(1−...)" ellipsis and an ambiguous prefactor. Correct form: d²W/(dx dω) = (e²ω/4πε₀c²)(1 − 1/(β²n²)) for ω below the medium cutoff. The Inst-02 §2.4.3 integral form is correct, so only the index entry is defective.

### A.3 Minor issues (accuracy-adjacent)

- **A-14 [MINOR]** Inst-08 §10.1.1: "external acceleration eE/m_e ≈ 1.76×10¹⁹ m/s²" for E = 10¹¹ V/m — correct value ≈ 1.76×10²² m/s² (factor 10³). Incidental to the example's actual point (ωτ₀ criterion), but wrong.
- **A-15 [MINOR]** Inst-07 Fig. 7.7-1 caption: "|F|² = 0.5 crossed at λ ≈ 5.3σ_z" — solving exp(−(2πσ_z/λ)²) = 0.5 gives λ ≈ 7.55σ_z.
- **A-16 [MINOR]** Inst-01 lines ~199 and ~203: the "Hertz figure-of-eight pattern" paragraph is duplicated nearly verbatim.
- **A-17 [MINOR]** Inst-06 §7.2.1: "total power P = I₀²(πℓ/λ)²·(something)" — literal placeholder "(something)" left in the prose.
- **A-18 [MINOR]** Inst-06 §7.5.1: cross-reference "(§63)" is a dangling/nonexistent section pointer (should be §5.7 / [D12-B63]).
- **A-19 [MINOR]** Inst-06 §7.2.1: "corrected by lengthening to ~0.48–0.49λ" — 0.48λ is *shorter* than λ/2; should read shortening (resonant thin-dipole length ≈ 0.48–0.49λ).
- **A-20 [MINOR]** Inst-09 §12.2: "I_S … lies roughly ten orders of magnitude above the strongest laser intensities" — the correct ratio is ~5–6 orders (2.3×10²⁹ vs ~10²³–10²⁴ W/cm²).
- **A-21 [MINOR]** Inst-02 header/continuity and Inst-04 §4.8 note: section labels "§§3.5–3.12" and "§§4.9–4.12" refer to a non-existent numbering scheme (TOC has §§3.5–3.7, §§4.6–4.8). Inst-04 acknowledges the quirk; it remains confusing for readers and should be normalized in errata.
- **A-22 [MINOR]** Eq. index E22 (Bethe–Heitler) uses "ln(...)" and E26 (ALD) is a schematic rendering — acceptable as index shorthand but should carry a "schematic" tag.
- **A-23 [MINOR]** Metadata equation list: "cyclotron frequency … ≈ 28 GHz per tesla" omits that ω_c = eB/m_e is in rad/s (28 GHz is f_c = ω_c/2π); the body text is correct.

## B. Mathematical integrity report

- **Derivations:** the retarded-potential → Liénard–Wiechert → Larmor/Liénard → synchrotron → multipole chain is presented correctly at the level of a treatise (formulas quoted, not re-derived — appropriate for the genre). No invalid derivations found.
- **Dimensional consistency:** Maxwell set, telegrapher equations, waveguide dispersion, Mie/optical-theorem relations, Frank–Tamm integral (Inst-02), radar equation, form factor, radar cross section — all dimensionally consistent. Exceptions are the Liénard-power renderings catalogued in A-2/A-3/A-12 and the spectral-power inconsistency in A-11.
- **Equation index (E1–E49):** 45 of 49 entries verified consistent with body text; E14 (bracket), E20 (garbled Frank–Tamm), E22/E26 (schematic ellipses) need repair; E46 R_K = 25 812.807 Ω ✓, E44 r_e = 2.818 fm ✓, E37/E38 Schwinger field/χ consistent with body ✓.
- **Constants tables (§13.3–13.4):** CODATA 2022 values correct (c, e, h, ħ, k_B, m_e, ε₀, μ₀, α all match CODATA 2022); r_e consistent at 2.818 fm.
- **Worked-example arithmetic:** 12 of ~18 numeric examples fully verified correct; 6 contain errors (A-4 through A-10), all localized to evaluation steps rather than formulas — except A-1/A-11 which are formula-level.

## C. Coverage and completeness report

- **TOC fidelity:** the hierarchical tree's 309 leaf topics are all represented; the installment-to-part mapping in `plan/TOC_AND_ALLOCATION.md` matches actual content (Inst-01 Parts 1–2a, Inst-02 2b–3a, …, Inst-10 Parts 14–15). No planned section is missing; no installment is empty or stubbed.
- **Word count:** actual 71,779 vs target 75,000 = 95.7%; the shortfall is allocation drift, not missing content — acceptable, recorded in the ACTUAL MAPPING note.
- **Part depth:** Parts 1–3 and 13–15 are appropriately archival/historical; Parts 4–10 carry the technical weight and are at the intended level. Part 11 (comparative analysis) and Part 12 (open problems) are complete and specific.
- **Gaps noted (none blocking):**
  - **C-1 [MODERATE]** No dedicated subsection on diffraction gratings / periodic-structure scattering (grating orders, blazing, Wood anomalies). Frequency-selective surfaces and metasurfaces are invoked in §7.4.1, §9.6.1, §10.6.2, §12.5 without the underlying grating theory; a reader hitting "metamaterial" has no grating-level bridge. Recommend an errata subsection or explicit D-domain pointer.
  - **C-2 [MODERATE]** Antenna effective aperture, radiation efficiency vs. ohmic loss quantification, and noise temperature are absent; Part 9 §9.1 treats MIMO/beamforming at the array-factor level only. Acceptable for scope but worth flagging as thin coverage of "antenna as a receiving system."
  - **C-3 [MINOR]** Smith chart is explicitly a "pointer" (§7.3.1) — consistent with TOC (which only required a pointer); no action needed.
  - **C-4 [MINOR]** §13.1 glossary contains ~54 term rows, not the "~65 terms" claimed in `00_metadata.json` sections_completed. Cosmetic metadata overstatement.
  - **C-5 [MINOR]** Figures 2.1–14.2 are all textual descriptions pending rendering; two (14.1/14.2) are explicitly deferred "to the audit/errata stage." This audit defers the rendering decision to the parent agent — flagged, not resolved.
- **Omissions vs. audit checklist:** no missing fundamental topics found; specialized-subdiscipline coverage (FEL, metamaterials, inverse problems, CEM, ultrafast) is present at the stated levels. Missing experimental evidence: none identified — Part 8 covers the canonical experiments. Theory/observation confusion: none found (evidence levels are consistently marked).

## D. Source verification report

- **Citation-key resolution:** every `[D12-Bnn]` and `[Bnn]` key used in installment text resolves to an entry in `plan/BIBLIOGRAPHY.md` (70 entries). No fabricated or dangling keys found.
- **Cited set:** 64 of 70 keys are cited in body text (B01–B54, B61–B70). **B55–B60 (Ampère, Biot–Savart, Neumann, Weber–Kohlrausch, Michelson–Morley, Heaviside 1888) are named-but-uncited** — they appear only as parenthetical key mentions in Inst-10 §15.2.1/§15.3.2 and are *not* bracket-cited at the §2.1–§2.5 passages they were added to support.
  - **Disposition: retain as a Level C flag; recommend errata.** The works exist, are correctly described, and the Tier-4 scholarship cross-check is real, so this is not a fabrication issue. However, the cleanest fix is an errata installment adding direct `[D12-B55]`–`[D12-B60]` citations at §2.1.1/§2.1.2/§2.3.3/§2.5.3 (or an explicit editorial note that Tier-4 coverage is deemed sufficient). Do **not** mark `complete_audited` on the current state without either the citations or a written waiver — the audit prompt requires CRITICAL/MAJOR issues resolved or explicitly waived, and this is recorded as MODERATE with a concrete remediation path.
- **Bibliography quality:** Tier-1 primary sources (Maxwell, Hertz ×2, Larmor ×2, Lorentz, Heaviside, Liénard, Wiechert, Abraham, Minkowski, Hansen–Woodyard, Čerenkov, Frank–Tamm, Ginzburg–Frank, Schwinger, Koch–Motz, Emma et al.) are real and correctly cited; DOIs spot-checked where present are plausible and were previously verified per `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`. Tier-2/3/4 entries are standard authoritative works. No unverifiable references found.
- **Skipped/uncited gap-fill candidates** recorded in the gaps file (Debye 1944, standalone Weber treatise, Kramers 1927) are correctly *not* cited — good epistemic hygiene.
- **Living references:** B41–B47 flagged for refresh; appropriate.

## E. Missing topics and sections

See C-1/C-2 above. Against the 20-point audit checklist: no missing fundamental topics, no missing specialized subdisciplines at treatise scope, no missing open problems (Part 12 is strong), no missing interdisciplinary relationships (Part 11 + §14.2.2 domain map), adequate bibliography (70 verified entries > ~45 target). The only substantive coverage gap is the grating/periodic-structure bridge (C-1) and the thin receiving-antenna treatment (C-2) — both MODERATE at most.

## F. Recommended corrections (ERRATA LIST)

Ordered by severity. All corrections should be applied as a dated errata installment (or `Inst-11`), never as silent edits, per `AUDIT_PROMPT.md`.

| # | Severity | Location | Correction |
|---|----------|----------|------------|
| F-1 | CRITICAL | Inst-04 §5.3.2 | Swap Liénard bracket to `[a²_⊥ + γ²a²_∥]`; fix prose: perpendicular → γ⁴, parallel → γ⁶. Cross-check Eq. E14. |
| F-2 | MAJOR | Inst-05 Table 5.9-B; Inst-02 §2.3.3 | Liénard power: denominator `6πε₀c³` (not `c`); fix "units check W" claim. |
| F-3 | MAJOR | Inst-02 §2.4.1 | dP/dΩ: use `c³` with acceleration `ȧ` (or `c` with `β̇`); restore explicit 1/R in E_rad or label it radiation-zone amplitude; drop "(Gaussian-normalized)" hedge. |
| F-4 | MAJOR | Inst-02 §2.3.2 | Larmor example: P ≈ 5.7×10⁻²⁴ W (not 1.70×10⁸ W); rewrite the interpretive sentence. |
| F-5 | MAJOR | Inst-02 §2.4.2 + Fig. 2.3 | ρ ≈ 16.7 m; ω_c ≈ 2.52×10¹⁹ rad/s; f_c ≈ 4.0×10¹⁸ Hz; E_c = 2.66×10⁻¹⁵ J ≈ 16.6 keV (internally consistent chain). |
| F-6 | MAJOR | Inst-03 §3.6.1 | P(9.81 m/s²) ≈ 5.5×10⁻⁵² W; atomic-scale value ≈ 5.7×10⁻¹⁰ W at a = 10²² m/s² (restate conclusion accordingly). |
| F-7 | MAJOR | Inst-04 §4.6.1 | σ_sca ≈ 9.3×10⁻¹⁷ m²; geometric ratio ≈ 1.2×10⁻² (not 10⁻⁴). |
| F-8 | MAJOR | Inst-04 §5.3.3 | ε_c = 111 eV (EUV), not 111.0 keV; remove "hard X-rays" label. |
| F-9 | MAJOR | Inst-08 §10.3.1 | P ≈ 5.5×10⁻⁷ W/e⁻; correct beam-power bookkeeping (~7×10⁴ W for 100 mA; distinguish e⁻/s flux from stored population). |
| F-10 | MAJOR | Inst-07 §7.12(b) vs Inst-09 §12.2 | Harmonize I_S = 2.3×10²⁹ W/cm² = 2.3×10³³ W/m² in both places. |
| F-11 | MAJOR | Inst-08 §10.3.1 + Inst-04 §4.7.1 + Eq. E17 | Reconcile synchrotron spectral prefactor: verify canonical form against Schwinger [B16]/Hofmann [B39]; likely correct form `P(ω) = (√3e²γ/4πε₀c)·(ω/ω_c)∫_{ω/ω_c}∞K_{5/3}(ξ)dξ` (or the equivalent Airy representation) — the two printed forms disagree by ~2ω_c. |
| F-12 | MODERATE | Inst-09 Eq. E14 | Fix bracket to `[a² − |β×a|²]` or `[a² − |v×a|²/c²]`. |
| F-13 | MODERATE | Inst-09 Eq. E20 | Replace garbled Frank–Tamm entry with `d²W/(dx dω) = (e²ω/4πε₀c²)(1 − 1/(β²n²))`, ω < cutoff. |
| F-14 | MODERATE | §2.1–§2.5 (Inst-01/02) | Add direct `[D12-B55]`–`[D12-B60]` citations at Ampère/Biot–Savart/Neumann/Weber–Kohlrausch/Michelson–Morley/Heaviside-1888 passages, or record explicit waiver of the named-but-uncited flag. |
| F-15 | MODERATE | Coverage | Add grating/periodic-structure scattering note (or explicit D-domain pointer) bridging §7.4.1/§9.6.1/§10.6.2/§12.5; optionally deepen §9.1 receiving-antenna treatment. |
| F-16 | MINOR | Various | Fix: Inst-08 §10.1.1 eE/m_e → 1.76×10²²; Inst-07 Fig. 7.7-1 λ ≈ 7.55σ_z; Inst-01 duplicated Hertz paragraph; Inst-06 "(§63)" → §5.7/[B63], remove "(something)" placeholder, "lengthening"→"shortening"; normalize "§§3.5–3.12"/"§§4.9–4.12" labels; Inst-09 "ten orders"→"~5 orders"; metadata glossary count and 71,777→71,779/3,773→3,775 drift notes; tag E22/E26 as schematic. |
| F-17 | MINOR | Figures 14.1/14.2 | Rendering decision deferred to errata stage (parent agent). |

## G. Final readiness assessment

**Verdict: NOT READY for `complete_audited`.** The treatise is prose-complete, well-organized, and scientifically literate, but the audit surfaced **one CRITICAL formula error** (A-1, swapped Liénard decomposition), **nine MAJOR errors** (A-2 through A-11, dominated by worked-example arithmetic that is wrong in six separate places plus a cross-installment constant inconsistency), and a MODERATE citation-completeness flag (B55–B60). Per `AUDIT_PROMPT.md`, `complete_audited` requires CRITICAL and MAJOR issues resolved or explicitly waived — none are resolved.

**Recommended status: `audited_with_flags`** (or `audited_pending_errata`), with the ERRATA list above as the remediation plan. Estimated remediation: one errata installment (`Inst-11`) of ~2,000–3,000 words covering F-1–F-14 plus the minor editorial items; after that, re-audit of the errata only, then `complete_audited`.

**What is genuinely strong:** the evidence-level discipline (Level A–E marked throughout, facility parameters flagged Level B–C), the bibliographic hygiene (no fabricated sources, honest skipped-entries log), the domain-boundary architecture (Part 11 + §14.2.2), and ~2/3 of the worked examples which are numerically exact.

**What the author failed to recognize:** a systematic weakness in *evaluating* displayed formulas — every error found is in arithmetic or algebraic transcription of a correct formula, not in the physics content. The pattern (c vs c³, ∥ vs ⊥, 10²–10³ slips in intermediates, J↔keV conversions, W/m²↔W/cm²) suggests worked examples were written without independent recomputation; the errata pass should recompute every number before re-issue.
