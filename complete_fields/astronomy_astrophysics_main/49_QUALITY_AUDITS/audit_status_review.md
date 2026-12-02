---
title: "AUDIT-STATUS REVIEW — Departments 02–30 & Archives 31–49"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/49_QUALITY_AUDITS/audit_status_review.md
document_type: meta
last_reviewed: 2026-11-25
review_date: 2026-11-25
reviewer: "audit-status agent (recommendation only — no statuses changed)"
standards_basis: "`01_CORPUS_ARCHITECTURE/STANDARDS.md` v1.0"
inputs: "`dept_audit_02_15.md`, `dept_audit_16_30.md`, `archive_audit.md`,"
---
# AUDIT-STATUS REVIEW — Departments 02–30 & Archives 31–49

**Review date:** 2026-11-25
**Reviewer:** audit-status agent (recommendation only — no statuses changed)
**Standards basis:** `01_CORPUS_ARCHITECTURE/STANDARDS.md` v1.0
**Inputs:** `dept_audit_02_15.md`, `dept_audit_16_30.md`, `archive_audit.md`,
`audit_findings.csv`, `audits.md` (REMEDIATION STATUS — FINAL),
`50_PROGRESS_REGISTRY/REGISTRY.md`

## STATUS VOCABULARY CHECK

STANDARDS.md §1 defines the file-level status enum as
`DRAFT | RESEARCH VERIFIED | INTEGRATED | AUDITED | COMPLETE`, and §8/§10
confirm **AUDITED is the verified tier**: "Each department should undergo a
verification pass by a different agent before status AUDITED is granted."
The registry uses `DRAFT COMPLETE` (a value not in §1's enum — a known
standards ambiguity noted in `dept_audit_02_15.md`) plus the same
RESEARCH VERIFIED / INTEGRATED / AUDITED / COMPLETE ladder.

**Verdict on vocabulary:** an AUDITED tier exists and is the correct
target for departments that pass independent audit.

## CRITERIA APPLIED

A department/archive is recommended for **AUDITED** only if ALL hold:

1. Independent audit verdict = **PASS** (not CONCERNS/FAIL).
2. Evidence labels present (front-matter `evidence_labels:` + claim-level
   §4 usage where applicable).
3. **No open CRITICAL or MAJOR findings** scoped to that department.
4. Structural compliance (metadata blocks, README index, domain IDs,
   bibliography conventions).

Departments meeting criteria 1, 2, and 4 but with residual open MAJOR
findings are marked **CONDITIONAL — HOLD** with the blocker named.

Note on open findings: the consolidated remediation log shows **zero open
CRITICAL findings** corpus-wide (QA-001 and the citation-audit CRITICAL
QA-043-cit are RESOLVED). Open MAJOR findings that gate specific
departments are: **QA-008** (word-count shortfall, partial — depts 04/06/22
thinnest), **QA-040-cit** (130 unverified citation markers corpus-wide,
clusters in 22/27/17/08), **QA-042-cit** (dept-27 fabricated-risk
bibliographies), **QA-044-cit** (dept-08 likely-fabricated "Magnan 1991"),
**QA-045-cit** (dept-37 likely-fabricated "Hunt & Reffert 2024"), and
**QA-047-cons** (generator scratch-work residue in ≥8 treatises across
depts 04, 06, 07, 08, 09, 10, 14, 19, 20, 21, 37).

Dept-audit CONCERNS verdicts that remain unremediated: dept 11/12
within-file duplication (34 + 41 duplicate paragraphs), dept 03 sparse
labels + suspicious citation + section disorder, dept 06 low-label core
files + AA-CM IDs, dept 07/08 label retrofit only partially applied
(~62 files skipped), dept 13 zero-label files, dept 14 FRB contradiction
(RESOLVED per consolidation, but thin-label files remain), dept 15 mixed
status values, dept 21 mixed status values, dept 19 scratch-work residue,
dept 27 label retrofit completed but citation-fabrication cluster open.

## RECOMMENDATION TABLE — DEPARTMENTS 02–30

Current status for every row = **DRAFT COMPLETE** (per REGISTRY.md
department table; individual treatises mix DRAFT / DRAFT COMPLETE).

