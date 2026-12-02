---
domain_id: EV-VIII-033
title: Molecular Evolution — Sequence Change, Substitution Models, and Rates
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-mola
keywords: [molecular_evolution, substitution_models, dN/dS, molecular_clock, amino_acid_substitutions, gene_family_evolution, molecular_convergence]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/09_MOLECULAR_AND_GENOMIC_EVOLUTION/33_molecular_evolution.md
document_type: document
last_reviewed: 2026-11-25
---

# Molecular Evolution — Sequence Change, Substitution Models, and Rates

## Abstract

Molecular evolutionary biology is the study of how DNA, RNA, and protein sequences change through time under the joint action of mutation, selection, drift, and linkage. It began with the protein-sequencing and DNA-hybridization work of the 1950s–60s and was given its theoretical basis by Zuckerkandl and Pauling's (1965) molecular clock and Kimura's (1968) neutral theory. This chapter introduces the structure of the field: the distinction between synonymous and nonsynonymous substitutions, the use of dN/dS to infer molecular adaptation and constraint, the mathematical architecture of nucleotide and amino-acid substitution models (JC69, K80, HKY, GTR, and their protein analogues), the theory and evidence for molecular clocks and rate variation, the fate of duplicated genes, and the major patterns of genome evolution. It also covers molecular convergence — the independent arrival at the same sequence solution — and the evidence that evolution operates under strong molecular constraints even when phenotypes diverge wildly. The chapter emphasizes the quantitative toolkit that makes sequence data legible: likelihood models, distance corrections, and the statistical tests that separate adaptive change from neutrality.

## Keywords

Molecular evolution; substitution models; dN/dS; molecular clock; neutral theory; gene duplication; molecular convergence; genome evolution

## 1. The Scope and Logic of Molecular Evolutionary Biology

### 1.1 What molecular evolution explains

Molecular evolution is the branch of evolutionary biology that seeks to explain and quantify change at the level of macromolecules: nucleotides, codons, amino acids, regulatory motifs, chromosome structures, and whole genomes. It sits at the intersection of genetics, biochemistry, phylogenetics, and population biology. Its core questions include: how fast do sequences change and does that rate vary among lineages and sites; which parts of the genome change are neutral, which are deleterious, and which are adaptive; how are duplicated genes retained or lost; and how do genomic architectures — order, copy number, regulatory logic — evolve?

A defining feature of the field is that molecular data provide an extraordinarily dense, quantitative fossil record. Every base pair is a trait whose state at each node of a phylogeny can be estimated, and millions of such traits accumulate in a single genome. This density converts many classical evolutionary questions into statistical problems about counts of change events, with formal models of substitution providing the link between observed differences and evolutionary processes.

### 1.2 Historical foundations

The intellectual origin of molecular evolution lies in three observations and one idea. The observations: proteins from different species differ in a measurable, roughly proportional way (Zuckerkandl & Pauling 1965); DNA hybridization revealed that genomes contain vast amounts of sequence with no obvious phenotype; and mutation rates could be measured directly in bacteria, viruses, and later humans. The idea was Zuckerkandl and Pauling's (1965) "molecular clock": if amino-acid substitutions accumulate at an approximately constant rate, then sequence difference is a proxy for time. Kimura (1968, 1983) supplied the theoretical foundation with the neutral theory, which predicted that most molecular change reflects the fixation of neutral alleles rather than adaptation. Ohno (1970) established the "junk DNA" perspective and argued for the centrality of gene duplication in genomic innovation; later refined by Susumu Ohno's successors and by Lynch's (2007) work on mutation and genome complexity. The Human Genome Project and next-generation sequencing converted these frameworks into genome-wide empirical programs (International Human Genome Sequencing Consortium 2001; Venter et al. 2001).

### 1.3 The layered structure of sequence evolution

Sequence evolution operates at several nested levels. At the nucleotide level, individual sites mutate and are fixed or lost. At the codon level, synonymous (silent) and nonsynonymous (replacement) changes are distinguished, because the genetic code makes some substitutions conservative by construction. At the protein level, amino-acid substitutions reshape function subject to physicochemical and structural constraints. At the gene level, duplication, loss, and regulatory rewiring generate novelty. At the chromosome and genome level, rearrangements, whole-genome duplication, and changes in gene order produce architectural diversity. Each level has its own models, but they are unified by the assumption that observed differences accumulate through stochastic processes whose rates can be modeled probabilistically.

