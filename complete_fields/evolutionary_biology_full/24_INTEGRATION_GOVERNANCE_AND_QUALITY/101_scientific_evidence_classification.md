---
domain_id: EV-XXIV-101
title: Scientific Evidence Classification — The Ten-Category System
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-gov
keywords: [evidence hierarchy, epistemology, tagging rules, comparative evidence, genomic inference, scientific uncertainty]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/24_INTEGRATION_GOVERNANCE_AND_QUALITY/101_scientific_evidence_classification.md
document_type: document
last_reviewed: 2026-11-25
---

# Scientific Evidence Classification — The Ten-Category System






## Abstract

This chapter formalizes the ten-category evidence system used throughout the Evolutionary Biology corpus. For every substantive claim — a mechanism, a historical reconstruction, a phylogenetic relationship, a macroevolutionary pattern — the corpus assigns exactly one primary evidence category, drawn from: (1) directly observed evolutionary change; (2) experimentally demonstrated mechanism; (3) strongly supported historical reconstruction; (4) comparative evidence; (5) genomic inference; (6) mathematical or theoretical prediction; (7) widely accepted scientific explanation; (8) active research hypothesis; (9) contested interpretation; and (10) speculative possibility. The categories form a graded epistemic hierarchy but are explicitly *non-interchangeable*: a category states the *kind* of support a claim enjoys, not a scalar confidence score. The chapter defines each category precisely, supplies evolutionary-biology examples, fixes tagging rules governing when a claim may carry each label, and — critically — states the non-equivalence rules that prevent the most common category errors in evolutionary writing: that a model showing possibility is not evidence of occurrence, that a comparative pattern is not a mechanism demonstration, and that a widely accepted explanation is not thereby directly observed. The system is designed to be auditable: every label must be traceable to a source class and a chapter location, and quality assurance (Chapter 103) audits label assignments against these rules.

## Keywords

evidence categories, epistemic hierarchy, tagging rules, non-equivalence, comparative evidence, genomic inference, scientific consensus

## 1. Why a Formal Evidence System

### 1.1 The problem it solves

Evolutionary biology is unusually heterogeneous in its evidential basis. Some claims rest on direct observation over human timescales (antibiotic resistance, industrial melanism). Others rest on inference from patterns across millions of years (common descent, mass extinctions). Still others rest on mathematical models whose conclusions are conditional on assumptions (coalescent theory, adaptive dynamics). Popular and even semi-technical writing routinely conflates these bases, producing statements like "evolution predicts X" when the model only shows X is *possible*, or "fossils show Y caused Z" when the record shows only that Y and Z co-occur in time.

A corpus aiming at rigor must make the evidential basis of every claim explicit and consistent. The ten-category system does this. It is deliberately *not* a confidence ranking — category 7 (widely accepted explanation) can describe a claim whose mechanism is only category-8-supported in detail, while category 1 (direct observation) is always strong but rarely available for deep-time questions. Categories answer "what kind of evidence is this?"; a separate confidence attribute answers "how strong is it within that kind?"

### 1.2 Design constraints

The system must satisfy four constraints. First, **exhaustiveness**: every substantive claim must be assignable to exactly one category. Second, **mutual exclusivity at the primary level**: a claim has one primary category; secondary categories may be noted in the provenance record. Third, **auditability**: the tagging rules below must be mechanically checkable — a reviewer can ask "which category does this sentence's evidence belong to?" and verify the answer. Fourth, **stability**: categories describe evidence *types*, which change slowly, rather than confidence *levels*, which fluctuate with each new study.

### 1.3 Relationship to evidence labels

This chapter classifies *evidence kinds*; the corpus's five evidence *labels* (ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL — see frontmatter convention) grade overall claim status. The two systems interact: a category-1 claim is typically ESTABLISHED; a category-8 claim is HYPOTHESIS; a category-9 claim is CONTESTED; a category-10 claim is HYPOTHESIS at best, often flagged speculative in prose. Category 3 and 4 claims span ESTABLISHED to EMERGING depending on convergence of independent lines. The mapping is a guideline, not a formula — a single decisive experiment can make a category-8 hypothesis ESTABLISHED overnight (e.g., the origin of a gene family confirmed by a novel fossil or genome).

