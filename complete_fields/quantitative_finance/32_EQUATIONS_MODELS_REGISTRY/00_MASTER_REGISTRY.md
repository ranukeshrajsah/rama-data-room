---
title: "Equations and Models Registry — Master Catalog"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/00_MASTER_REGISTRY.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass complete)"
scope: "Every major quantitative finance equation and model, cataloged with formula, assumptions, when-to-use guidance, limitations, and canonical reference."
---
# Equations and Models Registry — Master Catalog

**Status:** Deep (first pass complete)
**Scope:** Every major quantitative finance equation and model, cataloged with formula, assumptions, when-to-use guidance, limitations, and canonical reference.

This registry is the corpus's canonical reference for mathematical objects. Each entry gives: the model's name, its governing equation(s) in LaTeX, its assumptions, its domain of applicability, its principal limitations, and its canonical citation. Detailed derivations live in the corresponding knowledge divisions; this file is the index and quick-reference.

---

## 1. How to Use This Registry

- **Search by model name** using the alphabetical index in §12.
- **Search by asset class** using §13.
- **Search by mathematical technique** (PDE, SDE, optimization, econometrics) using §14.
- **Compare models** using `40_COMPARATIVE_ANALYSIS/`.
- **See worked numerical examples** in `35_WORKED_EXAMPLES/`.

### 1.1 Expanded Topic Files (added 2026-12)

This directory also contains deep-dive topic files that expand the per-model entries above:

- `09_RATES_VOL_MODELS_ADVANCED.md` — full SABR dynamics + Hagan formula, SVI/SSVI, shifted SABR, quadratic Gaussian.
- `10_LOCAL_VOL_ROUGH_VOL.md` — Dupire local vol, rBergomi rough volatility, Markov-functional models.
- `11_LMM_CHEYETTE_MARKOV.md` — LMM with SABR dynamics, Cheyette HJM-consistent model, Markov-SV.
- `12_CREDIT_DEFAULT_MODELS_DEEP.md` — Leland structural model, reduced-form intensity, Gaussian/t/Clayton copulas, fire-sale contagion.
- `13_PORTFOLIO_RISK_MODELS_DEEP.md` — HRP, NCO, spectral risk measures, expectiles, ERC/HERC.
- `14_TAIL_RISK_VAS_MODELS.md` — EVT (GEV/POT), filtered historical simulation, copula-GARCH.
- `15_MICROSTRUCTURE_INFO_MODELS.md` — Glosten–Milgrom, Kyle, Roll spread estimator, Hasbrouck information share.
- `16_LOB_HAWKES_PROPAGATOR.md` — VPIN, Hawkes processes, LOB queue models, propagator model.
- `17_ASSET_PRICING_ADVANCED.md` — habits, long-run risks, Epstein–Zin, rare disasters, intermediary and behavioral AP.

Pairwise shootouts live in `../40_COMPARATIVE_ANALYSIS/` (files `03`–`12`).

---

## 2. Asset Pricing Models

### 2.1 Capital Asset Pricing Model (CAPM)

**Formula:**
$$E[R_i] - R_f = \beta_i \left(E[R_m] - R_f\right), \quad \beta_i = \frac{\mathrm{Cov}(R_i, R_m)}{\mathrm{Var}(R_m)}$$

**Assumptions:** Single-period mean–variance investors; no transaction costs; homogeneous expectations; all assets priced by systematic risk only; market portfolio is mean–variance efficient.

**When to use:** First-pass cost-of-equity estimates; teaching; baseline for factor models.

**Limitations:** Empirically weak (Fama–French 1992, 1993); beta estimated with error; ignores size, value, momentum; assumes linearity.

**Canonical reference:** Sharpe (1964), "Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk," *Journal of Finance* 19(3), 425–442; Lintner (1965); Mossin (1966).

### 2.2 Arbitrage Pricing Theory (APT)

**Formula:**
$$E[R_i] = r_f + \sum_{k=1}^{K} \beta_{ik} \lambda_k$$

where $\lambda_k$ is the risk premium of factor $k$.

**Assumptions:** No arbitrage; factors span systematic risk; residuals are diversifiable.

**When to use:** Multi-factor extensions of CAPM; theoretical foundation for factor investing.

**Limitations:** Factor identification is ex post; no unique factor set; requires large cross-sections.

**Canonical reference:** Ross (1976), "The Arbitrage Theory of Capital Asset Pricing," *Journal of Economic Theory* 13(3), 341–360.

### 2.3 Fama–French Three-Factor Model

**Formula:**
$$E[R_i] - R_f = \alpha_i + \beta_i (E[R_m]-R_f) + s_i SMB + h_i HML + \varepsilon_i$$

**Assumptions:** Size (SMB) and value (HML) factors capture systematic risk omitted by CAPM.

**When to use:** Empirical asset pricing; factor decomposition; cost-of-equity in practice.

**Limitations:** Factors are not traded portfolios in the strict APT sense; post-1973 sample dependence; data-mining concerns (Harvey–Liu–Zhu 2016).

**Canonical reference:** Fama and French (1993), "Common Risk Factors in the Returns on Stocks and Bonds," *Journal of Financial Economics* 33(1), 3–56; Fama and French (2015), "A Five-Factor Asset Pricing Model," *Journal of Financial Economics* 116(1), 1–22.

### 2.4 Consumption-Based Asset Pricing (CCAPM)

**Formula (Euler equation):**
$$E_t\left[\beta \frac{u'(C_{t+1})}{u'(C_t)} R_{i,t+1}\right] = 1$$

**Assumptions:** Representative agent with power/CRRA utility; complete markets or spanned payoffs.

