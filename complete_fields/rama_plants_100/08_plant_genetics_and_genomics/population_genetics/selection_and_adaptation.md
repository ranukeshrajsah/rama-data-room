---
title: Selection and Adaptation in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: population_genetics
topic: selection_and_adaptation
document_type: foundations
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/population_genetics/selection_and_adaptation.md
---

Selection and adaptation in plants describe how differential survival and reproduction change allele frequencies, producing populations better suited to their environments. Plants are sessile, so adaptation to local microclimates, soils, pathogens, and mutualists is critical — driving the evolution of local ecotypes, climate-adapted varieties, and stress tolerance. Modern genomic methods have revealed the genetic basis of adaptation in unprecedented detail (Hartl & Clark; see `genetic_variation_in_plant_populations.md`, `population_structure_and_gene_flow.md`).

## Types of selection

- **Directional selection**: favors one extreme phenotype — e.g., earlier flowering in warming climates; larger seeds under certain conditions.
- **Stabilizing selection**: favors intermediate phenotypes — e.g., intermediate plant height maximizing light capture vs. stability.
- **Disruptive/diversifying selection**: favors extremes — e.g., seed size bimodality under different dispersal agents.
- **Balancing selection**: maintains multiple alleles — heterozygote advantage (overdominance), frequency-dependent selection (pathogen resistance), and spatially varying selection maintain polymorphism.

## Detecting selection in genomes

- **Selective sweeps**: strong positive selection reduces diversity around the selected site — detected as valleys of π, high F_ST, or long haplotypes (iHS, nSL statistics).
- **F_ST outliers**: loci with unusually high differentiation between populations — candidate adaptive loci (e.g., *FST* outliers in *Arabidopsis* climate gradients).
- **Environmental association**: correlations between allele frequencies and environmental variables (e.g., RDA, LFMM, BayEnv) — identifies climate-adaptive loci.
- **QTL for adaptive traits**: reciprocal transplant experiments combined with QTL mapping reveal the genetic basis of local adaptation.

### Classic plant examples

- **Flowering time**: *FRI* (FRIGIDA) and *FLC* control vernalization response; latitudinal clines in flowering time alleles are well documented in *Arabidopsis* and crops.
- **Drought tolerance**: *DREB/CBF* transcription factors and aquaporins show selection signatures in arid-adapted populations.
- **Pathogen resistance**: R genes (NBS-LRR) show balancing selection — frequency-dependent selection maintains resistance polymorphisms.
- **Soil adaptation**: edaphic specialists (e.g., serpentine-tolerant *Arabidopsis* populations) show distinct genetic profiles.

## Local adaptation

- **Definition**: populations have higher fitness in their native environment than immigrants — tested by reciprocal transplant experiments.
- **Evidence**: widespread in plants; *Arabidopsis* populations from different climates show local adaptation to temperature and photoperiod; crops show adaptation to specific agroecological zones.
- **Genetic basis**: often polygenic — many loci of small effect contribute to adaptive phenotypes (see `complex_trait_inheritance.md`).
- **Maladaptation under climate change**: populations adapted to historical climates may be maladapted to novel conditions — a major conservation concern.

## Phenotypic plasticity vs. genetic adaptation

- **Plasticity**: same genotype produces different phenotypes in different environments — allows individual acclimation but not heritable evolution.
- **Genetic adaptation**: different genotypes are favored in different environments — requires standing genetic variation and selection.
- **Reaction norms**: the function mapping genotype + environment → phenotype; slope and shape reveal plasticity and GxE (see `quantitative_genetics.md`).
- **Adaptive plasticity**: plastic responses that increase fitness — e.g., shade avoidance, drought-induced root growth.

## Domestication as selection

- Domestication is intense directional selection: loss of seed dispersal, loss of dormancy, increased yield, reduced defense compounds, altered architecture.
- **Domestication genes**: *tb1* (teosinte branched, maize architecture), *Q* (seed shattering in rice), *Waxy* (amylose content), *FRI/FLC* (flowering time) — major-effect loci under selection.
- **Selective sweeps**: domestication left strong sweep signatures around selected loci; some sweeps are soft (standing variation) rather than hard (new mutation).

## Contemporary evolution

- **Rapid adaptation**: plant populations can evolve within decades — e.g., herbicide resistance, climate adaptation, urban adaptation.
- **Contemporary selection studies**: *Arabidopsis* in urban environments shows selection for drought/heat tolerance; agricultural weeds evolve rapidly under herbicide selection.
- **Evolutionary rescue**: populations facing novel stress may adapt fast enough to avoid extinction if genetic variation is sufficient.

## Conservation and management implications

- Preserve genetic diversity to maintain adaptive potential.
- Assisted gene flow: moving genotypes from warmer/drier populations may help populations adapt to climate change.
- Avoid maladaptive gene flow from cultivated to wild populations.

## Mechanisms of adaptation: from genotype to phenotype

Adaptation requires genetic variation, selection, and time — but the path from allele frequency change to adaptive phenotype is complex:

- **Polygenic adaptation**: most adaptive traits are polygenic — small frequency shifts at many loci produce gradual phenotypic change; hard to detect because individual loci have tiny effects.
- **Major-effect loci**: occasionally a single mutation has large effect — e.g., *C4* photosynthesis evolution, self-incompatibility breakdown, herbicide resistance mutations. These leave strong sweep signatures.
- **Standing variation vs. new mutation**: adaptation can proceed from pre-existing genetic variation (faster) or new mutations (slower); herbicide resistance typically arises from standing variation in target-site genes.
- **Phenotypic plasticity first**: plastic responses can provide immediate fitness benefits before genetic adaptation evolves — plasticity may be a precursor to genetic assimilation.
- **Correlated selection**: selection on one trait produces correlated changes in others — adaptation is constrained by genetic correlations (see `quantitative_genetics.md`).

## Detecting adaptation: methodological details

- **F_ST outliers**: loci with unusually high differentiation may be adaptive — but demographic history also produces F_ST outliers; methods like BayeScan and pcadapt distinguish selection from drift.
- **Environmental association**: correlations between allele frequencies and environmental variables (RDA, LFMM, BayEnv) identify climate-adaptive loci — but spatial autocorrelation can produce false positives.
- **Transplant experiments**: reciprocal transplants directly measure local adaptation — home populations outperform away populations; the gold standard but logistically demanding.
- **Common garden experiments**: growing populations from different origins in a common environment separates genetic from environmental effects — reveals genetic basis of trait differences.

## References

- Hartl, D.L. & Clark, A.G. (2007). *Principles of Population Genetics*, 4th ed. Sinauer.
- Kawecki, T.J. & Ebert, D. (2004). "Conceptual issues in local adaptation." *Ecology Letters* 7: 1225–1241.
- Fournier-Level, A. et al. (2011). "Adaptation of *Arabidopsis thaliana* to local environments: quantitative trait locus mapping of traits contributing to life history variation." *Molecular Ecology* 20: 1975–1987.
- Hancock, A.M. et al. (2011). "Adaptations to climate in candidate genes: a case study in *Arabidopsis*." *Proceedings of the National Academy of Sciences* 108: 12590–12595.
- Crawley, M.J. & Neuhäuser, C. (1995). "Ecological and genetic determinants of local population growth in three species of introduced New Zealand Carduus." *Journal of Applied Ecology* 32: 367–377.
