---
domain_id: STAT-07-027
title: Prior Specification and Bayesian Model Comparison
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p7-9
keywords: [prior specification, Jeffreys prior, reference prior, weakly informative, Bayes factor, marginal likelihood, BIC, AIC, Bayesian model averaging, prior predictive check]
evidence_labels: [ESTABLISHED, CONTESTED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/07_PARADIGMS_DECISION/CH027_PRIORS_MODEL_COMPARISON.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Prior Specification and Bayesian Model Comparison

## Abstract

This chapter treats two connected problems in applied Bayesian statistics: how to specify priors responsibly, and how to compare competing models. On priors, we survey the full taxonomy — informative, weakly informative, noninformative, objective/reference, empirical — with formal constructions (Jeffreys priors, reference priors, maximum-entropy priors) and practical workflows (prior predictive checking, sensitivity analysis, penalized-complexity priors). On model comparison, we develop marginal likelihoods, Bayes factors, information criteria (AIC, BIC, DIC, WAIC, LOO-CV), Bayesian model averaging, and stacking — with attention to their frequentist properties and failure modes. The theme throughout is that both priors and model weights are *choices*, and responsible Bayesian practice makes those choices explicit, justified, and stress-tested.

## Keywords

prior specification; Jeffreys prior; reference prior; weakly informative prior; Bayes factor; marginal likelihood; BIC; AIC; Bayesian model averaging; prior predictive check

## 1. The Prior as a Modeling Choice

### 1.1 Why priors matter [ESTABLISHED]

The prior is not a nuisance parameter to be "objective away" — it is part of the model, encoding assumptions about the parameter space before data are seen. Its importance scales inversely with information in the data: with $n = 10^6$ i.i.d. observations, almost any reasonable prior washes out; with $n = 30$, the prior materially shapes the posterior. Honest Bayesian practice therefore begins by asking: *what do we know, and how strongly?*

### 1.2 Informative priors [ESTABLISHED]

Informative priors encode genuine domain knowledge: historical data, physical constraints, expert elicitation. A well-constructed informative prior is a strength — it regularizes, reduces required sample size, and encodes real information the likelihood cannot contain. The dangers: (i) priors chosen to produce desired results (the Bayesian analogue of p-hacking); (ii) double-counting — using data already in the likelihood as prior information; (iii) overconfident priors that dominate legitimate data. Formal elicitation protocols (e.g., SHELF — Sheffield Elicitation Framework) exist to translate expert judgment into defensible distributions.

### 1.3 Weakly informative priors [ESTABLISHED]

Weakly informative priors (Gelman et al.) are deliberately chosen to be vague on the scale of plausible values but to rule out absurd ones: $N(0, 10^2)$ rather than $N(0, 10^6)$ for a regression coefficient; $\mathrm{HalfNormal}(0,1)$ rather than $\mathrm{HalfCauchy}(0,10^6)$ for a scale. Their purpose is computational and inferential stability, not knowledge encoding. They are now standard in applied Bayesian workflow (Stan, brms, rstanarm defaults).

### 1.4 Penalized-complexity priors [ESTABLISHED]

The penalized-complexity (PC) prior framework (Simpson, Rue, et al., INLA ecosystem) specifies priors by penalizing deviation from a base model: the prior density is $\pi(\theta) \propto \lambda \exp(-\lambda d(\theta, \theta_0))$ where $d$ is a distance from the base model $\theta_0$ and $\lambda$ controls the penalty rate. PC priors are interpretable ("the prior says complexity beyond the base model is unlikely at rate $\lambda$"), work on constrained parameter spaces (e.g., correlation matrices via LKJ), and have become standard in spatial and latent Gaussian models.

## 2. Noninformative and Objective Priors

### 2.1 Flat and Jeffreys priors [ESTABLISHED]

The flat prior $p(\theta) \propto 1$ is the naive default but is not invariant: it depends on parameterization ($p(\theta)\propto 1$ implies $p(\sigma^2)\propto 1$ but $p(\sigma)\propto 2\sigma$). Jeffreys' prior (1946) restores invariance via the Fisher information:

$$p_J(\theta) \propto \sqrt{I(\theta)} = \sqrt{E_\theta\left[-\frac{\partial^2 \log f(X;\theta)}{\partial\theta^2}\right]}.$$

For $N(\mu,\sigma^2)$, Jeffreys prior is $p(\mu,\sigma^2) \propto 1/\sigma^2$ (i.e., $p(\mu,\log\sigma) \propto 1$). Jeffreys priors are improper for many models and can yield improper posteriors; they are a starting point, not a panacea.

### 2.2 Reference priors [ESTABLISHED]

Reference priors (Bernardo 1979; Berger & Bernardo) formalize "let the data speak": maximize the expected information the data provide about $\theta$, measured by the Kullback–Leibler divergence between prior and posterior. Reference priors are parameterization-invariant, often unique, and coincide with Jeffreys priors in one-parameter regular models. They require computation (typically via asymptotic expansions or numerical optimization) and are mostly used in objective-Bayes contexts.

### 2.3 Maximum-entropy priors [ESTABLISHED]

Jaynes' maximum-entropy principle selects the prior maximizing entropy subject to known constraints — the least-informative distribution consistent with what is known. For a mean constraint on a positive variable, the maxent prior is exponential; with mean and variance constraints, normal. Maxent priors are elegant but require the constraints to be genuinely known; otherwise they smuggle in assumptions.

### 2.4 The limits of "objectivity" [CONTESTED]

All ostensibly objective priors embody choices: Jeffreys priors can be improper, can dominate likelihoods for small samples, and depend on the model; reference priors depend on the parameter of interest; flat priors are not transformation-invariant. The claim that a prior is "objective" is itself a subjective judgment. The pragmatic resolution — used by most applied Bayesian workflows — is to use weakly informative priors that are transparent about being regularizers rather than knowledge, and to verify posterior insensitivity.

## 3. Prior Checking and Sensitivity Analysis

### 3.1 Prior predictive checking [ESTABLISHED]

The prior predictive distribution $p(y^{rep}) = \int p(y^{rep}\mid\theta)\,p(\theta)\,d\theta$ generates hypothetical datasets before seeing data. Prior predictive checks ask whether simulated datasets look plausible relative to domain knowledge: if the prior generates absurd data (negative heights, survival times of 10,000 years), the prior is misspecified. This is the Bayesian analogue of checking model assumptions before fitting.

### 3.2 Posterior predictive checking [ESTABLISHED]

After fitting, replicate datasets $y^{rep}$ are drawn from $p(y^{rep}\mid y) = \int p(y^{rep}\mid\theta)\,p(\theta\mid y)\,d\theta$ and compared to observed data on test statistics $T(y)$. Discrepancies $T(y^{rep}) - T(y)$ reveal model misspecification — the Bayesian version of residual diagnostics. Gelman et al. recommend this as a routine part of workflow.

### 3.3 Prior sensitivity analysis [ESTABLISHED]

The practical test: refit with alternative reasonable priors (e.g., $N(0,1)$ vs $N(0,10)$ vs $N(0,100)$ for coefficients) and check whether posterior conclusions change. If they do, the data are weak and the conclusion should be reported as prior-dependent — which is honest, not a failure. Software makes this trivial; the discipline of doing it is what matters.

## 4. Bayesian Model Comparison

### 4.1 The marginal likelihood [ESTABLISHED]

The marginal likelihood (evidence) of model $M_k$ is

$$p(y \mid M_k) = \int p(y \mid \theta_k, M_k)\,p(\theta_k \mid M_k)\,d\theta_k,$$

the prior-weighted average of the likelihood. It is the normalizing constant of the posterior. Its computation is the central computational challenge: for conjugate models it is closed-form; otherwise it requires methods like harmonic mean (unstable), Chib's method, bridge sampling, or nested sampling. The marginal likelihood embodies an automatic Occam penalty — complex models with diffuse priors have lower marginal likelihood unless the data justify the complexity.

### 4.2 Bayes factors [ESTABLISHED, CONTESTED]

The Bayes factor comparing $M_1$ to $M_0$ is

$$B_{10} = \frac{p(y \mid M_1)}{p(y \mid M_0)} = \frac{p(M_1 \mid y)/p(M_0 \mid y)}{p(M_1)/p(M_0)}.$$

Interpretation scales (Jeffreys): $B_{10} < 1/10$ strong evidence for $M_0$; $1/3$–$3$ anecdotal; $>10$ strong for $M_1$. Bayes factors are coherent for sequential updating and can support the null. The critiques: (i) extreme sensitivity to the prior on the alternative — the "Bayes factor depends on prior" objection is mathematically correct and practically serious; (ii) they compare models, not parameters, and can be misleading when models are all wrong; (iii) they require proper priors. These objections are [CONTESTED] and have led many practitioners to prefer predictive criteria (LOO-CV, WAIC) over Bayes factors for model selection.

### 4.3 Information criteria [ESTABLISHED]

Information criteria approximate either the marginal likelihood or the expected predictive performance:

- **AIC**: $-2\log L(\hat\theta) + 2p$. Estimates expected Kullback–Leibler divergence; consistent for prediction-optimal model selection; tends to overfit in large samples.
- **BIC**: $-2\log L(\hat\theta) + p\log n$. Approximates the log marginal likelihood under unit-information priors; consistent for identifying the true model if it is in the candidate set (the "true model" assumption is strong).
- **DIC, WAIC**: Bayesian criteria using effective parameter counts; WAIC approximates leave-one-out predictive density.
- **LOO-CV**: the gold standard — estimates expected log predictive density by leaving out each observation; implemented efficiently via Pareto-smoothed importance sampling (Vehtari, Gelman, Gabry). Model weights and stacking (Yao et al.) generalize selection to weighted model averaging.

AIC/BIC are frequentist-Bayesian hybrids: they use likelihoods (frequentist) but the penalty terms approximate Bayesian quantities. Their frequentist properties (consistency, asymptotic efficiency) are well studied.

### 4.4 Bayesian model averaging [ESTABLISHED]

Rather than selecting one model, BMA averages predictions across models weighted by posterior model probability:

$$p(y^{new} \mid y) = \sum_k p(y^{new} \mid y, M_k)\,P(M_k \mid y).$$

BMA propagates model uncertainty — a major advantage over single-model selection, which pretends the selected model is true. Its weakness: posterior model probabilities can be sensitive to priors and to the candidate model set; if all candidate models are misspecified, BMA averages over the wrong set.

### 4.5 Worked example: comparing nested models [ESTABLISHED]

Consider nested linear models $M_0: y = \beta_0 + \varepsilon$ versus $M_1: y = \beta_0 + \beta_1 x + \varepsilon$, with $n = 50$, $\hat\beta_1 = 0.5$, SE $= 0.2$. The LRT statistic is approximately $t^2 = 6.25$, so $-2\log B_{01}$ under a unit-information (BIC-like) approximation is roughly $\log(n) \cdot 1 - t^2/\cdot$… more precisely, the BIC difference is $\Delta\mathrm{BIC} = -2\log\Lambda + \log n \cdot \Delta p = -6.25 + 3.91 \approx -2.34$, giving $B_{01} \approx e^{-2.34/2} \approx 0.31$ — weak evidence against $M_0$ (i.e., mild evidence for including $x$). A Bayes factor with a $N(0,1)$ prior on $\beta_1$ would be somewhat smaller (stronger evidence for $M_1$) than the unit-information approximation; a very diffuse prior would push toward $M_0$. This illustrates the prior sensitivity concretely: the *same data* yield different Bayes factors under different priors, while BIC fixes an implicit prior.

## 5. Practical Workflow

A defensible Bayesian analysis follows this workflow:

1. **Specify the likelihood** from the data-generating process.
2. **Choose priors**: weakly informative by default; informative only with documented justification; document the reasoning.
3. **Prior predictive check**: simulate data from the prior; verify plausibility.
4. **Fit** via MCMC or variational inference; check convergence ($\hat R < 1.01$, adequate ESS, trace plots).
5. **Posterior predictive check**: test model fit on held-out-style discrepancies.
6. **Sensitivity analysis**: refit under alternative priors.
7. **Report**: posterior summaries with uncertainty, not just point estimates; model comparison with predictive criteria; all code and data.

This workflow — now standard in applied Bayesian statistics (Stan, brms, PyMC documentation) — operationalizes the paradigm's strengths while controlling its failure modes.

## 6. Worked Examples: Priors in Practice

### 6.1 Choosing a prior scale for a regression coefficient [ESTABLISHED]

Suppose the response is log-income (in dollars) and a predictor is years of education. A coefficient of 1.0 would imply each year of education multiplies income by $e \approx 2.7$ — implausibly large. A reasonable prior might be $\beta \sim N(0, 0.5^2)$, encoding that effects larger than ~1 log-point are unlikely but not impossible. This is a weakly informative prior: it excludes absurd values while leaving the likelihood dominant. Choosing the scale requires domain knowledge — the prior is where subject-matter expertise enters the analysis.

### 6.2 Informative prior from historical data [ESTABLISHED]

A clinical trial for a new antihypertensive builds on three previous trials of similar drugs. The historical effect estimates (with uncertainty) can be pooled into an informative prior for the treatment effect — e.g., a normal prior centered at the pooled estimate with variance reflecting between-trial heterogeneity. This prior is legitimate because it uses *independent* data; it reduces the required sample size for the new trial while allowing the new data to dominate if they conflict with history.

### 6.3 Sensitivity analysis in practice [ESTABLISHED]

After fitting, refit with priors of varying informativeness: $N(0,1)$, $N(0,10)$, $N(0,100)$ for coefficients; check whether posterior means, credible intervals, and conclusions change. If the posterior is stable, report the main analysis and note robustness. If conclusions flip, the data are weak — report the prior dependence explicitly and consider collecting more data. This is not a failure; it is honest reporting of what the data can support.

### 6.4 Model comparison in practice [ESTABLISHED]

For prediction: use LOO-CV or WAIC — they estimate out-of-sample predictive accuracy directly. For explanation: use Bayes factors or BIC if you believe one model is true; use BMA if you want to hedge across models. For screening many predictors: use regularization (lasso, horseshoe) rather than all-subsets comparison — it handles the model space more efficiently. The choice depends on the goal: prediction, explanation, or discovery.

## 7. Computational Aspects and Software

### 7.1 Computing marginal likelihoods [ESTABLISHED]

The marginal likelihood $p(y \mid M_k)$ is the normalizing constant of the posterior — its computation is the bottleneck of Bayesian model comparison. For conjugate models it is closed-form; for general models, methods include: harmonic mean estimator (unstable, high variance), Chib's method (uses posterior ordinate at a point), bridge sampling (combines prior and posterior samples), and nested sampling (Skilling 2004 — transforms the integral into a one-dimensional problem over likelihood contours). Software: BayesFactor, bridgesampling, and specialized packages for each method.

### 7.2 Cross-validation vs Bayes factors [CONTESTED]

LOO-CV estimates expected log predictive density — it answers "which model predicts best out-of-sample?" Bayes factors answer "which model is more probable given the data?" These can disagree: a complex model may predict better but have lower posterior probability (Occam penalty), or vice versa. The choice depends on the goal — prediction vs explanation. Modern practice increasingly favors predictive criteria for applied work, reserving Bayes factors for theoretical questions.

### 7.3 Software and reproducibility [ESTABLISHED]

Prior sensitivity analysis is trivial in modern software: refit the model with different priors and compare posteriors. Stan, PyMC, and brms make it a one-line change. The discipline is not computational but conceptual — analysts must think about what priors mean and whether conclusions are robust. Reproducibility requires reporting all prior specifications, not just the results.

## 8. Historical Development and Key Figures

### 8.1 The Bayesian lineage [HISTORICAL]

Bayesian statistics descends from Bayes (1763, posthumous *Essay Towards Solving a Problem in the Doctrine of Chances*), Laplace (1812, *Théorie analytique des probabilités* — the "Bayes–Laplace rule" for binomial proportions), and de Finetti (1930s–1970s — subjective probability and exchangeability). The modern era begins with Savage (1954 — axiomatic subjective Bayesianism) and Jeffreys (1939–1961 — objective priors), followed by the computational revolution: Gelfand & Smith (1990 — Gibbs sampling), Gilks, Thomas, Spiegelhalter (BUGS, 1990s), and the Stan project (Carpenter et al. 2017 — Hamiltonian Monte Carlo). Each era addressed the computational bottleneck of the previous one; the current era is defined by scalable probabilistic programming.

### 8.2 The frequentist counterpoint [HISTORICAL]

Frequentist inference descends from Fisher (1920s–1950s — likelihood, sufficiency, experimental design), Neyman & Pearson (1933 — hypothesis testing), and Wald (1950 — decision theory). The two paradigms developed largely in parallel, with periodic "statistical wars" (e.g., the 1960s–70s debates over foundations). The empirical convergence of methods under weak priors and large samples has reduced but not eliminated the philosophical divide.

### 8.3 The objectivist–subjectivist debate [CONTESTED]

The deepest divide in Bayesian statistics is between **subjective Bayesians** (de Finetti, Savage, Berger) who hold that priors are personal degrees of belief, and **objective Bayesians** (Jeffreys, Bernardo, Berger's later work) who seek priors that are uniquely determined by the model and data. Objective Bayesians developed reference priors, Jeffreys priors, and maximum-entropy principles to minimize subjectivity; subjective Bayesians argue that the attempt is futile — all priors embody judgment. The pragmatic consensus: use weakly informative priors as transparent regularizers, check sensitivity, and report prior dependence honestly. The debate continues but has shifted from "which prior is correct" to "how transparent and robust is the prior choice."

## 9. Worked Example: Prior Selection in Practice

### 9.1 The scenario [ESTABLISHED]

A researcher analyzes the effect of class size on student achievement. The outcome is test score (0–100); the predictor is class size (students per class). Data: $n = 200$ schools. The question: should the prior on the class-size coefficient be informative, weakly informative, or noninformative?

### 9.2 The reasoning [ESTABLISHED]

- **Domain knowledge**: prior research suggests class size effects are small — a one-student increase changes scores by at most ~0.5 points, typically ~0.1–0.3. A coefficient of 2+ points per student would be implausible.
- **Prior choice**: $\beta \sim N(0, 0.5^2)$ — centered at 0 (no expected effect), SD 0.5 (effects up to ~1 point plausible, larger unlikely). This is weakly informative: it excludes absurd values while leaving the likelihood dominant.
- **Sensitivity**: refit with $N(0,1)$ and $N(0,0.1)$; if conclusions are stable, report the main analysis; if they flip, the data are weak and prior choice matters.
- **Model comparison**: compare models with and without class size using LOO-CV; if the class-size model predicts better, include it; if not, the effect is negligible.

### 9.3 The lesson [ESTABLISHED]

Prior selection is not a technical afterthought — it is where domain knowledge enters the analysis. The prior encodes what is plausible before seeing the data; the data update it. The responsible analyst chooses priors transparently, checks sensitivity, and reports prior dependence when it matters.

## Conclusion / Synthesis

Prior specification and model comparison are where Bayesian statistics is most vulnerable and most valuable. Priors are modeling choices that must be justified, checked, and stress-tested; there is no free "objective" prior, and pretending otherwise hides assumptions. Model comparison has evolved from Bayes factors toward predictive criteria and model averaging, reflecting a shift from "which model is true" to "which model predicts best." The mature Bayesian practitioner treats priors as part of the model, uses weakly informative defaults, checks everything, and reports uncertainty honestly — practices that make Bayesian inference both powerful and accountable.

## Cross-References

- Chapter 25 (Frequentist Foundations and Inference; STAT-07-025)
- Chapter 26 (Bayesian Foundations and Inference; STAT-07-026)
- Chapter 28 (Statistical Decision Theory; STAT-07-028)
- Chapters on information criteria and minimum description length (Part XVII — information theory)
- Chapters on modern Bayesian methods: hierarchical models, Gaussian processes, Bayesian additive regression trees (Part XX — high-dimensional and modern topics)

## References / Further Reading

- Jeffreys, H. (1946). An invariant form for the prior probability in estimation problems. *Proceedings of the Royal Society A*, 186, 453–461.
- Bernardo, J. M. (1979). Reference posterior distributions for Bayesian inference. *JRSS B*, 41, 113–147.
- Berger, J. O., & Bernardo, J. M. (1992). On the development of reference priors. *Bayesian Statistics 4*, 35–60.
- Gelman, A., Simpson, D., & Betancourt, M. (2017). The prior can often only be understood in the context of the likelihood. *Entropy*, 19(10), 555.
- Simpson, D., Rue, H., Riebler, A., Martins, T. G., & Sørbye, S. H. (2017). Penalising model component complexity: A principled, practical approach to constructing priors. *Statistical Science*, 32(1), 1–28.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Vehtari, A., Gelman, A., & Gabry, J. (2017). Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC. *Statistics and Computing*, 27, 1413–1432.
- Yao, Y., Vehtari, A., Simpson, D., & Gelman, A. (2018). Using stacking to average Bayesian predictive distributions. *Bayesian Analysis*, 13(3), 917–1007.
- O'Hagan, A. (1994). *Bayesian Inference*. Edward Arnold.
- Kadane, J. B., & Wolfson, L. J. (1998). Experiences in Bayesian data analysis. *The American Statistician*, 52(3), 227–232.
