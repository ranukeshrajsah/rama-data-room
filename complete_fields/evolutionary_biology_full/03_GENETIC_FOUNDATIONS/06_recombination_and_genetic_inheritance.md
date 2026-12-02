---
domain_id: EV-II-006
title: Recombination and Genetic Inheritance
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-gena
keywords: [Mendelian inheritance, recombination, linkage disequilibrium, quantitative genetics, epistasis, heritability, genomic imprinting]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/03_GENETIC_FOUNDATIONS/06_recombination_and_genetic_inheritance.md
document_type: document
last_reviewed: 2026-11-25
---

# Recombination and Genetic Inheritance







## Abstract

Genetic inheritance is the transmission of heritable information from parents to offspring, and recombination is the process by which parental genomes are reshuffled to produce novel combinations. This chapter covers the classical and molecular foundations of inheritance: Mendel's laws of segregation and independent assortment and their evolutionary significance; the concepts of dominance, alleles, genotypes, phenotypes, and gene expression; meiotic recombination and crossing over; linkage and linkage disequilibrium; sex-linked inheritance; polygenic and quantitative inheritance; maternal, cytoplasmic, and genomic imprinting effects; epistasis and pleiotropy; incomplete penetrance and variable expressivity; and the quantitative framework of heritability and its limitations. We emphasize throughout how these mechanisms generate, maintain, and decompose genetic variation—the substrate upon which selection, drift, and other evolutionary forces act—and how modern genomic methods have transformed classical concepts into precise, measurable quantities.

## Keywords

Mendelian inheritance, recombination, linkage disequilibrium, quantitative genetics, epistasis, heritability, imprinting

## 1. Mendelian Inheritance: The Classical Framework

### 1.1 Mendel's experiments and laws

Gregor Mendel's 1866 experiments on pea plants established the particulate basis of heredity. By crossing true-breeding lines and tracking traits across generations, Mendel inferred two laws: (1) the Law of Segregation—alleles separate during gamete formation so each gamete carries one allele per locus; and (2) the Law of Independent Assortment—alleles at different loci segregate independently, provided they are on different chromosomes or far apart on the same chromosome. These laws predict the 3:1 phenotypic ratio in F₂ monohybrid crosses and the 9:3:3:1 ratio in F₂ dihybrid crosses. Mendel's work was rediscovered in 1900 by de Vries, Correns, and Tschermak, founding modern genetics.

### 1.2 Evolutionary significance of Mendelism

Mendelian inheritance has profound evolutionary implications. Segregation ensures that offspring receive a random half of each parent's genome, generating variation even among siblings; independent assortment shuffles alleles across loci, breaking up combinations and creating novel genotypes. These processes maintain genetic variation within populations—the raw material for selection—while recombination (see §4) further reshuffles variation. Without segregation and assortment, asexual reproduction would produce identical offspring and populations would lack the variation needed to adapt; the evolution of sex and meiosis is thus a major evolutionary puzzle whose solution likely involves the benefits of recombination (Fisher 1930; Maynard Smith 1978).

## 2. Dominance, Recessiveness, and Gene Expression

### 2.1 Dominance relationships

Dominance describes the relationship between alleles at a locus: a dominant allele produces a phenotype even in heterozygotes, while a recessive allele produces a phenotype only when homozygous. Complete dominance is common but not universal; incomplete dominance produces intermediate phenotypes (e.g., pink flowers from red × white), and codominance produces both phenotypes simultaneously (e.g., AB blood type). Dominance is not a property of the allele per se but of the genotype-phenotype mapping; it can evolve (e.g., dominance modifiers) and differs between environments.

### 2.2 Alleles, genotypes, and phenotypes

An allele is a variant form of a gene; a genotype is the combination of alleles at a locus (e.g., AA, Aa, aa); a phenotype is the observable trait. The mapping from genotype to phenotype is mediated by gene expression, development, and environment. Multiple alleles can exist at a locus (e.g., ABO blood group has three alleles: Iᴬ, Iᴮ, i), and allele frequencies in populations are shaped by mutation, selection, drift, and migration. Genotype frequencies in a randomly mating population follow Hardy–Weinberg equilibrium (p² + 2pq + q² = 1), a null model that provides a baseline for detecting evolutionary forces.

### 2.3 Gene expression and penetrance

