---
domain_id: EV-XVII-077
title: Experimental Evolution Protocols and Model Systems
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-methb
keywords: [serial transfer, chemostat, freeze archive, mutation accumulation, evolve-and-resequence, QTL mapping, model organism selection, experimental evolution protocols]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/18_EVOLUTIONARY_METHODS_AND_RESEARCH_TECHNIQUES/experimental_evolution_protocols_and_model_systems.md
document_type: document
last_reviewed: 2026-11-25
---

# Experimental Evolution Protocols and Model Systems


## Abstract

This supplementary chapter provides practical, protocol-level detail for designing and executing experimental evolution studies across microbial and multicellular systems. We specify serial transfer regimes (inoculum size, dilution factor, transfer interval, bottleneck effects) and contrast them with chemostat and turbidostat continuous-culture designs. We describe cryogenic freeze archives as "frozen fossils" enabling retrospective fitness and genomic assays, and detail mutation accumulation (MA) lines as tools for estimating the genomic mutation rate and spectrum independent of selection. We lay out evolve-and-resequence (E&R) experimental design and analysis — including pool-seq strategies, neutral expectation models, and time-series allele-frequency trajectories — and explain QTL mapping of evolved traits. We then provide a decision framework for choosing a model organism based on generation time, genome size, tractability, and research question, and conclude with ethical and practical considerations for long-running experiments. The chapter is intended as a companion to the conceptual review in file 76, translating principles into reproducible experimental practice.

## Keywords
Serial transfer; chemostat; freeze archive; mutation accumulation lines; evolve-and-resequence; QTL mapping; model organism selection; experimental design

## 1. Serial Transfer Regimes

### 1.1 The basic cycle

Serial transfer is the workhorse of microbial experimental evolution. A standard regime (as in the LTEE, Lenski 1988):

1. **Culture growth phase.** A population grows in fresh medium until late log or early stationary phase, ensuring cells have experienced the intended selective environment.
2. **Transfer.** A fixed volume of culture (the "inoculum," typically 0.1–1% of final volume) is pipetted into fresh medium. For the LTEE: 5 µL into 50 mL (0.01% inoculum), yielding ~5×10⁶ cells and ~6.64 generations per daily transfer.
3. **Incubation.** The diluted culture grows for a fixed interval (typically 18–24 hours for E. coli, shorter for faster organisms) at controlled temperature with agitation.
4. **Archiving.** At defined intervals (every N transfers), a glycerol stock is frozen at −80°C at a standardized cell density.

### 1.2 Parameters that define the selective regime

- **Inoculum-to-final ratio (bottleneck size).** A smaller transfer fraction imposes a stronger bottleneck, increasing genetic drift relative to selection. Large inocula (1–10%) maintain large effective population sizes; small inocula (0.001%) strongly constrain diversity. The ratio also determines the number of generations per cycle: generations per transfer ≈ log₂(final cell count / inoculum cell count).
- **Medium composition and limitation.** Glucose-limited minimal medium (e.g., DM25, 25 mg/L glucose) creates a predictable feast-famine cycle; rich medium (LB) permits very high cell densities but shorter effective selection because stationary-phase cells dominate. The choice of limiting nutrient defines the adaptive landscape.
- **Transfer interval and temperature.** These control generation time and metabolic state at transfer. Standardization is essential; even ±1 hour can shift growth phase and alter selection.
- **Antibiotic or stressor concentration.** For selection experiments, the stressor concentration must be sublethal but selective; MIC determinations should precede the experiment, and concentrations should be recalibrated as populations adapt.

### 1.3 Pitfalls in serial transfer

- **Cross-contamination.** Each population must be handled with dedicated pipettes and tubes; contaminated populations invalidate the experiment.
- **Pipetting error.** Volume accuracy of ±2% is typical for calibrated pipettes; systematic bias in inoculum size shifts effective population size.
- **Stationary-phase artifacts.** Cells in stationary phase are physiologically distinct; selection during stationary phase may favor different traits (e.g., stress tolerance) than during exponential growth. Transferring at consistent growth phase mitigates this.
- **Founder effects.** The choice of founding clone(s) — whether a single clone or a diverse population — determines initial genetic variation. For questions about adaptation from a known genotype, a single clone is standard; for questions about standing variation, a diverse founding population is needed.

### 1.4 Worked example: designing an E. coli evolution experiment

