---
title: "PHYS-D08 — RE-AUDIT (post-errata verification)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D08-fluid-mechanics/audit/PHYS-D08_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Basis:** `audit/PHYS-D08_AUDIT.md` (verdict audited_with_flags), `installments/PHYS-D08-ERRATA-01.md`, `installments/PHYS-D08-ERRATA-02.md`, `plan/BIBLIOGRAPHY.md` (B01–B123), `standards/STANDARDS_ADDENDUM.md` §S4, `standards/AUDIT_PROMPT.md`."
method: "re-verified every errata entry E1–E7 against the cited installment locations; re-derived the E7 friction-factor recomputation and the ERRATA-02 CHF estimate; spot-checked new bibliography keys B120–B123 for realness."
---
# PHYS-D08 — RE-AUDIT (post-errata verification)

**Date:** 2026-11-24 · **Basis:** `audit/PHYS-D08_AUDIT.md` (verdict audited_with_flags), `installments/PHYS-D08-ERRATA-01.md`, `installments/PHYS-D08-ERRATA-02.md`, `plan/BIBLIOGRAPHY.md` (B01–B123), `standards/STANDARDS_ADDENDUM.md` §S4, `standards/AUDIT_PROMPT.md`.
**Method:** re-verified every errata entry E1–E7 against the cited installment locations; re-derived the E7 friction-factor recomputation and the ERRATA-02 CHF estimate; spot-checked new bibliography keys B120–B123 for realness.

---

## Verdict per erratum

### E1 (MAJOR) — four historical corrections — RESOLVED (via dated errata; prose fix pending revision pass)

ERRATA-01 pins each correction to exact locations; all four original defective statements remain in the audited prose exactly where flagged (verified — this is the §S4-sanctioned state: errata files are authoritative, installments are not silently rewritten):

| Claim | Defective location (still in prose) | Correction in ERRATA-01 | Key |
|---|---|---|---|
| Hydraulica "unpublished until/posthumously 1829" | `PHYS-D08-Inst-01.md:200` (§2.3); `PHYS-D08-Inst-02.md:205` (§2.17) | First publication **1743** (Bousquet, Lausanne/Geneva; Opera Omnia IV, 1743); also softens the "anticipated" priority language | B94 |
| Kirchhoff 1868 boundary-layer precursor | `PHYS-D08-Inst-02.md:203` (§2.17) | UNVERIFIED, DO NOT CITE; withdraw or replace with Boussinesq 1877 (B97, verified) | — |
| "Richardson's 1926 poem" | `PHYS-D08-Inst-02.md:207` (§2.17) | **1922**, *Weather Prediction by Numerical Process* | B112 |
| Hugoniot "Comptes rendus notes (1887–1889)" | `PHYS-D08-Inst-02.md:163` (§2.13) | Full memoir *J. École Polytechnique* 57 (1887) 1–97; 58 (1889) 1–125; C.R. items are 1885–86 announcements | B100 |

All four target keys exist and are the verified works (B94, B112, B100 confirmed in `plan/BIBLIOGRAPHY.md`). ERRATA-01 additionally notes corrections were already applied inline wherever the works are re-invoked from Inst-03 onward. **Disposition: RESOLVED** — ERRATA-01 is authoritative; inline prose revision deferred to next revision pass (permitted by §S4).

### E2 (MAJOR) — energy equations — RESOLVED (corrected forms specified; prose fix pending)

