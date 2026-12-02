---
domain_id: EV-VIII-035
title: Phylogenomics — Genome-Scale Phylogenetic Inference and the Challenge of Discordance
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-mola
keywords: [phylogenomics, gene_tree_species_tree, incomplete_lineage_sorting, horizontal_gene_transfer, multispecies_coalescent, phylogenetic_networks, phylogenetic_inference]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/09_MOLECULAR_AND_GENOMIC_EVOLUTION/35_phylogenomics.md
document_type: document
last_reviewed: 2026-11-25
---

# Phylogenomics — Genome-Scale Phylogenetic Inference and the Challenge of Discordance

## Abstract

Phylogenomics is the reconstruction of evolutionary relationships using genome-scale data — thousands of genes or sites rather than a handful. It has become the dominant method for resolving deep phylogenetic questions, from the relationships among major animal phyla to the origins of flowering plants. But genome-scale data do not guarantee phylogenetic truth: different genes can carry conflicting signals because of incomplete lineage sorting, horizontal gene transfer, gene duplication and loss, compositional bias, and model misspecification. This chapter covers the foundations of phylogenomics, the distinction between gene trees and species trees, the causes and consequences of phylogenetic discordance, the multispecies coalescent models that formalize lineage sorting, methods for inferring species trees from many gene trees, phylogenetic networks that accommodate reticulate evolution, and the major sources of error that can mislead even genome-scale inference. The chapter emphasizes that phylogenomics is not a single method but a statistical framework for reconciling conflicting signals across the genome.

## Keywords

Phylogenomics; gene trees; species trees; incomplete lineage sorting; horizontal gene transfer; multispecies coalescent; phylogenetic networks; phylogenetic inference; discordance

## 1. Foundations of Phylogenomics

### 1.1 From single genes to genomes

Traditional phylogenetics relied on a few genes — often ribosomal RNA or a handful of conserved loci — to infer species relationships. Phylogenomics scales this up by using thousands of genes, entire genomes, or genome-wide site patterns. The motivation is statistical power: more data should overcome stochastic error and resolve relationships that single genes cannot. In practice, the relationship is not always so simple — more data can also reveal more conflict, because different parts of the genome evolve under different histories.

### 1.2 The rise of phylogenomics

The field emerged in the late 1990s and early 2000s with the first whole-genome comparisons (e.g., the yeast genomes of Saccharomyces cerevisiae and related species, the first animal genomes). Early phylogenomic studies used concatenation — combining many genes into a single supermatrix — to infer species trees. The field has since diversified to include coalescent-based methods, gene-tree/species-tree reconciliation, and phylogenetic networks. Landmark studies include the resolution of animal phylogeny (e.g., Dunn et al. 2008 on metazoan relationships), plant phylogenomics (e.g., Jansen et al. 2007 on angiosperm origins), and microbial phylogenomics (e.g., the bacterial tree of life by Ciccarelli et al. 2006).

### 1.3 What phylogenomics can and cannot resolve

Phylogenomics excels at resolving relationships at intermediate to deep timescales where single genes are uninformative but genome-wide signal is strong. It is particularly powerful for resolving rapid radiations (e.g., the Cambrian explosion of animals, the diversification of angiosperms) where many lineages diverged in a short time. However, phylogenomics cannot resolve relationships that are fundamentally unresolvable — e.g., if lineages diverged so rapidly that no amount of data can overcome the stochasticity of lineage sorting, or if reticulate evolution (hybridization, HGT) has erased the tree-like signal. The goal is not to force a tree but to infer the best-supported tree while acknowledging uncertainty.

## 2. Genome-Scale Phylogenetic Reconstruction

### 2.1 Concatenation approaches

The simplest phylogenomic method is concatenation: align all genes, concatenate them into a supermatrix, and infer a single tree using maximum likelihood or Bayesian methods. Concatenation assumes that all genes share the same topology — the species tree — and that discordance is due to noise. This assumption is often violated, especially for deep divergences where ILS and HGT are common. Nevertheless, concatenation can be surprisingly robust because conflicting signals tend to cancel out, and the majority signal often reflects the species tree. Concatenation is computationally intensive but straightforward; software includes RAxML, IQ-TREE, and MrBayes.

