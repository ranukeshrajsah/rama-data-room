---
title: "QA Report — medicine_master_corpus corpus"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/progress/QA_REPORT.md
document_type: meta
last_reviewed: 2026-11-30
---
# QA Report — medicine_master_corpus corpus

Generated: 2026-11-24 (automated scan; report only — nothing fixed)

Scope: `domains/domain_001`–`domain_100` (`PROGRESS.md` + `treatise_part*.md`).
Companion stats: `progress/CORPUS_STATS.md`.

## 1. Structure verification — PASS

- All **100** directories `domain_001`–`domain_100` exist. No missing, extra, or misnamed domain dirs.
- Every domain has `PROGRESS.md` and **≥1** treatise file (756 treatise files total).
- Treatise part numbering is contiguous (`treatise_part001.md` … `partNNN.md`) in every domain — **no gaps, no duplicates, no non-canonical filenames**.
- No subdirectories inside domain dirs; no non-`.md` files inside `domains/`.


## 2. Stray files in `domains/`

- `domains/.DS_Store` — macOS metadata file at the `domains/` root. Only stray file found. Recommend deleting (not done — report only).

## 3. Corpus totals (see CORPUS_STATS.md for full table)

- Total treatise words: **5,040,799** across **756** treatise files.
- Largest: domain_030 (81,863 words, 12 parts); smallest: domain_089 (30,822 words, 5 parts).
- Note: directory is named `medicine_master_corpus` but all 100 domains are **medicine/biomedical** topics — possible misnomer worth confirming.

## 4. Markdown artifacts

### 4a. Unbalanced `**` (bold) — 8 files

| File | Line | Issue |
|---|---|---|
| `domain_004/treatise_part002.md` | 124 | `**scale type*` — bold opened with `**` but closed with single `*` |
| `domain_029/treatise_part008.md` | 176 | Single line with 19 `**` markers (odd); malformed bold around species names, e.g. `**Mucor` spp., **Rhizomucor pusillus`` |
| `domain_042/treatise_part007.md` | 146 | `- **CSF leak repair, pituitary abscess drainage, Rathke's cleft cyst.` — missing closing `**` (sibling bullets use `:**`) |
| `domain_051/treatise_part006.md` | 47 | One 6,417-char single-line paragraph containing 97 `**` markers (odd) — one unclosed/mis-paired bold; needs manual review |
| `domain_072/treatise_part004.md` | 277 | Stray trailing `**` after `(ScvO2)`: `…(ScvO2)** indicates oxygen delivery…` |
| `domain_083/treatise_part001.md` | 310 | `**N2 (NREM stage 2):****` — malformed terminator (should be `:**`) |
| `domain_092/treatise_part002.md` | 28 | `- **Administrative: finance, HR, IT, marketing, executive offices.` — missing closing `**` (siblings: `**Revenue-producing:**`, `**Support:**`) |
| `domain_096/treatise_part002.md` | 318 | `**Rule-based accelerated titration (Storer et al., 1989):` — missing closing `**` |

### 4b. Stray backticks — 4 files

Pervasive pattern: a stray `` ` `` after italicized binomial/species names (e.g. `*Candida``, `*Aspergillus fumigatus``, `*N. meningitidis``) — the backtick appears to be a typo for nothing/italic close.

- `domain_029/treatise_part007.md` — ~23 stray backticks (lines 145, 153, 157–158, 303, …)
- `domain_029/treatise_part008.md` — ~169 stray backticks (dozens of lines: 25, 41, 50, 55, 58, 62–67, 74–75, 84, 90, 92, 104, 107, 124–126, 144, 151, 158, 162, 166, 170, 177, 179, 183, 185, 190–192, 202, 238–240, 245, 247–248, …)
- `domain_030/treatise_part007.md` — ~87 stray backticks (lines 67–68, 70, 76, 84, 114–115, 121, 125, 135, 289, 291, 304, 317, 319, 323–326, 330–331, 349–351, 363–364, 595, …)
- `domain_067/treatise_part007.md` — line 86: lone `` ` `` on its own line immediately after heading `### 24.2 Vitamin K content of foods — practical guidance`

Note: triple-backtick fenced code blocks (e.g. `domain_004/treatise_part003.md` L23, `domain_056/treatise_part007.md` L50) are legitimate and were excluded from this check.

### 4c. Unbalanced `__` — none found.

### 4d. Duplicated headings — 4 files

