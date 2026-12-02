---
title: "AUDIT — RXN R2: machine verification of reaction equations (round-2 archive files)"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/20_QUALITY_AUDITS_AND_VERSION_LOGS/AUDIT_RXN_R2.md
document_type: meta
last_reviewed: 2026-11-24
---
# AUDIT — RXN R2: machine verification of reaction equations (round-2 archive files)

- Audit ID: AUDIT-RXN-R2
- Date: 2026-11-24
- Auditor: QC verification agent (machine check)
- Scope:
  - `04_REACTION_ARCHIVE/reactions_inorganic_advanced.md` — RXN-000111–RXN-000175 (65 records)
  - `04_REACTION_ARCHIVE/reactions_advanced.md` — RXN-000176–RXN-000253 (78 records)
  - `05_MECHANISM_ARCHIVE/mechanisms_advanced.md` — MECH-000061–MECH-000119 (59 records; field completeness only, mechanism steps are not net equations)
- Method: `/tmp/rxn_audit2.py` (anaconda python3). Extracts field 4 `BALANCED_EQUATION`, strips parenthetical/bracketed annotations (states `(s)/(l)/(g)/(aq)/(org)`, yield/ΔH notes, "implemented as …" variants), parses concrete formulas (elements, nested `()`/`[]` groups with multipliers, `·` hydrates incl. `½`/`0.5`, bond glyphs `= – ≡`, trailing/`^`-charges, `n`/`2n` polymer coefficients, `hν`, `e⁻`), splits on `→`/`⇌`, checks atom totals AND net charge per side. Concrete name/abbreviation species were expanded via a fixed alias table (cyclohexene→C6H10, 1,2,3,4-tetrahydrocarbazole→C12H13N, 1-methyl-3,4-dihydroisoquinoline→C10H11N, NaOEt→C2H5ONa, TBP→(C4H9O)3P(=O); `Et`→C2H5 token expansion) so they could be verified rather than skipped.

## Results — equation balance (143 RXN records)

| Status | Count | RXN ids |
|---|---|---|
| BALANCED (atoms + charge) | 119 | all concrete non-generic, non-nuclear equations |
| SKIPPED_GENERIC (R-group/generic schemes, not atom-checkable) | 13 | RXN-000153, RXN-000178, RXN-000179, RXN-000185, RXN-000193, RXN-000207, RXN-000219, RXN-000220, RXN-000221, RXN-000222, RXN-000226, RXN-000232, RXN-000236 |
| SKIPPED_NUCLEAR (isotope/decay notation — not a chemical atom balance) | 11 | RXN-000139, RXN-000168–RXN-000175, RXN-000197, RXN-000235 |
| UNBALANCED (after fix) | 0 | — |
| UNPARSED species | 0 | — |

Per file: `reactions_inorganic_advanced.md` — 55 balanced / 1 generic / 9 nuclear (65 total). `reactions_advanced.md` — 64 balanced / 12 generic / 2 nuclear (78 total).

## Fixes applied (in place; no records deleted)

1. **RXN-000189** (`reactions_advanced.md`, Sharpless asymmetric dihydroxylation) — field 4 equation `C6H10 + [O] → cis-C6H10(OH)2` was genuinely unbalanced (LHS C6H10O vs RHS C6H12O2; ΔH=−2H,−1O). Corrected to `C6H10 (cyclohexene) + H2O + [O] → cis-C6H10(OH)2` (water hydrolyzes the osmate ester — consistent with the record's own mechanism note) and field 5 REACTANTS updated to include "1 mol H2O (osmate-ester hydrolysis)". Re-verified BALANCED.
2. **RXN-000133** (`reactions_inorganic_advanced.md`, lime slaking) — field 14 was written `THERMODynamics` (casing anomaly vs schema `THERMODYNAMICS`); renamed. All 26 field numbers were already present; no content change.

## ID sequencing

- `reactions_inorganic_advanced.md`: RXN-000111–000175 — 65 records, sequential, no gaps, no duplicates.
- `reactions_advanced.md`: RXN-000176–000253 — 78 records, sequential, no gaps, no duplicates.
- `mechanisms_advanced.md`: MECH-000061–000119 — 59 records, sequential, no gaps, no duplicates.

## Field completeness

- All 143 RXN records contain all 26 numbered fields (1 RXN_ID … 26 REFERENCES_OR_CROSS_REFS).
- All 59 MECH records contain fields 1–10 (MECH_ID, NAME, CLASSIFICATION, OVERVIEW, ELEMENTARY_STEPS, KEY_FEATURES, EVIDENCE_STATUS, RELATED_RXN, RELATED_MECH, REFERENCES).

## Notes / caveats

- Parenthetical annotations that embed a formula for a name-only species (e.g. `(phenylhydrazone of cyclohexanone, C12H16N2)`) were recovered and used for the check.
- Nuclear production/decay records (isotope notation, β⁻/α/γ, `n`, `ν̄`) cannot be checked by chemical atom balance and were skipped by design; they are internally consistent by inspection (Z/A bookkeeping noted in-field).
- Generic R-group schemes are marked `(generic)` in-field and skipped; they self-declare "atoms balance by inspection".
- Hydrate/polymer notation verified where concrete: e.g. RXN-000131 `2 CaSO4·2H2O → 2 CaSO4·0.5H2O + 3 H2O`, RXN-000148 `Al2O3·3H2O + 2 NaOH → 2 Na[Al(OH)4]`, RXN-000162 `UO2(NO3)2 + 2 TBP → UO2(NO3)2·2TBP` (TBP expanded to (C4H9O)3P(=O)), nylon-6,6/PET step-growth `n … → (…)n + 2n H2O` records all balance per n-unit.
- Charge balance exercised on net ionic equations present (e.g. none net-ionic beyond generic SX record RXN-000153); `Cu2+`, `H+`, `e⁻`, `[Al(OH)4]⁻`-type species parse correctly (unit-tested).
