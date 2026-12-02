---
title: Epigenetics of Development in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: epigenetics
topic: epigenetics_of_development
document_type: foundations
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/epigenetics/epigenetics_of_development.md
---

The epigenetics of plant development concerns how chromatin states — DNA methylation, histone modifications, chromatin remodeling, and noncoding RNAs — establish, maintain, and erase cell fates during the plant life cycle. Unlike animals, plants develop continuously from meristems, regenerate tissues, and undergo major phase transitions (juvenile-to-adult, vegetative-to-reproductive, flowering) that are controlled by epigenetic memory. Key developmental processes regulated epigenetically include seed germination, meristem maintenance, floral transition (especially vernalization), organ identity, and seed/endosperm development (Pikaard & Mittelsten Scheid 2014; see `histone_modifications.md`, `epigenetic_inheritance.md`).

## Cell fate specification and maintenance

- **Meristem stem cells**: the shoot apical meristem maintains pluripotent cells via *WUSCHEL–CLV3* feedback; chromatin states keep stem cells undifferentiated — Polycomb represses differentiation genes (see `chromatin_remodeling.md`).
- **Differentiation**: as cells leave the meristem, PRC2 deposits H3K27me3 at stem-cell genes, silencing them; Trithorax/ATX marks activate differentiation genes.
- **Cell memory**: differentiated cells maintain identity through stable chromatin states inherited through mitosis — e.g., leaf cells retain H3K27me3 at floral genes.

## Seed development and germination

- **Imprinting**: endosperm development requires balanced parental genomes; *MEA*, *FIS2*, *FIS3* are imprinted Polycomb genes controlling endosperm growth (see `epigenetic_inheritance.md`).
- **Seed maturation**: *LEC1*, *ABI3*, *FUS3* activate maturation programs; Polycomb represses them during vegetative growth via H3K27me3.
- **Germination**: seed dormancy involves ABA signaling and chromatin states; *PKL* (PICKLE) maintains repression of embryonic programs during seedling growth — loss causes vivipary (see `chromatin_remodeling.md`).

## Floral transition: the vernalization paradigm

Vernalization — the requirement for prolonged cold to induce flowering — is the best-understood epigenetic developmental process:

- **FLC** (FLOWERING LOCUS C) encodes a MADS-box repressor of flowering; it is highly expressed in autumn, preventing premature flowering.
- **Cold induction**: prolonged cold recruits *VIN3* (vernalization-insensitive 3, a PHD-finger protein) to *FLC*; *VIN3* recruits PRC2 (*CLF*, *EMF2*, *FIE*) which deposits H3K27me3 across the *FLC* locus.
- **Epigenetic memory**: H3K27me3 at *FLC* persists through mitosis after warming — a stable memory of winter that keeps *FLC* silenced until spring. *LHP1* (like heterochromatin protein 1) reads H3K27me3 to maintain silencing.
- **Reset in seeds**: *FLC* is reactivated in the next generation's embryo — the vernalization memory is erased in gametes/early embryo by *REF6* (H3K27me3 demethylase) and chromatin remodelers.
- Other vernalization genes: *VRN1* (AP2/ERF activator), *VRN2* (PRC2 component — *EMF2* homolog), *SVP*, *FCA*, *FY*.

This system demonstrates how environment (cold) is converted into stable epigenetic memory that times development — a paradigm for environmental epigenetics (see `environmental_epigenetics.md`).

## Flower development

- **Organ identity**: the ABC model of floral organ identity is implemented by MADS-box transcription factors (*AP1*, *AP3*, *PI*, *AG*, *SEP*) whose expression is controlled by chromatin states — e.g., *AGAMOUS* is silenced by Polycomb in vegetative tissues and activated in whorl 3/4.
- **Meristem determinacy**: floral meristems become determinate through *AG* activation and *WUSCHEL* downregulation.

## Root and shoot development

- **Root meristem**: *PLT* (PLETHORA) gradients specify root cell fates; chromatin states maintain the quiescent center and stem cell niche.
- **Lateral roots**: *LBD16/18/29* specify founder cells; auxin gradients and chromatin accessibility control initiation.
- **Leaf patterning**: *AS1/AS2* repress *KNOX* genes in leaves; *STM* maintains *KNOX* expression in meristems — a classic chromatin-level switch between indeterminate and determinate growth.

