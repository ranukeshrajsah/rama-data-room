---
title: "Market Efficiency: The Efficient Market Hypothesis, Its Tests, and Its Anomalies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/06_MARKET_EFFICIENCY.md
document_type: document
last_reviewed: 2026-11-30
---
# Market Efficiency: The Efficient Market Hypothesis, Its Tests, and Its Anomalies

## 1. The Efficient Market Hypothesis in Three Forms

Fama (1970, *JF* 25) formalized the efficient market hypothesis (EMH) as the joint hypothesis that (i) prices fully reflect available information and (ii) price changes are unpredictable. The hypothesis comes in three testable forms, distinguished by the information set $\Phi_t$:

- **Weak form:** $\Phi_t$ = all past prices and returns (historical price information). Implication: no trading rule based on past prices can earn excess returns.
- **Semi-strong form:** $\Phi_t$ = all publicly available information (prices, fundamentals, news). Implication: no public-information-based strategy beats the market.
- **Strong form:** $\Phi_t$ = all information, including private/insider information. Implication: even insiders cannot earn excess returns (empirically rejected — insider trading is profitable).

In each form, the testable implication is that returns satisfy a martingale (or, allowing a constant risk premium, a submartingale) with respect to the information set:

$$E[R_{t+1} \mid \Phi_t] = R_f + \text{constant risk premium}, \qquad \text{i.e., } E[R_{t+1} \mid \Phi_t] \text{ is constant in } \Phi_t.$$

Equivalently, price changes are a martingale difference sequence: $E[P_{t+1} - P_t \mid \Phi_t] = \text{const}$, so $P_t$ is a martingale up to drift.

## 2. Theoretical Foundations: Why Markets Might Be Efficient

### 2.1 The Arrow–Debreu Connection

In a complete Arrow–Debreu market (see 03_GENERAL_EQUILIBRIUM.md), equilibrium prices are functions of the state-price vector, which aggregates all information. If markets are complete and agents are rational with homogeneous information, prices reflect all information by construction — efficiency is an equilibrium property, not a behavioral assumption.

### 2.2 Grossman–Stiglitz and the Information Paradox

Grossman and Stiglitz (1980, *AER* 70) showed that a *fully* efficient market cannot exist: if prices reflected all information perfectly, no one would have an incentive to acquire information (prices would already tell them everything), so information would not be produced, so prices could not reflect it. The equilibrium is one of *partial* efficiency — prices reflect information up to the point where the marginal cost of acquiring information equals its marginal benefit. This is the foundational result of information economics (see 08_INFORMATION_ECONOMICS.md) and it implies that the EMH can only hold approximately.

### 2.3 The Joint Hypothesis Problem

Fama (1970) and later Roll (1977) emphasized that tests of market efficiency are always tests of a *joint hypothesis*: a model of expected returns (CAPM, factor model) plus the hypothesis that prices reflect information. A rejection could mean either inefficiency or a wrong expected-return model — the two cannot be separated. This is why the "anomalies" literature (see §4) is so contentious: a finding that a strategy earns excess returns could reflect mispricing, a missing risk factor, or data mining.

## 3. Empirical Tests of Efficiency

### 3.1 Weak-Form Tests

- **Runs tests** (Cowles & Jones 1937; Working 1934): early tests of serial independence in price changes. Found more runs than random, suggesting some negative autocorrelation (bid-ask bounce).
- **Autocorrelation tests** (Fama 1965; Lo & MacKinlay 1988): regressions of returns on lagged returns. Fama (1965) found slight negative autocorrelation at short lags (consistent with bid-ask bounce) and slight positive autocorrelation at longer lags. Lo & MacKinlay's variance-ratio tests found statistically significant but economically small deviations from a random walk.
- **Filter rules** (Fama & Blume 1966): tested whether buying after price rises of $x$ and selling after falls of $y$ beats buy-and-hold. Found filter rules do not beat the market after transaction costs.
- **Technical analysis** (Brock, Lakonishok & LeBaron 1992; Lo, Mamaysky & Wang 2000): more sophisticated technical rules show some in-sample predictive power but largely vanish out-of-sample or after costs.

### 3.2 Semi-Strong-Form Tests