## 2. Category Definitions, Examples, and Tagging Rules

### Category 1 — Directly observed evolutionary change

**Definition.** Evolutionary change documented by observation or measurement within a human-observable timeframe — typically tens to thousands of generations, occasionally more via long-term monitoring programs. The observation must show a heritable, population-level change in allele frequencies or phenotypic distribution across generations, or an equivalent microevolutionary signature (e.g., shifts in allele frequencies measured by sequencing through time).

**Examples.** (a) Antibiotic resistance evolution in bacterial populations, including the Lenski long-term *E. coli* experiment's citrate-utilization innovation after ~31,500 generations. (b) Industrial melanism in *Biston betularia*: the rise and subsequent decline of melanic morph frequencies tracking soot deposition and clean-air legislation. (c) Pesticide resistance in hundreds of insect and weed species. (d) Darwin's finches: measured beak-size shifts in *Geospiza fortis* during the 1977 drought on Daphne Major, documented by the Grants' multi-decade study. (e) Contemporary evolution in guppies translocated between predator regimes (Reznick's work), showing life-history trait shifts within decades. (f) HIV drug-resistance evolution, tracked in real time.

**Tagging rule.** The claim must cite the observed populations, the measured trait or allele, and the timeframe. A single anecdote ("birds got bigger") is insufficient; the observation must be quantitative or at least rigorously controlled. Claims tagged category 1 carry the strongest evidential warrant for microevolutionary processes and may not be contradicted without noting the observation's limits (e.g., laboratory vs. field, clonal vs. sexual populations).

**Boundary.** Category 1 covers *change within populations*. Claims about deep-time events (origin of eukaryotes, Cambrian radiation) cannot be category 1 regardless of how compelling the inference, because no human observed them.

### Category 2 — Experimentally demonstrated mechanism

**Definition.** A causal mechanism of evolution demonstrated under controlled conditions — laboratory, field experiment, or manipulative natural experiment — such that the causal arrow is isolated from confounds. The demonstration must show not merely that two variables correlate but that manipulating one changes the evolutionary outcome.

**Examples.** (a) Artificial selection experiments (domestication, laboratory selection lines) demonstrating that heritable variation responds to selection predictably. (b) Experimental evolution of *Drosophila* under controlled thermal regimes showing evolved heat tolerance. (c) Field experiments demonstrating frequency-dependent selection in *Cepaea* snail shell morphs (predation by thrushes). (d) Experimental demonstration that gene duplication creates raw material for divergence (e.g., engineered duplicate genes acquiring novel functions). (e) Manipulative experiments showing reproductive isolation can evolve as a byproduct of divergent selection (e.g., host-race formation in *Rhagoletis* fruit flies).

**Tagging rule.** The claim must identify the manipulated variable, the control, the measured evolutionary response, and the experimental system. Mechanisms demonstrated only in model organisms carry a `generality: model-system` caveat unless corroborated across systems. A mechanism demonstrated experimentally is not thereby shown to operate at macroevolutionary scales or deep time — that requires separate evidence.

**Boundary.** Category 2 demonstrates *how* evolution can work; it does not demonstrate *that* it did work in any particular historical case. The peppered moth's industrial melanism frequency changes are category 1; the demonstration that bird predation on moths causes the frequency change is category 2; the claim that the *same* mechanism produced all industrial melanism cases is category 4 (comparative) or 7 (accepted explanation).

### Category 3 — Strongly supported historical reconstruction

**Definition.** A reconstruction of past evolutionary events supported by convergent, independent lines of evidence — typically fossil, molecular-clock, comparative-genomic, and geochemical data that mutually constrain the reconstruction. "Strongly supported" means the evidence triangulates: each line is individually consistent, their conjunction is unlikely under alternative scenarios, and residual uncertainty is quantified or explicitly bounded.

