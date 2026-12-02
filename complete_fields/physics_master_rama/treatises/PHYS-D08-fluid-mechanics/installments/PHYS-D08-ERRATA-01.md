---
title: "PHYS-D08 — ERRATA 01: Audit Corrections (dated correction notes)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/installments/PHYS-D08-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Basis:** `audit/PHYS-D08_AUDIT.md` (ERRATA list E1–E7, findings A1–A10) and `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` · **Authority:** per `standards/STANDARDS_ADDENDUM.md` §S4, corrections are applied as dated errata files; **installment prose is NOT silently rewritten**. Where an installment statement is wrong, this document is authoritative until a revision pass incorporates the corrections inline. Bibliography keys B120–B123 were appended to `plan/BIBLIOGRAPHY.md` (Tier 5) as part"
---
# PHYS-D08 — ERRATA 01: Audit Corrections (dated correction notes)

**Date:** 2026-11-24 · **Basis:** `audit/PHYS-D08_AUDIT.md` (ERRATA list E1–E7, findings A1–A10) and `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` · **Authority:** per `standards/STANDARDS_ADDENDUM.md` §S4, corrections are applied as dated errata files; **installment prose is NOT silently rewritten**. Where an installment statement is wrong, this document is authoritative until a revision pass incorporates the corrections inline. Bibliography keys B120–B123 were appended to `plan/BIBLIOGRAPHY.md` (Tier 5) as part of E4.

---

## E1 (MAJOR) — Verified-incorrect historical statements in early installments

**E1.1 — Johann I Bernoulli, *Hydraulica* publication date.**
- *Original claim:* "unpublished until 1829" / "published posthumously in 1829" — `installments/PHYS-D08-Inst-01.md` §2.3 (line ~200) and `installments/PHYS-D08-Inst-02.md` §2.17 "The Bernoulli priority" (line ~205).
- *Correct value:* First publication **1743** (Marc-Michel Bousquet, Lausanne/Geneva; title page antedated "Anno 1732"; reprinted in *Opera Omnia* IV, 1743, pp. 387–493; English translation Carmody & Kobus, Dover 1968) [D08-B94]. The "1829" figure is not supported by any bibliographic record; Darrigol, *Worlds of Flow* [D08-B55] §1.2 documents the 1742/1743 publication.
- *Also correct:* the claim that Johann I "anticipated" Daniel's pressure–velocity ideas is itself only partially accurate — the *Hydraulica* treats efflux and pressure in vessels but does not state the modern p + ½ρu² form; the priority language in both passages should be softened to "related earlier work on pressure and efflux." (Level B historiography; [D08-B55], [D08-B94].)
- *Evidence level:* A (bibliographic record verified).

**E1.2 — Kirchhoff 1868 boundary-layer precursor — UNVERIFIED, DO NOT CITE.**
- *Original claim:* "Gustav Kirchhoff had derived the boundary-layer equations in 1868 for a different problem" — `installments/PHYS-D08-Inst-02.md` §2.17 "The boundary-layer priority" (line ~203).
- *Correct status:* UNVERIFIED. Searches found only Kirchhoff's free-jet paper "Zur Theorie freier Flüssigkeitsstrahlen," *J. Reine Angew. Math.* 70 (1869), 289–298, which concerns free-streamline surfaces, not a thin viscous layer. No 1868 boundary-layer precursor could be matched to a verifiable publication (`audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, "Skipped").
- *Correction:* delete the Kirchhoff clause, or replace with: "precursors to the thin-shear-layer approximation include Boussinesq's 1877 thin-layer treatment [D08-B97]; Kirchhoff's 1869 free-jet theory [unverified as a boundary-layer precursor — do not cite]." The Boussinesq 1877 claim itself is verified [D08-B97].
- *Evidence level:* A for the negative finding (documented search); claim withdrawn pending a verifiable citation.

