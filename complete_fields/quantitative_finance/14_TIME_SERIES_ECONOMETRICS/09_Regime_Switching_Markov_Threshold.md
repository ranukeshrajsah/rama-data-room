---
title: "09. Regime Switching: Markov, Threshold, and Smooth Transition Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/09_Regime_Switching_Markov_Threshold.md
document_type: document
last_reviewed: 2026-11-30
---
# 09. Regime Switching: Markov, Threshold, and Smooth Transition Models

## 9.1 Motivation: Financial Series Are Not Single-Regime

Financial markets exhibit **regime changes**: volatility clustering (calm vs. crisis), mean shifts (bull vs. bear markets), and structural breaks (policy changes). Linear models assume constant parameters — they average across regimes, missing the dynamics that matter most. Regime-switching models allow parameters to change discretely or smoothly over time.

Three families:

1. **Markov-switching (Hamilton):** latent discrete state $s_t \in \{1,\ldots,K\}$ evolving as a Markov chain.
2. **Threshold autoregression (TAR):** regime determined by observable threshold variable.
3. **Smooth transition (STAR/ESTAR):** regime transition is gradual, governed by a logistic function.

## 9.2 Markov-Switching Models (Hamilton 1989)

### 9.2.1 The Basic Framework

Let $s_t \in \{1, 2\}$ be an unobserved regime following a first-order Markov chain:

$$
\Pr(s_t = j \mid s_{t-1} = i) = p_{ij}, \qquad \sum_j p_{ij} = 1.
$$

The observed series follows different processes per regime:

$$
y_t \mid s_t = j \sim N(\mu_j, \sigma_j^2), \qquad j = 1, 2.
$$

Or more generally, AR($p$) with regime-dependent coefficients:

$$
y_t = \mu_{s_t} + \sum_{i=1}^p \phi_{i,s_t} y_{t-i} + \varepsilon_t, \quad \varepsilon_t \sim N(0, \sigma_{s_t}^2).
$$

### 9.2.2 Estimation via Hamilton Filter

The likelihood is computed by iterating over possible regimes — the **Hamilton filter**:

1. **Prediction:** $\Pr(s_t = j \mid Y_{t-1}) = \sum_i p_{ij} \Pr(s_{t-1} = i \mid Y_{t-1})$.
2. **Update:** $\Pr(s_t = j \mid Y_t) \propto f(y_t \mid s_t = j, Y_{t-1}) \cdot \Pr(s_t = j \mid Y_{t-1})$.
3. **Likelihood:** $L = \prod_t \sum_j f(y_t \mid s_t=j, Y_{t-1}) \Pr(s_t = j \mid Y_{t-1})$.

Parameters $(p_{ij}, \mu_j, \sigma_j^2, \phi_j)$ estimated by ML. The filter also produces **filtered probabilities** $\Pr(s_t = j \mid Y_t)$ — real-time regime estimates — and **smoothed probabilities** $\Pr(s_t = j \mid Y_T)$ for historical analysis.

### 9.2.3 Worked Example: Two-Regime Volatility

Stock returns with Markov-switching variance:

$$
r_t \mid s_t \sim N(0, \sigma_{s_t}^2), \qquad s_t \in \{\text{calm}, \text{crisis}\}.
$$

Estimate: $\hat\sigma_{calm} = 0.5\%$/day, $\hat\sigma_{crisis} = 2\%$/day; transition probs $p_{calm,calm} = 0.98$, $p_{crisis,crisis} = 0.90$. Implied regime durations: calm ~50 days, crisis ~10 days. Filtered probabilities spike during 2008, 2020 — correctly identifying crisis periods.

### 9.2.4 Markov-Switching GARCH

Combining regime switching with GARCH: parameters $(\alpha, \beta)$ switch by regime — crisis regimes have higher persistence. The Markov-switching GARCH (Gray 1996; Haas, Mittnik & Paolella 2004) captures both discrete regime changes and continuous volatility clustering.

## 9.3 Threshold Autoregressive (TAR) Models

TAR models use an **observable** threshold variable to determine regime:

$$
y_t = \begin{cases} \phi_1^{(1)} + \sum_i \phi_i^{(1)} y_{t-i} + \varepsilon_t^{(1)}, & q_{t-d} \le \gamma \\ \phi_1^{(2)} + \sum_i \phi_i^{(2)} y_{t-i} + \varepsilon_t^{(2)}, & q_{t-d} > \gamma \end{cases}
$$

