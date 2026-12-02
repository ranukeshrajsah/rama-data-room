---
title: Transposable Elements in Plant Genomes
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: genomes
topic: transposable_elements_in_plants
document_type: mechanism
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/genomes/transposable_elements_in_plants.md
---

**Transposable elements (TEs)** — also called **transposons** or **jumping genes** — are DNA sequences that can move from one location in the genome to another, or that can replicate themselves within the genome. In plants, TEs constitute the majority of nuclear DNA in most species — often 50–90% of the genome — and are the primary drivers of genome size variation, a major source of mutation, and important agents of evolutionary innovation.

## Definitions

- **Transposable element (TE)**: a DNA sequence capable of moving within a genome or replicating itself.
- **Class I retrotransposon**: a TE that transposes via an RNA intermediate; the RNA is reverse-transcribed into DNA and inserted elsewhere. Examples: copia, gypsy, LINEs, SINEs.
- **Class II DNA transposon**: a TE that transposes directly as DNA, typically via a "cut-and-paste" or "replicative" mechanism involving a transposase enzyme. Examples: Ac/Ds, MuDR, hAT, MULE, CACTA.
- **Long terminal repeat (LTR)**: the characteristic terminal repeats of retrotransposons, typically hundreds to thousands of base pairs of identical sequence in opposite orientations.
- **Terminal inverted repeat (TIR)**: the inverted repeats at the ends of DNA transposons, recognized by transposase.
- **Miniature inverted-repeat transposable element (MITE)**: a very short DNA transposon (100–500 bp) that lacks a transposase gene and moves using the transposase of a related autonomous element.
- **Pack-MULE**: a MULE-type element that has captured fragments of host genes and can produce chimeric transcripts.

## Classification and diversity

Plant TEs are classified by the **Wicker et al. (2007)** system, based on mechanism of transposition and structural features:

| Class | Order | Mechanism | Examples | Abundance |
|-------|-------|-----------|----------|-----------|
| I | LTR retrotransposons | Copy-and-paste via RNA | copia, gypsy | Most abundant in many plants |
| I | Non-LTR retrotransposons | Copy-and-paste via target-primed reverse transcription | LINEs, SINEs | Less abundant |
| II | TIR elements | Cut-and-paste (or replicative) | Ac/Ds, MuDR, hAT, MULE, CACTA, PIF/Harbinger, Tc1/Mariner | Variable; some very abundant |
| II | Helitrons | Replicative rolling-circle | Helitrons | Widespread; carry gene fragments |

The **copia** and **gypsy** superfamilies of LTR retrotransposons dominate many plant genomes, particularly larger ones. In maize, gypsy elements are concentrated in pericentromeric heterochromatin while copia elements are more evenly distributed; in *Arabidopsis*, the TE landscape is simpler due to its small genome.

## Mechanisms of transposition

### Class I: Retrotransposition

Retrotransposons move via a "copy-and-paste" mechanism:

1. The TE is transcribed by RNA polymerase II into an RNA intermediate.
2. The RNA is reverse-transcribed into DNA by a **reverse transcriptase** encoded by the TE (or provided in trans).
3. The resulting cDNA is integrated into the genome by an **integrase**.

The process generates a new copy while leaving the original in place — hence "copy-and-paste." LTR retrotransposons typically produce a full-length copy with intact LTRs; non-LTR elements produce shorter, often 5′-truncated copies because reverse transcription often terminates prematurely.

### Class II: DNA transposition

DNA transposons move via "cut-and-paste" or "replicative" mechanisms:

- **Cut-and-paste**: the transposase excises the element and inserts it elsewhere, leaving a gap that is repaired (often imprecisely, generating mutations).
- **Replicative**: the element is copied and the copy inserted elsewhere, leaving the original in place (e.g., bacteriophage Mu, some eukaryotic elements).

The classic plant DNA transposon is **Ac/Ds** (*Activator/Dissociation*) in maize, discovered by Barbara McClintock in the 1940s–50s. Ac is autonomous (encodes its own transposase); Ds is a non-autonomous deletion derivative that can move only in the presence of Ac. Ac/Ds activity is developmentally regulated — transposition occurs primarily in germline and early embryo cells — and has been used extensively for mutagenesis and gene tagging.

Helitrons use a **rolling-circle replication** mechanism and are notable for frequently capturing and shuffling host gene fragments — a process called **packaging** or **gene capture**. Helitron activity is ongoing in many plant genomes and has contributed to the evolution of gene families.

## Regulation of transposable elements

Plants have evolved sophisticated mechanisms to control TE activity:

- **DNA methylation**: TEs are heavily methylated in all sequence contexts (CG, CHG, CHH), which suppresses transcription. The **RNA-directed DNA methylation (RdDM)** pathway uses small RNAs derived from TE transcripts to target methylation to TE loci (see `dna_methylation_in_plants.md`, `rna_interference_and_small_rnas.md`).
- **Histone modifications**: heterochromatic histone marks (H3K9me2, H3K27me1) silence TEs at the chromatin level.
- **Post-transcriptional gene silencing**: TE transcripts are degraded by RNAi machinery.
- **piRNA-like pathways**: in some species, PIWI-interacting RNAs target TEs in germline tissues.