**Examples.** (a) The endosymbiotic origin of mitochondria and plastids: supported by organelle genomes, bacterial-type ribosomes, membrane structures, and phylogenetic placement. (b) The Cambrian explosion's timing and pattern: supported by the fossil record, molecular-clock estimates, and developmental-genetic evidence. (c) The timing of the Great Oxidation Event and its link to cyanobacterial photosynthesis: sulfur isotopes, banded iron formations, and molecular phylogenies converge. (d) Human–chimpanzee divergence ~6–7 Ma: supported by fossil and molecular evidence with quantified uncertainty. (e) The end-Cretaceous extinction's asteroid causation: iridium anomaly, shocked quartz, crater, and selectivity pattern converge.

**Tagging rule.** The claim must enumerate the convergent evidence lines and state the residual uncertainty. A reconstruction resting on a single line (e.g., molecular clock alone) is not category 3 — it is category 5 (genomic inference) or category 4 (comparative). Category 3 requires that alternatives have been considered and found less parsimonious or contradicted.

**Boundary.** Category 3 describes *that* an event occurred and roughly when/how; it does not necessarily specify the detailed mechanism. The GOE's occurrence is category 3; whether oxygen triggered specific evolutionary innovations is a separate claim requiring its own evidence.

### Category 4 — Comparative evidence

**Definition.** Evidence drawn from comparison across taxa, traits, environments, or time periods — phylogenetic patterns, biogeographic distributions, trait correlations, convergent evolution patterns — used to infer evolutionary processes or history. Comparative evidence is the dominant mode in macroevolution and paleobiology.

**Examples.** (a) Convergent evolution of camera-type eyes across distant lineages, indicating independent origins of complex structures. (b) Phylogenetic signal in trait distributions revealing correlated evolution. (c) The latitudinal diversity gradient and its correlate with climate stability. (d) Mass-extinction selectivity patterns: smaller body size, broader geographic range, and planktonic larvae associated with survival. (e) Molecular phylogenies revealing horizontal gene transfer in archaea and bacteria. (f) The correlation between genome size and effective population size across eukaryotes (drift-barrier hypothesis).

**Tagging rule.** Comparative evidence must identify the comparison, the variables compared, and the inferential step from pattern to process. The inferential step is where errors occur: a comparative pattern shows *that* something is associated, not *why*. Comparative evidence alone can support a claim at EMERGING level at most; to reach ESTABLISHED requires convergence with category 2 or 3 evidence.

**Boundary — critical non-equivalence.** Comparative pattern ≠ mechanism demonstration. The correlation between body size and extinction risk across mass extinctions does not demonstrate that body size *causes* extinction risk; metabolic scaling, geographic range covariation, and larval ecology are confounds. The graph and prose must preserve this: `correlates_with` edges, never `causes`, unless a mechanism is separately demonstrated.

### Category 5 — Genomic inference

**Definition.** Conclusions drawn from genome, transcriptome, proteome, or epigenome data — sequence similarity, synteny, gene-tree/species-tree reconciliation, molecular-clock calibration, selection-scan statistics, ancestral-state reconstruction. Genomic inference includes both the raw comparative-genomic pattern and the statistical machinery used to interpret it.

**Examples.** (a) Identification of positively selected sites via dN/dS ratios or population-genetic scans (e.g., *FOXP2* in humans, opsins in primates). (b) Detection of introgression between Neanderthals/Denisovans and modern humans via shared derived alleles. (c) Dating lineage divergences via molecular clocks (calibrated by fossils or geological events). (d) Inferring gene duplication histories from phylogenetic analysis of paralog families. (e) Detecting horizontal gene transfer via anomalous phylogenetic placement or base-composition bias. (f) Ancestral sequence reconstruction for resurrected proteins (e.g., ancestral ribulose bisphosphate carboxylase).

