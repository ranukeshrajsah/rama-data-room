---
domain_id: 55
title: Stochastic Processes and Dynamic Systems in Economics
department: Mathematical Economics
status: DRAFT COMPLETE
agent: dept6-math-econ
date: 2026-11-24
written: 2026-11-24
language: en
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/06_MATHEMATICAL_ECONOMICS/55_stochastic-processes-dynamic-systems.md
document_type: document
last_reviewed: 2026-11-24
---

# 55. Stochastic Processes and Dynamic Systems in Economics

## 1. Definition, Scope, Boundaries

Economic variables are uncertain: prices fluctuate, incomes vary, shocks hit economies. Stochastic processes model this uncertainty mathematically — random variables evolving over time. This treatise covers discrete-time processes (Markov chains, ARMA, GARCH), continuous-time processes (Brownian motion, Poisson, Itô calculus), and their applications to asset pricing, econometrics, macroeconomics, and dynamic stochastic general equilibrium. The deterministic dynamics of domain 52 are extended here by noise.

## 2. Historical Origins

- **Brown (1827), Bachelier (1900)**: Brownian motion — Bachelier's thesis on option pricing was the first stochastic model in finance.
- **Wiener (1923)**: rigorous mathematical treatment of Brownian motion.
- **Kolmogorov (1933)**: axiomatic probability — foundation for stochastic processes.
- **Markov (1906)**: Markov chains — applied to economic states (booms/busts, regimes).
- **Itô (1944), Stratonovich (1966)**: stochastic calculus — foundation of modern finance.
- **Black–Scholes (1973), Merton (1973)**: option pricing via stochastic calculus.
- **Engle (1982)**: ARCH — volatility clustering; Bollerslev (1986) GARCH.
- **Hamilton (1989)**: regime-switching models — Markov chains in macroeconometrics.

## 3. Core Concepts and Terminology

- **Stochastic process**: {X_t : t ∈ T} — collection of random variables indexed by time.
- **Markov property**: P(X_{t+1} | X_t, X_{t-1}, ...) = P(X_{t+1} | X_t) — memoryless.
- **Martingale**: E[X_{t+1} | F_t] = X_t — fair game; foundation of asset pricing (EMH).
- **Brownian motion (Wiener process)**: continuous-time process with independent Gaussian increments, W_0 = 0, Var(W_t) = t.
- **Itô integral**: ∫ f(X_t) dW_t — stochastic integration; Itô's lemma extends chain rule.
- **Stochastic differential equation (SDE)**: dX = μ(X,t)dt + σ(X,t)dW — drift + diffusion.
- **Stationarity**: distribution of X_t independent of t; **ergodicity**: time averages → ensemble averages.
- **ARMA/GARCH**: autoregressive moving average / generalized autoregressive conditional heteroskedasticity — discrete-time econometric processes.
- **Regime-switching**: Markov chain governing parameters — Hamilton's model.

## 4. Philosophical and Methodological Foundations

Stochastic processes embody the economist's recognition that uncertainty is not just risk (quantifiable probabilities) but genuine uncertainty (Knight 1921). The efficient-market hypothesis — prices follow martingales — is a strong claim that has been empirically challenged (bubbles, crashes, fat tails). Stochastic calculus (Itô) provides the mathematical language of continuous-time finance but assumes continuous paths — a simplification that fails at jumps (crashes, news). Markov chains capture regime-switching (booms/busts) but assume the number of regimes is known and fixed. Criticisms: Gaussian assumptions fail for fat tails; stationarity assumptions fail for structural breaks; representative-agent frameworks miss heterogeneity in expectations and risk.

## 5. Mathematical Foundations

