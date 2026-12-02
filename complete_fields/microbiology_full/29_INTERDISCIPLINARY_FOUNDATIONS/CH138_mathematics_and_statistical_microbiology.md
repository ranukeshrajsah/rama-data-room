---
domain_id: MMC-29-138
title: "Mathematics and Statistical Microbiology"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-mmc-p29-33
keywords: [mathematical microbiology, growth kinetics, population dynamics, epidemiology models, statistics, bioinformatics, modeling]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/29_INTERDISCIPLINARY_FOUNDATIONS/CH138_mathematics_and_statistical_microbiology.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Mathematics and Statistical Microbiology

## Abstract

This chapter presents the mathematical and statistical frameworks that quantify microbial biology: growth kinetics and population dynamics, enzyme kinetics and metabolic modeling, ecological statistics and diversity metrics, epidemiological models of infection and transmission, stochastic processes in microbial populations, and the computational methods of microbial bioinformatics. Mathematics provides the quantitative language for predicting microbial behaviour, interpreting experimental data, and understanding emergent properties of microbial communities.

## Keywords

Mathematical microbiology; growth kinetics; population dynamics; epidemiology; statistics; bioinformatics; modeling; stochastic processes; diversity metrics.

## 1. Growth Kinetics: The Monod Model

Microbial growth is described by mathematical models. The Monod equation, μ = μ_max·[S]/(K_s + [S]), relates specific growth rate μ to substrate concentration [S], with μ_max the maximum growth rate and K_s the half-saturation constant [ESTABLISHED]. This hyperbolic relationship parallels Michaelis-Menten enzyme kinetics and reflects the underlying biochemistry of nutrient uptake [ESTABLISHED]. The Monod model assumes steady-state growth, single limiting substrate, and no maintenance energy; in reality, microbes have lag phases, stationary phases, and maintenance requirements [ESTABLISHED]. The lag phase duration depends on inoculum size, physiological state, and environmental conditions [ESTABLISHED]. The stationary phase represents nutrient depletion and accumulation of waste products, with cells entering a non-replicating but viable state [ESTABLISHED].

## 2. Population Dynamics and the Logistic Model

The logistic equation, dN/dt = rN(1 - N/K), describes population growth with carrying capacity K, where r is the intrinsic growth rate [ESTABLISHED]. This model captures the transition from exponential growth to stationary phase as resources become limiting [ESTABLISHED]. For microbes in continuous culture (chemostats), the dilution rate D determines the growth rate: at steady state, μ = D, and the population density is determined by substrate availability [ESTABLISHED]. The chemostat is a powerful tool for studying microbial physiology because it maintains cells in exponential growth at controlled nutrient levels [ESTABLISHED]. These models are treated in the growth kinetics and methods chapters.

## 3. Enzyme Kinetics and Metabolic Modeling

Enzyme kinetics follow Michaelis-Menten kinetics: v = V_max·[S]/(K_m + [S]), where V_max is the maximum velocity and K_m is the Michaelis constant [ESTABLISHED]. For multi-substrate or multi-enzyme pathways, kinetic models become complex; metabolic control analysis quantifies how flux is distributed among enzymes [ESTABLISHED]. Flux balance analysis (FBA) uses constraint-based modeling to predict metabolic fluxes from genome-scale metabolic reconstructions, assuming steady state and optimal growth [ESTABLISHED]. FBA has been used to predict essential genes, engineer metabolism, and understand microbial physiology [ESTABLISHED]. These methods are treated in the systems biology chapters (CH059–CH060).

## 4. Ecological Statistics and Diversity Metrics

Microbial ecology relies on statistical methods to quantify diversity and community structure. The Shannon index H' = -Σ p_i·ln(p_i) and Simpson index D = 1 - Σ p_i² measure species richness and evenness [ESTABLISHED]. These metrics are sensitive to sampling depth and sequencing effort [ESTABLISHED]. Rarefaction curves estimate the number of species as a function of sampling effort; Chao1 and other richness estimators extrapolate total diversity [ESTABLISHED]. Beta diversity measures differences between communities (Bray-Curtis dissimilarity, UniFrac distances) [ESTABLISHED]. These methods are treated in the ecology chapters (CH061–CH062).

## 5. Epidemiological Models

