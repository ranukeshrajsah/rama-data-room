---
domain_id: STAT-29-116
title: Statistics and Computation — Computer Science, AI, Machine Learning, Data Science, and Scientific Computing; Unified Conceptual Synthesis
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p28-30
keywords: [computational statistics, machine learning, data science, information retrieval, distributed computing, scientific computing, social simulation, cybersecurity, unified synthesis, randomness, evidence, causation]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/29_INTERDISCIPLINARY_SYNTHESIS/CH116_STATISTICS_COMPUTATION_UNIFIED_SYNTHESIS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Statistics and Computation — Computer Science, AI, Machine Learning, Data Science, and Scientific Computing; Unified Conceptual Synthesis

## Abstract

This chapter has two parts. The first maps the relationship between statistics and computation: computer science provides the algorithms, hardware, and software infrastructure that make modern statistics possible; machine learning provides the prediction paradigm that complements statistical inference; data science is the applied synthesis of statistics, computation, and domain knowledge; information retrieval and search are statistical ranking problems; distributed and parallel computing scales inference to massive datasets; scientific computing provides numerical infrastructure; cybersecurity measurement applies statistical anomaly detection; and computational social science simulates social systems. The second part provides the unified conceptual synthesis of the entire corpus: randomness, probability, information, data, evidence, models, inference, estimation, uncertainty, prediction, explanation, causation, learning, generalization, and the limits of knowledge.

## Keywords

Computational statistics, machine learning, data science, information retrieval, distributed systems, scientific computing, social simulation, cybersecurity, unified synthesis.

## 1. Statistics and Computer Science

**Algorithmic foundations.** Computer science contributes the algorithmic substrate: algorithms for sorting, searching, hashing; data structures (trees, graphs, hash tables) for organizing data; computational complexity theory classifies problems by tractability (P, NP, randomized algorithms, average-case complexity); randomized algorithms use probability to speed computation (Monte Carlo methods, randomized sketching); streaming algorithms process data in one pass with sublinear memory. Canonical references: Cormen, Leiserson, Rivest & Stein, *Introduction to Algorithms* (2009); Mitzenmacher & Upfal, *Probability and Computing* (2017).

**Randomized algorithms and probabilistic data structures.** Bloom filters (Bloom 1970) use hash functions and probability for space-efficient membership testing; HyperLogLog estimates cardinality; count-min sketch estimates frequencies; locality-sensitive hashing enables approximate nearest neighbors; random projections (Johnson–Lindenstrauss 1984) reduce dimension; these are all statistical ideas implemented as algorithms. Canonical references: Mitzenmacher & Upfal (2017); Leskovec, Rajaraman & Ullman, *Mining of Massive Datasets* (2020).

**Computational complexity and statistical inference.** PAC learning (Valiant 1984) connects sample complexity to computational complexity; NP-hardness results constrain what can be computed efficiently; average-case complexity of statistical problems is an active area; the intersection of statistical and computational limits is studied in "computational-statistical gaps" (e.g., planted clique, sparse PCA). Canonical references: Valiant (1984); Wainwright (2019) on high-dimensional statistics; Brennan & Bresler (2020) on computational-statistical gaps.

**Database and data systems.** SQL query optimization; OLAP cubes for multidimensional aggregation; columnar storage; approximate query processing (AQP) uses sampling and sketches for fast approximate answers; database theory (relational algebra, normalization) underlies data preparation. Canonical references: Garcia-Molina, Ullman & Widom, *Database Systems* (2008); Moritz et al. (2017) on DBEst for approximate query processing.

## 2. Statistics and Machine Learning

**The statistical learning theory (SLT) bridge.** Machine learning is the computational implementation of statistical learning: supervised learning minimizes empirical risk with regularization; the bias–variance decomposition, VC dimension (Vapnik & Chervonenkis 1971), Rademacher complexity, PAC-Bayes bounds, and uniform convergence theory provide the statistical guarantees. Canonical references: Vapnik (1998); Bousquet, Boucheron & Lugosi (2004) on theory of ML; Mohri, Rostamizadeh & Talwalkar, *Foundations of Machine Learning* (2018).

