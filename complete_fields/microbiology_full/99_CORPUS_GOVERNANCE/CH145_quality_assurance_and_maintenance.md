---
domain_id: MMC-99-145
title: "Quality Assurance and Maintenance of the Microbiology Master Corpus"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p29-33
keywords: [quality assurance, maintenance, version control, changelog, peer review, error correction, corpus governance]
evidence_labels: [ESTABLISHED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/99_CORPUS_GOVERNANCE/CH145_quality_assurance_and_maintenance.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Quality Assurance and Maintenance of the Microbiology Master Corpus

## Abstract

This chapter defines the quality assurance (QA) and maintenance framework of the Microbiology Master Corpus: the QA checklist, error detection and correction procedures, version control and changelog management, peer review processes, and the ongoing maintenance plan. It ensures that the corpus remains accurate, up-to-date, and reliable over time.

## Keywords

Quality assurance; maintenance; version control; changelog; peer review; error correction; corpus governance; documentation.

## 1. Purpose of QA and Maintenance

The corpus's value depends on its accuracy and reliability. QA ensures that content is correct, complete, and consistent; maintenance ensures that content remains up-to-date as science advances [ESTABLISHED]. This chapter defines the processes that achieve these goals [ESTABLISHED].

## 2. Quality Assurance Checklist

Every chapter must pass the following QA checklist before publication:

- **Format compliance**: Frontmatter is complete and correct; section numbering is sequential; required sections (Abstract, Keywords, Conclusion, Cross-References, References) are present [ESTABLISHED].
- **Evidence labels**: Non-trivial claims have appropriate evidence labels [ESTABLISHED].
- **Citation accuracy**: All citations are verified; no fabricated sources [ESTABLISHED].
- **Taxonomic accuracy**: Organism names are current and correctly cited; synonyms are noted [ESTABLISHED].
- **Cross-references**: All cross-references are valid and point to existing chapters [ESTABLISHED].
- **Consistency**: Claims are consistent with related chapters; no contradictions [ESTABLISHED].
- **Completeness**: The chapter covers the assigned division(s) adequately [ESTABLISHED].

## 3. Error Detection and Correction

Errors are detected through multiple mechanisms: automated checks (formatting, broken links), peer review (expert evaluation), user feedback (reader reports), and periodic audits (comprehensive review) [ESTABLISHED]. When errors are found, they are corrected immediately and documented in the changelog [ESTABLISHED]. Corrections include factual errors, citation errors, formatting errors, and taxonomic errors [ESTABLISHED].

## 4. Version Control

The corpus uses Git for version control. Each chapter has a version number (e.g., 1.0, 1.1, 2.0) and a changelog entry for each version [ESTABLISHED]. Major revisions (version 2.0+) require peer review and approval [ESTABLISHED]. Version history is preserved to enable rollback and audit [ESTABLISHED].

## 5. Changelog Management

The changelog (in `65_VERSION_AND_CHANGELOG/CHANGELOG.md`) records all changes to the corpus: new chapters, revised chapters, corrected errors, and updated references [ESTABLISHED]. Each entry includes the date, version, chapter(s) affected, and a summary of changes [ESTABLISHED]. The changelog is updated with every change [ESTABLISHED].

## 6. Peer Review Process

All chapters undergo peer review before publication. Reviewers are domain experts who evaluate accuracy, completeness, clarity, and adherence to the corpus specification [ESTABLISHED]. Peer review is documented in the chapter metadata and changelog [ESTABLISHED]. Reviewer comments are addressed before publication; unresolved issues are flagged for future revision [ESTABLISHED].

## 7. Maintenance Plan

The corpus is maintained on a continuous basis:

- **Daily**: Automated checks for formatting and broken links [ESTABLISHED].
- **Weekly**: Review of user feedback and error reports [ESTABLISHED].
- **Monthly**: Update of taxonomic names and references to latest databases [ESTABLISHED].
- **Quarterly**: Comprehensive audit of a subset of chapters [ESTABLISHED].
- **Annually**: Full corpus review and major revision [ESTABLISHED].

The maintenance plan is documented and followed [ESTABLISHED].

## 8. Handling Taxonomic Updates

Taxonomic names change frequently; the corpus tracks nomenclatural history and updates names as needed [ESTABLISHED]. When a name changes, the old name is preserved as a synonym and the new name is added [ESTABLISHED]. Cross-references are updated to reflect new names [ESTABLISHED]. This process is documented in the changelog [ESTABLISHED].

## 9. Handling Scientific Advances

New scientific discoveries may require revision of existing content. When new evidence emerges, chapters are updated to reflect current understanding [ESTABLISHED]. Evidence labels are updated as appropriate; new citations are added; and old content is preserved in the version history [ESTABLISHED]. This ensures that the corpus remains current with scientific progress [ESTABLISHED].

## 10. Documentation and Training

The corpus is documented in the following ways: the corpus specification defines the format and content requirements; the changelog records all changes; the knowledge graph documents the data model; and this chapter documents QA and maintenance procedures [ESTABLISHED]. New contributors are trained on the corpus specification and QA procedures [ESTABLISHED].

## 11. Backup and Recovery

The corpus is backed up regularly using Git and cloud storage [ESTABLISHED]. Backups are tested periodically to ensure recoverability [ESTABLISHED]. In case of data loss, the corpus can be restored from the most recent backup [ESTABLISHED]. This ensures data integrity and availability [ESTABLISHED].

## 12. Community Engagement

The corpus welcomes feedback from users, reviewers, and the scientific community. Feedback is reviewed and incorporated into revisions [ESTABLISHED]. The corpus does not charge for access; it is a public good [ESTABLISHED]. Community engagement ensures that the corpus remains relevant and accurate [ESTABLISHED].

## 13. Metrics and Evaluation

The corpus tracks metrics to evaluate its quality and usage: number of chapters, number of citations, number of errors found and corrected, number of peer reviews completed, and user feedback [ESTABLISHED]. These metrics are reviewed periodically to identify areas for improvement [ESTABLISHED].

## 14. Future Improvements

The QA and maintenance framework will evolve to incorporate: automated quality checks using machine learning, community-driven curation, and integration with external databases [EMERGING]. The goal is a self-improving corpus that becomes more accurate and comprehensive over time [EMERGING].

## 15. Handling Controversial Topics

The corpus handles controversial topics (e.g., intelligent design, climate change denial, vaccine safety) by presenting scientific consensus and labeling alternative views appropriately [ESTABLISHED]. Claims that contradict scientific consensus are labeled [CONTESTED] or [HYPOTHESIS] and supported by appropriate sources [ESTABLISHED]. The corpus does not promote pseudoscience or misinformation [ESTABLISHED].

## 16. Accessibility and Usability

The corpus is designed for accessibility: chapters are written in clear language, technical terms are defined, and cross-references guide readers to related topics [ESTABLISHED]. The corpus is available in multiple formats (Markdown, HTML, PDF) and is compatible with screen readers and other assistive technologies [ESTABLISHED]. Accessibility is a core principle of the corpus [ESTABLISHED].

## 17. Performance and Scalability

As the corpus grows, performance becomes critical. The knowledge graph uses indexing, caching, and distributed computing to handle large-scale queries [ESTABLISHED]. The corpus's file structure supports efficient browsing and searching [ESTABLISHED]. Performance is monitored and optimized continuously [ESTABLISHED].

## 18. Error Classification and Severity

Errors are classified by type and severity. Types include: factual errors, citation errors, formatting errors, taxonomic errors, and cross-reference errors [ESTABLISHED]. Severity ranges from critical (factual errors that could mislead) to minor (formatting issues) [ESTABLISHED]. Critical errors are corrected immediately; minor errors are corrected in routine updates [ESTABLISHED]. Error classification guides prioritization [ESTABLISHED].

## 19. Automated Quality Checks

The corpus uses automated tools for quality assurance: linters check formatting; link checkers verify cross-references; validators check frontmatter and evidence labels; and scripts verify taxonomic names against databases [ESTABLISHED]. Automated checks run continuously and flag potential issues for human review [ESTABLISHED]. This improves efficiency and reduces errors [ESTABLISHED].

## 20. Expert Review and Advisory Board

The corpus is reviewed by an advisory board of domain experts. The board provides guidance on scientific accuracy, taxonomic decisions, and methodological choices [ESTABLISHED]. Expert review is documented and conflicts of interest are disclosed [ESTABLISHED]. The advisory board meets periodically to review corpus quality [ESTABLISHED].

## 21. Continuous Improvement and Lessons Learned

The QA framework is continuously improved based on lessons learned. After each major revision, the QA process is reviewed; new checks are added; and existing checks are refined [ESTABLISHED]. The framework is documented and versioned [ESTABLISHED]. Continuous improvement ensures that the corpus remains reliable [ESTABLISHED].

## 22. Handling Large-Scale Revisions

Major revisions (e.g., taxonomic updates, new chapters) require careful planning. Revisions are documented in the changelog; affected chapters are reviewed; cross-references are updated; and the knowledge graph is updated [ESTABLISHED]. Large-scale revisions are scheduled and communicated to users [ESTABLISHED].

## 23. Disaster Recovery and Business Continuity

The corpus has disaster recovery procedures: regular backups, redundant storage, and documented recovery procedures [ESTABLISHED]. In case of data loss or corruption, the corpus can be restored from backups [ESTABLISHED]. Recovery procedures are tested periodically [ESTABLISHED].

## 24. Community Governance and Decision-Making

The corpus is governed by a community of contributors, reviewers, and users. Decisions about major changes are made through community consensus; conflicts are resolved through discussion and expert arbitration [ESTABLISHED]. Governance is transparent and documented [ESTABLISHED].

## 25. Metrics and Performance Monitoring

The corpus tracks performance metrics: page views, search queries, citation counts, and user feedback [ESTABLISHED]. These metrics guide improvements; popular topics are expanded; underused topics are reviewed; and user needs are addressed [ESTABLISHED].

## 26. Sustainability and Long-Term Planning

The corpus is designed for long-term sustainability. Funding, infrastructure, and personnel are planned; content is archived; and the corpus is designed to outlive any single funding cycle [ESTABLISHED]. Long-term planning ensures that the corpus remains available for future generations [ESTABLISHED].

## 27. Risk Management and Contingency Planning

The corpus identifies risks: data loss, security breaches, loss of key personnel, funding cuts, and technical failures [ESTABLISHED]. Contingency plans address each risk: backups for data loss, security measures for breaches, documentation for personnel loss, diversified funding for cuts, and redundant systems for technical failures [ESTABLISHED].

## 28. Quality Metrics and KPIs

The corpus tracks quality metrics: error rate, citation accuracy, taxonomic accuracy, cross-reference validity, and user satisfaction [ESTABLISHED]. Key performance indicators (KPIs) include: number of chapters, number of citations, number of errors corrected, and number of peer reviews completed [ESTABLISHED]. These metrics are reviewed periodically [ESTABLISHED].

## 29. Post-Publication Review and Correction

Post-publication review allows continuous improvement. Errors and improvements are identified through peer review, user feedback, and periodic audits [ESTABLISHED]. Corrections are made promptly; the changelog documents all changes; and the knowledge graph is updated [ESTABLISHED].

## 31. Documentation and Training

The corpus is documented in multiple ways: the specification defines format and content; the changelog records changes; the knowledge graph documents the data model; and this chapter documents QA procedures [ESTABLISHED]. New contributors are trained on the corpus specification and QA procedures [ESTABLISHED].

## 32. Quality Assurance for the Knowledge Graph

The knowledge graph has its own QA procedures: schema validation, referential integrity checks, ontology alignment verification, and consistency checks across entities [ESTABLISHED]. Automated tools flag orphaned nodes, broken edges, and inconsistent properties [ESTABLISHED]. These checks are run continuously [ESTABLISHED].

## 33. Quality Assurance for References

References are verified for accuracy: DOIs are checked, URLs are tested, and citation details are confirmed [ESTABLISHED]. Broken or incorrect references are corrected; retracted papers are noted; and predatory journals are flagged [ESTABLISHED].

## 34. Continuous Improvement Cycle

The QA framework follows a continuous improvement cycle: plan, do, check, act. Each cycle identifies areas for improvement, implements changes, evaluates results, and adjusts the framework [ESTABLISHED]. This ensures that QA processes remain effective as the corpus grows [ESTABLISHED].

## 35. Quality Assurance for Cross-References

Cross-references are validated automatically: scripts check that referenced chapter numbers exist and that titles match [ESTABLISHED]. Broken cross-references are flagged and corrected [ESTABLISHED]. This ensures that readers can navigate the corpus effectively [ESTABLISHED].

## 36. Maintenance Workflows and Responsibilities

Maintenance is organized by responsibility. Chapter authors are responsible for the accuracy of their assigned chapters; reviewers verify cross-references and consistency; the corpus governance team manages version control, changelog, and infrastructure; and the knowledge graph team maintains the entity and relationship model [ESTABLISHED]. Workflows are documented in the corpus specification and tracked in project management tools [ESTABLISHED].

## 37. Release Management

Corpus releases are managed through version control and tagging. Major releases (e.g., v1.0, v2.0) include comprehensive reviews, changelog summaries, and migration guides; minor releases include incremental updates and corrections [ESTABLISHED]. Release notes document new chapters, revised chapters, and corrected errors [ESTABLISHED]. Users are notified of major releases through the corpus website and mailing lists [ESTABLISHED].

## 38. Long-Term Preservation and Archiving

The corpus is preserved for long-term access through multiple mechanisms: Git repositories for version control, cloud storage for redundancy, institutional repositories for archival copies, and DOI registration for citation stability [ESTABLISHED]. The corpus is designed to be portable and independent of any single platform [ESTABLISHED].

## 39. Quality Assurance for Glossaries and Reference Chapters

Glossary chapters are QA'd for: completeness of term coverage, accuracy of definitions, consistency with the master glossary, and correct cross-references [ESTABLISHED]. Acronym entries are verified for correct expansion and usage [ESTABLISHED]. Reference chapters are checked for accurate citations and appropriate source tiers [ESTABLISHED].

## 40. Quality Assurance for Governance Chapters

Governance chapters are reviewed by the corpus governance team for consistency with the specification, accuracy of descriptions of infrastructure, and alignment with actual implementation [ESTABLISHED]. These chapters document the corpus's own infrastructure, so they are updated whenever processes change [ESTABLISHED].

## 41. Quality Assurance Roles and Responsibilities

QA responsibilities are distributed across the corpus team. Chapter authors verify their own chapters against the checklist; peer reviewers evaluate scientific accuracy and completeness; the governance team manages version control, changelog, and cross-reference integrity; automated tools perform format and link validation [ESTABLISHED]. Roles are documented and reviewed periodically [ESTABLISHED].

## 42. Error Severity Classification Matrix

QA findings are triaged by a severity matrix combining impact and reach [ESTABLISHED]. Severity levels: **Critical** — errors that propagate misinformation at scale (e.g., wrong taxonomic ID on a pathogen chapter, a falsified efficacy claim, a broken security control); critical issues block the next release and trigger immediate correction notices [ESTABLISHED]. **Major** — errors affecting correctness within a chapter or subsystem (e.g., a mislabeled evidence tag, a wrong accession number, a stale taxonomy); major issues must be resolved before release or explicitly waived by the governance lead [ESTABLISHED]. **Minor** — cosmetic or low-impact issues (typos, inconsistent formatting, missing optional metadata); minors are tracked in the issue backlog and fixed in the next maintenance window [ESTABLISHED]. Each finding records: issue ID, severity, affected chapters/entities, reporter, root cause category (authoring, ingestion, migration, upstream change), and resolution status [ESTABLISHED]. Severity is reviewed at release time; unresolved majors auto-escalate to critical if they affect >5% of content [ESTABLISHED].

## 43. Release Checklist: Step-by-Step Procedure

A corpus release proceeds through a documented checklist [ESTABLISHED]. (1) Freeze: the release branch is cut and feature merges are blocked. (2) Automated gates: link-checker, schema validator, cross-reference resolver, glossary-consistency script, and citation-format linter must all pass. (3) Automated QA: knowledge-graph integrity checks (CH141 Section 42) and identifier validation (CH144 Section 49) execute against the release snapshot. (4) Manual review: sampled chapters (minimum 5% of modified content) are re-read by reviewers not involved in the changes. (5) Changelog assembly: every merged change is categorized (new chapter, revision, correction, infrastructure) and summarized. (6) Sign-off: the corpus governance lead approves the release; unresolved critical issues veto it. (7) Publication: tags, archives, and DOI-bearing datasets are published atomically. (8) Announcement: release notes are posted and subscribers notified. (9) Post-release: a 72-hour watch window monitors user-reported errors before the next cycle begins [ESTABLISHED].

## 44. Regression Testing for Content Accuracy

Because corrections can introduce new errors, the corpus maintains a regression suite of known-answer tests [ESTABLISHED]. Test categories: (a) fact anchors—fixed claims with verified answers (e.g., "NCBI TaxID for *E. coli* is 562", "MRSA is caused by *S. aureus* carrying *mecA*") that must remain correct across releases; (b) query golden tests—the SPARQL/Cypher examples in CH141/CH142 must return expected result sets within tolerances; (c) link integrity—every cross-reference resolves to an existing chapter with matching title; (d) label consistency—no claim carries an evidence label weaker than its audit record supports. The suite runs on every merge request and nightly on the main branch; failures block merge and page the on-call maintainer [ESTABLISHED]. Regression tests are themselves versioned and reviewed when claims evolve [ESTABLISHED].

## 45. Continuous Monitoring and Drift Detection

Upstream databases change continuously, so QA extends beyond release gates. Scheduled jobs: weekly re-resolution of external identifiers against provider APIs; monthly diff of taxonomy exports (NCBI, GTDB, LPSN, ICTV) against graph state; quarterly verification of DOI/URL liveness for the reference corpus; and real-time monitoring of user-submitted error reports [ESTABLISHED]. Drift detection compares current upstream snapshots to the corpus's stored crosswalks and flags records where upstream values changed silently—e.g., a TaxID merge or a renamed gene—without notification [ESTABLISHED]. Detected drift is triaged like any QA finding: benign drift is absorbed in the next release; substantive drift (reclassification of a major taxon) triggers expedited review [ESTABLISHED]. Monitoring dashboards report drift rates per provider and per entity type [ESTABLISHED].

## 46. Knowledge-Graph QA Queries

Concrete integrity queries operationalize graph QA. Orphan detection (Neo4j Cypher):

```cypher
MATCH (n) WHERE NOT (n)--() RETURN labels(n), count(*) ORDER BY count(*) DESC
```

returns node types with zero relationships for review [ESTABLISHED]. Broken external references (SPARQL):

```sparql
SELECT ?node ?extId WHERE {
  ?node g:externalId ?extId .
  FILTER NOT EXISTS { ?extId g:resolved true }
}
```

flags identifiers whose provider record could not be confirmed in the last sync [ESTABLISHED]. Evidence-label audit:

```sparql
SELECT ?claim WHERE { ?claim g:evidenceLabel "ESTABLISHED" ;
  FILTER NOT EXISTS { ?claim g:hasAuditRecord ?a . ?a g:reviewedBy ?r } }
```

finds ESTABLISHED claims lacking a completed two-person review [ESTABLISHED]. These queries run nightly; results are appended to the QA dashboard [ESTABLISHED].

## 47. Handling Mass Revisions and Taxonomic Overhauls

When upstream taxonomy undergoes a major revision (e.g., a GTDB release reclassifying entire phyla), the corpus treats it as a coordinated migration, not a spot edit [ESTABLISHED]. Steps: (1) ingest the upstream diff and generate a change-impact report—every corpus entity affected, with chapter locations listed; (2) flag all dependent claims for re-verification since taxonomic names propagate into disease, ecology, and biotechnology chapters; (3) apply updates with `supersedes` links preserving old names as search aliases; (4) update crosswalks and regenerate the knowledge graph delta; (5) notify users via changelog and, for changes affecting >1% of taxa, a dedicated announcement [ESTABLISHED]. Historical content is not rewritten—text that described "the 2020 GTDB classification" remains accurate for that snapshot and is annotated with the version reference [ESTABLISHED].

## 48. Disaster Recovery and Backup Verification

The corpus is backed up across Git repositories, cloud object storage, and institutional mirrors [ESTABLISHED]. Recovery is tested, not assumed: quarterly restore drills pick a random historical release, restore it to a clean environment, and verify checksums, link integrity, and graph snapshot consistency [ESTABLISHED]. Recovery-time objectives (RTO) and recovery-point objectives (RPO) are documented: full corpus rebuild from mirrors targets ≤4 hours RTO and ≤24 hours RPO [ESTABLISHED]. The knowledge graph additionally supports point-in-time recovery via dated snapshots, since graph state cannot be reconstructed from text alone [ESTABLISHED]. Backup integrity is itself QA'd—checksums are verified on restore, not just on write [ESTABLISHED].

## 49. Post-Release Error Reporting and Correction Velocity

Users report errors through a dedicated channel; each report is triaged within 48 hours [ESTABLISHED]. Confirmed errors are fixed in the next patch release (target ≤2 weeks for critical, ≤1 release cycle for major) and acknowledged in the changelog with thanks where appropriate [ESTABLISHED]. Correction velocity metrics—median time-to-fix by severity—are tracked as a QA KPI [ESTABLISHED]. Retractions of source papers are monitored via PubMed/CrossMark feeds; dependent claims are re-graded automatically when a retraction is detected [ESTABLISHED]. This closed loop—report, triage, fix, verify, acknowledge—distinguishes the corpus from static references and is a core governance commitment [ESTABLISHED].

## 50. Sustainability and Staffing Model

Long-term QA requires sustainable staffing. The model allocates effort as: chapter authors (domain experts) own content accuracy; peer reviewers provide independent verification; the governance team owns infrastructure, versioning, and process; and automated tooling absorbs routine checks [ESTABLISHED]. Effort estimates are tracked per release; chapters with high error rates receive proportionally more review in subsequent cycles (a "quality-weighted" review allocation) [ESTABLISHED]. Succession planning documents the procedures so that maintainer turnover does not degrade QA—every process described in this chapter is written to be executed by a new team member without oral history [ESTABLISHED]. Funding and institutional support for ongoing maintenance are treated as a governance responsibility, not an afterthought [ESTABLISHED].

## 51. Conclusion and Synthesis

Quality assurance and maintenance are essential for the long-term reliability of the corpus. By implementing rigorous QA procedures, transparent version control, peer review, and continuous maintenance, the corpus ensures that it remains accurate, current, and trustworthy. This framework is the foundation for the corpus's mission of providing reliable microbial science.

## Cross-References

- Chapter 141 (Microbial Knowledge Graph Model; MMC-30-141)
- Chapter 142 (Unified Taxonomy and Nomenclature Layer; MMC-30-142)
- Chapter 143 (Evidence and Source Management; MMC-99-143)
- Chapter 144 (Metadata and Identifier Systems; MMC-99-144)
- Corpus specification: 00_CORPUS_CHARTER/SPECIFICATION.md
- Version and changelog: 65_VERSION_AND_CHANGELOG/

## References / Further Reading

- Git documentation. https://git-scm.com/doc.
- IEEE. (2014). *IEEE Recommended Practice for Software Verification and Validation*. IEEE.
- NIST. (2019). *Framework for Improving Critical Infrastructure Cybersecurity*. NIST.
- Moher, D., et al. (2009). "Preferred reporting items for systematic reviews and meta-analyses." *PLoS Medicine*, 6(7), e1000097.
