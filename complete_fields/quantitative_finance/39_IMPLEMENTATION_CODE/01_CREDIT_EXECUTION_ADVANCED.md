---
title: "Implementation Code — Credit, Execution, and Advanced Topics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/01_CREDIT_EXECUTION_ADVANCED.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "CDS pricing, copula models, pairs trading, order book analysis, and numerical methods — annotated code with pitfalls."
---
# Implementation Code — Credit, Execution, and Advanced Topics

**Status:** Deep (first pass)
**Scope:** CDS pricing, copula models, pairs trading, order book analysis, and numerical methods — annotated code with pitfalls.

---

## 1. CDS Spread Approximation and Bootstrapping

```python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

def cds_par_spread(pd_curve, recovery=0.4, payment_freq=4):
    """Approximate par CDS spread from hazard rate curve.
    
    Parameters:
        pd_curve: function(t) -> cumulative PD to time t
        recovery: recovery rate (e.g., 0.4)
        payment_freq: payments per year (4 = quarterly)
    
    Returns:
        Approximate par spread (annualized)
    """
    T = 5.0  # 5-year CDS
    dt = 1.0 / payment_freq
    
    # Premium leg: sum of discounted expected payments
    premium_leg = 0
    t = dt
    while t <= T:
        # Survival to payment date
        survival = 1 - pd_curve(t)
        # Discount factor (assume flat 3% for simplicity)
        df = np.exp(-0.03 * t)
        premium_leg += dt * df * survival
        t += dt
    
    # Protection leg: integral of discounted expected loss
    def integrand(t):
        # Default density = dPD/dt
        eps = 0.001
        default_density = (pd_curve(t + eps) - pd_curve(t - eps)) / (2 * eps)
        df = np.exp(-0.03 * t)
        return (1 - recovery) * df * default_density
    
    protection_leg, _ = quad(integrand, 0, T)
    
    spread = protection_leg / premium_leg
    return spread

def bootstrap_hazard_rates(cds_spreads, maturities, recovery=0.4):
    """Bootstrap piecewise-constant hazard rates from CDS spreads.
    
    Parameters:
        cds_spreads: array of market CDS spreads (annualized)
        maturities: array of maturities in years
        recovery: recovery rate
    
    Returns:
        Array of hazard rates for each period
    """
    n = len(cds_spreads)
    hazard_rates = np.zeros(n)
    
    for i in range(n):
        T = maturities[i]
        s = cds_spreads[i]
        
        # Solve for hazard rate that matches spread
        # Simplified: assume flat hazard for each period
        def spread_error(h):
            # PD curve: piecewise constant hazard
            def pd_curve(t):
                cumulative_hazard = 0
                for j in range(i):
                    cumulative_hazard += hazard_rates[j] * (maturities[j] - (maturities[j-1] if j > 0 else 0))
                if t > maturities[i-1] if i > 0 else t > 0:
                    cumulative_hazard += h * (min(t, T) - (maturities[i-1] if i > 0 else 0))
                return 1 - np.exp(-cumulative_hazard)
            
            return cds_par_spread(pd_curve, recovery) - s
        
        try:
            hazard_rates[i] = brentq(spread_error, 1e-6, 1.0)
        except ValueError:
            hazard_rates[i] = s / (1 - recovery)  # Fallback approximation
    
    return hazard_rates
```

**Pitfalls:**
- CDS spreads are quoted in bp (basis points); convert to decimal (divide by 10,000).
- Recovery rate assumption (40%) is standard but varies by seniority.
- Bootstrapping is sensitive to bid-ask spreads and interpolation method.
- For production, use QuantLib's `MidPointCdsEngine` or `IsdaCdsEngine`.

---

## 2. Gaussian Copula for Portfolio Credit Risk

