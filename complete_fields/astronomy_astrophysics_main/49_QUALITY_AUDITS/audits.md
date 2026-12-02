---
title: "QUALITY AUDIT — ASTRONOMY & ASTROPHYSICS MASTER CORPUS"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/49_QUALITY_AUDITS/audits.md
document_type: meta
last_reviewed: 2026-11-24
---
# QUALITY AUDIT — ASTRONOMY & ASTROPHYSICS MASTER CORPUS

Audit ID: QA-001
Auditor: quality-audit agent (49_QUALITY_AUDITS)
Date: 2026-11-24
Corpus root: `astronomy_astrophysics_main/`
Standards applied: `01_CORPUS_ARCHITECTURE/STANDARDS.md` v1.0 (§1–§10)
Companion machine-readable report: `audit_findings.csv`

======================================================================
EXECUTIVE SUMMARY
======================================================================

The corpus contains ~545 Markdown files, ~508 substantive treatises,
~1.74M words of content across 49 populated departments. First-draft
coverage is broad: 507 of the 522 numbered taxonomy domains (02–30)
have at least one treatise file. Structural compliance is strong —
every treatise inspected carries a metadata block, a DRAFT status,
and at least one §4 evidence label; bibliographies and glossaries are
near-universal. Physical constants and spot-checked numerical values
are accurate against CODATA/IAU standards.

The dominant quality issues are:

1. **Systematic word-count shortfall** — median treatise is ~3,215
   words; 480 of 508 treatises (94%) are below the 5,000-word floor
   implied by the assignment targets (8k–25k ideal per §9).
2. **Domain-ID non-compliance in 4 departments** — 06, 19, 24 use
   non-standard prefixes (AA-CM/AA-LSS/AA-GW); 28 uses a fully
   non-taxonomic scheme (AA-PE-001..012 instead of AA-28-479..490).
3. **Coverage gaps** — 06_CELESTIAL_MECHANICS missing domains
   080–086; 21_RELATIVISTIC missing 366–369; 24_GW missing 426–430;
   25_TRANSIENT missing 437–445; 40_SCIENTIFIC_DISCOVERIES empty.
4. **Stale PROGRESS REGISTRY and CHANGELOG** — REGISTRY.md claims
   ~16 departments have 0 files that now contain complete draft sets;
   CHANGELOG.md stops at v0.1.
5. **Data-file defects** — 6 malformed rows in observatories.csv;
   relations.csv has a spurious empty 8th column; epochs.csv uses
   blank cells where §5 requires "unknown".

No fabricated citations were found; [UNVERIFIED] marking is used
honestly (~120 instances across ~30 files). No numerical errors were
found in the spot-check sample. Overall corpus grade: **B−** —
broad, honest, structurally sound first drafts that need a
verification + expansion pass before AUDITED status.

======================================================================
1. DOMAIN COMPLETENESS
======================================================================

Taxonomy defines 522 numbered domains (AA-02-001..AA-30-522 per
TAXONOMY_MAP.md). Audit of `domain_id:` metadata blocks:

| Dept | Directory | Domains | Treatises found | Coverage | Notes |
|------|-----------|---------|-----------------|----------|-------|
| 02 | FOUNDATIONS_OF_ASTRONOMY | 1–12 | 12 | 12/12 | complete |
| 03 | HISTORY_AND_PHILOSOPHY | 13–30 | 18 | 18/18 | complete |
| 04 | MATHEMATICS | 31–48 | 18 | 18/18 | complete |
| 05 | PHYSICAL_FOUNDATIONS | 49–68 | 20 | 20/20 | complete |
| 06 | CELESTIAL_MECHANICS | 69–86 | 10 | 10/18 | **missing 080–086**; IDs use AA-CM-* prefix; **no README.md** |
| 07 | OBSERVATIONAL_ASTRONOMY | 87–108 | 22 | 22/22 | complete |
| 08 | TELESCOPE_INSTRUMENTATION | 109–126 | 18 | 18/18 | complete |
| 09 | SOLAR_PHYSICS | 127–144 | 18 | 18/18 | complete |
| 10 | PLANETARY_SCIENCE | 145–162 | 18 | 18/18 | complete |
| 11 | SOLAR_SYSTEM | 163–188 | 26 | 26/26 | complete |
| 12 | EXOPLANETS | 189–206 | 18 | 18/18 | complete |
| 13 | STELLAR_ASTROPHYSICS | 207–230 | 24 | 24/24 | complete |
| 14 | STELLAR_EVOLUTION_AND_DEATH | 231–246 | 16 | 16/16 | complete |
| 15 | COMPACT_OBJECTS | 247–264 | 18 | 18/18 | complete |
| 16 | INTERSTELLAR_MEDIUM | 265–282 | 18 | 18/18 | complete |
| 17 | STAR_FORMATION | 283–300 | 18 | 18/18 | complete |
| 18 | GALAXIES | 301–320 | 20 | 20/20 | complete; **all files lack Abstract section** |
| 19 | LARGE_SCALE_STRUCTURE | 321–336 | 16 | 16/16 | complete; IDs use AA-LSS-* prefix |
| 20 | COSMOLOGY | 337–360 | 24 | 24/24 | complete; **thinnest dept (median 1,688 w)** |
| 21 | RELATIVISTIC_ASTROPHYSICS | 361–378 | 14 | 14/18 | **missing 366–369** |
| 22 | DARK_MATTER_AND_DARK_ENERGY | 379–400 | 22 | 22/22 | complete; median 1,838 w |
| 23 | PARTICLE_ASTROPHYSICS | 401–416 | 16 | 16/16 | complete |
| 24 | GRAVITATIONAL_WAVES | 417–430 | 9 | 9/14 | **missing 426–430**; IDs use AA-GW-* prefix |
| 25 | TRANSIENT_ASTRONOMY | 431–445 | 6 | 6/15 | **missing 437–445** (10 domains) |
| 26 | ASTROCHEMISTRY | 446–460 | 15 | 15/15 | complete |
| 27 | ASTROBIOLOGY | 461–478 | 18 | 18/18 | complete |
| 28 | PLANETARY_ENVIRONMENTS | 479–490 | 12 | 12/12 files | **ALL domain_ids wrong (AA-PE-001..012)** |
| 29 | SPACE_MISSIONS | 491–505 | 15 | 15/15 | complete |
| 30 | COMPUTATIONAL_ASTROPHYSICS | 506–522 | 17 | 17/17 | complete |
| 40 | SCIENTIFIC_DISCOVERIES | — | 0 | **EMPTY DIRECTORY** | no files |

**Coverage verdict:** 507/522 domains have a file (97.1%). Strictly
compliant coverage is lower because 28 files cannot be mapped to their
taxonomy numbers. Thinnest departments by median word count:
20_COSMOLOGY (1,688), 22_DARK_MATTER (1,838), 06_CELESTIAL_MECHANICS
(1,985), 07_OBSERVATIONAL (1,999), 30_COMPUTATIONAL (2,078),
27_ASTROBIOLOGY (2,079).

======================================================================
2. STRUCTURAL COMPLIANCE
======================================================================

Metadata block (§1): **all ~508 treatises have a `---` YAML metadata
block with domain_id, title, version, status, dates.** PASS.

Status field: all treatises = `DRAFT`; two READMEs have malformed
status strings (`05_PHYSICAL_FOUNDATIONS/README.md` parses "IN",
`11_SOLAR_SYSTEM/README.md` parses "DRAFT)"). MINOR.

Bibliography: every treatise contains a bibliography/references
section (grep-verified). Reference-archive files
(catalogues.md, observatories.md, missions.md, equations.md,
scientists.md, institutions.md, datasets.md, unsolved_problems.md)
largely omit formal bibliography sections — acceptable for archives
but worth noting. Glossary: ~476 files have a Glossary heading;
archives mostly omit it.

Abstract: 59 files lack an Abstract heading — dominated by all 20
treatises in 18_GALAXIES plus READMEs/archives. MINOR-MAJOR for
department 18 (§2 makes abstract mandatory).

README.md index (§7): required in every department directory.
**06_CELESTIAL_MECHANICS has no README.md** — violation. All other
populated departments have one.

