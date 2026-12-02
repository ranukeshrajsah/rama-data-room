---
domain_id: EV-00-003
title: Evidence and Scientific Reliability System for the Evolutionary Biology Corpus
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-arch
keywords: [evidence classification, scientific reliability, epistemology, evolutionary biology, audit]
evidence_labels: [ESTABLISHED]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/00_CORPUS_ARCHITECTURE/EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md
document_type: document
last_reviewed: 2026-11-25
---

# Evidence and Scientific Reliability System














## Abstract

The corpus classifies every substantive claim into one of ten evidence categories, ranging from directly observed evolutionary change to speculative possibility. This system exists because evolutionary biology is unusual among sciences: its central claims concern events that occurred over timescales inaccessible to direct observation, reconstructed through multiple independent lines of evidence. A single confidence score would collapse important distinctions — a mathematical proof that selection *can* produce adaptation is not the same kind of claim as a field study *observing* selection in action, and neither is equivalent to a fossil-based inference about a specific extinction event. The ten-category system preserves these distinctions, enabling readers to calibrate their trust appropriately and enabling auditors to detect category confusion. This document defines each category, provides examples from evolutionary biology, specifies tagging conventions, and establishes rules preventing the most common errors.

## Keywords

evidence classification; scientific reliability; epistemology; evolutionary biology; audit

## 1. Design Rationale

### 1.1 Why ten categories?

The number ten is not arbitrary. It reflects the actual epistemic landscape of evolutionary biology:

- **Empirical observation** covers claims directly witnessed (Category 1).
- **Experimental demonstration** covers mechanisms tested in controlled settings (Category 2).
- **Historical reconstruction** covers inferences about the past (Categories 3, 7).
- **Comparative and genomic inference** covers pattern-based evidence (Categories 4, 5).
- **Theoretical prediction** covers what models imply (Category 6).
- **Active hypotheses** covers testable but unproven claims (Category 8).
- **Contested interpretations** covers claims with genuine scientific disagreement (Category 9).
- **Speculation** covers possibilities with weak or no current evidence (Category 10).

Fewer categories would force the merger of distinct epistemic types (e.g., "observed" and "experimentally demonstrated"); more would create categories too fine to apply consistently.

### 1.2 What the system is not

The evidence labels are **not** a measure of truth or a ranking of quality. Category 10 (speculative possibility) is not "wrong" — it may be correct — but it carries different epistemic weight than Category 1. The labels are also not permanent: claims move between categories as evidence accumulates. A hypothesis (Category 8) may become a widely accepted explanation (Category 7) or be abandoned entirely.

## 2. The Ten Evidence Categories

### Category 1: Directly Observed Evolutionary Change

**Definition:** Evolutionary change documented in real time, in natural or managed populations, with before-and-after measurements of heritable traits or allele frequencies.

![Logistic population growth P(t)=K/(1+((K−P0)/P0)e^{−rt})](assets/population_growth.png) <!-- asset:evolutionary_biology_full-population_growth.png -->

![Lotka–Volterra predator–prey oscillations](assets/predator_prey.png) <!-- asset:evolutionary_biology_full-predator_prey.png -->

**Examples:**
- Industrial melanism in *Biston betularia* (peppered moth): frequency of melanic morphs tracked pollution levels across decades [ESTABLISHED].
- Darwin's finch beak morphology responding to drought-driven seed availability on Daphne Major [ESTABLISHED].
- Antibiotic resistance frequencies rising in clinical isolates [ESTABLISHED].
- Experimental evolution in *E. coli* (Lenski LTEE): citrate utilization evolved after ~31,500 generations [ESTABLISHED].

**Tagging:** Use when the observation is published, replicated, and the timescale is short enough for direct measurement (typically <100 years for field studies; arbitrary for lab experiments).

**Confidence:** Highest. This is the gold standard for contemporary evolutionary claims.

### Category 2: Experimentally Demonstrated Mechanism

**Definition:** A causal mechanism of evolution tested under controlled conditions, with the manipulation and response both measured.

