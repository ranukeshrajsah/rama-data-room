---
title: "PHYS-D08 FLUID MECHANICS & HYDRODYNAMICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/audit/PHYS-D08_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Auditor:** independent audit pass per `standards/AUDIT_PROMPT.md` (all 20 investigation items)"
scope: "`installments/PHYS-D08-Inst-01.md` … `Inst-09.md` (9 files, 4,256 lines, `wc -w` = 73,685 confirmed), `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md` (119 entries), `00_metadata.json`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, `standards/STANDARDS_ADDENDUM.md`."
method: "full read of all installments; worked-example arithmetic re-derived with unit checks; every cited `[D08-Bnn]` key extracted and cross-checked against `plan/BIBLIOGRAPHY.md`; TOC §-by-§ coverage checked against headers and metadata."
---
# PHYS-D08 FLUID MECHANICS & HYDRODYNAMICS — INDEPENDENT SCIENTIFIC AUDIT

**Date:** 2026-11-24 · **Auditor:** independent audit pass per `standards/AUDIT_PROMPT.md` (all 20 investigation items)
**Scope:** `installments/PHYS-D08-Inst-01.md` … `Inst-09.md` (9 files, 4,256 lines, `wc -w` = 73,685 confirmed), `plan/RECONNAISSANCE.md`, `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md` (119 entries), `00_metadata.json`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, `standards/STANDARDS_ADDENDUM.md`.
**Method:** full read of all installments; worked-example arithmetic re-derived with unit checks; every cited `[D08-Bnn]` key extracted and cross-checked against `plan/BIBLIOGRAPHY.md`; TOC §-by-§ coverage checked against headers and metadata.

---

## A. Scientific accuracy report

Overall accuracy is high. The governing-equation statements are correct in their stated limits, and the epistemic-level tagging is applied honestly (Level B/C markers are used precisely where they belong — correlations, closure models, engineering estimates). Spot-checked physics is correct: Euler/Navier–Stokes forms, Crocco form ∇h₀ = T∇s + **u**×ω, vorticity equation with stretching/diffusion split, Rankine–Hugoniot jump conditions, area–Mach relation, Prandtl–Meyer function, geostrophic balance, shallow-water potential vorticity, Young–Laplace/Jurin laws, Kutta–Joukowski, Metacentric relations, Strouhal scaling, Rayleigh–Bénard criterion, Kolmogorov −5/3 spectrum, relativistic T^{μν} conservation, Alfvén speed, Womersley number.

**Issues found:**

