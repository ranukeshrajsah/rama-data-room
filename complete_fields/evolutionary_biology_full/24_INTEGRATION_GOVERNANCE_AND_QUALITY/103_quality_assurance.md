---
domain_id: EV-XXIV-103
title: Quality Assurance Framework — Audits, Verification, and Version Control
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-gov
keywords: [quality assurance, scientific accuracy, terminology consistency, coverage audit, mathematical verification, citation verification, version control]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/24_INTEGRATION_GOVERNANCE_AND_QUALITY/103_quality_assurance.md
document_type: document
last_reviewed: 2026-11-25
---

# Quality Assurance Framework — Audits, Verification, and Version Control

## Abstract

A half-million-word scientific corpus is only as trustworthy as its weakest unchecked chapter. This chapter specifies the corpus's quality-assurance (QA) framework: a systematic set of audits, verifications, and controls applied to every document before publication and periodically thereafter. The framework covers eleven audit domains: scientific accuracy, terminology consistency, coverage against the chapter outline, duplicate-content detection, mathematical verification, phylogenetic consistency, historical chronology, evidence-classification compliance, citation verification, cross-disciplinary consistency, and contradiction logging — plus two continuous processes: uncertainty documentation and version control. For each audit the chapter defines its scope, method, pass/fail criteria, and remediation path. The framework is designed to be operational rather than aspirational: audits are scheduled, findings are logged in a QA register, and every claim of compliance is itself auditable. The QA system treats the corpus as a scientific instrument — its outputs (claims, graphs, tables) must be calibrated, its error rate measured, and its revisions documented — because the corpus's purpose is to be cited, taught from, and built upon.

## Keywords

quality assurance, scientific accuracy, terminology consistency, coverage audit, mathematical verification, citation verification, version control

## 1. Purpose and Scope

### 1.1 Why QA is a first-class component

Scientific corpora fail in predictable ways: terminology drifts (the same concept under different names in different chapters), evidence labels are applied inconsistently, citations are miscited or fabricated, mathematical derivations contain sign errors, phylogenies contradict each other across chapters, and coverage gaps leave required topics absent or thin. Without systematic QA, these errors compound — a reader who finds one error discounts the whole work; a downstream tool that ingests the corpus inherits its errors at scale.

The QA framework exists to make error detection systematic, error correction traceable, and error rates measurable. It is not a one-time proofreading pass but a continuous regime integrated into authoring, review, and revision.

### 1.2 QA principles

- **Auditability**: every QA finding is logged with chapter, location, claim, evidence, severity, and resolution.
- **Proportionality**: audit intensity scales with claim importance — a foundational claim about speciation receives deeper scrutiny than an illustrative example.
- **Independence**: where feasible, audits are performed by agents or reviewers distinct from the authoring agent.
- **Non-punitive correction**: errors are fixed and logged; the register records what was wrong and what was done, not blame.
- **Continuous**: QA does not end at publication; the corpus is re-audited on schedule and on trigger events (retractions, major field revisions, user reports).

## 2. The QA Register and Finding Severity

All QA activity is recorded in a **QA register** — a structured log with fields: `finding_id`, `date`, `chapter`, `section`, `claim_or_location`, `audit_type`, `severity`, `description`, `evidence`, `recommended_action`, `status` (open, in-progress, resolved, disputed, wontfix), `resolution`, `resolver`, `resolution_date`.

Severity levels:

- **SEV-1 (Critical)**: factual error that would mislead; fabricated citation; mathematical error affecting a conclusion; evidence-label violation on a foundational claim.
- **SEV-2 (Major)**: significant imprecision; missing required coverage; terminology inconsistency affecting comprehension; uncited empirical claim.
- **SEV-3 (Minor)**: stylistic inconsistency; suboptimal phrasing; minor formatting deviation; redundant content that does not mislead.
- **SEV-4 (Observation)**: potential issue flagged for monitoring; not yet an error.

SEV-1 findings block publication. SEV-2 must be resolved or explicitly justified before publication. SEV-3/4 may be deferred to the next revision but must be logged.

