---
domain_id: STAT-30-119
title: Emerging Computational Frontiers — Probabilistic Programming, Neural Estimation, Privacy-Preserving Inference, and Quantum Statistics
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p28-30
keywords: [probabilistic programming, differentiable programming, simulation-based inference, neural posterior estimation, neural likelihood, normalizing flows, diffusion models, federated inference, differential privacy, quantum statistics]
evidence_labels: [EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/30_RESEARCH_FRONTIERS/CH119_EMERGING_COMPUTATIONAL_FRONTIERS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Emerging Computational Frontiers — Probabilistic Programming, Neural Estimation, Privacy-Preserving Inference, and Quantum Statistics

## Abstract

This chapter catalogs the emerging computational frontiers of statistics — the areas where new computational paradigms are transforming statistical inference. The frontiers span: probabilistic programming languages that automate Bayesian inference; differentiable programming that unifies automatic differentiation with probabilistic models; simulation-based inference that replaces likelihoods with simulations; neural posterior/likelihood/ratio estimation that amortizes inference across datasets; normalizing flows and diffusion models for flexible density estimation; federated and privacy-preserving inference for distributed and sensitive data; and quantum statistics for quantum-enhanced inference. These frontiers are marked [EMERGING] — they are active research areas with rapid progress but incomplete theoretical foundations.

## Keywords

Probabilistic programming, differentiable programming, simulation-based inference, neural estimation, normalizing flows, diffusion models, federated learning, differential privacy, quantum statistics.

## 1. Probabilistic Programming

**The probabilistic programming paradigm.** Probabilistic programming languages (PPLs) allow users to specify generative models declaratively and perform Bayesian inference automatically; the PPL abstracts away the inference algorithm — users specify the model, the PPL handles the computation; the paradigm emerged from the recognition that Bayesian modeling is bottlenecked by implementation, not by statistical ideas; PPLs enable applied scientists to specify complex hierarchical models without writing inference algorithms. Canonical PPLs: Stan (Carpenter et al. 2017) with Hamiltonian Monte Carlo; PyMC (Salvatier, Wiecki & Fonnesbeck 2016); Turing.jl (Ge et al. 2018); NumPyro (Bingham et al. 2019); Edward (Tran et al. 2017); BUGS/JAGS (Lunn et al. 2000; Plummer 2003). Canonical references: Goodman & Stuhlmüller (2014) on probabilistic programming; Bingham et al. (2019); Carpenter et al. (2017).

**The inference engine abstraction.** PPLs separate model specification from inference: the model is a probabilistic program that defines a joint distribution; the inference engine performs posterior computation via MCMC, variational inference, or other methods; this separation enables rapid model prototyping and comparison. Canonical references: Goodman & Stuhlmüller (2014); Wingate, Stuhlmüller & Goodman (2011) on lightweight implementations.

**Differentiable probabilistic programming.** Modern PPLs integrate automatic differentiation: Stan's autodiff for HMC gradients; PyMC's PyTensor; Turing.jl's Zygote; NumPyro's JAX-based autodiff; the connection between probabilistic programming and deep learning — neural networks as probabilistic models, probabilistic models as neural networks. Canonical references: Bingham et al. (2019); Ge et al. (2018); Bradbury et al. (2018) on JAX.

**Applications of probabilistic programming.** Hierarchical models; time-series models; spatial models; causal inference; missing data; the PPL ecosystem enables applied Bayesian analysis at scale; the Stan ecosystem (rstan, cmdstan, brms, pystan, cmdstanpy) is the standard for serious Bayesian computation; probabilistic programming has been applied to epidemiological models, ecological models, economic models, and scientific simulators — the "likelihood-free" inference problem is being addressed by PPLs with embedded simulators. Canonical references: Carpenter et al. (2017); Gabry et al. (2019) on brms; Cranmer, Brehmer & Louppe (2020) on SBI.

## 2. Differentiable Programming and Automatic Differentiation

**Automatic differentiation.** Autodiff computes exact derivatives of programs by applying the chain rule systematically; forward-mode and reverse-mode autodiff; the foundation of gradient-based optimization in modern ML; the connection to probabilistic programming — gradients of log-densities for HMC; the connection to implicit differentiation — gradients through optimization and sampling. Canonical references: Baydin et al. (2018) on autodiff; Griewank & Walther, *Evaluating Derivatives* (2008).

**Differentiable programming for statistics.** Differentiable programming extends autodiff to arbitrary programs — including probabilistic programs, simulations, and numerical algorithms; the use of differentiable simulators for likelihood-free inference; the connection between differentiable programming and simulation-based inference; the emergence of differentiable programming languages (Julia's ChainRules, JAX, PyTorch autograd). Canonical references: Baydin et al. (2018); Innes (2018) on Flux.jl; Paszke et al. (2019) on PyTorch.

**Neural ODEs and continuous-time models.** Neural ordinary differential equations (Chen et al. 2018) parameterize ODEs with neural networks; the connection to stochastic differential equations; continuous-time models for time-series and dynamical systems; the use of neural ODEs for likelihood-free inference of dynamical systems; neural SDEs extend the framework to stochastic dynamics; the connection to physics-informed neural networks (Raissi, Perdikaris & Karniadakis 2019). Canonical references: Chen et al. (2018); Kidger, NeurIPS 2021 on neural SDEs; Raissi et al. (2019) on PINNs.

## 3. Simulation-Based Inference

**Likelihood-free inference.** When the likelihood is intractable — complex simulators, agent-based models, spatial models — simulation-based inference (SBI) replaces likelihood evaluation with simulation; approximate Bayesian computation (ABC) accepts parameter draws that produce simulated data close to observed; synthetic likelihood uses summary statistics; indirect inference uses auxiliary models; the connection to neural density estimation and to amortized inference. Canonical references: Beaumont, Zhang & Balding (2002); Wood (2010) on synthetic likelihood; Gourieroux, Monfort & Renault (1993) on indirect inference; Marin, Pudlo, Robert & Ryder (2012) on ABC advances.

**Neural posterior estimation.** Papamakarios & Murray (2016) introduced neural posterior estimation: train a neural network to approximate the posterior from simulated (θ, x) pairs; amortized inference — the network learns the posterior for all possible observations; the connection to normalizing flows for flexible posterior approximation. Canonical references: Papamakarios & Murray (2016); Greenberg, Nonnenmacher & Macke (2019) on automatic posterior transformation.

**Neural likelihood estimation.** Papamakarios, Sterratt & Murray (2019) introduced neural likelihood estimation: train a neural network to approximate the likelihood p(x|θ); the network learns the likelihood from simulated data; the connection to density estimation and normalizing flows. Canonical references: Papamakarios, Sterratt & Murray (2019).

**Neural ratio estimation and likelihood-free MCMC.** Hermans et al. (2020) introduced neural ratio estimation: train a classifier to distinguish simulated from observed data; the likelihood ratio is estimated via the classifier; the connection to density ratio estimation and two-sample testing. Canonical references: Hermans et al. (2020); Cranmer, Brehmer & Louppe (2020) on the frontier of SBI.

**Sequential Monte Carlo and particle methods.** SMC samplers (Del Moral, Doucet & Jasra 2006); sequential Monte Carlo for likelihood-free inference; particle MCMC (Andrieu, Doucet & Holenstein 2010); the connection to sequential Bayesian inference and online learning. Canonical references: Doucet, de Freitas & Gordon (2001); Andrieu, Doucet & Holenstein (2010).

## 4. Neural Estimation and Generative Models

**Normalizing flows.** Rezende & Mohamed (2015) introduced normalizing flows: invertible transformations that map simple distributions to complex ones; the change-of-variables formula provides exact density evaluation; applications to density estimation, variational inference, and generative modeling; the taxonomy of flows — autoregressive, coupling, continuous normalizing flows. Canonical references: Rezende & Mohamed (2015); Papamakarios et al. (2021) on normalizing flows; Kobyzev, Prince & Brubaker (2021) on normalizing flow review.

**Diffusion models.** Sohl-Dickstein et al. (2015) introduced diffusion models; Ho, Jain & Abbeel (2020) introduced DDPM; Song & Ermon (2019) introduced score-based generative models; diffusion models achieve state-of-the-art generative modeling; the connection to stochastic differential equations and score matching; the statistical foundations of diffusion models are an active research area. Canonical references: Ho, Jain & Abbeel (2020); Song & Ermon (2019); Song, Sohl-Dickstein & Kingma (2021) on score-based generative modeling.

**Energy-based models and score matching.** Energy-based models define unnormalized densities; score matching (Hyvärinen 2005) trains models to match the score function; denoising score matching (Vincent 2011); the connection to diffusion models and to contrastive divergence; the relationship between score matching and denoising autoencoders. Canonical references: Hyvärinen (2005); Vincent (2011); Song & Ermon (2019); Vincent (2011) on denoising autoencoders.

**Variational autoencoders and latent variable models.** VAEs (Kingma & Welling 2014) learn latent variable models with amortized inference; the connection to variational inference and to generative modeling; extensions — β-VAE, VQ-VAE, hierarchical VAEs; the statistical foundations of VAEs are an active research area. Canonical references: Kingma & Welling (2014); Higgins et al. (2017) on β-VAE.

## 5. Privacy-Preserving and Federated Inference

**Differential privacy.** Dwork et al. (2006) introduced differential privacy: a formal guarantee that an algorithm's output is insensitive to any single individual's data; the privacy-utility trade-off; mechanisms — Laplace, Gaussian, exponential mechanism; composition theorems; applications to census data (Dwork et al. 2015; Abowd et al. 2018), medical data, and machine learning; the use of DP-SGD (Abadi et al. 2016) for private deep learning; the relationship between DP and statistical inference — DP adds noise to protect privacy but degrades statistical efficiency. Canonical references: Dwork & Roth (2014); Dwork, McSherry, Nissim & Smith (2006); Abowd et al. (2018) on census DP; Abadi et al. (2016) on DP-SGD.

**Federated learning and inference.** McMahan et al. (2017) introduced FedAvg: train models on decentralized data without centralization; secure aggregation (Bonawitz et al. 2017) uses cryptographic protocols; differential privacy for federated learning; the statistical foundations of federated inference — how to maintain calibration and uncertainty quantification in federated settings — is an active research area. Canonical references: McMahan et al. (2017); Kairouz et al. (2021); Bonawitz et al. (2017).

**Secure multi-party computation and homomorphic encryption.** Secure MPC for collaborative analysis without revealing individual data; homomorphic encryption for computation on encrypted data (Gentry 2009); the statistical foundations of privacy-preserving computation — how to perform valid inference without accessing raw data; the use of functional encryption and secure enclaves. Canonical references: Gentry (2009); Bogetoft et al. (2009) on secure multiparty computation.

## 6. Quantum Statistics and Quantum Machine Learning

**Quantum probability and quantum measurement.** Quantum mechanics generalizes classical probability: states are vectors in Hilbert space, observables are self-adjoint operators, measurements induce projection-valued measures; the Born rule replaces classical probability; Gleason's theorem characterizes quantum measures; quantum probability violates classical constraints (Bell inequalities). Canonical references: Nielsen & Chuang (2010); Holevo (1982).

**Quantum parameter estimation.** Quantum Fisher information (Helstrom 1967/1976; Holevo 1973) bounds parameter estimation precision — the quantum Cramér–Rao bound; quantum hypothesis testing has a noncommutative Neyman–Pearson theory; quantum tomography reconstructs states from measurement statistics; the relationship between quantum estimation and classical estimation is an active research area; quantum metrology achieves precision beyond classical limits using entanglement and squeezing; the use of quantum computers for statistical inference is an active research area. Canonical references: Helstrom (1976); Hayashi (2017); Paris (2009) on quantum estimation; Giovannetti, Lloyd & Maccone (2011).

**Quantum machine learning.** Quantum algorithms for machine learning — quantum kernel methods, quantum neural networks, quantum variational algorithms; the relationship between quantum and classical ML is an active research area; the potential quantum advantage for statistical inference is unproven [EMERGING]; quantum kernel methods use quantum computers to compute kernels that may be hard to compute classically; the relationship between quantum ML and quantum statistics is developing. Canonical references: Biamonte et al. (2017) on quantum ML; Schuld & Petruccione (2018); Ciliberto et al. (2018) on quantum kernel methods; Schuld, Sinayskiy & Petruccione (2015) on quantum ML review.

**Quantum-enhanced sensing and metrology.** Quantum metrology uses quantum states to achieve precision beyond classical limits; squeezed states, entangled states, and NOON states; the quantum Cramér–Rao bound is the fundamental limit; applications to gravitational-wave detection, atomic clocks, and biological sensing; the use of quantum sensors for statistical estimation of physical parameters. Canonical references: Giovannetti, Lloyd & Maccone (2011) on quantum metrology; Caves (1981) on squeezed states.

## 7. Emerging Directions and Open Problems

**Amortized inference and foundation models for statistics.** Amortized inference trains models that can perform inference for new datasets without retraining; foundation models for statistical inference — models that can perform multiple statistical tasks; the relationship between foundation models and statistical inference is an active research area [EMERGING]; the use of large language models for statistical analysis; the potential for foundation models to automate statistical workflows. Canonical references: Cranmer, Brehmer & Louppe (2020); Müller et al. (2022) on amortized Bayesian inference; Bommasani et al. (2021) on foundation models.

**Neural network interpretability and uncertainty.** Why do neural networks work? The statistical foundations of deep learning are incomplete; interpretability methods — saliency maps, SHAP, integrated gradients — provide post-hoc explanations; uncertainty quantification for neural networks — Bayesian neural networks, deep ensembles, conformal prediction; the relationship between interpretability and statistical inference is an active research area; the use of mechanistic interpretability to understand internal representations. Canonical references: Lipton (2018) on interpretability; Lundberg & Lee (2017) on SHAP; Olah et al. (2020) on mechanistic interpretability.

**Causal inference with neural networks.** Causal forests; neural causal models; the use of neural networks for causal discovery and causal effect estimation; the relationship between causal inference and representation learning; the challenge of maintaining causal validity in neural models; the use of neural networks for causal discovery from observational data. Canonical references: Wager & Athey (2018); Schölkopf et al. (2021) on causal representation learning; Xu et al. (2022) on causal discovery with neural networks.

**Statistical foundations of AI safety.** Uncertainty quantification for AI systems; robust inference under distribution shift; the statistical foundations of AI alignment; the relationship between statistical inference and AI safety is an emerging research area; the use of conformal prediction for safe deployment; the statistical foundations of adversarial robustness. Canonical references: Amodei et al. (2016) on AI safety; Hendrycks et al. (2021) on robustness; Angelopoulos & Bates (2021).

## 8. Emerging Directions: Detailed Expositions

**Neural network surrogates for likelihoods and posteriors.** Beyond SBI, neural networks are being used as universal function approximators for statistical objects: likelihoods (neural likelihood estimation), posteriors (neural posterior estimation), densities (normalizing flows, diffusion models), and even p-values (neural hypothesis testing). The statistical question is whether these learned objects preserve the properties that make classical statistical inference valid — calibration, coverage, consistency. Recent work on *conformalized* neural predictions (combining neural networks with conformal prediction for distribution-free coverage) and *Bayesian neural networks* (NNs with uncertainty quantification) suggests hybrid approaches may provide both flexibility and guarantees. The open problem is when neural surrogates can be trusted — when they match the true posterior/likelihood, and when they fail silently.

**Probabilistic programming at scale.** Probabilistic programming languages (Stan, PyMC, Turing, NumPyro) have democratized Bayesian inference, but they struggle with massive models and data. Recent work on *scalable probabilistic programming* — using variational inference, stochastic gradient MCMC, or distributed computing — attempts to scale PPLs to big data. The statistical challenge is maintaining inference quality under approximation: VI may be inaccurate, SGLD may be slow, distributed MCMC may have communication overhead. The open problem is whether PPLs can be both user-friendly and statistically rigorous at scale — a tension between accessibility and correctness.

**Graph neural networks for statistical inference on networks.** Network data (social networks, biological networks, citation networks) require specialized statistical methods: ERGMs, stochastic block models, latent space models. Graph neural networks (GNNs) provide a flexible alternative, learning node embeddings and predicting links/labels. The statistical question is whether GNNs can provide valid inference — uncertainty quantification for node labels, confidence intervals for network statistics, causal inference on networks. Recent work on *graph conformal prediction* and *Bayesian GNNs* attempts to address this, but the theory is incomplete. The open problem is whether GNNs can be made statistically principled — or whether they remain black-box predictors without inferential guarantees.

**Foundation models for statistics.** Large language models and vision-language models are being applied to statistical tasks: generating synthetic data, automating feature engineering, assisting with model specification, and even performing statistical reasoning. The statistical question is whether these models can be trusted for statistical inference — whether their outputs are calibrated, whether they respect statistical assumptions, whether they can be audited. Recent work on *LLM-based causal inference* and *LLM-generated synthetic data* suggests potential, but the statistical foundations are shaky. The open problem is how to integrate foundation models into statistical workflows without compromising rigor — a question that will become increasingly important as these tools mature.

## 9. Open Problems and Future Directions

**The role of computation in statistical theory.** Modern statistics increasingly treats computation as a resource to be allocated: MCMC chains, cross-validation folds, bootstrap replicates, and neural network training all consume compute. The statistical question — how to allocate compute optimally for inference — is emerging: adaptive MCMC, anytime-valid inference, and sequential experimental design all attempt to make compute allocation statistically principled. The theoretical framework for this — statistical decision theory under computational constraints — is underdeveloped.

**The role of uncertainty quantification.** Every statistical method produces estimates with uncertainty; the question is whether that uncertainty is accurately quantified. Classical methods provide confidence intervals and posterior distributions; modern methods (deep learning, SBI, GNNs) often lack principled uncertainty quantification. The open problem is how to extend UQ to these methods — conformal prediction, Bayesian neural networks, and ensemble methods offer partial solutions, but the theory is incomplete. This is critical for deployment in high-stakes settings where uncertainty must be honest.

**The role of reproducibility.** Statistical results are only as good as their reproducibility: can the analysis be replicated? Can the code be run? Are the data accessible? Modern statistics faces a reproducibility crisis — many published results cannot be replicated, and the causes are diverse (p-hacking, publication bias, computational complexity, data unavailability). The statistical response — pre-registration, open data, reproducible workflows, multiverse analysis — is necessary but insufficient; cultural change is also required. The open problem is how to make reproducibility the default rather than the exception.

## 10. Deep Dives: Simulation-Based Inference and Generative Models

**Neural posterior estimation in detail.** Simulation-based inference (SBI) addresses the problem of inference when the likelihood is intractable but the model can be simulated. Neural posterior estimation (NPE) trains a neural density estimator — typically a mixture density network or normalizing flow — on pairs $(\theta_i, x_i)$ where $\theta_i$ are parameters drawn from the prior and $x_i$ are simulated data. The trained network approximates $p(\theta \mid x)$ directly, enabling amortized inference: once trained, the posterior for any new observation is obtained by a single forward pass. The statistical challenges are calibration (does the learned posterior have correct coverage?), summary statistic selection (which features of the data matter?), and the curse of dimensionality (NPE struggles in high-dimensional parameter spaces). Recent work on *sequential NPE* (iteratively refining the proposal distribution) and *neural ratio estimation* (learning likelihood ratios for hypothesis testing) extends the framework.

**Generative models as statistical tools.** Generative models — VAEs, GANs, diffusion models, normalizing flows — learn to generate data from a learned distribution. For statistics, this provides: (1) synthetic data generation for privacy-preserving data sharing; (2) density estimation for anomaly detection; (3) imputation for missing data; (4) data augmentation for small samples. The statistical question is whether generative models preserve the statistical properties of the original data — whether synthetic data has the same distribution, whether imputed values are plausible, whether augmented data improves generalization. Recent work on *differentially private generative models* and *statistically consistent generative models* addresses these concerns, but the theory is incomplete.

**The role of computation in modern statistics.** Modern statistics is inseparable from computation: algorithms, software, and hardware constrain what is feasible. The open problem is how to develop statistical theory that accounts for computational constraints — e.g., algorithms that are both statistically efficient and computationally tractable, or inference methods that are valid under approximate computation. This is an emerging area with no established framework, but it is increasingly important as statistical problems grow in scale and complexity.

## 11. Detailed Expositions: Privacy-Preserving Inference and Quantum-Adjacent Methods

**Differential privacy for statistical estimation.** Differential privacy (DP) provides a formal guarantee that an algorithm's output reveals little about any individual record: the output distributions on datasets differing in one record are within $e^\epsilon$ of each other. For statistics, DP enables valid inference on sensitive data — but at a cost: the noise added for privacy degrades accuracy, and the privacy budget $\epsilon$ must be allocated across queries. The statistical challenge is designing estimators that are both private and efficient: the Laplace mechanism adds noise calibrated to sensitivity; the Gaussian mechanism uses smooth sensitivity; and recent work on *private hypothesis testing* and *private confidence intervals* extends DP beyond point estimation. The open problem is the privacy-utility frontier: how much accuracy must be sacrificed for a given privacy level, and can this frontier be characterized theoretically?

**Secure multi-party computation for statistics.** Secure computation allows multiple parties to jointly compute a function of their private inputs without revealing the inputs — enabling privacy-preserving statistical analysis across organizations (e.g., hospitals pooling data for medical research). The statistical challenge is that secure computation is computationally expensive and often requires protocol-specific algorithms; recent work on *homomorphic encryption* and *secret sharing* makes it more practical, but the statistical theory — how secure computation affects inference — is incomplete. The open problem is whether secure statistical inference can match the efficiency of centralized inference — or whether the privacy constraint fundamentally limits what can be learned.

**Quantum-inspired classical algorithms.** Quantum computing promises exponential speedups for certain problems, but practical quantum computers remain limited. Quantum-inspired classical algorithms — tensor networks, variational quantum circuits simulated classically — attempt to capture some quantum advantages without quantum hardware. For statistics, this connects to tensor-network methods for high-dimensional distributions and to the broader question of whether quantum-inspired approaches can improve classical statistical inference. The statistical challenge is understanding when quantum-inspired methods provide genuine advantages — and when they are merely classical algorithms with quantum motivation.

## 12. Synthesis: The Computational Frontier of Statistics

The computational frontier of statistics is defined by the tension between flexibility and rigor: modern methods (deep learning, simulation-based inference, probabilistic programming) offer unprecedented flexibility but often lack the theoretical guarantees that classical methods provide. The open problems are substantial: theoretical foundations for deep learning remain incomplete; uncertainty quantification for complex models is an active research area; and the role of computation in statistical theory — how algorithms constrain what is feasible — is only beginning to be understood. This chapter has mapped the emerging directions; the corpus's computational chapters (Part XVI) and learning chapters (Part XV) treat the methods in depth, and Part XXX identifies the open frontiers that will shape the field's future.

## Conclusion / Synthesis

The emerging computational frontiers represent the next generation of statistical methodology: probabilistic programming automates Bayesian inference; differentiable programming unifies optimization and probability; simulation-based inference handles intractable likelihoods; neural estimation amortizes inference; generative models learn flexible distributions; privacy-preserving methods enable inference on sensitive data; quantum statistics extends inference to quantum systems. These frontiers are marked [EMERGING] — they are active research areas with rapid progress but incomplete theoretical foundations. The research-intelligence chapter (CH120) maps the community and trends; the foundational open problems (CH117) identify where the foundations are still being built.

## Cross-References

- Chapter 119 (Emerging Computational Frontiers; STAT-30-119)
- Chapter 117 (Foundational Open Problems; STAT-30-117)
- Chapter 118 (Advanced Statistical Research Frontiers; STAT-30-118)
- Chapter 120 (Research Intelligence; STAT-30-120)
- Part XVI "Computational Statistics" (STAT-16-xxx range)
- Part XX "High-Dimensional/Modern" (STAT-20-xxx range)

## References / Further Reading

- Goodman, N. D., Stuhlmüller, A. (2014). The design and implementation of probabilistic programming languages. *NIPS Workshop*.
- Carpenter, B., et al. (2017). Stan: A probabilistic programming language. *JSS* 76(1).
- Salvatier, J., Wiecki, T. V., Fonnesbeck, C. (2016). Probabilistic programming in Python using PyMC3. *PeerJ Computer Science* 2, e55.
- Bingham, E., et al. (2019). Pyro: Deep universal probabilistic programming. *JMLR* 20, 1–6.
- Rezende, D., Mohamed, S. (2015). Variational inference with normalizing flows. *ICML*.
- Papamakarios, G., Murray, I. (2016). Fast epsilon-free inference of simulation models with Bayesian conditional density estimation. *NeurIPS*.
- Papamakarios, G., Sterratt, D., Murray, I. (2019). Sequential neural likelihood. *ICLR*.
- Hermans, J., et al. (2020). Likelihood-free MCMC with amortized approximate ratio estimators. *ICML*.
- Ho, J., Jain, A., Abbeel, P. (2020). Denoising diffusion probabilistic models. *NeurIPS*.
- Song, Y., Ermon, S. (2019). Generative modeling by estimating gradients of the data distribution. *NeurIPS*.
- Dwork, C., Roth, A. (2014). The algorithmic foundations of differential privacy. *Foundations and Trends in Theoretical Computer Science* 9(3–4), 211–407.
- McMahan, B., et al. (2017). Communication-efficient learning of deep networks from decentralized data. *AISTATS*.
- Nielsen, M. A., Chuang, I. L. (2010). *Quantum Computation and Quantum Information*. Cambridge.
- Helstrom, C. W. (1976). *Quantum Detection and Estimation Theory*. Academic Press.
- Biamonte, J., et al. (2017). Quantum machine learning. *Nature* 549, 195–202.
