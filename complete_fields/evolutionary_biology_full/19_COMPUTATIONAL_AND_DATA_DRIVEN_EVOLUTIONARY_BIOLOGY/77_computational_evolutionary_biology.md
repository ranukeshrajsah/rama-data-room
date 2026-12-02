---
domain_id: EV-XVIII-077
title: Computational Evolutionary Biology
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-compphil
keywords: [simulation, forward simulators, coalescent, individual-based models, agent-based models, phylogenetics, molecular evolution, inference, HPC, reproducibility]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/19_COMPUTATIONAL_AND_DATA_DRIVEN_EVOLUTIONARY_BIOLOGY/77_computational_evolutionary_biology.md
document_type: document
last_reviewed: 2026-11-25
---

# Computational Evolutionary Biology







## Abstract

Computational evolutionary biology has grown from a niche aid to a foundational methodology of the discipline. This chapter surveys the field's principal toolchains and practices: deterministic and stochastic population genetic simulation, including the forward-versus-coalescent simulator dichotomy; individual-based and agent-based models that track genomes and organisms explicitly; the phylogenetic computation stack that infers trees and branch lengths from molecular data; molecular evolutionary modeling frameworks such as maximum likelihood and Bayesian phylogenetics; the statistical machinery of evolutionary inference more broadly; the high-performance computing infrastructure that makes genome-scale simulation feasible; and the reproducible research practices that make computational claims auditable. For each area we describe representative software, the modeling assumptions that distinguish them, the classes of questions they can and cannot answer, and the validation standards the field has converged on. The chapter's central argument is that simulation and inference are not merely instruments applied to evolutionary biology but are constitutive of modern evolutionary explanation: much of what we now know about adaptation, neutrality, speciation, and deep time rests on computational evidence that did not exist a generation ago.

## Keywords

Evolutionary simulation; coalescent theory; individual-based models; phylogenetic inference; molecular evolution; high-performance computing; reproducible research.

## 1. Foundations and Scope

### 1.1 What Computational Evolutionary Biology Is

Computational evolutionary biology is the use of computers to model, simulate, infer, and test evolutionary processes. Its subject matter spans every scale at which evolution operates: the substitution dynamics of single nucleotide sites, the allele-frequency trajectories of populations, the assembly of species over geological time, and the emergence of novel phenotypes through development. What unifies these disparate activities is that each requires a stochastic model of a process too complex or too slow to observe directly, and each produces evidence that is inherently model-mediated.

The field's intellectual roots lie in three traditions. The first is theoretical population genetics, which since Fisher, Haldane, and Wright supplied closed-form approximations—diffusion equations, fixation probabilities, expected heterozygosity—that could be evaluated analytically or numerically (Crow and Kimura 1970). The second is phylogenetics, which developed algorithmic tree-search and likelihood methods in the 1970s–1990s as molecular sequence data became abundant (Felsenstein 2004). The third is individual-based simulation, pioneered in the 1990s by ecologists and evolutionary biologists who found that explicit agent-level models captured processes—spatial structure, kin structure, developmental plasticity—that population-genetic equations could not express (Grimm et al. 2006).

### 1.2 Why Computation Became Indispensable

Three developments drove computationalization. First, genomic data made the space of possible explanations astronomically large: the human genome contains roughly three billion base pairs and millions of polymorphisms, and no human analyst can hold the space of competing demographic and selective histories in mind. Second, many evolutionary processes are unobservable at relevant timescales—speciation, extinction, the rise of major transitions—so inference must proceed through models that generate predictions testable against present-day data. Third, the mathematics of evolution is intrinsically stochastic: drift, mutation, recombination, and demographic noise mean that deterministic approximations fail precisely in the regimes (small populations, strong selection, recent divergence) that most interest empirical researchers. Simulation does not merely accelerate analysis; it extends the class of questions that can be asked.

### 1.3 Epistemic Status of Computational Evidence

A recurring methodological concern is that simulation can always be made to produce desired results by tuning parameters. The field's response has been to standardize validation practices: benchmarking against analytical solutions where they exist (e.g., drift under neutrality), sensitivity analysis over parameter grids, and independent replication of published pipelines. Where analytical benchmarks are unavailable—as for most individual-based models—the standard is "pattern-oriented modeling" (Grimm et al. 2005), in which a model must reproduce multiple independent empirical patterns simultaneously before its mechanisms are credited.

## 2. Evolutionary Simulation: Concepts and Architecture