## 3. Audit Domains

### 3.1 Scientific accuracy audit

**Scope.** Every empirical claim, quantitative statement, and causal assertion.

**Method.** (a) Automated flagging: claims containing numbers, superlatives ("first," "only," "always"), or causal verbs are extracted for review. (b) Source verification: each flagged claim is checked against its cited sources — does the source actually support the claim? (c) Expert review: domain-appropriate review of high-stakes claims (foundational mechanisms, deep-time reconstructions, human evolution).

**Pass criteria.** All SEV-1/2 factual errors resolved; all quantitative claims verified against source or recomputed; all superlatives justified.

**Common failures.** Outdated claims presented as current; oversimplified mechanisms presented as complete; quantitative claims with wrong units or orders of magnitude; causal claims resting on correlational evidence.

### 3.2 Terminology consistency audit

**Scope.** All technical terms across all chapters.

**Method.** (a) Controlled-vocabulary check: every technical term must appear in the glossary (Part 25) with a canonical definition; variants must be listed as synonyms. (b) Cross-chapter consistency: the same concept must use the same term throughout; where historical usage differs (e.g., "natural selection" vs. "survival of the fittest"), the preferred term is fixed and variants are flagged. (c) Definition drift: check that a term's usage matches its glossary definition — e.g., "fitness" must not be used in the colloquial sense where the technical sense (reproductive success) is required.

**Pass criteria.** No undefined technical terms; no conflicting definitions; synonym mapping complete.

**Common failures.** "Adaptation" used for both the process and the product; "species" used without acknowledging concept-dependence; "gene" used pre-molecular-definition in historical contexts without flagging; inconsistent capitalization of proper nouns (e.g., "Darwinian" vs. "darwinian").

### 3.3 Coverage audit

**Scope.** The entire corpus against the master chapter outline (Part 0 and Part 24 specifications).

**Method.** (a) Checklist audit: every required topic, subtopic, and canonical chain must appear; the auditor marks each as present, partial, or absent. (b) Depth audit: presence is not sufficient — each topic must meet minimum depth (defined per chapter in the outline). (c) Canonical-chain audit: the ten knowledge-graph chains (Chapter 100 §6) must each be instantiated with required nodes and edge types.

**Pass criteria.** 100% of required topics present at minimum depth; all canonical chains instantiated; no orphan chapters (chapters not referenced by the index).

**Common failures.** Topics covered in passing but not developed; required subtopics missing; canonical chains present in some chapters but not integrated; chapters that duplicate rather than complement.

### 3.4 Duplicate-content detection

**Scope.** All chapters, especially where topics overlap (e.g., speciation appears in Parts 4, 6, and 14).

**Method.** (a) Automated similarity: text-similarity metrics flag paragraphs above a threshold. (b) Semantic review: flagged passages are reviewed for whether they are genuine duplication or legitimate reinforcement from different angles. (c) Cross-reference check: duplicated content should be replaced by cross-references ("see Chapter X for Y") unless repetition serves a pedagogical purpose.

**Pass criteria.** No unmarked verbatim duplication; intentional repetition is flagged and justified; cross-references in place of redundant exposition.

**Common failures.** The same example used in five chapters without cross-reference; definitions repeated verbatim instead of glossary-linked; historical narratives retold identically in multiple chapters.

### 3.5 Mathematical verification audit

**Scope.** All equations, derivations, and quantitative claims.

**Method.** (a) Independent recomputation: every equation is re-derived or re-evaluated by a reviewer not involved in the original writing. (b) Dimensional analysis: units must be consistent. (c) Limit checking: equations must behave correctly in limiting cases (e.g., drift → 0 as N → ∞). (d) Numerical verification: worked examples must produce the stated numbers. (e) Software verification: computational results must be reproducible from stated code/data.

**Pass criteria.** All equations independently verified; all numerical examples reproduced; all units consistent.

**Common failures.** Sign errors in diffusion equations; missing factors of 2 in coalescent formulas; incorrect units in mutation rates (per generation vs. per year); numerical examples that don't match the formula.

