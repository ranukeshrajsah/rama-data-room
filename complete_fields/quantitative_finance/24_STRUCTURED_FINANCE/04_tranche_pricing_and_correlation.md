---
title: "04. Tranche Pricing and Correlation: The Gaussian Copula and Its Discontents"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/24_STRUCTURED_FINANCE/04_tranche_pricing_and_correlation.md
document_type: document
last_reviewed: 2026-11-30
---
# 04. Tranche Pricing and Correlation: The Gaussian Copula and Its Discontents

## 4.1 Introduction

Pricing a structured tranche requires modeling the *joint* default behavior of the pool's constituents — the correlation problem. The Gaussian copula, introduced by Li (2000), became the industry standard for pricing CDO and synthetic CDO tranches, and its failure in 2008 is one of the most studied episodes in financial history. This chapter develops the copula framework, the large homogeneous pool (LHP) approximation, base correlation, and the correlation smile — and explains why the model broke.

**Canonical references.. Li (2000), "On default correlation: a copula function approach"; Hull & White on CDO pricing; O'Kane, *Modelling Single-name and Multi-name Credit Derivatives*; Gregory on correlation; "The Monster That Ate Wall Street"; FCIC report; Brigo, Pallavicini & Torresetti on copulas.

## 4.2 The Correlation Problem

### 4.2.1 Why correlation matters

A CDO tranche's payoff depends on the *number* of pool defaults, not just each name's individual default probability. Two pools with identical average default probabilities but different default correlation produce very different tranche losses:

- **Low correlation**: defaults are idiosyncratic and diversified — the pool loss is stable, senior tranches safe.
- **High correlation**: defaults cluster — either few defaults (senior safe) or many defaults (senior wiped out). The *distribution* of pool losses widens.

The senior tranche is short correlation (benefits from low correlation); the equity tranche is long correlation.

### 4.2.2 The copula approach

A copula separates marginal default distributions from their dependence structure. For pool names $i = 1,\dots,n$ with default times $\tau_i$, the joint survival function is

$$
\mathbb{P}(\tau_1 > t_1, \dots, \tau_n > t_n) = C\big(Q_1(t_1), \dots, Q_n(t_n)\big),
$$

where $Q_i$ are the marginal survival curves and $C$ is the copula. The Gaussian copula models $C$ via a latent Gaussian factor:

$$
\tau_i \text{ defaults iff } X_i < \Phi^{-1}(1 - Q_i(T)), \quad X_i = \sqrt{\rho}\, Z + \sqrt{1-\rho}\, \epsilon_i,
$$

where $Z$ is a systematic factor, $\epsilon_i$ idiosyncratic, and $\rho$ the asset correlation.

## 4.3 The One-Factor Gaussian Copula (Li Model)

### 4.3.1 Conditional default probability

Conditional on the systematic factor $Z = z$, defaults are independent. The conditional default probability for name $i$ is

$$
p_i(z) = \Phi\left(\frac{\Phi^{-1}(Q_i(T)) - \sqrt{\rho}\, z}{\sqrt{1-\rho}}\right),
$$

where $Q_i(T)$ is the survival probability to horizon $T$.

### 4.3.2 Pool loss distribution

The number of defaults $N$ conditional on $Z$ is Poisson-binomial with probabilities $p_i(z)$. For a homogeneous pool (all names identical), $N | Z=z \sim \text{Binomial}(n, p(z))$.

The tranche loss is $\max(\text{pool loss} - \text{subordination}, 0)$ for the senior tranche. The tranche expected loss is

$$
\mathrm{EL}_{\text{tranche}} = \mathbb{E}_Z\left[\text{tranche loss}(N(Z))\right],
$$

integrated over the distribution of $Z$.

### 4.3.3 Calibration to tranche spreads

The model is calibrated to market tranche spreads (quoted for standard attachment/detachment points). Each tranche spread implies a different "equivalent correlation" $\rho$ — the **base correlation**.

## 4.4 Base Correlation and the Correlation Smile

### 4.4.1 Base correlation

For a senior tranche with attachment point $A$ and detachment $D$, the **base correlation** $\rho_{A,D}$ is the correlation that, when used in the copula to price an equity tranche from 0 to $D$, reproduces the market price of the tranche from $A$ to $D$.

$$
\text{Tranche}(A,D) = \text{Tranche}(0,D) - \text{Tranche}(0,A)
$$

in terms of expected loss. The base correlation is found by root-finding: find $\rho$ such that the model's tranche $(0,D)$ expected loss minus tranche $(0,A)$ equals the market-implied value.

### 4.4.2 The correlation smile

Base correlations typically *increase* with attachment point — the "correlation smile." Equity tranches imply low correlation; senior tranches imply high correlation. This smile reflects the market's view that tail dependence (many defaults) is higher than the Gaussian copula with a single correlation implies.

### 4.4.3 Why the smile exists

The Gaussian copula with a single $\rho$ cannot fit all tranche prices simultaneously — the smile is the market's correction. It reflects:

- **Tail dependence**: real defaults cluster more than Gaussian copula predicts.
- **Model incompleteness**: the Gaussian copula lacks stochastic correlation, jumps, and contagion.
- **Supply/demand**: tranche-specific supply/demand distorts prices.

