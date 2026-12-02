---
domain_id: EV-XXII-097
title: Evolutionary Methods Encyclopedia
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-encc
keywords: [research methods, sequencing, phylogenetics, population genomics, selection tests, geometric morphometrics, stable isotopes, radiometric dating, experimental evolution, bioinformatics]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/23_REFERENCE_ENCYCLOPEDIAS/97_evolutionary_methods_encyclopedia.md
document_type: document
last_reviewed: 2026-11-25
---

# Evolutionary Methods Encyclopedia

## Abstract

This encyclopedia describes the principal research methods used in evolutionary biology, organized by methodological domain: molecular sequencing and genomics, phylogenetic inference, population-genetic and selection-scan analyses, comparative and morphological methods, geochronology and taphonomy, experimental evolution, ancient-DNA and paleogenomics, ecological field methods, and computational simulation. Each entry specifies what the method does, when it is appropriate, its key assumptions, and its principal limitations. The entries reflect the field's methodological pluralism — the convergence of genomic, paleontological, developmental, and experimental approaches that together provide the evidence for evolutionary theory. Cross-references link related methods and to relevant discoveries and concepts elsewhere in the corpus.

## Keywords

DNA sequencing; ancient DNA; maximum likelihood; Bayesian phylogenetics; McDonald–Kreitman test; EHH; Fst outliers; geometric morphometrics; stable isotopes; radiometric dating; experimental evolution; SLiM; msprime; GWAS

## 1. Molecular Sequencing and Genomic Methods

**Sanger sequencing.** Chain-termination sequencing reads up to ~1 kb per reaction with very high per-base accuracy (~99.9%). It remains the gold standard for validating variants, sequencing amplicons, and finishing genomes, but is too slow and expensive for large-scale population surveys. Assumes clean template; limitations include difficulty with homopolymers and GC-rich regions. Cross-references: NGS, Variant Validation.

**Next-generation sequencing (NGS).** Illumina short-read platforms sequence billions of fragments in parallel, enabling whole-genome resequencing of populations at modest cost. It underpins modern population genomics but produces reads of only 150–300 bp, complicating assembly of repeats and structural variants. Cross-references: Population Genomics, Read Mapping.

**Long-read sequencing.** Pacific Biosciences (HiFi) and Oxford Nanopore platforms produce reads of 10 kb–1 Mb, resolving repeats, structural variants, and full-length transcripts. Higher per-base error (Nanopore ~1–5%) requires polishing or HiFi chemistry; cost per base remains higher than short-read for bulk surveys. Cross-references: Genome Assembly, Structural Variation.

**RNA sequencing (RNA-seq).** Sequencing reverse-transcribed mRNA quantifies gene expression and detects alternative splicing and novel transcripts. Standard pipelines use alignment or pseudoalignment (Salmon, kallisto). Assumes library complexity and adequate replication; confounded by batch effects, GC bias, and differences in transcript length. Cross-references: Transcriptomics, Differential Expression.

**ChIP-seq.** Chromatin immunoprecipitation followed by sequencing maps transcription-factor binding sites or histone modifications genome-wide. Requires a specific, validated antibody; peak calling depends on input controls and sequencing depth. Used to link regulatory evolution to binding-site divergence. Cross-references: Regulatory Evolution, Epigenomics.

**ATAC-seq.** Assay for Transposase-Accessible Chromatin maps open chromatin regions using a hyperactive transposase. It requires far fewer cells than ChIP-seq and no antibody, making it ideal for rare tissues; peaks indicate regulatory accessibility rather than specific factors. Cross-references: Regulatory Evolution, Chromatin Accessibility.

**Bisulfite sequencing.** Treatment with bisulfite converts unmethylated cytosines to uracil, allowing single-base resolution mapping of DNA methylation (CpG islands, gene bodies). Requires high coverage to distinguish methylation from conversion errors; cannot distinguish 5mC from 5hmC without additional chemistry. Cross-references: Epigenetics, DNA Methylation.

**Single-cell sequencing.** Droplet-based or plate-based methods sequence transcriptomes or genomes from individual cells, revealing cell-type heterogeneity and developmental trajectories. High cost per cell and dropout (missed transcripts) limit sensitivity; doublets and ambient RNA contamination require careful QC. Cross-references: Single-Cell Transcriptomics, Cell Atlases.

**Ancient DNA (aDNA) sequencing.** Specialized clean-room extraction and sequencing of degraded DNA from fossils, museum specimens, and sediments. Damage patterns (C→T deamination at fragment ends) authenticate ancient origin; contamination and low endogenous content are major limitations. Cross-references: Paleogenomics, Authentication.

**Metagenomic sequencing.** Shotgun sequencing of environmental DNA characterizes whole microbial communities without culturing. It enables discovery of novel lineages and functional potential but is biased by extraction efficiency, reference database completeness, and relative abundance estimation. Cross-references: Microbiome, Environmental DNA.