### 3.6 Phylogenetic consistency audit

**Scope.** All phylogenetic trees, divergence claims, and taxonomic relationships.

**Method.** (a) Tree consistency: phylogenies presented in different chapters must be compatible — same topology or explicitly noted differences due to different data/methods. (b) Taxonomic consistency: the same clade must have the same name and circumscription across chapters. (c) Divergence-time consistency: molecular-clock estimates must be compatible across chapters or differences explained (different calibrations, different genes). (d) Fossil-calibration consistency: fossil-based minimum ages must be consistent with molecular estimates or the discrepancy explained.

**Pass criteria.** No contradictory phylogenies without explanation; consistent taxonomic usage; compatible divergence estimates.

**Common failures.** Different chapters presenting different human phylogenies without noting the difference; inconsistent use of "Hominidae" vs. "Homininae"; molecular dates that contradict fossil constraints without comment.

### 3.7 Historical chronology audit

**Scope.** All historical claims — dates of discoveries, publications, births, deaths, scientific events.

**Method.** (a) Date verification: every date is checked against authoritative sources (publication records, archival sources, standard biographies). (b) Sequence verification: claimed sequences of events must be chronologically correct. (c) Attribution verification: claims about who discovered/proposed what must be accurate — simultaneous discovery, priority disputes, and misattribution are common pitfalls.

**Pass criteria.** All dates verified; sequences correct; attributions accurate and fair.

**Common failures.** Wrong publication years (e.g., *Origin* as 1859 vs. 1860 2nd edition); misattributed discoveries (e.g., crediting only Darwin when Wallace co-discovered); anachronistic use of modern concepts in historical contexts.

### 3.8 Evidence-classification audit

**Scope.** All evidence labels and category tags (Chapters 100–101).

**Method.** (a) Label-category consistency: the assigned evidence label must match the claim's actual evidential basis. (b) Non-equivalence check: verify that no category-6 prediction is presented as category-1 observation, no category-4 pattern as category-2 mechanism, etc. (c) Provenance completeness: every claim must have sources, confidence, and last-verified date. (d) Upgrade-path verification: any claim promoted to ESTABLISHED must show the evidence trail.

**Pass criteria.** Labels match evidence; non-equivalence rules enforced; provenance complete.

**Common failures.** "It is well established that" used for a contested claim; model predictions stated as observed facts; comparative patterns presented as demonstrated mechanisms.

### 3.9 Citation verification audit

**Scope.** All citations in all chapters.

**Method.** (a) DOI resolution: every DOI must resolve to the claimed work. (b) Metadata match: author, year, title, venue must match. (c) Claim-source alignment: reviewer verifies the source supports the specific claim. (d) Retraction check: every citation checked against retraction databases. (e) Secondary-chaining check: citation chains must reach primary sources within two hops.

**Pass criteria.** All citations resolve; all claims supported by cited sources; no retracted sources uncited-as-such; chains terminate at primary.

**Common failures.** Miscited papers (real paper, wrong claim); fabricated DOIs; citations to retracted work without flagging; "citation game of telephone" where secondary sources cite secondary sources.

### 3.10 Cross-disciplinary consistency audit

**Scope.** Claims that touch multiple disciplines — e.g., geology informing biology, physics informing molecular evolution, computer science informing phylogenetics.

**Method.** (a) Terminology consistency across disciplines: terms borrowed from physics (e.g., "entropy," "equilibrium") must be used in their correct technical sense or flagged as analogies. (b) Conceptual consistency: claims must not contradict established results in adjacent fields without acknowledgment. (c) Methodological consistency: statistical and computational methods must be correctly described.

**Pass criteria.** No disciplinary misunderstandings; analogies clearly marked; methods accurately described.

**Common failures.** "Entropy" used loosely for disorder rather than information-theoretic or thermodynamic precision; phylogenetic methods described incorrectly; geological timescales confused (e.g., Ma vs. Ga).

### 3.11 Contradiction identification and logging

**Scope.** The entire corpus — internal contradictions, not just errors.

