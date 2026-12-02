---
title: Learning and Rational Expectations in Financial Markets
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/10_LEARNING_RATIONAL_EXPECTATIONS.md
document_type: document
last_reviewed: 2026-11-30
---
# Learning and Rational Expectations in Financial Markets

## 1. From Adaptive to Rational Expectations

The theory of how agents form expectations about future prices and payoffs is central to asset pricing. Adaptive expectations — the idea that agents extrapolate past trends into the future — were the default assumption in early finance (and still drive much technical analysis). Rational expectations, introduced by Muth (1961) and brought to macro-finance by Lucas (1972), holds that agents use all available information efficiently and make no systematic errors. This file covers the foundations of rational expectations, the role of learning in asset pricing, the connection to market efficiency, and the empirical evidence for and against rational expectations.

## 2. The Rational Expectations Hypothesis

### 2.1 Muth's Insight

Muth (1961, *Econometrica* 29) defined rational expectations as expectations that are *model-consistent*: agents' forecasts are identical to the predictions of the true economic model, given the information available to them. Formally, if $y_t$ is the variable being forecast and $\Omega_t$ is the information set, rational expectations require

$$E_t[y_{t+1}] = E[y_{t+1} \mid \Omega_t],$$

i.e., agents' subjective expectations equal the objective conditional expectation given the true model. This does not mean agents are always right — it means their errors are unpredictable: $y_{t+1} - E_t[y_{t+1}]$ is uncorrelated with anything in $\Omega_t$.

### 2.2 Lucas's Critique and the Policy Ineffectiveness Proposition

Lucas (1972, *JPE* 80) applied rational expectations to macroeconomics and showed that anticipated policy changes have no real effects — only unanticipated policy matters. The **policy ineffectiveness proposition** implies that systematic monetary policy cannot affect output or employment in the long run; it can only affect prices. This is the foundation of the New Classical school and has profound implications for asset pricing: if monetary policy is anticipated, it is already in prices.

### 2.3 Rational Expectations in Asset Pricing

In asset pricing, rational expectations imply that prices reflect all available information — the efficient market hypothesis (file 06_MARKET_EFFICIENCY.md). If agents have rational expectations, they cannot systematically earn excess returns by forecasting prices; any predictable pattern in returns must be compensation for risk. This is the foundation of the CAPM, factor models, and consumption-based models.

## 3. The Role of Learning

### 3.1 Learning vs. Rational Expectations

Rational expectations assume that agents know the true model of the economy. In reality, agents must *learn* the model from data. Learning models relax the rational expectations assumption and allow agents to update their beliefs over time as they observe new information.

The simplest learning model is **adaptive learning**: agents update their expectations based on past forecast errors:

$$E_t[y_{t+1}] = E_{t-1}[y_{t+1}] + \lambda (y_t - E_{t-1}[y_t]),$$

where $\lambda \in (0,1)$ is the learning rate. This is a form of exponential smoothing and is the basis of many time-series forecasting models.

### 3.2 Bayesian Learning

Bayesian learning is the rational way to update beliefs: agents start with a prior over the parameters of the model and update it as they observe new data using Bayes' rule. In asset pricing, Bayesian learning implies that agents' expectations are *model-consistent* given their information set, but the model itself is uncertain — agents must learn the parameters of the model over time.

### 3.3 The Role of Learning in Bubbles and Crashes

Learning models can generate bubbles and crashes: if agents are slow to learn that a price is too high, they may continue to buy, creating a bubble; when they finally learn the truth, the bubble bursts. This is one explanation for the dot-com bubble and the 2008 financial crisis (see file 36_CASE_STUDIES).

## 4. The Connection to Market Efficiency

### 4.1 Rational Expectations and the EMH

Rational expectations are the foundation of the efficient market hypothesis: if agents have rational expectations, prices reflect all available information, and returns are unpredictable. The EMH is a *testable implication* of rational expectations: if returns are predictable, either agents do not have rational expectations or the predictability is compensation for risk.

### 4.2 The Joint Hypothesis Problem

Tests of market efficiency are always tests of a *joint hypothesis*: a model of expected returns plus the hypothesis that prices reflect information. A rejection could mean either irrationality or a wrong expected-return model — the two cannot be separated. This is why the anomalies literature (file 06_MARKET_EFFICIENCY.md) is so contentious.

### 4.3 The Grossman–Stiglitz Paradox

Grossman and Stiglitz (1980) showed that a *fully* efficient market cannot exist: if prices reflected all information perfectly, no one would have an incentive to acquire information, so information would not be produced, so prices could not reflect it. The equilibrium is one of *partial* efficiency — prices reflect information up to the point where the marginal cost of information equals its marginal benefit. This is the foundation of information economics (file 08_INFORMATION_ECONOMICS.md).

