---
title: Genetic Drift, Inbreeding, Bottlenecks, and Hybridisation in Animal Populations
corpus_id: animals
domain: 08_animal_genetics_and_genomics
subdomain: population_evolutionary_genetics
topic: drift-inbreeding-bottleneck-hybridization
accepted_names: Metazoa
taxonomic_rank: clade
document_type: foundations
biological_scale: population
geographic_scope: global — all animal lineages
confidence: high
last_reviewed: 2026-11-30
evidence_type: review
taxon_ids: NCBI; IUCN
sources: see References section
corpus_path: complete_fields/rama_animals_100/08_animal_genetics_and_genomics/population_evolutionary_genetics/genetic_drift_inbreeding_bottlenecks_hybridization.md
---

# Genetic Drift, Inbreeding, Bottlenecks, and Hybridisation in Animal Populations

Genetic drift is the random change in allele frequencies caused by finite population size. Inbreeding is the mating of relatives, which increases homozygosity. Bottlenecks are sharp reductions in population size that amplify drift. Hybridisation is interbreeding between populations or species, which can either increase or decrease genetic variation depending on context. Together these processes shape the genetic diversity of animal populations and are central to conservation biology, domestication, and speciation.

## Genetic drift in detail

Drift arises because each generation samples a finite number of gametes from the previous generation. In a small population, rare alleles can be lost or fixed by chance, and heterozygosity declines over time. The expected rate of loss of heterozygosity per generation is approximately 1/(2Ne) for diploids, where Ne is effective population size. Drift is therefore strongest in small, isolated populations and weakest in large, well-connected ones.

Drift has several consequences. It reduces genetic variation, which can erode the raw material for adaptation. It can fix deleterious alleles that selection would otherwise remove, especially if Ne is small enough that drift overwhelms selection (when 4Ne·s < 1 for a deleterious allele of effect s). It can also fix beneficial alleles by chance, though this is rare. In the long run, drift leads to divergence between populations even in the absence of selection — the basis of the neutral theory of molecular evolution (Kimura, 1968) and of genetic differentiation measured by FST.

The magnitude of drift depends on Ne, which is almost always smaller than census size. Ne is reduced by unequal sex ratios, variance in reproductive success, fluctuating population size, and age structure. In animals with high variance in reproductive success — many fish, insects, and plants — Ne/N can be very low (0.01 or less). In species with stable population sizes and roughly equal reproductive success, Ne/N may approach 0.5. These differences have profound implications for how much drift a population experiences.

## Inbreeding: mechanisms and consequences

Inbreeding is non-random mating between relatives. It increases homozygosity (the probability that two alleles at a locus are identical by descent) and decreases heterozygosity. The inbreeding coefficient F measures the probability that two alleles at a locus are identical by descent; F = 0 in a non-inbred population, F = 1 in a completely inbred one (e.g., self-fertilisation or parent-offspring mating).

Inbreeding exposes recessive deleterious alleles that are normally masked in heterozygotes. This is the basis of inbreeding depression — reduced fitness in inbred individuals due to the expression of recessive deleterious alleles and the loss of heterozygote advantage (overdominance). Inbreeding depression is documented across animals: inbred mammals show reduced fertility, survival, and immune function; inbred birds show reduced hatching success and immunocompetence; inbred insects show reduced fecundity and longevity. The severity depends on the species' mating system (outcrossers suffer more than habitual inbreeders), its history of inbreeding, and the purging of deleterious alleles.

Some species are naturally inbred. Many island populations, cave organisms, and self-fertilising hermaphrodites have high F. Some lineages have evolved mechanisms to cope with inbreeding: purging selection removes deleterious alleles over time, and some species show little inbreeding depression despite high F. Others, like the cheetah, have undergone severe bottlenecks and show reduced genetic diversity and inbreeding depression.

## Bottlenecks: founder effects and recovery

A bottleneck is a sharp reduction in population size followed by recovery. It has two phases. During the bottleneck, drift is intense and rare alleles are lost or fixed; deleterious alleles can drift to high frequency. During recovery, the population regrows but retains only the genetic variation that survived the bottleneck. The result is reduced genetic diversity that can persist for many generations even as the population recovers in numbers.