**Targeted capture / RAD-seq.** Hybridization-based enrichment (e.g., exome capture, ultra-conserved elements) or restriction-site-associated DNA sequencing reduces genome complexity for population surveys. Capture requires prior sequence knowledge; RAD-seq depends on restriction-site conservation across taxa. Cross-references: Population Genomics, Reduced-Representation Sequencing.

**Droplet digital PCR (ddPCR).** Absolute quantification of allele frequencies or copy number by partitioning a sample into thousands of droplets. Highly sensitive for rare variants and copy-number variation; limited throughput and requires prior knowledge of targets. Cross-references: Copy-Number Variation, Rare Variant Detection.

**Genome assembly.** Reconstructing chromosomes from reads using overlap-layout-consensus (long reads) or de Bruijn graphs (short reads). Hybrid and HiFi+Hi-C scaffolding now produce near-chromosome-quality assemblies; repeats and heterozygosity remain challenging. Cross-references: Genome Assembly Algorithms, Hi-C Scaffolding.

**Genome annotation.** Identifying genes, regulatory elements, and repeats via ab initio prediction, transcript evidence, and homology. Annotation quality varies widely; incompletely annotated genomes bias evolutionary analyses. Cross-references: Gene Prediction, Functional Annotation.

**Pangenome construction.** Representing genomic diversity as a graph of all haplotypes rather than a single linear reference. Essential for highly polymorphic species (e.g., *Drosophila*, wheat); mapping to linear references misses structural and presence/absence variation. Cross-references: Structural Variation, Graph Genomes.

## 2. Phylogenetic Methods

**Maximum parsimony.** Infers the tree requiring the fewest evolutionary changes. Intuitive and parameter-free but statistically inconsistent under certain conditions (long-branch attraction) and cannot model rate variation. Best for closely related taxa with limited homoplasy. Cross-references: Maximum Likelihood, Long-Branch Attraction.

**Maximum likelihood (ML).** Finds the tree and branch lengths maximizing the probability of the observed sequence data under an explicit model of evolution. Consistent and widely used (RAxML, IQ-TREE); requires choosing a substitution model and is computationally intensive. Cross-references: Substitution Models, RAxML, IQ-TREE.

**Bayesian phylogenetics.** Uses Markov chain Monte Carlo to sample trees and parameters in proportion to their posterior probability, integrating over uncertainty. BEAST2 and MrBayes provide divergence times and ancestral states; requires priors and convergence diagnostics. Cross-references: BEAST2, MrBayes, Posterior Probability.

**Distance methods.** Neighbor-joining and UPGMA construct trees from pairwise genetic distances. Fast but discard much sequence information; NJ is consistent for additive distances but sensitive to model misspecification. Cross-references: Genetic Distance, Neighbor-Joining.

**Bootstrapping.** Resampling alignment columns with replacement to generate pseudoreplicate datasets; the proportion of trees recovering a clade estimates its support. Values ≥70% are conventionally strong; bootstrap does not measure accuracy directly. Cross-references: Branch Support, Phylogenetic Confidence.

**Model selection.** Choosing a nucleotide/amino-acid substitution model (e.g., GTR+Γ+I) via likelihood-ratio tests, AIC/BIC, or tools like ModelFinder/jModelTest. Model misspecification biases branch lengths and topology; partitioning by gene or codon position is often necessary. Cross-references: Substitution Models, Partitioning.

**Molecular clock dating.** Assuming substitution rates are approximately constant, divergence times are estimated by combining sequence divergence with fossil or biogeographic calibrations. Strict clocks are unrealistic; relaxed-clock models (uncorrelated lognormal, random local clock) accommodate rate variation. Cross-references: Relaxed Clock, Fossil Calibration.

**Fossil calibration.** Anchoring molecular clocks to minimum or maximum age constraints from fossils — typically implemented as prior distributions on node ages. Soft bounds are preferred over hard bounds because fossil ages are uncertain. Cross-references: Molecular Clock, Node Dating.

**Concatenation vs. coalescent methods.** Concatenating gene alignments assumes all genes share the same tree; coalescent-aware methods (ASTRAL, *BEAST, StarBEAST) model incomplete lineage sorting and gene-tree discordance, which is common in rapid radiations. Cross-references: Incomplete Lineage Sorting, ASTRAL.

**Horizontal gene transfer detection.** Identifying HGT via anomalous phylogenies (gene tree ≠ species tree), GC-content anomalies, or phylogenetic networks. Critical for prokaryotes and endosymbionts; false positives arise from incomplete lineage sorting and long-branch attraction. Cross-references: Horizontal Gene Transfer, Phylogenetic Networks.

**Phylogenetic networks.** Reticulate methods (Neighbor-Net, SplitsTree) represent conflicting signals from hybridization, HGT, or recombination — essential when bifurcating trees are insufficient, especially in plants and microbes. Cross-references: Hybridization, Reticulate Evolution.

**Divergence time estimation.** Bayesian relaxed-clock methods jointly estimate topology and times, but results are sensitive to calibration density and prior choice; cross-validation against independent fossils is recommended. Cross-references: Molecular Clock, Fossil Calibration.

