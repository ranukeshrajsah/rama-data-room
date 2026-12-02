---
title: "23.15 Crypto Market Structure: Exchanges, Custody, OTC, and Derivatives"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/23_DIGITAL_ASSETS_DEFI/15_CRYPTO_MARKET_STRUCTURE_EXCHANGES_CUSTODY_OTC_DERIVATIVES.md
document_type: document
last_reviewed: 2026-11-30
---
# 23.15 Crypto Market Structure: Exchanges, Custody, OTC, and Derivatives

## 1. Introduction and Notation

Crypto markets span centralized exchanges (CEXs), decentralized exchanges (DEXs), over-the-counter (OTC) desks, custodians, and derivatives venues. Understanding market structure is essential for execution, risk management, and regulatory compliance. This file covers venue types, order flow, custody models, and derivatives market structure.

## 2. Exchange Types

### 2.1 Centralized exchanges (CEXs)

CEXs operate as intermediaries: users deposit funds, trade on internal order books, and withdraw. Major venues: Binance, Coinbase, Kraken, OKX, Bybit, Deribit (derivatives).

**Market structure characteristics**:

- **Custodial**: exchange holds user funds → counterparty risk.
- **Order book**: limit/market orders matched internally.
- **Fee structure**: maker/taker fees (typically 0.02–0.1%).
- **KYC/AML**: regulatory compliance requirements.
- **Insurance**: some offer theft insurance (Coinbase, Binance historically).

**Worked example 2.1.** Binance BTC/USDT pair: daily volume ~$20B, spread ~0.01%, depth at top-of-book ~$5M. A $1M market buy sweeps multiple levels; estimated slippage ~0.05–0.1%. Execution via TWAP over 1 hour reduces impact to ~0.02%.

### 2.2 Decentralized exchanges (DEXs)

DEXs execute trades on-chain via smart contracts (AMMs, order books). No custody — users retain keys. Examples: Uniswap, Curve, dYdX, GMX.

**Key differences from CEXs**:

- **Non-custodial**: smart contract risk instead of counterparty risk.
- **AMM pricing**: deterministic but subject to impermanent loss for LPs.
- **MEV**: sandwich attacks, arbitrage extraction.
- **Gas costs**: on-chain transaction fees.
- **Liquidity**: fragmented across chains/pools.

### 2.3 Hybrid and intent-based DEXs

Newer designs (UniswapX, CoW Swap, 1inch Fusion) use **intent-based** architectures: users sign orders specifying desired outcomes, solvers/market makers compete to fill them. This reduces MEV by batching and uniform pricing.

## 3. Custody Models

### 3.1 Self-custody

Users hold private keys. Types:

- **Hot wallet**: keys on internet-connected device → convenient, higher risk.
- **Cold storage**: keys on offline device/air-gapped → secure, slower access.
- **Hardware wallet**: dedicated device (Ledger, Trezor) → balance of security/convenience.
- **Multisig**: M-of-N keys required → institutional standard (e.g., 3-of-5).

### 3.2 Qualified custody

Regulated custodians (Coinbase Custody, BitGo, Anchorage, Fidelity Digital Assets) provide institutional custody with insurance, compliance, and multi-sig controls.

**Custody risk metrics**:

| Metric | Definition | Benchmark |
|---|---|---|
| Insurance coverage | $ insured / AUM | Coinbase: $320M |
| Cold storage % | Assets offline | BitGo: ~98% |
| Audit frequency | Security audits per year | Annual minimum |
| Key management | HSM/MPC/multisig | FIPS 140-2 Level 3+ |

### 3.3 Exchange custody risk

CEX custody concentrates risk: if exchange fails (FTX 2022), users lose funds. Mitigations:

- **Proof of reserves**: exchanges publish wallet addresses + Merkle proofs of user balances.
- **Segregated accounts**: customer funds separated from operational.
- **Insurance**: theft/hacking coverage (not bankruptcy).

## 4. OTC Markets

### 4.1 OTC desk structure

OTC desks facilitate large trades ($100k–$100M+) that would move markets on exchanges. Process:

1. Client requests quote.
2. Desk sources liquidity from multiple venues.
3. Agreed price = mid-price ± spread (typically 0.05–0.3% for BTC/ETH).
4. Settlement via exchange transfer or on-chain.

**Worked example 4.1.** Client wants to buy 500 BTC ($50M). OTC desk sources from: Binance (200 BTC @ 0.05% spread), Coinbase (150 BTC @ 0.08%), Kraken (150 BTC @ 0.10%). Blended cost = 0.07% = $35k vs. market order impact of ~0.5% = $250k. OTC saves ~$215k.

### 4.2 OTC vs. exchange execution

| Factor | OTC | Exchange |
|---|---|---|
| Size | $100k–$100M+ | <$10M typical |
| Price | Fixed quote | Market/limit |
| Settlement | T+0 to T+2 | Instant |
| Counterparty | Desk credit risk | Exchange risk |
| Privacy | Higher | Lower |

## 5. Crypto Derivatives

### 5.1 Perpetual futures

Dominant crypto derivative: ~$50B+ open interest across venues. Funding rate mechanism keeps perp pegged to spot (see §23.9).

**Market structure**:

- **Venues**: Binance, Bybit, OKX, Deribit, dYdX, GMX.
- **Leverage**: up to 125× (retail), 5–20× (institutional).
- **Liquidations**: automated when margin < maintenance.
- **Insurance fund**: covers liquidation shortfalls.

### 5.2 Dated futures

Quarterly contracts (e.g., CME BTC futures, Deribit options) with fixed expiry. Used for hedging and basis trading.

**Basis trade**: long spot + short futures when futures trade at premium → earn convergence at expiry.

**Worked example 5.1.** BTC spot $60k, 3-month futures $61.5k (2.5% annualized premium). Buy 10 BTC spot, short 10 BTC futures. At expiry, futures converge to spot → profit = $1.5k × 10 = $15k minus fees. Annualized yield = 2.5% risk-free-ish.

### 5.3 Options

- **Vanilla calls/puts**: Deribit, CME, OKX.
- **Structured products**: dual currency, covered calls, leveraged tokens.
- **Volatility trading**: BTC/ETH implied vol typically 40–80% vs. realized 30–60% → variance risk premium.

## 6. Market Quality Metrics

| Metric | Definition | Use |
|---|---|---|
| Bid-ask spread | Best bid vs. ask | Liquidity cost |
| Market depth | Volume within X% of mid | Impact estimation |
| Volume/OI ratio | Trading activity vs. open interest | Speculation intensity |
| Liquidation volume | Forced closures | Stress indicator |
| Funding rate | Perp vs. spot premium | Sentiment/leverage |

## 7. Canonical References

- BIS (2023). *The crypto ecosystem: key elements and risks*.
- Schär (2021). *Decentralized Finance*, FRB.
- TABB Group crypto market structure reports.
- Deribit/CME contract specifications.
- FTX bankruptcy filings (2022) — counterparty risk case study.

## 8. Exercises

1. Compare execution of $5M BTC buy via market order vs. TWAP vs. OTC desk. Estimate cost difference.
2. A perp trades at $61k vs. spot $60k. Funding = 0.05%/8h. Compute annualized funding and basis trade yield.
3. Exchange has $1B AUM, $320M insurance. If hack loses $500M, what's the shortfall? How should institutional investors allocate custody?
4. Design a custody policy for a $500M crypto fund: hot/cold split, multisig threshold, insurance requirements.
