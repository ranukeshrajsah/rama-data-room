---
title: Genomic Selection in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: biotechnology
topic: genomic_selection
document_type: method
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/biotechnology/genomic_selection.md
---

Genomic selection (GS) — also called genomic prediction — estimates breeding values for selection candidates using genome-wide marker data, without identifying individual QTLs. A statistical model is trained on a reference population with both genotypes (thousands of SNPs) and phenotypes; the model predicts breeding values for untested candidates from their genotypes alone. GS is now standard in major crops — maize, wheat, rice, soybean — and has transformed breeding by enabling selection on complex traits with high accuracy (Meuwissen et al. 2001; see `marker_assisted_selection.md`, `quantitative_genetics.md`).

## The basic principle

- **Training population**: individuals genotyped (SNP array or sequencing) and phenotyped across environments — typically hundreds to thousands of lines.
- **Model training**: statistical/machine-learning models estimate the effect of each marker (or haplotype) on the trait — capturing additive, dominance, and sometimes epistatic effects.
- **Prediction**: breeding values for selection candidates are predicted from their marker genotypes — no phenotyping needed.
- **Selection**: candidates with highest predicted breeding values are selected as parents.

GS differs from MAS: MAS tracks specific QTLs; GS uses all markers simultaneously to capture the whole genetic architecture — including many small-effect loci that MAS misses.

## Statistical models

- **GBLUP** (Genomic Best Linear Unbiased Prediction): ridge-regression-like; assumes all markers have equal variance; most widely used.
- **Bayesian methods**: BayesA, BayesB, BayesC — allow marker-specific variances; better for traits with few large-effect QTLs.
- **RKHS** (Reproducing Kernel Hilbert Space): captures non-additive effects (dominance, epistasis) via kernel functions.
- **Machine learning**: random forests, gradient boosting, neural networks — increasingly used for complex traits and GxE.
- **Deep learning**: convolutional neural networks on sequence data — emerging for predicting phenotype from raw sequence.

## Accuracy and its determinants

GS accuracy (correlation between predicted and true breeding values) depends on:

- **Training population size**: more individuals → higher accuracy; typically hundreds to thousands needed.
- **Trait heritability**: high-heritability traits predict better.
- **Marker density**: sufficient markers to capture LD with QTLs — thousands to millions depending on LD decay.
- **Genetic relationship**: candidates related to training population predict better.
- **GxE**: models including environment covariates improve accuracy for environment-sensitive traits.
- **Population structure**: structure can inflate or deflate accuracy; models must account for it.

Reported accuracies: 0.5–0.8 for yield and complex traits in diverse populations; higher (0.7–0.9) for highly heritable traits in related populations.

## Applications in crops

- **Maize**: GS is standard — Pioneer/DuPont and public programs use it for yield, drought tolerance, and quality; doubled haploid lines are genotyped early and selected before field testing.
- **Wheat**: GS for yield, disease resistance, and quality; CIMMYT and international programs use it widely.
- **Rice**: GS for yield, blast resistance, and abiotic stress.
- **Soybean**: GS for yield, protein, and oil content.
- **Other crops**: potato, barley, canola, cotton — GS expanding rapidly.

## Advantages over conventional breeding

- **Shorter breeding cycles**: select before phenotyping — saves years per cycle.
- **Higher selection intensity**: screen thousands of candidates cheaply.
- **Complex traits**: captures polygenic architecture including small-effect loci.
- **Reduced phenotyping costs**: fewer field trials needed.
- **Early selection**: select seedlings for traits expressed late.

## Limitations and challenges

- **Training data requirements**: need large, well-phenotyped reference populations — expensive to establish.
- **Model transferability**: models trained in one population may not predict well in another (different LD, allele frequencies).
- **GxE**: models must incorporate environment; genotype-by-environment interactions reduce accuracy.
- **Rare alleles**: GS captures common variation well but may miss rare large-effect alleles — MAS or gene editing may be better for those.
- **Interpretability**: GS models are "black boxes" — less mechanistic insight than QTL mapping.
- **Cost**: genotyping thousands of lines is expensive; costs declining but still significant.

## Integration with other tools

- **Doubled haploids**: DH lines are ideal GS candidates — homozygous, immortal, easy to genotype (see `plant_tissue_culture.md`).
- **Speed breeding**: GS + speed breeding reduces variety development to ~3–5 years.
- **Gene editing**: GS identifies targets; CRISPR validates and fixes alleles.
- **Multi-omics**: integrating transcriptomics, metabolomics, and proteomics with genomic data improves prediction (see `multi_omics_integration.md`).

## Future directions

- **Sequence-based prediction**: predicting phenotype directly from sequence without markers — deep learning approaches.
- **Multi-environment models**: models incorporating environmental covariates (temperature, precipitation) for GxE.
- **Pangenome-based GS**: using pangenome references to capture structural variation.
- **Integration with gene editing**: GS-guided editing of favorable haplotypes.

## References

- Meuwissen, T.H.E., Hayes, B.J., Goddard, M.E. (2001). "Prediction of total genetic value using genome-wide dense marker maps." *Genetics* 157: 1819–1829.
- Crossa, J. et al. (2017). "Genomic selection in plant breeding: methods, models, and perspectives." *Trends in Plant Science* 22: 961–975.
- Hickey, J.M. et al. (2014). "Genomic selection for wheat breeding: a review." *Theoretical and Applied Genetics* 127: 2467–2479.
- Poland, J.A. & Rife, T.W. (2012). "Exploiting genomics to address agricultural problems." *Plant Physiology* 155: 52–57.
- Jannink, J.-L. et al. (2010). "Genomic selection in plant breeding: from theory to practice." *G3* 1: 1–9.