**Examples:**
- Selection experiments demonstrating heritability of quantitative traits [ESTABLISHED].
- Laboratory demonstration that recombination breaks down linkage disequilibrium [ESTABLISHED].
- Experimental demonstration of frequency-dependent selection maintaining polymorphism [ESTABLISHED].
- Manipulation experiments showing predator-induced phenotypic plasticity is heritable [ESTABLISHED].

**Tagging:** Use when the mechanism is tested in a controlled setting, regardless of whether it has been observed in nature. The label applies to the *mechanism*, not the claim that the mechanism operates in a specific natural population (that would be Category 1 or 8).

**Confidence:** High for the mechanism's existence; medium for its relevance to specific natural systems.

### Category 3: Strongly Supported Historical Reconstruction

**Definition:** A specific historical claim about evolutionary events, supported by multiple independent lines of evidence that converge on a single conclusion.

**Examples:**
- The endosymbiotic origin of mitochondria and chloroplasts [ESTABLISHED].
- The K–Pg extinction at 66 Ma caused by the Chicxulub impactor [ESTABLISHED].
- Human origins in Africa with subsequent dispersals [ESTABLISHED].
- The Cambrian explosion as a real evolutionary event (though its tempo is debated) [ESTABLISHED for occurrence; CONTESTED for tempo].

**Tagging:** Use when the claim is about a specific event or sequence, and the evidence is convergent (fossils + molecules + geology, for example). The label applies to the *event*, not to the mechanisms that produced it.

**Confidence:** High, but lower than Categories 1–2 because historical claims cannot be directly tested.

### Category 4: Comparative Evidence

**Definition:** Evidence from comparing traits, genomes, or behaviors across species, used to infer evolutionary processes or history.

**Examples:**
- Phylogenetic comparative methods showing correlated evolution of traits [ESTABLISHED as method; variable for specific claims].
- Convergent evolution of echolocation in bats and dolphins [ESTABLISHED].
- Comparative genomics revealing gene loss in obligate parasites [ESTABLISHED].
- Biogeographic patterns supporting continental drift and vicariance [ESTABLISHED].

**Tagging:** Use when the primary evidence is cross-species comparison. The label applies to the *inference*, which may be strong or weak depending on the quality of the comparison.

**Confidence:** Medium to high. Comparative evidence is powerful but vulnerable to confounding (e.g., phylogenetic non-independence).

### Category 5: Genomic Inference

**Definition:** Evidence derived from genome sequences, used to infer evolutionary history, population structure, or functional change.

**Examples:**
- Molecular clocks dating the human–chimpanzee split [ESTABLISHED].
- Detection of introgression between Neanderthals and modern humans [ESTABLISHED].
- Identification of positively selected genes via dN/dS analysis [EMERGING — method established, specific claims variable].
- Inference of ancestral population sizes from PSMC/MSMC [EMERGING].

**Tagging:** Use when the primary evidence is genomic data. The label applies to the *inference*; the underlying data quality and method validity are separate concerns.

**Confidence:** Medium to high for well-supported inferences; variable for frontier applications.

### Category 6: Mathematical/Theoretical Prediction

**Definition:** A claim derived from a mathematical model or simulation, showing what *would* happen under specified assumptions.

**Examples:**
- Fisher's fundamental theorem predicting selection increases mean fitness [ESTABLISHED as theory; interpretation contested].
- Coalescent theory predicting expected genetic diversity under neutrality [ESTABLISHED].
- Adaptive dynamics predicting evolutionary branching under frequency-dependent selection [ESTABLISHED as theory].
- Game-theoretic models predicting stable cooperation strategies [ESTABLISHED as theory].

**Tagging:** Use when the claim is a logical consequence of a model. **Critical rule:** a model showing a process is *possible* does not mean the process *occurred*. The label applies to the prediction, not to the historical claim.

**Confidence:** High for the mathematics; zero for the historical application unless corroborated by Categories 1–5 or 7.

### Category 7: Widely Accepted Scientific Explanation

**Definition:** A claim that is the current consensus in the scientific community, supported by convergent evidence from multiple categories, and not seriously challenged by a substantial fraction of experts.

**Examples:**
- Evolution by natural selection as the primary mechanism of adaptation [ESTABLISHED].
- Common descent of all life from a universal common ancestor [ESTABLISHED].
- The Modern Evolutionary Synthesis as the organizing framework [ESTABLISHED].
- The neutral theory's role in molecular evolution [ESTABLISHED as part of the framework; relative importance debated].

