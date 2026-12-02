---
title: "Quantitative & Applied Models — Equations & Models Archive"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/26_EQUATIONS_AND_MODELS/quantitative_applied.md
document_type: document
last_reviewed: 2026-11-30
formula: "Consumption Euler: σ·Δc_t = E_t[σ·Δc_{t+1} − (i_t − E_tπ_{t+1} − r_t)]; NKPC: π_t = βE_tπ_{t+1} + κx_t; Taylor rule: i_t = r_t + φ_ππ_t + φ_xx_t."
variables: "c_t = log consumption; i_t = nominal interest rate; π_t = inflation; r_t = natural rate; x_t = output gap; σ = inverse intertemporal elasticity; κ = price rigidity parameter; β = discount factor."
units: "Variables in logs or deviations from steady state; rates in percent; σ, κ, φ dimensionless."
assumptions: "Rational expectations; Calvo pricing (sticky prices); Taylor rule; complete markets; representative agent; log-linearized around steady state."
origin: "Kydland–Prescott (1982) RBC; Christiano–Eichenbaum–Evans (2005), Smets–Wouters (2007) NK DSGE."
interpretation: "Household optimizes consumption/saving subject to budget constraint; firms set prices with nominal rigidity; central bank follows Taylor rule. Three equations determine output, inflation, interest rate."
applications: "Monetary policy analysis, central bank models (Fed, ECB, BoE), inflation forecasting, welfare analysis."
limitations: "Representative agent — misses heterogeneity; rational expectations questioned; Calvo pricing is reduced-form; parameters calibrated, not estimated; misses financial frictions (pre-2008) and occasionally binding constraints (zero lower bound)."
extensions: "HANK (heterogeneous agents); financial frictions (Gertler–Karadi); occasionally binding constraints; learning; robust control; machine learning (deep learning DSGE)."
numerical_example: "σ = 1, β = 0.99, κ = 0.15, φ_π = 1.5, φ_x = 0.5. Positive demand shock: x_t = +1%. NKPC: π_t = 0.99·E_tπ_{t+1} + 0.15·1 = 0.99E_tπ_{t+1} + 0.15. Taylor rule: i_t = r_t + 1.5π_t + 0.5·1. If r_t = 0: solve forward — π_t ≈ 0.15/(1−0.99·1) = 15%? No — solve properly: guess π constant: π = 0.99π + 0.15 ⇒ 0.01π = 0.15 ⇒ π = 15% — too high; actual solution involves dynamics. Taylor rule with φ_π = 1.5 stabilizes: i rises, demand falls. Full solution requires solving linear rational expectations system "
---
# Quantitative & Applied Models — Equations & Models Archive

Scope: DSGE models, asset pricing, portfolio theory, risk management, input-output analysis, social accounting matrices, cost-benefit analysis, and environmental valuation. All formulas assume standard conventions. **Every model is conditional on its assumptions; none is a universal law.**

---

## 1. DSGE Core Equations (New Keynesian)

**Formula:** Consumption Euler: σ·Δc_t = E_t[σ·Δc_{t+1} − (i_t − E_tπ_{t+1} − r_t)]; NKPC: π_t = βE_tπ_{t+1} + κx_t; Taylor rule: i_t = r_t + φ_ππ_t + φ_xx_t.

**Variables:** c_t = log consumption; i_t = nominal interest rate; π_t = inflation; r_t = natural rate; x_t = output gap; σ = inverse intertemporal elasticity; κ = price rigidity parameter; β = discount factor.

**Units:** Variables in logs or deviations from steady state; rates in percent; σ, κ, φ dimensionless.

**Assumptions:** Rational expectations; Calvo pricing (sticky prices); Taylor rule; complete markets; representative agent; log-linearized around steady state.

**Origin:** Kydland–Prescott (1982) RBC; Christiano–Eichenbaum–Evans (2005), Smets–Wouters (2007) NK DSGE.

**Interpretation:** Household optimizes consumption/saving subject to budget constraint; firms set prices with nominal rigidity; central bank follows Taylor rule. Three equations determine output, inflation, interest rate.

