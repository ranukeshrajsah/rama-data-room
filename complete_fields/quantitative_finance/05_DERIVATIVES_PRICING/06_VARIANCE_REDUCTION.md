---
title: Variance Reduction in Monte Carlo Option Pricing
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/06_VARIANCE_REDUCTION.md
document_type: document
last_reviewed: 2026-11-30
---
# Variance Reduction in Monte Carlo Option Pricing

## 6.1 The Variance Problem

The Monte Carlo standard error is $\sigma_{\text{payoff}}/\sqrt{N}$. For a typical equity option, $\sigma_{\text{payoff}}$ is 10–30% of the option price, so achieving a standard error of 0.1% of the price requires $N \sim (1000)^2 = 10^6$ paths — expensive for complex models. Variance reduction techniques reduce $\sigma_{\text{payoff}}$ without increasing $N$, effectively multiplying computational efficiency by factors of 2–100×. This chapter develops each technique rigorously, gives worked examples, and discusses when each is appropriate.

The general principle: replace the naive estimator $\hat V = \frac{1}{N}\sum_i \phi(X_i)$ with an estimator $\hat V_{VR}$ that has the same expectation but lower variance. All techniques below are **unbiased** — they do not change the answer, only the error bars.

## 6.2 Antithetic Variates

### 6.2.1 Theory

For every simulated path with Brownian increments $\{Z_i\}_{i=1}^n$, construct a second path with increments $\{-Z_i\}$. The antithetic estimator is

$$\hat V_{AV} = \frac{1}{2N}\sum_{i=1}^N \left[e^{-rT}\phi(X_T^{(i,+)}) + e^{-rT}\phi(X_T^{(i,-)})\right],$$

where $X^{(i,+)}$ uses $Z_i$ and $X^{(i,-)}$ uses $-Z_i$. Both have expectation $V_0$, so $\hat V_{AV}$ is unbiased.

The variance of the antithetic estimator is

$$\mathrm{Var}(\hat V_{AV}) = \frac{1}{4N}\left[\mathrm{Var}(\phi^+) + \mathrm{Var}(\phi^-) + 2\mathrm{Cov}(\phi^+, \phi^-)\right] = \frac{1}{2N}\mathrm{Var}(\phi)\left[1 + \rho_{anti}\right],$$

where $\rho_{anti} = \mathrm{Corr}(\phi^+, \phi^-)$. For a standard normal $Z$ and a monotone function $f$, $\mathrm{Corr}(f(Z), f(-Z))$ is negative for convex $f$ (options) and positive for concave $f$. For a call option payoff $\max(S_T - K, 0)$ with $S_T = S_0 e^{(r-q-\sigma^2/2)T + \sigma\sqrt{T}Z}$, the correlation $\rho_{anti}$ is typically $-0.3$ to $-0.7$ depending on moneyness, giving variance reduction factors of $1/(1+\rho_{anti}) \approx 1.4$–$3.3$.

### 6.2.2 Worked example

For the European call of §5.3 ($S_0=K=100$, $r=0.05$, $\sigma=0.2$, $T=1$): with $N=50{,}000$ pairs (100k paths total), the antithetic estimator has standard error approximately $0.038/\sqrt{2} \approx 0.027$ — a 30% reduction. For a deep OTM call ($K=150$), the payoff is more convex in the relevant region and $\rho_{anti}$ is more negative, giving larger reduction. For a digital option (discontinuous payoff), the correlation is closer to zero and antithetic helps less.

### 6.2.3 Extensions

- **Antithetic for multi-dimensional problems:** negate all Brownian increments simultaneously. For correlated assets, negate the independent normals before applying the Cholesky factor — this preserves the correlation structure.
- **Antithetic for QMC:** apply antithetic to the QMC points by mapping $u \to 1-u$ in each dimension. This can degrade QMC uniformity; test empirically.
- **Higher-order antithetic:** for symmetric distributions, use $Z, -Z, Z', -Z'$ where $Z'$ is an independent draw — marginal benefit over simple antithetic.

## 6.3 Control Variates

### 6.3.1 Theory

