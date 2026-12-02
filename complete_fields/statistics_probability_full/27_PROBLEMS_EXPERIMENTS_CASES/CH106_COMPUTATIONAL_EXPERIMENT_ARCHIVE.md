---
domain_id: STAT-27-106
title: Computational Experiment Archive — Randomness, Sampling Distributions, Monte Carlo, Bayesian Posteriors, MCMC, Diagnostics, Bootstrap, Causal and Time-Series Simulations
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p27
keywords: [computational experiments, Monte Carlo simulation, sampling distributions, central limit theorem demonstration, MCMC convergence, bootstrap, regression diagnostics, causal inference simulation, time series simulation, Python, R]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/27_PROBLEMS_EXPERIMENTS_CASES/CH106_COMPUTATIONAL_EXPERIMENT_ARCHIVE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Computational Experiment Archive — Randomness, Sampling Distributions, Monte Carlo, Bayesian Posteriors, MCMC, Diagnostics, Bootstrap, Causal and Time-Series Simulations

## Abstract

This chapter archives reproducible computational experiments that make probability and statistics *visible*: simulations of randomness generators, demonstrations of sampling distributions and the central limit theorem, Monte Carlo estimation, Bayesian posterior computation, Markov-chain Monte Carlo convergence studies, regression diagnostics, bootstrap resampling, causal-inference simulations, and time-series simulations. Each experiment is described at code level — the data-generating process, the estimator or algorithm, the expected behavior, and the interpretation — with Python (NumPy/SciPy) and R snippets where they clarify the mechanics. All experiments are synthetic demonstrations unless noted; they are designed to be run, not merely read. They instantiate the theory of Parts II–IV and XVI computationally and prepare the real-data case studies of CH107.

## Keywords

Computational experiments, Monte Carlo simulation, sampling distributions, central limit theorem, MCMC convergence, bootstrap, regression diagnostics, causal inference, time series, Python, R.

## 1. Conventions and Reproducibility

All code assumes Python 3.10+ with NumPy, SciPy, pandas, and matplotlib, or R 4.x with base stats. Seeds are fixed (`np.random.default_rng(20261129)` or `set.seed(20261129)`) so every figure is reproducible; MCSE (Monte Carlo standard error) is reported where relevant. Simulation sizes are chosen so that results are stable to within plotting resolution; doubling `n_rep` should change estimates only in the third significant figure. The computational foundations — PRNGs, variance reduction, MCMC diagnostics — are developed in CH061–CH064 [STAT-16] and CH083–CH088 [STAT-21]; this chapter applies them. [ESTABLISHED]

## 2. Randomness Experiments

**Experiment 2.1 (PRNG uniformity and independence).** *DGP:* generate $10^6$ uniforms $U_i \sim \mathrm{Unif}(0,1)$ via `rng.random(10**6)`. *Checks:* (i) histogram uniformity — a $\chi^2$ test on 100 bins gives $\chi^2 \approx 100 \pm 14$, consistent with uniformity; (ii) serial correlation — `np.corrcoef(u[:-1], u[1:])[0,1]` should be within $\pm 3/\sqrt{n} \approx \pm 0.003$; (iii) spectral test — split into pairs, form $U_{2i-1} + U_{2i}$, check uniformity of the sum (a linear complexity test). *Expected behavior:* all statistics inside their null envelopes. *Interpretation:* a PRNG is not "random" — it is a deterministic sequence passing statistical tests of randomness; the distinction between algorithmic and physical randomness underlies CH062.

**Experiment 2.2 (Inverse-transform generation).** *DGP:* generate $n = 10^5$ exponentials with rate $\lambda = 2$ two ways: `rng.exponential(1/2, n)` and $-\log(1-U)/\lambda$ with $U$ uniform. *Checks:* compare sample means ($\approx 0.5$), variances ($\approx 0.25$), and a two-sample KS test between the two samples (should be non-significant). *Expected behavior:* both methods produce statistically indistinguishable samples. *Interpretation:* the inverse CDF method is the general-purpose generator — for any distribution with computable quantile function $F^{-1}$, $F^{-1}(U)$ has distribution $F$. This is how `rng.gamma`, `rng.beta`, etc. work internally (rejection for some shapes).

