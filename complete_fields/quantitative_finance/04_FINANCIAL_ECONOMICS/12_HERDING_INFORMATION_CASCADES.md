---
title: Herding and Information Cascades in Financial Markets
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/12_HERDING_INFORMATION_CASCADES.md
document_type: document
last_reviewed: 2026-11-30
---
# Herding and Information Cascades in Financial Markets

## 1. The Herding Problem

Herding — the tendency of individuals to follow the actions of others rather than their own private information — is one of the most robust phenomena in financial markets. It explains bubbles, crashes, bank runs, and the persistence of anomalies. Information cascades, a specific form of herding, occur when agents ignore their own private information and follow the actions of others because they infer that others have better information. This file covers the theory of herding and information cascades, the conditions under which they occur, their empirical evidence, and their policy implications.

## 2. The Theory of Information Cascades

### 2.1 The Bikhchandani–Hirshleifer–Welch (1992) Model

Bikhchandani, Hirshleifer & Welch (1992, *JPE* 100) model a sequential decision problem where agents observe the actions of previous agents before making their own decision. Each agent receives a private signal about the true state of the world and observes the actions of all previous agents. The key insight is that agents may ignore their own private signal and follow the crowd because they infer that the crowd has more information than they do.

The model has two possible states of the world ($\theta = H$ or $L$) and a sequence of agents who must decide whether to buy or sell an asset. Each agent receives a private signal $s_i \in \{H, L\}$ that is correct with probability $p > 0.5$. Agents observe the actions of all previous agents but not their signals.

The equilibrium is an **information cascade**: after a few agents have taken the same action, subsequent agents ignore their own signals and follow the crowd. The cascade is self-reinforcing: if everyone is buying, it is rational for the next agent to buy even if their private signal is negative, because they infer that the crowd has more information.

### 2.2 The Conditions for Cascades

Information cascades occur when:

1. **Agents act sequentially:** each agent observes the actions of previous agents before making their own decision.
2. **Agents have private information:** each agent receives a private signal about the true state of the world.
3. **Agents cannot observe others' signals:** agents can only observe others' actions, not their private information.
4. **The cost of being wrong is high:** agents are risk-averse and prefer to follow the crowd rather than risk being wrong.

### 2.3 The Fragility of Cascades

Information cascades are fragile: a small amount of new information can break the cascade. If a new agent receives a strong enough private signal, they may break the cascade by taking the opposite action; this can trigger a cascade in the opposite direction.

## 3. Herding in Financial Markets

### 3.1 Herding in Equity Markets

Herding in equity markets can explain momentum and bubbles: if investors observe that others are buying a stock, they may buy too, even if their own analysis suggests that the stock is overvalued. This creates a positive feedback loop: buying pushes prices up, which encourages more buying, which pushes prices up further.

The dot-com bubble (1995–2000) and the 2008 financial crisis are examples of herding: investors followed the crowd into technology stocks and mortgage-backed securities, respectively, even when their own analysis suggested that the prices were too high.

### 3.2 Herding in Credit Markets

Herding in credit markets can explain credit booms and busts: if banks observe that other banks are lending to a particular sector, they may lend too, even if their own analysis suggests that the sector is overvalued. This creates a credit boom: lending pushes up asset prices, which encourages more lending, which pushes up asset prices further.

The 2008 financial crisis was partly caused by herding in the mortgage market: banks observed that other banks were lending to subprime borrowers and followed suit, even when their own analysis suggested that the borrowers were too risky.

### 3.3 Herding in Institutional Investing

Institutional investors (mutual funds, pension funds, hedge funds) may herd for several reasons:

- **Reputation concerns:** fund managers may herd to avoid being wrong alone; if they follow the crowd and the crowd is wrong, they can blame the crowd, but if they go against the crowd and are wrong, they are blamed personally.
- **Career concerns:** fund managers may herd to preserve their careers; if they follow the crowd and the crowd is wrong, they can blame the crowd, but if they go against the crowd and are wrong, they lose their jobs.
- **Information cascades:** fund managers may herd because they observe that other fund managers are buying or selling a particular stock and infer that they have better information.

## 4. The Empirical Evidence

### 4.1 Herding in Equity Markets

- **Momentum:** Jegadeesh & Titman (1993) show that stocks that have outperformed over the past 3–12 months continue to outperform over the next 3–12 months — consistent with herding.
- **Bubbles and crashes:** the dot-com bubble and the 2008 financial crisis are examples of herding — investors followed the crowd into overvalued assets.
- **Institutional herding:** Lakonishok, Shleifer & Vishny (1992) show that institutional investors herd in their trades, especially in small-cap stocks.