### 2.1 Stochastic Processes Underlying Evolutionary Simulation

All evolutionary simulation rests on a common set of stochastic processes. Mutation introduces new alleles at rate μ per site per generation, typically modeled as a Poisson process. Genetic drift changes allele frequencies through multinomial or binomial sampling of gametes each generation; under the Wright–Fisher model the frequency change per generation has variance p(1−p)/2N_e. Recombination shuffles alleles between loci according to a recombination map; under free recombination it decorrelates loci completely. Selection imposes fitness differences that bias transmission probabilities; under multiplicative fitness, the marginal fitness of an allele determines its expected trajectory absent drift.

Simulation architecture generally separates three layers: a demographic layer (population sizes, structure, mating systems), a genetic layer (the genome representation, mutation, recombination), and an observation layer (what data the simulation emits, to be compared with empirical data). The fidelity of each layer trades off against computational cost, and most production simulators allow each layer to be tuned independently.

### 2.2 Forward-Time versus Coalescent Simulation

The single most important architectural distinction in population genetic simulation is between forward-in-time and backward-in-time (coalescent) approaches.

Forward simulators, exemplified by SLiM 3 (Haller and Messer 2019), msprime's forward mode, and GENESIS, iterate generation by generation: they track every individual's genome, apply mutation, recombination, selection, and drift, and record the resulting population. Their strength is generality—arbitrary demography, selection, spatial structure, and complex mating systems are expressible because the model literally re-enacts evolution. Their cost is that they must simulate every generation from some ancestral state to the present, which is prohibitive for deep divergence or large genomes.

Coalescent simulators work backward: starting from sampled lineages in the present, they trace ancestral lineages backward in time until they coalesce, generating genealogies with the correct distribution under the demographic model (Hudson 1990; Wakeley 2009). msprime (Kelleher et al. 2016) is the canonical implementation, simulating whole-genome genealogies for hundreds of thousands of samples in minutes. Coalescent methods are vastly faster and scale to data sizes forward simulation cannot touch, but they are restricted to models in which the genealogy can be generated without tracking every individual—primarily neutral evolution, though selection can be incorporated approximately (e.g., via structured coalescent or importance sampling).

The practical consequence is a division of labor: coalescent simulation for neutral demographic inference and null distributions; forward simulation for anything involving selection, complex demography, or non-standard inheritance.

### 2.3 Validation and Benchmarking

Simulation results are only as credible as their validation. Standard practice includes: (i) verification against closed-form results—e.g., that simulated neutral heterozygosity matches 4N_eμ under mutation–drift equilibrium; (ii) convergence testing, showing that summaries stabilize as simulation replicates increase; (iii) cross-implementation checks, where two independent simulators are run on the same model; and (iv) empirical calibration, where simulated summary statistics are compared to real data before inference is trusted. The SLiM and msprime communities maintain test suites that run continuously in CI, a practice that has substantially reduced the incidence of silent bugs that previously plagued individual-based simulators.

## 3. Individual-Based and Agent-Based Models

### 3.1 Individual-Based Models (IBMs)

IBMs simulate populations as collections of explicitly represented individuals, each carrying attributes—genotype, phenotype, location, age, energy reserves—that determine its interactions. The IBM tradition in ecology and evolution (DeAngelis and Grimm 1999; Grimm et al. 2006) arose because many phenomena are inherently individual-level: local competition, territoriality, mate choice, parent–offspring conflict, and spatially structured selection all violate the well-mixed assumptions of classical population genetics.

A canonical IBM represents each individual as an object with a genome, a phenotype computed by a developmental function, a behavioral repertoire, and an energetic budget. Each time step, individuals perceive their environment, make decisions, reproduce, and die. There is no population-level equation; macroscopic patterns—species distributions, trait evolution, community assembly—emerge from individual interactions. This makes IBMs the method of choice for questions where mechanism is the point: testing whether a proposed cognitive rule can generate an observed foraging pattern, or whether a given dispersal kernel can maintain a range margin.

### 3.2 Agent-Based Models and the Overlap with IBM

Agent-based modeling (ABM) is a broader term that includes IBMs but also covers models in which agents need not correspond to organisms—e.g., cells in a tissue, neurons in a nervous system, or firms in an economic ecosystem. In evolutionary biology the terms are largely interchangeable, but ABM emphasizes the agent's autonomy and the absence of centralized control. The methodological standards are those of the "individual-based modeling" literature: ODD protocols for model description (Grimm et al. 2006, 2010), pattern-oriented parameterization, and formal sensitivity analysis.

