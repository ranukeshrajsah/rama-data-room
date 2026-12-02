---
title: Plastid Genome Evolution
corpus_id: plants
domain: 04_plant_evolution
subdomain: origins
topic: plastid_genome_evolution
document_type: mechanism
biological_scale: molecular
geographic_scope: global — plastid genomes across Archaeplastida
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/04_plant_evolution/origins/plastid_genome_evolution.md
---

Plastid genome evolution covers the fate of the cyanobacterial genome after endosymbiotic capture: massive gene loss, genome reduction, structural reorganization, and the ongoing transfer of genetic information to the host nucleus. The plastid genomes of modern plants — from green algae to flowering plants — are among the most reduced organellar genomes in any lineage, and their evolutionary history illuminates how endosymbiosis reshaped both the organelle and the host cell.

## The ancestral cyanobacterial genome

The cyanobacterium that became the plastid had a genome estimated at ~3,000–5,000 protein-coding genes, organized in a single circular chromosome with a complex regulatory apparatus. Modern plastid genomes retain only a tiny fraction of this — typically **100–200 protein-coding genes** plus rRNAs and tRNAs — representing a reduction of roughly 95% or more. Even the most gene-rich plastid genomes (some red algae retain ~200 genes; glaucophytes ~140–170) are far smaller than their cyanobacterial ancestor.

## Patterns of gene loss

Gene loss from the plastid proceeded in a characteristic order:

### Functions lost entirely

- **Biosynthesis of most cellular components**: fatty acids, amino acids, nucleotides, cofactors, and cell-wall precursors moved to host control. The plastid retains only those biosynthetic pathways essential to its own function (e.g., some steps of porphyrin/chlorophyll synthesis, fatty acid synthesis for thylakoid lipids).
- **Environmental stress responses**: cyanobacteria possess extensive systems for UV protection, desiccation tolerance, and nutrient scavenging. These were largely lost because the host cytosol provides protection and the plastid is shielded from the environment by the cell.
- **Mobile genetic elements**: transposons, insertion sequences, and phage defense systems — abundant in free-living cyanobacteria — were eliminated during genome reduction. This is why plastid genomes are unusually stable compared to bacterial genomes.

### Functions retained

Genes retained in the plastid genome are almost exclusively those encoding:

- **Photosynthetic machinery**: subunits of photosystems I and II, cytochrome *b₆f*, ATP synthase, and components of the light-harvesting apparatus — proteins whose synthesis is tightly coupled to membrane insertion and organelle assembly.
- **Plastid gene expression**: ribosomal RNAs, ribosomal proteins, tRNAs, and RNA polymerase subunits needed for the organelle's own transcription and translation.
- **A small set of housekeeping genes**: e.g., *accD* (acetyl-CoA carboxylase subunit, in many lineages), *clpP* (a protease), and *matK* (a maturase involved in splicing a group II intron).

The principle governing retention is **co-localization for redox regulation**: proteins involved in photosynthetic electron transport and thylakoid assembly must be synthesized in the plastid because their expression must be coordinated with the organelle's redox state — a feedback loop that cannot be mediated across the envelope.

## Mechanism of endosymbiotic gene transfer

Gene transfer from plastid to nucleus occurs through a multi-step process:

1. **DNA release**: plastid genomes occasionally break or are degraded, releasing DNA fragments into the cytosol — either through organelle turnover or membrane damage.
2. **Nuclear uptake**: some fragments are taken up by the nucleus (mechanism unclear — possibly during cell division or through nuclear pores).
3. **Integration**: fragments may integrate into nuclear chromosomes; most are nonfunctional and lost, but occasionally a gene is retained if it acquires a **transit peptide** and can be imported back into the plastid.
4. **Functionalization**: for the nuclear copy to replace the plastid copy, it must acquire a transit peptide (targeting sequence) and replace the original. Once the plastid copy is lost, the transfer is complete.

This process is ongoing: nuclear genomes of plants contain thousands of plastid-derived sequences (**NUPTs**, nuclear plastid DNA), many nonfunctional, documenting the history of transfer. Some NUPTs are functional — e.g., the nuclear-encoded *rbcS* gene (small subunit of RuBisCO) in all green plants descends from a plastid gene that moved to the nucleus early in streptophyte evolution, while the large subunit *rbcL* remains plastid-encoded in most lineages (an exception: some legumes have lost *rbcL* entirely and use a nuclear-encoded substitute).

## Genome structure and its evolution

Plastid genomes show remarkable structural diversity across lineages:

- **Green algal and land plant plastids**: typically a single circular chromosome of ~120–160 kb (land plants) up to ~200+ kb in some algae, with two inverted repeats (IRa and IRb) flanking the ribosomal RNA genes. Gene order is highly conserved across vascular plants — one of the most stable genome organizations known.
- **Red algal plastids**: larger (~150–200 kb) with more variable gene content; some retain genes lost in green lineages.
- **Glaucophyte plastids**: intermediate in size and gene content; retain peptidoglycan in the envelope and a cyanobacterial-type cell-wall synthesis pathway partially intact.
- **Structural variation**: some lineages have lost one or both inverted repeats (e.g., some legumes, grasses have unusual IR configurations), undergone gene inversions, or acquired introns from group I/II types. The IR is thought to stabilize the genome by enabling gene conversion between the two copies — lineages that lose it often show elevated rearrangement rates.