**Deep learning as statistical modeling.** Neural networks are high-dimensional nonlinear regression models; stochastic gradient descent is an optimization algorithm with statistical properties; regularization (dropout, weight decay) prevents overfitting; the double-descent phenomenon (Belkin et al. 2019) challenges classical bias–variance; generalization theory for overparameterized models is an active research frontier (Part XXX). Canonical references: Goodfellow, Bengio & Courville, *Deep Learning* (2016); Zhang et al. (2021) on understanding deep learning; Belkin et al. (2019) on double descent.

**Ensembles and boosting.** Random forests (Breiman 2001), gradient boosting (Friedman 2001), bagging (Breiman 1996), stacking (Wolpert 1992) — ensemble methods combine multiple models to reduce variance; the statistical theory of ensembles connects to U-statistics, influence functions, and concentration inequalities. Canonical references: Hastie, Tibshirani & Friedman (2009); Bühlmann & van de Geer (2011).

**Unsupervised learning and representation.** Clustering (k-means, hierarchical, mixture models, spectral clustering); dimensionality reduction (PCA, t-SNE, UMAP); manifold learning; autoencoders and variational autoencoders; generative models (GANs, normalizing flows, diffusion models) — the statistical foundations of modern generative AI. Canonical references: Bishop (2006); Kingma & Welling (2014); Goodfellow et al. (2014); Ho, Jain & Abbeel (2020); Papamakarios et al. (2021).

**Reinforcement learning and bandits.** Multi-armed bandits (Thompson 1933; Lai & Robbins 1985) balance exploration and exploitation; contextual bandits for adaptive experiments; reinforcement learning (Sutton & Barto 2018) for sequential decision-making; the connection to statistics: bandit algorithms are sequential hypothesis tests; causal inference informs off-policy evaluation. Canonical references: Lai & Robbins (1985); Lattimore & Szepesvári, *Bandit Algorithms* (2020); Sutton & Barto (2018).

## 3. Statistics and Data Science

**Data science as applied statistics.** Data science is the applied synthesis of statistics, computer science, and domain expertise; the data-science workflow — data collection, cleaning, exploration, modeling, evaluation, deployment, monitoring — is the statistical workflow industrialized; data scientists use the same methods as statisticians but with different tooling and scale. Canonical references: Provost & Fawcett, *Data Science for Business* (2013); Wickham & Grolemund, *R for Data Science* (2017).

**The data-science stack.** Data ingestion (ETL, ELT); storage (data warehouses, data lakes); processing (Spark, Flink); analysis (SQL, Python, R); visualization (dashboards); deployment (APIs, MLOps). The stack separates concerns but statistics permeates every layer. Canonical references: vendor documentation; "data engineering" literature.

**Reproducibility and workflow.** Literate programming (Knuth 1984); notebooks (Jupyter, R Markdown); version control (git); containerization (Docker); workflow orchestration (Airflow, Prefect); experiment tracking (MLflow, W&B); the statistical crisis of reproducibility applies to data science workflows. Canonical references: Sandve et al. (2013); Rule et al. (2019) on ML reproducibility.

## 4. Statistics and Information Retrieval / Search

**Ranking and retrieval.** Information retrieval ranks documents by relevance to queries; the probabilistic retrieval model (Roberston & Sparck Jones 1976) uses term frequencies and inverse document frequencies — the TF-IDF weighting scheme; BM25 (Robertson et al. 1994/2009) is the standard ranking function; learning-to-rank uses supervised learning on click data. Canonical references: Manning, Raghavan & Schütze, *Introduction to Information Retrieval* (2008); Robertson & Zaragoza (2009) on BM25.

