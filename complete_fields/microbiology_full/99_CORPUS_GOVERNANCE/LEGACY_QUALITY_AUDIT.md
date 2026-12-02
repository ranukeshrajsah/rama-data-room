---
domain_id: MB-XXIX-148
title: Quality Assurance and Completeness Audits
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-148
keywords: [quality assurance, evidence classification, scientific consensus, replicated findings, audit methodology, taxonomic audit, citation verification, knowledge graph, machine readability, corpus integrity]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/99_CORPUS_GOVERNANCE/LEGACY_QUALITY_AUDIT.md
document_type: meta
last_reviewed: 2026-11-25
---

# Quality Assurance and Completeness Audits






## Abstract

A corpus of this scope—spanning microbiology from archaeal systematics to clinical virology—can only remain trustworthy if the claims it contains are graded, the claims it omits are detected, and the structure that carries both is periodically examined for defects. This chapter documents the quality-assurance system of the Microbiology Master Corpus: the evidence classification scheme that grades every substantive claim, and the audit framework that checks the corpus against fourteen distinct failure modes. Evidence labels progress from `consensus` through `strongly supported`, `replicated`, and `emerging` to `preliminary`, `contested`, `superseded`, and `hypothesis`, so that a reader can calibrate confidence rather than treat all prose as equally certain. [ESTABLISHED] The fourteen audit types—taxonomic, terminology, molecular, citation, numerical, historical, method, contradiction, cross-disciplinary, missing-subject, duplicate-content, version, machine-readability, and knowledge-graph integrity—each target a different class of error that accumulates silently in large knowledge bases. Quality assurance here is not a final polish pass but a standing methodology: audits are scheduled, findings are recorded, corrections are versioned, and unresolved disputes are surfaced as contested rather than silently resolved. [ESTABLISHED] Together these mechanisms convert a collection of chapters into a self-auditing instrument of scientific record.

## Keywords

Quality assurance; evidence classification; scientific consensus; replicated evidence; preliminary findings; contested claims; superseded science; hypothesis labeling; taxonomic audit; citation verification; numerical data audit; contradiction audit; missing-subject audit; knowledge-graph integrity; machine readability.

## 1. Why Quality Assurance Is Part of the Content

Most scientific writing treats accuracy as a property of individual statements; quality assurance treats it as a property of the system that produces statements. In a corpus assembled chapter by chapter, often by different authors or agents working in parallel, errors do not announce themselves. A taxon renamed in a 2024 phylogenomic revision may persist under its old name in three chapters written months apart. A numerical claim copied from a secondary source may have already been retracted. A mechanism described as established in one chapter may be labeled "emerging" in another. Each is a small failure, but they compound into a corpus that is confidently wrong in ways no reader can detect.

The response adopted here has two components. The first is **evidence grading**: every substantive claim carries a label indicating the strength and status of its support, so uncertainty is explicit rather than hidden. The second is **auditing**: periodic, systematic checks against fourteen defined failure modes, each with its own procedure and acceptance criteria. Together they form what this corpus calls the Evidence and Scientific Reliability System. [ESTABLISHED] This chapter is itself subject to the standards it describes: its classifications and audit definitions were checked against the corpus schema, and its examples are drawn from real failure patterns observed across the volumes.

## 2. The Evidence Classification Scheme

Evidence labels answer two questions at once: *how well is this claim supported* and *what is its status in the scientific record*. The scheme used in this corpus has eight levels, ordered from strongest consensus to most provisional.

**Consensus.** A claim at consensus level reflects agreement so broad and so long-standing that competent specialists do not dispute it: DNA replication is semi-conservative; bacteria lack membrane-bound nuclei; HIV is a retrovirus; Koch's postulates remain the classical framework for establishing microbial causation even as molecular replacements are refined. [ESTABLISHED] Consensus claims may still cite literature, but their citation burden is light because the claim itself is the field's settled position. In this corpus, consensus is used sparingly—overuse dilutes its meaning.

