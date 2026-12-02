---
title: "Limits to Arbitrage: Why Mispricing Persists"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/13_LIMITS_TO_ARBITRAGE.md
document_type: document
last_reviewed: 2026-11-30
---
# Limits to Arbitrage: Why Mispricing Persists

## 1. The Arbitrage Problem

Arbitrage is the simultaneous purchase and sale of the same or similar assets in different markets to profit from price discrepancies. In theory, arbitrage should eliminate mispricing: if an asset is overpriced, arbitrageurs sell it; if it is underpriced, they buy it; either way, prices should converge to their fundamental values. In practice, arbitrage is limited by several frictions that allow mispricing to persist. This file covers the theory of limits to arbitrage, the empirical evidence for mispricing, and the policy implications.

## 2. The Theory of Limits to Arbitrage

### 2.1 Shleifer–Vishny (1997) Framework

Shleifer and Vishny (1997, *JF* 52) argue that arbitrage is limited by three factors:

1. **Noise trader risk:** arbitrageurs must bear the risk that prices will move further away from fundamental values before they converge. If an arbitrageur sells an overpriced stock, they may face further losses if the price continues to rise. This is especially risky if the arbitrageur is using leverage.
2. **Short-sale constraints:** arbitrageurs may not be able to sell assets they do not own, limiting their ability to profit from overpriced assets.
3. **Agency problems:** arbitrageurs manage other people's money and face career risk; they may be reluctant to take positions that could result in short-term losses, even if they expect long-term gains.

The key insight is that arbitrage is not a "free lunch" — it requires capital, involves risk, and is subject to agency problems. These frictions allow mispricing to persist even when it is known to be wrong.

### 2.2 The Noise Trader Risk Model

De Long, Shleifer, Summers & Waldmann (1990a, *JPE* 98) formalize noise trader risk: noise traders hold mistaken beliefs about future prices, and their trading creates systematic risk that cannot be diversified away. Arbitrageurs must bear this risk, which limits their ability to correct mispricing.

The model predicts:

- **Excess volatility:** prices fluctuate more than fundamentals justify.
- **Momentum:** noise traders chase trends, creating serial correlation.
- **Reversals:** when noise traders run out of new money, prices revert.
- **Bubbles:** positive feedback between price increases and noise trader demand.

### 2.3 The Limits of Arbitrage in Practice

In practice, limits to arbitrage are most severe for:

- **Small-cap stocks:** these stocks are less liquid and have higher transaction costs, making arbitrage more expensive.
- **Value stocks:** these stocks have higher volatility and are more difficult to hedge, making arbitrage riskier.
- **International stocks:** these stocks have higher information asymmetry and are more difficult to trade, making arbitrage more expensive.
- **Leveraged positions:** arbitrageurs who use leverage face higher risk and may be forced to liquidate their positions prematurely.

## 3. The Empirical Evidence

### 3.1 Anomalies and Arbitrage Costs

The anomalies literature (file 06_MARKET_EFFICIENCY.md) provides evidence for limits to arbitrage: anomalies are stronger in stocks with high arbitrage costs (small, illiquid, high volatility). This is direct evidence that limits to arbitrage allow mispricing to persist.

- **Size effect:** small-cap stocks earn higher average returns than large-cap stocks, even after adjusting for beta — consistent with higher arbitrage costs for small-cap stocks.
- **Value effect:** high book-to-market stocks earn higher returns than low book-to-market stocks — consistent with higher arbitrage costs for value stocks.
- **Momentum:** momentum strategies earn higher returns in stocks with high arbitrage costs — consistent with the limits-to-arbitrage explanation.

### 3.2 The Persistence of Anomalies

Anomalies persist for decades, even though they are well-documented and widely known. This is evidence that limits to arbitrage are severe enough to prevent arbitrageurs from correcting the mispricing.

- **Momentum:** Jegadeesh & Titman (1993) show that momentum has persisted for decades, even though it is one of the most well-known anomalies.
- **Value:** Fama & French (1992) show that the value premium has persisted for decades, even though it is one of the most well-known anomalies.
- **Size:** Banz (1981) shows that the size effect has persisted for decades, even though it is one of the most well-known anomalies.