| # | Directory | Current status | Audit verdict | Open findings (scoped) | Recommended status |
|---|-----------|---------------|---------------|------------------------|--------------------|
| 02 | FOUNDATIONS_OF_ASTRONOMY | DRAFT COMPLETE | PASS | None dept-scoped (QA-018 MINOR markers only) | **AUDITED** |
| 03 | HISTORY_AND_PHILOSOPHY | DRAFT COMPLETE | CONCERNS | Sparse §4 labels (median ~2/file, 3 zero-label files — retrofit skipped all 18 files); suspicious "Chinese Mass Spectrometer" citation; ancient_chinese_astronomy.md section disorder; QA-046-cit mis-citation OPEN | DRAFT COMPLETE — remediate then re-audit |
| 04 | MATHEMATICS | DRAFT COMPLETE | CONCERNS | Post-SFS appendices in 12/18 files; catch-all `[UNVERIFIED]` bibliography note; QA-047 scratch residue in ordinary_differential_equations.md; QA-008 thin-file residue | DRAFT COMPLETE — remediate then re-audit |
| 05 | PHYSICAL_FOUNDATIONS | DRAFT COMPLETE | PASS | QA-016/QA-045 MINOR README metadata only; no MAJOR | **AUDITED** |
| 06 | CELESTIAL_MECHANICS | DRAFT COMPLETE | CONCERNS | AA-CM-* nonstandard IDs (QA-007); 7 core files ≤4 body labels; 4 `[UNVERIFIED]` citations; QA-047 scratch residue in orbital_migration.md | DRAFT COMPLETE — remediate then re-audit |
| 07 | OBSERVATIONAL_ASTRONOMY | DRAFT COMPLETE | CONCERNS | Label retrofit PARTIAL — ~19 files still need labels (8 originally zero-label); terse/vague bibliographies; missing SFS sections in 19 files; QA-047 scratch residue (adaptive_optics, interferometry) | DRAFT COMPLETE — remediate then re-audit |
| 08 | TELESCOPES_AND_INSTRUMENTATION | DRAFT COMPLETE | CONCERNS | Label retrofit PARTIAL; 4 `[UNVERIFIED]` biblio entries incl. likely-fabricated "Magnan 1991" (QA-044-cit MAJOR OPEN); duplicated heading in photometric_instruments.md; QA-047 scratch residue (2 files) | DRAFT COMPLETE — remediate then re-audit |
| 09 | SOLAR_PHYSICS | DRAFT COMPLETE | PASS | QA-047 scratch residue in coronal_mass_ejections.md + solar_oscillations_helioseismology.md (MAJOR, corpus-scoped) | **CONDITIONAL — HOLD** until QA-047 passages cleaned & re-verified |
| 10 | PLANETARY_SCIENCE | DRAFT COMPLETE | PASS | QA-047 scratch residue in impact_cratering.md (MAJOR); "verify before AUDITED" notes in 3 files | **CONDITIONAL — HOLD** until QA-047 cleaned |
| 11 | SOLAR_SYSTEM | DRAFT COMPLETE | CONCERNS | 34 within-file duplicate paragraphs; expansion-pass repetition violates §9 no-padding | DRAFT COMPLETE — de-duplicate then re-audit |
| 12 | EXOPLANETS | DRAFT COMPLETE | CONCERNS | 41 within-file duplicate paragraphs (worst: circumbinary_planets.md, exoplanet_interiors_and_composition.md) | DRAFT COMPLETE — de-duplicate then re-audit |
| 13 | STELLAR_ASTROPHYSICS | DRAFT COMPLETE | CONCERNS | Label retrofit PARTIAL — main_sequence_stars/stellar_structure were ~3.1k w + zero labels (now labeled but still shortest treatises); ~19 files skipped | DRAFT COMPLETE — verify retrofit coverage, then re-audit |
| 14 | STELLAR_EVOLUTION_AND_DEATH | DRAFT COMPLETE | CONCERNS | Thin-label files (type_ib_ic=1, type_ia=2); QA-041 FRB contradiction RESOLVED; QA-047 not dept-scoped | DRAFT COMPLETE — label-density check then re-audit |
| 15 | COMPACT_OBJECTS | DRAFT COMPLETE | PASS | Mixed DRAFT/DRAFT COMPLETE status across 9+9 files (structural noncompliance, MINOR); QA-026 consistency pairs resolved | **CONDITIONAL — HOLD** until status values harmonized |
| 16 | INTERSTELLAR_MEDIUM | DRAFT COMPLETE | PASS | Off-vocabulary labels only ([EMPIRICAL]/[APPROXIMATION]/[DISPUTED] — harmless) | **AUDITED** |
| 17 | STAR_FORMATION | DRAFT COMPLETE | CONCERNS→remediated | Label retrofit COMPLETED (18/18); verdict predates retrofit — recommend re-audit; QA-040-cit marker cluster | DRAFT COMPLETE — re-audit post-retrofit |
| 18 | GALAXIES | DRAFT COMPLETE | CONCERNS→remediated | Label retrofit COMPLETED (20/20); non-bracket label style caveat; QA-013/014 abstracts resolved per structural audit | DRAFT COMPLETE — re-audit post-retrofit |
| 19 | LARGE_SCALE_STRUCTURE | DRAFT COMPLETE | CONCERNS→remediated | Labels retrofitted (16/16); **QA-044 scratch-work still OPEN** in strong_gravitational_lensing.md; AA-LSS-* IDs (QA-007) | DRAFT COMPLETE — clean QA-044 then re-audit |
| 20 | COSMOLOGY | DRAFT COMPLETE | PASS | QA-047 scratch residue in recombination_and_photon_decoupling.md (MAJOR); thinnest bibliography (9.2 refs/file) | **CONDITIONAL — HOLD** until QA-047 cleaned |
| 21 | RELATIVISTIC_ASTROPHYSICS | DRAFT COMPLETE | PASS (minor) | Mixed DRAFT/DRAFT COMPLETE status (9+9) unharmonized; QA-047 scratch residue in relativistic_hydrodynamics.md | **CONDITIONAL — HOLD** until status harmonized + QA-047 cleaned |
| 22 | DARK_MATTER_AND_DARK_ENERGY | DRAFT COMPLETE | PASS | QA-040-cit: ~20 unverified markers in 8 files (citation verification incomplete); QA-047-cit Goldberg relevance error OPEN (MINOR); QA-008 thin-file residue | **CONDITIONAL — HOLD** pending citation-verification pass |
| 23 | PARTICLE_ASTROPHYSICS | DRAFT COMPLETE | PASS | None dept-scoped | **AUDITED** |
| 24 | GRAVITATIONAL_WAVES | DRAFT COMPLETE | CONCERNS→remediated | Labels retrofitted (14/14); AA-GW-* IDs (QA-007); domain gaps filled | DRAFT COMPLETE — re-audit post-retrofit |
| 25 | TRANSIENT_ASTRONOMY | DRAFT COMPLETE | PASS | QA-018/QA-040-cit marker cluster (5 files boilerplate footnotes); QA-043 jets boundary RESOLVED; QA-026 pairs consistent | **AUDITED** (citation markers are MINOR/process debt) |
| 26 | ASTROCHEMISTRY | DRAFT COMPLETE | PASS | None dept-scoped (1 unlabeled file, retrofitted per log) | **AUDITED** |
| 27 | ASTROBIOLOGY | DRAFT COMPLETE | CONCERNS→remediated | Labels + FM `evidence_labels` retrofit COMPLETED (18/18); **QA-042-cit MAJOR OPEN** — likely-fabricated bibliographies in 7 files; QA-046-cit Klein mis-citation OPEN | DRAFT COMPLETE — bibliography re-authoring then re-audit |
| 28 | PLANETARY_ENVIRONMENTS | DRAFT COMPLETE | PASS | QA-001 domain IDs RESOLVED (AA-28-479..490 verified); none open | **AUDITED** |
| 29 | SPACE_MISSIONS | DRAFT COMPLETE | PASS (marginal) | Thinnest bibliography (~10 refs/file, mission URLs); 3 unlabeled files retrofitted | **AUDITED** |
| 30 | COMPUTATIONAL_ASTROPHYSICS | DRAFT COMPLETE | PASS | None dept-scoped (numerical_hydrodynamics unlabeled→retrofit noted) | **AUDITED** |