Suppose the goal is to evolve *E. coli* for increased tolerance to a novel carbon source (e.g., a sugar alcohol) over 1,000 generations:

1. **Determine the selective concentration.** Measure growth rates of the ancestral strain across a range of substrate concentrations; choose a concentration that supports slow but nonzero growth (e.g., 50% of µmax).
2. **Set the transfer regime.** Use 50 replicate populations, each founded from a single clone. Transfer 50 µL into 10 mL medium every 24 hours at 37°C with shaking (200 rpm). This yields ~7–8 generations per transfer, so ~125–140 transfers for 1,000 generations.
3. **Archive.** Freeze samples at generations 0, 100, 200, 400, 600, 800, and 1000 (and optionally every 50 for early dynamics). Use 15% glycerol, single-use 1 mL aliquots, store at −80°C.
4. **Control for contamination and drift.** Include a no-selection control (populations evolved in ancestral medium) to distinguish adaptation to the novel substrate from general laboratory adaptation. Include a "frozen" control — revived ancestor stored under identical conditions — to detect storage artifacts.
5. **Measure fitness.** At each archived time point, compete evolved clones against the ancestor in the selective environment; use neutral markers (e.g., a lacZ⁻ marker) to distinguish strains.
6. **Sequence.** Perform whole-genome sequencing of endpoint populations and a subset of archived time points; identify mutations and track their trajectories.

This design yields ~50 independent evolutionary trajectories, providing statistical power to detect parallel adaptation and estimate the distribution of mutational effects.

## 2. Chemostat and Continuous-Culture Protocols

### 2.1 Chemostat design

A chemostat maintains a culture at constant volume and cell density by continuous inflow of sterile medium and outflow of culture (Monod 1950). Key parameters:

- **Dilution rate (D).** The flow rate divided by culture volume (units: h⁻¹). D must be less than the maximum specific growth rate (µmax) for the organism; typical values for E. coli are 0.1–0.5 h⁻¹, giving generation times of 1.4–7 hours.
- **Nutrient limitation.** The limiting nutrient (e.g., glucose, nitrogen, phosphate) is set at a concentration that supports steady-state growth at density D/µmax of carrying capacity. The steady-state cell density is determined by the Monod equation: x = Y(S₀ − S), where Y is yield, S₀ is influent substrate concentration, and S is residual substrate.
- **Aeration and temperature.** For aerobic organisms, sparging or stirring maintains dissolved oxygen above critical thresholds; temperature is controlled by water jackets or incubator rooms.

### 2.2 Chemostat advantages and disadvantages

Advantages: no periodic bottlenecks; continuous real-time sampling for population dynamics; steady-state selection is cleanly defined; ideal for studying competition and resource-use evolution. Disadvantages: equipment cost and complexity; risk of wall growth and contamination; steady-state environments may select for different traits than fluctuating ones; long equilibration times (10–20 generations to reach steady state).

### 2.3 Turbidostats and variants

Turbidostats maintain constant cell density by modulating flow rate in response to optical density feedback. They select directly on growth rate rather than on nutrient-use efficiency, making them complementary to chemostats. Other variants — dialysis culture (for removing waste products while retaining cells), retentostat (for very slow growth), and morbidostat (for maintaining sublethal antibiotic stress) — expand the range of selectable environments.

### 2.4 Chemostat monitoring and equilibrium criteria

A chemostat experiment is not complete until equilibrium is reached and verified. Protocol considerations:

- **Equilibrium criteria.** Steady state is typically declared when cell density (OD₆₀₀) and residual substrate concentration have remained stable (coefficient of variation <5%) for at least 5–10 generations. This usually requires 15–30 generations from inoculation.
- **Sampling ports.** Chemostats require aseptic sampling ports for time-series measurement of cell density, substrate concentration, and metabolite profiles. Sampling must not significantly perturb volume or introduce contamination.
- **Wall growth.** Cells can adhere to vessel walls, creating a reservoir that resists selection. Regular cleaning or use of vessels with minimal surface area (e.g., glass vs. plastic) mitigates this; periodic plating of wall scrapings can detect it.
- **Contamination control.** Continuous operation over weeks increases contamination risk; sterile technique during medium preparation and tubing changes is critical. Some chemostats include antibiotic or other selective agents to suppress contaminants.
- **Data logging.** Modern chemostats are automated with data loggers for OD, pH, dissolved oxygen, and temperature; continuous monitoring enables detection of transient dynamics and sudden contamination events.

