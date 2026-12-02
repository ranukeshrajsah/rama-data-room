---
title: "Consumption-Based Asset Pricing: CCAPM, Habits, and Long-Run Risks"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_ECONOMICS/04_CONSUMPTION_BASED_ASSET_PRICING.md
document_type: document
last_reviewed: 2026-11-30
---
# Consumption-Based Asset Pricing: CCAPM, Habits, and Long-Run Risks

## 1. Motivation and Canonical Equation

The consumption-based asset pricing program, initiated by Lucas (1978) and Breeden (1979) and synthesized in Cochrane's *Asset Pricing* (2005), asks the most primitive question in finance: what discount factor do investors actually use? If agents maximize expected utility of consumption, the stochastic discount factor (SDF) is the marginal rate of substitution between consumption today and consumption in each future state:

$$m_{t+1} = \beta \frac{u'(c_{t+1})}{u'(c_t)}, \qquad E_t[m_{t+1} R_{t+1}] = 1 \quad \text{for every return } R_{t+1}.$$

With power utility $u(c) = c^{1-\gamma}/(1-\gamma)$ this becomes the canonical CCAPM equation

$$m_{t+1} = \beta \left(\frac{c_{t+1}}{c_t}\right)^{-\gamma},$$

and the log-linearized Euler equation yields the consumption CAPM beta pricing relation. Everything in this file — habits, long-run risks, rare disasters, long-horizon risks — is an attempt to fix the empirical failure of this simplest model while keeping the consumption-based foundation.








## 2. The Lucas Tree and the Equity Premium Puzzle

Lucas's (1978) endowment economy treats the aggregate consumption stream as the single "tree" whose fruit is randomly distributed. The price of the tree equals the present value of its fruit under the SDF above. Two immediate consequences:

1. **The risk-free rate puzzle.** With smooth consumption growth (σ(Δc/c) ≈ 1–2% per year) and reasonable risk aversion, the model predicts a risk-free rate of roughly 15–20% per year — far above the ~1–5% actually observed (Weil 1989).
2. **The equity premium puzzle.** The same smooth consumption implies a small covariance between returns and the SDF, hence a small predicted equity premium — far below the ~6% historical premium (Mehra & Prescott 1985). Mehra and Prescott showed that matching the premium requires either risk aversion of 30–50 or consumption growth volatility several times larger than observed.

These puzzles define the agenda for the rest of the file: modify the SDF without abandoning consumption as its primitive.

## 3. Habits and Internal Habit Formation

### 3.1 The Campbell–Cochrane Model

Campbell and Cochrane (1999, *JPE* 107) introduce a **habit stock** $X_t$ — the consumption level to which the agent has become accustomed. Utility at time $t$ is over the *surplus* consumption ratio:

$$S_t \equiv \frac{C_t}{X_t}, \qquad u(C_t, X_t) = \frac{(S_t - \bar S)^{1-\gamma}}{1-\gamma},$$

where $\bar S$ is a subsistence level of the ratio. The habit stock evolves as a forward-looking AR(1) in surplus consumption:

$$s_{t+1} = \varphi s_t + \lambda(s_t)\, \varepsilon_{t+1},$$

with log surplus consumption $s_t = \log S_t - \log \bar S$, persistence $\varphi \approx 0.87$ (monthly), and the innovation sensitivity $\lambda(s_t)$ that is **countercyclical**: in recessions ($s_t$ low) the agent becomes more sensitive to shocks, producing time-varying risk aversion endogenously. The key property is that $\lambda(s_t)$ rises sharply as $s_t \to 0$, so bad times make bad news much worse — exactly the SDF behavior needed to generate a large premium.

### 3.2 External vs. Internal Habits

- **External habits** (Abel 1990; Constantinides 1990): utility depends on a *predetermined* habit formed from lagged aggregate consumption, $u(C_t, C_{t-1})$. Simple, but the agent does not internalize the effect of current consumption on future utility — a behavioral inconsistency.
- **Internal habits** (Campbell–Cochrane; He & Krishnamurthy 2013): the agent internalizes habit dynamics when choosing current consumption, producing a wealth effect and intertemporal substitution that external habits miss. Internal habits generate more realistic return predictability: the surplus-consumption-ratio predicts returns and the risk-free rate with the right signs.

