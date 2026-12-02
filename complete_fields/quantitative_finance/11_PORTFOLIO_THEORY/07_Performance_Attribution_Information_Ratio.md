---
title: "07 — Performance Attribution and the Information Ratio"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/07_Performance_Attribution_Information_Ratio.md
document_type: document
last_reviewed: 2026-11-30
---
# 07 — Performance Attribution and the Information Ratio

## 7.1 The Need for Attribution

Portfolio returns are the sum of many sources: asset allocation, security
selection, factor exposures, market timing, and luck. Performance
attribution decomposes returns into these components to answer: *where did
the return come from, and was it the result of skill or luck?* This is
essential for evaluating managers, allocating capital, and improving
future decisions.

## 7.2 Brinson-Fachler Attribution

The canonical attribution model (Brinson, Hood, Beebower 1986; Brinson &
Fachler 1985) decomposes excess return into allocation and selection
effects. For a portfolio $p$ and benchmark $b$ with weights $w_{p,i}$ and
$w_{b,i}$ and asset returns $r_i$:

$$r_p - r_b = \underbrace{\sum_i (w_{p,i} - w_{b,i}) r_{b,i}}_{\text{Allocation}}
+ \underbrace{\sum_i w_{p,i} (r_{p,i} - r_{b,i})}_{\text{Selection}}
+ \underbrace{\sum_i (w_{p,i} - w_{b,i})(r_{p,i} - r_{b,i})}_{\text{Interaction}}.$$

- **Allocation effect**: the return from overweighting/underweighting
  sectors or asset classes relative to the benchmark. Positive allocation
  means the portfolio's sector bets paid off.
- **Selection effect**: the return from picking better securities within
  each sector. Positive selection means the portfolio's stock picks
  outperformed the sector average.
- **Interaction effect**: the return from the combination of allocation
  and selection — the "cross term". Often small but can be significant
  for concentrated portfolios.

### 7.2.1 Worked example

A portfolio has 60% in technology (benchmark: 40%) and 40% in utilities
(benchmark: 60%). Technology returns 20%, utilities return 5%.

Allocation effect: $(0.6-0.4)\times20\% + (0.4-0.6)\times5\% = 0.2\times0.20
- 0.2\times0.05 = 0.04 - 0.01 = 3\%$.

If the portfolio's tech stocks return 22% (vs. sector 20%) and utilities
return 4% (vs. sector 5%):

Selection effect: $0.6\times(0.22-0.20) + 0.4\times(0.04-0.05) = 0.6\times0.02
- 0.4\times0.01 = 0.012 - 0.004 = 0.8\%$.

Total excess return: $3\% + 0.8\% + \text{interaction} \approx 3.8\%$.

## 7.3 Factor Attribution

Modern attribution extends Brinson to factor models. For a portfolio with
factor exposures $\boldsymbol{\beta}_p$ and benchmark exposures
$\boldsymbol{\beta}_b$, the excess return decomposes into:

$$r_p - r_b = (\boldsymbol{\beta}_p - \boldsymbol{\beta}_b)^\top
\mathbf{f} + \boldsymbol{\beta}_p^\top(\mathbf{f}_p - \mathbf{f}) +
\alpha_p,$$

where $\mathbf{f}$ is the vector of factor returns, $\mathbf{f}_p$ is the
portfolio's realized factor returns (if different from the model), and
$\alpha_p$ is the residual (true alpha).

- **Factor allocation**: the return from tilting toward factors that
  outperformed (e.g., overweighting value when value outperforms).
- **Factor selection**: the return from picking better securities within
  each factor (e.g., better value stocks than the average value stock).
- **True alpha**: the residual return not explained by factor exposures —
  the manager's genuine skill.

### 7.3.1 Carino attribution

For portfolios with cash flows (deposits, withdrawals), the Carino (1999)
method adjusts attribution for the timing of cash flows, ensuring that
the attribution is consistent with the portfolio's actual return stream.
This is essential for hedge funds and mutual funds with investor flows.

## 7.4 The Information Ratio

The **Information Ratio (IR)** measures risk-adjusted active return:

$$\text{IR} = \frac{\mathbb{E}[r_p - r_b]}{\text{Tracking error}}
= \frac{\text{Active return}}{\sigma_{\text{active}}},$$

where $\sigma_{\text{active}} = \sqrt{\text{Var}(r_p - r_b)}$ is the
tracking error. The IR is the active-management analogue of the Sharpe
ratio: it measures how much excess return the manager generates per unit
of active risk.

### 7.4.1 Interpretation

- IR > 0.5: good active management
- IR > 1.0: excellent active management
- IR > 2.0: exceptional (rare, and often suspicious — may indicate
  leverage, illiquidity, or model risk)

The IR is widely used to evaluate hedge funds, mutual funds, and
quantitative strategies. A high IR with low tracking error is the ideal
— the manager adds value without taking much active risk.

### 7.4.2 Information coefficient and transfer coefficient

Two related concepts refine the IR:

- **Information Coefficient (IC)**: the correlation between forecasted
  returns and realized returns; measures the manager's forecasting skill.
  IC > 0.05 is considered good, >0.10 is excellent.
- **Transfer Coefficient (TC)**: the correlation between forecasted
  returns and actual portfolio weights; measures how much of the
  forecast skill is actually implemented (constraints, turnover limits,
  and other frictions reduce TC). The product IC × TC predicts the IR.

### 7.4.3 The Fundamental Law of Active Management

Grinold & Kahn's *Active Portfolio Management* (2000) formalizes the
relationship: $\text{IR} \approx \text{IC} \times \sqrt{\text{BR}}$,
where BR is the number of independent bets (breadth) per year. This
"fundamental law" explains why quantitative strategies with many small
bets (high breadth) can achieve high IRs while concentrated fundamental
strategies cannot — breadth is the key to active management.

## 7.5 Attribution in Practice

### 7.5.1 For mutual funds and ETFs

Brinson-Fachler attribution is standard for equity mutual funds, with
sector and industry breakdowns. Factor attribution is increasingly common
for smart-beta and factor ETFs, showing whether the fund's returns come
from intended factor exposures or unintended bets.

### 7.5.2 For hedge funds

Factor attribution is essential for hedge funds because their returns
are often driven by factor exposures (value, momentum, carry) rather
than true alpha. A "market-neutral" fund may have significant factor
exposures that explain most of its returns; the residual alpha is what
justifies the fee.

### 7.5.3 For quantitative strategies

Quantitative attribution decomposes returns into signal contributions:
each signal (value, momentum, quality) contributes a return stream, and
the portfolio's total return is the sum of signal contributions plus
transaction costs and residuals. This is essential for strategy
development and capacity analysis.

## 7.6 References

- Brinson, Hood, Beebower, "Determinants of portfolio performance",
  *Financial Analysts Journal* 42(4), 1986.
- Brinson & Fachler, "Measuring non-US equity portfolio performance",
  *Journal of Portfolio Management* 11(3), 1985.
- Carino, "Combining attribution effects over time", *Journal of
  Performance Measurement* 3(4), 1999.
- Grinold & Kahn, *Active Portfolio Management*, McGraw-Hill, 2000.
- Clarke, de Silva, Thorley, "Portfolio management and performance
  attribution", *Journal of Portfolio Management* 28(4), 2002.
