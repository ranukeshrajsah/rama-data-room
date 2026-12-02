---
corpus_id: plants
title: Experimental Design in Botany
domain: 20_research_methods
subdomain: field_botany
topic: experimental-design-in-botany
document_type: methodology
biological_scale: population
geographic_scope: global — all plant ecosystems
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: Steel & Torrie 1980; Underwood 1997; Crawley 2007; Gurevitch et al. 2011
corpus_path: complete_fields/rama_plants_100/20_research_methods/field_botany/experimental_design_in_botany.md
---

**Experimental design in botany** is the process of planning experiments to test hypotheses about plants. Good experimental design is essential for obtaining valid and reliable results.

## Principles of Experimental Design

### Replication

Replication is the repetition of experimental units:

- **Purpose**: estimate experimental error and increase precision.
- **Number**: the number of replicates depends on the desired precision and the variability of the response.
- **Types**: true replicates (independent units) and pseudo-replicates (subsamples).

### Randomization

Randomization is the random assignment of treatments to experimental units:

- **Purpose**: eliminate bias and ensure independence.
- **Methods**: random number tables, random number generators.
- **Importance**: randomization is essential for valid inference.

### Blocking

Blocking is the grouping of experimental units to control for known sources of variation:

- **Purpose**: increase precision by controlling for known sources of variation.
- **Types**: complete blocks, incomplete blocks, Latin squares.
- **Examples**: blocking by location, time, or genotype.

## Experimental Designs

### Completely Randomized Design (CRD)

CRD is the simplest experimental design:

- **Structure**: treatments are randomly assigned to experimental units.
- **Advantages**: simple, flexible, easy to analyze.
- **Disadvantages**: may be inefficient if there is known variation.
- **Applications**: greenhouse experiments, controlled environments.

### Randomized Complete Block Design (RCBD)

RCBD is a common experimental design:

- **Structure**: experimental units are grouped into blocks; treatments are randomly assigned within each block.
- **Advantages**: controls for known sources of variation.
- **Disadvantages**: requires equal number of treatments in each block.
- **Applications**: field experiments, greenhouse experiments.

### Latin Square Design

Latin square design controls for two sources of variation:

- **Structure**: treatments are arranged in a square so that each treatment appears once in each row and column.
- **Advantages**: controls for two sources of variation.
- **Disadvantages**: requires equal number of treatments and blocks.
- **Applications**: experiments with two blocking factors.

### Split-Plot Design

Split-plot design is used when some factors are harder to apply than others:

- **Structure**: main plots receive main treatments; subplots receive subplot treatments.
- **Advantages**: allows different levels of replication for different factors.
- **Disadvantages**: more complex analysis.
- **Applications**: experiments with different spatial scales.

### Factorial Design

Factorial design tests multiple factors simultaneously:

- **Structure**: all combinations of factor levels are tested.
- **Advantages**: tests interactions between factors.
- **Disadvantages**: requires more experimental units.
- **Applications**: testing multiple factors and their interactions.

## Field Experiments

### Field Plot Design

Field plot design involves experiments in natural environments:

- **Plot size**: plot size depends on the crop and the research question.
- **Replication**: replicates are placed across the field.
- **Border rows**: border rows separate plots.
- **Randomization**: treatments are randomly assigned to plots.

### Nested Design

Nested design is used when experimental units are nested within other units:

- **Structure**: subplots are nested within plots.
- **Applications**: experiments with hierarchical structure.

### Repeated Measures Design

Repeated measures design is used when the same experimental units are measured multiple times:

- **Structure**: measurements are taken repeatedly on the same units.
- **Advantages**: reduces experimental error.
- **Disadvantages**: requires careful analysis.
- **Applications**: time-series experiments.

## Statistical Analysis

### Analysis of Variance (ANOVA)

ANOVA is the standard method for analyzing experimental data:

- **Principle**: partitions variance into treatment and error components.
- **F-test**: tests whether treatment means differ.
- **Assumptions**: independence, normality, homogeneity of variance.
- **Applications**: analyzing most experimental designs.

### Regression Analysis

Regression analysis relates response variables to predictor variables:

- **Simple regression**: one predictor variable.
- **Multiple regression**: multiple predictor variables.
- **Nonlinear regression**: nonlinear relationships.
- **Applications**: analyzing dose-response relationships, etc.

### Multivariate Analysis

Multivariate analysis analyzes multiple response variables:

- **MANOVA**: multivariate analysis of variance.
- **Canonical correlation**: relating two sets of variables.
- **Principal components analysis**: reducing dimensionality.
- **Applications**: analyzing community data, etc.

## Common Pitfalls

### Pseudoreplication

Pseudoreplication is treating subsamples as replicates:

- **Problem**: inflates degrees of freedom and leads to false significance.
- **Solution**: use true replicates.

### Confounding

Confounding is when treatment effects are confounded with other variables:

- **Problem**: cannot separate treatment effects from other effects.
- **Solution**: use proper experimental design.

### Lack of Randomization

Lack of randomization introduces bias:

- **Problem**: treatment effects are confounded with systematic variation.
- **Solution**: use proper randomization.

### Inadequate Replication

Inadequate replication reduces precision:

- **Problem**: treatment effects are not statistically significant.
- **Solution**: use adequate replication.

## References

- Steel, R. G. D., & Torrie, J. H. (1980). *Principles and Procedures of Statistics* (2nd ed.). McGraw-Hill, New York.
- Underwood, A. J. (1997). *Experiments in Ecology*. Cambridge University Press, Cambridge.
- Crawley, M. J. (2007). *The R Book*. Wiley, Chichester.
- Gurevitch, J., et al. (2011). *The Ecology of Plants* (2nd ed.). Sinauer, Sunderland.
- Gotelli, N. J., & Ellison, A. M. (2013). *A Primer of Ecological Statistics*. Sinauer, Sunderland.