## 3. Population Genetics and Selection Scans

**Allele frequency spectrum statistics.** Tajima's D, Fay & Wu's H, and related statistics summarize the distribution of allele frequencies to detect departures from neutrality — negative D suggests selection or demographic expansion; positive D suggests balancing selection or contraction. Assumes panmixia and correct demographic null; sensitive to population structure. Cross-references: Neutral Theory, Demography.

**Fst outlier scans.** Comparing genetic differentiation (Fst) across many loci identifies candidates under divergent selection between populations. High-Fst outliers may also reflect drift, reduced gene flow, or linked selection; genome-wide significance thresholds are essential. Cross-references: Local Adaptation, Population Structure.

**Hudson–Kreitman–Aguadé (HKA) test.** Compares polymorphism and divergence at a candidate locus versus neutral reference loci to test for selection. Powerful for detecting directional or balancing selection but requires multiple unlinked neutral loci and assumes no demography effects. Cross-references: Selection Tests, Neutral Theory.

**McDonald–Kreitman test (MK test).** Compares ratios of nonsynonymous/synonymous polymorphism within species to divergence between species; an excess of nonsynonymous divergence indicates adaptive evolution. Assumes synonymous sites are neutral proxies and ignores demography; can be applied genome-wide as the Fraction of Adaptive Substitutions (Fay, Wyckoff & Wu). Cross-references: Adaptive Substitution, dN/dS.

**Extended haplotype homozygosity (EHH).** Measures how far homozygosity extends around a focal allele; long EHH indicates recent positive selection or low recombination. Integrated EHH (iHS) compares within-population EHH to the genome-wide distribution for outlier detection. Cross-references: Selective Sweeps, Recombination.

**Cross-population EHH (XP-EHH).** Compares EHH between two populations to detect alleles that swept to high frequency in one but not the other — useful for detecting local adaptation and population-specific selection. Cross-references: Local Adaptation, EHH.

**nSL (number of Segregating sites by Length).** A robust haplotype-based sweep statistic that normalizes for local recombination and mutation rates, reducing false positives from demography compared to iHS. Cross-references: Selective Sweeps, Haplotype Statistics.

**SweepFinder / OmegaPlus.** Likelihood-based scans that fit allele-frequency spectra to detect hard and soft sweeps genome-wide. More powerful than single-locus statistics but requires accurate demographic models; soft sweeps and background selection complicate interpretation. Cross-references: Selective Sweeps, Site Frequency Spectrum.

**dN/dS (Ka/Ks) analysis.** The ratio of nonsynonymous to synonymous substitution rates tests for selection on protein-coding genes; dN/dS > 1 suggests positive selection, < 1 purifying selection, = 1 neutrality. Requires sufficient divergence and alignment quality; saturated synonymous sites and recombination bias estimates. Cross-references: Codon Models, Molecular Evolution.

**PSMC / MSMC.** Pairwise Sequentially Markovian Coalescent and Multiple Sequentially Markovian Coalescent infer historical effective population size trajectories from a single diploid genome (or multiple haplotypes), revealing bottlenecks and expansions. Limited to deep time (>10 kya) and assumes panmixia; MSMC2 extends resolution with more samples. Cross-references: Demographic History, Effective Population Size.

**∂a∂i / moments.** Forward-in-time diffusion approximations that fit demographic models to the site frequency spectrum by maximum likelihood. Flexible for complex models (bottlenecks, migration, growth) but requires choosing among nested models and assumes no selection. Cross-references: Demographic Inference, Site Frequency Spectrum.

**Approximate Bayesian Computation (ABC).** Simulation-based inference that accepts parameter sets producing summary statistics close to observed data, bypassing intractable likelihoods. Flexible for complex models but computationally expensive and sensitive to choice of summary statistics. Cross-references: Simulation-Based Inference, Demography.

**Runs of homozygosity (ROH).** Consecutive homozygous segments reveal recent inbreeding, identity-by-descent, and selection sweeps. Long ROH indicate recent consanguinity; short ROH reflect ancient relatedness or selective sweeps. Requires phased or high-density unphased data. Cross-references: Inbreeding, Identity by Descent.

**Identity by descent (IBD).** Shared chromosomal segments inherited from a common ancestor without recombination; IBD mapping locates trait loci and detects recent relatedness. Detecting IBD requires dense markers and accurate phasing; distant IBD is hard to distinguish from LD. Cross-references: IBD Mapping, Relatedness.

**f-statistics (f3, f4).** Patterson's f3 and f4 statistics test for admixture and phylogenetic relationships using allele-frequency correlations. f3 detects admixture; f4 tests tree topology and introgression. Requires unadmixed outgroups and assumes no ancestral structure; powerful but sensitive to sample choice. Cross-references: Admixture Testing, Introgression.

