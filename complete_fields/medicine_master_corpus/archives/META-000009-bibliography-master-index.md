---
title: "META-000009 — Bibliography Master Index"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000009-bibliography-master-index.md
document_type: index
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: "Active — index under construction"
last_verified: 2026-11-25
cross_references: "CORPUS_LOG.md \"References consulted\" fields; domain treatise Ch 23 reference archives; EV-000018 (guidelines); MASTER_BLUEPRINT.md §9"
---
# META-000009 — Bibliography Master Index

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active — index under construction
**Last verified:** 2026-11-25
**Cross-references:** CORPUS_LOG.md "References consulted" fields; domain treatise Ch 23 reference archives; EV-000018 (guidelines); MASTER_BLUEPRINT.md §9

## 1. Purpose and scope

The corpus cites hundreds of sources — guidelines, trials, historical documents, WHO/CDC/NIH reports, classic papers. Citations currently live inline in treatises, in per-part "References consulted" log fields, and in each domain's Ch 23 reference archive. This record defines the master index: what counts as a corpus source, how sources are classified, and how the index is organized so that a reader can trace any claim to its provenance. It is an index of *source classes and locations*, not a replacement for the domain-level bibliographies.

## 2. Source classes

The corpus bibliography is organized into eight classes:

**B1 — Clinical practice guidelines.** ACC/AHA, ESC/ESH, GOLD, GINA, KDIGO, CHEST, ASH, APA, NICE, USPSTF, NCCN, DHHS, WHO, AASLD/EASL, ACR/EULAR, AAO, ACEP, ACOG, AAP, AGS, NCP/NHPCO, IDSA/ATS, Surviving Sepsis Campaign. Each has a GUIDE- record where one exists (guidelines/ archive, GUIDE-000001–000025+).

**B2 — Pivotal trials and landmark studies.** Trials named in treatises as practice-changing, e.g., the statin trials (4S, WOSCOPS, JUPITER, IMPROVE-IT, FOURIER/ODYSSEY), SGLT2 outcome trials (EMPA-REG OUTCOME, DECLARE-TIMI 58, DAPA-HF, EMPA-KIDNEY, DAPA-CKD, EMPAREG), anticoagulation trials (RE-LY, ARISTOTLE, ENGAGE AF-TIMI 51, ROCKET-AF, AVERROES), respiratory trials (UPLIFT, TORCH, SUMMIT, FULFIL, INPULSIS, IMPACT/ETHOS, METREX/METREO), ICU trials (FACTT, ARDSNet, EOLIA, PROSEVA, SAILS, ADRENAL, APROCCHSS), hypertension trials (ALLHAT, ACCORD-BP, SPRINT, PATHWAY-2), neonatal screening anchors (MRC Vitamin Study), and eradication milestones (WHO smallpox certification 1980, polio GPEI). The index lists trials *as cited by corpus text*; it does not assert completeness.

**B3 — Epidemiological surveillance and burden data.** WHO World Malaria Reports, WHO NTD roadmaps, WHO air quality guidelines, GBD studies, WHO/ILO Joint Estimates, CDC surveillance reports, UNAIDS, UNODC. Figures flagged approximate per META-000007.

**B4 — Regulatory and pharmacopeial sources.** FDA labels and approvals, EMA EPARs, WHO Model List of Essential Medicines, FDA Sentinel/FAERS, WHO VigiBase, ICH guidelines, USP/EP monographs.

**B5 — Historical sources.** Edwin Smith and Ebers papyri, Charaka/Sushruta Samhita, Huangdi Neijing, Canon of Medicine, Vesalius Fabrica 1543, Harvey De Motu Cordis 1628, Virchow, Pasteur/Koch corpus, Lister papers, Flexner Report 1910, Nuremberg Code, Declaration of Helsinki, Belmont Report, Tuskegee records, Ramazzini 1700, Pott 1775.

**B6 — Methodological standards.** Reporting guidelines (CONSORT, PRISMA, STARD, TRIPOD, AGREE II, STROBE, RECORD, ROBINS-I, RoB 2, QUADAS-2, CENT, SPIRIT, COREQ/GRAMMS) and appraisal frameworks (GRADE, GRADE-CERQual) — anchored by the EV- archive.

**B7 — Textbooks and monographs.** Major references cited across domains (Harrison's, Cecil, Braunwald's Heart Disease, Goldman-Cecil, Nelson Textbook of Pediatrics, Williams Obstetrics, Sabiston, Schwartz, Robbins Pathologic Basis of Disease, Williams Hematology, Harrison's Infectious Diseases, Mandell Douglas Bennett, WHO Classification of Tumours / Blue Books, DSM-5-TR, ICD-11, ATLS, Tintinalli, Rosen's Emergency Medicine, Oh's Intensive Care, Miller's Anesthesia, Morgan & Mikhail).

**B8 — Dissertations, datasets, and grey literature.** Thesis repositories, clinical trial registries (ClinicalTrials.gov, WHO ICTRP, ISRCTN, EUCTR), preprint servers flagged as non-peer-reviewed.

## 3. Index mechanics

- **Canonical citation format:** Author(s). Title. Source/journal. Year;volume:pages. DOI/PMID where available. For guidelines: Issuing body. Title. Edition/year. URL/stable identifier.
- **Provenance chain:** treatise claim → treatise part Ch 23 reference → domain bibliography → master index entry. The master index aggregates; it does not duplicate full citations inline in every record.
- **Verification status:** each indexed source class carries the date range of corpus verification; living guidelines (ADA Standards, GOLD, GINA, DHHS HIV) are flagged "annual/living — verify current edition".
- **No fabrication:** per blueprint §9, no DOI, PMID, volume, or page number is invented. Where exact bibliographic detail is uncertain, the index records the source class and flags "bibliographic detail to verify" rather than guessing.

## 4. Relationship to records

GUIDE- records are the bibliography's guideline backbone; EV- records anchor methodology; DISEASE-/DRUG-/TEST- records cite their own evidence bases. The master index ensures these per-record citations roll up consistently and that treatise-level "references consulted" fields can be audited against it.

## 5. Index entry anatomy

A master-index entry for a guideline (B1) records: issuing body, full title, edition/year, scope, last major update, corpus anchor (GUIDE- ID where present), domains citing it, and verification status. For a trial (B2): lead citation, design, population, intervention/comparator, primary outcome, practice impact, domains citing it. For surveillance data (B3): issuing body, report title, year, key figures as cited (flagged approximate), domains citing it. Entries are added when a source class first appears in corpus text; full per-source indexing proceeds archive-by-archive.

## 6. Citation honesty

The index inherits blueprint §9 absolutely: no DOI, PMID, volume, page range, or quotation is invented to fill a gap. Where a treatise names a source without full bibliographic detail, the index records it at the level of detail actually available and flags "bibliographic detail to verify" — a partially-indexed real source is worth more than a fabricated complete one. Retraction awareness applies: sources later retracted are annotated in the index, and treatises citing them are flagged for review during audit.

## 7. Maintenance

New source classes or major additions are logged in CORPUS_LOG.md. Index gaps — sources cited in treatises but not yet classified — are tracked as known issues (META-000013) and resolved by index expansion, not by rewriting citations.
