---
title: "08 — Agent-Based Models of Financial Markets"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/08_agent_based_market_simulation.md
document_type: document
last_reviewed: 2026-11-30
---
# 08 — Agent-Based Models of Financial Markets

## 8.1 What Are Agent-Based Models?

**Agent-based models (ABMs)** simulate a market as a collection of heterogeneous, boundedly rational agents who interact according to simple rules. Unlike equilibrium models, ABMs do not assume market clearing or rational expectations — they let prices emerge from the interaction of agents.

The key features:

- **Heterogeneity:** agents differ in wealth, risk aversion, strategy, information, and sophistication.
- **Bounded rationality:** agents use simple heuristics (trend-following, mean-reversion, imitation) rather than optimal dynamic programming.
- **Local interaction:** agents observe and react to local information (prices, neighbors' behavior) rather than global equilibrium.
- **Emergence:** aggregate phenomena (bubbles, crashes, stylized facts) emerge from micro-level interactions.

## 8.2 Why ABMs for Finance?

1. **Out-of-equilibrium dynamics:** ABMs capture the disequilibrium dynamics that equilibrium models miss — herding, bubbles, crashes, and contagion.
2. **Heterogeneity:** agents have different beliefs, constraints, and objectives — crucial for understanding market microstructure and systemic risk.
3. **Policy analysis:** ABMs can simulate the effects of regulation, taxes, and interventions without assuming equilibrium responses.
4. **Stylized facts:** ABMs can reproduce the stylized facts of financial markets — fat tails, volatility clustering, leverage effect, and long memory — that equilibrium models struggle with.

## 8.3 Canonical ABMs

### 8.3.1 The Santa Fe Artificial Stock Market (ASM)

The **Santa Fe ASM** (Arthur et al. 1997) is the most famous financial ABM. It features:

- **Agents:** heterogeneous investors with different forecasting strategies (technical, fundamental, chartist).
- **Strategy selection:** agents switch between strategies based on past performance (evolutionary learning).
- **Market clearing:** a specialist market maker sets prices based on order flow.
- **Emergent phenomena:** bubbles, crashes, and excess volatility emerge endogenously.

The ASM reproduces **excess volatility** (prices are more volatile than fundamentals) and **bubbles** (sustained deviations from fundamentals) without assuming irrationality — agents are rational but boundedly so.

### 8.3.2 The Lux–Marchesi Model

The **Lux–Marchesi model** (Lux & Marchesi 1999) models herding and switching between fundamentalist and chartist strategies:

- **Fundamentalists:** buy when price is below fundamental value, sell when above.
- **Chartists:** follow trends — buy when price is rising, sell when falling.
- **Switching:** agents switch between strategies based on relative profitability.

The model generates **fat tails** and **volatility clustering** — the two most robust stylized facts of financial markets.

### 8.3.3 The Brock–Hommes Model

The **Brock–Hommes model** (Brock & Hommes 1998) is a simple ABM with two agent types:

- **Fundamentalists:** believe prices revert to fundamentals.
- **Chartists:** believe prices follow trends.

Agents switch between strategies based on past performance. The model generates **bubbles and crashes** — when chartists dominate, prices deviate from fundamentals; when fundamentalists dominate, prices revert.

### 8.3.4 The Iori–Farmer–Caldarelli–Taylor Model

This model (Iori et al. 2006) focuses on **interbank lending** and **systemic risk**. Banks lend to each other based on balance sheet constraints; contagion spreads through the interbank network. The model generates **banking crises** and **contagion** — the key features of the 2008 crisis.

## 8.4 Calibration and Validation

### 8.4.1 The calibration problem

ABMs have many parameters — agent strategies, switching rules, market microstructure. Calibrating them to match data is challenging:

- **Method of simulated moments (MSM):** choose parameters to match a set of moments (e.g., volatility, autocorrelation, tail index).
- **Indirect inference:** estimate a simpler model, then choose ABM parameters to match the simpler model's predictions.
- **Approximate Bayesian computation (ABC):** simulate the ABM, compare to data, accept parameters that produce similar outputs.

### 8.4.2 Validation

ABMs are validated by their ability to reproduce **stylized facts**:

- **Fat tails:** return distributions have kurtosis > 3.
- **Volatility clustering:** squared returns are autocorrelated.
- **Leverage effect:** negative correlation between returns and volatility.
- **Long memory:** volatility has long-range dependence.
- **Volume-volatility relation:** high volume associated with high volatility.

**Criticism:** ABMs can be over-parameterized — many parameter sets can fit the same data. The **identification problem** is severe.

## 8.5 ABMs for Policy Analysis

### 8.5.1 Transaction taxes

**Transaction taxes** (e.g., Tobin tax, financial transaction tax) are proposed to reduce volatility and raise revenue. ABMs can simulate their effects:

- **Lux–Marchesi model:** a transaction tax reduces trading volume and volatility but may also reduce liquidity and increase bid-ask spreads.
- **Santa Fe ASM:** a transaction tax can reduce bubbles but may also reduce market efficiency.

### 8.5.2 Circuit breakers and trading halts

**Circuit breakers** halt trading when prices move too fast. ABMs can simulate their effects:

- **Lux–Marchesi model:** circuit breakers can prevent crashes but may also trap liquidity and increase volatility when trading resumes.
- **Santa Fe ASM:** circuit breakers can reduce excess volatility but may also reduce price discovery.

### 8.5.3 Macroprudential policy

ABMs can simulate the effects of **macroprudential tools** — capital requirements, LTV limits, and stress tests — on systemic risk and financial stability.

## 8.6 Limitations and Criticisms

1. **Over-parameterization:** many parameters, many degrees of freedom — risk of overfitting.
2. **Identification:** hard to identify which parameters are important; many parameter sets fit the same data.
3. **Computational cost:** ABMs are expensive to simulate; calibration is slow.
4. **Lack of equilibrium foundation:** ABMs do not assume equilibrium — critics argue this makes them less theoretically grounded.
5. **Validation:** hard to validate ABMs against data; stylized facts are necessary but not sufficient.

## 8.7 References

- Arthur, W. B. et al. (1997), "Asset Pricing under Endogenous Expectations in an Artificial Stock Market," in *The Economy as an Evolving Complex System II*, Addison-Wesley.
- Lux, T. and Marchesi, M. (1999), "Scaling and Criticality in a Stochastic Multi-Agent Model of a Financial Market," *Nature* 397.
- Brock, W. A. and Hommes, C. H. (1998), "Heterogeneous Beliefs and Routes to Chaos in a Simple Asset Pricing Model," *JEDC* 22(8–9).
- Iori, G., Farmer, J. D., Caldarelli, G., and Taylor, P. (2006), "A Close-Coupled Model of the Interbank Market," *Quantitative Finance* 6(5).
- Tesfatsion, L. (2006), "Agent-Based Computational Economics: A Constructive Approach to Economic Theory," in *Handbook of Computational Economics* 2.
- Farmer, J. D. and Foley, D. (2009), "The Economy Needs Agent-Based Modelling," *Nature* 460.
