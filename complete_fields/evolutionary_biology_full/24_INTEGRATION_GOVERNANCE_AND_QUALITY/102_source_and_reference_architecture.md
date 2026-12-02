---
domain_id: EV-XXIV-102
title: Source and Reference Architecture — Hierarchy, Standards, and Reliability
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-gov
keywords: [source hierarchy, primary literature, systematic review, citation standards, database provenance, reliability evaluation, conflicting evidence]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/24_INTEGRATION_GOVERNANCE_AND_QUALITY/102_source_and_reference_architecture.md
document_type: document
last_reviewed: 2026-11-25
---

# Source and Reference Architecture — Hierarchy, Standards, and Reliability

## Abstract

Every claim in the corpus is only as credible as the sources beneath it. This chapter defines the corpus's source-and-reference architecture: a tiered hierarchy of source types, from primary research papers through systematic reviews, meta-analyses, specialist textbooks, scientific monographs, curated databases (fossil, genomic, phylogenetic), historical scientific documents, and institutional resources. For each tier it specifies the evidential role the source may play, the reliability criteria applied to it, and the conditions under which it may or may not support a claim. The chapter then fixes operational standards: citation formats (DOI-first, with accession numbers for sequence and fossil data), version and publication-date tracking, database snapshot policies, and — critically — the documentation protocol for conflicting evidence, so that contradictions between sources are recorded as data rather than smoothed into false consensus. The architecture's central rule is that source *type* constrains what a source can *claim*: a textbook may summarize but not originate evidence; a database may provide data but not interpretation; a preprint carries a provisional status flag; and a historical document is evidence about *what scientists believed*, not about *what is true*. These distinctions are enforced by the quality-assurance framework (Chapter 103).

## Keywords

source hierarchy, primary literature, systematic review, citation standards, database provenance, reliability evaluation, conflicting evidence

## 1. Purpose and Design Principles

### 1.1 Why source architecture matters

A scientific corpus is a chain of claims. Each claim cites sources; each source is itself a claim embedded in a publication; each publication has authors, venues, dates, methods, and peer-review status. If the corpus does not specify how sources are weighted and verified, two failure modes follow. First, *authority laundering*: a claim repeated in a textbook becomes "established" merely through repetition, even if the original evidence is thin or contested. Second, *presentism*: historical documents are quoted as if they contained modern understanding, erasing the conceptual distance between, say, Darwin's *Origin* and the modern synthesis.

The source architecture prevents both. It makes explicit which source types may support which claim categories (Chapter 101), how citations must be formatted and verified, and how conflicts between sources are represented.

### 1.2 Design principles

- **Type determines role.** A source's type fixes the evidential work it may do. Databases supply data, not arguments; reviews synthesize, not originate; textbooks teach, not discover.
- **Provenance to primary.** Every non-primary source must ultimately trace to primary literature or primary data. A review that cites another review without reaching primary sources is flagged.
- **Date is data.** Publication dates, database versions, and snapshot dates are recorded because scientific claims are time-indexed: "established" in 1990 may be revised by 2026.
- **Conflict is preserved.** Contradictions between sources are documented with both sides cited, never silently resolved by the corpus author.

## 2. The Source Hierarchy

The hierarchy is organized in nine tiers. Lower-numbered tiers carry stronger evidential weight for empirical claims; higher tiers provide context, synthesis, pedagogy, or historical framing.

### Tier 1 — Primary research papers

**Definition.** Peer-reviewed (or, where noted, preprint) reports of original research: experimental studies, field observations, genomic analyses, paleontological descriptions, theoretical derivations with novel results.

**Evidential role.** Primary papers are the only tier that may *originate* an empirical claim. All categories 1–6 evidence (Chapter 101) must ultimately trace to primary papers or primary datasets.

