---
domain_id: STAT-28-109
title: Reference Encyclopedia A — Probability Distributions and Probability Theorems
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p28-30
keywords: [encyclopedia, probability distributions, exponential family, limit theorems, Kolmogorov, Berry-Esseen, concentration inequalities, distribution relationships]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/28_REFERENCE_ENCYCLOPEDIAS/ENCYC_A_DISTRIBUTIONS_THEOREMS/CH109_ENCYCLOPEDIA_DISTRIBUTIONS_THEOREMS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Reference Encyclopedia A — Probability Distributions and Probability Theorems

## Abstract

This chapter is the first of the reference encyclopedias of the corpus: a structured catalogue of the foundational probability distributions and the limit, inequality, and structural theorems on which all of probability theory and statistical inference rest. Each entry gives a precise definition or statement, the conditions under which it holds, canonical references, and pointers to the chapters that develop the topic in depth. The purpose is navigational and archival: a reader needing a distribution's moments, an exponential-family conjugate, a limit theorem's hypothesis set, or a canonical citation can locate it here without consulting a textbook index.

## Keywords

Probability distributions, exponential family, conjugate priors, limit theorems, Kolmogorov's laws, Berry–Esseen bound, concentration inequalities, random variables.

## 1. Encyclopedia of Core Probability Distributions

**Entry 1.1 — Bernoulli(p).** PMF f(k) = pᵏ(1−p)^(1−k), k ∈ {0,1}; mean p, variance p(1−p); MGF (1−p+peᵗ); PGF q+pt. The atomic building block of all discrete models; the exponential-family form with natural statistic x and natural parameter log(p/(1−p)) makes it the conjugate likelihood for the beta prior (see Part II distribution chapters; exponential-family structure in Chapter 6 of Part VI topic "Statistical Inference Foundations"). Canonical reference: Johnson, Kotz & Kemp, *Univariate Discrete Distributions* (1992).

**Entry 1.2 — Binomial(n,p).** Sum of n iid Bernoulli(p); PMF C(n,k)pᵏ(1−p)ⁿ⁻ᵏ; mean np, variance np(1−p); MGF (q+peᵗ)ⁿ. Arises from fixed-n Bernoulli trials; approximated by Poisson when n→∞, np→λ and by N(np, npq) when np large (de Moivre–Laplace). Conjugate prior is beta. Canonical reference: Feller, *An Introduction to Probability Theory and Its Applications*, Vol. I.

**Entry 1.3 — Geometric(p).** Number of trials until first success (support {1,2,…}, mean 1/p) or number of failures before first success (support {0,1,…}, mean q/p) — always check which convention a source uses. Memoryless: P(X > m+n | X > m) = P(X > n). This memorylessness characterizes the geometric among discrete distributions on {1,2,…} and the exponential among continuous distributions on ℝ⁺. Canonical reference: Johnson, Kotz & Kemp (1992).

**Entry 1.4 — Negative binomial.** Two common parameterizations: (i) number of failures before r successes, P(X=k) = C(k+r−1,k)pʳqᵏ, mean rq/p; (ii) number of trials until r successes, mean r/p. Overdispersed relative to Poisson (variance = mean + mean²/r). Conjugate prior gamma when r fixed. Canonical reference: Johnson, Kotz & Kemp (1992); count-model treatment in Part XIV (categorical/count data chapters).

**Entry 1.5 — Hypergeometric(N,K,n).** Draws without replacement: P(X=k) = C(K,k)C(N−K,n−k)/C(N,n); mean nK/N; variance n(K/N)(1−K/N)(N−n)/(N−1) — the finite-population correction (N−n)/(N−1) distinguishes it from the binomial. Canonical reference: Johnson, Kotz & Kemp (1992).

**Entry 1.6 — Poisson(λ).** PMF e⁻λ λᵏ/k! on {0,1,…}; mean = variance = λ; PGF e^{λ(t−1)}. Model for rare independent events in fixed exposure; arises as binomial limit and as the law of counts in Poisson processes (Part IV stochastic processes). Canonical reference: Feller Vol. I; Kingman, *Poisson Processes* (1993).