Gene expression determines how genotype maps to phenotype. Expression can be constitutive or regulated; penetrance is the probability that a genotype produces the associated phenotype (complete penetrance = always, incomplete penetrance = sometimes). Variable expressivity refers to the range of phenotypic severity among individuals with the same genotype. These concepts matter evolutionarily because they determine the effective strength of selection on a genotype: a highly penetrant, consistent phenotype is strongly selected; a low-penetrance, variable phenotype is weakly selected.

### 2.4 Reaction norms and phenotypic plasticity

The phenotype produced by a genotype depends on the environment through the reaction norm—the function mapping environments to phenotypes. Plasticity—environmentally induced phenotypic change without genetic change—can buffer populations against environmental variation (phenotypic buffering) or facilitate adaptation (if plasticity is aligned with selection). Reaction norms evolve: populations adaptively shift their norms in response to selection, and the slope and curvature of the norm itself is a heritable trait. Plasticity complicates heritability estimation because Vₚ includes environmental variance that may itself be genetically determined (genetic variance in plasticity), blurring the Vɢ/Vᴇ partition.

### 2.5 Norms of reaction and canalization

Canalization—the reduction of phenotypic variance despite genetic or environmental perturbation—is the opposite of plasticity and is thought to evolve under stabilizing selection to buffer development against noise. Waddington's concept of the epigenetic landscape described development as a ball rolling into valleys (attractors); canalization deepens valleys, making phenotypes robust. Cryptic genetic variation—genetic differences that produce no phenotypic effect under normal conditions but can be revealed by stress or mutation—accumulates in canalized systems and provides a reservoir of evolutionary potential: when canalization breaks down under novel conditions, cryptic variants are exposed to selection. This "genetic capacitance" mechanism, demonstrated in *Drosophila* Hsp90 experiments (Rutherford & Lindquist 1998), illustrates how developmental buffering can store variation for later use.

## 3. Independent Assortment and Linkage

### 3.1 Independent assortment

Mendel's second law holds for loci on different chromosomes or far apart on the same chromosome: alleles segregate independently, producing all combinations of parental alleles in gametes with equal probability. Independent assortment generates 2ⁿ possible gamete types from n heterozygous loci, vastly increasing genetic variation. It is a consequence of the random orientation of homologous chromosome pairs at metaphase I of meiosis.

### 3.2 Linkage and recombination

Loci on the same chromosome are physically linked and tend to be inherited together. The frequency of recombination between two loci depends on their physical distance and the number of crossovers between them. Recombination frequency r ranges from 0 (complete linkage) to 0.5 (unlinked, independent assortment). Linkage maps assign loci to chromosomes based on recombination frequencies; modern genomics uses physical maps (base-pair distances) and measures recombination directly.

### 3.3 Recombination fractions and mapping functions

The relationship between recombination frequency and map distance is nonlinear because multiple crossovers between loci can cancel out (two-strand double crossovers restore parental combinations). Mapping functions (Haldane 1919; Kosambi 1944) correct for this: the Haldane function assumes no interference (crossover positions independent), while the Kosambi function incorporates interference empirically. Recombination fractions plateau at 0.5 for distant loci, meaning recombination frequency cannot distinguish loci that are far apart on the same chromosome from loci on different chromosomes—only physical maps or three-point crosses can resolve this. The accuracy of linkage maps depends on marker density, sample size, and the assumption of no segregation distortion; modern high-density SNP maps have largely superseded classical linkage mapping but retain the same underlying logic.

## 4. Meiotic Recombination and Crossing Over

### 4.1 Mechanism of crossing over

Meiotic recombination occurs during prophase I of meiosis, when homologous chromosomes pair (synapsis) and exchange segments via crossing over. The molecular mechanism involves programmed double-strand breaks (DSBs) introduced by the Spo11 protein, resection, strand invasion of the homologous chromosome, and resolution of Holliday junctions. Crossovers result in reciprocal exchange of chromosome segments between homologs, producing recombinant chromatids. The number and distribution of crossovers are regulated: at least one crossover per chromosome arm is required for proper segregation (the "obligate crossover"), and crossovers are spaced apart by interference.

### 4.2 Evolutionary significance of recombination

