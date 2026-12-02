---
title: "05 — Markov Chain Monte Carlo I: Metropolis–Hastings and Gibbs Sampling"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/05_MCMC_METROPOLIS_HASTINGS_GIBBS.md
document_type: document
last_reviewed: 2026-11-30
---
# 05 — Markov Chain Monte Carlo I: Metropolis–Hastings and Gibbs Sampling

## 5.1 The computational problem

Bayesian inference requires computing posterior expectations

$$
\mathbb{E}_{\pi(\theta\mid x)}[g(\theta)] = \frac{\int g(\theta)\,L(\theta;x)\,\pi(\theta)\,d\theta}{\int L(\theta;x)\,\pi(\theta)\,d\theta},
$$

which are intractable integrals whenever the posterior is not conjugate or low-dimensional. MCMC replaces integration with **simulation**: construct a Markov chain whose stationary distribution is the posterior, run it long enough, and use the resulting draws as (dependent) samples from $\pi(\theta\mid x)$.

## 5.2 Markov chains and the ergodic theorem

A Markov chain $\{\theta^{(t)}\}$ on state space $\Theta$ with transition kernel $K(\theta,\cdot)$ has **invariant (stationary) distribution** $\pi$ if $\pi K = \pi$, i.e.,

$$
\int \pi(\theta) K(\theta, \theta')\,d\theta = \pi(\theta').
$$

If the chain is **irreducible** (can reach any set of positive posterior probability), **aperiodic**, and $\pi$-**reversible** (detailed balance: $\pi(\theta)K(\theta,\theta') = \pi(\theta')K(\theta',\theta)$), then by the ergodic theorem for Markov chains,

$$
\frac{1}{T}\sum_{t=1}^T g(\theta^{(t)}) \xrightarrow{a.s.} \mathbb{E}_{\pi}[g(\theta)]
$$

for any integrable $g$. Monte Carlo error is governed by the **effective sample size (ESS)**, not the raw draw count $T$: correlated draws contribute less information. ESS is typically estimated via autocorrelations:

$$
\mathrm{ESS} = \frac{T}{1 + 2\sum_{k=1}^{\infty}\rho_k},
$$

where $\rho_k$ is the lag-$k$ autocorrelation of the chain. For an independent sampler $\rho_k=0$ and ESS$=T$; for a random-walk Metropolis chain on a $d$-dimensional target, $\rho_k$ decays slowly and ESS can be $<1\%$ of $T$.

## 5.3 Metropolis–Hastings algorithm

The Metropolis–Hastings (MH) algorithm generates a chain with invariant distribution $\pi$ using only evaluations of $\pi$ up to a normalizing constant — crucial since $m(x)$ is unknown. At state $\theta^{(t)}$:

1. **Propose** $\theta' \sim q(\cdot \mid \theta^{(t)})$ from a proposal distribution.
2. **Accept** with probability
$$
\alpha(\theta^{(t)},\theta') = \min\left\{1,\; \frac{\pi(\theta')\,q(\theta^{(t)}\mid\theta')}{\pi(\theta^{(t)})\,q(\theta'\mid\theta^{(t)})}\right\}.
$$
3. Set $\theta^{(t+1)} = \theta'$ if accepted, else $\theta^{(t+1)} = \theta^{(t)}$.