Equation index: 412 files have an equation/symbol index. Worked
numerical examples present in ~305 files; explicit "dimensional
analysis" statements in only ~13 files — likely under-labeled
rather than absent, but §3 requires it per equation. MINOR.

======================================================================
3. WORD COUNT DISTRIBUTION
======================================================================

Total treatise words: ~1,740,780 across 508 files.
Median: 3,215 words. Mean ≈ 3,425.

- Below 2,000 words: 102 files
- Below 4,000 words: 352 files
- Below 5,000 words: 480 files (94.5%)
- 5,000–10,000: 22 files
- ≥10,000: 6 files (equations.md 24.2k, scientists.md 16.9k,
  observatories.md 14.0k, missions.md 11.5k, interdisciplinary.md
  11.2k, institutions.md 10.3k)

Per-department medians range 1,688 (20_COSMOLOGY) to 4,648
(19_LARGE_SCALE_STRUCTURE). This is a **systemic shortfall** vs the
8k–25k ideal in §9 and the 5k–12k per-file targets cited in registry
notes. All departments self-report this honestly in REGISTRY.md.
Severity: MAJOR (systemic), INFO per-file.

======================================================================
4. NUMERICAL / PHYSICAL SPOT CHECKS
======================================================================

Sampled ~15 verifiable values; **no errors found**:

| Claim | File | Verified value | Result |
|-------|------|---------------|--------|
| c = 299,792,458 m/s (exact) | 31/constants.csv | CODATA 2018 exact | PASS |
| G = 6.67430e-11 ±1.5e-15 | 31/constants.csv | CODATA 2018 | PASS |
| AU = 149,597,870,700 m (IAU 2012 B2) | 31/constants.csv | exact | PASS |
| H0 Planck 67.36±0.54 / SH0ES 73.04±1.04 | 31/constants.csv | Planck 2018 / Riess 2022 | PASS |
| T_CMB = 2.72548 K | 31/constants.csv | Fixsen 2009 | PASS |
| L_Edd/Lsun ≈ 3.2×10^4 | 39/equations.csv EQ-ST-013 | standard | PASS |
| Mars a=1.5237 AU, P=686.98 d, R=3389.5 km | 11/mars.md | JPL/IAU | PASS |
| M31 distance ~770–780 kpc | 37/milky_way.md | ~778 kpc (CCHP) | PASS |
| Proxima b: 1.27 M⊕, P=11.2 d, ~0.05 AU | 12/discovery_of_exoplanets.md | Anglada-Escudé 2016 | PASS |
| Sirius: 2.637 pc, π=379.21 mas; Sirius B M=1.018 M⊕→M☉ | 32/objects_stars.csv | Gaia DR3 | PASS |
| Vega: 7.68 pc, M=2.135 M☉ | 32/objects_stars.csv | Hipparcos/Gaia | PASS |
| Hubble tension 67.4 vs 73 km/s/Mpc | 20_COSMOLOGY files | consistent with constants.csv | PASS |
| Kepler III, Schwarzschild r_s=2GM/c², FLRW H=ȧ/a | 39/equations.csv | standard forms | PASS |

Caveat: spot-check coverage (~15 values across 545 files) is ~3%;
a full numerical audit is not feasible at this scale and is
recommended before AUDITED status. No discrepancies found in sample.

======================================================================
5. CITATION QUALITY
======================================================================

- ~120 `[UNVERIFIED]` markers across ~30 files. Concentration:
  22_DARK_MATTER_AND_DARK_ENERGY (8 files, ~20 markers),
  27_ASTROBIOLOGY (9 files, ~25 markers), 25_TRANSIENT (5 files,
  boilerplate footnotes), 08_TELESCOPES (4 files), 35_MISSION_ARCHIVE,
  37_MILKY_WAY, 34_OBSERVATORIES, 03_HISTORY (page-number flags).
- Markers are honest "verify against ADS/publisher" notes — this is
  correct §6 behavior, not fabrication. No invented-looking DOIs or
  volume/page strings detected in sampling.
- Risk: bibliography sections in thin departments (20, 22, 27)
  contain many partially-specified citations ("*ApJ* — verify").
  These need a verification pass, not deletion.