**Tagging rule.** Genomic inference claims must state the data type, the inference method, and the model assumptions (clock model, substitution model, demographic model). Inference is only as strong as its models: a molecular-clock date is conditional on rate constancy assumptions; a dN/dS scan is conditional on the null model of neutrality. Claims resting on genomic inference alone are EMERGING unless corroborated by categories 1–4.

**Boundary.** Genomic inference can reveal *that* genes diverged, *when* approximately, and *whether* selection signatures exist; it cannot alone demonstrate the phenotypic or ecological consequences of those changes. A positively selected gene is not thereby a demonstrated adaptation — the phenotype-to-fitness link requires separate evidence.

### Category 6 — Mathematical or theoretical prediction

**Definition.** A claim that follows from a formal model — a theorem, an analytical solution, a simulation result, or a derived expectation — conditional on the model's assumptions. The prediction specifies what should be observed *if* the modeled mechanism operates; it does not assert that the mechanism does operate.

**Examples.** (a) The neutral theory's prediction that molecular divergence accumulates at the rate of neutral mutation, independent of population size for within-species diversity. (b) The nearly-neutral theory's prediction of slightly deleterious allele dynamics. (c) Coalescent theory's predictions about expected gene-tree discordance and effective population size estimation. (d) Adaptive dynamics' predictions about evolutionary branching and evolutionary suicide. (e) Diffusion models' predictions about fixation probabilities and mean time to loss. (f) Red Queen models' predictions of fluctuating selection coefficients and negative frequency dependence.

**Tagging rule.** The claim must identify the model, state its assumptions explicitly, and specify the predicted pattern. Category 6 claims are conditional: "if drift dominates, divergence should correlate with generation time" is a prediction; "divergence *does* correlate with generation time" is a separate empirical claim requiring categories 1–5. Confusing the two is the most serious category error this system prevents.

**Boundary — critical non-equivalence.** A model showing possibility ≠ occurrence. That adaptive dynamics *can* produce evolutionary branching does not mean branching *did* occur in nature. That the neutral theory *predicts* a pattern consistent with data does not mean drift *caused* the observed divergence — selection and demography can produce similar patterns. Predictions require empirical tests (categories 1–5) before they become explanations.

### Category 7 — Widely accepted scientific explanation

**Definition.** An explanatory framework that integrates multiple lines of evidence (categories 1–6) and is accepted by the relevant scientific community as the best current account, while remaining open to revision. This is the category of "textbook consensus": common descent, speciation by reproductive isolation, natural selection as the primary adaptive mechanism, the modern synthesis's population-genetic framework.

**Examples.** (a) Common descent with modification as the overarching framework of evolutionary biology. (b) Natural selection as the principal mechanism of adaptation. (c) Genetic drift as a major force in small populations and molecular evolution. (d) The endosymbiotic origin of mitochondria and plastids. (e) The asteroid impact as the primary cause of the end-Cretaceous extinction. (f) Hominin evolution involving multiple coexisting lineages (not a linear progression).

**Tagging rule.** Category 7 claims must cite the convergent evidence base, not merely invoke consensus. "It is widely accepted that X" is not sufficient; the claim must show *why* it is accepted — the triangulation of independent lines. Category 7 is not immune to revision: the history of science includes accepted explanations later overturned (e.g., the polyhedral "homologous" structures of pre-Darwinian morphology, or early 20th-century eugenic interpretations). The corpus treats category 7 as provisional consensus, not dogma.

**Boundary.** Widely accepted ≠ directly observed. Common descent is category 7 because it integrates fossil, molecular, developmental, and biogeographic evidence; no one observed the common ancestor. The label should not be confused with certainty — it denotes the best current integration, with explicit acknowledgment of residual uncertainty and active research frontiers.

### Category 8 — Active research hypothesis

**Definition.** A specific, testable proposal that is currently being investigated and has not yet achieved consensus — but is formulated precisely enough to be confirmed or refuted by further evidence. Hypotheses occupy the productive frontier of the field.

