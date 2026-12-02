---
title: "Behavioral Finance: Prospect Theory, Overconfidence, and Sentiment"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/07_BEHAVIORAL_FINANCE.md
document_type: document
last_reviewed: 2026-11-30
---
# Behavioral Finance: Prospect Theory, Overconfidence, and Sentiment

## 1. The Behavioral Challenge to Rational Expectations

Behavioral finance, built on Kahneman & Tversky's prospect theory (1979) and the heuristics-and-biases program, argues that investors are not the rational expected-utility maximizers of classical finance. The field's goal is not to replace asset pricing theory but to explain the anomalies that the efficient market hypothesis (file 06_MARKET_EFFICIENCY.md) leaves unresolved — the size, value, momentum, and PEAD effects — as the joint product of cognitive biases and market frictions. This file covers the core behavioral models: prospect theory and loss aversion, overconfidence and self-attribution, representativeness and extrapolation, sentiment and noise trading, and the limits-to-arbitrage framework that allows mispricing to persist (file 07_LIMITS_TO_ARBITRAGE.md covers arbitrage constraints in detail).

## 2. Prospect Theory: The Value Function

Kahneman and Tversky (1979, *Econometrica* 47) proposed that people evaluate outcomes as *deviations from a reference point*, not as final wealth levels. The value function $v(x)$ has three properties:

1. **Reference dependence:** $v(0) = 0$ at the reference point; gains and losses are measured relative to it.
2. **Loss aversion:** the function is steeper for losses than gains — $v(-x) < -v(x)$, with a typical loss-aversion coefficient $\lambda \approx 2.25$ (Tversky & Kahneman 1992).
3. **Diminishing sensitivity:** the function is concave for gains and convex for losses:

$$v(x) = \begin{cases} x^\alpha & x \ge 0 \\ -\lambda (-x)^\beta & x < 0 \end{cases}, \quad \alpha = \beta \approx 0.88.$$

The convexity of the loss region implies **risk-seeking in losses** (people prefer a gamble over a sure loss), while concavity in gains implies **risk aversion in gains**. This explains the equity premium puzzle: if investors are loss-averse and evaluate returns relative to a reference point (e.g., zero or recent performance), they demand a high premium for bearing the risk of losses.

**Probability weighting.** Prospect theory also replaces objective probabilities $p$ with decision weights $\pi(p)$ that overweight small probabilities and underweight moderate ones:

$$\pi(p) = \frac{p^\gamma}{(p^\gamma + (1-p)^\gamma)^{1/\gamma}}, \quad \gamma \approx 0.61.$$

This explains lottery-ticket behavior (overweighting small probabilities of large gains) and insurance demand (overweighting small probabilities of large losses).

## 3. Overconfidence and Self-Attribution

### 3.1 Overconfidence

Overconfidence has three forms:

- **Overprecision:** overestimating the accuracy of one's forecasts.
- **Overestimation:** overestimating one's actual ability or performance.
- **Overplacement:** believing one is better than others (the "better-than-average" effect).

In finance, overconfidence leads to excessive trading (Odean 1998 finds that active traders underperform by ~3% per year due to transaction costs), overreaction to private information, and underreaction to public information. Daniel, Hirshleifer & Subrahmanyam (1998, *JF*) model overconfidence as overestimating the precision of private signals, leading to overpricing of assets with high short-sale constraints and underpricing of assets with high arbitrage costs.

### 3.2 Self-Attribution Bias

Investors attribute successes to skill and failures to bad luck (self-serving attribution). This reinforces overconfidence: winners become more confident, losers do not sufficiently revise their beliefs. Barber & Odean (2000) show that self-attribution leads to excessive trading after gains and insufficient trading after losses.

## 4. Representativeness and Extrapolation

Representativeness is the tendency to judge probability by similarity to a stereotype rather than by base rates. In finance, it leads to:

- **Extrapolation:** investors extrapolate recent returns into the future, buying winners and selling losers — the basis of momentum (Jegadeesh & Titman 1993) and the disposition effect.
- **Gambler's fallacy:** investors believe that a streak of gains makes a loss more likely (or vice versa), leading to contrarian strategies.
- **Hot-hand fallacy:** investors believe that past performance predicts future performance, leading to herding and momentum crashes.