Classic examples include the northern elephant seal (bottlenecked to perhaps a few dozen individuals in the 1890s, now numbering in the hundreds of thousands but with low genetic diversity), the cheetah (two bottleneck events, extremely low diversity), and many island populations. Bottlenecks are also common in domestication (domestic animals derive from small founder populations) and in conservation (populations reduced to a few individuals before protection).

The genetic consequences of bottlenecks are not always severe. Some populations recover substantial diversity through mutation, gene flow from neighbouring populations, or the presence of multiple breeding individuals. The severity depends on the bottleneck duration, the minimum size, the post-bottleneck growth rate, and whether deleterious alleles were purged.

## Hybridisation: between-population and between-species

Hybridisation — interbreeding between genetically distinct populations or species — can increase or decrease genetic variation depending on context. Between populations of the same species, hybridisation (often via secondary contact after isolation) can restore genetic variation lost to drift, introduce adaptive alleles, and create novel genotypes. Between species, hybridisation can produce fertile offspring (if species are closely related) or sterile offspring (if they are more distantly related, e.g., mules).

In animals, hybridisation is widespread. Many bird species hybridise where ranges overlap; many fish hybridise in disturbed habitats; many mammals hybridise in captivity or where introduced species meet natives. Hybridisation can be adaptive (introducing beneficial alleles, e.g., disease resistance) or maladaptive (outbreeding depression, breakdown of coadapted gene complexes, introgression of deleterious alleles).

Introgression — the transfer of genes between species through hybridisation and backcrossing — is increasingly documented by genomic studies. It can spread adaptive traits (e.g., colouration, disease resistance) or deleterious alleles. In conservation, hybridisation with domesticated or invasive species is a major threat to the genetic integrity of wild populations.

## Mutation, drift, and the nearly neutral theory

The nearly neutral theory of molecular evolution (Ohta, 1973) extends Kimura's neutral theory by recognising that slightly deleterious mutations can drift to fixation in small populations where selection is weak. This explains why molecular evolution rates differ between taxa with different Ne: species with small Ne accumulate more slightly deleterious mutations, while species with large Ne are more efficient at purging them. This has implications for conservation (small populations may accumulate deleterious mutations faster) and for understanding genome evolution across animals.

## Evidence and uncertainty

Many parameters are estimated indirectly. Ne is inferred from genetic data (linkage disequilibrium, temporal allele frequency changes, coalescent models) and estimates vary by method and marker. Inbreeding coefficients are estimated from pedigree or genomic data (runs of homozygosity) and depend on the reference population. Bottleneck timing and severity are inferred from coalescent models and can be uncertain, especially for ancient bottlenecks. Hybridisation is detected by ancestry analysis and introgression tests, but distinguishing recent hybridisation from ancestral introgression is difficult. All these inferences should be treated as probabilistic, not definitive.

## Related documents

- `population_genetics_and_hardy_weinberg.md`
- `speciation_and_gene_flow.md`
- `molecular_evolution_and_phylogenetics.md`
- `../genomics_omics_biotechnology/conservation_genomics.md`

## References

- Kimura, M. (1968). Evolutionary rate at the molecular level. *Nature*, 217, 624–626.
- Ohta, T. (1973). Slightly deleterious mutant substitutions in evolution. *Nature*, 246, 96–98.
- Wright, S. (1931). Evolution in Mendelian populations. *Genetics*, 16(2), 97–159.
- Frankham, R., Ballou, J. D., & Briscoe, D. A. (2010). *Introduction to Conservation Genetics* (2nd ed.). Cambridge University Press.
- Hedrick, P. W. (2005). *Genetics of Populations* (3rd ed.). Jones & Bartlett.
- Lynch, M., & Walsh, B. (1998). *Genetics and Analysis of Quantitative Traits*. Sinauer.
- Keller, L. F., & Waller, D. M. (2002). Inbreeding effects in wild populations. *Trends in Ecology & Evolution*, 17(5), 230–241.
- Crnokrak, P., & Roff, D. A. (1999). Inbreeding depression in the wild. *Heredity*, 82(6), 671–683.
- Allendorf, F. W., Hohenlohe, P. A., & Luikart, G. (2010). Genomics and the future of conservation genetics. *Nature Reviews Genetics*, 11, 697–709.
- Seehausen, O. (2004). Hybridization and adaptive radiation. *Trends in Ecology & Evolution*, 19(4), 198–207.
