---
domain_id: STAT-30-120
title: Research Intelligence — Trends, Communities, Bottlenecks, Applications, and Future Directions in Statistics and Probability
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p28-30
keywords: [research intelligence, scientometrics, research trends, statistical communities, bottlenecks, future directions, open problems, research agenda]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/30_RESEARCH_FRONTIERS/CH120_RESEARCH_INTELLIGENCE.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Research Intelligence — Trends, Communities, Bottlenecks, Applications, and Future Directions in Statistics and Probability

## Abstract

This final chapter of the corpus provides research intelligence for statistics and probability: an analysis of current research trends, the communities and institutions that drive the field, the methods and techniques that define the frontier, the bottlenecks that constrain progress, the applications that generate demand, the opportunities that emerging technologies create, and the conjectures and future directions that will shape the field over the next decade. The chapter is based on the corpus's accumulated evidence — the foundational chapters, the domain applications, the computational frontiers, and the open problems — and provides a forward-looking synthesis of where statistics and probability are heading.

## Keywords

Research intelligence, scientometrics, research trends, statistical communities, bottlenecks, future directions, open problems, research agenda.

## 1. Research Trends in Statistics and Probability

**The shift toward computation and scale.** Statistics has undergone a computational transformation: the classical theory was developed for small, clean datasets; modern statistics confronts massive, messy, high-dimensional data. The trend is from analytical to computational methods — simulation, Monte Carlo, machine learning, probabilistic programming — and from batch to streaming/online analysis. Canonical evidence: the growth of computational statistics journals (Journal of Computational and Graphical Statistics, Bayesian Analysis, Journal of Machine Learning Research); the rise of probabilistic programming (Stan, PyMC, Turing.jl); the integration of statistics with deep learning. Canonical references: Efron (2019) "Bayes, oracle, and the trifecta"; Blei (2014) on probabilistic topics.

**The rise of causal inference.** The credibility revolution (Angrist & Pischke 2009; Imbens & Rubin 2015) transformed applied statistics; causal inference is now a core statistical methodology; the integration of causal inference with machine learning (causal forests, double machine learning) is an active frontier; the transportability of causal effects across populations is an open problem. Canonical references: Imbens & Rubin (2015); Pearl (2009); Chernozhukov et al. (2018).

**The Bayesian revival.** Bayesian methods have moved from niche to mainstream: probabilistic programming makes Bayesian computation accessible; hierarchical models handle complex dependence; Bayesian nonparametrics provide flexible priors; the integration of Bayesian methods with machine learning (Bayesian deep learning, probabilistic models) is an active frontier. Canonical references: Gelman et al. (2013); Carpenter et al. (2017); Blei, Kucukelbir & McAuliffe (2017).

**The high-dimensional revolution.** High-dimensional statistics — p > n, sparse estimation, regularization — has become a core area; the lasso and its variants are standard tools; the theory of high-dimensional inference is growing; the connection to compressed sensing, matrix completion, and signal processing is deep. Canonical references: Buhlmann & van de Geer (2011); Wainwright (2019); Candès & Tao (2007).

**The integration with machine learning.** Statistics and machine learning are converging: statistical learning theory provides the foundations; machine learning provides the algorithms; the relationship between statistical inference and predictive modeling is being redefined; the statistical foundations of deep learning are incomplete — a major open problem. Canonical references: Vapnik (1998); Hastie, Tibshirani & Friedman (2009); Zhang et al. (2021) on deep learning theory.

## 2. Communities and Institutions

**Professional societies.** The International Statistical Institute (ISI, founded 1885); the Royal Statistical Society (RSS, UK, 1834); the American Statistical Association (ASA, 1839); the Institute of Mathematical Statistics (IMS, 1935); the Bernoulli Society (1979); the International Society for Bayesian Analysis (ISBA, 1992); the Society for the Improvement of Psychological Science; these societies organize conferences, journals, and education. Canonical references: official society records.

**Key journals.** *Journal of the American Statistical Association* (JASA, 1888); *Journal of the Royal Statistical Society* Series A/B/C; *Biometrika* (1901); *Annals of Statistics* (1973); *Journal of Computational and Graphical Statistics* (1992); *Bayesian Analysis* (2006); *Journal of Machine Learning Research* (JMLR, 2000); *Annals of Applied Statistics* (2007); *Electronic Journal of Statistics* (2007); *Statistical Science* (1986); *Bernoulli* (1995); *Journal of Statistical Software* (1996); *Journal of the American Statistical Association*; *Biometrics* (1946); *JRSS-B*; *Technometrics* (1959); *Journal of Econometrics* (1973); *Journal of Business & Economic Statistics* (1983). Canonical references: journal websites and indexing services.

