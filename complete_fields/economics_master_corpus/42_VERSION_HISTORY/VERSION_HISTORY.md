---
title: "Version History — Economics Master Corpus"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/42_VERSION_HISTORY/VERSION_HISTORY.md
document_type: document
last_reviewed: 2026-11-30
corpus_root: "`north/economics_master_corpus/`"
coverage: "245 domain treatises (domains 1–245), 20 reference/archive directories (26–39), plus master index, architecture protocols, quality audits, progress registry, and this file."
note_on_dating: "all build activity was compressed into a single working day, **2026-11-24**; \"waves\" below are logical phases of one continuous build session, ordered by dependency and audit reports rather than calendar time. File-level timestamps and git history are not available for this corpus."
---
# Version History — Economics Master Corpus

**Corpus root:** `north/economics_master_corpus/`
**Coverage:** 245 domain treatises (domains 1–245), 20 reference/archive directories (26–39), plus master index, architecture protocols, quality audits, progress registry, and this file.
**Note on dating:** all build activity was compressed into a single working day, **2026-11-24**; "waves" below are logical phases of one continuous build session, ordered by dependency and audit reports rather than calendar time. File-level timestamps and git history are not available for this corpus.

---

## 1. Build timeline

### Phase 0 — Architecture & protocols
- Created `00_MASTER_INDEX/MASTER_INDEX.md` (coverage map, reading paths) and `01_CORPUS_ARCHITECTURE/ARCHITECTURE_AND_PROTOCOLS.md`.
- Fixed the conventions before any content was written: directory map, file-naming (`NNN_slug.md`), mandatory YAML header block, the 20-section treatise mandate, target depth (3,000–8,000 words), CSV/JSONL formats, and the scientific-integrity rules (no fabricated citations, stated assumptions, school pluralism).
- Status-label ladder established: `NOT STARTED → IN PROGRESS → DRAFT COMPLETE → RESEARCH VERIFIED → INTEGRATED → AUDITED → COMPLETE`.

### Phase 1 — 16-agent treatise wave (the bulk of the corpus)
Sixteen specialist subagents each owned a department block and wrote the first-pass treatises plus early archive seeds:

| Agent | Departments / archives | Output |
|---|---|---|
| agent-foundations-micro | Depts 1–2 (domains 1–17) + share of dept 3 | 17 treatises |
| agent-micro | Depts 3–4 (18–35) | advanced micro + macro |
| agent-macro | Depts 4–5 (26–45) | 20 treatises incl. school treatises |
| agent-math-econ | Depts 6 + archive 26 | 10 treatises + equations/models INDEX + 5 family files (51 model entries) |
| agent-econometrics | Depts 7–8 (56–75) | 20 treatises |
| agent-monetary-finance | Depts 9–10 (76–95) | 20 treatises |
| agent-international | Dept 11 (96–105) + archive 34 seed | 10 treatises + 4 policy dossiers |
| agent-development-history | Depts 12 + 16 (106–115, 146–155) | 20 treatises |
| agent-public-political | Depts 13–14 (116–135) | 20 treatises |
| agent-histthought-people | Dept 15 (136–145) + archive 31 seed | 10 treatises + economists.csv + 7 profiles |
| agent-labor-industrial | Depts 17–18 (156–175) | 20 treatises |
| agent-env-agri | Depts 19–20 (176–195) | 20 treatises |
| agent-urban-behavioral | Depts 21–22 (196–215) | 20 treatises |
| agent-specialized-digital | Depts 23–24 (216–235) | 20 treatises (~4k words each) |
| agent-advanced-frontier | Dept 25 (236–245) + archives 35, 36, 38, 39 seeds | 10 treatises + archive files |
| agent-countries-cases | Archives 27, 28, 29 | indicators.csv (67 rows), nepal.md + 12 country dossiers, 16 case studies |
| agent-reference-archives | Archives 30, 32, 33, 37 | dictionary.csv (365 entries), institutions.csv (72), bibliographies.md (238 entries), KG seed (718 entities / 1,435 relations) |

**Wave-1 output:** all 245 domain slots nominally assigned; 240/245 treatise files present at first audit. ~500+ files corpus-wide. Median treatise ≈ 2,540 words (below the 3,000-word floor — accepted as "DRAFT COMPLETE" pending expansion).

