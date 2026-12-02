---
domain_id: EV-XVII-073
title: Phylogenetics and Tree Reconstruction
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-metha
keywords: [phylogenetics, cladistics, parsimony, maximum likelihood, Bayesian inference, species tree]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/18_EVOLUTIONARY_METHODS_AND_RESEARCH_TECHNIQUES/73_phylogenetics_and_tree_reconstruction.md
document_type: document
last_reviewed: 2026-11-25
---
# Phylogenetics and Tree Reconstruction






## Abstract

Phylogenetics reconstructs the branching history of lineages from shared derived characters and molecular sequences. A phylogeny is not merely a diagram of relatedness; it is a hypothesis about ancestor–descendant relationships, evolutionary transformations, and the distribution of characters across clades. Modern reconstruction combines explicit character coding, substitution or transition models, optimization or Bayesian sampling, and uncertainty quantification. Classical methods include distance-based clustering, maximum parsimony, maximum likelihood, and Bayesian inference, while newer approaches address incomplete lineage sorting, hybridization, horizontal gene transfer, and discordance among gene trees. This chapter reviews the logical foundations of cladistics, character coding and homology assessment, molecular versus morphological evidence, algorithmic differences among tree-building methods, the interpretation of support values, reticulate phylogenies, coalescent-based species-tree methods, and the practical software landscape. Reliable phylogenetic inference requires more than selecting the most popular method: it demands appropriate data, defensible models, replication of analytical choices, transparent reporting of uncertainty, and biological interpretation that distinguishes topology, branch lengths, support, and process assumptions.

## Keywords

phylogenetic inference; cladistics; character coding; maximum likelihood; Bayesian phylogenetics; coalescent species trees

## 1. Fundamentals of phylogenetic inference

### 1.1 What a phylogenetic tree represents

A rooted phylogenetic tree represents a bifurcating or multifurcating history of lineages. Internal nodes are ancestral populations or species; branches represent descent with modification; terminal taxa are sampled tips. An unrooted tree specifies relationships but not direction; rooting imposes an outgroup or model of ancestor–descendant order. In molecular phylogenetics, branch lengths often represent expected substitutions per site, though ultrametric trees may represent time and non-ultrametric trees may represent sampled populations or fossils at different times.

The central problem is inference under uncertainty. Observed sequences or morphological characters are the data; the true tree is unknown; evolutionary processes generate expected patterns. A method must therefore specify how characters change over branches and how likely observed data are under candidate trees. Parsimony minimizes the number of changes, distance methods minimize a summary of pairwise differences, likelihood methods maximize the probability of data given a model, and Bayesian methods estimate posterior probabilities of trees and parameters given priors and data.

### 1.2 Homology, synapomorphy, and shared ancestry

Phylogenetic analysis depends on recognizing characters inherited from common ancestors. Homologous characters are historically continuous traits descended from a common ancestral form; analogous similarities arise independently through convergence or similar function. Shared derived characters, or synapomorphies, define clades. Symplesiomorphies—ancestral states retained in multiple descendants—are phylogenetically less informative and can mislead if treated as evidence of close relationship.

Homology assessment is therefore prior to tree building. In morphology, it requires comparing structure, development, and position, not just superficial similarity. In molecules, homology is usually operationalized through orthology: genes related by speciation rather than duplication. Sequence similarity alone can confuse orthologs and paralogs. Alignments must also be homology hypotheses: every aligned column implicitly asserts that residues descend from a common ancestral position.

### 1.3 Characters, states, and information content

A character is a heritable attribute that can vary among taxa; a state is one possible condition. Characters differ in informativeness. A character constant across all taxa contains no phylogenetic signal; a character with a unique state in every taxon may be uninformative or noisy. Parsimony-informative characters have at least two states, each appearing in at least two taxa. In molecular data, substitutions at conserved sites are rare but often reliable; rapidly evolving sites may be saturated, meaning multiple substitutions have erased historical signal.

The amount of signal also depends on taxon sampling and distribution. Characters supporting one clade may conflict with characters supporting another due to incomplete lineage sorting, hybridization, model violation, or genuine reticulation. No method can recover history that the data do not contain, and strongly supported but incorrect trees can arise when systematic bias dominates.

## 2. Cladistics and parsimony

### 2.1 The cladistic program