### 2.2 Coalescent-based approaches

Coalescent-based methods treat each gene tree as a sample from the species tree under the multispecies coalescent (MSC) model. Rather than forcing all genes into one tree, these methods infer the species tree that best explains the distribution of gene trees. Methods include ASTRAL (which uses quartet frequencies), MP-EST (which uses rooted triplets), and *BEAST (which jointly estimates species tree, gene trees, and divergence times). Coalescent methods are more statistically principled than concatenation but are computationally intensive and require accurate gene tree estimation.

### 2.3 Supermatrix vs. supertree

Concatenation produces a "supermatrix" tree; coalescent methods often produce "supertree" summaries from individual gene trees. Supermatrix methods use all sequence data directly and can be more accurate when gene trees are uncertain; supertree methods are faster and can handle missing data but depend on the quality of individual gene trees. Hybrid approaches combine both — e.g., using gene trees to inform the species tree while accounting for discordance.

### 2.4 Data types and markers

Phylogenomic datasets vary in type. Single-copy orthologs are the gold standard because they avoid paralog confusion, but they may be biased toward slowly evolving genes. Whole-genome alignments include noncoding regions and can capture more signal but require careful handling of alignment and compositional heterogeneity. Transcriptomes and exomes are common because they are easier to assemble and annotate than whole genomes. Ultra-conserved elements (UCEs) and anchored hybrid enrichment (AHE) provide targeted loci for challenging groups. The choice of data type affects the phylogenetic signal and the potential for systematic error.

### 2.5 Genome-wide signals beyond sequence

Phylogenomics is not limited to nucleotide or amino-acid substitutions. Several classes of genome-wide markers carry phylogenetic information. Rare genomic changes — insertions and deletions of retroposons (SINEs, LINEs), intron gains and losses, and gene-order rearrangements — are treated as nearly irreversible events and can resolve relationships where sequence data are saturated. Retroposon insertions in particular have resolved deep mammalian and primate relationships because each insertion is a unique, virtually homoplasy-free event. Gene-content phylogenies infer relationships from the presence or absence of gene families, useful when sequences are too divergent to align. Microstructural features — chromosome number, karyotype, and the pattern of synteny blocks — provide phylogenetic signal at deeper timescales where sequence has saturated. Integrating these heterogeneous markers with sequence data is an active frontier, especially for the deepest nodes of the tree of life.

### 2.6 Standard workflows

A typical phylogenomic workflow proceeds in stages: (1) data acquisition — genome assembly, annotation, or targeted sequencing; (2) ortholog identification — tools such as OrthoFinder, BUSCO, or custom pipelines identify single-copy orthologs; (3) alignment — protein or nucleotide alignments are generated with MAFFT, Muscle, or PRANK; (4) trimming — ambiguously aligned regions are removed with trimAl or Gblocks; (5) model selection and tree inference — models are chosen by ModelFinder or jModelTest, and trees are inferred with RAxML, IQ-TREE, or MrBayes; (6) coalescent or reconciliation analysis — ASTRAL, MP-EST, or gene-tree/species-tree reconciliation methods estimate the species tree from individual gene trees; and (7) bootstrap or posterior support assessment. Each stage introduces potential error, and the quality of the final tree depends on careful execution of every step.

## 3. Gene Trees vs. Species Trees

### 3.1 The distinction

A gene tree is the phylogenetic history of a single gene (or gene family); a species tree is the phylogenetic history of the species. These trees are not always identical because genes can have histories that differ from the species history. A gene may have been duplicated before a speciation event, transferred horizontally between species, or sorted differently during speciation. The species tree is the "true" history of speciation events; gene trees are samples from that history, modified by processes like ILS, HGT, and duplication/loss.

### 3.2 Why gene trees and species trees differ

Several processes cause discordance. Incomplete lineage sorting (ILS) occurs when ancestral polymorphism persists through speciation and alleles sort differently in descendant species — this is the most common cause of discordance for closely related species. Horizontal gene transfer (HGT) introduces genes from unrelated lineages, creating gene trees that reflect the donor rather than the recipient's history. Gene duplication and loss can create paralogs that confuse orthology inference or produce gene trees with different topologies. Finally, phylogenetic error — stochastic noise, model misspecification, or alignment errors — can make gene trees unreliable.