De Long, Shleifer, Summers & Waldmann (1990a, *JPE*) model noise traders who extrapolate dividends and prices, creating momentum and excess volatility.

## 5. The Disposition Effect

Shefrin & Statman (1985) and Odean (1998) document the **disposition effect**: investors sell winners too quickly and hold losers too long. This is a direct consequence of prospect theory's value function — the reference point is the purchase price, and the concavity/convexity of the value function makes investors risk-averse about realizing gains (selling a winner "locks in" the gain) but risk-seeking about realizing losses (selling a loser "locks in" the loss). The disposition effect predicts:

- Higher trading volume in winners than losers (Odean 1998).
- Lower expected returns for stocks with high disposition-effect propensity (Grinblatt & Han 2005).
- Momentum: winners continue to win because disposition-effect sellers keep pushing prices up by holding.

## 6. Sentiment and Noise Trading

### 6.1 Investor Sentiment

Baker & Wurgler (2006, *JF*) define investor sentiment as "the propensity to speculate." They construct a sentiment index from closed-end fund discounts, IPO volume, equity share in new issues, and dividend premium. High sentiment predicts low subsequent returns, especially for hard-to-value stocks (small, growth, volatile, unprofitable). The sentiment index is countercyclical: it is high in booms and low in busts.

### 6.2 Noise Traders

De Long, Shleifer, Summers & Waldmann (1990a,b, *JPE* and *JF*) model **noise traders** who hold mistaken beliefs about future prices. The key insight is that noise trader risk is *systematic* — it affects all assets — so it cannot be diversified away. Arbitrageurs must bear this risk, which limits their ability to correct mispricing (see file 07_LIMITS_TO_ARBITRAGE.md). The model predicts:

- Excess volatility: prices fluctuate more than fundamentals justify.
- Momentum: noise traders chase trends, creating serial correlation.
- Reversals: when noise traders run out of new money, prices revert.
- Bubbles: positive feedback between price increases and noise trader demand.

### 6.3 The Limits of Arbitrage

