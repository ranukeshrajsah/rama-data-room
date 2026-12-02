---
title: "PHYS-D14 CLASSICAL OPTICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D14-classical-optics/audit/PHYS-D14_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md`"
scope: "all 10 installments (Parts 1–15), `plan/` files, `00_metadata.json`,"
method: "full read of Installments 7–10 (phenomena/experiments, applications/advanced,"
---
# PHYS-D14 CLASSICAL OPTICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md`
**Scope:** all 10 installments (Parts 1–15), `plan/` files, `00_metadata.json`,
`audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, `MASTER_DIRECTIVE.md`/`BLUEPRINT.md` requirements.
**Method:** full read of Installments 7–10 (phenomena/experiments, applications/advanced,
comparative/open-problems/archive, synthesis/bibliography) plus targeted verification of
every worked example, all equation-index entries, all `[D14-Bnn]` citation keys against
`plan/BIBLIOGRAPHY.md`, TOC coverage reconciliation, and dimensional/unit checks on all
worked-example arithmetic.

---

## A. Scientific accuracy report

### A.1 Worked-example verification (all 12 examples checked)

| Example | Location | Verdict |
|---|---|---|
| 2.7-1 Young fringe spacing | Inst-02 | PASS — β=λL/d=3.164 mm, units correct |
| 4.2-1 ABCD imaging | Inst-03 | PASS — s′=167 mm, m=−0.667, cross-check vs thin-lens eq. consistent |
| 4.8-1 Snell refraction | Inst-03 | PASS w/ MINOR erratum — θ₂=19.20° correct; critical-angle quote 41.3° should be ≈41.15° (see E-04) |
| 4.9-1 Sunlight coherence width | Inst-03 | PASS numerically (72 µm correct) w/ MINOR erratum — 0.53° mislabeled "angular radius" (it is the diameter; see E-03) |
| 7.1-1 Prism deviation/dispersion | Inst-06 | PASS — δ_min=38.92°, dδ/dn=1.5387, Δδ=0.705°, V=65.0 all verified |
| 7.2-1 LCA of thin lens | Inst-06 | PASS w/ MINOR erratum — f_F=98.93 mm, f_C=100.49 mm, Δf=1.56 mm correct; depth-of-focus parenthetical inconsistent (E-07) |
| 7.3-1 AR coating | Inst-07 | PASS — d=99.6 nm, r_eff=0.1114, R: 4.26%→1.24%, n_ideal=√1.52=1.233 all verified |
| 7.9-1 Grating resolving power | Inst-07 | PASS — N=60,000, R=60,000, Δλ=8.3 pm, c·Δλ/λ≈5 km/s all verified |
| 8.5-1 Michelson displacement | Inst-07 | PASS — ΔL=Nλ₀/2=3.164 mm verified |
| 9.1-1 200-mm refractor | Inst-08 | PASS — θ_R=0.692″, M≈173×, plate scale 103.1″/mm, exit pupil 1.16 mm verified |
| 10.2-1 Dielectric stack | Inst-08 | PASS — admittance recursion, Y_eff≈2.38×10⁴, R≈99.98%, stop band ≈0.30 verified |
| 10.6-1 Fiber single-mode check | Inst-08 | PASS — NA=0.1257, V=2.089<2.405, V(1310 nm)≈2.47 just above cutoff verified |
| 12.1-1 Rayleigh/Sparrow/OTF | Inst-09 | PASS w/ MODERATE erratum — headline values correct; connecting algebra has factor-2 slip (E-02) |
| 12.2-1 Isoplanatic angle | Inst-09 | FAIL w/ MODERATE erratum — θ₀=0.648″ correct; linear patch conversion wrong by ~3× (E-01) |

### A.2 Spot-checks of laws, constants, and claims

- **Fresnel coefficients, Brewster angle** tanθ_B=n₂/n₁, **critical angle** θ_c=arcsin(n₂/n₁), **Malus** I=I₀cos²θ, **thin-film** conditions, **Newton's rings** r_m=√(mλR), **grating** mλ=d(sinθ_i±sinθ_m) and R=mN, **Abbe** d_min=λ/(2NA), **Airy** first zero 1.22λ/D (zeros 3.8317/7.0156/10.1735), **étendue/radiance conservation**, **Kirchhoff** α=ε, **Wien** b=2.898×10⁻³ m·K, **Planck** formula form, **Sellmeier** form, **fiber** NA/V-number/FBG λ_B=2n_effΛ, **Sagnac FOG** Δφ=4πRLΩ/(λc) (verified equivalent to 8π²NR²Ω/λc for N-turn coil), **isoplanatic** θ₀≈0.314r₀/h̄, **r₀∝λ^{6/5}**, **Strehl/Maréchal** S≈exp[−(2πσ_W/λ)²], σ_W≲λ/14, **OTF cutoff** f_c=2NA/λ — all consistent with standard references (Born & Wolf, Hecht, Mahajan, Roddier, McCluney). Level A claims are appropriately sourced.
- **Constants:** CODATA 2022 values exact and correctly quoted (c, h, e, k_B, σ=5.670374419×10⁻⁸, Wien b=2.897771955×10⁻³); K_cd=683 lm/W @540 THz correct per BIPM 2019; V(λ) sample values 0.038@450 nm / 0.107@650 nm correct; photopic peak 555 nm, scotopic 507 nm correct.
- **Representative Level-C values** (MgF₂ n=1.38, BK7 indices, quartz Δn≈0.009, sucrose 66.5°/dm/(g/mL), quartz 21.7°/mm, fiber n₁=1.4682/n₂=1.4628, dispersion ~17 ps/(nm·km)@1550 nm, seeing ~1″, r₀=10 cm, h̄=10 km, candle ~1800 K, filament ~2700–3000 K) are all within accepted catalog ranges and consistently flagged Level C. No fabricated constants found.
- **Historical claims** (Young 1801 read/1802 published, Fresnel memoirs 1815–1827, Poisson spot 1818–19, Fizeau 1849 c≈3.15×10⁸ m/s, Foucault 1850, Michelson–Morley 1881/1887, Michelson–Pease 1921 Betelgeuse ≈0.047″, Fabry–Pérot 1899, Abbe 1873, Zernike 1934, Hardy 1986, Noll 1976) verified accurate.
- **One historical overstatement found** — see E-05 (§14.3, "parts per million in the nineteenth century").

### A.3 Issues found by severity

**CRITICAL:** none.

**MAJOR:** none.

**MODERATE:**

- **E-01 — Inst-09 §12.2-1, linear isoplanatic patch conversion wrong by ~3×.** θ₀=3.14×10⁻⁶ rad is correct and 0.648″ is correct, but at L=10 kpc=3.1×10²⁰ m the patch is s=θ₀L≈9.7×10¹⁴ m ≈ **0.031 pc ≈ 6,500 AU**, not "≈0.01 pc ≈ 2,000 AU" as stated (Inst-09 line ~352). The qualitative conclusion ("tiny patch; MCAO required") is unaffected. *Correction:* fix the conversion in the worked example and its session-record summary.
- **E-02 — Inst-09 §12.1-1, factor-2 slip in Step 3 algebra.** With f=500 mm and f_c=364 mm⁻¹, the image-plane period 1/f_c=2.75 µm subtends 1/(f·f_c)=5.5 µrad at the focal plane, while the object-space cutoff angle λ₀/(2NA)=2.75 µrad is a different quantity. The text equates "1/(f·f_c) ≈ λ₀/(2NA)" — off by 2×. The three reported numbers (1.38″, 1.07″, 0.57″) are each individually correct under their stated definitions, so the error is confined to the connecting algebra. *Correction:* state that the image-plane period and the object-space cutoff angle are related by the focal length, not equal.
- **E-03 — Inst-03 §4.9-1, solar angle mislabeled (carried into Inst-04 §5.9.3).** "α_sun ≈ 0.53° … (angular radius)" — 0.53° is the Sun's angular **diameter**; the radius is ≈0.265° (4.63×10⁻³ rad). The 72 µm coherence width is numerically correct because the coefficient pairing (1.22λ/diameter ≡ 0.61λ/radius) absorbs the error, but the label and the formula's α-convention are inconsistent with Inst-08 §10.3 which explicitly calls α the angular radius. *Correction:* relabel 0.53° as angular diameter or use 0.265° as radius with the matching coefficient.
- **E-04 — Inst-04 §5.9.3, maximum solar concentration figure inconsistent.** "C_max = n²/sin²θ_sun ≈ 46,000 for n=1.5 and the Sun's 0.53° angular radius." With θ_sun=0.265° (true radius) and n=1.5, C_max≈105,000; with the quoted 0.53° and n=1.5, ≈26,300; the value ≈46,000 corresponds to n=1 (air), not n=1.5. Two input errors compound into a wrong headline number. *Correction:* restate as C_max≈n²/sin²θ_sun with θ_sun≈0.265°; give ≈1.05×10⁵ for n=1.5 (or ≈4.6×10⁴ for n=1).
- **E-05 — Inst-10 §14.3, historical precision overstatement.** "The Fizeau–Foucault light-speed measurements fixed c to parts per million in the nineteenth century." Fizeau (1849) achieved ~0.5% and Foucault (1850/1862) ~0.3% — i.e., thousands of ppm, not ppm. Parts-per-million accuracy required 20th-century rotating-mirror methods (Michelson, 1920s–30s). *Correction:* change to "of order 10⁻³ relative" or attribute ppm-level to later interferometric/rotating-mirror work.
- **E-06 — Part-13 glossary condensed to ~150 terms vs the ~250-term plan target.** Documented and flagged in metadata and §13.1, but it is a genuine plan shortfall: roughly 100 planned glossary terms (e.g., dedicated entries for lesser-used instruments, radiometric sub-quantities, fiber-mode terminology, AO-specific terms) are absent. *Correction:* expand glossary in an errata installment or formally re-baseline the target with justification.
- **E-07 — Inst-06 §7.2-1, depth-of-focus parenthetical inconsistent with its own formula.** "±2λN² ≈ ±0.1–0.2 mm for a fast lens": for f/2 (N=2, λ=0.55 µm) this gives ±4.4 µm, not 0.1–0.2 mm; the quoted range corresponds to N≈10. *Correction:* fix the example f-number or the quoted range.
- **E-08 — Inst-04 §5.10.1 stale sourcing statement.** Claims "Kirchhoff's original papers … no Tier-1 key in bibliography, per standing convention," but B89–B91 (three Kirchhoff primaries) were added 2026-11-24 and are cited in Inst-07 §8.4 and Inst-10 §14.1/15.1. The claim is now false. *Correction:* update §5.10.1 to cite [D14-B89]–[D14-B91].

**MINOR:**

- **E-09 — Inst-03 §4.8-1:** critical angle quoted as 41.3°; arcsin(1.0003/1.52)=41.15° (Inst-06 §7.1.4 correctly gives 41.1°). Cross-installment inconsistency.
- **E-10 — Inst-07 §7.6.2:** "blue (~450 nm) scattered ~4.9× more strongly than red (~700 nm)" — (700/450)⁴≈5.9×; 4.9× corresponds to ≈470/700 nm. Order-of-magnitude claim unaffected.
- **E-11 — Inst-06 §7.1.4:** water critical angle 48.8°; arcsin(1/1.333)=48.6° (48.8° corresponds to n≈1.33). Borderline rounding.
- **E-12 — Inst-08 Inst-08 continuity record:** worked example 10.2-1 recorded as "R≈99.96%"; the installment text computes R≈0.99983≈99.98%. Trivial discrepancy.
- **E-13 — Inst-10 §15.1:** register cites keys as "[B1]"–"[B92]" while §15.5 defines the convention as "[D14-Bnn]". Cosmetic inconsistency.
- **E-14 — Inst-09 §13.6 timeline:** "1999 — Fabry–Pérot/AO/VLTI mature; EHT era begins" — VLTI first fringes were 2001 and EHT results 2019; the row is loosely dated.
- **E-15 — TOC duplicate numbering:** `plan/TOC_AND_ALLOCATION.md` lists both "10.8 Interferometric arrays" and "10.8 Optical testing advanced" (lines 146–147). The treatise correctly renumbered optical testing to §10.9; the plan file retains the collision.
- **E-16 — Inst-09 §12.2-1 Step 3:** r₀≈20 cm at 1 µm vs λ^{6/5} scaling of 10 cm@500 nm gives ≈23 cm. Within Level-C tolerance but slightly low.
- **E-17 — Metadata hygiene:** `00_metadata.json` `known_limitations` contains the stale duplicated entry "Installments 8–10 pending; Parts 11–15 incomplete" (twice); should be pruned on status update.

---

## B. Mathematical integrity report

- All 12 worked examples dimensionally verified; unit checks present in each.
- Equation index E-01–E-80 audited: Snell, Fresnel form, thin-lens 1/s+1/s′=1/f, lensmaker, vergence, mirror, ABCD det M=1, Helmholtz k=nω/c, eikonal |∇S|²=n², ray equation, paraxial wave eq., q-parameter 1/q=1/R−iλ/(πnw²), z_R=πnw₀²/λ, Collins integral, Huygens–Fresnel, interference, Young β, thin-film, Fresnel number, Airy [2J₁(ρ)/ρ]², Rayleigh 1.22λ/D, grating, R=mN, Abbe sine/resolution, Malus, inverse-square, Lambert, radiance/étendue, Kirchhoff α=ε, Planck, Wien, Stefan–Boltzmann, group index n_g=n−λdn/dλ, Jones/Stokes/Mueller, index ellipsoid, wave-plate retardance, optical activity, prism deviation/dispersion, Bouguer invariant, Seidel expansion, Petzval R_P=−nf, Strehl, Maréchal, LCA Δf≈fΔn/(n−1), van Cittert–Zernike γ=2J₁(x)/x, Schell model, coherence-mode expansion, Rayleigh λ⁻⁴, size parameter x=2πa/λ, fiber NA/V<2.405/FBG, OTF/autocorrelation, interferometer readout N=2ΔL/λ, stellar visibility, closure phase, Fried r₀∝λ^{6/5}, isoplanatic θ₀, characteristic matrix, stop band, FTS interferogram, Sagnac FOG, confocal axial, plate scale, exit pupil, BRDF, generalized Snell, photopic conversion — all match standard forms.
- Two algebraic slips found (E-02 factor 2; E-01 unit conversion ×3) — both in Inst-09 worked examples; neither propagates to any law statement elsewhere.
- Internal consistency: Petzval sign convention R_P=−nf (Cartesian, §4.1) now formally archived in §13.7 and consistent across Inst-07/08/09; wave-plate/retardance and activity formulas identical in §4.x, §6.x, §7.5, §13.2.
- Sign-convention and phasor-convention caveats (e^{−iωt}/e^{+ikz}) are stated and consistent.

## C. Coverage and completeness report

- **All 15 parts present**, all TOC subsections instantiated (§§1.1–15.5 verified against `TOC_AND_ALLOCATION.md`).
- Installment/part mapping matches the ACTUAL MAPPING reconciliation note; word total 77,006 = sum of installment counts (+2.7% over target — within tolerance, no padding detected).
- **Deviations from plan:** (a) Part-13 glossary condensed ~150 vs ~250 terms (E-06); (b) Inst-01/Inst-02/Inst-06/Inst-07/Inst-09 word counts deviate from per-installment estimates but cumulative target met; (c) TOC §10.8 numbering collision resolved in treatise (E-15); (d) Part 15 converts bibliography to tier register in-place rather than duplicating — acceptable per BIBLIOGRAPHY usage note.
- **Boundary discipline:** D15 (laser/nonlinear/quantum), D11/D12 (Maxwell/Mie/waveguides), D31 (astronomy science), D43 (telecom), D44 (AMO), D45/D40 (X-ray/synchrotron), D28 (materials/colorimetry), D37 (turbulence physics), D42 (computational methods) boundaries consistently drawn and tabulated in §11.7 — strong compliance.
- **Open problems (§12):** all eight TOC items present with Level A–E classification (§12.8) — complete.

## D. Source verification report

- **All 92 bibliography keys resolve.** Every `[D14-Bnn]` cited in installments maps to an entry in `plan/BIBLIOGRAPHY.md` (verified by exhaustive key sweep: B01–B92 all defined, all cited).
- **B85–B92 gap-fill verified:** Euler *Nova theoria* (E88, Opuscula 1746), Hero *Catoptrics* (Schmidt–Nix Teubner 1900, attribution debated — correctly flagged), Biot memoirs t.1/t.2 (1812–14, 1817–18), Kirchhoff Fraunhofer-lines (Sitzungsber. 1860; Pogg. Ann. 109:148), Kirchhoff α=ε papers (Sitzungsber. 1860; Ann. Phys. 109:275, DOI 10.1002/andp.18601850205), Kirchhoff–Bunsen (Ann. Phys. 110:161, DOI 10.1002/andp.18601860602) — all real, correctly cited, DOIs plausible.
- **Kirchhoff-1862 omission: INTENTIONAL and properly documented** in BIBLIOGRAPHY.md line 117, Inst-10 §15.1 gap-fill note, and §15.5 rule 4 ("must not be cited"). Verified — not an accidental gap. The α=ε content is carried by B90/B91.
- **Inst-09 key corrections verified clean:** the B10→B47 (acoustics analogy → Lipson) and B28→B45 (materials boundary → Born–Wolf) corrections were applied; residual B10 citations in Inst-09 are all for Huygens wave formalism (correct target), and B28 does not appear in Inst-09. No residual miscites found.
- **Wolf coherence primaries remain absent** — flagged Level B throughout (§6.6, §7.3.5, §7.8.2, §8.6, §10.3, §11.x, §12.x, §13.x). This is a documented, consciously-deferred gap; see E-06-adjacent note in G.
- **No fabricated or unverifiable references found.** Tier-3/4 institutional entries (CODATA, CIE, SPIE/Optica, IAU, BIPM, arXiv) are appropriate as archival sources.

## E. Missing topics and sections

- Glossary expansion to ~250 terms (E-06) — the only substantive plan shortfall.
- Wolf primary papers (E. coherence theory) — optional gap-fill; all affected claims already capped at Level B.
- No missing fundamental topics, subdisciplines, experiments, or open problems detected relative to the TOC and MASTER_DIRECTIVE requirements.

## F. Recommended corrections (errata list — do not rewrite installments silently)

Apply as a dated errata note `audit/PHYS-D14_ERRATA.md` or corrected re-issue of affected worked examples:

1. **E-01:** Inst-09 §12.2-1 — correct patch to ≈0.03 pc ≈ 6,500 AU (or restate with consistent units).
2. **E-02:** Inst-09 §12.1-1 Step 3 — separate image-plane period (1/f_c=2.75 µm) from object-space cutoff angle (λ/2NA=2.75 µrad); remove the erroneous equality.
3. **E-03:** Inst-03 §4.9-1 — relabel 0.53° as angular diameter (or use 0.265° radius); same fix wherever "0.53° angular radius" appears (Inst-04 §5.9.3, Inst-03 session record).
4. **E-04:** Inst-04 §5.9.3 — C_max: state θ_sun≈0.265° and give ≈1.05×10⁵ for n=1.5 (≈4.6×10⁴ for n=1).
5. **E-05:** Inst-10 §14.3 — replace "parts per million in the nineteenth century" with ~10⁻³ relative accuracy; reserve ppm for 20th-century methods.
6. **E-06:** Expand §13.1 glossary toward the ~250-term plan target, or record a formal re-baseline decision.
7. **E-07:** Inst-06 §7.2-1 — fix depth-of-focus parenthetical (f-number or range).
8. **E-08:** Inst-04 §5.10.1 — update Kirchhoff sourcing to [D14-B89]–[D14-B91].
9. **E-09–E-17:** minor corrections as listed (critical-angle rounding ×2, Rayleigh-ratio wavelengths, record-vs-text R value, citation-key style, timeline date, TOC numbering note, r₀ scaling, metadata cleanup).
10. **Open decision:** either add Wolf coherence primary keys (e.g., Wolf 1948/1954/1955 Proc. R. Soc./Nuovo Cimento papers) to BIBLIOGRAPHY and upgrade the flagged Level-B citations, or record a formal waiver accepting textbook-level sourcing for coherence theory.

## G. Final readiness assessment

**Verdict: `audited_with_flags` — ready for COMPLETE (audited) status after errata application or explicit waivers.**

- No CRITICAL or MAJOR issues. The treatise is scientifically sound: every law statement, equation, and worked example except the Inst-09/Inst-04/Inst-10 items above verified against standard references; all citations resolve; boundaries are disciplined; epistemic Level A–E tagging is applied consistently and honestly (Level C flags are pervasive and appropriate for representative constants).
- The eight MODERATE items are localized numerical/documentation errors — none undermines a law, derivation, or structural claim. They should be corrected via the errata mechanism before or concurrent with the status change, per AUDIT_PROMPT ("corrections as errata installments or dated correction notes").
- Recommended status transition: `installments_complete_audit_pending` → **`audited_with_flags`** now; → **`complete_audited`** once E-01–E-08 are applied as errata (E-06 glossary and Wolf gap may be waived with written justification if expansion is deferred).