**Method.** (a) Automated contradiction detection: claims with opposing truth values on the same subject are flagged. (b) Manual review: flagged pairs are reviewed for whether they are genuine contradictions or legitimate differences in scope/timeframe/method. (c) Logging: genuine contradictions are logged in the QA register and must be resolved or explicitly acknowledged as reflecting scientific uncertainty.

**Pass criteria.** No unacknowledged contradictions; acknowledged contradictions are either resolved or explicitly presented as contested.

**Common failures.** Chapter A stating X while Chapter B states not-X without cross-reference; different definitions of the same term producing apparent contradictions; historical claims contradicting current claims without temporal framing.

### 3.12 Figure, table, and box QA

**Scope.** All non-prose elements: figures, tables, boxes, timelines, phylogenetic trees rendered as graphics, and mathematical displays.

**Method.** (a) Data accuracy: every number in a table or figure must match its source or derivation. (b) Axis and unit correctness: plots must have labeled axes with correct units and scales. (c) Tree accuracy: rendered phylogenies must match the underlying Newick/tree file and report support values. (d) Caption completeness: captions must state what is shown, the data source, and any caveats. (e) Accessibility: figures must have alt-text or equivalent descriptions; color-dependent information must have non-color redundancies.

**Pass criteria.** All displayed data verified; all captions complete; all figures accessible.

**Common failures.** Figures redrawn from secondary sources without checking the primary data; truncated axes exaggerating differences; missing error bars; phylogenetic trees without support values; captions that describe a different figure than the one shown.

## 4. Audit Execution and Sampling

### 4.1 Sampling methodology

Not every claim can receive equal scrutiny; sampling ensures coverage proportional to risk. The corpus stratifies claims by (a) evidence category, (b) chapter criticality (foundational vs. illustrative), and (c) claim type (empirical, quantitative, causal, historical). High-risk strata — category-7 claims, quantitative derivations, deep-time reconstructions — receive 100% audit; medium-risk strata — category-3/4 claims — receive stratified random sampling at ≥20%; low-risk strata — illustrative examples, pedagogical analogies — receive spot checks at ≥5%.

Sampling is seeded and reproducible: the audit log records which claims were sampled, the seed, and the stratum, so coverage can be verified statistically rather than asserted.

### 4.2 Audit tooling

The QA framework assumes a mixed toolchain: (a) **automated extractors** that pull claims, equations, citations, dates, and terminology from manuscript files; (b) **consistency checkers** that compare terminology, phylogenies, and dates across chapters; (c) **citation resolvers** that verify DOIs and metadata against CrossRef/PubMed; (d) **similarity detectors** for duplication; (e) **graph queries** that verify knowledge-graph integrity (Chapter 100); and (f) **manual review** by domain-capable agents or humans for the claims automation cannot judge. No audit relies solely on automation; automation flags, humans or expert agents decide.

### 4.3 Remediation workflow

When an audit finds an error: (1) log the finding with severity; (2) notify the chapter owner; (3) the owner proposes a fix — correction, qualification, removal, or dispute; (4) the fix is reviewed by a second party; (5) resolution is logged; (6) if the error propagated (e.g., a miscited claim echoed in the knowledge graph or another chapter), dependent locations are identified and fixed. SEV-1 findings trigger an immediate corpus-wide search for the same error pattern.

### 4.4 Dispute resolution

When author and auditor disagree on whether something is an error, the dispute is logged as SEV-4 and escalated to a domain reviewer. The reviewer adjudicates based on the evidence, not seniority. If the dispute reveals a genuine ambiguity in the QA rules, the rules are amended — the framework itself is subject to revision.

## 5. Continuous Processes

### 4.1 Uncertainty documentation

Every claim carries an uncertainty statement appropriate to its category: quantitative claims give confidence intervals or error ranges; qualitative claims state what would change the conclusion; historical claims acknowledge source limitations. The corpus does not present uncertainty as weakness — it presents it as scientific honesty. A claim like "the end-Cretaceous extinction was caused by an asteroid impact" should carry "the impact is ESTABLISHED; the relative contributions of impact winter, wildfires, and ocean acidification to the kill mechanism remain under investigation."

