---
title: Genome Assembly and Annotation — Methods and Quality Assessment
corpus_id: animals
domain: 08_animal_genetics_and_genomics
subdomain: genomics_omics_biotechnology
topic: genome-assembly-annotation-quality
accepted_names: Metazoa
taxonomic_rank: clade
anatomical_system: genome
document_type: methodology
biological_scale: molecular
geographic_scope: global — all animal genomes
confidence: high
evidence_type: review
last_reviewed: 2026-11-30
taxon_ids: NCBI
sources: see References section
corpus_path: complete_fields/rama_animals_100/08_animal_genetics_and_genomics/genomics_omics_biotechnology/genome_assembly_annotation_and_quality.md
---

# Genome Assembly and Annotation — Methods and Quality Assessment

Genome assembly — reconstructing the genome sequence from sequencing reads — and annotation — identifying genes and other features — are essential steps in genomics. Quality assessment ensures that assemblies and annotations are accurate and complete. Understanding these methods is essential for interpreting genomic data.

## Genome assembly methods

Genome assembly involves several steps:

- **Sequencing**: Generating reads from the genome — short reads (Illumina), long reads (PacBio, Oxford Nanopore), or both.
- **Assembly**: Reconstructing the genome sequence from reads — using overlap-layout-consensus or de Bruijn graph methods.
- **Scaffolding**: Ordering and orienting contigs into scaffolds — using mate-pair, Hi-C, or optical mapping data.
- **Polishing**: Correcting errors in the assembly — using additional data or algorithms.

## Annotation methods

Genome annotation involves identifying genes and other features:

- **Gene prediction**: Identifying protein-coding genes — using ab initio prediction, homology-based methods, or transcriptomic data.
- **Non-coding RNA prediction**: Identifying non-coding RNAs — tRNAs, rRNAs, miRNAs, lncRNAs.
- **Repeat annotation**: Identifying repetitive elements — transposons, satellites, low-complexity sequences.
- **Functional annotation**: Assigning functions to genes — using homology, domain analysis, or experimental data.

## Quality assessment

Genome assembly and annotation quality is assessed using:

- **Assembly statistics**: N50, number of contigs/scaffolds, assembly size — measure contiguity and completeness.
- **Completeness metrics**: BUSCO (Benchmarking Universal Single-Copy Orthologs) — measures how many expected genes are present.
- **Accuracy metrics**: Mapping rate, error rate — measure accuracy of the assembly.
- **Annotation metrics**: Number of genes, fraction of genome annotated — measure completeness of annotation.

## Evidence and uncertainty

Genome assembly and annotation are well established but quality varies by species and method. Complex genomes (high repeat content, heterozygosity, polyploidy) are harder to assemble. Claims about specific assemblies should be tied to the methods and quality metrics used.

## Related documents

- `genome_assembly_annotation_and_quality.md`
- `animal_genome_overview.md`
- `comparative_genomics_orthologs_paralogs.md`
- `transcriptomics_proteomics_metabolomics_omics.md`
- `single_cell_genomics.md`

## References

- Altschul, S. F., Gish, W., Miller, W., et al. (1990). Basic local alignment search tool. *Journal of Molecular Biology*, 215, 403-410.
- Gurevich, A., Saveliev, V., Vyahhi, N., & Tesler, G. (2013). QUAST: quality assessment tool for genome assemblies. *Bioinformatics*, 29, 1072-1075.
- Simão, F. A., Waterhouse, R. M., Ioannidis, P., et al. (2015). BUSCO: assessing genome assembly and annotation completeness with single-copy orthologs. *Bioinformatics*, 31, 3210-3212.
- Bankevich, A., Nurk, S., Antipov, D., et al. (2012). SPAdes: a new genome assembly algorithm and its applications to single-cell sequencing. *Journal of Computational Biology*, 19, 455-477.
- Chin, C.-S., Peluso, P., Sedlazeck, F. J., et al. (2016). Phased assembly of full-length repetitive and complex genomes. *Nature Methods*, 13, 605-612.
- Koren, S., & Phillippy, A. M. (2015). One chromosome, one contig: complete microbial genomes from long-read sequencing and assembly. *Current Opinion in Microbiology*, 24, 63-72.
- O'Leary, N. A., Wright, M. W., Brister, J. R., et al. (2016). Reference sequence (RefSeq) database at NCBI: current status, taxonomic expansion, and functional annotation. *Nucleic Acids Research*, 44, D733-D745.
- Howe, K., Clark, M. D., Torroja, C. F., et al. (2013). The zebrafish reference genome sequence and its relationship to the human genome. *Nature*, 496, 498-503.
