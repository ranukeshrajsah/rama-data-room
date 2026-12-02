---
title: "Market Microstructure Foundations: How Prices Are Formed"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/14_MARKET_MICROSTRUCTURE_FOUNDATIONS.md
document_type: document
last_reviewed: 2026-11-30
---
# Market Microstructure Foundations: How Prices Are Formed

## 1. What Microstructure Studies

Market microstructure is the study of how prices are formed, how orders are executed, and how information is incorporated into prices. It is the bridge between theory and practice: the efficient market hypothesis (file 06_MARKET_EFFICIENCY.md) is a theory about prices, but microstructure is about the *mechanisms* by which prices are set. This file covers the foundations of market microstructure: the role of liquidity, the bid-ask spread, the adverse-selection problem, the Kyle (1985) model of insider trading, the Glosten–Milgrom (1985) model of market making, and the empirical evidence for microstructure effects.

## 2. Liquidity and the Bid-Ask Spread

### 2.1 The Concept of Liquidity

Liquidity is the ability to trade an asset quickly and at a low cost. It has three dimensions:

- **Depth:** the volume of orders at each price level.
- **Resiliency:** the speed at which prices adjust to new information.
- **Tightness:** the bid-ask spread (the difference between the best bid and the best ask).

The bid-ask spread is the most commonly used measure of liquidity: it is the cost of immediacy — the price you pay to trade immediately rather than wait for a better price.

### 2.2 The Components of the Bid-Ask Spread

The bid-ask spread has three components:

1. **Order-processing cost:** the cost of executing the trade (clearing, settlement, etc.).
2. **Inventory cost:** the cost of holding inventory (the market maker may not be able to offload the position immediately).
3. **Adverse-selection cost:** the cost of trading against informed investors (the market maker may be trading against someone who knows more about the asset's value).

The adverse-selection component is the most important for understanding how information is incorporated into prices: when a market maker buys from an informed investor, the price will likely fall (because the informed investor knows the price is too high); when a market maker sells to an informed investor, the price will likely rise. The market maker must charge a spread to compensate for this risk.

## 3. The Kyle (1985) Model of Insider Trading

### 3.1 The Model Setup

Kyle (1985, *Econometrica* 53) models a single insider who observes the true value of an asset and a single market maker who does not. The insider submits a market order to buy or sell the asset; the market maker observes the order flow and sets the price. The key insight is that the insider must trade strategically: if they trade too aggressively, they reveal their information and the price moves against them.

The model has three periods:

1. **Period 0:** the insider observes the true value $v$ of the asset.
2. **Period 1:** the insider submits a market order $x$; the market maker observes $x$ and sets the price $p = E[v \mid x]$.
3. **Period 2:** the asset's true value is revealed and the insider profits or loses.

The insider's problem is to choose $x$ to maximize $E[(v - p)x]$ subject to the market maker's pricing rule. The market maker's problem is to set $p$ to maximize expected profit given the observed order flow.

### 3.2 The Equilibrium

In equilibrium, the insider's optimal strategy is a linear function of the difference between the true value and the prior mean:

$$x = \beta (v - p_0),$$

where $\beta$ is the insider's aggressiveness and $p_0$ is the prior mean. The market maker's pricing rule is also linear:

$$p = p_0 + \lambda x,$$

where $\lambda$ is the price impact of the insider's order. The equilibrium values of $\beta$ and $\lambda$ depend on the noise trader's volume and the insider's information advantage.

### 3.3 Implications

The Kyle model implies:

- **Prices are informative:** the market maker's price reflects the insider's information, so prices are informative about the asset's value.
- **Insider trading is profitable:** the insider earns a profit by trading on private information, but the profit is limited by the need to trade strategically.
- **Liquidity is the cost of information:** the bid-ask spread is the cost of trading against informed investors; when information asymmetry is high, liquidity is low and spreads are wide.

## 4. The Glosten–Milgrom (1985) Model of Market Making

### 4.1 The Model Setup

Glosten and Milgrom (1985, *JFE* 14) model a market maker who faces a sequence of traders, some of whom are informed and some of whom are uninformed. The market maker does not know which traders are informed, so they must set prices that compensate for the risk of trading against informed traders.

The model has two possible states of the world ($v_H$ or $v_L$) and a sequence of traders who must decide whether to buy or sell an asset. Each trader receives a private signal about the true state of the world; the market maker observes only the order flow.

### 4.2 The Equilibrium

In equilibrium, the market maker sets the bid and ask prices to reflect the probability that the trader is informed:

$$p_{bid} = E[v \mid \text{sell}], \quad p_{ask} = E[v \mid \text{buy}],$$

where the expectations are taken over the market maker's beliefs about the true state of the world. The bid-ask spread is the difference between the ask and bid prices, and it reflects the market maker's uncertainty about the true value of the asset.

### 4.3 Implications

The Glosten–Milgrom model implies:

- **The bid-ask spread is the cost of adverse selection:** the market maker charges a spread to compensate for the risk of trading against informed traders.
- **Prices are informative:** the market maker's prices reflect the traders' private information, so prices are informative about the asset's value.
- **Liquidity is the cost of information:** when information asymmetry is high, liquidity is low and spreads are wide.

## 5. The Empirical Evidence

### 5.1 The Bid-Ask Spread

The bid-ask spread is the most commonly used measure of liquidity. Empirical studies find that:

- **Spreads are wider for small-cap stocks:** small-cap stocks are less liquid and have higher transaction costs.
- **Spreads are wider for high-volatility stocks:** high-volatility stocks are more difficult to price, so market makers charge wider spreads.
- **Spreads narrow with trading volume:** when trading volume is high, market makers can offload inventory more quickly, so they charge narrower spreads.

### 5.2 Price Impact

Price impact is the effect of a trade on the asset's price. Empirical studies find that:

- **Large orders have a larger price impact:** large orders reveal more information, so they have a larger effect on prices.
- **Price impact is larger for illiquid stocks:** illiquid stocks have higher transaction costs, so price impact is larger.
- **Price impact decays over time:** price impact is largest immediately after the trade and decays over time as the market absorbs the information.

### 5.3 The Role of Algorithmic Trading

Algorithmic trading has changed the nature of market microstructure: high-frequency traders (HFTs) can execute trades in milliseconds, and they use sophisticated algorithms to exploit small price discrepancies. HFTs have been criticized for increasing volatility and reducing liquidity, but they have also been credited with improving liquidity and reducing transaction costs.

## 6. Policy Implications

### 6.1 The Role of Regulation

Regulation can improve market microstructure by reducing transaction costs, increasing transparency, and improving market liquidity. If transaction costs are lower, liquidity is higher, and prices are more informative.

### 6.2 The Role of Financial Innovation

Financial innovation can improve market microstructure by creating new instruments that allow investors to hedge more risks. If investors can hedge more risks, liquidity is higher, and prices are more informative.

### 6.3 The Role of Social Insurance

Social insurance can improve market microstructure by providing a safety net for investors who face losses. If investors know that they will be protected against losses, they are more willing to trade, which improves liquidity.

## 7. Canonical References

- Kyle, A. S. (1985), "Continuous Auctions and Insider Trading," *Econometrica* 53.
- Glosten, L. R., & Milgrom, P. R. (1985), "Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders," *Journal of Financial Economics* 14.
- O'Hara, M. (1995), *Market Microstructure Theory*, Blackwell.
- Hasbrouck, J. (2007), *Empirical Market Microstructure*, Oxford University Press.
- Foucault, T., Pagano, M., & Röell, A. (2013), *Market Liquidity: Theory, Evidence, and Policy*, Oxford University Press.
- Easley, D., & O'Hara, M. (1992), "Time and the Process of Security Price Adjustment," *Journal of Finance* 47.
- Glosten, L. R., & Harris, L. E. (1988), "Estimating the Components of the Bid/Ask Spread," *Journal of Financial Economics* 21.

## 8. Deeper Analysis of Market Microstructure

### 8.1 Liquidity and the Bid-Ask Spread in Detail

Liquidity is the ability to trade an asset quickly and at a low cost. It has three dimensions:

- **Depth:** the volume of orders at each price level.
- **Resiliency:** the speed at which prices adjust to new information.
- **Tightness:** the bid-ask spread (the difference between the best bid and the best ask).

The bid-ask spread is the most commonly used measure of liquidity: it is the cost of immediacy — the price you pay to trade immediately rather than wait for a better price.

The bid-ask spread has three components:

1. **Order-processing cost:** the cost of executing the trade (clearing, settlement, etc.).
2. **Inventory cost:** the cost of holding inventory (the market maker may not be able to offload the position immediately).
3. **Adverse-selection cost:** the cost of trading against informed investors (the market maker may be trading against someone who knows more about the asset's value).

The adverse-selection component is the most important for understanding how information is incorporated into prices: when a market maker buys from an informed investor, the price will likely fall (because the informed investor knows the price is too high); when a market maker sells to an informed investor, the price will likely rise. The market maker must charge a spread to compensate for this risk.

### 8.2 The Kyle (1985) Model in Detail

Kyle (1985, *Econometrica* 53) models a single insider who observes the true value of an asset and a single market maker who does not. The insider submits a market order to buy or sell the asset; the market maker observes the order flow and sets the price. The key insight is that the insider must trade strategically: if they trade too aggressively, they reveal their information and the price moves against them.

The model has three periods:

1. **Period 0:** the insider observes the true value $v$ of the asset.
2. **Period 1:** the insider submits a market order $x$; the market maker observes $x$ and sets the price $p = E[v \mid x]$.
3. **Period 2:** the asset's true value is revealed and the insider profits or loses.

The insider's problem is to choose $x$ to maximize $E[(v - p)x]$ subject to the market maker's pricing rule. The market maker's problem is to set $p$ to maximize expected profit given the observed order flow.

In equilibrium, the insider's optimal strategy is a linear function of the difference between the true value and the prior mean:

$$x = \beta (v - p_0),$$

where $\beta$ is the insider's aggressiveness and $p_0$ is the prior mean. The market maker's pricing rule is also linear:

$$p = p_0 + \lambda x,$$

where $\lambda$ is the price impact of the insider's order. The equilibrium values of $\beta$ and $\lambda$ depend on the noise trader's volume and the insider's information advantage.

The Kyle model implies:

- **Prices are informative:** the market maker's price reflects the insider's information, so prices are informative about the asset's value.
- **Insider trading is profitable:** the insider earns a profit by trading on private information, but the profit is limited by the need to trade strategically.
- **Liquidity is the cost of information:** the bid-ask spread is the cost of trading against informed investors; when information asymmetry is high, liquidity is low and spreads are wide.

### 8.3 The Glosten–Milgrom (1985) Model in Detail

Glosten and Milgrom (1985, *JFE* 14) model a market maker who faces a sequence of traders, some of whom are informed and some of whom are uninformed. The market maker does not know which traders are informed, so they must set prices that compensate for the risk of trading against informed traders.

The model has two possible states of the world ($v_H$ or $v_L$) and a sequence of traders who must decide whether to buy or sell an asset. Each trader receives a private signal about the true state of the world; the market maker observes only the order flow.

In equilibrium, the market maker sets the bid and ask prices to reflect the probability that the trader is informed:

$$p_{bid} = E[v \mid \text{sell}], \quad p_{ask} = E[v \mid \text{buy}],$$

where the expectations are taken over the market maker's beliefs about the true state of the world. The bid-ask spread is the difference between the ask and bid prices, and it reflects the market maker's uncertainty about the true value of the asset.

The Glosten–Milgrom model implies:

- **The bid-ask spread is the cost of adverse selection:** the market maker charges a spread to compensate for the risk of trading against informed traders.
- **Prices are informative:** the market maker's prices reflect the traders' private information, so prices are informative about the asset's value.
- **Liquidity is the cost of information:** when information asymmetry is high, liquidity is low and spreads are wide.

### 8.4 The Empirical Evidence

- **The bid-ask spread:** the bid-ask spread is the most commonly used measure of liquidity. Empirical studies find that spreads are wider for small-cap stocks, high-volatility stocks, and illiquid stocks; spreads narrow with trading volume.
- **Price impact:** price impact is the effect of a trade on the asset's price. Empirical studies find that large orders have a larger price impact, price impact is larger for illiquid stocks, and price impact decays over time.
- **The role of algorithmic trading:** algorithmic trading has changed the nature of market microstructure: high-frequency traders (HFTs) can execute trades in milliseconds, and they use sophisticated algorithms to exploit small price discrepancies. HFTs have been criticized for increasing volatility and reducing liquidity, but they have also been credited with improving liquidity and reducing transaction costs.

### 8.5 Policy Implications

- **The role of regulation:** regulation can improve market microstructure by reducing transaction costs, increasing transparency, and improving market liquidity. If transaction costs are lower, liquidity is higher, and prices are more informative.
- **The role of financial innovation:** financial innovation can improve market microstructure by creating new instruments that allow investors to hedge more risks. If investors can hedge more risks, liquidity is higher, and prices are more informative.
- **The role of social insurance:** social insurance can improve market microstructure by providing a safety net for investors who face losses. If investors know that they will be protected against losses, they are more willing to trade, which improves liquidity.