**Search engines and recommender systems.** Web search combines indexing, ranking, and personalization; recommender systems use collaborative filtering (matrix factorization Koren, Bell & Volinsky 2009; Funk 2006), content-based filtering, and hybrid methods; the Netflix Prize (2006–2009) demonstrated ensemble methods at scale; contextual bandits for exploration-exploitation in recommendations. Canonical references: Ricci, Rokach & Shapira (eds.), *Recommender Systems Handbook* (2011); Koren, Bell & Volinsky (2009).

**Text mining and NLP.** Topic models (LDA Blei, Ng & Jordan 2003); word embeddings (word2vec Mikolov et al. 2013; GloVe Pennington, Socher & Manning 2014); transformer architectures (Vaswani et al. 2017); large language models — the statistical modeling of language at scale; sentiment analysis; named entity recognition; the statistical foundations of NLP are distributional semantics and probabilistic language models. Canonical references: Jurafsky & Martin, *Speech and Language Processing* (2024); Manning & Schütze, *Foundations of Statistical Natural Language Processing* (1999).

## 5. Statistics and Distributed/Parallel Computing

**Distributed inference.** Federated learning (McMahan et al. 2017 FedAvg) trains models on decentralized data without centralization; secure aggregation (Bonawitz et al. 2017) uses cryptographic protocols; differential privacy for distributed data; distributed MCMC; variational inference for massive datasets (stochastic variational inference Hoffman et al. 2013); data-parallel and model-parallel training for deep learning. Canonical references: Kairouz et al. (2021) on federated learning advances; McMahan et al. (2017); Dwork & Roth (2014).

**High-performance computing.** GPU computing for Monte Carlo and deep learning; parallel MCMC; distributed data processing (MapReduce Dean & Ghemawat 2008; Spark Zaharia et al. 2012); HPC for scientific simulation; the intersection of statistics and supercomputing enables problems previously intractable. Canonical references: Dean & Ghemawat (2008); Zaharia et al. (2012).

## 6. Statistics and Scientific Computing

**Numerical methods.** Numerical integration (quadrature, Monte Carlo); numerical differentiation; solving differential equations (ODEs, PDEs, SDEs); optimization algorithms; these provide the computational tools for statistical computation — likelihood maximization, posterior sampling, bootstrap. Canonical references: Press et al., *Numerical Recipes*; Golub & Van Loan (2013); Nocedal & Wright (2006).

**Scientific computing for statistics.** Automatic differentiation (autodiff) for gradient computation — the foundation of modern ML; probabilistic programming languages (Stan, PyMC, Turing.jl) for Bayesian computation; symbolic computation for deriving likelihoods; compiler optimization for statistical code. Canonical references: Baydin et al. (2018) on automatic differentiation; Carpenter et al. (2017) on Stan.

**Uncertainty quantification in scientific computing.** Polynomial chaos expansion (Xiu & Karniadakis 2002); surrogate modeling (Gaussian processes, polynomial chaos); Bayesian calibration of computer models; multi-fidelity methods; verification and validation (V&V) of computational models — the statistical foundations of trustworthy simulation. Canonical references: Santner, Williams & Notz (2003); Kennedy & O'Hagan (2001) on calibration of computer models.

## 7. Statistics and Cybersecurity

**Anomaly detection.** Statistical anomaly detection for network intrusion, fraud detection, and insider threats; one-class classification; change-point detection; robust statistics for contaminated data; false-positive/false-negative trade-offs in security alerts. Canonical references: Chandola, Banerjee & Kumar (2009) on anomaly detection; Barnett & Lewis, *Outliers in Statistical Data* (1994).

**Privacy and security measurement.** Differential privacy for data releases; secure multi-party computation for collaborative analysis; homomorphic encryption for computation on encrypted data; the statistical foundations of privacy-preserving data analysis. Canonical references: Dwork & Roth (2014); Gentry (2009) on homomorphic encryption.

