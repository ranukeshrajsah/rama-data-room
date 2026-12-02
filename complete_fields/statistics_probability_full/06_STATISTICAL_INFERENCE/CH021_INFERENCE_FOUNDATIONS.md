---
domain_id: STAT-06-021
title: Statistical Inference Foundations
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p4-6
keywords: [likelihood, sufficiency, ancillary statistics, completeness, Fisher information, Rao-Blackwell, Lehmann-Scheffe, Cramer-Rao, identifiability]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/06_STATISTICAL_INFERENCE/CH021_INFERENCE_FOUNDATIONS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Statistical Inference Foundations

## Abstract

Statistical inference extracts information about unknown parameters from observed data through a probability model. This chapter establishes the foundations rigorously: the likelihood function and its role, sampling distributions of statistics, the theory of sufficiency (factorization, minimal and complete sufficiency), ancillary statistics, Fisher information (expected and observed), the Cramér–Rao bound and efficiency, and identifiability. These are the theoretical pillars beneath point estimation, interval estimation, and hypothesis testing.

## Keywords

Likelihood, sufficiency, ancillary statistics, completeness, Fisher information, Rao-Blackwell, Lehmann-Scheffé, Cramér-Rao, identifiability.

## 1. Models, Parameters, and Estimands

**Definition 1.1.** A *statistical model* is a family of probability distributions {P_θ : θ ∈ Θ} indexed by a parameter θ taking values in the parameter space Θ ⊂ ℝᵏ (or more generally a measurable space). A *parametric* model has dim Θ < ∞; *semiparametric* models have finite-dimensional parameters plus infinite-dimensional nuisances; *nonparametric* models let the distribution itself be free.

**Estimand vs parameter.** The *estimand* is the population quantity of interest (a functional of the true distribution, e.g., E[Y], P(Y > c), a regression coefficient in a correctly specified model); the *parameter* is its representation in the model. When the model is correct, estimand = parameter; under misspecification they diverge — the distinction matters for interpreting what an estimator actually estimates (the *probability limit* of an estimator under misspecification is the "pseudo-true" parameter minimizing KL divergence to the true law).

**Identifiability.** A parameter θ is *identifiable* if the map θ ↦ P_θ is injective: P_{θ₁} = P_{θ₂} implies θ₁ = θ₂. Non-identifiability means different parameter values produce identical observable distributions — no data can distinguish them (e.g., mixture weights when components are exchangeable; variance components in unbalanced designs without assumptions). Identifiability is a *model* property, not an estimation problem: it must hold before estimation theory applies. Weak identifiability (near-flat likelihood ridges) produces the practical analogue: huge standard errors and unstable estimates.

## 2. The Likelihood Function

**Definition 2.1.** Given i.i.d. observations x₁,…,xₙ from density f(x;θ) (or mass function p(x;θ)), the *likelihood* is L(θ; x) = Πᵢ f(xᵢ; θ), viewed as a function of θ for fixed data. The *log-likelihood* ℓ(θ) = Σᵢ log f(xᵢ; θ) converts products to sums. The *likelihood ratio* between two parameter values is L(θ₁)/L(θ₂).

**Likelihood principle.** All information about θ in the sample is contained in L(θ; x) — two samples with proportional likelihoods (same likelihood up to a multiplicative constant independent of θ) contain the same information about θ, even if the raw data differ. This is the formal statement behind "the likelihood is a sufficient reduction of the data" when the model is fully specified.

**Likelihood vs probability.** f(x;θ) is a probability density in x (integrates to 1 over x for each θ); L(θ;x) is *not* a probability density in θ — it need not integrate to 1, need not be bounded, and its normalizing constant (if it exists) is not part of likelihood-based inference. Treating L(θ)/∫L(θ)dθ as a posterior is the Bayesian move requiring a prior; the likelihood alone carries no probabilities over θ.

**Regularity conditions.** Standard likelihood asymptotics require: (R1) the parameter space Θ is an open subset of ℝᵏ (or a smooth manifold); (R2) the support of f(x;θ) does not depend on θ (or handle support dependence separately); (R3) f is twice continuously differentiable in θ with derivatives passing under the integral; (R4) the Fisher information matrix I(θ) is positive definite and finite. Violations produce nonstandard asymptotics: support depending on θ (uniform(0,θ), shifted exponential) gives super-efficient estimators converging at rate n rather than √n; mixture models and change-points violate regularity and have non-normal limit distributions.

