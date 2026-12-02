---
title: "Asset Pricing Models — Habits, Long-Run Risks, Recursive Preferences, Rare Disasters, and Intermediary/Behavioral Frameworks"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/17_ASSET_PRICING_ADVANCED.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Consumption-based extensions addressing the equity premium and risk-free rate puzzles: habit formation, long-run risks, recursive preferences (Epstein–Zin), rare disasters, intermediary asset pricing, and behavioral asset pricing. Extends `07_ASSET_PRICING_ECONOMETRIC_MODELS.md` and `04_FINANCIAL_ECONOMICS`."
---
# Asset Pricing Models — Habits, Long-Run Risks, Recursive Preferences, Rare Disasters, and Intermediary/Behavioral Frameworks

**Status:** Deep (expanded)
**Scope:** Consumption-based extensions addressing the equity premium and risk-free rate puzzles: habit formation, long-run risks, recursive preferences (Epstein–Zin), rare disasters, intermediary asset pricing, and behavioral asset pricing. Extends `07_ASSET_PRICING_ECONOMETRIC_MODELS.md` and `04_FINANCIAL_ECONOMICS`.

---

## 1. Habit Formation Models

### 1.1 Campbell–Cochrane (1999)

The representative agent's utility depends on consumption **relative to a habit stock** $X_t$:

$$U(C_t, X_t) = \frac{(C_t - X_t)^{1-\gamma}}{1-\gamma}, \quad X_t = \bar C_t + \text{(slow-moving)}.$$

The surplus consumption ratio $S_t = (C_t - X_t)/C_t$ follows a mean-reverting process. In the linearized solution, the stochastic discount factor is

$$m_{t+1} = \theta \ln S_t - \theta \ln S_{t+1} + \kappa_0 + \kappa_1 (c_{t+1} - c_t) - \gamma(c_{t+1} - c_t) + (\theta - \gamma)(s_{t+1} - s_t),$$

where $\theta = (1-\gamma)/(1-1/\psi)$. The key mechanism: **countercyclical risk aversion** — marginal utility is high in recessions (low surplus consumption) and low in booms, amplifying risk premiums.

### 1.2 Properties

- **Solves equity premium + risk-free rate puzzles** with reasonable risk aversion ($\gamma \approx 1.5$–5).
- Habit is **external** (depends on aggregate consumption) in Campbell–Cochrane; **internal** habit models exist too.
- **Limitation:** habit stock is not directly observable; linearization introduces approximation error far from steady state.

**Canonical reference:** Campbell & Cochrane (1999), "By Force of Habit: A Consumption-Based Explanation of Aggregate Stock Market Behavior," *Journal of Political Economy* 107(2), 205–251.

---

## 2. Long-Run Risks (LRR) Models

### 2.1 Bansal–Yaron (2004)

Consumption and dividends have a small, persistent expected-growth component (the "long-run risk") plus transitory noise:

$$\Delta c_{t+1} = \mu_c + x_t + \sigma_c \varepsilon_{t+1}, \quad x_{t+1} = \rho x_t + \sigma_x w_{t+1},$$

where $x_t$ is the persistent growth-rate component ($\rho \approx 0.98$). The model uses **Epstein–Zin preferences** (§3) so that continued news about future consumption growth is priced.

### 2.2 Key Mechanism

- **Recursive preferences** separate risk aversion ($\gamma$) from elasticity of intertemporal substitution ($\psi$); when $\psi \ne 1/\gamma$, long-run consumption news carries a large risk premium even with moderate risk aversion.
- **Results:** generates realistic equity premium (~6%), low risk-free rate, and **predictable returns** (price-dividend ratio forecasts returns).
- **Limitation:** requires $\psi$ far from 1 (typically $\psi \approx 1.5$–2); persistent-growth specification is a reduced-form assumption.

**Canonical reference:** Bansal & Yaron (2004), "Risks for the Long Run: A Potential Resolution of Asset Pricing Puzzles," *Journal of Finance* 59(4), 1481–1509.

---

## 3. Recursive Preferences (Epstein–Zin)

### 3.1 Value Function

Epstein–Zin (1989) replace time-additive utility with a recursive aggregator:

$$V_t = \left[(1-\beta) C_t^{1-1/\psi} + \beta \left(\mathbb{E}_t V_{t+1}^{1-\gamma}\right)^{\frac{1-1/\psi}{1-\gamma}}\right]^{\frac{1}{1-1/\psi}},$$

with EIS $\psi$ and risk aversion $\gamma$. The stochastic discount factor is

$$M_{t+1} = \beta \left(\frac{C_{t+1}}{C_t}\right)^{-1/\psi} \left(\frac{V_{t+1}}{\mathcal{R}_t(V_{t+1})}\right)^{1/\psi - \gamma},$$

where $\mathcal{R}_t$ is the certainty equivalent. The second term introduces **aversion to long-run risk**: when $\psi \ne 1/\gamma$, the SDF is more sensitive to persistent consumption shocks.

### 3.2 Properties

- **Separates** risk aversion from intertemporal substitution — the key to matching both the equity premium and the low risk-free rate.
- **Limitations:** welfare implications are subtle; the certainty equivalent must be specified (Epstein–Zin uses power); estimation is harder than power utility.

**Canonical reference:** Epstein & Zin (1989), "Substitution, Risk Aversion, and the Temporal Behavior of Consumption and Asset Returns," *Econometrica* 57(4), 937–969; Weil (1989), "The Equity Premium Puzzle and the Risk-Free Rate Puzzle," *Journal of Monetary Economics*.