Let $Y$ be a random variable with known expectation $\mu_Y = \mathbb{E}[Y]$ and nonzero covariance with the payoff $\phi$. The control variate estimator is

$$\hat V_{CV} = \frac{e^{-rT}}{N}\sum_{i=1}^N \left[\phi(X_T^{(i)}) - \beta\left(Y^{(i)} - \mu_Y\right)\right],$$

unbiased for any constant $\beta$. The variance is

$$\mathrm{Var}(\hat V_{CV}) = \frac{e^{-2rT}}{N}\left[\mathrm{Var}(\phi) - 2\beta\,\mathrm{Cov}(\phi,Y) + \beta^2\mathrm{Var}(Y)\right],$$

minimized at $\beta^* = \mathrm{Cov}(\phi,Y)/\mathrm{Var}(Y)$, giving

$$\mathrm{Var}_{min} = \frac{e^{-2rT}}{N}\mathrm{Var}(\phi)\left[1 - \rho^2_{\phi,Y}\right],$$

where $\rho_{\phi,Y} = \mathrm{Corr}(\phi, Y)$. The variance reduction factor is $1/(1-\rho^2)$ — for $\rho = 0.9$, that's 5.3×; for $\rho = 0.99$, 50×.

### 6.3.2 Choice of control variate

The best control variate is one with high correlation to the payoff and known expectation. Standard choices:

**Stock price:** $Y = S_T$, $\mu_Y = S_0 e^{(r-q)T}$. For vanilla options, $\rho_{\phi,S_T} \approx 0.85$–$0.95$ depending on moneyness. The optimal $\beta$ for a call is approximately $e^{-rT}N(d_1)$ (the delta) — this makes sense: the control variate adjustment is essentially a delta hedge.

**Geometric Asian:** for arithmetic Asian options, the geometric Asian $G = \exp(\frac{1}{n}\sum_i \ln S_{t_i})$ has a closed-form price (Kemna–Vorst) and $\rho_{\phi,G} \approx 0.98$–$0.995$. This is the standard control variate for Asian options and gives variance reduction factors of 20–100×.

**Vanilla option:** for exotic options (barriers, lookbacks, digitals), a vanilla option on the same underlying with similar maturity is an excellent control variate. The correlation is high because both payoffs depend on the same terminal distribution.

**Basket approximation:** for basket options, a single-asset option on the basket's first principal component or on the weighted average asset is a good control variate.

**Variance swap:** for volatility derivatives, the expected integrated variance under the risk-neutral measure has a known value (the variance swap rate), making it a natural control variate.

### 6.3.3 Worked example: Asian option with geometric control variate

For an arithmetic Asian call with $S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.2$, $T = 1$, monthly averaging ($n=12$): simulate the path, compute $A = \frac{1}{12}\sum_{i=1}^{12} S_{t_i}$ and $G = \exp(\frac{1}{12}\sum_{i=1}^{12}\ln S_{t_i})$. The payoff is $\max(A - K, 0)$; the control variate is $\max(G - K, 0)$ with known expectation (Kemna–Vorst formula). The correlation $\rho_{\phi,G} \approx 0.99$, giving variance reduction $1/(1-0.9801) \approx 50$×. With $N = 10{,}000$ paths and control variate, the standard error is equivalent to $N = 500{,}000$ without — a 50× speedup.

### 6.3.4 Multiple control variates

With $m$ control variates $Y_1, \ldots, Y_m$, the optimal coefficients are $\beta = \Sigma_Y^{-1}\mathrm{Cov}(Y, \phi)$ where $\Sigma_Y$ is the covariance matrix of the controls. The variance reduction is $1 - R^2$ where $R^2$ is the multiple correlation coefficient. Adding more controls helps only if they are not too correlated with each other — a control variate that is a linear combination of existing controls adds nothing.

### 6.3.5 Practical estimation of $\beta$

In practice, $\beta^*$ is unknown and must be estimated from the same simulation. Using the estimated $\hat\beta$ introduces a small bias of order $O(1/N)$, negligible for large $N$. A two-pass approach (estimate $\beta$ on a pilot sample, then apply to the main sample) eliminates the bias but is rarely necessary.

## 6.4 Importance Sampling