## 3. Sampling Distributions and Sufficiency

**Definition 3.1.** The *sampling distribution* of a statistic T(X) is the distribution of T(X) over repeated samples X ~ P_θ for fixed θ — it depends on θ unless T is ancillary. All frequentist inference (standard errors, p-values, confidence levels) is a statement about this distribution. The *statistic* T is a measurable function of the data; the *estimator* is the function T applied to a realized sample.

**Definition 3.2 (Sufficiency).** A statistic T(X) is *sufficient* for θ if the conditional distribution of X given T = t does not depend on θ: P_θ(X ∈ A | T = t) is the same for all θ. By the *factorization theorem* (Fisher–Neyman): T is sufficient iff the joint density/mass function factorizes as

f(x; θ) = g(T(x); θ) · h(x)

where g depends on the data only through T and h is θ-free. The factorization makes sufficiency checkable: group terms depending on θ (they must all be functions of T alone) from terms not depending on θ.

**Why sufficiency matters.** If T is sufficient, no estimator based on the full data can improve on one based on T alone — data reduction loses no information. Formally, for any estimator δ(X) there is an estimator δ̃(T) at least as good under convex loss (Rao–Blackwell). Sufficient statistics are the *minimal adequate reduction* of the data for inference.

**Minimal sufficiency.** Among sufficient statistics, a *minimal sufficient* statistic is the coarsest: T₁ is minimal if for every sufficient T₂ there is a function h with T₁ = h(T₂). Minimal sufficient statistics are unique up to one-to-one transformations (when they exist). Existence fails in some pathological models but holds for most exponential families (the natural statistic is minimal sufficient).

**Examples.** For X₁,…,Xₙ iid N(μ, σ²) with both unknown, T = (ΣXᵢ, ΣXᵢ²) is minimal sufficient; for known σ², T = ΣXᵢ = nX̄. For Bernoulli(p), T = ΣXᵢ ~ Binomial(n,p). For uniform(0,θ), T = max Xᵢ is sufficient — and its distribution depends on θ only through θ, making it also complete.

## 4. Ancillary and Complete Statistics