---

## 4. Rare Disasters (Rietz 1988; Barro 2006)

### 4.1 Model

Consumption growth follows a jump process: with probability $p$ per period, consumption drops by fraction $b$ (disaster); otherwise it grows at rate $g$. The representative agent has power utility with risk aversion $\gamma$. The equity premium is driven by the **disaster risk premium** — stocks pay off poorly exactly when marginal utility is highest.

### 4.2 Key Results

- **Small probability, large impact:** even rare disasters ($p \approx 1$–2%, $b \approx 10$–20%) generate large equity premiums with moderate risk aversion.
- **Barro (2006)** adds endogenous disaster probability (war/depression) and shows disasters also explain the **low risk-free rate** and **excess volatility**.
- **Limitation:** disasters are hard to estimate (few observations); assumes disasters are iid (no persistence); doesn't generate time-varying risk premiums without extensions.

**Canonical reference:** Rietz (1988), "The Equity Risk Premium: A Solution," *Journal of Monetary Economics* 22(1); Barro (2006), "Rare Disasters and Asset Markets in the Twentieth Century," *Quarterly Journal of Economics* 121(3).

---

## 5. Intermediary Asset Pricing (He–Krishnamurthy)

### 5.1 Framework

Asset prices are determined by the **intermediary's** marginal utility, not the representative agent's. Financial intermediaries (banks, dealers) have limited equity capital and face a leverage constraint (e.g., net worth $N_t$ vs. assets). When intermediary capital is scarce, they demand higher risk premiums → asset prices fall; when capital is abundant, risk premiums compress.

### 5.2 Key Mechanism

- The stochastic discount factor is the **intermediary's** SDF, which depends on intermediary net worth growth.
- **Countercyclical risk premium:** risk premiums are high when intermediary capital is low (crises) and low when capital is high (booms).
- **Explains:** excess volatility, why risk premiums don't diversify away, and the procyclicality of leverage.
- **Limitation:** intermediary sector is not directly observable; calibration requires assumptions about leverage dynamics.

**Canonical reference:** He & Krishnamurthy (2013), "Intermediary Asset Pricing," *American Economic Review* 103(2), 732–770; He & Krishnamurthy (2012) "Intermediary Leverage Cycles."

---

## 6. Behavioral Asset Pricing (BAPM)

### 6.1 Barberis–Huang–Santos (2005)

Agents are **overconfident** and **underreact** to news. The model generates:

- **Momentum:** underreaction to earnings/news → prices drift in the direction of the surprise.
- **Reversal:** overreaction to extreme signals → subsequent reversal.
- **Excess volatility:** overconfidence amplifies price swings.

### 6.2 Key Features

- **Belief distortion:** agents overweight recent signals and underweight base rates.
- **Prediction:** behavioral biases generate **return predictability** (momentum, long-term reversal) without rational risk-based explanations.
- **Limitation:** behavioral parameters are hard to estimate independently; the model is more explanatory than predictive.

**Canonical reference:** Barberis, Huang, Santos (2005), "Prospect Theory and Asset Prices," *Quarterly Journal of Economics* 120(1); Barberis & Thaler (2003), "A Survey of Behavioral Finance."

---

## 7. Disaster Models in Macro-Finance

### 7.1 Rare Disaster + Long-Run Risk (Barro)

Combines rare disasters with persistent growth shocks; explains equity premium, risk-free rate, and **excess volatility** (disasters amplify consumption volatility).

### 7.2 Disaster Risk and Asset Prices (Gourio)

Gourio (2012) shows that **time-varying disaster probability** generates time-varying risk premiums and return predictability — disasters are more likely in recessions, so risk premiums rise in bad times.

### 7.3 Rare Disaster and Volatility

Disaster models also explain the **volatility puzzle**: observed consumption is smooth, but asset prices reflect the possibility of rare disasters → high asset volatility relative to consumption volatility.

**Canonical reference:** Gourio (2012), "Disaster Risk and Business Cycles," *American Economic Review* 102(6); Barro (2006).

---

## 8. Comparison and When-to-Use

| Model | Key mechanism | Solves | Parameters | Empirical fit | Status |
|-------|--------------|--------|------------|---------------|--------|
| Campbell–Cochrane habit | Countercyclical risk aversion | EP + RFR | Habit persistence, risk aversion | Good for returns | Widely cited |
| Bansal–Yaron LRR | Persistent growth + EZ prefs | EP + predictability | EIS, risk aversion, persistence | Good for returns | Widely cited |
| Epstein–Zin | Separate risk aversion / EIS | EP + RFR | EIS, risk aversion | Good | Foundation |
| Rare disasters | Jump risk | EP + RFR + excess vol | Disaster prob, size | Good for crashes | Widely cited |
| Intermediary AP | Financial sector capital | Procyclical premiums | Leverage, capital | Good for crises | Growing |
| Behavioral AP | Overconfidence + underreaction | Momentum, reversal | Overconfidence | Good for anomalies | Growing |

**Recommendation:** use LRR/EZ for equilibrium asset pricing and return predictability; rare disasters for crash risk and excess volatility; intermediary AP for understanding financial-crisis risk premiums; behavioral AP for explaining anomalies (momentum, reversal) rather than equilibrium pricing.

**Canonical references:** Campbell & Cochrane (1999); Bansal & Yaron (2004); Epstein & Zin (1989); Rietz (1988); Barro (2006); He & Krishnamurthy (2013); Barberis–Huang–Santos (2005); Gourio (2012).
