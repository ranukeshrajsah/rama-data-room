---
title: "02 — Expected Shortfall, Spectral Risk Measures, and Coherent Risk Theory"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/02_Expected_Shortfall_and_Spectral_Risk.md
document_type: document
last_reviewed: 2026-11-30
---
# 02 — Expected Shortfall, Spectral Risk Measures, and Coherent Risk Theory

## 2.1 From VaR to Tail Measures

Value at Risk asks: *how bad can it get before the tail begins?* Expected
Shortfall (ES, also called Conditional VaR or Tail VaR) asks the more
informative question: *given that we are in the tail, how bad does it get on
average?* Formally, for a loss random variable $L$ with continuous
distribution $F$, the Expected Shortfall at level $c$ is

$$\mathrm{ES}_c(L) = \mathbb{E}\big[L \,\big|\, L \ge \mathrm{VaR}_c(L)\big]
= \frac{1}{1-c}\int_c^1 \mathrm{VaR}_u(L)\,du.$$

The second representation — ES as the average of VaR over all levels
$u \ge c$ — is the one regulators adopted. ES strictly dominates VaR for
comparing distributions with the same quantile: two portfolios can share a
99% VaR while one has a much fatter tail, and only ES reveals it. This was
the central argument in Acerbi & Tasche (2002), who showed ES is a *coherent*
risk measure under Artzner et al.'s (1999) axioms — monotonicity, subadditivity,
positive homogeneity, translation invariance — while VaR fails subadditivity:
diversification can *increase* measured risk, an absurdity that makes VaR
unsafe as a basis for capital allocation across desks.





## 2.2 The Coherence Axioms and Their Consequences

Artzner, Delbaen, Eber & Heath (1999) defined a risk measure $\rho$ on a
space of losses as coherent if, for losses $X,Y$ and $m\in\mathbb{R}$:

1. **Monotonicity:** $X \le Y \Rightarrow \rho(X) \le \rho(Y)$ — a loss that
   is worse in every state cannot be less risky.
2. **Subadditivity:** $\rho(X+Y) \le \rho(X)+\rho(Y)$ — diversification
   cannot hurt. This is the axiom VaR violates: two desks each with 99% VaR of
   $\$10$M can have a joint 99% VaR of $\$25$M if losses are strongly dependent
   in the tail but not at the quantile.
3. **Positive homogeneity:** $\rho(mX) = m\rho(X)$ for $m\ge0$ — scaling
   positions scales risk linearly.
4. **Translation invariance:** $\rho(X + m) = \rho(X) + m$ for deterministic
   $m$ — adding cash reduces risk one-for-one.

Föllmer & Schied (2002) and others showed that coherent risk measures are
*convex risk measures* when positive homogeneity is relaxed, and that every
law-invariant coherent risk measure admits a representation as a worst-case
expectation over a set of probability measures (the "robust representation"
theorem). This representation is the bridge to spectral measures below.

**Worked counterexample to VaR subadditivity.** Let two independent losses
$X,Y$ each equal $0$ with probability $0.985$ and each equal $100$ with
probability $0.015$, arranged so that their joint 99% quantile events are
mutually exclusive... (a cleaner standard example): take $X=Y$ perfectly
correlated with $\Pr(X=100)=1.5\%$. Then each has VaR$_{99}=0$ but the sum
$X+Y$ loses $200$ with probability $1.5\%$, so VaR$_{99}(X+Y)=200$ while
VaR$_{99}(X)+$VaR$_{99}(Y)=0$. Subadditivity fails catastrophically.
ES$_{99}$ on each marginal is $1.5$, on the sum is $3$ — coherent.

## 2.3 Spectral Risk Measures

Acerbi (2002) generalized ES into the class of *spectral* (or *weighted
VaR*) risk measures. Let $\phi:[0,1]\to\mathbb{R}_+$ be a non-negative,
increasing, normalized weighting function with $\int_0^1\phi(u)\,du = 1$.
The spectral risk measure is