**When to use:** Theoretical foundation; connecting macro to asset prices.

**Limitations:** Equity premium puzzle (Mehra–Prescott 1985); habit/long-run risk extensions needed.

**Canonical reference:** Lucas (1978), "Asset Prices in an Exchange Economy," *Econometrica* 46(6), 1429–1445; Breeden (1979); Mehra and Prescott (1985), "The Equity Premium: A Puzzle," *Journal of Monetary Economics* 15(2), 145–161.

### 2.5 Merton Intertemporal Capital Asset Pricing Model (ICAPM)

**Formula:**
$$E[R_i] - R_f = \beta_i \lambda_m + \sum_{s} \beta_{is} \lambda_s$$

where $s$ indexes state variables (human capital, consumption).

**When to use:** Multi-period portfolio choice; human capital; life-cycle finance.

**Canonical reference:** Merton (1973), "An Intertemporal Capital Asset Pricing Model," *Econometrica* 41(5), 867–887.

---

## 3. Option Pricing Models

### 3.1 Black–Scholes–Merton (BSM)

**Formula (European call):**
$$C = S_0 N(d_1) - K e^{-rT} N(d_2)$$
$$d_1 = \frac{\ln(S_0/K) + (r + \sigma^2/2)T}{\sigma\sqrt{T}}, \quad d_2 = d_1 - \sigma\sqrt{T}$$

**Assumptions:** Constant volatility; continuous trading; no dividends (or continuous dividend yield $q$); lognormal prices; frictionless markets; constant risk-free rate.

**When to use:** Baseline option pricing; teaching; quick estimates; calibration starting point.

**Limitations:** Volatility smile/skew violated empirically; constant rates; no jumps; European only.

**Canonical reference:** Black and Scholes (1973), "The Pricing of Options and Corporate Liabilities," *Journal of Political Economy* 81(3), 637–654; Merton (1973), "Theory of Rational Option Pricing," *Bell Journal of Economics and Management Science* 4(1), 141–183.

### 3.2 Heston Stochastic Volatility

**Formula (SDEs):**
$$dS_t = r S_t dt + \sqrt{v_t} S_t dW_t^S$$
$$dv_t = \kappa(\theta - v_t)dt + \sigma_v \sqrt{v_t} dW_t^v, \quad dW^S dW^v = \rho\,dt$$

**Semi-closed-form call price:**
$$C = S_0 P_1 - K e^{-rT} P_2$$
where $P_j$ are probabilities computed via Fourier inversion of characteristic functions.

**Assumptions:** CIR variance process (Feller condition $2\kappa\theta \geq \sigma_v^2$); correlation $\rho$ between price and variance shocks.

**When to use:** Equity index options; volatility smile/skew modeling; FX options.

**Limitations:** Calibration instability; still misses some smile features; variance can hit zero.

**Canonical reference:** Heston (1993), "A Closed-Form Solution for Options with Stochastic Volatility with Applications to Bond and Currency Options," *Review of Financial Studies* 6(2), 327–343.

### 3.3 Merton Jump-Diffusion

**Formula:**
$$\frac{dS_t}{S_t} = (r - \lambda k)dt + \sigma dW_t + (J - 1)dN_t$$

where $N_t$ is Poisson with intensity $\lambda$, $J$ is lognormal jump size, $k = E[J-1]$.

**Call price:** Weighted sum of Black–Scholes prices over jump counts:
$$C = \sum_{n=0}^{\infty} \frac{e^{-\lambda'T} (\lambda'T)^n}{n!} C_{BS}(S_0, K, T, r_n, \sigma_n)$$

**When to use:** Short-maturity options; crash risk; earnings announcements.

**Canonical reference:** Merton (1976), "Option Pricing When Underlying Stock Returns Are Discontinuous," *Journal of Financial Economics* 3(1–2), 125–144.

### 3.4 Local Volatility (Dupire)

**Formula:**
$$\frac{\partial C}{\partial T} = \frac{1}{2}\sigma_{loc}^2(K,T) K^2 \frac{\partial^2 C}{\partial K^2} - rK\frac{\partial C}{\partial K} - qC$$

**Calibration:** Breeden–Litzenberger: $\sigma_{loc}^2(K,T) = \frac{\partial_T C + (r-q)K\partial_K C + qC}{\frac{1}{2}K^2 \partial_{KK}C}$.

**When to use:** Exact fit to European option prices; local volatility surfaces; exotic options consistent with vanillas.

**Limitations:** Local vol dynamics are unrealistic (volatility mean-reverts to ATM); poor for forward-starting options; smile dynamics wrong.

**Canonical reference:** Dupire (1994), "Pricing with a Smile," *Risk* 7(1), 18–20; Gatheral (2006), *The Volatility Surface*.

### 3.5 Stochastic Local Volatility (SLV)

**Formula:** Combines Heston stochastic variance with local vol correction:
$$\frac{dS}{S} = r dt + \sqrt{v_t} L(S_t, t) S_t dW^S$$

where $L$ is calibrated so the marginal distributions match market prices.

**When to use:** Exotic options requiring both smile dynamics and exact vanilla fit.

**Canonical reference:** Lipton (2002), "Mathematical Methods for Foreign Exchange"; Clark (2011), *Foreign Exchange Option Pricing*.

### 3.6 SABR Model

**Formula:**
$$dF_t = \alpha_t F_t^\beta dW_t^1, \quad d\alpha_t = \nu \alpha_t dW_t^2, \quad dW^1 dW^2 = \rho\,dt$$

