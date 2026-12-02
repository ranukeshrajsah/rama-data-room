---
title: Social Interactions and Networks in Finance
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/16_SOCIAL_NETWORKS_FINANCE.md
document_type: document
last_reviewed: 2026-11-30
---
# Social Interactions and Networks in Finance

## 1. Why Networks Matter in Finance

Financial markets are not collections of isolated individuals — they are networks of agents who observe, imitate, and influence each other. Social interactions shape asset prices through information diffusion, herding, and contagion. Network models provide a framework for understanding how the structure of social and financial connections affects market outcomes. This file covers the theory of social interactions in finance, the role of networks in information diffusion and contagion, the empirical evidence for network effects, and the policy implications.

## 2. The Theory of Social Interactions

### 2.1 The Brock–Durlauf (1997) Model

Brock and Durlauf (1997, *JF* 52) model social interactions as a game where agents' decisions depend on the decisions of others. The key insight is that agents may imitate others not because they have better information, but because they believe that others have better information. This is a form of informational cascade (file 12_HERDING_INFORMATION_CASCADES.md) where agents ignore their own private information and follow the crowd.

The model has two possible actions ($a = 0$ or $a = 1$) and a payoff function that depends on the agent's own action and the actions of others:

$$U_i(a_i) = \alpha a_i + \beta \sum_{j \neq i} a_j + \epsilon_i,$$

where $\alpha$ is the private benefit of action $a_i$, $\beta$ is the social benefit of others' actions, and $\epsilon_i$ is a random shock. The equilibrium is a **Nash equilibrium**: no agent can improve their payoff by unilaterally changing their action.

### 2.2 The Role of Networks

In a network, agents observe the actions of their neighbors (agents they are connected to) rather than the actions of all agents. The network structure affects the equilibrium: in a well-connected network, information diffuses quickly; in a poorly connected network, information diffuses slowly.

The network can be represented by an adjacency matrix $A = (a_{ij})$, where $a_{ij} = 1$ if agent $i$ observes agent $j$'s action, and $a_{ij} = 0$ otherwise. The equilibrium condition becomes:

$$a_i = \begin{cases} 1 & \text{if } \alpha + \beta \sum_{j} a_{ij} a_j + \epsilon_i > 0 \\ 0 & \text{otherwise} \end{cases}$$

### 2.3 The Role of Heterogeneity

Agents may be heterogeneous in their private benefits ($\alpha_i$) and social benefits ($\beta_i$). This heterogeneity affects the equilibrium: agents with high private benefits are more likely to take action $a = 1$ regardless of others' actions; agents with high social benefits are more likely to imitate others.

## 3. Networks in Financial Markets

### 3.1 Information Diffusion

Networks affect how information diffuses in financial markets: information spreads quickly through well-connected networks and slowly through poorly connected networks. This affects the speed of price adjustment and the persistence of anomalies.

- **Word-of-mouth:** investors may learn about a stock through word-of-mouth; the speed of word-of-mouth depends on the network structure.
- **Media coverage:** media coverage can amplify or dampen information diffusion; the effect depends on the network structure.
- **Social media:** social media can accelerate information diffusion; the effect depends on the network structure.

### 3.2 Herding and Contagion

Networks affect herding and contagion: agents are more likely to herd if they observe that their neighbors are herding; contagion spreads through networks as agents observe that their neighbors are affected.

- **Herding:** investors may herd if they observe that their neighbors are buying or selling a stock; the effect depends on the network structure.
- **Contagion:** financial crises can spread through networks as agents observe that their neighbors are affected; the effect depends on the network structure.

### 3.3 The Role of Centrality

Agents with high centrality (many connections) have more influence on the network; they can affect the behavior of many other agents. This affects the equilibrium: agents with high centrality are more likely to be followed by others, and their actions have a larger effect on the equilibrium.

## 4. The Empirical Evidence

### 4.1 Network Effects in Equity Markets

- **Momentum:** Jegadeesh & Titman (1993) show that stocks that have outperformed over the past 3–12 months continue to outperform over the next 3–12 months — consistent with network effects: investors observe that others are buying winners and follow suit.
- **Bubbles and crashes:** the dot-com bubble and the 2008 financial crisis are examples of network effects: investors observed that others were buying overvalued assets and followed suit, creating a bubble; when the bubble burst, investors observed that others were selling and followed suit, creating a crash.
- **Institutional herding:** Lakonishok, Shleifer & Vishny (1992) show that institutional investors herd in their trades, especially in small-cap stocks — consistent with network effects: fund managers observe that other fund managers are buying or selling a particular stock and follow suit.

### 4.2 Network Effects in Credit Markets

