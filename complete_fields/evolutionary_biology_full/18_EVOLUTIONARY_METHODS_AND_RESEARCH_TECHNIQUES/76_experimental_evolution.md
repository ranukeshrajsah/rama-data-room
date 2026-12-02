---
domain_id: EV-XVII-076
title: Experimental Evolution
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-methb
keywords: [experimental evolution, LTEE, serial transfer, chemostat, long-term evolution, artificial selection, adaptation, parallel evolution, replication, model organisms]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/18_EVOLUTIONARY_METHODS_AND_RESEARCH_TECHNIQUES/76_experimental_evolution.md
document_type: document
last_reviewed: 2026-11-25
---

# Experimental Evolution

## Abstract

Experimental evolution — the deliberate propagation of populations under controlled conditions for hundreds to tens of thousands of generations — has transformed evolutionary biology from a predominantly comparative science into one in which evolutionary processes can be observed, manipulated, and predicted. Since Dallinger's nineteenth-century culture experiments and the classic work of the Muller laboratory, the field has matured into a discipline with standardized protocols, real-time genomic tracking, and flagship experiments such as the E. coli long-term evolution experiment (LTEE), which has now run for over 75,000 generations. This chapter surveys the foundations, major laboratory systems (microbial serial transfer and chemostat cultures, phage and yeast systems, Drosophila, and mouse experimental evolution), the design principles of long-term experiments, the logic of adaptation assays, and the methodological challenges of replication, frozen archives, and the systematic biases that arise from relying on a small set of model organisms. We conclude that experimental evolution is most powerful when treated as a controlled test of explicit theory, with pre-registered predictions and phenotypic and genotypic measurements of adequate temporal resolution.

## Keywords
Experimental evolution; LTEE; serial transfer; chemostat; adaptation; parallel evolution; replication; E. coli; model systems

## 1. Foundations

### 1.1 Historical development

The intellectual roots of experimental evolution lie in nineteenth-century attempts to observe selection directly. William Dallinger's six-year (1886–1892) cultivation of *Bacillus* at elevated temperatures, increasing the thermal optimum of the culture from ~20°C to ~70°C, is the first documented case of experimentally evolved adaptation (Dallinger 1887). In the twentieth century, experimental evolution matured through microbial genetics: Thomas Hunt Morgan's and Hermann Muller's work with Drosophila (Muller 1927, 1932), Elmer Speese Butts's early *Drosophila* selection experiments, and the bacterial genetics of Luria and Delbrück (1943) established the framework. John Cairns's (1988) controversial claim of adaptive mutation in stationary-phase *E. coli* stimulated rigorous debate — subsequently resolved through fluctuation tests and sequencing — illustrating how experimental evolution can arbitrate between competing evolutionary theories.

### 1.2 The central logic

The methodology rests on a simple equation: if a population is propagated under controlled conditions for enough generations, then measurable phenotypic and genetic change is expected. The inferential power comes from control: identical starting populations (replicates) experience either identical or deliberately varied environments; time is measured in generations, not geological epochs; and — uniquely in evolutionary biology — the ancestor remains available for re-immersion into the environment, enabling direct assays of adaptation. The key epistemic move is that adaptation is demonstrated by *increased fitness relative to the ancestor* in the experimental environment, not merely by change itself (Lenski, Rose, and Simpson 1991).

### 1.3 The nature of laboratory adaptation

A subtle but crucial point is what laboratory adaptation actually measures. When a population evolves in a chemostat or serial-transfer regime, it adapts to the *specific* selective environment — the nutrient limitation, the transfer schedule, the temperature, the medium composition — not to some abstract notion of "fitness." This is why the ancestor comparison must be performed in the *same* environment: fitness is environment-dependent, and a genotype that is fit in one regime may be unfit in another. Laboratory adaptation is thus a measure of local adaptation to a defined niche, and generalizations to natural environments require explicit justification. The LTEE's glucose-limited DM25 medium, for example, selects for efficient glucose uptake and metabolic reprogramming — traits that may not confer advantage in the mammalian gut, the organism's natural habitat.

### 1.4 Classical experimental systems