- Severity: MINOR (process debt), no CRITICAL fabrication found.

======================================================================
6. EVIDENCE LABEL USAGE
======================================================================

- 100% of treatises contain ≥1 §4 evidence label; 289 files use ≥6
  distinct labels, indicating careful claim-level tagging.
- Astrobiology files (461–478) use only 1–2 distinct labels
  (SPECULATIVE/UNKNOWN/STRONGLY SUPPORTED INCOMPLETE) — appropriate
  for the domain, not under-labeling.
- Spot check of contested topics (Hubble tension → CONTESTED;
  Oort Cloud existence → SPECULATIVE/STRONGLY SUPPORTED INCOMPLETE;
  early-universe epochs → SPECULATIVE/low confidence in epochs.csv)
  shows correct uncertainty preservation.
- No instances found of extraterrestrial-life or new-physics claims
  stated as fact. PASS with minor caveat: automated check cannot
  verify every claim-level tag; recommend sampling during verification
  pass.

======================================================================
7. DATA INTEGRITY (CSV/structured files)
======================================================================

| File | Rows | Issue | Severity |
|------|------|-------|----------|
| 34/observatories.csv | 48 | **6 rows malformed (9 cols vs 10)** — unquoted commas in `key_discoveries` merge operator+discoveries fields (rows 8,12,23,45,48,49: NICER, Kepler, VLT, KAGRA, Auger, CTAO) | MAJOR |
| 46/relations.csv | 48 | Header has spurious empty 8th column (`...,'notes',''`); all rows carry trailing empty field | MINOR |
| 36/epochs.csv | 25 | 2 blank `redshift_z` cells (rows 2–3) — §5 requires "unknown" not blank | MINOR |
| 32/objects_*.csv (4 files) | 131 | 0 malformed rows; ~1,760 "unknown" cells — **compliant** use of "unknown" | PASS |
| 31/constants.csv | 86 | 0 malformed; CODATA-correct; uncertainties preserved | PASS |
| 39/equations.csv | 183 | 0 malformed; status labels EXACT_LAW/APPROXIMATION/MODEL/EMPIRICAL used correctly | PASS |
| 33,35,38,42,43,44,47 CSVs | — | 0 malformed rows | PASS |
| 46/entities.json | 50 | Valid JSON, unique IDs, DRAFT status | PASS |

No invented-looking parameters detected in sampled object records
(Sirius/Vega system values verified against Gaia DR3-scale values).

======================================================================
8. KNOWLEDGE GRAPH CONSISTENCY
======================================================================

- entities.json: 50 entities, 50 unique IDs, no duplicates. DRAFT.
- relations.csv: 48 triples, 17 distinct predicates, 0 duplicate
  triples, **0 dangling references** (all subject_id/object_id resolve
  to entity IDs). PASS on integrity.
- Coverage concern: 50 entities / 48 relations for a 522-domain,
  ~1.7M-word corpus is extremely thin — the KG covers ~10% of
  departments at best. INFO/MINOR: expand or document scope.

======================================================================
9. DUPLICATE / CONFLICTING CONTENT
======================================================================

Filename collisions across departments (distinct domain_ids — taxonomy
overlap rather than true duplicates):

| Topic | Files | Domain IDs |
|-------|-------|-----------|
| Fast Radio Bursts | 14_STELLAR_EVOLUTION/fast_radio_bursts.md + 25_TRANSIENT_ASTRONOMY/fast_radio_bursts.md | AA-14-242 vs AA-25-433 |
| Gravitational Collapse | 15_COMPACT_OBJECTS/ + 21_RELATIVISTIC_ASTROPHYSICS/ | AA-15-262 vs AA-21-371 |
| Relativistic Jets | 15_COMPACT_OBJECTS/ + 21_RELATIVISTIC/ + 25_TRANSIENT/ (3 files) | AA-15-259, AA-21-370, AA-25-436 |

These are legitimately different taxonomy domains but risk divergent
values. Recommend a consistency cross-check of shared quantities
(FRB energetics, jet Lorentz factors, collapse criteria). MINOR.
No same-domain-id collisions found (only README/AA-39-001/AA-LIT-001
index-file collisions, benign).