### 2.5 Scaling chemostat experiments

For population-genomic studies, chemostats can be arrayed in parallel (e.g., 10–50 vessels) to provide replication. The limiting factor is cost and space: each vessel requires a pump, reservoir, and monitoring equipment. For large-scale screening, microfluidic chemostats or milliliter-scale systems reduce cost but may have different dynamics due to surface-to-volume effects.

## 3. Freeze Archives and the "Frozen Fossil Record"

### 3.1 Cryopreservation protocol

The freeze archive is the defining methodological innovation of modern experimental evolution. Protocol:

1. **Harvest.** At defined generation intervals, remove a sample of culture at mid-log or stationary phase.
2. **Mix.** Add sterile glycerol to a final concentration of 15–20% (v/v); vortex gently.
3. **Freeze.** Dispense into cryovials (0.5–1 mL aliquots); freeze rapidly at −80°C (mechanical freezer) or in liquid nitrogen (−196°C) for maximum viability.
4. **Store.** Store at −80°C or below; avoid repeated freeze-thaw cycles by using single-use aliquots.
5. **Revival.** Thaw rapidly at 37°C; plate on selective medium if needed; verify viability by colony counts or growth curves.

### 3.2 Sampling density

The optimal archive interval depends on the expected rate of adaptation. For fast-adapting microbial systems, every 100–500 generations suffices; for slow systems, every 10–50 generations may be needed. The archive must include the founder (generation 0) and, ideally, the endpoint populations.

### 3.3 What the archive enables

- **Temporal fitness trajectories.** Revived ancestors can be competed against contemporaneous and endpoint populations to measure the rate of adaptation over time (Wiser et al. 2013).
- **Genomic time series.** Sequencing archived genotypes reveals the order and timing of mutations, enabling reconstruction of evolutionary paths and detection of historical contingency (Blount et al. 2018).
- **Phenotypic plasticity vs. genetic evolution.** Comparing archived genotypes under varied environments separates evolved genetic change from phenotypic plasticity.
- **Reversal experiments.** Evolved populations can be returned to ancestral conditions to test whether adaptation is reversible or whether evolved traits become entrenched.

### 3.4 Archived-genotype quality control

Freeze archives degrade over time; viability and genetic fidelity must be verified. Recommended QC:

- **Viability checks.** Periodically revive a sample and measure colony-forming units (CFU) or growth curves; viability should remain >90% for well-maintained archives. If viability drops, the archive may have undergone selective sweeps during freeze-thaw.
- **Genetic fidelity.** Sequence a subset of archived genotypes to confirm that they match the expected genotype at the time of freezing. Accidental mixing or contamination during archiving is a known failure mode.
- **Storage monitoring.** −80°C freezers require temperature logging and alarm systems; mechanical freezers can fail silently. Liquid nitrogen storage is more reliable but more expensive and requires periodic replenishment.
- **Backup strategy.** Critical archives should be duplicated at a second facility or in a second freezer; the LTEE maintains redundant storage at Michigan State University.

## 4. Mutation Accumulation (MA) Lines

### 4.1 Rationale

Mutation accumulation lines measure the spontaneous mutation rate and spectrum *independent of selection* by propagating populations through severe bottlenecks that minimize selection. This is the experimental counterpart of the mutation-rate estimates from divergence data and provides direct measurement of mutational input for population-genetic models.

### 4.2 Protocol

- **Design.** Establish multiple independent lines (typically 50–200 for statistical power) from a single ancestral genotype.
- **Propagation.** Each generation, transfer a single cell or a very small number of cells (1–10) to fresh medium, growing to stationary phase, then repeat. Single-cell transfer (or extreme dilution to ensure single-founder bottlenecks) ensures that selection is negligible.
- **Duration.** Run for hundreds to thousands of generations; for microbes, this is feasible in weeks to months.
- **Assay.** Periodically sequence the genomes of MA lines and compare to the ancestor to identify de novo mutations. Fitness assays on MA lines reveal the average effect of new mutations (typically deleterious; Lynch et al. 1999).

### 4.3 Applications and interpretation

MA lines provide: the genomic mutation rate (mutations per genome per generation); the mutation spectrum (transition/transversion bias, indel rates, context dependence); the distribution of mutation effects on fitness; and estimates of the strength of selection needed to prevent mutational meltdown. For microbes, MA experiments have revealed that mutation rates are higher than previously estimated and that mutational spectra are strongly context-dependent (e.g., Lynch et al. 2016).

