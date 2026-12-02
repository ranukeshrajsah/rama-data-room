---
domain_id: EV-III-010
title: Genetic Drift
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-mecha
keywords: [genetic_drift, effective_population_size, founder_effect, bottleneck, nearly_neutral_theory, fixation]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/04_MECHANISMS_OF_EVOLUTION/10_genetic_drift.md
document_type: document
last_reviewed: 2026-11-25
---

# Genetic Drift







## Abstract

Genetic drift is random change in allele frequency caused by sampling error in finite populations. Because each generation's gametes are a finite sample of the previous generation's gene pool, allele frequencies fluctuate stochastically even in the absence of selection, mutation, or migration; over time, alleles are fixed or lost, reducing heterozygosity by approximately 1/(2*N_e*) per generation. The efficacy of drift is governed by the effective population size *N_e* and its interaction with selection: the scaled parameter *N_e s* determines whether selection or drift dominates. Drift produces founder effects, bottleneck effects, and the random fixation of neutral or weakly selected alleles that underlies most molecular evolution. Kimura's neutral theory (Kimura 1968) established that the majority of observed molecular variation may be selectively neutral, while Ohta's nearly neutral theory (Ohta 1973) extended this to weakly deleterious alleles whose fate depends on *N_e*. Drift and selection are not opposing forces but a continuum whose balance shapes genome evolution, speciation, and conservation biology.

## Keywords

genetic drift; effective population size; fixation and loss; founder effect; bottleneck; neutral evolution; nearly neutral theory; drift-selection balance

## 1. Foundations

### 1.1 Sampling error and the Wright–Fisher model

The Wright–Fisher model (Wright 1931; Fisher 1930) is the canonical model of drift. A diploid population of *N* individuals (2*N* gene copies) reproduces by drawing 2*N* gametes at random — with replacement — from the parental gene pool. If the parental allele frequency is *p*, the number of copies of allele *A* in the offspring generation, *k*, is binomially distributed:

P(*k*) = C(2*N*, *k*) *p^k* *q*^(2*N*−*k*)

with mean 2*Np* and variance 2*Npq*. The change in allele frequency in one generation, Δ*p* = (*k* − 2*Np*)/(2*N*), has expectation zero and variance

Var(Δ*p*) = *pq* / (2*N*)

This is the fundamental equation of drift: the per-generation variance of allele-frequency change equals *pq*/(2*N*) for a diploid population of census size *N*. For a haploid population of size *N*, the denominator is *N*; for a dioecious diploid population, the effective number of gene copies differs. The factor of 2 reflects that diploid individuals carry two gene copies.

### 1.2 Drift as a diffusion process

Over many generations, the binomial sampling accumulates. Kimura's diffusion approximation treats allele-frequency change as a continuous process with drift (directional) term *M*(*p*) and diffusion (variance) term *V*(*p*) = *p*(*1*−*p*)/(2*N_e*). The probability of eventual fixation of an allele starting at frequency *p* is, under neutrality, simply *p*; under selection coefficient *s*, it is approximately

*u*(*p*) ≈ [1 − exp(−4*N_e s p*)] / [1 − exp(−4*N_e s)]

for genic selection (Kimura 1962). This formula shows that selection and drift are not separate forces but act jointly through the product *N_e s*.

### 1.3 Heterozygosity decay

The expected heterozygosity *H* declines by a factor (1 − 1/(2*N_e*)) per generation under drift alone:

*H_t* = *H_0* (1 − 1/(2*N_e*))^t ≈ *H_0* exp(−t/(2*N_e*))

Equivalently, the inbreeding coefficient *F_t* = 1 − (1 − 1/(2*N_e*))^t approaches 1 as *t* → ∞. Time to loss of half the heterozygosity is approximately 1.44 *N_e* generations; complete loss takes many times longer. This decay is the basis for using heterozygosity to estimate *N_e* and for understanding why small populations lose genetic variation rapidly.

### 1.4 The effective population size *N_e*

Real populations deviate from the ideal Wright–Fisher assumptions (random mating, constant size, equal sex ratio, Poisson-distributed offspring number, no migration, no selection). The **variance effective size** *N_eV* is defined by equating the observed variance of allele-frequency change to the Wright–Fisher expectation:

*N_eV* = *pq* / (2 Var(Δ*p*))