## Inverted repeats and genome stability

The **inverted repeat (IR)** regions — two identical sequences in opposite orientations — are a defining feature of most land plant plastid genomes. They serve as substrates for homologous recombination, which can repair mutations and maintain gene order. Lineages that have lost the IR (e.g., some Fabaceae, some orchids) show higher rates of structural rearrangement and gene loss — supporting the hypothesis that the IR acts as a genomic stabilizer. This has practical consequences: plastid genome rearrangements are used as phylogenetic markers and have implications for plastid transformation technology.

## Rate of evolution and phylogenetic utility

Plastid genomes evolve at rates intermediate between mitochondrial and nuclear genomes, but with important variation:

- **Substitution rates**: plastid protein-coding genes evolve slower than nuclear genes but faster than mitochondrial genes in some lineages. Rates vary among genes — *matK* and some intergenic regions evolve rapidly and are useful for species-level phylogenetics; *rbcL* is slower and better for deep divergences.
- **RNA editing**: many land plant plastid transcripts undergo C-to-U (and sometimes U-to-C) RNA editing, a process of post-transcriptional modification that corrects genomic errors. Editing sites are lineage-specific and have been used as phylogenetic characters.
- **Gene loss as phylogenetic signal**: independent losses of the same gene (e.g., *accD*, *ycf1*, *ycf2*) in different lineages provide rare genomic changes useful for resolving deep nodes.

## Plastid-nuclear coevolution

Because most plastid genes moved to the nucleus, plastid function depends on thousands of nuclear-encoded proteins being imported back. This creates a **coevolutionary dependency**:

- Nuclear genes encoding plastid-targeted proteins must maintain transit peptides compatible with the TIC/TOC machinery.
- Plastid genes must remain compatible with nuclear-encoded polymerases, ribosomal proteins, and regulatory factors.
- This compatibility is disrupted in interspecific hybrids, producing **plastid-nuclear incompatibility** — a major mechanism of hybrid sterility and speciation (see `../speciation_and_diversification/hybridization_and_introgression.md`).

The phenomenon has practical applications: plastid transformation requires co-transformation of nuclear genes; CMS (cytoplasmic male sterility) systems used in agriculture exploit plastid-nuclear interactions; and plastid-nuclear incompatibility is a barrier to gene flow between species.

## Secondary and tertiary plastids

Secondary endosymbionts (e.g., diatoms, brown algae, euglenids) and tertiary endosymbionts show even more extreme reduction — their plastid genomes are typically 100–200 kb with 100–200 genes, similar to primary plastids but with additional layers of gene transfer (genes moved from the secondary symbiont's nucleus to the host nucleus, then to the plastid). Some secondary plastids have lost the IR entirely and show highly reduced genomes. A few apicomplexans and their relatives have reduced plastids to non-photosynthetic **apicoplasts** — organelles retaining only essential metabolic functions (fatty acid synthesis, isoprenoid precursor synthesis) with genomes of only ~35 kb and ~30 genes. This demonstrates that plastid genomes can be reduced far beyond the needs of photosynthesis when the organelle retains only essential housekeeping functions.

## Evolutionary significance

Plastid genome evolution demonstrates several general principles:

- **Endosymbiosis creates a ratchet**: once genes move to the nucleus and acquire targeting sequences, there is no selective pressure to retain the plastid copy — leading to irreversible gene loss and obligate dependence.
- **Organelle genomes are evolutionary relics**: the plastid genome is not optimized for the modern cell; it is a reduced remnant constrained by its history.
- **Genomic reduction has consequences**: loss of DNA repair machinery in plastids makes them susceptible to mutation accumulation; compensatory mechanisms (RNA editing, nuclear-encoded repair proteins) evolved to mitigate this.
- **Plastid genomes as phylogenetic tools**: their relatively slow, clock-like evolution and presence in all photosynthetic eukaryotes make them valuable for reconstructing plant evolutionary history — the basis of modern plant systematics.

## References

- Wicke, S., et al. (2011). "The evolution of plastid genomes." In *Plant Genome Diversity* Vol. 1 (eds. Groth & Higashiyama). Springer.
- Jansen, R. K., and Ruhlman, T. A. (2012). "Plastid genomes of seed plants." In *Plastid Genome Evolution* (eds. Bock & Knoop). Springer.
- Wicke, S., et al. (2014). "The evolution of the plastid chromosome in green plants." *New Phytologist* 202: 998–1018.
- Gould, S. B., and Waller, R. F. W. (2021). "Endosymbiosis and evolutionary innovations." *Nature Reviews Microbiology* 19: 131–143.
- Timmis, J. N., et al. (2004). "Engineering plastid genomes: methods, tools and applications in basic and applied plant biotechnology." *Journal of Experimental Botany* 55: 2571–2585.
- Tillich, M., et al. (2006). "Genomes of the plastid-bearing dinoflagellates.*  In *Molecular Phylogenetics and Evolution of Dinoflagellates*. Springer.
