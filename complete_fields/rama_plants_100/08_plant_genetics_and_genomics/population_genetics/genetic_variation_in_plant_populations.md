---
title: Genetic Variation in Plant Populations
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: population_genetics
topic: genetic_variation_in_plant_populations
document_type: foundations
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/population_genetics/genetic_variation_in_plant_populations.md
---

Genetic variation in plant populations is the raw material for evolution and breeding — differences in DNA sequences (SNPs, indels, structural variants) and allele frequencies among individuals, populations, and species. Plants exhibit extraordinary genetic diversity: outcrossing species maintain high heterozygosity; selfing species show reduced diversity but high population structure; polyploids harbor multiple genomes; and domesticated crops retain substantial variation in wild relatives and landraces (Hartl & Clark; Nei; see `selection_and_adaptation.md`, `plant_genetic_resources.md`).

## Sources of genetic variation

- **Mutation**: ultimate source — point mutations (SNPs), insertions/deletions, chromosomal rearrangements, and transposon insertions (see `transposable_elements_in_plants.md`). Mutation rates in plants are similar to animals (~10⁻⁸–10⁻⁹ per site per generation) but plant genomes are large and often polyploid, so per-genome mutation supply is high.
- **Recombination**: shuffles existing variation into new combinations each generation — essential for adaptation because it breaks up deleterious allele associations and creates favorable ones.
- **Gene flow**: migration introduces new alleles into populations; pollen dispersal can move genes tens to hundreds of kilometers.
- **Polyploidy and hybridization**: whole-genome duplication and interspecific hybridization generate novel genetic combinations instantly (see `polyploidy_and_genome_duplication.md`).

## Measuring genetic variation

- **Nucleotide diversity (π)**: average number of pairwise nucleotide differences per site — the most common measure. Values range from ~0.001 in bottlenecked/domesticated species to ~0.02+ in diverse outcrossers.
- **Watterson's θ**: population mutation parameter estimated from segregating sites.
- **Heterozygosity (H)**: fraction of loci with two different alleles in an individual; expected heterozygosity (H_e) assumes Hardy-Weinberg equilibrium.
- **F_ST**: proportion of total genetic variance between populations — measures population differentiation.
- **Allelic richness**: number of alleles per locus; declines with bottlenecks and drift.

## Patterns of variation in plants

### Mating systems

- **Outcrossers** (e.g., *Zea mays* maize, *Salix* willows, most trees): high heterozygosity, high diversity, rapid LD decay, extensive gene flow.
- **Selfers** (e.g., *Arabidopsis thaliana*, *Triticum* wheat, rice): reduced heterozygosity, high population structure, slower LD decay, effective population size reduced ~2-fold.
- **Mixed mating**: many species are partially self-compatible — intermediate diversity.

### Domestication bottleneck

- Domestication reduced diversity by 30–80% depending on crop: severe in maize, soybean, and some vegetables; milder in wheat and rice (multiple domestication events).
- Wild relatives retain higher diversity and are critical genetic resources (see `plant_genetic_resources.md`).

### Polyploidy

- Polyploids have higher heterozygosity (multiple homoeologous genomes) and can mask deleterious recessive alleles — explaining their prevalence in crops (wheat hexaploid, potato tetraploid, strawberry octoploid).
- Autopolyploids vs. allopolyploids show different diversity patterns; allopolyploids often have fixed heterozygosity.

### Population structure

- Isolation by distance: geographically separated populations diverge; pollen and seed dispersal determine gene flow rates.
- Isolation by environment: populations in different habitats diverge genetically — evidence for local adaptation (see `selection_and_adaptation.md`).

## Patterns of diversity across the genome

- **Recombination rate**: gene-rich, recombining regions have higher diversity; centromeric heterochromatin has low diversity and high LD.
- **Selective sweeps**: strong selection reduces diversity around selected sites — detectable as valleys of diversity (see `selection_and_adaptation.md`).
- **Introgression**: hybridization between species transfers alleles; adaptive introgression can bring in stress-tolerance genes (e.g., *Agrobacterium*-like T-DNA in *Nicotiana*, or stress genes in wild relatives).
- **Structural variation**: copy-number variants, inversions, and translocations contribute significantly to plant diversity — often overlooked by SNP-only analyses.