**Experiment 2.3 (Birthday collision rate).** *DGP:* for $n \in \{20, 23, 30, 40, 50\}$, simulate $10^4$ rooms of $n$ people with birthdays uniform on 365 days; record collision frequency. *Expected behavior:* collision rates $\approx 0.41, 0.51, 0.71, 0.89, 0.97$ — matching the theoretical $1 - 365!/(365-n)!/365^n$. *Interpretation:* the simulation makes the counterintuitive $n = 23$ threshold tangible; it also demonstrates that "50% chance" does not mean "expected" — the median room size for a collision is 23 while the mean-based intuition suggests ~180.

## 3. Sampling Distributions and the Central Limit Theorem

**Experiment 3.1 (CLT from a skewed parent).** *DGP:* parent distribution = exponential with mean 1 (maximally skewed among common laws). For sample sizes $n \in \{1, 2, 5, 30, 100\}$, draw $10^4$ samples of size $n$, compute $\bar X$, and histogram the standardized means $\sqrt{n}(\bar X - 1)$ against $N(0,1)$. *Expected behavior:* at $n=1$ the histogram is the exponential itself; by $n=5$ skewness is visibly reduced; by $n=30$ the histogram is visually indistinguishable from the normal density. *Quantitative check:* sample skewness of $\bar X$ decays as $\gamma_1/\sqrt{n} = 2/\sqrt{n}$ (exponential skewness is 2): $n=30$ gives $\approx 0.37$, still detectable; the fourth cumulant decays faster. *Interpretation:* the CLT is a statement about *cumulants* — higher cumulants shrink as $n^{-(k-1)/2}$, so the Gaussian (only first two cumulants nonzero) emerges. Berry–Esseen quantifies the rate: KS distance $\le C\rho/(\sigma^3\sqrt{n})$.

**Experiment 3.2 (CLT failure under heavy tails).** *DGP:* parent = Pareto with tail index $\alpha = 1.5$ (finite mean, infinite variance). Repeat Experiment 3.1. *Expected behavior:* the standardized mean does *not* converge to normal; histograms remain heavy-tailed and the sample variance of $\bar X$ is unstable across replications. For $\alpha < 2$ the correct limit is a stable law (Part III/CH011). *Interpretation:* the CLT's finite-variance hypothesis is not decorative — it is exactly the boundary between Gaussian and stable-law universality classes. This is the statistical face of the generalized CLT.

**Experiment 3.3 (t-distribution vs normal).** *DGP:* $Z \sim N(0,1)$, $V \sim \chi^2_\nu$ independent; $T = Z/\sqrt{V/\nu}$ for $\nu \in \{1, 5, 30\}$. Plot densities against $N(0,1)$. *Expected behavior:* $\nu = 1$ gives Cauchy (extremely heavy tails, undefined mean); $\nu = 5$ shows visibly heavier tails than normal; $\nu = 30$ nearly coincides. *Quantitative check:* $P(|T| > 2)$ for $\nu = 5$ is $\approx 0.10$ vs normal $0.046$ — using normal critical values on $t_5$ data inflates Type-I error by ~2×. *Interpretation:* the $t$ arises whenever variance is *estimated* rather than known — the reason Student's 1908 paper (real historical case, see CH107) matters.

## 4. Monte Carlo Experiments

**Experiment 4.1 (Monte Carlo $\pi$ and integration error).** *Task:* estimate $\pi = 4\,P(U_1^2 + U_2^2 \le 1)$ and $I = \int_0^1 e^{-x^2}dx$ by simulation with $n \in \{10^3, 10^4, 10^5, 10^6\}$. *Expected behavior:* error $\sim \sigma/\sqrt{n}$ — halving error requires 4× samples; the log-log slope of $|\hat\pi - \pi|$ vs $n$ is $\approx -1/2$ with scatter (single-path noise dominates). *Improvement:* antithetic variates ($U$ and $1-U$) reduce variance for monotone integrands; for $e^{-x^2}$ on $[0,1]$ the integrand is monotone so antithetic pairing helps. *Interpretation:* MC error is *probabilistic* — report MCSE $= \hat\sigma/\sqrt{n}$, not just the estimate; this is the difference between Monte Carlo and deterministic quadrature (CH061, CH062).

