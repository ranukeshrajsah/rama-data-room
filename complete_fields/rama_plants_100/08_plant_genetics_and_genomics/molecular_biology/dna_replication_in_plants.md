---
title: DNA Replication in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: molecular_biology
topic: dna_replication_in_plants
document_type: foundations
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/molecular_biology/dna_replication_in_plants.md
---

DNA replication in plants follows the same fundamental mechanism as in other eukaryotes — semiconservative copying of the double helix by a replisome complex — but is embedded in plant-specific contexts: large repetitive genomes, multiple genome copies per cell (polyploidy, endoreduplication), three distinct genome compartments (nucleus, plastids, mitochondria), and regulation tied to the cell cycle and developmental programs. Replication occurs during S phase of the cell cycle and during **endoreduplication**, a plant-prominent process where DNA replicates without mitosis, producing polyploid cells common in endosperm, roots, and trichomes (Buchanan et al., *Biochemistry and Molecular Biology of Plants*).

## The replication machinery

Plant DNA replication uses the conserved eukaryotic replisome:

- **Origin recognition**: replication initiates at **origins of replication** marked by the pre-replicative complex (pre-RC): ORC (origin recognition complex), CDC6, CDT1, and the MCM2–7 helicase. Plants possess large numbers of potential origins; in *Arabidopsis*, origin specification involves chromatin and the ORC1a/ORC1b paralogs.
- **Helicase unwinding**: MCM2–7 unwinds the double helix, creating replication forks. RPA (replication protein A) stabilizes single-stranded DNA.
- **Priming**: **DNA polymerase α–primase** synthesizes RNA primers on both strands.
- **Leading strand**: **DNA polymerase ε** synthesizes continuously.
- **Lagging strand**: **DNA polymerase δ** synthesizes Okazaki fragments, which are joined by **DNA ligase I** after **RNase H2/FEN1** remove primers.
- **Processivity and proofreading**: PCNA (proliferating cell nuclear antigen) clamps polymerases to DNA; polymerases possess 3′→5′ exonuclease proofreading activity.

This machinery is highly conserved across eukaryotes; plant-specific differences lie mostly in regulation and genome context.

## Replication timing and chromatin

Eukaryotic replication is **temporally ordered**: early-replicating regions tend to be gene-rich, open chromatin; late-replicating regions are heterochromatic and repeat-rich. In plants, replication timing correlates with transcriptional activity and epigenetic marks (H3K4me3 early, H3K9me2/H3K27me3 late). Replication timing is disrupted by mutations in chromatin remodelers and contributes to genomic instability in some mutants.

## Endoreduplication
 in plants

**Endoreduplication** is DNA replication without cell division — the cell enters S phase but skips mitosis, re-replicating its genome to 4C, 8C, 16C, or higher. It is widespread in plants and produces specialized cell types:

- **Endosperm**: typically triploid and highly endoreduplicated, supporting rapid nutrient accumulation.
- **Root cortex and vascular cells**: endoreduplication supports cell expansion.
- **Trichomes and guard cells**: large polyploid cells with specialized functions.

Endoreduplication is regulated by the **E2F–RBR (RETINOBLASTOMA-RELATED)** pathway: RBR represses E2F transcription factors; when RBR is phosphorylated by CYCD/CDK complexes, E2F activates S-phase genes. The balance between mitotic cell cycle and endoreplication is controlled by developmental signals — e.g., the transcription factor *GL2* promotes endoreduplication in *Arabidopsis* trichomes.

## Organelle genome replication

- **Chloroplast DNA** replicates by a **rolling-circle / strand-displacement** mechanism using plastid-encoded DNA polymerase (PolA/PolB) and a phage-type primase; replication is coupled to plastid division and development.
- **Mitochondrial DNA** in plants uses similar rolling-circle mechanisms; plant mitogenomes recombine frequently, so replication errors can generate novel genome arrangements (see `mitochondrial_genome_in_plants.md`).

## DNA replication stress and repair

Plants face replication stress from:

- **Repetitive sequences**: microsatellites and TEs can form secondary structures stalling forks.
- **Polyploidy**: multiple genome copies mean more forks and more opportunities for errors; homeologous chromosomes can mispair.
- **Environmental stress**: UV, ROS, and drought damage DNA during replication.

Cells respond with **DNA damage checkpoints** (ATR/ATM kinases, SOG1 transcription factor in *Arabidopsis*) that arrest the cell cycle and activate repair pathways: homologous recombination, non-homologous end joining (NHEJ), base excision repair, and mismatch repair. Loss of checkpoint function leads to genome instability — exploited in some mutagenesis protocols (see `gene_editing_crispr_in_plants.md`).

## Plant-specific replication proteins

- **ORC1a/ORC1b**: two ORC1 paralogs in *Arabidopsis* with distinct roles — ORC1a in vegetative tissues, ORC1b in reproductive tissues; their redundancy provides robustness.
- **CDC6 and CDT1**: conserved licensing factors; misregulation causes re-replication (over-replication) — a source of genome instability.
- **FEN1 and RNase H2**: process Okazaki fragments; *Arabidopsis* FEN1 mutants accumulate DNA damage and show developmental defects.

## Replication timing as a regulatory layer

DNA replication timing — when in S phase each region replicates — is itself regulatory:

- **Early vs. late replication**: gene-rich, transcriptionally active regions replicate early; heterochromatic repeats replicate late. The correlation between replication timing and transcriptional activity is strong in plants.
- **Timing disruptions**: mutations in chromatin remodelers (e.g., *ddm1*, *brm*) alter replication timing — late-replicating regions can shift to early, potentially activating silenced loci.
- **Epigenetic inheritance through replication**: replication timing influences whether epigenetic marks are maintained or reset — late-replicating heterochromatin may be more prone to epigenetic drift.
- **Developmental regulation**: replication timing programs change during development — meristematic cells replicate differently than differentiated cells; endoreplicating tissues have distinct patterns.

## DNA replication stress in plants

Plants face unique replication challenges:

- **Polyploid genomes**: multiple genome copies mean more replication forks; homeologous chromosomes can mispair, causing ectopic recombination and chromosomal rearrangements.
- **Repetitive sequences**: TEs and microsatellites form secondary structures that stall replication forks — fork stalling activates DNA damage checkpoints.
- **Environmental stress**: UV-B directly damages DNA during replication; drought and salt stress cause oxidative damage; pathogen infection triggers host DNA damage responses.
- **Checkpoint response**: the ATR/ATM kinases and the plant-specific transcription factor SOG1 (SUPPRESSOR OF GAMMA RESPONSE 1) arrest the cell cycle and activate repair genes — loss of checkpoint function leads to genome instability, exploited in mutation breeding.

## References

- Buchanan, B.B., Gruissem, W., Jones, R.L. (2015). *Biochemistry & Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Nagata, K. et al. (2018). "DNA replication in plants." *Annual Review of Plant Biology* 69: 175–206.
- Inze, D. & De Veylder, L. (2006). "Cell cycle regulation in plants." *Annual Review of Genetics* 40: 77–105.
- Pellegrini, L. & Difino, E.M. (2017). "DNA replication in plants: From genome to epigenome." *Reviews in Cell Biology and Molecular Medicine* — review.
- Vriet, C. et al. (2003). "A role for AtORC1 in pre-replicative complex formation in plants." *EMBO Journal* 22: 1928–1936.
