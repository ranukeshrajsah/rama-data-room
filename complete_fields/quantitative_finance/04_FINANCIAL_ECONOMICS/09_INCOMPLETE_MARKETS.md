---
title: "Incomplete Markets: Missing Contingent Claims and Their Consequences"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/09_INCOMPLETE_MARKETS.md
document_type: document
last_reviewed: 2026-11-30
---
# Incomplete Markets: Missing Contingent Claims and Their Consequences

## 1. Why Markets Are Incomplete

The Arrow–Debreu model (file 03_GENERAL_EQUILIBRIUM.md) assumes a complete set of contingent claims — every possible state-of-the-world payoff can be traded. In reality, markets are incomplete: the number of traded securities is finite, some states are uninsurable, and transaction costs prevent full risk-sharing. Incomplete markets are the foundation of much of modern finance: they explain why insurance exists, why banks exist, why risk premia are not fully diversified, and why the second welfare theorem fails. This file covers the theory of incomplete markets, the failure of Pareto optimality, the role of market incompleteness in asset pricing, and the empirical evidence for incomplete risk-sharing.

## 2. The Formal Framework

### 2.1 Complete vs. Incomplete Markets

In a complete market, for every state $s \in S$ there exists a traded security (Arrow security) that pays $1 in state $s$ and $0 otherwise. With $S$ states and $S$ linearly independent securities, any state-contingent payoff can be replicated. In an incomplete market, the number of linearly independent securities is less than the number of states, so some state-contingent payoffs cannot be replicated.

### 2.2 The State-Price Approach

In a complete market, equilibrium state prices $p_s$ are unique and every asset is priced by $V = \sum_s p_s d_s$. In an incomplete market, state prices are **set-valued** — there is a range of possible state-price vectors consistent with no arbitrage. The set of state prices is the convex hull of the "state-price densities" (SPDs) that price all traded assets correctly.

The **no-arbitrage condition** in incomplete markets is weaker than in complete markets: there exists a strictly positive state-price vector, but it is not unique. This means that some assets may have a range of no-arbitrage prices, and the equilibrium price depends on the agents' preferences and endowments — not just on the payoffs.

### 2.3 The Second Welfare Theorem Fails

In complete markets, the second welfare theorem says that any Pareto-optimal allocation can be decentralized as a competitive equilibrium with suitable transfers. In incomplete markets, this theorem fails: there may be Pareto-improving trades that cannot be executed because the necessary contingent claims are not traded. The equilibrium allocation is generally **not** Pareto optimal — there is a "wedge" between private and social risk-sharing.

## 3. Consequences of Incomplete Markets

### 3.1 Risk Premia Are Not Fully Diversified

In a complete market, all agents hold the same "market portfolio" (the tangency portfolio) and risk premia are determined solely by covariance with the market. In an incomplete market, agents hold different portfolios because they cannot fully hedge all risks. This means that risk premia depend on the agents' endowments and preferences, not just on the assets' payoffs — the CAPM fails in incomplete markets.

### 3.2 Insurance and Risk-Sharing

Incomplete markets are the reason insurance exists: agents cannot fully insure themselves against all risks, so they buy insurance contracts that partially transfer risk. The price of insurance reflects the market's aggregate risk-bearing capacity, not just the expected loss.

### 3.3 The Role of Financial Intermediaries

Banks, insurers, and other intermediaries exist because markets are incomplete: they provide risk-sharing services that individual agents cannot provide for themselves. A bank, for example, can pool deposits and make loans to diversify credit risk; an insurer can pool premiums and pay claims to diversify insurance risk.

### 3.4 The Limits of Arbitrage

In incomplete markets, arbitrage is limited by the inability to trade all contingent claims. Even if a mispricing is known, it may not be exploitable if the necessary hedging instruments are not available. This is one reason why anomalies persist (see 07_LIMITS_TO_ARBITRAGE.md).

## 4. Empirical Evidence for Incomplete Risk-Sharing

### 4.1 The Equity Premium Puzzle

The equity premium puzzle (Mehra & Prescott 1985; see 04_CONSUMPTION_BASED_ASSET_PRICING.md) is evidence for incomplete markets: the high equity premium is inconsistent with complete markets and low risk aversion. The resolution is that markets are incomplete — agents cannot fully hedge consumption risk, so they demand a high premium for bearing equity risk.

### 4.2 The Risk-Free Rate Puzzle

The risk-free rate puzzle (Weil 1989) is also evidence for incomplete markets: the low risk-free rate is inconsistent with complete markets and high risk aversion. The resolution is that agents hold precautionary savings because they cannot fully insure against future income shocks.

### 4.3 Cross-Country Risk-Sharing

If markets were complete, consumption would be perfectly correlated across countries (agents would fully insure against country-specific shocks). In reality, consumption is much less correlated across countries than output — evidence that international risk-sharing is incomplete (Obstfeld & Taylor 2003). This is one reason why international portfolios can earn higher returns than domestic portfolios: they provide access to risks that are not fully diversified domestically.