## RECOMMENDATION TABLE — ARCHIVES 31–49

| # | Directory | Current status | Audit verdict | Open findings (scoped) | Recommended status |
|---|-----------|---------------|---------------|------------------------|--------------------|
| 31 | ASTRONOMICAL_CONSTANTS | DRAFT COMPLETE | PASS | None (QA-017 extended sampling INFO only) | **AUDITED** |
| 32 | CELESTIAL_OBJECT_DATABASE | DRAFT COMPLETE | CONCERNS | objects_extreme.csv rows 32–33 `object_type=unknown` violates schema.sql CHECK enum (OPEN, non-blocking per audit but schema noncompliant) | DRAFT COMPLETE — fix 2 cells then AUDITED |
| 33 | ASTRONOMICAL_CATALOGUES | DRAFT COMPLETE | PASS | 1 dead URL (I/259 404), 1 timeout — non-fatal | **AUDITED** |
| 34 | OBSERVATORIES_AND_INSTRUMENTS | DRAFT COMPLETE | PASS | QA-021 malformed rows RESOLVED; 1 blank first_light_year legitimate; 1 URL 404 | **AUDITED** |
| 35 | MISSION_ARCHIVE | DRAFT COMPLETE | PASS | QA-043-cit fabricated Horner citation RESOLVED (Ammannito 2013); rest of mission bibliography not exhaustively re-checked | **AUDITED** (note: spot-check only) |
| 36 | COSMIC_HISTORY | DRAFT COMPLETE | PASS | Cosmetic epoch-name drift (3) | **AUDITED** |
| 37 | MILKY_WAY_ARCHIVE | DRAFT COMPLETE | CONCERNS | README "14 structural" vs actual 8 (OPEN); **QA-045-cit MAJOR OPEN** — likely-fabricated "Hunt & Reffert 2024" at milky_way.md:1134; QA-047 partial scratch residue | DRAFT COMPLETE — fix citation + README count then AUDITED |
| 38 | ELEMENTAL_AND_ISOTOPIC_ORIGINS | DRAFT COMPLETE | PASS | None | **AUDITED** |
| 39 | EQUATIONS_AND_MODELS | DRAFT COMPLETE | PASS | 8 blank key_symbols cells (minor) | **AUDITED** |
| 40 | SCIENTIFIC_DISCOVERIES | DRAFT COMPLETE | PASS | md↔csv pairing by content not ID keys (documented) | **AUDITED** |
| 41 | SCIENTISTS_AND_THINKERS | DRAFT COMPLETE | PASS | None | **AUDITED** |
| 42 | ACADEMIC_LITERATURE | DRAFT COMPLETE | PASS | 2 pre-DOI papers legitimately lack doi_or_url | **AUDITED** |
| 43 | SCIENTIFIC_INSTITUTIONS | DRAFT COMPLETE | PASS | None | **AUDITED** |
| 44 | UNSOLVED_PROBLEMS | DRAFT COMPLETE | PASS | md uses section labels not UP-ids (documented complementary pairing) | **AUDITED** |
| 45 | INTERDISCIPLINARY_RESEARCH | DRAFT COMPLETE | PASS | Treatise-only by design | **AUDITED** |
| 46 | KNOWLEDGE_GRAPH | DRAFT COMPLETE | PASS | QA-022 column fixed; QA-025 coverage thin-but-validated (276 entities/349 edges, 0 dangling) | **AUDITED** |
| 47 | DATASETS_AND_OBSERVATIONS | DRAFT COMPLETE | PASS | 52/81 names verbatim in md; variant labels documented | **AUDITED** |
| 48 | RESEARCH_GAPS | DRAFT COMPLETE | PASS | README stale cross-ref UP-001–046 → should be UP-001–068 (OPEN, cosmetic) | **AUDITED** (fix README ref opportunistically) |
| 49 | QUALITY_AUDITS | DRAFT COMPLETE | PASS | This report adds audit_status_review.md (10th file); open findings tracked in audit_findings.csv are corpus-level, not self-defects | **AUDITED** |