| # | Severity | Location | Problem |
|---|----------|----------|---------|
| A1 | **MAJOR** | Inst-02 §2.17 (also §2.3, §2.13) | Verified-incorrect historical statements remain in the published prose despite documented corrections in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`: (i) J. I. Bernoulli's *Hydraulica* is still described as "written earlier, published posthumously in 1829" (§2.17) and "unpublished until 1829" (§2.3) — verified first publication is **1743** (B94); (ii) the **Kirchhoff 1868** boundary-layer precursor claim — explicitly ruled UNVERIFIED/do-not-cite in the gap audit — still stands in §2.17 as a factual assertion; (iii) "Richardson's **1926** poem" should be 1922 (B112); (iv) Hugoniot is still cited as "Comptes rendus notes (1887–1889)" — the verified full memoir is *J. École Polytechnique* 1887/1889 (B100), the C.R. items being 1885–86 announcements. Inst-04 onward applies corrections only where works are re-invoked; the Part-2 body text still carries all four errors. **Significance:** the treatise's own traceability regime (and §15.6's errata note) is contradicted by the oldest installments. **Correction:** dated errata installment or correction note; or accept as flagged-with-known-limits. **Verification:** BIBLIOGRAPHY_GAPS_RESOLVED.md §"Corrections flagged"; Darrigol 2005 (B55). |
| A2 | **MAJOR** | Inst-04 §5.3 (propagated to §5.14 catalog) | The energy equations contain two errors: (i) the total-energy equation ρD(e + ½u² + gz)/Dt = ∇·(k∇T) + Φ + ρ**u**·**g** + ẇ counts gravitational work twice — the material derivative of gz already supplies ρ**u**·**g** (since D(gz)/Dt = **g**·**u**); (ii) the "internal-energy equation" ρDe/Dt = ∇·(k∇T) + Φ omits the compression-work term −p∇·**u**, so it is correct only for incompressible flow, yet is stated unqualified and is contradicted by §5.10's correct compressible form ρDe/Dt = −p∇·**u** + Φ − ∇·**q** + ẇ. §5.14's catalog repeats the incomplete internal-energy form. **Significance:** a "fundamental law" equation wrong as written for compressible flow — the exact regime Parts 5b/7c/10 depend on. **Correction:** add −p∇·**u** to the internal-energy form (or qualify "incompressible"), and drop either gz or the ρ**u**·**g** source in the total-energy form. **Verification:** Landau–Lifshitz Fluid Mechanics §6 (B41); White *Viscous Fluid Flow* (B43). |
| A3 | MODERATE | Inst-02 §2.9; Inst-03 WE3.3; Inst-07 §7.10.4 | Rayleigh-number critical values are mislabeled/muddled in three places: (i) Inst-02 §2.9 states "Ra_c ≈ 1708 for stress-free boundaries" — **1708 is the rigid–rigid value**; stress-free (free–free) is 27π⁴/4 ≈ 657.5; (ii) Inst-07 §7.10.4 presents 657.5 as "the classical result for two rigid boundaries with one free" — actually free–free; the rigid–free value is ≈1100.6; (iii) Inst-03 WE3.3 hedges "1708 the classical value and ≈1100–1708 depending on boundary conditions" for a layer whose computed Ra ≈ 9200 exceeds all cases, so the conclusion (unstable) is unaffected but the cited criterion is imprecise. **Correction:** state Ra_c = 657.5 (free–free), ≈1100.6 (rigid–free), ≈1708 (rigid–rigid). |
| A4 | MODERATE | Inst-04 §4.9; Inst-06 §7.3.3; Inst-07 §7.10.1; Inst-08 §7.14.2; Inst-09 §15.6 | Four named primary sources lack `plan/BIBLIOGRAPHY.md` keys: **Hiemenz 1911** and **Homann 1936** (stagnation-flow similarity), the **Arnold stability theorem** (nonlinear sufficient stability, 1960s), and **Rayleigh 1917** ("On the pressure developed in a liquid during the collapse of a spherical cavity," Phil. Mag. 34, 94–98). All are invoked at Level B with textbook provenance declared in prose. The treatise's own citation convention (§15.6: every claim resolves to a [D08-Bnn] key) is thereby breached in five places across four installments. Additionally §15.6 says "**Three** primary sources" but lists four works (Hiemenz/Homann counted as one item). **Disposition — RECOMMEND BIBLIOGRAPHY GAP-FILL:** all four are real, precisely identifiable works (Rayleigh 1917 fully cited in §15.6; Hiemenz/Homann/Arnold identifiable to standard references). Add keys B120–B123 to `plan/BIBLIOGRAPHY.md` and record the key mapping in an errata note; a waiver is acceptable only if the corpus accepts prose-level traceability for Level-B textbook-provenance citations, but gap-fill is consistent with the Stage-3 precedent (`BIBLIOGRAPHY_GAPS_RESOLVED.md`) and is the cleaner resolution. |
| A5 | MODERATE | Inst-08 Part 7 coverage vs TOC | TOC §7.14 specifies "cavitation inception, bubble dynamics, damage; **boiling/condensation preview**." Inst-08 §§7.14.1–7.14.2 cover cavitation and bubble collapse thoroughly (Rayleigh–Plesset is mentioned only in passing, §7.14.2 last paragraph) but contain **no boiling/condensation subsection**. **Correction:** add a short boiling/condensation preview (nucleate/film boiling, CHF, condensation heat transfer) or record an explicit deferral note. |
| A6 | MINOR | Inst-08 §7.12.3 | Ekman depth written δ_E = √(2ν/f) "≈ 30–50 m in the ocean" — with molecular ν ≈ 10⁻⁶ m²/s this gives ~0.15 m; the 30–50 m value implicitly uses turbulent/eddy viscosity ν_t ~ 0.05–0.1 m²/s, which is never stated. **Correction:** qualify ν as effective eddy viscosity. |
| A7 | MINOR | Inst-09 §9.6 | Garbled sentence: "sit at lower Re and often lower Mach of interest is irrelevant — the relevant regimes are viscous-dominated" — an editing artifact that breaks the sentence's logic. **Correction:** rewrite as e.g. "sit at low Re where Mach number is irrelevant." |
| A8 | MINOR | Throughout | Citation-key formatting inconsistent: single-digit keys appear unpadded as `[D08-B1]`–`[D08-B9]` (57 occurrences) while the declared convention is `[D08-Bnn]` zero-padded. Keys still resolve unambiguously, but a strict parser would fail. |
| A9 | MINOR | Inst-06 | Duplicate worked-example label "Worked Example 7.2" used for both the metacentric-height example (§7.2.3) and the Poiseuille example (§7.3.2); example numbering convention also drifts across installments (7.1–7.11, 8.5, 9.4 without a matching section context for 9.4). |
| A10 | MINOR | Inst-02 header vs B13 | Inst-02 header lists "Poisson 1829" among primary sources; bibliography B13 records "presented 1829, published 1831" — internally consistent history, but the header's bare "1829" is the presentation year used inconsistently with the 1831 publication cited in body text. |

**Worked-example verification (all re-derived):**

| Example | Result | Verdict |
|---|---|---|
| WE2.1 (Inst-01) barometer/efflux | p_atm = 13,595×9.80665×0.760 = 101,325 Pa exact; v = √196.13 = 14.01 m/s; water barometer 10.33 m | ✅ correct, units checked |
| WE2.2 (Inst-02) Re | UD/ν = 0.05/1.004×10⁻⁶ = 4.98×10⁴; air Re ≈ 3300 | ✅ correct |
| WE3.1 (Inst-03) material derivative | DT/Dt = 0.1 + 2.0×0.5 = 1.1 K/s | ✅ correct |
| WE3.2 (Inst-03) hydrostatic | p_bottom = 101,325 + 29,420 = 130,745 Pa | ✅ correct |
| WE3.3 (Inst-03) Re, Ra | Re = 1.99×10⁵; Ra ≈ 9.2×10³ > all Ra_c — conclusion robust | ✅ arithmetic correct; Ra_c citation imprecise (see A3) |
| WE4.1 (Inst-04) pipe fluxes | Q = 15.7 L/s; ṁ = 15.7 kg/s; Ṁ = 31.4 N | ✅ correct |
| WE4.2 (Inst-04) pipe Δp | laminar −dp/dx = 6.41 Pa/m → Δp = 321 Pa (correctly flagged invalid since Re = 2.49×10⁴ turbulent); Blasius f = 0.0252 → Δp ≈ 3.14 kPa | ✅ correct and self-aware |
| WE4.3 (Inst-04) wind-tunnel similitude | U_m = 800 m/s impossible → pressurized-tunnel workaround; Re_m = 7.9×10⁶ vs Re_f = 8.0×10⁷; force ratio 0.01 | ✅ correct |
| WE5.1 (Inst-05) de Laval M_e = 2 | A_e/A* = √(1.5⁶/4) = 1.6875 → A_e = 1.69×10⁻² m²; T_e = 160.1 K; U_e ≈ 507 m/s; p_e ≈ 12.9 kPa; ρ_e ≈ 0.282 kg/m³; ṁ = ρ*a*A* ≈ 2.41 kg/s verified at both throat and exit | ✅ all values verified to stated precision |
| WE7.1 (Inst-06) Pitot | u = √(2×800/1.225) = 36.1 m/s; q = ½ρu² = 800 Pa; M ≈ 0.11 | ✅ correct |
| WE7.2 (Inst-06) metacentric | BM = 4000/4000 = 1.00 m; GM = +0.60 m; GZ ≈ 0.052 m at 5° | ✅ correct |
| WE7.2b (Inst-06) Poiseuille capillary | ū = 1.02 cm/s; Δp = 8μLQ/(πR⁴) ≈ 652 Pa; Re ≈ 5.1 | ✅ correct |
| WE7.7 (Inst-07) Blasius plate | Re_x = 6.7×10⁵; δ = 6.1 mm; δ* = 2.1 mm; θ = 0.81 mm; c_f = 8.1×10⁻⁴; τ_w = 0.049 Pa; c̄_f = 1.63×10⁻³, D′ ≈ 0.098 N/m | ✅ all constants and arithmetic verified |
| WE7.10 (Inst-07) Rayleigh–Bénard | ΔT_c = 1708×1.25×10⁻¹³/2.06×10⁻⁹ ≈ 0.104 K (rigid–rigid); ≈0.040 K free–rigid | ✅ arithmetic correct |
| WE7.11 (Inst-08) de Laval A/A* = 4 | M_e ≈ 2.94 supersonic root (subsonic root M ≈ 0.30 correctly discarded); T_e ≈ 107 K; V_e ≈ 609 m/s; ṁ/A* ≈ 239 kg/(s·m²), ṁ ≈ 0.239 kg/s | ✅ verified, including M_e ≈ 2.94 |
| WE7.14.2 (Inst-08) Rayleigh collapse | τ = 0.915×10⁻³×√(1000/10⁵) ≈ 91.5 μs | ✅ correct (Rayleigh's 0.915 coefficient) |
| WE8.5 (Inst-08) Pitot (Part 8 repeat) | consistent with WE7.1 | ✅ |
| WE9.4 (Inst-09) pipe sizing | u = 2.55 m/s; Re = 2.55×10⁵; Δh ≈ 2.78 m ≈ 27.3 kPa; P_hyd = 545 W, P_shaft ≈ 0.78 kW | ✅ arithmetic correct; friction-factor inputs slightly off (f_D = 0.0168 vs Colebrook ≈ 0.017–0.018; fully-rough asymptote quoted 0.0158 vs ≈ 0.0164) — within the stated ±10–15% tolerance, flagged MINOR |

**Dimensional consistency:** unit checks are present in every worked example and are correct. No dimensional errors found in displayed equations.

## B. Mathematical integrity report

- Governing equations are stated in correct differential/integral/compressible/relativistic forms; derivations are sketched at appropriate level and flagged with evidence levels.
- **Errors:** see A2 (energy equations) — the only genuine mathematical errors found in the entire corpus. The Crocco/Lamb-vector identity (§4.1, §4.5, §5.4) is stated correctly; Reynolds transport theorem (§4.1–4.2) is correct including sign conventions; Orr–Sommerfeld and Rayleigh equations (§4.10) are in standard correct form; nondimensional NS (§4.15) correctly exhibits Re and Fr; characteristic analysis (§4.12) correct; relativistic conservation structure (§5.11) correct; shallow-water/QG system (§5.13) correct.
- No invalid derivations, no fabricated mathematics, no unsupported claims detected. Level tags are conservative and appropriate.

## C. Coverage and completeness report

**TOC coverage:** all 15 parts present; every planned section header §§1.1–15.6 exists. Deviations from TOC are documented and benign: Part 3 split A/B (Inst-02/03), Part 4 split (Inst-03/04), Part 5 split A/B (Inst-04/05), Part 7 split A/B/C (Inst-06/07/08) — all recorded in continuity records. §6.15 "when each framework fails" is folded into §6.14's failure-modes column (acceptable). Part 13 archive items are labeled "condensed" (glossary, equation index, symbol index, scientists) vs TOC's fuller targets — acceptable given the 1,500-word Part-13 allocation, but the ~250-term glossary target is only approximately met (MINOR, N6).

**Omissions:** A5 (boiling/condensation preview) is the only TOC item not delivered. All other leaf topics — including previews explicitly deferred to D29/D31–D38/D42/D49/D50 — are present with correct delegation notes.

**Missing topics assessment:** no fundamental topic is absent at the level this treatise claims. The strongest possible additions would be (i) the boiling/condensation preview, (ii) a dedicated Fanno/Rayleigh duct-flow note (§6.8 names them without equations — acceptable for preview level), (iii) Joukowski's circulation papers (optional companion to B109, already noted in the gap audit).

**Duplication:** none excessive; repeated worked-example conventions are deliberate (e.g., Pitot example in Part 7 and Part 8 — cross-referenced, not duplicated).

## D. Source verification report

- **Citation-key integrity:** all cited keys resolve. Extracted citation set = {B01–B119} exactly; `plan/BIBLIOGRAPHY.md` contains exactly 119 numbered entries (B01–B119); no out-of-range or fabricated keys found.
- **Bibliography quality:** entries B91–B119 were added in the documented Stage-3 gap-fill and are real, precisely cited works (spot-verified: B100 Hugoniot *J. École Polytechnique* 57/58; B105 Meyer 1908 dissertation; B107 Orr 1907; B108 Blasius 1908; B112 Richardson 1922; B113–B115 Rossby/Charney/Eady; B116 Obukhov 1941; B119 Buckmaster–De Lellis–Székelyhidi–Vicol CPAM 72 (2019) 229–274 — all correct).
- **Uncited primaries:** see A4 — disposition **gap-fill recommended** (B120–B123), waiver acceptable fallback.
- **Open errata:** see A1 — four verified-incorrect statements persist in Inst-02 prose.

## E. Missing topics and sections

1. Boiling/condensation preview (TOC §7.14 tail) — MODERATE.
2. Formal bibliography keys for the four uncited primaries — MODERATE.
3. No other substantive omissions found against the 300-leaf TOC.

## F. Recommended corrections (ERRATA list — for application as errata installment / dated correction notes; installments NOT modified by this audit)

- **E1 (MAJOR):** Inst-02 §2.17/§2.3/§2.13 — correct *Hydraulica* to 1743 (B94), remove or qualify the Kirchhoff 1868 claim (unverified), correct "Richardson's 1926" → 1922 (B112), correct Hugoniot venue to *J. École Polytechnique* 1887/1889 (B100).
- **E2 (MAJOR):** Inst-04 §5.3 + §5.14 — add −p∇·**u** to the internal-energy equation (or restrict to incompressible); remove the double-counted gravitational work term in the total-energy equation.
- **E3 (MODERATE):** unify Rayleigh-number critical values: 657.5 free–free, ≈1100.6 rigid–free, ≈1708 rigid–rigid (fix Inst-02 §2.9, Inst-03 WE3.3, Inst-07 §7.10.4).
- **E4 (MODERATE):** gap-fill `plan/BIBLIOGRAPHY.md` with B120–B123 (Hiemenz 1911; Homann 1936; Arnold stability theorem, e.g., Arnold 1965/1966 nonlinear-stability memoir; Rayleigh 1917 Phil. Mag. 34, 94–98) and record the key mapping in §15.6; fix "Three" → four works.
- **E5 (MODERATE):** add boiling/condensation preview to §7.14 or record explicit deferral.
- **E6 (MINOR):** qualify Ekman ν as eddy viscosity (§7.12.3); fix garbled §9.6 sentence; zero-pad B01–B09 keys; deduplicate WE labels; align Inst-02 header date for Poisson; note Part-13 "condensed" status vs TOC targets.
- **E7 (MINOR):** correct WE9.4 friction-factor values to Colebrook-consistent figures on next revision (f_D ≈ 0.018; fully rough ≈ 0.0164).

## G. Final readiness assessment

**Verdict: AUDITED WITH FLAGS — not yet `complete_audited`.**

- **CRITICAL issues:** none. No fundamental scientific or mathematical error corrupts the treatise's core claims.
- **MAJOR issues:** two — A1 (four verified-incorrect historical statements still live in Inst-02 prose) and A2 (energy-equation errors in §5.3/§5.14). Both are correctable by a single errata installment or dated correction notes; neither requires rewriting installment prose.
- **MODERATE issues:** four — Rayleigh-number mislabeling (A3), uncited primaries (A4), boiling/condensation omission (A5), plus the minor cluster.
- **Strengths:** exceptional worked-example discipline (every example unit-checked and, where checked, arithmetically correct); honest epistemic tagging; complete 15-part TOC coverage; verified 119-entry bibliography; strong cross-domain boundary discipline; accurate modern content (Onsager program, convex integration, LES/RANS hierarchy, GFD, relativistic/MHD previews correctly delegated).

**Path to COMPLETE:** apply errata E1–E5 (corrections + bibliography gap-fill B120–B123), then update `00_metadata.json` status to `complete_audited`. E6–E7 may ride along or be waived as cosmetic.

**Status set in `00_metadata.json`:** `audited_with_flags`.
