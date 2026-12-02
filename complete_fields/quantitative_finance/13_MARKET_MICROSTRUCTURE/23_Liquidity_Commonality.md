---
title: 22. Liquidity Commonality and Systemic Liquidity Risk
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/23_Liquidity_Commonality.md
document_type: document
last_reviewed: 2026-11-30
---
# 22. Liquidity Commonality and Systemic Liquidity Risk

## 22.1 The Liquidity Commonality Phenomenon

Liquidity is not independent across assets — when market-wide liquidity dries up, all assets become illiquid simultaneously. This **liquidity commonality** (Chordia, Roll & Subrahmanyam 2000) means liquidity risk is systematic: it cannot be diversified away and tends to spike exactly when needed most.

### 22.1.1 Empirical Evidence

- **Cross-sectional correlation:** individual-stock liquidity (Amihud, spreads, depth) correlates with market-wide liquidity.
- **Crisis amplification:** liquidity commonality increases during crises — 2008, 2020 COVID, flash crash 2010.
- **Flight to quality:** investors sell risky assets and buy Treasuries — liquidity migrates to safe assets.
- **Liquidity spirals:** falling prices → margin calls → forced selling → further declines → more margin calls (Brunnermeier & Pedersen 2009).






## 22.2 Modeling Liquidity Commonality

### 22.2.1 Factor Structure

Liquidity follows a factor model:

$$
\text{ILLIQ}_{it} = \alpha_i + \beta_i \text{ILLIQ}_{t}^{mkt} + \varepsilon_{it},
$$

where $\text{ILLIQ}_t^{mkt}$ is market-wide illiquidity (e.g., average Amihud across stocks). The loading $\beta_i$ measures sensitivity to common liquidity shocks.

### 22.2.2 Liquidity Beta

$$
\beta_i^{liq} = \frac{\text{Cov}(\text{ILLIQ}_i, \text{ILLIQ}_{mkt})}{\text{Var}(\text{ILLIQ}_{mkt})}.
$$

High liquidity beta → stock's liquidity dries up when market liquidity does — risky. Pastor & Stambaugh (2003) show liquidity risk is priced: stocks with high liquidity beta earn higher expected returns.

## 22.3 Liquidity and Asset Pricing

Liquidity is a priced risk factor:

- **Amihud (2002):** expected returns increase with illiquidity — compensation for liquidity risk.
- **Pastor & Stambaugh (2003):** liquidity risk is priced — stocks with high liquidity-beta earn higher returns.
- **Acharya & Pedersen (2005):** liquidity is a priced characteristic — expected return increases with liquidity beta and illiquidity level.

The liquidity premium is compensation for bearing systematic liquidity risk — investors demand higher returns for holding assets that become illiquid in crises.

## 22.4 Liquidity Spirals and Systemic Risk

### 22.4.1 The Brunnermeier-Pedersen Model

Liquidity spirals arise from the interaction of **market liquidity** (ability to trade without moving price) and **funding liquidity** (ability to meet margin/collateral requirements):

1. Negative shock → prices fall → margin calls.
2. Investors sell assets to raise cash → market liquidity declines.
3. Lower liquidity → higher price impact → prices fall further.
4. More margin calls → more selling → spiral continues.

HFT withdrawal amplifies the spiral: when volatility spikes, market makers pull quotes to avoid adverse selection — liquidity evaporates exactly when needed most.

### 22.4.2 Systemic Liquidity Risk

When many institutions face simultaneous liquidity spirals, systemic risk emerges — fire sales, contagion, market-wide crashes. The 2008 crisis and 2020 COVID showed how liquidity commonality becomes systemic.

## 22.5 Measuring Systemic Liquidity Risk

- **Liquidity beta:** sensitivity to common liquidity shocks.
- **Liquidity volatility:** variability of individual liquidity over time.
- **Liquidity co-movement:** correlation of liquidity changes across assets.
- **Fire-sale risk:** probability of forced liquidation in stress.
- **Contagion measures:** spillover of liquidity shocks across markets.

## 22.6 Policy Implications

- **Circuit breakers:** halt trading during extreme moves — prevent disorderly liquidation.
- **LULD:** price bands prevent runaway moves.
- **Central bank liquidity:** lender-of-last-resort provides funding liquidity in crises.
- **Margin requirements:** higher margins reduce leverage but can trigger spirals.
- **Transparency:** post-trade reporting improves liquidity monitoring.

## 22.7 Financial Applications

- **Portfolio risk:** liquidity-adjusted VaR accounts for liquidity commonality.
- **Stress testing:** liquidity spiral scenarios for crisis preparedness.
- **Asset pricing:** liquidity factor in expected returns.
- **Execution:** avoid trading during liquidity crises; use dark pools for size.
- **Regulation:** monitor liquidity commonality as systemic risk indicator.

## 22.8 Summary

Liquidity commonality makes liquidity risk systematic — it cannot be diversified and spikes in crises. Liquidity betas measure sensitivity; liquidity spirals amplify shocks via margin-funding interactions. Liquidity is a priced factor; systemic liquidity risk requires monitoring and policy response. Bridges microstructure liquidity (Chapters 7, 15) with asset pricing and systemic risk.

## References

- Chordia, T., Roll, R., & Subrahmanyam, A. (2000). Commonality in liquidity. *Journal of Financial Economics*, 56(1), 3–28.
- Brunnermeier, M. K., & Pedersen, L. H. (2009). Market liquidity and funding liquidity. *Review of Financial Studies*, 22(6), 2201–2238.
- Pastor, L., & Stambaugh, R. F. (2003). Liquidity risk and expected stock returns. *Journal of Political Economy*, 111(3), 642–685.
- Acharya, V. V., & Pedersen, L. H. (2005). Asset pricing with liquidity risk. *Journal of Financial Economics*, 77(2), 375–410.
- Amihud, Y. (2002). Illiquidity and stock returns. *Journal of Financial Markets*, 5(1).
