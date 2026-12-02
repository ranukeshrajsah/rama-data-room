---
title: "Machine Learning for Financial Time Series: Transformers, LSTM, XGBoost, Conformal, Survival, Hawkes, LOB, Market Making"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/39_IMPLEMENTATION_CODE/13_ML_FINANCIAL_SERIES_ADVANCED.md
document_type: document
last_reviewed: 2026-11-30
division: "39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `torch`/`tensorflow`, `xgboost`, `numpy`, `pandas`"
---
# Machine Learning for Financial Time Series: Transformers, LSTM, XGBoost, Conformal, Survival, Hawkes, LOB, Market Making

**Division:** 39_IMPLEMENTATION_CODE · **Difficulty:** advanced · **Prerequisites:** `torch`/`tensorflow`, `xgboost`, `numpy`, `pandas`

This note covers the modern ML stack for quantitative finance: transformer and LSTM architectures for price prediction, XGBoost for credit scoring, conformal prediction for calibrated VaR, survival analysis for credit default timing, Hawkes process simulation for order flow clustering, LOB reconstruction from tick data, and an Avellaneda–Stoikov market-making simulator.

## 1. Transformer for financial time series

```python
import torch
import torch.nn as nn
import numpy as np

class PositionalEncoding(nn.Module):
    def __init__(self, d_model, max_len=5000):
        super().__init__()
        pe = torch.zeros(max_len, d_model)
        position = torch.arange(0, max_len, dtype=torch.float).unsqueeze(1)
        div_term = torch.exp(torch.arange(0, d_model, 2).float() *
                             (-np.log(10000.0) / d_model))
        pe[:, 0::2] = torch.sin(position * div_term)
        pe[:, 1::2] = torch.cos(position * div_term)
        self.register_buffer('pe', pe.unsqueeze(0))

    def forward(self, x):
        return x + self.pe[:, :x.size(1)]

class FinancialTransformer(nn.Module):
    def __init__(self, n_features, d_model=64, nhead=4, num_layers=3,
                 dim_feedforward=128, dropout=0.1):
        super().__init__()
        self.input_proj = nn.Linear(n_features, d_model)
        self.pos_enc = PositionalEncoding(d_model)
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=d_model, nhead=nhead, dim_feedforward=dim_feedforward,
            dropout=dropout, batch_first=True, activation='gelu')
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers)
        self.output = nn.Linear(d_model, 1)

    def forward(self, x):
        # x: (batch, seq_len, n_features)
        x = self.input_proj(x)
        x = self.pos_enc(x)
        x = self.transformer(x)
        # Use last token for prediction
        return self.output(x[:, -1, :]).squeeze(-1)

# Example: predict next-day return from past 20 days of OHLCV
n_features = 5  # open, high, low, close, volume (normalized)
model = FinancialTransformer(n_features=n_features, d_model=64, nhead=4)
print(f"Model parameters: {sum(p.numel() for p in model.parameters()):,}")
```


## 2. LSTM for price prediction

```python
class LSTMPricePredictor(nn.Module):
    def __init__(self, input_size=5, hidden_size=64, num_layers=2,
                 dropout=0.2, output_size=1):
        super().__init__()
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers,
                           batch_first=True, dropout=dropout)
        self.fc = nn.Linear(hidden_size, output_size)

    def forward(self, x):
        # x: (batch, seq_len, input_size)
        out, _ = self.lstm(x)
        # Use last hidden state
        return self.fc(out[:, -1, :]).squeeze(-1)

# Training loop (simplified)
def train_lstm(model, train_loader, val_loader, epochs=50, lr=1e-3):
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    criterion = nn.MSELoss()

    for epoch in range(epochs):
        model.train()
        for X_batch, y_batch in train_loader:
            optimizer.zero_grad()
            pred = model(X_batch)
            loss = criterion(pred, y_batch)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            optimizer.step()

        # Validation
        model.eval()
        val_loss = 0
        with torch.no_grad():
            for X_batch, y_batch in val_loader:
                pred = model(X_batch)
                val_loss += criterion(pred, y_batch).item()
        val_loss /= len(val_loader)

        if epoch % 10 == 0:
            print(f"Epoch {epoch}: val_loss={val_loss:.6f}")

    return model
```

## 3. XGBoost for credit scoring

