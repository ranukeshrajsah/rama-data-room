---
title: "Final Structural Audit — Economics Master Corpus"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/40_QUALITY_AUDITS/AUDIT_FINAL_2026-11-24.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Auditor:** quality-audit agent (final structural pass)"
prior_audits: "`AUDIT_WAVE1_2026-11-24.md`, `AUDIT_WAVE2_2026-11-24.md`. `AUDIT_WAVE3_2026-11-24.md` does **not** exist — skipped per instructions."
caveat: "the corpus is under active revision. File counts grew during this audit (29_HISTORICAL_CASE_STUDIES went 53→56 files mid-run; total files 510→522). All numbers below are a snapshot at audit time."
scope: "structural integrity only — YAML validity, 20-section mandate, inventory, CSV/JSONL integrity, near-duplicate detection, MASTER_INDEX coverage. No content edits made."
---
# Final Structural Audit — Economics Master Corpus

**Date:** 2026-11-24 · **Auditor:** quality-audit agent (final structural pass)
**Prior audits:** `AUDIT_WAVE1_2026-11-24.md`, `AUDIT_WAVE2_2026-11-24.md`. `AUDIT_WAVE3_2026-11-24.md` does **not** exist — skipped per instructions.
**Caveat:** the corpus is under active revision. File counts grew during this audit (29_HISTORICAL_CASE_STUDIES went 53→56 files mid-run; total files 510→522). All numbers below are a snapshot at audit time.
**Scope:** structural integrity only — YAML validity, 20-section mandate, inventory, CSV/JSONL integrity, near-duplicate detection, MASTER_INDEX coverage. No content edits made.

## 1. Domain-file structural validation (245 files)

Programmatic check over all numbered treatise files (`NN_slug.md`) in depts `02`–`25`:

- **Coverage:** 245 files found, domain IDs **1–245 complete — no gaps, no duplicate IDs**.
- **YAML front matter:** **245/245 valid** — every file opens with `---`, closes properly, and parses cleanly with `yaml.safe_load`. Zero malformed YAML.
- **Section mandate:** **245/245 pass** — each file contains exactly `## 1.` … `## 20.` in sequential order (regex `^## N\.`). Zero numbering defects. This confirms the Wave-1/Wave-2 fixes held.

**Verdict: PASS — full structural conformance.**


## 2. Inventory — files and words per directory (snapshot)

| Directory | Files | Words (md) |
|---|---:|---:|
| 00_MASTER_INDEX | 1 | 645 |
| 01_CORPUS_ARCHITECTURE | 1 | 535 |
| 02_FOUNDATIONS | 8 | 24,209 |
| 03_MICROECONOMICS | 9 | 30,273 |
| 04_MACROECONOMICS | 18 | 51,555 |
| 05–14 (10 dirs) | 10 each | ~26k–38k each |
| 15_HISTORY_OF_ECONOMIC_THOUGHT | 12 | 36,226 |
| 16–25 (10 dirs) | 10 each | ~25k–39k each |
| 26_EQUATIONS_AND_MODELS | 6 | 12,984 |
| 27_ECONOMIC_INDICATORS | 9 | 6,156 |
| 28_COUNTRY_DATABASE | ~50 | ~70,686 |
| 29_HISTORICAL_CASE_STUDIES | 53→56 (growing) | ~51,350 |
| 30_ECONOMIC_DICTIONARY | 6 | 3,904 |
| 31_ECONOMISTS_AND_THINKERS | 30 | 18,435 |
| 32_INSTITUTIONS | 2 | 872 |
| 33_ACADEMIC_LITERATURE | 2 | 5,265 |
| 34_POLICY_ARCHIVE | 34 | 40,910 |
| 35_MARKET_AND_INDUSTRY_ARCHIVE | 13 | 11,172 |
| 36_FINANCIAL_SYSTEM_ARCHIVE | 11 | 10,927 |
| 37_KNOWLEDGE_GRAPH | 3 | 1,041 |
| 38_INTERDISCIPLINARY_STUDIES | 30 | 28,301 |
| 39_RESEARCH_GAPS | 9 | 10,535 |
| 40_QUALITY_AUDITS | 3 (incl. this file) | ~2,929+ |
| 41_PROGRESS_REGISTRY | 1 | 993 |
| 42_VERSION_HISTORY | **0 (empty)** | 0 |
| **TOTAL** | **~515–522 files / ~1.05M words** | |

- ~512 Markdown files, 4 CSVs, 2 JSONL, 1 stray `.DS_Store` at corpus root (should be removed or gitignored).
- Dept 15 contains 2 extra non-numbered files (`schools_comparison.md`, `schools_debates.md`) beyond the 10 domain treatises — legitimate supplements, but not reflected in the index's "136–145" mapping.

## 3. CSV validation

| File | Rows (incl. header) | Cols | Result |
|---|---:|---:|---|
| `27_ECONOMIC_INDICATORS/indicators.csv` | 68 | 10 | ✅ Parses cleanly, uniform width |
| `30_ECONOMIC_DICTIONARY/dictionary.csv` | 747 | 9 | ✅ Parses cleanly, uniform width |
| `31_ECONOMISTS_AND_THINKERS/economists.csv` | 92 | 7 | ✅ Parses cleanly, uniform width |
| `32_INSTITUTIONS/institutions.csv` | 73 | 7 | ✅ Parses cleanly, uniform width |