Before the genomic era, experimental evolution proceeded through phenotypic selection without molecular readouts. Classic systems include: (1) *Drosophila pseudoobscura* inversion polymorphisms studied by Theodosius Dobzhansky in the 1930s–1950s, which demonstrated that natural populations carry substantial genetic variation maintained by selection; (2) the long-term selection lines of A. C. Clarke and colleagues on temperature adaptation in Drosophila, which showed rapid evolution of heat and cold tolerance; (3) the guppy (*Poecilia reticulata*) experiments of David Reznick, which demonstrated predator-mediated selection on life history in semi-natural streams; (4) the three-spined stickleback (*Gasterosteus aculeatus*) experiments of Dolph Schluter and colleagues, which showed rapid evolution of body armor and trophic morphology in replicated ponds; and (5) the cichlid experiments of K. E. Schliewen and colleagues, which attempted to replicate the explosive radiations of African rift lakes in the laboratory. These systems established the conceptual framework — selection, drift, gene flow, and constraint — that modern genomic experimental evolution now quantifies.

## 2. Laboratory Evolution Systems

### 2.1 Microbes: bacteria, phage, and yeast

Microbial systems dominate experimental evolution for three reasons: short generation times (E. coli ~20–40 min in rich medium; yeast ~90–120 min), small genomes amenable to whole-genome sequencing, and the ability to cryopreserve ancestral and intermediate genotypes for retrospective assays. The standard workhorse is *Escherichia coli* — strain B REL606, derived from a human gut isolate — and the flagship long-term experiment is the LTEE, begun by Richard Lenski in 1988 (Lenski 1988; Lenski and Travisano 1994).

### 2.2 The E. coli long-term evolution experiment

Twelve replicate populations of E. coli B were founded from a single ancestral genotype and propagated daily in glucose-limited minimal medium (DM25) for >75,000 generations (>30 years). Key features and findings:

- **Serial transfer regime.** Each population undergoes a daily cycle: 5 µL of culture (~5×10⁶ cells) is diluted into 50 mL fresh medium, grows to ~5×10⁸ cells (≈100-fold, ~6.64 generations per transfer), reaching stationary phase. Populations are frozen at regular intervals (every 500 generations), creating a "frozen fossil record."
- **Fitness gains.** Fitness increased rapidly early (hyperbolic approach to a plateau) and continued to rise slowly over decades, reaching ~70% relative fitness gain by 50,000 generations (Wiser et al. 2013).
- **Citrate utilization.** In one of the twelve populations (Ara-3), a mutant capable of citrate utilization emerged around generation ~31,000 and fully evolved by ~33,000 (Blount et al. 2008, 2012). This required a rare potentiating mutation (a promoter duplication placing the citrate transporter *citT* under control of a different regulatory context) followed by refinement — a landmark demonstration that evolutionary innovation can require specific, contingent mutational sequences.
- **Parallelism and divergence.** Different populations evolved similar phenotypes through different genetic routes; some evolved altered cell size, others reduced mutation rates. Periodic "mutator" lineages arose, accelerating subsequent adaptation.

### 2.3 Other microbial systems

- **Phage:** the λ and ΦX174 systems of Richard Lenski and colleagues (e.g., Wichman et al. 2000) evolved phage on fixed hosts for thousands of generations, tracking real-time molecular evolution of host-parasite interactions.
- **Yeast:** populations of *Saccharomyces cerevisiae* propagated in chemostats or serial transfer (e.g., Goddard et al. 2005) show rapid adaptation to temperature, carbon limitation, and antibiotic stress; whole-genome sequencing has revealed parallel gene amplification events under glucose limitation (Meyer et al. 2012).
- **Bacteriophage-bacteria coevolution:** rotating-host designs (Brockhurst et al. 2003) test the dynamics of antagonistic coevolution, producing fluctuating selection and rapid phenotypic cycling.

### 2.4 Multicellular systems: Drosophila and mice

*Drosophila melanogaster* offers generation times of ~10 days and enormous population sizes; selection experiments (e.g., the laboratory lines of Rose on postponed senescence; Luckinbill et al. 1984) have evolved altered lifespan, desiccation resistance, and courtship behavior. *Drosophila pseudoobscura* populations under temperature selection (e.g., the A. C. Clarke "Drosophila pseudoobscura" experiments) are classic systems for studying thermal adaptation.

Mouse experimental evolution is slower (mouse generation ~3 months) but uniquely valuable for studying complex traits: selection experiments on voluntary wheel-running (Garland et al. 1988) produced replicated lines with 50%+ higher activity levels, altered muscle fiber composition, and correlated changes in behavior and morphology — demonstrating correlated responses to selection in a vertebrate.

