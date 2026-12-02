---
domain_id: STAT-30-117
title: Foundational Open Problems in Probability and Statistics
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p28-30
keywords: [open problems, probability theory, stochastic processes, stochastic analysis, infinite-dimensional probability, random structures, inference foundations, unsolved problems]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/30_RESEARCH_FRONTIERS/CH117_FOUNDATIONAL_OPEN_PROBLEMS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Foundational Open Problems in Probability and Statistics

## Abstract

This chapter catalogs foundational open problems in probability theory and statistics — questions at the boundary of what is currently known. The problems span: the foundations of conditional probability and stochastic processes; infinite-dimensional probability and random structures; the stochastic analysis of interacting systems; and the foundations of statistical inference — what can be learned, at what rate, under what assumptions, and with what computational cost. Some problems are famous and old (the existence of nonmeasurable sets, the foundations of conditional probability, the metric geometry of Gaussian free field); others are emerging (statistical-to-computational gaps, the geometry of neural network loss landscapes, the statistical mechanics of deep learning). The chapter distinguishes [ESTABLISHED] problems (known to be open with documented attempts) from [EMERGING] frontiers (newly posed) and [CONTESTED] questions (where the field disagrees about whether they are well-posed).

## Keywords

Open problems, probability foundations, stochastic processes, infinite-dimensional probability, random structures, interacting particle systems, inference foundations, unsolved problems.

## 1. Foundations of Probability Theory

**The continuum hypothesis and measure theory.** The continuum hypothesis (CH) is independent of ZFC (Gödel 1940; Cohen 1963); its status affects the foundations of measure theory — under CH, certain pathological sets exist that complicate measure-theoretic probability; Solovay's model (1970) shows that all sets of reals can be Lebesgue measurable if one drops the axiom of choice — a radical but consistent alternative foundation. Whether statistics should commit to ZFC+AC or to weaker systems is a foundational question [CONTESTED]. Canonical references: Jech, *Set Theory* (2003); Solovay (1970); Billingsley (1995, Appendix).

**Nonmeasurable sets and the axiom of choice.** The Vitali set is non-Lebesgue-measurable; the Banach–Tarski paradox decomposes a ball into pieces and reassembles two copies — both rely on the axiom of choice. Probability theory sidesteps nonmeasurability by restricting to measurable sets, but the philosophical question — is probability well-defined for all events or only measurable ones? — remains open [CONTESTED]. Canonical references: Billingsley (1995); Oxtoby, *Measure and Category* (1980).