### 4.4 The Home Bias Puzzle

Investors hold disproportionately large portfolios of domestic stocks, even though international diversification would reduce risk. This is evidence that markets are incomplete: investors cannot fully diversify international risk because of transaction costs, information asymmetry, and institutional constraints (French & Poterba 1991).

## 5. Models of Incomplete Markets

### 5.1 The Lucas Tree with Incomplete Markets

In the Lucas (1978) endowment economy, the representative agent holds the "tree" (the aggregate consumption stream) and cannot trade against it. This is a special case of incomplete markets: there is only one asset (the tree), so agents cannot fully insure against consumption shocks. The equity premium puzzle arises because the tree is the only asset — agents cannot diversify away the risk of low consumption growth.

### 5.2 The Cox–Ingersoll–Ross (1985) Model

Cox, Ingersoll & Ross (1985, *Econometrica* 53) extend the Lucas tree to multiple agents with different endowments and risk preferences. In their model, markets are incomplete because agents cannot trade all contingent claims — they can only trade a subset of assets. The equilibrium risk premia depend on the agents' endowments and preferences, not just on the assets' payoffs.

### 5.3 The Constantinides (1990) Model

Constantinides (1990, *JF*) models agents with external habits and incomplete markets. The habit stock is a state variable that affects the agents' marginal utility, and the inability to trade against habit shocks creates a time-varying risk premium. This is one way to generate the equity premium with moderate risk aversion.

## 6. The Role of Incomplete Markets in Asset Pricing

### 6.1 The SDF in Incomplete Markets

In a complete market, the SDF is unique — it is the marginal rate of substitution between consumption today and consumption in each future state. In an incomplete market, the SDF is **set-valued** — there is a range of SDFs that price all traded assets correctly. The equilibrium SDF depends on the agents' preferences and endowments, not just on the assets' payoffs.

### 6.2 The Limits of the Consumption-Based Approach

The consumption-based approach (file 04_CONSUMPTION_BASED_ASSET_PRICING.md) assumes that the SDF is the marginal rate of substitution between consumption today and consumption in each future state. In an incomplete market, this is not necessarily true: the SDF may reflect the market's aggregate information and risk-bearing capacity, not just the marginal utility of consumption. This is one reason why the consumption-based models may understate the true SDF volatility.

### 6.3 The Role of Market Incompleteness in Factor Models

Factor models (file 05_FACTOR_MODELS.md) can be interpreted as reduced-form models of incomplete markets: the factors are the state variables that capture the market's aggregate risk-bearing capacity, and the factor risk premia are the prices of the states. In a complete market, there would be only one factor (the market); in an incomplete market, there are multiple factors because agents cannot fully diversify all risks.

## 7. Policy Implications

- **Financial innovation:** creating new financial instruments (derivatives, securitized products) can make markets more complete by allowing agents to trade more contingent claims.
- **Regulation:** regulation can improve market completeness by reducing transaction costs and information asymmetry.
- **International integration:** reducing barriers to international trade and investment can improve international risk-sharing.
- **Social insurance:** government-provided insurance (Social Security, unemployment insurance) can substitute for missing markets by providing risk-sharing that private markets cannot.

## 8. Canonical References
n- Lucas, R. E. (1978), "Asset Prices in an Exchange Economy," *Econometrica* 46.
- Cox, J. C., Ingersoll, J. E., & Ross, S. A. (1985), "An Intertemporal General Equilibrium Model of Asset Prices," *Econometrica* 53.
- Constantinides, G. M. (1990), "Habit Formation: A Resolution of the Equity Premium Puzzle," *JF* 45.
- Mehra, R., & Prescott, E. C. (1985), "The Equity Premium: A Puzzle," *JME* 15.
- Weil, P. (1989), "The Equity Premium Puzzle and the Risk-Free Rate Puzzle," *JME* 24.
- Obstfeld, M., & Taylor, A. M. (2003), "Global Capital Markets," *Journal of Political Economy* 111.
- French, K. R., & Poterba, J. M. (1991), "Investor Diversification and International Equity Markets," *American Economic Review* 81.
- Duffie, D., & Huang, C.-F. (1985), "Implementing Arrow-Debreu Equilibrium for Economies with Infinitely Many Commodities," *Econometrica* 53.
- Huang, C.-F., & Kremer, I. (2019), "General Equilibrium Asset Pricing with Incomplete Financial Markets," *Journal of Economic Theory* 182.

## 9. Deeper Analysis of Incomplete Markets

### 9.1 The State-Price Approach in Detail

In a complete market with $S$ states, there are $S$ linearly independent Arrow securities, and equilibrium state prices $p_s$ are unique. The price of any asset paying $d_s$ in state $s$ is $V = \sum_s p_s d_s$.

In an incomplete market, the number of linearly independent securities is $K < S$. The set of state-price vectors that price all traded assets correctly is a convex polytope:

$$\{p \in \mathbb{R}_+^S : \sum_s p_s d_{js} = V_j \ \forall j = 1,\dots,K\}.$$

This set has dimension $S - K > 0$, so there is a range of no-arbitrage prices for any untraded contingent claim. The equilibrium price of an untraded claim depends on the agents' endowments and preferences — not just on the payoffs.

### 9.2 The Second Welfare Theorem Fails

In complete markets, the second welfare theorem says that any Pareto-optimal allocation can be decentralized as a competitive equilibrium with suitable transfers. In incomplete markets, this theorem fails: there may be Pareto-improving trades that cannot be executed because the necessary contingent claims are not traded.

The intuition: in a complete market, agents can trade any state-contingent claim, so they can fully insure against all risks. In an incomplete market, they cannot, so some risks remain unhedged. The equilibrium allocation is generally **not** Pareto optimal — there is a "wedge" between private and social risk-sharing.

### 9.3 The Role of Financial Intermediaries

Banks, insurers, and other intermediaries exist because markets are incomplete: they provide risk-sharing services that individual agents cannot provide for themselves. A bank, for example, can pool deposits and make loans to diversify credit risk; an insurer can pool premiums and pay claims to diversify insurance risk.

The intermediary's role is not just to intermediate funds but to **complete markets**: by pooling risks and providing insurance, they allow agents to achieve better risk-sharing than they could achieve alone. This is the foundation of the theory of financial intermediation (Diamond 1984; Boyd & Prescott 1986).

### 9.4 The Role of Market Incompleteness in Asset Pricing

In a complete market, all agents hold the same "market portfolio" (the tangency portfolio) and risk premia are determined solely by covariance with the market. In an incomplete market, agents hold different portfolios because they cannot fully hedge all risks. This means that risk premia depend on the agents' endowments and preferences, not just on the assets' payoffs — the CAPM fails in incomplete markets.

### 9.5 The Empirical Evidence

- **The equity premium puzzle** (Mehra & Prescott 1985): the high equity premium is inconsistent with complete markets and low risk aversion. The resolution is that markets are incomplete — agents cannot fully hedge consumption risk, so they demand a high premium for bearing equity risk.
- **The risk-free rate puzzle** (Weil 1989): the low risk-free rate is inconsistent with complete markets and high risk aversion. The resolution is that agents hold precautionary savings because they cannot fully insure against future income shocks.
- **Cross-country risk-sharing** (Obstfeld & Taylor 2003): if markets were complete, consumption would be perfectly correlated across countries. In reality, consumption is much less correlated across countries than output — evidence that international risk-sharing is incomplete.
- **The home bias puzzle** (French & Poterba 1991): investors hold disproportionately large portfolios of domestic stocks, even though international diversification would reduce risk. This is evidence that markets are incomplete: investors cannot fully diversify international risk because of transaction costs, information asymmetry, and institutional constraints.

### 9.6 Models of Incomplete Markets

- **The Lucas tree with incomplete markets:** in the Lucas (1978) endowment economy, the representative agent holds the "tree" (the aggregate consumption stream) and cannot trade against it. This is a special case of incomplete markets: there is only one asset (the tree), so agents cannot fully insure against consumption shocks. The equity premium puzzle arises because the tree is the only asset — agents cannot diversify away the risk of low consumption growth.
- **The Cox–Ingersoll–Ross (1985) model:** Cox, Ingersoll & Ross (1985, *Econometrica* 53) extend the Lucas tree to multiple agents with different endowments and risk preferences. In their model, markets are incomplete because agents cannot trade all contingent claims — they can only trade a subset of assets. The equilibrium risk premia depend on the agents' endowments and preferences, not just on the assets' payoffs.
- **The Constantinides (1990) model:** Constantinides (1990, *JF*) models agents with external habits and incomplete markets. The habit stock is a state variable that affects the agents' marginal utility, and the inability to trade against habit shocks creates a time-varying risk premium. This is one way to generate the equity premium with moderate risk aversion.

### 9.7 The Role of Incomplete Markets in Factor Models

Factor models (file 05_FACTOR_MODELS.md) can be interpreted as reduced-form models of incomplete markets: the factors are the state variables that capture the market's aggregate risk-bearing capacity, and the factor risk premia are the prices of the states. In a complete market, there would be only one factor (the market); in an incomplete market, there are multiple factors because agents cannot fully diversify all risks.

### 9.8 Policy Implications

- **Financial innovation:** creating new financial instruments (derivatives, securitized products) can make markets more complete by allowing agents to trade more contingent claims.
- **Regulation:** regulation can improve market completeness by reducing transaction costs and information asymmetry.
- **International integration:** reducing barriers to international trade and investment can improve international risk-sharing.
- **Social insurance:** government-provided insurance (Social Security, unemployment insurance) can substitute for missing markets by providing risk-sharing that private markets cannot.
