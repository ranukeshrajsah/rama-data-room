---
title: The Chloroplast Genome
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: genomes
topic: chloroplast_genome
document_type: foundations
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/genomes/chloroplast_genome.md
---

The **chloroplast genome** (plastome) is a circular, double-stranded DNA molecule of typically 120–160 kilobases found in the stroma of chloroplasts. It encodes a small but essential set of genes for photosynthesis, transcription, and translation, and is inherited almost exclusively maternally in angiosperms. Chloroplast genomes are among the most conserved of all genomes, yet they vary enough in structure and sequence to serve as powerful tools for phylogenetics and population genetics.

## Definitions

- **Plastid**: any of a family of related organelles in plant cells, including chloroplasts, chromoplasts, amyloplasts, and etioplasts; all share a common developmental origin and a similar genome.
- **Plastome**: the complete chloroplast (or plastid) genome.
- **Quadripartite structure**: the typical chloroplast genome layout, consisting of two single-copy regions separated by two inverted repeats.
- **Inverted repeat (IR)**: a pair of identical sequences in opposite orientations; in chloroplasts, the large IR (IRa/IRb) is typically 20–30 kb and contains the rRNA genes.
- **Homoplasmy/heteroplasmy**: the state of having all copies of the organelle genome identical (homoplasmic) or a mixture of variants (heteroplasmic).

## Structure and gene content

A typical angiosperm chloroplast genome has a **quadripartite** structure:

- **Large single-copy (LSC) region**: ~80–90 kb, containing most photosynthesis and biosynthesis genes.
- **Small single-copy (SSC) region**: ~15–20 kb, containing genes such as *ndhF* and some tRNAs.
- **Two inverted repeats (IRa, IRb)**: ~20–30 kb each, containing the four ribosomal RNA genes (*rrn16*, *rrn23*, *rrn4.5*, *rrn5*), some tRNAs, and a few protein-coding genes.

Total gene content is typically ~110–130 genes:
- **~80 protein-coding genes**, including photosystem I and II subunits (*psa*, *psb*), cytochrome b6f complex (*pet*), ATP synthase (*atp*), RuBisCO large subunit (*rbcL*), NADH dehydrogenase (*ndh*, in most angiosperms), and RNA polymerase subunits (*rpo*).
- **~30 tRNA genes** and **4 rRNA genes** (in the IR).

Not all plastid genes are in the chloroplast genome — many subunits of photosynthetic complexes are encoded in the nucleus and imported (see `plant_genome_organization.md`). The division of labor means the plastome is a relatively small, highly conserved component of the total cellular genome.

## Genome size variation

Chloroplast genomes are remarkably conserved in size among angiosperms, typically 120–160 kb, but exceptions exist:

- **Conifer chloroplasts** lack one IR (the SSC is fused into a single-copy region) and have a somewhat different gene arrangement.
- **Some legumes** (e.g., *Medicago truncatula*) have lost the IR entirely and have a linear or rearranged genome.
- **Algae** show much greater diversity, including linear genomes, fragmented genomes, and genomes with introns in unusual places.

## Inheritance and transmission

Chloroplast DNA is inherited **maternally** in most angiosperms because the egg cell contributes the plastids while sperm typically does not. This produces classic non-Mendelian inheritance patterns:

- A cross between a green and a variegated (chlorophyll-deficient) parent produces all-green or all-variegated offspring depending on the maternal parent, not a 3:1 Mendelian ratio.
- **Heteroplasmy** — the coexistence of wild-type and mutant plastomes in a single cell — can produce variegation, where cells with high mutant-plastome load lose chlorophyll function and appear white.

In some species (e.g., *Chlamydomonas*, some gymnosperms, and some angiosperms like *Pelargonium*), chloroplasts can be transmitted paternally or biparentally. The mechanisms controlling plastid transmission are not fully understood but involve degradation of paternal plastids in the zygote.

## Evolutionary rate and phylogenetic utility

Chloroplast DNA evolves at a moderate rate — slower than nuclear noncoding DNA but faster than many nuclear coding regions. Specific genes have different evolutionary rates:

- **Slowly evolving**: *rbcL* (RuBisCO large subunit) — useful for deep phylogenetic relationships.
- **Moderately evolving**: *matK* (maturase K, involved in intron splicing) — the most commonly used chloroplast marker for plant barcoding.
- **Rapidly evolving**: intergenic spacers and introns — useful for population-level and species-level phylogenetics.

The combination of maternal inheritance, conserved structure, and moderate evolutionary rate makes chloroplast genomes ideal for:
- **DNA barcoding** of plant species (the "rbcL + matK" core barcode proposed by the Consortium for the Barcode of Life).
- **Phylogenetic reconstruction** at the family and genus level.
- **Population genetics** studies of seed-mediated gene flow.
- **Crop improvement**: chloroplast transformation is technically feasible in some species (e.g., tobacco, tomato) and offers advantages such as high transgene copy number and no risk of pollen-mediated transgene escape (in species with maternal inheritance).