**Examples.** (a) The Extended Evolutionary Synthesis's claim that developmental bias, niche construction, and extra-genetic inheritance are evolutionarily significant beyond the modern synthesis's scope. (b) The hologenome concept's claim that the host-plus-microbiome unit is a unit of selection. (c) The claim that horizontal gene transfer was a major driver of early eukaryotic evolution (partially supported, actively debated). (d) Specific molecular-clock calibrations for deep eukaryotic divergences (e.g., the timing of the eukaryote–archaea split). (e) The claim that certain mass-extinction selectivity patterns reflect physiological rather than ecological causes.

**Tagging rule.** The claim must state the hypothesis precisely, identify the discriminating evidence that would support or refute it, and cite the active research program. Vague speculation ("maybe X happened") is not a hypothesis — it lacks testability and is category 10. A hypothesis that has accumulated substantial support may be promoted to category 3 or 7 through the evidence-upgrade path.

**Boundary.** Hypotheses are not weaker versions of facts; they are different in kind. A well-formulated hypothesis can be more scientifically valuable than a poorly supported consensus claim. The corpus presents hypotheses as such — with their logic, their tests, and their current evidential status — never as established results.

### Category 9 — Contested interpretation

**Definition.** A claim on which reasonable experts disagree — not merely because evidence is incomplete but because the same evidence supports different interpretations, or because methodological choices (fossil sampling, clock models, species concepts) lead to different conclusions. Contested claims are marked explicitly rather than smoothed over.

**Examples.** (a) Punctuated equilibrium vs. phyletic gradualism as the dominant mode of speciation — whether the fossil record's stasis-and-jump pattern reflects real tempo or preservational artifact. (b) The neutral theory vs. nearly-neutral theory vs. selectionist accounts of molecular evolution. (c) Whether Cambrian explosion reflects a real burst of disparity or a taphonomic artifact. (d) The number and timing of hominin species (single lineage with variation vs. multiple contemporaneous species). (e) The relative importance of niche construction vs. selection in human evolution. (f) Whether endosymbiosis caused eukaryotic complexity or merely accompanied it.

**Tagging rule.** Contested claims must present the major competing interpretations fairly, cite the evidence each side marshals, and identify the points of genuine disagreement (data vs. interpretation vs. methodology). The corpus does not declare winners prematurely; where a majority view exists, it is noted but not treated as settled.

**Boundary.** Contested ≠ speculative. A contested claim has substantial evidence on multiple sides; a speculative claim (category 10) has little or no evidence. Contested claims are among the most scientifically interesting — they mark where the field is actively working.

### Category 10 — Speculative possibility

**Definition.** A proposal that is logically coherent but currently lacks substantial empirical support — often a "what if" that motivates research but should not be presented as a live scientific claim. Speculation includes fringe hypotheses, extrapolations beyond evidence, and philosophical conjectures presented as science.

**Examples.** (a) Claims that evolution has a direction or teleology (intelligent-design-adjacent or vitalist claims) — presented only to be refuted or contextualized. (b) Speculation about the prevalence of life elsewhere or the inevitability of intelligence (astrobiology extrapolations, not strictly evolutionary biology but sometimes adjacent). (c) Claims that specific unexplained phenomena (e.g., the origin of life itself, which is abiogenesis rather than evolution proper) require mechanisms beyond known physics/chemistry. (d) Radical reinterpretations of the fossil record that lack parsimony (e.g., young-Earth creationist chronology presented as scientific alternative).

**Tagging rule.** Speculative claims must be explicitly labeled as such, presented for completeness or refutation, and never allowed to contaminate the evidential stream of established claims. The corpus includes them only when necessary for historical completeness (e.g., documenting rejected hypotheses) or to inoculate readers against misinformation.

**Boundary.** Speculation is not hypothesis. The difference is evidential engagement: a hypothesis engages with data and offers tests; speculation often does not. Category 10 claims carry a mandatory warning and are excluded from knowledge-graph causal edges unless framed as `hypothesized_cause` with `hypothesis_status: speculative`.

## 3. Non-Equivalence Rules

The following rules are mandatory across the corpus. Violation is a QA failure.

