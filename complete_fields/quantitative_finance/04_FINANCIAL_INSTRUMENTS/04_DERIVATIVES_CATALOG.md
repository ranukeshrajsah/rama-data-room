---
title: "Derivatives Instruments Catalog: Forwards, Futures, Swaps, Options, and Structured Derivatives"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_INSTRUMENTS/04_DERIVATIVES_CATALOG.md
document_type: document
last_reviewed: 2026-11-30
---
# Derivatives Instruments Catalog: Forwards, Futures, Swaps, Options, and Structured Derivatives

## 1. Overview

Derivatives are financial contracts whose value is derived from an underlying asset, index, or rate. They are used for hedging, speculation, and arbitrage, and they are the foundation of modern risk management. This file catalogs the major derivative instruments: forwards, futures, swaps, options, and structured derivatives. Pricing references the no-arbitrage framework of 01_NO_ARBITRAGE.md and the SDF machinery of 04_FINANCIAL_ECONOMICS.

## 2. Forwards and Futures

### 2.1 Forwards

A forward contract is an agreement to buy or sell an asset at a predetermined price on a future date. It is an over-the-counter (OTC) contract, so it is customized to the needs of the parties.

- **Long position:** agrees to buy the asset at the forward price $F$.
- **Short position:** agrees to sell the asset at the forward price $F$.
- **Payoff at maturity:** long = $S_T - F$, short = $F - S_T$, where $S_T$ is the spot price at maturity.

The forward price is determined by the cost of carry:

$$F = S_0 \cdot \frac{1 + r_f}{1 + r_c},$$

where $r_f$ is the risk-free rate and $r_c$ is the convenience yield (for commodities) or the dividend yield (for equities).

### 2.2 Futures

A futures contract is a standardized forward contract traded on an exchange. It is similar to a forward but with standardized terms (contract size, delivery date, quality specifications) and daily margining (mark-to-market).

- **Margining:** futures positions are marked to market daily; gains and losses are settled daily, which reduces counterparty risk.
- **Clearing:** futures are cleared by a central counterparty (CCP), which guarantees performance and reduces counterparty risk.
- **Delivery:** most futures contracts are settled by delivery of the underlying asset, but many are settled in cash (especially financial futures).

### 2.3 Uses

- **Hedging:** producers and consumers use futures to lock in prices for commodities, currencies, and interest rates.
- **Speculation:** traders use futures to bet on price movements without owning the underlying asset.
- **Arbitrage:** traders use futures to exploit price discrepancies between the futures and spot markets.

## 3. Swaps

A swap is an agreement to exchange cash flows based on different reference rates or indices. The most common swaps are interest rate swaps, currency swaps, and credit default swaps.

### 3.1 Interest Rate Swaps

An interest rate swap is an agreement to exchange fixed and floating interest payments on a notional principal. The fixed-rate payer pays a fixed rate and receives a floating rate (typically LIBOR or SOFR); the floating-rate payer does the opposite.