**Research institutions.** Academic statistics departments; statistical consulting services (e.g., UCLA Statistical Consulting, Stanford Statistical Consulting); national statistical offices (US Census Bureau, ONS UK, Eurostat, Statistics Canada); international organizations (World Bank, IMF, UN Statistics Division); research institutes (NBER, ISI Delhi, ETH Zürich, KU Leuven); the distribution of statistical expertise across academia, government, and industry is uneven. Canonical references: institutional websites.

**Education and training.** Statistics education has expanded: undergraduate statistics programs; graduate programs in statistics, biostatistics, econometrics; data science programs; the ASA's guidelines for undergraduate statistics education; the Data Science curriculum; the role of statistics in STEM education; the need for statistical literacy in the general population; the role of statistics education in addressing the replication crisis. Canonical references: ASA curriculum guidelines; National Academies reports on data science; Wasserstein (2017) on statistical education.

**Interdisciplinary collaboration.** Statistics is increasingly interdisciplinary: collaborations with computer science (machine learning), biology (genomics, bioinformatics), medicine (clinical trials, epidemiology), economics (econometrics), environmental science (climate statistics), and social science (survey methodology, causal inference); the role of statistics in team science; the need for statisticians who can communicate across disciplines. Canonical references: National Academies (2018) on data science; ASA reports on statistics education.

## 3. Methods and Techniques Defining the Frontier

**Computational methods.** Probabilistic programming (Stan, PyMC, Turing.jl); variational inference; simulation-based inference; neural posterior/likelihood estimation; automatic differentiation; high-performance computing for Monte Carlo; the integration of statistics with deep learning frameworks (PyTorch, JAX, TensorFlow). Canonical references: Carpenter et al. (2017); Bingham et al. (2019); Bradbury et al. (2018).

**Causal inference methods.** Potential outcomes; graphical causal models; instrumental variables; regression discontinuity; difference-in-differences; synthetic control; matching and propensity scores; double machine learning; causal forests; the integration of causal inference with machine learning. Canonical references: Imbens & Rubin (2015); Pearl (2009); Chernozhukov et al. (2018).

**High-dimensional methods.** Regularization (lasso, ridge, elastic net); sparse estimation; high-dimensional testing; debiased inference; random matrix theory; compressed sensing; the integration of high-dimensional statistics with signal processing and compressed sensing. Canonical references: Buhlmann & van de Geer (2011); Wainwright (2019).

**Robust and nonparametric methods.** M-estimators; robust regression; nonparametric regression; kernel methods; Gaussian processes; Bayesian nonparametrics; the integration of robust methods with machine learning. Canonical references: Huber (1981); Maronna, Martin & Yohai (2006); Rasmussen & Williams (2006).

**Uncertainty quantification.** Conformal prediction; calibration of probabilistic forecasts; Bayesian uncertainty quantification; the integration of UQ with decision analysis and risk management. Canonical references: Angelopoulos & Bates (2021); O'Hagan (2006).

## 4. Quantitative Scientometrics and Research Evaluation

