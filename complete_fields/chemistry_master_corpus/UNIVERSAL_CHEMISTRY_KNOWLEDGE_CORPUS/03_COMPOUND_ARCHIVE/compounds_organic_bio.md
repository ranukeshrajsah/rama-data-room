---
title: "Compound Archive — Organic, Biomolecular, Pharmaceutical & Industrial Compounds"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/03_COMPOUND_ARCHIVE/compounds_organic_bio.md
document_type: document
last_reviewed: 2026-11-24
---
# Compound Archive — Organic, Biomolecular, Pharmaceutical & Industrial Compounds
- Agent: V2
- Version: 0.1
- Created: 2026-11-24
- Status: draft (partial — organic/bio scope)

This archive is split into two files (large corpus):

- `compounds_organic_bio_a.md` — **99 records**, CMP-O001–CMP-O099:
  solvents & common reagents (O001–O034), monomers & petrochemical
  intermediates (O035–O054), industrial chemicals & polymers (O055–O067),
  pharmaceuticals (O068–O099).
- `compounds_organic_bio_b.md` — **76 records**, CMP-O100–CMP-O175:
  carbohydrates (O100–O112), lipids (O113–O119), nucleobases/nucleosides/
  nucleotides (O120–O135), all 20 proteinogenic amino acids (O136–O155),
  vitamins & cofactors incl. NAD⁺/NADH (O156–O166), metabolites incl.
  L-DOPA, GABA, glutathione, creatine, melatonin, uric acid (O167–O175).

**Total: 175 compound records.**

## ID scheme note
The directive asked to continue plain `CMP-` numbering, but the inorganic
agent's range was unknown. To guarantee zero collision, all organic/bio
records use the prefixed scheme **CMP-O###** (3 digits, zero-padded).
Knowledge-graph ingestion should treat `CMP-O###` as a distinct namespace
alongside any `CMP-###` inorganic records; optionally alias to `CMP-6xxxxx`.

## Schema
All records follow the 35-field COMPOUND RECORD SCHEMA defined in the
header of `compounds_organic_bio_a.md`. Values carry units/conditions;
CAS marked `(unverified)` where not confirmed; logP values are typical
literature estimates; complex natural-product SMILES marked `(approx.)`
or `(unverified inline)` rather than risking wrong structures.

## Known caveats for QC
- CMP-O048 (hexamethylenediamine): CAS marked unverified — confirm before
  citation (124-04-9 is adipic acid, not HMDA).
- Polymer records (O059–O067): class-level CAS/formula; treated as
  representative, not single compounds.
- Drug salts (e.g., warfarin sodium, codeine phosphate) are described in
  synonyms; records document the free base/acid parent.
- No operational detail given for controlled substances or hazardous
  chemistry, per CONVENTIONS.md scientific-integrity rules.