**Tagging:** Use when the claim represents the current scientific consensus. This is the default label for well-established textbook material.

**Confidence:** Very high. This is the corpus's "settled science" category.

### Category 8: Active Research Hypothesis

**Definition:** A testable claim that is currently being investigated, has some supporting evidence, but has not yet reached consensus.

**Examples:**
- The extended evolutionary synthesis as a replacement for the Modern Synthesis [HYPOTHESIS — active debate].
- Niche construction as a significant evolutionary force [HYPOTHESIS].
- Transgenerational epigenetic inheritance as an evolutionary mechanism [HYPOTHESIS — evidence accumulating].
- Punctuated equilibrium as the dominant tempo of speciation [CONTESTED — see Category 9].

**Tagging:** Use when the claim is testable, has some evidence, but is not yet consensus. The label applies to the *current status*; the claim may be promoted or demoted as evidence accumulates.

**Confidence:** Low to medium. The hypothesis may be correct, partially correct, or wrong.

### Category 9: Contested Interpretation

**Definition:** A claim for which there is genuine, ongoing scientific disagreement among experts, with credible evidence on multiple sides.

**Examples:**
- The relative importance of drift vs. selection in molecular evolution [CONTESTED].
- Whether group selection is a useful concept or a reification [CONTESTED].
- The tempo and mode of the Cambrian explosion [CONTESTED].
- The Extended Evolutionary Synthesis's relationship to the Modern Synthesis [CONTESTED].
- The species problem: whether species are real or useful constructs [CONTESTED].

**Tagging:** Use when the disagreement is substantive and unresolved. The label applies to the *interpretation*, not to the underlying data (which may be Category 4 or 5).

**Confidence:** Variable. The claim may be correct, partially correct, or wrong; the disagreement itself is the established fact.

### Category 10: Speculative Possibility

**Definition:** A claim with weak, indirect, or no current evidence, but which cannot be ruled out and may become testable in the future.

**Examples:**
- Life originating on Mars and seeding Earth (panspermia) [SPECULATIVE — possible but unevidenced].
- Consciousness as an evolutionary adaptation [SPECULATIVE — no consensus on definition or evidence].
- The existence of a universal "law" of complexity increase in evolution [SPECULATIVE].
- Extraterrestrial life evolving by mechanisms analogous to Earth's [SPECULATIVE].

**Tagging:** Use when the claim is logically possible but lacks empirical support. The label applies to the *current evidential status*, not to the claim's ultimate truth.

**Confidence:** Very low. The claim may be correct, partially correct, or wrong.

## 3. Tagging Rules

### 3.1 Primary label assignment

Every substantive claim receives **exactly one** primary evidence label. The label reflects the *strongest* category that applies. For example:

- "The peppered moth changed color in response to pollution" → Category 1 (observed).
- "Selection can produce adaptation" → Category 2 (demonstrated) or 6 (predicted), depending on context.
- "The K–Pg extinction killed the dinosaurs" → Category 3 (historical reconstruction).
- "Convergent evolution is common" → Category 4 (comparative).
- "Gene X was under positive selection in humans" → Category 5 (genomic inference).
- "The neutral theory predicts molecular clock regularity" → Category 6 (theoretical).
- "Natural selection is the primary mechanism of adaptation" → Category 7 (consensus).
- "Niche construction significantly shapes evolution" → Category 8 (hypothesis).
- "Group selection is a useful level of analysis" → Category 9 (contested).
- "Consciousness evolved as an adaptation" → Category 10 (speculative).

### 3.2 Secondary labels

A claim may receive a secondary label when it has multiple aspects. For example:

- "The endosymbiotic theory explains the origin of mitochondria" → Primary: Category 3 (historical reconstruction); Secondary: Category 6 (theoretical prediction, since the theory was originally a hypothesis).

Secondary labels appear in parentheses after the primary label: `[ESTABLISHED; HYPOTHESIS]`.

### 3.3 Category-confusion prevention

The following rules prevent the most common errors:

**Rule 1: Model ≠ history.** A mathematical model showing that a process is *possible* does not establish that the process *occurred*. Category 6 claims require Categories 1–5 or 7 for historical application.

**Rule 2: Consensus ≠ proof.** Category 7 (widely accepted) is not the same as Category 1 (observed). Consensus can be wrong, though it is rare in mature sciences.

**Rule 3: Hypothesis ≠ fact.** Category 8 claims are not established facts. They should be presented with appropriate hedging ("may," "could," "is hypothesized to").

**Rule 4: Contested ≠ false.** Category 9 claims are not automatically wrong. They represent genuine scientific disagreement. The corpus presents both sides fairly.

**Rule 5: Speculative ≠ pseudoscience.** Category 10 claims are not necessarily wrong or unscientific. They are simply unevidenced. The label is a statement about *current evidence*, not about *intrinsic validity*.

**Rule 6: Comparative ≠ experimental.** Category 4 (comparative) and Category 2 (experimental) are distinct. Comparative evidence is correlational; experimental evidence is causal. The corpus does not conflate them.

**Rule 7: Genomic ≠ direct.** Category 5 (genomic inference) is indirect evidence. It is powerful but requires interpretation. The corpus does not present genomic inferences as if they were direct observations.

## 4. Audit Guidance

### 4.1 When to audit

- Before publication of any chapter.
- When a chapter is updated (even minor revisions).
- When a claim is challenged by a reviewer or reader.
- Periodically (e.g., annually) for high-traffic chapters.

### 4.2 What to audit

1. **Label accuracy:** Does the label match the evidence category?
2. **Category confusion:** Are there instances where a model is presented as history, or a hypothesis as fact?
3. **Consistency:** Are the same claims labeled consistently across chapters?
4. **Currency:** Have any claims been superseded by new evidence since the chapter was written?
5. **Completeness:** Are there unlabeled claims that should be labeled?

### 4.3 Audit procedure

1. **Extract all claims:** Identify every substantive claim in the chapter.
2. **Classify each claim:** Assign the appropriate evidence category.
3. **Check for confusion:** Apply the seven rules in Section 3.3.
4. **Verify consistency:** Cross-reference with the knowledge graph (Chapter 100) to ensure the claim is labeled consistently elsewhere.
5. **Document findings:** Record any discrepancies in the chapter's metadata or in a separate audit report.

### 4.4 Escalation

If an audit reveals a systematic category-confusion problem (e.g., a chapter consistently presents hypotheses as facts), the chapter is flagged for major revision. If the problem is isolated (e.g., a single mislabeled claim), it is corrected in the next revision.

## 5. Examples of Proper and Improper Labeling

### Example 1: Proper labeling

**Claim:** "The peppered moth's melanic morph increased in frequency during the Industrial Revolution."
**Label:** `[ESTABLISHED — Category 1: directly observed]`
**Justification:** Multiple field studies documented the frequency change over decades.

### Example 2: Improper labeling

**Claim:** "The peppered moth's melanic morph increased in frequency during the Industrial Revolution."
**Label:** `[ESTABLISHED — Category 6: mathematical prediction]`
**Problem:** Category confusion. The claim is based on observation, not on a model prediction. The label should be Category 1.

### Example 3: Proper labeling

**Claim:** "A mathematical model shows that frequency-dependent selection can maintain polymorphism."
**Label:** `[ESTABLISHED — Category 6: mathematical prediction]`
**Justification:** The claim is about what the model predicts, not about whether the mechanism operates in nature.

### Example 4: Improper labeling

**Claim:** "Frequency-dependent selection maintains polymorphism in natural populations."
**Label:** `[ESTABLISHED — Category 6: mathematical prediction]`
**Problem:** The claim is about natural populations, but the label is Category 6 (theory). The label should be Category 1 (if observed) or Category 8 (if hypothesized) depending on the evidence.

## 6. Integration with Other Systems

### 6.1 Frontmatter `evidence_labels`

The YAML frontmatter field `evidence_labels` lists the categories used *throughout* the file. It does not label individual claims; it signals to readers which categories appear in the chapter. For example, a chapter on neutral theory might have `evidence_labels: [ESTABLISHED, CONTESTED]` because it presents both the consensus and the controversy.