### 3.3 Strengths, Limitations, and Verification

IBMs' flexibility is their weakness: with enough free parameters any pattern can be reproduced. Verification—ensuring the code does what the modeler intended—is notoriously difficult because there is rarely an analytical solution to check against. The field has responded with a hierarchy of checks: unit tests for individual-level functions; mass-balance checks (energy, individuals, genetic material conserved); qualitative pattern checks against independent data; and, increasingly, "digital twin" comparisons where the same model is implemented independently by two groups and outputs compared (e.g., the FishMORPH and Mangel-style benchmarks). Stochasticity compounds verification difficulty: a single run is meaningless, and ensembles must be run, requiring careful attention to whether variation reflects process noise or implementation artifacts.

## 4. Phylogenetic Computation

### 4.1 Tree Inference Methods

Phylogenetic inference seeks the evolutionary tree (or set of trees) that best explains observed character data—typically molecular sequences, but also morphological matrices. Maximum parsimony (Swofford and Maddison 1987) seeks trees requiring fewest evolutionary changes but is sensitive to long-branch attraction and assumes all changes are equally costly. Distance methods—neighbor-joining (Saitou and Nei 1987), UPGMA—are fast but discard information by reducing sequences to pairwise distances. Maximum likelihood (ML) and Bayesian inference are the dominant frameworks: ML finds tree topologies and branch lengths maximizing the probability of the data given a model of sequence evolution (Felsenstein 1981); Bayesian methods sample from the posterior distribution of trees given data and prior, using MCMC (Larget and Simon 1999; Ronquist et al. 2012).

### 4.2 Models of Sequence Evolution

The accuracy of phylogenetic inference depends critically on the substitution model. The simplest models (JC69, K80, F81, HKY85, GTR) differ in assumptions about base frequencies and transition/transversion bias. More realistic models add rate heterogeneity across sites (gamma distribution, +Γ; invariant sites, +I), codon models that distinguish synonymous from nonsynonymous substitutions, and models of among-lineage rate variation. Model selection is performed by likelihood-ratio tests or information criteria (AIC, BIC); the standard tool is ModelTest/jModelTest followed by phylogenetic analysis under the selected model. Misspecified models can produce strongly supported but incorrect topologies—a persistent source of error, especially for deep divergences where saturation erodes phylogenetic signal.

### 4.3 Tree Search and Posterior Sampling

Tree space is super-exponential in the number of taxa, so exact optimization is impossible for datasets beyond ~20 taxa. Heuristic search—nearest-neighbor interchange (NNI), subtree pruning and regrafting (SPR), tree bisection and reconnection (TBR)—explores tree space stochastically or deterministically. ML programs like RAxML (Stamatakis 2014) and IQ-TREE (Nguyen et al. 2015) use sophisticated search strategies with bootstrap support. Bayesian programs like MrBayes (Ronquist et al. 2012) and BEAST2 (Bouckaert et al. 2014) run MCMC chains over tree space, branch lengths, and model parameters simultaneously, producing posterior distributions that naturally quantify uncertainty. Convergence diagnostics—effective sample sizes, split frequencies, trace plots—are essential and routinely reported.

### 4.4 Beyond Bifurcating Trees

A growing fraction of phylogenetic questions involve processes that violate the bifurcating-tree assumption: hybridization, incomplete lineage sorting, horizontal gene transfer, and whole-genome duplication all produce reticulate or non-tree-like histories. Methods addressing these include species-tree estimation from gene trees (e.g., ASTRAL, Zhang et al. 2018), phylogenetic networks (SplitsTree, Huson and Bryant 2006; PhyloNet), and explicit models of ILS under the multispecies coalescent (Heled and Drummond 2010). The computational challenge is that these models have higher-dimensional parameter spaces and weaker identifiability, requiring both more data and more careful model checking.

## 5. Molecular Evolutionary Modeling

### 5.1 Substitution Models and Their Biological Interpretation

Molecular evolutionary models formalize how sequence characters change over time. Nucleotide models are continuous-time Markov chains on the four-state space; amino-acid models (e.g., WAG, LG, Jones et al. 1992; Le and Gascuel 2008) operate on the 20-state space and are estimated from large alignments of homologous proteins. The instantaneous rate matrix Q encodes relative substitution rates; its eigen-decomposition enables efficient likelihood computation via matrix exponentiation (Felsenstein 1981). Empirical models like LG capture the average pattern of amino-acid exchange; site-heterogeneous models (e.g., CAT in PhyloBayes, Lartillot and Philippe 2004) model each site's equilibrium frequencies individually, dramatically improving deep-phylogeny accuracy at greater computational cost.