```python
import numpy as np
from scipy.stats import norm

def vasicek_loss_distribution(pd, rho, n_simulations=10000, seed=42):
    """Large homogeneous pool loss distribution (Vasicek approximation).
    
    Parameters:
        pd: probability of default (uniform across portfolio)
        rho: asset correlation
        n_simulations: number of Monte Carlo simulations
    
    Returns:
        Array of portfolio loss rates
    """
    rng = np.random.default_rng(seed)
    
    # Systematic factor
    M = rng.standard_normal(n_simulations)
    
    # Conditional PD given systematic factor
    conditional_pd = norm.cdf((norm.ppf(pd) + np.sqrt(rho) * M) / np.sqrt(1 - rho))
    
    # For infinitely granular portfolio, loss = conditional PD
    # For finite portfolio, add idiosyncratic noise
    losses = conditional_pd
    
    return losses

def cdo_tranche_expected_loss(pd, rho, tranche_attachment, tranche_detachment, n_simulations=10000):
    """Expected loss for a CDO tranche.
    
    Parameters:
        pd: underlying PD
        rho: asset correlation
        tranche_attachment: lower bound of tranche (e.g., 0.03 for 3%)
        tranche_detachment: upper bound (e.g., 0.07 for 7%)
        n_simulations: Monte Carlo simulations
    
    Returns:
        Expected tranche loss rate
    """
    losses = vasicek_loss_distribution(pd, rho, n_simulations)
    
    # Tranche loss: max(min(loss - attachment, detachment - attachment), 0) / (detachment - attachment)
    tranche_losses = np.maximum(np.minimum(losses - tranche_attachment, tranche_detachment - tranche_attachment), 0)
    tranche_losses = tranche_losses / (tranche_detachment - tranche_attachment)
    
    return np.mean(tranche_losses)
```

**Pitfalls:**
- Gaussian copula underestimates tail dependence; use Student-t copula for crisis correlation.
- Single-factor assumption insufficient for heterogeneous portfolios.
- Calibration to tranche prices is unstable; use regularization.
- For production, use `creditutils` (OpenGamma) or QuantLib.

---

## 3. Pairs Trading Backtest

```python
import pandas as pd
import numpy as np
from statsmodels.tsa.stattools import coint
from scipy.optimize import minimize

def find_cointegrated_pairs(prices, max_pairs=20):
    """Find cointegrated pairs using Engle-Granger test.
    
    Parameters:
        prices: DataFrame of prices (columns = tickers)
        max_pairs: maximum number of pairs to return
    
    Returns:
        List of (ticker1, ticker2, hedge_ratio, pvalue) tuples
    """
    tickers = prices.columns.tolist()
    pairs = []
    
    for i in range(len(tickers)):
        for j in range(i + 1, len(tickers)):
            try:
                # Test cointegration
                score, pvalue, _ = coint(prices[tickers[i]], prices[tickers[j]])
                if pvalue < 0.05:  # Significant at 5%
                    # Estimate hedge ratio via OLS
                    X = prices[tickers[i]].values
                    Y = prices[tickers[j]].values
                    hedge_ratio = np.polyfit(X, Y, 1)[0]
                    pairs.append((tickers[i], tickers[j], hedge_ratio, pvalue))
            except Exception as e:
                continue
    
    # Sort by p-value (most significant first)
    pairs.sort(key=lambda x: x[3])
    return pairs[:max_pairs]

def pairs_trading_backtest(prices, pairs, entry_z=2.0, exit_z=0.5, holding_period=20):
    """Backtest pairs trading strategy.
    
    Parameters:
        prices: DataFrame of prices
        pairs: list of (ticker1, ticker2, hedge_ratio, pvalue)
        entry_z: z-score threshold for entry
        exit_z: z-score threshold for exit
        holding_period: maximum holding period in days
    
    Returns:
        Dictionary with trades and performance metrics
    """
    trades = []
    
    for ticker1, ticker2, hedge_ratio, _ in pairs:
        # Compute spread
        spread = prices[ticker1] - hedge_ratio * prices[ticker2]
        spread_mean = spread.rolling(60).mean()
        spread_std = spread.rolling(60).std()
        z_score = (spread - spread_mean) / spread_std
        
        # Generate signals
        position = pd.Series(0, index=prices.index)
        in_position = False
        holding_days = 0
        
        for i in range(len(z_score)):
            if not in_position and abs(z_score.iloc[i]) > entry_z:
                # Enter position
                position.iloc[i] = -np.sign(z_score.iloc[i])  # Short if z > entry, long if z < -entry
                in_position = True
                holding_days = 0
            elif in_position:
                holding_days += 1
                if abs(z_score.iloc[i]) < exit_z or holding_days > holding_period:
                    # Exit position
                    position.iloc[i] = 0
                    in_position = False
                else:
                    position.iloc[i] = position.iloc[i - 1]
        
        # Calculate returns
        returns = prices.pct_change()
        pair_returns = position.shift(1) * (returns[ticker1] - hedge_ratio * returns[ticker2])
        
        trades.append({
            'pair': (ticker1, ticker2),
            'returns': pair_returns,
            'trades': (position != 0).sum()
        })
    
    return trades
```