**The foundations of conditional probability.** Conditional probability given probability-zero events is subtle: the Borel–Kolmogorov paradox shows that conditional distributions given null events are not unique without regular conditional probabilities; disintegration theorems provide existence under standard conditions, but the philosophical interpretation — what does P(A|B) mean when P(B)=0? — remains contested (Popper's propensity vs subjective Bayesianism vs frequentism). Canonical references: Kolmogorov (1933); Billingsley (1995); Hájek, *Interpretation of Probability* (2019).

**Algorithmic randomness.** Kolmogorov complexity, Martin-Löf randomness, Schnorr randomness, and computable randomness provide different notions of "random" for infinite sequences; the relationship between algorithmic randomness and measure-theoretic probability is a rich field; whether physical randomness is algorithmically random is an open question at the intersection of physics and computation; algorithmic statistics — the theory of compression and prediction — connects randomness to learning (Li & Vitányi 2019). Canonical references: Downey & Hirschfeldt (2010); Li & Vitányi (2019); Nies, *Computability and Randomness* (2009).

## 2. Stochastic Processes and Stochastic Analysis

**The KPZ universality class.** The Kardar–Parisi–Zhang equation describes interface growth; its solution theory (Hairer 2014, theory of regularity structures) was a major breakthrough; the KPZ fixed point and its universality — the conjecture that many growth models converge to the same scaling limit — remains partially open; the Baik–Deift–Johansson theorem (1999) proved KPZ fluctuations for longest increasing subsequences. Canonical references: Hairer (2014, *Inventiones*); Corwin (2012) survey; Quastel & Spohn (2015).

**Interacting particle systems.** The exclusion process, contact process, voter model, and zero-range process exhibit rich phase transitions; the upper critical dimension for the contact process is a famous open problem (believed to be 4 or 6 — [CONTESTED]); the scaling limit of the exclusion process to the stochastic Burgers equation (Gubinelli & Perkowski 2020) resolved a long-standing conjecture; the KPZ equation's connection to the exclusion process remains an active area. Canonical references: Liggett, *Interacting Particle Systems* (1985); Durrett (1999) *Ten Lectures on Particle Systems*; Gubinelli & Perkowski (2020).

**Random planar maps and Liouville quantum gravity.** Random planar maps (uniform triangulations, quadrangulations) converge to the Brownian map (Le Gall & Miermont 2011); Liouville quantum gravity (LQG) provides a continuous theory of random surfaces (Duplantier, Miller & Sheffield 2014); the relationship between LQG and random planar maps — the mating-of-trees construction (Dukes & Miller) — is an active area; the KPZ relation connects LQG exponents to Euclidean ones. Canonical references: Le Gall (2006); Miller & Sheffield (2016); Duplantier, Miller & Sheffield (2014).

**The stochastic heat equation and singular SPDEs.** Hairer's theory of regularity structures (2014) provides a general framework for singular SPDEs; the dynamical Φ⁴ model, sine-Gordon model, and KPZ equation are now well-posed; the construction of the Euclidean φ⁴₃ quantum field theory via regularity structures (Hairer 2015) resolved a decades-old problem; singular SPDEs in statistical mechanics — the Ising model at criticality — connect to conformal field theory; the relationship between regularity structures and renormalization group methods is an active area. Canonical references: Hairer (2014); Hairer (2015) on φ⁴₃; Gubinelli, Imkeller & Perkowski (2015) on paracontrolled distributions.

**Branching processes and population dynamics.** Branching processes with immigration, branching random walks, and superprocesses model population dynamics and phylogenetics; the extinction probability and long-term behavior are well-understood in simple cases; branching processes with spatial structure and selection are active research areas; the connection to coalescent theory (Kingman 1982) and to phylogenetic inference is an open frontier; multitype branching processes model structured populations; the branching property (independence of descendants) is a strong assumption that fails in many applications. Canonical references: Athreya & Ney, *Branching Processes* (1972); Lambert (2005) on branching processes in varying environments; Berestycki, *Branching Brownian Motion and Related Models* (2017).

## 3. Infinite-Dimensional Probability and Random Structures

**The geometry of Gaussian processes.** The Gaussian free field (GFF) is the canonical log-correlated Gaussian field; its geometry — thick points, exceptional sets, Liouville measure — is an active area; the GFF is the scaling limit of the discrete GFF on lattices; the relationship between the GFF and Liouville quantum gravity is central to modern probability. Canonical references: Sheffield (2007) on GFF; Berestycki (2017) survey on GFF geometry.

**Random matrices and free probability.** Wigner matrices, Wishart matrices, and β-ensembles have universal spectral properties; free probability (Voiculescu 1985) provides the asymptotic framework; the Baik–Ben Arous–Péché transition describes outlier eigenvalues; applications to statistical inference — spiked covariance models, PCA in high dimensions — are active. Canonical references: Anderson, Guionnet & Zeitouni, *An Introduction to Random Matrices* (2010); Biane, Goodshall & Speicher (eds.), *Free Probability Theory* (2005); Johnstone (2001) on spiked covariance.

**Optimal transport and Wasserstein geometry.** Optimal transport (Monge 1781; Kantorovich 1942) provides a geometric framework for probability measures; the Wasserstein space is a metric space of measures; Brenier's theorem (1991) gives optimal transport maps as gradients of convex functions; applications to statistics — Wasserstein barycenters, distributional regression, generative modeling — are growing; the geometry of Wasserstein space remains incompletely understood [EMERGING]. Canonical references: Villani, *Optimal Transport: Old and New* (2009); Peyré & Cuturi, *Computational Optimal Transport* (2019).

**Exchangeable structures and graph limits.** Graphons (Lovász & Szegedy 2006) provide limits of dense graph sequences; exchangeable random structures (Aldous 1981; Kallenberg 2005) unify probability and combinatorics; the Aldous–Hoover theorem represents exchangeable arrays; applications to network statistics and relational data are growing; sparse graph limits (Borgs, Chayes, Lovász, Sós & Vesztergombi 2006/2008) extend the framework to sparse graphs; graphon estimation from data is an active area. Canonical references: Lovász, *Large Networks and Graph Limits* (2012); Kallenberg (2005); Diaconis & Janson (2008) on graph limits; Borgs et al. (2008) on sparse graph limits.

## 4. Foundations of Statistical Inference

**The foundations of hypothesis testing.** Neyman–Pearson theory (1933) provides the optimality framework for simple hypotheses; composite hypotheses require generalized likelihood ratio tests (Wilks 1938); minimax testing (Lehmann 1986); the choice of null hypothesis — Fisher's significance testing vs Neyman–Pearson's decision theory — remains philosophically contested [CONTESTED]; the American Statistical Association's 2016 statement on p-values and the 2019 special issue on "statistical inference in the 21st century" reflect ongoing debate; the replication crisis has intensified scrutiny of testing practice; selective inference and post-selection validity are active research areas. Canonical references: Lehmann & Romano (2005); Wasserstein & Lazar (2016, *ASA Statement on p-values*); Mayo (2018); Open Science Collaboration (2015) on replication.

**The foundations of Bayesian inference.** Subjective vs objective Bayesianism; the Dutch book argument (Ramsey 1926; de Finetti 1974) for coherence; Savage's axioms (1954) for expected utility; the reference-prior framework (Berger & Bernardo 1992); the ongoing debate about whether Bayesian methods require subjective priors or can be objective. Canonical references: Berger (1985); Bernardo & Smith (2009); Hájek (2019).

**The foundations of causal inference.** Potential outcomes (Neyman 1923; Rubin 1974); structural causal models (Pearl 2000); the identification problem — when are causal effects identifiable from observational data? — is solved in many cases but open in others (e.g., mediation with unmeasured confounding, transportability across populations); the relationship between causal discovery and causal identification is an active area. Canonical references: Pearl (2009); Imbens & Rubin (2015); Hernán & Robins (2020).

**Statistical learning theory limits.** PAC learning (Valiant 1984); VC theory (Vapnik & Chervonenkis 1971); Rademacher complexity; uniform convergence; the no-free-lunch theorems (Wolpert 1996); the question of whether deep learning can be explained by classical SLT is open — the double-descent phenomenon (Belkin et al. 2019) suggests new theory is needed; the relationship between neural network architectures and statistical complexity is not understood; adversarial examples reveal that standard generalization theory does not capture robustness. Canonical references: Vapnik (1998); Mohri et al. (2018); Zhang et al. (2021) on understanding deep learning; Szegedy et al. (2014) on adversarial examples.

**Applied inference foundations.** Missing-data mechanisms — the MNAR problem is fundamentally unidentifiable without additional assumptions; nonresponse in surveys — the mechanism is unknown and possibly nonignorable; model selection consistency — when does AIC/BIC/CV select the "true" model? (Shibata 1981; Leeb & Pötscher 2005); post-selection inference — valid inference after data-driven selection (Leeb & Pötscher 2005; Berk et al. 2013); selective inference (Fithian, Sun & Taylor 2014); these are the practical foundations that applied statisticians confront daily. Canonical references: Little & Rubin (2019); Leeb & Pötscher (2005); Berk et al. (2013); Fithian, Sun & Taylor (2014).

## 5. Emerging Open Problems [EMERGING]

**Statistical-to-computational gaps.** Some problems are statistically possible but computationally hard: planted clique, sparse PCA, tensor decomposition, certain inference problems in high dimensions; the conjecture that computational hardness is fundamental — not just a limitation of current algorithms — is supported by average-case complexity results (Brennan & Bresler 2020; Hopkins 2018) but not fully proven. Canonical references: Wainwright (2019); Brennan & Bresler (2020); Hopkins (2018) on the statistical-computational tradeoff.

**The statistical mechanics of deep learning.** Why do overparameterized networks generalize? The loss landscape geometry, implicit regularization of gradient descent, grokking (Power et al. 2022), and the relationship between neural networks and Gaussian processes (Neal 1996; Jacot, Gabriel & Hongler 2018) are active research areas; a unified theory remains elusive. Canonical references: Jacot, Gabriel & Hongler (2018) on neural tangent kernels; Belkin et al. (2019); Power et al. (2022) on grokking.

**Causal inference at scale.** Causal discovery from observational data; transportability of causal effects across populations; causal inference with network interference; causal inference in time series; the integration of causal inference with machine learning (causal forests, double machine learning) is growing but the theoretical foundations are incomplete; causal representation learning — learning causal variables from high-dimensional data — is an [EMERGING] frontier; invariant causal prediction (Peters, Bühlmann & Meinshausen 2016) uses environment invariance for causal discovery. Canonical references: Pearl (2009); Chernozhukov et al. (2018); Bareinboim & Pearl (2016); Peters, Bühlmann & Meinshausen (2016, *J. Royal Stat. Soc. B*).

**Uncertainty quantification for complex systems.** UQ for climate models, epidemiological models, economic models, and AI systems; calibration of probabilistic forecasts; the propagation of uncertainty through nonlinear systems; the relationship between aleatoric and epistemic uncertainty is not always clear; verification and validation (V&V) of computational models is a growing discipline; Bayesian calibration of computer models (Kennedy & O'Hagan 2001) provides a framework but scales poorly to high-dimensional simulators. Canonical references: Smith (2013) on UQ; O'Hagan (2006) on Bayesian UQ; Kennedy & O'Hagan (2001).

## 6. Contested Questions [CONTESTED]

**Frequentist vs Bayesian foundations.** Whether inference should be based on sampling distributions (frequentist) or posterior probabilities (Bayesian) is a century-old debate; the two paradigms answer different questions; pragmatists use both; the philosophical foundations remain contested. Canonical references: Efron (1986) "Why isn't everyone a Bayesian?"; Berger (2000) on Bayesian-frequentist reconciliation.

**The role of the likelihood principle.** Whether all evidence is in the likelihood (Birnbaum 1962) or whether sampling designs matter (Neyman) is contested; the principle implies that stopping rules and experimental designs should not affect inference — a conclusion many frequentists reject. Canonical references: Birnbaum (1962); Mayo (2018).

**The interpretation of probability.** Whether probability is objective (frequentist, propensity) or subjective (Bayesian, logical) is a foundational question; the interpretation affects what probability statements mean; the corpus treats probability as a mathematical model of uncertainty — the interpretation is left to philosophy (Part XXIII). Canonical references: Hájek (2019); Jaynes (2003) on probability as extended logic.

## 7. Problem Profiles: Detailed Expositions of Selected Open Problems

**The foundations of Bayesian inference: what is a prior?** The Bayesian program requires a prior distribution, but the choice of prior remains philosophically contested: subjective Bayes (de Finetti, Savage) grounds priors in personal belief; objective Bayes (Jeffreys, Berger) seeks priors with desirable frequentist properties; reference priors (Bernardo, Berger–Bernstein) maximize information gain; empirical Bayes estimates priors from data. The open problem is whether these approaches can be unified or whether they answer different questions. Recent work on *probability as logic* (Jaynes) and *imprecise probability* (Walley, Bernard) suggests the question may be ill-posed — perhaps there is no single correct prior, only priors appropriate to different contexts. The practical consequence: Bayesian inference is always conditional on prior choices, and the sensitivity of conclusions to those choices must be reported — a demand that frequentist methods do not face.

**The foundations of hypothesis testing: what is a p-value?** The p-value — the probability of data as or more extreme than observed under $H_0$ — is simultaneously the most used and most criticized statistical quantity. The ASA's 2016 statement (Wasserstein & Lazar) warned against mechanical thresholding; the American Statistical Association's 2019 "moving to a world beyond p<0.05" called for estimation and uncertainty quantification over dichotomous decisions. The open problem is whether hypothesis testing can be reformed (e.g., via e-values, Bayes factors, or estimation-first approaches) or whether it is fundamentally flawed. The recent development of *e-values* and *e-processes* — anytime-valid alternatives to p-values that remain valid under optional stopping — offers a promising direction, but adoption is slow.

**High-dimensional inference: when does $p \gg n$ work?** Classical asymptotics assume $p$ fixed and $n \to \infty$; modern applications have $p$ comparable to or exceeding $n$. The statistical question — when can consistent estimation, valid inference, and prediction be achieved in high dimensions — has partial answers: sparsity (few nonzero coefficients), low-rank structure, and certain random-design assumptions suffice for lasso and related methods. But the theory is incomplete: adaptive inference (estimating which coefficients are nonzero), post-selection inference (valid confidence intervals after selection), and inference under model misspecification remain open. The double-descent phenomenon — where test error decreases as model complexity exceeds sample size — challenges classical bias-variance intuition and lacks complete theoretical explanation.

**Causal inference from observational data: how far can we go?** The potential-outcomes framework provides the language for causal inference, but identification requires assumptions (unconfoundedness, positivity, consistency) that are untestable. The open problem is how far observational causal inference can be pushed: when are the assumptions plausible? When do they fail? How sensitive are conclusions to violations? Recent work on *sensitivity analysis* (Cinelli & Hazlett), *instrumental variables* (with weaker assumptions), and *causal forests* (heterogeneous treatment effects) extends the frontier, but the fundamental limitation — that causal effects are not identified without assumptions — remains.

## 8. Problem Profiles: Advanced and Emerging Open Problems

**Federated and privacy-preserving inference.** The statistical challenge of learning from distributed data without centralizing it — motivated by privacy regulations (GDPR), competitive constraints, and data sovereignty — has produced federated learning, secure multi-party computation, and differential privacy. The open problem is the *privacy-utility tradeoff*: how much statistical efficiency must be sacrificed for privacy guarantees? Differential privacy provides formal guarantees but at a cost to accuracy; federated learning avoids data centralization but is vulnerable to gradient leakage and model inversion attacks. The theoretical framework for quantifying this tradeoff — and for designing estimators that are both private and efficient — is incomplete.

**Conformal prediction under distribution shift.** Conformal prediction provides distribution-free prediction sets with finite-sample coverage guarantees under exchangeability — a remarkably strong result. But the guarantee fails under distribution shift (covariate shift, label shift, temporal drift). The open problem is how to maintain coverage guarantees when the test distribution differs from the training distribution: weighted conformal prediction, adaptive conformal inference, and robust conformal methods offer partial solutions, but the theory is incomplete. This is critical for deployment in changing environments (medical diagnostics, financial forecasting, autonomous systems).

**The foundations of deep learning: why does it work?** Deep neural networks achieve remarkable empirical performance despite having more parameters than training data — a phenomenon that classical statistical theory cannot explain. Recent work on NTK, implicit regularization, and the lottery ticket hypothesis offers partial explanations, but no complete theory exists. The open problem is whether deep learning's success is a consequence of specific inductive biases (architecture, optimization, data augmentation) or a more general phenomenon that applies to other model classes. The answer has implications for whether the success can be replicated, understood, and trusted.

**Quantum statistics: probability beyond classical.** Quantum mechanics uses a non-commutative probability theory that violates classical axioms (e.g., the distributive law fails for incompatible observables). Extending classical statistical inference to quantum systems — quantum state tomography, quantum hypothesis testing, quantum parameter estimation — requires new mathematical foundations. The quantum Cramér–Rao bound provides a lower bound on estimation precision, but the statistical theory is less developed than classical estimation theory. The open problem is whether quantum statistics can be developed to the same level of rigor as classical statistics — and whether the insights transfer back to classical problems.

## 9. Meta-Problems: How Open Problems Are Prioritized and Solved

**The role of benchmarks.** Statistical progress is often driven by benchmarks — standardized datasets and evaluation metrics that allow comparison of methods. But benchmarks can be gamed (overfitting to the test set), may not reflect real-world complexity, and can entrench existing paradigms. The open problem is how to design benchmarks that are both rigorous and representative — and how to avoid the Goodhart's law problem where a measure ceases to be a good measure when it becomes a target.

**The theory-practice gap.** Many statistical methods with strong theoretical guarantees perform poorly in practice (e.g., high-dimensional asymptotics assume conditions rarely met), while methods with weak theoretical foundations perform excellently (e.g., deep learning). The open problem is how to close this gap: either by developing theory that matches practice, or by developing practice that respects theory. The recent emphasis on *practical* statistical methodology — methods that work well on real data, with honest uncertainty quantification — suggests the field is moving toward a more pragmatic stance.

**The role of computation.** Modern statistics is inseparable from computation: algorithms, software, and hardware constrain what is feasible. The open problem is how to develop statistical theory that accounts for computational constraints — e.g., algorithms that are both statistically efficient and computationally tractable, or inference methods that are valid under approximate computation. This is an emerging area with no established framework.

## 10. Problem Profiles: Statistical–Computational Gaps and Emerging Interfaces

**The statistical–computational gap.** Many statistically optimal procedures are computationally intractable: exact Bayesian model averaging over all subsets, full nonparametric MLE in high dimensions, exact multiple-testing corrections under arbitrary dependence. The open problem is characterizing when polynomial-time algorithms achieve statistically optimal rates — the "statistical–computational gap" literature (Brennan & Bresler 2020; Wainwright 2019) shows that for some problems (e.g., sparse PCA, tensor decomposition), no known polynomial algorithm achieves the minimax rate, suggesting either computational hardness or the need for new algorithms. Distinguishing genuine hardness from algorithmic limitation is itself an open problem.

**Inference under model misspecification.** Classical inference assumes the model is correctly specified; real data rarely satisfy this. Recent work on *robust inference* (Huber, Hampel), *misspecification-robust* standard errors (White, Liang–Zeger), and *agnostic learning* provides partial solutions, but the theory is incomplete. The open problem is developing inference procedures that remain valid under arbitrary misspecification — or that explicitly quantify the sensitivity of conclusions to model choice. This connects to Chapter 023's philosophy of statistics and to the multiverse-analysis literature.

**The role of causality in statistical theory.** Causal inference requires assumptions (unconfoundedness, positivity, consistency) that are untestable; the potential-outcomes framework provides the language but not the identification. The open problem is whether causal effects can be identified under weaker assumptions — e.g., using instrumental variables with weaker relevance conditions, or using negative controls to detect unmeasured confounding. Recent work on *causal sensitivity analysis* and *negative-control outcomes* extends the frontier, but the fundamental limitation remains.

## 11. The Role of Statistics in Scientific Discovery

Statistics is increasingly central to scientific discovery: GWAS, particle physics, climate modeling, drug discovery, and materials science all rely on statistical methods. The open problem is how to make statistics more effective for discovery — how to design experiments that maximize information, how to analyze data that are complex and high-dimensional, and how to quantify uncertainty in ways that support scientific conclusions. This requires not just methodological advances but also cultural change — a shift from hypothesis testing to estimation, from p-values to uncertainty quantification, and from single analyses to multiverse analysis. The deepest theme is that statistics is not just a tool for analyzing data but a framework for scientific reasoning under uncertainty — and its future depends on whether it can fulfill that role in an era of big data, complex models, and high-stakes decisions.

## Conclusion / Synthesis

The foundational open problems in probability and statistics are the frontier of the field: they mark the boundary between what is known and what is not. Some problems are technical (the geometry of the Gaussian free field, the scaling limit of interacting particle systems); others are philosophical (the interpretation of probability, the foundations of causal inference); others are computational (statistical-to-computational gaps, the statistical mechanics of deep learning); others are applied (post-selection inference, missing-data mechanisms, survey nonresponse). The corpus's research-frontier chapters (CH118, CH119, CH120) treat these problems in depth; this chapter maps the terrain and identifies where the foundations are still being built.

## Cross-References

- Chapter 117 (Foundational Open Problems; STAT-30-117)
- Chapter 118 (Advanced Statistical Research Frontiers; STAT-30-118)
- Chapter 119 (Emerging Computational Frontiers; STAT-30-119)
- Chapter 120 (Research Intelligence; STAT-30-120)
- Part XXIII "Philosophy/Foundations" (STAT-23-xxx range)
- Part XXV "Theorem/Proof Library" (STAT-25-xxx range)

## References / Further Reading

- Hairer, M. (2014). A theory of regularity structures. *Inventiones Mathematicae* 198, 269–504.
- Le Gall, J.-F., Miermont, G. (2011). Scaling limits of random trees and planar maps. *Probability Theory and Related Fields* 150, 239–288.
- Baik, J., Deift, P., Johansson, K. (1999). On the distribution of the length of the longest increasing subsequence of random permutations. *Journal of the AMS* 12, 1119–1178.
- Jacot, A., Gabriel, F., Hongler, C. (2018). Neural tangent kernel: convergence and generalization in neural networks. *NeurIPS*.
- Belkin, M., et al. (2019). Reconciling modern machine-learning practice and the classical bias-variance trade-off. *PNAS* 116, 15849–15854.
- Brennan, M., Bresler, G. (2020). Reducibility and statistical-computational gaps from secret leakage. *COLT*.
- Wainwright, M. J. (2019). *High-Dimensional Statistics: A Non-Asymptotic Viewpoint*. Cambridge.
- Hájek, A. (2019). *Interpretation of Probability*. Oxford.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge.
- Wasserstein, R. L., Lazar, N. A. (2016). The ASA's statement on p-values. *The American Statistician* 70, 129–133.