### 5.2 Detecting Selection and Functional Constraint

A major application of molecular evolutionary modeling is detecting natural selection from sequence divergence. The dN/dS ratio (ω) compares nonsynonymous to synonymous substitution rates; ω < 1 indicates purifying selection, ω > 1 positive selection, ω ≈ 1 neutrality. Methods like PAML's codeml (Yang 2007), HyPhy (Pond et al. 2005), and FUBAR estimate ω across branches and sites, with statistical tests for significance. These methods rest on the assumption that synonymous sites are neutral—which is increasingly recognized as approximate rather than exact, since codon usage bias and selection on mRNA structure can affect synonymous rates. Branch-site models allow ω to vary both across lineages and across sites, enabling detection of episodic positive selection on specific branches (Zhang et al. 2005).

### 5.3 Relaxed Clocks and Dating

Molecular clocks assume substitution rates are constant through time, but rates vary among lineages and through time. Relaxed-clock models—uncorrelated lognormal (Drummond et al. 2006), random local clocks—allow rate variation while still enabling divergence-time estimation. BEAST and MrBayes implement these with fossil calibrations as priors on node ages, producing posterior distributions of divergence times that integrate over phylogenetic and clock uncertainty. The method is now standard for dating major evolutionary events, though sensitivity to calibration choice and model misspecification remains a concern.

## 6. Evolutionary Inference

### 6.1 The Inferential Framework

Evolutionary inference is the statistical machinery for drawing conclusions about unobservable evolutionary processes from observed data. It encompasses phylogenetic inference (Section 4), population-genetic inference (demography, selection, introgression), and phenotypic inference (ancestral state reconstruction, trait evolution models). The common structure is a forward model—an evolutionary process generates data—and an inverse problem: given data, infer the process parameters. Bayesian methods dominate because they naturally handle uncertainty and complex models; approximate Bayesian computation (ABC) and neural posterior estimation extend this to models without tractable likelihoods.

### 6.2 Population-Genetic Inference

Population-genetic inference uses genome-wide data to infer demographic history, selection, and structure. Site-frequency-spectrum methods (e.g., ∂a∂i, Gutenkunst et al. 2009; moments) fit demographic models to the SFS; linkage-disequilibrium methods (e.g., MSMC, Li and Durbin 2011; SMC++) infer historical population sizes from haplotype sharing; and F_ST-based outlier methods detect loci under divergent selection. Whole-genome inference is computationally intensive—fitting even simple models requires evaluating likelihoods over millions of SNPs—so approximations (composite likelihood, method-of-moments) are standard. The field has converged on simulation-based inference for complex models: msprime or SLiM generates synthetic data under candidate parameters, and a classifier or regression model learns the mapping from summary statistics to parameters (e.g., the neural posterior estimation framework of Papamakarios and Murray 2016; the "deep learning" demographic inference of Sheehan et al. 2023).

### 6.3 Ancestral State Reconstruction

Ancestral state reconstruction (ASR) infers the character states of ancestral nodes from extant data and a tree. For discrete traits, methods like maximum-likelihood (Schluter et al. 1997) or Bayesian stochastic mapping (Huelsenbeck et al. 2003) estimate the probability of each state at each node; for continuous traits, phylogenetic generalized least squares and OU models (Hansen 1997) model trait evolution along the tree. ASR is inherently uncertain—deep nodes often have ambiguous reconstructions—and modern practice reports full posterior distributions rather than point estimates. ASR results feed directly into studies of evolutionary convergence, key innovations, and the evolutionary origins of complex traits.

## 7. High-Performance Computing

### 7.1 Computational Bottlenecks

Evolutionary computation has three dominant bottlenecks. First, phylogenetic likelihood evaluation is O(n × L × states²) per site for n taxa and L sites; for large trees this dominates runtime, motivating algorithms like Felsenstein's pruning and approximate likelihoods. Second, MCMC phylogenetic analyses require millions of likelihood evaluations and must run for days or weeks; parallelization across chains and sites is standard (RAxML-NG, IQ-TREE MPI, BEAST's BEAGLE library). Third, forward simulation of large populations over many generations is limited by memory (storing every genome) and CPU (processing every meiosis); SLiM's memory-efficient architecture and msprime's tree-sequence format have each roughly doubled the feasible problem size per generation.

