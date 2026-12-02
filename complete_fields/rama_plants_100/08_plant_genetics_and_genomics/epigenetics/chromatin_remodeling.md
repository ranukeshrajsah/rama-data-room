---
title: Chromatin Remodeling in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: epigenetics
topic: chromatin_remodeling
document_type: foundations
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/epigenetics/chromatin_remodeling.md
---

Chromatin remodeling in plants refers to ATP-dependent repositioning, ejection, or restructuring of nucleosomes by multi-protein complexes, changing DNA accessibility to transcription factors, RNA polymerases, and DNA repair machinery. Remodellers are classified into families — SWI/SNF, ISWI, CHD, INO80, and SWR1 — and they interact with histone modifications, DNA methylation, and noncoding RNAs to establish and maintain chromatin states (Buchanan et al.; Pikaard & Mittelsten Scheid 2014; see `histone_modifications.md`, `dna_methylation_in_plants.md`).

## Chromatin structure basics

- **Nucleosome**: ~147 bp DNA wrapped around a histone octamer; linker DNA between nucleosomes.
- **Chromatosome/30-nm fiber**: higher-order compaction; in plants, euchromatin and heterochromatin form distinct domains visible as chromocenters in interphase nuclei.
- **Accessibility**: transcription requires nucleosome-free regions (NFRs) or remodelled nucleosomes at promoters.

## Remodeller families

### SWI/SNF (BAF/PBAF)

- ATP-dependent, disrupts nucleosomes, exchanges histone variants; large complexes with actin-related proteins.
- Plant SWI/SNF subunits include **BRAHMA (BRM)**, **SPLAYED (SYD)**, **MINUSCULE (MINU)**, **CHR12** — mutations cause developmental defects (e.g., *brm* affects flowering time, hormone signaling).
- BRM interacts with Polycomb and Trithorax pathways; it is a hub in regulatory networks.

### ISWI

- Smaller complexes that space nucleosomes evenly; regulate heterochromatin and transcriptional repression.
- Plant ISWI proteins include **CHR11/CHR17** — double mutants show severe developmental defects and TE activation.

### CHD

- Chromodomain-helicase-DNA-binding proteins; some function in transcriptional activation, others in repression.
- **PKL/PKRP** (PICKLE) is a CHD3 protein that maintains repression of embryonic programs during seedling development — prevents vivipary.

### INO80

- Large complex involved in DNA damage response, replication stress, and transcription; exchanges histone H2A variants.

### SWR1

- **SWR1 complex** exchanges histone H2A for the variant **H2A.Z** at promoters; H2A.Z marks active regulatory regions and is involved in temperature sensing and stress memory (see `histone_modifications.md`).

## Remodelling in development

- **Cell fate specification**: remodelers establish and maintain cell-type-specific chromatin states; e.g., SWI/SNF at floral organ identity loci.
- **Stem cell maintenance**: BRM and other remodelers regulate *WUSCHEL–CLV3* expression in the shoot apical meristem.
- **Embryogenesis**: PKL and PRC2 maintain repression of embryonic genes during seedling growth; loss causes vivipary and homeotic defects.
- **Vernalization**: remodelers contribute to *FLC* silencing and memory establishment (see `epigenetic_inheritance.md`).

## Remodelling and genome defense

- **DDM1** (SWI2/SNF2 family): required for accessing heterochromatic DNA to maintain DNA methylation and histone marks; *ddm1* mutants lose TE silencing (see `dna_methylation_in_plants.md`).
- **AtCHR19** and related remodelers maintain heterochromatin at pericentromeres.
- RdDM pathway components recruit remodelers to establish silencing (see `rna_interference_and_small_rnas.md`).

## Remodelling and stress

- **Heat shock**: SWI/SNF remodels nucleosomes at heat-responsive genes within minutes; H2A.Z dynamics are involved.
- **Drought/salt**: chromatin remodelers modulate stress gene accessibility; some remodeler mutants show stress hypersensitivity.
- **Pathogen defense**: remodelers regulate defense gene priming — "defense priming" involves H3K4me3 and remodeler activity at defense loci.
- **Environmental memory**: some stress-induced chromatin changes persist through mitosis, enabling "stress priming" in progeny cells (see `environmental_epigenetics.md`).

## Mechanism details

- Remodelers use ATP hydrolysis to slide, eject, or exchange nucleosomes; some can evict histone octamers entirely, creating NFRs.
- Remodeling is often coupled to histone modification: H3K27me3-marked nucleosomes are compacted by PRC1; remodelers reposition them.
- Nucleosome positioning affects transcription factor binding: TFs preferentially bind nucleosome-free or remodelled regions.

## Experimental approaches

- **ChIP-seq** for histone marks and remodeler occupancy.
- **ATAC-seq** for chromatin accessibility (remodelled regions become accessible).
- **MNase-seq** for nucleosome positioning.
- **Mutant analysis**: BRM, SYD, CHR11/17, PKL, DDM1 mutants reveal function.
- **Biochemical reconstitution**: in vitro remodeler assays with defined nucleosomes.

## Remodeler mechanisms in detail

ATP-dependent chromatin remodelers share a common architecture but differ in function:

- **SWI/SNF**: large multi-subunit complexes (~10–15 proteins) that disrupt nucleosomes — slide, eject, or exchange histones; plant complexes include actin-related proteins (ARP4/6/7) and bromodomain-containing subunits that read acetylation.
- **ISWI**: smaller complexes that space nucleosomes evenly — primarily repressive; plant CHR11/CHR17 double mutants show severe defects.
- **CHD**: chromodomain-helicase-DNA-binding — some activate (CHD1-like), others repress (CHD3/PKL maintains repression of embryonic genes).
- **INO80**: large complex for DNA damage response and replication stress — exchanges histone variants during repair.
- **SWR1**: specifically exchanges H2A for H2A.Z at promoters — marks active regulatory regions; also involved in temperature sensing.

## Remodelers in plant development

- **BRM (BRAHMA)**: SWI/SNF ATPase — regulates flowering time, hormone signaling, and stress responses; interacts with both Polycomb (repression) and Trithorax (activation) pathways.
- **SYD (SPLAYED)**: SWI/SNF — regulates flower development and stress responses.
- **PKL (PICKLE)**: CHD3 — maintains repression of embryonic programs during seedling growth; loss causes vivipary.
- **DDM1**: required for heterochromatin access — maintains DNA methylation and TE silencing (see `dna_methylation_in_plants.md`).
- **AtCHR19**: maintains heterochromatin at pericentromeres and nucleolus organizer regions.

## References

- Pikaard, C.S. & Mittelsten Scheid, O. (2014). "Epigenetic regulation in plants." *Cold Spring Harbor Perspectives in Biology* 6: a019315.
- Wu, W. et al. (2012). "Structural basis for the versatile and dynamic mechanism of the chromatin remodeler SWI/SNF." *PNAS* 109: 14801–14806 — general SWI/SNF mechanism.
- Han, S.K. et al. (2016). "The plant SWI/SNF chromatin remodeling complex." *Plant Physiology* 171: 1102–1118.
- Zhang, X. & Chen, Z.J. (2011). "Histone dynamics and epigenetic inheritance." *Trends in Plant Science* 16: 409–416.
- Dinneny, J.R. & Yanofsky, M.F. (2005). "The *Arabidopsis* PICKLE gene: a regulator of seedling development." *Genetics* 169: 1903–1914.
