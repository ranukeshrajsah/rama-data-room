---
title: "Backtesting Framework: Vectorized and Event-Driven"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/07_BACKTESTING_FRAMEWORK.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `pandas`, `backtrader` or custom"
---
# Backtesting Framework: Vectorized and Event-Driven

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `numpy`, `pandas`, `backtrader` or custom

A backtest simulates a trading strategy on historical data to estimate performance. Two paradigms dominate: **vectorized** (pandas/NumPy, fast but limited order types) and **event-driven** (bar-by-bar or tick-by-tick simulation, realistic but slower). This note implements both, plus performance metrics and walk-forward validation.

## 1. Vectorized backtester (pandas)

```python
import numpy as np
import pandas as pd

def vectorized_backtest(prices, signals, initial_capital=100_000,
                        fee_bps=5, slippage_bps=2):
    """
    prices: pd.Series of close prices (datetime index)
    signals: pd.Series of target positions (-1, 0, 1) or weights
    Returns: dict with equity curve, trades, metrics
    """
    returns = prices.pct_change().fillna(0)
    # Position at time t applies to return at t+1 (avoid lookahead)
    pos = signals.shift(1).fillna(0)

    # Transaction costs on position changes
    trades = pos.diff().fillna(pos.iloc[0])
    cost = (fee_bps + slippage_bps) / 10_000 * trades.abs()

    # Strategy returns = position * asset return - costs
    strat_ret = pos * returns - cost

    # Equity curve
    equity = initial_capital * (1 + strat_ret).cumprod()

    return {
        "equity": equity,
        "returns": strat_ret,
        "trades": trades,
        "positions": pos,
    }

# Example: 50/200 moving average crossover on SPY
import yfinance as yf
df = yf.download("SPY", start="2015-01-01", end="2024-12-31", progress=False)
prices = df["Close"].squeeze()

sma50 = prices.rolling(50).mean()
sma200 = prices.rolling(200).mean()
signal = pd.Series(0, index=prices.index)
signal[sma50 > sma200] = 1
signal[sma50 < sma200] = -1  # or 0 for long-only

bt = vectorized_backtest(prices, signal)
print("Final equity:", f"${bt['equity'].iloc[-1]:,.0f}")
print("Buy & hold:", f"${initial_capital * (1 + prices.pct_change().fillna(0)).cumprod().iloc[-1]:,.0f}")
```

**Commentary.** The critical line is `signals.shift(1)` — this enforces that the position decided at close $t$ earns the return from $t$ to $t+1$, eliminating lookahead bias. Transaction costs are charged on position changes only.





## 2. Event-driven backtester

```python
class EventDrivenBacktester:
    """Bar-by-bar event-driven backtester with order management."""
    def __init__(self, data, strategy, initial_capital=100_000,
                 fee_bps=5, slippage_bps=2):
        self.data = data              # DataFrame: Open, High, Low, Close, Volume
        self.strategy = strategy      # object with on_bar(bar, portfolio) method
        self.cash = initial_capital
        self.positions = {}           # symbol -> shares
        self.portfolio_value = []
        self.trades = []
        self.fee_bps = fee_bps
        self.slippage_bps = slippage_bps

    def run(self):
        for i, (date, bar) in enumerate(self.data.iterrows()):
            # 1. Update portfolio value
            pv = self.cash
            for sym, shares in self.positions.items():
                pv += shares * bar["Close"] if isinstance(bar, pd.Series) else shares * bar[sym]["Close"]
            self.portfolio_value.append({"date": date, "value": pv})

            # 2. Generate signals
            signals = self.strategy.on_bar(bar, self)

            # 3. Execute orders
            for order in signals:
                self._execute(order, bar)

        return pd.DataFrame(self.portfolio_value).set_index("date"), pd.DataFrame(self.trades)

    def _execute(self, order, bar):
        sym = order["symbol"]
        qty = order["quantity"]
        price = bar["Close"] * (1 + self.slippage_bps/10_000 * np.sign(qty))
        cost = abs(qty * price) * self.fee_bps / 10_000

        # Check cash for buys
        if qty > 0 and qty * price + cost > self.cash:
            qty = (self.cash - cost) / price  # max affordable
            if qty <= 0:
                return

        # Execute
        self.cash -= qty * price + cost
        self.positions[sym] = self.positions.get(sym, 0) + qty
        if self.positions[sym] == 0:
            del self.positions[sym]

        self.trades.append({
            "symbol": sym, "quantity": qty, "price": price,
            "cost": cost, "timestamp": bar.name if hasattr(bar, 'name') else None
        })

# Example strategy: buy-and-hold SPY
class BuyAndHold:
    def __init__(self):
        self.entered = False
    def on_bar(self, bar, portfolio):
        if not self.entered and isinstance(bar, pd.Series):
            self.entered = True
            return [{"symbol": "SPY", "quantity": 100}]
        return []

# Single-asset version (simplified)
class SPYB&H:
    def __init__(self):
        self.entered = False
    def on_bar(self, bar, bt):
        if not self.entered:
            self.entered = True
            return [{"symbol": "SPY", "quantity": 100}]
        return []
```