## Stress-induced developmental plasticity

- **Drought/salt**: stress delays flowering, promotes early senescence, alters root architecture — mediated by chromatin changes at developmental genes (see `environmental_epigenetics.md`).
- **Pathogen response**: defense genes are primed by H3K4me3 and acetylation; chromatin-level defense priming persists for days.
- **Phase transitions**: miRNA–TF modules (*miR156*–*SPL*, *miR172*–*AP2*) time juvenile-to-adult and vegetative-to-reproductive transitions; chromatin states reinforce these switches.

## Epigenetic reprogramming

Plants undergo two major reprogramming events:

- **Gametogenesis**: DNA methylation is largely erased in sperm and the central cell; histone marks are reset; transposons are re-silenced by RdDM in the zygote.
- **Early embryogenesis**: the zygote genome is reprogrammed — imprints are erased and re-established, developmental genes are reset, and totipotency is restored.

## Experimental approaches

- **ChIP-seq** for histone marks and TF occupancy at developmental loci.
- **Bisulfite sequencing** for DNA methylation.
- **ATAC-seq** for chromatin accessibility.
- **Mutant analysis**: *clf*, *emf2*, *fie*, *pkl*, *vin3*, *ld* (LHP1) mutants reveal function.
- **Reporter assays**: GUS/luciferase reporters with native promoters show spatiotemporal expression patterns.

## Phase transitions as epigenetic switches

Major developmental transitions are controlled by epigenetic switches:

- **Seed-to-seedling**: dormancy → germination involves ABA/GA signaling and chromatin changes at germination genes; *PKL* maintains repression of embryonic programs until the correct developmental stage.
- **Juvenile-to-adult**: *miR156*–*SPL* and *miR172*–*AP2* modules time the transition — chromatin states reinforce these switches; the juvenile phase is maintained by Polycomb repression of adult genes.
- **Vegetative-to-reproductive**: the floral transition integrates photoperiod (*CONSTANS*–*FT*), vernalization (*FLC* silencing), and autonomous pathways (*FLC*/*SVP* repression) — epigenetic memory of winter is the key innovation allowing temperate plants to time flowering.
- **Organ identity**: homeotic genes (*AGAMOUS*, *APETALA*) are silenced in wrong tissues by Polycomb and activated in correct positions by Trithorax — the epigenetic basis of the ABC model.
- **Senescence**: age-dependent gene expression changes involve chromatin remodeling and DNA methylation changes — senescence-associated genes are derepressed with age.

## Imprinting and parent-of-origin effects

- **Endosperm imprinting**: *MEA*, *FIS2*, *FIS3* are imprinted Polycomb genes controlling endosperm growth — maternal expression promotes growth, paternal expression restrains it; imbalance causes seed defects.
- **Mechanism**: DME demethylase in the central cell demethylates maternal alleles; male gametes have different methylation patterns; the result is parent-of-origin-specific expression.
- **Evolutionary significance**: imprinting may reflect parental conflict over resource allocation to offspring — kinship theory predicts paternal genes favor more resource extraction, maternal genes favor balanced allocation.
- **Other imprinted loci**: beyond FIS genes, additional imprinted loci are being discovered — epigenomics continues to reveal the scope of plant imprinting.

## References

- Pikaard, C.S. & Mittelsten Scheid, O. (2014). "Epigenetic regulation in plants." *Cold Spring Harbor Perspectives in Biology* 6: a019315.
- Sung, S. & Amasino, R.M. (2004). "Vernalization and epigenetics." *Trends in Plant Science* 9: 355–360.
- Berry, S. & Dean, C. (2015). "Environmental perception and epigenetic memory: mechanistic insight through *FLC*." *The Plant Journal* 83: 133–148.
- Mozgova, I. & Hennig, L. (2015). "Polycomb repressive complex 2 in plants." *Current Opinion in Plant Biology* 27: 87–92.
- Kinoshita, T. et al. (2004). "Polycomb group proteins of the *FIS2-FIE-EMF2* complex." *Plant Cell* 16: 2676–2687.
- deal, R.B. & MacMillan, C. (2018). "Polycomb group proteins and flowering time control in plants." *Seminars in Cell & Developmental Biology* 81: 115–124.