## 2. Nucleotide Substitution Models

### 2.1 Why models are needed

Sequence data do not directly record the number of substitution events. Two sequences that differ at 30% of aligned sites have not necessarily experienced 0.30 substitutions per site, because multiple hits — two or more changes at the same site — erase earlier states. Substitution models correct for this saturation and, crucially, allow likelihood-based inference of tree topology, branch lengths, and parameters. A substitution model is a continuous-time Markov chain on the set of possible character states, with a rate matrix Q specifying instantaneous transition rates between states and a branch length t (usually expected substitutions per site) scaling exposure time.

The simplest models assume equal base frequencies (often π = 0.25 each for A, C, G, T), reversible changes (the rate of A→C equals C→A), and a single rate parameter. The Jukes–Cantor (JC69) model is the canonical example: all substitutions occur at rate μ, so Q has off-diagonal entries μ and diagonal entries −3μ. Despite its simplicity, JC69 remains useful as a null model and as a pedagogical benchmark.

### 2.2 K80 and the transition/transversion distinction

Kimura's two-parameter model (K80; Kimura 1980) introduces the empirical observation that transitions (purine↔purine, pyrimidine↔pyrimidine) occur more often than transversions (purine↔pyrimidine). This is because transitions, especially C→T at methylated CpG sites, are chemically more probable. K80 has two rate parameters, κ for transitions relative to transversions, giving Q with transition rate α and transversion rate β. The K80 model illustrated a general principle: adding biologically motivated parameters improves fit and reduces bias in branch-length estimation.

### 2.3 HKY and nucleotide-frequency asymmetry

Hasegawa, Kishino, and Yano's (1985) HKY model extends K80 by allowing unequal equilibrium base frequencies (π_A, π_C, π_G, π_T) and scaling transitions relative to transversions by κ. Real genomes almost never have equal base frequencies — GC content varies from ~20% in some AT-rich bacteria to >70% in many thermophiles and plants — so HKY is often the minimal adequate model for coding or noncoding DNA. Model selection among JC69, K80, HKY, and more complex models is typically performed by likelihood-ratio tests or information criteria (AIC/BIC) on alignment data.

### 2.4 GTR and the general reversible framework

The general time-reversible model (GTR; Tavare 1986) assigns a separate rate to each of the six unordered nucleotide pairs (A↔C, A↔G, A↔T, C↔G, C↔T, G↔T) and estimates equilibrium frequencies. GTR is the most commonly used DNA model in phylogenetics because it nests HKY, K80, and JC69 as special cases and captures most nucleotide compositional complexity. More elaborate models add among-site rate heterogeneity (a gamma-distributed rate multiplier across sites, the +Γ parameter) and invariant sites (+I), because functional constraint makes most sites slower than the mean. The combination GTR+Γ+I is the de facto standard for concatenated or single-gene alignments; software such as ModelFinder and jModelTest automate its selection. Modern phylogenomics sometimes employs non-reversible or nonstationary models to handle compositional heterogeneity across deep branches (e.g., across the root of the tree of life), where stationarity assumptions can mislead topology inference.

### 2.5 Properties of nucleotide models

All these models share a structure: a rate matrix Q with rows summing to zero, equilibrium frequencies π solving πQ = 0, and a transition-probability matrix P(t) = exp(Qt) giving the probability that a site is in state j at time t given state i at time 0. Branch lengths are usually expressed in expected substitutions per site; a branch of length 0.1 means an average of 0.1 substitutions per site along that branch. Because multiple hits inflate observed differences beyond true branch length, correcting distances require inverting P(t), which is why uncorrected p-distances saturate at deep divergence. A useful identity: for JC69, the expected number of substitutions per site k relates to observed proportion p of differing sites by p = 3/4(1 − e^{−4k/3}), so k = −3/4 ln(1 − 4p/3). This is the Jukes–Cantor correction, the simplest illustration of how models convert raw differences into evolutionary distances.

## 3. Codons, Synonymous and Nonsynonymous Substitutions, and dN/dS

