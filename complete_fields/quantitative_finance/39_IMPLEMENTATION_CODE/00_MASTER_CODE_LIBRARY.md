---
title: "Implementation Code — Core Quantitative Finance Tasks"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/00_MASTER_CODE_LIBRARY.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Annotated Python/NumPy/pandas code for core quant tasks: option pricing, VaR, GARCH, portfolio optimization, backtesting, data ingestion."
---
# Implementation Code — Core Quantitative Finance Tasks

**Status:** Deep (first pass)
**Scope:** Annotated Python/NumPy/pandas code for core quant tasks: option pricing, VaR, GARCH, portfolio optimization, backtesting, data ingestion.

Each example includes: purpose, code, explanation, and pitfalls. All code is production-oriented with error handling and numerical stability considerations.

---

## 1. Black–Scholes Option Pricing

### 1.1 European Call and Put

```python
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

def black_scholes_call(S, K, T, r, sigma, q=0.0):
    """Black-Scholes-Merton European call price.
    
    Parameters:
        S: spot price
        K: strike price
        T: time to maturity (years)
        r: risk-free rate (continuously compounded)
        sigma: volatility (annualized)
        q: continuous dividend yield
    
    Returns:
        Call price
    """
    if T <= 0 or sigma <= 0:
        return max(S * np.exp(-q * T) - K * np.exp(-r * T), 0.0)
    
    d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    
    call = S * np.exp(-q * T) * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    return call

def black_scholes_put(S, K, T, r, sigma, q=0.0):
    """Black-Scholes-Merton European put price via put-call parity."""
    call = black_scholes_call(S, K, T, r, sigma, q)
    return call - S * np.exp(-q * T) + K * np.exp(-r * T)

def implied_volatility(price, S, K, T, r, q=0.0, option_type='call', tol=1e-6):
    """Find implied volatility via Brent's method.
    
    Pitfalls:
        - May fail for deep ITM/OTM options with low prices
        - Use bounds [1e-6, 5.0] for robustness
        - Check for arbitrage violations before inversion
    """
    if price <= 0:
        return np.nan
    
    def bs_price(sigma):
        if option_type == 'call':
            return black_scholes_call(S, K, T, r, sigma, q)
        else:
            return black_scholes_put(S, K, T, r, sigma, q)
    
    try:
        return brentq(lambda sig: bs_price(sig) - price, 1e-6, 5.0, xtol=tol)
    except ValueError:
        return np.nan

# Example usage
if __name__ == "__main__":
    S, K, T, r, sigma = 100.0, 105.0, 1.0, 0.05, 0.20
    call = black_scholes_call(S, K, T, r, sigma)
    put = black_scholes_put(S, K, T, r, sigma)
    print(f"Call: {call:.4f}, Put: {put:.4f}")
    
    # Implied vol from market price
    market_price = 12.0
    iv = implied_volatility(market_price, S, K, T, r)
    print(f"Implied vol: {iv:.4f}")
```

**Pitfalls:**
- `T=0` or `sigma=0` handled via intrinsic value.
- Deep ITM/OTM options may have numerical issues; use `np.log1p` for small values.
- Implied vol inversion fails if price violates no-arbitrage bounds.
- For American options, use binomial tree or finite difference (not BS).

---

## 2. Value at Risk and Expected Shortfall

### 2.1 Parametric VaR

```python
import numpy as np
from scipy.stats import norm

def parametric_var(returns, alpha=0.95, horizon=1):
    """Parametric VaR assuming normal distribution.
    
    Parameters:
        returns: array of historical returns (daily)
        alpha: confidence level (e.g., 0.95 for 95%)
        horizon: time horizon in days
    
    Returns:
        VaR as positive number (loss amount)
    """
    mu = np.mean(returns) * horizon
    sigma = np.std(returns, ddof=1) * np.sqrt(horizon)
    z = norm.ppf(alpha)
    var = -(mu + sigma * z)
    return var

def expected_shortfall_normal(returns, alpha=0.95, horizon=1):
    """Expected Shortfall for normal distribution.
    
    ES = -(mu + sigma * phi(z_alpha) / (1 - alpha))
    where phi is standard normal density.
    """
    mu = np.mean(returns) * horizon
    sigma = np.std(returns, ddof=1) * np.sqrt(horizon)
    z = norm.ppf(alpha)
    phi_z = norm.pdf(z)
    es = -(mu + sigma * phi_z / (1 - alpha))
    return es
```