**Security metrics and risk assessment.** Quantitative risk assessment; attack graphs; vulnerability scoring systems; statistical models of security incidents; cyber-insurance pricing using actuarial methods. Canonical references: Hubbard & Seiersen, *How to Measure Anything in Cybersecurity Risk* (2016).

## 8. Statistics and Computational Social Science

**Agent-based models.** Simulate individual agents with heterogeneous behaviors; used for epidemic modeling, economic markets, social networks; calibration to empirical data; the intersection of statistics, game theory, and simulation. Canonical references: Epstein & Axtell, *Growing Artificial Societies* (1996); Bonabeau, *Agent-Based Modeling: Methods and Techniques for Simulating Human Systems* (2002).

**Computational social science.** Large-scale digital traces — social media, mobile phone records, web browsing — enable new forms of social measurement; computational social scientists combine statistical inference with NLP, network analysis, and causal inference; ethical concerns about privacy and consent are central. Canonical references: Lazer et al. (2009) on computational social science; Salganik, *Bit by Bit* (2018).

**Digital experiments.** Online field experiments (A/B tests) at scale; platform experiments for content ranking; the statistical design of digital experiments combines survey methodology with machine learning; ethical review for digital experiments is developing. Canonical references: Kohavi, Tang & Xu, *Trustworthy Online Controlled Experiments* (2020).

## 9. Unified Conceptual Synthesis

The disciplinary chapters above reveal a unified conceptual architecture underlying all of statistics and probability. This synthesis organizes the corpus's core themes:

**Randomness and determinism.** Probability models randomness under specified assumptions; determinism is the limiting case of degenerate distributions; the boundary between random and deterministic is philosophical (Part XXIII) but mathematically sharp — deterministic systems can produce statistically indistinguishable outputs (chaos, pseudorandomness); quantum mechanics suggests fundamental randomness at the physical level.

**Probability and information.** Entropy measures uncertainty; information measures surprise; mutual information measures dependence; the data-processing inequality (Cover & Thomas 2006) bounds information transformation; Fisher information is the local curvature of KL divergence — probability and information are dual perspectives on the same mathematical structure.

**Data, evidence, and inference.** Data are noisy observations; evidence is data interpreted through a model; inference extracts conclusions about unobserved quantities; the likelihood principle (Birnbaum 1962) states that all evidence is in the likelihood; Bayesian inference makes evidence explicit through posterior probabilities; frequentist inference makes evidence explicit through sampling distributions.

**Models and reality.** All models are wrong (Box 1976); useful models are approximately right; model misspecification is inevitable; robust methods limit damage; model averaging acknowledges uncertainty; the map is not the territory — statistical models are maps, not territory.

**Estimation and uncertainty.** Estimation extracts point values; uncertainty quantification captures imprecision; confidence intervals, credible intervals, prediction intervals, and tolerance intervals are different uncertainty objects for different purposes; calibration measures whether stated uncertainty matches realized coverage.

**Prediction, explanation, and causation.** Prediction forecasts outcomes; explanation accounts for mechanisms; causation identifies interventions; correlation is not causation; causal inference requires assumptions beyond prediction; transportability of causal effects across populations is an open problem.

**Learning and generalization.** Statistical learning theory bounds generalization error; the bias–variance trade-off organizes model complexity; regularization implements Occam's razor; the double-descent phenomenon challenges classical theory; out-of-distribution generalization is unsolved.

**Decisions under uncertainty.** Decision theory formalizes choices under uncertainty; expected utility, minimax, and Bayes criteria; value of information quantifies the worth of additional data; sequential decision-making connects to bandits and reinforcement learning; statistical decision theory (Wald 1950) unifies estimation, testing, and decision-making under a single framework.

**Abstraction and application.** Statistics abstracts patterns from data; applications instantiate abstractions in domain-specific contexts; the corpus moves between abstraction (theory chapters) and application (domain chapters); the interdisciplinary chapters show how abstraction enables cross-domain transfer; the unified synthesis shows that the same mathematical structures — convexity, duality, entropy, geometry, convergence — recur across all applications.