### 3.3 The multispecies coalescent

The multispecies coalescent (MSC) is the theoretical framework for understanding gene tree–species tree discordance. It models how lineages from different species coalesce backward in time within ancestral populations. Under the MSC, gene trees are random samples from the species tree, with discordance arising from the stochasticity of coalescence. The MSC provides a null model for ILS and forms the basis of coalescent-based species tree inference. Extensions of the MSC incorporate HGT, gene duplication/loss, and recombination.

### 3.4 Quantifying discordance

Discordance between gene trees and the species tree is often quantified by metrics like the Robinson–Foulds distance, quartet support, or the proportion of gene trees supporting each branch. High discordance is expected for rapid radiations and closely related species; low discordance is expected for deep divergences with long branches. Discordance can also be informative — patterns of discordance can reveal the timing of speciation events, the extent of ILS, and the frequency of HGT.

## 4. Causes of Phylogenetic Discordance

### 4.1 Incomplete lineage sorting

ILS occurs when two species diverge but ancestral polymorphism persists; alleles that were polymorphic in the ancestor can sort differently in the descendant species, producing gene trees that differ from the species tree. ILS is most common in rapid radiations (e.g., the Cambrian explosion, the diversification of cichlid fishes, the radiation of placental mammals) where speciation events are close together in time. The probability of ILS depends on the ratio of population size to divergence time: large populations and short divergence times increase ILS. ILS can produce strongly supported but incorrect species trees if not accounted for.

### 4.2 Horizontal gene transfer

HGT is the movement of genetic material between organisms other than through vertical inheritance. It is common in prokaryotes (where it can transfer large blocks of genes, including entire operons) and occurs in eukaryotes (e.g., transposons, endosymbiotic gene transfer, viral transduction). HGT can introduce genes that have no ortholog in the recipient's lineage, creating gene trees that reflect the donor's history. In prokaryotes, HGT is so pervasive that the concept of a single "species tree" is problematic — the bacterial tree of life is better represented as a network. In eukaryotes, HGT is rarer but can still affect specific genes, especially those involved in adaptation (e.g., pesticide resistance in insects, antifreeze proteins in fish).

### 4.3 Gene duplication and loss

Gene duplication creates paralogs that can be mistaken for orthologs if not carefully analyzed. If a duplication occurs before a speciation event, the resulting paralogs will have different evolutionary histories; if the duplication is followed by differential loss in descendant species, the remaining genes may appear to have different topologies. Gene loss can also erase evidence of speciation events, making it difficult to distinguish between true speciation and gene loss. Phylogenomic methods must account for duplication/loss to avoid inferring incorrect species trees.

### 4.4 Other sources of discordance

Other processes can cause discordance. Recombination can create chimeric gene trees that reflect different parts of the genome; this is common in rapidly evolving viruses and in regions of the genome with high recombination rates. Hybridization and introgression can transfer genes between species, creating reticulate rather than tree-like evolution. Finally, phylogenetic error — stochastic noise, model misspecification, or alignment errors — can make gene trees unreliable, especially for rapidly evolving or highly divergent sequences.

## 5. Multispecies Coalescent Models

### 5.1 The basic MSC

The multispecies coalescent (MSC) models the evolution of gene lineages within a species tree. It assumes that speciation events are instantaneous, that populations have constant size within each species, and that gene lineages coalesce backward in time at a rate proportional to the effective population size. Under the MSC, the probability of a gene tree given a species tree depends on the species tree topology, branch lengths (in coalescent units), and population sizes. The MSC provides a null model for ILS and is the basis of coalescent-based species tree inference.

### 5.2 Extensions of the MSC

The basic MSC has been extended to incorporate more biological realism. Models with gene flow (e.g., the isolation-with-migration model) allow for ongoing gene exchange between species after divergence. Models with recombination allow for different parts of the genome to have different histories. Models with gene duplication/loss account for paralogs. The MSC can also be extended to include HGT, though this is more challenging because HGT violates the assumption of a single species tree.