======================================================================
10. STATUS ACCURACY
======================================================================

- All treatises honestly marked `DRAFT`; nothing claims COMPLETE/
  AUDITED prematurely. PASS.
- **REGISTRY.md is severely stale**: department table still shows
  "IN PROGRESS | 0" for ~16 departments that now contain complete
  draft sets (03, 07, 09, 14, 15, 17, 18, 20, 21, 22, 24, 25, 27,
  29, 38, 40/41 area). Domain-level detail section was only populated
  for a subset. Status vocabulary honest but not current. MAJOR
  (registry is the corpus's source of truth for progress).
- **CHANGELOG.md stops at v0.1** ("No treatise content yet") despite
  ~1.7M words produced. MINOR-MAJOR.
- Registry itself notes word-count shortfalls accurately — good.

======================================================================
PRIORITY ACTION LIST
======================================================================

1. Fix 28_PLANETARY_ENVIRONMENTS domain_ids → AA-28-479..490 (CRITICAL
   traceability break).
2. Repair observatories.csv quoting (6 rows).
3. Update REGISTRY.md department table + append CHANGELOG entry.
4. Write missing treatises: 06 (080–086), 21 (366–369), 24 (426–430),
   25 (437–445), 40 (entire dept), 06 README.md.
5. Normalize domain_id prefixes in 06/19/24 to AA-<dept>-NNN.
6. Word-count expansion pass prioritizing 20, 22, 06, 07, 30, 27.
7. Citation verification pass for [UNVERIFIED] clusters in 22, 27, 25.
8. Cross-check the 3 duplicated-topic pairs for value consistency.
9. KG expansion or scope documentation.
======================================================================
END OF AUDIT

======================================================================
PLACEHOLDER & STRUCTURAL ARTIFACT SCAN (QA-031..QA-040)
======================================================================

Scope: all 594 .md files; 532 scanned, 62 skipped (mtime <30 min —
active expansion wave in depts 03/04/06/08/13/21/22).

Scan checks: literal TODO/TBD/PLACEHOLDER/FIXME/XXX/Lorem ipsum,
'[insert', 'APPEND -->'/'<!-- -->' markers, standalone ellipsis lines,
duplicate '##' headings within 30 lines, YAML frontmatter
(domain_id/title/status/evidence_labels).

FIXED (5):
- 10_PLANETARY_SCIENCE/planetary_orbital_evolution.md:595 — 'others
  TBD' → 'others under investigation'.
- 33_ASTRONOMICAL_CATALOGUES/catalogues.md:1905 — 'actual performance
  TBD' → 'to be determined'.
- 41_SCIENTISTS_AND_THINKERS/scientists.md:2785 — removed '<!-- APPEND -->'.
- 34_OBSERVATORIES_AND_INSTRUMENTS/observatories.md:2062 — removed
  '<!-- END -->'.
- 08_TELESCOPES_AND_INSTRUMENTATION/space_telescope_engineering.md:729 —
  placeholder 'arXiv:2106.XXXX [PRELIMINARY]' → arXiv:1503.03757.

OPEN FINDINGS:
- QA-036 (MAJOR): 18 treatises in 27_ASTROBIOLOGY (AA-27-461..478) lack
  evidence_labels in frontmatter.
- QA-037 (MINOR): ~44 index/standards files have no YAML frontmatter
  (overlaps QA-016 policy question).
- QA-038 (INFO): 40/41 READMEs have frontmatter but no evidence_labels.

PASS / FALSE POSITIVES:
- No 'TODO', 'FIXME', 'Lorem ipsum', or '[insert' anywhere scanned.
- No duplicated '##' section headings within 30 lines.
- All treatise frontmatter blocks have domain_id/title/status.
- Regex hits on 'XXX'/'todo'/'placeholder' were all legitimate prose
  (Christodoulou, Andromeda I–XXXV, arXiv 'xxxx' patterns, DOI
  placeholders in text, 'placeholders for unknown' discussion).
- Inline '...' occurrences are legitimate math/prose ellipses, not
  placeholder artifacts.

Counts: 9 findings logged (QA-031..QA-040), 5 fixed, 4 open/info.
62 files deferred pending expansion-wave completion — re-scan advised.
======================================================================

======================================================================
REMEDIATION STATUS — FINAL (2026-11-25, consolidation agent)
======================================================================

Compiled from the remediation logs in `dept_audit_02_15.md`,
`dept_audit_16_30.md`, `archive_audit.md`, `consistency_audit.md`,
`structural_audit.md`, and `citation_audit.md`, plus on-disk
verification of the specific defects cited below.

NOTE ON ID COLLISION: `audit_findings.csv` contains TWO disjoint sets
of rows numbered QA-040..QA-047 — the consistency audit's rows
(QA-041..047: cross-department consistency) and the citation audit's
rows (QA-040..047: citation-marker verification). They are reported
separately below as "CONS-" and "CIT-" to keep them distinct. The CSV
itself still carries the duplicate IDs — renumbering deferred to
avoid breaking cross-references.

--------------------------------------------------------------------
QA-001 AUDIT FINDINGS (30 rows)
--------------------------------------------------------------------

RESOLVED:
- QA-001 (CRITICAL): dept-28 domain_ids renumbered to AA-28-479..490
  — verified on disk (all 12 files) and by CONS-001.
- QA-002: 06_CELESTIAL_MECHANICS gap 080–086 filled — 18 treatises
  present covering 069–086 plus README.md.
- QA-003: 21_RELATIVISTIC_ASTROPHYSICS gap 366–369 filled — domain_ids
  AA-21-361..378 all present on disk.
- QA-004: 24_GRAVITATIONAL_WAVES gap 426–430 filled — AA-GW-417..430
  all present.
- QA-005: 25_TRANSIENT_ASTRONOMY gap 437–445 filled — AA-25-431..445
  all present.
- QA-006: 40_SCIENTIFIC_DISCOVERIES populated (discoveries.md ~120
  entries + discoveries.csv + README.md); archive audit PASS.
- QA-009: 20_COSMOLOGY depth pass complete — all 24 treatises
  ≥4,500 w (registry-verified).
- QA-010: 22_DARK_MATTER depth — dept-16–30 audit measured all 22
  treatises ~4,300–6,000 w (was median 1,838 w).
- QA-011: sub-2,000-word treatises eliminated — dept audits show
  minimum ~3,081 w; changelog records only 67 files <4,000 w remain.
- QA-012: 06_CELESTIAL_MECHANICS/README.md now exists (19 files).
- QA-013/QA-014: abstract gaps resolved — structural audit (545 files)
  flagged only 13 non-compliant files, none in dept 18; dept-18
  abstracts added during expansion wave.
- QA-020/QA-029/QA-030: PASS/INFO items — evidence labels universal
  (now including dept-27 frontmatter retrofit), statuses still
  honestly DRAFT, metadata conventions preserved.
- QA-021: observatories.csv 6 malformed rows fixed — archive audit
  re-validated all 48 rows clean.
- QA-022: relations.csv trailing empty column removed — archive audit
  confirms 349 rows/7 cols uniform.
- QA-023: epochs.csv blanks replaced with 'unknown' — archive audit PASS.
- QA-024: INFO — 'unknown'-cell policy confirmed compliant; archive
  audit continued spot-checks (251 objects validated).
- QA-025: KG coverage expanded 50→276 entities / 349 relations, 0
  dangling endpoints — archive audit PASS (still thin vs 522-domain
  corpus but documented and validated).
- QA-026: cross-department duplicate-topic check PERFORMED
  (consistency_audit.md); core values consistent, residual defects
  tracked as QA-041..047.
- QA-027: REGISTRY.md reconciled — all department rows now reflect
  on-disk files (re-verified again in this consolidation pass).
- QA-028: CHANGELOG.md updated — v1.0 and v1.0 FINAL entries appended.

STILL OPEN:
- QA-007 (MINOR): non-standard prefixes AA-CM-* (06), AA-LSS-* (19),
  AA-GW-* (24) unchanged — verified on disk. Numeric suffixes are
  in-range; cosmetic normalization still pending.
- QA-008 (MAJOR, PARTIAL): word-count shortfall reduced but not
  closed — changelog v1.0 FINAL: 244 treatises ≥5,000 w, 194 at
  4,500–4,999 w, 40 at 4,000–4,499 w, 67 below 4,000 w (mostly depts
  04, 06, 22). Expansion halted at user request; breadth complete.
- QA-015 (MINOR): explicit dimensional-analysis labeling still
  under-represented corpus-wide (~13 files); no remediation logged.
- QA-016 (MINOR): README status-string/metadata policy unresolved —
  folded into the QA-037 frontmatter policy decision.
- QA-017 (INFO): extended numerical sampling before AUDITED still
  pending (~3% coverage at audit time).
- QA-018/QA-019 (MINOR): [UNVERIFIED] citation verification
  INCOMPLETE — citation_audit.md census found 130 marker lines;
  dept-27 bibliography re-authoring and dept-22 ADS batch check
  still outstanding.

--------------------------------------------------------------------
QA-031..QA-040 (PLACEHOLDER & STRUCTURAL SCAN)
--------------------------------------------------------------------

RESOLVED/FIXED:
- QA-031..QA-035: all 5 placeholder artifacts fixed at audit time
  (TBD×2, HTML comments×2, arXiv placeholder→arXiv:1503.03757).
- QA-036 (MAJOR): RESOLVED — `evidence_labels:` added to all 18
  astrobiology frontmatters (461–478); verified 18/18 files carry the
  key (structural_audit post-fixes + dept_audit_16_30 remediation log).

STILL OPEN:
- QA-037 (MINOR): ~44 index/standards/meta files still lack YAML
  frontmatter — policy decision pending (01, 49, 50, 51 exempt as
  meta documents per structural_audit).
- QA-038 (INFO): 40/41 README evidence_labels — folded into QA-037
  policy decision; still open.
- QA-039 (INFO): clean-scan result stands but the 62 deferred files
  were never re-scanned — re-scan advised.
- QA-040 (INFO): same deferred-file caveat; expansion wave has since
  settled, re-scan still advised.

--------------------------------------------------------------------
QA-041..QA-047 — CONSISTENCY SET (consistency_audit.md)
--------------------------------------------------------------------

RESOLVED (verified on disk 2026-11-25):
- QA-041: bogus "FRB 20121102A" removed from
  14_STELLAR_EVOLUTION_AND_DEATH/fast_radio_bursts.md — no occurrence
  remains; FRB 121102 first-repeater statements consistent.
- QA-042: dept-21 gravitational_collapse.md §4.1 corrected — t_ff for
  the Sun now ≈1,800 s ≈30 min, consistent with dept-15
  Oppenheimer–Snyder value.
- QA-043: relativistic-jets FR I/II divide standardized to
  P_178MHz ≲ 10²⁵ W/Hz (Ledlow & Owen 1996 basis) in dept 21.
- QA-046: INFO — range-compliance PASS stands; QA-001 confirmed
  resolved.

STILL OPEN:
- QA-044 (MINOR): generator scratch-work still present in
  19_LARGE_SCALE_STRUCTURE/strong_gravitational_lensing.md (~line
  235: "Hmm, that's too small — let me redo:") — verified on disk.
- QA-045 (MINOR): 05_PHYSICAL_FOUNDATIONS/README.md still uses
  malformed `domain_id: AA-05-DEPT`; benign README/treatise ID pairs
  in depts 39–42 unchanged (low priority).
- QA-047 (MAJOR): scratch-work residue remains in ≥8 treatises —
  verified still present: 07/adaptive_optics.md,
  07/interferometry.md, 04/ordinary_differential_equations.md,
  21/relativistic_hydrodynamics.md, 10/impact_cratering.md,
  20/recombination_and_photon_decoupling.md,
  09/coronal_mass_ejections.md + solar_oscillations_helioseismology.md,
  06/orbital_migration.md, 37/milky_way.md (partially),
  08/reflecting_telescopes.md + detectors_and_imaging_sensors.md,
  19/strong_gravitational_lensing.md. All numbers inside these
  passages need re-derivation during dept verification passes.

--------------------------------------------------------------------
QA-040..QA-047 — CITATION SET (citation_audit.md; duplicate IDs)
--------------------------------------------------------------------

RESOLVED:
- QA-043(cit): fabricated "Horner et al. 2007, Olivine in the Dawn
  Vesta data" replaced by Ammannito et al. 2013, Nature — verified
  at missions.md ~line 1687.

STILL OPEN (spot-verified on disk 2026-11-25):
- QA-040(cit): 130 marker lines; systematic verification incomplete.
- QA-041(cit): sample verdicts logged; per-item fixes below.
- QA-042(cit): dept-27 fabricated-risk bibliographies NOT re-authored
  — "Sasselov et al. 2020 Nat. Astron.", "Hand et al. 2017",
  "Baker et al. 2020 tardigrade" strings still present in
  462/467/468. Highest-risk cluster remains open.
- QA-044(cit): "Magnan 1991, UBV Photometry [UNVERIFIED]" still in
  08/photometric_instruments.md — likely fabricated, unreplaced.
- QA-045(cit): "Hunt & Reffert (2024?), Sitting in a bubble" still
  present at 37/milky_way.md:1134 — likely fabricated, unreplaced.
- QA-046(cit): mis-citations (von Bomhard publisher/year in 03;
  Warner chapter venue in 08; Klein 1992 venue/title in 27/473)
  still present in files — corrections not confirmed applied.
- QA-047(cit): Goldberg 1967 relevance error still in
  22/wimps_dark_matter.md — not re-annotated.

--------------------------------------------------------------------
DEPARTMENT AUDIT REMEDIATION (not QA-numbered)
--------------------------------------------------------------------

- dept_audit_16_30 remediation log: §4 evidence-label retrofit
  COMPLETED for depts 17 (18/18), 18 (20/20), 19 (16/16),
  24 (14/14), 27 (18/18 incl. frontmatter fix). Residual caveat:
  non-bracket label styles in depts 18/27 — optional harmonization.
- dept_audit_02_15 remediation log: PARTIAL — only 10 stale
  treatises in depts 07/08/13 received labels; ~62 recently-modified
  files were skipped and STILL NEED the same retrofit (incl. the
  zero-label files flagged in depts 03/07/08/13). Outstanding.
- dept_audit_02_15 content findings NOT covered by label retrofit:
  dept-11/12 within-file duplication (34 + 41 duplicate paragraphs),
  dept-03 suspicious "Chinese Mass Spectrometer" citation +
  ancient_chinese_astronomy.md section disorder, dept-08 four
  [UNVERIFIED] bibliography entries, dept-14 thin-label files,
  dept-15 mixed DRAFT/DRAFT COMPLETE status, dept-06 low-label core
  mechanics files — ALL STILL OPEN.
- dept_audit_16_30 content findings: dept-17/18/19/24/27 label gaps
  resolved by retrofit; dept-21 mixed status values still
  unharmonized; AA-LSS/AA-GW prefix normalization optional-open.
- structural_audit post-fixes: 27 frontmatter, 41 bibliography +
  glossary, 39 glossary, 46 abstract + references — APPLIED.
  objects_README.md and meta-dir README policy — OPEN (owner
  decision).
- archive_audit issues: 32 objects_extreme.csv rows 32–33
  object_type='unknown' enum violation — OPEN; 37 README "14
  structural" vs actual 8 — OPEN; 48 README UP-001–046 stale ref —
  OPEN; cosmetic epoch-name drift — OPEN.

--------------------------------------------------------------------
FINAL TALLY
--------------------------------------------------------------------

- QA-001..030: 23 RESOLVED, 7 OPEN (QA-007, 008-partial, 015, 016,
  017, 018, 019).
- QA-031..040: 6 FIXED/RESOLVED (031–036), 4 OPEN (037–040).
- Consistency QA-041..047: 4 RESOLVED (041, 042, 043, 046),
  3 OPEN (044, 045, 047).
- Citation QA-040..047 (dup IDs): 1 RESOLVED (043), 7 OPEN.
- No department marked AUDITED; all remain DRAFT/DRAFT COMPLETE
  pending the verification pass.
======================================================================
END OF REMEDIATION STATUS