**Reliability criteria.** (a) Peer-review status: peer-reviewed preferred; preprints flagged PROVISIONAL; (b) methodological transparency: are methods, data, and analysis described sufficiently for replication or critique?; (c) sample size and statistical power appropriate to the claim; (d) independence: does the result replicate or converge with independent groups?; (e) venue quality as a weak signal, never decisive.

**Limitations.** Single studies are never sufficient for category 3 (strongly supported reconstruction) or category 7 (accepted explanation) claims; convergence across independent studies is required. Retraction status must be checked; retracted papers are excluded or flagged.

### Tier 2 — Systematic reviews and meta-analyses

**Definition.** Reviews that follow explicit protocols for searching, selecting, and synthesizing primary literature — Cochrane-style systematic reviews, meta-analyses with quantitative pooling, and structured evidence syntheses.

**Evidential role.** They may support claims about *the state of evidence* — "X studies show Y" — and may elevate a mechanism from EMERGING toward ESTABLISHED if they find consistent, high-quality primary results.

**Reliability criteria.** (a) Explicit search strategy and inclusion/exclusion criteria; (b) quality assessment of included studies; (c) heterogeneity analysis; (d) conflict-of-interest disclosure; (e) registration (e.g., PROSPERO) where applicable.

**Limitations.** Systematic reviews inherit the quality of included studies; a meta-analysis of weak studies produces a weak synthesis. They are not a substitute for reading primary sources when the claim is specific.

### Tier 3 — Specialist textbooks and monographs

**Definition.** Comprehensive scholarly treatments by domain experts: e.g., Futuyma's *Evolutionary Biology*, Freeman & Herron's *Evolutionary Analysis*, Maynard Smith & Szathmáry's *The Major Transitions in Evolution*, Carroll's *Endless Forms Most Beautiful*, Provine's histories, Briggs & Crowther's *Paleobiology*.

**Evidential role.** Textbooks and monographs may support category 7 (widely accepted explanation) claims and provide authoritative synthesis, terminology, and pedagogical structure. They may not originate empirical claims.

**Reliability criteria.** (a) Author expertise and institutional standing; (b) publisher reputation; (c) edition date (older editions may be superseded); (d) balance: does the work present contested issues fairly?; (e) citation density: does it cite primary literature that can be checked?

**Limitations.** Textbooks lag the frontier by years to decades; they reflect consensus, not cutting edge. They may perpetuate errors; claims sourced only to textbooks require tracing to primary literature for anything beyond introductory summary.

### Tier 4 — Curated scientific databases

**Definition.** Continuously updated, community-curated repositories of primary data: the Paleobiology Database (PBDB) for fossils; GenBank, Ensembl, UniProt, PDB for sequences and structures; TreeBASE, Open Tree of Life, MorphoBank for phylogenies; GBIF, iNaturalist, BOLD for biodiversity records; Mindat, Macrostrat for geology.

**Evidential role.** Databases supply the raw data from which categories 4 and 5 inferences are drawn. They are primary *data* sources even though they are not papers.

**Reliability criteria.** (a) Curation standards and submission controls; (b) versioning and update policy; (c) metadata completeness; (d) community error-correction; (e) accessions and DOIs for reproducibility.

**Limitations.** Database entries vary in quality; fossil occurrences may be misidentified, sequences may be contaminated, phylogenies may reflect outdated taxonomies. Every database-derived claim must record the access date and version/snapshot, because databases change.

### Tier 5 — Historical scientific documents

**Definition.** Original publications, letters, notebooks, and archival materials documenting the history of evolutionary thought: Darwin's *On the Origin of Species* (1859) and *Descent of Man*; Wallace's 1858 paper; Mendel's 1866 paper; Fisher's *The Genetical Theory of Natural Selection*; Dobzhansky's *Genetics and the Origin of Species*; the Modern Synthesis volumes; Mayr's *Systematics and the Origin of Species*; Gould's *Punctuated Equilibrium* papers; Margulis's endosymbiosis papers.