$$M_\phi(L) = \int_0^1 \phi(p)\,\mathrm{VaR}_p(L)\,dp,$$

which places weight $\phi(p)dp$ on the $p$-quantile of losses. Reading $p$
as the confidence level (so the deepest tail is $p\to1$), $\phi$ is the
user's subjective weighting of tail severity: a flat $\phi$ gives a mean
(degenerate) measure; $\phi(p) = \mathbf{1}\{p\le 1-c\}/c$ gives
$\mathrm{ES}_c$; a step function concentrating all weight at the extreme
quantile approximates worst-case.

Key properties:

- **Comonotonic additivity** holds for all spectral measures: if $X,Y$ are
  comonotonic (move together perfectly), $M_\phi(X+Y) = M_\phi(X)+M_\phi(Y)$.
  This is the strongest aggregation property compatible with respecting
  dependence.
- **Coherence** requires $\phi$ non-decreasing (Acerbi 2002, Theorem 3);
  convexity of $\phi$ gives additional regularity.
- ES corresponds to the uniform weighting on $[1-c, 1]$ — i.e.
  $\phi(p) = \frac{1}{c}\mathbf{1}_{[1-c,1]}(p)$ under the convention that
  higher $p$ is deeper tail. Note on convention: Acerbi indexes quantiles by
  the *loss exceedance* probability; different papers write $\phi$ on
  $[0,1]$ with either orientation — always check the convention before citing
  a formula.

Spectral measures operationalize risk aversion: a firm's $\phi$ can be
estimated from its utility function via
$\phi(p) \propto -u'(F^{-1}(p))$, connecting spectral risk measurement to
expected-utility theory. In practice, however, only ES and a few
parametric families (e.g., exponential spectral weights
$\phi(p)\propto e^{\gamma p}$) are used in industry; the theoretical value
is that regulators can, and Basel did, choose the flat weighting as a
conservative-but-not-paranoid default.

## 2.4 Rockafellar–Uryasev Optimization and Estimation

ES has a crucial computational advantage over VaR: it is the solution of a
convex optimization problem, enabling joint portfolio optimization with
ES constraints. For scenario losses $\ell_j$, $j=1..N$, and level $c$,
define

$$F_\alpha(\zeta, \mathbf{w}) = \zeta + \frac{1}{N(1-c)}
\sum_{j=1}^N \big[\ell_j(\mathbf{w}) - \zeta\big]^+,$$

where $[x]^+ = \max(x,0)$. Rockafellar & Uryasev (2000) proved that
$\min_\zeta F_\alpha(\zeta,\mathbf{w}) = \mathrm{ES}_c(\mathbf{w})$, attained
at $\zeta^* = \mathrm{VaR}_c$. Moreover $F_\alpha$ is convex and piecewise
linear in $(\zeta,\mathbf{w})$, so minimizing portfolio variance subject to
$\mathrm{ES}_c \le \mathrm{ES}_{\max}$ is a linear program when losses are
linear in weights — the standard "ES-optimal portfolio" formulation used in
risk-budgeting systems:

$$\min_{\mathbf{w},\zeta,\mathbf{u}} \; \tfrac12\mathbf{w}^\top\Sigma\mathbf{w}
\quad \text{s.t.}\quad u_j \ge \ell_j(\mathbf{w}) - \zeta,\;
u_j\ge0,\;
\zeta + \tfrac{1}{N(1-c)}\sum_j u_j \le \mathrm{ES}_{\max},\;
\mathbf{1}^\top\mathbf{w} = 1.$$

This formulation is the workhorse behind most modern bank treasury and
prop-desk risk systems, because it replaces the non-convex quantile constraint
(a headache in VaR-based optimization) with a clean LP/SOCP.

**Estimation accuracy.** With $N$ historical scenarios, the standard error
of an ES estimate at level $c$ scales as $\sqrt{c(1-c)/N}/f(\mathrm{tail})$;
for daily data and $c=99\%$, at least $N\ge 2{,}500$–$5{,}000$ scenarios
(10–20 years) are needed for stable ES, which is why banks combine HS
scenarios with EVT tail models (Section 2.6) or use FHS-style filtered
bootstraps to extend effective sample size.