**E1.3 — "Richardson's 1926 poem."**
- *Original claim:* "Richardson's 1926 poem" — `installments/PHYS-D08-Inst-02.md` §2.17 "The turbulence-theory priority" (line ~207). (Inst-07 §7.9 correctly cites 1922 [D08-B112].)
- *Correct value:* **1922** — the verse is from Lewis Fry Richardson, *Weather Prediction by Numerical Process*, Cambridge University Press, 1922 [D08-B112].
- *Evidence level:* A (bibliographic record verified).

**E1.4 — Hugoniot venue.**
- *Original claim:* "Hugoniot in Comptes rendus notes (1887–1889)" — `installments/PHYS-D08-Inst-02.md` §2.13 "Shock theory" (line ~163).
- *Correct value:* the full memoir is Pierre-Henri Hugoniot, "Sur la propagation du mouvement dans les corps et spécialement dans les gaz parfaits," *Journal de l'École polytechnique* tomes 57 (1887), 1–97; 58 (1889), 1–125 [D08-B100]. The *Comptes rendus de l'Académie des sciences* items are 1885–1886 announcements only, not the memoir.
- *Evidence level:* A (bibliographic record verified).

*Status:* all four corrections are ALREADY APPLIED in prose wherever the works are re-invoked from Inst-03 onward (Inst-03 continuity record lines ~436–439 documents this); the defect is confined to the four locations above in Inst-01/Inst-02. A revision pass should apply E1.1–E1.4 inline; until then this errata governs.

---


![PHYS-D08 Fluid Mechanics and Hydrodynamics: Poiseuille pipe flow u(r)=2ū(1−r²/R²)](assets/plots/poiseuille.png) <!-- asset:PHYS-D08-poiseuille.png -->
## E2 (MAJOR) — Energy equations in §5.3 and the §5.14 catalog

**E2.1 — Total-energy equation double-counts gravitational work.**
- *Original claim* (`installments/PHYS-D08-Inst-04.md` §5.3, line ~282):
  ρ D/Dt(e + ½u² + gz) = ∇·(k∇T) + Φ + ρ**u**·**g** + ẇ.