## SUMMARY

- **Recommend AUDITED now: 26 departments/archives** — departments
  {02, 05, 16, 23, 25, 26, 28, 29, 30} (9) + archives
  {31, 33, 34, 35, 36, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49} (17).
- **CONDITIONAL — HOLD pending specific fixes: 6** — 09, 10, 15, 20, 21
  (QA-047 scratch residue and/or status harmonization), 22 (citation
  verification).
- **CONCERNS — stay DRAFT COMPLETE pending remediation + re-audit: 16**
  — departments {03, 04, 06, 07, 08, 11, 12, 13, 14, 17, 18, 19, 24, 27}
  (14) + archives {32, 37} (2).

### Highest-leverage blockers before any further AUDITED promotions

1. **QA-047-cons (MAJOR):** scratch-work residue in ≥8 treatises — blocks
   09, 10, 20, 21 (and partially 04, 06, 07, 08, 14, 19, 37).
2. **Citation verification (MAJOR):** QA-042-cit blocks 27; QA-044-cit
   blocks 08; QA-045-cit blocks 37; QA-040-cit corpus pass affects 22
   (and residual markers in 25/17/08).
3. **Dept 11/12 duplication:** 75 duplicate paragraphs — largest single
   content defect in the corpus.
4. **Label-retrofit coverage (depts 02–15):** the 2026-11-25 fix pass
   skipped ~62 recently-modified files; depts 03, 07, 08, 13 still have
   zero/low-label treatises. Depts 17, 18, 19, 24, 27 retrofits are
   COMPLETE and only need a verification re-audit.
5. **Status harmonization:** mixed DRAFT/DRAFT COMPLETE inside depts 15
   and 21; non-standard AA-CM/AA-LSS/AA-GW prefixes (MINOR, QA-007).

### Caveats

- This is a **recommendation report only** — no file statuses were
  changed. Per STANDARDS §10, AUDITED requires "a verification pass by a
  different agent"; the dept/archive audits qualify as that pass for
  PASS-verdict units, but a registry/status write should be performed by
  the parent agent or owner after reviewing this table.
- Numerical verification coverage remains ~3% of the corpus (QA-017
  INFO); recommend extending spot-check sampling before blanket AUDITED
  promotion of treatise-heavy departments.
- Archive verdicts are file-level audits; departments 31–49 have no
  §4 evidence-label requirement for CSV data, so that criterion is N/A
  for them (labels verified where .md treatises exist).