**D-statistics (ABBA-BABA).** The 4-taxon test counts discordant site patterns to detect gene flow between two lineages. Significant departure from 0.5 indicates introgression; requires a suitable outgroup and assumes no ancestral population structure. Cross-references: Introgression, Archaic Admixture.

**TreeMix.** Fits a maximum-likelihood tree plus migration edges to genome-wide allele frequencies, visualizing population splits and gene flow. Assumes a tree-like backbone with limited migration; can miss ancient or complex admixture. Cross-references: Population Graphs, Admixture.

**Admixture / STRUCTURE.** Model-based clustering assigns individuals to K ancestral populations using genotype data. Requires choosing K (via cross-validation or Evanno method); assumes discrete populations and can be confounded by isolation-by-distance. Cross-references: Population Structure, Clustering.

**Principal component analysis (PCA).** Reduces genotype data to orthogonal axes of maximum variance, revealing population structure and selection gradients. Assumes linear relationships; sensitive to sample composition and linkage disequilibrium; does not infer causation. Cross-references: Population Structure, Genotype Data.

**Selection coefficient estimation.** Time-series or cline methods estimate the strength of selection (s) acting on alleles, using allele-frequency change over time or spatial gradients. Requires temporal samples or environmental associations; confounded by drift and demography. Cross-references: Selection Gradient, Temporal Sampling.

**Environmental association analysis (EAA).** Correlating allele frequencies with environmental variables (temperature, precipitation) identifies candidate loci for local adaptation. Requires controlling for population structure and isolation-by-distance; associations may reflect drift rather than selection. Cross-references: Landscape Genomics, Local Adaptation.

**Landscape genomics.** Integrates genetic, environmental, and spatial data to identify adaptive loci and predict population vulnerability to climate change. Requires dense sampling and accurate environmental layers; correlative, not causal — experimental validation is needed. Cross-references: Local Adaptation, Climate Change.

**Genome-wide association studies (GWAS) in wild populations.** Association mapping between SNPs and phenotypes in natural populations identifies candidate loci for adaptive traits. Requires large sample sizes and controlling for relatedness and structure; LD decay and polygenic architecture complicate interpretation. Cross-references: Association Mapping, Adaptive Traits.

## 4. Comparative and Morphological Methods

**Phylogenetic generalized least squares (PGLS).** Regression that accounts for phylogenetic non-independence of species data by modeling trait covariance under a specified evolutionary model (Brownian motion, Ornstein–Uhlenbeck). Essential for comparative analyses; results depend on tree accuracy and model choice. Cross-references: Comparative Methods, Phylogenetic Signal.

**Phylogenetic independent contrasts.** Felsenstein's method transforms species data into contrasts between nodes, removing phylogenetic covariance before regression. Requires a known tree and assumes Brownian-motion trait evolution; sensitive to tree error and branch-length estimates. Cross-references: PGLS, Phylogenetic Signal.

**Pagel's lambda.** Estimates phylogenetic signal by scaling the off-diagonal elements of the phylogenetic covariance matrix; λ = 1 indicates traits evolve as expected under Brownian motion, λ = 0 indicates no phylogenetic signal. Requires a well-resolved tree and sufficient species sampling. Cross-references: Phylogenetic Signal, Trait Evolution.

**Blomberg's K.** Measures phylogenetic signal as the ratio of observed to expected trait variance under Brownian motion; K < 1 suggests less signal than expected (e.g., stabilizing selection), K > 1 suggests more (e.g., rapid divergence). Sensitive to tree shape and tip sampling. Cross-references: Phylogenetic Signal, Comparative Methods.

**Ancestral state reconstruction.** Infers the trait values of ancestral nodes using maximum likelihood or Bayesian methods under an evolutionary model. Results are sensitive to model choice (e.g., Mk model for discrete traits) and uncertain for deep nodes; should be presented with confidence intervals. Cross-references: Ancestral Traits, Comparative Methods.

**Diversification rate analysis.** Birth-death models (BiSSE, MuSSE, RPANDA) test whether speciation or extinction rates correlate with traits or environments. Requires a time-calibrated phylogeny and assumes rate homogeneity within regimes; incomplete sampling biases estimates. Cross-references: Diversification, Birth-Death Models.

**Geometric morphometrics.** Quantifies shape using landmark coordinates, removing size and position via Procrustes superimposition, then analyzing shape variation in tangent space. Requires homologous landmarks; semilandmarks extend to curves/outlines but introduce sliding-point ambiguity. Cross-references: Shape Analysis, Landmarks.

**Thin-plate spline deformation.** Visualizes shape differences as smooth deformations of a reference configuration, mapping landmark displacements to biological interpretations. Useful for communication but does not itself test hypotheses — statistical tests require Procrustes ANOVA or PGLS on Procrustes coordinates. Cross-references: Geometric Morphometrics, Shape Visualization.

**Elliptic Fourier descriptors.** Represents outlines as sums of elliptical harmonics, capturing shape without discrete landmarks. Useful for complex shapes (leaves, shells) but requires consistent starting points and orientation; sensitive to noise and resolution. Cross-references: Outline Analysis, Shape Descriptors.