```python
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report

# Example: credit default prediction
def train_credit_model(X, y):
    """
    X: features (income, age, credit_score, debt_ratio, etc.)
    y: 1 = default, 0 = no default
    """
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    model = xgb.XGBClassifier(
        n_estimators=200,
        max_depth=4,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        objective='binary:logistic',
        eval_metric='auc',
        random_state=42,
        use_label_encoder=False,
    )

    model.fit(
        X_train, y_train,
        eval_set=[(X_test, y_test)],
        verbose=False
    )

    # Predictions
    y_pred_prob = model.predict_proba(X_test)[:, 1]
    y_pred = model.predict(X_test)

    auc = roc_auc_score(y_test, y_pred_prob)
    print(f"AUC: {auc:.4f}")
    print(classification_report(y_test, y_pred))

    # Feature importance
    importance = pd.Series(model.feature_importances_, index=X.columns)
    print("\nTop features:")
    print(importance.sort_values(ascending=False).head(10))

    return model, auc

# Synthetic example
np.random.seed(42)
n_samples = 10000
X_credit = pd.DataFrame({
    "income": np.random.lognormal(10, 0.5, n_samples),
    "age": np.random.randint(18, 70, n_samples),
    "credit_score": np.random.normal(650, 50, n_samples),
    "debt_ratio": np.random.beta(2, 5, n_samples),
    "num_accounts": np.random.poisson(3, n_samples),
})
y_credit = (np.random.rand(n_samples) <
            1 / (1 + np.exp(-(X_credit["credit_score"] - 600)/100))).astype(int)

model_credit, auc_credit = train_credit_model(X_credit, y_credit)
```

## 4. Conformal prediction for calibrated VaR

```python
def conformalized_quantile_regression(X_train, y_train, X_calib, y_calib,
                                       X_test, alpha=0.05):
    """
    Conformalized Quantile Regression (CQR) for VaR.
    Provides finite-sample coverage guarantee.
    """
    import statsmodels.api as sm

    # Fit quantile regression on training data
    X_train_c = sm.add_constant(X_train)
    X_calib_c = sm.add_constant(X_calib)
    X_test_c = sm.add_constant(X_test)

    qr_model = sm.QuantReg(y_train, X_train_c)
    qr_res = qr_model.fit(q=alpha, max_iter=1000)

    # Predict on calibration set
    y_calib_pred = qr_res.predict(X_calib_c)
    # Nonconformity scores: |y - q_pred|
    scores = np.abs(y_calib - y_calib_pred)

    # Conformal quantile
    n = len(scores)
    q_level = np.ceil((n + 1) * (1 - alpha)) / n
    q_conformal = np.quantile(scores, q_level)

    # Predict on test set
    y_test_pred = qr_res.predict(X_test_c)
    # Adjusted prediction intervals
    lower = y_test_pred - q_conformal
    upper = y_test_pred + q_conformal

    # Coverage check on test (if y_test available)
    return {
        "lower": lower,
        "upper": upper,
        "q_conformal": q_conformal,
        "alpha": alpha,
    }

# Example: VaR for portfolio returns
# Features: lagged returns, volatility, market returns
returns_port = spy_returns / 100
features = pd.DataFrame({
    "lag1": returns_port.shift(1),
    "lag2": returns_port.shift(2),
    "vol5": returns_port.rolling(5).std(),
    "vol20": returns_port.rolling(20).std(),
}).dropna()

# Align with returns
valid_idx = features.index[20:]  # skip warmup
y = returns_port.loc[valid_idx].values
X = features.loc[valid_idx].values

# Split: train, calibrate, test
n = len(X)
X_train, X_calib, X_test = X[:int(0.5*n)], X[int(0.5*n):int(0.75*n)], X[int(0.75*n):]
y_train, y_calib, y_test = y[:int(0.5*n)], y[int(0.5*n):int(0.75*n)], y[int(0.75*n):]

cqr_result = conformalized_quantile_regression(X_train, y_train, X_calib, y_calib,
                                                X_test, alpha=0.05)

# Check coverage
coverage = ((y_test >= cqr_result["lower"]) & (y_test <= cqr_result["upper"])).mean()
print(f"\nCQR Coverage: {coverage:.3f} (target: {1-0.05:.3f})")
print(f"Conformal adjustment: {cqr_result['q_conformal']:.6f}")
```

## 5. Survival analysis for credit default