## 5. Empirical Evidence

### 5.1 Evidence for Rational Expectations

- **Forecast efficiency:** survey forecasts of inflation, GDP, and stock returns are roughly unbiased and have forecast errors that are uncorrelated with past information — consistent with rational expectations.
- **Market efficiency:** most tests of market efficiency find that returns are largely unpredictable, consistent with rational expectations.
- **Policy ineffectiveness:** systematic monetary policy has little effect on output in the long run, consistent with the Lucas critique.

### 5.2 Evidence Against Rational Expectations

- **Excess volatility:** stock prices fluctuate more than fundamentals justify (Shiller 1981; see file 06_MARKET_EFFICIENCY.md) — inconsistent with rational expectations.
- **Predictable returns:** momentum, value, and other anomalies suggest that returns are predictable, inconsistent with strict rational expectations.
- **Survey expectations:** investors' expectations are often extrapolative and biased, inconsistent with rational expectations.
- **Bubbles and crashes:** the dot-com bubble and the 2008 financial crisis suggest that prices can deviate from fundamentals for extended periods, inconsistent with rational expectations.

### 5.3 The Role of Learning in Explaining Anomalies

Learning models can explain anomalies as the result of slow adjustment to new information: if agents are slow to learn that a stock is overvalued, they may continue to buy, creating a bubble; when they finally learn the truth, the bubble bursts. This is one explanation for momentum and long-term reversals.

## 6. Models of Learning in Asset Pricing

### 6.1 Adaptive Learning Models

Adaptive learning models assume that agents update their expectations based on past forecast errors. These models can generate bubbles and crashes: if agents are slow to learn that a price is too high, they may continue to buy, creating a bubble; when they finally learn the truth, the bubble bursts.

### 6.2 Bayesian Learning Models

Bayesian learning models assume that agents start with a prior over the parameters of the model and update it as they observe new data. These models can generate time-varying risk premia: as agents learn about the state of the economy, their expectations change, which changes the SDF and the risk premia.

### 6.3 The Role of Learning in the Consumption-Based Model

In the consumption-based model (file 04_CONSUMPTION_BASED_ASSET_PRICING.md), agents must learn the parameters of the consumption process. If consumption growth is persistent (as in the long-run risks model), agents must learn the persistence parameter over time; this learning can generate time-varying risk premia and return predictability.

## 7. Policy Implications

- **Transparency:** increasing transparency can improve the efficiency of learning by providing agents with better information.
- **Stability:** reducing volatility can reduce the cost of learning by making the economic environment more predictable.
- **Regulation:** regulation can reduce the cost of learning by standardizing information and reducing information asymmetry.

## 8. Canonical References

- Muth, J. F. (1961), "Rational Expectations and the Theory of Price Movements," *Econometrica* 29.
- Lucas, R. E. (1972), "Expectations and the Neutrality of Money," *JPE* 80.
- Lucas, R. E., & Sargent, T. J. (eds.) (1981), *Rational Expectations and Econometric Practice*, University of Minnesota Press.
- Grossman, S. J., & Stiglitz, J. E. (1980), "On the Impossibility of Informationally Efficient Markets," *AER* 70.
- Shiller, R. J. (1981), "Do Stock Prices Move Too Much to Be Justified by Subsequent Changes in Dividends?" *AER* 71.
- Fama, E. F. (1970), "Efficient Capital Markets: A Review of Theory and Empirical Work," *JF* 25.
- Cutler, D. M., Poterba, J. M., & Summers, L. H. (1989), "What Moves Stock Prices?" *JF* 55.

## 9. Deeper Analysis of Learning and Rational Expectations

### 9.1 The Rational Expectations Hypothesis in Detail

Muth (1961, *Econometrica* 29) defined rational expectations as expectations that are *model-consistent*: agents' forecasts are identical to the predictions of the true economic model, given the information available to them. Formally, if $y_t$ is the variable being forecast and $\Omega_t$ is the information set, rational expectations require

$$E_t[y_{t+1}] = E[y_{t+1} \mid \Omega_t],$$

i.e., agents' subjective expectations equal the objective conditional expectation given the true model. This does not mean agents are always right — it means their errors are unpredictable: $y_{t+1} - E_t[y_{t+1}]$ is uncorrelated with anything in $\Omega_t$.

### 9.2 Lucas's Critique and the Policy Ineffectiveness Proposition