**Stable isotope analysis.** Measures δ¹³C, δ¹⁵N, δ¹⁸O, ⁸⁷Sr/⁸⁶Sr in tissues (bone, tooth enamel, feathers, otoliths) to infer diet, trophic level, migration, and climate. Requires baseline isoscapes and knowledge of tissue turnover; isotopic niche space can overlap between species. Cross-references: Isotope Ecology, Paleodiet.

**Dental microwear texture analysis.** High-resolution confocal microscopy of tooth surfaces reveals microscopic wear patterns from diet — pits and scratches indicate hard vs. tough foods. Requires pristine specimens and standardized imaging; wear is cumulative and cannot resolve short-term diet. Cross-references: Dental Microwear, Paleodiet.

**CT scanning / virtual paleontology.** Computed tomography reveals internal structures (endocasts, inner ears, trabecular bone) non-destructively, enabling study of inaccessible anatomy. Resolution limits detection of soft tissues; segmentation is labor-intensive and subjective. Cross-references: Virtual Anatomy, Endocasts.

**Finite element analysis (FEA).** Models biomechanical performance (stress, strain, bite force) of fossil structures under load, testing functional hypotheses. Requires accurate material properties and boundary conditions; results are model-dependent and should be validated against extant analogs. Cross-references: Biomechanics, Functional Morphology.

**Ecomorphological analysis.** Correlating morphology with ecology (beak shape vs. diet, limb proportions vs. locomotion) tests adaptive hypotheses. Requires measuring both axes accurately and controlling for phylogeny; correlation does not prove adaptation without experimental evidence. Cross-references: Adaptive Radiation, Functional Traits.

## 5. Geochronology, Taphonomy, and Field Methods

**Uranium–lead dating.** U-Pb dating of zircons provides high-precision absolute ages for volcanic rocks bracketing fossils, with precision of ~0.1% for Phanerozoic samples. Requires uranium-rich minerals and closed-system behavior; lead loss and recrystallization can bias ages. Cross-references: Geochronology, Zircon Dating.

**Potassium–argon / argon–argon dating.** K-Ar and ⁴⁰Ar/³⁹Ar dating of volcanic minerals (sanidine, biotite) provides absolute ages for tephra layers. Ar-Ar is more precise and allows incremental heating; both require potassium-bearing minerals and assume no argon loss or excess. Cross-references: Tephrochronology, Volcanic Ash Dating.

**Radiocarbon dating.** ¹⁴C dating of organic material provides ages up to ~50,000 years with calibration curves correcting for atmospheric variation. Requires intact collagen or carbonate; contamination and reservoir effects (marine, freshwater) can cause significant errors. Cross-references: Holocene Dating, Calibration Curves.

**Optically stimulated luminescence (OSL).** Measures trapped electrons in quartz or feldspar to date sediment deposition, extending chronology beyond radiocarbon range in appropriate settings. Requires complete bleaching before burial; partial bleaching and anomalous fading can cause overestimation. Cross-references: Sediment Dating, Quaternary Geochronology.

**Cosmogenic nuclide dating.** Measures accumulation of cosmogenic isotopes (¹⁰Be, ²⁶Al, ³⁶Cl) in exposed surfaces to date landforms and eroded surfaces. Requires known production rates and shielding assumptions; complex for buried or reworked surfaces. Cross-references: Surface Exposure Dating, Geomorphology.

**Amino acid racemization.** Measures the ratio of D- to L-amino acids in proteins to estimate age, useful for correlating marine sediments beyond radiocarbon range. Requires known temperature history and species-specific calibration; contamination and leaching bias results. Cross-references: Amino Acid Dating, Marine Sediments.

**Magnetostratigraphy.** Correlating magnetic polarity reversals recorded in rocks with the geomagnetic polarity timescale provides relative ages independent of radiometric methods. Requires unremagnetized sediment and continuous deposition; hiatuses and remagnetization complicate interpretation. Cross-references: Geomagnetic Reversals, Stratigraphy.

**Taphonomic analysis.** Systematic study of preservation processes — transport, abrasion, fragmentation, mineralization — to reconstruct original community composition and identify biases. Essential for interpreting fossil assemblages; requires comparing with modern analogs and experimental decay studies. Cross-references: Taphonomy, Preservation Bias.

**Excavation and grid methods.** Systematic spatial excavation with recorded provenience (3D coordinates, stratigraphic context) enables spatial analysis of fossil distributions and behavioral reconstruction. Requires careful documentation and sieving; recovery bias depends on mesh size and excavator experience. Cross-references: Field Paleontology, Spatial Analysis.

**Camera trapping.** Motion-triggered cameras provide non-invasive presence/absence and abundance data for elusive species. Requires sufficient trap density and duration; biased toward trails and clearings, undercounts arboreal or wide-ranging species. Cross-references: Wildlife Monitoring, Occupancy Modeling.