**Implied volatility approximation:**
$$\sigma_{BS}(K,F) \approx \frac{\alpha}{(FK)^{(1-\beta)/2} \left[1 + \frac{(1-\beta)^2}{24}\ln^2(F/K) + \frac{(1-\beta)^4}{1920}\ln^4(F/K)\right]} \cdot \frac{z}{\chi(z)}$$
$$z = \frac{\nu}{\alpha}(FK)^{(1-\beta)/2}\ln(F/K), \quad \chi(z) = \ln\left(\frac{\sqrt{1-2\rho z + z^2} + z - \rho}{1-\rho}\right)$$

**When to use:** Interest-rate caps/floors, swaptions; short-dated FX options.

**Canonical reference:** Hagan, Kumar, Lesniewski, Woodward (2002), "Managing Smile Risk," *Wilmott Magazine*, 84–108.

### 3.7 Variance Gamma Model

**Formula:** Log-price is difference of two gamma processes:
$$X_t = \theta G_t + \sigma W_{G_t}$$
where $G_t \sim \Gamma(t/\nu, \nu)$.

**Characteristic function:**
$$\phi(u) = \left(1 - i u \theta \nu + \frac{1}{2}\sigma^2 \nu u^2\right)^{-t/\nu}$$

**When to use:** Captures skew and kurtosis; European options via Fourier methods.

**Canonical reference:** Madan, Carr, Chang (1998), "The Variance Gamma Process and Option Pricing," *European Finance Review* 2(1), 79–105.

### 3.8 Rough Volatility (Bergomi / rBergomi)

**Formula:** Volatility driven by fractional Brownian motion with Hurst $H \approx 0.1$:
$$v_t = \xi_0 \mathcal{E}\left(\eta \sqrt{2H} \int_0^t (t-s)^{H-1/2} dW_s^v\right)$$

**When to use:** State-of-the-art equity/FX volatility modeling; reproduces volatility signature.

**Canonical reference:** Bayer, Friz, Gatheral (2016), "Pricing under Rough Volatility," *Quantitative Finance* 16(6), 887–904; Gatheral, Jaisson, Rosenbaum (2018), "Volatility is Rough," *Quantitative Finance* 18(6), 933–949.

---

## 4. Interest Rate Models

### 4.1 Vasicek Model

**Formula:**
$$dr_t = \kappa(\theta - r_t)dt + \sigma_r dW_t$$

**Bond price (affine):**
$$P(t,T) = A(t,T) e^{-B(t,T) r_t}$$
$$B(t,T) = \frac{1 - e^{-\kappa(T-t)}}{\kappa}, \quad A(t,T) = \exp\left(\left(\theta - \frac{\sigma_r^2}{2\kappa^2}\right)(B - (T-t)) - \frac{\sigma_r^2}{4\kappa}B^2\right)$$

**When to use:** Analytical tractability; teaching; simple term-structure dynamics.

**Limitations:** Normal rates can go negative; constant volatility; no volatility smile.

**Canonical reference:** Vasicek (1977), "An Equilibrium Characterization of the Term Structure," *Journal of Financial Economics* 5(2), 177–188.

### 4.2 Cox–Ingersoll–Ross (CIR)

**Formula:**
$$dr_t = \kappa(\theta - r_t)dt + \sigma_r \sqrt{r_t} dW_t$$

**Bond price:**
$$P(t,T) = A(t,T) e^{-B(t,T) r_t}$$
$$B(t,T) = \frac{2(e^{\gamma(T-t)}-1)}{(\gamma+\kappa)(e^{\gamma(T-t)}-1)+2\gamma}, \quad \gamma = \sqrt{\kappa^2 + 2\sigma_r^2}$$
$$A(t,T) = \left(\frac{2\gamma e^{(\kappa+\gamma)(T-t)/2}}{(\gamma+\kappa)(e^{\gamma(T-t)}-1)+2\gamma}\right)^{2\kappa\theta/\sigma_r^2}$$

**When to use:** Positive rates; volatility proportional to $\sqrt{r}$; bond options.

**Canonical reference:** Cox, Ingersoll, Ross (1985), "A Theory of the Term Structure of Interest Rates," *Econometrica* 53(2), 385–407.

### 4.3 Hull–White (Extended Vasicek)

**Formula:**
$$dr_t = [\theta(t) - \kappa r_t]dt + \sigma_r dW_t$$

where $\theta(t)$ is chosen to fit the initial yield curve exactly.

**When to use:** Yield curve calibration; Bermudan swaptions; negative rates.

**Canonical reference:** Hull and White (1990), "Pricing Interest-Rate-Derivative Securities," *Review of Financial Studies* 3(4), 573–592.

### 4.4 Black–Karasinski

**Formula:**
$$d\ln r_t = [\theta(t) - \kappa \ln r_t]dt + \sigma_r dW_t$$

**When to use:** Lognormal rates; positive rates; mean reversion in log space.

**Canonical reference:** Black and Karasinski (1991), "Bond and Option Pricing When Short Rates Are Lognormal," *Financial Analysts Journal* 47(4), 52–59.

### 4.5 Libor Market Model (LMM)

**Formula:** Each forward rate $F_k(t)$ follows:
$$\frac{dF_k(t)}{F_k(t)} = \sigma_k(t) dW_k(t)$$
under the terminal measure, with drift corrections for measure changes.

**When to use:** Exotic rates derivatives; cap/floor/swaption calibration; CMS options.

**Canonical reference:** Brace, Gatarek, Musiela (1997), "The Market Model of Interest Rate Dynamics," *Mathematical Finance* 7(2), 127–154; Jamshidian (1997).

### 4.6 Cheyette Model