### 3.1 The structure of the genetic code

The standard genetic code maps 61 sense codons to 20 amino acids, with three stop codons. Because the code is degenerate — most amino acids are encoded by two to six codons — many point mutations change a codon without changing the encoded amino acid. A synonymous (or silent) substitution preserves the amino acid; a nonsynonymous (or replacement) substitution changes it. Because synonymous sites are, on average, under weaker selective constraint, they evolve faster. This asymmetry is the foundation of nearly all tests of molecular adaptation.

### 3.2 The dN/dS ratio

Let dS be the number of synonymous substitutions per synonymous site and dN the number of nonsynonymous substitutions per nonsynonymous site, both normalized by the numbers of such sites in the sequence. Their ratio ω = dN/dS summarizes the dominant mode of selection on a gene or site:

- ω ≈ 1: neutral evolution of amino-acid changes (rare for whole genes, common for individual sites);
- ω < 1: purifying (negative) selection — nonsynonymous changes are removed, indicating functional constraint;
- ω > 1: positive (directional) selection — nonsynonymous changes are favored, indicating adaptation.

The quantities dN and dS are typically estimated jointly by maximum likelihood under a codon-substitution model that accounts for transition/transversion bias, codon frequencies, and among-site rate variation (e.g., the M-series models of Yang & Nielsen 2000, or the FUBAR/HyPhy framework of Murrell et al. 2013). Early estimators used the Nei–Gojobori (1986) method, which counts synonymous and nonsynonymous differences directly and applies a Jukes–Cantor-type correction; it remains common for quick analyses.

The normalization matters. A gene with many codons has many synonymous and nonsynonymous opportunities; dividing by site counts ensures that dN/dS is a rate ratio, not a count ratio. Modern implementations also estimate site-specific ω values, revealing that most genes contain a mixture of constrained and adaptive sites rather than a single ω.

### 3.3 Interpreting dN/dS in practice

Whole-gene dN/dS estimates are notoriously noisy when sequences are closely related (few substitutions) or very divergent (saturation). Branch-site and site models can detect episodic positive selection even when the average ω is below 1. Classic adaptive signals include: the major histocompatibility complex (MHC) genes, where pathogen-driven selection maintains polymorphism (Hughes & Nei 1988); reproductive proteins in animals; and viral genes under immune pressure, such as influenza hemagglutinin and HIV envelope. Conversely, most housekeeping genes have ω ≈ 0.1–0.3, reflecting strong purifying selection on protein function.

A subtlety is that dN/dS > 1 averaged over a gene is strong evidence of adaptation, but dN/dS < 1 does not prove neutrality of synonymous sites — codon usage bias, mRNA stability, and splicing constraints can make synonymous sites non-neutral (Sharp & Li 1987). The assumption that dS measures the neutral rate is therefore an approximation, contested when codon usage is biased or when selection acts on synonymous sites for reasons other than amino-acid identity.

### 3.4 Molecular adaptation and molecular constraints

Molecular adaptation is the fixation of mutations that improve fitness, typically detected as elevated dN/dS or as repeated, convergent amino-acid changes along independent lineages. Molecular constraints are the complementary pattern: regions of sequence under such strong purifying selection that almost any change is deleterious. Highly constrained sites include catalytic residues of enzymes, residues in protein cores that maintain folding, and sites involved in protein–protein interfaces. Constraints explain why some proteins are nearly invariant across billions of years — the histones, for example, are among the most conserved proteins known — while others, particularly immune and reproductive proteins, evolve rapidly.

The concept of constraint also links to robustness: proteins can tolerate many amino-acid substitutions without loss of function because of redundancy and buffering (Wagner 2008). This means that observed sequence conservation underestimates functional constraint; the absence of change is not the same as the absence of viable alternatives, since drift may simply not have sampled them. Conversely, rapid sequence divergence does not imply functional divergence — neutral drift can change sequence substantially while function is preserved (the "sequence–function decoupling" observed in many enzyme families).

## 4. Protein Sequence Evolution and Amino-Acid Models

### 4.1 Why amino-acid models differ from nucleotide models