Cladistics, developed in its modern form by Hennig and later formalized by Sneath and Sokal, Eldredge and Cracraft, and others, seeks nested sets of taxa defined by shared derived characters. A monophyletic group, or clade, includes an ancestor and all its descendants. Paraphyletic groups exclude some descendants; polyphyletic groups combine lineages from separate ancestors. Cladistic methods prefer trees that minimize ad hoc assumptions about homoplasy—the independent evolution of similar states.

Maximum parsimony is the most direct implementation: find the tree requiring the fewest evolutionary changes. For each candidate tree, character states are optimized at internal nodes using Fitch or Sankoff algorithms for unordered or weighted characters, and total tree length is summed across characters. Trees with equal minimal length are tied; strict or majority-rule consensus can summarize them.

### 2.2 Strengths and weaknesses of parsimony

Parsimony is intuitive, model-light, and effective when changes are rare and homoplasy limited. It can use morphological and molecular data and is computationally attractive for small matrices. Its weaknesses are substantial. Parsimony can be inconsistent under certain conditions, particularly when long branches evolve rapidly and independently, because multiple substitutions are undercounted (the long-branch attraction problem). It does not use branch lengths or explicit substitution probabilities, so it cannot distinguish a single fast change from several slow changes. It also treats all characters as equally costly unless weights are supplied.

For molecular data, maximum parsimony was historically important but has largely been superseded by likelihood and Bayesian methods. It remains useful for morphology, especially when evolutionary models are uncertain, but it should be complemented by model-based sensitivity analyses.

## 3. Character coding

### 3.1 Morphological character coding

Morphological characters may be unordered, ordered, or continuous. Unordered multistate characters allow any transition among states; ordered characters assume a directional sequence; continuous traits can be discretized or analyzed with threshold models. Coding choices affect inferred topology and support. Continuous measurements can be coded as ordered states, but arbitrary binning can create artificial gaps. Binary presence/absence characters are simple but can conflate absence due to loss with absence due to non-evolution.

Serial characters—such as vertebral counts, tooth positions, or floral whorls—require care because states are not exchangeable. Developmental dependencies mean that one character may be impossible without another; treating them as independent inflates support. Researchers should document character definitions, state boundaries, polymorphisms, missing data, and coding rationale. Fossil taxa often have many missing entries because soft tissues or fragile structures do not preserve; missing data are not the same as observed absence.

### 3.2 Molecular character coding

Nucleotide data are naturally four-state characters. Codon models can partition by codon position or use nucleotide models with rate heterogeneity. Amino-acid data reduce saturation but discard synonymous variation and can obscure recent divergence. Insertions and deletions may be coded as binary presence/absence or ignored when alignment ambiguity is high. Gene trees are often concatenated into supermatrices, but concatenation assumes all loci share the same topology; alternatively, coalescent methods model discordance.

Partitioning matters. Different genes, codon positions, or structural regions evolve under different rates and substitution patterns. Overpartitioning can overfit; underpartitioning can average incompatible processes. Model selection tools such as PartitionFinder, ModelFinder, or jModelTest-style criteria can help, but partition schemes should be biologically interpretable.

### 3.3 Homology assessment in practice

For morphology, homology assessment combines topological correspondence, developmental origin, and phylogenetic context. For molecules, orthology is inferred using reciprocal best hits, gene-family trees, synteny, and phylogenetic reconciliation. Paralogy can be informative for macroevolution but requires explicit duplication-loss models. Alignment quality should be inspected manually or semi-automatically, especially for rapidly evolving regions, repetitive elements, and structural rearrangements.

## 4. Morphological versus molecular phylogenetics

Morphological phylogenetics is indispensable for fossils, where molecular data are often unavailable, and for testing whether molecular topologies predict anatomy. Morphological characters can be numerous but are often subjective, dependent on preservation, and difficult to standardize across distant taxa. Molecular phylogenetics offers dense, repeatable characters but is limited to relatively recent divergence or preserved biomolecules, and it can be confounded by saturation, rate heterogeneity, and incomplete lineage sorting.

Total-evidence or combined-evidence analyses integrate morphology and molecules under a shared tree, often using Bayesian or likelihood frameworks. Such analyses can place fossils more accurately than morphology alone because molecular data stabilize backbone relationships while morphology constrains extinct lineages. Disagreement between morphology and molecules is not automatically error; it can reflect convergence, developmental plasticity, or genuine conflict among data partitions.

Molecular dating requires fossils or biogeographic priors; morphology alone cannot usually provide precise times without a clock. Morphological trees can still estimate relative branching order, character evolution, and macroevolutionary rates if branch lengths are interpreted cautiously.