## 3. Performance metrics

```python
def performance_metrics(returns, periods_per_year=252):
    """Standard backtest metrics."""
    returns = returns.dropna()
    total_return = (1 + returns).prod() - 1
    n_years = len(returns) / periods_per_year
    cagr = (1 + total_return)**(1/n_years) - 1
    vol = returns.std() * np.sqrt(periods_per_year)
    sharpe = returns.mean() / returns.std() * np.sqrt(periods_per_year) \
             if returns.std() > 0 else 0
    # Drawdown
    cummax = (1 + returns).cumprod().cummax()
    drawdown = (1 + returns).cumprod() / cummax - 1
    max_dd = drawdown.min()
    # Calmar ratio
    calmar = cagr / abs(max_dd) if max_dd != 0 else np.inf
    # Sortino (downside deviation)
    downside = returns[returns < 0]
    down_vol = downside.std() * np.sqrt(periods_per_year)
    sortino = returns.mean() / down_vol * np.sqrt(periods_per_year) \
              if down_vol > 0 else np.inf

    return {
        "total_return": total_return,
        "cagr": cagr,
        "volatility": vol,
        "sharpe": sharpe,
        "sortino": sortino,
        "max_drawdown": max_dd,
        "calmar": calmar,
        "win_rate": (returns > 0).mean(),
    }

# Use on vectorized backtest
eq = bt["equity"]
bt_returns = eq.pct_change().dropna()
metrics = performance_metrics(bt_returns)
for k, v in metrics.items():
    print(f"{k}: {v:.4f}")
```

## 4. Walk-forward validation

```python
from sklearn.model_selection import TimeSeriesSplit

def walk_forward_backtest(prices, signal_fn, train_window=252, test_window=63,
                          initial_capital=100_000):
    """Walk-forward: train on window, test on next window."""
    results = []
    n = len(prices)
    start = train_window

    while start + test_window <= n:
        train_end = start
        test_end = start + test_window

        # Generate signals on test period only
        test_prices = prices.iloc[start:test_end]
        test_signals = signal_fn(test_prices)

        # Backtest on test period
        bt = vectorized_backtest(test_prices, test_signals,
                                  initial_capital=initial_capital)
        results.append({
            "start": test_prices.index[0],
            "end": test_prices.index[-1],
            "return": bt["equity"].iloc[-1]/initial_capital - 1,
            "equity": bt["equity"],
        })
        start += test_window  # roll forward

    return results

# Example: momentum strategy
def momentum_signal(prices, lookback=20):
    mom = prices.pct_change(lookback)
    return pd.Series(np.where(mom > 0, 1, 0), index=prices.index)

wf_results = walk_forward_backtest(prices, lambda p: momentum_signal(p, 20))
wf_returns = pd.Series([r["return"] for r in wf_results])
print(f"\nWalk-forward: {len(wf_results)} folds")
print(f"Mean fold return: {wf_returns.mean()*100:.2f}%")
print(f"Std: {wf_returns.std()*100:.2f}%")
print(f"Positive folds: {(wf_returns > 0).mean()*100:.1f}%")
```

## 5. Common pitfalls

- **Lookahead bias:** using future data in signal generation. Always shift signals by at least 1 period.
- **Survivorship bias:** testing on only currently-listed assets. Use point-in-time constituents.
- **Overfitting:** too many parameters tuned on the same data. Use walk-forward or nested cross-validation.
- **Transaction costs:** ignoring fees/slippage. A 5 bps round-trip cost on a 1% edge strategy can erase all profits.
- **Data snooping:** testing many strategies and reporting only the best. Use deflated Sharpe ratio (Bailey & López de Prado 2014).

## 6. References

- Bailey, D. H. & López de Prado, M. (2014). *The Deflated Sharpe Ratio.* J. Portfolio Management 40(5).
- López de Prado, M. (2018). *Advances in Financial Machine Learning*, Ch. 7–8.
- Pardo, R. (2008). *The Evaluation and Optimization of Trading Strategies*, 2nd ed.
- `backtrader` documentation: https://www.backtrader.com
