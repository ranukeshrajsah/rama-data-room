---
title: Cytoplasmic Inheritance in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: inheritance
topic: cytoplasmic_inheritance
document_type: foundations
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/inheritance/cytoplasmic_inheritance.md
---

Cytoplasmic inheritance in plants refers to the transmission of traits through genetic material located in the cytoplasm — principally the circular genomes of mitochondria and chloroplasts — rather than in the nucleus. Because the egg cell contributes almost all cytoplasm to the fertilized egg while the sperm contributes essentially none (in most angiosperms), organellar genes are typically transmitted maternally, a pattern called **uniparental (maternal) inheritance**. Cytoplasmic inheritance violates Mendelian ratios: offspring resemble the seed parent for organellar traits regardless of the pollen parent's nuclear genotype (Buchanan et al., *Biochemistry and Molecular Biology of Plants*; Birky 2001).

## The organellar genomes

Plant mitochondria and chloroplasts each carry a small circular DNA genome:

- **Chloroplast genome (plastome)**: typically 120–160 kilobase pairs, ~120–130 genes (rRNAs, tRNAs, and ~80–90 proteins involved in photosynthesis and gene expression). Conserved quadripartite structure: large single-copy, small single-copy, and two inverted repeats (see `chloroplast_genome.md`).
- **Mitochrial genome (mitogenome)**: extraordinarily variable in land plants — from ~200 kbp in some species to over 10 megabase pairs in *Silene conica* and related Caryophyllaceae, the largest known organellar genomes. Plant mitogenomes undergo frequent recombination, contain foreign DNA inserted from the nucleus, and may encode only ~30–60 proteins (see `mitochondrial_genome_in_plants.md`).

Both genomes encode only a fraction of the proteins needed for organelle function; most organellar proteins are encoded in the nucleus, synthesized in the cytoplasm, and imported through the organelle membranes (the **endosymbiotic gene transfer** process — see `chloroplast_genome.md`).

## Mechanism of maternal transmission

The zygote inherits its cytoplasm almost entirely from the egg cell. The male gametophyte delivers sperm, but in most flowering plants the sperm cell is stripped of cytoplasm (generative cell divides to form two naked sperm nuclei; the vegetative nucleus and sperm lack plastids and mitochondria). Fertilization restores the nuclear genome by combining egg and sperm nuclei, but organelles in the zygote descend from the maternal line. This is why reciprocal crosses cleanly separate nuclear from cytoplasmic effects.

Exceptions exist: **paternal leakage** has been documented in a handful of species (*Actinidia chinensis*, *Silene noctiflora*, some *Eucalyptus* and *Picea*), and biparental transmission produces somatic and generational mixtures of organelle genotypes.

## Inheritance patterns and segregation

- **Homoplasmy vs. heteroplasmy**: organelles replicate independently, so a cell may carry identical (homoplasmic) or mixed (heteroplasmic) organellar genomes. During gametogenesis and early embryogenesis, organelles pass through **bottlenecks** — random segregation and possibly selective replication — so heteroplasmic mothers often transmit a nearly homoplasmic subset to each egg. This explains why cytoplasmic traits can appear, disappear, or vary among offspring of the same mother.
- **Segregation ratios are not Mendelian**: rather than 3:1 or 1:1, organellar transmission depends on the number of organelles bottlenecked and on selection during gametogenesis.
- **Recombination**: plant mitochondrial genomes recombine frequently, producing new mitogenome arrangements; chloroplast genomes recombine rarely but do so in some lineages (e.g., *Pelargonium*).

## Agricultural and evolutionary significance

- **Cytoplasmic male sterility (CMS)** is the most exploited cytoplasmic trait: mitochondrial open reading frames disrupt anther/pollen development, making plants male-sterile. Seed companies use CMS female lines with separate **restorer-of-fertility (Rf)** nuclear genes to produce hybrid seed without manual emasculation — the basis of hybrid maize, rice, sorghum, and many vegetables (see `agrobacterium_mediated_transformation.md`, `molecular_breeding.md`).
- **Chloroplast transgene containment**: inserting transgenes into the plastid genome ensures maternal inheritance and high expression levels, strategies used in "transplastomic" crops and biopharming (see `transgenic_plants.md`).
- **Phylogeography**: plastid DNA's maternal transmission and low recombination make it a premier marker for tracing seed dispersal, colonization routes, and maternal lineages in plant systematics (see `phylogenomic_analysis.md`).

## Diagnosing cytoplasmic inheritance

Reciprocal crosses are definitive: if a trait follows the seed parent in both directions and is unaffected by the pollen parent's nuclear genotype, it is cytoplasmic. Modern confirmation uses direct sequencing of organellar genomes or markers distinguishing maternal vs. paternal plastid haplotypes (see `computational_methods/phylogenomic_analysis.md`).

## Organelle transmission: mechanisms and exceptions

- **Plastid transmission**: most angiosperms transmit plastids maternally — sperm cells lack plastids; exceptions include *Actinidia* (kiwifruit), *Silene noctiflora*, and some conifers with paternal leakage.
- **Mitochondrial transmission**: mitochondria are typically maternally inherited — paternal mitochondria are degraded after fertilization; biparental leakage is rarer than for plastids.
- **Bottlenecks**: organelle populations pass through bottlenecks during gametogenesis — random segregation of a few organelles determines which genotypes transmit; heteroplasmic mothers often produce nearly homoplasmic offspring.
- **Recombination**: plant mitochondrial genomes recombine frequently — producing novel mitogenome arrangements; plastid recombination is rarer but occurs in some lineages.
- **CMS restorer genes**: nuclear restorer-of-fertility (Rf) genes suppress CMS — restoring pollen fertility in hybrids; Rf genes encode pentatricopeptide repeat (PPR) proteins that edit or degrade CMS-associated mitochondrial transcripts.

## References

- Birky, C.W. Jr. (2001). "The inheritance of genes in mitochondria and chloroplasts: laws, mechanisms, and models." *Annual Review of Genetics* 35: 125–148.
- Hagemann, R. (2004). "The history of plant mitochondrial and chloroplast genetics." *Journal of Heredity* 95: 164–174.
- Grienenberger, J.-H. (2019). "Chloroplast ultrastructure and plastid genetics." In *The Chlamydomonas Sourcebook* (3rd ed.) — plastid transmission context.
- McCauley, D.E. (1994). "Chloroplast DNA and male sterility in flowering plants." *Annals of the Missouri Botanical Garden* 81: 700–712.
- Daniell, H. (2007). "Transgene containment: Preventing transgene escape from nuclear transgenic plants by genetically engineering the plastid genome." *Methods in Molecular Biology* 354: 173–188.