### 4.2 Herding in Credit Markets

- **Credit booms and busts:** the 2008 financial crisis was partly caused by herding in the mortgage market — banks followed the crowd into subprime lending.
- **Bank runs:** Diamond & Dybvig (1983) show that bank runs can occur even when the bank is solvent — a form of herding driven by information cascades.

### 4.3 Herding in International Capital Flows

- **Capital flow herding:** investors may herd into emerging markets when they observe that other investors are doing so, even when their own analysis suggests that the risks are too high.
- **Currency crises:** currency crises can be triggered by herding — investors sell a currency when they observe that other investors are selling, even when the fundamentals do not justify the selling.

## 5. The Policy Implications

### 5.1 The Role of Transparency

Increasing transparency can reduce herding by providing investors with better information. If investors have better information, they are less likely to be swayed by the actions of others.

### 5.2 The Role of Regulation

Regulation can reduce herding by reducing the cost of information and increasing transparency. If investors have better information, they are less likely to be swayed by the actions of others.

### 5.3 The Role of Social Insurance

Social insurance can reduce herding by providing a safety net for investors who are affected by adverse sunspot realizations. If investors know that they will be protected against losses, they are less likely to panic when a negative sunspot is realized.

## 6. The Criticisms

### 6.1 The "Rational" Explanation

Herding can be rational if agents have private information that is correlated with others' information. If agents observe that others are buying a stock, they may infer that others have private information that justifies the buying; this is a rational response, not a behavioral bias.

### 6.2 The "Limits to Arbitrage" Problem

If herding is caused by limits to arbitrage (see file 07_LIMITS_TO_ARBITRAGE.md), then arbitrageurs should be able to exploit the mispricing and correct it. The fact that herding persists suggests that limits to arbitrage are severe enough to prevent arbitrageurs from correcting the mispricing.

### 6.3 The "Data Mining" Problem

The herding literature has been criticized for data mining — with hundreds of tested strategies, some will appear significant by chance. Harvey, Liu & Zhu (2016) argue for higher significance thresholds.

## 7. Canonical References

- Bikhchandani, S., Hirshleifer, D., & Welch, I. (1992), "A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades," *Journal of Political Economy* 100.
- Banerjee, A. V. (1992), "A Simple Model of Herd Behavior," *Quarterly Journal of Economics* 107.
- Diamond, D. W., & Dybvig, P. H. (1983), "Bank Runs, Deposit Insurance, and Liquidity," *Journal of Political Economy* 91.
- Lakonishok, J., Shleifer, A., & Vishny, R. W. (1992), "The Impact of Institutional Trading on Stock Prices," *Journal of Financial Economics* 32.
- Jegadeesh, N., & Titman, S. (1993), "Returns to Buying Winners and Selling Losers," *Journal of Finance* 48.
- Cutler, D. M., Poterba, J. M., & Summers, L. H. (1989), "What Moves Stock Prices?" *Journal of Finance* 55.
- De Long, J. B., Shleifer, A., Summers, L. H., & Waldmann, R. J. (1990a), "Noise Trader Risk in Financial Markets," *Journal of Political Economy* 98.
- De Long, J. B., Shleifer, A., Summers, L. H., & Waldmann, R. J. (1990b), "Positive Feedback Investment Strategies and Destabilizing Rational Speculation," *Journal of Finance* 45.

## 8. Deeper Analysis of Herding and Information Cascades

### 8.1 The Bikhchandani–Hirshleifer–Welch (1992) Model in Detail

Bikhchandani, Hirshleifer & Welch (1992, *JPE* 100) model a sequential decision problem where agents observe the actions of previous agents before making their own decision. Each agent receives a private signal about the true state of the world and observes the actions of all previous agents. The key insight is that agents may ignore their own private signal and follow the crowd because they infer that the crowd has more information than they do.

The model has two possible states of the world ($\theta = H$ or $L$) and a sequence of agents who must decide whether to buy or sell an asset. Each agent receives a private signal $s_i \in \{H, L\}$ that is correct with probability $p > 0.5$. Agents observe the actions of all previous agents but not their signals.

The equilibrium is an **information cascade**: after a few agents have taken the same action, subsequent agents ignore their own signals and follow the crowd. The cascade is self-reinforcing: if everyone is buying, it is rational for the next agent to buy even if their private signal is negative, because they infer that the crowd has more information.