**Limits of knowledge.** Statistical inference has fundamental limits: the Cramér–Rao bound, minimax rates, no-free-lunch theorems, computational-statistical gaps; some problems are information-theoretically impossible; others are computationally intractable; the frontiers (Part XXX) push against these limits; the philosophy of statistics (Part XXIII) interrogates whether these limits are features or bugs of the inferential framework.

## 10. Case Studies in Computation–Statistics Fusion

**Deep learning as adaptive basis expansion.** The neural tangent kernel (NTK) theory (Jacot, Gabriel & Hongler 2018) shows that infinitely wide neural networks trained by gradient descent converge to kernel regression with a deterministic kernel — the NTK — that depends only on the architecture, not the weights. For statistics, this provides a theoretical foundation for understanding why deep learning generalizes: the effective model complexity is controlled by the NTK's spectral properties, analogous to the eigenvalue decay of classical kernels. The connection is bidirectional: statistics supplies the generalization theory (Rademacher complexity, PAC-Bayes bounds) that deep learning lacked, while deep learning's empirical success challenges classical statistical intuitions (e.g., the double-descent phenomenon where test error decreases again as parameters exceed sample size).

**Differentiable programming and probabilistic programming.** Modern probabilistic programming languages (Stan, PyMC, Turing, NumPyro) combine automatic differentiation with MCMC and variational inference, allowing statisticians to specify models declaratively and let the system handle inference. Differentiable programming more broadly — making entire computational pipelines differentiable — enables gradient-based optimization through simulations, ODEs, and discrete choices (via relaxations). For statistics, this means likelihoods can be computed through complex forward models (e.g., a climate simulator, a phylogenetic tree generator) and gradients obtained automatically — a capability that was impossible a decade ago.

**AutoML and the automation of statistical judgment.** Automated machine learning systems (Auto-sklearn, TPOT, Google AutoML) automate model selection, hyperparameter tuning, and ensemble construction — tasks that were previously the province of statistical judgment. The statistical question — whether automated selection preserves valid inference — is unresolved: post-selection inference, selective inference, and the file-drawer problem all apply. AutoML's practical success demonstrates that statistical expertise can be partially codified, but its theoretical foundations (when is automated selection valid?) remain incomplete.

**Graphical models and deep generative models.** Classical graphical models (Bayesian networks, Markov random fields) provide interpretable probabilistic structure; deep generative models (VAEs, GANs, diffusion models, normalizing flows) provide flexible density estimation at scale. The tension — interpretability versus flexibility — is a central theme in modern statistics. Hybrid approaches (e.g., deep structural equation models, neural causal models) attempt to combine both, but the statistical theory for when such hybrids identify causal effects is still developing.

## 11. Tensions and Open Questions at the Computation–Statistics Boundary

**Interpretability versus accuracy.** The deepest tension in modern statistical computing is between interpretable models (linear regression, generalized additive models, Bayesian hierarchical models) and accurate black-box models (deep networks, gradient boosting). The statistical community has responded with interpretability tools (SHAP, LIME, partial dependence, counterfactual explanations) but these are post-hoc explanations, not the model itself. Whether interpretable models can match black-box accuracy — or whether black-box models can be made interpretable without losing accuracy — remains open. The answer likely depends on the application: for high-stakes decisions (medicine, criminal justice), interpretability may be a constraint; for prediction tasks (recommendation, forecasting), accuracy may dominate.

**Statistical guarantees for ML.** Classical statistical theory provides guarantees (consistency, asymptotic normality, coverage) that ML methods often lack. Recent work — conformal prediction, PAC-Bayes bounds, algorithmic stability — attempts to provide distribution-free or finite-sample guarantees for ML, but the results are often weaker or more restrictive than classical theory. The gap between what ML practitioners assume (good test performance) and what statisticians can prove (bounds on generalization) is a genuine frontier.