**Rule 1 — Possibility ≠ occurrence.** A model or theory demonstrating that a process *can* produce a pattern does not establish that the process *did* produce the observed pattern. The neutral theory predicts patterns consistent with drift; selection, demography, and ascertainment bias can produce similar patterns. Category 6 supports but does not establish.

**Rule 2 — Pattern ≠ mechanism.** A comparative or correlational pattern (category 4) does not demonstrate the causal mechanism. Body-size/extinction-risk correlation does not demonstrate the mechanism; it motivates hypotheses testable by categories 1–3.

**Rule 3 — Sequence ≠ cause.** Temporal precedence (X before Y) does not establish that X caused Y. The GOE preceded eukaryotic diversification; the causal contribution of oxygen to eukaryogenesis is separately argued and contested.

**Rule 4 — Consensus ≠ observation.** Wide acceptance (category 7) does not convert inference into observation. Common descent integrates inference; it was not observed.

**Rule 5 — Inference ≠ demonstration.** Genomic inference (category 5) reveals pattern and timing; phenotypic/fitness consequences require separate evidence. A positively selected gene is not a demonstrated adaptation without the phenotype-to-fitness link.

**Rule 6 — Hypothesis ≠ fact.** Active hypotheses (category 8) must be presented as such. The Extended Evolutionary Synthesis is a research program, not an established revision of the synthesis.

**Rule 7 — Contested ≠ resolved.** Contested claims (category 9) must not be presented as settled in one chapter and dismissed in another without acknowledging the contest.

**Rule 8 — Speculation ≠ hypothesis.** Category 10 must not be laundered into category 8 by vague appeals to "some scientists think."

## 4. Tagging Procedure and Audit

Each substantive claim in the corpus carries a primary category tag in its provenance metadata (see Chapter 100 §4). The tagging procedure: (1) identify the claim's evidential basis — what *kind* of support does it have? (2) assign the highest applicable category; (3) note secondary categories if the claim integrates multiple lines; (4) record confidence within the category. QA audits sample claims and verify that the assigned category matches the actual evidence presented. Misclassification — e.g., tagging a comparative correlation as category 7 — triggers revision.

## 5. Worked Tagging Examples

Tagging is easiest to learn through examples. The following illustrate how identical-sounding claims receive different categories depending on their actual evidential basis.

**Example A — "Birds evolved longer beaks during drought."** Category 1. The Grants' measurements on Daphne Major documented beak-depth shifts across the 1977 drought and partial recovery afterward — direct observation of heritable phenotypic change in a wild population over decades. The claim may cite the study, the population, the measured trait, and the timeframe. If the chapter also discusses *why* beak depth affected survival (seed hardness vs. handling efficiency), that mechanistic sub-claim is category 2 if experimentally demonstrated (it was, via feeding trials and selection estimates) or category 4 if inferred from comparative correlations.

**Example B — "The neutral theory predicts that genetic diversity should be lower in species with smaller effective population sizes."** Category 6 as stated — it is a conditional prediction of a model. The *observation* that diversity does correlate with census/effective size across species is category 4 (comparative). The claim "drift explains most molecular divergence" is category 7 only if presented as the accepted synthesis of model + data; presented as a bare prediction it remains category 6.

**Example C — "The end-Cretaceous extinction was caused by an asteroid impact."** Category 3. The claim integrates the iridium anomaly (geochemistry), the Chicxulub crater (geology), shocked quartz and tsunamis (sedimentology), and selectivity patterns (paleontology) — convergent independent lines making alternatives untenable. The *immediate kill mechanism* (impact winter vs. wildfires vs. ocean acidification) is a separate claim, currently category 8–9 depending on which sub-mechanism is asserted.

**Example D — "FOXP2 underwent positive selection in the human lineage."** Category 5 (genomic inference): dN/dS scans and derived-allele analyses indicate selection signatures. The stronger claim "FOXP2 changes caused language evolution" is category 8–9 — the gene's role in language is supported but the magnitude of its contribution to language *origins* is contested, and mouse-model phenotypes do not directly demonstrate human-language causation.