**Experiment 4.2 (Importance sampling for rare events).** *Task:* estimate $P(X > 5)$ for $X \sim N(0,1)$ — true value $\approx 2.87\times10^{-7}$. Naive MC with $10^6$ draws yields ~0 or 1 hits. *Method:* sample from $N(\mu^*, 1)$ with $\mu^* = 5$ (the "tilted" density centered on the rare event), weight each draw by $w = \phi(x)/\phi(x-5)$, estimate $\frac{1}{n}\sum w_i \mathbf{1}\{x_i > 5\}$. *Expected behavior:* importance sampling yields a stable estimate with relative error $< 5\%$ using $10^4$ draws — orders of magnitude more efficient than naive MC. *Interpretation:* exponential tilting (exponential change of measure, related to Cramér's theorem, Part III) is the canonical variance-reduction technique for rare-event probability; it underlies rare-event simulation in reliability and quantitative risk (CH063).

**Experiment 4.3 (Bootstrap confidence interval).** *Task:* for a sample of $n = 50$ exponential observations, compare the normal-theory CI for the mean with a percentile bootstrap CI and a BCa CI. *Method:* resample with replacement $B = 10^4$ times; compute $\bar x^*$ each time; percentile interval = quantiles of $\{\bar x^*\}$. *Expected behavior:* for exponential data (skewed), the percentile bootstrap CI is reasonably accurate but slightly liberal; BCa corrects bias and skewness and achieves coverage closer to nominal. With $n = 50$ all intervals undercover somewhat — bootstrap does not create information. *Interpretation:* the bootstrap treats the empirical distribution as the population; its validity rests on the empirical process converging (Part XX/high-dim) and fails for extreme order statistics and heavy tails without modification (CH063, CH074-adjacent missing-data contexts aside).

## 5. Bayesian Posterior Experiments

**Experiment 5.1 (Grid posterior for a binomial proportion).** *Task:* estimate $\theta = P(\text{heads})$ after observing $k = 7$ heads in $n = 10$ tosses. *Method:* (i) grid approach — evaluate posterior $\propto \theta^k(1-\theta)^{n-k}\pi(\theta)$ on $\theta \in [0,1]$ for Beta$(1,1)$, Beta$(2,2)$, and Beta$(0.5,0.5)$ priors; normalize numerically; compute posterior mean, median, 95% credible interval. (ii) conjugate check — Beta$(7+1, 3+1) = \mathrm{Beta}(8,4)$ analytically. *Expected behavior:* grid and conjugate answers agree to machine precision; prior sensitivity is visible: Beta$(0.5,0.5)$ pulls toward $0.7$ vs uniform's $0.8$ for the posterior mean. *Interpretation:* grid evaluation is the most transparent Bayesian computation — the posterior is just prior × likelihood normalized; it extends to any 1–2 parameter problem and is the conceptual basis of INLA and grid-based Bayes (CH079, CH085).

**Experiment 5.2 (Posterior predictive checking).** *Task:* using the Beta–binomial model above, simulate $y^{rep} \sim \mathrm{Binomial}(10, \theta^{(s)})$ for posterior draws $\theta^{(s)}$, and compare the distribution of $y^{rep}$ to the observed $k=7$. *Expected behavior:* the posterior predictive is Beta-binomial, overdispersed relative to binomial — its variance exceeds $np(1-p)$ because it integrates over posterior uncertainty in $\theta$. *Interpretation:* posterior predictive checking (Gelman et al.) detects model misfit by asking whether the model can generate data like the observed; it is the Bayesian analogue of residual diagnostics (CH079).

## 6. MCMC Convergence Experiments

**Experiment 6.1 (Random-walk Metropolis on a correlated Gaussian).** *DGP:* target $\pi(\theta) = N(0, \Sigma)$ with $\Sigma = \begin{pmatrix}1 & 0.95\\0.95&1\end{pmatrix}$ — a deliberately nasty correlated target. *Algorithm:* random-walk Metropolis, proposal $N(\theta, s^2 I)$, tune $s$ to acceptance $\approx 0.234$–$0.44$. *Checks:* trace plots of $\theta_1, \theta_2$; autocorrelation function; effective sample size $\mathrm{ESS} = n/(1+2\sum\rho_k)$; run 4 chains from dispersed starts and compute $\hat R$ (Gelman–Rubin). *Expected behavior:* with $s$ too small, traces are sticky and $\hat R \approx 1$ only after long runs; with optimal $s$ mixing is adequate but ESS $\ll n$ (typically ESS/n $\approx 0.1$–$0.3$ for correlated targets). *Interpretation:* MCMC error is *autocorrelation* error — iid intuition fails; ESS, not $n$, determines Monte Carlo error. This is the single most important practical lesson of MCMC (CH063).

**Experiment 6.2 (Gibbs vs Metropolis on a hierarchical model).** *DGP:* eight schools-style model — $y_j \sim N(\theta_j, \sigma_j^2)$ with known $\sigma_j$, $\theta_j \sim N(\mu, \tau^2)$, priors on $(\mu, \tau)$. *Algorithms:* (i) Gibbs sampler alternating $\theta_j \mid \mu,\tau,y$ (normal), $\mu \mid \theta,\tau$ (normal), $\tau^2 \mid \theta,\mu$ (inverse-gamma under conjugate prior); (ii) Metropolis-within-Gibbs updating blocks jointly. *Expected behavior:* Gibbs mixes well for the location parameters but mixes *slowly* in $\tau$ (the funnel geometry — small $\tau$ forces $\theta_j$ together); trace of $\tau$ shows long-range dependence, ESS for $\tau$ much lower than for $\mu$. Non-centered parameterization ($\theta_j = \mu + \tau z_j$, $z_j \sim N(0,1)$) dramatically improves $\tau$ mixing. *Interpretation:* parameterization is part of the algorithm — the funnel is the canonical example of geometry defeating naive samplers, motivating HMC/NUTS (CH063, CH085).

**Experiment 6.3 (Diagnosing non-convergence).** *Task:* deliberately run a Metropolis chain on a bimodal target $\pi(\theta) \propto \exp(-\theta^2/2) + 0.5\exp(-(	heta-8)^2/2)$ with small proposal variance. *Expected behavior:* the chain gets trapped in one mode for the entire run; trace plot looks "converged" locally; $\hat R$ across chains started in different modes is large, revealing the problem; within-mode diagnostics alone would miss it. *Interpretation:* multimodality is MCMC's hardest failure — no diagnostic based on a single chain can detect an unexplored mode; multiple dispersed chains and prior-predictive checks are the defense (CH063, CH086).

## 7. Regression Diagnostics Experiments

**Experiment 7.1 (Residual plots under known violations).** *DGP:* simulate $y = 1 + 2x + \varepsilon$ with $x \sim N(0,1)$, $n = 500$, under four scenarios: (a) homoscedastic normal errors; (b) heteroscedastic errors $\varepsilon \sim N(0, (1+x^2)^2)$; (c) heavy-tailed $t_3$ errors; (d) nonlinearity $y = 1 + 2x + 0.8x^2 + \varepsilon$. Fit OLS and produce the four canonical plots: residuals vs fitted, Q–Q plot, scale–location, residuals vs leverage. *Expected behavior:* (a) all plots clean; (b) funnel shape in residuals-vs-fitted and increasing spread in scale–location; (c) heavy tails in Q–Q at both ends; (d) systematic curvature in residuals-vs-fitted. *Quantitative check:* Breusch–Pagan or White test rejects in (b); Shapiro–Wilk rejects in (c); Ramsey RESET rejects in (d). *Interpretation:* diagnostics are hypothesis tests on model assumptions — each plot targets a specific failure mode; "eyeballing" is formalized by these tests (CH029, CH030).

**Experiment 7.2 (Influence and breakdown).** *DGP:* clean data plus one high-leverage outlier at $x = 10, y = 100$. Compare OLS, Huber regression, and least absolute deviations (LAD) slopes. *Expected behavior:* OLS slope is dragged toward the outlier; Huber downweights it partially; LAD (breakdown point 50%) resists entirely. *Quantitative check:* Cook's distance for the outlier $> 4/n$ threshold flags it; DFBETAS shows the slope change. *Interpretation:* robustness is a spectrum — OLS has breakdown point 0 (a single point can destroy it), Huber ~ small, LAD 50%; the choice is a bias–robustness tradeoff formalized by influence functions (CH042).

**Experiment 7.3 (Multicollinearity).** *DGP:* $x_1 \sim N(0,1)$, $x_2 = x_1 + 0.01\varepsilon$, $y = x_1 + x_2 + \varepsilon$. Fit OLS. *Expected behavior:* coefficient estimates have huge standard errors and unstable signs across resamples despite excellent fit ($R^2 \approx 1$); VIF $> 100$; condition number of $X'X$ large. Predictions remain fine — collinearity hurts *interpretation*, not prediction. *Interpretation:* multicollinearity inflates variance via $(X'X)^{-1}$ — the Gauss–Markov variance formula made visible; ridge regression trades bias for variance exactly here (CH029, CH031).