- **Credit booms and busts:** the 2008 financial crisis was partly caused by network effects: banks observed that other banks were lending to subprime borrowers and followed suit, creating a credit boom; when the boom burst, banks observed that other banks were defaulting and followed suit, creating a credit bust.
- **Bank runs:** Diamond & Dybvig (1983) show that bank runs can occur even when the bank is solvent — a form of network effect: depositors observe that other depositors are withdrawing and follow suit, creating a run.

### 4.3 Network Effects in International Capital Flows

- **Capital flow herding:** investors may herd into emerging markets when they observe that other investors are doing so, even when their own analysis suggests that the risks are too high — consistent with network effects: investors observe that other investors are buying emerging-market assets and follow suit.
- **Currency crises:** currency crises can be triggered by network effects: investors sell a currency when they observe that other investors are selling, even when the fundamentals do not justify the selling — consistent with network effects: investors observe that other investors are selling a currency and follow suit.

## 5. The Policy Implications

### 5.1 The Role of Transparency

Increasing transparency can reduce network effects by providing investors with better information. If investors have better information, they are less likely to be swayed by the actions of others.

### 5.2 The Role of Regulation

Regulation can reduce network effects by reducing the cost of information and increasing transparency. If investors have better information, they are less likely to be swayed by the actions of others.

### 5.3 The Role of Social Insurance

Social insurance can reduce network effects by providing a safety net for investors who are affected by adverse network effects. If investors know that they will be protected against losses, they are less likely to panic when a negative network effect is realized.

## 6. The Criticisms

### 6.1 The "Rational" Explanation

Network effects can be rational if agents have private information that is correlated with others' information. If agents observe that others are buying a stock, they may infer that others have private information that justifies the buying; this is a rational response, not a behavioral bias.

### 6.2 The "Limits to Arbitrage" Problem

If network effects are caused by limits to arbitrage (see file 13_LIMITS_TO_ARBITRAGE.md), then arbitrageurs should be able to exploit the mispricing and correct it. The fact that network effects persist suggests that limits to arbitrage are severe enough to prevent arbitrageurs from correcting the mispricing.

### 6.3 The "Data Mining" Problem

The network effects literature has been criticized for data mining — with hundreds of tested strategies, some will appear significant by chance. Harvey, Liu & Zhu (2016) argue for higher significance thresholds.

## 7. Canonical References

- Brock, W. A., & Durlauf, S. N. (1997), "Social Interactions and Coordination," *Journal of Finance* 52.
- Banerjee, A. V. (1992), "A Simple Model of Herd Behavior," *Quarterly Journal of Economics* 107.
- Bikhchandani, S., Hirshleifer, D., & Welch, I. (1992), "A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades," *Journal of Political Economy* 100.
- Diamond, D. W., & Dybvig, P. H. (1983), "Bank Runs, Deposit Insurance, and Liquidity," *Journal of Political Economy* 91.
- Lakonishok, J., Shleifer, A., & Vishny, R. W. (1992), "The Impact of Institutional Trading on Stock Prices," *Journal of Financial Economics* 32.
- Jegadeesh, N., & Titman, S. (1993), "Returns to Buying Winners and Selling Losers," *Journal of Finance* 48.
- Cutler, D. M., Poterba, J. M., & Summers, L. H. (1989), "What Moves Stock Prices?" *Journal of Finance* 55.
- De Long, J. B., Shleifer, A., Summers, L. H., & Waldmann, R. J. (1990a), "Noise Trader Risk in Financial Markets," *Journal of Political Economy* 98.
- De Long, J. B., Shleifer, A., Summers, L. H., & Waldmann, R. J. (1990b), "Positive Feedback Investment Strategies and Destabilizing Rational Speculation," *Journal of Finance* 45.

## 8. Deeper Analysis of Social Interactions and Networks in Finance

### 8.1 The Brock–Durlauf (1997) Model in Detail

Brock and Durlauf (1997, *JF* 52) model social interactions as a game where agents' decisions depend on the decisions of others. The key insight is that agents may imitate others not because they have better information, but because they believe that others have better information. This is a form of informational cascade (file 12_HERDING_INFORMATION_CASCADES.md) where agents ignore their own private information and follow the crowd.

The model has two possible actions ($a = 0$ or $a = 1$) and a payoff function that depends on the agent's own action and the actions of others:

$$U_i(a_i) = \alpha a_i + \beta \sum_{j \neq i} a_j + \epsilon_i,$$

where $\alpha$ is the private benefit of action $a_i$, $\beta$ is the social benefit of others' actions, and $\epsilon_i$ is a random shock. The equilibrium is a **Nash equilibrium**: no agent can improve their payoff by unilaterally changing their action.

In a network, agents observe the actions of their neighbors (agents they are connected to) rather than the actions of all agents. The network structure affects the equilibrium: in a well-connected network, information diffuses quickly; in a poorly connected network, information diffuses slowly.