**Formula:** State variables are instantaneous forward rates $f(t,T)$; dynamics:
$$df(t,T) = \sigma(t,T) \int_t^T \sigma(t,s) ds\, dt + \sigma(t,T) dW_t$$

**When to use:** General affine term-structure models; calibration to swaption volatilities.

**Canonical reference:** Cheyette (1992), "Term Structure Dynamics and Mortgage Valuations," *Journal of Fixed Income*; Hunt and Kennedy (2000), *Financial Derivatives in Theory and Practice*.

### 4.7 Quadratic Gaussian (QG / G1++ / G2++)

**Formula:** Short rate is quadratic in Gaussian factors:
$$r_t = x_t + y_t + \psi(t), \quad dx_t = -a x_t dt + \sigma_x dW^x, \quad dy_t = -b y_t dt + \sigma_y dW^y$$

**When to use:** Negative rates with tractable bond options; inflation derivatives.

**Canonical reference:** El Karoui, Geman, Rochet (1995), "The term structure of interest rates: the case of stochastic volatility"; Andersen and Piterbarg (2010), *Interest Rate Modeling*.

### 4.8 SABR for Rates (see §3.6)

Covered above; canonical for swaption/cap pricing in practice.

---

## 5. Credit Risk Models

### 5.1 Merton Structural Model

**Formula:** Firm value $V_t$ follows GBM; default when $V_T < D$ (debt face). Risk-neutral default probability:
$$PD = N\left(-\frac{\ln(V_0/D) + (r - \sigma_V^2/2)T}{\sigma_V\sqrt{T}}\right)$$

**Call on firm value:** $C = V_0 N(d_1) - De^{-rT}N(d_2)$ — equity is a call option on firm value.

**When to use:** Single-name credit; structural interpretation; recovery modeling.

**Limitations:** Requires market value of assets; assumes GBM; default only at maturity; no early default.

**Canonical reference:** Merton (1974), "On the Pricing of Corporate Debt: The Risk Structure of Interest Rates," *Journal of Finance* 29(2), 449–470; Black and Cox (1976).

### 5.2 Jarrow–Turnbull Reduced-Form Model

**Formula:** Default intensity $\lambda_t$; survival probability:
$$Q(\tau > T) = E\left[\exp\left(-\int_0^T \lambda_s ds\right)\right]$$

**CDS spread approximation:**
$$s \approx \frac{(1-R)\lambda}{1} \cdot \text{(annuity adjustment)}$$

**When to use:** CDS pricing; credit derivatives; portfolio credit risk.

**Canonical reference:** Jarrow and Turnbull (1995), "Pricing Derivatives on Financial Securities Subject to Credit Risk," *Journal of Finance* 50(1), 53–85.

### 5.3 Lando–Schönbucher / Duffie–Singleton Intensity Models

**Formula:** Hazard rate $h(t) = \lim_{dt\to0} P(\tau \in [t, t+dt) | \tau \geq t)/dt$; risky bond:
$$P(t,T) = E_t\left[\exp\left(-\int_t^T (r_s + h_s) ds\right)\right]$$

**Canonical reference:** Lando (1998), *Credit Risk Modeling*; Duffie and Singleton (1999), "Modeling Term Structures of Defaultable Bonds," *Review of Financial Studies* 12(4), 687–720.

### 5.4 CreditMetrics / KMV (Moody's)

**Formula:** Asset return mapped to rating transition via Vasicek distribution:
$$PD_{i} = N\left(\frac{N^{-1}(PD_i^{through}) - \sqrt{\rho_i} Z}{\sqrt{1-\rho_i}}\right)$$

where $Z$ is systematic factor, $\rho_i$ asset correlation.

**Canonical reference:** J.P. Morgan (1997), *CreditMetrics Technical Document*; Crosbie and Bohn (2003), *Moody's KMV Model*.

### 5.5 Gaussian Copula (Li's Model)

**Formula:** Joint default times via Gaussian copula:
$$\tau_i = F_i^{-1}(\Phi(Y_i)), \quad Y_i = \sqrt{\rho_i} M + \sqrt{1-\rho_i} \varepsilon_i$$

**Large homogeneous pool approximation (Vasicek):**
$$L = N\left(\frac{N^{-1}(PD) + \sqrt{\rho} N^{-1}(U)}{\sqrt{1-\rho}}\right)$$

**When to use:** CDO tranche pricing; portfolio credit VaR.

**Limitations:** Underestimated tail dependence pre-2008; criticized by Salmon (2009), MacKenzie (2011).

**Canonical reference:** Li (2000), "On Default Correlation: A Copula Function Approach," *Journal of Fixed Income* 9(4), 43–54; Vasicek (1987), "Probability of Loss on Loan Portfolio," KMV Working Paper.

### 5.6 Hull–White Credit Model

**Formula:** Stochastic hazard rate $h_t$ mean-reverting; default intensity linked to CDS spreads.

**Canonical reference:** Hull and White (2000), "Valuation of a CDO and an n-th to Default CDS without Monte Carlo Simulation," *Journal of Derivatives* 8(1), 12–31.

---

## 6. Volatility and Stochastic Volatility Models

### 6.1 GARCH(1,1)

**Formula:**
$$\sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2$$

**Stationarity:** $\alpha + \beta < 1$; unconditional variance $\bar\sigma^2 = \omega/(1-\alpha-\beta)$.

**Kurtosis:** Excess kurtosis $= 6(\alpha^2 + \alpha\beta)/(1 - 3\alpha^2 - 2\alpha\beta - \beta^2)$ for normal innovations.

**When to use:** Time-series volatility forecasting; risk management; option pricing with stochastic vol.

