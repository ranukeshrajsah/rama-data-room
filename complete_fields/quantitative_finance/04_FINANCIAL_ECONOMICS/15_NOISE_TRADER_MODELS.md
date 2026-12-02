---
title: "Noise Trader Models: How Mistaken Beliefs Affect Prices"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/15_NOISE_TRADER_MODELS.md
document_type: document
last_reviewed: 2026-11-30
---
# Noise Trader Models: How Mistaken Beliefs Affect Prices

## 1. The Noise Trader Concept

Noise traders are investors who hold mistaken beliefs about future prices — they trade on noise rather than information. Their existence is central to several theories of asset pricing: they explain excess volatility, momentum, and bubbles; they limit the ability of arbitrageurs to correct mispricing; and they provide a foundation for behavioral finance. This file covers the theory of noise traders, the models that incorporate them, their empirical evidence, and their policy implications.

## 2. The Theory of Noise Traders

### 2.1 De Long, Shleifer, Summers & Waldmann (1990a)

De Long, Shleifer, Summers & Waldmann (1990a, *JPE* 98) model noise traders who hold mistaken beliefs about future prices. The key insight is that noise trader risk is *systematic* — it affects all assets — so it cannot be diversified away. Arbitrageurs must bear this risk, which limits their ability to correct mispricing.

The model has three types of agents:

1. **Noise traders:** hold mistaken beliefs about future prices; their beliefs are random and uncorrelated with fundamentals.
2. **Arbitrageurs:** know the true value of the asset; they try to profit by trading against noise traders.
3. **Market makers:** provide liquidity; they set prices based on the order flow.

The noise traders' mistaken beliefs create a systematic risk that arbitrageurs must bear. This limits arbitrageurs' ability to correct mispricing because they must be compensated for bearing noise trader risk.

### 2.2 The Predictions of the Model

The noise trader model predicts:

- **Excess volatility:** prices fluctuate more than fundamentals justify because noise traders create random price movements.
- **Momentum:** noise traders chase trends, creating serial correlation in returns.
- **Reversals:** when noise traders run out of new money, prices revert to fundamentals.
- **Bubbles:** positive feedback between price increases and noise trader demand can create bubbles.

### 2.3 The Role of Limits to Arbitrage

The noise trader model provides a foundation for limits to arbitrage (file 13_LIMITS_TO_ARBITRAGE.md): noise trader risk is a form of systematic risk that arbitrageurs must bear, which limits their ability to correct mispricing. The more noise traders there are, the more risk arbitrageurs must bear, and the less likely they are to correct mispricing.

## 3. Noise Traders in Practice

### 3.1 Individual Investors

Individual investors are the most likely to be noise traders: they have less information than institutional investors, they are more susceptible to behavioral biases, and they are more likely to trade on emotion rather than analysis.

- **Overconfidence:** individual investors are overconfident about their ability to predict prices; this leads them to trade excessively and take excessive risks.
- **Loss aversion:** individual investors are loss-averse; this leads them to hold losing positions too long and sell winning positions too quickly.
- **Herding:** individual investors herd; this leads them to follow the crowd rather than their own analysis.

### 3.2 Institutional Investors

Institutional investors can also be noise traders, especially when they are subject to career concerns or agency problems:

- **Career concerns:** fund managers may herd to preserve their careers; if they follow the crowd and the crowd is wrong, they can blame the crowd, but if they go against the crowd and are wrong, they lose their jobs.
- **Agency problems:** fund managers may take excessive risks if they are rewarded for short-term gains; this can lead them to trade on noise rather than information.
- **Window dressing:** fund managers may buy popular stocks at the end of the quarter to make their portfolios look good; this can lead them to trade on noise rather than information.

### 3.3 Algorithmic Trading

Algorithmic trading can also create noise trader risk: algorithms can be programmed to trade on momentum or other technical signals, which can create systematic price movements that are not based on fundamentals.

- **Momentum algorithms:** algorithms that buy winners and sell losers can create momentum and excess volatility.
- **Mean-reversion algorithms:** algorithms that buy losers and sell winners can create reversals and excess volatility.
- **Arbitrage algorithms:** algorithms that exploit small price discrepancies can create price impact and excess volatility.

## 4. The Empirical Evidence

