---
title: "02 — DSGE Models: Structure, Solution, and Use in Asset Pricing and Policy"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/02_dsge_models.md
document_type: document
last_reviewed: 2026-11-30
---
# 02 — DSGE Models: Structure, Solution, and Use in Asset Pricing and Policy

## 2.1 What DSGE Is

Dynamic Stochastic General Equilibrium is the dominant quantitative macro framework. A DSGE model describes the economy as a set of forward-looking optimizing agents (households, firms, sometimes banks, unions) interacting in markets that clear each period, subject to stochastic shocks and sometimes nominal/real frictions. "General equilibrium" means prices adjust so that all markets clear **simultaneously**, not sequentially; "stochastic" means the equilibrium is a function of the full state, not a single path; "dynamic" means current decisions constrain future states through capital, debt, or habit accumulation.

The standard log-linear solution has the form:

$$\mathbf{y}_t = \mathbf{A} \mathbf{y}_{t-1} + \mathbf{B} \boldsymbol{\varepsilon}_t,$$

where $\mathbf{y}_t$ collects jump variables (consumption, inflation, interest rate, asset prices) and state variables (capital, habit, prices), and $\boldsymbol{\varepsilon}_t$ are the exogenous shocks.

## 2.2 Model Architecture

A medium-scale DSGE (Smets–Wouters 2007) contains ~40 equations. Canonical blocks:

1. **Household:** consumption Euler equation, labor supply with wage rigidity, capital accumulation, habit formation, variable utilization.
2. **Firms:** production with adjustment costs, Calvo prices and wages, intermediate goods with monopolistic competition.
3. **Monetary policy:** Taylor-type rule with interest-rate smoothing.
4. **Fiscal:** government spending, taxes, possibly a fiscal rule (debt stabilization).
5. **Shocks:** technology (neutral and investment-specific), preferences (risk premium), government spending, monetary, wage and price markups.

### Example: the investment Euler equation with adjustment costs

Capital accumulation: $K_{t+1} = (1-\delta) K_t + I_t$. The firm's optimal investment condition (with quadratic adjustment cost $\frac{\phi}{2}(I_t/I_{t-1}-1)^2 I_{t-1}$) implies:

$$q_t = \mathbb{E}_t \sum_{k=0}^{\infty} \beta^k \frac{u'(C_{t+k})}{u'(C_t)} \cdot \text{MPK}_{t+k},$$

where $q_t$ is Tobin's $q$ (the shadow value of capital) and MPK is the marginal product of capital. When adjustment costs are small, $q_t \approx 1$ and investment responds strongly to expected future returns; large $\phi$ smooths investment, matching the data better.

## 2.3 Solution Methods

### 2.3.1 Log-linearization and perturbation

Dynare (Adjemian et al. 2011) and similar packages do first- to third-order perturbation around the deterministic steady state. The procedure:

1. Write the equilibrium conditions as $F(\mathbf{y}_{t-1}, \mathbf{y}_t, \mathbb{E}_t \mathbf{y}_{t+1}, \boldsymbol{\varepsilon}_t; \boldsymbol{\theta}) = 0$.
2. Find the steady state by solving $F(\mathbf{y}^*, \mathbf{y}^*, \mathbf{y}^*, \mathbf{0}) = 0$.
3. Compute Jacobians $A = \partial F/\partial \mathbf{y}_{t-1}$, $B = \partial F/\partial \mathbf{y}_t$, $C = \partial F/\partial \mathbb{E}_t \mathbf{y}_{t+1}$.
4. Solve the generalized Schur (QZ) problem to partition predetermined and jump variables (Klein 2000; Sims 2002 gensys).
5. Read off policy functions $\mathbf{y}_t = \mathbf{P} \mathbf{s}_t + \mathbf{Q} \boldsymbol{\varepsilon}_t$.

First-order perturbation **kills all precautionary behavior**: agents are certainty equivalent. Second-order terms capture prudence and the precautionary-savings motive; third-order capture skewness of shocks' effects. Most DSGEs used in policy are solved to order 2–3 for this reason.

### 2.3.2 Global / nonlinear methods

- **Projection / collocation** (Rios-Rull 1994): guess policy functions as polynomials on a grid of state variables; iterate on Euler-equation residuals.
- **Sparse grids / Smolyak** for high-dimensional state spaces.
- **Deep learning solvers** (e.g., Maliar–Maliar neural-network approaches, 2018+): train a neural net to satisfy Euler equations — practical for occasionally binding constraints where perturbation fails.
- **Time iteration / endogenous grid methods** for lifecycle problems.