### 2.2 Historical Simulation VaR

```python
def historical_var(returns, alpha=0.95):
    """Historical simulation VaR.
    
    Uses empirical quantile of past returns.
    Interpolates between order statistics for smooth estimates.
    """
    sorted_returns = np.sort(returns)
    n = len(sorted_returns)
    idx = alpha * n
    
    # Linear interpolation between order statistics
    lower_idx = int(np.floor(idx))
    upper_idx = int(np.ceil(idx))
    weight = idx - lower_idx
    
    var_return = sorted_returns[lower_idx] * (1 - weight) + sorted_returns[upper_idx] * weight
    return -var_return
```

### 2.3 Monte Carlo VaR

```python
def monte_carlo_var(returns, n_sims=100000, alpha=0.95, horizon=1, seed=42):
    """Monte Carlo VaR using bootstrap resampling.
    
    Resamples historical returns with replacement.
    For multi-asset portfolios, use Cholesky decomposition.
    """
    rng = np.random.default_rng(seed)
    n = len(returns)
    
    # Bootstrap resample
    indices = rng.integers(0, n, size=(n_sims, horizon))
    simulated_returns = returns[indices].sum(axis=1)
    
    var = -np.percentile(simulated_returns, (1 - alpha) * 100)
    return var
```

**Pitfalls:**
- VaR is not subadditive; ES is preferred for regulatory capital.
- Historical VaR sensitive to window choice; use 250–500 days for daily data.
- Monte Carlo requires sufficient simulations (>10k) for stable estimates.
- Fat tails: parametric VaR underestimates; use historical or EVT.

---

## 3. GARCH(1,1) Volatility Forecasting

```python
from arch import arch_model
import pandas as pd
import numpy as np

def fit_garch11(returns, p=1, q=1):
    """Fit GARCH(p,q) model to returns.
    
    Parameters:
        returns: pandas Series of returns (not prices)
        p, q: GARCH orders
    
    Returns:
        Fitted model results
    """
    # Scale returns for numerical stability
    returns_scaled = returns * 100  # Convert to percentage
    
    model = arch_model(returns_scaled, mean='Constant', vol='GARCH', p=p, q=q, dist='normal')
    results = model.fit(disp='off')
    
    return results

def garch_forecast(results, horizon=1):
    """Generate GARCH volatility forecast.
    
    Returns:
        Forecasted volatility (annualized if returns are daily)
    """
    forecast = results.forecast(horizon=horizon)
    # forecast.variance is in scaled units; convert back
    vol_forecast = np.sqrt(forecast.variance.iloc[-1].values) / 100
    return vol_forecast

# Example usage
if __name__ == "__main__":
    # Load returns (example)
    # returns = pd.read_csv('returns.csv', index_col=0, parse_dates=True).iloc[:, 0]
    
    # Fit GARCH(1,1)
    # results = fit_garch11(returns)
    # print(results.summary())
    # 
    # # Forecast
    # vol = garch_forecast(results, horizon=1)
    # print(f"1-day vol forecast: {vol:.4f}")
    # print(f"Annualized: {vol * np.sqrt(252):.4f}")
```

**Pitfalls:**
- `arch` package requires returns, not prices; convert prices to returns first.
- Scaling returns improves numerical stability; unscale forecasts.
- GARCH assumes conditional heteroskedasticity; check for remaining autocorrelation in squared residuals.
- For heavy tails, use `dist='t'` or `dist='GED'` instead of normal.
- GARCH persistence near 1 (IGARCH) may cause convergence issues.

---

## 4. Portfolio Optimization

### 4.1 Mean-Variance Optimization