No ragged rows, no parse errors in any CSV.

## 4. JSONL validation (knowledge graph)

- `entities.jsonl`: **933 entities**, all lines parse as valid JSON.
- `relations.jsonl`: **2,634 relations**, all lines parse as valid JSON.
- **Dangling references: 0** — every `source` and `target` in relations resolves to an entity `id`. Referential integrity is clean.

## 5. Near-duplicate / duplicate content check

Method: YAML stripped, headings removed, word-level token sequences compared via `difflib.SequenceMatcher` ratio.

### Flagged pairs (spot-check)

| Pair | Ratio | Verdict |
|---|---:|---|
| nordic-model vs scandinavian-welfare | 0.085 | ✅ Distinct (different angles: model mechanisms vs welfare-state design) |
| israel-startup-nation vs israel-innovation | 0.140 | ✅ Distinct |
| **vietnam-doi-moi vs vietnam-transition** | **0.667** | ⚠️ **NEAR-DUPLICATE** |
| korea-chaebol-model vs south-korean-industrialization | 0.210 | ✅ Distinct |
| chile-pension-system vs chile-reforms | 0.048 | ✅ Distinct |

### vietnam-doi-moi.md / vietnam-transition.md — confirmed duplication

Both files cover Đổi Mới (1986–2010) with the same section skeleton (Historical context → Initial conditions → Policies → Outcomes → Distributional effects → Shortcomings) and **near-verbatim shared content**: identical outcome figures (GDP ~6–8%/yr, ~$150→~$1,200, poverty ~60%→~20%, exports ~$1B→$70B+, urbanization ~20%→~33%), identical distributional bullets (rural-urban migration, FDI enclave, ~1M SOE layoffs, "iron rice bowl", land grabs, South-vs-North inequality), identical shortcomings (2011–15 banking crisis ~$10B, SOE inefficiency, Transparency CPI ~120, 50-year land leases, pollution). `vietnam-doi-moi.md` is a longer "detailed" companion that itself states it "complements vietnam-transition.md" — but the overlap is far beyond complementarity; ~2/3 of token sequences match. **Recommend merging into one file or rewriting one to cover a distinct sub-topic** (e.g., doi-moi keeps reform-mechanism detail; transition covers macro outcomes/political economy).

### Corpus-wide case-study scan

Pairwise scan of all ~56 files in `29_HISTORICAL_CASE_STUDIES`: only the vietnam pair exceeded the 0.45 similarity threshold. No other near-duplicates in that directory. Domain treatises (245 files) were not pairwise-scanned this pass (Wave audits covered content quality); filename/topic diversity suggests low duplication risk, but a full-corpus shingle scan would be a worthwhile future check.

## 6. MASTER_INDEX coverage

`00_MASTER_INDEX/MASTER_INDEX.md` vs actual filesystem:

- ✅ All 25 department directories mapped with correct domain ranges (1–245) — verified against files on disk; every domain ID has exactly one file.
- ✅ Reference archives line covers dirs 26–42; names match actual contents (`indicators.csv`, `dictionary.csv`, `economists.csv`, `entities.jsonl`, `relations.jsonl`, `nepal.md` all exist as claimed).
- ✅ Reading paths are consistent with the directory structure.
- ⚠️ Dept 15's two supplement files (`schools_comparison.md`, `schools_debates.md`) are not mentioned in the index.
- ⚠️ `42_VERSION_HISTORY/` is **completely empty** — index lists it but there is no content (and no version-history file has ever been written).
- ⚠️ Index header still says "Wave 2 in progress" — stale status line; waves 1–2 audits are complete and this is the final structural pass.
- ⚠️ Index does not enumerate per-file entries (by design — it's a domain-level map), so "coverage" here means domain-level completeness, which is **complete**.

## 7. Remaining issues (consolidated)

| Sev | Issue |
|---|---|
| MED | `vietnam-doi-moi.md` / `vietnam-transition.md` near-duplicate (ratio 0.667) — merge or differentiate |
| MED | `42_VERSION_HISTORY/` empty — either populate or remove from index |
| LOW | Stale index status ("Wave 2 in progress"); dept-15 supplements unlisted; stray `.DS_Store` at root |
| INFO | Carried over from Wave 2 (unchanged, not re-audited for content): dept-24 boilerplate pseudo-derivations (files 226–235), 219/245 files <3,000-word floor, Melitz cutoff notation in `96_international-trade-theory.md`, `NN_` vs `NNN_` filename inconsistency, `84` §8 cosmetic heading |

## 8. Verdict

**Structural integrity: PASS.** All 245 domain files have valid YAML front matter and exactly 20 sequentially numbered sections; domain IDs 1–245 are complete with no gaps or duplicates. All 4 CSVs parse cleanly; both JSONL files are valid with zero dangling references; MASTER_INDEX covers all directories and domains. The only new structural finding is the vietnam case-study near-duplicate pair; everything else is inherited content-quality debt documented in Waves 1–2.