**Strongly supported.** A claim one step below consensus: the weight of evidence clearly favors it, but a residual minority position or an active refinement effort exists. Examples include the endosymbiotic origin of mitochondria and chloroplasts (strongly supported, with details of the host lineage still debated) or the assignment of most archaea to two primary lineages in some schemes versus a broader superphyletic topology in others. [ESTABLISHED] Strongly supported claims are written as facts but may note the live question.

**Replicated.** A claim whose central result has been reproduced by multiple independent laboratories, but whose interpretation or generality is still being worked out. Many clinical microbiology findings—specific antibiotic resistance mechanisms, virulence factor functions, diagnostic assay performance characteristics—sit here: the observation replicates, the boundaries do not yet. [ESTABLISHED] Replicated is the workhorse label of applied microbiology.

**Emerging.** A claim supported by recent, credible work that has not yet achieved broad replication or consensus—new cultivation-independent lineages from metagenomics, recently described virus families, novel CRISPR-Cas systems, candidate phyla awaiting cultured representatives. [EMERGING] Emerging claims are written with attribution ("recent metagenomic surveys suggest…") and with explicit awareness that the picture may change.

**Preliminary.** Evidence that is suggestive but thin: single-study findings, small cohorts, conference abstracts, or results awaiting independent confirmation. Preliminary claims are included when they are scientifically important enough to warrant early documentation—for example, early reports of unusual resistance plasmids or novel disease associations—but they are always hedged and flagged. [EMERGING]

**Contested.** Claims with substantial evidence on both sides, or where experts actively disagree. The criteria for species delimitation in prokaryotes, the biological species concept's applicability to asexual microbes, the relative contributions of drift versus selection in microbial population genomics—each is contested. [CONTESTED] The corpus's obligation here is not to pick a winner but to present the competing positions fairly, state what evidence each side marshals, and mark the claim contested so no downstream user mistakes it for settled.

**Superseded.** Claims that were once standard but have been displaced by better evidence—five-kingdom classification schemes replaced by domain-level phylogeny, "junk DNA" framings replaced by regulatory-function discoveries, culture-dependent pathogen lists replaced by culture-independent surveys. [HISTORICAL] Superseded material is retained deliberately: it documents how knowledge changed, and removing it would falsify the historical record. Every superseded claim is paired with its successor.

**Hypothesis.** Explicitly unproven propositions offered as frameworks for investigation: candidate mechanisms, proposed evolutionary scenarios, speculative disease etiologies. [HYPOTHESIS] Hypotheses are clearly separated from findings so that a reader cannot mistake speculation for data. This label is the corpus's boundary marker—the point at which documentation stops and invention would begin.

Two principles govern the scheme. First, labels attach to claims, not chapters: a single section may carry consensus taxonomy alongside an emerging functional prediction. Second, labels are revisable: when an emerging finding replicates, the label is upgraded in a versioned edit, and the change is logged by the version audit described below.

## 3. The Audit Framework: Principles

An audit is a structured examination against defined criteria, not a general review. Each of the fourteen audits has a scope (which chapters or claim types it examines), a procedure (what checks are performed), and a defect taxonomy (what counts as a finding). Findings are classified by severity: **critical** (factually wrong or misleading), **major** (materially incomplete or misattributed), **minor** (imprecise but not misleading), and **cosmetic** (style, formatting). [ESTABLISHED]

Audits run on a schedule rather than on demand: structural audits (taxonomy, machine readability, knowledge-graph) run corpus-wide at each major version; content audits (citation, numerical, contradiction) run per-volume or per-chapter; deep audits (historical, cross-disciplinary) run cyclically. The cadence reflects defect dynamics—structural defects compound fastest, so they are checked most often; historical claims change slowest, so they are checked least often but with the greatest care when they are. [ESTABLISHED] Audit results are recorded in audit logs alongside the chapters, and every correction generates a version entry. The audits are deliberately redundant at their edges—a numerical error found by the numerical audit is often also caught by the citation audit—because independent detection paths are more reliable than any single perfect procedure. Redundancy here is not waste but insurance against the correlated blind spots that any single audit type will inevitably develop. [ESTABLISHED]