### 8.2 The Conditions for Cascades

Information cascades occur when:

1. **Agents act sequentially:** each agent observes the actions of previous agents before making their own decision.
2. **Agents have private information:** each agent receives a private signal about the true state of the world.
3. **Agents cannot observe others' signals:** agents can only observe others' actions, not their private information.
4. **The cost of being wrong is high:** agents are risk-averse and prefer to follow the crowd rather than risk being wrong.

### 8.3 The Fragility of Cascades

Information cascades are fragile: a small amount of new information can break the cascade. If a new agent receives a strong enough private signal, they may break the cascade by taking the opposite action; this can trigger a cascade in the opposite direction.

### 8.4 Herding in Financial Markets

Herding in equity markets can explain momentum and bubbles: if investors observe that others are buying a stock, they may buy too, even if their own analysis suggests that the stock is overvalued. This creates a positive feedback loop: buying pushes prices up, which encourages more buying, which pushes prices up further.

The dot-com bubble (1995–2000) and the 2008 financial crisis are examples of herding: investors followed the crowd into technology stocks and mortgage-backed securities, respectively, even when their own analysis suggested that the prices were too high.

Herding in credit markets can explain credit booms and busts: if banks observe that other banks are lending to a particular sector, they may lend too, even if their own analysis suggests that the sector is overvalued. This creates a credit boom: lending pushes up asset prices, which encourages more lending, which pushes up asset prices further.

### 8.5 The Role of Institutional Investors

Institutional investors (mutual funds, pension funds, hedge funds) may herd for several reasons:

- **Reputation concerns:** fund managers may herd to avoid being wrong alone; if they follow the crowd and the crowd is wrong, they can blame the crowd, but if they go against the crowd and are wrong, they are blamed personally.
- **Career concerns:** fund managers may herd to preserve their careers; if they follow the crowd and the crowd is wrong, they can blame the crowd, but if they go against the crowd and are wrong, they lose their jobs.
- **Information cascades:** fund managers may herd because they observe that other fund managers are buying or selling a particular stock and infer that they have better information.

### 8.6 The Empirical Evidence

- **Momentum:** Jegadeesh & Titman (1993) show that stocks that have outperformed over the past 3–12 months continue to outperform over the next 3–12 months — consistent with herding.
- **Bubbles and crashes:** the dot-com bubble and the 2008 financial crisis are examples of herding — investors followed the crowd into overvalued assets.
- **Institutional herding:** Lakonishok, Shleifer & Vishny (1992) show that institutional investors herd in their trades, especially in small-cap stocks.
- **Credit booms and busts:** the 2008 financial crisis was partly caused by herding in the mortgage market — banks followed the crowd into subprime lending.
- **Bank runs:** Diamond & Dybvig (1983) show that bank runs can occur even when the bank is solvent — a form of herding driven by information cascades.
- **Capital flow herding:** investors may herd into emerging markets when they observe that other investors are doing so, even when their own analysis suggests that the risks are too high.
- **Currency crises:** currency crises can be triggered by herding — investors sell a currency when they observe that other investors are selling, even when the fundamentals do not justify the selling.

### 8.7 The Policy Implications

- **The role of transparency:** increasing transparency can reduce herding by providing investors with better information. If investors have better information, they are less likely to be swayed by the actions of others.
- **The role of regulation:** regulation can reduce herding by reducing the cost of information and increasing transparency. If investors have better information, they are less likely to be swayed by the actions of others.
- **The role of social insurance:** social insurance can reduce herding by providing a safety net for investors who are affected by adverse sunspot realizations. If investors know that they will be protected against losses, they are less likely to panic when a negative sunspot is realized.

### 8.8 The Criticisms

- **The "rational" explanation:** herding can be rational if agents have private information that is correlated with others' information. If agents observe that others are buying a stock, they may infer that others have private information that justifies the buying; this is a rational response, not a behavioral bias.
- **The "limits to arbitrage" problem:** if herding is caused by limits to arbitrage (see file 13_LIMITS_TO_ARBITRAGE.md), then arbitrageurs should be able to exploit the mispricing and correct it. The fact that herding persists suggests that limits to arbitrage are severe enough to prevent arbitrageurs from correcting the mispricing.
- **The "data mining" problem:** the herding literature has been criticized for data mining — with hundreds of tested strategies, some will appear significant by chance. Harvey, Liu & Zhu (2016) argue for higher significance thresholds.