Epidemiology uses mathematical models to describe disease transmission. The basic reproduction number R_0—the average number of secondary infections per primary case in a susceptible population—determines whether an outbreak will occur [ESTABLISHED]. The SIR model (Susceptible-Infected-Recovered) is the simplest compartmental model; more complex models include SEIR (with exposed state), SIS (no immunity), and network models [ESTABLISHED]. The effective reproduction number R_e = R_0·s, where s is the fraction susceptible, determines outbreak dynamics [ESTABLISHED]. These models are treated in the epidemiology chapters.

## 6. Stochastic Processes in Microbial Populations

Microbial populations exhibit stochasticity at multiple levels: genetic drift, mutation, recombination, and demographic stochasticity [ESTABLISHED]. The Wright-Fisher model describes allele frequency changes in finite populations; the Moran model provides an alternative framework [ESTABLISHED]. Stochastic gene expression—random fluctuations in protein numbers due to small copy numbers—creates phenotypic heterogeneity that can be advantageous in fluctuating environments [ESTABLISHED]. The Gillespie algorithm simulates stochastic biochemical reactions exactly [ESTABLISHED]. These stochastic processes connect to the systems biology and evolution chapters.

## 7. Bioinformatics and Sequence Analysis

Bioinformatics provides the computational tools for microbial research. Sequence alignment algorithms (BLAST, Clustal, MUSCLE) compare nucleotide and protein sequences [ESTABLISHED]. Genome assembly algorithms reconstruct genomes from short reads; annotation pipelines identify genes, regulatory elements, and functional features [ESTABLISHED]. Phylogenetic inference uses maximum likelihood, Bayesian methods, and distance-based approaches to reconstruct evolutionary relationships [ESTABLISHED]. Metagenomic analysis uses reference databases (GTDB, SILVA, RefSeq) to classify sequences and infer community composition [ESTABLISHED]. These methods are treated in the bioinformatics chapters (Part XXIII).

## 8. Statistical Inference and Experimental Design

Statistical inference underlies all quantitative microbiology. Hypothesis testing (t-tests, ANOVA, chi-square) compares groups; regression analysis models relationships; Bayesian methods incorporate prior knowledge [ESTABLISHED]. Experimental design—randomisation, replication, blocking, factorial designs—ensures that results are interpretable and reproducible [ESTABLISHED]. The statistics of microbial counting (colony forming units, most probable number) require careful consideration of Poisson distributions and detection limits [ESTABLISHED]. These methods are treated in the methods chapters (Part XXII).

## 9. Modeling Microbial Communities

Microbial communities are complex systems that can be modeled at multiple levels. Agent-based models simulate individual cells with rules for growth, interaction, and movement [ESTABLISHED]. Partial differential equations model spatiotemporal dynamics of nutrients, cells, and metabolites in biofilms [ESTABLISHED]. Network analysis quantifies microbial interactions (competition, cooperation, predation) from co-occurrence data [ESTABLISHED]. These models are treated in the systems biology and ecology chapters.

## 10. Information Theory and Microbial Communication

Information theory, developed by Claude Shannon, provides a framework for quantifying information in biological systems [ESTABLISHED]. Microbial communication—quorum sensing, chemotaxis, cross-feeding—can be modeled as information transfer [ESTABLISHED]. The mutual information between environmental cues and gene expression quantifies how much cells "know" about their environment [ESTABLISHED]. These information-theoretic approaches connect to the systems biology and evolution chapters.

## 11. Game Theory and Microbial Interactions

Game theory models strategic interactions between microbes. The prisoner's dilemma models cooperation and cheating; the hawk-dove game models aggression and retreat; the public goods game models the tragedy of the commons in cooperative systems [ESTABLISHED]. Microbial interactions—cooperation in biofilms, competition for nutrients, cheating in quorum sensing—can be analyzed using game-theoretic frameworks [ESTABLISHED]. These models connect to the interactions chapters (CH066–CH070).

## 12. Network Science and Microbial Ecology

Network science provides tools for analyzing microbial community structure. Co-occurrence networks infer interactions from correlation patterns; bipartite networks connect microbes to hosts or environments; scale-free and small-world properties emerge in microbial networks [ESTABLISHED]. These methods are treated in the ecology and systems biology chapters.

## 13. Machine Learning and AI in Microbiology

Machine learning is transforming microbial research. Supervised learning classifies microbes from sequence data; unsupervised learning discovers patterns in omics data; deep learning predicts protein structure, gene function, and antimicrobial resistance [EMERGING]. These methods are treated in the AI and microbiology chapters (Part XL).