### 4.1 Excess Volatility

Shiller (1981) shows that stock prices fluctuate more than fundamentals justify — the "excess volatility" puzzle. Noise trader models provide a natural explanation: prices fluctuate because noise traders create random price movements.

### 4.2 Momentum and Reversals

Jegadeesh & Titman (1993) show that stocks that have outperformed over the past 3–12 months continue to outperform over the next 3–12 months — consistent with noise trader herding. De Bondt & Thaler (1985) show that extreme past losers outperform extreme past winners over 3–5 years — consistent with noise trader overreaction.

### 4.3 Bubbles and Crashes

The dot-com bubble (1995–2000) and the 2008 financial crisis are examples of noise trader-driven bubbles: prices rose because noise traders expected them to rise, not because of any fundamental change in the economy's endowments or technology. When the bubble burst, prices fell because noise traders' expectations changed, not because of any fundamental change.

### 4.4 The Role of Behavioral Biases

Behavioral biases (see file 07_BEHAVIORAL_FINANCE.md) can create noise trader risk: overconfidence, loss aversion, and herding can lead investors to trade on noise rather than information.

## 5. The Policy Implications

### 5.1 The Role of Regulation

Regulation can reduce noise trader risk by reducing transaction costs, increasing transparency, and improving market liquidity. If transaction costs are lower, arbitrage is more profitable, and mispricing is more likely to be corrected.

### 5.2 The Role of Financial Innovation

Financial innovation can reduce noise trader risk by creating new instruments that allow investors to hedge more risks. If investors can hedge more risks, arbitrage is less risky, and mispricing is more likely to be corrected.

### 5.3 The Role of Social Insurance

Social insurance can reduce noise trader risk by providing a safety net for investors who face losses. If investors know that they will be protected against losses, they are more willing to trade, which reduces noise trader risk.

## 6. The Criticisms

### 6.1 The "Rational" Explanation

Anomalies can be explained by rational models with time-varying risk premia (e.g., the ICAPM, consumption-based models, or rare disasters). The noise trader explanation is not the only explanation for the persistence of anomalies.

### 6.2 The "Data Mining" Problem

The anomalies literature has been criticized for data mining — with hundreds of tested strategies, some will appear significant by chance. Harvey, Liu & Zhu (2016) argue for higher significance thresholds.

### 6.3 The "Limits to Arbitrage" Problem

If noise trader risk is severe enough to explain anomalies, it should also prevent arbitrageurs from exploiting them — a paradox. The resolution is that noise trader risk is time-varying and state-dependent, so anomalies persist in some states but not others.

## 7. Canonical References

- De Long, J. B., Shleifer, A., Summers, L. H., & Waldmann, R. J. (1990a), "Noise Trader Risk in Financial Markets," *Journal of Political Economy* 98.
- De Long, J. B., Shleifer, A., Summers, L. H., & Waldmann, R. J. (1990b), "Positive Feedback Investment Strategies and Destabilizing Rational Speculation," *Journal of Finance* 45.
- Shiller, R. J. (1981), "Do Stock Prices Move Too Much to Be Justified by Subsequent Changes in Dividends?" *American Economic Review* 71.
- Jegadeesh, N., & Titman, S. (1993), "Returns to Buying Winners and Selling Losers," *Journal of Finance* 48.
- De Bondt, W. F. M., & Thaler, R. (1985), "Does the Stock Market Overreact?" *Journal of Finance* 40.
- Cutler, D. M., Poterba, J. M., & Summers, L. H. (1989), "What Moves Stock Prices?" *Journal of Finance* 55.
- Shleifer, A., & Vishny, R. W. (1997), "The Limits of Arbitrage," *Journal of Finance* 52.
- Barber, B. M., & Odean, T. (2000), "Trading Is Hazardous to Your Wealth," *Journal of Finance* 55.

## 8. Deeper Analysis of Noise Trader Models

### 8.1 The De Long–Shleifer–Summers–Waldmann Model in Detail

De Long, Shleifer, Summers & Waldmann (1990a, *JPE* 98) model noise traders who hold mistaken beliefs about future prices. The key insight is that noise trader risk is *systematic* — it affects all assets — so it cannot be diversified away. Arbitrageurs must bear this risk, which limits their ability to correct mispricing.

