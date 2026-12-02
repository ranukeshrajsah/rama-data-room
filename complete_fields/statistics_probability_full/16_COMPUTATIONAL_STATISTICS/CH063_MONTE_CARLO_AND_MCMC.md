---
domain_id: STAT-16-063
title: Monte Carlo Integration and Markov Chain Monte Carlo — From Crude MC to HMC, SMC, and ABC
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p16-18-v2
keywords: [Monte Carlo integration, MCMC, Metropolis-Hastings, Gibbs sampling, HMC, NUTS, SMC, particle filter, ABC, effective sample size, Monte Carlo standard error, burn-in, multimodality]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/16_COMPUTATIONAL_STATISTICS/CH063_MONTE_CARLO_AND_MCMC.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Monte Carlo Integration and Markov Chain Monte Carlo — From Crude MC to HMC, SMC, and ABC

## Abstract

Monte Carlo methods replace intractable integrals and normalizing constants by simulation-based estimates whose error decreases as $n^{-1/2}$ regardless of dimension — a property that makes them indispensable in Bayesian computation, likelihood-free inference, and rare-event analysis, at the price of stochastic error that must itself be estimated. This chapter develops the theory of Monte Carlo integration (crude MC, importance sampling, stratification, QMC review), the Markov-chain machinery of MCMC (stationarity, detailed balance, burn-in, mixing, effective sample size), the Metropolis–Hastings algorithm and its adaptive variants, Gibbs sampling, Hamiltonian Monte Carlo and NUTS, sequential Monte Carlo and particle filters/smoothers, and likelihood-free methods (ABC, synthetic likelihood). It closes with diagnostics — trace plots, $\hat R$, ESS, MCSE — and a worked numerical example comparing estimators.

## Keywords
Monte Carlo integration; importance sampling; Metropolis-Hastings; Gibbs sampler; Hamiltonian Monte Carlo; NUTS; sequential Monte Carlo; particle filter; approximate Bayesian computation; effective sample size; Monte Carlo standard error.

## 1. Monte Carlo Integration

The primitive problem: estimate $\mu = E_{p}[g(X)] = \int g(x) p(x)\,dx$ when $p$ is known up to a constant or $g$ is too complex for quadrature. Draw $X_1, \ldots, X_n \sim p$ i.i.d.; the estimator $\hat\mu_n = \frac{1}{n}\sum_i g(X_i)$ is unbiased with variance $\sigma_g^2/n$, $\sigma_g^2 = \mathrm{Var}_p[g(X)]$, by the weak law and CLT. The **Monte Carlo standard error** $\widehat{SE} = s_g/\sqrt{n}$ is itself a computable statistic — the key distinction from deterministic quadrature, whose error bounds are analytic.

Dimension-independence is the great virtue: while tensor-product quadrature needs $k^d$ points, MC needs $O(\sigma^2/\varepsilon^2)$ points for error $\varepsilon$ in any dimension [ESTABLISHED]. The cost is the slow $n^{-1/2}$ rate.

**Importance sampling.** When drawing from $p$ is impossible or inefficient (rare-event probabilities, normalizing constants), sample instead from a proposal $q$ with $q(x)>0$ wherever $p(x)g(x)\neq 0$ and estimate

$$\hat\mu_{IS} = \frac{1}{n}\sum_{i=1}^n \frac{p(X_i)g(X_i)}{q(X_i)}, \qquad X_i \sim q,$$

an unbiased estimator of $\int p g\,dx$ (the normalizing constant cancels in ratios). Efficiency is governed by the $\chi^2$-divergence $\chi^2(p\cdot g / q)$: the second moment of the weight $w = pg/q$ is finite iff the divergence is finite, and variance is minimized by $q \propto |g|p$ — the zero-variance ideal, never available in practice. Defensive mixtures $q = \alpha p + (1-\alpha) q_0$ protect against weight degeneracy when $q_0$ is misspecified [ESTABLISHED].