### 3.3 The Limits of Arbitrage in Practice

In practice, limits to arbitrage are most severe for:

- **Small-cap stocks:** these stocks are less liquid and have higher transaction costs, making arbitrage more expensive.
- **Value stocks:** these stocks have higher volatility and are more difficult to hedge, making arbitrage riskier.
- **International stocks:** these stocks have higher information asymmetry and are more difficult to trade, making arbitrage more expensive.
- **Leveraged positions:** arbitrageurs who use leverage face higher risk and may be forced to liquidate their positions prematurely.

## 4. The Role of Behavioral Finance

Behavioral finance (file 07_BEHAVIORAL_FINANCE.md) provides a complementary explanation for the persistence of mispricing: investor irrationality creates mispricing, and limits to arbitrage prevent arbitrageurs from correcting it. The two explanations are not mutually exclusive — they are complementary: behavioral finance explains why mispricing occurs, and limits to arbitrage explain why it persists.

## 5. The Policy Implications

### 5.1 The Role of Regulation

Regulation can reduce limits to arbitrage by reducing transaction costs, increasing transparency, and improving market liquidity. If transaction costs are lower, arbitrage is more profitable, and mispricing is more likely to be corrected.

### 5.2 The Role of Financial Innovation

Financial innovation can reduce limits to arbitrage by creating new instruments that allow investors to hedge more risks. If investors can hedge more risks, arbitrage is less risky, and mispricing is more likely to be corrected.

### 5.3 The Role of Social Insurance

Social insurance can reduce limits to arbitrage by providing a safety net for arbitrageurs who face losses. If arbitrageurs know that they will be protected against losses, they are more willing to take risks, which reduces limits to arbitrage.

## 6. The Criticisms

### 6.1 The "Rational" Explanation

Anomalies can be explained by rational models with time-varying risk premia (e.g., the ICAPM, consumption-based models, or rare disasters). The limits-to-arbitrage explanation is not the only explanation for the persistence of anomalies.

### 6.2 The "Data Mining" Problem

The anomalies literature has been criticized for data mining — with hundreds of tested strategies, some will appear significant by chance. Harvey, Liu & Zhu (2016) argue for higher significance thresholds.

### 6.3 The "Limits to Arbitrage" Problem

If limits to arbitrage are severe enough to explain anomalies, they should also prevent arbitrageurs from exploiting them — a paradox. The resolution is that limits to arbitrage are time-varying and state-dependent, so anomalies persist in some states but not others.

## 7. Canonical References

- Shleifer, A., & Vishny, R. W. (1997), "The Limits of Arbitrage," *Journal of Finance* 52.
- De Long, J. B., Shleifer, A., Summers, L. H., & Waldmann, R. J. (1990a), "Noise Trader Risk in Financial Markets," *Journal of Political Economy* 98.
- De Long, J. B., Shleifer, A., Summers, L. H., & Waldmann, R. J. (1990b), "Positive Feedback Investment Strategies and Destabilizing Rational Speculation," *Journal of Finance* 45.
- Jegadeesh, N., & Titman, S. (1993), "Returns to Buying Winners and Selling Losers," *Journal of Finance* 48.
- Fama, E. F., & French, K. R. (1992), "The Cross-Section of Expected Stock Returns," *Journal of Finance* 47.
- Banz, R. W. (1981), "The Relationship between Return and Market Value of Common Stocks," *Journal of Financial Economics* 9.
- Harvey, C. R., Liu, Y., & Zhu, H. (2016), "…and the Cross-Section of Expected Returns," *Review of Financial Studies* 29.
- Pontiff, J. (1996), "Costly Arbitrage: Evidence from Closed-End Funds," *Quarterly Journal of Economics* 111.

## 8. Deeper Analysis of Limits to Arbitrage

### 8.1 The Shleifer–Vishny Framework in Detail

Shleifer and Vishny (1997, *JF* 52) argue that arbitrage is limited by three factors:

1. **Noise trader risk:** arbitrageurs must bear the risk that prices will move further away from fundamental values before they converge. If an arbitrageur sells an overpriced stock, they may face further losses if the price continues to rise. This is especially risky if the arbitrageur is using leverage.
2. **Short-sale constraints:** arbitrageurs may not be able to sell assets they do not own, limiting their ability to profit from overpriced assets.
3. **Agency problems:** arbitrageurs manage other people's money and face career risk; they may be reluctant to take positions that could result in short-term losses, even if they expect long-term gains.

The key insight is that arbitrage is not a "free lunch" — it requires capital, involves risk, and is subject to agency problems. These frictions allow mispricing to persist even when it is known to be wrong.

### 8.2 The Noise Trader Risk Model in Detail

De Long, Shleifer, Summers & Waldmann (1990a, *JPE* 98) formalize noise trader risk: noise traders hold mistaken beliefs about future prices, and their trading creates systematic risk that cannot be diversified away. Arbitrageurs must bear this risk, which limits their ability to correct mispricing.

The model predicts:

- **Excess volatility:** prices fluctuate more than fundamentals justify.
- **Momentum:** noise traders chase trends, creating serial correlation.
- **Reversals:** when noise traders run out of new money, prices revert.
- **Bubbles:** positive feedback between price increases and noise trader demand.

### 8.3 The Limits of Arbitrage in Practice

In practice, limits to arbitrage are most severe for:

- **Small-cap stocks:** these stocks are less liquid and have higher transaction costs, making arbitrage more expensive.
- **Value stocks:** these stocks have higher volatility and are more difficult to hedge, making arbitrage riskier.
- **International stocks:** these stocks have higher information asymmetry and are more difficult to trade, making arbitrage more expensive.
- **Leveraged positions:** arbitrageurs who use leverage face higher risk and may be forced to liquidate their positions prematurely.

### 8.4 The Empirical Evidence

- **Anomalies and arbitrage costs:** the anomalies literature (file 06_MARKET_EFFICIENCY.md) provides evidence for limits to arbitrage: anomalies are stronger in stocks with high arbitrage costs (small, illiquid, high volatility). This is direct evidence that limits to arbitrage allow mispricing to persist.
- **The persistence of anomalies:** anomalies persist for decades, even though they are well-documented and widely known. This is evidence that limits to arbitrage are severe enough to prevent arbitrageurs from correcting the mispricing.
- **The role of behavioral finance:** behavioral finance (file 07_BEHAVIORAL_FINANCE.md) provides a complementary explanation for the persistence of mispricing: investor irrationality creates mispricing, and limits to arbitrage prevent arbitrageurs from correcting it. The two explanations are not mutually exclusive — they are complementary: behavioral finance explains why mispricing occurs, and limits to arbitrage explain why it persists.

### 8.5 The Policy Implications

- **The role of regulation:** regulation can reduce limits to arbitrage by reducing transaction costs, increasing transparency, and improving market liquidity. If transaction costs are lower, arbitrage is more profitable, and mispricing is more likely to be corrected.
- **The role of financial innovation:** financial innovation can reduce limits to arbitrage by creating new instruments that allow investors to hedge more risks. If investors can hedge more risks, arbitrage is less risky, and mispricing is more likely to be corrected.
- **The role of social insurance:** social insurance can reduce limits to arbitrage by providing a safety net for arbitrageurs who face losses. If arbitrageurs know that they will be protected against losses, they are more willing to take risks, which reduces limits to arbitrage.

### 8.6 The Criticisms

- **The "rational" explanation:** anomalies can be explained by rational models with time-varying risk premia (e.g., the ICAPM, consumption-based models, or rare disasters). The limits-to-arbitrage explanation is not the only explanation for the persistence of anomalies.
- **The "data mining" problem:** the anomalies literature has been criticized for data mining — with hundreds of tested strategies, some will appear significant by chance. Harvey, Liu & Zhu (2016) argue for higher significance thresholds.
- **The "limits to arbitrage" problem:** if limits to arbitrage are severe enough to explain anomalies, they should also prevent arbitrageurs from exploiting them — a paradox. The resolution is that limits to arbitrage are time-varying and state-dependent, so anomalies persist in some states but not others.