**Radio/GPS telemetry.** Tracking individuals via radio collars or GPS tags reveals movement, habitat use, and survival. Requires capture and handling (which may alter behavior); battery life limits deployment duration; provides individual but not population-level data. Cross-references: Movement Ecology, Home Range.

**Mark-recapture.** Tagging and recapturing individuals estimates population size and survival via Lincoln–Petersen or Jolly–Seber models. Assumes closed populations or models for immigration/emigration; tag loss and trap-shyness bias estimates. Cross-references: Population Estimation, Demography.

**Citizen science monitoring.** Structured observation by volunteers (e.g., eBird, iNaturalist, Breeding Bird Survey) generates large-scale presence/absence and phenology data. Requires data validation and controlling for observer effort; spatial bias toward populated areas. Cross-references: Community Science, Monitoring Programs.

## 6. Experimental Evolution and Laboratory Methods

**Serial transfer experiments.** Propagating microbial populations through bottlenecks and regrowth (Lenski LTEE protocol) allows observation of evolutionary change over tens of thousands of generations. Requires controlled environments and frozen samples for replay; bottleneck size affects drift and selection efficiency. Cross-references: Lenski LTEE, Experimental Evolution.

**Chemostat / turbidostat.** Continuous-culture devices maintain constant population density (turbidostat) or constant nutrient supply (chemostat), imposing defined selection pressures. Chemostats select for growth rate at low substrate; turbidostats maintain density and select for yield. Requires sterile operation and precise flow control. Cross-references: Continuous Culture, Selection Experiments.

**Mutation accumulation (MA) lines.** Propagating lines through repeated single-individual bottlenecks minimizes selection, allowing accumulation of nearly neutral mutations to estimate mutation rates and fitness effects. Requires many generations and is slow; selection is minimized but not eliminated. Cross-references: Mutation Rate, Nearly Neutral Theory.

**Mutation rate assays.** Direct measurement of mutation rates using fluctuation tests (Luria–Delbrück), mutation–selection balance, or whole-genome sequencing of MA lines. Fluctuation tests estimate rates to specific targets; WGS provides genome-wide rates but requires distinguishing mutations from sequencing errors. Cross-references: Mutation Rate, Fluctuation Test.

**Mass selection experiments.** Artificial selection on a quantitative trait by choosing parents with extreme phenotypes, measuring response over generations. Validates breeder's equation and estimates heritability; requires large populations and controlled environments. Cross-references: Artificial Selection, Breeder's Equation.

**Common garden experiments.** Growing individuals from different populations in a shared environment separates genetic from plastic responses to environment. Requires reciprocal sampling and controls for maternal effects; cannot capture all field conditions. Cross-references: Phenotypic Plasticity, Local Adaptation.

**Reciprocal transplants.** Moving individuals between environments tests for local adaptation by measuring fitness of local vs. foreign genotypes. Requires careful controls and sufficient replication; ethical and logistical constraints limit use for protected species. Cross-references: Local Adaptation, Transplant Experiments.

**Mesocosms and enclosure experiments.** Semi-natural experimental systems (outdoor enclosures, artificial ponds) allow manipulation of community composition and environmental conditions while retaining ecological complexity. Require adequate replication and realistic conditions; results may not extrapolate to natural systems. Cross-references: Community Ecology, Experimental Manipulation.

**Evolutionary rescue protocols.** Exposing populations to novel stressors and tracking extinction vs. adaptation tests whether rapid evolution can prevent extinction. Requires defined stress levels and replicate populations; results depend on initial genetic variation and stress severity. Cross-references: Evolutionary Rescue, Contemporary Evolution.

**Experimental hybridization.** Crossing divergent populations or species in controlled settings tests reproductive isolation, hybrid fitness, and the genetics of incompatibility. Requires viable hybrids and controlled conditions; artificial conditions may not reflect natural hybridization. Cross-references: Hybridization, Reproductive Isolation.

**Quantitative genetics designs.** Diallel crosses, half-sib/full-sib designs, and parent–offspring regressions estimate additive, dominance, and epistatic variance components. Require controlled pedigrees and large sample sizes; estimates assume random mating and no genotype–environment correlation. Cross-references: Quantitative Genetics, Heritability.

**QTL mapping.** Linkage or association mapping identifies genomic regions associated with quantitative trait variation using crosses or wild populations. Requires dense markers and large samples; QTL confidence intervals are broad and epistasis complicates interpretation. Cross-references: GWAS, Quantitative Trait Loci.

## 7. Bioinformatics, Simulation, and Computational Methods

**Multiple sequence alignment.** Aligning homologous sequences (MAFFT, Clustal Omega, MUSCLE) is the prerequisite for phylogenetic and population-genetic analyses. Alignment errors propagate to downstream inferences; ambiguous regions and gaps require masking or exclusion. Cross-references: Sequence Alignment, Alignment Uncertainty.

