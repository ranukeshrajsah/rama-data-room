---
title: "08 — Kelly Criterion, Dynamic Asset Allocation, and Liability-Driven Investing"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/08_Kelly_Dynamic_Allocation_LDI.md
document_type: document
last_reviewed: 2026-11-30
---
# 08 — Kelly Criterion, Dynamic Asset Allocation, and Liability-Driven Investing

## 8.1 The Kelly Criterion

The Kelly criterion, developed by John Kelly (1956) at Bell Labs for
information theory and independently by Ed Thorp for gambling and
investing, determines the optimal bet size to maximize the long-run growth
rate of capital. For a bet with probability $p$ of winning $b$ times the
stake and probability $1-p$ of losing the stake, the Kelly fraction is

$$f^* = \frac{bp - q}{b} = \frac{p(b+1) - 1}{b},$$

where $q = 1-p$. For a continuous-return investment with expected return
$\mu$ and variance $\sigma^2$, the Kelly fraction is approximately

$$f^* \approx \frac{\mu - r_f}{\sigma^2}.$$

The Kelly criterion maximizes the geometric growth rate
$g = \mathbb{E}[\log(1 + fR)]$; it is the growth-optimal portfolio in the
long run. Full Kelly is aggressive — it can produce large drawdowns
(50%+ is common) because it maximizes growth, not utility. Fractional
Kelly (e.g., half-Kelly) reduces volatility and drawdown at the cost of
slightly lower growth — most practitioners use 0.25–0.5 Kelly.

### 8.1.1 Kelly in portfolio context

For a portfolio of $n$ assets, the Kelly weights are

$$\mathbf{w}^* = \boldsymbol{\Sigma}^{-1}(\boldsymbol{\mu} - r_f\mathbf{1}),$$

— the same as the tangency portfolio but without the risk-aversion
parameter. Kelly assumes the investor can borrow/lend at the risk-free
rate and that returns are jointly normal (or that the utility is
logarithmic). It is the theoretically optimal growth strategy but is
rarely used at full Kelly due to estimation error and drawdown tolerance.

### 8.1.2 Kelly and estimation error

Kelly is extremely sensitive to input estimates — overestimating expected
returns or underestimating variance leads to overbetting and ruin.
Practical implementations use fractional Kelly (0.25–0.5), shrinkage
estimates of $\mu$ and $\sigma$, and constraints on leverage. The Kelly
criterion is best used as a theoretical benchmark, not a literal trading
rule.

## 8.2 Dynamic Asset Allocation

Dynamic asset allocation (DAA) adjusts portfolio weights in response to
changing market conditions — valuations, momentum, volatility, or macro
economic indicators. Unlike static strategic allocation (fixed weights
rebalanced periodically), DAA is tactical: it tilts toward assets with
favorable near-term prospects.

### 8.2.1 Valuation-based DAA

Uses valuation metrics (price-to-earnings, dividend yield, CAPE ratio,
credit spreads) to identify overvalued or undervalued assets. When
valuations are extreme (e.g., CAPE > 30), reduce equity exposure; when
undervalued (CAPE < 15), increase it. This is the approach of
Research Affiliates, GMO, and other valuation-focused managers.

### 8.2.2 Momentum-based DAA

Uses trend-following signals (moving averages, time-series momentum) to
adjust exposure. When an asset is above its 200-day moving average,
overweight; when below, underweight. This is the approach of AQR's
"alternative thinking" and many CTA strategies.

### 8.2.3 Volatility-based DAA

Targets a constant portfolio volatility by adjusting weights inversely
to realized volatility. When volatility rises, reduce exposure; when it
falls, increase exposure. This is the approach of risk parity and
volatility-targeting strategies.

### 8.2.4 Macro-based DAA

Uses macroeconomic indicators (GDP growth, inflation, interest rates,
credit conditions) to adjust allocation. For example, overweight
equities when growth is accelerating and inflation is stable;
overweight bonds when growth is slowing and inflation is falling.

## 8.3 Liability-Driven Investing (LDI)

LDI is an investment approach for pension funds and insurance companies
that aligns asset allocation with liability characteristics. The goal is
to match the duration and cash-flow profile of assets to liabilities,
reducing surplus risk (the risk that assets fall short of liabilities).

### 8.3.1 The LDI framework

For a pension fund with liabilities $L$ (present value of future benefit
payments) and assets $A$, the surplus is $S = A - L$. The surplus risk
is the volatility of $S$:

$$\sigma_S^2 = \sigma_A^2 + \sigma_L^2 - 2\rho_{AL}\sigma_A\sigma_L.$$

If assets and liabilities are perfectly correlated ($\rho_{AL} = 1$) and
have the same duration, surplus risk is zero — the fund is fully hedged.
In practice, $\rho_{AL} < 1$ and durations differ, so surplus risk is
positive.

### 8.3.2 Duration matching

The simplest LDI strategy matches the duration of assets to the duration
of liabilities. If liabilities have a duration of 15 years, hold bonds
with a duration of 15 years. This immunizes the surplus against parallel
shifts in the yield curve but not against non-parallel moves or credit
spreads.

### 8.3.3 Cash-flow matching

A more precise approach matches the timing and amount of asset cash
flows to liability payments. This is typically achieved with a laddered
bond portfolio or cash-flow-matched derivatives (swaps, swaptions).
Cash-flow matching eliminates reinvestment risk but requires precise
liability forecasting.

### 8.3.4 Surplus optimization

The full LDI problem optimizes the surplus return subject to risk
constraints:

$$\max_{\mathbf{w}} \mathbb{E}[r_A - r_L] \quad \text{s.t.} \quad
\sigma_S \le \sigma_{S,\max},$$

where $r_L$ is the liability return (driven by discount rates) and
$\sigma_{S,\max}$ is the maximum acceptable surplus risk. This typically
leads to a mix of duration-matched bonds (to hedge liability risk) and
growth assets (to generate surplus return).

### 8.3.5 LDI in practice

LDI became dominant for UK pension funds after the 2000s, when falling
interest rates increased liability values and threatened funding ratios.
UK pension schemes now hold significant allocations to long-duration
gilts, swaps, and LDI-specific mandates. The 2022 UK gilt crisis
showed the risks of leveraged LDI strategies — pension funds using
derivatives to extend duration faced margin calls when gilt yields
spiked, forcing fire sales.

## 8.4 References

- Kelly, "A new interpretation of information rate", *Bell System
  Technical Journal* 35(4), 1956.
- Thorp, "The Kelly criterion in blackjack, sports betting, and the
  stock market", in *The Kelly Capital Growth Investment Criterion*,
  World Scientific, 2011.
- MacLean, Thorp, Ziemba (eds.), *The Kelly Capital Growth Investment
  Criterion*, World Scientific, 2011.
- Leibowitz & Bova, "Pension funds: liability-driven investing", *Journal
  of Portfolio Management* 32(1), 2005.
- Vitagliano, "Liability-driven investing: a guide to modern pension
  risk management", *Journal of Portfolio Management* 36(4), 2010.