### 6.2 Knowledge graph edges

Every edge in the knowledge graph (Chapter 100) carries an evidence label indicating the strength of the relationship. For example, the edge "mutation → variation" is labeled `[ESTABLISHED]` because it is a well-established causal mechanism.

### 6.3 Encyclopedia entries

Encyclopedia entries (Chapters 91–99) use the same evidence-labeling system as main chapters. Because entries are shorter, they may use fewer labels, but the categories are the same.

## 7. Limitations and Future Directions

### 7.1 Limitations

- The system relies on author judgment; different authors may classify borderline cases differently.
- The categories are not perfectly discrete; some claims straddle boundaries.
- The system does not capture *degree* of support within a category (e.g., a Category 3 claim with overwhelming evidence vs. a Category 3 claim with moderate evidence).

### 7.2 Future directions

- **Quantitative confidence scores:** Add optional confidence scores within categories (e.g., "Category 3, high confidence" vs. "Category 3, moderate confidence").
- **Automated checking:** Use NLP to flag potential category-confusion patterns (e.g., "model shows" followed by "therefore X occurred").
- **Crowdsourced audit:** Allow readers to flag mislabeled claims for review.

## 8. Detailed Category Profiles

### 8.1 Category 1: Directly Observed Evolutionary Change — Extended Discussion

Directly observed evolutionary change is the strongest form of evidence because it eliminates the need for inference about the past. The corpus treats this category as the gold standard for contemporary claims. However, several caveats apply:

- **Timescale limitation:** Direct observation is limited to changes occurring within the human observational window (typically decades to centuries). Deep-time events must rely on Categories 3–5.
- **Population specificity:** An observation in one population does not necessarily generalize to all populations of the same species, let alone to other species.
- **Mechanism vs. pattern:** Observing that a trait changed does not automatically reveal the mechanism (selection, drift, gene flow). The mechanism must be established separately (Category 2 or 6).
- **Replicability:** Single observations, no matter how striking, are weaker than replicated observations across multiple populations or time periods.

**Examples of strong Category 1 evidence:**
- The Grants' four-decade study of Darwin's finches on Daphne Major, documenting beak morphology changes in response to drought [ESTABLISHED].
- The industrial melanism studies in *Biston betularia*, tracking melanic morph frequency across pollution gradients [ESTABLISHED].
- Lenski's LTEE, documenting *E. coli* evolution over >70,000 generations [ESTABLISHED].
- Studies of antibiotic resistance in clinical isolates, documenting resistance gene frequencies rising under antibiotic selection [ESTABLISHED].

### 8.2 Category 2: Experimentally Demonstrated Mechanism — Extended Discussion

Experimental demonstration establishes causation by manipulating one variable and measuring the response. This is the strongest form of evidence for *mechanisms*, though not for *historical events*. Key considerations:

- **Ecological validity:** Laboratory experiments may not capture the complexity of natural environments. A mechanism demonstrated in the lab may operate differently (or not at all) in nature.
- **Scale:** Experiments are typically conducted at small scales (single populations, short timescales). Extrapolation to macroevolutionary timescales requires additional evidence.
- **Model organisms:** Much experimental evidence comes from model organisms (e.g., *Drosophila*, *E. coli*, *Arabidopsis*). The degree to which results generalize to other organisms is an open question.

**Examples of strong Category 2 evidence:**
- Selection experiments demonstrating heritability of quantitative traits in *Drosophila* and other organisms [ESTABLISHED].
- Experimental demonstrations of frequency-dependent selection maintaining polymorphism [ESTABLISHED].
- Manipulation experiments showing that predator-induced phenotypic plasticity is heritable [ESTABLISHED].
- Laboratory evolution experiments demonstrating the evolution of antibiotic resistance [ESTABLISHED].

### 8.3 Category 3: Strongly Supported Historical Reconstruction — Extended Discussion

Historical reconstruction involves inferring past events from present-day evidence (fossils, molecules, geology). This is inherently more uncertain than direct observation or experiment, but it can achieve high confidence when multiple independent lines of evidence converge.

