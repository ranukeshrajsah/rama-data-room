---
domain_id: MB-XXIX-147
title: Evidence and Scientific Reliability System
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-147
keywords: [evidence classification, scientific reliability, replication, consensus, emerging research, contested findings, superseded interpretations, hypothesis, confidence, metadata schema, corpus governance]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/00_CORPUS_CHARTER/LEGACY_EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md
document_type: document
last_reviewed: 2026-11-25
---

# Evidence and Scientific Reliability System






## Abstract

The Microbiology Master Corpus does not merely organize microbiological knowledge; it must also communicate how trustworthy each statement is. This chapter defines the corpus's evidence and scientific reliability system: a five-label classification scheme (ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL) that grades claims by their position in the scientific evidence hierarchy, supplemented by confidence levels, review status, provenance metadata, and explicit demotion/supersession rules. [ESTABLISHED] The scheme is designed to answer three reader questions at a glance—Is this settled? Is this new or unsettled? Is this claim still believed?—while preserving the full provenance needed for expert audit. [ESTABLISHED] The chapter maps the corpus's evidence categories onto established principles of evidence-based medicine (GRADE, Oxford CEBM levels), the replication crisis literature, and information-science provenance models, then specifies the Standard Metadata Schema that carries these labels on every record. [EMERGING]

## Keywords

Evidence classification; scientific reliability; replication; scientific consensus; emerging research; preliminary evidence; contested findings; superseded interpretations; hypothesis testing; confidence grading; provenance; metadata schema; corpus governance.

## 1. Introduction and Scope

A scientific corpus is only as useful as its epistemic honesty. Microbiology, like all empirical sciences, contains claims of wildly different evidentiary strength: the causal agent of tuberculosis is as settled as science gets, while the precise role of the gut virome in metabolic disease remains genuinely unsettled. [ESTABLISHED] If a knowledge base presents these two kinds of claims with identical rhetorical weight, it misleads readers by omission. The evidence and scientific reliability system exists to prevent that failure mode: every factual claim in the corpus carries an explicit label indicating its standing in the literature, and every record carries metadata describing who wrote it, when, at what confidence, and under what review status.

This chapter is part of the corpus-architecture volume and documents the corpus's own design rather than a biological topic. It builds on the Standard Metadata Schema defined in the sibling architecture chapters: identifiers, hierarchical discipline placement, and controlled vocabularies. Here we focus on the epistemic layer: how evidence is classified, how labels are assigned and revised, and how the schema enforces and exposes those judgments.

## 2. Why a Reliability Layer Is Necessary

Three structural features of modern science make an explicit reliability system necessary rather than optional.