**Worked example.** Estimate $\Pr(X > 3)$ for $X \sim N(0,1)$ ($\approx 1.35\times10^{-3}$) by crude MC: at $n = 10^6$ expect ~1,350 hits, SE $\approx 3.7\times10^{-5}$ (2.7% relative error). Importance sampling from $q = N(3, 1)$ concentrates samples in the tail; the estimator $\frac{1}{n}\sum \frac{\varphi(X_i)}{q(X_i)}\mathbb{1}\{X_i>3\}$ achieves ~10× smaller variance at equal $n$ — and the gain grows exponentially with the threshold.

## 2. Markov Chain Monte Carlo: Theory

When neither $p$ nor its normalizing constant is tractable, MCMC constructs a Markov chain whose stationary distribution is the target $\pi$ and reads off samples. Formal requirements: a transition kernel $K(x, dy)$ that is **$\pi$-invariant** ($\pi K = \pi$, i.e., $\pi$ is a stationary distribution), **irreducible** (can reach any positive-probability set from anywhere), and **aperiodic**. Under these conditions the ergodic theorem for Markov chains gives

$$\frac{1}{n}\sum_{t=1}^n g(X_t) \xrightarrow{a.s.} E_\pi[g] \quad \text{as } n \to \infty,$$

for $\pi$-integrable $g$ [ESTABLISHED]. The price: samples are correlated, so the effective sample size $ESS = n / (1 + 2\sum_{k\ge1}\rho_k)$ (with $\rho_k$ the autocorrelation at lag $k$) replaces $n$, and the Monte Carlo error is $SE = \sigma_g/\sqrt{ESS}$.

**Two design principles.** (i) *Detailed balance* (reversibility): $\pi(x)K(x,y) = \pi(y)K(y,x)$ is a *sufficient* condition for invariance, used by all Metropolis-type algorithms. (ii) *Gibbs conditional structure*: updating one coordinate (or block) at a time from its full conditional $\pi(x_j \mid x_{-j})$ automatically preserves $\pi$ — no accept/reject needed when conditionals are available in closed form.

**Convergence diagnostics.** Burn-in is the initial transient before stationarity; in practice discarded adaptively. The $\hat R$ statistic (Gelman–Rubin, improved by Vehtari et al. 2021 as rank-normalized split-$\hat R$) compares between-chain to within-chain variance across multiple chains — values $\lesssim 1.01$ are the modern threshold. Trace plots reveal non-stationarity and multimodality that scalar diagnostics miss; ESS and MCSE quantify remaining Monte Carlo error. All diagnostics are necessary-not-sufficient: a chain can pass $\hat R$ while stuck in one mode of a multimodal target [ESTABLISHED; the unreliability of diagnostics in multimodal settings is CONTESTED territory].

## 3. Metropolis–Hastings and Adaptive Variants

The Metropolis–Hastings algorithm (Metropolis et al. 1953; Hastings 1970): given current $x$, propose $y \sim q(x,\cdot)$, accept with probability

$$\alpha(x,y) = \min\left\{1,\; \frac{\pi(y)\,q(y,x)}{\pi(x)\,q(x,y)}\right\}.$$

The normalizing constant of $\pi$ cancels — this is what makes MCMC work for unnormalized densities. Special cases: **Metropolis** ($q$ symmetric, $q(y,x)=q(x,y)$), **independence MH** ($q$ fixed), **random-walk MH** ($y = x + \varepsilon$, $\varepsilon \sim N(0, s^2)$). The proposal scale $s$ trades acceptance rate against step size; the optimal acceptance rate is ≈ 0.234 asymptotically for random-walk MH in high dimensions (Roberts, Gelman & Gilks 1997) and ≈ 0.574 for HMC [ESTABLISHED].

Adaptive MCMC (Haario et al. 2001) learns a proposal covariance from the chain's own history — the **adaptive Metropolis** algorithm uses the empirical covariance of past samples scaled by $2.38^2/d$. Validity requires diminishing adaptation (adaptation probabilities → 0) to preserve ergodicity; modern implementations (Stan, PyMC) adapt during warmup then freeze. Other advances: delayed-rejection MH, population MCMC (differential evolution moves, ter Braak 2006), and parallel tempering for multimodal targets.

## 4. Gibbs Sampling

