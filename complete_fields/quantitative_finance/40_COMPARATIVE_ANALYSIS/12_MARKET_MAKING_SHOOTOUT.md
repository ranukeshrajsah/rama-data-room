---
title: "Comparative Analysis — Market Making Shootout: Avellaneda–Stoikov vs GLFT vs Reinforcement Learning"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/12_MARKET_MAKING_SHOOTOUT.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Head-to-head comparison of market-making strategies: Avellaneda–Stoikov (inventory-based), Guéant–Lehalle–Fernandez-Tapia (GLFT, closed-form approximation), and reinforcement learning approaches for optimal bid/ask spread setting."
---
# Comparative Analysis — Market Making Shootout: Avellaneda–Stoikov vs GLFT vs Reinforcement Learning

**Status:** Deep (expanded)
**Scope:** Head-to-head comparison of market-making strategies: Avellaneda–Stoikov (inventory-based), Guéant–Lehalle–Fernandez-Tapia (GLFT, closed-form approximation), and reinforcement learning approaches for optimal bid/ask spread setting.

---

## 1. Theoretical Foundations

| Dimension | Avellaneda–Stoikov (2008) | GLFT (2013) | Reinforcement Learning |
|-----------|---------------------------|-------------|------------------------|
| Objective | Maximize expected utility of terminal wealth | Maximize expected utility (closed-form approx) | Maximize reward (learned) |
| Inventory | Explicit (penalty for holding) | Explicit (closed-form) | Learned (state) |
| Adverse selection | Implicit (fill prob) | Explicit (fill prob + penalty) | Learned |
| Dynamics | Brownian motion + Poisson fills | Brownian motion + Poisson fills | General (learned) |
| Computation | Closed-form (approx) | Closed-form | Training + inference |
| Interpretability | High | High | Low |
| Data needed | Model parameters | Model parameters | Historical/simulated data |

**Key distinction:** Avellaneda–Stoikov and GLFT are analytical models (solve HJB equation approximately); RL learns the policy from data/simulation.

---

## 2. Avellaneda–Stoikov (AS) Model

### 2.1 Model

A market maker quotes bid $b$ and ask $a$ around mid-price $S_t$. The mid-price follows arithmetic Brownian motion:

$$dS_t = \sigma dW_t.$$

The market maker's inventory $q_t$ changes when orders are filled. Fill intensity is modeled as Poisson with rate depending on distance from mid-price:

$$\lambda(\delta) = A e^{-k\delta},$$

where $\delta$ is the spread offset and $A, k$ are parameters.

### 2.2 Solution

The market maker maximizes expected utility of terminal wealth $-e^{-\gamma X_T}$. The HJB equation gives approximate closed-form reservation price and optimal spread:

$$r(s,q,t) = s - q\gamma\sigma^2(T-t), \quad \delta^*(s,q,t) = \frac{1}{\gamma}\ln\left(1 + \frac{\gamma}{k}\right) + \frac{1}{2}\gamma\sigma^2(T-t) - q\gamma\sigma^2(T-t) \cdot \ldots$$

More precisely, the optimal spread is

$$\delta^* = \frac{1}{\gamma}\ln\left(1 + \frac{\gamma}{k}\right) + \frac{1}{2}\gamma\sigma^2(T-t) - q\gamma\sigma^2(T-t).$$

- **Reservation price:** $r = s - q\gamma\sigma^2(T-t)$ — the market maker shades quotes to reduce inventory.
- **Optimal spread:** widens with inventory $|q|$ and time-to-horizon.
- **Adverse selection:** implicit — the fill probability $\lambda(\delta)$ captures the probability of being filled, which decreases with spread.

### 2.3 Properties

- **Inventory control:** quotes skew to reduce inventory (bid lower when long, ask higher when short).
- **Time dependence:** spread widens as $T-t$ decreases (less time to offload inventory).
- **Closed-form:** fast computation, easy implementation.
- **Limitations:** assumes Brownian mid-price (no jumps, no mean reversion); fill intensity model is simplistic; doesn't account for order book dynamics or adverse selection explicitly.

**Canonical reference:** Avellaneda & Stoikov (2008), "High-frequency Trading in a Limit Order Book," *Quantitative Finance* 8(3), 217–224.

---

## 3. Guéant–Lehalle–Fernandez-Tapia (GLFT) Model

### 3.1 Model

Similar setup to AS but with a different utility specification and a **closed-form approximation** that is exact in the high-frequency limit. The market maker's value function satisfies an HJB equation, and GLFT derive an explicit formula for the optimal spread:

$$\delta^* = \frac{1}{\gamma}\ln\left(1 + \frac{\gamma}{k}\right) + \frac{2q\gamma\sigma^2}{k} \cdot \ldots$$