Despite this regulation, TEs periodically escape silencing — often in response to stress, hybridization, or during early development — leading to **transposition bursts** that can reshape genomes.

## Transposable elements as mutagens

TE insertions are a major source of mutation:

- **Gene disruption**: insertion into a coding region or regulatory element can abolish or alter gene function. Many classic plant mutants were caused by TE insertions (e.g., *dwarf* mutants in maize, *FLC* regulation in *Arabidopsis*).
- **Chromosomal rearrangements**: TE-mediated recombination can cause deletions, duplications, inversions, and translocations.
- **Exon shuffling**: Helitrons and Pack-MULEs can capture gene fragments and create novel gene structures.
- **Regulatory innovation**: TE insertion near genes can create novel cis-regulatory elements; TEs are a rich source of transcription factor binding sites.

## Transposable elements in genome evolution

TEs are not merely genomic parasites; they are major evolutionary forces:

- **Genome size evolution**: the burst dynamics of TE amplification and deletion largely determine C-value variation (see `nuclear_genome_size_and_structure.md`).
- **Gene family expansion**: TEs can mediate duplications that seed new gene families.
- **Speciation**: TE activity differences between populations can contribute to reproductive isolation (e.g., hybrid dysgenesis in *Drosophila*, similar phenomena in plants).
- **Adaptive evolution**: some TE insertions are beneficial — e.g., an *Athila* retrotransposon insertion in *Arabidopsis* contributes to drought tolerance; TE-derived regulatory elements have been co-opted for stress responses.
- **Subgenome fractionation**: after polyploidy, TEs may preferentially accumulate in one subgenome, influencing which copies are retained or lost.

## Transposable elements in crops

TEs have shaped the genomes of all major crops:

- **Maize**: ~85% TE content; the genome has undergone recent bursts of *gypsy* and *copia* activity; TE insertions near genes are associated with quantitative trait variation.
- **Wheat**: ~85% TE content; the three subgenomes have distinct TE landscapes; TE dynamics contributed to the diploidization process after hexaploidization.
- **Rice**: ~35% TE content; relatively low compared to other cereals; *Osr37* and other retrotransposons have been implicated in domestication traits.
- **Banana**: triploid genome with high TE content; TE activity may contribute to sterility.

## Transposable elements and biotechnology

TEs are exploited as tools:

- **Mutagenesis**: Ac/Ds and other DNA transposons are used for insertional mutagenesis to create mutant libraries for gene function discovery.
- **Gene tagging**: TE insertions with reporter genes can identify and clone genes by their mutant phenotype.
- **Molecular markers**: TE insertion polymorphisms are used as molecular markers in breeding and population genetics (e.g., REMAP, IRAP markers).
- **Genome editing targets**: CRISPR guide RNAs can be designed to target TE sequences, though off-target effects in TE-rich genomes require careful design.

## Measuring and annotating TEs

TE annotation involves computational tools such as **RepeatModeler**, **EDTA**, **RepeatMasker**, and **LTR_retriever**, which identify TEs by structural features (LTRs, TIRs, poly-A tails) and by similarity to known TE databases (Repbase, PGSB). Accurate TE annotation is essential for distinguishing genic from intergenic sequence and for interpreting genome assemblies.

## Open questions

- Why do some lineages tolerate massive TE amplification while others do not?
- What triggers TE activation — stress, hybridization, or genomic shock?
- Can we predict which TE insertions will be adaptive versus deleterious?
- How do epigenetic silencing mechanisms co-evolve with TE sequences?

## TE control and genome defense

Plants suppress transposable elements through multiple layers:

- **DNA methylation**: TEs are heavily methylated (CG, CHG, CHH) — silencing prevents transcription and transposition.
- **Heterochromatin**: H3K9me2 and H3K27me1 mark TE-rich regions — compact chromatin prevents access.
- **Small RNAs**: 24-nt hc-siRNAs guide RdDM to methylate TEs — the primary defense against new insertions.
- **TE proteins**: domesticated TE-derived genes (e.g., *CACTA* transposases in maize) have been co-opted for host functions — domestication of TEs is a major evolutionary mechanism.

## References

- Wicker, T., Sabot, F., Hua-Van, A., et al. A unified classification system for eukaryotic transposable elements. *Nature Reviews Genetics* 8:973–982, 2007.
- McClintock, B. The origin and behavior of mutable loci in maize. *Proceedings of the National Academy of Sciences* 36:344–355, 1950.
- Bennetzen, J.L. & Wang, H. The contributions of transposable elements to the structure, function, and evolution of plant genomes. *Annual Review of Plant Biology* 65:505–530, 2014.
- Slotkin, R.K. & Martienssen, R.A. Transposable elements and the epigenetic regulation of the genome. *Nature Reviews Genetics* 8:272–285, 2007.
- Lisch, D. How important are transposons for plant evolution? *Nature Reviews Genetics* 14:49–61, 2013.
- Schnable, P.S., et al. The B73 maize genome: complexity, diversity, and dynamics. *Science* 326:1112–1115, 2009.
- Griffiths, A.J.F., Wessler, S.R., Carroll, S.B., Doebley, J. *Introduction to Genetic Analysis*, 11th ed., W.H. Freeman, 2015.