## 8. Bootstrap and Resampling Experiments

**Experiment 8.1 (Bootstrap distribution of a statistic).** *DGP:* sample of $n=100$ observations from a skewed distribution (lognormal). Compare: (i) normal CI for the mean using $\bar x \pm 1.96 s/\sqrt{n}$; (ii) percentile bootstrap; (iii) BCa bootstrap; (iv) bootstrap-t. *Expected behavior:* the normal CI is shifted and undercovering; percentile improves; BCa and bootstrap-t closest to nominal coverage. *Quantitative check:* run the whole experiment 500 times (outer loop) to estimate actual coverage of each interval type. *Interpretation:* bootstrap coverage must itself be *simulated* to be verified — the method's accuracy is an empirical question, which is why the bootstrap literature is built on coverage simulations (CH063).

**Experiment 8.2 (Permutation test).** *DGP:* two groups, $n_1 = n_2 = 20$, test difference in means under a true null (same distribution). Permute group labels $B = 10^4$ times, recompute $t$-statistic each time, compare observed $t$ to permutation distribution. *Expected behavior:* permutation $p$-value is uniform under the null; type-I error is exact regardless of distributional shape (exchangeability is the only assumption). Compare with parametric $t$-test under non-normal data — permutation maintains level, $t$-test may not. *Interpretation:* randomization/permutation tests replace distributional assumptions with the randomization mechanism — Fisher's exact logic made computational (CH024, CH033).

