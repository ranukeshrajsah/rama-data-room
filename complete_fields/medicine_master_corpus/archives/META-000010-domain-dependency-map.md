---
title: "META-000010 — Domain Dependency Map"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000010-domain-dependency-map.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: Active
last_verified: 2026-11-25
cross_references: "MASTER_BLUEPRINT.md §§7–8; META-000001 (architecture), META-000003 (linking), META-000012 (unresolved questions)"
---
# META-000010 — Domain Dependency Map

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** MASTER_BLUEPRINT.md §§7–8; META-000001 (architecture), META-000003 (linking), META-000012 (unresolved questions)

## 1. Purpose and scope

The blueprint's recommended generation order (§8) encodes a dependency structure: later domains presuppose earlier ones. This record makes that structure explicit as a dependency map — which departments/domains must be substantively drafted before which others can be written at full depth, and where the hard vs. soft dependencies lie. It serves scheduling (what can run in parallel), quality (what must exist before a clinical domain can cite it), and audit (whether a domain's prerequisites are actually met).

## 2. Dependency classes

**Hard dependencies (blocking).** A domain cannot reach its quality bar without the prerequisite content existing: clinical domains need diagnostics (Dept VII), basic sciences (Depts II–V), and relevant foundational methodology (Dept I). Writing domain 38 (respiratory) before domain 31–35 (diagnostics) exists produces a treatise with unverifiable test claims and broken cross-links.

**Soft dependencies (quality-enhancing).** A domain is improved by but not blocked on the prerequisite: e.g., pharmacology depth (Dept XIV) improves every clinical domain but clinical domains can be drafted with pharmacology at treatise-summary level and deepened later.

**Peer/synergistic dependencies.** Domains at the same level that share boundary content and should be drafted in awareness of each other (e.g., domain 38 respiratory ↔ domain 79 occupational/environmental; domain 83 sleep ↔ domains 41–45 neuro/endocrine and 47 psychiatry).

## 3. The layered dependency structure

**Layer 0 — Foundations (Dept I, Domains 01–05).** Everything depends on this layer: epistemology, evidence-based medicine, research methodology, terminology, ethics. It is the corpus's root node. No domain should be marked complete before Dept I is substantially drafted — though in practice parallel drafting has occurred and is logged.

**Layer 1 — Basic sciences (Depts II–V, Domains 06–25).** Biological/molecular (06–10), anatomy (11–15), physiology (16–20), pathology/disease mechanisms (21–25). Clinical domains cite these constantly; they are hard dependencies for clinical treatises' basic-science chapters.

**Layer 2 — Diagnostics (Dept VII, Domains 31–35) + Microbiology/infectious (Dept VI, 26–30).** Diagnostics is the blueprint's explicit gate before clinical domains. Infectious disease sits at the boundary — microbiology basics feed diagnostics and clinical infectious disease.

**Layer 3 — Clinical medicine (Depts VIII–XIII, Domains 36–65).** Internal medicine (36–40), neuro/endocrine/heme/onc/derm (41–45), specialized clinical (46–50), surgical (51–55), additional surgical (56–60), life-stage/special populations (61–65). These depend on Layers 0–2.

**Layer 4 — Therapeutics, supportive, preventive, lifestyle (Depts XIV–XVII, Domains 66–85).** Pharmacology (66–70), emergency/rehab/supportive (71–75), preventive/population/global (76–80), nutrition/lifestyle/performance (81–85). These depend on clinical domains for disease context and on basic sciences for mechanism.

**Layer 5 — Technology, systems, emerging (Depts XVIII–XX, Domains 86–100).** Medical technology/digital health (86–90), systems/policy/professional practice (91–95), advanced/translational/emerging (96–100). These synthesize all prior layers — highest dependency, latest in order.

## 4. Critical-path observations

- **Diagnostics gate:** blueprint §8 places Dept VII before clinical domains for good reason — a clinical treatise written without PFT/biomarker/imaging foundations produces unverifiable claims. In practice domain_038 was drafted early (Entry 005) under a working blueprint; its diagnostics chapters cite EV- and domain-level sources rather than domain_031–035 treatises, which remain thinner. This is a documented soft-fail, logged as a known issue.
- **Cross-cutting domains:** domains 77 (epidemiology), 78–80 (global/preventive), 88 (AI), 93 (ethics/law), 100 (future medicine) are cited by nearly every domain; their late placement means early domains reference them aspirationally. META-000003's linking protocol handles this via "pending" markers.
- **Supplementary archives** proceed in parallel once parent domains are drafted (blueprint §8.7) — entity records lag treatises by design.

## 5. Department-level dependency summary

| Layer | Departments | Domains | Hard-prerequisite layers |
|-------|-------------|---------|--------------------------|
| 0 | I — Foundations | 01–05 | none (root) |
| 1 | II–V — Basic sciences | 06–25 | Layer 0 |
| 2 | VI–VII — Micro/ID + Diagnostics | 26–35 | Layers 0–1 |
| 3 | VIII–XIII — Clinical | 36–65 | Layers 0–2 |
| 4 | XIV–XVII — Therapeutics/preventive/lifestyle | 66–85 | Layers 0–3 (soft on 3 for pharm) |
| 5 | XVIII–XX — Technology/systems/emerging | 86–100 | All prior (hardest) |

## 6. Soft-dependency deepening passes

When the corpus entered deepening mode (post-first-pass installments), the dependency map inverted its use: deepening passes on clinical domains could proceed in parallel precisely because their hard dependencies (basic sciences, diagnostics methodology) were already drafted at first-pass depth. The map thus has two regimes — *first-pass drafting* (strict layer order) and *deepening* (parallel within and across layers, bounded by topical relevance). Audit Level-2 checks apply the first-pass regime's expectations only to domains whose prerequisites were genuinely available at drafting time; later-drafted domains are held to the stricter standard.

## 7. Using the map

For scheduling: maximize parallel work within a layer; never start a Layer-N domain's deepening pass while its Layer-(N−1) hard dependencies are <50% drafted. For audit: a domain's Level-2 audit (META-000004) should verify that its hard-dependency treatises exist and are non-trivial. For writers: check this map before assuming a cross-reference target exists.