More precisely, GLFT show that the optimal spread is approximately

$$\delta^*(q) = \frac{1}{\gamma}\ln\left(1 + \frac{\gamma}{k}\right) + \frac{2q\gamma\sigma^2}{k}\cdot\frac{1}{1 + \frac{2q^2\gamma\sigma^2}{kA}} \cdot \ldots$$

(The exact formula involves solving a system of ODEs, but GLFT provide a closed-form approximation that is accurate in practice.)

### 3.2 Properties

- **Better inventory control:** the spread depends on inventory $q$ more strongly than AS.
- **Closed-form:** fast computation.
- **Adverse selection:** explicit penalty for adverse selection in the fill intensity.
- **Limitations:** same as AS (Brownian mid-price, simplistic fill model); the closed-form approximation is less accurate for large inventory.

**Canonical reference:** Guéant, Lehalle, Fernandez-Tapia (2013), "Dealing with the Inventory Risk: A Solution to the Market Making Problem," *Mathematics and Financial Economics* 7(4), 477–507.

---

## 4. Reinforcement Learning (RL) Market Making

### 4.1 Setup

Model market making as a Markov decision process (MDP):

- **State:** inventory $q_t$, mid-price $S_t$, order book imbalance, recent order flow, time-of-day, etc.
- **Action:** bid/ask spreads $(\delta^b, \delta^a)$.
- **Reward:** P&L + inventory penalty + fill bonus.

Train a policy $\pi(a|s)$ (e.g., neural network) using deep RL (DQN, PPO, actor-critic).

### 4.2 Properties

- **Learned policy:** can capture complex dynamics (order book, adverse selection, regime switching) without explicit modeling.
- **Data-driven:** learns from historical or simulated data.
- **Flexibility:** can incorporate any state features (order book, news, etc.).
- **Limitations:** requires large amounts of data; training is computationally expensive; risk of overfitting; lacks interpretability; hard to validate; may learn spurious correlations.

### 4.3 Empirical Performance

- **Simulation studies:** RL can outperform AS/GLFT in simulated environments with realistic order book dynamics.
- **Real-world:** limited deployment — most production market makers still use analytical models (AS/GLFT) or hybrid approaches.
- **Key challenge:** RL policies trained on historical data may not generalize to new regimes; validation is difficult.

---

## 5. Empirical Evidence

| Finding | Evidence | Source |
|---------|----------|--------|
| AS provides reasonable inventory control | Analytical solution, fast | Avellaneda & Stoikov (2008) |
| GLFT improves on AS for inventory | Closed-form approx, better spread | Guéant et al. (2013) |
| RL can outperform analytical models in simulation | RL learns complex dynamics | Various RL finance papers |
| RL deployment limited in practice | Risk, validation, interpretability | Practitioner surveys |
| Adverse selection is key | Spread must compensate for toxicity | Glosten & Milgrom (1985) |

---

## 6. Regime Dependence

| Regime | Best approach | Why |
|--------|---------------|-----|
| Liquid, stable markets | AS or GLFT | Simple, fast, robust |
| Volatile markets | GLFT (wider spreads) | Better inventory control |
| Complex order book dynamics | RL | Can capture non-linearities |
| Adverse selection risk | GLFT or RL with toxicity features | Explicit or learned penalty |
| Production deployment | AS or GLFT | Proven, interpretable |
| Research / cutting-edge | RL | State-of-the-art potential |
| Limited data | AS or GLFT | RL needs data |

---

## 7. Recommendation Matrix

| Use case | Primary choice | Fallback | Avoid |
|----------|---------------|----------|-------|
| Production market making | AS or GLFT | — | RL (unproven) |
| Inventory control | GLFT | AS | — |
| Adverse selection management | GLFT or RL | AS | — |
| Complex order book dynamics | RL | GLFT | AS (too simple) |
| Limited data | AS or GLFT | — | RL (needs data) |
| Research / simulation | RL | GLFT | — |
| Real-time speed critical | AS | GLFT | RL (inference cost) |
| Interpretability required | AS or GLFT | — | RL (black box) |

**Bottom line:** Avellaneda–Stoikov and GLFT are the production standards for market making — fast, interpretable, robust. GLFT is generally preferred over AS for better inventory control. RL is promising for research and complex environments but not yet ready for production deployment due to validation and interpretability challenges.

**Canonical references:** Avellaneda & Stoikov (2008); Guéant, Lehalle, Fernandez-Tapia (2013); Glosten & Milgrom (1985); Cartea, Jaimungal, Penalva (2015) *Algorithmic and High-Frequency Trading*; Spooner et al. (2018) for RL market making.
