---
title: Population Genomics and Selection Scans in Animal Research
corpus_id: animals
domain: 27_computational_zoology
subdomain: bioinformatics
topic: population-genomics-selection
document_type: methodology
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/bioinformatics/population_genomics_and_selection_scans.md
---

# Population Genomics and Selection Scans in Animal Research

Population genomics uses genome-wide data to study demographic history, gene flow, adaptation, and selection in animal populations. Unlike single-gene studies, population genomics surveys thousands to millions of loci simultaneously, revealing genome-wide patterns of variation that single markers cannot detect.

## Data types

### SNP arrays and RAD-seq

- **SNP arrays**: predefined panels of single nucleotide polymorphisms; used when a reference genome and SNP catalogue exist (e.g., cattle, chickens, dogs).
- **RAD-seq (Restriction-site Associated DNA sequencing)**: sequences regions flanking restriction enzyme cut sites; generates thousands of markers without a reference genome; widely used for non-model species.
- **ddRAD-seq**: double-digest RAD-seq; more consistent marker recovery across samples.
- **GBS (Genotyping-by-Sequencing)**: similar to RAD-seq but uses different enzyme combinations.

### Whole-genome resequencing (WGS)

- Sequencing entire genomes of multiple individuals at low to high coverage.
- Provides the most comprehensive data: SNPs, structural variants, copy number variants, indels.
- Expensive but increasingly affordable; becoming standard for population studies.

### Targeted sequencing

- **Exome capture**: sequences protein-coding regions only; efficient for studying functional variation.
- **Ultraconserved elements (UCEs)**: conserved regions with variable flanks; used for phylogenetics and population genomics.
- **Mitogenomes**: complete mitochondrial genomes; maternally inherited; useful for phylogeography.

## Population structure analysis

### Principal component analysis (PCA)

- Reduces genomic variation to principal components; individuals from the same population cluster together.
- Reveals population structure, admixture, and outliers.
- Tools: PLINK, GCTA, EIGENSOFT.

### Admixture and clustering

- **STRUCTURE/ADMIXTURE**: estimates individual ancestry proportions; identifies genetic clusters.
- **fineSTRUCTURE**: finer-scale population structure using haplotype information.
- **sNMF**: sparse non-negative matrix factorization for clustering.

### F-statistics and differentiation

- **FST**: measures genetic differentiation between populations; ranges from 0 (no differentiation) to 1 (complete isolation).
- **Pairwise FST**: identifies which populations are most differentiated.
- **Isolation by distance**: tests whether genetic differentiation increases with geographic distance.

## Demographic history

### Site frequency spectrum (SFS)

- The distribution of allele frequencies across the genome; contains information about population size changes, bottlenecks, and expansions.
- **Tajima's D**: test statistic comparing observed SFS to neutral expectations; negative values indicate population expansion or purifying selection; positive values indicate bottlenecks or balancing selection.

### Approximate Bayesian computation (ABC)

- Compares observed summary statistics to simulations under different demographic models; estimates parameters (population sizes, divergence times, migration rates).
- Flexible but computationally intensive; requires careful model choice.

### PSMC and related methods

- **PSMC (Pairwise Sequentially Markovian Coalescent)**: infers historical effective population size from a single diploid genome; shows population size changes over time.
- **MSMC**: extends PSMC to multiple genomes for finer temporal resolution.
- **SMC++**: fast inference of demographic history from genome-wide data.

## Selection scans

### Detecting selection

Selection leaves signatures in the genome: reduced diversity, shifted allele frequencies, extended haplotypes, and population differentiation. Selection scans identify these signatures.

### FST outliers

- **Lositan**: identifies SNPs with unusually high FST between populations; may indicate local adaptation.
- **BayeScan**: Bayesian approach to identifying FST outliers while accounting for demographic history.

### Within-population scans

- **iHS (integrated haplotype score)**: detects recent positive selection within a population; long haplotypes around selected alleles.
- **XP-EHH (cross-population extended haplotype homozygosity)**: detects selection differences between populations.
- **nSL**: normalized integrated haplotype score; similar to iHS.

### Environmental association

- **LFMM (Latent Factor Mixed Models)**: identifies loci associated with environmental variables while controlling for population structure.
- **RDA (Redundancy Analysis)**: identifies loci associated with environmental gradients.
- **BayeEnv**: Bayesian approach to environmental association.

### Functional annotation of candidates

- After identifying candidate loci, annotate them: gene function, regulatory effects, protein changes.
- Use genome annotation, gene ontology, and pathway analysis.
- Validate candidates with functional assays or additional populations.

## Applications in zoology

- **Local adaptation**: identifying genes involved in adaptation to specific environments (e.g., altitude, temperature, diet).
- **Domestication**: identifying genes selected during domestication (e.g., tameness, coat colour, production traits).
- **Disease resistance**: identifying genes associated with disease resistance or susceptibility.
- **Invasive species**: identifying genes involved in invasion success.
- **Conservation**: identifying genetic diversity important for adaptation; identifying inbreeding depression.

## Challenges and pitfalls

- **Demographic history confounds selection**: bottlenecks and expansions mimic selection signatures; methods must account for demography.
- **False positives**: selection scans generate many false positives; validation is essential.
- **Polygenic traits**: most traits are polygenic; single-locus scans may miss the genetic architecture.
- **Sample size**: small samples reduce power; many individuals per population are needed.
- **Reference genome bias**: mapping to a reference from a different population may miss variation.
- **Multiple testing**: thousands of loci tested; false discovery rate control is essential.

## Best practices

- Use multiple complementary methods (FST outliers, iHS, environmental association).
- Account for demographic history explicitly.
- Validate candidates with independent data or functional assays.
- Report effect sizes and confidence intervals, not just significance.
- Share data and code for reproducibility.

## References

- Ellegren, H. (2014). Genome sequencing and population genomics in non-model organisms. *Trends in Ecology & Evolution*, 29(11), 625–632.
- Luikart, G., et al. (2010). The power and promise of population genomics: from discovery to function. *Nature Reviews Genetics*, 11(3), 207–222.
- Hohenlohe, P. A., et al. (2010). Population genomics of parallel adaptation in threespine stickleback. *PLoS Genetics*, 6(2), e1000862.
- Peter, B. M., et al. (2012). Human immunity and susceptibility to influenza A in wild house mice. *Nature*, 484(7395), 519–522.
- National Center for Biotechnology Information (NCBI). <https://www.ncbi.nlm.nih.gov>.
