---
title: Histone Modifications in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: epigenetics
topic: histone_modifications
document_type: foundations
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/epigenetics/histone_modifications.md
---

Histone modifications in plants are covalent chemical changes to histone proteins — methylation, acetylation, phosphorylation, ubiquitination, and others — that alter chromatin structure and gene accessibility without changing DNA sequence. They constitute the second major layer of epigenetic regulation (with DNA methylation, see `dna_methylation_in_plants.md`), marking genes and chromatin domains as active, repressed, or poised. Plant histone modifications regulate development (floral transition, meristem maintenance), stress responses, transposon silencing, and are increasingly implicated in heritable epigenetic phenomena (Buchanan et al.; Pikaard & Mittelsten Scheid 2014; see `chromatin_remodeling.md`).

## The histone code

Histone octamers (two each of H2A, H2B, H3, H4) wrap DNA into nucleosomes. Modifications on histone tails — especially H3 and H4 — create a combinatorial "code" read by effector proteins:

### Activating marks

- **H3K4me3** (trimethylation): active promoters; deposited by **ATX/ATXR** (ARABIDOPSIS TRITHORAX) and **SDG** (SET DOMAIN GROUP) methyltransferases.
- **H3K36me3**: transcribed gene bodies; deposited by **SDG4/ASHH2** (Trithorax-related).
- **H3K9ac, H3K14ac, H4K16ac**: histone acetylation loosens chromatin; deposited by **HAC** (HISTONE ACETYLTRANSFERASE) complexes; removed by **HDAC** (HISTONE DEACETYLASE).
- **H2Bub** (H2B ubiquitination): promotes H3K4 methylation and transcriptional elongation; deposited by **HUB** (HISTONE UBIQUITYLATION) proteins.

### Repressive marks

- **H3K27me3** (trimethylation): Polycomb-repressed genes; deposited by **PRC2** (Polycomb Repressive Complex 2: CLF/SWN + EMF2 + MSI1); removed by **REF6** (REFINED 6, JMJ demethylase).
- **H3K9me2**: heterochromatin and TEs; deposited by **SUVH/KRYPTONITE**; reads/writes DNA methylation (CMT3 loop).
- **H3K27me1**: heterochromatin at pericentromeric regions; deposited by **ATXR5/ATXR6**; critical for TE silencing.
- **H3K9me1**: repressive in some contexts.

### Other marks

- **H2A.Z**: histone variant deposited by **SWR1** complex; marks active promoters and is evicted during differentiation; also involved in temperature sensing (thermosensory memory).
- **H3.1 vs. H3.3**: replication-coupled H3.1 vs. replication-independent H3.3; H3.3 marks active chromatin.
- **Phosphorylation**: H3S10ph, H3S28ph — mitosis, stress, defense.
- **Ubiquitination**: H2Bub (activating), H2Aub (repressive, PRC1).

## Writers, readers, and erasers

- **Writers**: methyltransferases (SET domain proteins — ATX, SDG, CLF/SWN/EMF2 for PRC2, SUVH for H3K9me2), acetyltransferases (HAC1/HAC2, GNAT family), kinases.
- **Readers**: chromodomain proteins (LHP1 reads H3K27me3; HP1 reads H3K9me2), PHD fingers, bromodomains (acetyl-lysine readers).
- **Erasers**: histone demethylases (JMJ/KDM family — e.g., REF6 for H3K27me3, IBM1 for H3K9me2), deacetylases (HDAC6/HDAC19, SIR2 family).

## Polycomb group proteins

Polycomb complexes are master repressors of developmental genes:

- **PRC2** deposits H3K27me3 at target loci (e.g., *FLC* during vernalization — see `epigenetic_inheritance.md`).
- **PRC1** ubiquitinates H2A (H2Aub) and compacts chromatin downstream of H3K27me3.
- In plants, PRC2 components include **CLF/SWN** (methyltransferases), **EMF2** (homolog of Drosophila E(z)-associated), **MSI1** (WD40), and **FIE/FIS2** (imprinting-specific variants in endosperm — see `epigenetic_inheritance.md`).
- Loss of PRC2 causes ectopic expression of floral/homeotic genes — classic *emf* (embryonic flower) and *clf* mutants flower early and abnormally.

## Developmental regulation