- **Event studies** (Fama, Fisher, Jensen & Roll 1969): the canonical methodology. Abnormal returns around earnings announcements, dividends, splits, and mergers are measured relative to a benchmark model. Found that prices adjust rapidly — most of the information is incorporated within minutes to days — but there is some **post-earnings-announcement drift (PEAD)**, a violation of semi-strong efficiency that persists for weeks.
- **Fundamental analysis** (Fama & French 1992): portfolios sorted on book-to-market, size, and earnings yield earn different average returns — consistent with either risk differences or mispricing.
- **News and prices** (Cutler, Poterba & Summers 1989): large stock market moves are often not accompanied by identifiable news — the "excess volatility" puzzle suggests prices move more than fundamentals justify, consistent with either rational bubbles or noise trading (see 14_NOISE_TRADER_MODELS.md).

### 3.3 Strong-Form Tests

- **Insider trading** (Lakonishok & Lee 2001; Cohen, Malloy & Pomorski 2012): insiders earn significant abnormal returns, especially in small firms. This is a direct rejection of strong-form efficiency and is the basis for insider-trading regulation.
- **Mutual fund performance** (Jensen 1968; Fama & French 2010): most active managers underperform after fees, consistent with efficiency; a small fraction persistently outperform, suggesting either skill or luck.

## 4. Anomalies: Violations of the EMH

The anomalies literature documents patterns that are hard to reconcile with full efficiency:

1. **Size effect** (Banz 1981): small-cap stocks earn higher average returns than large-cap stocks, even after adjusting for beta. Fama & French (1993) interpret this as a risk premium (size is a priced factor) or as a mispricing.
2. **Value effect** (Rosenberg, Reid & Lanstein 1985; Fama & French 1992): high book-to-market (value) stocks earn higher returns than low book-to-market (growth) stocks. The value premium is one of the most robust anomalies.
3. **Momentum** (Jegadeesh & Titman 1993): stocks that have outperformed over the past 3–12 months continue to outperform over the next 3–12 months. Momentum is inconsistent with weak-form efficiency (it is a price-based predictor) and is difficult to explain as a risk premium.
4. **Post-earnings-announcement drift (PEAD)** (Bernard & Thomas 1989): stocks with earnings surprises continue to drift in the direction of the surprise for 60+ days. This is a semi-strong-form violation — the information is public but prices adjust slowly.
5. **Long-term reversals** (De Bondt & Thaler 1985): extreme past losers outperform extreme past winners over 3–5 years. This is a long-horizon momentum reversal.
6. **Calendar effects** (Keim 1983; Lakonishok & Smidt 1988): January effect (small caps outperform in January), day-of-week effects, turn-of-month effects. Most are small and may be data-mining artifacts.
7. **Overreaction and underreaction** (De Bondt & Thaler 1985; Bernard & Thomas 1989): prices overreact to short-term news and underreact to long-term news — the basis of behavioral explanations (see 06_BEHAVIORAL_FINANCE.md).

## 5. Behavioral Explanations for Anomalies

Behavioral finance (file 06_BEHAVIORAL_FINANCE.md) explains anomalies as the joint product of investor irrationality and limits to arbitrage (file 07_LIMITS_TO_ARBITRAGE.md):

- **Overconfidence and overreaction:** investors overreact to short-term news, creating momentum and short-term reversals.
- **Underreaction to fundamentals:** investors are slow to update beliefs about long-term value, creating value and PEAD effects.
- **Representativeness:** investors extrapolate recent performance, creating momentum and long-term reversals.
- **Limits to arbitrage:** even if prices are wrong, arbitrageurs cannot fully correct them due to noise trader risk, short-sale constraints, and funding constraints — so anomalies persist.

## 6. The Current State of the Debate

The EMH is neither fully accepted nor fully rejected. The modern consensus is:

- **Markets are approximately efficient** for most purposes — most anomalies are small, decay after publication, and are hard to exploit net of costs.
- **But markets are not perfectly efficient** — some anomalies (momentum, PEAD, value) are robust across markets and time periods, and the joint hypothesis problem means we cannot cleanly separate mispricing from risk.
- **The anomalies are likely a mix** of risk premia (for which we lack a complete model) and behavioral mispricing (for which we lack a complete theory of limits to arbitrage).
- **The Grossman–Stiglitz paradox** implies that some inefficiency is necessary for the market to function — the question is how much.

## 7. Canonical References

