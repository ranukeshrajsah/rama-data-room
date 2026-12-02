---
title: DNA Methylation in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: epigenetics
topic: dna_methylation_in_plants
document_type: foundations
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/epigenetics/dna_methylation_in_plants.md
---

DNA methylation in plants is the covalent addition of a methyl group to cytosine (forming 5-methylcytosine, 5mC), catalyzed by DNA methyltransferases. It is the dominant epigenetic mark in plant genomes — present in CG, CHG, and CHH contexts (H = A, T, or C) — and serves two major functions: silencing transposable elements and repeats (genome defense), and regulating gene expression during development and in response to environment (Buchanan et al.; Finnegan & Dennis 1993; see `epigenetic_inheritance.md`).

## Methylation contexts and distribution

- **CG methylation**: symmetric methylation on both strands at CpG dinucleotides; maintained by **MET1** (METHYLTRANSFERASE 1) after DNA replication via hemimethylated DNA recognition. CG methylation is common in gene bodies and silenced TEs; gene-body CG methylation often correlates with active transcription.
- **CHG methylation**: methylation at CpNpG; maintained by **CMT3** (CHROMOMETHYLASE 3), which reads H3K9me2 histone marks — a self-reinforcing loop between DNA and histone methylation.
- **CHH methylation**: asymmetric methylation at CpNpH; established de novo by **DRM2** (DOMAINS REARRANGED METHYLTRANSFERASE 2) through **RdDM** (RNA-directed DNA methylation — see `rna_interference_and_small_rnas.md`), and maintained by **CMT2** (reads H3K9me2) and **DRM2**.

Most plant TEs and repeats are heavily methylated; genes typically have low promoter methylation but moderate gene-body CG methylation.

## The methylation machinery

### De novo and maintenance methyltransferases

- **MET1**: maintenance CG methyltransferase; recognizes hemimethylated CG after replication.
- **CMT3**: CHG maintenance; binds H3K9me2 via its chromodomain; reinforces heterochromatin.
- **DRM2**: de novo CHH/CHG methylation; recruited by AGO4–siRNA complexes to RdDM targets.
- **CMT2**: CHH maintenance in heterochromatin; reads H3K9me2; targets long TEs.
- **DDM1**: SWI2/SNF2-like chromatin remodeler required for access to heterochromatic DNA; *ddm1* mutants lose methylation at TEs and show developmental defects.

### Demethylases (active removal)

- **ROS1/DME/DML**: ROS1-like DNA glycosylases remove 5mC via base-excision repair; **ROS1** acts broadly, **DME** (DEMETER) is expressed in the central cell/endosperm and is essential for imprinting (see `epigenetic_inheritance.md`).

## RdDM: RNA-directed DNA methylation

The plant-specific pathway linking small RNAs to methylation (detailed in `rna_interference_and_small_rnas.md`):

- **Pol IV** transcribes heterochromatin → **RDR2** makes dsRNA → **DCL3** produces 24-nt siRNAs → **AGO4** loads siRNA → siRNA guides AGO4 to **Pol V** transcripts → **DRM2** methylates target cytosines.
- RdDM is essential for silencing newly integrated TEs and transgenes; it also spreads methylation and maintains epigenetic memory.

## Biological functions

- **Transposon silencing**: the primary role — methylated TEs cannot transpose; loss of methylation activates TEs and causes genome instability.
- **Gene regulation**: promoter methylation represses genes; gene-body CG methylation may enhance splicing accuracy and prevent cryptic transcription initiation.
- **Developmental regulation**: vernalization silences *FLC* via H3K27me3 and DNA methylation; seed development involves DME-mediated demethylation of imprinted genes (see `epigenetics_of_development.md`).
- **Stress responses**: drought, salt, and pathogen stress alter methylation patterns; some stress-induced methylation changes are heritable (see `environmental_epigenetics.md`).
- **Hybrid vigor/heterosis**: F1 hybrids often show altered methylation; epigenetic changes contribute to heterosis in some systems.

