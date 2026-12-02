---
title: "Equations and Models Registry — Risk Measures and Portfolio Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/05_RISK_MEASURES_PORTFOLIO_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "VaR, expected shortfall, mean–variance, factor models, risk parity, Kelly criterion, execution models."
---
# Equations and Models Registry — Risk Measures and Portfolio Models

**Status:** Deep
**Scope:** VaR, expected shortfall, mean–variance, factor models, risk parity, Kelly criterion, execution models.

---

## 1. Risk Measures

### 1.1 Value at Risk (VaR)

**Definition:** $\mathrm{VaR}_\alpha$ is the loss level exceeded with probability $1-\alpha$ over horizon $h$.

$$P(L > \mathrm{VaR}_\alpha) = 1 - \alpha$$

**Parametric (normal):**
$$\mathrm{VaR}_\alpha = -\left(\mu_p h + \sigma_p\sqrt{h}\,\Phi^{-1}(\alpha)\right)$$

**Historical simulation:** Empirical quantile of past P&L.

**Filtered historical simulation (Barone-Adesi et al. 1998):** Scale historical returns by current vol forecast:
$$r_t^{scaled} = r_t \cdot \frac{\hat\sigma_t}{\hat\sigma_{t-k}}$$

**Cornish-Fisher expansion:** Adjusts for skewness/kurtosis:
$$\mathrm{VaR}_\alpha^{CF} = \mu + \sigma\left(z_\alpha + \frac{(z_\alpha^2-1)S}{6} + \frac{(z_\alpha^3-3z_α)K}{24} - \frac{(2z_\alpha^3-5z_\alpha)S^2}{36}\right)$$

### 1.2 Expected Shortfall (ES / CVaR)

$$\mathrm{ES}_\alpha = -E[L | L > \mathrm{VaR}_\alpha]$$

**Properties:** Coherent (subadditive, positive homogeneous, monotonic, translation invariant). Basel III FRTB uses ES at 97.5%.

### 1.3 Spectral Risk Measures

Weighted average of VaR across confidence levels:
$$M_\phi = \int_0^1 \phi(p) \mathrm{VaR}_p\, dp$$

### 1.4 Drawdown Measures

- **Maximum drawdown:** $\max_{t} (\max_{s<t} V_s - V_t)/\max_{s<t}V_s$.
- **Expected shortfall of drawdown:** Tail average of drawdown distribution.

**Canonical reference:** Artzner et al. (1999); Acerbi and Tasche (2002); McNeil, Frey, Embrechts (2015).

---

## 2. Portfolio Optimization

### 2.1 Markowitz Mean–Variance

$$\min_w \frac{1}{2}w^T\Sigma w \quad \text{s.t.} \quad w^T\mu = \mu_p, \quad \mathbf{1}^Tw = 1$$

**Efficient frontier:** Hyperbola in $(\sigma, \mu)$ space:
$$\mu_p = \frac{A}{C} + \sqrt{\frac{B}{C} - \frac{1}{C}}\sigma_p$$
where $A = \mathbf{1}^T\Sigma^{-1}\mu$, $B = \mu^T\Sigma^{-1}\mu$, $C = \mathbf{1}^T\Sigma^{-1}\mathbf{1}$.

**Tangent portfolio (with risk-free):** $w^* = \frac{1}{\gamma}\Sigma^{-1}(\mu - r_f\mathbf{1})$.

### 2.2 Black–Litterman

Posterior mean:
$$\mu_{BL} = \left[(\tau\Sigma)^{-1} + P^T\Omega^{-1}P\right]^{-1}\left[(\tau\Sigma)^{-1}\Pi + P^T\Omega^{-1}Q\right]$$

where $\Pi = \delta\mathbf{1} + \beta(\mu_m - \delta\mathbf{1})$ is equilibrium return, $Q$ is views, $P$ is view matrix, $\Omega$ is view uncertainty.

### 2.3 Risk Parity / ERC

Equal risk contribution:
$$RC_i = w_i \frac{(\Sigma w)_i}{\sigma_p} = \frac{1}{N}$$

Solve via cyclical coordinate descent or Newton's method.

### 2.4 Hierarchical Risk Parity (HRP)

1. Compute correlation matrix.
2. Hierarchical clustering (single linkage).
3. Quasi-diagonalization.
4. Recursive bisection allocating inverse variance.

**Advantages:** No matrix inversion; robust to estimation error; handles large universes.

**Canonical reference:** Lopez de Prado (2016), *Advances in Financial Machine Learning*, Ch. 16.

### 2.5 Mean–CVaR Optimization

$$\min_w \mathrm{CVaR}_\alpha(w) \quad \text{s.t.} \quad w^T\mu \geq \mu_0, \quad \mathbf{1}^Tw = 1$$

Linear program formulation (Rockafellar–Uryasev 2000).

### 2.6 Robust Optimization

$$\min_w \max_{\mu \in \mathcal{U}, \Sigma \in \mathcal{S}} \frac{1}{2}w^T\Sigma w - \lambda w^T\mu$$

Uncertainty sets $\mathcal{U}, \mathcal{S}$ from estimation error.

**Canonical reference:** Markowitz (1952, 1959); Black and Litterman (1992); Maillard et al. (2010); Lopez de Prado (2016); Rockafellar and Uryasev (2000), *Journal of Risk* 2(3).