### 4.4 Estimating mutation rate from MA data

The mutation rate per genome per generation (*u*) is estimated by:

*u* = *m* / *N*

where *m* is the mean number of mutations per line and *N* is the number of generations. For example, if 100 MA lines accumulated a mean of 50 mutations each over 1,000 generations, *u* = 50 / 1000 = 0.05 mutations per genome per generation. Confidence intervals are computed from the variance across lines; Poisson or negative binomial models are appropriate depending on whether mutation counts are overdispersed.

The mutation spectrum — the distribution of mutation types — is characterized by counting transitions, transversions, insertions, deletions, and specific context-dependent patterns (e.g., CpG→TpG in mammals). For microbes, whole-genome sequencing of MA lines reveals that mutation rates are typically 10⁻³ to 10⁻⁵ per genome per generation for bacteria and 10⁻² to 10⁻⁴ for yeast, with strong context dependence (e.g., homopolymer runs are mutation hotspots).

Fitness effects of new mutations are estimated by competing MA lines against the ancestor; the average selection coefficient of a new mutation is typically negative (deleterious), with a distribution that can be estimated from the fitness variance across MA lines. This provides the raw material for population-genetic models of adaptation.

## 5. Evolve-and-Resequence (E&R) Design and Analysis

### 5.1 Experimental design

E&R couples experimental evolution with population genomics:

1. **Founding population.** Use a diverse population (e.g., an outbred Drosophila population, a diverse yeast pool, or a panel of Arabidopsis accessions) or a set of inbred lines.
2. **Evolve.** Propagate under the selective regime of interest for tens to hundreds of generations (sufficient for allele-frequency shifts but short enough to limit new mutations).
3. **Sample.** Preserve samples of the founding population and endpoint populations.
4. **Sequence.** Use pool-seq (pooled whole-genome sequencing) or individual-based sequencing to measure allele frequencies.

### 5.2 Analysis

- **Allele-frequency change.** For each SNP, compute the change in frequency between founding and endpoint populations. Standardize by the neutral expectation (e.g., using the variance across the genome or a null distribution from simulations).
- **Neutral expectation.** Under drift alone, allele-frequency changes follow a predictable variance; selection produces outliers. Methods include the "windowed" approach (averaging over sliding windows), the "BayPass" or "BayesDiff" frameworks for detecting selection, and explicit simulations incorporating demography.
- **Time-series sampling.** Sampling at intermediate time points reveals the dynamics of allele-frequency trajectories — whether selection is rapid and directional or slow and stochastic.
- **Candidate gene identification.** Significantly differentiated loci are annotated; overlap with known functional variants or gene ontology terms supports biological interpretation.

### 5.3 Key studies

- **Drosophila:** Turner et al. (2011) evolved outbred populations under temperature and identified selected loci; Burke et al. (2010) mapped the genomic basis of thermal adaptation.
- **Yeast:** Goddard et al. (2005) and Lang et al. (2013) used E&R to show that adaptation in yeast proceeds primarily through standing variation and that parallel evolution at the gene level is common but exact-mutation parallelism is rare.
- **Arabidopsis:** Exner-Cortens et al. (2012) and related studies mapped the genomic basis of drought and temperature adaptation in experimental populations.
- **Microbes:** The LTEE's genomic analyses (e.g., Good et al. 2017) provide a temporal E&R dataset of unprecedented depth.

### 5.4 Power analysis and replication for E&R

Statistical power in E&R depends on: (1) the number of independent populations (replicates); (2) the number of generations evolved; (3) the strength of selection; (4) the allele frequencies in the founding population; and (5) sequencing depth. For pool-seq, a minimum of 30–50× coverage per pool is recommended; for individual-based sequencing, 15–30× per individual. The number of generations required to detect selection depends on the selection coefficient: for *s* = 0.01, ~100 generations suffice; for *s* = 0.001, ~1,000 generations may be needed. Power calculations should be performed before the experiment using simulations (e.g., with ∂a∂i or discoal) to determine the required sample sizes.

Replication is critical: a single E&R experiment can identify candidate loci, but only replicated experiments can distinguish true selection from drift or demography. Ideally, at least three independent populations should be evolved under each condition, with matched controls.

## 6. Barcoding and Time-Series Sampling