For the ZLB and QE problems (file 12), occasionally binding constraints make log-linearization invalid — global methods or piecewise-linear perturbation are used.

## 2.4 Estimation

Two families:

- **Bayesian estimation** (Smets–Wouters 2007; Del Negro et al. 2007): combine the state-space likelihood (Kalman filter over the log-linearized model) with a prior; yields posterior distributions of structural parameters. Standard priors encode microeconomic evidence (Calvo stickiness $\theta \approx 0.6$–$0.9$).
- **Method of simulated moments / indirect inference** for larger nonlinear models.

Key diagnostic: the **prior-posterior update plot**. If the data barely move the posterior, the parameter is weakly identified — common for habit persistence and price-stickiness parameters in smaller samples.

## 2.5 DSGE as an Asset-Pricing Engine

A pure real-business-cycle DSGE prices assets poorly (the equity premium puzzle). Adding financial frictions fixes this:

**Bernanke–Gertler–Gilchrist (1999) financial accelerator.** Introduce entrepreneurs with net worth $N_t$, external finance premium $\psi_t = \Upsilon(\text{leverage})$:

$$R_t^k - R_t = \psi(N_t/K_t)\cdot(\text{risk}),$$

where $R_t^k$ is the return on capital and $R_t$ the risk-free rate. When net worth falls (a negative shock), the premium rises → investment falls → output falls → net worth falls further. This is the formal **financial accelerator**, and it produces time-varying risk premia that match bond and equity premium moments better than frictionless models. See file 08.

**Longstaff–Piazzesi-style term premia in DSGE:** with Epstein–Zin preferences and stochastic volatility of dividends, long-term bond risk premia emerge endogenously. Christoffel–Gospodinov–Trabandt (2014) showed that adding a financial sector with net worth to Smets–Wouters produces realistic Sharpe ratios.

## 2.6 Criticisms and Failure Modes

1. **Lucas critique in reverse:** DSGEs are microfounded but parameters still shift across regimes (Great Moderation vs. 2008 vs. post-2020).
2. **Financial sector often absent or ad hoc** — the 2008 crisis was a financial crisis that frictionless DSGEs could not anticipate. Post-crisis "financial DSGE" models (Christiano–Motto–Rostagno 2014) add bank balance sheets, but estimation is fragile.
3. **Identification problems:** many shocks are correlated; the Kalman filter can attribute the same business cycle to technology or monetary shocks depending on prior.
4. **Policy use:** DSGE projections are model-consistent conditional forecasts; central banks (Fed FRB/US, ECB SMET, BoE COMPASS, SNB CUBS) use them as one input among judgment, nowcasting, and market-based indicators.

## 2.7 Practical Workflow for a Quant

1. Pick a maintained model: Smets–Wouters (Dynare replication files public), Christiano–Motto–Rostagno, or Gertler–Karadi (2011) for financial shocks.
2. Calibrate vs. estimate: start calibrated for intuition; estimate when you need the shock decomposition.
3. Impulse response functions are the primary diagnostic — match them to vector autoregression (VAR) responses before trusting the model.
4. Extract the **natural rate** $r_t^*$, **output gap**, and **expected policy path**; these feed equity duration, carry, and relative-value trades (see file 14 for nowcasting).
5. For stress testing, use the model's nonlinear solution and impose a sequence of adverse shocks (see file 28 for ABM cross-checks).

## 2.8 References

- Smets, F. and Wouters, R. (2007), "Shocks and Frictions in US Business Cycles," *AER* 97(3), 586–606.
- Christiano, L. J., Motto, R., and Rostagno, M. (2014), "Risk Factors in DSGE Models," *Econometrica* 82(6).
- Bernanke, B. S., Gertler, M., and Gilchrist, S. (1999), "The Financial Accelerator in a Quantitative Business Cycle Framework."
- Gertler, M. and Karadi, P. (2011), "A Model of Unconventional Monetary Policy," *JME* 58(1).
- Adjemian, S. et al. (2011), "Dynare: Reference Manual," *Dynare Working Papers*.
- Del Negro, M., Schorfheide, F., Smets, F., and Wouters, R. (2007), "On the Fit of New Keynesian Models," *JME* 54(2).
- Kydland, F. E. and Prescott, E. C. (1982), "Time to Build and Aggregate Fluctuations."