```python
from lifelines import CoxPHFitter, KaplanMeierFitter

def credit_survival_analysis(data, duration_col, event_col, features):
    """
    Cox proportional hazards model for credit default.
    data: DataFrame with duration, event, features
    """
    cph = CoxPHFitter()
    cph.fit(data[[duration_col, event_col] + features],
            duration_col=duration_col, event_col=event_col)

    cph.print_summary()

    # Survival curve for average borrower
    survival_curve = cph.predict_survival_function(
        data[features].mean().to_frame().T)

    return cph, survival_curve

# Example: synthetic credit data
np.random.seed(42)
n_borrowers = 1000
credit_data = pd.DataFrame({
    "duration": np.random.exponential(5, n_borrowers),  # years to default/censor
    "event": np.random.binomial(1, 0.3, n_borrowers),   # 1=default, 0=censored
    "credit_score": np.random.normal(650, 50, n_borrowers),
    "income": np.random.lognormal(10, 0.5, n_borrowers),
    "debt_ratio": np.random.beta(2, 5, n_borrowers),
    "age": np.random.randint(18, 70, n_borrowers),
})

cph_model, surv_curve = credit_survival_analysis(
    credit_data, "duration", "event",
    ["credit_score", "income", "debt_ratio", "age"])

# Hazard ratios
print("\nHazard ratios (exp(coef)):")
print(np.exp(cph_model.params_).round(3))
```

## 6. Hawkes process simulation

```python
def hawkes_simulation(mu, alpha, beta, T, n_simulations=1):
    """
    Simulate univariate Hawkes process with exponential kernel.
    lambda(t) = mu + alpha * sum_{t_i < t} exp(-beta*(t - t_i))
    Returns: list of event times for each simulation
    """
    all_events = []

    for _ in range(n_simulations):
        events = []
        t = 0.0
        lambda_t = mu

        while t < T:
            # Time to next event: Exp(lambda_t)
            dt = np.random.exponential(1.0 / lambda_t)
            t += dt

            if t > T:
                break

            events.append(t)

            # Update intensity: add excitation, decay existing
            # For exponential kernel, intensity after event at t_i:
            # lambda(t) = mu + alpha * sum exp(-beta*(t - t_i))
            # We track intensity recursively
            # (Simplified: recompute from all events — O(n²) but clear)
            lambda_t = mu
            for t_i in events:
                lambda_t += alpha * np.exp(-beta * (t - t_i))

        all_events.append(events)

    return all_events

# Example: simulate order arrivals
mu = 0.5    # baseline intensity (events/sec)
alpha = 0.3 # excitation parameter
beta = 1.0  # decay rate
T = 10.0    # 10 seconds

events = hawkes_simulation(mu, alpha, beta, T, n_simulations=1)[0]
print(f"\nHawkes process: {len(events)} events in {T}s")
print(f"Mean inter-arrival: {np.mean(np.diff(events)):.3f}s")
print(f"Intensity at end: {mu + alpha * len(events) * np.exp(-beta * (T - events[-1])):.2f}")

# Branching ratio: alpha/beta < 1 for stationarity
print(f"Branching ratio (alpha/beta): {alpha/beta:.2f} (<1 = stationary)")
```

## 7. LOB reconstruction from tick data

```python
def reconstruct_lob(tick_data, n_levels=10):
    """
    Reconstruct limit order book from tick-by-tick trade/quote data.
    tick_data: DataFrame with columns [timestamp, price, size, side]
    side: 'B' (bid), 'S' (ask), 'T' (trade)
    Returns: order book snapshots
    """
    bids = {}  # price -> size
    asks = {}
    snapshots = []

    for _, row in tick_data.iterrows():
        price, size, side = row["price"], row["size"], row["side"]

        if side == "B":
            if size == 0:
                bids.pop(price, None)
            else:
                bids[price] = size
        elif side == "S":
            if size == 0:
                asks.pop(price, None)
            else:
                asks[price] = size
        elif side == "T":
            # Trade: remove from opposite side
            if row.get("aggressor") == "buy":
                # Remove from asks
                if asks:
                    best_ask = min(asks.keys())
                    asks[best_ask] = max(0, asks[best_ask] - size)
                    if asks[best_ask] == 0:
                        del asks[best_ask]
            else:
                if bids:
                    best_bid = max(bids.keys())
                    bids[best_bid] = max(0, bids[best_bid] - size)
                    if bids[best_bid] == 0:
                        del bids[best_bid]

        # Snapshot every N ticks
        if len(snapshots) % 100 == 0:
            top_bids = sorted(bids.items(), reverse=True)[:n_levels]
            top_asks = sorted(asks.items())[:n_levels]
            snapshots.append({
                "timestamp": row["timestamp"],
                "bids": top_bids,
                "asks": top_asks,
                "mid": (top_bids[0][0] + top_asks[0][0]) / 2 if top_bids and top_asks else np.nan,
                "spread": top_asks[0][0] - top_bids[0][0] if top_bids and top_asks else np.nan,
            })

    return pd.DataFrame(snapshots)
```