**Pitfalls:**
- Cointegration test assumes linear relationship; check for non-linear cointegration.
- Hedge ratio estimated in-sample may not hold out-of-sample.
- Transaction costs can eliminate profits; include commissions and slippage.
- Pairs trading has crash risk (e.g., 2008); use stop-loss and position limits.

---

## 4. Order Book Analysis (High-Frequency)

```python
import pandas as pd
import numpy as np

def order_book_imbalance(bid_depth, ask_depth):
    """Calculate order book imbalance.
    
    Parameters:
        bid_depth: array of bid sizes at each price level
        ask_depth: array of ask sizes at each price level
    
    Returns:
        Imbalance ratio (-1 to 1)
    """
    total_bid = np.sum(bid_depth)
    total_ask = np.sum(ask_depth)
    imbalance = (total_bid - total_ask) / (total_bid + total_ask)
    return imbalance

def spread_calculation(bid_prices, ask_prices, bid_sizes, ask_sizes):
    """Calculate bid-ask spread and weighted mid price.
    
    Parameters:
        bid_prices: array of bid prices (best to worst)
        ask_prices: array of ask prices (best to worst)
        bid_sizes: array of bid sizes
        ask_sizes: array of ask sizes
    
    Returns:
        Dictionary with spread, mid, weighted mid
    """
    best_bid = bid_prices[0]
    best_ask = ask_prices[0]
    
    spread = best_ask - best_bid
    mid = (best_bid + best_ask) / 2
    
    # Weighted mid using top 5 levels
    weights = 1 / np.arange(1, 6)  # Higher weight to better prices
    weighted_bid = np.sum(bid_prices[:5] * bid_sizes[:5] * weights[:len(bid_sizes[:5])]) / np.sum(bid_sizes[:5] * weights[:len(bid_sizes[:5])])
    weighted_ask = np.sum(ask_prices[:5] * ask_sizes[:5] * weights[:len(ask_sizes[:5])]) / np.sum(ask_sizes[:5] * weights[:len(ask_sizes[:5])])
    weighted_mid = (weighted_bid + weighted_ask) / 2
    
    return {
        'spread': spread,
        'mid': mid,
        'weighted_mid': weighted_mid,
        'spread_bps': spread / mid * 10000
    }

def estimate_rol_spread(returns):
    """Estimate effective bid-ask spread using Roll (1984) model.
    
    Parameters:
        returns: array of returns (or price changes)
    
    Returns:
        Estimated spread (as decimal)
    """
    # Roll model: Cov(r_t, r_{t-1}) = -S^2/4
    cov = np.cov(returns[1:], returns[:-1])[0, 1]
    if cov < 0:
        spread = 2 * np.sqrt(-cov)
    else:
        spread = 0  # No negative autocorrelation; spread may be zero or model misspecified
    return spread
```

**Pitfalls:**
- Order book data is massive; use efficient data structures (kdb+, ClickHouse).
- Quote stuffing and spoofing can distort imbalance signals.
- Roll model assumes no drift; for trending markets, use Hasbrouck or effective spread estimators.
- Microstructure noise requires specialized estimators (pre-averaging, TSRV).

---

## 5. Numerical Methods for Option Pricing

### 5.1 Monte Carlo with Variance Reduction