**Canonical reference:** Bollerslev (1986), "Generalized Autoregressive Conditional Heteroskedasticity," *Journal of Econometrics* 31(3), 307–327; Engle (1982), "Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation," *Econometrica* 50(4), 987–1007.

### 6.2 EGARCH

**Formula:**
$$\ln \sigma_t^2 = \omega + \sum_{i=1}^p \alpha_i (|z_{t-i}| - E|z_{t-i}|) + \sum_{j=1}^q \beta_j \ln\sigma_{t-j}^2 + \sum_{k=1}^o \gamma_k z_{t-k}$$

where $z_t = \varepsilon_t/\sigma_t$.

**When to use:** Asymmetric leverage effect; no positivity constraint on parameters.

**Canonical reference:** Nelson (1991), "Conditional Heteroskedasticity in Asset Returns: A New Approach," *Econometrica* 59(2), 347–370.

### 6.3 GJR-GARCH

**Formula:**
$$\sigma_t^2 = \omega + (\alpha + \gamma I_{\varepsilon_{t-1}<0})\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2$$

**When to use:** Leverage effect in equity returns; simple asymmetric GARCH.

**Canonical reference:** Glosten, Jagannathan, Runkle (1993), "On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks," *Journal of Finance* 48(5), 1779–1801.

### 6.4 HYGARCH / FIGARCH / Fractional Integration

**Formula:** FIGARCH$(d, p, q)$:
$$\phi(L)(1-L)^d \varepsilon_t^2 = \omega + \psi(L)\nu_t$$
where $(1-L)^d$ is fractional differencing with $d \in (0,1)$.

**When to use:** Long-memory volatility; hyperbolic decay of autocorrelations.

**Canonical reference:** Baillie, Bollerslev, Mikkelsen (1996), "Fractionally Integrated Generalized Autoregressive Conditional Heteroskedasticity," *Journal of Econometrics* 74(1), 3–30.

### 6.5 Realized GARCH / HAR-RV

**Formula (HAR-RV):**
$$RV_{t+1} = \beta_0 + \beta_d RV_t^{(d)} + \beta_w RV_t^{(w)} + \beta_m RV_t^{(m)} + \varepsilon_{t+1}$$
where superscripts denote daily, weekly, monthly averages of realized variance.

**When to use:** High-frequency data; volatility forecasting with realized measures.

**Canonical reference:** Corsi (2009), "A Simple Approximate Long-Memory Model of Realized Volatility," *Journal of Financial Econometrics* 7(2), 174–196.

### 6.6 Stochastic Volatility (SV) Models

**Formula:**
$$dS_t/S_t = \mu dt + \sqrt{v_t} dW_t^1, \quad dv_t = \kappa(\theta - v_t)dt + \sigma_v \sqrt{v_t} dW_t^2$$

**Canonical reference:** Hull and White (1987), "The Pricing of Options on Assets with Stochastic Volatilities," *Journal of Finance* 42(2), 281–300; Heston (1993).

### 6.7 SABR (see §3.6)

Covered under interest rates; also used for equity index options.

---

## 7. Risk Measures and Portfolio Models

### 7.1 Value at Risk (VaR)

**Formula (parametric, normal):**
$$\mathrm{VaR}_\alpha = -\left(\mu_p + \sigma_p \Phi^{-1}(\alpha)\right)$$

**Historical simulation:** $\mathrm{VaR}_\alpha$ = empirical $\alpha$-quantile of P&L distribution.

**Filtered historical simulation (Barone-Adesi):** Scale historical returns by current volatility forecast.

**When to use:** Regulatory capital (Basel), risk limits, performance attribution.

**Limitations:** Not subadditive; ignores tail shape beyond quantile; assumes stationarity.

**Canonical reference:** Jorion (2007), *Value at Risk*; McNeil, Frey, Embrechts (2015), *Quantitative Risk Management*.

### 7.2 Expected Shortfall (ES / CVaR)

**Formula:**
$$\mathrm{ES}_\alpha = -E[R_p | R_p \leq -\mathrm{VaR}_\alpha]$$

**When to use:** Basel III FRTB market risk; coherent risk measure; tail risk.

**Canonical reference:** Acerbi and Tasche (2002), "On the Coherence of Expected Shortfall," *Journal of Banking & Finance* 26(7), 1487–1503; Artzner et al. (1999), "Coherent Measures of Risk," *Mathematical Finance* 9(3), 203–228.

### 7.3 Markowitz Mean–Variance Optimization

**Formula:**
$$\min_w \frac{1}{2} w^T \Sigma w \quad \text{s.t.} \quad w^T \mu = \mu_p, \quad w^T \mathbf{1} = 1$$

**Solution:** $w^* = \frac{1}{c} \Sigma^{-1} (\mu - r_f \mathbf{1})$ where $c$ is risk aversion.

**When to use:** Classical portfolio construction; efficient frontier; teaching.

**Limitations:** Estimation error in $\mu$ and $\Sigma$; concentration; no transaction costs.

**Canonical reference:** Markowitz (1952), "Portfolio Selection," *Journal of Finance* 7(1), 77–91; Markowitz (1959), *Portfolio Selection: Efficient Diversification of Investments*.

### 7.4 Black–Litterman Model

**Formula:** Posterior expected returns:
$$\mu_{BL} = [(\tau \Sigma)^{-1} + P^T \Omega^{-1} P]^{-1} [(\tau \Sigma)^{-1} \Pi + P^T \Omega^{-1} Q]$$
where $\Pi$ is equilibrium returns, $Q$ is views, $P$ is view matrix, $\Omega$ view uncertainty.

**When to use:** Combining market equilibrium with investor views; stabilizing MVO.