### 6.1 Genetic barcoding for lineage tracking

In experimental evolution, populations are often polymorphic or heterogeneous; tracking individual lineages or genotypes within a population requires genetic markers. Barcoding approaches include:

- **Neutral markers.** For microbes, antibiotic-resistance markers or fluorescent reporters (e.g., GFP, mCherry) can be used to distinguish strains in competition assays. For multicellular organisms, SNP markers or visible polymorphisms (e.g., eye color in Drosophila) serve the same purpose.
- **Known SNP panels.** In E&R and pool-seq experiments, a panel of known SNPs can be used to track allele frequencies over time. This requires prior knowledge of polymorphic sites, which may come from a reference population or a pilot sequencing study.
- **Lineage barcoding.** For cell-lineage tracking in microbial populations, unique molecular barcodes (e.g., random 20-nucleotide sequences integrated into the genome) can be introduced into founder cells and tracked through sequencing. This approach, developed for studying within-population dynamics, reveals the distribution of reproductive success and the timing of selective sweeps.

### 6.2 Time-series sampling strategies

Temporal sampling is the key to reconstructing evolutionary trajectories. Design considerations:

- **Sampling frequency.** Too infrequent sampling misses transient dynamics (e.g., a beneficial mutation that arises and is lost); too frequent sampling is wasteful. For microbial populations adapting rapidly, sampling every 50–100 generations is typical; for slower systems, every 5–10 generations may be needed.
- **Sample size.** Each time point should include multiple individuals or clones to capture within-population diversity. For pool-seq, the pool should represent the population's allele frequencies; for individual sequencing, 10–30 individuals per time point is typical.
  - **Intermediate time points.** Including intermediate time points (e.g., generations 0, 50, 100, 200, 400, 800, 1600) allows estimation of allele-frequency trajectories and detection of non-monotonic dynamics (e.g., a mutation that rises then falls due to clonal interference).
- **Archived vs. live sampling.** Archived samples (from the freeze archive) can be sequenced retrospectively, preserving the option to sample additional time points later. Live sampling requires immediate processing but avoids freeze-thaw artifacts.

### 6.3 Data integration

Time-series genomic data can be analyzed with specialized methods: the "Pool-seq" framework for allele-frequency trajectories; the "∂a∂i" (diffusion approximation for demographic inference) for estimating selection coefficients; and Bayesian skyline plots for reconstructing population-size history. Integration with phenotype measurements (fitness, morphology, gene expression) requires careful statistical modeling to account for time-varying selection and genetic drift.

## 7. QTL Mapping of Evolved Traits

### 6.1 Rationale

Quantitative trait locus (QTL) mapping identifies genomic regions associated with phenotypic variation. In experimental evolution, QTL mapping can be applied to: (1) the endpoint populations (to identify loci that differentiated during evolution), (2) recombinant populations derived from crosses between evolved lines, or (3) association mapping in natural populations.

### 6.2 Designs

- **F2 or backcross designs.** Cross two evolved lines (or an evolved line and its ancestor) and genotype a large F2 population; regress phenotype on genotype to identify QTL. This is standard in plants and animals but requires controlled crosses.
- **Recombinant inbred lines (RILs).** For organisms with short generation times (e.g., Arabidopsis, Drosophila), RILs provide permanent mapping populations with replicated genotypes — ideal for measuring phenotypic variance components.
- **Bulked segregant analysis (BSA).** Pool individuals with extreme phenotypes and sequence the pools; allele-frequency differences between pools identify linked regions. This is efficient for microbes and plants.
- **Association mapping.** In diverse populations (e.g., yeast collections, Drosophila DGRP), correlate phenotype with genotype across many individuals; requires correction for population structure.

### 6.3 Challenges

QTL mapping in evolved populations is complicated by: (1) polygenic architecture — most evolved traits are controlled by many loci of small effect; (2) epistasis — interactions between loci that were beneficial in combination may be neutral or deleterious when separated; (3) linkage disequilibrium — selected haplotypes may be large; (4) genotype-by-environment interaction — QTL effects may depend on the environment.

## 8. Choosing a Model Organism

### 7.1 Decision framework

The choice of model organism is the most consequential experimental decision. Key criteria:

| Criterion | Microbes (E. coli, yeast) | Insects (Drosophila) | Plants (Arabidopsis) | Vertebrates (mice, fish, birds) |
|---|---|---|---|---|
| Generation time | Minutes–hours | Days–weeks | Weeks–months | Months–years |
| Population size | 10⁸–10¹² | 10²–10⁴ | 10²–10³ | 10¹–10² |
| Genome size | ~4–12 Mb | ~140 Mb | ~135 Mb | ~2–3 Gb |
| Genetic tools | Excellent | Excellent | Good | Moderate–excellent |
| Phenotypic assays | Growth, competition | Behavior, morphology, lifespan | Development, stress tolerance | Behavior, physiology, morphology |
| Ethical constraints | Minimal | Minimal | Minimal | Significant (IACUC) |
| Cost per generation | Very low | Low | Low–moderate | High |

### 7.2 Matching organism to question

- **Mechanistic genetics of adaptation:** microbes or Drosophila (full genomic tools, large populations, short timescales).
- **Complex trait evolution:** Drosophila or mice (behavioral and morphological traits with genetic architecture).
- **Ecological speciation:** Drosophila (divergent selection, reproductive isolation assays).
- **Plant adaptation:** Arabidopsis (controlled environments, selfing, recombinant inbred lines).
- **Vertebrate life history:** mice, fish (guppies, sticklebacks), or birds (great tits, bluebirds) — slower but ecologically relevant.
- **Host-parasite coevolution:** microbes, Drosophila, or natural systems (e.g., bacteria-phage, plants-pathogens).

### 8.4 Non-model organisms and emerging systems

Increasingly, experimental evolution is extended to non-model organisms: marine microbes (e.g., *Prochlorococcus*), nematodes (*Caenorhabditis*), rotifers, and even vertebrates in semi-natural enclosures. These systems trade genetic tractability for ecological realism. The development of CRISPR-based tools and cheap sequencing is rapidly expanding the range of tractable organisms.

### 8.5 Practical considerations for long-running experiments

Long-term experiments require institutional commitment. Key considerations:

- **Personnel continuity.** Experiments spanning decades require a succession of trained personnel; protocols must be documented in detail to ensure consistency across generations of researchers.
- **Backup and redundancy.** Critical strains and archives should be backed up at multiple facilities; freezers should have alarm systems and temperature logging.
- **Funding stability.** Long-term experiments are vulnerable to funding cycles; endowment or institutional support is ideal. The LTEE's success was enabled by Lenski's long tenure at Michigan State University.
- **Data management.** Electronic lab notebooks, version-controlled protocols, and centralized data storage are essential for reproducibility and for enabling meta-analysis across experiments.

## 9. Ethical and Practical Considerations

### 8.1 Animal welfare

Experiments involving vertebrates require institutional animal care and use committee (IACUC) approval, humane endpoints, and minimization of suffering. Experimental evolution often involves deliberate selection for traits that may reduce welfare (e.g., short lifespan, high stress); justification must be rigorous. Invertebrates and microbes are generally exempt but still require good laboratory practice.

### 8.2 Biosafety and containment

Genetically modified organisms (GMOs) or organisms evolved under antibiotic selection may pose biosafety risks; containment level (BSL-1 to BSL-3) must match the organism. Escape of experimentally evolved pathogens is a catastrophic risk requiring physical containment and biological safeguards.

### 8.3 Resource management

Long-term experiments require sustained funding, personnel continuity, and robust backup systems (duplicate freezers, off-site archives, electronic data management). The LTEE's success depended on a stable institutional home and a succession of trained personnel over 35+ years.

### 8.4 Data management and reproducibility

Protocols should be deposited in public repositories (e.g., protocols.io, Bio-protocol); raw data (sequences, phenotype measurements, culture metadata) should be archived in public databases (NCBI SRA, Dryad, Zenodo). Version control for analysis code is standard.

### 9.4 Spatial structure and community experiments

For questions about dispersal, local adaptation, or community dynamics, experimental designs must impose spatial structure:

- **Island models.** Populations are maintained in separate vessels with periodic migration; migration rate is controlled by transferring a fixed fraction of cells between patches.
- **Stepping-stone models.** Migration occurs only between adjacent patches, creating spatial gradients of gene flow.
- **Structured environments.** Microfluidic devices, agar surfaces, or structured media can create spatial heterogeneity in nutrients or toxins, generating local selection pressures.
- **Multispecies communities.** Defined communities of two or more species (e.g., predator-prey, competitor, mutualist) can be evolved together; the presence of ecological interactions can fundamentally alter evolutionary trajectories compared to single-species experiments.