```python
import numpy as np
from scipy.optimize import minimize

def mean_variance_optimization(expected_returns, cov_matrix, risk_aversion=1.0, constraints=None):
    """Mean-variance optimization.
    
    Parameters:
        expected_returns: array of expected returns
        cov_matrix: covariance matrix
        risk_aversion: risk aversion parameter (gamma)
        constraints: optional constraints dict
    
    Returns:
        Optimal weights
    """
    n = len(expected_returns)
    
    def objective(weights):
        portfolio_return = np.dot(weights, expected_returns)
        portfolio_variance = np.dot(weights, np.dot(cov_matrix, weights))
        return -portfolio_return + 0.5 * risk_aversion * portfolio_variance
    
    # Constraints: weights sum to 1, optionally long-only
    constraints_list = [{'type': 'eq', 'fun': lambda w: np.sum(w) - 1.0}]
    if constraints and constraints.get('long_only', True):
        bounds = [(0, 1)] * n
    else:
        bounds = [(None, None)] * n
    
    # Initial guess: equal weight
    x0 = np.ones(n) / n
    
    result = minimize(objective, x0, method='SLSQP', bounds=bounds, constraints=constraints_list)
    return result.x

def tangency_portfolio(expected_returns, cov_matrix, risk_free_rate):
    """Compute tangency portfolio (max Sharpe ratio).
    
    Uses analytical solution for unconstrained case.
    """
    excess_returns = expected_returns - risk_free_rate
    cov_inv = np.linalg.inv(cov_matrix)
    weights = cov_inv @ excess_returns
    weights = weights / np.sum(weights)
    return weights
```

**Pitfalls:**
- Estimation error in expected returns and covariance dominates; use shrinkage or factor models.
- Long-only constraint may be unrealistic for some strategies; test both.
- For large universes, use Ledoit-Wolf shrinkage for covariance.
- Transaction costs ignored; implement turnover penalty.

---

## 5. Backtesting Framework

### 5.1 Basic Vectorized Backtester

```python
import pandas as pd
import numpy as np

def backtest_strategy(prices, signal_fn, initial_capital=1_000_000, commission=0.001):
    """Vectorized backtesting framework.
    
    Parameters:
        prices: DataFrame of prices (index=dates, columns=assets)
        signal_fn: function(prices) -> DataFrame of positions (-1 to 1)
        initial_capital: starting capital
        commission: transaction cost per trade
    
    Returns:
        Dictionary with equity curve, returns, metrics
    """
    # Generate signals
    positions = signal_fn(prices)
    
    # Calculate returns
    returns = prices.pct_change().fillna(0)
    
    # Position returns (lagged to avoid look-ahead)
    position_returns = positions.shift(1) * returns
    
    # Portfolio returns
    portfolio_returns = position_returns.sum(axis=1)
    
    # Transaction costs
    trades = positions.diff().abs()
    transaction_costs = trades.sum(axis=1) * commission
    portfolio_returns = portfolio_returns - transaction_costs
    
    # Equity curve
    equity_curve = initial_capital * (1 + portfolio_returns).cumprod()
    
    # Metrics
    total_return = equity_curve.iloc[-1] / initial_capital - 1
    annualized_return = (1 + total_return) ** (252 / len(prices)) - 1
    volatility = portfolio_returns.std() * np.sqrt(252)
    sharpe = (annualized_return - 0.02) / volatility if volatility > 0 else 0
    max_drawdown = (equity_curve / equity_curve.cummax() - 1).min()
    
    return {
        'equity_curve': equity_curve,
        'returns': portfolio_returns,
        'total_return': total_return,
        'annualized_return': annualized_return,
        'volatility': volatility,
        'sharpe_ratio': sharpe,
        'max_drawdown': max_drawdown,
        'trades': trades.sum().sum()
    }

# Example: Simple momentum strategy
def momentum_signal(prices, lookback=20):
    """Simple momentum: long if price > price N days ago."""
    returns = prices.pct_change(lookback)
    signal = (returns > 0).astype(float) * 0.5  # 50% position
    return signal
```