---

## 3. Position Sizing and Growth

### 3.1 Kelly Criterion

**Discrete:** $f^* = (bp - q)/b$ where $p$ win prob, $b$ odds, $q = 1-p$.

**Continuous-time (fractional Kelly):**
$$f^* = \frac{\mu - r}{\sigma^2}$$

**Multi-asset:** $f^* = \Sigma^{-1}(\mu - r\mathbf{1})$.

**Drawbacks:** Requires accurate estimates; full Kelly is too aggressive; fractional Kelly (e.g., half-Kelly) preferred.

**Canonical reference:** Kelly (1956); Thorp (2006); MacLean, Thorp, Ziemba (2011), *The Kelly Capital Growth Investment Criterion*.

### 3.2 Volatility Targeting

$$w_t = \frac{\sigma_{target}}{\sigma_{forecast,t}} w_{base}$$

Scales exposure inversely to forecast volatility; improves Sharpe and reduces drawdowns.

### 3.3 Drawdown Control

- **CPPI:** Constant proportion portfolio insurance.
- **TIPP:** Time-invariant portfolio protection.
- **Stop-loss:** Discrete exit rules.

---

## 4. Execution and Market Impact Models

### 4.1 Almgren–Chriss (2001)

Temporary impact: $h(v) = \eta v$; permanent impact: $g(v) = \gamma v$.

Optimal trajectory minimizes $E[X] + \lambda\mathrm{Var}(X)$:
$$x_k = x_0\left(1 - \frac{k}{N}\right) - \frac{\alpha}{2\lambda\sigma^2}\left(\frac{\sinh(\kappa(T-t_k))}{\sinh(\kappa T)} - 1\right)$$

where $\kappa = \sqrt{\eta/\lambda\sigma^2}$.

### 4.2 Obizhaeva–Wang (2013)

Transient impact with resilience:
$$S_t = S_0 + \sum_{i=1}^n G(n_i) x_i, \quad G(n) = \frac{\gamma}{\rho}(1 - e^{-\rho n})$$

where $\rho$ is resilience rate, $\gamma$ is impact coefficient.

### 4.3 Square-Root Law

Empirical: $\text{Impact} \approx Y \sigma \sqrt{Q/V}$ where $Q$ is order size, $V$ is daily volume, $Y \approx 0.5$–1.0.

**Canonical reference:** Almgren et al. (2005), *Risk*; Almgren (2012); Obizhaeva and Wang (2013); Gatheral (2010), "No-dynamic-arbitrage and market impact."

### 4.4 Avellaneda–Stoikov (2008)

Reservation price $r = s - q\gamma\sigma^2(T-t)$; optimal spread:
$$\delta^a + \delta^b = \gamma\sigma^2(T-t) + \frac{2}{\gamma}\ln\left(1 + \frac{\gamma}{k}\right)$$

where $q$ inventory, $\gamma$ risk aversion, $k$ order arrival rate.

---

## 5. Factor Models

### 5.1 CAPM

$$E[R_i] = r_f + \beta_i(E[R_m] - r_f), \quad \beta_i = \frac{\mathrm{Cov}(R_i, R_m)}{\mathrm{Var}(R_m)}$$

### 5.2 Fama–French 3-Factor

$$E[R_i] = r_f + \beta_i(E[R_m]-r_f) + s_i SMB + h_i HML + \alpha_i$$

### 5.3 Fama–French 5-Factor

Adds $RMW$ (profitability) and $CMA$ (investment):
$$E[R_i] = r_f + \beta_i(E[R_m]-r_f) + s_i SMB + h_i HML + r_i RMW + c_i CMA + \alpha_i$$

### 5.4 Momentum Factor (Jegadeesh–Titman 1993)

Past 12–2 month returns predict future returns; $UMD$ factor.

### 5.5 Quality/Profitability Factors

Novy-Marx (2013): gross profitability predicts returns.

**Canonical reference:** Fama and French (1993, 2015); Carhart (1997); Novy-Marx (2013), *Journal of Financial Economics* 108(1).

---

## 6. Model Comparison

| Model | Objective | Constraints | Estimation | Robustness | Use Case |
|-------|-----------|-------------|------------|------------|----------|
| MVO | Min variance | Return target | μ, Σ | Low | Teaching |
| Black–Litterman | Min variance | Views | Π, Q, Ω | Medium | Active mgmt |
| Risk Parity | Equal RC | None | Σ | High | Balanced |
| HRP | Recursive | None | Correlation | High | Large universe |
| Mean–CVaR | Min CVaR | Return | Returns | Medium | Tail risk |
| Robust | Min worst-case | Uncertainty sets | Sets | High | Estimation error |
| Kelly | Max growth | Leverage limit | μ, Σ | Low | Sizing |

## 7. Implementation Notes

- **Python:** `cvxpy` (convex optimization), `pypfopt` (Black–Litterman, HRP, risk parity), `skfolio`, `PyPortfolioOpt`.
- **Data:** Use shrunk covariance (Ledoit–Wolf), exponential weighting, or factor models to reduce noise.
- **Validation:** Out-of-sample Sharpe, turnover, drawdown, CVaR backtest.