## 3. Long-Term Evolution Experiments: Design Principles

### 3.1 The frozen fossil record

A defining feature of modern experimental evolution is the cryogenic archive. Samples of each population are frozen at regular intervals (every 500 generations in the LTEE; more frequently in shorter experiments), creating a temporally resolved set of genotypes that can be revived and assayed alongside the ancestor and current populations. This permits measurement of evolutionary trajectories — not just endpoints — and direct detection of historical contingency: whether a mutation that arose early shapes later evolutionary possibilities (Blount et al. 2018).

### 3.2 Replication and statistical power

Replication is the cardinal methodological problem. Twelve LTEE replicates provide limited power to detect rare events (citrate utilization arose in only one population), and statistical treatment must distinguish *within-experiment* replication (multiple populations) from *within-population* sampling (multiple clones from one population). Randomization of culture positions, blinding of phenotype assays, and pre-registered sampling schedules are increasingly standard. The "parallel evolution" literature (e.g., Good et al. 2017) uses many independent lines to estimate the reproducibility of adaptation.

### 3.3 Generation time and experimental timescale

The timescale of evolutionary inference scales with generations, not years. E. coli (~20 min generation, ~30–50 generations/day in serial transfer) can achieve 10,000 generations in ~6 months; yeast (~90 min) reaches similar numbers more slowly; Drosophila (~10 days) requires years; mice require decades. The "experimental window" — the range of generations achievable in a funded project — is typically 500–10,000 for microbes, 50–200 for insects, and 5–50 for vertebrates. Long-term experiments (decades) are exceptional but uniquely informative for detecting slow processes like the LTEE citrate lineage.

### 3.4 Fitness estimation and selection coefficients