**Canonical reference:** Black and Litterman (1992), "Global Portfolio Optimization," *Financial Analysts Journal* 48(5), 28–43.

### 7.5 Risk Parity / Hierarchical Risk Parity

**Formula:** Equal risk contribution:
$$w_i \cdot (\Sigma w)_i / \sigma_p = \text{constant for all } i$$

**When to use:** Diversified portfolios; levered risk parity; robust to estimation error.

**Canonical reference:** Maillard, Roncalli, Teiletche (2010), "The Properties of Equally Weighted Risk Contribution Portfolios," *Journal of Portfolio Management* 36(4), 60–70; Lopez de Prado (2016), *Advances in Financial Machine Learning*.

### 7.6 Kelly Criterion

**Formula (discrete bets):**
$$f^* = \frac{p b - q}{b} = \frac{bp - (1-p)}{b}$$
where $p$ is win probability, $b$ is odds received.

**Continuous-time version:**
$$f^* = \frac{\mu - r}{\sigma^2}$$

**When to use:** Optimal bet sizing; position sizing in trading; growth-optimal portfolios.

**Limitations:** Requires accurate probability estimates; high leverage; sensitive to estimation error.

**Canonical reference:** Kelly (1956), "A New Interpretation of Information Rate," *Bell System Technical Journal* 35(4), 917–926; Thorp (2006), "The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market."

### 7.7 Almgren–Chriss Optimal Execution

**Formula:** Minimize $E[X] + \lambda \mathrm{Var}(X)$ where $X$ is implementation shortfall:
$$X = \sum_{k=0}^{N-1} x_k S_k - S_0 x_0$$

**Optimal trajectory:**
$$x_k = x_0 \left(1 - \frac{k}{N}\right) - \frac{\alpha}{2\lambda\sigma^2} \cdot \frac{S_0}{\eta} \left(\frac{\sinh(\kappa(T-t_k))}{\sinh(\kappa T)} - 1\right)$$

where $\kappa = \sqrt{\eta/\lambda\sigma^2}$, $\eta$ temporary impact, $\lambda$ risk aversion.

**When to use:** Institutional execution; VWAP/TWAP alternatives; impact-aware trading.

**Canonical reference:** Almgren and Chriss (2001), "Optimal Execution of Portfolio Transactions," *Journal of Risk* 3(2), 5–39; Almgren (2012), *Optimal Trading with Stochastic Liquidity and Volatility*.

### 7.8 Avellaneda–Stoikov Market Making

**Formula:** Reservation price and optimal spread:
$$r(s,t) = s - q \gamma \sigma^2 (T-t)$$
$$\delta^a + \delta^b = \gamma \sigma^2 (T-t) + \frac{2}{\gamma} \ln\left(1 + \frac{\gamma}{k}\right)$$

where $q$ is inventory, $\gamma$ risk aversion, $k$ order arrival intensity.

**When to use:** Electronic market making; HFT; optimal quoting.

**Canonical reference:** Avellaneda and Stoikov (2008), "High-frequency Trading in a Limit Order Book," *Quantitative Finance* 8(3), 217–224.

### 7.9 Obizhaeva–Wang Execution Model

**Formula:** Transient price impact with resilience:
$$S_t = S_0 + \sum_{i=1}^{n} \left(\frac{G(n_i+1) - G(n_i)}{\lambda} x_i\right) + \text{decay}$$

**When to use:** Large orders; block trading; optimal execution with transient impact.

**Canonical reference:** Obizhaeva and Wang (2013), "Optimal Trading Strategy and Supply/Demand Dynamics," *Journal of Financial Markets* 16(1), 1–32.

---

## 8. Time Series and Econometric Models

### 8.1 ARIMA(p,d,q)

**Formula:**
$$\phi(L)(1-L)^d X_t = c + \theta(L)\varepsilon_t$$

**When to use:** Stationary/non-stationary time series; forecasting; macro indicators.

**Canonical reference:** Box and Jenkins (1970), *Time Series Analysis: Forecasting and Control*.

### 8.2 VAR(p)

**Formula:**
$$Y_t = c + A_1 Y_{t-1} + \cdots + A_p Y_{t-p} + \varepsilon_t$$

**When to use:** Multivariate macro dynamics; impulse response; Granger causality.

**Canonical reference:** Sims (1980), "Macroeconomics and Reality," *Econometrica* 48(1), 1–48.

### 8.3 Cointegration / VECM

**Formula:** If $Y_t$ is $I(1)$ and $\beta'Y_t$ is $I(0)$:
$$\Delta Y_t = \alpha \beta' Y_{t-1} + \sum_{i=1}^{p-1} \Gamma_i \Delta Y_{t-i} + \varepsilon_t$$

**When to use:** Pairs trading; long-run equilibrium relationships; macro cointegration.

**Canonical reference:** Engle and Granger (1987), "Co-integration and Error Correction: Representation, Estimation, and Testing," *Econometrica* 55(2), 251–276; Johansen (1991), *Likelihood-Based Inference in Cointegrated Vector Autoregressive Models*.

### 8.4 State-Space Models / Kalman Filter

**Formula:**
$$\alpha_t = T \alpha_{t-1} + c + R \eta_t, \quad y_t = Z \alpha_t + d + \varepsilon_t$$

**When to use:** Dynamic factor models; term structure; regime-switching; signal extraction.

**Canonical reference:** Kalman (1960), "A New Approach to Linear Filtering and Prediction Problems," *Journal of Basic Engineering* 82(1), 35–45; Durbin and Koopman (2012), *Time Series Analysis by State Space Methods*.

### 8.5 Regime-Switching Models (Hamilton)