### 9.5 Cost and throughput considerations

The cost per generation varies by orders of magnitude: microbial serial transfer costs ~$0.01–0.10 per population per generation (media, consumables); Drosophila ~$0.50–2.00; mice ~$10–50; large vertebrates much more. High-throughput microbial systems can screen thousands of conditions; multicellular systems are limited to dozens of replicates. Automation — robotic liquid handlers, automated imaging, continuous culture systems — can reduce cost and increase throughput, but requires upfront investment.

## 10. Integrating Methods: A Workflow Example

A typical experimental evolution study might proceed as follows:

1. **Define the question** (e.g., "Does adaptation to heat stress involve parallel genetic changes across populations?").
2. **Choose the system** (e.g., 50 replicate populations of yeast in chemostats at 37°C vs. 30°C).
3. **Design the regime** (e.g., chemostat dilution rate 0.1 h⁻¹, glucose limitation, 200 generations).
4. **Archive** (freeze samples every 20 generations).
5. **Measure fitness** (competition assays against the ancestor at each archived time point).
6. **Sequence** (pool-seq at generations 0, 50, 100, 150, 200).
7. **Analyze** (identify allele-frequency changes, map candidate genes, test for parallelism).
8. **Validate** (construct isogenic strains carrying candidate alleles; measure fitness effects).
9. **Interpret** (integrate genetic, phenotypic, and temporal data to infer the evolutionary trajectory).

## 11. Conclusion

Experimental evolution protocols are now mature enough to support rigorous, reproducible studies of adaptation, speciation, and evolutionary constraint. The key to success is meticulous attention to design: appropriate organism choice, sufficient replication, frozen archives for retrospective analysis, genomic resolution for mechanism, and statistical power for inference. As sequencing costs fall and automated culture systems proliferate, experimental evolution will continue to expand its reach — from single genes to communities, from laboratory to field, and from microevolution to the deep-time processes that shape biological diversity.

## References (selected)
Blount, Z. D., et al. 2018. Contingency and determinism in evolution: revisiting the long-term evolution experiment with *E. coli*. PNAS 115:8257–8262.
Brockhurst, M. A., et al. 2003. Running with the Red Queen: host-parasite coevolution selects for biparental sex. Science 301:1899–1902.
Burke, M. K., et al. 2010. Genome-wide analysis of a long-term evolution experiment with *Drosophila*. PNAS 107:199–204.
Exner-Cortens, D., et al. 2012. Multiple useful mutations at a single site in the short evolutionary history of an adaptive radiation. Mol. Biol. Evol. 29:743–755.
Falconer, D. S., and Mackay, T. F. C. 1996. Introduction to quantitative genetics. 4th ed. Longman.
Goddard, M. R., et al. 2005. Sex increases the efficacy of natural selection in experimental yeast populations. Nature 434:636–638.
Good, B. H., et al. 2017. The dynamics of molecular evolution over 60,000 generations. Nature 551:45–50.
Kofler, R., and Schlötterer, C. 2014. Towards maximum-likelihood estimates of population genetic parameters: correcting the bias in the estimation of the effective population size. Genetics 197:531–538.
Lang, G. I., et al. 2013. Pervasive genetic hitchhiking and clonal interference in forty evolving yeast populations. Nature 500:571–574.
Lenski, R. E. 1988. Experimental evolution and the dynamics of adaptation and diversification in a changing environment. PNAS 85:5618–5622.
Lynch, M., et al. 1999. Perspective: spontaneous deleterious mutation. Evolution 53:645–663.
Lynch, M., et al. 2016. Mutation rate variation in multicellular eukaryotes: causes and consequences. Nat. Rev. Genet. 17:95–107.
Monod, J. 1950. La technique de culture continue. Masson et Cie.
Novick, A., and Szilard, L. 1950. Description of the chemostat. Science 112:715–716.
Turner, T. L., et al. 2011. Population sequencing of *Drosophila melanogaster* reveals line-specific changes in allele frequencies during experimental evolution. PLoS Genet. 7:e1002056.
Wiser, M. J., et al. 2013. Long-term dynamics of adaptation in asexual populations. Science 342:1364–1367.
Zeyl, C., and Bell, G. 1997. The advantage of sex in evolving experimental *E. coli*. Evolution 51:605–618.
