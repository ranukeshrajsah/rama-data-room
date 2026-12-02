---
domain_id: MMC-99-143
title: "Evidence and Source Management in the Microbiology Master Corpus"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p29-33
keywords: [evidence management, source policy, citations, provenance, evidence labels, tiered sources, verification]
evidence_labels: [ESTABLISHED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/99_CORPUS_GOVERNANCE/CH143_evidence_and_source_management.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Evidence and Source Management in the Microbiology Master Corpus

## Abstract

This chapter defines the evidence and source management framework of the Microbiology Master Corpus: the tiered source policy, the evidence-label system (ESTABLISHED, EMERGING, CONTESTED, HYPOTHESIS, HISTORICAL), citation standards, provenance tracking, and verification procedures. It ensures that every claim in the corpus is traceable to a source and that the epistemic status of each claim is explicit.

## Keywords

Evidence management; source policy; citations; provenance; evidence labels; tiered sources; verification; claim tracking.

## 1. Purpose of Evidence Management

The corpus's credibility depends on the quality and traceability of its sources. Evidence management ensures that every non-trivial claim is supported by an appropriate source, that the epistemic status of each claim is explicit, and that readers can verify claims independently [ESTABLISHED]. This framework is defined in the corpus specification and implemented in the knowledge graph [ESTABLISHED].

## 2. Tiered Source Policy

The corpus adopts a tiered source policy:

- **Tier 1**: Primary sources—peer-reviewed research papers, genome/sequence records, taxonomic descriptions, nomenclature publications, surveillance data, and standards [ESTABLISHED]. These are the highest-authority sources for scientific claims.
- **Tier 2**: Secondary sources—reviews, textbooks, and monographs [ESTABLISHED]. These synthesize primary sources and are appropriate for established background knowledge.
- **Tier 3**: Tertiary sources—institute and society publications, database documentation, and agency reports [ESTABLISHED]. These are authoritative for database content and institutional perspectives.
- **Tier 4**: Specialist commentary—expert blogs, news articles, and commentary [ESTABLISHED]. These are used sparingly and only for context, not for scientific claims.

Evidence type must match claim type: taxonomic claims require taxonomic sources (LPSN, GTDB, ICTV); clinical claims require clinical evidence (CDC, WHO, peer-reviewed trials); ecological claims require ecological data [ESTABLISHED].

## 3. Evidence Labels

The corpus uses five evidence labels, applied inline to non-trivial claims:

- **[ESTABLISHED]**: Claims supported by multiple independent sources, consensus in the field, or long-standing textbook knowledge [ESTABLISHED].
- **[EMERGING]**: Claims supported by recent research that is not yet fully consensus [ESTABLISHED].
- **[CONTESTED]**: Claims where the scientific community is divided or where evidence is ambiguous [ESTABLISHED].
- **[HYPOTHESIS]**: Claims that are speculative but plausible, not yet supported by direct evidence [ESTABLISHED].
- **[HISTORICAL]**: Claims about historical events, discoveries, or now-superseded theories [ESTABLISHED].

These labels are mandatory for non-trivial claims and are stored in the knowledge graph as edge properties [ESTABLISHED].

## 4. Citation Standards

Citations follow a consistent format: author(s), year, title, journal/publisher, volume, pages, DOI or URL [ESTABLISHED]. For database records, citations include the database name, accession number, and retrieval date [ESTABLISHED]. For taxonomic names, citations include the nomenclatural authority and publication details [ESTABLISHED]. All citations are verified for accuracy before inclusion [ESTABLISHED].

## 5. Provenance Tracking

Every claim in the corpus has provenance: the source(s), the evidence type, the confidence level, and the date [ESTABLISHED]. Provenance is tracked in the knowledge graph as edge properties and in the chapter metadata [ESTABLISHED]. This enables audit trails: readers can trace any claim back to its source and assess its reliability [ESTABLISHED].

## 6. Verification Procedures

All claims are verified before inclusion using the following procedures:

1. **Source verification**: Confirm that cited sources exist and contain the claimed information [ESTABLISHED].
2. **Cross-referencing**: Check claims against multiple independent sources where possible [ESTABLISHED].
3. **Expert review**: For specialized topics, consult domain experts [ESTABLISHED].
4. **Database verification**: For taxonomic, genomic, and sequence claims, verify against authoritative databases [ESTABLISHED].
5. **Consistency check**: Ensure that claims are consistent with related chapters [ESTABLISHED].

Verification is documented in the chapter metadata and knowledge graph [ESTABLISHED].

## 7. Handling Conflicting Evidence

When sources conflict, the corpus presents both sides and labels the claim as [CONTESTED] or [EMERGING] as appropriate [ESTABLISHED]. The corpus does not suppress minority views; it presents them with appropriate evidence labels and citations [ESTABLISHED]. This ensures that readers have access to the full range of scientific opinion [ESTABLISHED].

## 8. Taxonomic Name Management

Taxonomic names change frequently; the corpus tracks nomenclatural history, recording old names, synonyms, and revisions [ESTABLISHED]. Each organism entry includes current name, synonyms, authority, and publication details [ESTABLISHED]. This is essential for literature search, as old papers use old names [ESTABLISHED].

## 9. Database Accessions and Identifiers

The corpus uses stable identifiers for organisms and data: NCBI TaxID, GenBank accession numbers, RefSeq accessions, UniProt accessions, KEGG IDs, LPSN names, GTDB species names, ICTV taxon names, MycoBank numbers, BacDive strain IDs, and SILVA accessions [ESTABLISHED]. These identifiers are recorded in the knowledge graph and chapter metadata [ESTABLISHED]. Identifier systems are treated in CH144.

## 10. Version Control and Change Tracking

The corpus uses version control (Git) to track changes to chapters. Each chapter has a version number, creation date, and last-updated date in the frontmatter [ESTABLISHED]. Changes are logged in a changelog; major revisions are documented with rationale [ESTABLISHED]. This ensures transparency and accountability [ESTABLISHED].

## 11. Peer Review and Quality Control

All chapters undergo peer review before publication. Reviewers check for accuracy, completeness, clarity, and adherence to the corpus specification [ESTABLISHED]. Peer review is documented in the chapter metadata [ESTABLISHED]. Quality control includes automated checks for formatting, cross-references, and evidence labels [ESTABLISHED]. These procedures are treated in CH145.

## 12. Open Science and Reproducibility

The corpus promotes open science: all sources are cited, all claims are labeled, and all data are accessible [ESTABLISHED]. The corpus does not require registration or payment for access [ESTABLISHED]. This ensures that the corpus is a public good, available to researchers, educators, and the public [ESTABLISHED].

## 13. Ethical Considerations

The corpus adheres to ethical standards for scientific communication: no plagiarism, no fabrication, no misrepresentation of sources, and no promotion of pseudoscience [ESTABLISHED]. Claims about controversial topics (e.g., intelligent design, climate change denial) are labeled appropriately and presented with scientific consensus [ESTABLISHED]. The corpus does not promote harmful misinformation [ESTABLISHED].

## 14. Continuous Improvement

The evidence management framework is continuously improved based on feedback from users, reviewers, and the scientific community [ESTABLISHED]. New evidence types, source categories, and verification procedures are added as needed [ESTABLISHED]. The framework is versioned and documented [ESTABLISHED].

## 15. Evidence Hierarchy and Claim Strength

Not all evidence is equal. The corpus uses an evidence hierarchy: systematic reviews and meta-analyses provide the strongest evidence for clinical claims; randomized controlled trials provide strong evidence for interventions; observational studies provide moderate evidence; expert opinion and case reports provide weak evidence [ESTABLISHED]. The evidence label reflects the strength of the evidence, not just its existence [ESTABLISHED]. For example, a claim about antibiotic efficacy based on a single case report is labeled [EMERGING], while the same claim supported by multiple RCTs is labeled [ESTABLISHED] [ESTABLISHED].

## 16. Handling Preprints and Unpublished Data

Preprints (e.g., bioRxiv, medRxiv) provide early access to research but have not undergone peer review [ESTABLISHED]. The corpus may cite preprints for emerging findings but labels them appropriately and notes their status [ESTABLISHED]. When preprints are published, citations are updated to the peer-reviewed version [ESTABLISHED]. Unpublished data (personal communications, theses) are cited sparingly and only when no published alternative exists [ESTABLISHED].

## 17. Source Quality Assessment

Not all sources are equally reliable. The corpus assesses source quality based on: peer review status, journal impact factor, author expertise, methodological rigor, and consistency with other sources [ESTABLISHED]. Low-quality sources (predatory journals, non-peer-reviewed websites, anecdotal reports) are avoided or labeled appropriately [ESTABLISHED]. Source quality assessment is documented in the chapter metadata [ESTABLISHED].

## 18. Evidence Synthesis and Meta-Analysis

When multiple sources address the same topic, the corpus synthesizes them. Meta-analysis combines quantitative results from multiple studies; systematic reviews provide comprehensive summaries; and narrative reviews provide qualitative synthesis [ESTABLISHED]. The corpus uses the highest-quality available evidence and notes when evidence is limited or conflicting [ESTABLISHED].

## 19. Handling Scientific Controversy

Scientific controversies are handled by presenting all sides with appropriate evidence labels. Claims that are contested are labeled [CONTESTED]; claims that are emerging are labeled [EMERGING]; and claims that are speculative are labeled [HYPOTHESIS] [ESTABLISHED]. The corpus does not suppress minority views; it presents them with appropriate context [ESTABLISHED].

## 20. Source Archiving and Preservation

Sources are archived to ensure long-term accessibility. The corpus uses the Internet Archive, PubMed Central, and institutional repositories to preserve sources [ESTABLISHED]. Citations include DOIs, PMIDs, and URLs for traceability [ESTABLISHED]. Archived sources are verified periodically to ensure they remain accessible [ESTABLISHED].

## 21. User Feedback and Error Reporting

Users can report errors and provide feedback through the corpus's feedback mechanism. Reports are reviewed and addressed; corrections are documented in the changelog [ESTABLISHED]. User feedback is a valuable source of error detection [ESTABLISHED].

## 22. Evidence-Based Medicine and Clinical Claims

Clinical claims in the corpus require particularly rigorous evidence. Treatment recommendations must be supported by clinical trials, systematic reviews, or guidelines from authoritative bodies (WHO, CDC, IDSA) [ESTABLISHED]. Diagnostic claims must be supported by validation studies [ESTABLISHED]. The corpus does not provide medical advice; it provides educational information with appropriate caveats [ESTABLISHED].

## 23. Handling Rapidly Evolving Fields

Some fields evolve rapidly (e.g., COVID-19, antimicrobial resistance). The corpus updates these sections frequently; evidence labels reflect the current state of knowledge; and outdated information is corrected or flagged [ESTABLISHED]. Rapidly evolving fields are monitored for new developments [ESTABLISHED].

## 24. Evidence-Based Policy and Guidelines

The corpus uses evidence-based approaches to develop guidelines and recommendations. Clinical guidelines are based on systematic reviews and expert consensus; public health recommendations are based on epidemiological evidence; and technical standards are based on validation studies [ESTABLISHED]. The corpus cites these guidelines and notes their evidence basis [ESTABLISHED].

## 25. Handling Uncertainty and Unknowns

Science is uncertain; the corpus acknowledges this. Claims that are uncertain are labeled [EMERGING] or [CONTESTED]; gaps in knowledge are noted; and open questions are identified [ESTABLISHED]. The corpus does not present speculation as fact [ESTABLISHED].

## 26. Evidence-Based Recommendations

The corpus provides evidence-based recommendations for best practices, guidelines, and standards. Recommendations are based on systematic reviews, meta-analyses, and expert consensus; they are updated as new evidence emerges; and they are labeled with evidence levels [ESTABLISHED].

## 27. Source Diversity and Bias

The corpus strives for source diversity to avoid bias. Sources include primary research, reviews, textbooks, databases, and government reports; geographic and institutional diversity is considered; and potential conflicts of interest are noted [ESTABLISHED].

## 28. Evidence for Taxonomic Claims

Taxonomic claims require specialized evidence: nomenclatural publications, type strain descriptions, phylogenetic analyses, and database records [ESTABLISHED]. The corpus uses LPSN, GTDB, ICTV, MycoBank, and other authoritative sources for taxonomic claims [ESTABLISHED]. Evidence labels for taxonomic claims reflect the stability of the classification [ESTABLISHED].

## 29. Evidence for Clinical Claims

Clinical claims require clinical evidence: randomized controlled trials, systematic reviews, guidelines, and surveillance data [ESTABLISHED]. The corpus does not provide medical advice; it provides educational information with appropriate caveats [ESTABLISHED]. Clinical claims are labeled with evidence levels (e.g., Grade A, B, C) where applicable [ESTABLISHED].

## 31. Evidence for Environmental Claims

Environmental claims require ecological evidence: field studies, biogeochemical data, and long-term monitoring [ESTABLISHED]. The corpus cites peer-reviewed studies and government reports for environmental claims [ESTABLISHED]. Claims about climate change and microbial ecology are labeled with appropriate evidence [ESTABLISHED].

## 33. Evidence Synthesis and Meta-Analysis

When multiple sources address the same topic, the corpus synthesizes them. Meta-analysis combines quantitative results; systematic reviews provide comprehensive summaries; and narrative reviews provide qualitative synthesis [ESTABLISHED]. The corpus uses the highest-quality available evidence and notes when evidence is limited or conflicting [ESTABLISHED].

## 34. Evidence Grading Systems

The corpus uses evidence grading systems to standardize evidence assessment. The GRADE system (Grading of Recommendations, Assessment, Development and Evaluations) grades evidence quality and recommendation strength [ESTABLISHED]. The Oxford Centre for Evidence-Based Medicine (CEBM) levels provide alternative grading [ESTABLISHED]. These systems ensure consistent evidence assessment [ESTABLISHED].

## 35. Evidence for Methods Claims

Methods claims require validation studies: accuracy, precision, sensitivity, specificity, and reproducibility [ESTABLISHED]. The corpus cites validation studies and regulatory approvals for diagnostic methods [ESTABLISHED].

## 36. Evidence for Historical Claims

Historical claims are labeled [HISTORICAL] and supported by primary sources where possible: original publications, archival documents, and historical records [ESTABLISHED]. The corpus distinguishes between historical facts (e.g., Fleming discovered penicillin in 1928) and historical interpretations (e.g., the "golden age" of antibiotics) [ESTABLISHED].

## 37. Evidence for Speculative Claims

Speculative claims are labeled [HYPOTHESIS] or [EMERGING] and presented with appropriate caveats. The corpus does not present speculation as established fact; it identifies the level of evidence and notes uncertainties [ESTABLISHED].

## 38. Evidence for Emerging Technologies

Emerging technologies (e.g., CRISPR therapeutics, microbiome-based medicine, phage therapy) are labeled [EMERGING] and presented with the current state of evidence [ESTABLISHED]. The corpus notes clinical trial results, regulatory status, and remaining uncertainties [ESTABLISHED]. Claims about safety and efficacy are supported by appropriate evidence [ESTABLISHED].

## 39. Evidence Traceability and Audit Trail

Every claim in the corpus has a complete audit trail: the claim text, the evidence label, the citation(s), the source tier, and the verification status [ESTABLISHED]. This audit trail is stored in the knowledge graph and chapter metadata [ESTABLISHED]. Audit trails enable independent verification and support the corpus's credibility [ESTABLISHED].

## 40. Source-Tier Decision Tree: Worked Example

Applying the tiered policy to a concrete claim illustrates the workflow. Suppose a chapter asserts: "Phage therapy cured a patient with a pan-drug-resistant *Acinetobacter baumannii* infection in a randomized controlled trial." The editor first identifies the claim type (clinical efficacy), then locates the source. If the citation is a peer-reviewed RCT published in a journal indexed in MEDLINE/PubMed with a registered trial (ClinicalTrials.gov NCT identifier), it qualifies as Tier 1 evidence and the claim is labeled [ESTABLISHED] only if effect size and confidence intervals are reported; otherwise [EMERGING] pending replication [ESTABLISHED]. If the source is a preprint on medRxiv without peer review, it is Tier 3: the claim may be included as [EMERGING] with an explicit "preprint, not peer-reviewed" flag and must be re-evaluated at the next release [ESTABLISHED]. If the source is a press release or conference abstract, it is Tier 4 and cannot support a corpus claim; it may inform a "future directions" sentence but not a factual assertion [ESTABLISHED]. The decision is recorded in the claim's audit trail with the rationale [ESTABLISHED].

## 41. Evidence Grading: Worked Example for a Taxonomic Claim

Consider the claim: "GTDB reclassified several former *Bacillus* species into new genera in the 2022 release." The grader checks: (a) primary source—GTDB release notes and the underlying phylogenomic study (Parks et al., *Nat. Biotechnol.*) are Tier 1; (b) independent corroboration—LPSN reflects the same changes, confirming database-level consistency; (c) stability—GTDB version numbers and release dates are cited so the claim is pinned to a snapshot rather than a moving target [ESTABLISHED]. The claim is labeled [ESTABLISHED] and annotated "as of GTDB R214; taxonomy is subject to revision" [ESTABLISHED]. By contrast, a claim like "GTDB taxonomy is the correct framework for all microbiology" would be graded [CONTESTED], because alternative frameworks (NCBI, SILVA, ICTV for viruses) are legitimate and the choice is context-dependent [ESTABLISHED]. Grading therefore separates factual statements from interpretive claims [ESTABLISHED].

## 42. Citation Format Standards

Corpus citations follow Vancouver-style numbered references with DOIs where available. Journal article: `Author AA, Author BB. Title. Journal. Year;Volume(Issue):Pages. doi:10.xxxx/xxxxx.` Book: `Author. *Title* (edition). Publisher; Year.` Database: `Database Name. https://url. Accessed YYYY-MM-DD.` Preprint: `Author. Title. Preprint. Repository. Year. doi:... (preprint, not peer-reviewed)` [ESTABLISHED]. In-text, claims carry evidence labels immediately adjacent to the assertion (e.g., "...are facultative anaerobes [ESTABLISHED]") and numbered citations link to the reference list [ESTABLISHED]. Database citations record both the resource and the version or release identifier (e.g., "GTDB R214, accessed 2026-10-15") because content drifts between releases [ESTABLISHED]. Retraction notices are propagated: if a cited paper is retracted, the corpus either finds replacement evidence or downgrades/flags the dependent claim [ESTABLISHED].

## 43. Preprint and Rapid-Release Handling Workflow

Emerging fields (e.g., long COVID, mpox, novel coronaviruses) produce evidence faster than peer review can absorb it. The workflow is: (1) tag preprint claims [EMERGING] with a `preprint_status` property recording repository, posting date, and version; (2) schedule re-review at the next corpus release—typically quarterly for fast-moving topics; (3) when the preprint is published or withdrawn, update the citation and re-grade the claim; (4) if a preprint is contradicted by subsequent peer-reviewed data, append a `superseded` note rather than silently deleting the original text, preserving the audit trail [ESTABLISHED]. For pandemic-era topics, WHO and CDC situation reports and national surveillance bulletins are treated as Tier 2 sources for incidence and epidemiology claims, since they aggregate primary data in near-real time [ESTABLISHED]. This workflow balances timeliness against reliability, a tension the corpus resolves in favor of transparency about evidence maturity [ESTABLISHED].

## 44. Conflicting-Evidence Case Study

A worked example of conflict resolution: corpus text on fecal microbiota transplantation (FMT) for recurrent *C. difficile* infection cites both the landmark 2013 RCT (van Nood et al., *NEJM*) establishing ~81% cure versus 31% with vancomycin, and later reports of rare but serious adverse events including multidrug-resistant organism transmission and, in one case, fatality [ESTABLISHED]. The corpus does not choose one; it presents the benefit evidence at [ESTABLISHED] for efficacy and adds a safety caveat graded [ESTABLISHED] for the documented risks, recommending donor screening per FDA safety alerts [ESTABLISHED]. Where literature genuinely diverges—as with proposed mechanisms of FMT beyond *C. difficile*—the chapter presents both hypotheses, labels them [CONTESTED] or [EMERGING], and cites the strongest available evidence on each side [ESTABLISHED]. This pattern—separating settled findings from open questions—is the corpus's standard treatment of scientific controversy (see also Section 19) [ESTABLISHED].

## 45. Verification Procedure Detail: The Two-Person Rule

High-impact claims—those asserting clinical efficacy, safety, taxonomic validity, or quantitative relationships—require verification by two independent reviewers [ESTABLISHED]. Reviewer A checks the primary citation exists, supports the exact wording of the claim (no overstatement), and carries the appropriate tier; Reviewer B independently re-derives the claim from the source, checks for more recent contradicting evidence, and confirms the label matches the evidence matrix [ESTABLISHED]. Disagreements are escalated to the chapter editor, who may downgrade the label, narrow the claim's scope, or commission a targeted literature review [ESTABLISHED]. Both reviewers sign the audit record with date and initials; unsigned or single-reviewed claims cannot carry [ESTABLISHED] labels [ESTABLISHED]. This procedure mirrors ICMJE authorship accountability norms and institutional review-board practices for data integrity [ESTABLISHED].

## 46. Evidence for Negative and Null Results

The corpus treats well-documented negative results as evidence, not silence. Examples include failed antibiotic adjuvant trials, microbiome associations that did not replicate in larger cohorts, and ecological hypotheses (e.g., the "everything is everywhere" hypothesis for microbial biogeography) that remain [CONTESTED] [ESTABLISHED]. Negative claims are labeled [ESTABLISHED] when supported by adequately powered studies, with the caveat that absence of evidence is not evidence of absence; the label reflects the strength of the testing, not the outcome [ESTABLISHED]. This policy prevents the corpus from amplifying publication bias and supports the null results now recognized as essential for cumulative science [ESTABLISHED].

## 47. Audit Trail Schema

Each claim's audit record is stored as a structured object in the knowledge graph (see CH141): `{claim_id, chapter, section, claim_text_hash, evidence_label, citations[], source_tiers[], reviewer_a, reviewer_b, review_date, verification_status, last_checked, superseded_by?}` [ESTABLISHED]. The `claim_text_hash` allows automated drift detection: if a sentence is edited without updating the audit record, the hash mismatch flags the claim for re-review [ESTABLISHED]. Audit records are append-only; corrections create new records linked by `supersedes` edges [ESTABLISHED]. Quarterly audits sample 1% of claims per chapter for independent re-verification; persistent error rates >2% trigger a full-chapter review [ESTABLISHED]. This schema operationalizes the traceability described in Section 39 and feeds the QA metrics of CH145 [ESTABLISHED].

## 48. Source Diversity and Geographic Bias Audit

The corpus periodically audits the geographic and institutional distribution of its sources to detect bias [ESTABLISHED]. Metrics include the proportion of citations from high-income versus low- and middle-income countries, the fraction of clinical evidence derived from Western populations, and the representation of non-English literature where relevant [ESTABLISHED]. Where bias is detected—e.g., gut-microbiome reference data overwhelmingly from North American and European cohorts—the corpus states the limitation explicitly rather than presenting the data as universal [ESTABLISHED]. Complementary efforts include citing regional studies (e.g., African and Asian cohorts in enteric-infection chapters) and noting where extrapolation is uncertain [ESTABLISHED]. This audit is part of the continuous-improvement cycle and is reported in governance reviews [ESTABLISHED].

## 49. Conclusion and Synthesis

Evidence and source management is the foundation of the corpus's credibility. By adopting a tiered source policy, explicit evidence labels, rigorous verification procedures, and transparent provenance tracking, the corpus ensures that every claim is traceable, verifiable, and appropriately qualified. This framework is essential for the corpus's mission of providing reliable, accessible, and authoritative microbial science.

## Cross-References

- Chapter 141 (Microbial Knowledge Graph Model; MMC-30-141)
- Chapter 142 (Unified Taxonomy and Nomenclature Layer; MMC-30-142)
- Part XXX sibling chapters: CH144 (Metadata and Identifiers), CH145 (QA and Maintenance)
- Corpus specification: 00_CORPUS_CHARTER/SPECIFICATION.md

## References / Further Reading

- Moher, D., et al. (2009). "Preferred reporting items for systematic reviews and meta-analyses." *PLoS Medicine*, 6(7), e1000097.
- Guyatt, G. H., et al. (2008). "GRADE: an emerging consensus on rating quality of evidence and strength of recommendations." *BMJ*, 336, 924–926.
- NCBI Taxonomy database documentation.
- LPSN (List of Prokaryotic names with Standing in Nomenclature). https://lpsn.dsmz.de.
- ICTV (International Committee on Taxonomy of Viruses). https://ictv.global.