### 3.3 Calibration and Evidence

The Campbell–Cochrane calibration (risk aversion $\gamma = 2$, habit persistence ~0.87 monthly, steady-state surplus ratio ~0.057) reproduces: equity premium ≈ 6%, Sharpe ratio ≈ 0.5, countercyclical equity volatility, procyclical price-dividend ratios, and the negative correlation between returns and consumption growth. The model's weakness is the near-unit-root persistence of the habit process, which implies extremely persistent expected-return variation — some evidence is mixed (Beeler & Campbell 2012 test the model's cross-sectional and time-series predictions).

## 4. Long-Run Risks (Bansal–Yaron)

Bansal and Yaron (2004, *JF*) propose that aggregate consumption growth has a small, persistent predictable component — the **long-run consumption risk** — separate from transitory shocks:

$$g_{t+1} = \mu_g + x_t + \sigma_g \varepsilon_{g,t+1}, \qquad x_{t+1} = \rho x_t + \sigma_x \varepsilon_{x,t+1},$$

with $x_t$ the persistent growth-rate shock ($\rho \approx 0.98$ annual, or ~0.979 monthly) and $\varepsilon_x$ largely uncorrelated with the transitory shock $\varepsilon_g$. The representative agent has recursive Epstein–Zin preferences:

$$U_t = \left[(1-\beta) C_t^{\frac{1-\gamma}{\theta}} + \beta \left( E_t[U_{t+1}^{1-\gamma}] \right)^{\frac{1}{\theta}} \right]^{\frac{\theta}{1-\gamma}},$$

where the elasticity of intertemporal substitution (EIS) is $\psi = 1/(1-\gamma) + ... $ — more precisely EIS $= \frac{1}{1-\gamma + \gamma/\psi}$-type relationship; in the standard parameterization, $\gamma \approx 10$, $\psi \approx 1.5$–$2$, $\beta \approx 0.998$. The separation of risk aversion from EIS is essential: high $\gamma$ makes the agent averse to the persistent component of consumption risk, while moderate $\psi$ keeps the risk-free rate reasonable.

**Why it works.** Persistent growth shocks affect *all future* consumption, so their effect on marginal utility is amplified by discounting at high persistence — the SDF loads heavily on $\varepsilon_x$ even though $x_t$ is small. Meanwhile the transitory shock has little effect on the long-run level, so it contributes little to risk premia. The model generates the equity premium, the low and smooth risk-free rate, return predictability, and stochastic volatility (by adding a small volatility-of-volatility component — Bollerslev, Tauchen & Zhou 2009).

**Evidence.** Bansal, Dittmar & Kiku (2011) and Bansal, Kiku & Yaron (2012) document that the persistent component of consumption growth is real in postwar U.S. data and that the model matches the joint dynamics of returns and consumption. Critiques (Parker 2007) argue that the required persistence ($\rho \approx 0.98$) is inconsistent with the near-unit-root but noisy consumption-growth estimates and that the model implies implausibly persistent expected returns.

## 5. Rare Disasters (Rietz–Barro)

Rietz (1988) and Barro (2006) propose that the equity premium reflects a small probability of catastrophic consumption declines — wars, depressions, pandemics — that are nearly absent from postwar U.S. data but present in long-run and cross-country samples. With i.i.d. disaster probability $p$ and consumption decline factor $b$ (e.g., $p = 0.017$, $b = 0.64$ — a 36% consumption drop), the SDF has a large weight on the disaster state:

$$E[m R] = 1 \;\Rightarrow\; E[R] - R_f \approx \gamma \, \mathrm{Cov}(R, \Delta c/c) + p \cdot b \cdot \gamma \cdot (\text{disaster covariance term}).$$