**Pitfalls:**
- **Look-ahead bias:** Signals must use only past data; use `.shift(1)` for positions.
- **Survivorship bias:** Include delisted securities; use point-in-time data.
- **Transaction costs:** Must include commissions, slippage, market impact.
- **Overfitting:** Use out-of-sample testing, walk-forward, deflated Sharpe ratio.
- **Data frequency:** Daily vs. intraday affects results; be consistent.

---

## 6. Data Ingestion and Processing

### 6.1 Loading Market Data

```python
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta

def download_stock_data(ticker, start_date, end_date):
    """Download stock data from Yahoo Finance.
    
    Note: yfinance is unofficial; for production use, prefer paid APIs
    (Bloomberg, Refinitiv, Polygon, Alpha Vantage).
    """
    df = yf.download(ticker, start=start_date, end=end_date, progress=False)
    df.columns = df.columns.str.lower()
    df.index = pd.to_datetime(df.index)
    return df

def download_multiple_stocks(tickers, start_date, end_date):
    """Download multiple stocks and align dates."""
    data = {}
    for ticker in tickers:
        try:
            df = download_stock_data(ticker, start_date, end_date)
            data[ticker] = df['close']
        except Exception as e:
            print(f"Failed to download {ticker}: {e}")
    
    prices = pd.DataFrame(data)
    prices = prices.dropna(how='all')  # Drop dates with no data
    prices = prices.ffill().fillna(method='bfill')  # Forward/backward fill
    return prices
```

### 6.2 Data Cleaning

```python
def clean_price_data(prices):
    """Clean price data: handle missing values, outliers, corporate actions."""
    # Check for missing values
    missing_pct = prices.isna().mean()
    print(f"Missing data: {missing_pct.max():.2%} max")
    
    # Forward fill small gaps (up to 5 days)
    prices_cleaned = prices.ffill(limit=5)
    
    # Detect and handle outliers (e.g., bad ticks)
    returns = prices_cleaned.pct_change()
    outlier_threshold = 0.20  # 20% daily move
    outliers = returns.abs() > outlier_threshold
    
    if outliers.any().any():
        print(f"Warning: {outliers.sum().sum()} potential outliers detected")
        # Replace outliers with NaN and re-interpolate
        prices_cleaned[outliers] = np.nan
        prices_cleaned = prices_cleaned.interpolate(method='linear')
    
    return prices_cleaned
```

**Pitfalls:**
- **Survivorship bias:** yfinance only returns currently-listed stocks; use CRSP/Compustat for research.
- **Corporate actions:** Prices may not be adjusted; use adjusted close.
- **Time zones:** Ensure consistent time zones for global data.
- **Rate limits:** Free APIs have limits; use caching, batching, paid APIs for production.

---

## 7. Summary of Best Practices

| Task | Best Practice | Pitfall to Avoid |
|------|---------------|------------------|
| Option pricing | Use scipy for CDF; validate with put-call parity | Forgetting dividends; wrong time units |
| VaR | Use ES for regulatory; historical for fat tails | Assuming normality; ignoring correlation |
| GARCH | Use `arch` package; check residuals | Using prices instead of returns; ignoring scaling |
| Portfolio opt | Use shrinkage; include transaction costs | Estimation error; ignoring constraints |
| Backtesting | Vectorized; out-of-sample; deflated Sharpe | Look-ahead bias; survivorship bias; overfitting |
| Data ingestion | Point-in-time; adjust for corporate actions | Stale data; unadjusted prices; rate limits |

---

## 8. References

- Hull (2018), *Options, Futures, and Other Derivatives* — option pricing formulas.
- McNeil, Frey, Embrechts (2015), *Quantitative Risk Management* — VaR/ES methods.
- Engle (2002), *Dynamic Conditional Correlation* — GARCH extensions.
- Grinold and Kahn (2000), *Active Portfolio Management* — portfolio optimization.
- López de Prado (2018), *Advances in Financial Machine Learning* — backtesting best practices.
- Pardo (2008), *The Evaluation and Optimization of Trading Strategies* — backtesting methodology.