## 14. Quantitative Microbial Risk Assessment

Mathematical models are used to assess microbial risk in food safety, water quality, and infection control. Dose-response models relate the number of microbes ingested to the probability of infection; exposure models estimate the number of microbes encountered; and risk characterization combines these to estimate disease burden [ESTABLISHED]. These models guide regulatory decisions and public health interventions [ESTABLISHED]. They are treated in the food safety and epidemiology chapters.

## 15. Bayesian Inference in Microbial Science

Bayesian methods are increasingly used in microbial research. Bayesian phylogenetics estimates evolutionary trees with posterior probabilities; Bayesian inference in metagenomics estimates community composition; and Bayesian experimental design optimizes sampling strategies [ESTABLISHED]. These methods provide principled uncertainty quantification, which is essential for interpreting complex microbial data [ESTABLISHED].

## 16. Machine Learning for Microbial Prediction

Machine learning is transforming microbial science. Supervised learning classifies microbes from sequence data; unsupervised learning discovers patterns in omics data; deep learning predicts protein structure, gene function, and antimicrobial resistance [EMERGING]. These methods are treated in the AI and microbiology chapters (Part XL).

## 17. Stochastic Modeling of Microbial Communities

Stochastic models capture the randomness inherent in microbial communities. Agent-based models simulate individual cells with rules for growth, interaction, and movement; stochastic differential equations model population dynamics with noise; and Monte Carlo methods estimate uncertainty in predictions [ESTABLISHED]. These models reveal how stochasticity can drive emergent properties like community resilience and functional redundancy [ESTABLISHED].

## 18. Optimal Foraging and Microbial Decision-Making

Microbial decision-making can be modeled using optimal foraging theory. Cells allocate resources to growth, defense, and reproduction in response to environmental cues; these trade-offs can be analyzed using dynamic programming and control theory [EMERGING]. Chemotaxis strategies—whether to run-and-tumble or tumble-and-run—can be modeled as optimal search strategies in stochastic environments [EMERGING]. These models connect microbial physiology to behavioral ecology [EMERGING].

## 19. Quantitative Genetics of Microbial Populations

Microbial populations exhibit quantitative genetic variation. The distribution of traits (growth rate, antibiotic resistance, virulence) within populations can be modeled using quantitative genetics; the response to selection can be predicted from heritability estimates [ESTABLISHED]. Experimental evolution—long-term selection experiments in microbes—has revealed the genetic basis of adaptation, the constraints on evolution, and the predictability of evolutionary outcomes [ESTABLISHED]. These experiments are treated in the evolution chapters.

## 20. Spatial Statistics and Microbial Biogeography

Microbial biogeography—the distribution of microbes across space—is analyzed using spatial statistics. Mantel tests correlate community similarity with geographic distance; variogram analysis quantifies spatial autocorrelation; and neutral theory models community assembly as a balance of dispersal and drift [ESTABLISHED]. These methods reveal whether microbial communities are structured by niche or by neutral processes [ESTABLISHED]. They are treated in the ecology chapters.

## 21. Phylogenetic Comparative Methods

Phylogenetic comparative methods analyze trait evolution while accounting for shared ancestry. Independent contrasts remove phylogenetic non-independence; phylogenetic generalized least squares models trait evolution; and ancestral state reconstruction infers the traits of ancestors [ESTABLISHED]. These methods reveal whether traits (e.g., antibiotic resistance, host range) evolve adaptively or neutrally [ESTABLISHED]. They are treated in the evolution chapters.

## 22. Population Genetics of Microbes

Population genetics analyzes allele frequencies in microbial populations. The neutral theory predicts diversity patterns under drift and mutation; selection models predict adaptation; and coalescent theory traces ancestry backward in time [ESTABLISHED]. Microbial population genomics—sequencing many strains—reveals the genetic basis of adaptation, the role of recombination, and the population structure of species [ESTABLISHED]. These methods are treated in the genomics chapters.

## 23. Information Theory in Microbial Ecology

Information theory quantifies information in microbial communities. Mutual information measures the dependence between species; entropy measures diversity; and transfer entropy measures directed information flow [ESTABLISHED]. These methods reveal causal relationships in microbial networks and identify keystone species [EMERGING].

## 24. Computational Microbiology and Simulation

