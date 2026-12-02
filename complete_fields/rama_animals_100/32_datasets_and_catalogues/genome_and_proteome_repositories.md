---
title: Genome, Transcriptome, and Sequence Databases for Animal Research
corpus_id: animals
domain: 32_datasets_and_catalogues
subdomain: databases
topic: genomic-databases
document_type: dataset
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/32_datasets_and_catalogues/genome_and_proteome_repositories.md
---

# Genome, Transcriptome, and Sequence Databases for Animal Research

Genomic databases provide access to DNA and RNA sequence data, genome assemblies, annotations, and related information. They are essential for molecular zoology, phylogenetics, population genetics, and comparative genomics. This document describes the major databases.

## Primary sequence databases

### GenBank (NCBI)

- **Scope**: all publicly available DNA and RNA sequences.
- **Content**: nucleotide sequences, protein sequences, annotations, and associated metadata.
- **Identifiers**: accession numbers (e.g., `NM_`, `XM_`, `AF`, `EU`).
- **Submission**: sequences are submitted by researchers; NCBI curates and assigns accessions.
- **Links**: linked to taxonomy, publications, and other databases.
- **Use**: primary source for sequence data; phylogenetic analysis; gene discovery.

### ENA (European Nucleotide Archive)

- **Scope**: all publicly available nucleotide sequences.
- **Content**: sequences, annotations, and metadata.
- **Relationship**: ENA, GenBank, and DDBJ (DNA Data Bank of Japan) share data via INSDC (International Nucleotide Sequence Database Collaboration).
- **Identifiers**: accession numbers shared across INSDC.
- **Use**: alternative access to sequence data; European mirror of GenBank.

### DDBJ (DNA Data Bank of Japan)

- **Scope**: all publicly available nucleotide sequences.
- **Content**: sequences, annotations, and metadata.
- **Relationship**: part of INSDC; shares data with GenBank and ENA.
- **Identifiers**: accession numbers shared across INSDC.
- **Use**: alternative access; important for Japanese research community.

## Genome databases

### NCBI Genome

- **Scope**: reference genomes for animals, plants, fungi, and microbes.
- **Content**: genome assemblies, annotations, and associated data.
- **Identifiers**: assembly accessions (e.g., `GCF_`, `GCA_`).
- **Use**: reference genomes for resequencing, annotation, and comparative genomics.

### Ensembl

- **Scope**: eukaryotic genomes, including many animals.
- **Content**: genome assemblies, gene annotations, variation data, and comparative genomics.
- **Tools**: genome browser, BLAST, VEP (variant effect predictor).
- **Use**: gene annotation, variant analysis, comparative genomics.

### UCSC Genome Browser

- **Scope**: reference genomes for model organisms and some non-model species.
- **Content**: genome assemblies, annotations, and comparative genomics.
- **Tools**: genome browser, BLAT, conservation tracks.
- **Use**: genome visualization, comparative genomics, variant analysis.

### Vertebrate Genomes Project (VGP)

- **Scope**: high-quality reference genomes for all vertebrate species.
- **Content**: chromosome-scale assemblies, annotations, and metadata.
- **Goal**: complete, error-free genome assemblies for all ~70,000 vertebrate species.
- **Use**: reference genomes for vertebrate research; comparative genomics.

### Earth BioGenome Project (EBP)

- **Scope**: reference genomes for all ~1.5 million described eukaryotic species.
- **Content**: genome assemblies, annotations, and metadata.
- **Goal**: complete, error-free genome assemblies for all eukaryotes.
- **Use**: reference genomes for all life; comparative genomics.

## Transcriptome databases

### NCBI SRA (Sequence Read Archive)

- **Scope**: raw sequencing data (RNA-seq, WGS, etc.).
- **Content**: sequencing reads, metadata, and experimental details.
- **Identifiers**: SRA accessions (e.g., `SRR`, `SRX`, `SRP`).
- **Use**: access to raw sequencing data for reanalysis; meta-analysis.

### ArrayExpress / BioStudies (EBI)

- **Scope**: functional genomics data (microarray, RNA-seq).
- **Content**: expression data, experimental metadata, and analysis results.
- **Identifiers**: experiment accessions.
- **Use**: gene expression analysis; meta-analysis.

### Gene Expression Omnibus (GEO, NCBI)

- **Scope**: gene expression data (microarray, RNA-seq).
- **Content**: expression data, experimental metadata, and analysis results.
- **Identifiers**: GSE accessions.
- **Use**: gene expression analysis; meta-analysis.

## Protein databases

### UniProt

- **Scope**: protein sequences and functional annotations.
- **Content**: protein sequences, domains, post-translational modifications, and functional annotations.
- **Identifiers**: accession numbers (e.g., `P`, `Q`).
- **Use**: protein function; domain analysis; homology search.

### NCBI Protein

- **Scope**: protein sequences translated from nucleotide sequences.
- **Content**: protein sequences and annotations.
- **Identifiers**: accession numbers.
- **Use**: protein sequence analysis; homology search.

## Metagenomics databases

### MGnify (EBI)

- **Scope**: metagenomic and metatranscriptomic data.
- **Content**: sequence data, annotations, and analysis results.
- **Use**: microbiome analysis; environmental DNA.

### Earth Microbiome Project (EMP)

- **Scope**: microbial diversity across Earth's environments.
- **Content**: 16S rRNA gene sequences, metadata, and analysis results.
- **Use**: microbiome analysis; microbial ecology.

## How to use genomic databases

### For sequence retrieval

- Use GenBank/ENA/DDBJ for nucleotide and protein sequences.
- Use UniProt for protein sequences and annotations.
- Use NCBI SRA for raw sequencing data.

### For genome analysis

- Use NCBI Genome, Ensembl, or UCSC for reference genomes.
- Use VGP or EBP for high-quality reference genomes.
- Use annotation tools (e.g., MAKER, BRAKER) for genome annotation.

### For phylogenetics

- Use GenBank/ENA for sequence data.
- Use alignment tools (MAFFT, MUSCLE) for sequence alignment.
- Use phylogenetic tools (RAxML, MrBayes, IQ-TREE) for tree inference.

### For population genetics

- Use SRA for resequencing data.
- Use variant callers (GATK, bcftools) for SNP calling.
- Use population genetics tools (PLINK, ADMIXTURE) for analysis.

## References

- NCBI GenBank. <https://www.ncbi.nlm.nih.gov/genbank>.
- ENA. <https://www.ebi.ac.uk/ena>.
- DDBJ. <https://www.ddbj.nig.ac.jp>.
- NCBI Genome. <https://www.ncbi.nlm.nih.gov/genome>.
- Ensembl. <https://www.ensembl.org>.
- UCSC Genome Browser. <https://genome.ucsc.edu>.
- Vertebrate Genomes Project. <https://vertebrategenomesproject.org>.
- Earth BioGenome Project. <https://www.earthbiogenome.org>.
- UniProt. <https://www.uniprot.org>.
- MGnify. <https://www.ebi.ac.uk/metagenomics>.
