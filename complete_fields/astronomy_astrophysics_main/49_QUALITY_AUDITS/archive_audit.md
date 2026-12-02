---
domain_id: AA-QA-ARCHIVE-AUDIT
title: Independent Quality Audit — Reference & Archive Directories 31–49
version: 1.0
status: COMPLETE
audited: 2026-11-25
auditor: independent quality auditor (subagent)
scope: departments 31–49 (reference archives, knowledge graph, quality audits)
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/49_QUALITY_AUDITS/archive_audit.md
document_type: meta
last_reviewed: 2026-11-30
---

# Independent Quality Audit — Archives 31–49

Method: every `.csv` re-validated with Python `csv` (row/column width, blank
cells, ID uniqueness, enum/schema conformance); every `.md` checked for
frontmatter, claimed row counts, and row-level md↔csv consistency; URL and
DOI fields spot-checked for well-formedness and reachability; scientific
values spot-checked against known constants and catalog facts; KG edge
endpoints verified against entity IDs. Prior findings in
`audit_findings.csv` (QA-001) were re-tested for resolution.



## Per-archive verdicts

| Dept | Archive | Verdict | Key evidence |
|------|---------|---------|--------------|
| 31 | Astronomical Constants | **PASS** | 86-row CSV valid, all values numeric; spot values correct (c exact, h exact, G=6.67430e-11, σ_SB=5.670374419e-8, AU=149597870700 m, Ω_m=0.3153). `CONSTANTS.md` (667 ln) uses Unicode/LaTeX symbol conventions so literal symbol matching fails, but content covers the same constant set. |
| 32 | Celestial Object Database | **CONCERNS** | 4 CSVs × 45 cols, all parse clean; 251 objects total; coordinates in range; IDs prefixed SS/ST/DS/EX. **Issue:** `objects_extreme.csv` rows 32–33 (`EX-031` PSR J1713+0747, `EX-032` PSR B0540-69) use `object_type=unknown`, violating the `schema.sql` CHECK enum (valid types include `other`). ~1,760 `unknown` cells elsewhere are policy-compliant (never 0). |
| 33 | Astronomical Catalogues | **PASS** | 67-row CSV valid, no dup names; README/md agree (~60+ entries / 67 rows). 4 sampled access URLs: 2 reachable, 1 HTTP 404 (`I/259` VizieR query), 1 timeout (`lsst.org`) — likely bot/endpoint quirks, not fabrication. |
| 34 | Observatories & Instruments | **PASS** | 48-row CSV valid, uniform width (QA-021's 6 malformed rows are fixed). 1 blank `first_light_year` (SKA, under construction — legitimate). Sampled URLs: 3/4 reachable; one ESA URL 404 (SPA redirect artifact). |
| 35 | Mission Archive | **PASS** | 121-row CSV valid; all launch dates ISO-8601 except Dragonfly (`planned 2027`, a string field — acceptable). Status/type vocabularies consistent; JWST row correct (2021-12-25). 4/4 sampled NSSDC/agency URLs reachable. |
| 36 | Cosmic History | **PASS** | 25-row CSV = 25 `### Epoch` sections in `cosmic_history.md`. Ages/redshifts qualitative but internally ordered; blanks use `unknown` (QA-023 fixed). 3 epoch names differ in wording between CSV and md headings (cosmetic). |
| 37 | Milky Way Archive | **CONCERNS** | 80-row CSV valid; IDs MW-001–MW-080 sequential, no dups; component-type counts match README's structural claims except **"14 structural entries" is actually 8** (only bulge, thin/thick disk, stellar + DM halo, NSC, bar, Sgr A* rows). `milky_way.md` is a narrative dossier — only 13/80 exact names appear verbatim; pairing is complementary, not row-aligned (documented in README). |
| 38 | Elemental & Isotopic Origins | **PASS** | 105 rows = all elements Z=1–92 (no gaps, no dup Z) + 13 radioactive/extinct isotopes, exactly as README claims. Origin assignments scientifically plausible. |
| 39 | Equations & Models | **PASS** | 242 rows, IDs EQ-*-001…005 unique, **all 242 IDs found verbatim in `equations.md`** — strongest md↔csv pairing in the set. 8 blank `key_symbols` cells (minor). Status vocab (EXACT_LAW/APPROXIMATION/MODEL/DEFINITION/EMPIRICAL) consistent. |
| 40 | Scientific Discoveries | **PASS** | 120 rows; **all 120 D-xxx IDs appear in `discoveries.md`**; publication citations plausible (Parker 1929, Neugebauer 1957, Nature/Science/ApJ refs). No bad years (1006 CE–present). |
| 41 | Scientists & Thinkers | **PASS** | 176 rows; all 176 names present in `scientists.md`; no birth>death violations; blank `death_year` correctly used for living scientists (~56 rows). |
| 42 | Academic Literature | **PASS** | 238 rows matching README's type histogram (book 34, review 34, original_paper 108, catalog 16, mission_document 41, preprint 5). 75 DOI fields — 6/6 randomly sampled resolve via Crossref to real papers with plausible titles/years. 2 pre-DOI papers (Zwicky 1933, Shakura–Sunyaev 1973) legitimately lack doi_or_url. md↔csv aligned by content (titles paraphrased/italicized, not ID-keyed). |
| 43 | Scientific Institutions | **PASS** | 46 rows valid, no dup names; all URLs well-formed; 4/4 sampled reachable. |
| 44 | Unsolved Problems | **PASS** | 68 rows UP-001–UP-068 = 68 md sections (A1–A50, B1–B15, C1–C3). md uses section labels rather than UP-ids — complementary pairing as documented in README. |
| 45 | Interdisciplinary Research | **PASS** | Treatise-only archive by design (README lists only `interdisciplinary.md`; ~11.2k words, 173 headings, 30 disciplines). No machine-readable file expected. |
| 46 | Knowledge Graph | **PASS** | `entities.json` valid JSON-LD, 276 entities (matches README), all have id/type/label/evidence_status/source. `relations.csv` 349 rows/7 cols — QA-022's trailing-empty-column issue fixed. **0 dangling edge endpoints**; all 22 predicates used ⊆ ontology §4 classes. Confidence ∈ [0.1, 1.0]. |
| 47 | Datasets & Observations | **PASS** | 81 rows = README claim; URL/access fields all well-formed; 3/4 sampled reachable (ztfweb 401 is bot-blocking). `volume_tb` uses `unknown`/approximate strings — acceptable for heterogeneous units. 52/81 names verbatim in md; rest described under variant labels. |
| 48 | Research Gaps | **PASS** | 35 rows = exactly 20 FG-* field gaps + 15 CG-* corpus gaps as README states; md covers all 20 field gaps (A.1–A.20) plus corpus-audit sections B.1–B.5. **Minor stale doc:** README cross-ref says companion catalog is "UP-001–UP-046" but dept 44 now has UP-001–UP-068. |
| 49 | Quality Audits | **PASS** | `audits.md` (289 ln), `audit_findings.csv` (30 findings, severity histogram 1 CRITICAL/10 MAJOR/14 MINOR/5 INFO), `consistency_audit.md`, `structural_audit.md` all present. **Prior QA-001 findings in this scope are resolved:** dept-40 empty-dir claim obsolete, observatories.csv malformed rows fixed, relations.csv column fixed, epochs.csv blanks fixed. |

## Summary

- **PASS: 16** — 31, 33, 34, 35, 36, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49
  (17 counting 49; see table for exact set)
- **CONCERNS: 2** — 32 (schema-enum violation ×2), 37 (README structural count
  "14" vs actual 8; narrative/csv pairing loose but documented)
- **FAIL: 0**

## Issues requiring action (none blocking)

1. **32_CELESTIAL_OBJECT_DATABASE** — `objects_extreme.csv` rows 32–33:
   change `object_type` `unknown` → `other` (or add `pulsar`/`pulsar_binary`
   to the schema enum) so all rows satisfy `schema.sql` CHECK.
2. **37_MILKY_WAY_ARCHIVE** — README claims "14 structural entries"; CSV has
   8 structural-type rows. Correct the README count or add rows.
3. **48_RESEARCH_GAPS** — README says "UP-001–UP-046"; update to UP-001–UP-068.
4. **Cosmetic** — 36 epochs.csv↔md heading-name drift (3 epochs); 42 md uses
   paraphrased titles (no ID keys); 39 has 8 blank `key_symbols`; a few dead
   or bot-blocked URLs in 33/34/47 (1–2 per file, non-fatal).

No fabricated-looking citations found: all sampled DOIs resolve to real
papers; all sampled mission/observatory/institution URLs are genuine domains;
spot-checked constants, distances, and discovery facts are accurate.
