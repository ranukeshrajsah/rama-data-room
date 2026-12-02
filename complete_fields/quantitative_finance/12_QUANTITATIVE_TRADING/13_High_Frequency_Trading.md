---
title: "13 — High-Frequency Trading and Latency Arbitrage"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/13_High_Frequency_Trading.md
document_type: document
last_reviewed: 2026-11-30
---
# 13 — High-Frequency Trading and Latency Arbitrage

## 13.1 The HFT Landscape

High-frequency trading (HFT) is the use of sophisticated algorithms
to execute trades in microseconds to milliseconds, exploiting tiny
price inefficiencies at massive scale. HFT accounts for 50–70% of
equity trading volume in major markets and dominates market making,
arbitrage, and liquidity provision.

### 13.1.1 HFT strategies

- **Market making**: continuously quote bid/ask prices; earn the
  spread on round-trip trades (see 04).
- **Statistical arbitrage**: exploit short-term price inefficiencies;
  typically market-neutral and high-turnover.
- **Latency arbitrage**: exploit speed advantages to front-run slower
  participants; increasingly difficult due to exchange protections.
- **Momentum ignition**: place large orders to trigger momentum
  algorithms, then profit from the resulting price movement.
- **Order anticipation**: predict large orders before they arrive
  using order-flow signals.

### 13.1.2 HFT infrastructure

HFT requires specialized infrastructure:

- **Colocation**: servers located in exchange data centers to minimize
  latency (microseconds).
- **Low-latency networks**: dedicated fiber-optic links between
  exchanges and data centers.
- **Hardware acceleration**: FPGAs and ASICs for ultra-low-latency
  order processing.
- **Sophisticated algorithms**: machine learning, statistical models,
  and real-time optimization.

## 13.2 Market Microstructure for HFT

### 13.2.1 Order book dynamics

The order book is the central mechanism of price discovery. HFT models
it as a stochastic process: orders arrive, are matched, and are
cancelled; the book state evolves continuously. Key features:

- **Queue position**: the probability of a fill depends on queue
  position at the best bid/ask.
- **Order flow imbalance**: net buying vs. selling pressure predicts
  short-term price moves (see 06).
- **Market impact**: large orders move prices; the square-root law
  (see 05) quantifies this.

### 13.2.2 Latency and adverse selection

Latency creates adverse selection: slower participants' quotes are
picked off by faster participants who know the true price. HFT firms
invest heavily in reducing latency to minimize adverse selection.

## 13.3 Regulatory and Ethical Issues

### 13.3.1 Flash crashes

HFT can amplify market moves: algorithms react to each other's orders,
creating feedback loops. The 2010 Flash Crash (Dow dropped 9% in
minutes) was partly caused by HFT algorithms.

### 13.3.2 Spoofing and layering

HFT firms have been accused of spoofing (placing large orders with no
intention to execute, to manipulate prices) and layering (placing
orders at multiple price levels to create false demand). These
practices are illegal but difficult to detect.

### 13.3.3 Regulation

Regulators have responded with: (i) speed bumps (minimum order
resting times), (ii) order-to-trade ratios (limits on cancellations),
(iii) market-wide circuit breakers, and (iv) fines for spoofing.

## 13.4 The Future of HFT

HFT is evolving toward: (i) machine learning for signal generation,
(ii) decentralized finance (DeFi) for new markets, (iii) quantum
computing for ultra-low-latency computation, and (iv) regulatory
arbitrage across jurisdictions.

## 13.5 References

- Hasbrouck & Saar, "Low-latency trading", *Journal of Financial
  Markets* 16(4), 2013.
- Budish, Cramton, Shim, "The high-frequency trading arms race:
  frequent batch auctions as a market design response", *Quarterly
  Journal of Economics* 130(4), 2015.
- Brogaard, Hendershott, Riordan, "High-frequency trading and price
  discovery", *Review of Financial Studies* 27(8), 2014.
- SEC, "Findings regarding market events of May 6, 2010", 2010.