**Applications:** Monetary policy analysis, central bank models (Fed, ECB, BoE), inflation forecasting, welfare analysis.

**Limitations:** Representative agent — misses heterogeneity; rational expectations questioned; Calvo pricing is reduced-form; parameters calibrated, not estimated; misses financial frictions (pre-2008) and occasionally binding constraints (zero lower bound).

**Extensions:** HANK (heterogeneous agents); financial frictions (Gertler–Karadi); occasionally binding constraints; learning; robust control; machine learning (deep learning DSGE).

**Numerical example:** σ = 1, β = 0.99, κ = 0.15, φ_π = 1.5, φ_x = 0.5. Positive demand shock: x_t = +1%. NKPC: π_t = 0.99·E_tπ_{t+1} + 0.15·1 = 0.99E_tπ_{t+1} + 0.15. Taylor rule: i_t = r_t + 1.5π_t + 0.5·1. If r_t = 0: solve forward — π_t ≈ 0.15/(1−0.99·1) = 15%? No — solve properly: guess π constant: π = 0.99π + 0.15 ⇒ 0.01π = 0.15 ⇒ π = 15% — too high; actual solution involves dynamics. Taylor rule with φ_π = 1.5 stabilizes: i rises, demand falls. Full solution requires solving linear rational expectations system — typically done by perturbation methods (log-linearization).

---

## 2. CAPM (Capital Asset Pricing Model)

**Formula:** E[R_i] = R_f + β_i(E[R_m] − R_f), where β_i = Cov(R_i, R_m)/Var(R_m).

**Variables:** E[R_i] = expected return on asset i; R_f = risk-free rate; β_i = beta (systematic risk); E[R_m] = expected market return; R_m = market return.

**Units:** Rates in percent or decimal; β dimensionless.

**Assumptions:** Investors mean-variance optimizers; homogeneous expectations; perfect capital markets; no transaction costs; no taxes; single-period or myopic.

**Origin:** Sharpe (1964), Lintner (1965), Mossin (1966); builds on Markowitz (1952).

**Interpretation:** Only systematic risk (β) is priced — idiosyncratic risk diversified away. Assets with higher β earn higher expected returns. Security market line: E[R] = R_f + β(E[R_m] − R_f).

**Applications:** Asset pricing, portfolio management, cost of equity estimation, capital budgeting (WACC).

**Limitations:** Empirically weak — fails for small caps, value stocks (Fama–French 1993); assumes beta constant; ignores liquidity, taxes, transaction costs; single-factor model insufficient.

**Extensions:** Fama–French three-factor model (SMB, HML); Carhart four-factor (momentum); APT (arbitrage pricing theory); conditional CAPM; intertemporal CAPM (Merton 1973).

**Numerical example:** R_f = 2%, E[R_m] = 8%, market risk premium = 6%. Stock A: β = 1.2 ⇒ E[R_A] = 2 + 1.2·6 = 9.2%. Stock B: β = 0.8 ⇒ E[R_B] = 2 + 0.8·6 = 6.8%. If Stock A earns 12%: α = 12 − 9.2 = 2.8% (abnormal return — either mispriced or model misspecified). β estimation: regress R_i on R_m — slope = β. E.g., Cov(R_i,R_m) = 0.04, Var(R_m) = 0.02 ⇒ β = 2 — high systematic risk.

---

## 3. APT (Arbitrage Pricing Theory)

**Formula:** E[R_i] = R_f + Σ_k β_{ik}(E[F_k] − R_f), where F_k = factor k, β_{ik} = sensitivity of asset i to factor k.

**Variables:** R_i = return on asset i; R_f = risk-free rate; F_k = k-th factor return; β_{ik} = factor loading; k = number of factors.

**Units:** Rates in percent or decimal; β dimensionless.

**Assumptions:** No arbitrage; factors cannot be diversified away; linear factor structure; investors can hold well-diversified portfolios.

**Origin:** Ross (1976) *The arbitrage theory of capital asset pricing*.

**Interpretation:** Expected returns depend on multiple systematic risk factors (not just market). Fama–French factors: market, SMB (size), HML (value); Carhart adds momentum.