The network can be represented by an adjacency matrix $A = (a_{ij})$, where $a_{ij} = 1$ if agent $i$ observes agent $j$'s action, and $a_{ij} = 0$ otherwise. The equilibrium condition becomes:

$$a_i = \begin{cases} 1 & \text{if } \alpha + \beta \sum_{j} a_{ij} a_j + \epsilon_i > 0 \\ 0 & \text{otherwise} \end{cases}$$

Agents may be heterogeneous in their private benefits ($\alpha_i$) and social benefits ($\beta_i$). This heterogeneity affects the equilibrium: agents with high private benefits are more likely to take action $a = 1$ regardless of others' actions; agents with high social benefits are more likely to imitate others.

### 8.2 Networks in Financial Markets

Networks affect how information diffuses in financial markets: information spreads quickly through well-connected networks and slowly through poorly connected networks. This affects the speed of price adjustment and the persistence of anomalies.

- **Word-of-mouth:** investors may learn about a stock through word-of-mouth; the speed of word-of-mouth depends on the network structure.
- **Media coverage:** media coverage can amplify or dampen information diffusion; the effect depends on the network structure.
- **Social media:** social media can accelerate information diffusion; the effect depends on the network structure.

Networks affect herding and contagion: agents are more likely to herd if they observe that their neighbors are herding; contagion spreads through networks as agents observe that their neighbors are affected.

- **Herding:** investors may herd if they observe that their neighbors are buying or selling a stock; the effect depends on the network structure.
- **Contagion:** financial crises can spread through networks as agents observe that their neighbors are affected; the effect depends on the network structure.

Agents with high centrality (many connections) have more influence on the network; they can affect the behavior of many other agents. This affects the equilibrium: agents with high centrality are more likely to be followed by others, and their actions have a larger effect on the equilibrium.

### 8.3 The Empirical Evidence

- **Momentum:** Jegadeesh & Titman (1993) show that stocks that have outperformed over the past 3–12 months continue to outperform over the next 3–12 months — consistent with network effects: investors observe that others are buying winners and follow suit.
- **Bubbles and crashes:** the dot-com bubble and the 2008 financial crisis are examples of network effects: investors observed that others were buying overvalued assets and followed suit, creating a bubble; when the bubble burst, investors observed that others were selling and followed suit, creating a crash.
- **Institutional herding:** Lakonishok, Shleifer & Vishny (1992) show that institutional investors herd in their trades, especially in small-cap stocks — consistent with network effects: fund managers observe that other fund managers are buying or selling a particular stock and follow suit.
- **Credit booms and busts:** the 2008 financial crisis was partly caused by network effects: banks observed that other banks were lending to subprime borrowers and followed suit, creating a credit boom; when the boom burst, banks observed that other banks were defaulting and followed suit, creating a credit bust.
- **Bank runs:** Diamond & Dybvig (1983) show that bank runs can occur even when the bank is solvent — a form of network effect: depositors observe that other depositors are withdrawing and follow suit, creating a run.
- **Capital flow herding:** investors may herd into emerging markets when they observe that other investors are doing so, even when their own analysis suggests that the risks are too high — consistent with network effects: investors observe that other investors are buying emerging-market assets and follow suit.
- **Currency crises:** currency crises can be triggered by network effects: investors sell a currency when they observe that other investors are selling, even when the fundamentals do not justify the selling — consistent with network effects: investors observe that other investors are selling a currency and follow suit.

### 8.4 The Policy Implications

- **The role of transparency:** increasing transparency can reduce network effects by providing investors with better information. If investors have better information, they are less likely to be swayed by the actions of others.
- **The role of regulation:** regulation can reduce network effects by reducing the cost of information and increasing transparency. If investors have better information, they are less likely to be swayed by the actions of others.
- **The role of social insurance:** social insurance can reduce network effects by providing a safety net for investors who are affected by adverse network effects. If investors know that they will be protected against losses, they are less likely to panic when a negative network effect is realized.

### 8.5 The Criticisms

- **The "rational" explanation:** network effects can be rational if agents have private information that is correlated with others' information. If agents observe that others are buying a stock, they may infer that others have private information that justifies the buying; this is a rational response, not a behavioral bias.
- **The "limits to arbitrage" problem:** if network effects are caused by limits to arbitrage (see file 13_LIMITS_TO_ARBITRAGE.md), then arbitrageurs should be able to exploit the mispricing and correct it. The fact that network effects persist suggests that limits to arbitrage are severe enough to prevent arbitrageurs from correcting the mispricing.
- **The "data mining" problem:** the network effects literature has been criticized for data mining — with hundreds of tested strategies, some will appear significant by chance. Harvey, Liu & Zhu (2016) argue for higher significance thresholds.