### 4.2 Version control and revision tracking

The corpus uses version control at two levels: (a) **document level**: every chapter has a version number, changelog, and last-updated date; revisions are tracked with diffs. (b) **claim level**: the knowledge graph and citation database track claim-level provenance — when a claim was added, modified, or retracted, and why. Major revisions bump the corpus edition; minor corrections are logged in the changelog.

The version-control policy: (a) no silent edits — every change is logged; (b) retractions are prominent — a retracted claim is marked, not deleted; (c) editions are immutable snapshots — the 2026 edition remains accessible even after the 2029 revision; (d) changelogs summarize what changed and why.

### 4.3 Periodic re-audit schedule

- **Full corpus audit**: at each edition (target: every 2–3 years).
- **Spot audits**: quarterly, rotating through chapters.
- **Trigger audits**: on retraction notices, major field revisions, user reports, or discovery of systematic errors.
- **New-content audit**: 100% of new or substantially revised content before publication.

### 4.5 Post-publication monitoring

Publication does not end QA. The corpus monitors: (a) citation integrity — DOIs that later resolve to retracted or corrected papers; (b) database drift — external databases updating in ways that affect corpus claims; (c) user/reader reports — errors reported by educators, students, or researchers using the corpus; (d) field developments — new discoveries that supersede or contest corpus claims. Each trigger generates a QA finding and enters the remediation workflow. A published corpus that never updates is a historical document; the QA framework exists to keep it a living reference.

## 6. QA Metrics and Reporting

The QA framework tracks metrics to measure corpus health: findings by severity and audit type; mean time to resolution; retraction propagation time; citation-error rate; terminology-consistency score; coverage completeness percentage; evidence-label accuracy rate. These metrics are reported in the corpus's QA dashboard and reviewed at each edition planning cycle. A rising error rate triggers process review; a persistent unresolved SEV-1 blocks publication.

### 5.1 Metric definitions and targets

- **Citation-error rate**: miscited or unsupported citations per 100 citations; target <1%.
- **Evidence-label accuracy**: proportion of audited claims whose label matches their evidence; target >98%.
- **Terminology-consistency score**: proportion of technical terms used consistently with glossary definitions; target >99%.
- **Coverage completeness**: proportion of required topics present at minimum depth; target 100%.
- **Mean time to resolution (MTTR)**: days from finding to resolution; target <30 days for SEV-1/2.
- **Retraction propagation time**: days from retraction notice to all dependent claims flagged; target <7 days.
- **Duplicate-content rate**: proportion of paragraphs flagged as unmarked duplication; target <2%.

### 5.2 Using metrics for process improvement

Metrics are not merely reportable; they drive process change. A rising citation-error rate prompts review of the citation-verification tooling or author training. A persistent terminology drift in a specific chapter prompts targeted glossary enforcement. A coverage gap in a specific domain prompts commissioning of missing content. The QA system is itself subject to audit: if metrics are gamed (e.g., auditors marking borderline cases as pass to hit targets), the metric definitions are revised.

## 7. Roles and Responsibilities

- **Authoring agents**: responsible for initial accuracy, terminology, and citation quality; must self-audit before submission.
- **QA agents**: perform audits per schedule; log findings; verify resolutions.
- **Domain reviewers**: expert review of high-stakes claims; adjudicate disputed findings.
- **Corpus editor**: maintains the QA register, tracks metrics, approves publications, manages version control.

### 7.1 Skills and competencies

Effective QA requires more than attention to detail. Auditors need: domain knowledge sufficient to recognize when a claim is plausible-but-wrong; methodological literacy to evaluate whether a study's design supports its conclusions; statistical literacy to check quantitative claims; historical knowledge to verify dates and attributions; and epistemic discipline to resist the temptation to "fix" claims toward what seems scientifically reasonable rather than what the evidence supports. Where AI agents perform audits, they are supervised by reviewers with these competencies; automation extends reach, it does not replace judgment.

## 8. Detailed Audit Checklists