**Compute as a statistical resource.** Modern statistics increasingly treats computation as a resource to be allocated: MCMC chains, cross-validation folds, bootstrap replicates, and neural network training all consume compute. The statistical question — how to allocate compute optimally for inference — is emerging: adaptive MCMC, anytime-valid inference, and sequential experimental design all attempt to make compute allocation statistically principled. The theoretical framework for this — statistical decision theory under computational constraints — is underdeveloped.

## 12. Worked Examples: Computational Statistics in Practice

**Bootstrap confidence intervals in R versus Python.** The bootstrap — resampling with replacement to estimate sampling distributions — is a canonical example of computational statistics. In R, `boot::boot()` or `rsample::bootstraps()` implement it; in Python, `sklearn.utils.resample` or custom NumPy code. The statistical subtleties — bias correction, acceleration, percentile versus BCa intervals — are identical across languages, but the implementation details differ. The lesson: computational statistics is language-agnostic; the algorithms matter more than the syntax.

**MCMC in Stan versus PyMC.** Stan and PyMC both implement NUTS/HMC for Bayesian inference, but their interfaces differ: Stan uses a domain-specific language compiled to C++, while PyMC uses Python with automatic differentiation via PyTensor. The statistical results are identical (same algorithm, same target distribution), but the development experience differs: Stan's compile-time checking catches errors early; PyMC's Python integration is more flexible. The lesson: the choice of PPL is a software-engineering decision, not a statistical one.

**Deep learning as statistical estimation.** Training a neural network is statistical estimation: the loss function is a statistical objective, the training data are a sample, and the goal is to minimize expected loss on unseen data. The statistical challenges — overfitting, generalization, uncertainty quantification — are the same as classical statistics, but the scale and complexity are different. Recent work on neural tangent kernels, implicit regularization, and the lottery ticket hypothesis attempts to understand deep learning statistically — an active research frontier.

**AutoML and the automation of statistical judgment.** Automated machine learning systems automate model selection, hyperparameter tuning, and ensemble construction — tasks that were previously the province of statistical judgment. The statistical question — whether automated selection preserves valid inference — is unresolved: post-selection inference, selective inference, and the file-drawer problem all apply. AutoML's practical success demonstrates that statistical expertise can be partially codified, but its theoretical foundations remain incomplete.

## 13. Synthesis: The Unified Framework

The relationship between statistics and computation is fundamentally bidirectional: statistics provides the theoretical foundation for computational methods (estimation, inference, learning), while computation provides the practical tools for implementing statistical methods at scale. The modern synthesis — statistical learning, probabilistic programming, simulation-based inference, and deep learning — represents a convergence of these traditions, creating methods that are both statistically principled and computationally powerful. The open problems are substantial: theoretical foundations for deep learning remain incomplete; uncertainty quantification for complex models is an active research area; and the role of computation in statistical theory — how algorithms constrain what is feasible — is only beginning to be understood. This chapter has mapped the connections; the corpus's computational chapters (Part XVI) and learning chapters (Part XV) treat the methods in depth.

## 14. Practical Implications: Choosing the Right Tool

**For prediction tasks.** When the goal is prediction (not explanation), machine learning methods often outperform classical statistical methods: gradient boosting for tabular data, deep learning for images/text, random forests for mixed data types. The statistical caveat: prediction accuracy does not imply causal understanding or valid inference — a model can predict well without explaining why. For high-stakes decisions, interpretability and uncertainty quantification may matter more than raw accuracy.

**For inference tasks.** When the goal is inference (estimating parameters, testing hypotheses, quantifying uncertainty), classical statistical methods remain essential: regression for conditional means, hypothesis tests for significance, confidence intervals for uncertainty. Machine learning methods can augment but not replace these — e.g., causal forests for heterogeneous effects, conformal prediction for distribution-free coverage. The statistical challenge is ensuring that ML-based inference maintains the guarantees (coverage, consistency, robustness) that classical methods provide.