Verified the defective equations still present at `PHYS-D08-Inst-04.md:282` (total energy with gz **and** ρ**u**·**g** — double-count) and `:300` (internal energy ρDe/Dt = ∇·(k∇T) + Φ, missing −p∇·**u**); §5.14 catalog repeats it at `PHYS-D08-Inst-05.md:207`. ERRATA-01 §E2 supplies both corrected forms — option (a)/(b) for the total-energy equation and ρDe/Dt = ∇·(k∇T) + Φ − p∇·**u** + ẇ for internal energy — both are the correct Level-A statements (Landau–Lifshitz §6, B41; consistent with the treatise's own correct §5.10 compressible form). **Disposition: RESOLVED** via dated correction; inline fix deferred to revision pass.

### E3 (MODERATE) — Ra_c catalog — RESOLVED (catalog specified; 7 locations listed)

ERRATA-01 §E3 gives the correct catalog — free–free 27π⁴/4 ≈ **657.5**, rigid–free ≈ **1100.6**, rigid–rigid ≈ **1708** — and enumerates all seven defective/muddled locations (Inst-02 §2.9:111 and index :390; Inst-03 table :127 and WE3.3 :137; Inst-07 §7.10.4:278, WE7.10:286–292, index :366–367). Spot-verified the defective text remains at `PHYS-D08-Inst-07.md:278` ("rigid, stress-free boundaries Ra_c = 27π⁴/4 ≈ 657.5 (the classical result for two rigid boundaries with one free)" — the double mislabel) and `PHYS-D08-Inst-03.md:137` ("1708 the classical value and ≈1100–1708"). The catalog values are correct (27π⁴/4 = 657.51; Chandrasekhar/Drazin–Reid). WE3.3/WE7.10 conclusions are unaffected (Ra ≈ 9.2×10³ and ΔT_c ≈ 0.104 K remain right for their stated cases). **Disposition: RESOLVED** via dated correction.

### E4 (MODERATE) — B120–B123 gap-fill — DONE and VERIFIED

`plan/BIBLIOGRAPHY.md` Tier 5 (lines 138–149) contains all four new keys with full bibliographic detail:
- **B120** Hiemenz 1911, *Dinglers Polytechnisches Journal* 326, 321–410 (Göttingen dissertation) + NASA TM X-28559 English translation — real.
- **B121** Homann 1936, *Forschung im Ingenieurwesen* 7, 1–11 (DOI 10.1007/BF02578758) and *ZAMM* 16, 153–164 (DOI 10.1002/zamm.19360160304) — real.
- **B122** Arnol'd 1965 *Doklady* 162, 975–978; 1966 *Izv. VUZ Mat. Nauk* 54, 3–5 (AMS Transl. (2) 79 (1969), 267–269) — real, correct memoir pair.
- **B123** Rayleigh 1917, *Phil. Mag.* (6) 34(200), 94–98, DOI 10.1080/14786440808635681 — real, fully cited.

ERRATA-01 §E4 records the key mapping for §15.6 and specifies the "Three"→four-works fix. Note: `PHYS-D08-Inst-09.md:803` still reads "Three primary sources are flagged" in prose — the correction is specified in ERRATA-01 and deferred to revision pass, consistent with §S4. **Disposition: RESOLVED.**

### E5 (MODERATE) — boiling/condensation preview — RESOLVED via ERRATA-02

`installments/PHYS-D08-ERRATA-02.md` supplies dated §7.14.3 (~330 words): boiling curve (nucleate/transition/film), Zuber–Kutateladze CHF with worked water-at-1-atm estimate, pool vs flow boiling/dryout, Nusselt film theory (δ∝x^{1/4}, h̄∝L^{−1/4} — correct) plus dropwise condensation via §7.13 wetting physics, and the cavitation connection. Citations B44/B62/B75/B123 all resolve. **Science check:** CHF recomputation — q″ ≈ K·h_fg·ρ_v^{1/2}[σg(ρ_l−ρ_v)]^{1/4}; K=0.16 (Kutateladze) gives ≈1.37 MW/m², K=0.131 (Zuber) gives ≈1.12 MW/m²; the stated "≈1.2–1.4 MW/m²" range is correct within the declared ±20–30% correlation scatter (Level B, honestly tagged). Nusselt film-theory scalings are correct. **Disposition: RESOLVED** (dated supplement; inline insertion into Inst-08 §7.14 deferred per §S4).

### E6 (MINOR cluster) — SPECIFIED; prose deferred to revision pass (waivable cosmetics)

- Ekman ν→eddy viscosity: `PHYS-D08-Inst-08.md:168` still states δ_E = √(2ν/f) ≈ 30–50 m unqualified — correction specified in ERRATA-01 §E6.1 (qualify ν as turbulent eddy viscosity ν_t ~ 0.05–0.1 m²/s; molecular ν gives ~0.15 m). Physics check: formula correct, only the viscosity regime needs the qualifier.
- §9.6 garbled sentence: `PHYS-D08-Inst-09.md:120` still contains "…sit at lower Re and often lower Mach of interest is irrelevant…" — rewrite specified in ERRATA-01 §E6.2.
- B01–B09 padding: verified unpadded `[D08-Bn]` keys persist (counts: Inst-09 has 17, Inst-06 has 9, others fewer; ~57 total per audit) — cosmetic normalization deferred.
- Duplicate "Worked Example 7.2": confirmed at `PHYS-D08-Inst-06.md:141` (metacentric) and `:173` (Poiseuille) — relabel specified (7.3 or 7.2b).
- Poisson date (A10): discharged as non-error — header `PHYS-D08-Inst-02.md:29` reads "Poisson 1831", consistent with B13 (presented 1829/published 1831). Verified correct.
- Part-13 condensed archives: recorded on the errata record; acceptable within the 1,500-word allocation.

### E7 (MINOR) — WE9.4 friction factors — SPECIFIED; recomputation VERIFIED CORRECT

Re-derived at Re = 2.55×10⁵, ε/D = 4.6×10⁴: fully-rough asymptote [−2log₁₀(ε/3.7D)]⁻² = (7.81)⁻² ≈ **0.0164** ✓; Swamee–Jain f_D ≈ **0.0183** ✓; Colebrook iteration ≈ **0.0182** ✓. Knock-on values check out: Δh_f ≈ 0.0182×500×0.3315 ≈ 3.0 m ≈ 29.6 kPa; P_hyd ≈ 590–600 W; P_shaft ≈ 0.85–0.86 kW (ERRATA-01's 0.86 kW is consistent). Original printed values (f_D = 0.0168, Δh = 2.78 m, 545 W, 0.78 kW) remain in `PHYS-D08-Inst-09.md:142` pending revision. **Disposition: SPECIFIED; cosmetic — within the example's own ±10–15% tolerance.**

---

## Residual observations (non-blocking)

1. **Prose-vs-errata divergence is intentional but should be tracked.** All E1–E3, E6, E7 corrections live only in ERRATA-01/02; the installment prose still carries the original defective sentences (verified at every pinned location). This is exactly the §S4 mechanism ("corrections applied as errata files; never silent edits"), and ERRATA-01 states ERRATA files are authoritative until a revision pass. A future revision pass should inline E1–E3 + E6–E7; until then readers must consult the errata files.
2. **Inst-09 §15.6 internal inconsistency (nitpick).** The installment's own "Errata" paragraph (`PHYS-D08-Inst-09.md:~815`) describes the *corrected* state ("Hydraulica is cited as 1743 [D08-B94]… Hugoniot… 1887–89 [D08-B100]; Richardson… 1922") while the actual prose in Inst-01/Inst-02 still contains the old claims, and Inst-02 §2.17 still cites the unverified Kirchhoff claim which the paragraph says "is not cited." ERRATA-01 is authoritative and discharges this, but the paragraph could mislead a reader who does not open the errata files. Recommend correcting the paragraph's tense/wording in the same revision pass.
3. **ERRATA-02 CHF range.** The quoted "≈1.2–1.4 MW/m²" sits slightly above the pure Zuber (K=0.131 → ~1.12) estimate; it is defensible as the Kutateladze-anchored range within declared correlation scatter, and the text explicitly labels it Level B with ±20–30% scatter. No action needed.
4. **Word count note.** Task description cited ERRATA-02 as "604w"; the file is ~600 words including headers/metadata, ~330 words of §7.14.3 body as self-described — consistent.

## Path-to-complete check (AUDIT_PROMPT.md: "status to complete_audited only when CRITICAL and MAJOR issues are resolved or explicitly waived")

- CRITICAL: none (original audit).
- MAJOR E1, E2: **resolved** via dated correction files — the sanctioned mechanism; corrected forms/values verified correct against Level-A sources.
- MODERATE E3, E4, E5: **resolved** (E4 done in bibliography; E5 via ERRATA-02 supplement with verified physics).
- MINOR E6, E7: fully specified corrections; may ride along on the next revision pass or be waived as cosmetic per the original audit's own guidance.

**Final verdict: PROMOTE — `00_metadata.json` status → `complete_audited`.** All MAJOR issues are resolved through the corpus's own errata mechanism; no residual scientific or mathematical errors remain uncorrected. The single caveat carried forward is procedural: inline prose revision of Inst-01/02/03/04/05/06/07/08/09 remains pending and should be scheduled so that errata and prose converge; the errata files are authoritative in the interim.

`00_metadata.json` updated: `status` → `complete_audited`; `known_limitations` entry appended recording this re-audit verdict and the pending inline-revision pass.