### 5.3 Coalescent units and population sizes

The MSC uses "coalescent units" to measure time: one coalescent unit is the time it takes for two lineages to coalesce with probability 0.5 in a diploid population of size N. This depends on the effective population size (Ne), which can vary enormously among species — from ~10^3 in some bacteria to ~10^7 in many animals. The ratio of Ne to divergence time determines the extent of ILS; species with large Ne and short divergence times have more ILS. Estimating Ne and divergence times jointly is a major challenge in phylogenomics.

### 5.4 Species tree estimation under the MSC

Coalescent-based species tree estimation uses the distribution of gene trees to infer the species tree. Quartet-based methods (e.g., ASTRAL) count how often each possible quartet of species is resolved in gene trees; the species tree is the one that maximizes quartet concordance. Triplet-based methods (e.g., MP-EST) use rooted triplets. Bayesian methods (e.g., *BEAST, StarBEAST) jointly estimate the species tree, gene trees, divergence times, and population sizes under the MSC, providing a full posterior distribution over species trees. These methods are statistically principled but computationally demanding; approximations and heuristics are often needed for large datasets.

### 5.5 Phylogenetic networks and reticulate evolution

When HGT, hybridization, or introgression is common, the species history is better represented as a network than a tree. Phylogenetic networks extend trees by allowing reticulations — branches that merge, representing gene flow between lineages. Methods for inferring networks include Neighbor-Net, Splitstree, and Bayesian approaches. Networks are particularly important for prokaryotes, where HGT is pervasive, and for groups with hybridization (e.g., many plants, some animals). The challenge is distinguishing true reticulation from ILS or phylogenetic error.

## 6. Phylogenomic Inference Methods

### 6.1 Concatenation methods

Concatenation methods (e.g., RAxML, IQ-TREE, MrBayes) combine all genes into a supermatrix and infer a single tree. They are computationally intensive but statistically straightforward. Concatenation can be misleading if there is extensive discordance, but it often works well because conflicting signals tend to cancel out. Concatenation is most reliable when genes are largely concordant and when the species tree is well-supported by the majority of genes.

### 6.2 Coalescent-based methods

Coalescent-based methods (e.g., ASTRAL, MP-EST, *BEAST) infer the species tree that best explains the distribution of gene trees under the MSC. ASTRAL uses quartet frequencies and is fast and accurate for large datasets; MP-EST uses rooted triplets; *BEAST jointly estimates species tree, gene trees, and divergence times using Bayesian inference. Coalescent methods are more principled than concatenation but require accurate gene tree estimation and can be computationally intensive.

### 6.3 Gene tree–species tree reconciliation

Reconciliation methods explicitly model the processes that cause discordance — duplication, loss, and ILS — to infer the species tree from gene trees. Methods include NOTUNG, Forester, and various Bayesian approaches. Reconciliation can identify orthologs and paralogs, estimate duplication/loss events, and infer the species tree. However, reconciliation is sensitive to the accuracy of gene trees and the models used to describe duplication/loss.

### 6.4 Phylogenetic networks

Network methods (e.g., Neighbor-Net, Splitstree, PhyloNet) infer reticulate evolution by allowing branches to merge. They are essential for groups with HGT or hybridization. Networks can represent ILS as well as reticulation, but distinguishing between them is challenging. Phylogenetic networks are increasingly used in microbial phylogenomics and in groups with known hybridization.

### 6.5 Divergence time estimation

Phylogenomics is often used to estimate divergence times, not just topology. Methods include relaxed molecular clocks (e.g., BEAST, MCMCtree) that allow rate variation among lineages. Divergence times are estimated jointly with the species tree and gene trees, using calibrations (fossils, biogeography, or known events) as priors. Accurate divergence time estimation requires careful choice of calibrations and models for rate variation.

## 7. Sources of Phylogenomic Error

### 7.1 Systematic error vs. stochastic error

Phylogenomic error can be systematic (biased toward an incorrect tree) or stochastic (random noise). Systematic error arises from model misspecification, compositional heterogeneity, long-branch attraction, or alignment errors; stochastic error arises from finite data and random sampling. Systematic error is more insidious because it can be strongly supported by large datasets — "the more data, the more confident the wrong answer." Identifying and correcting systematic error is a major challenge.