Protein sequences evolve through substitution of one amino acid for another, governed by a 20-state (or 20+ states including gaps) Markov process. Unlike nucleotides, amino acids differ in physicochemical properties — charge, hydrophobicity, size, aromaticity — so substitutions are highly non-uniform. Leucine→isoleucine is common; tryptophan→anything is rare. Amino-acid substitution matrices encode these preferences.

### 4.2 Empirical matrices: PAM and BLOSUM

The Dayhoff PAM (Point Accepted Mutation) matrices (Dayhoff et al. 1978) were derived from closely related protein families and extrapolated to larger evolutionary distances. BLOSUM matrices (Henikoff & Henikoff 1992) were derived from conserved blocks in the BLOCKS database, weighting closely related sequences less, and BLOSUM62 is the standard for database searching. Both are empirical log-odds matrices whose entries reflect observed substitution frequencies relative to amino-acid frequencies. They are used for sequence alignment, phylogenetic distance estimation, and as the basis for mechanistic models.

### 4.3 Mechanistic amino-acid models

Modern phylogenetic inference uses parameterized amino-acid models that generalize PAM/BLOSUM. The Jones–Taylor–Thornton (JTT) model (Jones et al. 1992) and the WAG model (Whelan & Goldman 2001) are empirical models with a full 20×20 rate matrix estimated from large protein alignments, plus among-site rate heterogeneity (+Γ). The LG model (Le & Gascuel 2008) re-estimated rates from a much larger dataset and is widely used. More sophisticated models incorporate structural information: e.g., models that weight substitutions by residue burial, or the CAT model family (Lartillot & Philippe 2004), which assigns sites to a small number of rate categories reflecting different biochemical environments — a major improvement for deep phylogenies where site heterogeneity is extreme. As with nucleotide models, model selection via AIC/BIC is essential; LG+Γ or CAT approximations are current defaults for large protein datasets.

### 4.4 Indels and gaps

Insertions and deletions (indels) are a major class of protein and nucleotide change not captured by substitution-only models. Indels are rarer than substitutions per site but often more consequential, disrupting reading frames or removing domains. Treating gaps as a 21st character or as missing data affects branch-length estimation; sophisticated models treat indel evolution as a separate birth–death or TKF91-style process. Alignment uncertainty — the fact that the homology of sites is inferred, not observed — is a persistent source of error, especially at deep divergence where alignment becomes ambiguous.

## 5. Molecular Clocks and the Tempo of Molecular Evolution

### 5.1 The molecular clock hypothesis

Zuckerkandl and Pauling (1965) proposed that molecular evolution proceeds at a roughly constant rate, making sequence divergence a molecular clock. The strict clock assumes a constant substitution rate across lineages; the relaxed clock allows rate variation among branches, modeled as autocorrelated or uncorrelated lognormal rate multipliers (Drummond et al. 2006). Molecular-clock dating is the basis of timetrees — the dated phylogenies that now anchor much of evolutionary and biogeographic inference.

The clock is not a law but a statistical regularity. Rate heterogeneity is the rule: generation time, metabolic rate, population size, DNA repair efficiency, and selective regime all affect substitution rates. For example, rodents and primates have different rates per year partly due to generation-time differences; mitochondrial DNA typically evolves faster than nuclear DNA due to less efficient repair and smaller effective population size.

### 5.2 Quantifying rates and their variation

The molecular evolutionary rate r is typically expressed as substitutions per site per year (or per generation). If two lineages diverged t years ago and accumulated k substitutions per site along each branch, then under a strict clock the observed distance d ≈ 2rt, so t ≈ d/(2r). Rate variation is often modeled as lognormally distributed among lineages with variance σ²; the coefficient of variation of rates across the tree is a key parameter. Tools such as BEAST, MCMCtree, and r8s estimate divergence times jointly with the tree, using calibrations (fossils, biogeography, or known events) as priors.

The number of substitutions per site also depends on generation time and mutation rate per generation. A classic result is that the substitution rate per year scales roughly inversely with generation time, so organisms with long generations (elephants, some plants) accumulate fewer substitutions per year than short-generation organisms (rodents, bacteria). This "generation-time effect" is well documented but its magnitude varies among taxa and genomic compartments.

### 5.3 Rate variation among sites and lineages