**Evidential role.** Historical documents are evidence about *what scientists believed and argued*, not about *what is empirically true*. They support HISTORICAL-labeled claims and historiographic analysis. They may not be cited as direct evidence for biological claims except where the document itself contains original data (e.g., Darwin's barnacle monographs contain observations).

**Reliability criteria.** (a) Authenticity and provenance (archival vs. facsimile); (b) accurate transcription/translation; (c) contextual awareness: the document's concepts must not be anachronistically read as modern ones; (d) awareness of the document's reception and influence.

**Limitations.** Historical documents reflect the knowledge and conceptual frameworks of their time. Citing Darwin on genetics or Mayr on molecular biology without noting the anachronism is a category error.

### Tier 6 — Institutional and educational resources

**Definition.** Resources produced by museums, universities, research institutes, and government agencies: museum exhibits, university course materials, institutional fact sheets, government reports, science-communication portals (e.g., Understanding Evolution, TalkOrigins).

**Evidential role.** These resources provide context, pedagogy, and public-facing summaries. They may support introductory explanations but carry low evidential weight for specific claims.

**Reliability criteria.** Institutional reputation, editorial oversight, and consistency with primary literature. Resources that present fringe or contested claims as settled are flagged.

**Limitations.** Institutional resources often simplify; they are not peer-reviewed literature. They may be cited for orientation but should not anchor claims beyond introductory level.

### Tier 7 — Preprints and non-peer-reviewed sources

**Definition.** Manuscripts posted before or without peer review: bioRxiv, arXiv (q-bio), SSRN, conference proceedings without journal publication.

**Evidential role.** Preprints may support EMERGING claims where they represent the frontier, but carry a mandatory PROVISIONAL flag and must be distinguished from peer-reviewed findings. They may not support ESTABLISHED claims.

**Reliability criteria.** Author credibility, methodological transparency, community commentary, and eventual publication status. Preprints that are never published or are later refuted must be flagged.

**Limitations.** Preprints have not undergone peer review; errors are common. They are time-sensitive: a 2024 preprint may be superseded by 2026 publication.

### Tier 8 — Science communication and journalism

**Definition.** News articles, magazine features, documentaries, popular books, and blogs aimed at general audiences.

**Evidential role.** Science communication may be cited for documenting *public understanding* or *how findings were reported*, but carries essentially no evidential weight for biological claims. It may not support any claim category above HISTORICAL/documentation.

**Reliability criteria.** Accuracy in reporting the underlying science, sourcing to primary literature, and absence of sensationalism. Even accurate journalism is derivative — it reports science, it does not do science.

**Limitations.** Journalism compresses, dramatizes, and sometimes distorts. Claims sourced only to journalism are unacceptable; the underlying paper must be cited.

### Tier 9 — Fringe, pseudoscientific, and rejected sources

**Definition.** Young-Earth creationist literature, intelligent-design publications, climate-denial or evolution-denial sources, and other claims presented as science but rejected by the scientific community.

**Evidential role.** These sources may be cited *only* for historiographic completeness — documenting what was claimed and why it was rejected — and must be explicitly labeled FRINGE/REJECTED. They may never support a positive biological claim.

**Reliability criteria.** The relevant criterion is not scientific quality but accurate characterization: the corpus must represent fringe claims fairly enough to refute them, without granting them evidential parity.

**Limitations.** Inclusion is for documentation and inoculation, not endorsement. Every citation of a fringe source must pair it with the scientific refutation.

### Gray literature and theses

Between tiers 7 and 9 sits **gray literature**: doctoral dissertations, conference abstracts, technical reports, museum catalogs, and institutional working papers. These sources may contain original data not yet published in journals — particularly valuable for fossil descriptions, long-term ecological datasets, and region-specific biodiversity surveys. They are treated as tier-7-equivalent (provisional) unless subsequently published in peer-reviewed venues, at which point the published version supersedes. Dissertations from research universities with rigorous committees carry slightly higher weight than unaffiliated reports but never exceed provisional status for empirical claims. Museum catalogs and technical reports may be cited for specimen data and locality information when they represent the primary publication of a specimen or dataset.

## 3. Citation Standards

### 3.1 Citation format

All citations follow a DOI-first standard:

- **Journal articles**: Author(s). Year. Title. *Journal* Volume(Issue): pages. doi:10.xxxx/xxxxx
- **Books**: Author(s). Year. *Title*. Publisher. doi or ISBN where available.
- **Database records**: Database name, accession/record ID, retrieval date, version/snapshot date.
- **Fossil specimens**: Institution and catalog number (e.g., USNM, NHM), locality, age.
- **Sequences**: GenBank/UniProt/Ensembl accession numbers.
- **Phylogenies**: TreeBASE study ID, Open Tree study ID, or figure/table reference in the source.
- **Historical documents**: Author, year, title, publication venue, archival location where relevant.

### 3.2 In-text citation conventions

In-text citations use author-year format. Where a claim depends on a specific source type, the citation may carry a type tag: `[DB:PBDB]`, `[PREPRINT]`, `[HIST]`, `[FRINGE]`. Multiple citations for one claim indicate convergent support; a single citation is flagged for claims above EMERGING level.

### 3.3 Citation database

All citations are registered in the corpus citation database (Chapter 104), which assigns stable citation IDs (`CIT-XXXX`), tracks DOIs and metadata, records retrieval dates for databases, and flags retractions, corrections, and supersessions. The knowledge graph's `evidenced_by` edges reference citation IDs, not raw strings, ensuring that a retracted source propagates a warning through every dependent claim.

### 3.4 Citation integrity checks

Before a chapter is approved, citations undergo automated and manual checks: (a) DOI resolution — every DOI must resolve to the claimed paper; (b) metadata match — author, year, title, and venue must match the cited work; (c) access-date consistency — database citations must include retrieval dates; (d) retraction scan — every cited DOI is checked against retraction databases; (e) claim-source alignment — a reviewer verifies that the source actually supports the specific claim made, not merely the general topic. Mis-citation — citing a paper for a claim it does not make — is treated as a serious error, equivalent to fabrication in intent if not always in fact.

### 3.5 Secondary-source chaining limits

A citation chain should terminate at primary sources within two hops. If a corpus claim cites a review (tier 2) that cites a textbook (tier 3) that cites a review, the chain is broken — the original primary source must be located or the claim downgraded. This rule prevents the "citation game of telephone" in which a finding mutates through repeated summarization until it bears little resemblance to the original evidence.

## 4. Version and Date Tracking

Scientific claims are time-indexed. The corpus tracks:

- **Publication date** of every source.
- **Access/retrieval date** for databases and web resources.
- **Database snapshot/version** where the resource is versioned (e.g., Genome Reference Consortium builds, PBDB data downloads).
- **Corpus edition** in which each claim was last verified.

A claim verified in 2024 against GenBank build GRCh38 must be re-verified if the build changes; the citation record stores both the build and the verification date. This prevents silent drift as databases update.

Beyond databases, version tracking applies to *interpretive* sources as well. A textbook's third edition may revise a claim that its second edition stated differently; the corpus cites the specific edition and records which edition supports which claim. Where a scientific consensus has shifted — e.g., the reassessment of *Archaeopteryx*'s placement, or revised estimates of hominin divergence times — the corpus documents the shift: the older claim is retained with its original citation and labeled HISTORICAL/superseded, and the current claim carries the new evidence. This preserves the intellectual history while keeping the present-tense claims accurate.

For rapidly evolving subfields — ancient DNA, microbial genomics, paleo-proteomics — the corpus adopts a **rolling verification** approach: claims in these areas are re-checked at each edition and flagged if the underlying literature has materially changed. A claim that was EMERGING in the 2024 edition may be ESTABLISHED or CONTESTED by 2026; the provenance record stores the label history.

## 5. Conflicting-Evidence Documentation

When sources conflict — two studies report different divergence times, two labs dispute a fossil's affinity, two models yield different predictions — the corpus does not choose silently. The protocol:

1. **Identify the conflict**: state the competing claims precisely.
2. **Cite both sides**: each claim gets its own citation set with source types noted.
3. **Classify the conflict type**: methodological (different methods, same data), empirical (different data), interpretive (same data, different conclusions), or temporal (claims from different eras).
4. **Assess current status**: which interpretation currently has stronger support, and why — without declaring final victory unless the evidence warrants it.
5. **Link in the knowledge graph**: competing claims become parallel edges with `contested_by` cross-references (Chapter 100 §11).

Conflicts are data. A corpus that hides them teaches readers that science is more settled than it is; a corpus that documents them teaches scientific reasoning.

### 5.1 Types of conflict and their handling

**Methodological conflicts** arise when different methods applied to the same data yield different results — e.g., different molecular-clock models producing divergence estimates differing by tens of millions of years. Handling: present the range of estimates, explain the methodological sources of divergence (rate variation, calibration choice, missing data), and identify which assumptions drive the difference. Do not average incompatible estimates into a false precision.

**Empirical conflicts** arise when different datasets genuinely disagree — e.g., two fossil localities yielding contradictory biostratigraphic correlations, or genomic datasets supporting different phylogenetic placements. Handling: assess which dataset is more reliable (sample size, preservation, contamination controls), present both, and state what additional data would resolve the conflict.

**Interpretive conflicts** arise when the same data support different conclusions — e.g., whether a morphological transition in the fossil record is anagenetic or cladogenetic. Handling: present the competing interpretations with their assumptions made explicit; identify what evidence would discriminate between them.

**Temporal conflicts** arise when claims from different eras disagree because the field has moved on — e.g., 1970s claims about human origins based on limited fossils vs. post-1990s aDNA-informed views. Handling: the older claim is HISTORICAL-labeled; the current claim carries the contemporary evidence; the corpus explains what changed and why.

### 5.2 Conflict resolution without false consensus

When one interpretation is clearly stronger, the corpus may state a "current best view" — but must still acknowledge the minority position and the evidence it rests on. The phrase "the evidence currently favors X, though Y remains a live alternative" is preferred over "X is the answer" or "experts disagree" (which is equally uninformative). The knowledge graph stores both claims as parallel edges with `contested_by` links, so readers can inspect the full contest.

## 6. Source Reliability Scoring Rubric

Beyond tier placement, every source receives a reliability score on five dimensions, each rated 1–5:

- **Methodological rigor** (1 = opaque or flawed; 5 = transparent, powered, replicated methods).
- **Independence** (1 = single lab, single dataset; 5 = multiple independent groups converging).
- **Reproducibility** (1 = data/code unavailable; 5 = fully open data, code, and protocols).
- **Temporal stability** (1 = likely superseded imminently; 5 = durable consensus unlikely to change).
- **Conflict-of-interest cleanliness** (1 = severe undisclosed COI; 5 = none detected).

The composite score informs but does not determine the evidence label: a high-scoring single study still cannot support a category-7 claim alone; a lower-scoring study can still be the best available evidence for a frontier claim if flagged appropriately. The rubric's purpose is consistency — two reviewers scoring the same source should arrive at similar ratings — and traceability, so that label assignments can be audited back to specific source weaknesses.

## 7. Database-Specific Guidance

Curated databases deserve individual attention because they are simultaneously data sources and potential sources of error.

**Paleobiology Database (PBDB).** Provides fossil occurrences with taxonomy, stratigraphy, and geography. Reliability varies by entry: type specimens and museum-vouchered records are high; literature-derived occurrences may carry taxonomic uncertainty. Always record the PBDB download date and the data version; the database is continuously updated and occurrence counts change.

**GenBank / Ensembl / UniProt.** Sequence databases contain submissions of varying quality: some are finished chromosomes, others are draft contigs; contamination and misannotation occur. Claims must cite accession numbers and assembly versions (e.g., GRCh38.p14). Selection-scan claims require the alignment and tree files, not just the accessions.

**TreeBASE / Open Tree of Life.** Phylogenetic databases store published trees. Trees reflect the methods and taxon sampling of their source studies; a tree is not "the" phylogeny but *a* phylogeny under specified assumptions. Cite the study ID and the methods; note bootstrap/support values where available.

**GBIF / iNaturalist / BOLD.** Biodiversity occurrence databases aggregate museum records, citizen-science observations, and barcode data. Occurrence records may be misidentified; sampling effort is uneven across taxa and regions. Biogeographic claims must account for sampling bias.

**Mindat / Macrostrat.** Geological databases provide stratigraphic and lithological context. Ages may carry uncertainty ranges; correlations between sections are interpretive. Geological-event claims must cite the specific formation, section, and dating method.

For all databases: record accession/record IDs, retrieval date, version/snapshot, and any filtering applied (e.g., "PBDB occurrences filtered to accepted species, genus-level and above").

## 8. Worked Examples of Source Selection

**Example 1 — Claim: "The end-Cretaceous extinction involved a ~10 km asteroid impact."** Best sources: the original Alvarez et al. (1980) iridium paper (primary), subsequent crater-dating studies (primary), and a recent review synthesizing the evidence (tier 2). Do *not* cite a museum exhibit or a news article as the primary support. The claim is category 3; the sources converge.

**Example 2 — Claim: "Neanderthals interbred with modern humans."** Best sources: the 2010 Green et al. Neanderthal genome paper and subsequent population-genomic studies (primary, genomic inference); the Deniosovan genome papers for the sister introgression event. Cite accessions for the reference genomes used. The claim is category 5 trending toward 3 as independent lines converge.

**Example 3 — Claim: "Punctuated equilibrium is the dominant mode of speciation."** This is a contested interpretation (category 9). Sources must include both the punctuated-equilibrium literature (Eldredge & Gould 1972; Stanley) and the gradualism-plus-artifact responses ( Gingerich, others), plus paleontological database analyses (PBDB-based completeness studies). Citing only one side is a QA failure.

**Example 4 — Historical claim: "Darwin delayed publishing *On the Origin of Species* for ~20 years."** Source: Darwin's letters and notebooks (historical documents, tier 5), plus scholarly biographies (tier 3). Do not cite a popular-science book as the sole source. The claim is HISTORICAL-labeled and concerns what Darwin did/believed, not evolutionary biology itself.

**Example 5 — Frontier claim: "Horizontal gene transfer was crucial to eukaryogenesis."** Sources: primary genomic papers identifying transferred genes (category 5), the Asgard archaea discoveries (primary), and a recent review (tier 2). The claim is EMERGING/HYPOTHESIS; flag the preprints separately from peer-reviewed work. Do not present it as ESTABLISHED.

## 9. Mapping Source Tiers to Evidence Categories

The source hierarchy and the ten-category evidence system (Chapter 101) are complementary but distinct axes. The mapping between them is constrained as follows — these are the rules QA enforces:

- **Category 1 (direct observation)** requires primary papers reporting the observation itself, or databases containing the observational records (e.g., long-term study datasets). Textbooks may *describe* the observation but cannot be the evidentiary basis.
- **Category 2 (experiment)** requires primary experimental papers. Reviews may establish that experiments exist but cannot substitute for them.
- **Category 3 (strong reconstruction)** requires convergent primary sources across independent lines — fossils, molecules, geochemistry — typically cited together, possibly via a high-quality review that itself cites the primary convergence.
- **Category 4 (comparative)** requires primary comparative datasets or analyses; databases are often the underlying source.
- **Category 5 (genomic inference)** requires primary genomic papers with accessioned data and stated methods.
- **Category 6 (theoretical prediction)** requires the original theoretical paper or a methods paper deriving the result; textbooks may state the prediction but the derivation must be traceable.
- **Category 7 (accepted explanation)** requires the convergent evidence base — it is an *integration* label, not a source label; the corpus must show the integration, not merely cite a textbook that asserts consensus.
- **Category 8 (hypothesis)** requires the primary paper(s) proposing the hypothesis plus the active research context.
- **Category 9 (contested)** requires sources on *both* sides of the contest.
- **Category 10 (speculation)** requires the source being documented as speculative; the corpus cites it only to characterize, not endorse.

A critical corollary: **a textbook cannot elevate a claim's category**. If a claim is category 8 in the primary literature, a textbook's confident presentation does not make it category 7. The category belongs to the evidence, not to the confidence of the secondary source.

## 10. Literature Search and Verification Protocol

Authors assembling sources for a claim follow a defined search protocol:

1. **Define the claim precisely** before searching — vague claims yield vague sources.
2. **Search primary literature first**: databases (PubMed, Web of Science, Google Scholar, bioRxiv) with targeted terms; follow citations backward (references) and forward (citing papers).
3. **Check for convergence**: for categories 3 and 7, identify at least three independent lines or groups; if only one lab's work exists, the claim cannot exceed EMERGING.
4. **Check for conflict**: search for critiques, failed replications, and alternative interpretations — absence of conflict is itself informative but must be verified, not assumed.
5. **Verify accessibility**: prefer open-access or institutionally accessible sources; record DOIs.
6. **Check retraction status**: Retraction Watch, PubMed retraction flags, publisher notices.
7. **Record everything** in the citation database with retrieval date.

For historical claims, the protocol differs: archival sources, published correspondence, and scholarly editions take precedence; secondary biographies are tertiary.

## 11. Update and Re-verification Policy

The corpus is a living document. Sources are re-verified on a schedule:

- **Fast-moving fields** (genomics, pandemic evolution, climate-linked selection): annual re-verification of EMERGING claims.
- **Stable fields** (core mechanisms, established history): verification at each corpus edition (target: every 2–3 years).
- **Database-derived claims**: re-verified whenever the underlying database issues a major version or when the claim is cited in a new edition.
- **Retraction monitoring**: continuous; a retraction triggers immediate review of all dependent claims.

Re-verification produces an audit log entry recording what was checked, what changed, and what action was taken (confirm, revise, demote, or retract the claim). The corpus does not silently update; every change is traceable.

## 12. Operational Rules for Authors and Reviewers

1. Every empirical claim cites primary literature or primary data; reviews and textbooks may support synthesis but not originate.
2. Every database-derived claim records accession, version, and retrieval date.
3. Every preprint is flagged PROVISIONAL until peer-reviewed.
4. Every historical document is cited as HISTORICAL unless it contains original data used as evidence.
5. Every fringe source is paired with its refutation and labeled FRINGE/REJECTED.
6. Every conflict between sources is documented per §5, not smoothed.
7. Retractions and corrections are checked before citation; retracted work is excluded or explicitly flagged.
8. Textbook-only sourcing for anything beyond introductory summary is a QA failure.
9. Claims depending on paywalled sources must note accessibility; where possible, cite open-access alternatives or preprints alongside.
10. Translated or historical sources must note the translation edition used; quotation of non-English sources requires the translator's rendering, not a back-translation.

## 13. Summary

The source architecture is the corpus's evidentiary plumbing. Its hierarchy ensures that claims rest on the strongest available sources; its standards ensure that citations are verifiable and time-indexed; its conflict protocol ensures that disagreement is preserved as data. The architecture does not make the corpus true — no system can — but it makes the corpus *auditable*, which is the precondition for trust.
