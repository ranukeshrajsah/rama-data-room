---
title: Quantitative Genetics in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: inheritance
topic: quantitative_genetics
document_type: foundations
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/inheritance/quantitative_genetics.md
---

Quantitative genetics is the statistical framework for understanding traits controlled by many genes of small effect plus environmental influences — the traits that dominate plant breeding: yield, height, flowering time, disease resistance, and nearly all morphological variation. Unlike Mendelian traits with discrete phenotypes, quantitative traits show **continuous variation** because many loci (quantitative trait loci, QTLs) contribute additively, and environmental variance blurs genotypic differences. The central problem — decomposing phenotypic variance into genetic and environmental components — was formalized by R.A. Fisher and applied to crops by Comstock and Robinson (Griffiths et al., *Introduction to Genetic Analysis*; Falconer & Mackay, *Introduction to Quantitative Genetics*).

## Phenotypic variance and its components

For a trait measured in a population:

- **V_P = V_G + V_E + V_GxE + V_error**

where V_P is total phenotypic variance, V_G is genetic variance, V_E is environmental variance, V_GxE is genotype-by-environment interaction, and V_error is measurement error.

- **V_G** is further partitioned into **additive** (V_A, the average effect of allele substitution — the part selection can act on efficiently), **dominance** (V_D, interaction between alleles at a locus), and **epistatic** (V_I, interactions between loci) components.
- **Heritability** (h² = V_G/V_P, or in the narrow sense h² = V_A/V_P) measures the fraction of phenotypic variance attributable to genes. High heritability traits respond strongly to selection; low heritability traits (e.g., yield in variable environments) require different strategies.

## Breeding values and selection response

The **breeding value** of an individual is the sum of average effects of its alleles — its expected contribution to offspring phenotypes. **Selection response (R)** is predicted by the breeder's equation:

**R = h² × S**

where S is the selection differential (mean of selected parents minus population mean). This equation underlies all plant breeding programs: choosing parents above the population mean for a trait produces predictable genetic gain, provided heritability estimates are accurate and environments are controlled (see `molecular_breeding.md`).

## Experimental designs for estimating variance components

Plants are uniquely suited to quantitative genetic analysis because controlled environments, replication, and genetic designs are feasible:

- **Parent–offspring regression**: correlating parent and progeny means estimates heritability directly.
- **Diallel crosses**: crossing a set of parents in all combinations (n(n−1)/2 crosses) partitions variance into general combining ability (additive, GCA) and specific combining ability (dominance + epistasis, SCA) — the foundation of hybrid breeding (see `molecular_breeding.md`).
- **North Carolina Design I/II**: factorial mating designs separating GCA and SCA efficiently.
- **Doubled haploid (DH) and recombinant inbred line (RIL) populations**: immortalized segregating populations allow replicated phenotyping across environments — the standard for QTL mapping and genomic prediction (see `marker_assisted_selection.md`, `genomic_selection.md`).

## Genotype-by-environment interaction (GxE)

GxE is pervasive in plants: the same genotype may rank first in one environment and last in another. Methods to dissect GxE include:

- **Additive Main Effects and Multiplicative Interaction (AMMI)** models.
- **Genotype × Environment (GE) biplot analysis** for visualizing which genotypes are broadly adapted vs. specifically adapted.
- **Stability parameters** (e.g., Shukla's stability variance) quantifying genotype consistency across environments.

Breeders exploit GxE either by selecting for **broad adaptation** (stable performance everywhere) or by **mega-environments** — identifying target environments where specific genotypes excel (e.g., different wheat varieties for different rainfall zones).

## QTL mapping and the modern synthesis

Quantitative trait loci are genomic regions associated with variation in quantitative traits. Mapping populations (F2, RIL, DH, association panels) are phenotyped and genotyped; statistical tests (interval mapping, composite interval mapping) identify QTLs (see `marker_assisted_selection.md`). Modern sequencing has largely replaced linkage-map-based QTL mapping with **GWAS** and **genomic selection**, but the quantitative genetic logic — additive effects, heritability, selection response — is unchanged.

## Limitations and honest caveats

- Heritability is **population- and environment-specific**, not a fixed property of a trait: h² estimated in one environment cannot be assumed in another.
- Estimates of V_A and V_D depend on allele frequencies and linkage disequilibrium; dominance and epistasis are often poorly estimated.
- Selection can erode genetic variance (the **Bulmer effect**) and fix favorable alleles, changing h² over time.
- Measurement error inflates V_E and deflates h²; precise phenotyping is essential (see `phenomics.md`, `plant_phenotyping_and_image_analysis.md`).

## Estimating variance components: practical details

The statistical machinery of quantitative genetics deserves concrete explanation:

- **ANOVA-based partitioning**: in balanced designs (equal replication per genotype), analysis of variance partitions total variance into among-family (genetic) and within-family (environmental + error) components. The intraclass correlation gives a heritability estimate.
- **REML estimation**: restricted maximum likelihood handles unbalanced data — most field trials have missing plots; REML is the standard in modern mixed-model analysis.
- **Mixed models**: modern quantitative genetics uses linear mixed models (`y = Xβ + Zu + e`) where fixed effects (treatments) and random effects (genotypes, environments, blocks) are separated — implemented in ASReml, lme4, and breedR.
- **Multi-environment trials (MET)**: the same genotypes grown in many locations/years; genotype × environment interaction is estimated as a random effect — the basis of GGE biplot analysis for mega-environment identification.

## Correlated responses and selection indices

Selection on one trait produces correlated changes in others:

- **Genetic correlations** (r_G): traits sharing genes or pleiotropic effects respond together — e.g., selecting for early flowering often reduces yield potential.
- **Selection indices**: combine multiple traits into a single criterion weighted by economic value and genetic parameters — the Smith-Hazel index maximizes aggregate genetic gain.
- **Restricted selection indices**: constrain selection to avoid undesirable correlated responses — e.g., select for yield while holding protein content constant.
- **Antagonistic pleiotropy**: genes improving one trait may harm another — a major constraint in breeding (e.g., disease resistance vs. yield).

## References

- Falconer, D.S. & Mackay, T.F.C. (1996). *Introduction to Quantitative Genetics*, 4th ed. Longman.
- Lynch, M. & Walsh, B. (1998). *Genetics and Analysis of Quantitative Traits*. Sinauer — the definitive reference.
- Griffiths, A.J.F. et al. (2015). *Introduction to Genetic Analysis*, 11th ed. W.H. Freeman.
- Comstock, R.E. & Robinson, H.F. (1952). "Genetic parameters for yield of several crops." In *Statistical Methods and Analyses in Agricultural Experimentation* — classic plant applications.
- Bernardo, R. (2020). *Breeding for Quantitative Traits in Plants*, 3rd ed. Iowa State University Press.