**Applications:** Asset pricing, portfolio management, risk decomposition, factor investing.

**Limitations:** Factor selection is subjective; factors may be proxies for other risks; no-arbitrage is weaker than equilibrium; empirical factors may be data-mined.

**Extensions:** Fama–French five-factor (adds profitability, investment); q-factor model (Hou–Xue–Zhang); machine-learning factor discovery.

**Numerical example:** Three-factor model: E[R] = 2 + β_M·6 + β_SMB·3 + β_HML·4. Stock with β_M = 1, β_SMB = 0.5, β_HML = −0.3: E[R] = 2 + 6 + 1.5 − 1.2 = 8.3%. If stock is small-cap value (high SMB, high HML): β_SMB = 0.8, β_HML = 0.5 ⇒ E[R] = 2 + 6 + 2.4 + 2.0 = 12.4% — higher expected return for higher factor exposures.

---

## 4. Black–Scholes Option Pricing

**Formula:** C = S·N(d₁) − K·e^{−rT}·N(d₂), where d₁ = [ln(S/K) + (r + σ²/2)T]/(σ√T), d₂ = d₁ − σ√T.

**Variables:** C = European call option price; S = stock price; K = strike price; r = risk-free rate; T = time to expiration; σ = volatility; N = standard normal CDF.

**Units:** C, S, K in currency; r, σ in decimal (per year); T in years.

**Assumptions:** European options; no dividends; constant volatility; risk-free rate constant; no transaction costs; continuous trading; lognormal stock returns; no arbitrage.

**Origin:** Black–Scholes (1973), Merton (1973); Nobel Prize 1997.

**Interpretation:** Option price = present value of expected payoff under risk-neutral measure. Delta hedging eliminates risk — option can be replicated by stock + bond portfolio.

**Applications:** Derivatives pricing, risk management, hedging, volatility trading, real options (investment under uncertainty).

**Limitations:** Assumes constant volatility — empirically volatility is stochastic (smile/skew); assumes continuous trading — fails at jumps; ignores early exercise (European only); ignores dividends (extendable); assumes lognormal returns — fat tails.

**Extensions:** Black–Scholes with dividends; American options (binomial trees); stochastic volatility (Heston 1993); jump-diffusion (Merton 1976); rough volatility (Gatheral 2014).

**Numerical example:** S = $100, K = $100, r = 5%, T = 1 year, σ = 20%. d₁ = [ln(1) + (0.05 + 0.04/2)·1]/(0.2·1) = [0 + 0.07]/0.2 = 0.35. d₂ = 0.35 − 0.2 = 0.15. N(d₁) = N(0.35) ≈ 0.637, N(d₂) = N(0.15) ≈ 0.560. C = 100·0.637 − 100·e^{−0.05}·0.560 = 63.7 − 100·0.951·0.560 = 63.7 − 53.3 = $10.4. If σ rises to 30%: d₁ = [0.05 + 0.045]/0.3 = 0.317, d₂ = 0.017; N(d₁) ≈ 0.624, N(d₂) ≈ 0.507; C = 62.4 − 100·0.951·0.507 = 62.4 − 48.2 = $14.2 — higher volatility increases option value.

---

## 5. Portfolio Optimization (Mean–Variance)

**Formula:** min_w w'Σw s.t. w'μ = μ_p, w'1 = 1 (minimum variance for target return); or max_w w'μ − (γ/2)w'Σw (mean-variance utility).

**Variables:** w = portfolio weights; μ = expected returns vector; Σ = covariance matrix; μ_p = target return; γ = risk aversion.

**Units:** w dimensionless; μ, μ_p in percent or decimal; Σ in squared returns; objective in returns squared.

**Assumptions:** Investors mean-variance optimizers; returns jointly normal or elliptical; no transaction costs; frictionless markets; single-period.

**Origin:** Markowitz (1952) *Portfolio Selection*; Tobin (1958) separation theorem.

