---
title: Non-Mendelian Inheritance in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: inheritance
topic: non_mendelian_inheritance
document_type: foundations
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/inheritance/non_mendelian_inheritance.md
---

Non-Mendelian inheritance describes all patterns of trait transmission that deviate from the laws of segregation and independent assortment because the hereditary material responsible does not reside on nuclear chromosomes or does not behave like a standard autosomal locus. In plants the major categories are **cytoplasmic (organelle) inheritance**, **maternal/paternal effects**, **sex-linked inheritance** on heteromorphic sex chromosomes, **paramutation**, and **genomic imprinting**. Non-Mendelian modes are common in plants — plastid and mitochondrial genomes are transmitted in every angiosperm — and recognizing them is essential for interpreting crosses, breeding pedigrees, and evolutionary patterns (Griffiths et al., *Introduction to Genetic Analysis*; Birky, *Non-Mendelian Inheritance*).

## Cytoplasmic inheritance

Mitochondria and chloroplasts contain their own small circular genomes (see `chloroplast_genome.md`, `mitochondrial_genome_in_plants.md`) encoding a handful of proteins, rRNAs, and tRNAs. These organelles replicate and segregate semi-autonomously during cell division. Because organelles are typically (but not always) transmitted through one parent — usually the maternal parent in angiosperms — traits encoded by organellar DNA, or controlled by organellar-nuclear interactions, show **non-Mendelian, often uniparental, transmission**.

Classic plant examples:

- **Cytoplasmic male sterility (CMS)**: mitochondrial genes that disrupt pollen development; CMS lines are female-sterile and used universally in hybrid seed production because they prevent self-pollination (see `agrobacterium_mediated_transformation.md` context in `biotechnology/`). CMS is maternally transmitted.
- **Chloroplast mutations**: variegation and pigment defects in *Pelargonium*, *Mirabilis*, and many ornamentals result from plastid mutations inherited maternally.
- **Plastid-encoded antibiotic resistance**: selection markers such as *aadA* (spectinomycin resistance) integrated into the chloroplast genome are inherited through seed as a maternal trait, useful for transgene containment (see `transgenic_plants.md`).

The mechanistic basis: during fertilization the egg cell contributes virtually all cytoplasm (including plastids and mitochondria) to the zygote, while the sperm contributes essentially none — except in a few species where **paternal leakage** of organelles occurs (e.g., *Silene noctiflora*, *Actinidia*, some *Eucalyptus*). Where biparental or paternal transmission occurs, organelle DNA can recombine or compete, producing complex segregation patterns.

## Maternal and paternal effects

Traits can be controlled not by the zygote's own genotype but by the genotype of the parent that produced the gamete or seed:

- **Maternal effect**: offspring phenotype depends on the mother's genotype (e.g., seed coat color in pea — the seed coat is maternal tissue; also endosperm dosage in cereals, see `quantitative_genetics.md`).
- **Genomic imprinting**: alleles expressed differently depending on parental origin, due to epigenetic marks established in gametes (see `epigenetic_inheritance.md`). In plants, imprinting affects endosperm development — a classic example is the *FIS* (fertilization-independent seed) genes of *Arabidopsis*, where maternally expressed *MEDEA* and paternally expressed genes balance endosperm growth (Kinoshita et al. 1999).
- **Paternal effects** are rarer but documented (e.g., pollen-borne siRNAs can silence genes in the endosperm; see `rna_interference_and_small_rnas.md`).

## Sex-linked inheritance

In species with heteromorphic sex chromosomes, genes on the non-recombining region of the Y (or W in female-heterogametic systems) show characteristic inheritance:

- **X-linked/Y-linked**: in dioecious plants such as *Silene latifolia* (white campion) and *Cannabis sativa*, the Y chromosome carries male-determining loci; Y-linked markers show father-to-son transmission and are used in sex-chromosome mapping (see `population_genetics/plant_genetic_resources.md`).
- Because plants are predominantly hermaphroditic, sex-linked traits are mostly relevant in dioecious species and in species with sex chromosomes evolving under suppression of recombination.

## Paramutation and other exotic modes

- **Paramutation**: one allele heritably converts a homologous allele to its own state without changing DNA sequence — first described in maize (*b1* locus) by Coe and carried by siRNA pathways (see `rna_interference_and_small_rnas.md`, `epigenetic_inheritance.md`). Paramutation-like phenomena occur in *Arabidopsis* (e.g., *SUPERMAN*). It violates Mendelian expectations because the epigenetic state, not the sequence, is inherited.
- **Mendelian exceptions from drive**: segregation distortion — non-50:50 transmission of alleles — is common in wide crosses and polyploids; mechanisms include meiotic drive, gametophytic selection, and zygotic lethality (see `genetic_bottlenecks_and_inbreeding.md`).

## Detecting non-Mendelian inheritance experimentally

- **Reciprocal crosses**: ♀A×♂B vs ♀B×♂A — differences reveal cytoplasmic or parental effects.
- **Backcrosses and testcrosses** with known nuclear genotypes isolate cytoplasmic factors: if a trait persists in the F1 regardless of which parent carries the nuclear allele but follows the seed parent, it is cytoplasmic.
- **Bulk-segregant analysis / molecular markers**: chloroplast and mitochondrial genomes can be genotyped directly, confirming organellar origin of a phenotype.

## Evolutionary significance

Organelle genomes are haploid, effectively uniparentally inherited, and experience strong bottlenecks at fertilization (often a single plastid or mitochondrion is transmitted). This makes them powerful tools for tracing maternal lineages and phylogeography — plastid DNA is widely used in plant systematics — but also makes them vulnerable to accumulation of deleterious mutations, mitigated by selection among organelle lineages within cells (see `population_structure_and_gene_flow.md`).

## Detecting non-Mendelian inheritance: summary

Reciprocal crosses remain the definitive test — differences between ♀A×♂B and ♀B×♂A reveal cytoplasmic or parental effects. Molecular confirmation uses organellar genome sequencing or maternal/paternal plastid haplotype markers.

## References

- Griffiths, A.J.F. et al. (2015). *Introduction to Genetic Analysis*, 11th ed. W.H. Freeman — chapters on non-Mendelian inheritance, linkage, sex linkage.
- Birky, C.W. Jr. (1995). "Uniparental inheritance of organelle genes: Mechanisms and evolution." *PNAS* 92: 11331–11338.
- Kinoshita, T. et al. (1999). "Imprinting at the *FWA* locus in the Arabidopsis endosperm." *Development* 126: 2833–2841.
- Birky, C.W. (2001). "The inheritance of genes in mitochondria and chloroplasts: laws, mechanisms, and models." *Annual Review of Genetics* 35: 125–148.
- Hagemann, R. (2004). "The history of plant mitochondrial and chloroplast genetics." *Journal of Heredity* 95: 164–174.