- **Probability axioms**: Kolmogorov's axioms — sample space, σ-algebra, probability measure.
- **Conditional expectation**: E[X | F] — projection onto sub-σ-algebra; martingale property.
- **Markov chains**: transition matrix P, stationary distribution π (πP = π), ergodicity.
- **ARMA processes**: X_t = φ₁X_{t-1} + ... + φ_pX_{t-p} + ε_t + θ₁ε_{t-1} + ... + θ_qε_{t-q}; stationarity conditions on roots.
- **GARCH**: σ²_t = ω + αε²_{t-1} + βσ²_{t-1} — volatility clustering; α + β < 1 for covariance stationarity.
- **Brownian motion**: W_t ~ N(0,t), independent increments, continuous paths; quadratic variation [W]_t = t.
- **Itô's lemma**: for f(X_t) with dX = μdt + σdW: df = (∂f/∂t + μ∂f/∂x + ½σ²∂²f/∂x²)dt + σ∂f/∂x dW — the extra ½σ² term is the Itô correction.
- **Stochastic differential equations**: dX = μ(X,t)dt + σ(X,t)dW — drift-diffusion; solutions via Itô or Stratonovich calculus.
- **Fokker–Planck equation**: evolution of probability density p(x,t) for SDE — ∂p/∂t = −∂(μp)/∂x + ½∂²(σ²p)/∂x².
- **Regime-switching**: parameters switch according to Markov chain; Hamilton filter for estimation.

## 6. Core Principles

1. **Martingale property**: E[X_{t+1} | F_t] = X_t — foundation of efficient markets and risk-neutral pricing.
2. **Itô correction**: ½σ² term distinguishes Itô from ordinary calculus — crucial for option pricing.
3. **Volatility clustering**: GARCH captures persistence in volatility — ε²_t predicts σ²_{t+1}.
4. **Regime-switching**: parameters depend on hidden Markov state — booms/busts, crises.
5. **Stationarity vs. non-stationarity**: unit roots, cointegration — spurious regression problem.
6. **Fat tails**: Gaussian assumptions fail — Student-t, stable distributions, jumps.

## 7. Foundational Theories

- **Asset pricing**: efficient market hypothesis, CAPM, Black–Scholes — stochastic processes for prices.
- **Econometrics**: ARMA, GARCH, regime-switching — stochastic models for time series.
- **Macroeconomics**: DSGE with stochastic shocks — real business cycle, New Keynesian.
- **Finance**: stochastic volatility, jump-diffusion, rough volatility — advanced stochastic models.
- **Health economics**: epidemiological models (SIR) — stochastic disease dynamics.

## 8. Advanced Developments

- **Rough volatility**: Gatheral's rough Heston model — fractional Brownian motion for volatility.
- **Machine learning**: neural SDEs, deep learning for stochastic processes.
- **Bayesian econometrics**: particle filters, MCMC for state-space models.
- **High-frequency data**: realized volatility, microstructure noise.
- **Crypto/blockchain**: stochastic models for token prices, DeFi protocols.

## 9. Models, Assumptions, Frameworks

| Framework | Assumptions | Stochastic tool |
|---|---|---|
| Efficient markets | Martingale, rational expectations | Brownian motion |
| Black–Scholes | GBM, constant volatility, no arbitrage | Itô calculus |
| GARCH | Volatility clustering, ARCH effects | Discrete-time SDE |
| Regime-switching | Markov chain for parameters | Hamilton filter |
| DSGE | Stochastic shocks, rational expectations | Linear SDE |
| Epidemiology | SIR with stochastic transmission | Continuous-time Markov chain |

## 10. Formal Derivations (Sketches)

**Brownian motion properties.** W_t ~ N(0,t), independent increments, continuous paths. Quadratic variation: [W]_t = t (not zero — key difference from smooth functions). This makes Itô calculus necessary.

