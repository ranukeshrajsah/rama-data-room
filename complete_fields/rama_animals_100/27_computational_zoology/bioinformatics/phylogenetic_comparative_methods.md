---
title: Phylogenetic Comparative Methods for Animal Trait Evolution
corpus_id: animals
domain: 27_computational_zoology
subdomain: bioinformatics
topic: phylogenetic-comparative-methods
document_type: methodology
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/bioinformatics/phylogenetic_comparative_methods.md
---

# Phylogenetic Comparative Methods for Animal Trait Evolution

Phylogenetic comparative methods (PCMs) are statistical techniques that account for shared ancestry when analysing trait variation across species. They are essential for testing evolutionary hypotheses: naive correlations across species are often spurious because related species share both traits and ancestry. PCMs separate phylogenetic signal (traits inherited from common ancestors) from convergent or divergent evolution.

## Why phylogeny matters

Species are not independent data points. Two closely related species share traits partly because they descend from a common ancestor, not because those traits evolved independently in response to similar environments. Analysing traits without accounting for phylogeny inflates degrees of freedom, produces false correlations, and can reverse the sign of relationships. PCMs treat the phylogeny as a covariance structure: the expected similarity between species is proportional to their shared evolutionary history.

## Core concepts

### Phylogenetic signal

Phylogenetic signal measures how much trait variation is explained by phylogeny. Metrics include:

- **Blomberg's K**: ratio of observed trait variance among clades to that expected under Brownian motion; K ≈ 1 indicates trait evolution consistent with Brownian motion, K < 1 indicates less signal (traits more labile than expected), K > 1 indicates more signal (traits conserved).
- **Pagel's λ (lambda)**: a parameter transforming branch lengths; λ = 0 removes phylogenetic structure (traits independent), λ = 1 retains full phylogeny, intermediate values indicate partial signal.
- **Moran's I**: autocorrelation of trait values across the tree; positive values indicate closely related species have similar traits.

### Models of trait evolution

- **Brownian motion (BM)**: traits evolve by random walk; variance accumulates with time; assumes no directional selection. Simple but often unrealistic.
- **Ornstein–Uhlenbeck (OU)**: traits evolve under stabilizing selection toward an optimum; can model adaptation to different niches (multiple optima). More realistic for many traits.
- **Early-burst (EB)**: rapid early diversification followed by slowing; tests whether adaptive radiation produced most trait diversity early.
- **White noise / no phylogenetic signal**: traits evolve independently of phylogeny.

## Common PCMs

### Phylogenetic generalized least squares (PGLS)

PGLS is the workhorse of PCMs. It fits a linear model (e.g., trait ~ predictor) while accounting for phylogenetic covariance. Under Brownian motion, the phylogenetic covariance matrix is derived from shared branch lengths. PGLS allows testing whether a predictor explains trait variation after controlling for phylogeny.

### Phylogenetic ANOVA

Tests whether trait means differ among groups (e.g., habitat types, diets) while accounting for phylogeny. Prevents the common error of treating species within a clade as independent replicates.

### Independent contrasts (Felsenstein's method)

An early PCM that transforms species data into independent contrasts — differences between sister taxa weighted by branch lengths. Contrasts are statistically independent and can be analysed with standard regression. Less flexible than PGLS but historically important.

### Ancestral state reconstruction (ASR)

Infers the trait values of ancestral nodes using models (BM, ML, parsimony). ASR is used to trace trait evolution through time — e.g., reconstructing the ancestral diet of a clade or the origin of a key innovation. Results are model-dependent and should be interpreted cautiously; ASR at deep nodes is uncertain.

### Correlated evolution tests

Tests whether two binary traits (e.g., presence/absence of a behaviour and a habitat) evolve in a correlated fashion — i.e., whether gains/losses of one trait are associated with gains/losses of another. The Discrete method and related approaches estimate transition rates between four states (both traits present, only trait A, only trait B, neither).

### Diversification analyses

- **Birth–death models**: estimate speciation and extinction rates; test whether diversification rates vary with traits (e.g., do clades with certain traits diversify faster?).
- **BiSSE/GeoSSE**: binary-state speciation and extinction models test whether a binary trait (e.g., cave-dwelling, parasitic) affects diversification rates.
- **MuSSE**: multi-state extension for multiple traits.

## Software

- **R packages**: `ape`, `phytools`, `geiger`, `mvMORPH`, `BayesTraits`, `corHMM`, `RPANDA`.
- **Bayesian methods**: `MCMCglmm` for phylogenetic mixed models; `BEAST`/`RevBayes` for joint phylogenetic and trait analyses.
- **Python**: `dendropy`, `ete3` for tree manipulation; custom PGLS implementations.

## Workflow

1. **Assemble data**: species-level trait values and a phylogeny with branch lengths for the same taxa.
2. **Check data quality**: trait data should be comparable across species; missing data handled explicitly.
3. **Choose a model**: test alternative models (BM, OU, EB) using AIC or likelihood ratio tests.
4. **Fit the model**: estimate parameters and test hypotheses.
5. **Validate**: check assumptions, sensitivity to tree uncertainty, and robustness to alternative phylogenies.
6. **Interpret**: distinguish phylogenetic signal from adaptive signal; avoid over-interpreting deep ancestral states.

## Common pitfalls

- **Treating species as independent**: the most common error; inflates significance.
- **Ignoring tree uncertainty**: using a single phylogeny when the true tree is uncertain; Bayesian approaches integrate over tree uncertainty.
- **Over-interpreting ASR**: ancestral states at deep nodes are highly uncertain; avoid strong claims.
- **Model misspecification**: forcing BM when OU or EB fits better; or vice versa.
- **Trait measurement error**: measurement error can mimic or mask phylogenetic signal.
- **Scale effects**: intraspecific variation ignored; using species means may lose important information.

## Applications in zoology

- Testing whether body size, diet, or habitat predicts diversification rates.
- Identifying key innovations (e.g., flight, echolocation) and their macroevolutionary consequences.
- Reconstructing ancestral states (e.g., ancestral reproductive mode, ancestral habitat).
- Testing convergent evolution hypotheses while controlling for phylogeny.
- Linking microevolution (selection within populations) to macroevolution (trait diversification across species).

## References

- Harvey, P. H., & Pagel, M. D. (1991). *The Comparative Method in Evolutionary Biology*. Oxford University Press.
- Revell, L. J. (2012). phytools: an R package for phylogenetic comparative biology. *Methods in Ecology and Evolution*, 3(2), 217–223.
- Harmon, L. J. (2019). *Phylogenetic Comparative Methods*. Oxford University Press (website: <https://lukejharmon.github.io/pcm/>).
- Pagel, M. (1999). The maximum likelihood approach to reconstructing ancestral character states of discrete characters on phylogenies. *Systematic Biology*, 48(4), 612–622.
- Paradis, E., & Schliep, K. (2019). ape 5.0: an environment for modern phylogenetics and evolutionary analyses in R. *Bioinformatics*, 35(3), 526–528.