**For exploration.** When the goal is exploration (understanding data structure, discovering patterns), unsupervised methods and visualization are essential: clustering for grouping, dimensionality reduction for visualization, association rules for pattern discovery. The statistical caveat: exploratory analysis is prone to overfitting — patterns found in exploration may not replicate. The solution: confirmatory analysis on held-out data or independent samples.

## 15. The Statistical Culture of Computation

**The norm of scalability.** Computer science demands algorithms that scale: methods that work on toy problems but fail at scale are useless. This has driven statistical computing toward methods that handle massive data — stochastic gradient descent, minibatch MCMC, distributed computing, approximate inference. The statistical implication: methods must be designed with computational constraints in mind, not just statistical optimality. A statistically optimal method that cannot be computed is practically useless; a computationally feasible method that is statistically suboptimal may be the better choice.

**The role of software engineering.** Statistical software is increasingly developed using software-engineering practices: version control, testing, continuous integration, documentation, and code review. This represents a cultural shift — statistical code is no longer treated as disposable scripts but as maintained software. The statistical implication: reproducibility requires software engineering discipline; analyses that cannot be maintained cannot be trusted.

**The tension between rigor and pragmatism.** Computer science values pragmatic solutions that work; statistics values rigorous methods with theoretical guarantees. The tension is productive: statistics provides the theoretical foundation, computer science provides the practical tools. The synthesis — statistically principled methods that are computationally feasible — is the goal of modern statistical computing, and it remains an active research area.

## Conclusion / Synthesis

Statistics and probability are the mathematical language of uncertainty. Computation made them practical at scale; machine learning made them predictive; data science made them applied; the natural sciences made them physical; the social sciences made them behavioral; information theory made them informational; the frontiers push toward causal, quantum, and AI-integrated inference. The corpus's unified synthesis reveals that all these threads converge on a single question: how to extract reliable knowledge from uncertain data — and how to know the limits of that knowledge.

## Cross-References

- Chapter 116 (Statistics and Computation; Unified Synthesis; STAT-29-116)
- Chapter 113 (Probability and Mathematics; STAT-29-113)
- Chapter 114 (Statistics and Natural Sciences; STAT-29-114)
- Chapter 115 (Statistics and Social Sciences; STAT-29-115)
- Part XVI "Computational Statistics" (STAT-16-xxx range)
- Part XV "Statistical Learning" (STAT-15-xxx range)
- Part XVII "Information Theory" (STAT-17-xxx range)

## References / Further Reading

- Valiant, L. G. (1984). A theory of the learnable. *Communications of the ACM* 27, 1134–1142.
- Vapnik, V. N. (1998). *Statistical Learning Theory*. Wiley.
- Goodfellow, I., Bengio, Y., Courville, A. (2016). *Deep Learning*. MIT Press.
- Hastie, T., Tibshirani, R., Friedman, J. (2009). *The Elements of Statistical Learning*, 2nd ed. Springer.
- McMahan, B., et al. (2017). Communication-efficient learning of deep networks from decentralized data. *AISTATS*.
- Kairouz, P., et al. (2021). Advances and open problems in federated learning. *Foundations and Trends in Machine Learning* 14(1–2), 1–210.
- Leskovec, J., Rajaraman, A., Ullman, J. D. (2020). *Mining of Massive Datasets*, 3rd ed. Cambridge.
- Manning, C. D., Raghavan, P., Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge.
- Kohavi, R., Tang, D., Xu, Y. (2020). *Trustworthy Online Controlled Experiments*. Cambridge.
- Cover, T. M., Thomas, J. A. (2006). *Elements of Information Theory*, 2nd ed. Wiley.
- Box, G. E. P. (1976). Science and statistics. *JASA* 71, 791–799.
- Birnbaum, A. (1962). On the foundations of statistical inference. *JASA* 57, 269–306.