Lucas (1972, *JPE* 80) applied rational expectations to macroeconomics and showed that anticipated policy changes have no real effects — only unanticipated policy matters. The **policy ineffectiveness proposition** implies that systematic monetary policy cannot affect output or employment in the long run; it can only affect prices. This is the foundation of the New Classical school and has profound implications for asset pricing: if monetary policy is anticipated, it is already in prices.

### 9.3 Rational Expectations in Asset Pricing

In asset pricing, rational expectations imply that prices reflect all available information — the efficient market hypothesis (file 06_MARKET_EFFICIENCY.md). If agents have rational expectations, they cannot systematically earn excess returns by forecasting prices; any predictable pattern in returns must be compensation for risk. This is the foundation of the CAPM, factor models, and consumption-based models.

### 9.4 The Role of Learning

Rational expectations assume that agents know the true model of the economy. In reality, agents must *learn* the model from data. Learning models relax the rational expectations assumption and allow agents to update their beliefs over time as they observe new information.

The simplest learning model is **adaptive learning**: agents update their expectations based on past forecast errors:

$$E_t[y_{t+1}] = E_{t-1}[y_{t+1}] + \lambda (y_t - E_{t-1}[y_t]),$$

where $\lambda \in (0,1)$ is the learning rate. This is a form of exponential smoothing and is the basis of many time-series forecasting models.

Bayesian learning is the rational way to update beliefs: agents start with a prior over the parameters of the model and update it as they observe new data using Bayes' rule. In asset pricing, Bayesian learning implies that agents' expectations are *model-consistent* given their information set, but the model itself is uncertain — agents must learn the parameters of the model over time.

### 9.5 The Role of Learning in Bubbles and Crashes

Learning models can generate bubbles and crashes: if agents are slow to learn that a price is too high, they may continue to buy, creating a bubble; when they finally learn the truth, the bubble bursts. This is one explanation for the dot-com bubble and the 2008 financial crisis (see file 36_CASE_STUDIES).

### 9.6 The Connection to Market Efficiency

Rational expectations are the foundation of the efficient market hypothesis: if agents have rational expectations, prices reflect all available information, and returns are unpredictable. The EMH is a *testable implication* of rational expectations: if returns are predictable, either agents do not have rational expectations or the predictability is compensation for risk.

The joint hypothesis problem (file 06_MARKET_EFFICIENCY.md) means that tests of market efficiency are always tests of a *joint hypothesis*: a model of expected returns plus the hypothesis that prices reflect information. A rejection could mean either irrationality or a wrong expected-return model — the two cannot be separated.

The Grossman–Stiglitz paradox (file 08_INFORMATION_ECONOMICS.md) shows that a *fully* efficient market cannot exist: if prices reflected all information perfectly, no one would have an incentive to acquire information, so information would not be produced, so prices could not reflect it. The equilibrium is one of *partial* efficiency — prices reflect information up to the point where the marginal cost of information equals its marginal benefit.

### 9.7 Empirical Evidence

- **Forecast efficiency:** survey forecasts of inflation, GDP, and stock returns are roughly unbiased and have forecast errors that are uncorrelated with past information — consistent with rational expectations.
- **Market efficiency:** most tests of market efficiency find that returns are largely unpredictable, consistent with rational expectations.
- **Policy ineffectiveness:** systematic monetary policy has little effect on output in the long run, consistent with the Lucas critique.
- **Excess volatility:** stock prices fluctuate more than fundamentals justify (Shiller 1981) — inconsistent with rational expectations.
- **Predictable returns:** momentum, value, and other anomalies suggest that returns are predictable, inconsistent with strict rational expectations.
- **Survey expectations:** investors' expectations are often extrapolative and biased, inconsistent with rational expectations.
- **Bubbles and crashes:** the dot-com bubble and the 2008 financial crisis suggest that prices can deviate from fundamentals for extended periods, inconsistent with rational expectations.

### 9.8 Models of Learning in Asset Pricing

- **Adaptive learning models:** assume that agents update their expectations based on past forecast errors. These models can generate bubbles and crashes: if agents are slow to learn that a price is too high, they may continue to buy, creating a bubble; when they finally learn the truth, the bubble bursts.
- **Bayesian learning models:** assume that agents start with a prior over the parameters of the model and update it as they observe new data. These models can generate time-varying risk premia: as agents learn about the state of the economy, their expectations change, which changes the SDF and the risk premia.
- **The role of learning in the consumption-based model:** in the consumption-based model (file 04_CONSUMPTION_BASED_ASSET_PRICING.md), agents must learn the parameters of the consumption process. If consumption growth is persistent (as in the long-run risks model), agents must learn the persistence parameter over time; this learning can generate time-varying risk premia and return predictability.