## 5. Distance-based methods

### 5.1 Pairwise distances and clustering

Distance methods first reduce sequence data to a matrix of pairwise evolutionary distances, then cluster taxa. Common distances include p-distance (proportion of differing sites), Jukes–Cantor or Kimura corrections for multiple hits, and log-det distances for more complex models. Distance methods are fast and intuitive but discard information by summarizing each pair independently. They generally do not model rate heterogeneity among lineages as flexibly as likelihood methods.

### 5.2 UPGMA

UPGMA, unweighted pair group method with arithmetic mean, assumes ultrametric evolution: all tips are equidistant from the root because rates are equal across lineages. It iteratively joins the closest clusters and averages distances. UPGMA is simple and fast but sensitive to rate variation; if molecular clocks are violated, it can produce incorrect topology. It is now mostly historical or used for quick exploratory clustering.

### 5.3 Neighbor-joining

Neighbor-joining improves on UPGMA by allowing unequal branch lengths and does not require an ultrametric tree. At each step it selects the pair of nodes whose joining minimizes a corrected distance criterion that accounts for distances to all other nodes. The result is an unrooted additive tree if distances are additive. Neighbor-joining is still widely used for quick trees and as a starting point for likelihood or Bayesian searches. It can be inconsistent under some conditions but performs well when distances approximate a tree metric.

Minimum evolution and least-squares distance methods refine branch lengths after topology selection. However, distance methods cannot easily accommodate gaps, heterotachy, or complex models, and they provide less natural measures of uncertainty than likelihood-based methods.

## 6. Maximum likelihood phylogenetics

### 6.1 Likelihood principle

Maximum likelihood selects the tree and model parameters that maximize the probability of observing the character data. For a fixed tree, the likelihood is computed with pruning algorithms that sum over possible ancestral states at internal nodes. For nucleotide data, substitution models describe instantaneous rates of change between states; for amino acids, empirical matrices such as JTT or LG describe exchangeability; for morphology, custom transition models can be specified.

The likelihood of a tree depends on topology, branch lengths, substitution model, and partitioning. Because the number of possible trees grows factorially with taxa, exhaustive search is impossible for large datasets. Programs use heuristic search: stepwise addition, nearest-neighbor interchange, subtree pruning and regrafting, tree bisection and reconnection, and stochastic perturbations. The search should be replicated from random or different starting trees because likelihood surfaces are rugged.

### 6.2 Models and parameters

Common nucleotide models include Jukes–Cantor, Kimura two-parameter, HKY, GTR, and variants with gamma-distributed rate heterogeneity, invariant sites, and empirical base frequencies. Codon models account for transition/transversion bias and selection at synonymous versus nonsynonymous sites. Morphological models may include Mk, Mk+Γ, and ordered variants. Model misspecification can produce strongly supported but wrong trees; model selection and partitioning are therefore important.

Branch lengths are typically optimized numerically. Confidence in a tree can be assessed by bootstrap resampling, likelihood-ratio tests for constrained topologies, and information criteria for model comparison. However, bootstrap proportions measure sampling stability under resampled data, not the probability that the tree is true.

## 7. Bayesian phylogenetics

### 7.1 Posterior inference and MCMC

Bayesian phylogenetics estimates the posterior probability of trees and parameters:

P(tree, parameters | data) ∝ P(data | tree, parameters) × P(tree, parameters).

Because the parameter space is enormous, posterior distributions are sampled with Markov chain Monte Carlo. In MrBayes, BEAST, RevBayes, or PhyloBayes-style frameworks, the chain proposes changes to topology, branch lengths, substitution parameters, clock models, and priors, then accepts or rejects them according to the Metropolis–Hastings ratio. After burn-in, samples approximate the posterior.

### 7.2 Priors

Priors include distributions on tree topology (often uniform or birth-death), branch lengths (often exponential), substitution rates, base frequencies, clock rates, and calibration dates. Priors can be informative when justified, such as fossil calibrations, but they can also dominate when data are weak. Sensitivity analyses should compare prior choices and report prior-to-posterior shifts.

### 7.3 Posterior probabilities and interpretation

Posterior probabilities are not bootstrap values. A node with 0.95 posterior probability has a 95% posterior probability of being present under the model and prior, but this assumes the model is correct and priors are reasonable. Posterior probabilities can be overconfident when the model is misspecified or when data are sparse. They should be interpreted alongside convergence diagnostics, effective sample sizes, prior sensitivity, and agreement with independent analyses.