The model has three types of agents:

1. **Noise traders:** hold mistaken beliefs about future prices; their beliefs are random and uncorrelated with fundamentals.
2. **Arbitrageurs:** know the true value of the asset; they try to profit by trading against noise traders.
3. **Market makers:** provide liquidity; they set prices based on the order flow.

The noise traders' mistaken beliefs create a systematic risk that arbitrageurs must bear. This limits arbitrageurs' ability to correct mispricing because they must be compensated for bearing noise trader risk.

### 8.2 The Predictions of the Model

The noise trader model predicts:

- **Excess volatility:** prices fluctuate more than fundamentals justify because noise traders create random price movements.
- **Momentum:** noise traders chase trends, creating serial correlation in returns.
- **Reversals:** when noise traders run out of new money, prices revert to fundamentals.
- **Bubbles:** positive feedback between price increases and noise trader demand can create bubbles.

### 8.3 The Role of Limits to Arbitrage

The noise trader model provides a foundation for limits to arbitrage (file 13_LIMITS_TO_ARBITRAGE.md): noise trader risk is a form of systematic risk that arbitrageurs must bear, which limits their ability to correct mispricing. The more noise traders there are, the more risk arbitrageurs must bear, and the less likely they are to correct mispricing.

### 8.4 Noise Traders in Practice

- **Individual investors:** individual investors are the most likely to be noise traders: they have less information than institutional investors, they are more susceptible to behavioral biases, and they are more likely to trade on emotion rather than analysis.
- **Institutional investors:** institutional investors can also be noise traders, especially when they are subject to career concerns or agency problems.
- **Algorithmic trading:** algorithmic trading can also create noise trader risk: algorithms can be programmed to trade on momentum or other technical signals, which can create systematic price movements that are not based on fundamentals.

### 8.5 The Empirical Evidence

- **Excess volatility:** Shiller (1981) shows that stock prices fluctuate more than fundamentals justify — the "excess volatility" puzzle. Noise trader models provide a natural explanation: prices fluctuate because noise traders create random price movements.
- **Momentum and reversals:** Jegadeesh & Titman (1993) show that stocks that have outperformed over the past 3–12 months continue to outperform over the next 3–12 months — consistent with noise trader herding. De Bondt & Thaler (1985) show that extreme past losers outperform extreme past winners over 3–5 years — consistent with noise trader overreaction.
- **Bubbles and crashes:** the dot-com bubble (1995–2000) and the 2008 financial crisis are examples of noise trader-driven bubbles: prices rose because noise traders expected them to rise, not because of any fundamental change in the economy's endowments or technology. When the bubble burst, prices fell because noise traders' expectations changed, not because of any fundamental change.
- **The role of behavioral biases:** behavioral biases (see file 07_BEHAVIORAL_FINANCE.md) can create noise trader risk: overconfidence, loss aversion, and herding can lead investors to trade on noise rather than information.

### 8.6 The Policy Implications

- **The role of regulation:** regulation can reduce noise trader risk by reducing transaction costs, increasing transparency, and improving market liquidity. If transaction costs are lower, arbitrage is more profitable, and mispricing is more likely to be corrected.
- **The role of financial innovation:** financial innovation can reduce noise trader risk by creating new instruments that allow investors to hedge more risks. If investors can hedge more risks, arbitrage is less risky, and mispricing is more likely to be corrected.
- **The role of social insurance:** social insurance can reduce noise trader risk by providing a safety net for investors who face losses. If investors know that they will be protected against losses, they are more willing to trade, which reduces noise trader risk.

### 8.7 The Criticisms

- **The "rational" explanation:** anomalies can be explained by rational models with time-varying risk premia (e.g., the ICAPM, consumption-based models, or rare disasters). The noise trader explanation is not the only explanation for the persistence of anomalies.
- **The "data mining" problem:** the anomalies literature has been criticized for data mining — with hundreds of tested strategies, some will appear significant by chance. Harvey, Liu & Zhu (2016) argue for higher significance thresholds.
- **The "limits to arbitrage" problem:** if noise trader risk is severe enough to explain anomalies, it should also prevent arbitrageurs from exploiting them — a paradox. The resolution is that noise trader risk is time-varying and state-dependent, so anomalies persist in some states but not others.