**Itô's lemma derivation.** For dX = μdt + σdW and f(X): df = f'(X)dX + ½f''(X)(dX)². Since (dX)² = σ²dt (because (dW)² = dt), df = (μf' + ½σ²f'')dt + σf'dW. The ½σ² term is the Itô correction — absent in ordinary calculus.

**Black–Scholes PDE.** Under risk-neutral measure, stock price dS = rS dt + σS dW. For option price V(S,t): dV = (∂V/∂t + rS∂V/∂S + ½σ²S²∂²V/∂S²)dt + σS∂V/∂S dW. No-arbitrage ⇒ V follows PDE: ∂V/∂t + ½σ²S²∂²V/∂S² + rS∂V/∂S − rV = 0. Solution for European call: C = S N(d₁) − Ke^{−rT} N(d₂), d₁ = [ln(S/K) + (r + σ²/2)T]/(σ√T), d₂ = d₁ − σ√T.

**GARCH(1,1).** σ²_t = ω + αε²_{t-1} + βσ²_{t-1}. Unconditional variance: σ̄² = ω/(1−α−β) if α+β < 1. Persistence: α+β close to 1 ⇒ high persistence (IGARCH when α+β = 1). Volatility clustering: large ε²_{t-1} ⇒ high σ²_t ⇒ large ε²_t.

**AR(1) stationarity.** X_t = φX_{t-1} + ε_t, ε_t ~ iid N(0,σ²). Stationary if |φ| < 1. Unconditional mean: μ = 0 (if no constant). Unconditional variance: γ₀ = σ²/(1−φ²). Autocorrelation: ρ_k = φ^k — exponential decay.

**Regime-switching (Hamilton).** Y_t = μ_{S_t} + ε_t, ε_t ~ N(0,σ²_{S_t}), S_t Markov chain with transition matrix P. Hamilton filter: predict probabilities, update with likelihood, iterate. Used for business-cycle dating (NBER recession indicator).

**Martingale and EMH.** If prices follow martingale: E[P_{t+1} | F_t] = P_t ⇒ E[return] = 0 (or r_f). This implies no predictable excess returns — efficient markets. Empirically challenged by bubbles, crashes, momentum, value effects.

## 11. Empirical Evidence

- **GARCH**: Engle (1982) ARCH for UK inflation; Bollerslev (1986) GARCH for financial returns — volatility clustering robustly documented.
- **Regime-switching**: Hamilton (1989) Markov switching for US GNP — recession/expansion regimes; business-cycle dating.
- **Unit roots**: Nelson–Plosser (1982) random walk hypothesis; Dickey–Fuller tests for unit roots; cointegration (Engle–Granger 1987).
- **Fat tails**: Mandelbrot (1963) stable distributions; Cont (2001) stylized facts — fat tails, volatility clustering, leverage effect.
- **High-frequency**: realized volatility (Andersen–Bollerslev 1998) — accurate volatility estimation from intraday data.

## 12. Research Methods and Measurement

- Discrete-time: ARMA, GARCH, regime-switching, state-space models.
- Continuous-time: SDEs, Itô calculus, Fokker–Planck.
- Econometric: maximum likelihood, GMM, Bayesian methods (particle filters).
- Simulation: Monte Carlo, bootstrap.
- Machine learning: neural networks, deep learning for stochastic processes.

## 13. Historical Case Studies

- **Bachelier (1900)**: first stochastic model for option pricing — Brownian motion.
- **Black–Scholes (1973)**: option pricing via stochastic calculus — revolutionized finance.
- **Engle (1982)**: ARCH — volatility clustering; Nobel Prize 2003.
- **Hamilton (1989)**: Markov switching — regime-switching in macroeconometrics.
- **Mandelbrot (1963)**: fat tails — challenged Gaussian assumptions.
- **Gatheral (2014)**: rough volatility — fractional Brownian motion for volatility.

## 14. Contemporary Applications

- **Asset pricing**: stochastic volatility, jump-diffusion, rough volatility.
- **Risk management**: VaR, expected shortfall — stochastic models for tail risk.
- **Monetary policy**: DSGE with stochastic shocks — central bank models.
- **Climate economics**: integrated assessment models with stochastic climate shocks.
- **Health economics**: epidemiological models (SIR) for pandemic policy.
- **Cryptocurrency**: stochastic models for token prices, DeFi protocols.

## 15. Institutions, Policies, Real-World Systems

Central banks use stochastic DSGE models; financial regulators use stochastic risk models (VaR, expected shortfall); Treasury uses stochastic debt sustainability models; environmental agencies use stochastic IAMs; health agencies use stochastic epidemiological models.

## 16. Competing Schools and Disagreements

- **Neoclassical**: stochastic processes + rational expectations.
- **Keynesian/Post-Keynesian**: fundamental uncertainty — stochastic models miss genuine uncertainty.
- **Behavioural**: prospect theory, loss aversion — challenges expected utility.
- **Complexity economics**: agent-based models — emergent stochastic behavior.
- **Ecological**: stochastic environmental shocks — climate uncertainty.

## 17. Limitations, Criticisms, Open Problems

- Gaussian assumptions fail for fat tails, jumps, crashes.
- Stationarity assumptions fail for structural breaks, regime changes.
- Continuous-time models assume continuous paths — fail at jumps.
- Representative-agent frameworks miss heterogeneity.
- Open problems: rough volatility, machine learning for stochastic processes, stochastic control under ambiguity, high-dimensional stochastic systems.

## 18. Interdisciplinary Connections

- **Physics**: statistical mechanics, stochastic processes, Brownian motion.
- **Engineering**: signal processing, control theory, Kalman filtering.
- **Biology**: population dynamics, epidemiology, evolution.
- **Computer science**: machine learning, neural networks, reinforcement learning.
- **Finance**: asset pricing, risk management, derivatives.

## 19. Future Research

- Rough volatility and fractional Brownian motion.
- Machine learning for stochastic processes (neural SDEs).
- Stochastic control under ambiguity (robust control).
- High-dimensional stochastic systems (HANK models).
- Stochastic epidemiological models for pandemic policy.

## 19b. Extended Worked Examples

**Example: AR(1) autocorrelation and half-life.** X_t = 0.9X_{t-1} + ε_t, ε ~ N(0,1). Stationary variance: γ₀ = 1/(1−0.81) = 5.26. Autocorrelation: ρ_k = 0.9^k — ρ₁ = 0.9, ρ₂ = 0.81, ρ₅ = 0.59. Half-life: 0.9^k = 0.5 ⇒ k = ln(0.5)/ln(0.9) ≈ 6.6 periods — shocks persist ~7 periods. This is typical for macro time series (GDP, consumption) — high persistence. For inflation: φ ≈ 0.3–0.5 — faster mean reversion.

**Example: GARCH(1,1) volatility clustering.** σ²_t = 0.01 + 0.1ε²_{t-1} + 0.85σ²_{t-1}. Unconditional variance: σ̄² = 0.01/(1−0.1−0.85) = 0.01/0.05 = 0.2 ⇒ σ̄ ≈ 45% annualized? In daily terms: σ̄² = 0.2 (daily variance) ⇒ σ̄ ≈ 45% daily — too high; typical daily equity σ ≈ 1% ⇒ σ̄² = 0.0001 ⇒ ω = 0.0001·(1−0.95) = 0.000005. Persistence α+β = 0.95 — high but stationary. After a large shock ε²_{t-1} = 0.01 (10% daily move): σ²_t = 0.000005 + 0.1·0.01 + 0.85·0.0001 = 0.000005 + 0.001 + 0.000085 = 0.00109 ⇒ σ_t ≈ 3.3% — volatility spikes 3× then decays slowly.

**Example: Itô's lemma for bond pricing.** Short rate dr = κ(θ−r)dt + σdW (Ornstein–Uhlenbeck). Bond price P(t,T) satisfies PDE: ∂P/∂t + κ(θ−r)∂P/∂r + ½σ²∂²P/∂r² − rP = 0. Solution: P(t,T) = A(t,T)e^{−B(t,T)r} where B = (1−e^{−κ(T−t)})/κ, A = [2κθ/σ²·ln(...)]... Vasicek model gives closed-form bond prices — foundation of fixed-income modeling.

**Example: regime-switching probabilities.** Hamilton model: recession prob P(S_t = rec | data). Filter: predict P(S_t = rec | I_{t-1}) = P_{11}·P(S_{t-1} = rec|I_{t-1}) + P_{21}·P(S_{t-1} = exp|I_{t-1}); update with likelihood ratio. During 2008: recession probability rose from ~10% to ~90% within months — real-time business-cycle dating. NBER recession indicator is smoother but only published with long lags.

## 19c. Additional Theory

**Martingale convergence and EMH.** Martingale convergence theorem: bounded martingale converges almost surely — foundation of efficient markets (prices can't be predicted). Strict local martingales (e.g., inverse Bessel) show EMH can fail — asset price bubbles possible. Empirical tests: variance ratio tests (Lo–MacKinlay 1988), runs tests, spectral analysis — mixed evidence; momentum and reversal effects challenge strict EMH.

**GARCH extensions.** EGARCH (Nelson 1991): log σ²_t = ω + α(|ε_{t-1}| − E|ε|) + βlog σ²_{t-1} — asymmetric response to positive/negative shocks (leverage effect). GJR-GARCH (Glosten–Jagannathan–Runkle 1993): σ²_t = ω + (α + γI(ε_{t-1}<0))ε²_{t-1} + βσ²_{t-1} — negative shocks increase volatility more. FIGARCH: long memory in volatility. These capture stylized facts better than basic GARCH.

**State-space models.** y_t = Z_t α_t + ε_t (measurement); α_{t+1} = T_t α_t + R_t η_t (transition). Kalman filter: recursive estimation of latent states α_t given observations y_t. Applications: nowcasting GDP (mixed-frequency), term structure estimation (Christensen–Diebold–Rudebusch), dynamic factor models (Stock–Watson), DSGE estimation (Smets–Wouters use Kalman filter).

**Stochastic discount factor (SDF).** m_{t+1} = β(C_{t+1}/C_t)^{−γ} — stochastic discount factor prices all assets: E[mR^i] = 1 for any return R^i. Hansen–Jagannathan bounds: maximum Sharpe ratio ≤ σ(m)/E[m] — volatility of SDF bounds risk premia. This unifies asset pricing: CAPM, APT, consumption CAPM are all special cases of SDF framework.

## 19d. Reading Guide by Application

For asset pricing: start with martingale/EMH → SDF → consumption CAPM → stochastic volatility models. For econometrics: ARMA → unit roots/cointegration → GARCH → state-space/Kalman. For macro: RBC/DSGE with AR(1) shocks → occasionally binding constraints → occasionally binding + heterogeneous agents. For finance regulation: VaR → Expected Shortfall → EVT tails. For epidemiology: deterministic SIR → stochastic SIR → agent-based SEIR. Each layer adds realism at the cost of tractability — the research frontier trades off between the two deliberately.

**Worked check: Ornstein–Uhlenbeck process.** dx = κ(θ−x)dt + σdW — mean-reverting diffusion. Solution: x_t = θ + (x_0−θ)e^{−κt} + σ∫₀^t e^{−κ(t−s)}dW_s. Stationary distribution: N(θ, σ²/(2κ)). Autocorrelation: Corr(x_t, x_{t+s}) = e^{−κs} — exponential decay with half-life ln2/κ. Used for interest rates (Vasicek), commodity prices, exchange rates. With κ = 0.5, θ = 0.05, σ = 0.01: half-life ≈ 1.4 years; stationary std ≈ 0.01/√1 = 0.01 (1%).

**Worked check: Poisson process for arrivals.** Events arrive at rate λ per unit time; N(t) ~ Poisson(λt). Inter-arrival times exponential with mean 1/λ. Used in queueing models of markets (order arrivals in limit order books), search models (job offer arrivals), and credit risk (default intensity). Superposition of independent Poisson processes is Poisson — foundation of Poisson regression in econometrics for count data (patents, trades, defaults).

**Worked check: compound Poisson with jumps.** Merton (1976) jump-diffusion: dS/S = μdt + σdW + (J−1)dN where N is Poisson process (jump intensity λ) and J is lognormal jump size. Adds crash risk to Black–Scholes — implied volatility smile emerges naturally. Used for option pricing under jump risk and credit default modeling.

## 20. Synthesis

Stochastic processes are the mathematical language of uncertainty in economics: they model how prices fluctuate, incomes vary, and shocks propagate through economies. Brownian motion and Itô calculus provide the foundation of continuous-time finance; Markov chains capture regime-switching; ARMA/GARCH capture discrete-time dynamics; regime-switching captures structural breaks. The efficient-market hypothesis — prices follow martingales — is empirically challenged but remains a benchmark. Modern economics extends stochastic processes via rough volatility, machine learning, and agent-based models, but the core — stochastic processes, martingales, Itô calculus, GARCH, regime-switching — remains the indispensable toolkit of quantitative economics under uncertainty.

## Extended Analysis

### Brownian Motion and Itô Calculus: The Mathematics of Continuous-Time Finance

Brownian motion (Wiener process) is the mathematical model of continuous-time random fluctuations: it is a continuous-time stochastic process with independent, normally distributed increments, continuous paths, and variance proportional to time. It is the foundation of continuous-time finance: stock prices are modeled as geometric Brownian motion (GBM), where log-prices follow Brownian motion with drift; interest rates follow mean-reverting processes (Ornstein-Uhlenbeck); and volatility follows stochastic volatility models.

Itô calculus extends classical calculus to stochastic processes: the Itô lemma states that for a function f(t, X_t) of a stochastic process X_t, the differential df includes an additional term (1/2)·f''·d⟨X⟩_t that accounts for the quadratic variation of Brownian motion. This correction term is crucial: it means that functions of stochastic processes do not satisfy the usual chain rule — d(f(X)) ≠ f'(X)·dX — and it underlies the Black-Scholes option-pricing formula and all continuous-time asset-pricing models.

### Martingales and the Efficient Market Hypothesis

A martingale is a stochastic process where the expected future value equals the current value: E[X_{t+1} | F_t] = X_t, where F_t is the information set at time t. Martingales are the mathematical formalization of the efficient-market hypothesis: if prices follow a martingale, then price changes are unpredictable, and no trading strategy can earn excess returns — the market is "efficient" in the sense that prices reflect all available information.

The martingale property has profound implications: it implies that the best forecast of tomorrow's price is today's price (random walk), that technical analysis cannot beat the market (no predictable patterns), and that asset prices equal present values of expected future payoffs (under risk-neutral pricing). Empirical tests of the martingale hypothesis find mixed results: returns are approximately uncorrelated at short horizons (consistent with martingales) but exhibit volatility clustering, fat tails, and long-memory effects that violate the independence assumptions of simple random walks.

### Regime-Switching and Structural Breaks

Regime-switching models (Hamilton, 1989) allow stochastic processes to switch between different states — expansions and recessions, bull and bear markets, high and low volatility regimes. The Markov-switching model assumes that the process follows different dynamics in different regimes, with transition probabilities governing the probability of switching. This framework captures structural breaks, nonlinear dynamics, and state-dependent behavior that linear models miss.

Applications include: business-cycle dating (the NBER recession indicator can be modeled as a Markov-switching process), asset pricing (equity premium varies with the business cycle), and monetary policy (the effectiveness of policy depends on whether the economy is in a normal or crisis regime). The regime-switching framework is particularly important for understanding crises: financial crises are not just large shocks but regime changes — the economy switches from a stable regime to a fragile one, and the dynamics of adjustment differ fundamentally from normal times.