The following checklists operationalize each audit domain. Auditors work through them systematically; each item is marked pass/fail/na with a note.

### 8.1 Scientific accuracy checklist

- [ ] Every quantitative claim has a source or derivation.
- [ ] Units are correct and consistent (generations vs. years, Ma vs. Ga, per-site vs. per-lineage rates).
- [ ] Superlatives ("first," "only," "largest," "fastest") are verified.
- [ ] Causal verbs ("causes," "drives," "produces") are supported by causal evidence, not correlation.
- [ ] Temporal claims ("before," "after," "during") match the cited chronology.
- [ ] Negative claims ("no known," "never observed") are justified by exhaustive search.
- [ ] Taxonomic names are correctly spelled and currently valid (or flagged as historical).
- [ ] Geological ages carry appropriate uncertainty.

### 8.2 Terminology checklist

- [ ] Every technical term appears in the glossary.
- [ ] Terms are used consistently with their definitions.
- [ ] Synonyms are mapped (e.g., "natural selection" = "differential reproduction").
- [ ] Historical terms are flagged when used anachronistically.
- [ ] Common words with technical meanings ("fitness," "adaptation," "species," "gene") are used in the technical sense.
- [ ] Abbreviations are defined at first use.

### 8.3 Coverage checklist

- [ ] Every required topic from the outline is present.
- [ ] Each topic meets minimum depth specification.
- [ ] All ten canonical knowledge-graph chains are instantiated.
- [ ] Cross-references connect related chapters.
- [ ] No required subtopic is missing or only mentioned in passing.
- [ ] Figures, tables, and boxes specified in the outline are present.

### 8.4 Mathematical checklist

- [ ] Every equation is dimensionally consistent.
- [ ] Equations are independently re-derived or verified.
- [ ] Limiting cases behave correctly.
- [ ] Numerical examples reproduce stated results.
- [ ] Symbols are defined before use.
- [ ] Assumptions underlying each equation are stated.

### 8.5 Phylogenetic checklist

- [ ] Trees are compatible across chapters or differences explained.
- [ ] Taxonomic circumscription is consistent.
- [ ] Divergence estimates are compatible or discrepancies explained.
- [ ] Fossil calibrations are consistent with molecular estimates.
- [ ] Support values (bootstrap, posterior) are reported where relevant.

### 8.6 Historical checklist

- [ ] All dates verified against authoritative sources.
- [ ] Sequences of events are chronologically correct.
- [ ] Attributions are accurate (priority, simultaneity, misattribution).
- [ ] Historical concepts are not anachronistically modernized.
- [ ] Quotations are accurate and sourced.

### 8.7 Evidence-classification checklist

- [ ] Every claim has a primary evidence category.
- [ ] Category matches actual evidential basis.
- [ ] Non-equivalence rules are enforced.
- [ ] Evidence labels match category and confidence.
- [ ] Provenance records are complete.

### 8.8 Citation checklist

- [ ] Every DOI resolves.
- [ ] Metadata matches cited work.
- [ ] Sources support specific claims.
- [ ] No retracted sources uncited-as-such.
- [ ] Citation chains reach primary sources.
- [ ] Database citations include accession, version, and retrieval date.

### 8.9 Cross-disciplinary checklist

- [ ] Borrowed terms are used correctly or flagged as analogies.
- [ ] No contradictions with adjacent disciplines.
- [ ] Methods are accurately described.
- [ ] Timescales and units are consistent across disciplines.

### 8.10 Contradiction checklist

- [ ] No unacknowledged contradictions.
- [ ] Acknowledged contradictions are resolved or presented as contested.
- [ ] Apparent contradictions are checked for scope/timeframe differences.
- [ ] Contradictions are logged in the QA register.

## 9. QA for Structured Components

The QA framework extends beyond prose to the corpus's structured components.

### 9.1 Knowledge-graph QA