**Formula:**
$$y_t | s_t \sim N(\mu_{s_t}, \sigma_{s_t}^2), \quad P(s_t = j | s_{t-1} = i) = p_{ij}$$

**When to use:** Market regimes; volatility clustering; business cycles.

**Canonical reference:** Hamilton (1989), "A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle," *Econometrica* 57(2), 357–384.

### 8.6 Fractionally Integrated Processes (ARFIMA)

**Formula:**
$$(1-L)^d X_t = \phi(L)^{-1} \theta(L)\varepsilon_t$$

**When to use:** Long memory in returns/volatility; hyperbolic decay.

**Canonical reference:** Granger and Joyeux (1980), "An Introduction to Long-Memory Time-Series Models and Fractional Differencing," *Journal of Time Series Analysis* 1(1), 15–29.

---

## 9. Machine Learning Models for Finance

### 9.1 LASSO / Elastic Net

**Formula:**
$$\min_\beta \left\{\frac{1}{2n}\|y - X\beta\|^2 + \lambda \left(\alpha \|\beta\|_1 + \frac{1-\alpha}{2}\|\beta\|_2^2\right)\right\}$$

**When to use:** High-dimensional factor selection; return prediction; risk model estimation.

**Canonical reference:** Tibshirani (1996), "Regression Shrinkage and Selection via the Lasso," *Journal of the Royal Statistical Society B* 58(1), 267–288; Zou and Hastie (2005), "Regularization and Variable Selection via the Elastic Net," *Journal of the Royal Statistical Society B* 67(2), 301–320.

### 9.2 Random Forests / Gradient Boosting

**Formula:** Ensemble of regression trees; boosting minimizes exponential loss or squared error with shrinkage.

**When to use:** Nonlinear return prediction; credit scoring; alternative data.

**Canonical reference:** Breiman (2001), "Random Forests," *Machine Learning* 45(1), 5–32; Friedman (2001), "Greedy Function Approximation: A Gradient Boosting Machine," *Annals of Statistics* 29(5), 1189–1232.

### 9.3 Neural Networks / Deep Learning

**Formula:** $f(x; \theta)$ parameterized by deep network; trained by backpropagation.

**When to use:** Pattern recognition in prices/volatility; NLP for earnings calls; alternative data.

**Canonical reference:** Goodfellow, Bengio, Courville (2016), *Deep Learning*; Gu, Kelly, Xiu (2020), "Empirical Asset Pricing via Machine Learning," *Review of Financial Studies* 33(5), 2223–2273.

### 9.4 Autoencoders / VAEs for Finance

**Formula:** Learn latent representation $z$ minimizing reconstruction loss + KL divergence.

**When to use:** Dimensionality reduction; anomaly detection; synthetic data generation.

**Canonical reference:** Kingma and Welling (2014), "Auto-Encoding Variational Bayes"; Lopez de Prado (2018), "Ten Applications of Financial Machine Learning."

---

## 10. Numerical and Computational Models

### 10.1 Monte Carlo Simulation

**Formula:**
$$E[f(X)] \approx \frac{1}{N}\sum_{i=1}^N f(X_i), \quad X_i \sim P$$

**Variance reduction:** Antithetic variates, control variates, importance sampling, quasi-Monte Carlo.

**When to use:** High-dimensional integration; path-dependent options; risk simulation.

**Canonical reference:** Glasserman (2004), *Monte Carlo Methods in Financial Engineering*.

### 10.2 Finite Difference Methods

**Formula:** Discretize PDE $\partial_t V + \mathcal{L}V = 0$ on grid; solve implicitly/explicitly.

**When to use:** American options; exotic options; early exercise; barriers.

**Canonical reference:** Wilmott, Howison, Dewynne (1995), *Option Pricing: Mathematical Models and Computation*.

### 10.3 Fourier/COS Method

**Formula:** Price via cosine series expansion of density:
$$V \approx \sum_{k=0}^{N-1} \text{Re}\left(\phi(k\pi/(b-a)) e^{-ik\pi a/(b-a)}\right) H_k$$

**When to use:** European options under affine models; fast calibration.

**Canonical reference:** Fang and Oosterlee (2008), "A Novel Pricing Method for European Options Based on Fourier-Cosine Series Expansions," *SIAM Journal on Scientific Computing* 31(2), 826–848.

### 10.4 Binomial/Trinomial Trees

**Formula:** Discrete approximation of diffusion; risk-neutral probabilities.

**When to use:** Teaching; American options; simple exotics.

**Canonical reference:** Cox, Ross, Rubinstein (1979), "Option Pricing: A Simplified Approach," *Journal of Financial Economics* 7(3), 229–263.

### 10.5 PDE Solvers (ADI, Sparse Grids)

**Formula:** Alternating Direction Implicit for multi-dimensional PDEs.

**When to use:** Basket options; spread options; multi-asset exotics.

**Canonical reference:** Hundsdorfer and Verwer (2003), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; In 't Hout and Foulon (2010), "ADI finite difference schemes for option pricing in the Heston model."

---

## 11. Microstructure and Execution Models

### 11.1 Kyle (1985) Model

**Formula:** Insider trades $x$; price impact $\lambda = \sqrt{\Sigma_0/(8 N_0)}$ where $N_0$ noise traders.

**Canonical reference:** Kyle (1985), "Continuous Auctions and Insider Trading," *Econometrica* 53(6), 1315–1335.

### 11.2 Glosten–Milgrom (1985) Model

**Formula:** Bid/ask spread compensates market maker for adverse selection.

**Canonical reference:** Glosten and Milgrom (1985), "Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders," *Journal of Financial Economics* 14(1), 71–100.

### 11.3 Roll Model

