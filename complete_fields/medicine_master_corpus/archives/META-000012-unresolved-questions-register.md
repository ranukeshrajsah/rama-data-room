---
title: "META-000012 — Unresolved-Questions Register"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000012-unresolved-questions-register.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: "Active — living register"
last_verified: 2026-11-25
cross_references: "CORPUS_LOG.md \"Unresolved questions\" fields; META-000004 (audit), META-000007 (uncertainty flagging), META-000014 (update protocol)"
---
# META-000012 — Unresolved-Questions Register

**Record type:** Meta/organizational register
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active — living register
**Last verified:** 2026-11-25
**Cross-references:** CORPUS_LOG.md "Unresolved questions" fields; META-000004 (audit), META-000007 (uncertainty flagging), META-000014 (update protocol)

## 1. Purpose and scope

Every CORPUS_LOG entry carries an "Unresolved questions" field, and every treatise's Ch 20 (advanced/emerging research) surfaces open problems. Without aggregation, these questions evaporate between installments. This register is the corpus-wide consolidation: a single queryable list of questions the corpus has explicitly identified as unresolved, with provenance, domain tags, and status. It is a *register of questions the corpus acknowledges it cannot yet answer* — not a TODO list for writers (that lives in PROGRESS.md plans) and not a list of corpus defects (that is META-000013).

## 2. Register format

Each entry uses: `UQ-NNNN | domain(s) | question | status | first raised | last touched`. Status values: **OPEN** (no resolution path yet), **INVESTIGATING** (active treatise coverage planned), **PARTIALLY RESOLVED** (some sub-questions answered), **RESOLVED-IN-CORPUS** (answered within corpus to current evidence state — may reopen if evidence changes), **DEFERRED** (out of scope for current phase).

## 3. Register — foundational and cross-cutting

- **UQ-0001 | Domains 01, 93 | Operationalization of the WHO health definition** — what measurable threshold separates "health" from "disease" on a population and individual level? Status: OPEN. First raised: Entry 001. Relevant to every clinical domain's definition chapters.
- **UQ-0002 | Domains 01, 05, 96–100 | AI governance for medical AI** — accountability, liability, validation standards for clinical AI across jurisdictions. Status: OPEN. Raised: Entries 001–002.
- **UQ-0003 | Domains 01, 76–80 | Health equity implementation** — how equity frameworks translate to resource allocation in diverse systems. Status: OPEN.
- **UQ-0004 | Domains 01, 10 | Population-vs-individual evidence gap** — when trial averages mislead for subgroups; transportability frameworks. Status: INVESTIGATING (domain_001 Ch 9–10 covers partially).
- **UQ-0005 | Domains 03, 93 | Professionalism under technological change** — how AI scribes/decision support alter the social contract of medicine. Status: OPEN.

## 4. Register — clinical and scientific

- **UQ-0006 | Domains 38, 79 | Occupational/environmental exposure boundary** — where occupational medicine ends and environmental medicine begins for shared exposures. Status: OPEN. Raised: Entry 004.
- **UQ-0007 | Domains 38 | Asthma–COPD overlap boundaries** — diagnostic and therapeutic management of ACOS/Asthma-COPD overlap. Status: INVESTIGATING. Raised: Entry 005.
- **UQ-0008 | Domains 83 | Sleep function hypotheses** — glymphatic clearance, synaptic homeostasis: open research questions. Status: OPEN (by nature — flagged as hypothesis, not corpus gap). Raised: Entry 003.
- **UQ-0009 | Domain 29/029 | Blastocystis pathogenicity; commensal–pathogen boundary for Candida** — Status: OPEN (contested). Raised: Entry 007.
- **UQ-0010 | Domains 29, 76–80 | NTD elimination feasibility** — whether chemotherapy alone achieves elimination vs. WASH/vector co-requirements. Status: OPEN. Raised: Entry 006.
- **UQ-0011 | Domain 29 | P. vivax-like variants and Duffy-negative restriction** — whether variants truly evade Duffy negativity at scale. Status: OPEN. Raised: Entry 007.
- **UQ-0012 | Domains 66–70 | Long-term safety of orexin antagonists; ezetimibe outcomes; GLP-1 class long-horizon effects** — Status: INVESTIGATING.
- **UQ-0013 | Domains 86–90 | Wearable/AI diagnostic validation gaps** — consumer-device evidence standards. Status: OPEN.

## 5. Register — archive and meta level

- **UQ-0014 | archives/ | DISEASE- vs ORPH- reconciliation** — overlap between `diseases/` DISEASE- records and `rare_diseases/` ORPH- records needs a reconciliation pass so the same entity isn't described divergently under two IDs. Status: OPEN. Raised: rare_diseases population entry.
- **UQ-0015 | corpus-wide | Blueprint coverage of departments 08/16** — whether to backfill formal blueprint files for departments lacking them (KI-0001). Status: DEFERRED pending blueprint revision decision.
- **UQ-0016 | corpus-wide | Long-term archive sustainability** — whether the 25 supplementary libraries envisioned in blueprint §2 will all be populated or whether scope consolidates. Status: OPEN.

## 7. Using the register in practice

Treatise authors drafting Ch 20 (advanced/emerging research) should consult this register and either engage the relevant UQ items or cite them as open. Archive record writers flagging U2/U4 items (META-000007) should check whether the item is already registered before minting a new UQ number — reuse beats duplication. Auditors treat register entries as *expected* uncertainty: a domain that acknowledges its UQ items is healthier than one that hides them. The register's growth is a sign of corpus maturity, not defect accumulation — provided entries carry status and provenance.

## 8. Governance

New entries are added when a CORPUS_LOG "Unresolved questions" field reports an item not already registered, or when a treatise Ch 20 surfaces a durable open question. Entries are never deleted — status changes to RESOLVED-IN-CORPUS with a pointer to the resolving content; if evidence later shifts, status reverts to OPEN with a note. Quarterly (per phase) the register is reviewed during corpus audits (META-000004 Level 3). Domains tagged in an entry should acknowledge it in their Ch 20 or synthesis where relevant.