- *Problem:* the material derivative of the potential term already supplies the gravity work, since D(gz)/Dt = **g**·**u**. Keeping both gz on the left and ρ**u**·**g** on the right counts the same work twice.
- *Corrected form (either equivalent convention):*
  - (a) retain gz in the specific energy and REMOVE the explicit gravity source: ρ D/Dt(e + ½u² + gz) = ∇·(k∇T) + Φ + ρ**u**·**f**_nongrav + ẇ_ext, where **f**_nongrav is any non-conservative body force per unit mass; for gravity alone the ρ**u**·**g** term is absent; OR
  - (b) drop gz from the left and keep the body-force source: ρ D/Dt(e + ½u²) = ∇·(k∇T) + Φ + ρ**u**·**g** + ẇ_ext.
  Here ẇ_ext denotes external work per unit mass excluding gravitational potential work (unit conversion: the printed equation's per-volume ẇ must be divided by ρ for consistency — the original mixes per-mass LHS with per-volume sources and should be read per unit mass throughout).
- *Verification:* Landau–Lifshitz *Fluid Mechanics* §6 [D08-B41]; White *Viscous Fluid Flow* [D08-B43]. Derivation: dot the momentum equation with **u** to get the kinetic-energy equation; add the internal-energy equation; the body-force work ρ**u**·**g** = ρ D(gz)/Dt merges into the material derivative of gz.
- *Evidence level:* A (first-law derivation; textbook-verified).

**E2.2 — Internal-energy equation omits the compression-work term.**
- *Original claim* (`installments/PHYS-D08-Inst-04.md` §5.3, line ~298, and catalog row `installments/PHYS-D08-Inst-05.md` §5.14, line ~207):
  ρ De/Dt = ∇·(k∇T) + Φ.
- *Problem:* this is correct ONLY for incompressible flow (∇·**u** = 0). As written it contradicts §5.10's correct compressible form, ρDe/Dt = −p∇·**u** + Φ − ∇·**q** + ẇ (with **q** = −k∇T giving ∇·(k∇T) = −∇·**q**).
- *Corrected form:* ρ De/Dt = ∇·(k∇T) + Φ − p∇·**u** + ẇ. For an incompressible fluid ∇·**u** = 0 and it reduces to the printed form; for a calorically perfect gas, De/Dt = c_v DT/Dt converts it to the temperature form used in compressible-flow CFD — that sentence in §5.3 remains valid once the −p∇·**u** term is present.
- *Also correct the §5.14 catalog row* to: "Energy | ρDe/Dt = ∇·(k∇T) + Φ − p∇·**u** + ẇ | compressible; reduces to ∇·(k∇T)+Φ for ∇·u = 0 | Level A [D08-B41]".
- *Verification:* identical to §5.10 of the same treatise; Landau–Lifshitz [D08-B41].
- *Evidence level:* A.

---

## E3 (MODERATE) — Rayleigh-number critical values mislabeled/muddled

Correct catalog (Level A linear-stability result; Drazin–Reid [D08-B57]):
- **Free–free (both boundaries stress-free):** Ra_c = 27π⁴/4 ≈ **657.5**
- **Rigid–free (one rigid, one stress-free):** Ra_c ≈ **1100.6**
- **Rigid–rigid (both rigid):** Ra_c ≈ **1707.8 ≈ 1708**

Corrections to specific locations:
1. `installments/PHYS-D08-Inst-02.md` §2.9 (line ~111): "Ra_c ≈ 1708 for stress-free boundaries" → wrong; 1708 is rigid–rigid. For stress-free (free–free) boundaries Ra_c ≈ 657.5; rigid–rigid gives ≈1708.
2. `installments/PHYS-D08-Inst-02.md` index (line ~390): "(Ra_c ≈ 1708 stated)" → annotate boundary-condition dependence.
3. `installments/PHYS-D08-Inst-03.md` table (line ~127): "Ra>1708 Bénard convection" → imprecise; use Ra > Ra_c with Ra_c = 657.5–1708 by boundary conditions.
4. `installments/PHYS-D08-Inst-03.md` Worked Example 3.3 (line ~137): "1708 the classical value and ≈1100–1708 depending on boundary conditions" → replace with the three values above; the conclusion (Ra ≈ 9.2×10³ exceeds all cases → unstable) is unaffected.
5. `installments/PHYS-D08-Inst-07.md` §7.10.4 (line ~278): "for rigid, stress-free boundaries Ra_c = 27π⁴/4 ≈ 657.5 (the classical result for two rigid boundaries with one free)" → double mislabel: 27π⁴/4 ≈ 657.5 is the FREE–FREE value; the rigid–free value is ≈1100.6; two rigid boundaries give ≈1708.
6. `installments/PHYS-D08-Inst-07.md` Worked Example 7.10 (line ~292): "For the free–rigid case (Ra_c ≈ 657.5) ΔT_c ≈ 0.040 K" → mislabeled; 657.5 is free–free (ΔT_c ≈ 0.040 K correct for that case); rigid–free (Ra_c ≈ 1100.6) gives ΔT_c ≈ 0.104 × 1100.6/1708 ≈ 0.067 K.
7. `installments/PHYS-D08-Inst-07.md` index (lines ~366–367): "Ra_c ≈ 1708 (rigid-rigid), Ra_c = 27π⁴/4 ≈ 657.5 (free-rigid)" → "(free-free)".

*Evidence level:* A (Chandrasekhar [D08-B75]; Drazin–Reid [D08-B57]).

---

## E4 (MODERATE) — Bibliography gap-fill B120–B123 (DONE)

Four named primaries now have verified bibliography keys appended to `plan/BIBLIOGRAPHY.md` Tier 5:

| Key | Work | Where invoked |
|-----|------|---------------|
| B120 | Hiemenz 1911 (Dinglers Polytechnisches Journal 326, 321–410; Göttingen dissertation) | Inst-04 §4.9 stagnation flow |
| B121 | Homann 1936 (Forschung im Ingenieurwesen 7; ZAMM 16, DOI 10.1002/zamm.19360160304) | Inst-04 §4.9 stagnation flow |
| B122 | Arnol'd 1965 Doklady 162, 975–978 + 1966 Izv. Vyssh. Uchebn. Zaved. Mat. Nauk 54, 3–5 (AMS Transl. (2) 79 (1969), 267–269) | Inst-04 §4.10; Inst-07 §7.10.1 |
| B123 | Rayleigh 1917, Phil. Mag. Ser. 6, 34(200), 94–98, DOI 10.1080/14786440808635681 | Inst-08 §7.14.2 collapse time |

**Key-mapping instruction for §15.6 and future revisions:** replace the prose citations "Hiemenz 1911; Homann 1936" with [D08-B120], [D08-B121]; "Arnold's stability theorem" with [D08-B122]; "Rayleigh 1917" collapse-time with [D08-B123]. All four verified against publisher/bibliographic records on 2026-11-24 (no skips).

**Fix "Three" → four:** `installments/PHYS-D08-Inst-09.md` §15.6 (line ~803) says "Three primary sources are flagged" but lists items containing FOUR works (Hiemenz/Homann counted as one item). Correct wording: "Four primary sources (five works counting Hiemenz and Homann separately) were flagged uncited; all are now resolved via B120–B123."

*Evidence level:* A (bibliographic verification via publisher/journal records and DOI).

---

## E5 (MODERATE) — Missing boiling/condensation preview (§7.14)

- *Original state:* TOC `plan/TOC_AND_ALLOCATION.md` §7.14 specifies "cavitation inception, bubble dynamics, damage; **boiling/condensation preview**" (line ~139; hierarchy lines ~677–680 "7.14 Cavitation and phase change … boiling and condensation preview"). `installments/PHYS-D08-Inst-08.md` §7.14 delivers §§7.14.1–7.14.2 (inception, cavitation number, bubble dynamics, collapse damage) with NO boiling/condensation content.
- *Correction:* either (a) add a short §7.14.3 "Boiling and condensation preview" (~300–500 words: the boiling curve — nucleate, transition, film boiling — and the critical heat flux; condensation as the reverse process with dropwise/filmwise modes; both are interfacial phase-change problems governed by the same Young–Laplace/capillary framework of §7.13, with detail deferred to D39 combustion/thermal domains and D06 thermodynamics), or (b) record an explicit deferral note in §7.14 stating the preview is deferred to a revision pass.
- *Status:* OPEN — requires a prose addition; flagged for next revision.
- *Evidence level:* editorial/coverage (TOC conformance), not a scientific error.

---

## E6 (MINOR cluster)

1. **Ekman depth viscosity — `installments/PHYS-D08-Inst-08.md` §7.12.3 (line ~168).** δ_E = √(2ν/f) "≈ 30–50 m in the ocean" implicitly uses turbulent/eddy viscosity ν_t ~ 0.05–0.1 m²/s; molecular ν ≈ 10⁻⁶ m²/s gives ~0.15 m. Correction: qualify ν as the *effective eddy viscosity* of the turbulent Ekman layer (Level B); molecular viscosity applies only to the laminar Ekman layer. Depth formula itself is correct.
2. **Garbled sentence — `installments/PHYS-D08-Inst-09.md` §9.6 (line ~120).** "…circulation sit at lower Re and often lower Mach of interest is irrelevant — the relevant regimes are viscous-dominated…" Rewrite: "…sit at low Re where Mach number is irrelevant — the relevant regimes are viscous-dominated, with compliance and active regulation; detailed physiology belongs to D38."
3. **Unpadded citation keys.** `[D08-B1]`–`[D08-B9]` appear ~57 times unpadded across installments while the declared convention is `[D08-Bnn]`. Keys resolve unambiguously; cosmetic normalization (`B1`→`B01` etc.) may be applied in any revision pass without scientific review.
4. **Duplicate worked-example label — `installments/PHYS-D08-Inst-06.md`.** "Worked Example 7.2" labels BOTH the metacentric-height example (§7.2.3, line ~141) and the Poiseuille capillary example (§7.3.2, line ~173). Correction: relabel the Poiseuille example "Worked Example 7.3" (matching §7.3) or "7.2b" (the audit's working alias). Related numbering note: labels run 7.1–7.2, then 7.7 (Inst-07), 7.10, 7.11 (Inst-08), 8.5, 9.4 — consistent with section numbers; only the 7.2 collision is an error.
5. **Poisson date convention — RESOLVED, no error.** Audit finding A10 suspected Inst-02's header lists "Poisson 1829." Verified: the header (line ~29) reads "Poisson 1831," consistent with B13 ("presented 1829, published 1831"). Body uses "entered in 1829" (§2.6) and "Poisson (1829)" (§2.17) as the presentation year — both correct and internally consistent. No correction required; the audit flag is discharged.
6. **Part-13 "condensed" archives vs TOC targets.** `installments/PHYS-D08-Inst-09.md` Part 13 delivers glossary, equation index, symbol index, and scientist roster in condensed form against fuller TOC targets (the ~250-term glossary target is approximately met). Within the 1,500-word Part-13 allocation this is acceptable; recorded here so the deviation is on the errata record rather than silent.

---

## E7 (MINOR) — Worked Example 9.4 friction-factor values

- *Original claim* (`installments/PHYS-D08-Inst-09.md` WE9.4, lines ~142–144): Swamee–Jain/Colebrook estimate f_D ≈ 0.0168; fully-rough asymptote quoted ≈ 0.0158.
- *Correct values* (Re = 2.55×10⁵, ε/D = 4.6×10⁻⁴, water): Colebrook iteration gives f_D ≈ **0.0182**; Swamee–Jain explicit gives ≈ **0.0183**; fully-rough asymptote [−2log₁₀(ε/3.7D)]⁻² = (7.81)⁻² ≈ **0.0164** (the printed 0.0158 appears to have used a slightly different roughness convention). The quoted f_D is ~5% low.
- *Knock-on:* Δh_f = f_D(L/D)u²/(2g) → ≈ 3.0 m ≈ 29.6 kPa (vs printed 2.78 m / 27.3 kPa); hydraulic power ≈ 600 W, shaft ≈ 0.86 kW (vs printed 545 W / 0.78 kW). All within the example's stated ±10–15% correlation tolerance; the physics and unit checks are correct.
- *Correction:* update the three numbers (f_D ≈ 0.018, fully-rough ≈ 0.0164, Δh ≈ 3.0 m) on next revision.
- *Evidence level:* B (engineering correlation recomputed).

---

## Disposition summary

| Erratum | Severity | Status |
|---------|----------|--------|
| E1 (4 historical statements) | MAJOR | Corrections specified; prose fix deferred to revision pass (already applied Inst-03 onward) |
| E2 (energy equations) | MAJOR | Corrected forms specified above; prose fix deferred |
| E3 (Ra_c labels) | MODERATE | Correct values catalogued; 7 locations listed |
| E4 (B120–B123) | MODERATE | **DONE** — keys appended to `plan/BIBLIOGRAPHY.md`; §15.6 "Three"→four fix specified |
| E5 (boiling/condensation) | MODERATE | OPEN — needs §7.14.3 addition or deferral note |
| E6 (minor cluster) | MINOR | All six items specified; A10/Poisson discharged as non-error |
| E7 (WE9.4 friction) | MINOR | Corrected values specified |

**Path to `complete_audited`:** apply E1–E3 and E5–E7 prose corrections in a revision pass (or formally accept flagged-with-known-limits), then re-run `audit/PHYS-D08_AUDIT.md` protocol. This errata file + B120–B123 gap-fill + `00_metadata.json` update complete the errata-application stage.