**Interpretation:** Optimal portfolio balances expected return and variance. Efficient frontier: set of portfolios maximizing return for given risk. Tangency portfolio with risk-free asset maximizes Sharpe ratio.

**Applications:** Asset allocation, pension funds, mutual funds, risk management, capital budgeting.

**Limitations:** Requires estimating μ and Σ — estimation error large; assumes normality — fat tails; ignores transaction costs, taxes, liquidity; single-period (ignores intertemporal hedging).

**Extensions:** Black–Litterman model (Bayesian shrinkage); robust optimization (uncertainty in μ, Σ); downside risk measures; intertemporal portfolio choice (Merton 1969/1971); factor models for Σ.

**Numerical example:** Two assets: Stock A: μ_A = 10%, σ_A = 20%; Bond B: μ_B = 4%, σ_B = 5%; correlation ρ = 0.2. Covariance: σ_AB = 0.2·0.2·0.05 = 0.002. Portfolio with w_A = 0.5, w_B = 0.5: μ_p = 0.5·10 + 0.5·4 = 7%; σ²_p = 0.25·0.04 + 0.25·0.0025 + 2·0.25·0.002 = 0.01 + 0.000625 + 0.001 = 0.011625 ⇒ σ_p = 10.8%. Minimum variance: w_A* = (σ²_B − σ_AB)/(σ²_A + σ²_B − 2σ_AB) = (0.0025 − 0.002)/(0.04 + 0.0025 − 0.004) = 0.0005/0.0385 = 0.013 — mostly bonds. Tangency portfolio (with R_f = 2%): maximize Sharpe ratio — higher equity weight than minimum variance.

---

## 6. Value at Risk (VaR)

**Formula:** VaR_α = −inf{x : P(L ≤ x) ≥ α} (parametric: VaR = −(μ + z_α·σ) for normal; historical simulation: percentile of losses; parametric VaR = z_α·σ).

**Variables:** VaR = value at risk; α = confidence level (e.g., 99%); L = loss; z_α = standard normal quantile; μ = mean return; σ = standard deviation.

**Units:** Currency or percent of portfolio value.

**Assumptions:** Parametric: normal distribution of returns; historical simulation: past distribution representative; constant volatility (or modeled); no regime changes.

**Origin:** J.P. Morgan RiskMetrics (1994); Basel Accords (1996+) for regulatory capital.

**Interpretation:** Maximum loss over horizon at confidence level α. VaR(99%, 1-day) = loss exceeded only 1% of days. Simple but incomplete — doesn't capture tail shape beyond quantile.

**Applications:** Risk management, regulatory capital (Basel), trading desk limits, portfolio risk measurement.

**Limitations:** Not subadditive (not coherent risk measure) — may discourage diversification; assumes normality (underestimates tail risk); doesn't capture liquidity risk, model risk; single number insufficient for tail risk.

**Extensions:** Expected Shortfall (ES) / Conditional VaR (CVaR) — coherent risk measure; filtered historical simulation (GARCH + empirical); extreme value theory (EVT) for tails; coherent risk measures (Artzner et al. 1999).

**Numerical example:** Portfolio value $100M, daily returns ~ N(0, 1%), 99% VaR: z_{0.99} = 2.33 ⇒ VaR = −(0 + 2.33·0.01)·100M = −$2.33M — 99% confident loss won't exceed $2.33M in a day. But 2008 crisis: daily losses exceeded $5M+ — VaR underestimated due to fat tails and volatility clustering. Expected Shortfall: ES(99%) = E[L | L > VaR] ≈ 2.67%·$100M = $2.67M — captures average tail loss beyond VaR.

---

## 7. Input–Output Model (Leontief)

**Formula:** x = Ax + f, solution x = (I − A)^{-1}f, where x = gross output vector, A = technical coefficient matrix, f = final demand vector.

**Variables:** x = vector of gross outputs by sector; A = matrix of input coefficients (a_ij = input of i per unit output of j); f = final demand vector; I = identity matrix.

**Units:** x, f in currency or physical units; A dimensionless (input per unit output).

**Assumptions:** Fixed coefficients (no substitution); linear technology; no economies/diseconomies of scale; single production technology per sector; no joint production.