**Heterogeneous evidence strength within a single field.** Microbiology spans claims supported by a century of convergent evidence (e.g., Koch's postulates applied to *Mycobacterium tuberculosis* [HISTORICAL for the postulates themselves; ESTABLISHED for the etiologic conclusion]) and claims resting on a handful of small studies (e.g., specific microbiome–disease causal links [EMERGING to HYPOTHESIS]). [ESTABLISHED] A flat presentation flattens this distinction.

**Temporal drift.** Scientific consensus moves. Peptic ulcer disease was attributed to stress and acid hypersecretion for most of the 20th century before *Helicobacter pylori* was established as the principal cause—a transition that took decades and involved contested intermediate states. [ESTABLISHED] Without labels that mark superseded interpretations, a reader cannot distinguish "currently believed" from "once believed."

**The replication crisis and publication bias.** Systematic assessments have documented low replication rates in experimental psychology and biomedicine, and publication bias inflates the apparent strength of positive findings. [ESTABLISHED] Preprints, press releases, and secondary-source amplification further decouple claim visibility from evidentiary strength. [ESTABLISHED] A corpus that labels evidence explicitly gives readers a corrective to these distortions rather than amplifying them.

## 3. The Five Evidence Labels

The corpus adopts five primary evidence labels. They are mutually exclusive at the claim level—a single atomic claim carries exactly one primary label—though a record may contain claims with different labels, each marked inline. The labels are ordered here from strongest to weakest evidentiary standing, with the important caveat that CONTESTED and HISTORICAL are orthogonal dimensions: a claim can be both contested and emerging, or historical and once-established. [ESTABLISHED]

### 3.1 ESTABLISHED — Established scientific consensus

ESTABLISHED denotes claims supported by convergent evidence from multiple independent lines of investigation: consistent replication across laboratories, agreement between independent methods (e.g., culture and molecular detection), incorporation into authoritative reviews and textbooks, and absence of credible active dispute. [ESTABLISHED] Examples in microbiology include: bacteria are prokaryotic cells lacking membrane-bound nuclei; antibiotics target bacterial but not viral replication machinery; *Streptococcus pneumoniae* is a leading cause of community-acquired pneumonia. [ESTABLISHED]

Assignment criteria for ESTABLISHED: (1) multiple independent replications exist in the peer-reviewed literature; (2) the claim is reflected in major reviews, guidelines, or standard references; (3) no active, credible scientific dispute remains at the level of the claim as stated. [ESTABLISHED] The label describes the *claim as stated*—a narrower or broader restatement may warrant a different label.

### 3.2 EMERGING — Emerging research

EMERGING covers two related but distinguishable states that the corpus deliberately groups under one label with a confidence qualifier. The first is *strongly supported experimental finding*: results replicated in more than one laboratory or confirmed by an independent method, but not yet integrated into textbooks or consensus statements—e.g., the role of the gut microbiome in modulating checkpoint-inhibitor immunotherapy response, which has strong but still-evolving support. [EMERGING] The second is *repeatedly replicated finding* at an earlier stage: replicated, but with limited breadth of evidence or unresolved mechanistic questions. [EMERGING]

![Antibody titer after vaccination + booster](assets/antibody_titer.png) <!-- asset:microbiology_full-antibody_titer.png -->

EMERGING claims are the corpus's most volatile category: they are the most likely to be promoted to ESTABLISHED or demoted to CONTESTED/HYPOTHESIS as evidence accumulates. [ESTABLISHED] Confidence qualifiers (high/moderate within EMERGING) and dates of last evidence review are therefore mandatory on EMERGING-labeled records. [ESTABLISHED]

### 3.3 HYPOTHESIS — Hypothesis requiring further testing

HYPOTHESIS labels propositions that are plausible, often mechanistically motivated, but lack sufficient empirical support—typically resting on correlational data, single studies, model-organism extrapolation, or theoretical argument. [ESTABLISHED] Examples include specific causal attributions in microbiome epidemiology ("microbiome composition causes disease X" where only association is shown), proposed but unproven virulence mechanisms, and speculative ecological generalizations. [HYPOTHESIS]

A HYPOTHESIS label is not a dismissal; it is an epistemic status. It tells the reader that the claim should be treated as a question, not an answer, and that the record should cite the evidence motivating the hypothesis alongside its falsification criteria where known. [EMERGING]

### 3.4 CONTESTED — Active scientific disagreement

CONTESTED marks claims around which qualified scientists actively disagree, with credible evidence on multiple sides. [ESTABLISHED] Classic examples in microbiology include debates over the relative contribution of viruses versus bacteria to antimicrobial resistance gene spread in environmental reservoirs, the clinical significance of culture-negative "dysbiosis" signatures, and the interpretation of large-scale microbiome association studies. [CONTESTED]

![SIR epidemic model (β=0.4, γ=0.1)](assets/epidemic.png) <!-- asset:microbiology_full-epidemic.png -->

The CONTESTED label requires special handling: records must present the strongest case on each side rather than a false balance, and should identify *what kind* of disagreement exists (empirical, methodological, interpretive, or definitional). [ESTABLISHED] A contested claim is not necessarily weak—it may have strong evidence in both directions, as in disputes over optimal antibiotic treatment durations where trial designs differ. [CONTESTED]

CONTESTED is the label most prone to misuse. It should not be invoked merely because a topic is complicated or because sources disagree at different levels of granularity (a review and a primary paper naturally "disagree" in scope). It applies only when the disagreement is among qualified positions on the *same claim as stated*. [ESTABLISHED] When in doubt between CONTESTED and EMERGING, the test is whether there exists a majority or authoritative position: if one side has clearly stronger convergent support, the claim is EMERGING rather than CONTESTED, with the minority view noted. [EMERGING]

### 3.5 HISTORICAL — Historical or superseded interpretation

HISTORICAL labels interpretations, theories, methods, or factual claims that were once mainstream or scientifically defensible but have been superseded by better evidence. [ESTABLISHED] Examples include: spontaneous generation as an explanation for microbial origin (disproved by Pasteur and Tyndall [HISTORICAL]); the miasma theory of disease transmission; pleomorphism as an explanation for bacterial morphological variation; classification systems predating molecular phylogeny; and early serotyping schemes replaced by genomic taxonomy. [HISTORICAL]

HISTORICAL is essential for a corpus that includes history-of-science chapters: it preserves superseded ideas *as superseded*, preventing their accidental reuse as current knowledge while retaining their value for understanding how microbiology developed. [ESTABLISHED]

## 4. Mapping Corpus Labels to External Standards

The five-label scheme is not idiosyncratic; it compresses and adapts established evidence-grading frameworks. [ESTABLISHED]

**GRADE (Grading of Recommendations Assessment, Development and Evaluation).** Used primarily in clinical medicine, GRADE rates evidence as high, moderate, low, or very low quality based on study design, risk of bias, inconsistency, indirectness, imprecision, and publication bias. [ESTABLISHED] The corpus's ESTABLISHED approximates GRADE "high" applied to non-clinical claims; EMERGING corresponds roughly to moderate/low-quality but credible evidence; HYPOTHESIS corresponds to very-low-quality or mechanistic speculation. [EMERGING]

**Oxford CEBM levels.** The Centre for Evidence-Based Medicine levels-of-evidence hierarchy ranks study types (systematic reviews > RCTs > cohort > case-control > mechanism-based reasoning). [ESTABLISHED] The corpus does not assign study-type grades per claim—doing so for every statement would be impractical—but record-level reference metadata preserves study types so that expert readers can apply CEBM-style reasoning. [ESTABLISHED]

**Replication and meta-research standards.** The Replication Crisis literature and initiatives such as the Many Labs and ManyBabies projects, alongside registered reports and preregistration, inform the corpus's stance that replication is the decisive criterion for promotion to ESTABLISHED. [ESTABLISHED]

**Provenance standards.** W3C PROV and Dublin Core inform the metadata fields (author_agent, created, last_updated, references, review status) that record *who asserted the claim, when, and on what basis*. [ESTABLISHED]

**Historiography of science.** The treatment of superseded ideas follows the historiographic norm that scientific knowledge is cumulative and self-correcting: obsolete theories are retained not as live options but as part of the record of how knowledge was produced. This is why HISTORICAL is a label on claims rather than a deletion flag on records. [ESTABLISHED]

### 4.1 Why not simply cite impact factors or study counts?

A tempting shortcut would be to derive labels mechanically from journal metrics or citation counts. The corpus rejects this: citation counts measure attention, not truth; a highly cited claim can be wrong, and a correct claim in a niche field may be sparsely cited. [ESTABLISHED] Labels therefore require qualitative judgment about the *structure* of evidence—independence of replications, convergence of methods, presence of authoritative synthesis—rather than any single quantitative proxy. Quantitative signals may inform judgment but never determine it. [EMERGING]

## 5. Label Assignment and Revision Policy

Evidence labels are judgments, not facts, so the corpus formalizes how they are assigned and changed.

**Initial assignment.** A chapter author (human or agent) assigns labels at write time, guided by the criteria in §3 and by the citation density and source quality of the underlying literature. Where evidence is mixed, the label reflects the *strongest defensible reading of the claim as stated*, with qualifications noted. [ESTABLISHED]

**Promotion and demotion.** Labels are revisable. A HYPOTHESIS may be promoted to EMERGING when independent replication appears, or demoted/retired when falsified. An EMERGING claim may be promoted to ESTABLISHED after integration into authoritative reviews or after a critical mass of independent replications. CONTESTED claims may resolve into ESTABLISHED or split into separately labeled sub-claims. [ESTABLISHED]

**Supersession.** When new evidence overturns a previously labeled claim, the old text is not silently deleted: the claim is relabeled HISTORICAL (or revised with the superseding evidence cited), and where the superseded claim is itself instructive—e.g., in history-of-science chapters—it is retained explicitly as historical material. [ESTABLISHED]

**Review status gating.** Draft records (status: DRAFT) carry provisional labels; promotion to REVIEWED or PUBLISHED status requires a reviewer to verify that labels match the cited evidence. This mirrors journal peer review applied to epistemic metadata. [EMERGING]

**Confidence field.** Each record carries an independent confidence score (e.g., low/moderate/high) reflecting the *author's certainty in the record's overall accuracy*, distinct from per-claim evidence labels. Confidence may be low on a record whose claims are mostly HYPOTHESIS and still high if those hypotheses are accurately described. [ESTABLISHED] Confidence is deliberately separate from evidence labels: a record can be authored with high confidence that a claim is a well-motivated but unproven hypothesis, and the two metadata fields express exactly that distinction. [ESTABLISHED]

**Staleness auditing.** Because EMERGING and HYPOTHESIS claims age fastest, the system treats `last_updated` as an operational signal rather than mere bookkeeping. Records whose EMERGING-labeled claims have not been re-reviewed within a defined window are flagged for priority review; fields with rapid turnover—antimicrobial resistance mechanisms, microbiome–disease associations, phage therapy—carry shorter review windows than stable fields like bacterial cell biology. [EMERGING]

**Retraction and correction handling.** When a cited source is retracted or corrected, dependent claims are flagged for review and potentially demoted. The corpus records the retraction event in the References section rather than silently removing the citation, preserving the audit trail of why a label changed. [ESTABLISHED]

## 6. The Standard Metadata Schema

Every record in the corpus conforms to a Standard Metadata Schema that makes evidence status machine-readable. The schema has two layers: a required YAML frontmatter block (compact, indexable) and a structured body convention (definitions, key concepts, related entities, references). [ESTABLISHED]

### 6.1 Frontmatter fields

```yaml
---
domain_id: MB-<part>-<num>          # unique record identifier, e.g., MB-XXIX-147
title: <chapter title>
version: 0.1                        # record version; bump on substantive revision
status: DRAFT                      # DRAFT | REVIEWED | PUBLISHED (see §5)
created: YYYY-MM-DD
last_updated: YYYY-MM-DD
author_agent: microbio-agent-<num>  # authoring agent or human identifier
keywords: [<controlled keywords>]  # discovery terms
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
---
```

Field purposes: `domain_id` provides a stable, sortable unique identifier tied to the corpus's part/number taxonomy; `title` is the human-readable name; `version` supports citation of specific revisions; `status` encodes review state; `created`/`last_updated` support temporal auditing and staleness detection (critical for EMERGING claims); `author_agent` preserves provenance and accountability; `keywords` enable search and cross-linking; `evidence_labels` declares which labels the record uses, allowing indexers to filter or facet content by epistemic status. [ESTABLISHED]

### 6.2 Extended body-level metadata

Beyond frontmatter, the schema convention includes body sections that carry the deeper provenance the frontmatter cannot hold: an Abstract (with inline evidence labels on key claims); a Keywords section expanding the frontmatter list; numbered topical sections; a Definitions block for terms of art; a Key Concepts list naming the atomic claims the chapter asserts (each of which should carry its own label where labels differ within the chapter); related-organism/gene/pathway/method/disease/discipline lists that wire the record into the corpus graph; and a References section citing primary and authoritative sources with enough detail for retrieval. [ESTABLISHED]

The instruction-level mapping between corpus objects and schema fields is: unique ID → `domain_id`; title → `title`; parent discipline → the part/folder hierarchy plus cross-reference links; department/subdiscipline → the folder taxonomy (e.g., `01_CORPUS_ARCHITECTURE` within part XXIX); tags → `keywords`; abstract → `## Abstract`; content → numbered `##` sections; definitions → Definitions block; key concepts → Key Concepts list; related entities → related-organism/gene/pathway/method/disease/discipline lists; references → References section; evidence classification → inline `[LABEL]` tags plus `evidence_labels` frontmatter; confidence → the confidence field/statement; dates → `created`/`last_updated`; version → `version`; author → `author_agent`; review status → `status`. [ESTABLISHED]

### 6.3 Worked schema example

A complete architecture record illustrating every schema element looks as follows (abridged):

```yaml
---
domain_id: MB-XXIX-147
title: Evidence and Scientific Reliability System
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-147
keywords: [evidence classification, replication, consensus]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
confidence: high
---
```

The body then supplies: `## Abstract` (claims labeled inline), `## Keywords` (expanded terms), numbered `##` sections, a Definitions block (e.g., "ESTABLISHED — …", "HYPOTHESIS — …"), a Key Concepts list (the five labels plus confidence, supersession, and provenance), related entities (disciplines: evidence-based medicine, meta-research, scientometrics, information science; methods: systematic review, meta-analysis, preregistration), and a References section citing the underlying standards. [ESTABLISHED]

### 6.4 Inline labeling convention

Within prose, claims carry bracketed labels at the sentence or paragraph level—e.g., "Koch demonstrated that *B. anthracis* causes anthrax [ESTABLISHED]." This keeps the epistemic signal attached to the exact claim it qualifies rather than to the whole record, since a single chapter typically mixes established facts with emerging interpretations. [ESTABLISHED] Label placement is at the end of the claim sentence or paragraph; multi-sentence arguments share one label when they form a single evidentiary unit. [ESTABLISHED]

## 7. Worked Examples

**Example A — ESTABLISHED.** "Bacteria lack a membrane-bound nucleus; their DNA resides in a nucleoid region." Supported by over a century of microscopy, biochemistry, and genomics; universally taught; no credible dispute. Label: ESTABLISHED. [ESTABLISHED]

**Example B — EMERGING.** "The gut microbiome composition causally influences response to immune checkpoint inhibitor therapy in melanoma patients." Supported by multiple cohort studies and some interventional evidence, but effect sizes, mechanisms, and generalizability remain under active study. Label: EMERGING (moderate-high confidence). [EMERGING]

**Example C — HYPOTHESIS.** "A specific keystone species in the gut is necessary and sufficient to prevent *Clostridioides difficile* infection." Plausible and partially supported by FMT and animal data, but the precise keystone identity and mechanism remain unresolved. Label: HYPOTHESIS. [HYPOTHESIS]

**Example D — CONTESTED.** "Long-term antibiotic exposure is the dominant driver of antimicrobial resistance in clinical settings versus resistance emerging primarily in environmental reservoirs." Both framings have strong supporting literatures; the relative weighting is disputed. Label: CONTESTED, with both cases presented. [CONTESTED]

**Example E — HISTORICAL.** "Peptic ulcers are caused by stress and excess stomach acid." Was mainstream for decades; superseded by the *H. pylori* etiology. Label: HISTORICAL. [HISTORICAL]

## 8. Limitations and Open Problems

The five-label scheme is deliberately coarse. It cannot capture gradations within EMERGING (early replication vs. near-consensus), cannot fully represent claims whose status differs by subpopulation or context, and depends on author judgment that may be wrong. [ESTABLISHED] Label drift—where a label persists after the evidence changes—is a known failure mode, mitigated but not eliminated by `last_updated` auditing. [EMERGING] The system also does not encode *negative* evidence quality: a claim labeled ESTABLISHED on the basis of old but unreplicated studies would still carry the label, so reviewers are instructed to weigh replication currency for fast-moving fields. [ESTABLISHED] Label granularity interacts with corpus scale: at thousands of records, per-claim citation lists become impractical to maintain, which is why the frontmatter keeps labels coarse while References sections preserve the audit trail for claims a reader wishes to check. [ESTABLISHED]

A second limitation is agentic authorship. Much of the corpus is drafted by AI agents that may overweight recent, highly visible literature and underweight older canonical work or non-English sources. [EMERGING] The review-status gate and human spot-checking are the primary defenses; systematic bias audits comparing label distributions across authors and parts are planned but not yet implemented. [HYPOTHESIS]

Future work may add structured evidence objects (per-claim citation lists, replication counts, contradiction links) to make labels auditable rather than asserted, and may adopt machine-readable label identifiers compatible with schema.org or PROV-O so that corpus records can interoperate with external knowledge graphs. [HYPOTHESIS]

## 9. Conclusion

The evidence and scientific reliability system is the corpus's epistemic backbone: it converts implicit assumptions about what is known into explicit, auditable metadata. By combining five evidence labels, a confidence field, review status, provenance, and dates within a Standard Metadata Schema, the corpus lets readers distinguish settled knowledge from emerging findings, contested debates, and superseded ideas—without sacrificing the historical record of how microbiology actually developed. [ESTABLISHED]

## References

1. Guyatt GH, Oxman AD, Vist GE, et al. GRADE: an emerging consensus on rating quality of evidence and strength of recommendations. *BMJ*. 2008;336(7650):924–926. [ESTABLISHED]
2. OCEBM Levels of Evidence Working Group. The Oxford Levels of Evidence 2. Oxford Centre for Evidence-Based Medicine, 2011. [ESTABLISHED]
3. Open Science Collaboration. Estimating the reproducibility of psychological science. *Science*. 2015;349(6251):aac4716. [ESTABLISHED]
4. Ioannidis JPA. Why most published research findings are false. *PLoS Medicine*. 2005;2(8):e124. [ESTABLISHED]
5. Morey RD, et al. (Many Labs 2). *Advances in Methods and Practices in Psychological Science*. 2020;3(2):107–152. [ESTABLISHED]
6. Marshall BJ, Warren JR. Unidentified curved bacilli on gastric epithelium in active chronic gastritis. *Lancet*. 1983;1(8336):1273–1275. [ESTABLISHED]
7. W3C. PROV-O: The PROV Ontology. W3C Recommendation, 2013. [ESTABLISHED]
8. Dublin Core Metadata Initiative. Dublin Core Metadata Element Set. [ESTABLISHED]