Recombination is a double-edged sword for evolution. It generates novel allele combinations, allowing beneficial mutations to be brought together and deleterious mutations to be purged (the "Hill–Robertson effect"—linkage between loci reduces the efficiency of selection on each). Recombination also breaks down co-adapted gene complexes and can impede local adaptation. The evolutionary maintenance of sex and recombination remains a major puzzle: theoretical models (Fisher 1930; Maynard Smith 1978; Otto & Lenormand 2002) suggest recombination is favored because it allows populations to respond to changing environments and escape parasite pressure (the Red Queen hypothesis), but the balance of costs and benefits varies among taxa and environments.

### 4.3 Recombination rate variation and its evolution

Recombination rate is itself a heritable, evolvable trait that varies enormously across taxa and genomic regions. Recombination is concentrated in hotspots—short regions where crossover probability is orders of magnitude higher than background—whose positions are determined by the histone modification H3K4me3 and the PRDM9 protein in mammals, whose DNA-binding specificity evolves rapidly and drives hotspot turnover. Recombination rate correlates with GC content, gene density, and centromere proximity, and it evolves under selection: populations adaptively shift recombination rates in response to selection on linked loci, and recombination suppressors (e.g., inversions) can spread by "recombination load" reduction. The evolution of recombination rate is thus a feedback loop: recombination shapes genome architecture, which shapes recombination, which shapes genome evolution.

## 5. Linkage Disequilibrium

### 4.4 Gene conversion and non-reciprocal transfer

Meiotic recombination is not always reciprocal: gene conversion transfers a short segment of sequence from one homolog to the other without exchanging flanking markers, producing a 3:1 or 4:0 segregation ratio at the converted site. Gene conversion is a major force in molecular evolution—it homogenizes duplicated sequences (concerted evolution of rRNA gene arrays), creates biased substitution patterns (GC-biased gene conversion can drive GC content upward independently of selection), and generates de novo mutations at recombination hotspots. In fungi and other organisms where recombination is frequent, gene conversion can be a significant mutational force; its role in mammals is smaller but non-zero, particularly at recombination hotspots.

### 5.1 Definition and measurement

Linkage disequilibrium (LD) is the non-random association of alleles at different loci: the frequency of haplotype AB differs from the product of allele frequencies p(A)p(B). LD is measured by D (the covariance), D′ (normalized by maximum possible LD), and r² (correlation coefficient). LD arises from linkage, selection, drift, mutation, and population structure; it decays over time at a rate proportional to recombination rate and inversely proportional to effective population size.

### 5.2 LD and evolution

LD is a powerful tool for mapping genes and detecting selection. Long-range LD indicates recent selection or low recombination; short-range LD reflects older history. Selective sweeps create characteristic LD patterns (long haplotypes around selected loci); balancing selection maintains LD between advantageous alleles. LD also complicates association studies (GWAS) because causal variants are correlated with neighboring variants, making it difficult to identify the true causal locus. Understanding LD is essential for interpreting genomic data and for reconstructing evolutionary history.

### 5.3 LD decay and its determinants

LD decays over time at a rate proportional to recombination rate and inversely proportional to effective population size: E[r²] ≈ 1/(1 + 4Nₑc) for unlinked loci, where c is recombination rate. In large populations, LD decays rapidly (within tens of kilobases); in small populations or recently bottlenecked populations, LD extends over megabases. This relationship is used to estimate effective population size from LD patterns and to date selective sweeps (longer LD implies more recent selection). LD also reflects population structure: admixture between diverged populations creates long-range LD between ancestry-informative markers, which can be exploited to map ancestry and detect local adaptation. The spatial distribution of LD across genomes is non-uniform—recombination deserts (e.g., around centromeres) maintain high LD, while recombination hotspots break it down—creating a mosaic of LD blocks that shapes both evolution and association mapping.

## 6. Segregation and Its Evolutionary Consequences

### 6.1 Mendelian segregation

Segregation is the separation of homologous chromosomes (and their alleles) during meiosis I, producing gametes that each carry one allele per locus. Mendelian segregation is the default mode of inheritance for nuclear genes in diploid organisms; it ensures that each parent contributes half its genome to offspring. Segregation distortion—non-Mendelian ratios—arises from meiotic drive, gametic selection, or zygotic selection, and can drive rapid evolution (e.g., selfish genetic elements that bias segregation in their favor).

### 6.2 Non-Mendelian segregation

