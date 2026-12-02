---
title: "01 — Real Business Cycle and New Keynesian Models of the Business Cycle"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/01_business_cycle_models.md
document_type: document
last_reviewed: 2026-11-30
---
# 01 — Real Business Cycle and New Keynesian Models of the Business Cycle

## 1.1 What a Business Cycle Model Must Do

A business cycle model is a quantitative restriction linking observed comovements — output, consumption, investment, hours, inflation, interest rates — to a small set of structural shocks. The modern literature splits into two traditions. The **Real Business Cycle (RBC)** tradition (Kydland–Prescott 1982, Long–Plosser 1983) explains fluctuations without nominal rigidities: technology shocks move the economy along an efficient equilibrium path. The **New Keynesian (NK)** tradition (Calvo 1983, Rotemberg 1982; Gali 2015) preserves rational expectations but adds sticky prices and sticky wages, making monetary policy non-neutral in the short run.

Both are instances of the general equilibrium model with optimizing households and firms, a production function, and an information/technology structure. They differ in which friction is treated as the central one:

- **RBC:** intertemporal optimization over capital and labor; shocks are mostly technology ($A_t$) and occasionally government spending or preferences.
- **NK:** monopolistically competitive firms with staggered price setting; the central bank follows an interest-rate rule; shocks include monetary policy and cost-push disturbances.

The canonical NK model — the **three-equation New Keynesian model** — is built around the IS equation, the NK Phillips curve, and a Taylor rule. We derive it here because it remains the workhorse of DSGE policy analysis.

## 1.2 The Household Block

A continuum of identical households maximize expected discounted lifetime utility:

$$\max_{\{C_t, N_t, B_t\}} \mathbb{E}_0 \sum_{t=0}^{\infty} \beta^t \left[ u(C_t) - v(N_t) \right]$$

subject to the intertemporal budget constraint $B_{t+1} = R_t (B_t + W_t N_t - P_t C_t) - T_t$, where $R_t$ is the gross nominal interest rate, $W_t$ the nominal wage, and $P_t$ the price level.

With separable log utility $u(C)=\log C$, $v(N)=\chi N^{1+\eta}/(1+\eta)$, the first-order conditions yield the **Euler equation**:

$$C_t = \mathbb{E}_t \left[ \beta R_t \frac{P_t}{P_{t+1}} C_{t+1} \right].$$

Linearizing around a steady state with $\hat c_t = \log(C_t/C^*)$ and defining the ex ante real rate $r_t = \hat R_t - \mathbb{E}_t \pi_{t+1}$ (where $\hat R_t = R_t - R^*$ and $\pi_t = \log P_t - \log P_{t-1}$):