**Formula:** $\Delta p_t = \epsilon_t - \epsilon_{t-1}$; spread estimate $S = 2\sqrt{-\mathrm{Cov}(\Delta p_t, \Delta p_{t-1})}$.

**Canonical reference:** Roll (1984), "A Simple Implicit Measure of the Effective Bid-Ask Spread in an Efficient Market," *Journal of Finance* 39(4), 1127–1139.

### 11.4 Hasbrouck Information Share

**Formula:** Decompose variance of efficient price innovations across markets.

**Canonical reference:** Hasbrouck (1995), "One Security, Many Markets: Determining the Contributions to Price Discovery," *Journal of Finance* 50(4), 1175–1199.

---

## 12. Alphabetical Index of Models

| Model | Section | Primary Use |
|-------|---------|-------------|
| APT | 2.2 | Multi-factor asset pricing |
| Almgren–Chriss | 7.7 | Optimal execution |
| ARIMA | 8.1 | Time series forecasting |
| ARFIMA | 8.6 | Long memory |
| Avellaneda–Stoikov | 7.8 | Market making |
| Black–Karasinski | 4.4 | Positive rates |
| Black–Litterman | 7.4 | Views-based allocation |
| Black–Scholes–Merton | 3.1 | European options |
| CAPM | 2.1 | Cost of equity |
| CCAPM | 2.4 | Consumption-based pricing |
| Cheyette | 4.6 | Term structure |
| CIR | 4.2 | Positive rates |
| Cointegration/VECM | 8.3 | Long-run equilibrium |
| CreditMetrics/KMV | 5.4 | Credit portfolio risk |
| EGARCH | 6.2 | Asymmetric volatility |
| Fama–French | 2.3 | Factor pricing |
| FIGARCH | 6.4 | Long memory vol |
| GARCH(1,1) | 6.1 | Volatility forecasting |
| Gaussian Copula | 5.5 | CDO pricing |
| GJR-GARCH | 6.3 | Leverage effect |
| Glosten–Milgrom | 11.2 | Adverse selection |
| HAR-RV | 6.5 | Realized vol forecasting |
| Hasbrouck | 11.4 | Price discovery |
| Heston | 3.2 | Stochastic volatility |
| Hull–White | 4.3, 5.6 | Rates, credit |
| ICAPM | 2.5 | Intertemporal pricing |
| Jarrow–Turnbull | 5.2 | Reduced-form credit |
| Kelly Criterion | 7.6 | Optimal bet sizing |
| Kyle | 11.1 | Informed trading |
| LASSO/Elastic Net | 9.1 | Regularized regression |
| Libor Market Model | 4.5 | Exotic rates |
| Local Volatility | 3.4 | Smile calibration |
| Markowitz | 7.3 | Mean-variance |
| Merton Jump-Diffusion | 3.3 | Jump risk |
| Merton Structural | 5.1 | Credit structural |
| Obizhaeva–Wang | 7.9 | Transient impact |
| QG Models | 4.7 | Negative rates |
| Random Forests/GBM | 9.2 | ML prediction |
| Realized GARCH | 6.5 | High-frequency vol |
| Regime-Switching | 8.5 | Market regimes |
| Risk Parity | 7.5 | Equal risk contribution |
| Roll | 11.3 | Spread estimation |
| SABR | 3.6, 4.8 | Smile modeling |
| SLV | 3.5 | Exotic options |
| State-Space/Kalman | 8.4 | Signal extraction |
| Stochastic Volatility | 6.6 | General SV |
| Variance Gamma | 3.7 | Skew/kurtosis |
| VAR | 8.2 | Multivariate dynamics |
| Vasicek (rates) | 4.1 | Term structure |
| Vasicek (credit) | 5.5 | Portfolio credit |
| VaR/ES | 7.1, 7.2 | Risk measurement |
| Rough Volatility | 3.8 | Volatility signature |

## 13. By Asset Class

- **Equities:** CAPM, APT, Fama–French, Black–Scholes, Heston, Merton JD, local vol, SLV, SABR, GARCH family, Markowitz, Black–Litterman, Kelly, Almgren–Chriss, Avellaneda–Stoikov.
- **Fixed Income:** Vasicek, CIR, Hull–White, Black–Karasinski, LMM, Cheyette, QG, SABR, convexity-adjusted models.
- **Credit:** Merton structural, Jarrow–Turnbull, Lando–Schönbucher, Duffie–Singleton, CreditMetrics/KMV, Gaussian copula, Hull–White credit, CDS reduced-form.
- **FX:** Garman–Kohlhagen (BS with foreign rate), SABR, Heston, stochastic-local vol, triangular models.
- **Commodities:** Gibson–Schwartz, Schwartz three-factor, convenience yield models, Clewlow–Strickland, Benth et al.
- **Volatility:** GARCH family, EGARCH, GJR, FIGARCH, HAR-RV, realized GARCH, Heston, SABR, rough volatility.

## 14. By Mathematical Technique

- **SDE-based:** Heston, Merton JD, Vasicek, CIR, Hull–White, Black–Karasinski, rough volatility.
- **PDE-based:** Black–Scholes, local vol, Heston (PDE form), Dupire forward equation.
- **Optimization:** Markowitz, Black–Litterman, risk parity, Almgren–Chriss, Kelly, Avellaneda–Stoikov.
- **Econometric:** ARIMA, VAR, VECM, GARCH family, state-space, regime-switching, ARFIMA.
- **Simulation:** Monte Carlo, quasi-Monte Carlo, particle methods, machine learning surrogates.
- **Spectral/Fourier:** COS method, characteristic function methods, FFT-based option pricing.