Segregation can be distorted by genetic elements that manipulate the meiotic machinery: segregation distorters (SD) in *Drosophila*, t-haplotype drive in mice, B chromosomes in plants, and transposable elements that insert into centromeres. These elements are examples of "selfish DNA" that spread despite reducing organismal fitness—a conflict between levels of selection (gene vs. individual vs. group) that is a major theme in evolutionary genetics.

## 7. Sex-Linked Inheritance

### 7.1 X-linked and Y-linked inheritance

Genes on sex chromosomes show distinctive inheritance patterns. X-linked genes are present in two copies in females (XX) and one copy in males (XY), so recessive X-linked alleles are expressed in males but masked in females (e.g., color blindness, hemophilia). Y-linked genes are present only in males and show strict patrilineal inheritance. Sex linkage affects the effective population size of sex-linked loci (X-linked loci have 3/4 the effective size of autosomal loci) and their response to selection and drift.

### 7.2 Sex chromosomes and dosage compensation

Sex chromosomes require dosage compensation to equalize gene expression between sexes. In mammals, one X chromosome in females is inactivated (lyonization), forming a Barr body; in *Drosophila*, the single male X is hypertranscribed; in nematodes, both male X chromosomes are repressed. Dosage compensation mechanisms evolve rapidly and differ fundamentally among taxa, providing a system for studying the evolution of regulatory mechanisms. Sex-linked genes escape or evade dosage compensation at different rates, creating sex-biased expression patterns that may contribute to sexual dimorphism and sex-specific selection. The degeneration of Y/W chromosomes and the evolution of dosage compensation are linked processes driven by the suppression of recombination between sex chromosomes.

### 7.3 Sex chromosome evolution

Sex chromosomes evolve from autosomes through a process of differentiation: recombination between sex chromosomes is suppressed, leading to divergence and degeneration of the Y (or W) chromosome. This process, documented in *Drosophila*, mammals, birds, and other taxa, illustrates how recombination suppression can drive genomic differentiation and speciation. Sex-linked genes can also experience different selection pressures than autosomal genes (e.g., sexual selection on male traits) and can be hotspots for adaptive evolution.

## 8. Polygenic and Quantitative Inheritance

### 8.1 Polygenic traits

Most complex traits are influenced by many loci (polygenic) plus environmental factors. Quantitative genetics treats these traits statistically, using the variance components model: Vₚ = Vɢ + Vᴇ + Vɢₓᴇ + Vₑ, where Vₚ is phenotypic variance, Vɢ is genetic variance, Vᴇ is environmental variance, and Vɢₓᴇ is genotype-environment interaction. Genetic variance is further partitioned into additive (Vₐ), dominance (Vᴅ), and epistatic (Vᵢ) components. Additive variance is the primary substrate for selection response because it is transmitted predictably to offspring.

### 8.2 Heritability and its limits