## 9. Causal Inference Simulations

**Experiment 9.1 (Confounding and adjustment).** *DGP:* treatment $A \sim \mathrm{Bern}(0.5)$, confounder $C \sim N(0,1)$, $A$ depends on $C$ ($\mathrm{logit}\,P(A=1) = 0.8C$), outcome $Y = 1 + 2A + 1.5C + \varepsilon$. True ATE $= 2$. Estimators: (i) naive difference in means; (ii) OLS adjusting for $C$; (iii) IPW with known propensity; (iv) augmented IPW (doubly robust). *Expected behavior:* naive estimate biased (confounded — $A$ and $C$ correlated); adjusted OLS unbiased; IPW unbiased but higher variance; AIPW unbiased with lowest variance among consistent estimators. Repeat with unmeasured confounder added — all methods biased, demonstrating unidentifiability. *Interpretation:* this is the entire causal-inference toolkit in one simulation — confounding, adjustment, propensity weighting, double robustness (CH035, CH036, CH080).

**Experiment 9.2 (Propensity score overlap and positivity).** *DGP:* treatment assignment with strong confounding producing poor overlap — some units have $e(x) \approx 0.99$. Estimate ATE by IPW; examine weight distribution (max weight explodes), effective sample size $1/\sum \tilde w_i^2$ collapses, estimates become unstable. Apply trimming (drop $e(x) \notin [0.05, 0.95]$) — bias-variance tradeoff visible: trimmed estimate is stable but biased for the *original* population ATE (it estimates the ATE on the overlap population). *Expected behavior:* diagnostics (weight histogram, ESS, love plots) reveal the positivity violation before estimation. *Interpretation:* positivity/overlap is an *assumption about the data*, not the model — it must be checked empirically; transportability fails exactly where overlap fails (CH036).

## 10. Time-Series Simulations

**Experiment 10.1 (AR(1) and autocorrelation).** *DGP:* $X_t = 0.7 X_{t-1} + \varepsilon_t$, $\varepsilon \sim N(0,1)$, $n = 500$, plus a white-noise control. Plot sample ACF: AR(1) shows geometric decay $\hat\rho_k \approx 0.7^k$; white noise shows only lag-0 spike. Fit `arima`/`statsmodels` AR(1); check residual ACF is clean. *Expected behavior:* estimated $\hat\phi \approx 0.7 \pm 0.04$; standard error of $\hat\phi$ is $(1-\phi^2)/\sqrt{n}$ — smaller for stronger autocorrelation, the opposite of intuition. *Interpretation:* for stationary AR processes the information about $\phi$ *increases* with $\phi$ — the effective sample size for the mean, however, decreases (long-run variance $\sigma^2/(1-\phi)^2$), a distinction between parameter estimation and mean estimation (CH037, CH038).

