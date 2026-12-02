---
title: The Mitochondrial Genome in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: genomes
topic: mitochondrial_genome_in_plants
biological_scale: molecular
document_type: foundations
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/genomes/mitochondrial_genome_in_plants.md
---

The **mitochondrial genome** of plants is one of the most unusual organelle genomes known: it is typically much larger than the chloroplast genome, structurally complex, rich in repetitive and foreign DNA, and exhibits extraordinarily high rates of RNA editing and intron-containing genes. It encodes only a handful of proteins — most mitochondrial proteins are nuclear-encoded and imported — yet its complexity makes it a fascinating model for genome evolution and a practical tool for phylogenetics and cytoplasmic male sterility breeding.

## Definitions

- **Mitochondrion**: the organelle responsible for aerobic respiration, ATP production, and many metabolic reactions; derived from an alphaproteobacterial endosymbiont.
- **Mitogenome**: the complete mitochondrial genome.
- **Cytoplasmic male sterility (CMS)**: a condition in which a plant fails to produce functional pollen due to mitochondrial or nuclear-cytoplasmic incompatibility; widely exploited in hybrid seed production.
- **RNA editing**: post-transcriptional conversion of specific cytosines to uracils (C-to-U) in plant mitochondrial transcripts; nearly every mitochondrial transcript undergoes editing.
- **Brassica-type", "Ogura-type", etc.: named CMS systems defined by specific mitochondrial genome rearrangements.

## Size and structure

Plant mitochondrial genomes vary enormously in size:

- **Smallest**: some algae and the liverwort *Marchantia polymorpha* have mitogenomes of ~100 kb.
- **Typical angiosperms**: 300–600 kb (e.g., *Arabidopsis thaliana* ~367 kb, rice ~490 kb).
- **Large**: some species exceed 10 Mb — e.g., *Silene conica* ~11 Mb, and some Silene species have the largest known mitochondrial genomes.

Unlike animal mitochondria (which are small, circular, and gene-dense), plant mitochondrial genomes are characterized by:

- **Multiple chromosomes**: many plant species have linear or branched mitochondrial DNA molecules rather than a single circle.
- **Extensive recombination**: repeated sequences throughout the genome enable frequent homologous recombination, generating a dynamic population of subgenomic molecules within each mitochondrion.
- **Foreign DNA**: plant mitochondrial genomes frequently contain sequences derived from the chloroplast genome (**numts** — nuclear mitochondrial DNA segments are also common) and occasionally from the nuclear genome or even from bacteria and viruses.
- **Introns**: many mitochondrial genes contain group I or group II introns, some of which are mobile and encode maturases or reverse transcriptases.

## Gene content

The protein-coding gene content of plant mitochondria is remarkably conserved across land plants, typically ~30–60 genes:

- **Respiratory chain complexes**: subunits of Complex I (*nad* genes), Complex III (*cob*), Complex IV (*cox*), and ATP synthase (*atp*).
- **Ribosomal proteins**: a handful of *rpl* and *rps* genes (most ribosomal proteins are nuclear-encoded).
- **tRNAs and rRNAs**: some, but not all, tRNAs are mitochondrial-encoded; many are imported from the cytoplasm.
- **Other**: *matR* (a maturase involved in group II intron splicing), and various conserved ORFs of unknown function.

The vast majority of mitochondrial proteins — including all of Complex II, most of Complex I, and all proteins involved in the TCA cycle, fatty acid oxidation, and amino acid metabolism — are encoded in the nucleus, synthesized in the cytoplasm, and imported via the TOM/TIM translocase machinery.

## RNA editing

Plant mitochondrial transcripts undergo extensive **C-to-U RNA editing** at hundreds to thousands of sites. Editing is essential because many mitochondrial genes contain codons that would produce nonfunctional proteins without editing — the genomic DNA encodes, for example, a serine codon (TCN) that is edited to a leucine codon (TTN) required for proper protein function. The editing machinery involves pentatricopeptide repeat (PPR) proteins, each of which recognizes a specific editing site. Different plant lineages show different editing patterns; some species have lost editing at many sites over evolutionary time.

## Inheritance and transmission

Mitochondrial DNA is inherited **maternally** in most angiosperms (sperm mitochondria are typically degraded after fertilization). This produces non-Mendelian inheritance patterns analogous to chloroplasts but with even more complexity due to heteroplasmy and recombination.

**Heteroplasmy** — the coexistence of multiple mitochondrial haplotypes within a cell — is common in plants, especially in hybrids and allopolyploids. During cell division, mitochondria and their genomes are partitioned somewhat randomly, but selection can act on mitochondrial variants that affect respiration efficiency.

## Cytoplasmic male sterility (CMS)

CMS is one of the most economically important phenomena associated with plant mitochondrial genomes. CMS plants produce normal female flowers but sterile pollen, enabling hybrid seed production without manual emasculation. CMS is caused by:

