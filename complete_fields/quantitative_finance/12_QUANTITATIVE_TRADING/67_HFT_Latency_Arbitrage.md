---
title: "67 — Quantitative Strategies for High-Frequency and Latency Arbitrage"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/67_HFT_Latency_Arbitrage.md
document_type: document
last_reviewed: 2026-11-30
---
# 67 — Quantitative Strategies for High-Frequency and Latency Arbitrage

## 67.1 HFT Overview

High-frequency trading (HFT) uses sophisticated algorithms to execute
trades in microseconds to milliseconds, exploiting tiny price
inefficiencies at massive scale. HFT accounts for 50–70% of equity
trading volume in major markets.

### 67.1.1 HFT strategies

- **Market making**: continuously quote bid/ask prices; earn the
  spread on round-trip trades.
- **Statistical arbitrage**: exploit short-term price inefficiencies.
- **Latency arbitrage**: exploit speed advantages to front-run slower
  participants.
- **Momentum ignition**: place large orders to trigger momentum
  algorithms, then profit from the resulting price movement.
- **Order anticipation**: predict large orders before they arrive
  using order-flow signals.

### 67.1.2 HFT infrastructure

- **Colocation**: servers located in exchange data centers to minimize
  latency.
- **Low-latency networks**: dedicated fiber-optic links between
  exchanges and data centers.
- **Hardware acceleration**: FPGAs and ASICs for ultra-low-latency
  order processing.
- **Sophisticated algorithms**: machine learning, statistical models,
  and real-time optimization.

## 67.2 Microstructure for HFT

### 67.2.1 Order book dynamics

The order book is the central mechanism of price discovery. HFT models
it as a stochastic process: orders arrive, are matched, and are
cancelled; the book state evolves continuously.

### 67.2.2 Latency and adverse selection

Latency creates adverse selection: slower participants' quotes are
picked off by faster participants who know the true price. HFT firms
invest heavily in reducing latency to minimize adverse selection.

## 67.3 Regulatory and Ethical Issues

### 67.3.1 Flash crashes

HFT can amplify market moves: algorithms react to each other's orders,
creating feedback loops. The 2010 Flash Crash was partly caused by
HFT algorithms.

### 67.3.2 Spoofing and layering

HFT firms have been accused of spoofing and layering; these practices
are illegal but difficult to detect.

### 67.3.3 Regulation

Regulators have responded with: speed bumps, order-to-trade ratios,
market-wide circuit breakers, and fines for spoofing.

## 67.4 References

- Hasbrouck & Saar, "Low-latency trading", *Journal of Financial
  Markets* 16(4), 2013.
- Budish, Cramton, Shim, "The high-frequency trading arms race",
  *Quarterly Journal of Economics* 130(4), 2015.
- Brogaard, Hendershott, Riordan, "High-frequency trading and price
  discovery", *Review of Financial Studies* 27(8), 2014.
