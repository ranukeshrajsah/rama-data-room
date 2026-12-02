---
title: "STAT-000006 — Bayesian Inference in Medicine"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000006-bayesian-inference.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000005 (multiple testing), EV-000004 (cohort studies), EV-000016 (p-values)"
---
# STAT-000006 — Bayesian Inference in Medicine

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000005 (multiple testing), EV-000004 (cohort studies), EV-000016 (p-values)

## 1. Scope and purpose

Bayesian inference treats parameters as random variables with probability distributions, updating prior beliefs with observed data via Bayes' theorem to produce posterior distributions. It answers questions directly — "what is the probability the treatment works?" — that frequentist methods answer indirectly. This record covers the framework, common models, computation, and medical applications.

## 2. The framework

**Bayes' theorem:** posterior ∝ likelihood × prior.

- **Prior:** probability distribution encoding pre-data knowledge about the parameter. Choices range from *vague/non-informative* priors (letting data dominate) to *informative* priors from previous trials or expert elicitation. Prior sensitivity analysis is mandatory: conclusions should be robust across reasonable priors.
- **Likelihood:** the data model — same statistical models as frequentist analysis (normal, binomial, Cox, logistic, etc.).
- **Posterior:** the updated distribution of the parameter. All inference flows from it: posterior mean/median as point estimate, **credible intervals** (e.g., 95% CrI = central 95% of posterior) with the direct interpretation "95% probability the parameter lies in this interval."
- **Bayes factors** quantify evidence for H₁ vs. H₀ by the ratio of marginal likelihoods — an alternative to p-values for hypothesis comparison, though sensitive to prior specification under H₁.

**Conjugate priors** (beta–binomial, normal–normal, gamma–Poisson) yield closed-form posteriors and are pedagogically important; modern computation makes conjugacy unnecessary.

## 3. Computation

- **MCMC** (Markov chain Monte Carlo; Metropolis–Hastings, Gibbs sampling) samples from complex posteriors. Implemented in Stan, JAGS, BUGS, PyMC, NIMBLE.
- **Variational inference** and **INLA** (integrated nested Laplace approximations) provide faster deterministic approximations for latent Gaussian models.
- **Sequential Monte Carlo** for state-space and dynamic models.
- Diagnostics: trace plots, R̂ (potential scale reduction), effective sample size — convergence must be verified, not assumed.

## 4. Medical applications

- **Clinical trials:** Bayesian adaptive designs allow interim decisions (early stopping for efficacy/futility, sample-size adaptation) using posterior probabilities of benefit; historically used in device trials and increasingly in pharma.
- **Diagnostic reasoning:** likelihood ratios update prior probabilities to posterior probabilities — the formal basis of clinical diagnosis.
- **Comparative effectiveness/network meta-analysis:** Bayesian NMA naturally handles multi-arm inconsistencies and produces probability rankings (e.g., P(treatment is best)).
- **Epidemiology:** Bayesian spatial models for disease mapping; hierarchical models for borrowing strength across regions.
- **Rare diseases:** informative priors from adult data or related conditions can make small pediatric trials feasible.
- **Adaptive platform trials** (e.g., REMAP-CAP) use Bayesian decision rules to add/drop arms.

## 5. Strengths and limitations

**Strengths:** direct probabilistic interpretation; natural handling of sequential monitoring and adaptive designs; coherent incorporation of prior evidence; straightforward uncertainty propagation through complex models; works with small samples when priors are informative.

**Limitations:** results depend on prior choice — contested in regulatory and confirmatory settings where objectivity is prized; computational complexity; requires care to avoid "researcher degrees of freedom" through prior selection; regulatory acceptance varies by agency and indication (FDA has Bayesian guidance; EMA more cautious).

## 6. Reporting

Bayesian analyses should report priors (with justification), posterior summaries, MCMC diagnostics, and prior-sensitivity analyses. Tools: Stan, BUGS/JAGS, R packages (brms, rstanarm, bayesmeta), SAS PROC MCMC.

## 7. Safety note

Prior distributions encode assumptions; inappropriate priors can bias conclusions. Bayesian methods complement, not replace, clinical judgment and regulatory evidence standards.