Fitness in experimental evolution is typically measured by competitive assays: the evolved population and its ancestor (or a reference strain) are co-cultured in the selective environment, and the change in their relative frequencies over time estimates their relative fitness. For microbes, this can be done with neutral genetic markers (e.g., different colony colors on indicator plates, or antibiotic-resistance markers that do not affect fitness) or by sequencing-based quantification. For multicellular organisms, fitness may be measured by reproductive output, survival, or a composite index. Selection coefficients (*s*) are estimated from the rate of allele-frequency or genotype-frequency change: *s* ≈ ln(*p*₂/*p*₁)/Δ*t*, where *p* is frequency and Δ*t* is generations. Standard errors are essential; single measurements of fitness gain are nearly meaningless without replication across populations or time points.

### 3.5 Diminishing-returns epistasis and the deceleration of adaptation

A robust empirical pattern across experimental evolution systems is that adaptation decelerates over time: fitness gains are rapid early and slow later. This is explained by diminishing-returns epistasis — the observation that beneficial mutations have smaller effects when they occur on genetic backgrounds that are already well-adapted. The LTEE shows this clearly: fitness gains per 1,000 generations declined from ~20% early to <1% by 50,000 generations. The pattern has been documented in yeast (Wiser et al. 2013), Drosophila, and other systems. Understanding diminishing returns is crucial for predicting long-term evolutionary trajectories and for testing models of epistasis.

## 4. Microbial Experimental Evolution: Methods

### 4.1 Serial transfer and batch culture

Serial transfer is the dominant regime: a small inoculum is transferred to fresh medium at fixed intervals, imposing periodic bottlenecks and feast-famine cycles. The transfer dilution determines effective population size and the intensity of genetic drift versus selection. Batch (non-continuous) culture without serial transfer also works for short-term experiments but lacks the controlled generational clock.

### 4.2 Chemostats

Chemostats maintain populations at constant density with a continuous flow of fresh medium and removal of waste; cells grow at a fixed rate set by the dilution rate (Monod 1950). Chemostats are powerful for studying adaptation to steady-state nutrient limitation and for the classic experiments on glucose-limited *E. coli* (e.g., the "long-term chemostat" lineage of Novick and Szilard 1950, which ran for >15 years). Unlike serial transfer, chemostats avoid periodic bottlenecks and allow continuous real-time monitoring, but their steady-state environment may select for different traits than fluctuating environments (e.g., r/K strategies).

### 4.3 Continuous culture and turbidostat variants

Turbidostats hold cell density constant by feedback control of flow rate, useful for studying growth-rate selection without nutrient limitation. Other variants (macerators, dialysis culture) manipulate specific constraints. The choice of culture system is a key experimental design decision because it defines the selective environment.

## 5. Multicellular Experimental Evolution

### 5.1 Artificial selection

Artificial selection — the deliberate culling of individuals with desired phenotypes — is the oldest form of experimental evolution. The quantitative-genetics framework (Falconer and Mackay 1996) treats response to selection *R* = *h²* × *S* (heritability × selection differential), with realized heritability estimable from selected lines. Classic examples include selection for bristle number in Drosophila (Mather 1941), body size in mice, and milk yield in cattle. Artificial selection experiments demonstrate that complex traits can respond rapidly to directional selection and that correlated responses (pleiotropy) are common.

### 5.2 Evolution of aging and life history

Selection on age at reproduction is a powerful probe of life-history theory. Postponed-reproduction lines of Drosophila (Rose 1991) evolved extended lifespan and altered stress resistance; conversely, early-reproduction selection shortened lifespan. These experiments directly test the antagonistic-pleiotropy and mutation-accumulation theories of aging (Williams 1957; Medawar 1952).

### 5.3 Behavioral evolution

Experimental evolution of behavior — courtship song in Drosophila, predator inspection in guppies (Reznick et al. 1990), spatial learning in mice — shows that behavioral traits are evolvable and often genetically correlated with morphology and physiology. Guppy experiments on predator-mediated selection remain among the most elegant demonstrations of contemporary evolution in vertebrates.

### 5.4 Plant experimental evolution

Plants offer unique advantages: self-fertilization allows controlled crosses and recombinant inbred lines; perennial and annual life cycles span a range of generation times; and plants are sessile, simplifying spatial structure. Classic systems include *Arabidopsis thaliana* (generation time ~6 weeks, small genome ~135 Mb, extensive genetic tools) and *Triticum aestivum* (wheat) for longer-term experiments. Experiments have evolved drought tolerance, salt tolerance, and altered flowering time in Arabidopsis under controlled environments. The ability to generate recombinant inbred lines (RILs) from evolved populations enables QTL mapping of evolved traits with high precision.

### 5.5 Fish and other vertebrates

Fish systems — particularly the three-spined stickleback and guppies — bridge the gap between microbes and mammals. Sticklebacks have repeatedly evolved from marine to freshwater forms, losing armor plates and altering body shape; experimental populations in ponds have replicated this transition (Schluter and McPhail 1992). Guppies (*Poecilia reticulata*) have been used to study predator-mediated selection on life history and coloration (Reznick et al. 1990). These systems offer vertebrate physiology and behavior with manageable generation times (~3–12 months) and large population sizes.

### 5.6 Community and multispecies experimental evolution

Most experimental evolution has focused on single species, but communities introduce ecological interactions that can fundamentally alter evolutionary trajectories. Multispecies experiments — coevolving predator-prey pairs, competing microbial communities, plant-herbivore systems — show that community context can accelerate or constrain adaptation, generate emergent dynamics (e.g., Red Queen cycles), and produce evolutionary outcomes unpredictable from single-species experiments. Soil microbial communities, experimental mesocosms, and synthetic communities of defined composition are emerging platforms for this work.

## 6. Experimental Adaptation Studies

### 6.1 Fitness assays and the ancestor comparison

Adaptation is operationally defined as increased competitive ability of the evolved population relative to the ancestor, measured in the same environment. Standard assays: pairwise competition between marked strains (e.g., using neutral markers), growth-rate measurements, resource-use curves, and direct fitness components (spore viability, seed production). The ancestor must be revived from frozen stock to avoid temporal confounds — a unique feature of microbial experimental evolution.

### 6.2 Evolve-and-resequence (E&R)

Modern experimental evolution is coupled to population genomics. Whole-population sequencing before and after evolution (E&R) identifies selected loci by comparing allele-frequency changes to neutral expectations (e.g., pool-seq designs; Kofler and Schlötterer 2014). Studies in yeast (e.g., Goddard et al. 2005; Lang et al. 2013), Drosophila (e.g., Burke et al. 2010; Turner et al. 2011), and Arabidopsis (e.g., Exner-Cortens et al. 2012) have mapped the genomic basis of adaptation in real time, revealing that adaptation often proceeds through standing genetic variation rather than de novo mutation.

### 6.3 Parallel evolution as a test of predictability

When multiple independent populations evolve under identical conditions, the degree of parallelism — shared genes, mutations, or phenotypes — measures the predictability of evolution. Microbial experiments show high parallelism at the gene level but lower parallelism at the exact-mutation level (e.g., Kryazhimskiy et al. 2014); multicellular systems show more idiosyncrasy. This framework directly informs the predictability of evolution over deep time.

## 7. Experimental Tests of Evolutionary Theory

Experimental evolution has become a primary testbed for theoretical predictions:

- **Mutation-selection balance and mutator alleles:** the LTEE's mutator lineages confirmed that increased mutation rates can be selectively favored in adapting populations (Sniegowski, Gerrish, and Lenski 1997).
- **Hitchhiking and clonal interference:** E&R studies demonstrate that beneficial mutations interfere with each other, slowing adaptation in large populations (Gerrish and Lenski 1998).
- **The evolution of recombination:** experimental systems varying recombination rates test whether recombination accelerates adaptation (e.g., Zeyl and Bell 1997).
- **Red Queen dynamics:** host-parasite coevolution experiments (Brockhurst et al. 2003) confirm that antagonistic coevolution maintains genetic variation and drives fluctuating selection.
- **Speciation and reproductive isolation:** long-term Drosophila experiments (e.g., Dodd 1989) demonstrated that adaptation to divergent environments can generate reproductive isolation — direct evidence for ecological speciation.

### 7.4 Reproductive isolation and speciation

One of the most profound applications of experimental evolution is studying the origin of species. Long-term Drosophila experiments have demonstrated that adaptation to divergent environments can generate reproductive isolation — pre-zygotic barriers (mate choice, gametic incompatibility) and post-zygotic barriers (hybrid sterility, inviability). The classic experiment of Dodd (1989) showed that *Drosophila pseudoobscura* populations adapted to different temperature regimes evolved reproductive isolation within ~2 years. More recent experiments with yeast (Zeyl et al. 2013) and bacteria (Fukushima et al. 2021) have shown that ecological speciation can occur on observable timescales, though the degree of isolation varies widely. These experiments directly test models of speciation and provide empirical constraints on the tempo of diversification.

## 8. Controlled Environments and Experimental Rigor

### 8.1 Environmental control

The strength of experimental evolution is control, but control is a trade-off: laboratory conditions are necessarily simplified, and results may not generalize to complex natural environments. Standard practice includes controlled temperature, humidity, medium composition, and light cycles; careful documentation of deviations; and replication across independent incubators to detect micro-environmental effects.

### 8.2 Contamination and genetic drift

Contamination is the cardinal laboratory risk; cultures are handled with aseptic technique, and identity is verified by periodic genotyping or marker checks. In multicellular systems, accidental hybridization or escape must be prevented. Genetic drift in small populations can overwhelm selection; effective population size must be estimated and reported.

### 8.3 Measurement precision and bias

Phenotypic measurements must be standardized (e.g., the LTEE's 75-hour growth assay for fitness) and blinding where feasible. Genomic data require careful handling of sequencing depth and pool composition. Publication standards increasingly require deposition of sequences, protocols, and raw phenotype data.

### 8.4 Fluctuating environments and temporal heterogeneity

Most experimental evolution uses constant environments, but natural environments fluctuate. Experiments with temporally varying selection — alternating temperatures, seasonal nutrient availability, fluctuating predation — show that environmental variability can maintain genetic variation (bet-hedging), slow adaptation (if fluctuations outpace selection), or accelerate diversification (if different genotypes are favored at different times). The "storage effect" and "temporal niche partitioning" models make specific predictions about how fluctuation timescale relative to generation time affects evolution. These experiments are technically demanding — they require precise environmental control and often automated systems — but they are essential for bridging the gap between laboratory simplicity and natural complexity.

### 8.5 Spatial structure and dispersal

Spatial structure — whether populations are well-mixed or subdivided — fundamentally alters evolutionary dynamics. Island models, stepping-stone models, and metapopulation experiments test how dispersal rate, patch size, and extinction-recolonization dynamics affect adaptation, speciation, and the maintenance of diversity. In microbes, spatial structure can be imposed by structured environments (e.g., agar surfaces, microfluidic devices) or by periodic bottlenecks that fragment populations. Spatial structure can promote local adaptation, maintain polymorphisms, and generate source-sink dynamics that differ from well-mixed predictions.

## 9. Replication and Reproducibility

### 9.1 Within- versus between-experiment replication

Replication in experimental evolution operates at two levels: *within-experiment* (multiple populations evolved independently under the same regime) and *between-experiment* (independent labs attempting to reproduce a result). The LTEE's twelve populations are within-experiment replicates; independent replication by other labs is rare but critical. The reproducibility crisis in biology has highlighted that many experimental evolution findings — especially those from single populations — may not generalize.

### 9.2 The "file drawer" and reporting bias

Long-running experiments naturally produce many measurements; selective reporting of interesting time points can distort inference. Pre-registration of sampling schedules and analysis plans is emerging as best practice. Negative results — populations that fail to adapt, or adapt slower than expected — are equally informative.

## 10. Limitations and Model-Organism Biases

### 10.1 Timescale

Experimental evolution compresses time by increasing generation number, but it cannot compress absolute time: processes requiring specific environmental fluctuations (glaciation cycles, host shifts over millennia) cannot be replicated. Epigenetic and developmental constraints that operate over longer timescales may be invisible.

### 10.2 Model-organism bias

The field is dominated by a handful of organisms — *E. coli*, yeast, Drosophila, mice — chosen for practical reasons, not representativeness. This creates systematic bias: microbial results may not generalize to multicellular eukaryotes; insect results may not generalize to vertebrates; laboratory-adapted strains may carry genetic baggage (e.g., E. coli B's citrate-negative phenotype) that constrains evolutionary paths. Complementary systems — marine microbes, nematodes, plants, non-model vertebrates — are needed to test generality.

### 10.3 Laboratory adaptation and the "domestication" problem

Long-term laboratory cultures themselves evolve; by the time an experiment begins, the organism may be adapted to laboratory conditions rather than representing wild-type biology. Frozen ancestral stocks mitigate this, but the ancestral genotype is itself a product of prior laboratory evolution. For experimental evolution to inform natural history, wild isolates and recently derived lines are increasingly preferred.

### 10.4 The generalizability gap

The deepest limitation of experimental evolution is the gap between laboratory and nature. Laboratory populations are typically small, genetically depauperate (often isogenic or outbred from a single source), and adapted to laboratory conditions; they evolve under simplified, constant environments; and they lack the ecological complexity (predators, competitors, parasites, mutualists, spatial structure) that shapes natural evolution. The result is that laboratory findings may not generalize: a mutation that is beneficial in the laboratory may be neutral or deleterious in the field; a pattern of parallel evolution in the lab may be idiosyncratic in nature; and the timescales of laboratory adaptation (thousands of generations) may not capture the slow processes (drift, extinction, climate change) that dominate over geological time. Bridging this gap requires: (1) experiments in semi-natural environments (mesocosms, field enclosures, experimental ponds); (2) comparisons between laboratory-evolved and naturally evolved populations of the same species; (3) integration with comparative and paleontological data; and (4) explicit modeling of how laboratory results translate to natural systems.

## 11. Conclusions

Experimental evolution has matured from a curiosity into a rigorous discipline that directly tests evolutionary theory, measures the rate and predictability of adaptation, and provides a temporal microscope on the evolutionary process. Its strengths — control, replication, frozen ancestors, and genomic resolution — are also its limitations: simplified environments, model-organism bias, and compressed timescales mean that laboratory results must be integrated with comparative, paleontological, and ecological evidence. The future lies in scaling up (larger population sizes, more replicates, more species), deepening genomic resolution (single-cell, real-time sequencing), and increasing environmental realism (fluctuating environments, spatial structure, multispecies communities). The LTEE's citrate lineage remains a testament to what patience and rigor can reveal about the contingency of evolution.

## References (selected)
Blount, Z. D., Borland, C. Z., and Lenski, R. E. 2008. Historical contingency and the evolution of a key innovation in an experimental population of *E. coli*. PNAS 105:7899–7906.
Blount, Z. D., et al. 2012. Genomic analysis of a key innovation in an experimental population of *E. coli*. Nature 489:513–518.
Blount, Z. D., et al. 2018. Contingency and determinism in evolution: revisiting the long-term evolution experiment with *E. coli*. PNAS 115:8257–8262.
Brockhurst, M. A., et al. 2003. Running with the Red Queen: host-parasite coevolution selects for biparental sex. Science 301:1899–1902.
Burke, M. K., et al. 2010. Genome-wide analysis of a long-term evolution experiment with *Drosophila*. PNAS 107:199–204.
Cairns, J. 1988. Mutation and cancer: random or directed? Nature 335:142–145.
Dallinger, W. H. 1887. The president's address. J. Royal Microscopical Society 7:1–49.
Dodd, D. M. B. 1989. Reproductive isolation as a consequence of adaptive divergence in *Drosophila pseudoobscura*. Evolution 43:1308–1311.
Exner-Cortens, D., et al. 2012. Multiple useful mutations at a single site in the short evolutionary history of an adaptive radiation. Mol. Biol. Evol. 29:743–755.
Falconer, D. S., and Mackay, T. F. C. 1996. Introduction to quantitative genetics. 4th ed. Longman.
Garland, T., Jr., et al. 1988. Genetic basis for selection of high voluntary wheel-running behavior in mice. J. Exp. Biol. 138:347–360.
Gerrish, P. J., and Lenski, R. E. 1998. The fate of competing beneficial mutations in an asexual population. Genetica 102/103:127–144.
Goddard, M. R., et al. 2005. Sex increases the efficacy of natural selection in experimental yeast populations. Nature 434:636–638.
Good, B. H., et al. 2017. The dynamics of molecular evolution over 60,000 generations. Nature 551:45–50.
Kofler, R., and Schlötterer, C. 2014. Towards maximum-likelihood estimates of population genetic parameters: correcting the bias in the estimation of the effective population size. Genetics 197:531–538.
Kryazhimskiy, S., et al. 2014. Genetic dominance of beneficial mutations controls rates of adaptation. Science 344:1513–1516.
Lang, G. I., et al. 2013. Pervasive genetic hitchhiking and clonal interference in forty evolving yeast populations. Nature 500:571–574.
Lenski, R. E. 1988. Experimental evolution and the dynamics of adaptation and diversification in a changing environment. PNAS 85:5618–5622.
Lenski, R. E., and Travisano, M. 1994. Dynamics of adaptation and diversification: a 10,000-generation experiment with bacterial populations. PNAS 91:6808–6814.
Lenski, R. E., Rose, M. R., and Simpson, S. C. 1991. Balancing selection at linked loci: lessons from experiments. In Harvey, P. H., and Partridge, L. (eds.), Genes and fitness: new research. Oxford University Press, pp. 5–28.
Luckinbill, L. S., et al. 1984. The effect of different altitudinal levels on desiccation resistance in *Drosophila pseudoobscura* and *D. willistoni*. Amer. Nat. 123:353–371.
Luria, S. E., and Delbrück, M. 1943. Mutations of bacteria from virus sensitivity to virus resistance. Genetics 28:491–511.
Mather, K. 1941. Variation and selection of Apterous in Drosophila. Proc. R. Soc. Edinb. B 61:98–113.
Medawar, P. B. 1952. An unsolved problem of biology. H. K. Lewis.
Meyer, V., et al. 2012. Insights into the evolutionary origin of *S. cerevisiae* paralogs and their redundancy. PNAS 109:5564–5571.
Monod, J. 1950. La technique de culture continue. Masson et Cie.
Muller, H. J. 1927. Artificial transmutation of the gene. Science 66:84–87.
Muller, H. J. 1932. Further studies on the nature and causes of gene mutation. Proc. R. Soc. Edinb. B 49:169–195.
Novick, A., and Szilard, L. 1950. Description of the chemostat. Science 112:715–716.
Reznick, D. N., et al. 1990. Reduction of reproductive effort in guppies (Poecilia reticulata) that are subjected to high predation pressure. Evolution 44:949–968.
Rose, M. R. 1991. Evolutionary biology of aging. Oxford University Press.
Sniegowski, P., Gerrish, P., and Lenski, R. E. 1997. Evolution of high mutation rates in experimental populations of *E. coli*. Nature 387:703–705.
Turner, T. L., et al. 2011. Population sequencing of *Drosophila melanogaster* reveals line-specific changes in allele frequencies during experimental evolution. PLoS Genet. 7:e1002056.
Williams, G. C. 1957. Pleiotropy, natural selection, and the evolution of senescence. Evolution 11:398–411.
Wichman, H. A., et al. 2000. Evolutionary adaptation of bacteriophage ΦX174. Genet. Evol. 2:172–185.
Wiser, M. J., et al. 2013. Long-term dynamics of adaptation in asexual populations. Science 342:1364–1367.
Zeyl, C., and Bell, G. 1997. The advantage of sex in evolving experimental *E. coli*. Evolution 51:605–618.