- **Vernalization**: prolonged cold induces H3K27me3 at *FLC* through *VIN3*, *VRN2*, *LHP1* — an epigenetic memory of winter that persists after warming (see `epigenetic_inheritance.md`, `environmental_epigenetics.md`).
- **Meristem maintenance**: PRC2/H3K27me3 represses differentiation genes in stem cells; *WUSCHEL*–*CLV3* feedback maintains pluripotency.
- **Organ identity**: homeotic genes (*AGAMOUS*, *APETALA*) are regulated by histone modifications; Polycomb maintains repression of inappropriate organ identity programs.
- **Seed development**: FIS (Fertilization-Independent Seed) Polycomb components control endosperm growth; imprinted genes show parent-of-origin histone marks (see `epigenetic_inheritance.md`).

## Stress responses

Histone modifications respond dynamically to stress:

- **Drought/salt**: HDACs and HATs modulate stress gene expression; H3K4me3 increases at induced genes.
- **Pathogen defense**: H3K4me3 and acetylation activate defense genes; some pathogens target histone modifiers to suppress immunity.
- **Heat shock**: H2A.Z and H3K4me3 dynamics at heat-responsive genes.
- **Transgenerational stress memory**: some stress-induced histone marks persist for generations (debated — see `environmental_epigenetics.md`).

## Heritability and plasticity

- Histone marks are reset during gametogenesis and embryogenesis in most cases, but some persist — particularly H3K27me3 at vernalization-responsive loci and imprinted loci.
- The interplay between DNA methylation and histone marks is bidirectional: H3K9me2 recruits CMT3 (DNA methylation), and methylated DNA recruits histone methyltransferases (SUVH reads 5mC → H3K9me2).

## The plant histone modification toolkit

Plants have expanded histone-modifying enzyme families compared to animals:

- **Histone methyltransferases (HMTs)**: the SET-domain family is large — ATX/ATXR for H3K4me3, SDG4/ASHH2 for H3K36me3, CLF/SWN for H3K27me3, SUVH/KRYPTONITE for H3K9me2, ATXR5/6 for H3K27me1.
- **Histone demethylases (HDMs)**: JMJ/KDM family — REF6 removes H3K27me3, IBM1 removes H3K9me2, JMJ14/15/16 regulate H3K4me3.
- **Histone acetyltransferases (HATs)**: HAC1/HAC2, GNAT family — acetylate H3K9, H3K14, H4K16.
- **Histone deacetylases (HDACs)**: HDAC6, HDAC19, SIR2 family — remove acetyl groups, generally repressing transcription.
- **Histone kinases**: phosphorylate H3S10, H3S28 — involved in mitosis, stress, and defense.
- **Histone ubiquitin ligases**: HUB for H2Bub (activating), PRC1 components for H2Aub (repressive).

## Chromatin states and their readers

Histone marks are interpreted by "reader" proteins:

- **LHP1** (Like Heterochromatin Protein 1) reads H3K27me3 and recruits additional silencing factors — maintains Polycomb repression through mitosis.
- **HP1** reads H3K9me2 and promotes heterochromatin formation — links histone methylation to DNA methylation via CMT3.
- **Bromodomain proteins** read acetylated histones — recruit transcription machinery to active genes.
- **PHD fingers** read H3K4me3 — recruit chromatin remodelers and transcription factors to active promoters.

## References

- Pikaard, C.S. & Mittelsten Scheid, O. (2014). "Epigenetic regulation in plants." *Cold Spring Harbor Perspectives in Biology* 6: a019315.
- Shivaraju, M. &Queitsch, C. (2016). "Heterosis as a consequence of epigenetic states." *Trends in Genetics* 32: 125–137.
- Schmid, M. et al. (2008). "The Polycomb group proteins of *Arabidopsis thaliana*: sets with different functions." *The Plant Journal* 55: 702–716.
- Zhang, X. et al. (2007). "Identification of REF6 as a histone H3 lysine 27 demethylase." *Cell* 129: 815–826.
- Jiang, D. & Group, M. (2021). "Histone modifications in plants." *Molecular Plant* 14: 1527–1550.
- Tsaftaris, A.S. et al. (1996). "Epigenetic regulation of gene expression in plants." In *Epigenetics of Plants* — early framework.