A useful approximation relates *N_e* to census size *N* and the variance in reproductive success σ²_k:

1/*N_e* ≈ 1/(4*N_m*) + 1/(4*N_f*) + σ²_k / (4*N*)

(Crow and Denniston 1988), where *N_m* and *N_f* are numbers of breeding males and females. Skewed sex ratios drastically reduce *N_e*: if one male breeds with 100 females, *N_e* ≈ 4 (for that sex ratio), not 202. High variance in family size (common in nature — most individuals leave zero offspring, a few leave many) also reduces *N_e*. In human populations, historical *N_e* estimates (~10,000) are far below census size due to reproductive skew and past bottlenecks.

Other effective sizes exist: *inbreeding effective size* (rate of increase in homozygosity), *variance effective size* (variance of allele-frequency change), and *eigenvalue effective size* (asymptotic rate of drift). For most purposes they are similar, but they can diverge substantially in structured populations.

### 1.5 Fixation and loss

Under drift alone, every allele is eventually fixed (frequency 1) or lost (frequency 0) with probability 1 — this is **absorption**. The mean time to absorption for a neutral allele initially at frequency *p* is approximately

*t̄* = −4*N_e* [*p* ln(*p*) + (1−*p*) ln(1−*p*)]

(Kimura and Ohta 1969). For a rare allele (*p* small), *t̄* ≈ 4*N_e* *p* [ln(1/*p*) + 1]. The mean time to fixation *conditional on fixation* is ~4*N_e* generations for a neutral allele, regardless of initial frequency (for *p* not too small). These timescales mean that drift operates on the order of thousands to millions of generations for typical *N_e*.

## 2. Founder Effects and Bottlenecks

### 2.1 Founder effects

When a small group colonizes a new area and establishes a population, the new population's allele frequencies are a sample of the source population's — subject to sampling error. Rare alleles in the source may be absent or common in the founders purely by chance. The classic example is the Tristan da Cunha population, founded by ~15 individuals in 1816, whose ABO blood-group frequencies differ dramatically from European source populations. Founder effects are a special case of drift: a single generation of extreme sampling.

Founder effects have practical consequences: the Finnish population shows elevated frequencies of certain recessive diseases (e.g., congenital nephrosis) due to founder alleles; Amish populations show elevated Ellis-van Creveld syndrome frequency. In conservation, captive-bred populations founded from few individuals (e.g., the California condor) carry reduced diversity that persists for many generations.

### 2.2 Bottlenecks

A **bottleneck** is a temporary severe reduction in population size. Even if the population recovers numerically, the genetic diversity lost during the bottleneck is not recovered quickly — recovery of heterozygosity takes ~4*N_e* generations, far longer than census recovery. The northern elephant seal was reduced to ~20 individuals in the 1890s; despite recovery to ~100,000, it retains very low genetic diversity (Bonnell and Selander 1974). The cheetah (*Acinonyx jubatus*) shows extremely low diversity, consistent with a severe historical bottleneck or founding event — though whether it was a bottleneck or a selective sweep is debated [CONTESTED].

Bottlenecks interact with selection: deleterious alleles that were rare become relatively more common by drift during the bottleneck, and mildly deleterious alleles behave nearly neutrally when *N_e s* drops below 1 (see §6). This is why bottlenecked populations often show increased inbreeding depression — the unmasking of deleterious recessive alleles that drift made homozygous.

### 2.3 Serial founder effects and isolation by distance

Repeated founder events along an expansion route produce clinal variation in diversity: populations farther from the origin have less diversity. Human populations show decreasing heterozygosity with distance from Africa, consistent with serial founder effects during the out-of-Africa expansion (Ramachandran et al. 2005; Prugnolle et al. 2005). Isolation by distance (Wright 1943) — where gene flow is primarily local — generates spatial genetic structure that interacts with drift to produce regional differentiation.

## 3. Drift and Molecular Evolution

### 3.1 The neutral theory

Kimura's neutral theory (Kimura 1968) proposed that the majority of molecular variation and substitution is due to drift acting on selectively neutral mutations, not selection. The molecular clock — the approximately constant rate of neutral substitution across lineages — is a direct consequence. The neutral theory made three key predictions: (i) most observed polymorphism is neutral; (ii) substitution rate equals mutation rate for neutral alleles; (iii) the site-frequency spectrum of neutral variation has a characteristic shape. Extensive data support these predictions for synonymous sites, noncoding DNA, and pseudogenes, though the fraction of the genome evolving neutrally remains debated [CONTESTED].

### 3.2 The nearly neutral theory

Ohta (1973) extended the neutral theory: slightly deleterious mutations (*N_e s* ~ 1) behave stochastically — sometimes drifting to fixation, sometimes eliminated — depending on population size. This predicts that species with larger *N_e* should show stronger purifying selection (lower *dN/dS*) than species with smaller *N_e*, because slightly deleterious alleles are more efficiently purged in large populations. Comparative data support this: *dN/dS* correlates negatively with census *N_e* across mammals (Ohta 1992; Lanfear et al. 2007). The nearly neutral theory bridges the neutral and selectionist views and is now widely accepted as a refinement of the neutral theory [ESTABLISHED with ongoing refinement].

### 3.3 Drift and divergence

Divergence between species accumulates through both drift (fixation of neutral differences) and selection (fixation of advantageous differences). The rate of neutral divergence equals the neutral mutation rate, independent of *N_e*. For weakly selected alleles, divergence rate depends on *N_e s*: in large populations, slightly deleterious mutations are purged and slightly advantageous ones fixed efficiently; in small populations, both behave nearly neutrally and divergence is faster for slightly deleterious alleles (because they fix by drift) — the **drift barrier** hypothesis for speciation (see speciation chapter). This predicts that small populations accumulate mildly deleterious substitutions faster, contributing to extinction risk [EMERGING].

### 3.4 Slightly deleterious mutations and mutation load

Mutation introduces a constant flux of deleterious alleles. Mutation–selection balance maintains a load of deleterious variation; drift modifies this balance. In small populations, drift allows slightly deleterious alleles to reach higher frequencies, increasing the **mutation load** — the reduction in mean fitness relative to a mutation-free optimum. The drift load can be approximated as proportional to the deleterious mutation rate divided by *N_e* for alleles with *N_e s* < 1 (Lynch et al. 1995). This is a major mechanism of extinction in small populations and explains why bottlenecked species often show reduced fitness even after numerical recovery.

## 4. Drift–Selection Balance and Interactions

### 4.1 The *N_e s* parameter

The product *N_e s* is the single most important parameter in population genetics. It measures the relative strength of selection versus drift:

- *N_e s* >> 1 (say > 10): selection dominates; allele frequencies track fitness deterministically; drift is negligible noise.
- *N_e s* ≈ 1: selection and drift are comparable; stochastic fixation/loss possible; nearly neutral regime.
- *N_e s* << 1: drift dominates; the allele behaves essentially neutrally.

For a typical mammal with *N_e* ~ 10,000, alleles with *s* > 0.0001 are efficiently selected; for an island bird with *N_e* ~ 100, only alleles with *s* > 0.01 matter. This explains why selection is less effective in small populations and why the nearly neutral theory predicts faster molecular evolution in lineages with smaller *N_e*.

### 4.2 Mutational input and drift

Mutation provides the raw material; drift and selection sort it. The mutation rate per genome per generation is ~10⁻⁹ to 10⁻⁸ in eukaryotes. Most mutations are neutral or deleterious; beneficial mutations are rare (~10⁻⁵ of mutations, or ~10⁻⁴ per genome per generation in microbes). Drift determines which neutral mutations fix (all eventually, given time) and modulates the fate of nearly neutral ones. In large populations, beneficial mutations fix deterministically once *N_e s* > 1; in small populations, beneficial alleles can still be lost by drift while rare (probability of loss ≈ 1 − 2*s* for a new mutation).

### 4.3 Drift in subdivided populations

Population structure complicates drift. In the island model (Wright 1931), local populations exchange migrants at rate *m*. Local drift is strong within demes (*N_e* local), but gene flow homogenizes allele frequencies across demes. The balance between drift and gene flow determines the equilibrium *F_st* ≈ 1/(4*N_e m* + 1) (Wright 1951). Strong structure (low *m*) allows local drift to differentiate populations even without selection — the basis for the **drift–gene flow** model of speciation (see speciation chapter). Hierarchical structure (islands within archipelagos) produces nested patterns of diversity.

### 4.4 Drift and phenotypic evolution

Drift can produce phenotypic change in small populations even without selection — a random walk in trait space. Over time, drift can shift mean phenotype substantially if *N_e* is small enough and selection weak. This is the basis for the **neutral theory of phenotypic evolution** (Lande 1976), which posits that much phenotypic divergence among populations may be due to drift rather than selection. Whether phenotypic divergence is primarily adaptive or neutral remains [CONTESTED] — comparative methods can test for adaptive peaks, but distinguishing drift from weak selection is hard.

## 5. Drift in Small Populations: Conservation and Extinction

### 5.1 Genetic erosion

Small populations lose diversity rapidly. A population of *N_e* = 50 loses ~1% of heterozygosity per generation; a population of *N_e* = 500 loses ~0.1%. Over hundreds of generations, small populations become genetically depauperate, losing the variation needed to respond to environmental change. This **genetic erosion** is a major concern in conservation biology: many endangered species have *N_e* < 100 and show signs of inbreeding depression (reduced fitness from increased homozygosity of deleterious alleles).

### 5.2 Inbreeding depression and purging

Inbreeding exposes deleterious recessive alleles, reducing fitness — the **inbreeding depression** observed in captive and wild populations. However, continued inbreeding can **purge** deleterious alleles: selection against homozygous recessives removes them from the gene pool, potentially reducing the depression over time (Crnokrak and Barrett 2002). Whether purging is effective depends on the selection coefficient of the deleterious alleles relative to drift: strongly deleterious alleles are purged efficiently; mildly deleterious ones may drift to fixation before purging. The balance between inbreeding depression and purging is a key question in conservation genetics [EMERGING].

### 5.3 Extinction risk

Small populations face elevated extinction risk from demographic stochasticity (random variation in births and deaths), environmental stochasticity, and genetic factors (inbreeding depression, loss of adaptive potential, fixation of deleterious alleles). The interaction of drift and selection in small populations is a major area of conservation research: models like VORTEX and PMx integrate demographic and genetic stochasticity to predict extinction probability (Lacy 1993; Courchamp et al. 1999). The **50/500 rule** (Franklin 1980) — that *N_e* > 50 avoids short-term inbreeding depression and *N_e* > 500 maintains long-term evolutionary potential — remains influential but is now recognized as oversimplified [CONTESTED].

## 6. Drift–Selection Interactions in Detail

### 6.1 The nearly neutral regime

For alleles with *N_e s* ~ 1, drift and selection are comparable. These alleles can fix or be lost stochastically; their fate depends on the specific trajectory of allele frequency, not just the deterministic prediction. Ohta's insight was that slightly deleterious alleles (*s* ~ 10⁻⁴ to 10⁻²) are nearly neutral in small populations but effectively selected in large ones. This explains why species with small *N_e* (e.g., island endemics, many insects) show higher *dN/dS* than large-*N_e* species (e.g., humans, large mammals) — they accumulate slightly deleterious substitutions that would be purged in larger populations.

### 6.2 Drift as a source of variation for selection

Drift generates allele-frequency variation among populations, which selection can then act upon. In a subdivided population, drift creates among-deme differences in allele frequency; if selection pressures differ among demes, this drift-generated variation provides the raw material for local adaptation. This **drift–selection–gene flow** triangle is central to understanding speciation and local adaptation: drift generates variation, selection sorts it, and gene flow homogenizes or maintains differences.

### 6.3 The hitchhiking effect

A selective sweep at one locus reduces neutral diversity at linked loci — **genetic hitchhiking** (Maynard Smith and Haigh 1974). This is not drift per se but an interaction: selection at one locus drags along neutral variation, reducing diversity in a region proportional to the strength of selection and the recombination rate. The signature is a trough in *π* around the selected site. Hitchhiking complicates the inference of demography from neutral diversity and must be modeled in genome scans.

### 6.4 Background selection

Purifying selection at many linked loci reduces neutral diversity — **background selection** (BGS; Charlesworth et al. 1993). Deleterious mutations are continually removed, dragging down linked neutral variation. BGS reduces effective population size locally (the "BGS *N_e*"), and its strength depends on the deleterious mutation rate and recombination rate. BGS is a form of selection-induced drift: it reduces diversity without positive selection, and failing to account for it can lead to false inference of selective sweeps. The interaction of BGS with local recombination rate creates a predictable pattern: regions of low recombination (e.g., near centromeres, inversions) show reduced diversity because BGS is more effective where recombination is low — a pattern observed in many species and used to infer deleterious mutation rates and the distribution of fitness effects (Keightley and Eyre-Walker 2007).

## 7. Estimating Effective Population Size and Detecting Drift

### 7.1 Methods for estimating *N_e*

*N_e* can be estimated from: (i) temporal allele-frequency change (the standardized variance of *F*; Nei and Tajima 1981); (ii) linkage disequilibrium (LD) among neutral loci (Hill 1981; Waples and Do 2008); (iii) heterozygosity decay over time; (iv) the site-frequency spectrum; and (v) pedigree or demographic data. Each method has assumptions and biases; LD-based methods are widely used but can be biased by selection, migration, and non-random mating. The ratio *N_e/N* (effective to census size) is typically 0.1–0.5 in wild populations, much lower in species with high reproductive skew.

### 7.2 Detecting drift versus selection

Distinguishing drift from selection empirically is challenging because both change allele frequencies. Approaches include: (i) comparing observed divergence to neutral expectations (the MK test, *F_st* outliers); (ii) modeling the joint effects of demography and selection (e.g., ∂a∂i, fastsimcoal); (iii) experimental evolution, where populations are maintained at known *N_e* and selection can be directly measured; and (iv) comparative methods across species with different *N_e*. The key insight is that drift produces random, directionless change while selection produces consistent change in the direction of fitness — but with finite data, this distinction is statistical, not absolute.

### 7.3 Drift in experimental evolution

Experimental evolution provides the cleanest test of drift–selection balance. Populations of *Drosophila*, *E. coli*, and yeast maintained at controlled *N_e* show predictable patterns: small populations accumulate slightly deleterious mutations faster, show reduced fitness under stress, and evolve slower toward adaptive optima than large populations. Lenski's long-term *E. coli* experiment (Lenski et al. 1991) demonstrated that even in large populations, most molecular evolution is neutral or nearly neutral, with adaptation occurring in bursts. The experiment also revealed that the rate of molecular evolution is roughly constant over tens of thousands of generations, consistent with the molecular clock, while phenotypic evolution is episodic and adaptive.

### 7.4 Statistical signatures of drift in genomic data

Drift leaves characteristic signatures in DNA sequence data. The **site-frequency spectrum** (SFS) — the distribution of allele frequencies in a sample — under neutrality has a characteristic shape: an excess of rare variants relative to common ones, reflecting the balance of mutation and drift. Deviations from this shape indicate selection (e.g., positive selection produces an excess of high-frequency derived alleles) or demography (e.g., population expansion produces an excess of rare variants; bottlenecks produce a deficit). Statistics like Tajima's *D*, Fu and Li's *D**, and Fay and Wu's *H* quantify these deviations. The SFS is now a standard tool for inferring demographic history and detecting selection, but requires careful modeling because demography and selection can produce similar signatures [EMERGING].

## 8. Drift and Speciation

### 8.1 The drift model of speciation

A central question in speciation theory is whether reproductive isolation can evolve as a byproduct of drift alone, without divergent selection. The **drift–gene flow model** (Lande 1981; Gavrilets 1997) proposes that in small, partially isolated populations, random changes in allele frequency — driven by drift — can shift populations toward different adaptive peaks or into regions of reduced gene flow. If drift reduces *N_e m* below a threshold, populations can diverge in reproductive traits (e.g., mating preferences, flowering time) that incidentally reduce gene flow, initiating a speciation process. This is a **nonadaptive speciation** hypothesis: isolation evolves as a consequence of divergence, not as an adaptation to prevent gene flow.

### 8.2 Drift and the evolution of reproductive isolation

Drift can contribute to reproductive isolation in several ways. First, drift can fix alleles with pleiotropic effects on reproductive traits (e.g., a drift-fixed allele that incidentally alters mating signals). Second, drift can reduce *N_e* so severely that populations lose the genetic variation needed to maintain compatibility with other populations. Third, in small populations, the accumulation of slightly deleterious mutations can erode reproductive function — the **drift barrier** hypothesis (see speciation chapter), which predicts that small populations are more likely to accumulate intrinsic postzygotic incompatibilities because slightly deleterious mutations behave nearly neutrally.

### 8.3 Empirical evidence

Experimental evolution provides the strongest evidence for drift-driven divergence. In *Drosophila* experiments, populations maintained at small *N_e* diverge in mating preferences and other reproductive traits more rapidly than predicted by drift alone, but also show signs of divergent selection on those traits (Rundle et al. 1998; [CONTESTED] the extent to which drift alone, versus drift followed by selection, drives this divergence). In nature, the role of drift in speciation is harder to isolate: small populations that diverge are also more likely to experience novel selection pressures, making it difficult to separate drift from selection empirically. Comparative phylogenetic analyses offer another approach: if drift-driven speciation is common, species pairs that diverged in small populations should show higher rates of reproductive isolation evolution per unit time than pairs that diverged in large populations — a prediction that has received mixed support [EMERGING].

## References

- Bonnell, M. L., and Selander, R. K. (1974). Elephant seals: genetic variation and near extinction. *Science*, 184, 908–909.
- Crnokrak, P., and Barrett, S. C. H. (2002). Perspective: Purging the genetic load. *Evolution*, 56, 2347–2358.
- Crow, J. F., and Denniston, C. (1988). Inbreeding and variance effective population numbers. *Evolution*, 42, 482–495.
- Crow, J. F., and Kimura, M. (1970). *An Introduction to Population Genetics Theory*. Harper & Row.
- Eyre-Walker, A., and Keightley, P. D. (2009). Estimating the rate of adaptive molecular evolution in the presence of slightly deleterious mutations. *Molecular Biology and Evolution*, 26, 2097–2108.
- Franklin, I. R. (1980). Evolutionary change in small populations. In *Conservation Biology*. Benjamin/Cummings.
- Lacy, R. C. (1993). VORTEX: A computer simulation model for population viability analysis. *Wildlife Research*, 20, 45–65.
- Lande, R. (1976). Natural selection and random genetic drift in phenotypic evolution. *Evolution*, 30, 314–334.
- Lanfear, R., et al. (2007). Effective population size and the rate of protein evolution: The phylogenetic effects of population history. *Molecular Biology and Evolution*, 24, 855–863.
- Lenski, R. E., et al. (1991). Evidence for an adaptive mutation in a bacterial population of 10^10 cells. *Science*, 251, 1347–1350.
- Lynch, M., Conery, J., and Burger, R. (1995). Mutation accumulation and the extinction of small populations. *American Naturalist*, 146, 489–518.
- Maynard Smith, J., and Haigh, J. (1974). The hitch-hiking effect of a favourable gene. *Genetical Research*, 23, 23–35.
- Nei, M., and Tajima, F. (1981). Genetic drift and estimation of effective population size. *Genetics*, 98, 625–640.
- Ohta, T. (1973). Slightly deleterious mutant substitutions in evolution. *Nature*, 246, 96–98.
- Ohta, T. (1992). The nearly neutral theory of molecular evolution. *Annual Review of Ecology and Systematics*, 23, 263–286.
- Ramachandran, S., et al. (2005). Support from the relationship of genetic and geographic distance in human populations for a serial founder effect originating in Africa. *Proceedings of the National Academy of Sciences USA*, 102, 5762–5767.
- Waples, R. S., and Do, C. (2008). LDNE: A program for estimating effective population size from data on linkage disequilibrium. *Molecular Ecology Resources*, 8, 753–756.
- Wright, S. (1931). Evolution in Mendelian populations. *Genetics*, 16, 97–159.
- Wright, S. (1943). Isolation by distance. *Genetics*, 28, 114–138.
- Wright, S. (1949). *Adaptation and Selection*. In *Genetics, Paleontology, and Evolution*. Princeton University Press.
- Wright, S. (1951). The genetical structure of populations. *Annals of Eugenics*, 15, 323–354.
- Kimura, M. (1962). On the probability of fixation of mutant genes in a population. *Genetics*, 47, 713–719.
- Kimura, M. (1968). Evolutionary rate at the molecular level. *Nature*, 217, 624–626.
- Kimura, M., and Ohta, T. (1969). The average number of generations until fixation of a mutant gene in a finite population. *Genetics*, 61, 763–771.