### 7.2 Long-branch attraction

Long-branch attraction (LBA) occurs when rapidly evolving lineages are incorrectly grouped because of convergent or parallel substitutions. LBA is particularly problematic for deep divergences and for lineages with long branches (e.g., parasites, fast-evolving viruses). LBA can be mitigated by using better models, removing fast-evolving sites, or using methods that account for compositional heterogeneity. However, LBA can still mislead even sophisticated analyses.

### 7.3 Compositional heterogeneity

Compositional heterogeneity — differences in base or amino-acid frequencies among taxa — can mislead phylogenetic inference. If taxa have different compositions, standard models that assume stationarity can infer incorrect relationships. This is particularly problematic for deep divergences (e.g., across the root of the tree of life) and for groups with extreme compositions (e.g., AT-rich bacteria, GC-rich thermophiles). Methods that account for compositional heterogeneity (e.g., nonstationary models, Dayhoff recoding) can reduce this error.

### 7.4 Model misspecification

Model misspecification — using a model that does not accurately describe the evolutionary process — can lead to incorrect inference. This includes assuming the wrong substitution model, ignoring among-site rate variation, or assuming stationarity when compositions differ. Model misspecification can be detected by model selection (AIC/BIC) and by comparing results under different models. However, no model is perfect, and misspecification remains a source of error.

### 7.5 Alignment error

Alignment error — incorrect identification of homologous sites — can mislead phylogenetic inference. This is particularly problematic for rapidly evolving or highly divergent sequences, where alignment becomes ambiguous. Alignment uncertainty can be addressed by using multiple alignment methods, by excluding ambiguously aligned regions, or by using methods that account for alignment uncertainty (e.g., BAli-Phy). However, alignment error remains a major source of uncertainty in phylogenomics.

### 7.6 Gene tree error

Gene tree error — incorrect inference of individual gene trees — propagates to species tree inference. This can arise from insufficient data, model misspecification, or systematic error. Coalescent-based methods are sensitive to gene tree error; inaccurate gene trees can lead to incorrect species tree estimates. Methods that jointly estimate gene trees and species trees (e.g., *BEAST) can mitigate this, but they are computationally intensive.

### 7.7 Sampling error and taxon sampling

Phylogenomic inference is sensitive to taxon sampling. Missing taxa can create long branches that attract incorrectly; dense sampling of key clades can break up long branches and reveal the correct topology. The choice of which species to include — and which genes to include — can affect the result. Ideally, sampling should be dense enough to represent the diversity of the group, but practical constraints (cost, availability of genomes) often limit sampling. Sensitivity analyses — repeating the analysis with different taxon and gene sets — are essential for assessing robustness.

### 7.8 Computational and statistical limitations

Phylogenomic datasets can be enormous — thousands of genes across hundreds of species — and analyzing them requires substantial computational resources. Maximum likelihood and Bayesian methods scale poorly with dataset size, and approximations (e.g., site-pattern compression, guide trees) may introduce error. Bootstrap and posterior support measures can be misleading: high support does not guarantee accuracy if there is systematic error. Phylogenomic studies must balance computational feasibility with statistical rigor, and should report uncertainty honestly rather than overinterpreting highly supported but potentially biased trees.

## 8. Landmark Findings and Case Studies

### 8.1 The animal tree of life

Phylogenomics has largely resolved the deep relationships among animals. The position of sponges versus ctenophores as the sister group to all other animals remains contested (CONTESTED), with different datasets supporting different topologies. Phylogenomic analyses have supported the monophyly of major clades (e.g., Bilateria, Deuterostomia, Protostomia) and resolved relationships within them. The Cambrian explosion — the rapid diversification of animal phyla ~540 million years ago — remains a challenge because the short time interval leads to extensive ILS.

### 8.2 Plant phylogenomics