```python
import numpy as np
from scipy.stats import norm

def monte_carlo_asian_option(S0, K, T, r, sigma, n_paths=100000, n_steps=252, option_type='call', seed=42):
    """Monte Carlo pricing for Asian option (arithmetic average).
    
    Parameters:
        S0: initial spot price
        K: strike price
        T: maturity
        r: risk-free rate
        sigma: volatility
        n_paths: number of Monte Carlo paths
        n_steps: number of time steps
        option_type: 'call' or 'put'
    
    Returns:
        Option price
    """
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    
    # Generate price paths
    # Using antithetic variates for variance reduction
    Z = rng.standard_normal((n_paths // 2, n_steps))
    Z = np.vstack([Z, -Z])  # Antithetic variates
    
    log_returns = (r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z
    log_prices = np.log(S0) + np.cumsum(log_returns, axis=1)
    prices = np.exp(log_prices)
    
    # Asian option: average of prices
    avg_price = np.mean(prices, axis=1)
    
    # Payoff
    if option_type == 'call':
        payoff = np.maximum(avg_price - K, 0)
    else:
        payoff = np.maximum(K - avg_price, 0)
    
    # Discount and average
    option_price = np.exp(-r * T) * np.mean(payoff)
    
    return option_price

def monte_carlo_barrier_option(S0, K, T, r, sigma, barrier, barrier_type='down_and_out', option_type='call', n_paths=100000, n_steps=252, seed=42):
    """Monte Carlo pricing for barrier option.
    
    Parameters:
        barrier: barrier price
        barrier_type: 'down_and_out', 'up_and_out', 'down_and_in', 'up_and_in'
    """
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    
    Z = rng.standard_normal((n_paths, n_steps))
    log_returns = (r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z
    log_prices = np.log(S0) + np.cumsum(log_returns, axis=1)
    prices = np.exp(log_prices)
    
    # Check barrier breach
    if barrier_type == 'down_and_out':
        breached = np.any(prices < barrier, axis=1)
    elif barrier_type == 'up_and_out':
        breached = np.any(prices > barrier, axis=1)
    elif barrier_type == 'down_and_in':
        breached = np.any(prices < barrier, axis=1)
    elif barrier_type == 'up_and_in':
        breached = np.any(prices > barrier, axis=1)
    
    # Terminal price and payoff
    terminal_price = prices[:, -1]
    if option_type == 'call':
        payoff = np.maximum(terminal_price - K, 0)
    else:
        payoff = np.maximum(K - terminal_price, 0)
    
    # Apply barrier condition
    if 'out' in barrier_type:
        payoff = np.where(breached, 0, payoff)
    else:  # 'in'
        payoff = np.where(breached, payoff, 0)
    
    option_price = np.exp(-r * T) * np.mean(payoff)
    return option_price
```

**Pitfalls:**
- Monte Carlo has $O(1/\sqrt{N})$ convergence; use variance reduction (antithetic, control variates, importance sampling).
- Barrier options require many time steps for accurate barrier detection.
- For American options, use Longstaff-Schwartz or PDE methods.
- For high-dimensional problems (basket options), use quasi-Monte Carlo or sparse grids.

---

## 6. Summary of Code Best Practices

| Task | Library | Key Pitfall |
|------|---------|-------------|
| Option pricing | `scipy.stats`, `QuantLib` | American options need numerical methods |
| CDS pricing | `QuantLib` (`MidPointCdsEngine`) | Recovery rate assumption; bootstrap stability |
| Copula models | `copulas` package | Gaussian copula underestimates tails |
| Pairs trading | `statsmodels`, `arch` | Transaction costs; regime changes |
| Order book | `pandas`, `numpy` | Data size; microstructure noise |
| Monte Carlo | `numpy`, `scipy` | Variance reduction; convergence rate |
| Backtesting | `vectorbt`, `zipline`, custom | Look-ahead bias; survivorship bias |
| Data ingestion | `yfinance`, `pandas_datareader` | Rate limits; data quality; survivorship bias |

---

## 7. References

- Hull (2018), *Options, Futures, and Other Derivatives* — formulas and methods.
- Glasserman (2004), *Monte Carlo Methods in Financial Engineering* — variance reduction, exotic options.
- Lando (1998), *Credit Risk Modeling* — CDS pricing, copulas.
- Avellaneda and Lee (2010), "Statistical Arbitrage in the US Equities Market" — pairs trading.
- Bouchaud et al. (2018), *Trades, Quotes and Prices* — market microstructure.
- López de Prado (2018), *Advances in Financial Machine Learning* — backtesting best practices.