- Fama, E. F. (1970), "Efficient Capital Markets: A Review of Theory and Empirical Work," *JF* 25.
- Fama, E. F. (1991), "Efficient Capital Markets II," *JF* 46.
- Grossman, S. J., & Stiglitz, J. E. (1980), "On the Impossibility of Informationally Efficient Markets," *AER* 70.
- Jensen, M. C. (1968), "The Performance of Mutual Funds in the Period 1945–1964," *JF* 23.
- Lo, A. W., & MacKinlay, A. C. (1988), "Stock Market Prices Do Not Follow Random Walks," *RFS* 1.
- Jegadeesh, N., & Titman, S. (1993), "Returns to Buying Winners and Selling Losers," *JF* 48.
- Bernard, V. L., & Thomas, J. K. (1989), "Post-Earnings-Announcement Drift," *JAR*.
- De Bondt, W. F. M., & Thaler, R. (1985), "Does the Stock Market Overreact?" *JF* 40.
- Fama, E. F., & French, K. R. (1992), "The Cross-Section of Expected Stock Returns," *JF* 47.
- Cutler, D. M., Poterba, J. M., & Summers, L. H. (1989), "What Moves Stock Prices?" *JF* 55.

## 8. Advanced Topics in Market Efficiency

### 8.1 The Joint Hypothesis Problem in Detail

The joint hypothesis problem is the central methodological challenge in testing market efficiency. Every test of efficiency requires a model of expected returns — the CAPM, a factor model, or a consumption-based model. If a test rejects efficiency, it could be because (i) prices do not reflect information, or (ii) the expected-return model is wrong. The two cannot be separated.

For example, the value effect (high book-to-market stocks earn higher returns) could be (a) a risk premium (value stocks are riskier), (b) mispricing (value stocks are underpriced), or (c) a missing factor (value is a proxy for another risk). The Fama–French model interprets it as a risk factor; the behavioral view interprets it as mispricing; the consumption-based view interprets it as compensation for distress risk. All three are consistent with the data.

### 8.2 The Grossman–Stiglitz Paradox in Detail

Grossman and Stiglitz (1980) showed that a *fully* efficient market cannot exist: if prices reflected all information perfectly, no one would have an incentive to acquire information, so information would not be produced, so prices could not reflect it. The equilibrium is one of *partial* efficiency — prices reflect information up to the point where the marginal cost of information equals its marginal benefit.

The paradox has a precise mathematical formulation: let $p$ be the price and $v$ the true value. If $p = E[v \mid \Phi]$ where $\Phi$ is all information, then an investor who acquires additional information $\Delta$ has $E[v \mid \Phi, \Delta] \neq p$ only if $\Delta$ is not in $\Phi$. But if prices already reflect all information, $\Delta$ is already in $\Phi$, so the investor cannot profit. The equilibrium is one where prices reflect information up to the point where the marginal cost of information equals its marginal benefit.

### 8.3 The Role of Noise Traders

Noise traders (file 15_NOISE_TRADER_MODELS.md) provide a mechanism for persistent mispricing: they hold mistaken beliefs about future prices, and their trading creates systematic risk that arbitrageurs must bear. This limits arbitrageurs' ability to correct mispricing, so mispricing persists even when it is known to be wrong.

### 8.4 The Role of Limits to Arbitrage

Limits to arbitrage (file 13_LIMITS_TO_ARBITRAGE.md) provide another mechanism for persistent mispricing: arbitrageurs must bear noise trader risk, face short-sale constraints, and face agency problems. These frictions allow mispricing to persist even when it is known to be wrong.

### 8.5 The Role of Behavioral Finance

Behavioral finance (file 07_BEHAVIORAL_FINANCE.md) provides a third mechanism for persistent mispricing: investor irrationality creates mispricing, and limits to arbitrage prevent arbitrageurs from correcting it. The two explanations are not mutually exclusive — they are complementary: behavioral finance explains why mispricing occurs, and limits to arbitrage explain why it persists.

### 8.6 The Current State of the Debate

The EMH is neither fully accepted nor fully rejected. The modern consensus is:

- **Markets are approximately efficient** for most purposes — most anomalies are small, decay after publication, and are hard to exploit net of costs.
- **But markets are not perfectly efficient** — some anomalies (momentum, PEAD, value) are robust across markets and time periods, and the joint hypothesis problem means we cannot cleanly separate mispricing from risk.
- **The anomalies are likely a mix** of risk premia (for which we lack a complete model) and behavioral mispricing (for which we lack a complete theory of limits to arbitrage).
- **The Grossman–Stiglitz paradox** implies that some inefficiency is necessary for the market to function — the question is how much.