### 6.4.1 Theory

Importance sampling estimates $\mathbb{E}_p[f(X)]$ by sampling from a different distribution $q$ and weighting:

$$\mathbb{E}_p[f(X)] = \mathbb{E}_q\left[f(X)\frac{p(X)}{q(X)}\right].$$

The variance under $q$ is $\mathbb{E}_q[(f(X)p(X)/q(X))^2] - \mu^2$. The optimal $q^*(x) \propto |f(x)|p(x)$ minimizes variance but is generally unknown. For option pricing, $f(x) = \phi(x)$ is zero in most of the state space (OTM options), so $q^*$ concentrates on the payoff region.

For GBM, the simplest importance sampling shifts the drift of the Brownian motion. Under $\mathbb{Q}$, $\ln S_T \sim N(m, s^2)$ with $m = \ln S_0 + (r-q-\tfrac12\sigma^2)T$, $s^2 = \sigma^2 T$. Under the importance measure $\mathbb{Q}'$, shift the mean to $m' = m + \theta s$ (or equivalently shift the drift by $\theta\sigma/\sqrt{T}$). The likelihood ratio is

$$w(Z) = \frac{d\mathbb{Q}}{d\mathbb{Q}'} = \exp\left(-\theta Z - \tfrac12\theta^2\right),$$

where $Z \sim N(0,1)$ is the standard normal under $\mathbb{Q}'$. The estimator is

$$\hat V_{IS} = \frac{e^{-rT}}{N}\sum_{i=1}^N \phi(S_T^{(i)})\,w(Z_i),$$

where $S_T^{(i)}$ is simulated under the shifted drift.

### 6.4.2 Choosing the shift $\theta$

For a call option with strike $K$, a natural choice is to shift so that the mean of $\ln S_T$ is at the strike: $m' = \ln K$, giving $\theta = (\ln K - m)/s$. This maximizes the probability of finishing near the strike — the region where the payoff is most sensitive. For a put, shift downward. For a barrier option, shift toward the barrier. For a digital, shift so the mean is at the strike.

A more sophisticated approach minimizes the variance numerically: try several $\theta$ values on a pilot sample and pick the one with lowest variance. The optimal $\theta$ depends on moneyness, maturity, and payoff type.

### 6.4.3 Worked example: deep OTM call

For $S_0 = 100$, $K = 200$, $r = 0.05$, $\sigma = 0.2$, $T = 1$: the probability of finishing ITM is $\mathbb{P}(S_T > 200) = N(d_2)$ with $d_2 = (\ln(100/200) + 0.03)/0.2 = (-0.693 + 0.03)/0.2 = -3.315$, so $\mathbb{P} \approx 0.0005$ — only 1 in 2000 paths pays off. Naive MC needs millions of paths. With importance sampling shifting $\theta = (\ln 200 - m)/s = (0.693 - (-0.663))/0.2 = 6.78$... wait, $m = \ln 100 + 0.03 = 4.605 + 0.03 = 4.635$, $s = 0.2$, $\ln K = 5.298$, so $\theta = (5.298 - 4.635)/0.2 = 3.315$. Under the shifted measure, the mean of $\ln S_T$ is at $\ln K$, so ~50% of paths finish near the strike. The variance reduction can be 100–1000× for such rare-event payoffs.

### 6.4.4 Path-dependent importance sampling

For path-dependent options (barriers, Asians), importance sampling can shift the drift at each time step, not just at maturity. For a barrier option, shift the drift toward the barrier early in the path to increase the probability of hitting it. This is more complex but can be very effective for rare barrier events.

### 6.4.5 Pitfalls

- **Weight degeneracy:** if $q$ is too different from $p$, the likelihood ratios $w$ become extreme (some paths have $w \approx 0$, others $w \gg 1$), increasing variance. Monitor the effective sample size $N_{eff} = (\sum w_i)^2/\sum w_i^2$.
- **Bias from discretization:** importance sampling interacts with time discretization; the likelihood ratio must account for the discretized dynamics, not the continuous ones.
- **Optimal $\theta$ is payoff-dependent:** a single $\theta$ may not be optimal for all strikes; for a volatility surface, use strike-dependent shifts.

## 6.5 Stratified Sampling

### 6.5.1 Theory

Stratified sampling divides the sample space into $M$ disjoint strata $A_1, \ldots, A_M$ with probabilities $p_j = \mathbb{P}(X \in A_j)$ and samples $n_j = Np_j$ points from each. The estimator is

$$\hat V_{SS} = \sum_{j=1}^M p_j \cdot \frac{1}{n_j}\sum_{i=1}^{n_j} f(X_{ji}),$$

with variance $\sum_j p_j^2 \sigma_j^2/n_j$ where $\sigma_j^2$ is the variance within stratum $j$. If the strata are chosen so that $f$ is nearly constant within each, variance is greatly reduced.

For a single normal variable, divide $Z$ into $M$ equiprobable intervals using quantiles $z_j = \Phi^{-1}(j/M)$. Sample one point per interval (or proportionally) — this is **stratified sampling on the normal**. For multi-dimensional problems, stratify along the first few principal components or use Latin Hypercube Sampling (LHS).

### 6.5.2 Latin Hypercube Sampling

LHS stratifies each dimension independently: for dimension $d$, divide $[0,1]$ into $N$ intervals and sample one point per interval, then randomly permute the coordinates. This ensures each dimension is well-covered but does not guarantee good coverage of the joint space. LHS is effective for additive functions (where the payoff is roughly a sum of univariate functions) but less effective for functions with strong interactions.

### 6.5.3 Worked example

For the European call, stratify $Z$ into $M = 100$ equiprobable intervals. Each interval has width $1/100$ in probability; sample the midpoint (or a random point within). This reduces the variance of $Z$ itself to near zero, and since the call payoff is a smooth function of $Z$, the variance reduction is significant — typically 2–5× for vanilla options. For path-dependent options with many dimensions, stratify only the most important dimensions (e.g., the first few time steps).

## 6.6 Conditional Monte Carlo (Rao–Blackwellization)

### 6.6.1 Theory

If the payoff can be decomposed as $\phi(X) = \mathbb{E}[\phi(X) | Y] + \epsilon$ where $Y$ is a sufficient statistic, then conditioning on $Y$ and computing the inner expectation analytically reduces variance. The estimator is

$$\hat V_{CMC} = \frac{1}{N}\sum_{i=1}^N \mathbb{E}[\phi(X) | Y^{(i)}],$$

which has variance $\mathrm{Var}(\mathbb{E}[\phi|Y]) \le \mathrm{Var}(\phi)$ — always a reduction, sometimes dramatic.

### 6.6.2 Applications

- **Barrier options:** condition on the first-passage time $\tau_H$ and compute the survival probability analytically using the reflection principle. This eliminates the variance from the pre-barrier path.
- **Asian options:** condition on the geometric average $G$ (which has a closed-form distribution) and compute the arithmetic average's conditional expectation approximately.
- **Lookback options:** condition on the running minimum and use the known distribution of the minimum for GBM.
- **Basket options:** condition on one asset and integrate over the others analytically (for Gaussian copulas).

### 6.6.3 Worked example: down-and-out call

For a down-and-out call with barrier $H$, simulate only the paths that survive (don't hit $H$) and weight by the survival probability. Alternatively, simulate the full path but compute the payoff analytically given the minimum — this is complex but can reduce variance by 10–50× for barrier options.

## 6.7 Multilevel Monte Carlo (MLMC)

### 6.7.1 Theory

MLMC (Giles, 2008) exploits the telescoping sum

$$\mathbb{E}[P_L] = \mathbb{E}[P_0] + \sum_{\ell=1}^L \mathbb{E}[P_\ell - P_{\ell-1}],$$

where $P_\ell$ is the payoff computed on a grid with $2^\ell$ time steps (or $2^\ell$ spatial points). The key insight: $P_\ell - P_{\ell-1}$ has small variance (the two approximations are highly correlated) but the fine level is expensive. Allocate most paths to coarse levels:

$$\hat V_{MLMC} = \sum_{\ell=0}^L \frac{1}{N_\ell}\sum_{i=1}^{N_\ell} \left(P_\ell^{(i)} - P_{\ell-1}^{(i)}\right),$$

with $P_{-1} = 0$. The optimal allocation is $N_\ell \propto \sqrt{V_\ell/C_\ell}$ where $V_\ell = \mathrm{Var}(P_\ell - P_{\ell-1})$ and $C_\ell$ is the cost per path at level $\ell$.

### 6.7.2 Convergence

For Euler discretization with weak order $\alpha = 1$ and strong order $\beta = 0.5$, the variance $V_\ell \sim 2^{-\beta\ell} = 2^{-0.5\ell}$ and cost $C_\ell \sim 2^\ell$. The total cost for RMSE $\epsilon$ is $O(\epsilon^{-2})$ — same as standard MC but with a much smaller constant, or $O(\epsilon^{-2-\delta})$ for Milstein ($\beta = 1$). For smooth payoffs, MLMC can achieve $O(\epsilon^{-1.5})$ or better.

### 6.7.3 Worked example

For a European call under Heston stochastic volatility, MLMC with $L = 8$ levels and optimal allocation achieves the same accuracy as standard MC with ~10× fewer total operations. The coarse levels (few time steps) are cheap and have most of the paths; the fine levels (many time steps) are expensive but have few paths.

## 6.8 Combined Techniques

In practice, variance reduction techniques are combined:

- **Antithetic + control variate:** use antithetic paths and a control variate on each pair. The control variate can be the antithetic pair's average.
- **Importance sampling + control variate:** use importance sampling to concentrate paths in the payoff region, then a control variate (e.g., a vanilla option) to further reduce variance.
- **MLMC + control variate:** apply control variates at each level of the MLMC hierarchy.
- **Stratified + antithetic:** stratify the normal and apply antithetic within each stratum.

The optimal combination depends on the payoff, model, and accuracy requirements. A well-designed variance reduction strategy can reduce the number of paths needed by 10–100×, making complex exotics and high-dimensional problems tractable.

## 6.9 Summary

Variance reduction is essential for practical Monte Carlo pricing. Antithetic variates are nearly free and always help; control variates with high correlation (geometric Asian for arithmetic, vanilla for exotics) give large reductions; importance sampling concentrates paths in the payoff region for rare events; stratified sampling ensures uniform coverage; conditional Monte Carlo analytically integrates out part of the randomness; MLMC exploits the multiscale structure of SDE discretization. The techniques are unbiased and composable — a good pricer combines several to achieve the required accuracy with minimal computational cost.

## 6.8 Stratified Sampling in Detail

### 6.8.1 Theory and implementation

Stratified sampling divides the sample space into $M$ disjoint strata $A_1, \ldots, A_M$ with probabilities $p_j = \mathbb{P}(X \in A_j)$ and samples $n_j = Np_j$ points from each. The estimator is

$$\hat V_{SS} = \sum_{j=1}^M p_j \cdot \frac{1}{n_j}\sum_{i=1}^{n_j} f(X_{ji}),$$

with variance $\sum_j p_j^2 \sigma_j^2/n_j$ where $\sigma_j^2$ is the variance within stratum $j$. If the strata are chosen so that $f$ is nearly constant within each, variance is greatly reduced.

For a single normal variable, divide $Z$ into $M$ equiprobable intervals using quantiles $z_j = \Phi^{-1}(j/M)$. Sample one point per interval (or proportionally) — this is **stratified sampling on the normal**. For multi-dimensional problems, stratify along the first few principal components or use Latin Hypercube Sampling (LHS).

### 6.8.2 Latin Hypercube Sampling

LHS stratifies each dimension independently: for dimension $d$, divide $[0,1]$ into $N$ intervals and sample one point per interval, then randomly permute the coordinates. This ensures each dimension is well-covered but does not guarantee good coverage of the joint space. LHS is effective for additive functions (where the payoff is roughly a sum of univariate functions) but less effective for functions with strong interactions.

### 6.8.3 Worked example

For the European call, stratify $Z$ into $M = 100$ equiprobable intervals. Each interval has width $1/100$ in probability; sample the midpoint (or a random point within). This reduces the variance of $Z$ itself to near zero, and since the call payoff is a smooth function of $Z$, the variance reduction is significant — typically 2–5× for vanilla options. For path-dependent options with many dimensions, stratify only the most important dimensions (e.g., the first few time steps).

## 6.9 Conditional Monte Carlo (Rao–Blackwellization)

### 6.9.1 Theory

If the payoff can be decomposed as $\phi(X) = \mathbb{E}[\phi(X) | Y] + \epsilon$ where $Y$ is a sufficient statistic, then conditioning on $Y$ and computing the inner expectation analytically reduces variance. The estimator is

$$\hat V_{CMC} = \frac{1}{N}\sum_{i=1}^N \mathbb{E}[\phi(X) | Y^{(i)}],$$

which has variance $\mathrm{Var}(\mathbb{E}[\phi|Y]) \le \mathrm{Var}(\phi)$ — always a reduction, sometimes dramatic.

### 6.9.2 Applications

- **Barrier options:** condition on the first-passage time $\tau_H$ and compute the survival probability analytically using the reflection principle. This eliminates the variance from the pre-barrier path.
- **Asian options:** condition on the geometric average $G$ (which has a closed-form distribution) and compute the arithmetic average's conditional expectation approximately.
- **Lookback options:** condition on the running minimum and use the known distribution of the minimum for GBM.
- **Basket options:** condition on one asset and integrate over the others analytically (for Gaussian copulas).

### 6.9.3 Worked example: down-and-out call

For a down-and-out call with barrier $H$, simulate only the paths that survive (don't hit $H$) and weight by the survival probability. Alternatively, simulate the full path but compute the payoff analytically given the minimum — this is complex but can reduce variance by 10–50× for barrier options.

## 6.10 Multilevel Monte Carlo (MLMC)

### 6.10.1 Theory

MLMC (Giles, 2008) exploits the telescoping sum

$$\mathbb{E}[P_L] = \mathbb{E}[P_0] + \sum_{\ell=1}^L \mathbb{E}[P_\ell - P_{\ell-1}],$$

where $P_\ell$ is the payoff computed on a grid with $2^\ell$ time steps (or $2^\ell$ spatial points). The key insight: $P_\ell - P_{\ell-1}$ has small variance (the two approximations are highly correlated) but the fine level is expensive. Allocate most paths to coarse levels:

$$\hat V_{MLMC} = \sum_{\ell=0}^L \frac{1}{N_\ell}\sum_{i=1}^{N_\ell} \left(P_\ell^{(i)} - P_{\ell-1}^{(i)}\right),$$

with $P_{-1} = 0$. The optimal allocation is $N_\ell \propto \sqrt{V_\ell/C_\ell}$ where $V_\ell = \mathrm{Var}(P_\ell - P_{\ell-1})$ and $C_\ell$ is the cost per path at level $\ell$.

### 6.10.2 Convergence

For Euler discretization with weak order $\alpha = 1$ and strong order $\beta = 0.5$, the variance $V_\ell \sim 2^{-\beta\ell} = 2^{-0.5\ell}$ and cost $C_\ell \sim 2^\ell$. The total cost for RMSE $\epsilon$ is $O(\epsilon^{-2})$ — same as standard MC but with a much smaller constant, or $O(\epsilon^{-2-\delta})$ for Milstein ($\beta = 1$). For smooth payoffs, MLMC can achieve $O(\epsilon^{-1.5})$ or better.

### 6.10.3 Worked example

For a European call under Heston stochastic volatility, MLMC with $L = 8$ levels and optimal allocation achieves the same accuracy as standard MC with ~10× fewer total operations. The coarse levels (few time steps) are cheap and have most of the paths; the fine levels (many time steps) are expensive but have few paths.

## 6.11 Combined Variance Reduction Strategies

In practice, variance reduction techniques are combined:

- **Antithetic + control variate:** use antithetic paths and a control variate on each pair. The control variate can be the antithetic pair's average.
- **Importance sampling + control variate:** use importance sampling to concentrate paths in the payoff region, then a control variate (e.g., a vanilla option) to further reduce variance.
- **MLMC + control variate:** apply control variates at each level of the MLMC hierarchy.
- **Stratified + antithetic:** stratify the normal and apply antithetic within each stratum.

The optimal combination depends on the payoff, model, and accuracy requirements. A well-designed variance reduction strategy can reduce the number of paths needed by 10–100×, making complex exotics and high-dimensional problems tractable.

## 6.12 Variance Reduction for Specific Option Types

### 6.12.1 Vanilla options

For European calls/puts, the best variance reduction is a control variate — use the stock price $S_T$ as the control (correlation ~0.9) or a geometric Asian for path-dependent payoffs. Antithetic variates help modestly (~1.5–2×). Stratified sampling on the terminal normal helps for single-step payoffs.

### 6.12.2 Barrier options

For barrier options, importance sampling is the most effective — shift the drift toward the barrier to increase the probability of hitting it. Control variates (vanilla option) help; antithetic helps less because the payoff is discontinuous. Conditional Monte Carlo (conditioning on the first-passage time) can give large reductions.

### 6.12.3 Asian options

For Asian options, the geometric Asian is the ideal control variate (correlation ~0.99) — variance reduction of 20–100×. Antithetic helps modestly; importance sampling is less effective because the average smooths the payoff.

### 6.12.4 Lookback options

For lookback options, the running min/max is the key state variable — conditional Monte Carlo (conditioning on the extreme) can help. Control variates (vanilla or Asian) help; importance sampling is less effective because the extreme is path-dependent.

### 6.12.5 Digital options

For digital options, importance sampling is essential — shift the drift so the mean of $\ln S_T$ is at the strike, increasing the probability of finishing ITM. Control variates (vanilla call spread) help; antithetic helps less because the payoff is discontinuous.

### 6.12.6 Basket options

For basket options, control variates (single-asset option on the basket's first principal component) help; antithetic helps for monotone payoffs; stratified sampling along principal components helps; importance sampling on the basket's principal components helps.

## 6.13 Variance Reduction Diagnostics and Tuning

### 6.13.1 Estimating the optimal parameters

The optimal parameters (control variate coefficient $\beta$, importance sampling shift $\theta$, stratification boundaries) are unknown and must be estimated. Use a **pilot sample** to estimate the parameters, then apply to the main sample. The pilot sample should be ~10–20% of the total paths.

### 6.13.2 Monitoring variance reduction

Monitor the variance reduction factor $1/(1-\rho^2)$ for control variates, or the effective sample size $N_{eff} = (\sum w_i)^2/\sum w_i^2$ for importance sampling. If the variance reduction is less than expected, the parameters may be suboptimal.

### 6.13.3 Overfitting to the pilot sample

If the parameters are estimated on the same sample used for pricing, the variance reduction is overestimated — the estimator is biased low. Use a separate pilot sample or a two-pass approach to avoid overfitting.

## 6.14 Variance Reduction in Production

### 6.14.1 Standard practice

In production, variance reduction is standard for all Monte Carlo pricing:

- **Antithetic:** always used — nearly free and always helps.
- **Control variates:** used for most options — the control variate is chosen based on the payoff type.
- **Importance sampling:** used for rare-event payoffs (deep OTM, barriers) — requires careful tuning.
- **Stratified sampling:** used for low-dimensional problems — less common for high-dimensional.
- **MLMC:** used for SDE discretization — standard for path-dependent options.

### 6.14.2 Validation

Variance reduction must be validated — the reduced-variance estimator should have the same expectation as the naive estimator. Test by comparing the reduced-variance estimate to a high-precision reference (closed-form or PDE) — the estimates should agree within the standard error.

### 6.14.3 Performance

Variance reduction reduces the number of paths needed by 2–100× — a significant speedup for large-scale pricing. For a portfolio of 10,000 options, variance reduction can reduce the total computation time from hours to minutes.

**References:** Glasserman (2004), *Monte Carlo Methods in Financial Engineering*, Chs. 4–5; Hull (2023), Ch. 21; Giles (2008), "Multilevel Monte Carlo path simulation"; Longstaff & Schwartz (2001); Kemna & Vorst (1990), "A pricing method for options based on an approximation of the price process"; Fishman (1996), *Monte Carlo: Concepts, Algorithms, and Applications*.
