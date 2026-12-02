---
title: Divergence Time Estimation — Molecular Clocks and Fossil Calibration
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: phylogenetics
topic: divergence_time_estimation
document_type: method
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/phylogenetics/divergence_time_estimation.md
---

**Divergence time estimation** infers when lineages split using **molecular clocks** — the roughly constant rate of molecular evolution — calibrated by fossil evidence and known geological events. Molecular clocks transform phylogenetic trees from branching diagrams into chronograms showing when lineages diverged. This document describes molecular clock models, fossil calibration, dating methods, and the challenges of estimating divergence times; see `phylogenetic_trees.md`, `cladistics.md`, `character_evolution_and_homology.md`, and `species_tree_vs_gene_tree.md`.

## The Molecular Clock Concept

The molecular clock hypothesis, proposed independently by Zuckerkandl and Pauling (1962) and Kimura (1968), posits that molecular evolution proceeds at a roughly constant rate over time — mutations accumulate at a roughly constant rate per unit time. If the rate is constant, the number of genetic differences between two taxa is proportional to the time since their divergence. In practice, rates vary among lineages, genes, and time periods, so **relaxed molecular clock** models are used that allow rate variation while estimating divergence times.

## Molecular Clock Models

- **Strict clock**: assumes a single rate across all lineages — rarely realistic but useful for closely related taxa.
- **Relaxed clock — autocorrelated**: rates change gradually along lineages (e.g. exponential or log-normal models) — assumes daughter lineages inherit rates similar to ancestors.
- **Relaxed clock — uncorrelated**: rates are drawn independently for each lineage from a distribution — more flexible but less biologically realistic.
- **Local clocks**: different rates for different parts of the tree — useful when some lineages evolve faster (e.g. parasites, island species).

Modern dating methods (e.g. BEAST, MrBayes, MCMCTree, RelTime) estimate divergence times and rate variation simultaneously using Bayesian or likelihood frameworks.

## Fossil Calibration

Fossil evidence calibrates molecular clocks by providing minimum or maximum ages for nodes:

- **Minimum ages**: the oldest fossil belonging to a clade sets a minimum bound on the divergence time of that clade.
- **Maximum ages**: the absence of a group in older strata, or the presence of sister groups in older strata, can set maximum bounds.
- **Fossil identification**: fossils must be correctly identified and placed in the phylogeny — misidentified fossils can bias estimates.
- **Fossil preservation bias**: not all lineages leave fossils; soft-bodied plants, ephemeral structures, and tropical groups are underrepresented.

Calibration methods include:

- **Node calibration**: assign a probability distribution to a node's age based on fossil evidence.
- **Tip dating**: include fossils as tips in the analysis, using morphological and molecular data.
- **Total evidence dating**: combine fossil and molecular data in a single analysis.

## Dating Methods

### Bayesian Divergence Time Estimation

- **BEAST** (Bayesian Evolutionary Analysis Sampling Trees): the most widely used program; estimates divergence times, rates, and tree topology simultaneously using MCMC.
- **MrBayes**: supports relaxed clock models and divergence time estimation.
- **MCMCTree** (PAML): likelihood-based dating with fossil calibrations.

### RelTime and Other Methods

- **RelTime**: a method in MEGA that estimates divergence times using a relaxed clock and fossil calibrations without full Bayesian analysis.
- **Penalized likelihood**: methods like r8s and treePL estimate divergence times by penalizing rate variation.

## Challenges and Uncertainties

- **Fossil record incompleteness**: the fossil record is biased; absence of fossils does not mean absence of the group.
- **Fossil identification**: correctly placing fossils in the phylogeny is difficult; misidentification can bias estimates.
- **Rate variation**: molecular rates vary among lineages and through time; models must account for this.
- **Deep divergences**: ancient divergences may be saturated with multiple substitutions, obscuring signal.
- **Calibration uncertainty**: fossil calibrations have uncertainty; results depend on the choice of calibrations.
- **Generation time and population size**: molecular rates correlate with generation time and effective population size — long-lived trees may have slower rates than annual herbs.

## Applications in Plant Evolution

Divergence time estimation has revealed:

- **Origin of land plants**: molecular clocks suggest embryophytes diverged from streptophyte algae ~500–470 million years ago (Middle Ordovician to Late Ordovician).
- **Diversification of angiosperms**: crown-group angiosperms diversified rapidly in the Early Cretaceous (~140–100 million years ago).
- **Radiations**: major plant radiations (e.g. grasses, composites, orchids) can be dated to specific geological periods.
- **Biogeography**: divergence times inform hypotheses about vicariance and dispersal.

## Fossil Calibration in Practice

Fossil calibration requires careful selection of fossils:

- **Identify the fossil correctly**: the fossil must be correctly identified and placed in the phylogeny — misidentified fossils can bias estimates.
- **Choose appropriate fossils**: fossils that are clearly members of a clade and have a well-constrained age are preferred.
- **Use multiple calibrations**: using several independent calibrations reduces the impact of any single error.
- **Consider preservation bias**: not all lineages leave fossils; soft-bodied plants, ephemeral structures, and tropical groups are underrepresented.
- **Document uncertainty**: fossil ages have uncertainty; calibrations should reflect this with probability distributions.

## Molecular Clocks in Different Groups

Molecular clock rates vary across plant groups:

- **Generation time**: annual herbs have faster molecular clocks than long-lived trees.
- **Population size**: large populations have slower molecular clocks due to more efficient purifying selection.
- **Life history**: organisms with long generation times and large populations have slower rates.
- **Genome size**: larger genomes may have slower rates due to more non-functional DNA.

These factors must be accounted for in divergence time estimation; relaxed clock models help but cannot fully correct for rate variation.

## Divergence Times and Biogeography

Divergence times inform biogeographic hypotheses:

- **Vicariance**: divergence times can test hypotheses of geographic isolation.
- **Dispersal**: divergence times can test hypotheses of dispersal events.
- **Radiation**: divergence times reveal the timing of major radiations.
- **Conservation**: divergence times inform conservation prioritization.

Divergence time estimation is essential for understanding the tempo and mode of evolution.

## Molecular Clocks and Plant Evolution

Molecular clocks have revealed key events in plant evolution:

- **Origin of land plants**: ~500–470 million years ago.
- **Diversification of angiosperms**: ~140–100 million years ago.
- **Major radiations**: grasses, composites, orchids diversified in specific geological periods.
- **Biogeography**: divergence times inform hypotheses about vicariance and dispersal.

Molecular clocks are essential for understanding the tempo and mode of plant evolution.

## References

- Zuckerkandl, E., and Pauling, L. "Molecular disease, evolution, and genic heterogeneity." In *Horizons in Biochemistry*, Academic Press, 1962.
- Kimura, M. "Evolutionary rate at the molecular level." *Nature* 217: 624–626, 1968.
- Drummond, A. J., and Rambaut, A. "BEAST: Bayesian evolutionary analysis by sampling trees." *BMC Evolutionary Biology* 7: 214, 2007.
- Ho, S. Y. W., and Duchêne, S. "Molecular-clock methods for estimating evolutionary rates and timescales." *Molecular Ecology* 21(22): 5491–5504, 2012.
- Judd, W. S., et al. *Plant Systematics: A Phylogenetic Approach*. 4th ed. Sinauer Associates, 2015.