**Phylogenetic software suites.** RAxML/RAxML-NG and IQ-TREE implement fast ML tree search; MrBayes and BEAST2 implement Bayesian inference; each has different strengths in speed, model flexibility, and output. Choice depends on dataset size, model complexity, and whether divergence times are needed. Cross-references: Maximum Likelihood, Bayesian Inference.

**Coalescent simulations (msprime).** Fast coalescent simulators generate genealogies and site-frequency spectra under complex demographic models, enabling null distributions for selection tests and method validation. Assumes no selection or linkage complications; recombination and gene conversion must be modeled explicitly. Cross-references: Coalescent Theory, Demographic Simulation.

**Forward simulations (SLiM, SFS_CODE, discoal).** Forward-in-time individual-based simulators model selection, recombination, mutation, and demography explicitly, capturing processes coalescent methods cannot. Computationally expensive for large genomes; requires specifying all parameters and assumptions. Cross-references: Forward Simulation, SLiM.

**SweepFinder2 / selscan.** Implement likelihood-based and haplotype-based sweep detection across genomes. Require phased data and accurate demographic nulls; power varies with sweep age, strength, and recombination rate. Cross-references: Selective Sweeps, Haplotype Statistics.

**Introgression detection pipelines.** D-statistics (ADMIXTOOLS, Dsuite), TreeMix, and hidden Markov models (hmmix, IBDmix) identify archaic or recent gene flow. Require appropriate outgroups and phased data; ancient structure and multiple introgression events complicate interpretation. Cross-references: Introgression, Archaic Admixture.

**Ancient DNA authentication.** Damage patterns (C→T at 5′ ends, G→A at 3′ ends), fragment length distributions, and deamination profiles authenticate ancient origin; contamination screens and mitochondrial capture verify specimen identity. Requires specialized clean-room protocols and computational tools (mapDamage, ANGSD). Cross-references: aDNA, Authentication.

**Gene tree–species tree reconciliation.** Reconciling discordant gene trees with the species tree identifies duplication, loss, and incomplete lineage sorting events. Requires accurate gene trees and species tree; deep coalescence and HGT create ambiguity. Cross-references: Phylogenomics, Incomplete Lineage Sorting.

**Orthology detection.** Identifying genes descended from a common ancestral gene via reciprocal best hits, phylogenetic trees, or graph-based methods (OrthoFinder, OMA). Essential for comparative genomics; paralogs and rapid evolution cause false assignments. Cross-references: Comparative Genomics, Gene Families.

**Protein structure prediction.** AlphaFold and related methods predict 3D protein structures from sequence, enabling functional inference for uncharacterized proteins. Requires homologous templates or deep learning; intrinsically disordered regions and membrane proteins remain challenging. Cross-references: Structural Biology, Protein Function.

**Machine learning for phenotype prediction.** Genomic prediction (GBLUP, BayesA/B) and deep learning predict phenotypes from genotypes for breeding and conservation. Requires large training datasets and assumes marker–trait associations are stable; may not extrapolate across environments. Cross-references: Genomic Selection, Prediction.

**Network analysis of gene interactions.** Weighted gene co-expression network analysis (WGCNA) and protein–protein interaction networks identify modules of co-regulated or physically interacting genes. Requires sufficient sample size and appropriate correlation thresholds; network topology is sensitive to parameter choices. Cross-references: Gene Networks, Systems Biology.

## 8. Paleogenomics and Ancient DNA Methods

**aDNA extraction protocols.** Specialized protocols in clean-room facilities minimize contamination: UV-irradiated reagents, dedicated instruments, protective clothing, and extraction blanks. Bone powder, dentine, or sediment are preferred; preservation depends on temperature, humidity, and time. Cross-references: Ancient DNA, Contamination Control.

**Damage pattern authentication.** Post-mortem cytosine deamination produces characteristic C→T transitions at fragment ends, allowing computational authentication of ancient origin. Requires sufficient coverage to detect patterns; modern contamination can mimic damage. Cross-references: aDNA Authentication, Deamination.

**Contamination screening.** Comparing endogenous DNA to modern human or microbial references identifies contamination; mitochondrial capture and X-chromosome heterozygosity in males provide additional checks. Requires reference databases and sufficient coverage; low-contamination samples are rare. Cross-references: aDNA, Contamination.

**Capture enrichment for aDNA.** Hybridization-based enrichment (e.g., MYbaits, Twist) targets specific loci (mitochondrial genome, nuclear SNPs, ultraconserved elements) from complex mixtures. Requires prior sequence knowledge; off-target capture and allelic dropout bias results. Cross-references: Targeted Sequencing, aDNA Enrichment.

**Direct radiocarbon dating of specimens.** AMS ¹⁴C dating of bone collagen or tooth enamel provides the specimen's actual age rather than stratigraphic context. Requires sufficient collagen preservation; contamination and reservoir effects can cause errors. Cross-references: Radiocarbon Dating, Specimen Chronology.