Angiosperm phylogenomics has resolved the relationships among major plant lineages, supporting the monophyly of major clades (e.g., monocots, eudicots, magnoliids) and identifying the closest relatives of flowering plants. The rapid diversification of angiosperms in the Cretaceous produced extensive ILS, but coalescent-based methods have helped resolve relationships. Plant phylogenomics has also revealed the impact of WGD on plant evolution, with many plant lineages showing evidence of ancient or recent polyploidy.

### 8.3 Microbial phylogenomics

Microbial phylogenomics faces the challenge of pervasive HGT. Methods that focus on conserved single-copy orthologs (e.g., ribosomal proteins, RNA polymerase subunits) can infer a backbone tree of life, but HGT means that many genes have histories that differ from the species tree. Phylogenetic networks are increasingly used to represent the reticulate evolution of microbes. The bacterial tree of life remains a work in progress, with ongoing debates about the deepest branches and the role of HGT in shaping microbial diversity.

## 9. Practical Considerations and Best Practices

### 9.1 Data quality and filtering

Phylogenomic inference is only as good as the input data. Genome assemblies must be sufficiently complete and accurate; fragmented or contaminated assemblies can produce spurious phylogenetic signals. Gene annotation must be reliable; misannotated genes or missed genes can create false orthology relationships. Alignment quality is critical; poorly aligned regions can introduce noise or bias. Filtering steps — removing low-quality sequences, trimming ambiguous alignments, excluding paralogs, and selecting appropriate genes — can dramatically improve phylogenetic accuracy. However, overly aggressive filtering can remove informative data; the balance between signal and noise requires careful judgment.

### 9.2 Model selection and robustness

Model selection is essential for phylogenomic inference. The choice of substitution model can affect the topology, branch lengths, and support values. Models should be selected based on the data (e.g., using ModelFinder or jModelTest) and the biological context (e.g., using codon models for coding sequences, amino-acid models for proteins). Robustness checks — repeating the analysis with different models, different gene sets, and different taxon samples — are essential for assessing whether the result is stable. If the topology changes dramatically under different analyses, the result should be treated with caution.

### 9.3 Reporting uncertainty

Phylogenomic studies must report uncertainty honestly. Bootstrap support, Bayesian posterior probabilities, and quartet support measures quantify statistical uncertainty but not systematic error. Studies should report alternative topologies when support is ambiguous, discuss potential sources of error (e.g., LBA, compositional heterogeneity, ILS), and avoid overinterpreting highly supported but potentially biased trees. The goal is not to produce a single "true" tree but to provide the best-supported estimate while acknowledging uncertainty.

## 10. Synthesis

Phylogenomics has transformed our ability to reconstruct evolutionary relationships, but it has also revealed the complexity of genome evolution. The genome is not a single history but a mosaic of histories, shaped by ILS, HGT, duplication/loss, and other processes. Phylogenomic methods must account for this complexity to avoid inferring incorrect trees. The field continues to evolve, with new methods (e.g., phylogenetic networks, site-heterogeneous models, machine learning approaches) addressing the challenges of discordance and systematic error. The ultimate goal is not to force a single tree but to infer the most accurate representation of evolutionary history, whether tree-like or reticulate, while acknowledging uncertainty.

## References Cited (selected)

Ciccarelli, F. D., et al. 2006. Complex archaeal communities undergo analogous evolutionary dynamics and are informed by the tree and net of life. Nature Reviews Microbiology 4: 442–452.
Dunn, C. W., et al. 2008. Broad phylogenomic sampling improves resolution of the animal tree of life. Nature 452: 745–749.
Fitch, W. M. 1970. Distinguishing homologous from analogous proteins. Systematic Zoology 19: 99–113.
Jansen, R. K., et al. 2007. Analysis of 81 genes from 64 plastid genomes resolves relationships in angiosperms and identifies genome-scale evolutionary patterns. Proceedings of the National Academy of Sciences USA 104: 19369–19374.
Mirarab, S., & Warnow, T. 2015. ASTRAL-II: coalescent-based species tree estimation with many hundreds of taxa and thousands of genes. Bioinformatics 31: i44–i52.
Rannala, B., & Yang, Z. 2003. Bayes estimation of species divergence times and ancestral population sizes using DNA sequences from multiple loci. Genetics 164: 1645–1656.