The IEKG (Chapter 100) is audited for: schema compliance (all nodes have required attributes, all edges have epistemic class and provenance); referential integrity (every edge endpoint resolves to a node); canonical-chain completeness (all ten chains instantiated with required edges); evidence-label consistency (edge labels match Chapter 101 categories); and contradiction representation (competing claims stored as parallel edges, not silently resolved). Graph audits run automatically on each merge and are reported in the QA register.

### 9.2 Database QA

The corpus databases (Chapter 104) are audited for: completeness (all required records present); consistency (same entity has same attributes across databases); provenance (every record traces to a source); and freshness (records re-verified on schedule). Database errors propagate to the prose — a wrong divergence date in the database will appear wrong in every chapter that cites it — so database QA is upstream of prose QA.

### 9.3 Glossary QA

The controlled vocabulary (Part 25) is audited for: definition completeness; synonym coverage; consistency with usage in chapters; and absence of circular definitions. A term used in chapters but absent from the glossary is a SEV-2 finding.

## 10. Worked Examples of QA Findings

**Finding A (SEV-1, scientific accuracy).** Chapter 7 states "the Cambrian explosion occurred 540 million years ago." Audit finds the conventional date is ~541 Ma (start of Cambrian Stage 2) with the explosion interval ~521–518 Ma; the claim conflates the boundary with the event. Resolution: corrected to "the Cambrian explosion occurred ~521–518 Ma, shortly after the base of the Cambrian." Logged as SEV-1, resolved.

**Finding B (SEV-2, evidence classification).** Chapter 5 states "genomic studies prove that horizontal gene transfer drove eukaryogenesis." Audit finds the claim rests on genomic inference (category 5) with contested interpretation (category 9); "prove" overstates. Resolution: rewritten as "genomic evidence is consistent with substantial horizontal gene transfer during eukaryogenesis, though its causal role remains debated." Downgraded to EMERGING/HYPOTHESIS label.

**Finding C (SEV-2, citation).** Chapter 12 cites a 2019 paper for a claim about antibiotic resistance evolution; DOI resolves but the paper is about resistance in a different pathogen. Resolution: citation corrected to the appropriate source; claim-source alignment check added to audit.

**Finding D (SEV-3, terminology).** Chapter 3 uses "survival of the fittest" interchangeably with "natural selection"; glossary prefers "natural selection" and lists "survival of the fittest" as a historical synonym with caveats. Resolution: variant flagged, first use annotated, subsequent uses standardized.

**Finding E (SEV-1, mathematical).** Chapter 9's coalescent equation for expected heterozygosity omits a factor; recomputation yields H = 4Nμ/(1+4Nμ) not the stated H = 2Nμ/(1+2Nμ). Resolution: equation corrected, worked example recomputed, dependent claims checked.

## 11. QA Reporting and Transparency

QA results are not internal paperwork; they are part of the corpus's public accountability. Each edition publishes a **QA report** summarizing: audits performed, findings by severity and domain, resolution rates, mean-time-to-resolution, retraction propagations, and outstanding issues. The report also states what was *not* audited — coverage gaps in the QA itself — because honest reporting of QA limitations is as important as reporting findings.

The QA register is maintained as a structured, queryable document (not a private log), so that readers, educators, and downstream tools can inspect the corpus's error history. A corpus that documents its own corrections is more trustworthy than one that claims perfection; the register demonstrates that errors are found, logged, and fixed — the defining behavior of a self-correcting scientific instrument.

Transparency extends to methodology: the sampling strategy, audit tools, and reviewer assignments are described in the QA report so that the audit process itself can be evaluated. Where AI agents perform audits, the report notes which findings were machine-generated vs. human-reviewed, preserving the distinction between automated flagging and expert adjudication.

## 12. Summary

The QA framework is the corpus's immune system. Its eleven audit domains cover the full range of ways a scientific corpus can fail — factual error, terminological drift, coverage gaps, duplication, mathematical mistakes, phylogenetic inconsistency, historical error, evidence mislabeling, citation failure, disciplinary misunderstanding, and contradiction — and its continuous processes ensure that quality is maintained, not merely achieved once. The framework's ultimate test is simple: can a reader trust that what they read has been checked, and can a skeptic verify that trust? The answer must be yes.
