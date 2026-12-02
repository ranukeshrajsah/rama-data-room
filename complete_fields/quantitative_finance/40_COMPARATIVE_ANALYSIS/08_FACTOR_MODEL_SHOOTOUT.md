---
title: "Comparative Analysis — Factor Model Shootout: APT vs Fama–French vs PCA Factors"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/08_FACTOR_MODEL_SHOOTOUT.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Head-to-head comparison of asset pricing factor models: theoretical (APT), empirical (Fama–French 3/5-factor), and statistical (PCA) approaches for explaining cross-sectional returns and building factor portfolios."
---
# Comparative Analysis — Factor Model Shootout: APT vs Fama–French vs PCA Factors

**Status:** Deep (expanded)
**Scope:** Head-to-head comparison of asset pricing factor models: theoretical (APT), empirical (Fama–French 3/5-factor), and statistical (PCA) approaches for explaining cross-sectional returns and building factor portfolios.

---

## 1. Theoretical Foundations

| Dimension | APT (Ross 1976) | Fama–French (1993, 2015) | PCA Factors |
|-----------|-----------------|---------------------------|-------------|
| Nature | Theoretical | Empirical | Statistical |
| Factors | Unspecified $K$ factors | Mkt, SMB, HML, RMW, CMA | Principal components |
| Estimation | Factor betas + risk premia | Time-series regression | Eigen decomposition |
| Interpretation | Systematic risk | Size, value, profitability, investment | Variance-explaining |
| Traded? | Factors may be non-traded | Factors are long-short portfolios | Not traded |
| Number of factors | $K$ (unknown) | 3 or 5 | Arbitrary |

**Key distinction:** APT is a theory (no unique factor set); Fama–French is an empirical model (specific factors chosen to fit data); PCA is a statistical procedure (factors maximize explained variance, not necessarily risk premia).

---







## 2. Arbitrage Pricing Theory (APT)

### 2.1 Model

$$R_i = r_f + \sum_{k=1}^K \beta_{ik} \lambda_k + \varepsilon_i,$$

where $\lambda_k$ is the risk premium of factor $k$ and $\varepsilon_i$ is idiosyncratic (diversifiable) risk.

### 2.2 Properties

- **Theoretical foundation:** no-arbitrage implies expected returns are linear in factor betas.
- **Factor identification:** factors are not uniquely determined — any spanning set works.
- **Empirical implementation:** requires choosing factors (macro variables, portfolios, PCA components) and estimating betas.
- **Limitation:** factor selection is ex post; no guidance on which factors matter.

---

## 3. Fama–French Models

### 3.1 Three-Factor Model (1993)

$$R_i - R_f = \alpha_i + \beta_i (R_m - R_f) + s_i SMB + h_i HML + \varepsilon_i,$$

- **SMB:** Small Minus Big — size factor (small-cap minus large-cap returns).
- **HML:** High Minus Low — value factor (high book-to-market minus low).
- **Factors are long-short portfolios** — tradable, observable.

### 3.2 Five-Factor Model (2015)

Adds:
- **RMW:** Robust Minus Weak — profitability factor.
- **CMA:** Conservative Minus Aggressive — investment factor.

$$R_i - R_f = \alpha_i + \beta_i (R_m - R_f) + s_i SMB + h_i HML + r_i RMW + c_i CMA + \varepsilon_i.$$

### 3.3 Empirical Performance

- **Three-factor:** explains ~90% of cross-sectional variation in US stock returns (vs. ~70% for CAPM).
- **Five-factor:** further improves fit, especially for profitability and investment anomalies.
- **Limitations:** factors are US-specific; post-1973 sample dependence; data-mining concerns (Harvey–Liu–Zhu 2016); factors may not be priced risks in other markets.

### 3.4 International Evidence

Fama–French factors work reasonably in developed markets but are weaker in emerging markets. Country-specific factors may be needed.

---

## 4. PCA Factors

### 4.1 Method

Compute eigenvectors of the return covariance matrix:

$$\Sigma = \frac{1}{T}\sum_{t=1}^T (R_t - \bar R)(R_t - \bar R)^\top = V \Lambda V^\top,$$

where columns of $V$ are principal components (eigenvectors) and $\Lambda$ is diagonal of eigenvalues (variance explained).

### 4.2 Properties

- **Statistical, not economic:** PCs maximize explained variance, not risk premia.
- **First PC ≈ market:** the first principal component typically resembles the market factor.
- **Subsequent PCs:** capture sector/industry factors, style factors, etc.
- **Advantages:** data-driven, no prior factor selection, captures all systematic risk.
- **Limitations:** PCs are not tradable portfolios (need to construct tradable versions); no economic interpretation; unstable over time; doesn't directly give risk premia.

### 4.3 Applications

- **Risk decomposition:** attribute portfolio risk to PCs.
- **Factor timing:** trade PC portfolios based on factor momentum/valuation.
- **PCA-based factor models:** use first $K$ PCs as factors in APT framework.

---

## 5. Empirical Evidence Summary

| Finding | Evidence | Source |
|---------|----------|--------|
| FF 3-factor explains most cross-section | R² ~90% vs CAPM ~70% | Fama–French (1993) |
| FF 5-factor improves fit | Better for profitability/investment | Fama–French (2015) |
| PCA first component ≈ market | High correlation with market return | Standard result |
| Factors are priced risks | Risk premia are statistically significant | Fama–French (1993, 2015) |
| Data-mining concerns | 316+ factors published | Harvey–Liu–Zhu (2016) |
| International factors weaker | FF factors less effective outside US | Fama–French (2012) |

---

## 6. Regime Dependence

| Regime | Best performer | Why |
|--------|---------------|-----|
| US equities, post-1973 | Fama–French 5-factor | Best empirical fit |
| Global equities | FF + country factors | FF weaker internationally |
| Risk decomposition | PCA | Unbiased variance decomposition |
| Factor timing | PCA-based factors | Tradable, data-driven |
| Theoretical pricing | APT | General framework |
| Emerging markets | Country-specific factors + PCA | FF factors less effective |

---

## 7. Recommendation Matrix

| Use case | Primary choice | Fallback | Avoid |
|----------|---------------|----------|-------|
| Explaining US stock returns | FF 5-factor | FF 3-factor | CAPM |
| Global equity allocation | FF + country factors | PCA factors | Pure CAPM |
| Risk decomposition | PCA | FF factors | — |
| Factor timing / trading | PCA-based factors | FF factors | Non-traded factors |
| Theoretical asset pricing | APT | — | Pure statistical |
| Cost of equity estimation | FF 5-factor | FF 3-factor | CAPM |
| Emerging markets | Country factors + PCA | FF (with caution) | Pure FF |

**Bottom line:** Fama–French 5-factor is the best practical model for US equity return explanation; PCA is best for risk decomposition and factor timing; APT is the theoretical foundation; CAPM is obsolete for empirical work.

**Canonical references:** Ross (1976) APT; Fama & French (1993, 2015); Harvey, Liu, Zhu (2016) "...and the Cross-Section of Expected Returns"; Fama & French (2012) "Size, Value, and Momentum in International Stock Returns"; Cochrane (2005) *Asset Pricing*.
