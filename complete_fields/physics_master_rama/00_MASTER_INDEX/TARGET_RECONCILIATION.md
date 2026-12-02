---
title: "TARGET RECONCILIATION — word-target discrepancies"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/00_MASTER_INDEX/TARGET_RECONCILIATION.md
document_type: document
last_reviewed: 2026-11-30
headline: "In every case where a plan and metadata both exist they agree with each other; all cross-source discrepancies are `DOMAIN_INDEX` vs (plan = metadata). **11 domains disagree.** Recommended default resolution: update DOMAIN_INDEX to the plan/metadata value (the plan is the operative artifact; metadata already matches it). No treatise files were modified."
---
# TARGET RECONCILIATION — word-target discrepancies

*Generated 2026-11-24 (audit pass). Sources compared:*
- `00_MASTER_INDEX/DOMAIN_INDEX.md` — "Target words" column (INDEX)
- `treatises/PHYS-D*/plan/TOC_AND_ALLOCATION.md` — "**Target:** N words" header (PLAN); per-part word table recomputed where present (SUM)
- `treatises/PHYS-D*/00_metadata.json` — `target_words` (META)

**Headline:** In every case where a plan and metadata both exist they agree with each other; all cross-source discrepancies are `DOMAIN_INDEX` vs (plan = metadata). **11 domains disagree.** Recommended default resolution: update DOMAIN_INDEX to the plan/metadata value (the plan is the operative artifact; metadata already matches it). No treatise files were modified.

## 1. Cross-source target discrepancies (INDEX ≠ PLAN ≠ META)

| Doc | Domain | INDEX target | PLAN target | META target | PLAN part-sum check | Recommended resolution |
|-----|--------|-------------:|------------:|------------:|---------------------|------------------------|
| PHYS-D23 | Nuclear Physics | 75,000 | 80,000 | 80,000 | sums to 80,000 ✓ | Update index → 80,000 |
| PHYS-D24 | Quantum Information Physics | 75,000 | 85,000 | 85,000 | sums to 85,000 ✓ | Update index → 85,000 |
| PHYS-D31 | Astrophysics | 75,000 | 80,000 | 80,000 | sums to 80,000 ✓ | Update index → 80,000 |
| PHYS-D33 | Cosmology | 100,000 | 85,000 | 85,000 | sums to 85,000 ✓ | Update index → 85,000 (metadata `known_limitations` already flags this: "reconcile index at generation time") |
| PHYS-D37 | Geophysics | 75,000 | 85,000 | 85,000 | sums to 85,000 ✓ | Update index → 85,000 |
| PHYS-D39 | Chemical Physics | 75,000 | 85,000 | 85,000 | sums to 85,000 ✓ | Update index → 85,000 |
| PHYS-D40 | Medical Physics | 75,000 | 90,000 | 90,000 | sums to 90,000 ✓ (14 parts, not 15 — see §3) | Update index → 90,000 |
| PHYS-D42 | Computational Physics | 75,000 | 80,000 | 80,000 | sums to 80,000 ✓ | Update index → 80,000 |
| PHYS-D45 | Accelerator Physics & Beam Physics | 60,000 | 80,000 | 80,000 | **sums to 76,000 ≠ 80,000** — see §2 | Update index → 80,000 AND fix plan allocation (+4,000 w unallocated) |
| PHYS-D47 | String Theory & Higher-Dimensional Physics | 80,000 | 90,000 | 90,000 | sums to 90,000 ✓ | Update index → 90,000 |
| PHYS-D48 | Dark Matter & Dark Energy Physics | 75,000 | 85,000 | 85,000 | sums to 85,000 ✓ | Update index → 85,000 |

Net effect if index is updated to plan/metadata values: corpus target ≈ **3.92M** words (index currently claims ≈ 3.83M; footer "≈ 3.83M" would need recomputing too).

## 2. Internal plan inconsistencies (allocation table sum ≠ stated total)

These plans state a target and print a `**Total**` row equal to it, but the per-part word allocations do not sum to that figure. Generation against these plans will overshoot/undershoot by the delta shown.