**Paleoproteomics.** Mass spectrometry of ancient proteins (collagen, enamel, dental calculus) extends biomolecular analysis beyond DNA preservation limits. Requires reference databases and careful deamidation assessment; protein survival is more common than DNA but resolution is lower. Cross-references: Paleoproteomics, Ancient Proteins.

**Serial sampling / temporal transects.** Sampling specimens across time (ancient, historical, modern) tracks evolutionary change directly — e.g., horse size decline, pathogen evolution. Requires dated specimens and consistent sampling; taphonomic and collection biases complicate interpretation. Cross-references: Temporal Sampling, Evolutionary Change.

**Phylogenetic placement of ancient samples.** Adding ancient genomes to modern phylogenies tests relationships and dates divergence. Requires sufficient coverage and appropriate models; damage and contamination can distort placement. Cross-references: Paleogenomics, Phylogenetics.

## 9. Ecological, Behavioral, and Field Methods

**Behavioral observation and focal sampling.** Systematic recording of individual behavior (focal animal, scan, ad libitum) quantifies activity budgets, social interactions, and reproductive behavior. Requires habituation and observer training; observer effects and visibility bias limit inference. Cross-references: Ethology, Behavioral Ecology.

**Selection gradient estimation.** Measuring the relationship between trait values and relative fitness (via Lande–Arnold regression orPrice equation) estimates directional and correlational selection in natural populations. Requires individual-level fitness data and phenotypic measurements; fitness proxies (survival, fecundity) may not capture lifetime reproductive success. Cross-references: Selection Gradient, Quantitative Genetics.

**Experimental manipulation in the field.** Manipulating predators, resources, competitors, or mates (e.g., predator exclusion, resource supplementation, mate choice trials) tests causal hypotheses about selection. Requires adequate controls and replication; ethical and logistical constraints limit scope. Cross-references: Field Experiments, Manipulative Studies.

**Environmental gradient studies.** Sampling along environmental gradients (altitude, latitude, pollution) tests for clinal variation and local adaptation. Requires controlling for confounding variables and phylogeographic history; correlation does not prove adaptation. Cross-references: Clinal Variation, Local Adaptation.

**Enclosure and semi-natural experiments.** Large outdoor enclosures or fenced plots allow manipulation of community composition, predators, and resources while retaining some ecological realism. Require adequate replication and realistic conditions; results may not extrapolate to wild populations. Cross-references: Mesocosms, Field Experiments.

**Acoustic monitoring.** Passive acoustic recording detects vocalizing species (birds, bats, cetaceans) for presence/absence and abundance estimation. Requires species-specific call recognition and control for ambient noise; non-vocal species are missed. Cross-references: Bioacoustics, Wildlife Monitoring.

**eDNA sampling.** Extracting DNA from environmental samples (water, soil, air) detects species presence without direct observation. Requires species-specific primers or metagenomic sequencing; detection does not indicate abundance or viability. Cross-references: Environmental DNA, Metabarcoding.

## 10. Synthesis and Best Practices

**Method selection framework.** Choosing among methods requires matching the question to the method's assumptions and resolution: phylogenetics for relationships, population genomics for selection and demography, experimental evolution for mechanism, paleogenomics for temporal depth. No single method is sufficient; convergent evidence across methods is strongest. Cross-references: Integrative Biology, Evidence Synthesis.

**Replication and pseudoreplication.** True replication requires independent experimental units; pseudoreplication (treating subsamples as independent) inflates significance. Applies to field experiments, sequencing batches, and phylogenetic analyses; mixed-effects models and hierarchical designs address it. Cross-references: Experimental Design, Statistical Rigor.

**Model misspecification.** All methods assume models (substitution, demographic, trait-evolution); misspecification biases results. Sensitivity analyses, model averaging, and simulation-based validation are essential. Cross-references: Model Selection, Robustness.

**Reference genome bias.** Mapping to a single reference misses structural variation and biases diversity estimates in highly polymorphic species. Pangenome graphs and de novo assembly mitigate this. Cross-references: Pangenome, Reference Bias.

**Demographic confounding.** Most selection tests assume neutral demography; bottlenecks, expansions, and structure create false positives. Explicit demographic models (∂a∂i, fastsimcoal) or matched null simulations are required. Cross-references: Demographic Inference, Selection Tests.

**Contamination and authentication.** Ancient DNA, museum specimens, and low-biomass samples risk contamination; authentication via damage patterns, blanks, and independent replication is mandatory. Cross-references: aDNA Authentication, Quality Control.

**Data provenance and reproducibility.** Archiving raw data, code, and metadata (e.g., NCBI SRA, GitHub, protocols.io) enables verification and reuse. FAIR principles (Findable, Accessible, Interoperable, Reusable) guide best practices. Cross-references: Reproducibility, Data Management.

**Integration across scales.** Linking molecular, organismal, population, and ecosystem levels requires methods that operate at each scale and explicit models connecting them — e.g., genotype–phenotype maps, fitness landscapes, and eco-evolutionary dynamics. Cross-references: Integrative Biology, Eco-Evolutionary Dynamics.