## 8. Tree-search algorithms and software landscape

### 8.1 Search strategies

Tree space is discrete and vast. Exact algorithms such as branch-and-bound are feasible only for small datasets. Heuristic algorithms dominate: stepwise addition builds trees by adding taxa sequentially; nearest-neighbor interchange swaps adjacent subtrees; subtree pruning and regrafting removes a subtree and reattaches it elsewhere; tree bisection and reconnection cuts and rejoins branches; stochastic methods such as simulated annealing or genetic algorithms explore broad regions. Independent runs should be compared because local optima are common.

For Bayesian analyses, MCMC efficiency depends on proposal distributions, parameterization, and model complexity. Poor mixing can make posterior summaries unreliable even after long runs. Diagnostics include effective sample size, trace plots, split frequencies, and comparison across independent chains.

### 8.2 Major software families

The software landscape includes maximum-likelihood programs such as RAxML, IQ-TREE, PhyML, and FastTree; Bayesian programs such as MrBayes, BEAST2, RevBayes, and BEAST; parsimony tools such as PAUP* and TNT historically; distance tools embedded in many pipelines; and coalescent or species-tree tools such as ASTRAL, *BEAST, STAR, and MP-EST. Model-selection and partitioning tools such as PartitionFinder and ModelFinder complement them.

No single program is universally best. IQ-TREE and RAxML are common for large ML analyses; MrBayes and BEAST2 are standard for Bayesian inference; BEAST2 extends clocks and demography; ASTRAL and related methods summarize gene-tree discordance. Software choice should follow the question: topology, divergence times, ancestral states, rate variation, or species-tree inference.

## 9. Phylogenetic uncertainty

### 9.1 Bootstrap support

Nonparametric bootstrap resampling creates replicate datasets by sampling characters with replacement, rebuilds trees for each replicate, and calculates the proportion of replicates containing each clade. High bootstrap values indicate stability under resampling, but they are not probabilities of truth and can be low even for correct clades when data are limited. Bootstrap should not be interpreted as Bayesian posterior probability.

Parametric bootstrap simulates data under a fitted model and tests whether observed fit or support is unusual. It is computationally expensive but useful for assessing model adequacy and potential bias.

### 9.2 Bayesian posterior probabilities

Posterior probabilities incorporate prior and model assumptions. They can be high even when bootstrap is low or vice versa because they answer different questions. A clade with high posterior probability but low bootstrap may indicate a strong but model-dependent signal; low posterior probability with high bootstrap may indicate prior or model conflict. Reporting both can reveal sensitivity.

### 9.3 Topological uncertainty in downstream analyses

Comparative methods, ancestral reconstruction, diversification analyses, and biogeographic inference should propagate tree uncertainty. A single consensus or maximum-likelihood tree can overstate precision. Tree sets can be sampled from bootstrap or posterior distributions and used to compute distributions of trait estimates, divergence times, or ancestral states. If conclusions are robust across trees, uncertainty is low; if they change, the analysis should report the dependence.

## 10. Reticulate evolution and phylogenetic networks

### 10.1 When trees are insufficient

Bifurcating trees assume speciation without subsequent gene flow. Hybridization, horizontal gene transfer, introgression, and recombination violate this assumption. In animals, hybridization and introgression are common; in microbes, horizontal transfer dominates; in plants, allopolyploidy and hybrid speciation are widespread. A tree can still summarize majority history, but it may hide conflicting signals or imply false relationships.

### 10.2 Phylogenetic networks

Phylogenetic networks allow reticulation: nodes with more than two parents or edges representing hybridization or transfer. Methods include split networks such as Neighbor-Net for distance data, consensus networks for conflicting trees, and explicit network models such as those implemented in SplitsTree, PhyloNet, and related software. Network methods can visualize conflict but do not always provide a unique evolutionary history.

Explicit models can estimate hybridization events, inheritance probabilities, and branch lengths. They require more parameters and stronger assumptions than trees, and identifiability can be limited when data are sparse. Nevertheless, ignoring reticulation can bias species-tree and comparative inferences.

## 11. Species-tree reconstruction and the coalescent

### 11.1 Gene-tree discordance