**Definition 4.1 (Ancillary).** A statistic A(X) is *ancillary* for θ if its sampling distribution does not depend on θ: P_θ(A ∈ B) is constant in θ. Ancillary statistics carry no direct information about θ but can affect conditional inference: conditioning on ancillary statistics can change estimator properties (Cox's example shows an ancillary whose conditioning reverses a decision). Basu's theorem: if T is complete sufficient and A is ancillary, then T ⊥ A. This is why ancillaries matter mainly through conditioning and through their interaction with sufficiency.

**Definition 4.2 (Complete).** A statistic T is *complete* for θ if E_θ[g(T)] = 0 for all θ implies g(T) = 0 a.s. for every θ — i.e., no nontrivial unbiased estimate of zero exists as a function of T. Completeness prevents "accidental" unbiased estimators of zero and is the key to uniqueness results.

## 5. Rao–Blackwell and Lehmann–Scheffé

**Theorem 5.1 (Rao–Blackwell).** Let T be sufficient for θ and δ(X) any estimator of g(θ) with finite variance. Then δ*(T) = E[δ(X) | T] satisfies: (i) δ* is a function of T alone; (ii) E_θ[δ*] = E_θ[δ] (same bias); (iii) Var_θ(δ*) ≤ Var_θ(δ) with strict inequality unless δ is already a function of T. Proof: conditional Jensen on squared error, or variance decomposition Var(δ) = Var(E[δ|T]) + E[Var(δ|T)] ≥ Var(δ*). ∎

Rao–Blackwell says: condition on sufficiency to never lose. It converts any estimator into one depending only on the sufficient statistic, at no cost in bias and a gain in variance.

**Theorem 5.2 (Lehmann–Scheffé).** If T is *complete* and sufficient for θ and δ(T) is unbiased for g(θ), then δ(T) is the *unique* UMVUE (uniformly minimum variance unbiased estimator) of g(θ). Proof: any other unbiased δ̃(T) gives E_θ[δ − δ̃] = 0 for all θ; completeness forces δ = δ̃ a.s.; Rao–Blackwell shows no estimator outside functions of T can beat it. ∎

This is the complete recipe for UMVUEs: find a complete sufficient statistic, find any unbiased estimator of g(θ), condition on T via Rao–Blackwell. For exponential families, the natural sufficient statistic is complete (under standard regularity), so UMVUEs exist broadly — e.g., X̄ is UMVUE for μ in normal with known σ²; s² is UMVUE for σ²; in Bernoulli, p̂ = X̄ is UMVUE for p.

## 6. Fisher Information and the Cramér–Rao Bound

**Definition 6.1 (Score).** For a regular model, the *score* is U(θ) = ∇_θ log f(X; θ) — the gradient of the log-likelihood for a single observation (or per-observation score; for n iid observations the total score is Σᵢ U(θ; Xᵢ)).

**Theorem 6.2 (Score properties).** Under regularity: E_θ[U(θ)] = 0 and Var_θ(U(θ)) = E_θ[U(θ)U(θ)ᵀ] = −E_θ[∇²_θ log f(X;θ)] = I(θ), the *Fisher information matrix*. Proof of E[U] = 0: differentiate ∫f(x;θ)dx = 1 under the integral to get ∫∇f dx = ∫f·U dx = 0. The information equality Var(U) = −E[∇²ℓ] follows by differentiating again. ∎

**Definition 6.3.** For n iid observations, total Fisher information is nI(θ) — information accumulates linearly in sample size. The *observed information* is −∇²ℓ(θ̂) evaluated at the MLE (data-dependent, always available); the *expected information* is nI(θ) evaluated at true θ. They agree asymptotically but differ in finite samples — observed information gives better-calibrated intervals in many models (e.g., it captures information about θ from the curvature actually realized).

**Theorem 6.4 (Cramér–Rao bound).** For any unbiased estimator T of a scalar estimand g(θ) (or vector with covariance matrix), under regularity:
Var_θ(T) ≥ [g′(θ)]² / I_n(θ)   (scalar case),
Cov_θ(T) ⪰ J_g(θ) I_n(θ)⁻¹ J_g(θ)ᵀ   (vector case, Cramér–Rao–Rao / information inequality),
where J_g = ∇g and I_n is total information. For the scalar case, unbiasedness gives E_θ[T] = g(θ); differentiating under the expectation yields Cov_θ(T, U_n) = g′(θ), and Cauchy–Schwarz gives Var_θ(T)·I_n(θ) ≥ g′(θ)², i.e., Var_θ(T) ≥ g′(θ)²/I_n(θ). ∎

**Efficiency.** An unbiased estimator achieving the bound is *efficient*. The bound applies only to unbiased estimators — biased estimators can have lower MSE (shrinkage estimators dominate X̄ for normal means under squared error, James–Stein). Efficiency is thus an unbiased-class concept; broader efficiency uses asymptotic variance (Part VI estimation theory).

**Geometric view.** Fisher information is the expected curvature of the log-likelihood — a Riemannian metric on Θ making the parameter space a statistical manifold. The Cramér–Rao bound is the Cauchy–Schwarz inequality in this geometry; asymptotic normality of MLEs says the manifold is locally Euclidean at rate √n.

## 7. Likelihood-Based Information Measures

Beyond Fisher information: the *Kullback–Leibler divergence* D(P_θ ‖ P_θ′) = E_θ[log(f_θ/f_θ′)] measures information for distinguishing θ from θ′; its second-order Taylor expansion in (θ′ − θ) gives ½(θ′−θ)ᵀI(θ)(θ′−θ) — Fisher information is the local KL curvature. This connects inference to information geometry (Part XVII) and explains why I(θ) controls asymptotic discrimination.

## 8. Exponential Families and Sufficiency

The *exponential family* f(x;θ) = h(x) exp{η(θ)ᵀT(x) − A(θ)} unifies most classical models (normal, Poisson, binomial, gamma, beta, multinomial). Properties: the natural statistic T(X) is sufficient; the MLE solves E_θ[T] = T̄; the Fisher information is the covariance of T (I(θ) = Var_θ[T(X)] under natural parameterization); conjugate priors exist for Bayesian analysis. Curved exponential families and nonregular cases (support depending on θ) lie outside.

## 9. Worked Computations

**Example 9.1 (Fisher information for normal mean).** For X ~ N(μ, σ²) with σ² known, log f = −(x−μ)²/(2σ²) − ½log(2πσ²). Score U(μ) = (x−μ)/σ²; E[U] = 0; I(μ) = Var(U) = E[(X−μ)²]/σ⁴ = 1/σ². Cramér–Rao: Var(X̄) ≥ σ²/n, achieved by X̄ — confirming efficiency. For unknown σ² jointly, I(μ, σ²) = diag(1/σ², 1/(2σ⁴)) under orthogonal parameterization (the off-diagonal vanishes because E[(X−μ)] = 0); information for μ and σ² is *orthogonal* — estimating one doesn't affect the other's precision asymptotically.

**Example 9.2 (Poisson information).** X ~ Poisson(λ): log f = x log λ − λ − log x!. Score U = x/λ − 1; I(λ) = E[(X/λ − 1)²] = Var(X)/λ² = λ/λ² = 1/λ. For n iid, I_n = n/λ ⇒ asymptotic variance of λ̂ = X̄_total/n is λ/n — matching the Poisson variance. The MLE λ̂ = x̄ is also the UMVUE (completeness of ΣXᵢ).

**Example 9.3 (Sufficiency by factorization: normal with unknown mean and variance).** Joint density f(x;μ,σ²) = (2πσ²)^{−n/2} exp{−Σ(xᵢ−μ)²/(2σ²)}. Write Σ(xᵢ−μ)² = Σ(xᵢ−x̄)² + n(x̄−μ)² — the key algebraic identity separating data-dependent from parameter-dependent terms. Then f = g(T;μ,σ²)·h(x) with T = (Σxᵢ, Σxᵢ²) (or equivalently (x̄, s²)) and h(x) = 1: the factorization shows T is sufficient — the data enter the likelihood only through these two statistics.

**Example 9.4 (Ancillary statistic).** For X₁,…,Xₙ iid N(μ, σ²) with both unknown, the residuals eᵢ = Xᵢ − X̄ have a distribution depending only on σ²/n-ish quantities — specifically the configuration (differences Xᵢ − Xⱼ) is ancillary for μ: its distribution doesn't depend on μ. Conditioning on the ancillary (the "shape" of the sample) can affect conditional properties of estimators; Basu's theorem then says the complete sufficient statistic (x̄, s²) is independent of the ancillary configuration — a nontrivial distributional fact with practical consequences for conditional inference.

**Information additivity.** For independent experiments (e.g., two independent samples), total Fisher information adds: I_{n₁+n₂}(θ) = I_{n₁}(θ) + I_{n₂}(θ) — information accumulates across independent data sources, justifying meta-analytic combination of likelihoods (the combined log-likelihood is the sum of individual log-likelihoods).

## 10. Failure Modes and Edge Cases

**Support depending on θ.** Uniform(0,θ), shifted exponential, and threshold models have likelihoods whose support changes with θ; regularity fails, MLE converges at rate n (not √n) to a non-normal limit (the minimum order statistic), and Cramér–Rao does not apply — the bound is not achievable because the model is nonregular. Extreme value theory (Part XII) is built on such boundary behavior.

**Non-identifiability.** Mixture models with unlabeled components, variance components in some designs, and models with exact collinearity have flat likelihood directions — the Fisher information matrix is singular, standard errors are infinite, and likelihood-based inference breaks down. Reparameterization (constraints, priors, penalization) is required.

**Misspecification.** When the true distribution is outside the model, the MLE converges to the *pseudo-true* parameter minimizing KL divergence — estimators remain consistent for that projection but standard errors from the model are wrong (sandwich/robust SEs fix this — Part VI/VIII).

**Infinite information / super-efficiency.** In nonregular problems (e.g., estimating a density at a point, or the uniform endpoint), estimators can achieve variance below the Cramér–Rao bound asymptotically — the bound applies only under regularity. Hodges' estimator shows superefficiency is possible at single parameter values at the cost of worse behavior nearby.

## 11. Likelihood Beyond i.i.d. Data

The i.i.d. likelihood L(θ) = Πf(xᵢ;θ) is the simplest case; real data are dependent, censored, truncated, or only partially observed. The general principle survives: the likelihood is the joint density/mass function of the *observed* data as a function of θ — P_θ(X_obs = x_obs), marginalizing over unobserved components.

**Dependent data.** For time series, the likelihood factorizes via conditional distributions: L(θ) = Πᵢ f(xᵢ|x₁,…,x_{i−1};θ)·f(x₁;θ) — each term is a one-step-ahead predictive density. For Markov processes, L = Π P(xᵢ|x_{i−1};θ)·P(x₁;θ). For spatial data, the joint density rarely factorizes — composite likelihoods (sum of pairwise conditional likelihoods) or Vecchia approximations are used. For missing data, the observed-data likelihood marginalizes missing values: L_obs(θ) = ∫f(x_obs, x_mis;θ)dx_mis — computationally hard, motivating EM and multiple imputation (Part XIX).

**Censored/truncated data.** Right-censored survival data contribute S(tᵢ) = P(T > tᵢ) for censored units and f(tᵢ) for events — the likelihood mixes densities and survival functions. Truncated data contribute f(xᵢ)/P(X ∈ truncation region;θ) — conditioning on selection. These are not ad hoc adjustments but the correct likelihoods for the observation mechanisms (Part XII).

**Latent variables.** For models with unobserved structure (mixtures, random effects, HMMs), the observed-data likelihood is a marginal: L(θ) = ∫Πᵢ f(xᵢ|zᵢ;θ)π(zᵢ;θ)dz — intractable directly, handled by EM (E-step computes posterior of z given θ, M-step maximizes expected complete-data likelihood) or MCMC (Part XVI). The EM algorithm's E-step is exactly conditional expectation — the same object as in CH014.

## 12. The Likelihood Principle and Its Limits

The likelihood principle — all θ-information is in L(θ;x) — has a precise scope: it applies to inference *within* a fixed model for fixed data, not to experimental design (where stopping rules and sample size carry information the likelihood ignores), not to model selection (comparing models requires more than within-model likelihood — see AIC/BIC, Part XVII), and not to hierarchical/marginal likelihood contexts where the relevant likelihood is a marginal over random effects. Birnbaum's theorem attempts to derive the principle from sufficiency + conditionality axioms, but the conditionality principle is itself contestable — the debate (Part XXIII philosophy) shows even the foundations admit multiple coherent positions.

**Profile and marginal likelihoods.** For nuisance parameters λ, the *profile likelihood* L_p(θ) = max_λ L(θ,λ) is used for inference on θ of interest; the *marginal likelihood* L_m(θ) = ∫L(θ,λ)π(λ)dλ is the Bayesian analogue integrating out λ. These differ: profile likelihood conditions on λ̂ (plug-in), marginal likelihood averages — the latter is more robust to nuisance uncertainty but requires priors on λ. Restricted maximum likelihood (REML) corrects the bias in variance-component estimation that ML suffers by accounting for lost degrees of freedom — essential in mixed models (Part VIII).

## 13. Conclusion / Synthesis

Likelihood theory organizes inference around three reductions: the likelihood L(θ;x) contains all θ-information (likelihood principle); sufficiency T(X) reduces data without loss (factorization theorem); completeness + unbiasedness yields uniqueness (Lehmann–Scheffé). Fisher information quantifies local information, bounds unbiased variance (Cramér–Rao), and generates asymptotic normality. Identifiability must hold before any of this applies. These foundations are prerequisites for estimation (CH022), intervals (CH023), and testing (CH024).

## Cross-References

- Chapter CH022 (Point Estimation; STAT-06-022) — MLE, UMVUE, efficiency applications
- Chapter CH023 (Interval Estimation; STAT-06-023) — Fisher information in interval width
- Chapter CH024 (Hypothesis Testing; STAT-06-024) — likelihood ratio tests, score tests
- Part II distributions (STAT-02) — exponential family members
- Part XVII information theory (STAT-17) — KL divergence, Fisher information geometry
- Part XXV theorem library (STAT-25) — formal proofs of Rao–Blackwell, Cramér–Rao

## References / Further Reading

- Lehmann, E. L. & Casella, G. (1998). *Theory of Point Estimation*, 2nd ed. Springer. — the definitive reference.
- Lehmann, E. L. & Romano, J. P. (2005). *Testing Statistical Hypotheses*, 3rd ed. Springer.
- Casella, G. & Berger, R. L. (2002). *Statistical Inference*, 2nd ed. Duxbury. — accessible comprehensive treatment.
- Fisher, R. A. (1922). On the mathematical foundations of theoretical statistics. *Phil. Trans. R. Soc. A* 222, 309–368. — sufficiency and likelihood origins.
- Neyman, J. & Pearson, E. S. (1933). On the problem of the most efficient tests of statistical hypotheses. *Phil. Trans. R. Soc. A* 231, 289–337.
- Efron, B. & Hinkley, D. V. (1978). *Assessing the Accuracy of Maximum Likelihood Estimates*. Chapman & Hall — observed information.
- Amari, S.-I. (2016). *Information Geometry and Its Applications*. Springer — Fisher information as metric.