Computational models simulate microbial systems at multiple scales. Individual-based models simulate cells; continuum models simulate populations; and hybrid models combine both approaches [ESTABLISHED]. Agent-based models capture stochastic cell behavior; partial differential equations capture spatiotemporal dynamics; and Monte Carlo methods estimate uncertainty [ESTABLISHED]. These models are treated in the systems biology chapters (CH059–CH060).

## 25. Statistical Methods for Microbial Data

Microbial data requires specialized statistical methods. Count data (CFU, sequencing reads) follows Poisson or negative binomial distributions; compositional data (relative abundances) requires specialized methods (ALDEx2, ANCOM); and multivariate data requires ordination and permutation tests [ESTABLISHED]. These methods are essential for interpreting microbiome and metagenomic data [ESTABLISHED].

## 26. Mathematical Modeling of Antibiotic Resistance

Antibiotic resistance dynamics can be modeled mathematically. Deterministic models track resistance frequencies under selection; stochastic models account for drift and mutation; and spatial models account for structured populations [ESTABLISHED]. These models predict the spread of resistance and evaluate intervention strategies (cycling, combination therapy, stewardship) [ESTABLISHED]. They are treated in the antimicrobial resistance chapters.

## 27. Mathematical Biology of the Microbiome

The microbiome is a complex system that can be modeled mathematically. Ecological models predict community assembly; network models infer interactions; and dynamical models predict responses to perturbations [ESTABLISHED]. These models are treated in the microbiome chapters (CH071–CH075).

## 28. Quantitative Microbial Ecology

Quantitative microbial ecology applies mathematical models to microbial communities. Lotka-Volterra models describe predator-prey dynamics; competitive exclusion models describe niche partitioning; and neutral models describe community assembly [ESTABLISHED]. These models reveal the balance between deterministic and stochastic processes in microbial ecology [ESTABLISHED].

## 29. Statistical Methods for Microbiome Data

Microbiome data requires specialized statistical methods. Compositional data analysis (CoDA) handles relative abundances; beta diversity metrics quantify community differences; and network analysis infers interactions [ESTABLISHED]. These methods are essential for interpreting microbiome studies [ESTABLISHED].

## 30. Mathematical Models of Microbial Competition

Competition between microbes can be modeled using ecological and game-theoretic frameworks. Lotka-Volterra competition models predict coexistence or exclusion; resource competition models predict niche partitioning; and game-theoretic models predict evolutionary stable strategies [ESTABLISHED]. These models are treated in the interactions chapters (CH066–CH070).

## 31. Stochastic Simulation and Monte Carlo Methods

Stochastic simulation methods model randomness in microbial systems. The Gillespie algorithm simulates chemical reactions exactly; kinetic Monte Carlo methods simulate molecular dynamics; and Monte Carlo methods estimate uncertainty in predictions [ESTABLISHED]. These methods are essential for modeling rare events and noise in microbial populations [ESTABLISHED].

## 33. Mathematical Models of Microbial Growth

Microbial growth is modeled using differential equations. The Monod model describes growth as a function of substrate concentration; the logistic model describes population growth with carrying capacity; and structured models account for cell size, age, and physiological state [ESTABLISHED]. These models are treated in the growth kinetics chapters.

## 34. Mathematical Models of Microbial Interactions

Microbial interactions are modeled using ecological and game-theoretic frameworks. Lotka-Volterra models describe predator-prey dynamics; competitive exclusion models describe niche partitioning; and game-theoretic models predict evolutionary stable strategies [ESTABLISHED]. These models are treated in the interactions chapters (CH066–CH070).

## 35. Mathematical Modeling of Microbial Ecosystems

Microbial ecosystems can be modeled at multiple scales. Individual-based models simulate cells; population models simulate communities; and ecosystem models simulate biogeochemical cycles [ESTABLISHED]. These models are treated in the ecology chapters (CH061–CH065).

## 36. Mathematical Biology of Host-Pathogen Interactions

Host-pathogen interactions can be modeled mathematically. Within-host models describe pathogen growth and immune response; epidemiological models describe transmission; and evolutionary models describe virulence evolution [ESTABLISHED]. These models are treated in the medical microbiology and immunology chapters.

## 37. Mathematical Models of Microbial Persistence

Microbial persistence—the ability to survive adverse conditions—is modeled using dormancy, bet-hedging, and stochastic switching frameworks [ESTABLISHED]. These models predict survival probabilities and optimal dormancy strategies in fluctuating environments [ESTABLISHED].