where $q_{t-d}$ is the threshold variable (often $y_{t-d}$ itself — TAR — or another series — SETAR), $\gamma$ the threshold, and $d$ the delay.

### 9.3.1 Self-Exciting TAR (SETAR)

When $q_t = y_{t-d}$, the model is **self-exciting**: large past values trigger different dynamics. Financial application: returns above/below a threshold have different autocorrelation — e.g., negative returns predict continued declines (leverage effect) while positive returns mean-revert.

### Worked example: SETAR for returns

Daily returns $r_t$; threshold $\gamma = -2\%$ on $r_{t-1}$:

- If $r_{t-1} < -2\%$: $\mathbb{E}[r_t] = -0.3\%$ (momentum continues).
- If $r_{t-1} \ge -2\%$: $\mathbb{E}[r_t] = 0.02\%$ (near zero).

Captures asymmetric response to large negative returns — consistent with leverage effect and panic selling.

## 9.4 Smooth Transition Models (STAR/ESTAR)

STAR models replace the discrete threshold with a **smooth transition function**:

$$
y_t = \phi_1 + \sum_i \phi_i^{(1)} y_{t-i} + G(q_{t-d}; \gamma, c) \left[\phi_2 + \sum_i \phi_i^{(2)} y_{t-i}\right] + \varepsilon_t,
$$

where $G(q; \gamma, c) = 1/(1 + e^{-\gamma(q-c)})$ is the logistic transition function, $c$ the threshold location, $\gamma$ the transition speed ($\gamma \to \infty$ approaches TAR).

**ESTAR** uses exponential transition $G = 1 - e^{-\gamma(q-c)^2}$ — symmetric around $c$, for series that deviate in either direction (e.g., deviation from equilibrium in pairs trading).

### 9.4.1 Worked Example: ESTAR for Pairs Spread

Cointegrated spread $z_t$; when $|z_t|$ is large, stronger mean-reversion:

$$
\Delta z_t = -\alpha z_{t-1} - \delta z_{t-1} (1 - e^{-\gamma z_{t-1}^2}) + \varepsilon_t.
$$

For small $|z|$, adjustment is weak; for large $|z|$, the exponential term activates stronger reversion — capturing nonlinear mean-reversion in pairs trading.

## 9.5 Comparison and Selection

| Model | Regime driver | Transition | Estimation | Best for |
|---|---|---|---|---|
| Markov-switching | Latent Markov chain | Probabilistic | Hamilton filter ML | Volatility regimes, bull/bear |
| TAR/SETAR | Observable threshold | Discrete | Grid search + LS | Threshold effects, leverage |
| STAR/ESTAR | Observable, smooth | Logistic/exponential | ML | Gradual transitions, nonlinear MR |
| MS-GARCH | Latent + GARCH | Probabilistic | Complex ML | Volatility clustering + regimes |

Model selection via BIC, likelihood-ratio tests (with bootstrap for TAR/STAR due to nuisance parameters), and residual diagnostics.

## 9.6 Financial Applications

- **Volatility forecasting:** MS-GARCH for crisis prediction; regime probabilities as risk signals.
- **Trading strategies:** regime-dependent parameters — momentum in trending regimes, mean-reversion in ranging regimes.
- **Pairs trading:** ESTAR for nonlinear mean-reversion; regime-switching for spread dynamics.
- **Risk management:** VaR with regime-dependent volatilities; expected shortfall in crisis regimes.
- **Monetary policy:** Markov-switching for policy regimes (contraction/expansion).

## 9.7 Limitations

- **Markov-switching:** regime labels are arbitrary (label-switching); number of regimes $K$ must be chosen; likelihood surface can be multimodal.
- **TAR/STAR:** threshold variable and delay must be specified; TAR has discontinuous jumps at threshold (unrealistic for some series).
- **All:** regime models add parameters — overfitting risk; interpretation requires care.

## 9.8 Summary

Regime-switching models capture parameter changes that linear models miss. Markov-switching uses latent states with probabilistic transitions; TAR uses observable thresholds with discrete jumps; STAR smooths transitions. MS-GARCH combines regime switching with volatility clustering. Essential for volatility forecasting, trading strategy adaptation, and risk management in nonstationary financial environments.

## 9.9 Markov-Switching in Financial Applications: Detailed Examples

### 9.9.1 Volatility Regimes