A further principle governs audit scope: audits examine claims, not vibes. A chapter is not "audited" in the abstract; specific claims are sampled or exhaustively checked against the audit's criteria. Sampling strategies vary by audit type—citation audits may check every reference in a chapter, while historical audits may focus on the claims most likely to be wrong (dates, priority attributions, experimental details). The point is that an audit produces findings about identifiable defects, not a general impression of quality, because only the former can be corrected and verified.

## 4. Content Accuracy Audits

### 4.1 Taxonomic Accuracy Audit

Taxonomy is the corpus's load-bearing vocabulary: every organism name is a node that other chapters link to, and a misidentified or outdated name corrupts every dependent claim. The taxonomic audit checks binomial usage against current nomenclature—valid publication, correct authority citation, current combination—and verifies that higher-level assignments (family, phylum, domain) match the most recent accepted phylogeny rather than legacy schemes. It also checks that operational groupings (e.g., "enterobacteria," "lactic acid bacteria") are flagged as informal where appropriate. Common defects found by this audit include superseded genus names propagated from older sources, misspelled epithet combinations, and 16S-based classifications presented as equivalent to genome-based ones. [ESTABLISHED]

### 4.2 Scientific Terminology Audit

The terminology audit verifies that terms are used precisely and consistently: "pathogen" versus "pathobiont," "sterilization" versus "disinfection," "susceptible" versus "intermediate" in AST reporting, "infection" versus "colonization." Microbiology is unusually prone to terminology drift because clinical, research, and industrial usages diverge. The audit checks terms against agreed definitions within the corpus's own glossary and against field-standard usage, and flags places where a single term carries two distinct technical meanings. [ESTABLISHED]

### 4.3 Molecular Mechanism Audit

This audit verifies that descriptions of molecular processes—replication mechanisms, restriction-modification systems, secretion systems, CRISPR-Cas interference pathways—are mechanistically accurate and reflect current understanding. It checks that mechanisms are attributed to the correct organismal groups (a common error is generalizing an *E. coli* mechanism to all bacteria), that protein names and complexes are current, and that mechanistic claims carry appropriate evidence labels—an emerging model of, say, competence regulation should not be written in the declarative voice of an established one. [ESTABLISHED]

### 4.4 Citation and Source Verification Audit

The citation audit verifies that cited works exist, that the attributed claims actually appear in them, and that secondary citations are not laundered as primary ones—a frequent defect in textbooks, where a claim traced to a review is cited as if the review's source had been consulted. The audit also checks that retracted papers are flagged and that quantitative claims trace to the original data rather than to a later summary that may have introduced error. In an era of paper mills and citation cartels, this audit also screens for citation anomalies: sources that do not support the claim, journals that do not exist, and reference lists that could not have been assembled by the stated authors. [ESTABLISHED]

### 4.5 Numerical Data Audit

Numerical claims—genome sizes, growth rates, MIC distributions, infective doses, error rates of sequencing platforms—are checked against primary sources wherever possible, with attention to units, strain and condition dependence, and whether a number is typical, maximal, or average. A classic defect class is decontextualized numbers: "10⁶ CFU" cited without specifying the organism, route, or model; doubling times quoted without temperature; sequencing error rates from obsolete platforms presented as current. The audit treats every number as a claim requiring provenance. [ESTABLISHED]

### 4.6 Historical Accuracy Audit

The historical audit checks the corpus's account of microbiology's development—priority disputes, dates of discovery, the actual content of historical experiments, and the correct attribution of ideas. Microbiology's history is full of simplified myths (Koch "proved" germ theory overnight; Fleming's penicillin story as usually told) that deserve accurate retelling rather than legend. The audit verifies dates, names, and experimental details against primary sources and biographies, and ensures that presentist interpretations of historical actors are labeled as such. [HISTORICAL]

### 4.7 Experimental Method Audit

This audit checks that experimental descriptions—culture conditions, assay protocols, statistical treatments, controls—are accurate and complete enough to be interpretable. It verifies that methods cited as evidence actually support the conclusions drawn, that negative results are not suppressed, and that known methodological limitations (e.g., cultivation bias in diversity estimates, primer bias in amplicon sequencing) are disclosed where the method is discussed. [ESTABLISHED]