## 4.5 The Large Homogeneous Pool (LHP) Approximation

### 4.5.1 The LHP limit

For a pool of $n \to \infty$ identical names, the pool loss distribution conditional on $Z$ concentrates: the fraction of defaults converges to $p(z)$ by the law of large numbers. The pool loss fraction is

$$
L(z) = p(z) = \Phi\left(\frac{\Phi^{-1}(Q(T)) - \sqrt{\rho}\,z}{\sqrt{1-\rho}}\right).
$$

The unconditional expected tranche loss is

$$
\mathrm{EL}_{A,D} = \int \max\big(\min(L(z), D) - A,\ 0\big)\, \phi(z)\, dz,
$$

where $\phi$ is the standard normal density.

### 4.5.2 LHP tranche pricing

The LHP formula gives a closed-form-ish integral for any tranche. For the equity tranche $(0, A)$:

$$
\mathrm{EL}_{0,A} = A - \int \min(L(z), A)\,\phi(z)\,dz.
$$

This is the workhorse of CDO pricing — fast and tractable.

### 4.5.3 LHP limitations

LHP assumes:

- Homogeneous names (same default prob, same correlation).
- Infinite pool (no idiosyncratic concentration).
- No amortization, no prepayment, no waterfall dynamics.

Real CDOs have heterogeneous pools, finite $n$, amortization, and complex waterfalls — LHP is a first approximation refined by Monte Carlo (Chapter 04... or a full deal model).

## 4.6 Worked Example: Pricing a CDO Tranche

**Setup.** Synthetic CDO on 125 IG names, average hazard 2%, recovery 40%, 5Y maturity. Tranches: equity 3–6%, mezzanine 6–9%, senior 9–12%, super-senior 12–15% (attachment/detachment as % of notional).

**Step 1:** compute unconditional default prob $Q(5) = e^{-0.02 \times 5} \approx 0.905$ → default prob $\approx 9.5\%$.

**Step 2:** for a given correlation $\rho$, compute $L(z)$ and the tranche expected loss via the LHP integral.

**Step 3:** calibrate $\rho$ to market tranche spreads. Suppose market implies base correlations: equity 10%, mezzanine 20%, senior 30%. The senior tranche's high implied correlation reflects the market's view that tail defaults cluster.

**Step 4:** price the tranche: expected loss × LGD × risky PV01 → spread.

The Gaussian copula gives reasonable prices for IG CDOs *if* calibrated per-tranche (base correlation). The problem arises for correlation trading and when the model is used to price *new* tranches off-calibration — the smile means a single $\rho$ can't fit all tranches.

## 4.7 The Gaussian Copula's Failure in 2008

### 4.7.1 What went wrong

The Gaussian copula failed for subprime CDOs because:

- **Correlation was not constant**: housing prices fell systematically, driving *all* subprime mortgages to default together — correlation went to ~1 in the tail, far above the ~20–30% used in pricing.
- **Tail dependence underestimated**: the Gaussian copula has zero tail dependence — it cannot capture the clustering of extreme defaults.
- **The underlying was wrong**: subprime mortgages had correlated default drivers (house prices, unemployment) that the copula didn't model.
- **CDO-squared**: correlation of correlations — CDOs of CDO tranches had correlation risk the model couldn't handle.

### 4.7.2 The consequences

AAA CDO tranches (subprime) lost ~50–90% in 2008 — the model said they should lose ~0. The correlation assumption was off by a factor of 3–5 in the tail. The crisis was, in large part, a correlation model failure.

## 4.8 Alternatives and Fixes

### 4.8.1 Stochastic correlation models

Models where $\rho$ itself is stochastic — correlation spikes in crises. Examples: the "random factor loading" model, regime-switching copulas. More realistic but harder to calibrate.

### 4.8.2 Copula alternatives

- **t-copula**: fat-tailed dependence — captures tail clustering better.
- **Clayton/Gumbel copulas**: asymmetric tail dependence.
- **Dynamic copulas**: time-varying correlation.

### 4.8.3 Structural models

Models that generate defaults from economic fundamentals (housing prices, GDP) rather than a statistical copula — e.g., the "credit portfolio view" approach. More realistic but computationally heavy.

### 4.8.4 Market practice post-2008

The market moved to:

- **Base correlation with stressed calibration**: using crisis-period correlations for stress.
- **Scenario analysis**: pricing under multiple correlation scenarios.
- **Deal-level models**: full Monte Carlo of the waterfall with correlated defaults.
- **Reduced reliance on ratings**: investors do their own correlation analysis.

## 4.9 Summary

- **Correlation** determines tranche risk: senior short correlation, equity long correlation.
- **Gaussian copula** (Li model) is the standard pricing framework — tractable but flawed.
- **Base correlation** calibrates per-tranche; the **correlation smile** reveals model incompleteness.
- **LHP approximation** gives closed-form tranche pricing for homogeneous pools.
- The copula **failed in 2008**: tail dependence was far higher than modeled; AAA tranches were wiped out.
- Post-crisis: stressed calibration, scenario analysis, and structural models are standard.