**Origin:** Leontief (1936) dissertation; Nobel Prize 1973; applied to US economy (1941).

**Interpretation:** Total output = intermediate inputs + final demand. Inverse (I−A)^{-1} gives total requirements — direct + indirect effects of final demand changes. Multipliers measure economy-wide impact.

**Applications:** National accounts, impact analysis (e.g., effect of $1B infrastructure spending on GDP), trade policy (tariff effects), environmental accounting (emissions embodied in trade).

**Limitations:** Fixed coefficients — no substitution; static (no dynamics); aggregate (no firm heterogeneity); assumes no economies of scale; data-intensive.

**Extensions:** Dynamic input-output (capacity constraints); regional input-output; environmentally extended IO (EEIO); hybrid IO-LCA; CGE models (allow substitution).

**Numerical example:** Two-sector economy: Agriculture (A) and Manufacturing (M). A needs 0.2 units A + 0.4 units M per unit output; M needs 0.5 units A + 0.1 units M per unit output. A = [[0.2, 0.5],[0.4, 0.1]] (rows = input, columns = output sector). Final demand f = (10, 20). (I−A) = [[0.8, −0.5],[−0.4, 0.9]], det = 0.72−0.2 = 0.52. (I−A)^{-1} = (1/0.52)[[0.9, 0.5],[0.4, 0.8]]. x_A = (1/0.52)(0.9·10 + 0.5·20) = (1/0.52)(19) ≈ 36.5; x_M = (1/0.52)(0.4·10+0.8·20) = (1/0.52)(20) ≈ 38.5. Total output exceeds final demand due to intermediate inputs. Type I output multiplier for M: total output / final demand = 38.5/20 ≈ 1.9 — $1 of M final demand requires $1.90 of total M output.

---

## 8. Social Accounting Matrix (SAM)

**Formula:** SAM is a square matrix where rows = receipts, columns = expenditures; each cell T_ij = payment from account j to account i; row sums = total receipts, column sums = total expenditures; accounting identity: row sums = column sums for each account.

**Variables:** T_ij = transaction from account j to account i; accounts = factors, institutions, activities, commodities.

**Units:** Currency (typically millions or billions).

**Assumptions:** Double-entry bookkeeping; complete coverage of economic transactions; consistent classification of accounts; no statistical discrepancies (or accounted for).

**Origin:** Stone (1942) *Definition of the cost of living*; Pyatt–Round (1985) SAM multipliers.

**Interpretation:** Circular flow of income — households supply factors to firms, receive income, spend on goods; firms produce goods, pay factors, receive revenue. SAM captures all transactions in matrix form.

**Applications:** Multiplier analysis (Type I/II SAM multipliers), poverty analysis (impact of growth on poor), CGE model calibration, development planning.

**Limitations:** Static (no dynamics); aggregate (no microdata unless microsimulation); assumes fixed coefficients (in basic SAM); data-intensive; classification choices affect results.

**Extensions:** Dynamic SAM; microsimulation SAM (integrated with household surveys); CGE-SAM (allow substitution); environmental SAM (natural resource accounts).

**Numerical example:** Simple 3-account SAM: Factors (F), Households (H), Firms (F). Firms pay factors $100 (wages), factors pay households $100 (income), households spend $80 on goods, save $20. Firms receive $80 from households (revenue). SAM matrix (rows = receipts, columns = expenditures):

| | Factors | Households | Firms |
|---|---|---|---|
| Factors | 0 | 0 | 100 |
| Households | 100 | 0 | 0 |
| Firms | 0 | 80 | 0 |

Check: row sums = column sums: Factors: row 100 = col 100 ✓; Households: row 100 = col 100 ✓; Firms: row 80 = col 80 ✓. Type I multiplier: if firms' final demand increases by $10, income to households increases by $10 (direct) + induced consumption... SAM multipliers capture circular flow.

---

## 9. Cost–Benefit Analysis (CBA)

**Formula:** NPV = Σ_t B_t/(1+r)^t − Σ_t C_t/(1+r)^t, where B_t = benefits in year t, C_t = costs in year t, r = discount rate, t = year.