Within a sequence, rates vary enormously by functional importance: fourfold-degenerate sites evolve fast, amino-acid-changing sites slow, and structural RNA sites are often the most constrained. The gamma distribution (or a mixture of rate categories) models this among-site heterogeneity; without it, deep nodes are underestimated because saturated fast sites contribute noise. Among lineages, rate shifts are common — adaptive bursts, population bottlenecks, changes in effective population size (Ne), and shifts in selective regime all alter rates. Detecting rate shifts is itself evidence of evolutionary change, as in the "molecular clock of morphological evolution" used to date speciation events.

## 6. Gene-Family Evolution

### 6.1 Duplication as the engine of novelty

Gene duplication is the most important source of raw material for evolutionary innovation (Ohno 1970; Lynch & Conery 2000). When a gene is duplicated, one copy can retain the ancestral function while the other is free to accumulate changes that would be deleterious in the original — the classic "duplication–degeneration–complementation" (DDC) model. Alternatively, both copies can diverge, leading to subfunctionalization (partition of ancestral functions) or neofunctionalization (one copy gains a novel function). The evolutionary fate of duplicates depends on population size: in small populations, slightly deleterious duplicates may fix by drift (the "duplicate preservation" hypothesis of Lynch & Conery 2000), whereas in large populations purifying selection is more efficient at removing redundancy.

### 6.2 Mechanisms and patterns of duplication

Duplications arise by unequal crossing over, retrotransposition (creating intronless retrogenes), whole-genome duplication, and tandem duplication. Tandem arrays (e.g., rRNA genes, histone genes, defensins) evolve by concerted evolution — gene conversion and unequal crossing over homogenize copies — producing "birth-and-death" dynamics where copies are continually created and lost. Gene families thus come in two broad evolutionary modes: concerted evolution (copies stay similar) and divergent evolution (copies differentiate). The choice depends on functional constraints: rRNA must remain uniform because it forms a single functional complex, while olfactory receptor genes diversify to expand ligand recognition.

### 6.3 Rates of gene-family turnover

Gene families expand and contract at taxon-specific rates. Rapidly evolving families include immune receptors (MHC, immunoglobulins), detoxification enzymes (cytochrome P450), and sensory receptors (olfactory receptors). These families are often lineage-specific expansions, reflecting ecological adaptation. Conversely, core housekeeping families (ribosomal proteins, RNA polymerase subunits) are nearly invariant in copy number across eukaryotes. Copy-number variation is increasingly recognized as a major source of phenotypic diversity, with gene dosage effects contributing to disease and adaptation.

## 7. Genome Evolution: Rates, Architecture, and Patterns

### 7.1 Molecular evolutionary rates across the genome

Different genomic compartments evolve at different rates. Noncoding DNA generally evolves faster than coding DNA because it is under weaker constraint. Within coding DNA, synonymous sites evolve faster than nonsynonymous sites. Regulatory regions evolve rapidly in sequence but are highly constrained in function — many enhancers show low sequence conservation yet preserve activity (the "enhancer turnover" phenomenon; see comparative genomics, Chapter 34). Transposable elements evolve by their own rules, with burst dynamics and host-genome coevolution (e.g., the role of transposons in centromere and regulatory innovation).

### 7.2 Genome size and the C-value paradox

Genome size (the C-value) varies over four orders of magnitude among eukaryotes and does not correlate well with organismal complexity — the C-value paradox. Much of the variation is due to repetitive DNA, introns, and transposable elements rather than gene number. Genome size evolves by gains and losses of repetitive elements, whole-genome duplication, and deletion bias. Prokaryotic genomes are typically compact (0.5–10 Mb) and gene-dense, while eukaryotic genomes range from ~10 Mb in microsporidian parasites to ~130 Gb in some salamanders. The causes of genome size variation are debated: some argue for selection on replication cost (favoring small genomes in microbes), others for drift in small populations allowing genome bloat (Lynch 2007), and still others for adaptive genome expansion in response to environmental complexity.

### 7.3 Whole-genome duplication and paleopolyploidy