| Doc | Domain | Stated target | Σ part allocations | Δ | Notes |
|-----|--------|--------------:|------------------:|--:|-------|
| PHYS-D01 | Classical Mechanics | 75,000 | **85,000** | +10,000 | Parts table (lines ~141–158) sums to 85,000; Total row says 75,000. Domain already INSTALLMENTS COMPLETE — AUDIT PENDING; produced ~47k words, so target ambiguity affects audit expectations. |
| PHYS-D06 | Thermodynamics | 75,000 | **85,000** | +10,000 | Two-column parts table (~line 185) sums to 85,000; Total row says 75,000. Installment "Est. words" also notes "~77,500 → trim to 75,000 in practice". |
| PHYS-D11 | Electromagnetism | 80,000 | **88,000** | +8,000 | Allocation table (lines ~8–25): parts 3/4/5 at 9,600 each etc.; printed Total row claims 80,000. Domain in progress (Inst-04 of 10, ~22,900 words written). |
| PHYS-D16 | Special Relativity | 75,000 | **85,000** | +10,000 | Parts table (line ~342) is identical in values to D01's (4500/7500/9000×3/7500/10000/6000/5250/6000/2250/2250/3000/1500/2250) — likely copied template not re-summed. |
| PHYS-D45 | Accelerator Physics | 80,000 | **76,000** | −4,000 | Allocation table appears twice (lines ~220 and ~1850, "repeated for clarity"), both sum to 76,000 while Total row and header claim 80,000; file's own QA checklist asserts "sums to exactly 80,000" — assertion is wrong. |

All other 42 plan files with `TOC_AND_ALLOCATION.md` recompute cleanly (Σ parts = stated total = Total row).

## 3. Structural / coverage notes

- **PHYS-D40 Medical Physics** uses a **14-part** structure (no Part 15 / bibliography part folded differently); sum is internally consistent at 90,000. Not an error per se, but deviates from the 15-part template used everywhere else.
- **PHYS-D25 Foundations of Quantum** uses a two-column (side-by-side) allocation table; manually verified Σ = 75,000 ✓.
- **PHYS-D27 Solid State, PHYS-D29 Superconductivity, PHYS-D32 Stellar Physics** have only `plan/RECONNAISSANCE.md` — no TOC, no `00_metadata.json`. Index target (75,000 each) is the only stated target; nothing to reconcile yet.
- **PHYS-D34 Black Hole Physics** has `plan/TOC_AND_ALLOCATION.md` (target 80,000, Σ = 80,000 ✓, matches index) but **no `00_metadata.json`** — metadata file missing, should be created when generation starts.
- 46 of 50 domains have `00_metadata.json`; the four exceptions are D27, D29, D32 (pre-plan) and D34 (planned, metadata not yet generated).

## 4. Full agreement table (INDEX = PLAN = META)

For completeness — all domains where all three sources agree:

| Doc | Target | | Doc | Target | | Doc | Target |
|-----|-------:|---|-----|-------:|---|-----|-------:|
| D01* | 75,000 | | D18 | 75,000 | | D35 | 100,000 |
| D02 | 75,000 | | D19 | 75,000 | | D36 | 75,000 |
| D03 | 80,000 | | D20 | 100,000 | | D38 | 75,000 |
| D04 | 60,000 | | D21 | 80,000 | | D41 | 75,000 |
| D05 | 75,000 | | D22 | 80,000 | | D43 | 75,000 |
| D07 | 75,000 | | D25 | 75,000 | | D44 | 75,000 |
| D08 | 75,000 | | D26 | 80,000 | | D46 | 75,000 |
| D09 | 75,000 | | D28 | 75,000 | | D49 | 75,000 |
| D10 | 75,000 | | D30 | 75,000 | | D50 | 75,000 |
| D12 | 75,000 | | D34** | 80,000 | | | |
| D13 | 75,000 | | D15 | 75,000 | | | |
| D14 | 75,000 | | D17 | 80,000 | | | |

\* D01 target agrees across sources but its plan's part-table sums to 85,000 (see §2).
\** D34 has no metadata file; index = plan only.
D27, D29, D32: index-only (75,000 each; no plan/metadata yet).

## 5. Suggested action order (for parent decision)

1. Update `DOMAIN_INDEX.md` Target words for the 11 domains in §1 to plan/metadata values; recompute the "Corpus totals" footer (≈3.83M → ≈3.92M).
2. Fix the five internal allocation mismatches in §2 (D01, D06, D11, D16 over-allocated by 8–10k; D45 under-allocated by 4k) — either correct part values or the stated total, per domain owner's intent.
3. Create `00_metadata.json` for D34 when its generation begins; D27/D29/D32 will get theirs with their plans.
