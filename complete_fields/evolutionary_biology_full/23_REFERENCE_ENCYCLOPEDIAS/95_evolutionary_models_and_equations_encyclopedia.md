---
domain_id: EV-XXII-095
title: Evolutionary Models and Equations Encyclopedia — Key Models, Equations, and Their Assumptions
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-encb2
keywords: [Hardy-Weinberg, selection recursion, mutation-selection balance, Wright-Fisher, coalescent, molecular clock, dN/dS, Fst, Tajima's D, Price equation, ESS, birth-death models]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/23_REFERENCE_ENCYCLOPEDIAS/95_evolutionary_models_and_equations_encyclopedia.md
document_type: document
last_reviewed: 2026-11-25
---

# Evolutionary Models and Equations Encyclopedia — Key Models, Equations, and Their Assumptions

## Abstract

This encyclopedia catalogues the foundational equations and models of evolutionary biology: population genetics (Hardy–Weinberg equilibrium, selection recursions, mutation–selection balance, Wright–Fisher and Moran models, diffusion approximations, fixation probabilities, effective population size, F-statistics, Tajima's D, nucleotide diversity), phylogenetics (coalescent theory, molecular clocks, dN/dS, MK test, likelihood-based tree estimation), quantitative genetics (breeder's equation, Lande equation, Price equation, Bulmer effect), population structure (isolation by distance, Fst outliers, isolation-with-migration, ABC), comparative methods (PGLS, Brownian/OU models, phylogenetic signal), game theory (replicator dynamics, ESS, invasion fitness, adaptive dynamics, kin selection), and macroevolution (birth–death diversification, rate-shift models, diversity dependence). Each entry gives the statement, core assumptions, and limitations of the model. Together they form the mathematical scaffolding on which empirical evolutionary biology rests: every inference about selection, drift, demography, and adaptation ultimately reduces to one of these formalisms or a modern descendant.

## Keywords

Hardy–Weinberg equilibrium, selection recursion, mutation-selection balance, Wright–Fisher model, coalescent, molecular clock, dN/dS, Fst, Tajima's D, Price equation, ESS, birth–death model.

## 1. Population genetics foundations

### 1.1 Hardy–Weinberg equilibrium

**Hardy–Weinberg equilibrium** states that allele frequencies remain constant across generations in the absence of evolutionary forces: for allele frequencies *p* and *q*, genotype frequencies are *p²*, *2pq*, *q²*. It is the null model against which selection, drift, mutation, migration, and non-random mating are detected. **Assumptions:** infinite population, random mating, no mutation/migration/selection, discrete generations, known ploidy. **Limitations:** every assumption is violated in real populations; HWE is a benchmark, not a description — departures in genotype frequencies diagnose inbreeding or Wahlund effects, while allele-frequency change requires explicit forces.

### 1.2 Selection recursion (Δp)

**The selection recursion** computes allele-frequency change under viability selection: for genic selection with fitnesses *w_AA = 1+s*, *w_Aa = 1+hs*, *w_aa = 1*, *Δp* is the per-generation change, approximately *spq[p + h(q−p)]* to first order. **Assumptions:** discrete generations, weak selection, infinite population, no drift, random mating, constant fitnesses. **Limitations:** fails for strong selection, overlapping generations, fluctuating environments, and finite populations where drift dominates; dominant/recessive alleles require separate treatment.

### 1.3 Mutation–selection balance

**Mutation–selection balance** is the equilibrium frequency where mutational input equals selective removal: for a deleterious allele with selection coefficient *s* and mutation rate *μ*, *q̂ ≈ μ/s* for additive effects, but recessive deleterious alleles persist at *q̂ ≈ √(μ/s)* because selection is inefficient against rare recessives. **Assumptions:** constant *s* and *μ*, mutation–selection equilibrium, infinite population, weak selection. **Limitations:** drift overwhelms weak selection in small populations; recessives reach higher frequencies than predicted; linkage and epistasis modify the balance; observed disease-allele frequencies often exceed predictions.

### 1.4 Wright–Fisher model

**The Wright–Fisher model** is the canonical discrete-generation finite-population model: *N* diploid individuals produce gametes, and the next generation is formed by binomial sampling of *2N* alleles. It underlies drift, fixation, and coalescent theory. **Assumptions:** non-overlapping generations, random gamete union, constant *N*, no selection/mutation/migration (addable as extensions). **Limitations:** unrealistic for overlapping generations, age structure, or sweepstakes reproduction; variance effective size differs from census size; tractable only for small *N* or via diffusion approximations.

### 1.5 Moran model

**The Moran model** is a continuous-time birth–death process: at each event one individual reproduces and another dies, keeping *N* constant. It has the same diffusion limit as Wright–Fisher but permits overlapping generations and easier continuous-time analysis. **Assumptions:** constant *N*, exchangeable individuals, event-driven reproduction. **Limitations:** less intuitive for discrete-generation species; death–birth vs birth–death ordering slightly affects fixation probabilities; still assumes panmixia and constant *N*.

### 1.6 Diffusion approximation

**The diffusion approximation** treats allele-frequency change as a continuous stochastic process (drift plus diffusion) rather than discrete generations, valid when *N* is large, selection and mutation are weak, and time is measured in units of *2N* generations. It yields tractable fixation probabilities, absorption times, and stationary distributions. **Assumptions:** weak selection (Ns ≫ 1, s ≪ 1), large *N*, small per-generation changes, no tight linkage. **Limitations:** fails when Ns ~ 1, near boundaries (0 or 1), or under tight linkage; complex scenarios need numerical solutions.

### 1.7 Kimura's fixation probability

**Kimura's fixation probability** gives the chance a new mutation fixes: *u* ≈ (1 − e^{−4Nsp})/(1 − e^{−4Ns}) for initial frequency *p*. A beneficial mutation (*s* > 0) fixes with probability ≈ 2s (vs neutral 1/(2N)); deleterious alleles are lost exponentially. **Assumptions:** diffusion limit, constant selection, specified dominance, no linkage. **Limitations:** assumes constant environment and fitness; fluctuating selection, epistasis, and structure reduce fixation; underlies reasoning about the fraction of adaptive substitutions.

### 1.8 Effective population size (Ne)

**Effective population size** is the size of an ideal Wright–Fisher population producing the same drift as the real one; it is always ≤ census size and is reduced by unequal sex ratios, reproductive variance, size fluctuations, and structure. For separate sexes, *Ne* ≈ 4NmNf/(Nm+Nf). **Assumptions:** the quantity of interest (drift, coalescence, heterozygosity) selects which *Ne* applies — variance, inbreeding, and coalescent *Ne* differ. **Limitations:** *Ne* is not directly measurable; different estimators (LD, heterozygosity, coalescent) capture different aspects and can disagree by orders of magnitude.

### 1.9 Hill–Robertson interference

**Hill–Robertson interference** is the reduction in selection efficiency caused by linkage between selected loci; it scales with *Ns* and inversely with recombination rate, strongest in low-recombination regions and large populations. **Assumptions:** quasi-linkage equilibrium, constant recombination, no epistasis or accounted for. **Limitations:** recombination landscapes are heterogeneous; interference is hard to measure directly; its role in speciation and genome architecture is debated. See also linkage disequilibrium.

### 1.10 F-statistics (Fst, Fis, Fit)

**F-statistics** partition variation into within- and between-population components: *Fst* measures differentiation among populations, *Fis* inbreeding within populations, *Fit* their combination; *Fst* = (Ht − Hs)/Ht for heterozygosities Ht and Hs. **Assumptions:** adequate sample sizes, specified mutation model, populations in approximate equilibrium. **Limitations:** *Fst* conflates drift and selection, is sensitive to within-population diversity and sample design; alternatives (Jost's D, GST′) suit highly differentiated or admixed populations; it cannot identify causes of differentiation.

### 1.11 Tajima's D

**Tajima's D** compares two θ = 4Neμ estimators — π and Watterson's segregating-sites θ. Negative D signals excess rare variants (growth, purifying selection, sweep); positive D signals intermediate-frequency excess (balancing selection, bottleneck, structure). **Assumptions:** neutral equilibrium, constant size, recombination affects variance not expectation. **Limitations:** highly sensitive to demography — growth and bottlenecks mimic selection; recombination variation affects power; single-locus statistic with high variance.

### 1.12 Nucleotide diversity (π)

**Nucleotide diversity (π)** is the mean number of pairwise differences per site between two randomly chosen sequences; under neutrality π = 4Neμ. **Assumptions:** neutral mutation–drift equilibrium, random sampling. **Limitations:** π conflates mutation rate and Ne; reduced by sweeps and bottlenecks, elevated by balancing selection and structure; for close relatives it is dominated by shared ancestral polymorphism.

### 1.13 Site-frequency spectrum (SFS)

**The site-frequency spectrum** is the distribution of derived allele frequencies across segregating sites; its shape fingerprints demography and selection — growth skews toward rare variants, bottlenecks toward intermediate frequencies, sweeps toward rare variants near selected sites. **Assumptions:** accurate ancestral states, no ascertainment bias, adequate sample size. **Limitations:** ancestral-state errors distort the spectrum; rare-variant detection depends on depth; the SFS is a summary statistic losing information versus full-likelihood methods.

### 1.14 Coalescent theory (Kingman 1982)

**Kingman's coalescent** models the ancestry of *n* sampled lineages backward in time as a continuous-time process in which pairs coalesce at rate 1 per unit of 2Ne generations; it underpins modern inference of demography, selection, and divergence from sequence data. **Assumptions:** neutrality, random mating, constant population size (extensions relax this), no recombination (or use the ARG). **Limitations:** most applications assume neutrality; recombination produces the computationally intensive ancestral recombination graph; selection distorts coalescent rates and needs specialized models.

### 1.15 Time to most recent common ancestor (TMRCA)

**TMRCA** is the time all sampled lineages coalesce to one ancestor; under the standard coalescent E[TMRCA] = 2Ne(1 − 1/n) generations. It is used for divergence-time estimation and demographic inference. **Assumptions:** constant Ne, neutrality, no structure. **Limitations:** sensitive to ancient size changes and structure — within-population TMRCA in structured populations far exceeds census expectations; estimates depend on mutation-rate calibration.

### 1.16 Price equation

**The Price equation** is the most general formulation of selection: Δz̄ = Cov(w, z)/w̄ + E(wΔz)/w̄, separating selection (covariance of trait and fitness) from transmission bias. It applies to any heritable trait in any evolving system. **Assumptions:** well-defined parent–offspring mapping, measurable trait and fitness. **Limitations:** an accounting identity, not a causal model — it describes change without explaining why traits covary with fitness; requires careful fitness and heritability definitions.

### 1.17 Breeder's equation

**The breeder's equation** predicts response to selection: R = h²S, where R is response, h² narrow-sense heritability, S the selection differential. **Assumptions:** multivariate normality of trait and fitness, no G×E, constant heritability, discrete generations. **Limitations:** fails under strong selection (Bulmer effect), G×E, and correlated traits; predicts only the additive component, ignoring epistasis; needs modification for threshold traits.

### 1.18 Lande equation

**Lande's equation** extends to multivariate traits: Δz̄ = G P⁻¹ S, with G the additive genetic covariance matrix, P the phenotypic covariance matrix, S the selection-gradient vector. **Assumptions:** multivariate normality, linear selection gradient, constant G and P, weak selection. **Limitations:** assumes constant linear gradients — must be iterated under strong selection; ignores drift, mutation, structure; G and P are hard to estimate accurately.

### 1.19 Robertson–Price identity

**The Robertson–Price identity** is the quantitative-genetic form of the Price equation: Δz̄ = Cov(A, w)/w̄ + E(ΔA), separating additive genetic change from transmission bias; it underlies the breeder's equation and decomposition of selection response. **Assumptions:** well-defined additive genetic values and accurate fitness measures. **Limitations:** an identity, not a mechanism; transmission-bias terms (maternal effects, non-genetic inheritance) are often neglected but can matter.

### 1.20 Mutational target theory

**Mutational target theory** relates adaptive evolutionary rate to target size: the probability of a beneficial mutation scales with the number of sites that can produce the adaptation, predicting larger genomes evolve faster adaptively. **Assumptions:** mutations rare and independent, beneficial mutations accessible, constant target size. **Limitations:** ignores epistasis and mutational valleys; target size is unobservable; empirical genome-size–adaptation relationships are mixed.

## 2. Phylogenetics and molecular evolution

### 2.1 Molecular clock (strict)

**The strict molecular clock** assumes a constant substitution rate across lineages, so genetic distance ∝ divergence time. **Assumptions:** constant mutation rate, equal generation times, neutrality, no rate heterogeneity. **Limitations:** rates vary widely (generation-time, body-size, metabolic effects); strict clocks are almost always rejected; used only where heterogeneity is negligible.

### 2.2 Molecular clock (relaxed)

**Relaxed clocks** allow lineage rate variation while retaining time calibration — uncorrelated lognormal, autocorrelated, or random-local models — estimating divergence times under heterogeneity. **Assumptions:** rates drawn from a specified distribution, accurate fossil/biogeographic calibrations, correct topology. **Limitations:** priors strongly influence dates; calibration uncertainty propagates to all nodes; different models yield different dates; clock model is often unidentifiable from sequence data alone.

### 2.3 Neutral theory and rate = μ

**Kimura's neutral theory** predicts the substitution rate equals the mutation rate (rate = μ): neutral mutations fix at the rate they arise, explaining the molecular clock. **Assumptions:** neutrality, mutation–drift equilibrium, constant Ne. **Limitations:** most substitutions are nearly neutral — slightly deleterious mutations fix in small populations, slightly advantageous in large ones; the nearly neutral theory modifies the strict prediction; rate = μ holds only for truly neutral sites.

### 2.4 dN/dS (ω)

**dN/dS** compares nonsynonymous to synonymous substitution rates: ω < 1 purifying, ω = 1 neutral, ω > 1 positive selection; estimated via phylogenetic likelihood models allowing ω to vary among sites or branches. **Assumptions:** synonymous sites neutral (no codon-usage selection), no saturation, correct alignment and tree. **Limitations:** saturation and alignment errors bias ω; codon bias violates neutral-synonymous assumption; ω averages over sites, missing episodic selection; blind to noncoding/regulatory selection.

### 2.5 McDonald–Kreitman test

**The MK test** compares polymorphism and divergence at synonymous vs nonsynonymous sites via a 2×2 contingency table: excess nonsynonymous divergence indicates positive selection, excess nonsynonymous polymorphism indicates purifying selection. **Assumptions:** known ancestral state, no demography effects (or accounted), adequate sample size. **Limitations:** demography mimics selection signatures; recombination affects variance; locus-specific with limited genome-wide power; requires polymorphism and divergence at the same locus.

### 2.6 Phylogenetic likelihood

**Phylogenetic likelihood** computes P(data | tree, model); ML and Bayesian methods estimate topology, branch lengths, and parameters by optimizing it, using substitution models (JC69, K80, HKY, GTR+Γ) for transition bias and rate heterogeneity. **Assumptions:** site independence (or specified dependence), adequate substitution model, bifurcating tree. **Limitations:** model misspecification biases inference; long-branch attraction misplaces fast-evolving lineages; ignores linkage and codon-usage selection; computationally costly at genome scale.

### 2.7 Parsimony and maximum parsimony

**Maximum parsimony** selects the tree requiring fewest changes; historically dominant before likelihood/Bayesian methods. **Assumptions:** homoplasy rare, equal change probabilities, true tree most parsimonious. **Limitations:** inconsistent under Felsenstein-zone conditions, sensitive to long branches, ignores branch lengths; largely superseded but still used for morphological data.

### 2.8 Bayesian phylogenetics

**Bayesian phylogenetics** uses MCMC to sample the posterior of trees and parameters given data and prior, yielding clade probabilities and divergence times with uncertainty. **Assumptions:** appropriate prior, MCMC convergence, adequate model. **Limitations:** prior-sensitive (especially node ages); convergence hard to verify; computationally expensive; posterior probabilities can be overconfident relative to bootstrap support.

### 2.9 Ancestral state reconstruction

**Ancestral state reconstruction** infers character states at internal nodes via likelihood or parsimony, used to trace trait, gene, and genomic-feature evolution. **Assumptions:** correct tree, adequate evolution model, observable tip states. **Limitations:** deep-node uncertainty is large; sensitive to topology and branch lengths; reconstructed ancestors may not correspond to real organisms; cannot establish causation.

### 2.10 Molecular dating and fossil calibration

**Molecular dating** combines sequence divergence with fossil or biogeographic calibrations applied as node-age priors in relaxed-clock analyses. **Assumptions:** correctly placed calibrations, adequate clock model, correct tree. **Limitations:** calibration uncertainty propagates everywhere; calibration choice strongly affects all dates; conflicts with the fossil record reveal clock inadequacy or incomplete sampling; cross-validation essential.

## 3. Macroevolutionary and diversification models

### 3.1 Birth–death diversification model

**The birth–death model** describes diversification as a continuous-time Markov process with speciation rate λ and extinction rate μ; fitted to phylogenies to estimate diversification dynamics. **Assumptions:** constant rates (extensions allow shifts), known sampling fraction, no anagenesis. **Limitations:** real diversification is heterogeneous — rate shifts, mass extinctions, diversity dependence violate constancy; incomplete sampling biases rates; cannot distinguish mechanisms producing identical rates.

### 3.2 Yule model

**The Yule model** is pure birth (λ > 0, μ = 0), a null model for testing diversification-rate heterogeneity. **Assumptions:** constant λ, no extinction, complete sampling. **Limitations:** extinction is real; used mainly as a null; cannot explain diversification slowdowns observed in many clades.

### 3.3 Diversification rate shifts

**Rate-shift models** (MEDUSA, BAMM) allow λ and μ to change at points on the phylogeny, identifying rapidly or slowly diversifying clades via reversible-jump MCMC. **Assumptions:** discrete instantaneous shifts, finite shift number, correct phylogeny. **Limitations:** can overfit noise as shifts; biological interpretation (key innovations, climate) needs independent evidence; computationally limited for very large trees.

### 3.4 Diversity dependence

**Diversity-dependent models** posit declining diversification as clade diversity grows, due to ecological limits or niche filling, producing logistic-like dynamics. **Assumptions:** carrying capacity exists, specified diversity–rate relationship, complete phylogeny. **Limitations:** hard to distinguish from time-varying rates or incomplete sampling; carrying capacity unobservable; empirical support is mixed across clades.

### 3.5 Mass extinction and recovery

**Mass-extinction models** incorporate sudden extinction-rate spikes at specified times followed by recovery, used for end-Permian/end-Cretaceous-type events. **Assumptions:** timing and magnitude estimable, post-extinction dynamics follow birth–death. **Limitations:** causes often unknown; recovery dynamics complex; cannot predict which lineages survive or diversify.

## 4. Game theory and evolutionary stability

### 4.1 Replicator dynamics

**Replicator dynamics** describes strategy-frequency change under frequency-dependent fitness: dx_i/dt = x_i(f_i − f̄), where x_i is strategy frequency and f_i its fitness — the foundation of evolutionary game theory. **Assumptions:** infinite well-mixed population, frequency-dependent fitness, pure or mixed strategies. **Limitations:** ignores mutation, drift, spatial structure; assumes specified fitness functional form; deterministic — cannot capture stochastic extinction or fixation.

### 4.2 Evolutionary stable strategy (ESS)

**An ESS** is a strategy that, once common, cannot be invaded by any alternative: it is a Nash equilibrium to itself and has higher fitness than nearby mutants. **Assumptions:** monomorphic resident population, rare mutants, frequency-dependent fitness. **Limitations:** sufficient but not necessary for stability; drift can destabilize in finite populations; multiple ESSs can coexist; inapplicable to frequency-independent selection.

### 4.3 Nash equilibrium

**Nash equilibrium** is a strategy profile where no player gains by unilateral deviation; evolutionarily, a strategy that is a best response to itself. **Assumptions:** fixed strategies, well-defined payoffs, rational or evolutionary equivalence. **Limitations:** Nash need not be evolutionarily stable (invadable by mutants); assumes simultaneous moves and complete information; biological applications must respect genetic constraints and frequency dependence.

### 4.4 Invasion fitness

**Invasion fitness** is the growth rate of a rare mutant in a resident population at equilibrium, determining invasibility; s(y,x) = lim_{ε→0} (1/ε)dε/dt for mutant frequency ε. **Assumptions:** resident at ecological equilibrium, rare mutants, negligible mutant effect on residents. **Limitations:** assumes ecological–evolutionary timescale separation; deterministic — needs stochastic extension for finite populations; hard to compute for complex life histories.

### 4.5 Adaptive dynamics

**Adaptive dynamics** models long-term trait evolution via invasion fitness and convergence stability, identifying evolutionarily singular points (ESSs, branching points, repellers). **Assumptions:** rare mutations, ecological–evolutionary timescale separation, smooth fitness landscapes. **Limitations:** assumes small continuous mutations; misses branching from mutation–selection balance or drift; ignores genetic constraints and structure; deterministic.

### 4.6 Evolutionary branching

**Evolutionary branching** occurs when a population reaches a convergence-stable but not evolutionarily stable singular point, producing disruptive selection and phenotypic cluster splitting — a sympatric speciation mechanism. **Assumptions:** singular point convergence-stable but not ESS, small mutations, permissive fitness landscape. **Limitations:** requires specific second-derivative conditions; rare in nature and hard to detect; genetic constraints and drift can prevent it.

### 4.7 Kin selection and Hamilton's rule

**Kin selection** explains altruism via inclusive fitness: an altruism allele spreads if rB > C, where r is relatedness, B benefit, C cost (Hamilton's rule). **Assumptions:** well-defined relatedness, pairwise interactions, specified allele frequency regime. **Limitations:** an approximation valid under specific conditions; inclusive fitness has been criticized as tautological or less fundamental than direct fitness; multilevel selection offers alternatives.

### 4.8 Price equation in game theory

**The Price equation** links strategy-frequency change to covariance between strategy and fitness in game-theoretic dynamics, bridging individual optimization and population evolution. **Assumptions:** frequency-dependent fitness, heritable strategies, defined population size. **Limitations:** an identity, not a mechanism; fitness must be carefully defined in game contexts; predicts no direction without specifying the fitness function.

## 5. Quantitative genetics and quantitative evolution

### 5.1 Infinitesimal model

**The infinitesimal model** assumes traits are determined by infinitely many loci of infinitesimal effect, predicting normally distributed breeding values and constant genetic variance under selection. **Assumptions:** infinitely many loci, no linkage, no epistasis, normal effect distribution. **Limitations:** real traits have finite loci with finite effects; linkage and epistasis violate assumptions; fails for major-effect loci and thresholds; useful approximation, not universal truth.

### 5.2 Bulmer effect

**The Bulmer effect** is the reduction in additive genetic variance under selection via negative linkage disequilibrium among trait loci, reducing heritability and response in later generations. **Assumptions:** selection strong relative to recombination, linked loci, polygenic trait. **Limitations:** transient — decays as recombination breaks down LD; strongest under strong selection; complicates long-term response prediction.

### 5.3 Genetic correlation and correlated response

**Genetic correlation** measures shared additive genetic variance between traits; selection on one produces correlated response in the other, predicted by the multivariate breeder's equation. **Assumptions:** constant G matrix, error-free traits, no G×E. **Limitations:** G matrices are hard to estimate and may evolve; responses can be positive or negative; pleiotropy and linkage both contribute and are hard to distinguish.

### 5.4 Realized heritability

**Realized heritability** is h² = R/S measured in an experiment — response over selection differential — estimating narrow-sense heritability under that regime. **Assumptions:** accurate S measurement, no confounding environment, constant h². **Limitations:** specific to population, trait, and environment; can differ from pedigree or marker estimates; does not generalize across environments or regimes.

### 5.5 Lande–Arnold selection gradients

**The Lande–Arnold method** estimates selection gradients by regressing relative fitness on trait values, measuring direct selection per trait while controlling for correlations; β = P⁻¹S. **Assumptions:** accurate fitness and trait measures, linear trait–fitness relationship. **Limitations:** fitness is often hard to measure; selection is often nonlinear; assumes measured traits are the actual targets — unmeasured traits can be under selection.

### 5.6 G matrix and evolutionary constraints

**The G matrix** (additive genetic covariance matrix) describes trait variance–covariance; its eigenstructure determines fastest response directions and constraints from genetic correlations. **Assumptions:** G constant over the timescale, accurate traits, no epistasis. **Limitations:** G is hard to estimate and may evolve; constrains short-term response but not long-term (mutations alter G); cannot predict direction under nonlinear selection.

### 5.7 Phenotypic plasticity and reaction norms

**Phenotypic plasticity** is one genotype producing different phenotypes across environments, described by reaction norms; it evolves under selection and may be adaptive or not. **Assumptions:** measurable environment, defined reaction norm, environment-dependent fitness. **Limitations:** hard to measure in nature; complex genetic basis; plasticity can mask genetic variation and slow evolution; complicates selection predictions under environmental change.

### 5.8 Genotype–environment interaction (G×E)

**G×E** occurs when genotype rankings change across environments, complicating selection and breeding; measured as the interaction term in two-way ANOVA of genotype and environment effects. **Assumptions:** defined replicated environments and genotypes. **Limitations:** often large and unpredictable; complicates breeding and conservation; requires large multi-environment experiments to estimate.

### 5.9 Mutation–selection balance in quantitative traits

**Mutation–selection balance** maintains quantitative-trait genetic variance at a level set by mutation rate and selection against deleterious mutations; strongly selected traits have lower variance (V_G ≈ 2μ/s approximately for additive effects). **Assumptions:** rare independent mutations, weak selection, no linkage. **Limitations:** disturbed by drift, structure, changing environments; trait mutation rates are hard to estimate; assumes unconditionally deleterious mutations, questionable under fluctuating selection.

### 5.10 Stabilizing selection and fitness functions

**Stabilizing selection** favors intermediates via a fitness function like w(z) = exp(−(z−θ)²/2ω²) with optimum θ and width ω; it maintains phenotypic variance and is the commonest selection form on quantitative traits. **Assumptions:** Gaussian fitness, normal trait distribution, weak selection. **Limitations:** real fitness functions are often asymmetric or multimodal; hard to distinguish from purifying selection; does not predict evolution of the optimum itself.

## 6. Population structure and spatial models

### 6.1 Isolation by distance

**Isolation by distance (IBD)** is the pattern where genetic differentiation increases with geographic distance due to limited dispersal; for a 2-D population, Fst ≈ 1/(1 + 4πDσ²N) with diffusivity D and density N. **Assumptions:** drift–migration equilibrium, isotropic dispersal, constant density, no selection. **Limitations:** real dispersal is heterogeneous; habitat structure and selection disrupt IBD; equilibrium is often violated by recent expansions or migrations.

### 6.2 Isolation by resistance

**Isolation by resistance** generalizes IBD through landscape resistance: differentiation follows least-cost paths rather than Euclidean distance (circuit-theory models). **Assumptions:** dispersal limited by landscape, accurate resistance surfaces, drift–migration equilibrium. **Limitations:** resistance surfaces are hard to parameterize; requires detailed landscape data; assumes equilibrium, often violated in disturbed landscapes.

### 6.3 Fst outliers and local adaptation

**Fst outliers** are loci with extreme differentiation versus the genomic background, flagging candidate local-adaptation or linked-selected loci. **Method:** compare each locus's Fst to the genome-wide null distribution. **Assumptions:** known neutral Fst distribution, accounted demography, representative sampling. **Limitations:** demography produces outliers; linked selection gives false positives; outliers do not prove adaptation without functional validation; low power for soft sweeps or polygenic adaptation.

### 6.4 Isolation with migration (IM) model

**The IM model** estimates divergence time, migration rate, and ancestral size from sequence data for two diverged-but-exchanging populations. **Assumptions:** monophyletic populations, constant migration, no size changes. **Limitations:** constant-migration assumption often violated; cannot distinguish ancient migration from incomplete lineage sorting; computationally intensive and sensitive to misspecification.

### 6.5 Approximate Bayesian computation (ABC)

**ABC** estimates parameters by simulating data under a model and accepting simulations matching observed summary statistics within tolerance; used when likelihood is intractable. **Assumptions:** correct model, informative summary statistics, sufficiently small tolerance. **Limitations:** approximate; depends on summary-statistic choice and tolerance; computationally intensive; biased if statistics are insufficient; needs careful validation.

### 6.6 Landscape genetics

**Landscape genetics** integrates spatial and genetic data to infer how landscape features shape gene flow, using resistance surfaces and circuit theory. **Assumptions:** dispersal limited by landscape, accurate resistance surfaces, drift–migration equilibrium. **Limitations:** data-hungry; resistance surfaces hard to parameterize; assumes equilibrium, often violated in disturbed systems.

## 7. Phylogenetic comparative methods

### 7.1 Phylogenetic generalized least squares (PGLS)

**PGLS** accounts for phylogenetic non-independence by modeling trait covariance via the phylogeny (V = σ²A), the standard method for cross-species trait correlations and trait–environment tests. **Assumptions:** correct phylogeny, specified trait-evolution model (usually Brownian), correct covariance structure. **Limitations:** model misspecification biases results; requires accurate phylogeny; ignores measurement error and intraspecific variation.

### 7.2 Brownian motion model

**The Brownian motion model** treats trait evolution as random walk with variance accumulating ∝ time: Var(z_i − z_j) = 2σ²t_ij; it is the null model for comparative analyses. **Assumptions:** continuous traits, random evolution, no directional selection or constraints. **Limitations:** real evolution is often directional or constrained; overestimates ancient-divergence variance; alternatives (OU, early burst, trend) often fit better.

### 7.3 Ornstein–Uhlenbeck model

**The OU model** describes trait evolution under stabilizing selection toward an optimum: dz = α(θ − z)dt + σdW, with restoring force α, optimum θ, stochastic rate σ; it bounds variance. **Assumptions:** stabilizing selection to a fixed optimum, continuous traits, constant optimum across the tree. **Limitations:** optima vary among clades; single-optimum assumption restrictive; hard to distinguish from Brownian motion with limited data; ignores measurement error.

### 7.4 Early burst model

**The early burst model** posits fastest trait evolution early in a clade's history, slowing as niches fill or constraints accumulate, concentrating morphological diversity early in radiations. **Assumptions:** burst is real, not a sampling or phylogenetic artifact; correct evolution model. **Limitations:** hard to detect; may be artifact of incomplete sampling; requires large well-sampled phylogenies.

### 7.5 Phylogenetic signal

**Phylogenetic signal** measures how well trait similarity is predicted by relatedness (Blomberg's K, Pagel's λ, MSE); it ranges from 0 (random) to 1 (conserved). **Assumptions:** correct phylogeny, accurate traits, specified evolution model. **Limitations:** depends on trait, tree, and model; does not distinguish constraint from selection; inflated by incomplete sampling or measurement error.

### 7.6 Convergent evolution tests

**Convergent evolution tests** detect whether similar traits arose independently across lineages, via phylogenetic trait comparison, correlated-evolution tests, or distance/model-based approaches. **Assumptions:** correct phylogeny, accurate traits, convergence real rather than shared ancestry. **Limitations:** convergence is hard to distinguish from shared ancestry or parallelism; needs large well-sampled trees; false positives from incorrect phylogenies or non-adaptive trait correlations.

## 8. Coalescent and demographic inference

### 8.1 Ancestral recombination graph (ARG)

**The ARG** extends the coalescent to include recombination, producing a graph rather than a tree; it underpins modern inference for recombining loci. **Assumptions:** modeled recombination, specified size history, neutrality or accounted selection. **Limitations:** computationally intensive; needs large samples for accuracy; mostly assumes neutrality; recombination hard to distinguish from mutation or selection.

### 8.2 Skyline plots

**Skyline plots** estimate historical Ne(t) from sequence data via the coalescent, revealing expansions, bottlenecks, and declines. **Assumptions:** neutrality, panmixia, constant mutation rate, adequate sample size. **Limitations:** sensitive to sample size and mutation rate; single-population assumption; biased by selection or structure; limited resolution at temporal extremes.

### 8.3 Composite likelihood methods

**Composite likelihood** (e.g., ∂a∂i, fastsimcoal) approximates full likelihood by multiplying marginal or pairwise likelihoods, enabling analysis of large datasets. **Assumptions:** good approximation to full likelihood, correct model, sufficient statistics. **Limitations:** bias if approximation is poor; ignores higher-order dependencies; requires validation against full-likelihood methods.

### 8.4 Site-frequency-spectrum methods

**SFS-based inference** uses the allele-frequency distribution to estimate demography and selection; implemented in ∂a∂i, fastsimcoal, and moments. **Assumptions:** accurate SFS, known ancestral states, correct model. **Limitations:** loses information vs full sequence data; sensitive to sample size and depth; biased by selection or structure; requires careful model specification.

## 9. Divergence dating — clock variants

### 9.1 Local clocks

**Local clocks** assign different rates to different tree regions, used when rate heterogeneity is clade- or lineage-specific. **Assumptions:** correctly specified local clocks, correct topology, accurate calibrations. **Limitations:** subjective clock assignment affects dates; more parameters risk overfitting; hard to implement in Bayesian frameworks.

### 9.2 Random-local clocks

**Random-local clocks** draw each branch's rate from a distribution, more flexible than uncorrelated clocks for branch-level heterogeneity. **Assumptions:** rates drawn from a specified distribution, appropriate distribution, correct tree. **Limitations:** many parameters, overfitting risk; computationally intensive; may give unrealistic rates on poorly sampled branches.

### 9.3 Tip dating

**Tip dating** uses tip ages (e.g., fossils) as calibrations alongside node calibrations, for phylogenies including extinct taxa. **Assumptions:** accurate tip ages, well-dated fossil record, adequate clock model. **Limitations:** tip ages are often uncertain; computationally intensive; biased by incomplete fossil sampling or age misestimation.

## 10. Selection and adaptation — detection models

### 10.1 Genomic scans for selection

**Genomic scans** detect selection via diversity, divergence, and LD patterns — Fst outliers, iHS, EHH, XP-EHH. **Assumptions:** known neutral distributions, accounted demography, representative sampling. **Limitations:** sensitive to demography and structure; linked selection causes false positives; needs large samples; identifies candidates requiring functional validation.

### 10.2 Polygenic adaptation

**Polygenic adaptation** is the cumulative effect of small frequency shifts at many trait loci, detected by comparing population genetic values to neutral expectations (QxQ, polygenic scores, trait-specific Fst outliers). **Assumptions:** polygenic trait, known effect sizes, correct populations. **Limitations:** individual effects too small for easy detection; needs accurate effect sizes; confounded by demography; identifies no specific causal loci.

### 10.3 Hard and soft selective sweeps

**Selective sweeps** reduce diversity around adaptive alleles: hard sweeps from new mutations, soft sweeps from standing variation or multiple origins; detected via diversity reduction, SFS skew, and extended haplotype homozygosity (iHS, EHH). **Assumptions:** recent enough to leave a signature, known/linked selected sites, accounted demography. **Limitations:** old or weak sweeps are undetectable; soft sweeps give weak signatures; demography mimics sweeps; causal mutation needs extra evidence.

### 10.4 Introgression and adaptive introgression

**Introgression** is gene flow between diverged populations/species via hybridization and backcrossing; adaptive introgression brings beneficial alleles into the recipient. Detected via D-statistics, f-statistics, ancestry markers, and local ancestry inference. **Assumptions:** correctly identified donor/recipient, recent enough for detectable tracts, accounted demography. **Limitations:** ancient introgression is hard to detect; adaptation needs functional validation; confounded by incomplete lineage sorting; causal alleles need extra evidence.

### 10.5 Mutation-rate estimation

**Mutation-rate estimation** uses divergence (fossil-calibrated), polymorphism (SFS-based), or direct observation (pedigree/mutation-accumulation) methods; it is a key parameter for clocks and population inference. **Assumptions:** constant rate across lineages/time, correct mutation model, accurate data. **Limitations:** rates vary among lineages and over time; methods carry different biases; a key uncertainty in molecular dating; direct observation limited to model organisms.

## 11. Synthesis

### 11.1 Complementarity with companion encyclopedia

This volume's models (selection recursion, coalescent, clocks, Fst, Tajima's D) are the inference tools for the genomic signatures catalogued in the genes-and-genomes encyclopedia (selective sweeps, introgression tracts, ROH, mutation spectra); each signature is a prediction of specific models under stated assumptions, and deviations reveal selection, demography, or both.

### 11.2 Model selection and validation

Choosing among models (clock type, trait-evolution model, diversification model) uses likelihood comparison (AIC, BIC, Bayes factors) or cross-validation; no model is universally correct, and misspecification is a major error source. The best model predicts out-of-sample data while remaining parsimonious and interpretable.

### 11.3 Limitations of mathematical models in biology

All models are simplifications; their value lies in identifying key processes and generating testable predictions, not describing reality exactly. Robust inference combines multiple models, independent data types, and empirical validation; mathematical elegance is not biological truth.

### 11.4 Future directions

Deep learning for phylogenetics, approximate inference for complex models, and integration of genomic and phenotypic data are expanding evolutionary modeling; the challenge is balancing complexity with interpretability while capturing the heterogeneity and contingency of real evolutionary processes.