**Key considerations:**
- **Convergence:** The strongest historical claims are supported by multiple independent lines of evidence (e.g., fossils + molecules + geology for the K–Pg extinction).
- **Falsifiability:** Historical claims should be testable — they should make predictions that could, in principle, be disproven by new evidence.
- **Parsimony:** When multiple explanations are possible, the simplest explanation consistent with the evidence is preferred (Occam's razor), though this is a heuristic, not a law.

**Examples of strong Category 3 evidence:**
- The endosymbiotic origin of mitochondria and chloroplasts, supported by genomic, biochemical, and fossil evidence [ESTABLISHED].
- The K–Pg extinction at 66 Ma, supported by the Chicxulub impact crater, iridium anomaly, and fossil record [ESTABLISHED].
- Human origins in Africa, supported by fossil, genetic, and archaeological evidence [ESTABLISHED].
- The colonization of land by plants and animals, supported by fossil and molecular evidence [ESTABLISHED].

### 8.4 Category 4: Comparative Evidence — Extended Discussion

Comparative evidence involves comparing traits, genomes, or behaviors across species to infer evolutionary processes or history. This is powerful but vulnerable to confounding.

**Key considerations:**
- **Phylogenetic non-independence:** Species are not independent data points; they share evolutionary history. Comparative methods must account for this (e.g., phylogenetic independent contrasts).
- **Correlation vs. causation:** Comparative evidence is correlational. A correlation between trait A and trait B across species does not establish that A causes B.
- **Convergence vs. homology:** Similar traits may arise independently (convergence) or be inherited from a common ancestor (homology). Distinguishing these requires phylogenetic analysis.

**Examples of strong Category 4 evidence:**
- Phylogenetic comparative methods showing correlated evolution of traits (e.g., body size and metabolic rate) [ESTABLISHED as method; variable for specific claims].
- Convergent evolution of echolocation in bats and dolphins, supported by independent origins [ESTABLISHED].
- Comparative genomics revealing gene loss in obligate parasites [ESTABLISHED].
- Biogeographic patterns supporting continental drift and vicariance [ESTABLISHED].

### 8.5 Category 5: Genomic Inference — Extended Discussion

Genomic inference involves deriving evolutionary conclusions from genome sequences. This is a rapidly growing field with increasing power, but also increasing complexity.

**Key considerations:**
- **Method dependence:** Different methods (e.g., dN/dS, PSMC, MSMC) make different assumptions and can yield different results.
- **Interpretation:** Genomic data must be interpreted in light of evolutionary theory; raw sequences do not speak for themselves.
- **Contamination and artifacts:** Ancient DNA and low-coverage genomes are prone to contamination and artifacts that can mimic evolutionary signals.

**Examples of strong Category 5 evidence:**
- Molecular clocks dating the human–chimpanzee split [ESTABLISHED].
- Detection of introgression between Neanderthals and modern humans [ESTABLISHED].
- Identification of positively selected genes via dN/dS analysis [EMERGING — method established, specific claims variable].
- Inference of ancestral population sizes from PSMC/MSMC [EMERGING].

### 8.6 Category 6: Mathematical/Theoretical Prediction — Extended Discussion

Mathematical and theoretical predictions are logical consequences of models. They are the strongest form of evidence for *what is possible*, but they say nothing about *what actually happened* without empirical corroboration.

**Key considerations:**
- **Assumptions:** Models make assumptions that may or may not hold in nature. The robustness of predictions to assumption violations is a key concern.
- **Scope:** Models are typically simplified representations of reality. Their predictions may not generalize beyond the modeled system.
- **Testability:** The best theoretical predictions are those that can be tested empirically. A prediction that cannot be tested is of limited scientific value.

**Examples of strong Category 6 evidence:**
- Fisher's fundamental theorem predicting selection increases mean fitness [ESTABLISHED as theory; interpretation contested].
- Coalescent theory predicting expected genetic diversity under neutrality [ESTABLISHED].
- Adaptive dynamics predicting evolutionary branching under frequency-dependent selection [ESTABLISHED as theory].
- Game-theoretic models predicting stable cooperation strategies [ESTABLISHED as theory].

### 8.7 Category 7: Widely Accepted Scientific Explanation — Extended Discussion

Widely accepted explanations represent the current scientific consensus. They are supported by convergent evidence from multiple categories and are not seriously challenged by a substantial fraction of experts.

**Key considerations:**
- **Consensus is not proof:** Consensus can be wrong, though it is rare in mature sciences. The history of science is littered with once-consensus views that were later overturned.
- **Scope of consensus:** Consensus may exist at different levels — a broad consensus that "evolution occurs" does not imply consensus on the details of "how evolution occurs."
- **Temporal stability:** Consensus can change as new evidence accumulates. A claim that is Category 7 today may be Category 8 or 9 tomorrow.

**Examples of strong Category 7 evidence:**
- Evolution by natural selection as the primary mechanism of adaptation [ESTABLISHED].
- Common descent of all life from a universal common ancestor [ESTABLISHED].
- The Modern Evolutionary Synthesis as the organizing framework [ESTABLISHED].
- The neutral theory's role in molecular evolution [ESTABLISHED as part of the framework; relative importance debated].

### 8.8 Category 8: Active Research Hypothesis — Extended Discussion

Active hypotheses are testable claims that are currently being investigated. They have some supporting evidence but have not yet reached consensus.

**Key considerations:**
- **Testability:** A hypothesis must make predictions that can, in principle, be tested. Untestable hypotheses are not scientific.
- **Evidence base:** Hypotheses may have weak or strong supporting evidence; the label does not distinguish between these.
- **Falsifiability:** The best hypotheses are those that could be proven wrong by new evidence. A hypothesis that cannot be falsified is of limited scientific value.

**Examples of strong Category 8 evidence:**
- The extended evolutionary synthesis as a replacement for the Modern Synthesis [HYPOTHESIS — active debate].
- Niche construction as a significant evolutionary force [HYPOTHESIS].
- Transgenerational epigenetic inheritance as an evolutionary mechanism [HYPOTHESIS — evidence accumulating].
- Punctuated equilibrium as the dominant tempo of speciation [CONTESTED — see Category 9].

### 8.9 Category 9: Contested Interpretation — Extended Discussion

Contested interpretations represent genuine scientific disagreement. They are not simply "uncertain" — they involve credible experts on multiple sides with evidence to support their positions.

**Key considerations:**
- **Genuine disagreement:** The disagreement must be substantive, not merely a matter of emphasis or terminology.
- **Evidence on multiple sides:** Both sides must have credible evidence; if one side has overwhelming evidence, the claim is not truly contested.
- **Resolution potential:** Contested claims should be resolvable in principle, though the resolution may take decades.

**Examples of strong Category 9 evidence:**
- The relative importance of drift vs. selection in molecular evolution [CONTESTED].
- Whether group selection is a useful concept or a reification [CONTESTED].
- The tempo and mode of the Cambrian explosion [CONTESTED].
- The Extended Evolutionary Synthesis's relationship to the Modern Synthesis [CONTESTED].
- The species problem: whether species are real or useful constructs [CONTESTED].

### 8.10 Category 10: Speculative Possibility — Extended Discussion

Speculative possibilities have weak, indirect, or no current evidence, but cannot be ruled out and may become testable in the future.

**Key considerations:**
- **Not pseudoscience:** Speculative claims are not necessarily wrong or unscientific. They are simply unevidenced.
- **Future testability:** The best speculative claims are those that may become testable with future technology or evidence.
- **Intellectual honesty:** The corpus presents speculative claims with appropriate hedging and does not present them as established facts.

**Examples of strong Category 10 evidence:**
- Life originating on Mars and seeding Earth (panspermia) [SPECULATIVE — possible but unevidenced].
- Consciousness as an evolutionary adaptation [SPECULATIVE — no consensus on definition or evidence].
- The existence of a universal "law" of complexity increase in evolution [SPECULATIVE].
- Extraterrestrial life evolving by mechanisms analogous to Earth's [SPECULATIVE].

## 9. Conclusion

The ten-category evidence system is the corpus's primary defense against epistemic inflation — the tendency to present speculation as fact, or theory as history. By preserving the *kind* of support for each claim, it enables readers to calibrate their trust appropriately and enables the corpus to maintain scientific rigor across a discipline that spans observation, experiment, theory, and inference. The system is not perfect, but it is explicit, auditable, and improvable.