**Experiment 10.2 (Volatility clustering / GARCH).** *DGP:* simulate GARCH(1,1): $X_t = \sigma_t Z_t$, $\sigma_t^2 = 0.05 + 0.1 X_{t-1}^2 + 0.85\sigma_{t-1}^2$, $Z \sim N(0,1)$, $n = 2000$. Plot $X_t$ (looks like noise), $X_t^2$ (visible clustering — large values followed by large values), and ACF of squared returns (slow decay). Fit GARCH; check standardized residuals $X_t/\hat\sigma_t$ are white. *Expected behavior:* squared series ACF decays slowly (persistence $\alpha+\beta = 0.95$); ARCH-LM test on squared residuals rejects for AR residuals but not GARCH residuals. *Interpretation:* volatility clustering — the signature of financial returns — is invisible in levels but obvious in squares; GARCH models the *conditional variance*, not the mean (CH039, CH040).

**Experiment 10.3 (Spurious regression).** *DGP:* two independent random walks $X_t = X_{t-1} + \varepsilon_t$, $Y_t = Y_{t-1} + \eta_t$, $n = 500$. Regress $Y$ on $X$: $R^2$ will be large (often $> 0.3$) and $t$-statistic "significant" — yet the series are independent. Repeat 100 times: distribution of $R^2$ and $t$ does not match the stationary theory. *Expected behavior:* high $R^2$ and large $|t|$ occur by chance; the regression is spurious. Apply Engle–Granger / ADF tests: no cointegration, no stable relationship. *Interpretation:* regressing nonstationary series produces nonsense inference — the most famous trap in applied time series; unit roots require differencing or cointegration frameworks (CH037–CH039).

## 11. Synthesis

The experiments share a common arc: a data-generating process is specified mathematically, simulated, and the *finite-sample behavior* of a method is observed against its asymptotic promise. The recurring lessons — MCSE scales as $n^{-1/2}$, CLT needs finite variance, MCMC error is autocorrelation not sample size, bootstrap coverage is itself an empirical question, positivity must be checked before causal estimation, and nonstationarity invalidates regression inference — are the difference between knowing theorems and practicing statistics. Each experiment maps to theory chapters cited inline and to real-data demonstrations in CH107.

## 12. Conclusion

Computation converts probability from axiom to observation. The archive above provides a reproducible laboratory for every major theme of the corpus — from PRNG quality to MCMC diagnostics to causal inference — at code level. Readers are encouraged to run, perturb, and break each experiment: the failures (heavy tails breaking CLT, multimodality trapping MCMC, confounding biasing naive estimates, spurious regression) are more instructive than the successes.

## Cross-References

- Chapter 62–64 (RNG and Monte Carlo Generation; Monte Carlo and MCMC; Computational Optimization and Inference; STAT-16)
- Chapter 83–88 (Statistical Programming; Scientific Computing; Probabilistic Programming; Reproducible Computing; Testing and Verification; Parallel Computing; STAT-21)
- Chapter 10–11 (Convergence and Limit Theorems; STAT-03)
- Chapter 13–16 (Measure-Theoretic Probability; Martingales; Stochastic Processes; Advanced Stochastic Analysis; STAT-04)
- Chapter 29–31 (Regression; GLMs; Regularized and Mixed Regression; STAT-08)
- Chapter 35–36 (Potential Outcomes; Causal Estimation Methods; STAT-09)
- Chapter 37–40 (Time Series chapters; STAT-10)
- Chapter 104–105 (Problem Archives I–II; STAT-27)
- Chapter 107 (Case Study Archive; STAT-27)

## References / Further Reading

- Robert, C. P. and Casella, G. (2004). *Monte Carlo Statistical Methods*. Springer. (Experiments 4.x, 6.x.)
- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., and Rubin, D. B. (2013). *Bayesian Data Analysis*, 3rd ed. CRC Press. (Experiments 5.x, 6.x; eight schools.)
- Venables, W. N. and Ripley, B. D. (2002). *Modern Applied Statistics with S*, 4th ed. Springer. (R implementations throughout.)
- Hyndman, R. J. and Athanasopoulos, G. (2021). *Forecasting: Principles and Practice*, 3rd ed. OTexts. (Time-series experiments 10.x.)
- Imbens, G. W. and Rubin, D. B. (2015). *Causal Inference for Statistics, Social, and Biomedical Sciences*. Cambridge University Press. (Experiment 9.x.)
- Efron, B. and Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall. (Experiment 8.x.)
- Gentle, J. E. (2009). *Random Number Generation and Monte Carlo Methods*, 2nd ed. Springer. (Experiments 2.x.)