Different genes can have different histories because of incomplete lineage sorting, hybridization, or different selective histories. A species tree represents the history of populations or species, while gene trees represent ancestral genealogies of individual loci. Under the multispecies coalescent, gene lineages coalesce within ancestral populations; rapid speciation can leave gene lineages unsorted, producing gene trees that differ from the species tree.

### 11.2 Coalescent-based species-tree methods

Coalescent methods estimate species trees from multiple gene trees or sequence alignments while accounting for discordance. *BEAST and StarBeast jointly estimate gene trees, species trees, divergence times, and population sizes under a multispecies coalescent. ASTRAL summarizes a set of input gene trees by maximizing quartet concordance, producing a species tree that is statistically consistent under certain conditions. MP-EST and STAR are related quartet-based methods. These methods differ in computational cost, assumptions, and whether they use sequences or precomputed gene trees.

Species-tree methods are essential when gene trees conflict, but they do not solve all discordance. If hybridization is rampant, a tree may still be inadequate. If loci are few or phylogenetically uninformative, support can be low. If substitution models are wrong, gene-tree estimation errors propagate into species-tree inference.

### 11.3 Practical considerations

Researchers should inspect gene-tree distributions, assess concordance factors, and compare species-tree methods. Quartet scores, local posterior probabilities, and gene-tree/species-tree discordance plots help identify weak or conflicting nodes. The species tree should not be treated as a perfect summary of all loci; it is an inference under a model of lineage sorting.

## 12. Visualization and interpretation

### 12.1 Tree visualization principles

A phylogeny should be interpreted as a hypothesis with uncertainty, not as a definitive family portrait. Branch lengths should be explained: substitutions per site, time, or arbitrary units. Support values should be labeled as bootstrap, posterior probability, quartet score, or concordance factor. Polytomies should not be hidden unless justified; they represent uncertainty or simultaneous divergence. Color and annotation can highlight clades, traits, geography, or fossil calibrations.

### 12.2 Common interpretive errors

Treating a tree as a ladder of progress is wrong; all extant tips are equidistant from the present in time but not necessarily in change. Reading ancestral states directly from node position without reconstruction is misleading. Assuming that bootstrap or posterior support applies to every branch equally is incorrect; support is node-specific. Assuming molecular and morphological trees must match ignores genuine conflict and convergence.

### 12.3 Integration with other evidence

Phylogenies should be integrated with fossils, biogeography, morphology, ecology, and genomics. Fossils provide minimum ages and extinct diversity; biogeography tests whether distributions match geological history; morphology tests functional and developmental predictions; genomics reveals mechanisms. A phylogeny is most powerful when it generates testable hypotheses across disciplines.

## 13. From tree topology to evolutionary inference

### 13.1 Rooting and directionality

An unrooted tree states which taxa are related but not where the ancestor lived in time. Rooting is therefore an additional inference, not a cosmetic choice. Outgroup rooting assumes a taxon outside the ingroup is the earliest-diverging lineage; midpoint rooting assumes the tree is roughly ultrametric or balanced; molecular-clock rooting uses rate and time models; fossil or biogeographic evidence can constrain the root directly. Incorrect rooting can reverse the apparent direction of character change and alter ancestral-state reconstructions.

For many questions, the unrooted topology is sufficient; for character polarization and divergence times, rooting matters. Researchers should test whether conclusions depend on the rooting method and report sensitivity when they do.

### 13.2 Branch lengths and evolutionary rates

Branch lengths are not interchangeable. Molecular distance trees often express substitutions per site; time-calibrated trees express millions of years; morphological trees may have arbitrary lengths. Comparing rates across studies requires knowing the units and model. A branch with many substitutions may reflect a long time, a fast rate, high mutation supply, weak purifying selection, or poor alignment quality.

Rate heterogeneity is common among genes, codon positions, lineages, and epochs. A single-tree visualization can hide rate variation; plotting branch lengths or rates separately can reveal it. Models that allow lineage-specific rates, autocorrelated clocks, or covariate-dependent rates can test whether rates correlate with generation time, body size, population size, or environmental change.

### 13.3 Character evolution and ancestral states

A phylogeny provides the scaffold for reconstructing character histories. Parsimony reconstruction minimizes changes; likelihood and Bayesian methods estimate probabilities under explicit transition models. Characters may be binary, multistate, ordered, continuous, or genomic. The same topology can imply different ancestral states under different models, especially for nodes deep in the tree.