## 38. Quantitative Microbial Risk Assessment

Mathematical models are used to assess microbial risk in food safety, water quality, and infection control. Dose-response models relate the number of microbes ingested to the probability of infection; exposure models estimate the number of microbes encountered; and risk characterization combines these to estimate disease burden [ESTABLISHED]. These models guide regulatory decisions and public health interventions [ESTABLISHED]. They are treated in the food safety and epidemiology chapters.

## 39. Worked Example: Fitting the Monod Model to Growth Data

The Monod model describes specific growth rate as a function of limiting substrate: μ = μ_max·S/(K_s + S). To estimate parameters experimentally, a culture is grown in a series of media containing known glucose concentrations S_i (e.g., 0.05, 0.1, 0.2, 0.4, 0.8 g/L), and specific growth rates μ_i are measured from the exponential phase of each growth curve. Linearization via the Lineweaver–Burk transform (1/μ versus 1/S) or, preferably, nonlinear least-squares fitting of the hyperbola, yields μ_max and K_s. For a typical *E. coli* glucose culture, fitted values are μ_max ≈ 0.9 h⁻¹ and K_s ≈ 0.05 g/L, indicating growth is substrate-saturated above roughly 0.5 g/L [ESTABLISHED]. Parameter uncertainty is quantified by profile likelihood or bootstrap resampling; confidence intervals on K_s are often wide because data cluster at high S [ESTABLISHED]. Model diagnostics check residuals for systematic curvature that would indicate maintenance energy requirements (the extended Monod model with m·X term) or product inhibition [ESTABLISHED]. These estimation methods are standard in bioprocess modeling (Bailey & Ollis, 1986) [ESTABLISHED].

## 40. Worked Example: The Chemostat at Steady State

A chemostat is a continuous-flow stirred-tank reactor in which fresh medium enters at flow rate F and culture exits at the same rate, giving a dilution rate D = F/V (units h⁻¹). At steady state, the specific growth rate equals the dilution rate (μ = D), and substrate concentration is set by the Monod relation: S* = K_s·D/(μ_max − D). The maximum dilution rate before washout occurs is D_crit = μ_max·S_in/(K_s + S_in); for μ_max = 0.9 h⁻¹, K_s = 0.05 g/L, and S_in = 1 g/L, D_crit ≈ 0.857 h⁻¹ [ESTABLISHED]. Biomass concentration follows X* = Y·(S_in − S*), where Y is the yield coefficient (~0.5 g DCW/g glucose for *E. coli*); at D = 0.4 h⁻¹, S* ≈ 0.058 g/L and X* ≈ 0.47 g/L [ESTABLISHED]. Productivity, defined as D·X*, is maximized at an intermediate dilution rate that balances growth rate against biomass concentration—a classic result that explains why industrial continuous fermentations operate well below μ_max [ESTABLISHED]. These calculations guide reactor design in industrial microbiology (Part XXIV).

## 41. Worked Example: Logistic Population Growth

The logistic model modifies exponential growth with a carrying-capacity term: dN/dt = rN(1 − N/K). The analytic solution is N(t) = K/(1 + ((K − N₀)/N₀)·e^(−rt)). For a bacterial population with r = 0.5 h⁻¹ and K = 10⁹ cells/mL starting from N₀ = 10³, the time to reach 99% of K is t ≈ ln(999·K/N₀)/r ≈ ln(999,000)/0.5 ≈ 27.6 h [ESTABLISHED]. The inflection point occurs at N = K/2, where growth rate is maximal; this corresponds to the transition between exponential and stationary phase in batch cultures [ESTABLISHED]. Comparing the logistic model to Monod kinetics reveals their relationship: in a closed batch culture, substrate depletion causes the effective carrying capacity to shrink over time, producing a growth curve whose deceleration phase reflects substrate exhaustion rather than density-dependent inhibition per se [ESTABLISHED]. Stochastic extensions (birth–death processes) show that extinction probability is highest for small populations, relevant to bottleneck and founder-effect dynamics [ESTABLISHED].

## 42. Worked Example: Lotka–Volterra Predator–Prey Dynamics of Microbes