**Entry 1.7 — Uniform.** Continuous U(a,b) with density 1/(b−a); also discrete uniform. Maximum-entropy distribution on a bounded interval with no other constraints; order statistics of uniforms are Beta-distributed, the basis of probability integral transform and empirical-process theory (Part XI nonparametrics). Canonical reference: Johnson, Kotz & Balakrishnan, *Continuous Univariate Distributions*, Vol. 1.

**Entry 1.8 — Normal N(μ,σ²).** Density (2πσ²)^(−1/2) exp(−(x−μ)²/2σ²). The central distribution of the corpus: the CLT (Entry 2.6) makes it the universal limit of standardized sums; the score equation for μ is linear, giving closed-form MLEs; it is the conjugate prior family for the normal likelihood; multivariate generalization is the MVN. Notation convention must always be declared — "N(0,1)" in some texts denotes variance 1 while precision-parameterized variants differ. Canonical reference: Johnson, Kotz & Balakrishnan Vol. 1; Feller Vol. II.

**Entry 1.9 — Exponential(λ).** Density λe^(−λx) on ℝ⁺; mean 1/λ; memoryless (characterizes it on ℝ⁺); waiting-time distribution of Poisson processes; special case of gamma with shape 1; the distribution of inter-arrival times and of minimum order statistics of exponentials. Canonical reference: Johnson, Kotz & Balakrishnan Vol. 1.

**Entry 1.10 — Gamma(α,β).** Density βᵅx^(α−1)e^(−βx)/Γ(α); shape α, rate β (scale 1/β in the alternate parameterization). Sum of α iid exponentials when α integer; conjugate prior for Poisson rate and exponential rate; appears as the mixing distribution producing Student-t and as the prior for precision in normal models. Canonical reference: Johnson, Kotz & Balakrishnan Vol. 1.

**Entry 1.11 — Beta(α,β).** Density x^(α−1)(1−x)^(β−1)/B(α,β) on (0,1); conjugate prior for Bernoulli/binomial proportions; uniform when α=β=1; arcsine law when α=β=½. Mean α/(α+β). Canonical reference: Johnson, Kotz & Balakrishnan Vol. 1.

**Entry 1.12 — Chi-square(ν).** Gamma(ν/2, 1/2); sum of ν squared standard normals; the null distribution of many quadratic-form statistics (Pearson's chi-square, likelihood-ratio statistics under Wilks' theorem). Canonical reference: Johnson, Kotz & Balakrishnan Vol. 1.

**Entry 1.13 — Student's t(ν).** Standardized normal over sqrt(chi-square(ν)/ν); arises as the distribution of (X̄−μ)/(s/√n) under normal sampling; heavy tails approaching Cauchy as ν→1; t(ν) → N(0,1) as ν→∞. Canonical reference: Student (1908); Johnson, Kotz & Balakrishnan Vol. 1.

**Entry 1.14 — F(ν₁,ν₂).** Ratio of scaled chi-squares; null distribution of ANOVA F-statistics and of the squared t-statistic (t² ~ F(1,ν₂)). Canonical reference: Johnson, Kotz & Balakrishnan Vol. 1.

**Entry 1.15 — Weibull.** Density (k/λ)(x/λ)^(k−1)exp(−(x/λ)ᵏ); shape k controls hazard shape (k<1 decreasing, k=1 exponential, k>1 increasing); the standard parametric model for reliability/lifetime data (Part XII). Canonical reference: Johnson, Kotz & Balakrishnan Vol. 1; Lawless, *Statistical Models and Methods for Lifetime Data*.

**Entry 1.16 — Lognormal.** If log X ~ N(μ,σ²), X is lognormal; heavy right tail; standard model for incomes, particle sizes, survival times. Moments: E[X] = exp(μ+σ²/2). Canonical reference: Johnson, Kotz & Balakrishnan Vol. 1.

**Entry 1.17 — Pareto.** Power-law tail P(X>x) ∝ x^(−α); infinite variance when α ≤ 2; the classical model for wealth, city sizes, file sizes; enters extreme-value theory as the Fréchet domain of attraction (Part XII). Canonical reference: Arnold, *Pareto Distributions* (1983).

