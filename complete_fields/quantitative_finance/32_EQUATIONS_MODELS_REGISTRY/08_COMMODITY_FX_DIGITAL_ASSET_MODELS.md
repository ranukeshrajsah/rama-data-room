---
title: "Equations and Models Registry — Commodities, FX, and Digital Assets"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/32_EQUATIONS_MODELS_REGISTRY/08_COMMODITY_FX_DIGITAL_ASSET_MODELS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Commodity pricing models, FX models, crypto/DeFi quantitative models."
---
# Equations and Models Registry — Commodities, FX, and Digital Assets

**Status:** Deep
**Scope:** Commodity pricing models, FX models, crypto/DeFi quantitative models.

---

## 1. Commodity Pricing Models

### 1.1 Gibson–Schwartz (1990)

Short-term deviation $x_t$ and long-term equilibrium $S_\infty$:
$$dS_t = (r - \delta)S_t dt + \sigma_1 S_t dW_1$$
$$d\delta_t = \kappa(\alpha - \delta_t)dt + \sigma_2 dW_2$$
$$dW_1 dW_2 = \rho dt$$

**Futures price:**
$$F(S_t, \delta_t, T) = S_t e^{(r-\delta_t)(T-t)} + \text{convexity adjustment}$$

**When to use:** Energy, metals; mean-reverting convenience yield.

**Canonical reference:** Gibson and Schwartz (1990), *Journal of Finance* 45(3), 959–976.

### 1.2 Schwartz Three-Factor (1997)

Adds stochastic interest rates:
$$dr_t = a(b - r_t)dt + \sigma_r dW_r$$

**When to use:** Long-dated commodity options; interest rate risk.

**Canonical reference:** Schwartz (1997), "Stochastic Behavior of Commodity Prices: Implications for Valuation and Hedging," *Journal of Finance* 52(3), 923–973.

### 1.3 Schwartz–Smith (2000)

Two-factor: short-term deviation + long-term equilibrium:
$$d\chi_t = -\kappa\chi_t dt + \sigma_\chi dW_\chi$$
$$d\xi_t = \mu_\xi dt + \sigma_\xi dW_\xi$$

Spot: $\ln S_t = \chi_t + \xi_t$.

**When to use:** Spot vs. futures; convenience yield; long-dated options.

**Canonical reference:** Schwartz and Smith (2000), "Short-Term Variations and Long-Term Dynamics in Commodity Prices," *Management Science* 46(7), 893–911.

### 1.4 Clewlow–Strickland

Interest rate + spot + convenience yield; tractable futures options.

### 1.5 Benth et al. — Exponential Lévy

Commodity spot as exponential Lévy process; futures via Fourier methods.

**Canonical reference:** Clewlow and Strickland (2000), *Energy Derivatives*; Benth, Koekebakker, Ollmar (2008), *Stochastic Modelling of Electricity and Related Markets*.

---


## 2. FX Models

### 2.1 Garman–Kohlhagen

$$C = S_0 e^{-r_f T}N(d_1) - Ke^{-r_d T}N(d_2)$$
$$d_1 = \frac{\ln(S_0/K) + (r_d - r_f + \sigma^2/2)T}{\sigma\sqrt{T}}$$

Foreign exchange option; replaces Black–Scholes with two rates.

### 2.2 Triangular FX Models

Spot, interest rate differential, and volatility as three factors; e.g., Malz (2014), "Currency Hedging for International Portfolios."

### 2.3 Covered Interest Parity (CIP)

$$F = S\frac{(1+r_d)^T}{(1+r_f)^T}$$

Post-2008, CIP deviations (cross-currency basis) are significant.

### 2.4 Uncovered Interest Parity (UIP)

$$E[S_{t+T}] = S_t\frac{(1+r_d)^T}{(1+r_f)^T}$$

Often violated; carry trade profits.

### 2.5 FX Carry

$$r_{carry} = r_f - r_d$$

Long high-yield, short low-yield currencies; crash risk.

**Canonical reference:** Lustig, Roussanov, Verdelhan (2011), "Common Risk Factors in Currency Markets," *Review of Financial Studies* 24(11), 3731–3777; Menkhoff et al. (2012), "Currency Momentum Strategies," *Journal of Financial Economics* 106(3).

---

## 3. Digital Assets and DeFi

### 3.1 Crypto Asset Pricing

- **Bitcoin:** No cash flows; value from scarcity, network effects, adoption.
- **Ethereum:** Gas fees, staking yield, DeFi TVL.
- **Stablecoins:** Pegged to fiat; collateralization or algorithmic.

### 3.2 On-Chain Metrics

- **NVT ratio:** Network Value to Transactions.
- **MVRV:** Market Value to Realized Value.
- **SOPR:** Spent Output Profit Ratio.
- **Exchange flows:** Inflows/outflows predict price.

### 3.3 DeFi Mechanics

- **AMMs:** Constant product $x \cdot y = k$; impermanent loss.
- **Lending:** Utilization rate determines interest rate (e.g., Aave kinked model).
- **Liquidations:** Health factor < 1 triggers liquidation; cascade risk.

### 3.4 Derivatives on Crypto

- **Futures:** Perpetual swaps with funding rate; quarterly dated futures.
- **Options:** Deribit, CME; implied vol surfaces.
- **DeFi options:** Hegic, Lyra; on-chain settlement.

### 3.5 Staking and Yield

$$APY = \frac{\text{rewards}}{\text{stake}} \cdot \frac{1}{\text{time}}$$

Slashing risk; lock-up periods; opportunity cost.

**Canonical reference:** Harvey, Ramachandran, Santoro (2021), "DeFi and the Future of Finance"; Schär (2021), "Decentralized Finance: On Blockchain- and Smart Contract-Based Financial Markets," *Federal Reserve Bank of St. Louis Review*.

---

## 4. Commodity-Linked and Inflation-Linked Models

### 4.1 Commodity-Linked Bonds

$$P = \sum_{t} \frac{C_t \cdot \text{Index}_t}{(1+r)^t}$$

### 4.2 Inflation-Linked Bonds (TIPS, Linkers)

$$P_t = P_{real} \cdot \frac{CPI_t}{CPI_0}$$

Real yield = nominal yield - inflation.

### 4.3 Breakeven Inflation

$$BEI = \frac{(1+y_{nominal})}{(1+y_{real})} - 1$$

Market-implied inflation expectation.

---

## 5. Model Comparison

| Model | Asset | Factors | Tractability | Calibration | Use Case |
|-------|-------|---------|--------------|-------------|----------|
| Gibson–Schwartz | Commodity | Spot, convenience | Medium | Medium | Energy |
| Schwartz 3-factor | Commodity | Spot, convenience, rates | Medium | Slow | Long-dated |
| Schwartz–Smith | Commodity | Short, long | High | Medium | Spot/futures |
| Garman–Kohlhagen | FX | Spot, two rates | High | Fast | FX options |
| SABR | Rates/FX | Forward, vol | High | Fast | Swaptions |
| Crypto NVT | Crypto | On-chain | Low | N/A | Valuation |

## 6. Implementation Notes

- **Python:** `QuantLib` (`GarmanKohlhagenEngine`, `SchwartzSmithModel`), `crypto` libraries, `web3.py` for on-chain data.
- **Data:** Commodity curves (CME, ICE), FX fixings (WM/Reuters), on-chain data (Glassnode, CryptoQuant, Dune Analytics).
- **Validation:** Put–call parity for FX options; no-arbitrage for commodity curves; peg stability for stablecoins.