Whole-genome duplication (WGD) has occurred repeatedly in eukaryotic evolution, including two rounds in early vertebrate ancestry (the "2R hypothesis"; Ohno 1970) and independent duplications in plants, yeasts, and teleost fish. WGD creates massive gene redundancy, providing substrate for innovation. After WGD, most duplicated genes are lost, but retained duplicates often show functional divergence — e.g., the vertebrate Hox clusters, which were duplicated and diversified after the 2R events, and many metabolic genes that were retained in duplicate to increase flux capacity. The signature of ancient WGD is detectable as "paralogons" — duplicated chromosomal segments with conserved gene order — and by the age distribution of gene duplicates showing a spike at the WGD time.

### 7.4 Genome reduction and streamlining

Some lineages undergo dramatic genome reduction. Obligate intracellular parasites and endosymbionts (e.g., Mycoplasma, Buchnera, mitochondria, plastids) lose genes for functions provided by the host, resulting in tiny genomes (some <1 Mb) with high coding density. Genome streamlining in free-living bacteria (e.g., Prochlorococcus, Pelagibacter) is driven by selection for efficient replication in nutrient-poor environments, eliminating nonessential genes and intergenic DNA. The fate of genomes thus ranges from expansion by duplication and transposon accumulation to contraction by deletion and streamlining, depending on population size, lifestyle, and selection.

### 7.5 Molecular evolutionary rates and genome evolution

The rate of molecular evolution is itself a genomic trait. Mutation rate per generation varies by orders of magnitude across taxa and is a key determinant of evolvability. High mutation rates (e.g., in HIV, ~10^-3 per site per replication) generate diversity for immune escape but also impose a mutational load; low mutation rates (e.g., in many bacteria, ~10^-10 per site per generation) preserve genome integrity. The mutation rate itself evolves — mutator alleles in bacteria can increase adaptability in changing environments but are costly in stable ones (Sniegowski et al. 1997). Genome architecture, including chromosome number, ploidy, and recombination rate, also evolves and affects the efficiency of selection and the accumulation of deleterious mutations.

## 8. Molecular Convergence

### 8.1 Defining molecular convergence

Molecular convergence is the independent evolution of the same or similar molecular solution in unrelated lineages. It ranges from identical amino-acid substitutions at the same sites (e.g., the parallel evolution of echolocation in bats and whales, where hearing genes show convergent changes) to convergent regulatory programs (e.g., the independent evolution of similar camouflage patterns via the same pigment pathways). Molecular convergence is powerful evidence that adaptation is constrained — that there are limited "solutions" to common environmental problems — and it also reveals which changes are functionally important.

### 8.2 Mechanisms and detection

Convergence can arise by several mechanisms: (1) parallel evolution — the same mutation arising independently; (2) convergent evolution — different mutations producing the same functional outcome; (3) ancestral polymorphism — shared standing variation; and (4) horizontal gene transfer — acquisition of the same gene from a common donor. Detecting convergence requires phylogenetic context: sites that change repeatedly along independent branches, especially to the same amino acid, are candidate convergent sites. Statistical tests (e.g., the "convergent amino-acid substitution" tests of Ceulemans & Frost 2015) quantify whether observed convergence exceeds chance expectation given the tree and substitution model.

Classic examples include the independent evolution of antibiotic resistance in bacteria (often the same point mutations in rpoB, gyrA, and other targets), convergent loss of function in cavefish vision genes, and the repeated evolution of similar beak shapes in Darwin's finches associated with convergent changes in developmental genes (e.g., ALX1, HMGA2). The prevalence of convergence suggests that molecular evolution is more predictable than a purely stochastic process would imply, though the degree of predictability varies among traits and environments.

## 9. Synthesis and Frontiers

Molecular evolution has matured from a descriptive catalog of sequence differences into a quantitative science of rates, constraints, and adaptation. Substitution models provide the mathematical machinery to infer history from sequence; dN/dS and related tests detect adaptation; gene-family dynamics explain the origin of novelty; and genome-level patterns reveal the interplay of duplication, loss, and architectural change. The field's central tension remains the balance between neutrality and selection — how much of molecular diversity is adaptive, how much is drift, and how much is constrained by biochemistry and architecture. The answer increasingly appears to be "all three, in different proportions in different genomic compartments and different taxa." As genomic data expand to thousands of species and single-cell resolution, molecular evolution is poised to connect sequence change to phenotypic evolution at unprecedented detail, provided that the statistical models keep pace with the data.