**Entry 1.18 — Cauchy(μ,γ).** Density γ/(π((x−μ)²+γ²)); undefined mean and variance; the t(1) distribution; a standard counterexample to the LLN and to variance-based methods. Canonical reference: Feller Vol. II.

**Entry 1.19 — Multinomial, multivariate normal, Dirichlet, Wishart.** The multivariate catalogue: multinomial(n; p₁,…,p_k) generalizes binomial to k categories; MVN N_k(μ,Σ) is the workhorse of multivariate statistics (Part VIII); Dirichlet is the conjugate prior for multinomial probabilities and the neutral-to-the-right prior in Bayesian nonparametrics; Wishart W_k(ν,Σ) is the conjugate prior for MVN precision and the distribution of scatter matrices of Gaussian samples. Canonical references: Johnson, Kotz & Balakrishnan Vol. 2; Muirhead, *Aspects of Multivariate Statistical Theory* (1982).

**Entry 1.20 — Heavy-tailed, stable, and mixture families.** The stable laws (Gnedenko–Kolmogorov 1954; Samorodnitsky & Taqqu, *Stable Non-Gaussian Random Processes*, 1994) are the only nondegenerate limits of normalized sums of iid variables with infinite variance — generalizing the CLT. Mixture distributions (normal mixtures, contaminated normals) model outliers and heterogeneity; the contaminated-normal mixture underlies robust-estimation theory (Part XI). Truncated and censored variants arise throughout survival and sampling (Part XII).

## 2. Characteristic Tools and Distribution Families Beyond the Core Catalogue

Several distributional tools recur across the whole corpus and deserve their own mini-entries before the theorem catalogue.

