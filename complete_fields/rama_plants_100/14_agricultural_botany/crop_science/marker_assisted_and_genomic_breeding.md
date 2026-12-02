---
title: Marker-Assisted and Genomic Breeding
corpus_id: plants
domain: 14_agricultural_botany
subdomain: crop_science
topic: marker_assisted_and_genomic_breeding
document_type: methodology
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/14_agricultural_botany/crop_science/marker_assisted_and_genomic_breeding.md
---

**Marker-assisted selection (MAS)** and **genomic breeding** use molecular markers and genomic information to improve the efficiency and precision of crop breeding. These methods complement conventional breeding by enabling selection for traits that are difficult or expensive to measure phenotypically.

## Molecular markers

Molecular markers are DNA sequences that vary between individuals and are linked to traits of interest. Common types include:

- **SSR (simple sequence repeat)**: short tandem repeats; highly polymorphic, co-dominant.
- **SNP (single nucleotide polymorphism)**: single base changes; abundant, easy to genotype with high-throughput methods.
- **Indel**: insertion/deletion polymorphisms.
- **DArT (diversity arrays technology)**: array-based markers for high-throughput genotyping.
- **GBS (genotyping-by-sequencing)**: reduced-representation sequencing for genome-wide SNP discovery.

Modern breeding uses SNP arrays and sequencing-based genotyping, which provide tens of thousands to millions of markers per individual.

## Marker-assisted selection (MAS)

MAS uses markers linked to quantitative trait loci (QTLs) or genes to select individuals with desirable alleles. The process:

1. **QTL mapping**: identifying genomic regions associated with traits using linkage mapping or association mapping.
2. **Marker development**: developing markers linked to the QTL.
3. **Selection**: using markers to select individuals carrying the desired alleles.

MAS is most effective for traits with:
- **High heritability**: traits controlled by few genes.
- **Difficult phenotypic measurement**: for example, disease resistance that requires inoculation, or quality traits that require laboratory analysis.
- **Late expression**: traits expressed late in development, when selection would otherwise be too late.

Examples of MAS in crops:
- **Sub1** in rice: submergence tolerance.
- **Pikh** in rice: blast resistance.
- **Fhb1** in wheat: Fusarium head blight resistance.
- **Xa21** in rice: bacterial blight resistance.
- **Bt genes** in cotton: insect resistance (though Bt cotton is transgenic, see below).

## Genomic selection (GS)

Genomic selection is an extension of MAS that uses genome-wide markers to predict breeding values without identifying specific QTLs. The process:

1. **Training population**: a set of individuals with both marker data and phenotypic data.
2. **Model training**: statistical or machine learning models are trained to predict phenotypes from marker genotypes.
3. **Prediction**: models are applied to new individuals to predict their breeding values.
4. **Selection**: individuals with high predicted breeding values are selected as parents.

GS is particularly useful for traits with:
- **Low heritability**: yield, stress tolerance.
- **Complex genetic architecture**: many genes of small effect.
- **Expensive phenotyping**: traits that require extensive measurement.

GS has been successfully applied in maize, wheat, rice, soybean, and many other crops.

## Genomic prediction models

Common models include:
- **G-BLUP (genomic best linear unbiased prediction)**: assumes all markers have equal variance.
- **Bayesian models**: assume most markers have zero effect and a few have large effects.
- **Machine learning models**: random forest, support vector machines, neural networks.

The choice of model depends on the trait, the population structure, and the available data.

## High-throughput phenotyping

Modern breeding increasingly uses **high-throughput phenotyping (HTP)** — automated, non-destructive measurement of plant traits using sensors, drones, and imaging. HTP provides data on traits such as:
- **Canopy cover and leaf area**
- **Chlorophyll content**
- **Plant height and biomass**
- **Root architecture** (using imaging systems)
- **Stress indicators** (chlorophyll fluorescence, thermal imaging)

HTP generates large datasets that are combined with genomic data for genomic prediction and association mapping.

## Transgenic breeding

**Transgenic breeding** introduces genes from other species or organisms into crops using genetic engineering. Examples include:
- **Bt crops**: expressing *Bacillus thuringiensis* toxin genes for insect resistance (cotton, maize).
- **Herbicide-tolerant crops**: expressing genes conferring tolerance to glyphosate or glufosinate (soybean, maize, cotton).
- **Golden Rice**: expressing beta-carotene biosynthesis genes for vitamin A fortification.

Transgenic breeding is distinct from MAS/GS but is often used alongside them. Regulatory frameworks vary by country; see `16_ethnobotany/` and `26_research_reviews/` for discussions of public acceptance and regulation.

## Genome editing

**Genome editing** uses programmable nucleases (CRISPR-Cas9, TALENs, ZFNs) to make precise changes to the genome. Unlike transgenesis, genome editing often does not introduce foreign DNA, and the resulting plants may be indistinguishable from conventionally bred plants. Applications include:

- **Knockout of undesirable genes**: for example, removing genes that cause allergenicity or anti-nutritional factors.
- **Precise allele replacement**: introducing specific beneficial alleles.
- **Regulatory element editing**: modifying gene expression patterns.

Regulatory status of genome-edited crops varies; some countries treat them as GMOs, others do not.

## References

- Heffner, E.L., Sorrells, M.E. & Jannink, J.-L. (2009). Genomic selection for crop improvement. *Crop Science* 49: 1–12.
- Crossa, J., Pérez-Rodríguez, P., Cuevas, J., et al. (2017). Genomic selection in plant breeding: Methods, models, and perspectives. *Trends in Plant Science* 22: 961–975.
- Cobb, J.N., DeClerck, G., Greenberg, A., et al. (2014). Next-generation plant breeding for food security. *Trends in Plant Science* 19: 412–418.
- Moose, S.P. & Mumm, R.H. (2008). Molecular plant breeding as the foundation for 21st century crop improvement. *Plant Physiology* 147: 969–977.
- Liu, K. & Zhu, X. (2016). Applications of natural and artificial polymorphism in crop breeding. *Molecular Breeding* 36: 109.
