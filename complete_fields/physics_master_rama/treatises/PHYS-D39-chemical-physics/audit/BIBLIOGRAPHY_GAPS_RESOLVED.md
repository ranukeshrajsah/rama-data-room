---
title: "PHYS-D39 — Bibliography Gaps Resolved (Audit)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D39-chemical-physics/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Scope:** `plan/BIBLIOGRAPHY.md` only; `00_metadata.json` and installments untouched."
---
# PHYS-D39 — Bibliography Gaps Resolved (Audit)

**Date:** 2026-11-24 · **Scope:** `plan/BIBLIOGRAPHY.md` only; `00_metadata.json` and installments untouched.

## Gap collection

Sources: SESSION CONTINUITY RECORDs at end of `installments/PHYS-D39-Inst-01/02/03.md`, `00_metadata.json` → `known_limitations`, and `plan/BIBLIOGRAPHY.md` self-notes.

Recorded gaps:
1. **BIB #66 (Wilson)** — entry carries a cross-check hedge (Inst-01 citation-keys note; Inst-02 record "cited only where clearly supported"; known_limitations "cross-check hedges"). The stated venue — *Chemical Kinetics*, Vol. 12, *Molecular Collision Dynamics*, RSC 1975, with "(Adv. Chem. Phys. 18 treatment, 1970)" — could not be confirmed by web verification.
2. **BIB #117 (JPL kinetics)** — hedged as "(Sander et al., JPL Publication series; current edition ~19-5, 2019)"; not cited in any installment (Inst-02/Inst-03 records explicitly note "#117 is not cited").
3. **MCTDH primary entry missing** — Meyer–Manthe–Cederbaum cited only at Level B via textbook coverage (Inst-02 §2.10; Inst-03 §4.12 "no dedicated primary-source entry exists"; known_limitations).

No other gaps were recorded in the continuity records or `known_limitations`.

## Entries added to `plan/BIBLIOGRAPHY.md`

| Key | Tier | Work | Status |
|-----|------|------|--------|
| **129** | 1 | Meyer, Manthe & Cederbaum, "The multi-configurational time-dependent Hartree approach," *Chem. Phys. Lett.* 165 (1990), 73–78, DOI 10.1016/0009-2614(90)87014-I | Verified (ScienceDirect + authors' group reference list at pci.uni-heidelberg.de) |
| **130** | 1 | Manthe, Meyer & Cederbaum, "Wave-packet dynamics within the multiconfiguration Hartree framework… NOCl," *J. Chem. Phys.* 97 (1992), 3199 | Verified (JCP first page; group reference list). End page omitted — not independently confirmed. |
| **131** | 2 | Wilson, "An introduction to classical and semiclassical molecular collision theory," in W. H. Miller (ed.), *Dynamics of Molecular Collisions, Part A* (Modern Theoretical Chemistry, Vol. 1), Plenum Press, 1976 | Verified venue/book (Springer MTC listing); **chapter page range not verified — omitted**. The RSC/Adv. Chem. Phys. 18 attribution in #66 remains unverified and is superseded by this entry. |
| **132** | 3 | Burkholder et al., "Chemical Kinetics and Photochemical Data for Use in Atmospheric Studies, Evaluation No. 20," *JPL Publication* 25-1, JPL, Pasadena, 2025, DOI 10.48577/jpl.KFQ0TZ | Verified (science.jpl.nasa.gov + NOAA CSL listing). Latest evaluation; supersedes hedged #117 pointer. |

## Skipped / unverified

- **#66 venue as printed** (RSC *Chemical Kinetics* Vol. 12 / Ashfold–Baggott–Compton eds., 1975): no confirming source found → not corrected in place; superseded by new entry #131. Left untouched per "do not fabricate."
- **#130 end page** (JCP 97, 1992): only first page 3199 verified → cited without end page.
- **#131 chapter page range**: commonly cited as pp. 367–424 but not verified in this pass → omitted rather than risk fabrication.
- MCTDH third paper (Manthe et al., *JCP* 97, 9062, 1992, NO₂ photodissociation): verified to exist via group reference list but omitted to keep the addition minimal; available if needed later.

## Remaining gaps

- In-text citations still point at #66/#117 (their text unchanged); future installments can cite #129–#132 instead.
- `00_metadata.json` `known_limitations` still lists the old hedges — intentionally not modified per task scope; parent agent may wish to update it.
- Inst-03 §4.12 text still says "no dedicated primary-source entry exists" — now resolved by #129/#130 but the installment file was not edited per task scope.