Heritability (h²) is the proportion of phenotypic variance due to genetic variance: h² = Vɢ/Vₚ (broad-sense) or h² = Vₐ/Vₚ (narrow-sense). Narrow-sense heritability predicts response to selection (the breeder's equation: R = h²S). However, heritability is a population-specific, environment-specific quantity, not a property of the trait or individual; it does not measure the degree to which a trait is "genetic" in a causal sense, and it does not imply immutability. High heritability does not mean a trait cannot be changed by environment; low heritability does not mean a trait is not genetic. Misinterpretation of heritability is a common error in both science and public discourse.

### 8.3 Genotype–environment interaction and norms of reaction

Genotype–environment interaction (G×E) occurs when the phenotypic effect of a genotype depends on the environment. G×E is ubiquitous—most traits show some environmental sensitivity—and it complicates heritability estimation because the same genotype can produce different phenotypes in different environments. G×E can be adaptive (populations evolve different norms of reaction in different environments) or maladaptive (genotypes that perform well in one environment fail in another). The evolution of G×E is shaped by selection: populations exposed to variable environments evolve plasticity or evolve specialist genotypes, depending on the reliability of environmental cues. Understanding G×E is essential for predicting evolutionary responses to environmental change, which is increasingly relevant under anthropogenic climate change.

### 8.4 The breeder's equation and its assumptions

The breeder's equation (R = h²S) predicts the response to selection as the product of selection differential (S) and narrow-sense heritability. It assumes: (1) no genotype-environment correlation; (2) no genotype-environment interaction; (3) random mating; (4) no change in allele frequencies during selection; (5) additive gene action predominates; (6) no selection on correlated traits. In practice, these assumptions are often violated: selection on one trait can produce correlated responses in others (indirect selection), and gene-environment interactions can make heritability environment-specific. The equation also assumes that the genetic variance remains constant across generations, which is false when selection changes allele frequencies or when inbreeding changes variance. Despite these limitations, the breeder's equation remains a useful approximation and a foundation of quantitative genetics.

## 9. Maternal, Cytoplasmic, and Imprinted Inheritance

### 9.1 Maternal and cytoplasmic inheritance

Some traits are inherited through the maternal cytoplasm rather than the nucleus: mitochondrial DNA (mtDNA) is maternally inherited in most animals; chloroplast DNA shows varied inheritance in plants; endosymbiotic bacteria (e.g., *Wolbachia* in insects) are maternally transmitted. Cytoplasmic inheritance produces non-Mendelian patterns (no segregation, no recombination in animals) and can conflict with nuclear genes (e.g., mitochondrial–nuclear incompatibilities contribute to speciation). Cytoplasmic inheritance is particularly important in plants, where chloroplast genes affect photosynthesis and are transmitted through seeds.

### 9.2 Genomic imprinting

Genomic imprinting is parent-of-origin-specific gene expression: some genes are expressed only from the paternal allele, others only from the maternal allele. Imprinting affects ~100–200 genes in mammals, including growth regulators (*IGF2* paternally expressed, *H19* maternally expressed) and behavior genes. Imprinting arises from differential DNA methylation established in the germline and erased/re-established each generation. It represents a conflict between parental genomes (paternal genes favoring offspring growth, maternal genes favoring resource allocation) and between parent and offspring—a form of genomic conflict that shapes development and evolution.

### 9.3 Uniparental inheritance and organelle genomes

Organelle genomes—mitochondrial DNA (mtDNA) and chloroplast DNA—are typically inherited uniparentally: mtDNA is maternally inherited in most animals (with rare paternal leakage), while chloroplast inheritance varies in plants (maternal, paternal, or biparental). Uniparental inheritance makes organelle genomes effectively haploid, exposing recessive deleterious mutations to selection and accelerating their purging—but also enabling Muller's ratchet (irreversible accumulation of deleterious mutations in non-recombining genomes). Organelle genomes recombine in some taxa (e.g., plants, some fungi) but not in most animals, contributing to their high mutation rates and rapid divergence. Mitochondrial–nuclear incompatibilities are a major mechanism of speciation: coevolved mitonuclear gene pairs diverge in isolated populations, and hybrids suffer fitness costs when nuclear and mitochondrial genomes are mismatched.

## 10. Epistasis and Pleiotropy

### 10.1 Epistasis

Epistasis is the interaction between genes: the effect of one gene depends on the genotype at another locus. Epistasis can be masking (one gene hides the effect of another), synergistic (effects amplify), or antagonistic (effects cancel). Epistasis complicates the genotype-phenotype mapping and can constrain evolution by creating fitness valleys that must be crossed. However, epistasis also creates opportunities for adaptation: sign epistasis (where the fitness effect of a mutation depends on genetic background) can maintain polymorphism and facilitate the fixation of beneficial mutations.

### 10.2 Pleiotropy

Pleiotropy is the phenomenon where a single gene affects multiple traits. Pleiotropy is ubiquitous—most genes affect multiple phenotypic aspects—and it constrains evolution because a mutation beneficial for one trait may be deleterious for another. Pleiotropic constraints are a major reason why adaptive evolution is often slow or constrained; they also underlie trade-offs (e.g., between growth and reproduction, between immunity and autoimmunity). Understanding pleiotropy is essential for predicting evolutionary trajectories and for interpreting the genetic basis of complex traits.

### 10.3 Epistasis and the fitness landscape

Epistasis shapes the fitness landscape—the mapping from genotype to fitness. When epistasis is pervasive, the landscape becomes rugged: multiple local optima separated by fitness valleys that selection cannot easily cross. This has implications for evolvability: populations may become trapped on suboptimal peaks (historical contingency), and the path to adaptation depends on which mutations are accessible. Sign epistasis—where the fitness effect of a mutation depends on genetic background—can maintain polymorphism (e.g., antibiotic resistance mutations that are beneficial only in certain genetic contexts) and facilitate the fixation of combinations of mutations that would be deleterious individually. Epistasis is also central to hybrid incompatibility: Bateson–Dobzhansky–Muller incompatibilities arise when alleles at different loci interact deleteriously in hybrids, contributing to reproductive isolation and speciation.

## 11. Incomplete Penetrance and Variable Expressivity

### 11.1 Incomplete penetrance

Incomplete penetrance means that a genotype does not always produce the expected phenotype; some individuals with the disease genotype remain unaffected. Penetrance can depend on genetic background (modifier genes), environment, stochastic developmental events, or epigenetic factors. Incomplete penetrance complicates genetic counseling and association studies, and it reflects the complexity of the genotype-phenotype mapping.

### 11.2 Variable expressivity

Variable expressivity means that individuals with the same genotype show varying degrees of the phenotype. Expressivity can range from mild to severe and may correlate with environment or other genetic factors. Both incomplete penetrance and variable expressivity illustrate that genotype does not determine phenotype deterministically; the mapping is probabilistic and context-dependent, which has implications for selection (selection acts on phenotypes, not genotypes) and for evolutionary prediction.

### 11.3 Threshold traits and liability

Many traits—disease susceptibility, behavioral traits—are threshold traits: the phenotype appears only when an underlying liability exceeds a threshold. Liability is determined by genetic and environmental factors; the distribution of liability in a population is often continuous, but the observed phenotype is binary (affected/unaffected). Threshold models underpin quantitative genetics of disease: a threshold trait can have high heritability of liability even though the observed trait is binary. This framework reconciles the apparent discreteness of disease with the continuity of underlying genetic risk, and it explains why disease prevalence can change rapidly with environment (e.g., changes in diet or toxins shift the liability distribution across the threshold).

## 12. Heritability: Quantitative Framework and Limitations

### 12.1 Estimating heritability

Heritability is estimated from family studies (parent-offspring regression, twin studies), from experimental designs (clonal replication, recombinant inbred lines), or from genomic data (GREML, SNP-based heritability). Each method has assumptions and limitations: twin studies assume equal environments for monozygotic and dizygotic twins; family studies assume random mating; genomic methods assume linkage disequilibrium between markers and causal variants.

### 12.2 Limitations and misconceptions

Heritability estimates are not fixed properties of traits; they vary across populations and environments. High heritability does not mean a trait is immutable—environmental interventions can still produce large changes. Low heritability does not mean a trait is "not genetic"—it may reflect high environmental variance or gene-environment interaction. Heritability also does not partition causation cleanly: a highly heritable trait can be strongly influenced by environment in specific contexts, and a low-heritability trait can have strong genetic effects that are masked by environmental variation. The breeder's equation (R = h²S) predicts response to selection only under specific assumptions (no genotype-environment correlation, no change in allele frequencies, etc.) and can fail dramatically in natural populations.

### 12.3 Genomic prediction and modern heritability

Modern genomics has transformed heritability estimation: SNP-based heritability (GREML) uses genome-wide markers to estimate the proportion of phenotypic variance explained by all genotyped SNPs, revealing that most complex traits have substantial "SNP heritability" even when individual GWAS loci explain little variance. Genomic prediction uses genome-wide markers to predict phenotypes or breeding values, enabling selection without pedigree information. These methods have limitations: they assume linkage disequilibrium between markers and causal variants, they can be biased by population structure and relatedness, and they may miss rare variants and structural variants. Nevertheless, they represent a major advance in quantifying the genetic basis of complex traits and predicting evolutionary dynamics.

## 13. Conclusion: Inheritance as the Architecture of Variation

Genetic inheritance—through Mendelian segregation, independent assortment, meiotic recombination, linkage, sex linkage, polygenic effects, cytoplasmic transmission, imprinting, epistasis, and pleiotropy—determines how genetic variation is transmitted, reshuffled, and expressed across generations. These mechanisms collectively generate the genetic variation upon which selection acts, and their quantitative characterization (heritability, genetic variance components, linkage disequilibrium) allows us to predict evolutionary dynamics. Understanding inheritance is thus essential for understanding evolution: it defines the rules by which variation is inherited, the constraints on its transmission, and the channels through which it flows from one generation to the next.