## Conservation genetics relevance

- Small populations lose variation through drift; inbreeding increases homozygosity and exposes deleterious recessives.
- Effective population size (N_e) is critical: many plant populations have N_e << census size due to variance in reproductive success and population fluctuations (see `genetic_bottlenecks_and_inbreeding.md`).

## Sources and patterns of diversity: deeper detail

- **Mutation supply**: the rate at which new mutations enter populations depends on population size and generation time — long-lived trees accumulate mutations slowly; annual herbs with large populations generate more.
- **Effective vs. census size**: N_e determines drift and inbreeding rates — many plant populations have N_e far below census size due to skewed reproductive success (a few individuals produce most seeds).
- **Mating system effects**: selfing reduces effective population size ~2-fold and increases homozygosity; outcrossing maintains heterozygosity but requires compatible mates — in sparse populations, mates may be unavailable.
- **Clonal reproduction**: vegetative propagation creates genets — apparent population size overestimates genetic individuals; a field of one clone has N_e = 1 regardless of ramet count.
- **Polyploid buffering**: polyploids can mask deleterious recessives across multiple homoeologous genomes — explaining their prevalence in stressful environments and domestication.

## Measuring diversity: technical notes

- **π vs. θ**: nucleotide diversity (π, pairwise differences) vs. Watterson's θ (segregating sites) — discrepancies between them indicate selection or demography.
- **Tajima's D**: compares π and θ — negative values indicate selection or population expansion; positive values indicate balancing selection or contraction.
- **F_ST interpretation**: values of 0.05–0.15 indicate moderate differentiation; >0.25 strong differentiation — but F_ST depends on within-population diversity, so high-diversity species show lower F_ST for the same migration rate.
- **Private alleles**: alleles found only in one population — indicators of isolation and local adaptation.

## Domestication and the genetic bottleneck

Domestication is the most dramatic documented loss of plant genetic diversity:

- **Severity varies**: maize lost ~80% of teosinte diversity; soybean ~50%; rice and wheat less severe due to multiple domestication events and ongoing gene flow from wild relatives.
- **Selective sweeps**: domestication selected for traits like non-shattering, uniform ripening, and larger seeds — these sweeps reduced diversity around selected loci while leaving flanking regions diverse.
- **Standing variation**: most domestication alleles came from standing variation in wild populations — not new mutations — meaning wild relatives retain the allelic diversity crops lost.
- **Multiple origins**: some crops were domesticated independently in different regions — maize in Mexico, rice in China and India separately — creating distinct domestication lineages.
- **Ongoing introgression**: wild relatives continue to hybridize with crops — adaptive alleles flow back into cultivated gene pools.

## Wild relatives as genetic resources

- **Crop wild relatives (CWR)**: species closely related to crops — the reservoir of novel alleles for stress tolerance, disease resistance, and quality.
- **Examples**: wild *Oryza* species for rice (submergence tolerance *Sub1A* came from wild rice), wild *Solanum* for tomato/potato (late blight resistance), wild *Glycine* for soybean.
- **Pre-breeding**: introgressing wild alleles into elite backgrounds — challenging due to linkage drag and hybridization barriers (see `plant_genetic_resources.md`).

## References

- Hartl, D.L. & Clark, A.G. (2007). *Principles of Population Genetics*, 4th ed. Sinauer.
- Nei, M. (1987). *Molecular Evolutionary Genetics*. Columbia University Press.
- Hamrick, J.L. & Godt, M.J.W. (1989). "Allozyme diversity in plant species." In *Plant Population Genetics, Breeding, and Genetic Resources* — classic allozyme survey.
- Hufford, M.B. et al. (2012). "Comparative population genomics of maize domestication and improvement." *Nature Genetics* 44: 894–900.
- Li, Y. et al. (2020). "Plant genetic resources for sustainable agriculture." *Nature Plants* 6: 550–559.