## Chloroplast gene expression and regulation

Chloroplast genes are transcribed by a **plastid-encoded RNA polymerase (PEP)** and, in some species, a **nuclear-encoded RNA polymerase (NEP)** imported into the plastid. PEP transcribes photosynthesis-related genes; NEP transcribes housekeeping genes (rRNAs, tRNAs, ribosomal proteins). mRNAs are processed by splicing (many chloroplast introns are group I or group II self-splicing introns), 5′- and 3′-end processing, and editing (C-to-U conversions at specific sites).

Translation uses the standard genetic code (with a few exceptions, e.g., UGA encodes tryptophan in some chloroplasts). Ribosomes in chloroplasts are 70S-type (bacterial-like), reflecting the endosymbiotic origin of plastids.

## Chloroplast genome engineering

Chloroplast transformation — introducing foreign DNA into the chloroplast genome — is feasible in several species (notably tobacco, *Nicotiana tabacum*, where it was first demonstrated in 1988 by Svab, Hajdukiewicz, and Maliga). Advantages include:

- **High copy number**: each chloroplast contains multiple genome copies, and each cell contains many chloroplasts, so transgene expression can be extremely high.
- **No gene silencing**: chloroplast genomes lack the RNAi machinery that silences nuclear transgenes.
- **Maternal inheritance**: transgenes are not transmitted via pollen in most species, reducing the risk of outcrossing.

Disadvantages include difficulty of transformation (only feasible in a few species), inability to express proteins requiring complex eukaryotic post-translational modifications, and the risk of disrupting essential plastid genes.

## Key chloroplast genes of interest

| Gene | Function | Evolutionary rate | Typical use |
|------|----------|-------------------|-------------|
| *rbcL* | RuBisCO large subunit | Slow | Deep phylogeny |
| *matK* | Group I intron maturase | Moderate | DNA barcoding |
| *trnL-F* | tRNA-Leu intron/spacer | Fast | Population genetics |
| *ndhF* | NADH dehydrogenase subunit | Moderate | Species-level phylogeny |
| *psbA* | Photosystem II protein | Moderate | Herbicide resistance studies |

## Open questions

- What mechanisms control the balance between paternal and maternal plastid transmission?
- How do chloroplast genomes evolve in the absence of recombination (they are effectively non-recombining, uniparentally inherited molecules)?
- Can chloroplast transformation be extended to more crop species?
- What is the functional significance of the many "ORF" (open reading frame) genes of unknown function in the chloroplast genome?

## Plastome evolution and variation

- **Quadripartite structure**: large single-copy (LSC), small single-copy (SSC), and two inverted repeats (IRa/IRb) — the IRs are identical and can expand/contract, moving genes between single-copy and repeat regions.
- **Gene content**: ~120–130 genes — 4 rRNAs, ~30 tRNAs, ~80 proteins for photosynthesis (psa, psb, pet, atp, rbcL) and gene expression (rpo, rps, rpl).
- **Endosymbiotic gene transfer**: most ancestral cyanobacterial genes moved to the nucleus — plastid-encoded proteins are now only ~10% of plastid proteome; the rest are nuclear-encoded, synthesized in cytoplasm, imported.
- **Recombination**: plastomes recombine via homologous recombination — can produce isomeric forms; paternal leakage allows biparental recombination in some species.
- **RNA editing**: plastid transcripts undergo C-to-U editing — PPR proteins recognize and edit specific sites (see `transcription_and_rna_processing.md`).
- **Transcription**: plastid-encoded RNA polymerase (PEP) and nuclear-encoded polymerase (NEP) both transcribe plastid genes — PEP for photosynthesis genes, NEP for housekeeping genes.

## References

- Palmer, J.D. Chloroplast DNA structure and evolution. *The Molecular Biology of Plants* (Stumpf, ed.), Cold Spring Harbor Laboratory Press, 1987.
- Sugiura, M. The chloroplast genome. *Plant Molecular Biology* 61:557–575, 2006.
- Daniell, H. et al. Plant chloroplasts as photosynthetic green factories for protein production. *Plant Biotechnology Journal* 17:1145–1157, 2019.
- Hollingsworth, P.M. et al. A DNA barcode for land plants. *Proceedings of the National Academy of Sciences* 106:12794–12797, 2009.
- Jansen, R.K. & Ruhlman, T.A. Plastid genomes of seed plants. In *Plastid Evolution in Algae, Land Plants, and Protists*, Academic Press, 2012.