The acceptance ratio corrects for proposal asymmetry; for symmetric proposals ($q(\theta'\mid\theta)=q(\theta\mid\theta')$) it reduces to the Metropolis ratio $\min(1, \pi(\theta')/\pi(\theta))$. Since $\pi(\theta)\propto L(\theta;x)\pi_0(\theta)$, only the unnormalized posterior is needed.

### 5.3.1 Detailed balance verification

The MH kernel satisfies detailed balance by construction:

$$
\pi(\theta)K(\theta,\theta') = \pi(\theta)q(\theta'\mid\theta)\min\left(1,\frac{\pi(\theta')q(\theta\mid\theta')}{\pi(\theta)q(\theta'\mid\theta)}\right) = \min\bigl(\pi(\theta)q(\theta'\mid\theta),\,\pi(\theta')q(\theta\mid\theta')\bigr),
$$

which is symmetric in $(\theta,\theta')$, hence equals $\pi(\theta')K(\theta',\theta)$. This is the algebraic heart of MH.

## 5.4 Choice of proposal distribution

The proposal $q$ controls mixing and is the practitioner's main lever:

- **Random-walk Metropolis (RWM):** $q(\theta'\mid\theta) = N(\theta, \Sigma)$ — a symmetric Gaussian (or Student-$t$) random walk. Simple and general but mixes slowly in high dimensions; optimal scaling theory (Roberts, Gelman & Gilks 1997; Roberts & Rosenthal 2001) shows the acceptance rate should be tuned to ≈0.234 for high-dimensional targets (0.44 in 1-D). Step size scaled as $O(d^{-1/2})$.
- **Independence Metropolis:** $q(\theta'\mid\theta) = q(\theta')$ independent of current state — efficient if $q$ approximates $\pi$ well (high acceptance, near-iid draws), catastrophic if $q$ misses mass where $\pi$ has support (chain gets stuck).
- **Adaptive MH:** proposal covariance updated during warmup from the empirical covariance of past draws (Haario et al. 2001); must diminish adaptation or use valid schemes (Andrieu & Thoms 2008) to preserve ergodicity.
- **Preconditioned Crank–Nicolson (pCN):** for infinite-dimensional posteriors (Gaussian process priors), $q$ is a discretization-invariant proposal preserving the prior — essential when likelihood is informative only in data-informed directions.

### 5.4.1 The curse of dimensionality in RWM

For a $d$-dimensional target, RWM requires $O(d)$ iterations to traverse the space; acceptance rate must be lowered as $d$ grows, so step sizes shrink and mixing degrades. This is the motivation for gradient-based samplers (HMC/NUTS, file 06) and for reparameterization.

## 5.5 Gibbs sampling

When the joint posterior factorizes into tractable conditional distributions, **Gibbs sampling** cycles through them:

$$
\theta_j^{(t+1)} \sim \pi(\theta_j \mid \theta_{-j}^{(t+1)},\, x), \qquad j=1,\dots,d,
$$

updating each component (or block) from its full conditional given all others. Gibbs is a special case of MH with acceptance probability 1 (proposals are drawn from the conditional, which is the optimal proposal). Requirements: each full conditional must be samplable — closed form (conjugate models), or via one-dimensional slice sampling / ARS when not.

### 5.5.1 Convergence properties

- Gibbs is a deterministic-scan MH; it converges under mild conditions (irreducibility of the joint chain).
- **Slow mixing** occurs when components are strongly correlated: sampling $\theta_1$ then $\theta_2$ separately when their joint posterior is a narrow diagonal ridge takes many iterations. **Blocked Gibbs** (updating correlated components jointly) or **overrelaxation** (taking a reflection step along the conditional mean) mitigate this.
- Conjugate hierarchical models (NIG normal model) have closed-form conditionals — Gibbs is the classical tool.

### 5.5.2 Example: stochastic volatility via Gibbs

A canonical finance model: $y_t = \exp(h_t/2)\epsilon_t$, $h_t = \mu + \phi(h_{t-1}-\mu) + \eta_t$ with $\epsilon_t\sim N(0,1)$, $\eta_t\sim N(0,\sigma_\eta^2)$. Latent volatilities $h_{1:T}$ are high-dimensional ($T$ parameters). Gibbs alternates: (i) sample parameters $(\mu,\phi,\sigma_\eta^2)$ given $h$'s — conjugate normal-inverse-gamma steps; (ii) sample each $h_t$ given neighbors — its full conditional is nonstandard (product of Gaussian observation and Gaussian transition), handled by Metropolis-within-Gibbs or slice sampling. This hybrid is the classical approach (Kim, Shephard & Chib 1998); HMC/NUTS on the joint space is now preferred.

## 5.6 Practical considerations

### 5.6.1 Burn-in and initialization

Early draws before the chain reaches stationarity are discarded. Burn-in length depends on initialization and mixing; diagnostics (trace plots, R-hat) verify convergence. Multiple chains from dispersed starts are essential — agreement across chains is the strongest evidence of convergence.

### 5.6.2 Convergence diagnostics

- **Trace plots:** visual inspection for stationarity, trends, sticky regions.
- **$\hat R$ (Gelman–Rubin, split-$\hat R$):** compares between-chain to within-chain variance; $\hat R < 1.01$ indicates convergence. Computed on rank-normalized draws (Vehtari et al. 2021).
- **Effective sample size:** ESS $> 400$ per parameter is a common target (100 per chain × 4 chains).
- **Divergences (HMC-specific):** numerical integration failures indicating regions of high curvature; see file 06.

### 5.6.3 Thinning and storage

Thinning (keeping every $k$-th draw) reduces autocorrelation but discards information — modern practice keeps all draws and relies on ESS. Storage is rarely a bottleneck for parameter-level inference but matters for latent-variable models (e.g., storing $h_{1:T}$ for every draw).

### 5.6.4 Adaptive algorithms and validity

Adaptive proposals must be handled carefully: adaptation that diminishes over time preserves ergodicity (Haario et al. 2001, Andrieu & Thoms 2008); non-diminishing adaptation requires diminishing adaptation conditions or regeneration. In practice, Stan/NUTS uses dual-averaging adaptation during warmup then freezes the step size — valid because adaptation stops before sampling.

## 5.7 MCMC in finance: applications and pitfalls

- **Stochastic volatility and GARCH-Bayes:** latent volatilities via particle MCMC or HMC.
- **Regime-switching models:** Markov-switching parameters via Gibbs + FFBS (forward-filtering backward-sampling).
- **State-space / dynamic linear models:** Kalman-filter-based Gibbs for time-varying betas, local-level models.
- **Credit risk:** Bayesian estimation of default intensities, loss-given-default posteriors updating with new defaults.
- **Pitfalls:** multimodality (regime models with label switching — need identifiability constraints or post-hoc relabeling), heavy-tailed posteriors (Cauchy-like behavior of variance components), and the temptation to over-interpret posterior tail probabilities from finite MCMC samples.

## 5.8 Summary

MCMC turns Bayesian inference into a simulation problem: construct a Markov chain with the posterior as stationary distribution, run it until mixed, and average. Metropolis–Hastings provides the general construction with proposal-dependent efficiency; Gibbs exploits conditional structure for exact updates but suffers under correlated components; both require burn-in, convergence diagnostics, and ESS-aware inference. Modern practice favors gradient-based samplers (file 06) for complex posteriors, reserving MH/Gibbs for latent-variable structures where gradients are unavailable or conditionals are tractable.

### Canonical references

- Metropolis, N., Rosenbluth, A. W., Rosenbluth, M. N., Teller, A. H., & Teller, E. (1953). "Equation of State Calculations by Fast Computing Machines." *J. Chem. Phys.* 21, 1087–1092.
- Hastings, W. K. (1970). "Monte Carlo Sampling Methods Using Markov Chains and Their Applications." *Biometrika* 57, 97–109.
- Geman, S. & Geman, D. (1984). "Stochastic Relaxation, Gibbs Distributions, and the Bayesian Restoration of Images." *IEEE Trans. Pattern Anal. Mach. Intell.* 6, 721–741.
- Gelfand, A. E. & Smith, A. F. M. (1990). "Sampling-Based Approaches to Calculating Marginal Densities." *J. Am. Statist. Assoc.* 85, 398–409.
- Roberts, G. O., Gelman, A., & Gilks, W. R. (1997). "Weak Convergence and Optimal Scaling of Random Walk Metropolis Algorithms." *Ann. Appl. Probab.* 7, 110–120.
- Roberts, G. O. & Rosenthal, J. S. (2001). "Optimal Scaling for Various Metropolis-Hastings Algorithms." *Statist. Sci.* 16, 351–367.
- Haario, H., Saksman, E., & Tamminen, J. (2001). "An Adaptive Metropolis Algorithm." *Bernoulli* 7, 223–242.
- Andrieu, C. & Thoms, J. (2008). "A Tutorial on Adaptive MCMC." *Statist. Comput.* 18, 343–373.
- Kim, S., Shephard, N., & Chib, S. (1998). "Stochastic Volatility: Likelihood Inference and Comparison with ARCH Models." *Rev. Econ. Stud.* 65, 361–393.
- Gelman, A. et al. (2013). *Bayesian Data Analysis*, 3rd ed. CRC Press.
- Vehtari, A., Gelman, A., Simpson, D., Carpenter, B., & Bürkner, P.-C. (2021). "Rank-Normalization, Folding, and Localization: An Improved R-hat for Assessing Convergence of MCMC." *Bayesian Analysis* 16, 667–718.