$$\text{Fixed payer's net payment} = N \cdot (R_{fixed} - R_{floating}) \cdot \frac{\text{days}}{360},$$

where $N$ is the notional principal.

### 3.2 Currency Swaps

A currency swap is an agreement to exchange cash flows in different currencies. It is used to hedge currency risk or to exploit interest rate differentials (covered interest parity).

### 3.3 Credit Default Swaps (CDS)

A credit default swap is an agreement to transfer credit risk from one party to another. The protection buyer pays a periodic premium to the protection seller; if the reference entity defaults, the protection seller pays the protection buyer the loss.

$$\text{CDS premium} = N \cdot s \cdot \frac{\text{days}}{360},$$

where $s$ is the CDS spread (in basis points).

### 3.4 Uses

- **Hedging:** swaps are used to hedge interest rate risk, currency risk, and credit risk.
- **Speculation:** traders use swaps to bet on interest rate movements, currency movements, and credit events.
- **Arbitrage:** traders use swaps to exploit price discrepancies between different markets.

## 4. Options

An option is a contract that gives the holder the right, but not the obligation, to buy or sell an asset at a predetermined price on or before a future date.

### 4.1 Types

- **Call option:** gives the holder the right to buy the asset at the strike price $K$.
- **Put option:** gives the holder the right to sell the asset at the strike price $K$.
- **American option:** can be exercised at any time before maturity.
- **European option:** can be exercised only at maturity.

### 4.2 Pricing

The Black–Scholes–Merton model prices European options on non-dividend-paying stocks:

$$C = S_0 N(d_1) - K e^{-rT} N(d_2),$$

where $d_1 = \frac{\ln(S_0/K) + (r + \sigma^2/2)T}{\sigma\sqrt{T}}$ and $d_2 = d_1 - \sigma\sqrt{T}$. For dividend-paying stocks, the dividend yield is subtracted from the risk-free rate.

### 4.3 Uses

- **Hedging:** options are used to hedge price risk, volatility risk, and tail risk.
- **Speculation:** traders use options to bet on price movements and volatility.
- **Arbitrage:** traders use options to exploit price discrepancies between different markets.

## 5. Structured Derivatives

Structured derivatives are complex derivatives that combine multiple underlying assets or payoffs. They are often used for hedging, speculation, or tax optimization.

### 5.1 Barrier Options

Barrier options are options that are activated or deactivated when the underlying asset reaches a predetermined price level (the "barrier"). They are cheaper than vanilla options because they have additional conditions.

### 5.2 Asian Options

Asian options are options whose payoff is based on the average price of the underlying asset over a period, rather than the price at a single point in time. They are used to hedge volatility risk.

### 5.3 Basket Options

Basket options are options on a basket of assets. They are used to hedge portfolio risk or to speculate on the relative performance of multiple assets.

### 5.4 Exotic Options

Exotic options are non-standard options with complex payoffs. Examples include:

- **Digital options:** pay a fixed amount if the underlying asset reaches a certain level.
- **Lookback options:** pay based on the maximum or minimum price of the underlying asset over a period.
- **Chooser options:** allow the holder to choose whether to exercise a call or put option at maturity.
- **Rainbow options:** pay based on the performance of multiple assets.

## 6. The Role of Derivatives in Risk Management

Derivatives are used for three main purposes:

1. **Hedging:** derivatives are used to hedge price risk, interest rate risk, currency risk, and credit risk.
2. **Speculation:** traders use derivatives to bet on price movements and volatility.
3. **Arbitrage:** traders use derivatives to exploit price discrepancies between different markets.

## 7. The Role of Derivatives in Financial Crises

Derivatives have been implicated in several financial crises:

- **1998 Russian default:** the collapse of Long-Term Capital Management (LTCM) was caused by excessive leverage and the failure of convergence trades.
- **2008 financial crisis:** the crisis was partly caused by the securitization of subprime mortgages and the use of credit default swaps to transfer credit risk.
- **2010 Flash Crash:** the Flash Crash was caused by high-frequency trading algorithms and the use of stop-loss orders.

## 8. Comparative Summary

| Instrument | Underlying | Payoff | Use |
|---|---|---|---|
| Forward | Any asset | $S_T - F$ | Hedging, speculation |
| Futures | Any asset | $S_T - F$ (daily margining) | Hedging, speculation, arbitrage |
| Interest rate swap | Interest rates | $N(R_{fixed} - R_{floating})$ | Hedging, speculation |
| Currency swap | Currencies | $N(R_{currency1} - R_{currency2})$ | Hedging, speculation |
| CDS | Credit risk | $N \cdot s \cdot \text{days}/360$ | Hedging, speculation |
| Call option | Any asset | $\max(S_T - K, 0)$ | Hedging, speculation, arbitrage |
| Put option | Any asset | $\max(K - S_T, 0)$ | Hedging, speculation, arbitrage |
| Barrier option | Any asset | Complex | Hedging, speculation |
| Asian option | Any asset | Average price | Hedging, speculation |
| Basket option | Multiple assets | Complex | Hedging, speculation |
| Exotic option | Any asset | Complex | Hedging, speculation |

## 9. Canonical References

- Hull, J. C., *Options, Futures, and Other Derivatives* (standard derivatives text).
- Black, F., & Scholes, M. (1973), "The Pricing of Options and Corporate Liabilities," *Journal of Political Economy* 81.
- Merton, R. C. (1973), "Theory of Rational Option Pricing," *Bell Journal of Economics and Management Science* 4.
- Cox, J. C., Ross, S. A., & Rubinstein, M. (1979), "Option Pricing: A Simplified Approach," *Journal of Financial Economics* 7.
- Fama, E. F., & French, K. R. (1993), "Common Risk Factors in the Returns on Stocks and Bonds," *Journal of Financial Economics* 33.
- Gorton, G. B., & Metrick, A. (2012), "Securitized Banking and the Run on Repo," *Journal of Financial Economics* 104.

## 10. Deeper Analysis of Derivatives Instruments

### 10.1 Forwards and Futures in Detail

A forward contract is an agreement to buy or sell an asset at a predetermined price on a future date. It is an over-the-counter (OTC) contract, so it is customized to the needs of the parties.

- **Long position:** agrees to buy the asset at the forward price $F$.
- **Short position:** agrees to sell the asset at the forward price $F$.
- **Payoff at maturity:** long = $S_T - F$, short = $F - S_T$, where $S_T$ is the spot price at maturity.

The forward price is determined by the cost of carry:

$$F = S_0 \cdot \frac{1 + r_f}{1 + r_c},$$

where $r_f$ is the risk-free rate and $r_c$ is the convenience yield (for commodities) or the dividend yield (for equities).

A futures contract is a standardized forward contract traded on an exchange. It is similar to a forward but with standardized terms (contract size, delivery date, quality specifications) and daily margining (mark-to-market).

- **Margining:** futures positions are marked to market daily; gains and losses are settled daily, which reduces counterparty risk.
- **Clearing:** futures are cleared by a central counterparty (CCP), which guarantees performance and reduces counterparty risk.
- **Delivery:** most futures contracts are settled by delivery of the underlying asset, but many are settled in cash (especially financial futures).

### 10.2 Swaps in Detail

A swap is an agreement to exchange cash flows based on different reference rates or indices. The most common swaps are interest rate swaps, currency swaps, and credit default swaps.

- **Interest rate swaps:** an agreement to exchange fixed and floating interest payments on a notional principal. The fixed-rate payer pays a fixed rate and receives a floating rate (typically LIBOR or SOFR); the floating-rate payer does the opposite.
- **Currency swaps:** an agreement to exchange cash flows in different currencies. It is used to hedge currency risk or to exploit interest rate differentials (covered interest parity).
- **Credit default swaps (CDS):** an agreement to transfer credit risk from one party to another. The protection buyer pays a periodic premium to the protection seller; if the reference entity defaults, the protection seller pays the protection buyer the loss.

### 10.3 Options in Detail

An option is a contract that gives the holder the right, but not the obligation, to buy or sell an asset at a predetermined price on or before a future date.

- **Call option:** gives the holder the right to buy the asset at the strike price $K$.
- **Put option:** gives the holder the right to sell the asset at the strike price $K$.
- **American option:** can be exercised at any time before maturity.
- **European option:** can be exercised only at maturity.

The Black–Scholes–Merton model prices European options on non-dividend-paying stocks:

$$C = S_0 N(d_1) - K e^{-rT} N(d_2),$$

where $d_1 = \frac{\ln(S_0/K) + (r + \sigma^2/2)T}{\sigma\sqrt{T}}$ and $d_2 = d_1 - \sigma\sqrt{T}$. For dividend-paying stocks, the dividend yield is subtracted from the risk-free rate.

### 10.4 Structured Derivatives in Detail

Structured derivatives are complex derivatives that combine multiple underlying assets or payoffs. They are often used for hedging, speculation, or tax optimization.

- **Barrier options:** options that are activated or deactivated when the underlying asset reaches a predetermined price level (the "barrier"). They are cheaper than vanilla options because they have additional conditions.
- **Asian options:** options whose payoff is based on the average price of the underlying asset over a period, rather than the price at a single point in time. They are used to hedge volatility risk.
- **Basket options:** options on a basket of assets. They are used to hedge portfolio risk or to speculate on the relative performance of multiple assets.
- **Exotic options:** non-standard options with complex payoffs. Examples include digital options, lookback options, chooser options, and rainbow options.

### 10.5 The Role of Derivatives in Risk Management

Derivatives are used for three main purposes:

1. **Hedging:** derivatives are used to hedge price risk, interest rate risk, currency risk, and credit risk.
2. **Speculation:** traders use derivatives to bet on price movements and volatility.
3. **Arbitrage:** traders use derivatives to exploit price discrepancies between different markets.

### 10.6 The Role of Derivatives in Financial Crises

Derivatives have been implicated in several financial crises:

- **1998 Russian default:** the collapse of Long-Term Capital Management (LTCM) was caused by excessive leverage and the failure of convergence trades.
- **2008 financial crisis:** the crisis was partly caused by the securitization of subprime mortgages and the use of credit default swaps to transfer credit risk.
- **2010 Flash Crash:** the Flash Crash was caused by high-frequency trading algorithms and the use of stop-loss orders.