The Lotka–Volterra equations describe coupled predator–prey oscillations: dP/dt = αP − βPV (prey, e.g., bacteria) and dV/dt = δβPV − γV (predator, e.g., bacteriophages or protozoa). For phage–bacteria systems, parameters can be estimated from one-step growth experiments: α ≈ 1 h⁻¹ for bacterial growth, β the encounter/infection coefficient (~10⁻⁸ mL per phage per hour in well-mixed systems), δ the burst size (~100–200 progeny per infected cell), and γ ≈ 0.1 h⁻¹ for phage decay [ESTABLISHED]. Numerical integration of these equations produces damped oscillations that converge to a stable coexistence point, though real systems oscillate persistently due to spatial structure and environmental stochasticity [ESTABLISHED]. The model predicts that increasing phage virulence (higher β or δ) destabilizes bacterial populations—a principle exploited in phage therapy dosing schedules [ESTABLISHED]. Extensions include the Rosenzweig–MacArthur model with saturating functional responses, which produces limit cycles more consistent with observed predator–prey fluctuations [ESTABLISHED].

## 43. Worked Example: An SIR Epidemic Calculation

The susceptible–infected–recovered (SIR) model partitions a population of N into S, I, and R compartments with dS/dt = −βSI/N, dI/dt = βSI/N − γI, dR/dt = γI. The basic reproduction number R₀ = β/γ determines epidemic behavior: R₀ > 1 produces an outbreak; R₀ < 1 dies out. For influenza, β ≈ 0.5–1.0 day⁻¹ and γ ≈ 0.2 day⁻¹ (5-day infectious period) give R₀ ≈ 2.5–5, consistent with observed attack rates [ESTABLISHED]. The herd-immunity threshold is 1 − 1/R₀: for R₀ = 3, vaccination coverage must exceed ~67% to prevent sustained transmission [ESTABLISHED]. The final epidemic size can be solved implicitly from the transcendental relation R∞ = 1 − exp(−R₀·(1 − R∞)) — actually, R∞ = 1 − e^(−R₀·R∞) gives the fraction ever infected; for R₀ = 3, roughly 94% of susceptibles are eventually infected in an unvaccinated population [ESTABLISHED]. Age-structured and network models refine these estimates for school-aged transmission, and metapopulation models extend SIR to connected communities [ESTABLISHED]. These models are treated in detail in the epidemiology chapters (Part XVI).

## 44. Worked Example: Shannon Diversity of a Microbiome

Community diversity is quantified by the Shannon index H′ = −Σ p_i·ln(p_i), where p_i is the relative abundance of species (or ASV) i. Consider a gut microbiome sample with three dominant genera: *Bacteroides* p = 0.40, *Firmicutes* (aggregate) p = 0.35, *Actinobacteria* p = 0.15, and a long tail of rare taxa sharing p = 0.10. Treating the tail as 10 equally rare taxa at p = 0.01 each: H′ = −[0.40·ln0.40 + 0.35·ln0.35 + 0.15·ln0.15 + 10·(0.01·ln0.01)] ≈ 0.367 + 0.367 + 0.285 + 0.461 ≈ 1.48 nats [ESTABLISHED]. Evenness J′ = H′/ln(S) compares observed diversity to maximum possible for S taxa; richness S itself is estimated by rarefaction or Chao1, which corrects for unsampled rare taxa [ESTABLISHED]. Beta-diversity between samples is measured by Bray–Curtis dissimilarity or weighted UniFrac distance, and the resulting distance matrix is ordinated by PCoA or NMDS for visualization [ESTABLISHED]. These methods are standard in microbiome statistics (see Chapters 71–75 and bioinformatics chapters).

## 45. Worked Example: Bayesian Prevalence Estimation

Diagnostic tests are imperfect, so true pathogen prevalence requires Bayesian correction. Given a test with sensitivity Se = 0.95 and specificity Sp = 0.98, and an observed positive fraction of 0.10 in a screened population, naive prevalence is 10%; but applying Bayes' theorem with a uniform prior yields posterior prevalence π solving observed = Se·π + (1−Sp)(1−π), i.e., 0.10 = 0.95π + 0.02(1−π), giving π ≈ 8.6% [ESTABLISHED]. More realistically, prevalence priors come from surveillance data, and posterior uncertainty is propagated through Monte Carlo sampling of Se, Sp, and π distributions rather than point estimates [ESTABLISHED]. This framework underlies prevalence estimation in serosurveys (e.g., SARS-CoV-2 seroprevalence studies adjusting for waning antibody titers and test performance) [ESTABLISHED]. Bayesian hierarchical models extend the approach to stratified populations, borrowing strength across regions and time points—particularly valuable for emerging pathogens where data are sparse [ESTABLISHED]. Software such as Stan or PyMC implements these models routinely in modern epidemiology.

