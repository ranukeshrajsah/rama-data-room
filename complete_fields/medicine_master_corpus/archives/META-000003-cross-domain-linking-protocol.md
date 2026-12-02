---
title: "META-000003 — Cross-Domain Linking Protocol"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000003-cross-domain-linking-protocol.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: Active
last_verified: 2026-11-25
cross_references: "MASTER_BLUEPRINT.md §§4,6; META-000001 (architecture), META-000002 (ID registry), META-000012 (unresolved questions)"
---
# META-000003 — Cross-Domain Linking Protocol

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** MASTER_BLUEPRINT.md §§4,6; META-000001 (architecture), META-000002 (ID registry), META-000012 (unresolved questions)

## 1. Purpose and scope

The corpus is deliberately non-siloed: clinical domains rest on basic-science domains, diagnostics precede clinical management, and emerging-medicine domains synthesize everything prior. This record defines *how* domains, treatise parts, and archive records reference one another so that the corpus behaves as a navigable knowledge graph rather than 100+ disconnected documents. It governs three link types: prose cross-domain references, structured cross-reference sections, and entity-ID citations.

## 2. Link taxonomy

**Type A — Domain references.** References to other domains' treatises by domain number and title, e.g., "Domains 16–20 (physiology)" or "domain 79 (occupational medicine)". Format: `Domain NN — Title` on first mention in a section; bare `Domain NN` thereafter.

**Type B — Chapter/section pointers.** References to specific treatise locations, e.g., "see Ch 9 of domain_038/treatise_part002.md" or "domain_001 Ch 11 cognitive errors". These are the highest-value links for readers following an argument across domains.

**Type C — Entity-ID citations.** References to structured records (`DISEASE-000012`, `EV-000003`, `GUIDE-000010`). These are the most durable because serials never change; file paths may move but IDs persist.

## 3. Where links live

- **Treatise parts:** each part ends or embeds "Cross-domain links" statements in the narrative and, where the structure allows, in a closing synthesis section. Deepening installments should *add* links, not restate them.
- **PROGRESS.md files:** per-domain records carry a "Cross-domain links" line per installment in `CORPUS_LOG.md` and often in the PROGRESS table; these are the authoritative inventory of a domain's neighborhood.
- **Archive records:** every record has a `Cross-references` header line plus inline links in body sections (see META-000011 schema).
- **CORPUS_LOG.md:** every entry records "Cross-domain links" per blueprint §6 — this is the corpus-wide link ledger.

## 4. Directionality and symmetry

Links are nominally directional (A→B) but the protocol treats them as edges in an undirected graph for audit purposes: if domain A's treatise makes substantive use of domain B's content, then B's PROGRESS.md or synthesis should eventually acknowledge the relationship, especially when B is foundational. In practice, foundational domains (I–V) are cited by nearly everyone and acknowledge this via their "interdisciplinary connections" chapters rather than exhaustive back-links. The asymmetry is acceptable for leaf→root references; it is *not* acceptable for peer clinical domains that share boundary content (e.g., domain 38 respiratory ↔ domain 79 occupational lung disease), which require mutual acknowledgment.

## 5. Boundary-content protocol

When two domains share a subject (occupational lung disease, sleep medicine overlapping neurology and pulmonology, pharmacology appearing in every clinical domain), the rule is: the *owning* domain carries the deep treatment; the *borrowing* domain gives a scoped summary and links to the owner. Ownership is determined by the department blueprint's domain scope. Borrowers must link to the owner's treatise part and, where a record exists, to the entity archive. The borrower must not silently duplicate deep content — duplication creates divergence risk when one copy is later corrected.

## 6. Link granularity standards

- Cite the most specific target available: entity record > treatise chapter > treatise part > domain > department.
- For guidelines and trials, cite the record (`GUIDE-000010`, `STUDY-`/`EV-` IDs) rather than only the publication.
- For pending entities (record not yet written), say so explicitly: "DISEASE- records pending for major entities" — do not fabricate IDs.
- Avoid link rot: prefer IDs over file paths; when paths are needed (treatise parts are not ID-addressed), include the full relative path.

## 7. Verification and audit

Link integrity is checked during the Part XXIII quality audit (META-000004): every entity ID cited must resolve to a file; every domain number cited must exist in the blueprint registry; every "see Ch N" pointer must correspond to a chapter actually present in the target part. Broken or dangling links are logged in META-000013 and repaired or annotated.

## 8. Worked patterns

- **Foundational citation:** a domain_038 part on PFT interpretation links *to* domain_001 (evidence/diagnostic reasoning), domains 16–20 (respiratory physiology), domain_029's diagnostics deepening (shared assay logic), and EV-000006 (diagnostic accuracy methodology). It does not attempt to re-derive likelihood-ratio theory — it cites domain_001 Ch 19.
- **Boundary borrowing:** domain_079's pneumoconiosis section summarizes the entities and links to domain_038's occupational-lung-disease chapter as owner; domain_038 reciprocally links to domain_79 for exposure-assessment frameworks. Neither duplicates the other's depth.
- **Pending reference:** a clinical domain drafted before its diagnostics domain exists writes "diagnostic methodology per domain_031–035 (pending)" rather than fabricating content — the pending marker is resolved in a later deepening pass.
- **Record citation:** once `DISEASE-`/`TEST-`/`DRUG-` records exist for an entity discussed in a treatise, the treatise's reference section upgrades prose mentions to ID citations; the record's own cross-references point back to the treatise parts that use it.

## 9. Anti-patterns

Do not: invent cross-references to domains that do not exist; cite blueprint files that are absent (department_08/16) as if they were authoritative; use links to pad apparent scholarship without substantive use; create circular "see also" stubs that add no information. Links exist to serve the reader's navigation, not to inflate connectivity metrics.