## 8. Avellaneda–Stoikov market making

```python
def avellaneda_stoikov_simulation(S0, T, kappa, gamma, sigma, A, n_steps=1000):
    """
    Simulate Avellaneda-Stoikov market maker.
    S0: initial mid price
    T: time horizon
    kappa: order arrival intensity decay
    gamma: risk aversion
    sigma: volatility
    A: intensity parameter
    Returns: inventory, cash, P&L paths
    """
    dt = T / n_steps
    inventory = 0
    cash = 0
    mid_price = S0

    inv_path = [inventory]
    cash_path = [cash]
    mid_path = [mid_price]

    for i in range(n_steps):
        # Reservation price: r = S - q*gamma*sigma^2*(T-t)
        t = i * dt
        reservation = mid_price - inventory * gamma * sigma**2 * (T - t)

        # Optimal spread: delta = gamma*sigma^2*(T-t) + (2/gamma)*ln(1 + gamma/kappa)
        spread = gamma * sigma**2 * (T - t) + (2/gamma) * np.log(1 + gamma/kappa)

        # Bid/ask prices
        bid = reservation - spread/2
        ask = reservation + spread/2

        # Order arrival intensities (exponential decay in distance from mid)
        lambda_bid = A * np.exp(-kappa * (mid_price - bid))
        lambda_ask = A * np.exp(-kappa * (ask - mid_price))

        # Simulate order arrivals (Poisson)
        buy_arrival = np.random.poisson(lambda_bid * dt)
        sell_arrival = np.random.poisson(lambda_ask * dt)

        # Execute orders
        for _ in range(buy_arrival):
            inventory += 1
            cash -= bid
        for _ in range(sell_arrival):
            inventory -= 1
            cash += ask

        # Update mid price (random walk for simplicity)
        mid_price += sigma * np.sqrt(dt) * np.random.randn()

        inv_path.append(inventory)
        cash_path.append(cash)
        mid_path.append(mid_price)

    # Final P&L
    final_pnl = cash + inventory * mid_price - S0 * 0  # mark-to-market
    return {
        "inventory": np.array(inv_path),
        "cash": np.array(cash_path),
        "mid": np.array(mid_path),
        "final_pnl": final_pnl,
        "max_inventory": np.max(np.abs(inv_path)),
        "final_inventory": inventory,
    }

# Example
np.random.seed(42)
mm_result = avellaneda_stoikov_simulation(
    S0=100, T=1.0, kappa=1.5, gamma=0.1, sigma=0.02, A=10, n_steps=1000)

print("\nAvellaneda-Stoikov Market Making:")
print(f"  Final P&L: {mm_result['final_pnl']:.2f}")
print(f"  Max inventory: {mm_result['max_inventory']}")
print(f"  Final inventory: {mm_result['final_inventory']}")
print(f"  Inventory std: {mm_result['inventory'].std():.2f}")
```

## 9. References

- Vaswani, A. et al. (2017). *Attention Is All You Need.* NeurIPS.
- Hochreiter, S. & Schmidhuber, J. (1997). *Long Short-Term Memory.* Neural Computation 9(8).
- Chen, T. & Guestrin, C. (2016). *XGBoost: A Scalable Tree Boosting System.* KDD.
- Hawkes, A. G. (1971). *Spectra of Some Self-Exciting and Mutually Exciting Point Processes.* Biometrika 58(1).
- Avellaneda, M. & Stoikov, S. (2008). *High-Frequency Trading in a Limit Order Book.* Quantitative Finance 8(3).
- Vovk, V. et al. (2005). *Algorithmic Learning in a Random World*.
- Cox, D. R. (1972). *Regression Models and Life-Tables.* JRSS-B 34(2).