## 46. Worked Example: Monte Carlo Simulation of a Microbial Process

Monte Carlo methods quantify uncertainty in microbial models by repeated random sampling. Suppose we want the probability that a bioreactor batch fails a potency specification: yield Y depends on growth rate μ ~ Normal(0.8, 0.1) h⁻¹, yield coefficient Yxs ~ Normal(0.45, 0.05) g/g, and batch time t ~ Normal(24, 2) h. A Monte Carlo simulation draws, say, 100,000 independent samples from each distribution, computes product titer = Yxs·S_in·(1 − e^(−μt))·V for each draw, and reports the distribution of outcomes rather than a single value [ESTABLISHED]. From the simulated distribution, one obtains P(titer < specification) directly—say 3.2%—and identifies which inputs drive failures via sensitivity analysis or Sobol indices [ESTABLISHED]. Variance reduction techniques (antithetic variates, Latin hypercube sampling) reduce the number of simulations needed for a given precision [ESTABLISHED]. These methods underpin quantitative microbial risk assessment and are implemented in standard tools (R's `mc2d`, Python's `scipy.stats`, commercial @RISK) [ESTABLISHED].

## 47. Worked Example: Phylogenetic Tree Reconstruction Math

Phylogenetic inference converts sequence distances into tree topology and branch lengths. For a set of 16S rRNA sequences, pairwise distances are computed under a nucleotide substitution model (e.g., GTR+Γ+I for maximum likelihood), then a tree is found maximizing the likelihood of the observed data given the model and topology [ESTABLISHED]. Branch lengths are expressed in expected substitutions per site; a branch of 0.05 means sequences at its tips differ by ~5% at that locus on average. Statistical support is assessed by bootstrap resampling (re-analyzing 100–1000 pseudoreplicate datasets) or, for Bayesian methods, posterior probabilities from MCMC sampling [ESTABLISHED]. Molecular-clock models relax the assumption of a strict clock by allowing rate variation across lineages (uncorrelated or autocorrelated relaxed clocks), enabling divergence-time estimation—this is how the last universal common ancestor of life is dated to roughly 3.5–4.5 billion years ago [ESTABLISHED]. Phylogenetic comparative methods then test whether traits evolve under Brownian motion, Ornstein–Uhlenbeck, or punctuated models [ESTABLISHED].

## 48. Conclusion and Synthesis

Mathematics and statistics provide the quantitative framework for all microbial science. Growth kinetics describe population dynamics; enzyme kinetics and metabolic modeling describe cellular physiology; ecological statistics describe community structure; epidemiological models describe disease transmission; stochastic processes describe noise and randomness; and bioinformatics provides the computational tools for analysis. These quantitative methods are essential for interpreting experimental data, predicting microbial behaviour, and understanding emergent properties of microbial systems.

## Cross-References

- Chapter 7 (Cell Theory and Growth Kinetics; MMC-01-007)
- Chapter 48 (Microbial Growth, Division, Differentiation; MMC-09-048)
- Chapter 50–54 (Microbial Nutrition and Metabolism; MMC-10-050 to MMC-10-054)
- Chapter 59–60 (Systems Biology; MMC-11-059, MMC-11-060)
- Chapter 61–62 (Microbial Ecology; MMC-12-061, MMC-12-062)
- Chapter 110–112 (Microbial Bioinformatics; MMC-23-110 to MMC-23-112)
- Part XXIX sibling chapters: CH136 (Chemistry and Biochemistry), CH137 (Physics and Physical Biology)

## References / Further Reading

- Monod, J. (1949). *The Growth of Bacterial Cultures*. Annual Reviews.
- Bailey, J. E., & Ollis, D. F. (1986). *Biochemical Engineering Fundamentals* (2nd ed.). McGraw-Hill.
- Legendre, P., & Legendre, L. (2012). *Numerical Ecology* (3rd ed.). Elsevier.
- Keeling, M. J., & Rohani, P. (2008). *Modeling Infectious Diseases in Humans and Animals*. Princeton University Press.
- Gillespie, D. T. (1977). "Exact stochastic simulation of coupled chemical reactions." *J. Phys. Chem.*, 81, 2340–2361.
- Alon, U. (2006). *An Introduction to Systems Biology*. Chapman & Hall/CRC.
