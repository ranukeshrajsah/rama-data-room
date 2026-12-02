---
title: Naming Conventions
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/00_MASTER_INDEX/NAMING_CONVENTIONS.md
document_type: document
last_reviewed: 2026-11-30
status: "Normative for all new files; grandfather clause for pre-existing names."
---
# Naming Conventions

**RQFI Corpus — Master Index Supplement**
**Status:** Normative for all new files; grandfather clause for pre-existing names.

---

## 1. Filename Grammar

Canonical form for knowledge-division files:

```
<NN>_<topic_slug>.md
```

- `NN` — two-digit positional index, zero-padded (`00`–`99`). `00_` is reserved for the division overview (`00_DIVISION_OVERVIEW.md`); topical files use `01`–`99`.
- `topic_slug` — lowercase ASCII, words separated by single underscores, no spaces, no hyphens-as-separators (hyphens allowed *within* a word only when part of an established term, e.g., `mean_reversion` not `mean-reversion`).
- Length ≤ 60 characters excluding `.md`.
- Acronyms uppercased only when the term is canonically uppercase in the literature **and** the file is grandfathered (e.g., `VaR`, `GARCH`, `XVA`, `CDS`, `MBS`, `ETF`, `HFT`, `ML`, `NLP`, `RL`, `LLM`, `PCA`, `SDE`, `PDE`, `ODE`, `FFT`, `GPU`, `CPU`, `RAG`, `MEV`, `NFT`, `DeFi`, `AMM`, `TV`, `QMC`); new files prefer lowercase forms (`var_methodologies.md` is acceptable but `var` collides with shell/JS idioms — prefer `value_at_risk_*.md` for new content).

### 1.1 Examples

| Compliant | Non-compliant | Reason |
|---|---|---|
| `07_fixed_income_valuation.md` | `07 Fixed Income.md` | spaces |
| `11_mean_variance_optimization.md` | `11_Mean-Variance-Optimization.md` | hyphens + case |
| `16_bootstrap_resampling.md` | `16_BOOTSTRAP RESAMPLING.md` | case + spaces |
| `28_agent_based_market_simulation.md` | `28_ABM.md` | unexplained abbreviation |

## 2. Division Directory Names

`<NN>_<DIVISION_NAME>/` — uppercase snake, zero-padded two digits, matching `DIVISION_COVERAGE_MATRIX.md` exactly. The canonical set is `02`–`30`; the empty `NN+1` scaffolds are frozen — no new files may be added to them.

## 3. Infrastructure Divisions

Same grammar; overview files are named by function, not position:

- `MASTER_INDEX.md`, `MASTER_BLUEPRINT.md`, `MASTER_REGISTRY.md`, `MASTER_DATASET_CATALOG.md`, `MASTER_KNOWLEDGE_GRAPH.md`, `MASTER_CODE_LIBRARY.md`, `MASTER_REGULATORY_CATALOG.md`, `CHANGELOG.md`, `CORPUS_PROGRESS.md`, `00_AUDIT_FRAMEWORK.md`, `00_INDEX.md`.

Numbered topical files inside infrastructure divisions follow the same `NN_slug.md` rule.

## 4. Case Policy (Grandfathering)

The corpus currently mixes `snake_case` (most divisions) with `Title_Case` (notably `12_QUANTITATIVE_TRADING` files `01`–`45`, parts of `14`, `15`, `16`, `19`, `20`, `21`, `22`, `23`, `27`, `28`, `29`). Policy:

- **New files:** always lowercase snake_case.
- **Existing files:** retain names until touched by a merge, dedup, or substantive rewrite — at which point the file is renamed to snake_case with a redirect stub.
- **Never** rename purely for cosmetics in a content batch; cosmetic normalization is a dedicated consolidation batch (Batch A per `GAP_ANALYSIS_FILL_LIST.md`).

## 5. Reserved Names and Collision Rules

- `00_DIVISION_OVERVIEW.md` — exactly one per knowledge division; never duplicated, never renamed.
- Redirect stubs are named `<original>_MOVED.md` only when the original filename is referenced externally; otherwise a same-path stub is used and the file is `git mv`'d.
- No two files in the same division may share a basename modulo case and separators (`foo_bar.md` vs `Foo_Bar.md` vs `foo-bar.md` count as collisions).
- Filenames must not encode version numbers (`_v2`, `_final`, `_new`) — versioning lives in `43_VERSION_HISTORY/` and file headers.

## 6. Content Header Block

Every file (except redirect stubs) opens with:

```markdown
# <Title>

**RQFI — <Division Name>**
**Status:** Overview | Partial | Deep | Complete
**Fills:** G-xx (optional) | **Supersedes:** <path> (optional)
**See also:** <cross-refs> (optional)
```

## 7. Directory Hygiene

- No nested subdirectories inside division folders — flat file lists keep `find`/`wc` pipelines and retrieval simple.
- No non-`.md` assets inside the corpus except under `39_IMPLEMENTATION_CODE/` (code listings embedded as fenced blocks, not separate files, unless the file is >500 lines — then a `.py`/`.cpp` sibling is permitted with matching basename).
- Temporary/scratch files live outside the corpus tree entirely.

## 8. Migration Notes

When the `NN+1` scaffolds are eventually removed (Batch A), any inbound reference of the form `→ NN_NAME/file.md` must be rewritten to the canonical path in the same commit. `08_CROSS_REFERENCE_INDEX.md` is the authoritative map of such references.
