---
title: Rama Physics Test Corpus
corpus_id: rich
corpus_path: rich/physics/README.md
document_type: index
last_reviewed: 2026-11-30
citation_anchors: "`[[cite:RECORD_ID]]` inline, where `RECORD_ID` is any"
record_metadata: "tabular records carry `record_id`, `record_type`,"
latex: "`$...$` inline, `$$...$$` display. `articles/streaming_stress.md`"
---
# Rama Physics Test Corpus

A deterministic, self-contained fixture corpus for exercising Rama AI's
ingestion, retrieval, streaming, and rich-rendering pipeline. Every file is
static, valid, and cross-referenced; nothing requires network access or live
hardware.

## Layout

```
physics/
├── manifest.json            # machine-readable index of every file
├── index.tsv                # flat index (path, record_id, kind, features, refs)
├── README.md                # this file
├── articles/                # rich markdown notes (headings, callouts, LaTeX, citations)
├── datasets/                # tabular + series data (jsonl/tsv/json)
│   └── series/              # chart-ready numeric series
├── assets/
│   ├── images.jsonl         # per-asset metadata (caption, dims, alt, OCR text)
│   ├── plots/               # PNG plots & readouts
│   └── diagrams/            # SVG schematics/diagrams
├── transcripts/             # ASR-style transcripts in 4 formats + ground truth
├── web/                     # raw HTML page + clean extract + extraction targets
├── code/                    # runnable physics snippets
├── scripts/                 # deterministic generators (rebuild assets/manifest)
└── schemas/                 # JSON Schemas for each record family
```

## Conventions

**Epistemic markers** (blockquote callouts, one per claim block):

| Marker | Meaning |
|---|---|
| `> **[VERIFIED LAW]**` | Experimentally established result |
| `> **[DERIVED]**` | Follows by derivation from stated axioms |
| `> **[APPROXIMATION]**` | Regime-limited; boundary conditions apply |
| `> **[CONTESTED]**` | Interpretation disputed |
| `> **[OPEN QUESTION]**` | Unresolved / beyond current theory |

**Citation anchors:** `[[cite:RECORD_ID]]` inline, where `RECORD_ID` is any
`record_id` in `datasets/*` or an `PHYS-ART-*` article id. Articles end with a
reference table mapping anchors → record/topic/tags.

**Record metadata:** tabular records carry `record_id`, `record_type`,
`topic`, `subtopic`, `tags`, `confidence`, `source_ref` per the schemas in
`schemas/`.

**LaTeX:** `$...$` inline, `$$...$$` display. `articles/streaming_stress.md`
deliberately includes unclosed delimiters, currency-vs-math `$` traps, and
mid-chunk splits — do not "fix" them.

## Regenerating

```
python3 scripts/build_corpus_assets.py   # datasets + assets (deterministic)
python3 scripts/build_manifest.py        # manifest.json + index.tsv
```

All generators use fixed seeds / closed-form math, so outputs are
byte-stable across runs.

## Feature coverage map

| Rama capability | Fixtures |
|---|---|
| Markdown/heading rendering | `articles/*.md` |
| LaTeX inline+display, edge cases | articles §math; `streaming_stress.md` §8 |
| Tables (md + tsv + jsonl) | articles tables; `datasets/*.tsv|jsonl` |
| Chart rendering | `datasets/series/*.json`; `assets/plots/*.png` |
| Node-edge diagrams | `datasets/*graph*.json`; `assets/diagrams/*.svg` |
| Image/OCR/lightbox | `assets/images.jsonl`; `assets/plots|diagrams/*` |
| HTML cleaning/extraction | `web/lab_page_raw.html` vs `lab_page_clean.md` |
| Transcript extraction | `transcripts/*` (jsonl/tsv/srt/vtt) |
| Streaming stress | `articles/streaming_stress.md` |
| Runnable code | `code/*.py` |
