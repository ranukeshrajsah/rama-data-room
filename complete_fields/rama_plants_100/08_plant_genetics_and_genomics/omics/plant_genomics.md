---
title: Plant Genomics
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: omics
topic: plant_genomics
document_type: method
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/omics/plant_genomics.md
---

Plant genomics is the large-scale study of plant genomes — their structure, function, evolution, and variation — using sequencing, bioinformatics, and functional analysis. It has been transformed by next-generation sequencing (NGS), producing reference genomes for hundreds of species and enabling pangenome, population genomics, and comparative genomics at unprecedented scale (Arabidopsis Genome Initiative 2000; see `genomes/` files; see `transcriptomics.md`, `multi_omics_integration.md`).

## Reference genomes

The **reference genome** is a complete, annotated sequence of a species' genome — the foundation of genomics:

- ***Arabidopsis thaliana*** (2000): the first plant genome sequenced — ~135 Mb, 5 chromosomes, ~27,000 genes; the model for plant molecular biology (Arabidopsis Genome Initiative, *Nature* 2000).
- **Rice (*Oryza sativa*)** (2002): ~430 Mb, 12 chromosomes; the model for cereals (International Rice Genome Sequencing Project, *Nature* 2005).
- **Poplar (*Populus trichocarpa*)** (2006): ~480 Mb; model for trees (Tuskan et al. 2006).
- **Grape (*Vitis vinifera*)** (2007): ~490 Mb; first fruit crop genome (Jaillon et al. 2007).
- **Maize (*Zea mays*)** (2009): ~2,300 Mb, highly repetitive; B73 reference (Schnable et al. 2009).
- **Wheat (*Triticum aestivum*)** (2018): ~15,000 Mb hexaploid; chromosome-based sequencing (IWGSC 2018).
- **Tomato (*Solanum lycopersicum*)** (2012): ~950 Mb; model for fruit (Tomato Genome Consortium 2012).
- **Soybean (*Glycine max*)** (2010): ~1,100 Mb paleopolyploid (Schmutz et al. 2010).

Reference genomes enable gene annotation, comparative genomics, and serve as templates for resequencing and editing (see `gene_editing_crispr_in_plants.md`).

## Sequencing technologies

- **Short-read sequencing** (Illumina): high accuracy, high throughput, short reads (~150–300 bp) — standard for resequencing and RNA-seq.
- **Long-read sequencing** (PacBio HiFi, Oxford Nanopore): reads of 10–100+ kb — resolves repeats, structural variants, and complex regions; increasingly used for high-quality reference genomes (e.g., Arabidopsis Col-0 T2T complete genome, 2022).
- **Linked-read and Hi-C**: long-range information for scaffolding chromosomes and detecting structural variants.
- **Optical mapping**: maps very long DNA molecules for validating assemblies.

## Assembly and annotation

- **Assembly**: reads are assembled into contigs and scaffolds; plant genomes are challenging due to high repeat content, polyploidy, and heterozygosity.
- **Annotation**: genes are predicted using ab initio methods, transcript evidence (RNA-seq), and homology; noncoding RNAs, TEs, and regulatory elements are annotated.
- **Pseudomolecules**: scaffolds anchored to chromosomes using genetic maps or Hi-C.

## Pangenomes and population genomics

- **Pangenome**: the complete set of genes in a species across all individuals — includes core genes (present in all) and dispensable genes (variable). Reveals structural variation missed by single reference genomes.
- **Population genomics**: resequencing hundreds to thousands of individuals reveals SNPs, structural variants, and selection signatures — applied to crops for GWAS and genomic selection (see `genomic_selection.md`).
- **Graph genomes**: pangenome representations as graphs capture structural variation better than linear references.

## Comparative genomics

- **Synteny**: conserved gene order between species reveals evolutionary relationships and ancestral genome organization.
- **Whole-genome duplications**: shared WGD events define plant phylogeny — e.g., the γ duplication shared by all angiosperms, lineage-specific duplications in cereals and legumes.
- **Gene family evolution**: expansion/contraction of gene families reveals adaptation — e.g., NBS-LRR disease resistance genes expand in plants.

## Functional genomics

- **Gene knockout screens**: CRISPR libraries targeting thousands of genes — systematic phenotype discovery (see `gene_editing_crispr_in_plants.md`).
- **Expression atlases**: RNA-seq across tissues and conditions — e.g., *Arabidopsis* eFP browser, RiceXPro.
- **Regulatory genomics**: ChIP-seq for TF binding, ATAC-seq for chromatin accessibility, methylome sequencing.

## Databases and resources

- **TAIR** (*Arabidopsis* Information Resource): *Arabidopsis* genome, mutants, expression data.
- **Gramene/Ensembl Plants**: comparative genomics across plants.
- **Phytozome**: plant genomes and gene families.
- **NCBI/ENA/DDBJ**: raw sequence data archives.
- **Crop-specific**: MaizeGDB, RAP-DB (rice), SGN (solanaceous), Legume Information System.

## Challenges

- **Repeat content**: plant genomes are 50–90% repetitive — assembly is difficult; TEs complicate annotation.
- **Polyploidy**: multiple subgenomes create homeologous sequences that are hard to distinguish.
- **Heterozygosity**: wild species and landraces are highly heterozygous — assembly produces haplotype mosaics.
- **Annotation accuracy**: gene prediction remains imperfect; functional annotation lags behind sequence generation.
- **Data deluge**: sequencing generates massive data requiring bioinformatics infrastructure.

## References

- Arabidopsis Genome Initiative (2000). "Analysis of the genome sequence of the flowering plant *Arabidopsis thaliana*." *Nature* 408: 796–815.
- International Rice Genome Sequencing Project (2005). "The map-based sequence of the rice genome." *Nature* 436: 793–800.
- Tuskan, G.A. et al. (2006). "The genome of black cottonwood, *Populus trichocarpa* (Torr. & Gray)." *Science* 313: 1596–1604.
- Jaillon, O. et al. (2007). "The grapevine genome sequence suggests ancestral hexaploidization in major angiosperm phyla." *Nature* 449: 463–467.
- Schnable, P.S. et al. (2009). "The B73 maize genome: complexity, diversity, and dynamics." *Science* 326: 1112–1115.
- International Wheat Genome Sequencing Consortium (2018). "Shifting the limits in wheat research and breeding using a fully annotated reference genome." *Science* 361: eaar7191.