When full conditionals $\pi(x_j \mid x_{-j})$ are tractable, the **Gibbs sampler** cycles through coordinates sampling each conditional in turn. Each sweep is a composition of MH kernels with acceptance 1, hence preserves $\pi$. Strengths: trivial to implement, excellent for conditionally conjugate hierarchical models (normal-normal, beta-binomial, Dirichlet-multinomial), and automatically adaptive to local geometry per coordinate. Weaknesses: slow mixing under strong posterior correlation (the classic "funnel" pathology in hierarchical models), sensitivity to parameterization (non-centered vs. centered parameterizations — a chapter-length topic in itself), and the need for closed-form or samplable conditionals, which fails for e.g. logistic regression coefficients [ESTABLISHED].

## 5. Hamiltonian Monte Carlo and NUTS

HMC (Duane et al. 1987; Neal 2011) exploits gradient information $\nabla \log \pi(x)$ to take long, low-autocorrelation trajectories. Augment the state with momentum $p \sim N(0, M)$ and define Hamiltonian $H(x,p) = -\log\pi(x) + \tfrac12 p'M^{-1}p$; simulate Hamilton's equations

$$\dot x = \nabla_p H = M^{-1}p, \qquad \dot p = -\nabla_x H = \nabla \log \pi(x)$$

via leapfrog integration with step size $\varepsilon$ for $L$ steps, then accept/reject the endpoint with probability $\min(1, e^{-H_{new}+H_{old}})$ and negate momentum for detailed balance. Proposals traverse the typical set in a few dozen steps rather than a random walk's hundreds, yielding ESS per gradient evaluation orders of magnitude higher than RW-MH [ESTABLISHED].

Requirements: differentiable $\log\pi$ (hence automatic differentiation — Chapter 61) and tuning of $(\varepsilon, L)$, which determines trajectory length and acceptance. **NUTS** (Hoffman & Gelman 2014) eliminates manual $L$ by building a binary tree of leapfrog states, stopping via a divergence/trajectory-length criterion — the default sampler in Stan, PyMC, NumPyro. Divergences (leapfrog energy errors) signal too-large $\varepsilon$ and must be investigated; treedepth saturation flags inefficient geometry. HMC also requires care with constrained parameters (handled by unconstraining transforms with Jacobian corrections — Chapter 26) [ESTABLISHED].

## 6. Sequential Monte Carlo and Particle Methods

SMC replaces a single Markov chain with a **population of weighted particles** propagated through a sequence of distributions $\pi_0, \pi_1, \ldots, \pi_T$ (e.g., tempering $\pi_t \propto \pi^{\gamma_t}$ with $\gamma_t: 0 \to 1$, or data arriving sequentially $\pi_t(\theta) \propto p(\theta)\prod_{i\le t} p(y_i\mid\theta)$).

- **Bootstrap particle filter:** propagate particles through the state-transition model, weight by $p(y_t \mid x_t)$, resample (systematic, stratified) when ESS drops below a threshold. Provides filtering distributions online; **particle smoother** (forward-filtering backward-simulation) recovers smoothed state distributions. Degeneracy — few particles carrying all weight — is the central pathology, mitigated by resampling, MCMC rejuvenation steps, and auxiliary particle filters [ESTABLISHED].
- **SMC samplers** generalize MCMC: particles explore $\pi_t$ via MH moves between resampling steps; annealed importance sampling ( Neal 2001) is the special case with one chain per temperature and is the basis of some marginal-likelihood estimates.
- **Particle MCMC** (Andrieu, Doucet & Holenstein 2010): embed a particle filter's likelihood estimate inside an MH kernel for static parameters — consistent under mild conditions because the unbiased likelihood estimate preserves detailed balance in expectation.

## 7. Likelihood-Free and Simulation-Based Inference

When the likelihood $p(y\mid\theta)$ is intractable but the generative model is simulable:

- **ABC (Approximate Bayesian Computation):** accept $\theta^*$ drawn from prior if simulated $y^* \sim p(\cdot\mid\theta^*)$ is within tolerance $\varepsilon$ of observed $y$ under a distance $\rho(S(y^*), S(y))$ on summary statistics $S$. ABC is exact as $\varepsilon \to 0$ only if $S$ is sufficient; otherwise it targets $p(\theta \mid S(y))$ — a different posterior. **ABC-SMC** (Toni et al. 2009; Beaumont et al. 2009) iterates: population of particles, perturb via MCMC kernel, accept by decreasing $\varepsilon$ schedule — the standard modern implementation.
- **Synthetic likelihood:** assume $S(y) \sim N(\mu(\theta), \Sigma(\theta))$ estimated from simulations; then inference reduces to a Gaussian likelihood on summaries — faster, cruder, and popular in ecology/dynamics.
- **Neural/likelihood-free surrogates** [EMERGING]: neural density estimators, neural posterior estimation (Papamakarios & Murray 2016), and simulation-based inference with normalizing flows train amortized posteriors that answer new datasets without rerunning the simulator — an active research frontier (see Part 30).

## 8. Estimating Monte Carlo Error

Every Monte Carlo quantity ships with an error bar that must be computed, not assumed:

- **Batch means / spectral variance:** split the chain into $b$ batches of size $m$ with $n = bm$; batch means $\bar g_j$ are approximately independent if $m \gg$ autocorrelation time; $\widehat{Var}(\hat\mu) = \frac{1}{b(b-1)}\sum_j(\bar g_j - \hat\mu)^2$. Initial positive sequence estimators (Geyer) truncate the autocorrelation sum adaptively.
- **ESS estimation** from autocorrelations: $\widehat{ESS} = n / (1 + 2\sum_{k=1}^{K} \hat\rho_k)$ with $K$ chosen adaptively (Stan's `ess_bulk`, `ess_tail` measure different aspects of the posterior).
- **$\hat R$ and rank-normalization** detect non-convergence; **MCSE** = posterior SD$/\sqrt{ESS}$ quantifies whether Monte Carlo error is negligible relative to posterior uncertainty — the practical stopping rule: MCSE $\ll$ posterior SD for all quantities of interest.

## 9. Worked Examples: MH Acceptance, Gibbs Conditionals, and ESS

**A Metropolis–Hastings calculation.** Suppose the target is $\pi(\theta) \propto \theta^2 e^{-\theta}$ on $\theta > 0$ (a Gamma(3,1) shape up to normalization) and the proposal is a random walk $q(\theta' \mid \theta) = N(\theta, 0.5^2)$ truncated to $\theta' > 0$. At current state $\theta = 2.0$, propose $\theta' = 2.3$. The acceptance probability is
$$\alpha = \min\left(1, \frac{\pi(\theta') q(\theta \mid \theta')}{\pi(\theta) q(\theta' \mid \theta)}\right) = \min\left(1, \frac{(2.3)^2 e^{-2.3}}{(2.0)^2 e^{-2.0}} \times \frac{\phi((2.0-2.3)/0.5)}{\phi((2.3-2.0)/0.5)}\right).$$
The target ratio is $(5.29/4.0) e^{-0.3} = 1.3225 \times 0.7408 \approx 0.980$. The proposal ratio for symmetric normal is $\exp(-[(2.0-2.3)^2 - (2.3-2.0)^2]/(2 \times 0.25)) = 1$ — symmetric proposals cancel in the ratio. So $\alpha \approx 0.98$, accept with 98% probability. This illustrates the general principle: symmetric random-walk proposals make the Hastings correction trivial, and acceptance rates depend on how far the proposal strays from the target's typical set.

**A Gibbs sampler for the normal-normal model.** For $y_i \mid \mu \sim N(\mu, \sigma^2)$ with known $\sigma^2$ and prior $\mu \sim N(\mu_0, \tau_0^2)$, the full conditional is
$$\mu \mid y \sim N\left(\frac{\bar y/\sigma^2 + \mu_0/\tau_0^2}{n/\sigma^2 + 1/\tau_0^2}, \; \frac{1}{n/\sigma^2 + 1/\tau_0^2}\right).$$
Gibbs sampling alternates: draw $\mu$ from this conditional given data; if $\sigma^2$ is unknown, draw it from an inverse-gamma conditional given $\mu$ and residuals. For conjugate models like this, Gibbs is exact — each draw is from the true conditional — and convergence is typically fast. The contrast with MH is instructive: MH proposes from an arbitrary distribution and corrects via acceptance; Gibbs *is* the conditional distribution, so every draw is accepted, at the cost of requiring closed-form conditionals.

**Effective sample size calculation.** For an MCMC chain of length $N$ with autocorrelation $\rho_k$ at lag $k$, the effective sample size is
$$ESS = \frac{N}{1 + 2\sum_{k=1}^{\infty} \rho_k}.$$
In practice, estimate $\rho_k$ from the chain and truncate the sum when autocorrelations become negligible. For a random-walk Metropolis with acceptance rate 0.234 (optimal for high dimensions), the lag-1 autocorrelation is roughly 0.8–0.9, giving ESS $\approx N/10$ or worse — explaining why MCMC requires chains of tens of thousands for precise inference. For NUTS/HMC, ESS per iteration is often 0.5–0.9, so a few thousand post-warmup draws suffice. The practical rule: compute ESS for every quantity of interest (not just parameters), and require ESS > 400 for stable Monte Carlo error estimates.

## 10. Diagnostics and Convergence Assessment

**The $\hat R$ statistic.** Gelman and Rubin's potential scale reduction factor compares between-chain and within-chain variance: $\hat R = \sqrt{\frac{n-1}{n} + \frac{B}{nW}}$ where $B$ is between-chain variance and $W$ within-chain. Values near 1.0 indicate convergence; the modern threshold is $\hat R < 1.01$ (Vehtari et al. 2021 recommend rank-normalized $\hat R$ which is robust to heavy tails and multimodality). Run at least 4 chains from dispersed starting points; if $\hat R$ is elevated for some parameters, those chains haven't mixed — extend warmup or reparameterize.

**Trace plots and ESS.** Trace plots should look like fuzzy caterpillars — no trends, no stickiness, no separation between chains. ESS quantifies how many independent draws the chain effectively contains; report ESS for posterior means, quantiles, and any derived quantities (e.g., odds ratios, predictions). The Monte Carlo standard error MCSE = posterior SD$/\sqrt{ESS}$ should be at least 10× smaller than the posterior SD for stable inference — this is the practical stopping rule.

**Warmup, burn-in, and thinning.** Warmup (adaptation) samples should be discarded — they are not from the target distribution. Thinning (keeping every $k$-th draw) is generally unnecessary with modern samplers: it discards information and does not improve ESS per unit computation; keep all post-warmup draws unless storage is a constraint. For HMC/NUTS, warmup length is typically 500–1000 iterations; for random-walk MH, longer warmup may be needed for adaptation to stabilize.

**Divergences and treedepth in HMC.** In Stan/NUTS, divergent transitions signal that the leapfrog integrator cannot accurately traverse regions of high curvature (typically near sharp posterior geometry or funnel-shaped hierarchies). The fix is non-centered parameterization — reparameterize hierarchical models so that group-level effects are expressed as $\theta_j = \mu + \sigma \eta_j$ with $\eta_j \sim N(0,1)$ rather than $\theta_j \sim N(\mu, \sigma)$ directly. Max treedepth warnings indicate the integrator is hitting its limit; increase `max_depth` or reparameterize. These diagnostics are essential — a run with many divergences has biased posterior estimates despite appearing to converge.

## 11. Software Implementation and Choosing an Algorithm

**Stan/NUTS.** Stan implements NUTS with adaptive step size and diagonal or dense mass matrices; the `cmdstan`/`rstan`/`pystan`/`numpyro` interfaces expose it to R, Python, and Julia. Stan's strength is general-purpose Bayesian inference with automatic differentiation; its weakness is compile time and the need for careful parameterization. Diagnostics: `$\hat R$`, ESS, divergences, treedepth — all reported by default.

**PyMC and NumPyro.** PyMC (Python) offers NUTS, Metropolis, Slice, and custom samplers with a flexible model-building API; NumPyro (JAX-based) provides fast NUTS with JIT compilation and GPU support. Both handle hierarchical models well; NumPyro's JAX backend makes it substantially faster for large models.

**Turing.jl and others.** Turing (Julia) provides a universal probabilistic programming language with NUTS, HMC, and advanced samplers; good for research and novel models. `nimble` (R) offers compiled MCMC for hierarchical models; `JAGS`/`BUGS` are older Gibbs samplers still used for simple conjugate models. `Stan` remains the most widely used for production Bayesian inference.

**Algorithm selection guide.** Use NUTS/HMC when: gradients are available (via autodiff), the posterior is continuous and moderately high-dimensional, and you need efficient sampling. Use random-walk MH when: gradients are unavailable, the model is discrete or has non-differentiable components, or as a fallback within Gibbs. Use Gibbs when: full conditionals are available in closed form (conjugate models) — it's exact but requires model-specific derivation. Use SMC/particle methods when: the target is a sequence (tempering, state-space), multimodality is severe, or likelihood is intractable but simulation is possible. Use ABC when: the likelihood is unavailable but the model can be simulated — at the cost of approximation bias that must be assessed.

## 12. Case Studies: MCMC in Practice Across Domains

**Epidemiological transmission models.** SEIR-type compartmental models for infectious disease spread have intractable likelihoods (the likelihood requires integrating over unobserved infection times) but are easily simulated. Particle MCMC and iterated filtering (Ionides et al.) fit these models by treating the simulator as a black box: particles represent possible epidemic trajectories, and parameters are updated via iterated filtering or PMCMC. The statistical challenge is partial observability — we observe reported cases, not true infections — requiring data-augmentation or state-space formulations. This is a canonical example of simulation-based inference in a domain where the model is well-understood mechanistically but analytically intractable.

**Cosmological parameter inference.** Cosmic microwave background (CMB) analysis requires evaluating the likelihood of cosmological parameters given sky maps — a computation taking hours per evaluation. Simulation-based inference and emulation (Gaussian-process surrogate likelihoods) reduce this to milliseconds, enabling MCMC over the full parameter space. The statistical challenge is high-dimensional parameter spaces (6–12 cosmological parameters) with complex degeneracies — exactly where MCMC struggles and where surrogate models help. The Planck collaboration's likelihood approximations are a production example of statistical emulation.

**Neural data analysis.** Neural spike train data are high-dimensional, noisy, and temporally structured; models (GLMs, state-space models, point-process models) have intractable likelihoods requiring integration over latent states. Particle MCMC and variational inference scale to these problems, but the statistical challenge is the sheer dimensionality — thousands of neurons, millions of time bins. Recent work on amortized inference (training neural networks to approximate posteriors across datasets) addresses this, but calibration remains an open problem.

**Pharmacokinetic/pharmacodynamic modeling.** Drug dosing models relate dose to concentration to effect through nonlinear ODEs with individual random effects. The likelihood requires integrating over random effects — intractable analytically but straightforward via Laplace approximation, adaptive Gaussian quadrature, or MCMC. Nonlinear mixed-effects models (NONMEM, Monolix) are the standard tool; they illustrate how MCMC and approximation methods coexist in production pharmacometrics.

## 13. Pitfalls and Anti-Patterns in MCMC Practice

**The burn-in fallacy.** Discarding an arbitrary number of initial samples does not guarantee convergence — the chain may be stuck in a metastable region far from the typical set. Convergence must be *diagnosed*, not assumed: run multiple chains from dispersed starts, check $\hat R$ and ESS, and inspect trace plots. If chains haven't converged, extending burn-in may not help — reparameterization or a different sampler may be needed.

**The thinning myth.** Keeping every $k$-th draw does not improve inference — it discards information and does not reduce autocorrelation (the kept draws are still autocorrelated). Modern samplers (NUTS) produce nearly-independent draws; thinning is only useful for storage constraints or for visualizing trace plots. The correct way to reduce Monte Carlo error is to run longer chains or use more chains, not to thin.

**The multimodality trap.** MCMC samplers can get stuck in one mode of a multimodal posterior, missing others entirely. Diagnostics like $\hat R$ may not detect this if all chains get stuck in the same mode. Solutions: parallel tempering (running chains at different temperatures and swapping), sequential Monte Carlo (which handles multimodality better), or explicit mode-hunting followed by local sampling. For genuinely multimodal posteriors, no single-chain method is reliable — this is a fundamental limitation.

**The initialization sensitivity.** MCMC results can depend on starting values, especially for multimodal or poorly-identified models. Always run multiple chains from dispersed starts; if results differ, the model may be unidentified or multimodal. For hierarchical models, non-centered parameterization often improves initialization sensitivity.

## 14. Synthesis

Monte Carlo methods form a hierarchy of trade-offs: crude MC is unbiased but slow and needs direct sampling; importance sampling reshapes the proposal at the cost of weight variance; MCMC handles unnormalized targets at the cost of correlated samples; HMC/NUTS use gradients to make the correlation cheap; SMC handles sequences and multimodality at the cost of particle degeneracy; ABC handles missing likelihoods at the cost of approximation. Choosing among them is a modeling decision — and every choice carries a Monte Carlo error that the practitioner must report alongside the statistical uncertainty.

## Cross-References
- Chapter 7 (Random Variables; STAT-02-007)
- Chapter 13 (Measure-Theoretic Probability; STAT-04-013)
- Chapter 21 (Statistical Inference Foundations; STAT-06-021)
- Chapter 26 (Bayesian Foundations and Inference; STAT-07-026)
- Chapter 61 (Computational Foundations of Statistics; STAT-16-061)
- Chapter 62 (Random Number Generation and Monte Carlo Variate Generation; STAT-16-062)
- Chapter 64 (Computational Optimization and Inference; STAT-16-064)

## References / Further Reading
- Robert, C. P., & Casella, G. (2004). *Monte Carlo Statistical Methods* (2nd ed.). Springer. — The standard graduate text.
- Neal, R. M. (2011). MCMC using Hamiltonian dynamics. In *Handbook of Markov Chain Monte Carlo* (Brooks, Gelman, Jones, Meng, eds.). Chapman & Hall/CRC.
- Hoffman, M. D., & Gelman, A. (2014). The No-U-Turn Sampler: adaptively setting path lengths in Hamiltonian Monte Carlo. *JMLR* 15: 1593–1623.
- Roberts, G. O., & Rosenthal, J. S. (2004). General state space Markov chains and MCMC algorithms. *Probability Surveys* 1: 20–71.
- Roberts, G. O., Gelman, A., & Gilks, W. R. (1997). Weak convergence and optimal scaling of random walk Metropolis algorithms. *Annals of Applied Probability* 7(1): 110–120.
- Haario, H., Saksman, E., & Tamminen, J. (2001). An adaptive Metropolis algorithm. *Bernoulli* 7(2): 223–242.
- Vehtari, A., Gelman, A., Simpson, D., Carpenter, B., & Bürkner, P.-C. (2021). Rank-normalization, folding, and localization: an improved $\hat R$ for assessing convergence of MCMC. *Bayesian Analysis* 16(2): 667–718.
- Andrieu, C., Doucet, A., & Holenstein, R. (2010). Particle Markov chain Monte Carlo methods. *J. Royal Stat. Soc. B* 72(3): 269–342.
- Neal, R. M. (2001). Annealed importance sampling. *Statistics and Computing* 11: 125–139.
- Beaumont, M. A., Cornuet, J.-M., Marin, J.-M., & Robert, C. P. (2009). Adaptive approximate Bayesian computation. *Biometrika* 96(4): 983–990.
- Toni, T., Welch, D., Strelkowa, N., Ipsen, A., & Stumpf, M. P. H. (2009). Approximate Bayesian computation scheme for parameter inference and model selection in dynamical systems. *J. Royal Soc. Interface* 6: 187–202.
- Papamakarios, G., & Murray, I. (2016). Fast $\epsilon$-free inference of simulation models with Bayesian conditional density estimation. *NeurIPS*.
- Stan Development Team. *Stan Reference Manual* and *Bayesian Data Analysis* course notes — NUTS diagnostics in practice.