| File | Lines | Issue |
|---|---|---|
| `domain_010/treatise_part001.md` | 250, 254 | `### 4.4 Complement system` appears twice back-to-back with overlapping/near-duplicate content |
| `domain_017/PROGRESS.md` | 69, 75 | `## Unresolved questions carried forward` duplicated; PROGRESS itself lists "Remove duplicated 'Unresolved questions' block" as pending — still present |
| `domain_057/treatise_part001.md` | 168, 172 | `### 11.2 Hemorrhage protocols and systems of care` duplicated with a near-identical paragraph (minor wording differences) |
| `domain_026/treatise_part003.md` | 416/427, 694/766, 755 | Identical `####` subheadings repeated: `#### Clinical syndromes` ×3, `#### Diagnostic and therapeutic implications` ×2, `#### Identification and treatment` ×2 — possibly intentional per-pathogen structure, but heading text is identical and unverifiable without parent context |

### 4e. Whitespace (trivial — not fixed)

- **209 lines** with trailing whitespace across **50 files** (worst: `domain_024` — all 8 treatise files + PROGRESS.md affected).
- **10 files** missing a final newline at EOF (e.g. `domain_073/treatise_part008.md`, `domain_081/treatise_part006.md`, `domain_075/treatise_part004.md`, `domain_026/treatise_part003.md`, `domain_026/treatise_part004.md`, `domain_032/treatise_part002.md`, `domain_039/treatise_part002.md`, `domain_040/treatise_part007.md`, `domain_040/treatise_part008.md`, `domain_085/treatise_part004.md`).

## 5. Summary of issues by severity

- **High (content corruption risk):** unbalanced `**` in 8 files (§4a); stray backtick epidemic in domains 029/030/067 (§4b); duplicated sections in domains 010, 017, 057 (§4d).
- **Low:** `domains/.DS_Store`; trailing whitespace (209 lines); 10 missing EOF newlines; possible `medicine_master_corpus` naming mismatch.
- **Clean:** directory completeness, PROGRESS.md presence, treatise counts/numbering, `__` balance, canonical filenames.

## 6. Cleanup pass (2026-11-24) — all §4/§2 artifacts fixed

- **§4a unbalanced `**` — all 8 fixed:**
  - `domain_004/treatise_part002.md` L124: `**scale type*` → `**scale type**`
  - `domain_029/treatise_part008.md` L176: rewrote the Mucorales genera list — 9 genus names had `**Name`` (bold opened, stray backtick instead of `**` close); all now `**Name**`, `*Absidia*` italic restored; line now has 28 balanced `**`
  - `domain_042/treatise_part007.md` L146: `Rathke's cleft cyst.` → `Rathke's cleft cyst.**`
  - `domain_051/treatise_part006.md` L47: inserted missing `**` close after `can contract)` in the ePTFE mesh phrase (realigned all 97 subsequent bold pairs)
  - `domain_072/treatise_part004.md` L277: removed stray `**` after `(ScvO2)`
  - `domain_083/treatise_part001.md` L310: `**N2 (NREM stage 2):****` → `**N2 (NREM stage 2):**`
  - `domain_092/treatise_part002.md` L28: `**Administrative:` → `**Administrative:**`
  - `domain_096/treatise_part002.md` L318: added missing `**` after `(Storer et al., 1989):`
- **§4b stray backticks — all fixed:** the `` ` `` was a typo for the italic-closing `*` in `*Genus species`` binomial patterns. Converted `` ` `` → `*` in `domain_029/treatise_part007.md` (21), `domain_029/treatise_part008.md` (157), `domain_030/treatise_part007.md` (87); removed the lone-backtick line in `domain_067/treatise_part007.md` L86. Legitimate code spans preserved (blueprint-reference lines, `treatise_part*.md` filename spans, fenced blocks).
- **§4d duplicated headings — fixed:** removed the second `### 4.4 Complement system` block in `domain_010/treatise_part001.md` (kept the fuller first version; second was a near-duplicate summary); removed the second `### 11.2 Hemorrhage protocols and systems of care` block in `domain_057/treatise_part001.md` (kept first); removed the duplicated `## Unresolved questions carried forward` block in `domain_017/PROGRESS.md`. `domain_026/treatise_part003.md` `####` headings verified as legitimate per-pathogen structure — left unchanged.
- **§4e whitespace — fixed:** stripped trailing whitespace on 209 lines across 50 files; added missing EOF newlines to the same 10 files listed.
- **§2 — fixed:** deleted `domains/.DS_Store`.

Post-fix verification: zero odd-`**` lines in all 8 previously-flagged files (remaining odd-per-line `**` counts elsewhere are legitimate bold spans wrapping across lines); zero stray backticks outside legitimate code spans; each deduplicated heading now appears exactly once.
