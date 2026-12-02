---
title: "18 — Systematic Currency and Macro Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/18_Currency_Macro_Strategies.md
document_type: document
last_reviewed: 2026-11-30
---
# 18 — Systematic Currency and Macro Strategies

## 18.1 Currency Trading

Currency markets are the largest and most liquid financial markets,
with $7.5T+ daily volume. Currency strategies exploit macroeconomic
divergences, interest rate differentials, and momentum.

### 18.1.1 Currency carry

The carry trade goes long high-yield currencies and short low-yield
currencies, earning the interest rate differential. Returns are high
in stable markets but vulnerable to sudden reversals (e.g., 2008,
2020) when risk appetite collapses.

### 18.1.2 Currency momentum

Currencies exhibit momentum at medium horizons (1–12 months):
currencies that have appreciated tend to continue appreciating.
This is the currency analogue of equity momentum.

### 18.1.3 Currency value

Currencies revert to long-run equilibrium (purchasing power parity).
Value strategies go long undervalued currencies (cheap relative to
PPP) and short overvalued currencies. Returns are slow and uncertain.

### 18.1.4 Currency volatility

Currencies exhibit volatility risk premium: implied volatility
exceeds realized volatility. Selling currency options (straddles,
strangles) can capture this premium, but with tail risk.

## 18.2 Global Macro Strategies

Global macro strategies bet on macroeconomic trends: economic growth,
inflation, monetary policy, and geopolitical events. They use futures,
forwards, and options across asset classes.

### 18.2.1 Growth trades

- **Long growth**: long equities, commodities, high-yield currencies
  when growth is accelerating.
- **Short growth**: short equities, commodities, high-yield currencies
  when growth is slowing.

### 18.2.2 Inflation trades

- **Long inflation**: long commodities, inflation-linked bonds, short
  nominal bonds when inflation is rising.
- **Short inflation**: short commodities, inflation-linked bonds, long
  nominal bonds when inflation is falling.

### 18.2.3 Monetary policy trades

- **Rate differentials**: long currencies with rising rates, short
  currencies with falling rates.
- **Yield curve**: steepeners (long long bonds, short short bonds)
  when rates are expected to fall; flatteners when rates are expected
  to rise.

## 18.3 Systematic Macro Implementation

### 18.3.1 Signal-based approach

Systematic macro uses quantitative signals (growth, inflation, momentum,
value) to generate trades. Signals are combined and weighted by
confidence and risk.

### 18.3.2 Discretionary approach

Discretionary macro relies on human judgment to identify macro trends
and express views. It is less systematic but can adapt to unprecedented
events that quantitative models miss.

### 18.3.3 Hybrid approach

Most successful macro strategies combine systematic signals with
discretionary judgment: quantitative models provide the framework,
human judgment provides the overlay.

## 18.4 References

- Menkhoff, Sarno, Schmeling, Schrimpf, "Currency momentum strategies",
  *Journal of Financial Economics* 106(3), 2012.
- Lustig, Roussanov, Verdelhan, "Common risk factors in currency
  markets", *Review of Financial Studies* 24(11), 2011.
- Burnside, Eichenbaum, Rebelo, "Carry trade and momentum in currency
  markets", *Annual Review of Financial Economics* 3(1), 2011.
- Ilmanen, *Expected Returns: An Investor's Guide to Harvesting Market
  Premia*, Wiley, 2011.