### 7.2 Hardware and Parallel Strategies

The field exploits three levels of parallelism. At the coarsest level, independent simulation replicates or MCMC chains run on separate cores or nodes—embarrassingly parallel and trivially scaled. At the intermediate level, phylogenetic likelihoods parallelize across alignment sites (each site's likelihood is independent given the tree). At the finest level, within-site computation parallelizes across tree nodes. GPU acceleration has been applied to phylogenetic likelihood (e.g., BEAGLE's GPU backend), population-genetic simulation (e.g., fwdpy's GPU kernels), and neural-network inference. Cloud computing has democratized access: large phylogenomic analyses that once required institutional clusters now run on commodity cloud instances, though data transfer and reproducibility concerns persist.

### 6.3 Data Structures and Efficiency

The tree sequence (Kelleher et al. 2019) exemplifies how data-structure innovation drives computational progress: it stores genealogies compactly with edge diffs and enables efficient computation of statistics (Tajima's D, F_ST, IBD sharing) without materializing full genealogies. Similarly, SLiM's sparse genome representation and msprime's efficient coalescent engine have made whole-chromosome simulation routine. These innovations matter because they shift the binding constraint from compute to modeling choices.

## 8. Reproducible Computational Research Practices

### 8.1 The Reproducibility Crisis in Computational Biology

Computational evolutionary biology faces a reproducibility problem shared across computational science: published pipelines are often not re-runnable because software versions, random seeds, or data preprocessing steps are not recorded. A 2021 survey found that a substantial fraction of phylogenomic and population-genomic papers could not be reproduced from their published materials alone (e.g., the "reproducibility project" efforts in systematics). The causes are mundane—unpinned dependencies, hardcoded paths, undocumented manual steps—but the consequences are serious: phylogenetic conclusions have been overturned when pipelines were independently re-run (e.g., debates over the position of turtles, Jiang et al. vs. Crawford et al.), and demographic inference results have proven sensitive to arbitrary choices in summary-statistic selection.

### 8.2 Standards and Infrastructure

The community response has produced a toolkit of practices. Containerization (Docker, Singularity) packages software with exact dependency versions; workflow managers (Snakemake, Nextflow, WDL, Galaxy) record every step and enable re-execution; version control (git) and public repositories (GitHub, Zenodo) preserve code; and persistent identifiers (DOIs) make datasets citable. Journal policies increasingly require data and code availability statements; journals like Systematic Biology and Molecular Biology and Evolution have adopted data-availability mandates. Specific to evolutionary biology, the adoption of standardized formats—FASTA/PHY for sequences, NEXUS/NEXUS-like formats for trees, VCF for variants, tree sequences for genealogies—has improved interoperability.

### 8.3 Best Practices for Computational Evolutionary Biology

A defensible computational study should: (i) archive code and data in a public repository with a DOI; (ii) document all software versions and parameters in a machine-readable manifest; (iii) include random seeds for all stochastic steps; (iv) provide containerized or workflow-based reproduction instructions; (v) report sensitivity analyses for key modeling choices; and (vi) distinguish exploratory from confirmatory analyses. For simulation studies, additionally report the number of replicates and the convergence diagnostics used to justify sufficiency. These practices are not bureaucratic overhead; they are the mechanism by which computational claims become scientific claims rather than computational folklore.

## 9. Software Ecosystem and Tool Selection

### 9.1 The Major Simulators and Inference Packages

The computational evolutionary biology ecosystem is built around a set of dominant tools, each occupying a specific niche. For forward population-genetic simulation, SLiM 3 (Haller and Messer 2019) is the standard for selection, demography, and spatial structure; msprime and its forward-mode extension fwdpy handle neutral and nearly-neutral genealogies at unmatched speed; GENESIS and SFS_CODE provide flexible demographic simulation; and Nemo provides a modular framework for spatially explicit models. For phylogenetic inference, IQ-TREE2 and RAxML-NG dominate maximum-likelihood analysis; BEAST2 and MrBayes dominate Bayesian analysis; PhyloBayes provides site-heterogeneous models for deep phylogeny; and ASTRAL handles species-tree estimation from gene trees. For population-genetic inference, ∂a∂i and moments fit demographic models; SMC++ and MSMC infer history from haplotypes; and ∂a∂i's successor suites continue to expand the model space.

### 9.2 Choosing the Right Tool

Tool selection is a scientific decision, not merely a technical one. The choice between forward and coalescent simulation determines which evolutionary processes can be modeled: coalescent methods cannot easily handle strong selection or complex demography, while forward methods cannot reach the timescales and sample sizes that coalescent methods handle routinely. The choice between ML and Bayesian phylogenetics determines how uncertainty is quantified: ML provides point estimates with bootstrap support; Bayesian methods provide full posterior distributions but require substantially more computation and careful convergence assessment. The choice between concatenation and coalescent species-tree methods determines how gene-tree discordance is handled: concatenation assumes all genes share the same history; coalescent methods explicitly model discordance due to incomplete lineage sorting. No tool is universally best; each embodies a set of assumptions that must be matched to the question.

### 9.3 Interoperability and Standard Formats

The ecosystem's fragmentation has been partially addressed by standardized formats and libraries. The tree sequence format (Kelleher et al. 2019) provides a unified representation for genealogies that is readable by msprime, tskit, and dozens of downstream tools. The VCF format is universal for variants; FASTA and PHYLIP for alignments; Newick and NeXML for trees. Programming libraries—Biopython, dendropy, ete3 for phylogenetics; scikit-allel, allel for population genetics; tskit for tree sequences—provide programmatic access that enables custom pipelines. The trend is toward composable, scriptable workflows rather than monolithic GUI applications, reflecting the field's increasing computational sophistication.

### 9.4 Training and Skill Development

The computational sophistication required by modern evolutionary biology has created a skills gap: biologists trained in organismal or field biology often lack the programming and statistical skills needed for simulation and inference, while computational scientists often lack the biological knowledge needed to formulate appropriate models. The field has responded with training initiatives: workshops on population-genetic simulation (e.g., the "PopGen" workshops), summer schools on phylogenetics (e.g., the Bodega Bay and Systematics workshops), and online courses (e.g., the "Population Genetics" course on Coursera, the "Phylogenetics" course on edX). Software documentation has improved substantially, with vignettes, tutorials, and worked examples becoming standard. Nevertheless, the gap persists, and many published analyses contain errors that proper training would have caught: incorrect model specification, inadequate convergence checking, and misinterpretation of statistical output.

### 9.5 The Role of Community Infrastructure

The field's infrastructure extends beyond software to community resources: mailing lists (e.g., the R-sig-phylo list for phylogenetics), conference workshops (e.g., the SMBE and SSB annual meetings), preprint servers (bioRxiv), and code repositories (GitHub, Zenodo). These resources facilitate knowledge transfer and collaborative development. The development of community standards—such as the MIxS standards for environmental genomics metadata, the MINIMUM INFORMATION standards for phylogenetic analyses, and the FAIR principles for data management—has improved reproducibility and interoperability. The challenge going forward is sustaining this infrastructure: open-source projects depend on volunteer effort, and the field must find ways to recognize and reward the maintenance work that keeps the ecosystem functional.

### 9.6 Emerging Frontends: Quantum and Neuromorphic Computing

Looking further ahead, two computing paradigms may eventually impact evolutionary computation. Quantum computing offers theoretical advantages for certain sampling problems—MCMC over tree space, for instance, could in principle benefit from quantum amplitude amplification—though practical quantum advantage for evolutionary inference remains distant [EMERGING]. Neuromorphic and specialized AI hardware accelerators are already being applied to phylogenetic likelihood evaluation and population-genetic simulation, where the regular structure of the computations maps well onto tensor cores and other accelerators. Whether these approaches will deliver order-of-magnitude improvements or remain niche optimizations is an open question; the field's history suggests that algorithmic advances (coalescent theory, tree sequences) have mattered more than raw hardware gains.

## 10. Synthesis and Outlook

Computational evolutionary biology is now a mature subdiscipline with its own methods, standards, and infrastructure. Its central achievement has been to make explicit what was previously implicit: that evolutionary inference is always model-mediated, that models have assumptions, and that those assumptions must be stated, tested, and defended. The frontier lies in scaling inference to ever-larger datasets (pangenomes, metagenomes), integrating across biological scales (from molecular substitutions to ecosystem dynamics), and developing machine-learning methods that learn evolutionary models from data rather than assuming them. The methodological maturation of the field—its adoption of reproducibility standards, its benchmarking culture, its integration with experimental validation—suggests that computational evidence will remain central to evolutionary biology for the foreseeable future.