Two-regime MS-GARCH for stock returns:

- **Calm regime:** $\sigma_{calm} = 0.5\%$/day, high persistence.
- **Crisis regime:** $\sigma_{crisis} = 2\%$/day, lower persistence.

Filtered probabilities identify crisis periods in real time — used for risk management and trading strategy switching.

### 9.9.2 Bull/Bear Markets

Markov-switching for mean returns:

- **Bull:** $\mu_{bull} = 0.05\%$/day.
- **Bear:** $\mu_{bear} = -0.03\%$/day.

Regime probabilities predict market direction — but with lag (probabilities update after regime change observed).

### 9.9.3 Interest Rate Regimes

Fed policy regimes: tightening vs. easing. Markov-switching captures regime-dependent dynamics of yield curve.

## 9.10 Threshold Models: Detailed Mechanics

### 9.10.1 TAR vs. SETAR

- **TAR:** threshold on exogenous variable $q_{t-d}$.
- **SETAR:** threshold on lagged dependent variable $y_{t-d}$ — self-exciting.

SETAR is more common in finance: large past returns trigger different dynamics (leverage effect, momentum crashes).

### 9.10.2 Threshold Estimation

Threshold $\gamma$ and delay $d$ estimated by grid search: minimize SSR over candidate thresholds. Test for threshold via sup-$F$ or bootstrap (threshold is nuisance parameter under null).

### Worked example: SETAR for returns

Daily returns $r_t$; threshold $\gamma = -2\%$ on $r_{t-1}$:

- If $r_{t-1} < -2\%$: $\mathbb{E}[r_t] = -0.3\%$ (momentum continues).
- If $r_{t-1} \ge -2\%$: $\mathbb{E}[r_t] = 0.02\%$ (near zero).

Captures asymmetric response to large negative returns — consistent with leverage effect and panic selling.

## 9.11 Smooth Transition Models: Detailed Mechanics

### 9.11.1 STAR (Logistic Transition)

$$
G(q_{t-d}; \gamma, c) = \frac{1}{1 + e^{-\gamma(q_{t-d}-c)}},
$$

$\gamma$ controls transition speed: $\gamma \to 0$ = linear; $\gamma \to \infty$ = TAR.

### 9.11.2 ESTAR (Exponential Transition)

$$
G(q_{t-d}; \gamma, c) = 1 - e^{-\gamma(q_{t-d}-c)^2},
$$

Symmetric around $c$ — for series that deviate in either direction (e.g., deviation from equilibrium).

### Worked example: ESTAR for pairs spread

Cointegrated spread $z_t$; when $|z_t|$ is large, stronger mean-reversion:

$$
\Delta z_t = -\alpha z_{t-1} - \delta z_{t-1} (1 - e^{-\gamma z_{t-1}^2}) + \varepsilon_t.
$$

For small $|z|$, adjustment is weak; for large $|z|$, exponential term activates stronger reversion — nonlinear mean-reversion in pairs trading.

## 9.12 Model Selection and Diagnostics

- **Information criteria:** BIC for regime count and lag order.
- **Residual diagnostics:** Ljung-Box on residuals; check regime probabilities sum to 1.
- **Regime interpretation:** label regimes by mean/volatility — ensure economic meaning.
- **Stability:** check if regime probabilities are stable over time.

## 9.13 Summary (Extended)

Regime-switching models capture parameter changes that linear models miss. Markov-switching uses latent states with probabilistic transitions; TAR uses observable thresholds with discrete jumps; STAR smooths transitions. MS-GARCH combines regime switching with volatility clustering. Essential for volatility forecasting, trading strategy adaptation, and risk management in nonstationary financial environments.

## References

- Hamilton, J. D. (1989). A new approach to the economic analysis of nonstationary time series and the business cycle. *Econometrica*, 57(2), 357–384.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Tong, H. (1990). *Non-linear Time Series: A Dynamical System Approach*. Oxford University Press.
- Teräsvirta, T. (1994). Specification, estimation, and evaluation of smooth transition autoregressive models. *Journal of the American Statistical Association*, 89(425), 208–218.
- Gray, S. F. (1996). Modeling the conditional distribution of interest rates as a regime-switching process. *Journal of Financial Economics*, 42(1), 27–62.
- Haas, M., Mittnik, S., & Paolella, M. S. (2004). A new approach to Markov-switching GARCH models. *Journal of Financial Econometrics*, 2(4), 493–530.