**MGF, PGF, and CF machinery.** The moment-generating function M_X(t) = E[e^{tX}] and probability-generating function G_X(s) = E[s^X] encode all moments when they exist in a neighborhood of zero; the characteristic function φ_X(t) = E[e^{itX}] always exists and uniquely determines the distribution (Lévy's continuity theorem: pointwise convergence of CFs implies weak convergence — the Fourier-analytic route to CLTs, used in Gnedenko & Kolmogorov 1954). Products of independent variables' MGF/CF correspond to convolutions of distributions — the mechanism behind stability properties.

**Exponential family unification.** Distributions whose PMF/PDF can be written f(x;θ) = h(x)exp(θᵀT(x) − A(θ)) — normal, Poisson, gamma, beta, binomial, multinomial, and their conjugate-prior partners — share closed-form cumulants (derivatives of the log-partition A(θ)), sufficiency of T(X), and conjugate Bayesian updating. This single structural fact organizes the bulk of Part VI estimation theory and of conjugate-prior tables in Part VII.

**Conjugate-prior table (canonical).** Normal likelihood with known variance ↔ normal prior; normal with unknown variance ↔ normal–inverse-gamma; Poisson rate ↔ gamma; Bernoulli proportion ↔ beta; multinomial probabilities ↔ Dirichlet; exponential rate ↔ gamma; normal precision matrix ↔ Wishart. Each entry also appears in Part VII Bayesian chapters; here it serves as the quick-reference bridge between likelihood families and prior families.

**Quantile and hazard functions.** The quantile function Q(p) = F⁻¹(p) defines medians, quartiles, VaR, and all L-quantile estimators used in risk and quantile regression (Part XII/Part XIV). The hazard h(x) = f(x)/S(x) and cumulative hazard H(x) = −log S(x) are the survival-analysis coordinate system (Part XII); for the exponential, h is constant — the memorylessness signature.

**Order statistics and extremes.** For iid X₁,…,Xₙ, the kth order statistic X₍ₖ₎ has density n!/(k−1)!(n−k)! F^{k−1}(x)(1−F)^{n−k}f(x); the maximum drives the Fisher–Tippett theorem (Entry 2.20) and the minimum of exponentials is again exponential with rate nλ. Extreme-value inference, spacings, and record theory all build on these formulas.

**Distribution relationships (quick map).** Binomial → Poisson (n→∞, np→λ); t(ν) → N(0,1) as ν→∞; F(ν₁,ν₂) = [t²(ν₁) scaled]; chi-square(ν) = Gamma(ν/2, ½); exponential = gamma(1); geometric is the discrete memoryless law; lognormal, Weibull, gamma, and inverse-gamma interconvert under power transforms; Student-t is a normal–inverse-gamma scale mixture; Cauchy = t(1). The full relationship graph is mirrored in the knowledge-graph registry (support collection, 34_KNOWLEDGE_GRAPH).

## 3. Encyclopedia of Probability Theorems

**Entry 2.1 — Kolmogorov's axioms.** P(∅)=0, P(Ω)=1, countable additivity for disjoint events. Foundation of measure-theoretic probability (Kolmogorov 1933, *Foundations of the Theory of Probability*; Billingsley, *Probability and Measure*, 1995). Every probability statement in the corpus reduces to these.

**Entry 2.2 — Law of total probability / Bayes' theorem.** P(A) = Σⱼ P(A|Bⱼ)P(Bⱼ) for a partition {Bⱼ}; Bayes: P(Bⱼ|A) ∝ P(A|Bⱼ)P(Bⱼ). The engine of all Bayesian inference (Part VII). Canonical reference: Cox, *Algebra of Probabilistic Inference* (1961).

**Entry 2.3 — Kolmogorov's 0–1 law.** For iid (more generally, tail-measurable) events, tail events have probability 0 or 1. Explains why long-run frequencies of iid events stabilize. Canonical reference: Durrett, *Probability: Theory and Examples*.

**Entry 2.4 — Borel–Cantelli lemmas.** First lemma: if ΣP(Aₙ) < ∞ then P(Aₙ i.o.) = 0 (no regularity needed beyond countable additivity). Second lemma: if the Aₙ are independent and ΣP(Aₙ) = ∞ then P(Aₙ i.o.) = 1. The second is the standard tool for proving SLLN-type results. Canonical reference: Billingsley (1995).

**Entry 2.5 — Kolmogorov's maximal inequality.** For a martingale {Mₙ} and λ>0, P(max_{k≤n}|Mₖ| ≥ λ) ≤ E[Mₙ²]/λ². The martingale analogue of Chebyshev; the engine of almost-sure convergence proofs and of sequential-analysis boundary-crossing arguments. Canonical reference: Durrett; Williams, *Probability with Martingales* (1991).

**Entry 2.6 — Weak and strong laws of large numbers.** Weak LLN: X̄ₙ →ᵖ μ under minimal conditions (Khinchin's theorem for iid finite mean; general forms via truncation). Strong LLN: X̄ₙ → μ a.s. under E|X| < ∞ (Kolmogorov 1930); Etemadi's proof (1981) gives a notably short argument for iid case. Canonical references: Kolmogorov (1933); Etemadi (1981, *Annals of Probability*); Durrett.

**Entry 2.7 — Central limit theorem and refinements.** The Lindeberg–Feller CLT: for independent (not necessarily identically distributed) Xᵢ with finite variances, if the Lindeberg condition holds, Σ(Xᵢ−μᵢ)/sₙ ⇒ N(0,1). Lyapunov's condition (finite (2+δ) moments) is a simpler sufficient condition. Canonical references: Lindeberg (1922); Feller Vol. II; Gnedenko & Kolmogorov (1954); van der Vaart, *Asymptotic Statistics* (1998), Ch. 2. The multivariate CLT extends to random vectors; the functional CLT (Donsker's theorem) to processes.

**Entry 2.8 — Berry–Esseen bound.** supₓ|Fₙ(x) − Φ(x)| ≤ C·ρ/σ³/√n with ρ = E|X−μ|³ and an absolute constant C ≈ 0.4748 (Esseen 1945; Berry 1941). Quantifies the rate of CLT convergence — the foundation of Edgeworth expansions and of finite-sample accuracy assessments. Canonical references: Berry (1941); Esseen (1945); Petrov, *Sums of Independent Random Variables*.

**Entry 2.9 — Slutsky's theorem and continuous mapping theorem.** If Xₙ ⇒ X and Yₙ ⇒ c (constant), then Xₙ+Yₙ ⇒ X+c, XₙYₙ ⇒ cX, etc.; continuous mapping: g continuous implies g(Xₙ) ⇒ g(X). These two lemmas carry virtually all applied asymptotic arguments — combining convergent sequences and passing statistics through continuous functions (e.g., sample variance → σ²). Canonical reference: Billingsley (1999, *Convergence of Probability Measures*).

**Entry 2.10 — Delta method.** If √n(Tₙ−θ) ⇒ N(0,σ²) and g differentiable at θ with g′(θ)≠0, then √n(g(Tₙ)−g(θ)) ⇒ N(0,σ²g′(θ)²). The workhorse converting CLTs on parameters to CLTs on functions of parameters — standard errors for odds ratios, log hazards, transformed means. Canonical reference: van der Vaart (1998), Ch. 3.

**Entry 2.11 — Markov's and Doob's inequalities.** P(X≥a) ≤ E[X]/a for nonnegative X (Markov); Doob's maximal inequalities for submartingales: P(max_{k≤n} Mₖ ≥ λ) ≤ E[Mₙ⁺]/λ and Lᵖ versions. Together they convert moment conditions into tail-probability and maximal bounds — the entry point to all concentration arguments. Canonical references: Billingsley (1995); Williams (1991).

**Entry 2.12 — Chebyshev, Hölder, Minkowski, Cauchy–Schwarz inequalities.** P(|X−μ|≥kσ) ≤ 1/k² (Chebyshev); E|XY| ≤ (E|X|ᵖ)^{1/p}(E|Y|ᵠ)^{1/q} (Hölder, 1/p+1/q=1); triangle inequality in Lᵖ (Minkowski); |E[XY]| ≤ √(E[X²]E[Y²]) (Cauchy–Schwarz). The basic toolkit for moment bounds; Cauchy–Schwarz underlies the correlation bound |ρ|≤1 and covariance inequalities throughout regression theory. Canonical reference: any real-analysis text; used pervasively in Part VI.

**Entry 2.13 — Chernoff, Hoeffding, Bernstein, McDiarmid, Azuma–Hoeffding.** The concentration-inequality family: Chernoff bounds exponentiate Markov's inequality applied to e^{tX} (optimal exponential tail decay for sums); Hoeffding (1963) gives P(|X̄−μ|≥t) ≤ 2exp(−2nt²/(b−a)²) for bounded variables; Bernstein trades variance for boundedness assumptions; McDiarmid (1989) extends Hoeffding to functions of independent variables with bounded differences (the engine of modern learning-theory generalization bounds, Part XV); Azuma–Hoeffding is the martingale version. Canonical references: Hoeffding (1963); McDiarmid (1989); Boucheron, Lugosi & Massart, *Concentration Inequalities* (2013).

**Entry 2.14 — Jensen's inequality.** For convex φ, φ(E[X]) ≤ E[φ(X)] (and reversed for concave). Underlies the variance identity Var(X) = E[X²]−(E[X])² ≥ 0, the arithmetic-geometric mean inequality, KL-divergence nonnegativity (since KL = E[log(dP/dQ)] and −log is convex), and every moment bound in the corpus. Canonical reference: standard; see Part III inequalities chapter.

**Entry 2.15 — Doob's martingale convergence theorems.** L¹-bounded submartingales converge a.s.; nonnegative supermartingales converge a.s. The martingale convergence theorem is the deepest convergence result in probability and the basis of martingale-based inference, optional stopping (with care — optional stopping fails without UI), and stochastic-process theory (Part IV). Canonical reference: Williams (1991); Durrett.

**Entry 2.16 — Kolmogorov extension and consistency theorems.** Kolmogorov's extension theorem constructs a process on infinite product spaces from consistent finite-dimensional distributions (the Ionescu-Tulcea theorem extends to non-product cases). Without it, statements like "let X₁,X₂,… be iid" have no rigorous meaning. Canonical reference: Kallenberg, *Foundations of Modern Probability* (2002), Ch. 6.

**Entry 2.17 — Radon–Nikodym and Lebesgue decomposition.** Any measure μ decomposes uniquely as μ = μ_ac + μ_sing w.r.t. a dominating measure ν; the density dμ_ac/dν is the Radon–Nikodym derivative. This is the formal machinery behind likelihoods, change of measure (Girsanov), absolute continuity of distributions, and the distinction between dominated and singular statistical models. Canonical references: Billingsley (1995); Kallenberg (2002).

**Entry 2.18 — Glivenko–Cantelli theorem.** The empirical CDF F̂ₙ converges uniformly to F almost surely: supₓ|F̂ₙ(x)−F(x)| → 0 a.s. The uniform LLN; the foundation of empirical-process theory, M-estimation consistency, and nonparametric inference (Part XI). Canonical references: van der Vaart & Wellner, *Weak Convergence and Empirical Processes* (1996); van der Vaart (1998).

**Entry 2.19 — Donsker's theorem / functional CLT.** The empirical process √n(F̂ₙ−F) converges weakly in the space of cadlag functions to a Brownian bridge. The infinite-dimensional extension of the CLT; underlies bootstrap consistency and empirical-process-based inference. Canonical reference: Billingsley (1999); van der Vaart & Wellner (1996).

**Entry 2.20 — Extreme value theorems.** Fisher–Tippett–Gnedenko: normalized maxima converge to one of three types (Gumbel, Fréchet, Weibull), unified as the generalized extreme value family. The peaks-over-threshold analogue (Balkema–de Haan) gives the generalized Pareto limit. These theorems formalize why maxima behave differently from sums and underlie all extreme-value inference (Part XII). Canonical references: Fisher & Tippett (1928); Gnedenko (1943); de Haan & Ferreira, *Extreme Value Theory* (2006).

## 4. Navigational Notes and Cross-Reference Map

Entries above are indexed by entry number for internal cross-reference. Part II chapters develop entries 1.1–1.20 in full rigor (definitions, CDFs, MGF/CF derivations, estimation); Part III develops entries 2.1–2.20 with proofs; Part VI applies the exponential-family structure (entry 1.7-class objects) to estimation theory. Researchers requiring moment tables beyond those listed should consult Johnson–Kotz–Balakrishnan Vols. 1–2 (continuous) and Johnson–Kotz–Kemp (discrete); for multivariate distributions Muirhead (1982) and Fang, Kotz & Ng, *Symmetric Multivariate and Related Distributions* (1990). For distributional relationships and simulation algorithms, see the software/algorithm encyclopedia in Chapter 112 of this part.

## 5. Conclusion / Synthesis

The probability-distribution and theorem encyclopedias anchor the corpus: distributions supply the parametric vocabulary for models, and the theorems supply the asymptotic and probabilistic guarantees that make statistical inference possible. Every later chapter — estimation, testing, Bayesian computation, learning theory, extreme values — is a specialization of one or more entries above.

## Cross-References

- Chapter 109 (Reference Encyclopedia A — Distributions and Theorems; STAT-28-109)
- Chapter 21 of Part II topic "Statistical Inference Foundations" (Chapter 21, STAT-06-021)
- Chapter 63 of Part XVI "Monte Carlo and MCMC" (STAT-16-063)
- Extreme-value theory, Part XII (Chapter 45–48 topic range)

## References / Further Reading

- Feller, W. (1968). *An Introduction to Probability Theory and Its Applications*, Vols. I–II. Wiley.
- Billingsley, P. (1995). *Probability and Measure*. Wiley.
- Durrett, R. (2019). *Probability: Theory and Examples*, 5th ed. Cambridge.
- van der Vaart, A. W. (1998). *Asymptotic Statistics*. Cambridge.
- Johnson, N. L., Kotz, S., Kemp, A. W. (1992). *Univariate Discrete Distributions*, 2nd ed. Wiley.
- Johnson, N. L., Kotz, S., Balakrishnan, N. (1994). *Continuous Univariate Distributions*, Vols. 1–2. Wiley.
- Gnedenko, B. V., Kolmogorov, A. N. (1954). *Limit Distributions for Sums of Independent Random Variables*. Addison-Wesley.
- de Haan, L., Ferreira, A. (2006). *Extreme Value Theory: An Introduction*. Springer.
- Boucheron, S., Lugosi, G., Massart, P. (2013). *Concentration Inequalities: A Nonasymptotic Theory of Independence*. Oxford.
- Kolmogorov, A. N. (1933). *Foundations of the Theory of Probability*. Springer (English trans. 1950).