**Variables:** NPV = net present value; B_t = benefits; C_t = costs; r = discount rate (social or private); t = time period.

**Units:** Currency (present value).

**Assumptions:** Benefits and costs measurable in monetary terms; discount rate reflects social time preference; project lifespan finite; no option value or externalities (or included); distributional effects accounted for.

**Origin:** Dupuit (1844) for public works; formalized by Boardman et al. (1996) *Cost-Benefit Analysis*.

**Interpretation:** Project worthwhile if NPV > 0 — benefits exceed costs in present value terms. Discount rate choice critical — higher r favors short-term projects, lower r favors long-term (e.g., climate).

**Applications:** Public investment (infrastructure, education, health), environmental policy (carbon pricing), regulatory analysis, development project appraisal.

**Limitations:** Monetization of non-market goods difficult; discount rate controversial (Stern vs. Nordhaus); distributional weights needed; ignores option value, irreversibility; assumes certainty (or risk-adjusted).

**Extensions:** Social discount rate (declining over time); distributional weighting; real options analysis; cost-effectiveness analysis (when benefits not monetizable); multi-criteria analysis.

**Numerical example:** Project: initial cost $100M, benefits $20M/year for 10 years, r = 5%. NPV = −100 + Σ_{t=1}^{10} 20/(1.05)^t = −100 + 20·[(1−1.05^{−10})/0.05] = −100 + 20·7.72 = −100 + 154.4 = $54.4M > 0 — project worthwhile. If r = 10%: NPV = −100 + 20·6.14 = −100 + 122.8 = $22.8M — still positive but smaller. If benefits are $15M/year: NPV = −100 + 15·7.72 = −100 + 115.8 = $15.8M at 5%; −100 + 15·6.14 = −7.9M at 10% — negative at higher discount rate. Discount rate choice critical.

---

## 10. Hedonic Pricing Model

**Formula:** P_i = β₀ + Σ_k β_k X_{ik} + ε_i, where P_i = price of good i, X_{ik} = characteristics of good i (e.g., square footage, school quality, air quality), β_k = implicit price of characteristic k.

**Variables:** P_i = price of good i (e.g., house); X_{ik} = k-th characteristic; β_k = marginal price of characteristic; ε_i = error term.

**Units:** P in currency; X in units of characteristic; β_k in currency per unit characteristic.

**Assumptions:** Competitive markets; characteristics measurable; no omitted characteristics correlated with included ones; linear (or log-linear) functional form; equilibrium prices reflect marginal willingness to pay.

**Origin:** Ridker (1967) for air quality; Rosen (1974) *Hedonic prices and implicit markets*; formalized by Rosen (1979).

**Interpretation:** Price of differentiated good = sum of implicit prices of characteristics. Estimates willingness to pay for non-market goods (e.g., air quality, school quality, crime rates) via housing prices.

**Applications:** Environmental valuation (air quality, water quality), real estate economics, labor economics (wage hedonic for job amenities), consumer theory.

**Limitations:** Omitted variable bias (neighborhood quality, school quality); endogeneity (characteristics may affect prices and vice versa); functional form sensitivity; assumes equilibrium — fails if markets thin or distorted.

**Extensions:** Instrumental variables (for endogenous characteristics); spatial econometrics (spatial dependence); quantile regression (heterogeneous preferences); nonparametric hedonic models.

**Numerical example:** Housing prices: P = 50,000 + 200·sqft + 5,000·school_rating + 10,000·crime_rate_reduction + ε. Estimate via OLS: if coefficient on school_rating = $5,000 per point, implies households pay $5,000 more for each additional point of school quality. Air quality: if coefficient on PM2.5 reduction = −$500 per μg/m³ (negative — lower pollution increases price), implies willingness to pay $500 per μg/m³ reduction. Hedonic pricing used to value environmental amenities when markets for them don't exist.

---

*End of quantitative & applied models. See also: `micro_foundations.md`, `macro_models.md`, `trade_finance.md`, `econometrics_methods.md`.*