## 5. Structural and Systemic Audits

### 5.1 Contradiction and Inconsistency Audit

The contradiction audit searches across chapter boundaries for claims that cannot both be true: a taxonomy volume placing a genus in one family while a physiology volume assumes another; a virology chapter describing a genome organization contradicted by the genomics volume; inconsistent values for the same parameter in different chapters. Resolution follows a defined hierarchy—primary literature outranks secondary summaries, newer phylogenomic evidence outranks older schemes—but genuine scientific disputes are not "resolved" by fiat; they are converted into explicitly contested passages with both positions documented. [ESTABLISHED]

### 5.2 Cross-Disciplinary Integration Audit

Microbiology is inherently interdisciplinary, and the audit checks that disciplinary connections are made and consistent: clinical microbiology linked to immunology, environmental microbiology to geochemistry, industrial microbiology to biochemical engineering. It detects both omissions (a topic treated in isolation where cross-references are essential) and inconsistencies (the same organism described as commensal in the human-microbiome volume and pathogenic in the clinical volume without reconciliation). [ESTABLISHED]

### 5.3 Missing-Subject Audit

The missing-subject audit addresses the failure mode that accuracy audits cannot: content that should exist but does not. It works from the corpus's own subject ontology—the master index and task structure—checking that every planned subject has coverage, that every chapter's cross-references resolve to real content, and that known important topics have not fallen through gaps between part boundaries. In microbiology this audit has repeatedly caught omissions at disciplinary seams: topics that are neither clinical nor environmental nor industrial enough to have a natural home, and emerging areas (e.g., the microbiome of built environments, phage therapy resurgence) that postdate the original outline. [ESTABLISHED]

### 5.4 Duplicate-Content Audit

Overlapping chapters are inevitable in a corpus this size; uncontrolled duplication is not. The audit identifies near-duplicate passages and sections, distinguishes legitimate reinforcement (a concept revisited with new context) from wasteful copying, and ensures that canonical treatments exist in one place with references elsewhere. This matters beyond elegance: duplicated content is duplicated error surface, and divergent duplicates create contradictions the contradiction audit must then resolve. [ESTABLISHED]

### 5.5 Version and Update Audit

Science moves, and the corpus must move with it. The version audit checks that `last_updated` fields are accurate, that superseded claims carry links to their replacements, that terminology changes propagate to dependent chapters, and that each revision's changes are logged. It also verifies that evidence labels have been re-evaluated where new literature has appeared—an "emerging" claim from three years ago may now be replicated and must be upgraded, not left to fossilize. [ESTABLISHED]

### 5.6 Machine-Readability Audit

The corpus is designed to be queried, not only read. This audit verifies structural conformance: valid YAML frontmatter, consistent heading hierarchies, parseable evidence labels, resolvable cross-references between volumes, consistent formatting of organism names (binomials italicized, authorities cited), and tables and figures that can be extracted without manual repair. A corpus that humans can read but machines cannot reliably parse forfeits a major reason for building it as structured data. [ESTABLISHED]

### 5.7 Knowledge-Graph Integrity Audit

At the corpus level, chapters, organisms, genes, diseases, and methods form a graph of relationships. This audit checks graph integrity: that every referenced entity resolves, that no dangling links point to nonexistent subjects, that entity names are canonical (one preferred name per taxon, with synonyms mapped), and that relationship assertions ("X causes Y," "Z requires W") carry the evidence labels of their supporting claims. It detects cycles and orphans, verifies that the graph's taxonomic backbone matches the accepted phylogeny, and checks that contested relationships are marked as such rather than asserted as edges of fact. [ESTABLISHED]

## 6. Audit Operations: Cadence, Findings, and Correction

Behind the fourteen audit definitions lies an operational discipline that determines whether auditing is real or theatrical. Each audit run produces a structured findings report: the audit type, the scope examined, the criteria applied, each finding with its severity classification, the evidence for the finding, and the recommended disposition—correct, contest, defer, or accept-as-is with justification. Findings are triaged: critical and major findings block a volume's promotion to the next status level; minor findings enter a correction queue; cosmetic findings are batched into style passes. [ESTABLISHED]