**Citation analysis and impact metrics.** Citation counts, h-index, i10-index, journal impact factors — the quantitative evaluation of research output; the limitations of citation metrics (Goodhart's law — when a measure becomes a target it ceases to be a good measure); the use of altmetrics (downloads, social media mentions) as complements; the DORA declaration (San Francisco Declaration on Research Assessment, 2012) on responsible metrics. Canonical references: Hirsch (2005) on h-index; DORA; Wilsdon et al. (2015) on metric tide.

**Research mapping and topic modeling.** Bibliometric analysis maps research fields; topic modeling (LDA) on paper abstracts reveals research themes; the analysis of collaboration networks; the use of citation networks for identifying influential papers and researchers; the Science of Science — the study of science itself using quantitative methods. Canonical references: Boyack & Klavans (2010) on science mapping; Fortunato et al. (2018) on science of science.

## 5. Bottlenecks and Challenges

**Computational scalability.** Bayesian inference for massive datasets; MCMC convergence for complex models; the scalability of Gaussian processes; the computational cost of high-dimensional inference; the need for approximate methods that maintain calibration. Canonical references: Blei, Kucukelbir & McAuliffe (2017); Hoffman et al. (2013).

**Theoretical foundations.** The statistical foundations of deep learning are incomplete; the theory of high-dimensional inference is incomplete; the foundations of causal inference with machine learning are incomplete; the relationship between statistical inference and AI is not fully understood. Canonical references: Zhang et al. (2021); Wainwright (2019); Imbens & Rubin (2015).

**Data quality and provenance.** Missing data; measurement error; data quality; the provenance and reproducibility of statistical analyses; the need for data infrastructure and standards. Canonical references: Little & Rubin (2019); Sandve et al. (2013).

**Privacy and governance.** Differential privacy; federated learning; data governance; the tension between privacy and statistical utility; the need for privacy-preserving statistical methods. Canonical references: Dwork & Roth (2014); McMahan et al. (2017).

**Reproducibility and replication.** The replication crisis in statistics and related fields; the need for reproducible workflows; the role of pre-registration and open science; the statistical foundations of replication. Canonical references: Open Science Collaboration (2015); Nosek et al. (2015).

## 6. Applications Driving Demand

**Healthcare and medicine.** Clinical trials; epidemiology; precision medicine; health economics; the analysis of electronic health records; the integration of statistics with genomics and bioinformatics. Canonical references: Friedman, Furberg & DeMets (2010); Rothman, Greenland & Lash (2008).

**Finance and economics.** Risk management; portfolio optimization; econometrics; the analysis of financial time series; the integration of statistics with machine learning for trading and risk. Canonical references: McNeil, Frey & Embrechts (2005); Wooldridge (2010).

**Climate and environmental science.** Climate modeling; extreme-value analysis; environmental monitoring; the analysis of climate data; the integration of statistics with earth system models. Canonical references: Cressie & Wikle (2011); Wilks (2011).

**Technology and AI.** Machine learning; data science; AI safety; the integration of statistics with deep learning; the statistical foundations of AI systems. Canonical references: Goodfellow, Bengio & Courville (2016); Amodei et al. (2016).

**Social sciences.** Survey methodology; causal inference; psychometrics; the analysis of social data; the integration of statistics with computational social science. Canonical references: Groves et al. (2009); Imbens & Rubin (2015).

## 7. Opportunities and Future Directions

**AI-integrated statistics.** The integration of statistical inference with AI systems; the use of AI for statistical analysis; the statistical foundations of AI; the potential for AI to automate statistical workflows; the need for statistical rigor in AI systems. Canonical references: Zhang et al. (2021); Bommasani et al. (2021).

**Quantum statistics.** Quantum parameter estimation; quantum machine learning; the potential for quantum computers to accelerate statistical inference; the statistical foundations of quantum computing. Canonical references: Nielsen & Chuang (2010); Biamonte et al. (2017).

**Privacy-preserving statistics.** Differential privacy; federated learning; secure multi-party computation; the statistical foundations of privacy-preserving inference; the need for privacy-preserving methods for sensitive data. Canonical references: Dwork & Roth (2014); McMahan et al. (2017).

**Causal AI.** Causal inference with machine learning; causal representation learning; the integration of causal inference with AI systems; the statistical foundations of causal AI. Canonical references: Pearl (2009); Schölkopf et al. (2021).

**Statistical foundations of AI safety.** Uncertainty quantification for AI systems; robust inference under distribution shift; the statistical foundations of AI alignment; the relationship between statistical inference and AI safety. Canonical references: Amodei et al. (2016); Hendrycks et al. (2021).

## 8. Conjectures and Open Questions

**Will deep learning be explained by classical statistical learning theory?** The double-descent phenomenon suggests new theory is needed; the relationship between neural network architectures and statistical complexity is not understood; the statistical foundations of deep learning are incomplete. [EMERGING]

**Can causal inference be automated?** Causal discovery from observational data; the integration of causal inference with machine learning; the transportability of causal effects; the statistical foundations of causal AI. [EMERGING]

**Will quantum computers provide statistical advantage?** Quantum parameter estimation; quantum machine learning; the potential for quantum advantage in statistical inference is unproven; the statistical foundations of quantum computing are developing. [EMERGING]

**Can privacy-preserving statistics maintain statistical utility?** Differential privacy; federated learning; the privacy-utility trade-off; the statistical foundations of privacy-preserving inference. [EMERGING]

**Will statistics become a subfield of computer science?** The integration of statistics with machine learning; the computational transformation of statistics; the relationship between statistics and computer science is evolving; the future of statistics as a discipline is an open question — some argue statistics will be absorbed into data science and computer science, others argue statistics will remain distinct as the science of inference and uncertainty. [CONTESTED]

## 9. Research Agenda for the Next Decade

**Develop scalable Bayesian computation.** Variational inference; approximate methods; the integration of Bayesian methods with deep learning; the need for calibration in approximate inference. Canonical references: Blei, Kucukelbir & McAuliffe (2017).

**Advance causal inference with machine learning.** Double machine learning; causal forests; the integration of causal inference with deep learning; the transportability of causal effects. Canonical references: Chernozhukov et al. (2018); Wager & Athey (2018).

**Strengthen theoretical foundations.** The statistical foundations of deep learning; the theory of high-dimensional inference; the foundations of causal inference; the relationship between statistical inference and AI. Canonical references: Zhang et al. (2021); Wainwright (2019).

**Develop privacy-preserving statistical methods.** Differential privacy; federated learning; secure multi-party computation; the statistical foundations of privacy-preserving inference. Canonical references: Dwork & Roth (2014); McMahan et al. (2017).

**Integrate statistics with AI systems.** The statistical foundations of AI; uncertainty quantification for AI; robust inference under distribution shift; the relationship between statistical inference and AI safety. Canonical references: Amodei et al. (2016); Hendrycks et al. (2021).

## 10. Deep Dives: Selected Research Directions

**Statistical foundations of machine learning.** The success of deep learning has outpaced its theoretical foundations: why do overparameterized networks generalize? Why does SGD find good solutions in nonconvex landscapes? Recent work on neural tangent kernels, implicit regularization, and the lottery ticket hypothesis offers partial answers, but no complete theory exists. The statistical question is whether deep learning's success is a consequence of specific inductuctive biases (architecture, optimization, data augmentation) or a more general phenomenon that applies to other model classes. The answer has implications for whether the success can be replicated, understood, and trusted — and for whether classical statistical methods can be improved by incorporating deep learning's insights.

**Causal inference in the age of big data.** The potential-outcomes framework provides the language for causal inference, but identification requires assumptions (unconfoundedness, positivity, consistency) that are untestable. Big data offers new opportunities (larger samples, richer covariates, natural experiments) but also new challenges (high-dimensional confounding, interference, spillover effects). Recent work on causal forests, double machine learning, and targeted learning extends the frontier, but the fundamental limitation — that causal effects are not identified without assumptions — remains. The open problem is how to develop methods that are both flexible enough for complex data and rigorous enough for causal claims — a tension between machine learning's flexibility and causal inference's demand for identification.

**Uncertainty quantification for complex systems.** Modern applications — climate models, epidemiological forecasts, financial risk models — involve complex systems with multiple sources of uncertainty: parameter uncertainty, model uncertainty, structural uncertainty, and scenario uncertainty. Classical UQ methods (sensitivity analysis, Monte Carlo propagation, Bayesian model averaging) provide partial solutions, but the theory is incomplete for high-dimensional, nonlinear, and non-stationary systems. The open problem is how to develop UQ methods that are both comprehensive (capturing all sources of uncertainty) and tractable (computationally feasible) — a challenge that requires advances in both statistics and computation.

**The role of statistics in scientific discovery.** Statistics is increasingly central to scientific discovery: GWAS, particle physics, climate modeling, drug discovery, and materials science all rely on statistical methods. The open problem is how to make statistics more effective for discovery — how to design experiments that maximize information, how to analyze data that are complex and high-dimensional, and how to quantify uncertainty in ways that support scientific conclusions. This requires not just methodological advances but also cultural change — a shift from hypothesis testing to estimation, from p-values to uncertainty quantification, and from single analyses to multiverse analysis.

## 11. Cross-Cutting Themes and Open Questions

**The role of assumptions.** Every statistical method rests on assumptions — iid data, correct model specification, unconfoundedness, exchangeability. The statistical challenge is making these assumptions explicit and testable, or developing methods that are robust to their violation. The recent emphasis on sensitivity analysis and robust inference suggests the field is moving toward greater honesty about assumption dependence — but the tools for doing so are still developing.

**The theory-practice gap.** Many statistical methods with strong theoretical guarantees perform poorly in practice (e.g., high-dimensional asymptotics assume conditions rarely met), while methods with weak theoretical foundations perform excellently (e.g., deep learning). The open problem is how to close this gap: either by developing theory that matches practice, or by developing practice that respects theory. The answer likely depends on the stakes: for high-stakes decisions, theoretical guarantees may be essential; for exploratory research, empirical performance may suffice.

**The role of computation.** Modern statistics is inseparable from computation: algorithms, software, and hardware constrain what is feasible. The open problem is how to develop statistical theory that accounts for computational constraints — e.g., algorithms that are both statistically efficient and computationally tractable, or inference methods that are valid under approximate computation. This is an emerging area with no established framework.

## 12. Deep Dives: Statistical Methods for Emerging Applications

**Statistics for large language models.** LLMs are trained on massive text corpora using next-token prediction — a statistical estimation problem at unprecedented scale. The statistical challenges are unique: the data are heterogeneous (multiple domains, languages, styles), the model is enormous (hundreds of billions of parameters), and the evaluation is difficult (how to measure "good" language?). Recent work on *scaling laws* (Kaplan et al. 2020) — empirical relationships between model size, data size, and performance — provides a statistical framework for predicting LLM capabilities, but the theoretical foundations are incomplete. The open problem is whether statistical theory can explain LLM success — or whether the scale is simply beyond current theory.

**Statistics for scientific discovery.** Statistics is increasingly central to scientific discovery: GWAS, particle physics, climate modeling, drug discovery, and materials science all rely on statistical methods. The open problem is how to make statistics more effective for discovery — how to design experiments that maximize information, how to analyze data that are complex and high-dimensional, and how to quantify uncertainty in ways that support scientific conclusions. This requires not just methodological advances but also cultural change — a shift from hypothesis testing to estimation, from p-values to uncertainty quantification, and from single analyses to multiverse analysis.

**Statistics for decision-making under uncertainty.** Statistical methods are increasingly used for decision-making: medical diagnosis, financial risk management, policy evaluation, and resource allocation. The statistical challenge is that decisions require not just estimates but *decisions under uncertainty* — how to choose actions when outcomes are uncertain. Recent work on *decision-theoretic statistics* — framing statistical inference as decision problems with loss functions — provides a principled framework, but the connection to practice is incomplete. The open problem is how to develop statistical methods that directly support decision-making — not just estimation, but optimal decisions under uncertainty.

## 13. The Statistical Research Agenda: Priorities and Bottlenecks

**Bottleneck 1: Theory for modern methods.** The deepest bottleneck is the gap between empirical success and theoretical understanding. Deep learning, causal forests, simulation-based inference, and conformal prediction all work well in practice but lack complete theory. Closing this gap requires not just more theory but *different* theory — finite-sample guarantees, non-asymptotic bounds, and robustness to misspecification — that matches the regimes where modern methods operate.

**Bottleneck 2: Uncertainty quantification at scale.** Modern applications demand uncertainty quantification for complex models — deep neural networks, simulation-based inference, large language models. Classical UQ methods (confidence intervals, posterior distributions) don't scale; conformal prediction provides distribution-free coverage but assumes exchangeability; Bayesian neural networks provide principled uncertainty but are computationally expensive. The open problem is developing UQ methods that are both principled and scalable — a challenge that requires advances in both statistics and computation.

**Bottleneck 3: Reproducibility and trust.** Statistical results are only as good as their reproducibility: can the analysis be replicated? Can the code be run? Are the data accessible? Modern statistics faces a reproducibility crisis — many published results cannot be replicated. The statistical response — pre-registration, open data, reproducible workflows — is necessary but insufficient; cultural change is also required. The open problem is how to make reproducibility the default rather than the exception.

**Bottleneck 4: Interdisciplinary integration.** Statistics is increasingly interdisciplinary — collaborating with computer science, mathematics, physics, biology, and social sciences. The challenge is that each field has its own conventions, notation, and standards; effective collaboration requires translation and mutual understanding. The statistical community's role is to provide the methodological foundation; the interdisciplinary challenge is to make that foundation accessible and useful across domains.

## 14. Synthesis: The Statistical Research Agenda

The statistical research agenda for the next decade is defined by four bottlenecks: theory for modern methods, uncertainty quantification at scale, reproducibility and trust, and interdisciplinary integration. Each bottleneck represents a genuine open problem — not just a technical challenge but a fundamental question about what statistics can and cannot do. The corpus's frontier chapters (Part XXX) map these problems in detail; this chapter has synthesized the research directions that will shape the field's future. The deepest theme is that statistics is increasingly inseparable from computation: algorithms, software, and hardware constrain what is feasible, and the statistical theory must account for these constraints. The open problems are substantial, but the field's history suggests that they will be addressed — through a combination of theoretical advances, methodological innovation, and cultural change.

## 15. The Path Forward: Building Statistical Capacity

**Training the next generation.** Statistical education must evolve to prepare researchers for modern challenges: computational skills (Python, Julia, Stan), data-science practices (version control, reproducibility), and interdisciplinary collaboration. The traditional curriculum — mathematical statistics, asymptotic theory, classical inference — remains essential but insufficient; students need exposure to machine learning, causal inference, and modern computational methods. The open problem is how to integrate these into a coherent curriculum — and how to ensure that new methods are taught with appropriate statistical rigor.

**Building infrastructure.** Statistical research requires infrastructure: data repositories, computational resources, software tools, and collaborative platforms. The open problem is how to build and sustain this infrastructure — through public investment, institutional support, and community governance. Recent initiatives (the R Consortium, NumFOCUS, the Stan project) demonstrate that community-governed infrastructure is possible, but the scale and stability required for long-term statistical research remain challenges.

**Fostering collaboration.** Statistics is increasingly interdisciplinary — collaborating with computer science, mathematics, physics, biology, and social sciences. The challenge is that each field has its own conventions, notation, and standards; effective collaboration requires translation and mutual understanding. The statistical community's role is to provide the methodological foundation; the interdisciplinary challenge is to make that foundation accessible and useful across domains.

## Conclusion / Synthesis

Statistics and probability are undergoing a computational transformation: the classical theory is being extended to massive, high-dimensional, complex data; the integration with machine learning is redefining the field; causal inference has become a core methodology; Bayesian methods have been revived; the frontiers are computational, causal, high-dimensional, robust, and privacy-preserving. The research intelligence presented here maps the trends, communities, bottlenecks, applications, opportunities, and future directions — the corpus's final synthesis of where statistics and probability are heading, closing the arc from axioms to applications to open frontiers.

## Cross-References

- Chapter 120 (Research Intelligence; STAT-30-120)
- Chapter 117 (Foundational Open Problems; STAT-30-117)
- Chapter 118 (Advanced Statistical Research Frontiers; STAT-30-118)
- Chapter 119 (Emerging Computational Frontiers; STAT-30-119)
- Part XXX "Research Frontiers" (STAT-30-117 … 120)
- Part XXIX "Interdisciplinary Synthesis" (STAT-29-113 … 116)
- Part XXVIII "Reference Encyclopedias" (STAT-28-109 … 112)

## References / Further Reading

- Angrist, J. D., Pischke, J.-S. (2009). *Mostly Harmless Econometrics*. Princeton.
- Imbens, G. W., Rubin, D. B. (2015). *Causal Inference for Statistics, Social, and Biomedical Sciences*. Cambridge.
- Pearl, J. (2009). *Causality*, 2nd ed. Cambridge.
- Gelman, A., et al. (2013). *Bayesian Data Analysis*, 3rd ed. CRC.
- Carpenter, B., et al. (2017). Stan: A probabilistic programming language. *JSS* 76(1).
- Blei, D. M., Kucukelbir, A., McAuliffe, J. D. (2017). Variational inference: a review for statisticians. *JASA* 112, 859–877.
- Buhlmann, P., van de Geer, S. (2011). *Statistics for High-Dimensional Data*. Springer.
- Wainwright, M. J. (2019). *High-Dimensional Statistics: A Non-Asymptotic Viewpoint*. Cambridge.
- Chernozhukov, V., et al. (2018). Double/debiased machine learning. *Econometrics Journal* 21, C1–C68.
- Wager, S., Athey, S. (2018). Estimation and inference of heterogeneous treatment effects. *JASA* 113, 1228–1242.
- Dwork, C., Roth, A. (2014). The algorithmic foundations of differential privacy. *Foundations and Trends in TCS* 9(3–4), 211–407.
- McMahan, B., et al. (2017). Communication-efficient learning of deep networks from decentralized data. *AISTATS*.
- Zhang, C., et al. (2021). Why do deep neural networks generalize? *SIAM Review* 63, 39–56.
- Bommasani, R., et al. (2021). On the opportunities and risks of foundation models. *arXiv:2108.07258*.