### Phase 2 — Backfill (domains 21–25)
Audit Wave 1 found domains **21–25 missing** (information economics, contract theory, auctions, social choice, public goods — they landed in `04_MACROECONOMICS/` as files 021–025 alongside domains 18–20). A backfill pass completed them; Audit Wave 2 confirmed **245/245 coverage, no gaps**.

### Phase 3 — Audit Wave 1 (`40_QUALITY_AUDITS/AUDIT_WAVE1_2026-11-24.md`)
- Automated checks on all 240 present treatises: YAML headers (present but schema-drifted across ≥7 `department:` formats), 20-section numbering, word counts, CSV/JSONL validity.
- Deep read of 12 treatises; ~40 author–year citations checked — all real and correctly dated; zero fabricated citations found.
- Key findings: 218/240 files below 3,000-word floor; 4 files with section-numbering defects (`84`, `137`, `141`, `142`); factual slips in `26` (Q2-2020 GDP annualization), `176` (Nordhaus Nobel year 2018 not 2019), `245` (unsourced market-cap/gig-work figures); weakest files `126` (restatement-heavy) and `226` (verbal pseudo-derivations); thin archives flagged (27 notes, 31 profiles, 33/35/36/38/39).
- KG validated clean: 0 dangling endpoints.

### Phase 4 — Fix pass (Wave-1 §7 recommendations)
- Repaired all 4 section-numbering files; corpus-wide re-scan later showed 245/245 with exact `## 1.`–`## 20.`.
- Corrected the three factual slips (26, 176, 245).
- Substantively rewrote `126_political-economy-power-structures.md` to 5,009 words with real formal content (median voter, Tullock dissipation, Olson threshold, Bhaduri–Marglin).
- Lengthened `226_digital-economics.md` (later fully rewritten — see Phase 6).

### Phase 5 — Audit Wave 2 (`40_QUALITY_AUDITS/AUDIT_WAVE2_2026-11-24.md`)
- Verified all Wave-1 fixes; confirmed 245/245 section compliance and complete coverage.
- Deeper math audit of 11 derivation-heavy treatises (~40 formulas): Slutsky, Shephard, KKT/envelope, OLS/sandwich, CAPM, Black–Scholes, Black–Litterman, gravity, Balassa RCA, PPP/IRP all verified.
- **One math error found:** `96_international-trade-theory.md` Melitz cutoff written as `(f_x/(1−α))^(1/σ)` — non-standard.
- Found dept 24 (226–235) still used a boilerplate "key result can be derived as follows" template with zero equations and 7–13× "contested" per file.
- Stats snapshot: median ≈ 2,544 words; 219/245 below 3,000-word floor.

### Phase 6 — Expansion waves & archive deepening (post-Audit-2)
Follow-up passes addressed Wave-2 findings and deepened the thin archives:

- **Dept 24 rewrite:** files 226–235 revised with real formalism (Rochet–Tirole-style two-sided pricing, Armstrong platform formulas, screening/monopoly-pricing equations in 226; "contested" counts dropped to 0–4; ~3.0–4.5k words each).
- **Melitz fix:** `96_international-trade-theory.md` §10 now gives the standard CES cutoff `φ* = (σf_x / ((σ−1)^{σ−1}B_x))^{1/(σ−1)}` with an explicit note that the earlier form was incorrect.
- **Archive 34 deepened:** 4 → 34 policy-instrument dossiers.
- **Archive 35:** 1 → 13 sector files (commodities, energy, pharma, semiconductors, etc.).
- **Archive 36:** 1 → 11 files (shadow banking, sovereign wealth funds, fintech, green finance, etc.).
- **Archive 38:** grew to 26 files — 25 discipline notes + `interdisciplinary_integration.md` + new `methodology/` subdirectory (4 files: causal inference, identification strategies, inference/validity, modeling/simulation).
- **Archive 39:** grew to 9 files — 8 frontier topic dossiers + `unresolved_questions.md`.
- **Archive 27:** added 7 per-domain `.md` notes (national accounts, prices/monetary, external sector, fiscal, financial system, labor, development/welfare, sectoral/environmental) alongside indicators.csv.
- **Dept 15:** added `schools_comparison.md` and `schools_debates.md` alongside the 10 treatises.
- **Dept 30:** dictionary.csv expanded 365 → 746 rows; 4 thematic concept `.md` files present (micro, macro, finance instruments, econometrics/institutional).
- **Dept 31:** economists.csv at 91 data rows (Piketty, Galbraith, Commons, Blaug added); 24 economist profiles present.
- **KG expansion rounds:** `entities.jsonl` 718 → **933** entities; `relations.jsonl` 1,435 → **2,634** relations (schema unchanged; re-validation of referential integrity after expansion is a pending verification step).
- **Dept 28/29:** country dossiers grew to 50 files (nepal.md flagship + 12 countries + Nepal province/regional splits + thematic notes); case studies grew to 53 files (near-duplicate pairs like `china-gradualism-vs-shock`/`china-reforms`, `japan-bubble-1990`/`japan-lost-decades` suggest expansion without deduplication).