## References Cited (selected)

Ceulemans, T., & Frost, D. R. 2015. A Bayesian approach to the evolution of multisite molecular convergence. Evolution 69: 2224–2239.
Dayhoff, M. O., Schwartz, R. M., & Orcutt, B. C. 1978. A model of evolutionary change in proteins. In Atlas of Protein Sequence and Structure, vol. 5, suppl. 3, pp. 345–352. National Biomedical Research Foundation.
Drummond, A. J., Ho, S. Y. W., Phillips, M. J., & Rambaut, A. 2006. Relaxed phylogenetics and dating with confidence. PLoS Biology 4: e88.
Hasegawa, M., Kishino, H., & Yano, T.-A. 1985. Dating the human-ape splitting by a molecular clock of mitochondrial DNA. Journal of Molecular Evolution 22: 160–174.
Henikoff, S., & Henikoff, J. G. 1992. Amino acid substitution matrices from protein blocks. Proceedings of the National Academy of Sciences USA 89: 10915–10919.
Hughes, A. L., & Nei, M. 1988. Pattern of nucleotide substitution at major histocompatibility complex class I loci reveals overdominant selection. Nature 335: 167–170.
International Human Genome Sequencing Consortium. 2001. Initial sequencing and analysis of the human genome. Nature 409: 860–921.
Jones, D. T., Taylor, W. R., & Thornton, J. M. 1992. The rapid generation of mutation data matrices from protein sequences. Computer Applications in the Biosciences 8: 275–282.
Kimura, M. 1968. Evolutionary rate at the molecular level. Nature 217: 624–626.
Kimura, M. 1983. The Neutral Theory of Molecular Evolution. Cambridge University Press.
Kimura, M. 1980. A simple method for estimating evolutionary rates of base substitutions through comparative studies of nucleotide sequences. Journal of Molecular Evolution 16: 111–120.
Lartillot, N., & Philippe, H. 2004. A Bayesian mixture model for across-site heterogeneities in the amino-acid replacement process. Molecular Biology and Evolution 21: 1095–1109.
Le, S. Q., & Gascuel, O. 2008. A new amino acid replacement matrix for estimating phylogenetic distances. Molecular Biology and Evolution 25: 1307–1320.
Lynch, M. 2007. The Origins of Genome Architecture. Sinauer.
Lynch, M., & Conery, J. 2000. The evolutionary fate and consequences of duplicate genes. Science 290: 1151–1155.
Murrell, B., Moola, S., Mabey, D., Weighill, T., & Scheffler, K. 2013. High-throughput phylogenetic inference using adaptive FDR. Bioinformatics 29: 1229–1235.
Nei, M., & Gojobori, T. 1986. Simple methods for estimating the numbers of synonymous and nonsynonymous nucleotide substitutions. Molecular Biology and Evolution 3: 418–426.
Ohno, S. 1970. Evolution by Gene Duplication. Springer.
Sharp, P. M., & Li, W.-H. 1987. The codon adaptation index — a measure of directional synonymous codon usage bias, and its potential applications. Nucleic Acids Research 15: 1281–1295.
Sniegowski, P. D., Gerrish, P. J., & Johnson, T. 1997. The evolution of mutation rates: separating causes from consequences. Trends in Ecology & Evolution 12: 346–351.
Tavaré, S. 1986. Some probabilistic and statistical problems in the analysis of DNA sequences. In Molecular Evolution, pp. 57–86. Princeton University Press.
Venter, J. C., et al. 2001. The sequence of the human genome. Science 291: 1304–1351.
Wagner, A. 2008. Robustness and evolvability in living systems. Princeton University Press.
Whelan, S., & Goldman, N. 2001. A general empirical model of protein evolution derived from multiple protein families using a maximum-likelihood approach. Molecular Biology and Evolution 18: 691–699.
Yang, Z., & Nielsen, R. 2000. Estimating synonymous and nonsynonymous substitution rates under realistic evolutionary models. Molecular Biology and Evolution 17: 32–43.
Zuckerkandl, E., & Pauling, L. 1965. Evolutionary divergence and convergence in proteins. In Evolving Genes and Proteins, pp. 97–166. Academic Press.