$$\hat c_t = \mathbb{E}_t \hat c_{t+1} - \frac{1}{\sigma}(r_t - \rho), \qquad \sigma = -\frac{C u''(C)}{u'(C)}.$$

For log utility, $\sigma = 1$, so consumption responds one-for-one (in logs) to the real rate.

The labor supply condition (MRS between consumption and leisure) gives:

$$w_t = c_t + \eta n_t,$$

where lowercase denotes log-deviations from steady state.

## 1.3 The Firm Block and the NK Phillips Curve

A continuum of firms produces with $Y_t = A_t N_t$ (constant returns, labor only) and faces monopolistic competition. Under **Calvo pricing**, each period a fraction $\theta$ of firms cannot adjust their price; the rest reset optimally. The reset price $p_t^*$ solves:

$$p_t^* = \arg\max \mathbb{E}_t \sum_{k=0}^{\infty} (\beta\theta)^k \left[ p_t^* - mc_{t+k} \right] \cdot \text{demand terms},$$

which yields the optimal reset price as a weighted average of current and expected future real marginal costs. Aggregating, the aggregate price level obeys the recursive Phillips relation

$$\pi_t = \beta \mathbb{E}_t \pi_{t+1} + \kappa \hat mc_t, \qquad \kappa = \frac{(1-\theta)(1-\beta\theta)}{\theta}.$$

Since $\hat mc_t = w_t - mpl_t = w_t - (y_t - n_t)\cdot\text{const}$, and using the resource constraint $y_t = c_t$ (closed economy, no government, steady state), labor supply, and production, marginal cost is proportional to the output gap:

$$\hat mc_t = \sigma \hat y_t + \psi (1+\eta) \hat y_t = (\sigma + \psi(1+\eta))\, \hat y_t,$$

where $\psi$ is the Frisch elasticity of labor supply ($1/\eta$ in the log case gives the inverse). Substituting, the **NK Phillips curve** is:

$$\pi_t = \beta \mathbb{E}_t \pi_{t+1} + \kappa_y \hat y_t, \qquad \kappa_y = \kappa(\sigma + \psi(1+\eta)) > 0.$$

The key economic content: with forward-looking firms, current inflation depends on **expected future inflation** and the **output gap**. Demand-driven expansions raise inflation only insofar as they are expected to persist.

## 1.4 The Policy Block: Taylor Rule

The central bank sets the nominal rate according to a reaction function:

$$\hat R_t = \phi_\pi \pi_t + \phi_y \hat y_t + \varepsilon_t^R, \qquad \phi_\pi > 1,\ \phi_y \geq 0.$$

The condition $\phi_\pi > 1$ is the **Taylor principle**: the real rate must rise when inflation rises. This guarantees determinacy of the rational-expectations equilibrium.

## 1.5 Worked Example: Determinacy and the Expectation Trap

Consider the simplest closed model in real terms with $\beta = 0.99$, $\kappa_y = 0.02$ (sticky prices, $\theta \approx 0.75$), and a Taylor rule $\hat R_t = 1.5\, \pi_t$ with no output response.

The system in real terms ($r_t = \hat R_t - \pi_{t+1}$ with perfect foresight, $\pi_{t+1} = \pi_t$ in steady state):

$$c_t = c_{t+1} - r_t, \qquad \pi_t = \beta \pi_{t+1} + \kappa_y y_t, \qquad r_t = 1.5 \pi_t - \pi_{t+1}.$$

Substituting the IS equation forward and using $y_t = c_t$: solve for eigenvalues of the system matrix. The system is determinate because $\phi_\pi = 1.5 > 1$: a one-period-ahead sunspot/expectation shock dies out. If instead $\phi_\pi = 0.5 < 1$, the equilibrium becomes **indeterminate**: infinitely many paths satisfy the equations, and the model cannot be solved without an additional selection criterion — this is the formal meaning of "expectations management" failing.

**Numerical illustration:** with a cost-push shock $\varepsilon_t$ added to the Phillips curve, $\pi_t = \beta \mathbb{E}_t \pi_{t+1} + \kappa_y y_t + u_t$, the equilibrium response under the Taylor rule can be computed by the Blanchard–Kahn method: find the stable eigenvector, express jump variables $(y_t, \pi_t)$ as functions of state $(u_t)$ and the exogenous shock.

## 1.6 The RBC Benchmark: Kydland–Prescott

The original RBC model has the same household optimization but **flexible prices** ($\theta = 0$) and technology as the dominant shock:

$$Y_t = K_t^\alpha (A_t N_t)^{1-\alpha}, \qquad \log A_t = \rho_A \log A_{t-1} + \varepsilon_t.$$

Key predictions (Kydland–Prescott 1982; Backus–Kehoe–Kydland 1992):

1. Output, consumption, and hours are strongly procyclical; investment is more volatile than output.
2. The real interest rate and capital rental rate are procyclical.
3. The labor share of income is roughly acyclical.
4. Technology shocks account for a large share of business-cycle variance — later challenged by Galí (1999), who showed hours worked respond **too much** to technology in RBC models; the empirical response pattern (employment up strongly on technology news in some samples) favors NK explanations with monetary accommodation or news shocks.

The RBC model's virtue is microfoundational discipline: every parameter is tied to measurable quantities (discount factor from interest rates, capital share from national accounts, Frisch elasticity debated between 0.5 and 3).

## 1.7 Comparison: Where Each Tradition Wins

| Feature | RBC | New Keynesian |
|---|---|---|
| Price/wage flexibility | Flexible | Sticky ($\theta$, wage Calvo) |
| Monetary neutrality | Neutral even short-run | Non-neutral short-run |
| Dominant shocks | Technology | Monetary, cost-push, demand |
| Fits | Medium-run comovement | Inflation–output trade-off |
| Role of expectations | Moderate | Central (forward-looking NKPC) |
| Policy analysis | Limited | Taylor rule, ZLB, QE |

Modern practice: **the NK model is the workhorse**, but RBC shocks (technology, investment-specific, preference) are routinely added to NK-DSGE models, and financial frictions are layered on (Bernanke–Gertler–Gilchrist 1999) — see file 08.

## 1.8 Solving the Models

Two solution families:

1. **Perturbation (log-linearization):** accurate near the steady state; standard in Dynare. Order 1–2 perturbation is typical; higher orders capture risk premia and precautionary savings (Krusell–Smith style effects show up at order 3+).
2. **Nonlinear solution:** projection (collocation), sparse grids, or deep-learning solvers for occasionally binding constraints (ZLB) — see files 03, 12.

The judgment about which is "correct" is empirical: Smets–Wouters (2007) estimated a medium-scale NK-DSGE on US data and found that monetary policy shocks explain roughly 20–30% of output variance at short horizons, while technology, investment, and markup shocks matter at longer horizons. Christiano–Eichenbaum–Evans (2005) showed that **habit formation in consumption** and **variable capital utilization** are essential for matching impulse responses.

## 1.9 Implications for Asset Pricing

The business-cycle model is not an asset-pricing model, but it generates the state variables that matter:

- The **output gap** $\hat y_t$ and its persistence determine the timing of rate cuts → equity duration.
- The **natural rate** $r_t^*$ (the real rate that clears the goods market with flexible prices) is the object the central bank is implicitly estimating; mismeasurement of $r^*$ drives monetary-policy mistakes (Laubach–Williams 2003; Holston–Laubach–Williams).
- Expected future inflation paths from the NKPC feed breakeven inflation and term premium estimation (file 07).

A quant takeaway: treat the NK block as a **regime classifier** — when the model's implied gap is large positive with rising inflation, duration risk dominates; when the economy is at the ZLB with a liquidity trap, the relevant state variable switches to expected QE duration.

## 1.10 References

- Kydland, F. E. and Prescott, E. C. (1982), "Time to Build and Aggregate Fluctuations," *Econometrica* 50(6).
- Long, J. B. and Plosser, C. I. (1983), "Real Business Cycles," *JPE* 91(1).
- Calvo, G. A. (1983), "Staggered Prices in a Utility-Maximizing Framework," *JME* 12(3).
- Gali, J. (2015), *Monetary Policy, Inflation, and the Business Cycle*, 2nd ed., Princeton UP.
- Smets, F. and Wouters, R. (2007), "Shocks and Frictions in US Business Cycles," *AER* 97(3).
- Christiano, L. J., Eichenbaum, M., and Evans, C. L. (2005), "Nominal Rigidities and the Dynamic Effects of a Shock to Monetary Policy," *JPE* 113(1).
- Bernanke, B. S., Gertler, M., and Gilchrist, S. (1999), "The Financial Accelerator in a Quantitative Business Cycle Framework," *Handbook of Macroeconomics* 1C.