Character mapping is most informative when combined with functional or developmental data. A reconstructed gain of a trait is not proof that it was adaptive; it is a hypothesis that can be tested by comparative methods, experimental manipulation, or fossil evidence. Repeated independent origins strengthen adaptive interpretations, whereas a single origin followed by inheritance does not.

### 13.4 Diversification and macroevolutionary dynamics

Phylogenies can be used to infer speciation and extinction rates through time. Methods such as birth–death models estimate diversification rates; lineage-through-time plots visualize accumulation of lineages; diversification-rate shift models test for changes in tempo. These analyses assume complete or modeled sampling and can be biased by incomplete fossil records, extinction, and biased taxon sampling.

A phylogeny alone does not prove adaptive radiation or mass extinction. It provides timing and branching patterns that must be interpreted with geological, climatic, and ecological evidence. Nevertheless, phylogenetic trees are essential for testing whether diversification rates correlate with environmental change, key innovations, or ecological opportunity.

### 13.5 Biogeography and historical contingency

Phylogenetic topology can be compared to geographic distributions to infer dispersal, vicariance, and range evolution. Dispersal–vicariance analysis, likelihood-based biogeographic models, and Bayesian ancestral-area reconstruction estimate how ranges changed over time. These methods require a time-calibrated tree and a model of range evolution; they are sensitive to sampling and the assumption that current ranges reflect ancestral ranges.

Historical contingency—the dependence of future evolution on past events—is a central theme in phylogenetics. A clade's traits, diversity, and geographic distribution all reflect its unique history. Trees make contingency visible by showing which lineages survived, which traits arose, and which opportunities were available to particular ancestors.

### 13.6 Integrating phylogenetics with other evidence

A robust evolutionary inference combines phylogenetic topology with fossils, morphology, behavior, ecology, and genomics. Fossils provide temporal anchors and extinct diversity; morphology provides functional and developmental characters; behavior reveals ecological interactions; genomics reveals mechanisms and population histories. Phylogenetics is the framework that connects these data types, but it is not a substitute for them.

The best phylogenetic studies are iterative: trees generate hypotheses, hypotheses generate new data, and new data refine trees. This cycle is especially important in total-evidence analyses, where fossil morphology and molecular sequences jointly constrain relationships.

## 14. Practical workflow for phylogenetic inference

A defensible analysis usually follows these steps:

1. Define the taxonomic scope, outgroups, and whether the goal is gene tree, species tree, or total evidence.
2. Select characters: align sequences, code morphology, or combine partitions with explicit models.
3. Assess data quality: saturation, missing data, compositional bias, alignment ambiguity, and taxon sampling.
4. Choose candidate models and partitioning schemes; compare them with information criteria or marginal likelihoods.
5. Infer trees using maximum likelihood or Bayesian methods; replicate searches or MCMC runs.
6. Assess support using bootstrap, posterior probabilities, concordance factors, or quartet scores as appropriate.
7. Propagate tree uncertainty into downstream analyses.
8. Compare results across methods, datasets, and model assumptions.
9. Interpret topology, branch lengths, support, and conflict biologically.
10. Deposit data, alignments, models, tree files, and scripts for reproducibility.

## 15. Current frontiers and limitations

Modern phylogenetics faces challenges from massive datasets, model complexity, reticulation, and the need for computationally efficient inference. Machine-learning models may improve substitution modeling or alignment, but they require validation against known phylogenies. Phylogenomic datasets with thousands of loci can overwhelm coalescent methods; summary methods scale better but may lose information. Ancient DNA and fossils extend the tree backward but introduce damage, contamination, and temporal heterogeneity. Horizontal gene transfer in microbes challenges the very notion of a single tree.

The deepest limitation is that phylogenetic methods infer history from patterns, not direct observation. Even the best-supported tree is conditional on data, model, priors, and search. Transparency about assumptions and uncertainty is therefore as important as algorithmic sophistication.

## 16. Summary

Phylogenetics reconstructs evolutionary relationships through explicit character models and statistical inference. Cladistics provides the conceptual framework of monophyly and synapomorphy; parsimony offers a simple optimization criterion; distance methods provide fast approximations; maximum likelihood and Bayesian methods provide model-based inference with quantifiable uncertainty. Character coding, homology assessment, and the choice between morphological and molecular evidence shape what can be inferred. Phylogenetic uncertainty must be measured and propagated; reticulate evolution and species-tree discordance require specialized models. Software makes inference accessible, but responsible interpretation demands attention to models, support, search adequacy, and biological plausibility.