Shleifer & Vishny (1997, *JF*) argue that arbitrage is limited by (i) noise trader risk, (ii) short-sale constraints, (iii) agency problems (arbitrageurs manage other people's money and face career risk), and (iv) funding constraints. These limits allow mispricing to persist even when it is known to be wrong — the foundation of the behavioral explanation for anomalies.

## 7. Behavioral Asset Pricing Models

### 7.1 Hong–Stein (1999) Model of Momentum and Reversal

Hong and Stein (1999, *JF*) model investors as belonging to two groups: **newswatchers** who observe private information and **momentum traders** who observe past prices but not fundamentals. Newswatchers underreact to information (they trade gradually to avoid revealing their information), creating underreaction and momentum. Momentum traders then chase the trend, creating overreaction and eventual reversal. The model generates both short-term momentum and long-term reversal.

### 7.2 Barberis, Shleifer & Vishny (1998) Model

Barberis, Shleifer & Vishny (1998, *JF*) model investors who overreact to news (representativeness) but are slow to update long-term beliefs (conservatism). This creates both short-term momentum (overreaction to recent news) and long-term reversal (eventual correction of overreaction).

### 7.3 Daniel–Hirshleifer–Subrahmanyam (1998) Model

The DHS model (1998, *JF*) combines overconfidence and biased self-attribution to explain the size, value, and momentum anomalies. Overconfident investors overestimate the precision of private signals, leading to overpricing of assets with high arbitrage costs and underpricing of assets with low arbitrage costs. The model predicts that the value and size premia are compensation for the higher arbitrage costs of value and small-cap stocks.

## 8. Empirical Evidence

- **Overconfidence and trading** (Odean 1998; Barber & Odean 2000): individual investors trade excessively and underperform; overconfidence is the leading explanation.
- **Disposition effect** (Odean 1998; Frazzini 2006): robust across markets and investor types; the effect is stronger for retail than institutional investors.
- **Sentiment and returns** (Baker & Wurgler 2006; Baker, Wurgler & Yuan 2012): high sentiment predicts low subsequent returns, especially for hard-to-value stocks; the effect is stronger in small markets and for retail investors.
- **Momentum and overreaction** (De Bondt & Thaler 1985; Jegadeesh & Titman 1993; Asness, Moskowitz & Pedersen 2013): momentum is robust across markets, asset classes, and time periods; it is harder to explain as a risk premium than as behavioral mispricing.
- **Limits to arbitrage** (Shleifer & Vishny 1997; Pontiff 1996): anomalies are stronger in stocks with high arbitrage costs (small, illiquid, high volatility); this is direct evidence for the limits-to-arbitrage mechanism.

## 9. Criticisms and Limitations

1. **Joint hypothesis problem:** behavioral explanations are also joint hypotheses — they require both a model of investor behavior and a model of limits to arbitrage. A finding that a strategy earns excess returns could reflect mispricing or a missing risk factor.
2. **Rational explanations:** many anomalies can be explained by rational models with time-varying risk premia (e.g., the ICAPM, consumption-based models, or rare disasters). The behavioral and rational explanations are not mutually exclusive.
3. **Data mining:** the anomalies literature has been criticized for data mining — with hundreds of tested strategies, some will appear significant by chance. Harvey, Liu & Zhu (2016) argue for higher significance thresholds.
4. **The "limits to arbitrage" problem:** if limits to arbitrage are severe enough to explain anomalies, they should also prevent arbitrageurs from exploiting them — a paradox. The resolution is that limits to arbitrage are time-varying and state-dependent, so anomalies persist in some states but not others.
5. **Heterogeneous beliefs:** most behavioral models assume homogeneous behavioral biases; in reality, investors are heterogeneous, and the aggregate effect depends on the distribution of biases and wealth.

## 10. Canonical References

- Kahneman, D., & Tversky, A. (1979), "Prospect Theory: An Analysis of Decision under Risk," *Econometrica* 47.
- Tversky, A., & Kahneman, D. (1992), "Advances in Prospect Theory: Cumulative Representation of Uncertainty," *JRU* 5.
- Odean, T. (1998), "Are Investors Reluctant to Realize Their Losses?" *JF* 53.
- Barber, B. M., & Odean, T. (2000), "Trading Is Hazardous to Your Wealth," *JF* 55.
- Shefrin, H., & Statman, M. (1985), "The Disposition to Sell Winners Too Early and Ride Losers Too Long," *JF* 40.
- De Long, J. B., Shleifer, A., Summers, L. H., & Waldmann, R. J. (1990a), "Noise Trader Risk in Financial Markets," *JPE* 98.
- De Long, J. B., Shleifer, A., Summers, L. H., & Waldmann, R. J. (1990b), "Positive Feedback Investment Strategies and Destabilizing Rational Speculation," *JF* 45.
- Shleifer, A., & Vishny, R. W. (1997), "The Limits of Arbitrage," *JF* 52.
- Baker, M., & Wurgler, J. (2006), "Investor Sentiment and the Cross-Section of Stock Returns," *JF* 61.
- Daniel, K., Hirshleifer, D., & Subrahmanyam, A. (1998), "Investor Psychology and Security Market Under- and Overreactions," *JF* 53.
- Hong, H., & Stein, J. C. (1999), "A Unified Theory of Underreaction, Momentum Trading, and Overreaction in Asset Markets," *JF* 54.
- Barberis, N., Shleifer, A., & Vishny, R. (1998), "A Model of Investor Sentiment," *JFE* 49.

## 11. Quantitative Behavioral Models in Detail

### 11.1 The Barberis–Shleifer–Vishny (BSV 1998) Model

BSV model investors who form beliefs by a weighted average of the "true" model and a biased model. Agents observe earnings and cash-flow news; they update beliefs using Bayes' rule but with a bias toward the recent past (representativeness). This produces:

- **Overreaction to news:** earnings surprises cause prices to overshoot, then revert — short-term momentum followed by reversal.
- **Underreaction to long-run signals:** value signals (low price-to-book) are underweighted because agents anchor on recent performance.
- **The value and momentum premia:** the model generates both premia as mispricing, not risk compensation.

### 11.2 The Daniel–Hirshleifer–Subrahmanyam (DHS 1998) Model

DHS model overconfidence and self-attribution:

- **Overconfidence:** investors overestimate the precision of private signals; they trade too aggressively on private information.
- **Self-attribution:** investors attribute successes to skill and failures to luck; winners become more confident, losers do not sufficiently revise beliefs.
- **The size and value premia:** overconfident investors overprice "glamour" stocks (large, growth) and underprice "value" stocks (small, value) because glamour stocks have more private information (analyst coverage, media attention) that overconfident investors overreact to.

### 11.3 The Hong–Stein (1999) Model of Momentum

Hong and Stein (1999, *JF* 54) model two types of investors:

- **Newswatchers:** observe private information about fundamentals; trade gradually to avoid revealing their information (underreaction).
- **Momentum traders:** observe past prices but not fundamentals; chase trends (overreaction).

The model generates a three-stage pattern: (1) news arrives and newswatchers trade gradually — underreaction; (2) momentum traders observe the price trend and join — momentum; (3) the trend exhausts and prices revert — long-term reversal. The model predicts that momentum is stronger when public information is scarce and weaker when it is abundant.

### 11.4 The Disposition Effect in Detail

Odean (1998, *JF* 53) documents the disposition effect using brokerage data: investors sell winners at a rate ~50% higher than losers, and the effect is stronger for retail than institutional investors. The effect is consistent with prospect theory's value function: the reference point is the purchase price, and the concavity/convexity of the value function makes investors risk-averse about realizing gains (selling a winner "locks in" the gain) but risk-seeking about realizing losses (selling a loser "locks in" the loss).

Grinblatt & Han (2005, *JF* 60) show that the disposition effect predicts the cross-section of returns: stocks with high disposition-effect propensity (high turnover, high retail ownership) earn lower returns because disposition-effect sellers keep pushing prices up by holding winners too long.

### 11.5 Sentiment and the Baker–Wurgler Index

Baker & Wurgler (2006, *JF* 61) construct a sentiment index from:

- **Closed-end fund discount:** high discount = low sentiment.
- **IPO volume:** high volume = high sentiment.
- **Equity share in new issues:** high share = high sentiment.
- **Dividend premium:** high premium = low sentiment.

The index is countercyclical: it is high in booms and low in busts. High sentiment predicts low subsequent returns, especially for hard-to-value stocks (small, growth, volatile, unprofitable). Baker, Wurgler & Yuan (2012) show that the sentiment effect is stronger in countries with weaker investor protection and in stocks with higher arbitrage costs — direct evidence for the limits-to-arbitrage mechanism.

### 11.6 The Limits-to-Arbitrage Connection

Shleifer & Vishny (1997, *JF* 52) argue that arbitrage is limited by (i) noise trader risk, (ii) short-sale constraints, (iii) agency problems, and (iv) funding constraints. These limits allow mispricing to persist even when it is known to be wrong. Pontiff (1996, *QJE* 111) provides direct evidence: anomalies are stronger in stocks with high arbitrage costs (small, illiquid, high volatility).

### 11.7 The Criticisms in Detail

1. **Joint hypothesis problem:** behavioral explanations are also joint hypotheses — they require both a model of investor behavior and a model of limits to arbitrage. A finding that a strategy earns excess returns could reflect mispricing or a missing risk factor.
2. **Rational explanations:** many anomalies can be explained by rational models with time-varying risk premia (e.g., the ICAPM, consumption-based models, or rare disasters). The behavioral and rational explanations are not mutually exclusive.
3. **Data mining:** the anomalies literature has been criticized for data mining — with hundreds of tested strategies, some will appear significant by chance. Harvey, Liu & Zhu (2016) argue for higher significance thresholds.
4. **The "limits to arbitrage" problem:** if limits to arbitrage are severe enough to explain anomalies, they should also prevent arbitrageurs from exploiting them — a paradox. The resolution is that limits to arbitrage are time-varying and state-dependent, so anomalies persist in some states but not others.
5. **Heterogeneous beliefs:** most behavioral models assume homogeneous behavioral biases; in reality, investors are heterogeneous, and the aggregate effect depends on the distribution of biases and wealth.