## 2.5 Backtesting ES

ES cannot be validated by the simple exception-count test because it is an
expectation, not an event. The standard approaches:

- **Acerbi–Szekely (2014) unconditional coverage / magnitude tests.** Test
  whether realized tail losses exceed ES on average: compute
  $e_t = (L_t - \mathrm{ES}_t)^+ \mathbf{1}\{L_t > \mathrm{VaR}_t\}$ and test
  $\mathbb{E}[e_t] = 0$ jointly with VaR calibration via an $F$-type
  statistic; they provide exact finite-sample critical values.
- **Bayer–Dimitriadis (2020)** improve power by modeling the loss tail with
  a GPD and testing the parametric ES estimate against realized outcomes.
- **Traffic-light regimes.** Regulators (BCBS d352) monitor ES exceptions
  through the same POF-style framework but weight by severity — a single
  loss 4× ES is as alarming as four losses at 1× ES.
- **Conditional tests (CAViaR-style, Engle & Manganelli 2004).** Regress
  realized losses on lagged VaR/ES estimates; a well-calibrated model has
  zero intercept and unit slope.

Practical caveat: ES backtests need *years* of daily data to have power at
99% levels; quarterly reviews of annual exception counts are the realistic
cadence, which is why internal model approval for FRTB remains rare.

## 2.6 Expected Shortfall in Practice

ES enters regulatory capital under the Fundamental Review of the Trading
Book (FRTB, BCBS 2016/2019): market-risk capital is based on ES at 97.5%
over 10-day horizon (approximated by scaling), replacing 99% VaR, precisely
because ES captures tail severity and is subadditive — enabling coherent
aggregation across desks, which Basel uses to compute the firm-wide capital
requirement from desk-level ES contributions. Internal risk systems mirror
this: ES is the primary limit metric at most major banks, with VaR retained
for backtesting comparability and desk-level limit monitoring.

Common implementation pitfalls:

1. **Horizon scaling.** $\mathrm{ES}_{10d} \approx \sqrt{10}\,\mathrm{ES}_{1d}$
   inherits all the scaling problems of VaR (volatility mean reversion,
   autocorrelation); GARCH-filtered simulation is preferred.
2. **Discrete distributions.** For P&L with atoms (digital payoffs, fees),
   the ES definition needs the Rockafellar–Uryasev generalized form
   $\mathrm{ES}_c = \min_\zeta [\zeta + \frac{1}{1-c}\mathbb{E}(L-\zeta)^+]$.
3. **Liquidity horizons.** FRTB weights ES across liquidity horizons
   $10,20,40,60,120$ days and risk classes — a recognition that ES at a
   single horizon understates risk for assets that cannot be liquidated
   quickly (see 06 and 07).
4. **Model risk.** ES is only as good as the tail model; EVT (Chapter 09)
   supplies the parametric tail that makes ES estimable on limited data.

## 2.7 References

- Artzner, Delbaen, Eber, Heath, "Coherent measures of risk",
  *Mathematical Finance* 9(3), 1999.
- Acerbi, Tasche, "On the coherence of expected shortfall",
  *Journal of Banking & Finance* 26(7), 2002.
- Acerbi, "Spectral measures of risk: a coherent representation of
  subjective risk aversion", *Journal of Banking & Finance* 26(7), 2002.
- Rockafellar & Uryasev, "Optimization of conditional value-at-risk",
  *Journal of Risk* 2(3), 2000.
- Acerbi & Szekely, "Backtesting expected shortfall", *Mathematical Finance*
  24(2), 2014.
- BCBS, *Minimum Capital Requirements for Market Risk* (FRTB), Jan 2016;
  *Targeted Revisions*, Jan 2019; *Explanatory note on the minimum capital
  requirements for market risk*, 2019.
- Föllmer & Schied, *Stochastic Finance*, de Gruyter, 2002 (robust
  representation of coherent risk measures).