## Epigenetic inheritance of methylation

Methylation patterns can be transmitted through meiosis and mitosis:

- **MET1-mediated CG maintenance** is the most stable; CHG/CHH methylation is more dynamic and often reset.
- **Paramutation**: at loci like maize *b1*, siRNAs mediate heritable transcriptional silencing without DNA sequence change (see `epigenetic_inheritance.md`).
- **Transgenerational epigenetic inheritance** is debated: while methylation changes can persist for generations, most are reset during gametogenesis/embryogenesis (see `epigenetic_inheritance.md`).

## Methods for studying methylation

- **Bisulfite sequencing**: gold standard for single-base resolution methylation mapping.
- **McrBC digestion**: enrichment of methylated DNA.
- **Nanopore direct methylation calling**: emerging long-read method.
- **Mutant analysis**: *met1*, *ddm1*, *cmt3*, *drm2*, RdDM mutants reveal function.

## The methylation machinery in detail

The plant methylation system is more complex than in animals:

- **MET1 (CG maintenance)**: recognizes hemimethylated CG dinucleotides after replication and methylates the daughter strand — without MET1, CG methylation is lost within one generation.
- **CMT3 (CHG maintenance)**: reads H3K9me2 via its chromodomain and methylates CHG — the histone mark recruits the DNA methyltransferase, creating a self-reinforcing silencing loop.
- **DRM2 (de novo)**: recruited by AGO4-siRNA complexes to RdDM targets; methylates CHH and CHG at loci specified by small RNAs.
- **CMT2 (CHH maintenance)**: reads H3K9me2 and methylates CHH in heterochromatic regions — targets long TEs that produce few small RNAs.
- **DDM1**: a SWI2/SNF2-family chromatin remodeler required for accessing heterochromatic DNA — without it, methyltransferases cannot reach their targets.
- **Demethylases**: ROS1, DME, DML proteins are DNA glycosylases that excise 5mC via base-excision repair — DME is essential for endosperm imprinting.

## RdDM pathway mechanics

The RNA-directed DNA methylation pathway is unique to plants:

1. **Pol IV** transcribes heterochromatic regions into scaffold RNAs.
2. **RDR2** converts ssRNA to dsRNA.
3. **DCL3** dices dsRNA into 24-nt siRNAs.
4. **HEN1** methylates siRNA 3′ ends.
5. **AGO4** loads siRNAs into RISC.
6. **Pol V** transcribes target loci, producing scaffold transcripts.
7. AGO4-siRNA binds Pol V transcripts.
8. **DRM2** is recruited to methylate cytosines at the target.

This pathway links RNA interference to transcriptional silencing and is essential for TE control — mutants in any component show TE activation and developmental defects.

## References

- Finnegan, E.J. & Dennis, E.S. (1993). "Methylation of cytosine in plant DNA." In *Plant Gene Research* — foundational review.
- Law, J.A. & Jacobsen, S.E. (2010). "Establishing, maintaining and modifying DNA methylation in plants and animals." *Nature Reviews Genetics* 11: 204–220.
- Matzke, M.A. & Mosher, R.A. (2014). "RNA-directed DNA methylation: an epigenetic pathway of increasing complexity." *Nature Reviews Genetics* 15: 394–408.
- Teixeira, F.K. et al. (2009). "A role for the SWI2/SNF2 chromatin-remodeling factor DDM1 in the Arabidopsis RdDM pathway." *Current Biology* 19: 90–95.
- Lindroth, A.M. et al. (2001). "Preferential loss of DNA methylation accompanying inbreeding in *Arabidopsis*." *Nature Genetics* 29: 435–438.
- Pikaard, C.S. & Mittelsten Scheid, O. (2014). "Epigenetic regulation in plants." *Cold Spring Harbor Perspectives in Biology* 6: a019315.