### Phase 7 — Registry & version tracking (ongoing)
- `41_PROGRESS_REGISTRY/PROGRESS_REGISTRY.md` maintained as the authoritative per-department status board; `42_VERSION_HISTORY/` created (this directory).

---






## 2. Key decisions

- **Pluralist scope:** all schools treated fairly — neoclassical, Keynesian, Austrian, Marxian, institutional, behavioral, ecological, MMT, heterodox — per the integrity rules.
- **Status discipline:** nothing promoted past `DRAFT COMPLETE`; the label ladder exists but no treatise has reached RESEARCH VERIFIED/AUDITED/COMPLETE. Audits are filed under dept 40, not baked into file headers.
- **File formats:** treatises are Markdown with a mandatory YAML front-matter header (domain_id, title, department, status, agent, date); reference data uses CSV (UTF-8, header row); the knowledge graph uses JSONL with a documented schema (`37_KNOWLEDGE_GRAPH/schema.md`).
- **Integrity rules (mandatory for all writers):** never fabricate citations/DOIs/URLs/statistics; state model assumptions; name source types for empirical claims; distinguish established/mainstream/heterodox/speculative; correlation ≠ causation.
- **Verification protocol:** researchers never solely verify their own key claims; Wave-7-style audit agents do independent checks (two audit waves executed).
- **Depth policy:** 3,000–8,000 words target per treatise, "quality over padding" — in practice most files landed ~2.5k and the floor remains unmet corpus-wide.

## 3. Known limitations (as of this snapshot)

- **All treatises are DRAFT COMPLETE.** No file has been promoted to RESEARCH VERIFIED or beyond; citation verification has been author–year spot-checks only.
- **No external verification of citations:** the corpus contains zero DOIs/URLs, so nothing is link-verifiable; audits confirmed sampled author–year references are real but coverage is partial (~40 citations across 12 files deep-read).
- **Depth shortfall:** 219/245 treatises below the 3,000-word floor (median ≈ 2,544); shortest ~1,600 words (file 010).
- **Secondary dossiers thin:** country dossiers beyond nepal.md run ~1.1–1.4k words vs. the 1.2–2k target; case studies ~900–1,100 words each.
- **YAML header drift:** `department:` field has ≥7 inconsistent formats; `NNN_` vs `NN_` filename padding inconsistent (depts 02–09 padded, 10–25 bare).
- **Archive thinness partially remediated** but uneven: dept 33 has 2 files; dept 32 has only csv + notes; dept 26 spot-check still pending.
- **KG expansion unverified:** entity/relation counts grew ~30%/83% after Audit 1; referential integrity re-check pending.
- **Possible near-duplicate case studies** (china-*, japan-*, vietnam-*, taiwan-* pairs) need dedup review.
- **Dept 24 rewrite is recent** — the math audit predates it; a re-audit of the new equations is advisable before any promotion.

## 4. Continuation notes

- Re-run the section/word-count/header audit after the post-Wave-2 expansion passes settle; then prioritize the shortest ~30 treatises for the expansion pass already queued in the registry (depts 02, 03, 05, 07, 08, 17, 18 flagged).
- Normalize YAML headers and filename padding (single pass, mechanical).
- Re-validate the KG (`entities.jsonl`/`relations.jsonl`) for dangling endpoints post-expansion; update `37_KNOWLEDGE_GRAPH/schema.md` counts if it cites them.
- Dedup review of `29_HISTORICAL_CASE_STUDIES/` pairs; expand secondary country dossiers toward the 1.2–2k floor.
- Before any status promotion: a citation-verification pass (author–year spot checks) and a math re-audit of dept 24's new formalism.
- `41_PROGRESS_REGISTRY/PROGRESS_REGISTRY.md` remains authoritative for per-department status; keep it in sync with this file.
