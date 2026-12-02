---
title: "28.30 Agent-Based Macro Models, Econophysics Deep Dive, and Network Contagion"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/30_AGENT_BASED_MACRO_ECONOPHYSICS_NETWORK_CONTAGION.md
document_type: document
last_reviewed: 2026-11-30
---
# 28.30 Agent-Based Macro Models, Econophysics Deep Dive, and Network Contagion

## 1. Introduction

This file extends advanced research into: (i) **agent-based macroeconomic models** — bottom-up simulation of heterogeneous agents; (ii) **econophysics** — statistical mechanics approaches to markets; and (iii) **network contagion** — systemic risk through financial networks. Canonical references: Tesfatsion & Judd (2006) *Handbook of Computational Economics*; Sornette (2003) *Why Stock Markets Crash*; Gai & Kapadia (2010) *Contagion in financial networks*.

## 2. Agent-Based Macro Models

### 2.1 Bottom-up vs. top-down

Traditional DSGE models are **top-down**: representative agent, equilibrium, rational expectations. Agent-based models (ABM) are **bottom-up**: heterogeneous agents, bounded rationality, disequilibrium dynamics.

### 2.2 Key features

- **Heterogeneous agents**: different income, wealth, preferences, expectations.
- **Bounded rationality**: adaptive learning, rule-of-thumb behavior.
- **Endogenous crises**: crises emerge from interactions, not imposed shocks.
- **Network effects**: agents interact through markets, credit networks.

### 2.3 Models

| Model | Features | Application |
|---|---|---|
| EURACE | EU macro, households, firms, banks | EU policy analysis |
| ABM macro | Heterogeneous households, firms | US macro dynamics |
| MacroABM | Learning, credit, housing | Financial crisis analysis |
| FABLE | Generative agent-based | Economic simulation |

### 2.4 Calibration and validation

ABMs face challenges:

- **Parameter proliferation**: many parameters → overfitting risk.
- **Validation**: no closed-form equilibrium to compare.
- **Computation**: simulation-heavy → expensive.

**Worked example 2.1.** ABM housing market: 10,000 households with heterogeneous income, wealth, expectations. Simulate mortgage lending, house price dynamics, default cascades. Emergent property: housing booms followed by crashes without exogenous shock — matches empirical patterns DSGE can't reproduce.

## 3. Econophysics Deep Dive

### 3.1 Statistical mechanics of markets

Econophysics applies physics methods to economic systems:

- **Power laws**: returns, trading volume, wealth distribution follow power laws (not log-normal).
- **Phase transitions**: market crashes resemble phase transitions (order → disorder).
- **Self-organized criticality**: markets self-organize to critical state → avalanches (crashes).

### 3.2 Key models

| Model | Mechanism | Prediction |
|---|---|---|
| Minority game | Agents bet against majority | Stylized facts |
| Percolation model | Contagion through network | Crash size distribution |
| Ising model | Spin systems for opinion/behavior | Phase transitions |
| Agent-based | Heterogeneous agents, local interactions | Emergent dynamics |

### 3.3 Power law evidence

- **Returns**: $P(r > x) \sim x^{-\alpha}$ with $\alpha \approx 3$ (fat tails).
- **Trading volume**: power law with $\alpha \approx 1.5$.
- **Wealth**: Pareto distribution with $\alpha \approx 1.5$–$2$.

### 3.4 Limitations

- **Lack of microfoundation**: physics analogies don't explain why agents behave this way.
- **Predictive power**: often descriptive, not predictive.
- **Policy relevance**: hard to translate to policy recommendations.

## 4. Network Contagion

### 4.1 Financial networks

Financial institutions are connected through:

- **Interbank lending**: bilateral exposures.
- **Over-the-counter derivatives**: netting sets.
- **Payment systems**: settlement networks.
- **Common assets**: fire sales of same assets.

### 4.2 Contagion mechanisms

- **Default contagion**: bank A defaults → bank B loses money → bank B defaults → cascade.
- **Fire sales**: bank A sells assets → price drops → bank B's collateral falls → bank B sells → cascade.
- **Liquidity contagion**: bank A can't roll over funding → fires sales → market illiquidity → bank B affected.

### 4.3 Gai-Kapadia model

Banks have assets (loans, securities) and liabilities (deposits, debt). Contagion if:

$$\text{loss}_i > \text{capital}_i$$

Losses propagate through interbank exposures. Simulation shows contagion risk increases with:

- **Connectivity**: more connections → more contagion paths.
- **Concentration**: few large banks → more systemic risk.
- **Leverage**: higher leverage → smaller losses trigger defaults.

**Worked example 4.1.** 100 banks, each with $10B assets, 4% capital ($400M). Bank 1 defaults → loses $400M → spreads $4M loss to each of 10 counterparties → each loses $4M → no defaults. But if losses concentrate on few banks → cascade. Network topology matters.

### 4.4 Systemic risk metrics

- **CoVaR**: VaR of system conditional on institution distress.
- **MES**: marginal expected shortfall — contribution to systemic risk.
- **SRISK**: systemic risk measure — capital shortfall in crisis.
- **DebtRank**: network-based contagion measure.

## 5. Canonical References

- Tesfatsion, L., Judd, K. (2006). *Handbook of Computational Economics*, North-Holland.
- Sornette, D. (2003). *Why Stock Markets Crash*, Princeton.
- Gai, P., Kapadia, S. (2010). *Contagion in financial networks*, Proc. R. Soc. A.
- Farmer, J., Foley, D. (2009). *The economy needs agent-based modelling*, Nature.
- Mantegna, R., Stanley, H. (2000). *An Introduction to Econophysics*, Cambridge.
- Acemoglu, D., Ozdaglar, A., Tahbaz-Salehi, A. (2015). *Systemic risk and stability in financial networks*, AER.

## 6. Exercises

1. For an ABM with 1000 agents, estimate computational cost per simulation. How many simulations needed for statistical significance?
2. Power law returns: $P(|r| > x) \sim x^{-3}$. For daily returns with $\sigma = 1\%$, estimate probability of a 10% move.
3. Gai-Kapadia: 50 banks, avg degree 5, capital 4%, asset correlation 0.2. Estimate probability of contagion cascade affecting >10 banks.
4. Design a network contagion stress test for a banking system: specify network data, shock scenarios, and contagion algorithm.
