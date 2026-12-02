---
title: Genetic Bottlenecks and Inbreeding in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: population_genetics
topic: genetic_bottlenecks_and_inbreeding
document_type: foundations
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/population_genetics/genetic_bottlenecks_and_inbreeding.md
---

Genetic bottlenecks and inbreeding are two consequences of small effective population sizes (N_e) that reduce genetic variation, increase homozygosity, and can reduce fitness through inbreeding depression. In plants they arise from habitat fragmentation, domestication, founder events, mating system shifts, and clonal reproduction. Understanding them is central to conservation genetics, crop breeding, and evolutionary biology (Hartl & Clark; see `genetic_variation_in_plant_populations.md`, `selection_and_adaptation.md`).

## Genetic bottlenecks

A **genetic bottleneck** occurs when a population is reduced drastically for at least one generation, causing loss of alleles and reduction in heterozygosity:

- **Founder effect**: a few individuals colonize a new area — only their alleles are represented. Classic plant example: *Silene noctiflora* introduction to North America; many island plant populations show founder effects.
- **Population crash**: habitat loss, disease, or catastrophe reduces population size; surviving alleles are a sample of the original.
- **Domestication bottleneck**: crops lost 30–80% of wild diversity; some species (*Zea mays* teosinte ancestor, soybean) show severe bottlenecks, others (*Triticum* wheat with multiple polyploidization events) show complex bottleneck histories.
- **Bottleneck signature**: excess heterozygosity relative to allele number (temporary heterozygote excess), reduced rare alleles, and distorted allele frequency spectrum — detected by tests like BOTTLENECK and M-ratio.

## Inbreeding

**Inbreeding** is mating between relatives, increasing homozygosity:

- **Self-fertilization**: many plants self-pollinate — extreme inbreeding; *Arabidopsis thaliana*, rice, wheat, and many legumes are predominantly selfers. Selfing reduces N_e ~2-fold and creates population structure but purges deleterious recessives over time.
- **Biparental inbreeding**: mating between cousins or close relatives in small populations.
- **Full-sib mating**: in small populations or controlled breeding, sib mating increases homozygosity.
- **Clonal propagation**: vegetative reproduction is effectively infinite inbreeding — all descendants share one genotype.

### Inbreeding depression

Inbreeding exposes **deleterious recessive alleles** — partially masked in heterozygotes — reducing fitness:

- Measured as reduced survival, growth, fecundity, and stress tolerance in inbred vs. outbred progeny.
- Mechanism: **dominance hypothesis** (recessive deleterious alleles expressed) vs. **overdominance** (heterozygote advantage) vs. **epistasis**.
- Purging: strong selection removes deleterious alleles over time; selfers often show less inbreeding depression than expected because deleterious alleles have been purged.
- Experimental evidence: *Arabidopsis* recombinant inbred lines show inbreeding depression in stress tolerance; many crops show hybrid vigor partly due to masking deleterious recessives (heterosis — see `complex_trait_inheritance.md`).

### Inbreeding coefficient (F)

F measures the probability that two alleles at a locus are identical by descent:

- F = 0 for random mating; F = 1 for complete inbreeding.
- Selfing: F increases by ~50% each generation (reaches ~0.98 after 5 generations).
- F_IS (inbreeding coefficient within subpopulations) and F_IT (total) are used in hierarchical analyses.

## Effective population size (N_e)

N_e is the size of an idealized population (random mating, equal sex ratio, Poisson variance in family size) that would produce the same rate of genetic drift/inbreeding as the observed population:

- N_e < census size (N) whenever variance in reproductive success is high.
- **Variance effective size**: N_e = 4N/(2 + σ²_k) where σ²_k is variance in family size; plants with high variance in seed production have low N_e.
- **Separate sexes**: dioecious species have N_e limited by the rarer sex.
- **Clonal species**: N_e based on genets, not ramets — a field of one clone has N_e = 1.
- **Polyploidy**: N_e calculations differ; autopolyploids may have higher effective diversity.

## Consequences for conservation

- **Genetic erosion**: small populations lose diversity through drift; rare alleles are lost first.
- **Inbreeding depression**: reduced fitness threatens persistence; particularly severe in outcrossers.
- **Fixation of deleterious alleles**: drift can fix mildly deleterious mutations that selection cannot efficiently remove in small populations.
- **Management**: maintain N_e > ~50–100 short-term, >500–1000 long-term for evolutionary potential; gene flow between fragments can rescue diversity.

## Consequences for breeding

- **Inbred lines**: crops like maize are inbred to fix traits; severe inbreeding depression is overcome by hybrid vigor (F1 heterosis).
- **Genetic diversity in breeding pools**: breeders maintain diverse germplasm to avoid bottlenecks; wild relatives are introgressed for novel alleles (see `plant_genetic_resources.md`).
- **Clonal crops**: potato, banana, and citrus are clonally propagated — extremely low diversity within cultivars; diversity is maintained in wild relatives and breeding programs.

## Detecting bottlenecks and inbreeding

- **Heterozygosity excess**: BOTTLENECK tests compare observed heterozygosity to equilibrium expectations.
- **M-ratio**: ratio of number of alleles to allele size range — reduced in bottlenecked populations.
- **F_IS and F_IT**: measure inbreeding within and across populations.
- **Runs of homozygosity (ROH)**: contiguous homozygous segments indicate recent inbreeding.
- **Pedigree analysis**: calculate F from known pedigree.

## Inbreeding depression: mechanisms and evidence

Why does inbreeding reduce fitness?

- **Dominance hypothesis**: deleterious recessive alleles are masked in heterozygotes; inbreeding exposes them as homozygotes — the most widely accepted explanation.
- **Overdominance**: heterozygotes have higher fitness than either homozygote — maintains polymorphism but is probably rare as a major mechanism.
- **Epistasis**: deleterious allele combinations across loci — inbreeding brings together alleles that never co-occurred in outbred populations.
- **Purging**: selection removes deleterious alleles over generations — selfing species often show less inbreeding depression than expected because deleterious alleles have been purged; this is why selfers can persist despite extreme inbreeding.
- **Evidence in plants**: *Arabidopsis* RILs show inbreeding depression in stress tolerance; many crops show hybrid vigor (heterosis) partly because F1 hybrids mask deleterious recessives from both parents.

## Managing genetic diversity in breeding and conservation

- **Minimum viable population size**: N_e > 50 short-term, >500 long-term — below this, inbreeding and drift threaten persistence.
- **Genetic rescue**: introducing individuals from other populations can restore diversity and fitness — successful in many plant species but risks outbreeding depression if populations are too divergent.
- **Seed banking**: ex situ conservation preserves genetic diversity — but only if collections are regenerated and characterized before viability is lost.
- **Breeding pool management**: breeders maintain diverse germplasm banks and introgress wild relatives to avoid narrowing the genetic base.

## References

- Hartl, D.L. & Clark, A.G. (2007). *Principles of Population Genetics*, 4th ed. Sinauer.
- Hedrick, P.W. (2012). *Genetics of Populations*, 4th ed. Jones & Bartlett.
- Charlesworth, D. & Willis, J.H. (2009). "The genetics of inbreeding depression." *Nature Reviews Genetics* 10: 783–796.
- Glémin, S. et al. (2003). "Genetic diversity in threatened populations of an endangered species, *Gentiana lutea* L." *Conservation Genetics* 4: 195–204.
- Whitlock, M.C. (2003). "Fixation probability and time in subdivided populations." *Genetics* 164: 767–779.