- **Chimeric mitochondrial ORFs**: novel open reading frames created by recombination events that fuse parts of normal mitochondrial genes. These ORFs produce toxic proteins that interfere with pollen development.
- **Nuclear-cytoplasmic incompatibility**: the same mitochondrial genome may be CMS-inducing in one nuclear background but normal in another, depending on the presence of nuclear **restorer-of-fertility (Rf)** genes that suppress the CMS phenotype.

Famous CMS systems include:
- **Ogura CMS** in Brassica (radish-derived, caused by a 11.2-kb mitochondrial DNA rearrangement).
- **S CMS** in maize (Texas male-sterile cytoplasm, associated with susceptibility to southern corn leaf blight).
- **T-urf13** in maize T-cytoplasm, encoding a pore-forming protein that causes susceptibility to Bipolaris maydis (southern corn leaf blight) — the cause of the 1970 US corn blight epidemic.

## Phylogenetic and population-genetic utility

Despite their complexity, plant mitochondrial genomes are useful for phylogenetics at deeper levels (family and order) because of their slow rate of synonymous substitution. However, their high rate of rearrangement and RNA editing makes them less useful for population-level studies compared to chloroplast DNA. The mitochondrial genome is also used in **cytoplasmic hybrid** identification and in tracing maternal lineages in breeding programs.

## Evolutionary origins and dynamics

Plant mitochondria descend from an alphaproteobacterial endosymbiont, like all mitochondria. Over ~1.5 billion years of evolution, most mitochondrial genes were transferred to the nucleus (**endosymbiotic gene transfer**), leaving only a core set. The plant mitochondrial genome retains features of its bacterial ancestry — group II introns, bacterial-type ribosomes — but has also acquired novel features: extensive recombination, foreign DNA incorporation, and RNA editing.

The mitochondrial genome is in a constant state of flux. Recombination between repeated sequences generates novel genome configurations, some of which may be selectively advantageous or deleterious. This dynamic nature makes plant mitochondrial genomes a rich system for studying genome evolution.

## Sequencing and assembly challenges

Plant mitochondrial genomes are among the hardest genomes to assemble because of their size, repetitiveness, and heteroplasmy. Standard short-read sequencing produces fragmented assemblies; long-read technologies (PacBio, Oxford Nanopore) are increasingly used to resolve the complex repeat structure. Some species' mitogenomes remain incompletely assembled.

## Plant mitogenomes: unique features

Plant mitochondrial genomes are unusual among eukaryotes:

- **Extreme size variation**: from ~200 kbp in some species to >10 Mb in *Silene conica* — the largest known organellar genome; size driven by repetitive sequences and foreign DNA insertions.
- **Frequent recombination**: mitogenomes recombine via homologous and illegitimate recombination — producing multiple genome configurations (heteroplasmy) within a single individual.
- **Foreign DNA**: nuclear and chloroplast DNA insert into mitogenomes — "foreign" sequences can comprise large fractions; some insertions are transcribed.
- **Gene content**: ~30–60 protein-coding genes (respiratory chain complexes, ribosomal proteins, tRNAs) — most mitochondrial proteins are nuclear-encoded and imported.
- **RNA editing**: extensive C-to-U editing corrects genomic mutations — PPR proteins target specific sites.
- **CMS genes**: mitochondrial ORFs associated with cytoplasmic male sterility — used in hybrid seed production (see `cytoplasmic_inheritance.md`).

## Mitochondrial genetics and inheritance

- **Maternal inheritance**: mitochondria are typically transmitted through the egg — paternal mitochondria are usually degraded after fertilization.
- **Heteroplasmy**: cells can carry multiple mitogenome types — sorting during cell division and bottlenecks during gametogenesis determine transmission.
- **Recombination**: mitogenome recombination can produce novel arrangements — some are deleterious, others neutral or beneficial.
- **Mutation rate**: plant mitochondrial mutation rates are higher than animal mitochondria — possibly due to ROS damage and less efficient repair.

## References

- Gray, M.W., Burger, G., & Lang, B.F. Mitochondrial evolution. *Science* 304:1728–1734, 2004.
- Sakamoto, W. Organization and expression of mitochondrially encoded genes in plants. *Mitochondrion* 4:417–425, 2004.
- Chase, C.D. Cytoplasmic male sterility: a window into the role of mitochondria in plant development. *Developmental Cell* 7:657–668, 2004.
- Sanchez-Puerta, M.V. &choosing the right genomic comparisons for functional annotation of plant mitochondrial genomes. *Frontiers in Plant Science* 5:1–14, 2014.
- Bentolila, S., Kempken, F., & Hanson, M.R. RNA editing in plant mitochondria and chloroplasts. *Mitochondrion* 13:71–86, 2013.
- Hanson, M.R. & Bentolila, S. Studying plant mitochondria. *Methods in Molecular Biology* 1062:1–25, 2013.