**Example E — "Punctuated equilibrium explains the gaps in the fossil record."** Category 9. The pattern (stasis and abrupt appearance) is documented (categories 1/3/4), but whether it reflects real evolutionary tempo or preservational/ sampling artifact is actively contested between punctuated-equilibrium advocates and gradualism-plus-artifact interpreters.

**Example F — "Life elsewhere in the universe must follow evolutionary principles."** Category 10 as applied to specific claims. The general argument that evolution is a universal consequence of replication-with-variation is a philosophical extrapolation; specific claims about alien biochemistry are speculative until evidence exists.

## 6. Promotion, Demotion, and Edge Cases

**Promotion.** A claim moves to a stronger category when new evidence of a higher class appears: a hypothesis (category 8) confirmed by experiment becomes category 2 for the mechanism and may support a category-3 reconstruction. Promotion is recorded in the claim's provenance history; the corpus does not silently rewrite labels.

**Demotion.** A claim is demoted when its supporting evidence is retracted, superseded, or found flawed — e.g., a classic study failing replication, a fossil reinterpretation, a clock-model revision. Demotion follows the same audit path and may trigger knowledge-graph edge reclassification (Chapter 100 §11).

**Edge cases.** (a) **Textbook consensus with thin primary literature**: some "accepted" claims rest on few studies never independently replicated; tagging them category 7 requires noting the replication status. (b) **Negative evidence**: the absence of expected fossils is itself evidence (category 3/4) but must be distinguished from absence of preservation. (c) **Philosophical claims**: statements about what evolution "means" or whether it has direction are not empirical claims and are tagged HISTORICAL/PHILOSOPHICAL rather than forced into categories 1–10. (d) **Retrodictive vs. predictive models**: a model fitted to known data and then "predicting" that same data is weaker than a model predicting independent observations; the tag notes which case applies. (e) **Meta-analytic claims**: a meta-analysis of experimental studies can support category-2-level confidence for the mechanism while remaining category-4 for generality across taxa.

**Interaction with the knowledge graph.** Category assignments constrain which edge types may carry the claim: category-6 predictions appear only on `predicts` edges; category-4 patterns only on `correlates_with`; categories 1–3 may support `causes` edges; category 8–10 claims appear only on `hypothesized_*` edges. This linkage is enforced by QA (Chapter 103).

## 7. Category Interactions in Practice

The categories rarely operate in isolation; real claims integrate multiple evidence types. Consider the claim "mitochondria evolved from an endosymbiotic α-proteobacterium." Its evidential basis spans: comparative evidence (organelle genomes resemble bacterial genomes — category 4/5); genomic inference (hundreds of nuclear genes of α-proteobacterial origin — category 5); historical reconstruction (the endosymbiotic event is strongly supported by convergent lines — category 3); and accepted explanation (the endosymbiotic theory is textbook consensus — category 7). The claim's *primary* category is 7 for the broad assertion, but specific sub-claims carry their own categories: "mitochondria have their own genomes" is category 1 (directly observed); "the host was an archaeon" is category 3-5 (reconstruction + inference); "endosymbiosis caused eukaryotic complexity" is category 8-9 (hypothesis/contested).

This layered tagging prevents the common error of letting the strength of one line of evidence (e.g., the incontrovertible fact of organelle genomes) launder weaker claims (e.g., the causal role of endosymbiosis in eukaryotic complexity). Each sub-claim is tagged on its own evidential basis; the integration is itself a claim requiring its own evidence.

## 8. Summary

The ten-category evidence system is the corpus's epistemological backbone. It enforces the discipline that makes science trustworthy: distinguishing what we have seen, what we have tested, what we have reconstructed, what we have inferred, what we have modeled, what we have accepted, what we are testing, what is disputed, and what is merely possible. The non-equivalence rules are not pedantry; they are the guardrails that prevent the slow drift of inference into fact that has corrupted public understanding of evolution.