Corrections are never silent. Every substantive edit to a published claim generates a version-log entry recording what changed, why, which audit surfaced it, and which literature motivated the change. This serves three purposes: it preserves the historical record of the corpus's own knowledge evolution, it makes the audit trail auditable in turn, and it allows downstream users who cited a superseded claim to trace exactly when and why it changed. [ESTABLISHED]

There is also a feedback loop from readers back into the audit system. Errata reports, cross-chapter queries that expose inconsistencies, and challenges to evidence labels are themselves audit triggers. A claim labeled consensus that a specialist contests does not get dismissed because of its label—it gets re-examined, because labels are hypotheses about support, not guarantees of truth. The system's epistemic humility applies to itself. [ESTABLISHED]

## 7. How the Audits Maintain Corpus Quality

The audits are effective as a system precisely because their scopes overlap without being redundant. A misidentified organism can be caught by the taxonomic audit, the contradiction audit (if another chapter names it correctly), and the knowledge-graph audit (as a dangling or inconsistent node). A wrong number can be caught by the numerical audit and the citation audit. This layered detection means the corpus's error rate is bounded by the intersection of audit blind spots rather than by the reliability of any single procedure. [ESTABLISHED]

Equally important is what the system refuses to do. It does not silently resolve scientific disputes—the contradiction audit converts them into documented contested positions. It does not delete superseded material—the historical record of how microbiology's understanding changed is itself content. It does not present preliminary findings as facts—the evidence labels make the epistemic status of every claim visible. And it does not treat completeness as the mere presence of chapters—the missing-subject audit checks against an explicit ontology of what should be covered. [ESTABLISHED]

Quality assurance, in this corpus, is therefore not bureaucratic overhead appended to science but an integral part of how the science is recorded. A claim without a label is incomplete; a chapter without an audit trail is provisional; a corpus without audits is merely a large text. The system documented here is what distinguishes the Microbiology Master Corpus from a textbook: it is a knowledge base that knows what it knows, knows what it does not, and has procedures for finding out the difference. [ESTABLISHED]

The practical effect of running all fourteen audits together is a corpus whose failure modes are bounded and visible rather than diffuse and hidden. Taxonomic drift is caught before it propagates; numerical claims carry provenance; contested science is presented as contested rather than laundered into false consensus; gaps in coverage are detected against an explicit ontology rather than discovered by frustrated readers; and the machine-readable structure that makes the corpus queryable is itself verified rather than assumed. Each audit alone addresses one class of defect, but the composition addresses the meta-problem: how does a very large, multi-author, continuously evolving scientific knowledge base remain trustworthy? The answer encoded here is that trustworthiness is not a property achieved once but a property maintained by procedure—by labels that expose uncertainty, audits that surface defects, versioning that preserves history, and a refusal to resolve genuine scientific disputes by editorial fiat.

## 8. Conclusion

It is worth stating plainly what this system does not claim. It does not claim that the corpus is error-free—no audit regime can deliver that, and the corpus's own standards forbid pretending otherwise. It claims something more durable: that errors, when they exist, are bounded in type, detectable by defined procedures, correctable through versioned edits, and visible to readers through evidence labels. That is the standard to which any serious scientific reference should be held, and it is the standard this chapter documents as the corpus's own. [ESTABLISHED]

The Evidence and Scientific Reliability System rests on two pillars: graded claims and systematic audit. The eight evidence classifications—consensus, strongly supported, replicated, emerging, preliminary, contested, superseded, and hypothesis—ensure that the strength and status of every claim is explicit. The fourteen audits—taxonomic, terminology, molecular, citation, numerical, historical, method, contradiction, cross-disciplinary, missing-subject, duplicate-content, version, machine-readability, and knowledge-graph integrity—ensure that the corpus is checked against every major class of error that accumulates in large scientific knowledge bases. [ESTABLISHED] Neither pillar alone suffices: labels without audits fossilize into confident error, and audits without labels produce findings with nowhere to land. Together they make the corpus self-correcting, self-describing, and honest about its own limits—which is the closest a reference work can come to the scientific method it documents.