Barro's calibration ($\gamma = 4$) matches the premium because disasters are rare but enormously costly in utility terms — the agent prices the tail even though it never appears in the sample. The model also explains why the equity premium is high in disaster-prone countries (Rebelo & Xie 2019 document higher premia where disaster risk is larger) and why the risk-free rate can be low (precautionary savings offset income effects).

**Limitations.** Rare disasters struggle to explain time-series predictability and require the disaster probability to be stable; the model is essentially a static i.i.d. extension and must be augmented (e.g., Wachter 2013's disaster + long-run risk hybrid) to match the full set of moments.

## 6. Long-Horizon Risks and the Term Structure

Bansal & Yaron's framework extends to bond pricing: long-run consumption risk makes the yield curve slope upward (long bonds have more exposure to persistent shocks), and the model can match the average yield curve and its time-series dynamics (Bansal & Shaliastovich 2013). The same machinery prices variance swaps, options, and the cross-section of portfolios, though empirical support for the full term-structure implications is mixed.

## 7. Synthesis: What the Models Share

| Feature | Habits | Long-run risks | Rare disasters |
|---|---|---|---|
| Key SDF driver | Surplus consumption $S_t$ | Persistent growth $x_t$ | Disaster probability |
| Risk aversion | Moderate ($\gamma=2$) | High ($\gamma=10$) | Moderate ($\gamma=4$) |
| Time variation | Strong (countercyclical) | Moderate | Weak (i.i.d.) |
| Cross-section | Mixed | Mixed | Strong (country premia) |
| Term structure | Limited | Good | Limited |

All three succeed because they make the SDF load on a state variable that is (a) priced — high covariance with returns — and (b) plausible in consumption data. The modern synthesis (Bansal, Kiku & Yaron 2016; Borovička, Hansen & Scheinkman 2016) adds **long-run risks in volatility** and **recursive preferences** to match the full cross-section of returns and the macro dynamics simultaneously.

## 8. Empirical Tests and Open Problems

- **Cross-sectional tests.** The consumption CAPM with habits or LRR should price size and book-to-market; Bansal, Dittmar & Lundblad (2005) find the model explains part of the cross-section but struggles with the value premium magnitude.
- **The "risk-free rate" problem persists** in most calibrations; matching both the premium and the low risk-free rate requires fine-tuning of EIS or disaster probability.
- **Measurement.** Consumption is measured with error (NIPA revisions, household vs. national accounts); Piazzesi, Schneider & Tuzel (2019) show that using better consumption measures strengthens the LRR evidence.
- **The SDF wedge.** All consumption-based models still imply SDF volatility far below what option prices require (the "variance risk premium" and "SDF volatility puzzle" — Backus, Chernov & Zin 2014). This is the deepest unresolved problem in the program.

## 9. Canonical References

- Lucas, R. E. (1978), "Asset Prices in an Exchange Economy," *Econometrica* 46.
- Breeden, D. T. (1979), "An Intertemporal Asset Pricing Model with Stochastic Consumption and Investment Opportunities," *JFE* 7.
- Mehra, R., & Prescott, E. C. (1985), "The Equity Premium: A Puzzle," *JME* 15.
- Campbell, J. Y., & Cochrane, J. H. (1999), "By Force of Habit: A Consumption-Based Explanation of Aggregate Stock Market Behavior," *JPE* 107.
- Bansal, R., & Yaron, A. (2004), "Risks for the Long Run: A Potential Resolution of Asset Pricing Puzzles," *JF* 59.
- Barro, R. J. (2006), "Rare Disasters and Asset Markets in the Twentieth Century," *QJE* 121.
- Epstein, L. G., & Zin, S. E. (1989), "Substitution, Risk Aversion, and the Temporal Behavior of Consumption and Asset Returns," *Econometrica* 57.
- Cochrane, J. H. (2005), *Asset Pricing*, Princeton University Press (the standard graduate text).
- Backus, D., Chernov, M., & Zin, S. E. (2014), "Sources of Entropy in Representative Agent Models," *JFE* 111.

## 10. Advanced Topics in Consumption-Based Pricing

### 10.1 Recursive Preferences and the Separation of EIS and Risk Aversion

Epstein–Zin (1989) preferences separate two concepts that expected utility conflates:

- **Risk aversion** $\gamma$: curvature of utility over states — determines the price of risk.
- **Elasticity of intertemporal substitution (EIS)** $\psi$: willingness to substitute consumption across time — determines the response of consumption growth to expected returns.

With $\gamma \neq 1/\psi$, the SDF becomes

$$m_{t+1} = \beta \left(\frac{C_{t+1}}{C_t}\right)^{-\frac{1}{\psi}} \left(\frac{1}{R^w_{t+1}}\right)^{1-\frac{1}{\psi}},$$

where $R^w_{t+1}$ is the return on the wealth portfolio. The second term is the **continuation-value risk**: when the wealth portfolio does badly, future investment opportunities are worse, and marginal utility rises — this is the channel through which long-run risks and rare disasters generate large premia. With power utility ($\psi = 1/\gamma$), the second term vanishes and the model collapses to standard CCAPM.

### 10.2 The SDF Volatility Puzzle

All consumption-based models imply an SDF with volatility far below what option prices require. Backus, Chernov & Zin (2014) decompose the SDF volatility into (i) the volatility of consumption growth, (ii) the volatility of the continuation value, and (iii) the covariance between them. Even the best-calibrated models produce SDF volatility of ~50% while option-implied SDF volatility exceeds 100%. Borovička, Hansen & Scheinkman (2016) estimate the SDF nonparametrically from option prices and find it has large negative skewness — consistent with disaster risk — but the recovery is fragile. This remains the deepest open problem in the program.

### 10.3 Habit Models: Internal vs. External

The distinction matters for dynamics:

- **External habits** (Abel 1990; Constantinides 1990): $u(C_t, C_{t-1})$ — the habit is predetermined; current consumption does not affect future utility. Simple but behaviorally inconsistent: the agent does not internalize that today's consumption raises tomorrow's habit.
- **Internal habits** (Campbell–Cochrane 1999; He & Krishnamurthy 2013): the agent internalizes habit dynamics when choosing $C_t$. This produces a **wealth effect** (higher wealth → higher consumption → higher habit → lower future utility) and **intertemporal substitution** (higher expected returns → higher consumption growth). Internal habits generate more realistic return predictability and match the cross-section of bond and equity premia better.

### 10.4 Long-Run Risks: The Bansal–Yaron Details

The persistent component $x_t$ in consumption growth has $\rho \approx 0.98$ at annual frequency. The SDF loads on both shocks:

$$m_{t+1} \propto \exp\left(-\gamma \Delta c_{t+1} + (\theta - 1) r^a_{t+1,cf}\right),$$

where $r^a_{t+1,cf}$ is the return on the consumption claim. The persistent shock $\varepsilon_x$ has a small immediate effect on consumption but a large effect on the *level* of future consumption (because it persists), so its effect on marginal utility is amplified — this is the "long-run" in long-run risks. The transitory shock has the opposite property.

### 10.5 Rare Disasters: Cross-Country Evidence

Rebelo & Xie (2019) document that countries with higher disaster risk (measured by war, political instability, and natural disasters) have higher equity premia — direct cross-sectional evidence for the Barro model. The disaster probability $p$ and severity $b$ vary by country: developed countries have $p \approx 0.01$–$0.02$, developing countries higher. The model also predicts that disaster-prone countries should have lower risk-free rates (precautionary savings) — evidence is mixed.

### 10.6 Measurement Issues

Consumption is measured with error: NIPA consumption excludes some categories (e.g., consumer durables are investment, not consumption); household surveys differ from national accounts; and revisions change historical data. Piazzesi, Schneider & Tuzel (2019) show that using better consumption measures (e.g., including imputed rents, adjusting for measurement error) strengthens the LRR evidence. The "consumption CAPM" may be more successful than the puzzles suggest if measurement is improved.
