---
title: "Crypto & On-Chain Data"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/07_CRYPTO_AND_ONCHAIN_DATA.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Cryptocurrency market data (exchange APIs, aggregators) and on-chain analytics (Glassnode, CryptoQuant, Nansen, Dune, mempool.space, Chainalysis)."
---
# Crypto & On-Chain Data

**Status:** Deep (first pass)
**Scope:** Cryptocurrency market data (exchange APIs, aggregators) and on-chain analytics (Glassnode, CryptoQuant, Nansen, Dune, mempool.space, Chainalysis).

Crypto markets differ structurally from traditional finance: 24/7 trading, fragmented venue liquidity, pseudonymous participants, and fully public settlement ledgers. This dual nature — public prices but opaque identities — makes crypto data science both richer and harder than traditional markets.

---

## 1. Exchange Market Data

### 1.1 Centralized Exchanges (CEX)

| Exchange | API | Coverage | Notes |
|----------|-----|----------|-------|
| Binance | REST + WebSocket + `data.binance.vision` dumps | Spot, futures, options | Largest volume; free historical klines/trades via bulk dumps |
| Coinbase | Exchange API + Advanced Trade API | US spot, derivatives | Clean regulated venue; good for US-listed price discovery |
| Kraken | REST + WebSocket | Spot, futures | Oldest major exchange |
| OKX | REST + WebSocket | Spot, derivatives, options | Major derivatives venue |
| Bybit, Bitget, Gate.io | REST + WS | Spot, perp futures | Strong derivatives volume |
| Deribit | REST + WS | BTC/ETH options + futures | Dominant crypto options venue — DVOL index |
| CME | Databento/Direct | BTC/ETH futures | Regulated benchmark for institutional flow |

**Practical notes**: Binance's `data.binance.vision` provides free daily/monthly dumps of klines, aggTrades, and book snapshots — the standard free tick dataset for crypto. All major exchanges offer rate-limited REST APIs; for backtests prefer bulk dumps over API replay.

### 1.2 Price Aggregators

| Source | Coverage | Notes |
|--------|----------|-------|
| CoinGecko API | 13k+ coins | Free tier; market caps, OHLCV; rate-limited |
| CoinMarketCap API | Similar | Standard for market-cap rankings; paid for history |
| Messari | Research-grade | Token metrics, protocol revenue — more fundamental-oriented |
| Kaiko | Institutional | Normalized tick data, basis, index construction — the Bloomberg of crypto |
| CoinAPI / CryptoCompare | Aggregated | Historical OHLCV across venues |
| Glassnode (market data) | Exchange flows | Exchange netflows are on-chain data (§2) |

**Index construction**: crypto indices (CF Benchmarks BRR, HHI) weight by volume across constituent venues to resist single-venue manipulation — a methodology worth studying given crypto's venue fragmentation.

### 1.3 Decentralized Exchanges (DEX)

DEX data comes from on-chain events rather than APIs:

| Source | Content |
|--------|---------|
| The Graph (subgraphs) | Indexed Uniswap/Sushiswap swap events, liquidity pool state |
| Dune Analytics | Arbitrary SQL over decoded event tables — the dominant analytics platform |
| DeFiLlama API | TVL, protocol fees/revenue across chains — free |
| Uniswap info subgraph | Pool reserves, swap volume, LP positions |

---

## 2. On-Chain Analytics

### 2.1 What "On-Chain" Means

Every transaction on a public blockchain is permanently recorded: sender, receiver, amount, timestamp, fee, smart-contract interactions. On-chain analytics = extracting signal from this public ledger. The challenge is identity: addresses are pseudonymous, so most value comes from clustering (address attribution) and aggregate flow metrics.

### 2.2 Vendor Platforms

| Platform | Strength | Typical Metrics |
|----------|----------|-----------------|
| Glassnode | BTC/ETH fundamentals | SOPR (spent-output profit ratio), MVRV, NUPL, realized price, exchange netflows, active addresses |
| CryptoQuant | Macro/flow | Exchange reserves, miner flows, long-term holder supply, stablecoin supply ratio, funding rates |
| Nansen | Identity labels | Labeled-wallet flows ("smart money", whales, VC, exchange wallets), token god-mode |
| Dune Analytics | Custom SQL | Any decoded table — TVL, volumes, user counts, protocol metrics |
| Token Terminal | Fundamentals | Protocol revenue, P/F, P/S ratios for DeFi tokens — "Compustat for crypto" |
| Arkham Intelligence | Entity labels | Wallet/entity attribution, exchange reserve tracking |
| Messari/Token Terminal | Research | Revenue/fee analytics, sector classification |
| Chainalysis / TRM Labs | Compliance | Sanctions exposure, illicit flow monitoring — regulatory-relevant |

### 2.3 Key On-Chain Metrics

Let $B_t$ denote the UTXO set and $C_t$ the realized capitalization:

- **Realized capitalization**: $C_t = \sum_{i} p_i \cdot q_i$ where each unspent output's cost basis $p_i$ is the price when it was last moved — a cleaner "true market cap" proxy.
- **MVRV** (Market Value to Realized Value): $\text{MVRV} = M_t / C_t$. Values $>3.5$ historically mark euphoria tops; $<1$ mark capitulation.
- **SOPR** (Spent Output Profit Ratio): ratio of sale price to creation price of spent outputs — $>1$ means holders selling at profit; sustained $<1$ signals loss-aversion capitulation.
- **NUPL** (Net Unrealized Profit/Loss): $\frac{M_t - C_t}{M_t}$ — bands classify market cycle phases.
- **Exchange netflows**: net BTC/ETH into minus out of exchange wallets — inflows precede selling pressure, outflows precede accumulation.
- **Stablecoin supply ratio**: stablecoin market cap / crypto market cap — "dry powder" proxy.
- **Hash rate / difficulty** (BTC): security budget proxy; miner capitulation signals via hash ribbon.

### 2.4 Mempool Data

| Source | Content |
|--------|---------|
| mempool.space API | Live BTC mempool: fee histogram, transaction counts, congestion |
| Blockchain.com / Blockstream.info | Same data, different interfaces |
| BTC.com (defunct → alternatives) | Historical mempool |
| ETH mempool | `mempool.space` ETH support; Blocknative for pending-tx analytics |
| Blocknative | Pending transaction simulation for ETH — used for MEV/frontrunning research |

Mempool congestion predicts fee spikes and settlement delays — relevant for exchange operations, DeFi execution, and time-series features for BTC price models (fee pressure correlates with demand shocks).

### 2.5 Cross-Chain and DeFi Data

- **DeFiLlama**: TVL by chain/protocol, stablecoin flows, fees — free API, standard research dataset.
- **L2Beat**: Layer-2 TVL and security assumptions.
- **Dune**: decode any contract's events into queryable tables.
- **Allium / Flipside Crypto**: institutional-grade decoded datasets (paid).
- **Goldsky / Subsquid**: streaming blockchain data infrastructure for building custom pipelines.

---

## 3. Derivatives & Perpetual Futures Data

Crypto derivatives now exceed spot volume on most major exchanges. Key datasets:

| Data | Source | Content |
|------|--------|---------|
| Funding rates | Exchange APIs (Binance, Bybit, OKX) | 8-hour funding payments on perpetual swaps — carry signal |
| Open interest | Exchange APIs | Total outstanding derivatives positions |
| Liquidations | Exchange APIs / Coinglass | Forced-close cascade data — liquidation heatmaps |
| Basis (futures-spot) | CME CF BRR, Deribit | Calendar spread / annualized basis |
| DVOL index | Deribit | BTC/ETH implied volatility index — "crypto VIX" |
| Options chains | Deribit API, Laevitas | IV surface, Greeks, OI by strike/expiry |
| Mark price vs. index | Exchange APIs | Oracle price vs. mark price divergence |

### 3.1 Funding Rate as a Signal

Perpetual futures pay a funding rate every 8 hours to keep the futures price anchored to spot. Persistent positive funding = longs paying shorts = bullish sentiment but crowded positioning. Extreme funding (>0.1% per 8h annualized >100%) historically precedes corrections.

### 3.2 Liquidation Cascade Data

Exchange liquidation feeds (or Coinglass aggregation) show real-time forced selling. Cascades cluster at round-number strike prices; modeling liquidation density improves execution and risk estimates.

---

## 4. Cross-Asset Crypto Datasets

| Dataset | Content |
|---------|---------|
| Stablecoin flows | USDT/USDC mint-burn data (on-chain), exchange inflows |
| Miner data | Hash rate, difficulty, hashprice (revenue per TH/s) — Luxor Hashprice Index |
| ETF flows | Spot BTC/ETH ETF daily flows (post-2024 approval) — Farside Investors, SoSoValue |
| Treasury data | Corporate BTC treasury holdings (Bitcoin Treasuries, Saylor tracker) |
| Regulatory | SEC filings, enforcement actions, MiCA licensing |

### 4.1 Spot ETF Flow Data

Since January 2024, US spot Bitcoin and Ethereum ETFs provide a regulated demand channel. Daily flow data (free from Farside Investors, SoSoValue) is a major short-term price driver — large inflows correlate with price appreciation, outflows with declines. This is now a standard feature in crypto quant models.

### 4.2 Miner Economics

Hashprice = (block reward + fees) / network hashrate. Miner capitulation (hashprice < operating cost) precedes difficulty adjustments and historically marks local bottoms. Luxor's Hashprice Index and Cambridge's mining data are the canonical sources.

---

## 5. Data Quality & Integrity Issues

1. **Wash trading**: CEX volumes are inflated — studies (e.g., Cong et al. 2022) find 70–90% of reported volume on some venues is fake. Use only trade-level data with address clustering to detect it; prefer volume from audited/regulated venues (Coinbase, Kraken) for "true" volume.
2. **Survivorship**: delisted/dead tokens — CoinGecko delists coins, erasing history. Maintain your own snapshot universe.
3. **Look-ahead in labels**: Nansen/Arkham labels are applied retroactively — a wallet labeled "whale" today wasn't known to be one in 2019. Treat labels as research features, not tradable signals, unless label vintage is preserved.
4. **Forks and reorgs**: Ethereum forks and BTC reorgs can rewrite recent history — pin to finalized blocks for research.
5. **Stablecoin depegs**: USDT/USDC brief deviations matter; use on-chain prices not just market aggregates for stress analysis.

---

## 6. Research Applications

| Application | Data Used | Method |
|-------------|-----------|--------|
| Market efficiency tests | CEX tick data | Variance ratio, Hurst exponent |
| On-chain factor models | Glassnode/CryptoQuant metrics | Cross-sectional/regression |
| DeFi protocol analysis | Dune subgraphs | TVL, fee, user metrics |
| Wash-trading detection | Trade-level CEX data | Address clustering, volume clustering |
| Liquidation modeling | Exchange liq feeds | Cascade density, stop-loss clusters |
| Stablecoin stress | On-chain flows | Depeg events, redemption queues |
| Miner economics | Hashrate, hashprice | Capitulation cycles, difficulty |
| ETF flow impact | Farside/SoSoValue | Event study on flow announcements |
| Cross-exchange arbitrage | Multi-venue tick data | Latency, fee-adjusted spreads |
| MEV/frontrunning | Ethereum mempool | Pending-tx simulation, bundle analysis |

## 7. Practical Workflow

```mermaid
graph LR
    A[CEX APIs + dumps] --> D[Price features]
    B[On-chain nodes / indexers] --> E[Flow & supply metrics]
    C[DEX subgraphs / Dune] --> F[DEX volume & liquidity]
    E --> G[Feature store]
    F --> G
    D --> G
    G --> H[Research / signals]
```

- **Storage**: partition by date and chain; raw event logs are append-only and huge — use columnar formats (Parquet on S3) with incremental ingestion.
- **Identifiers**: address clustering is the core unsolved problem; Nansen sells labels, but building your own via heuristic clustering (common-input-ownership, change addresses, exchange deposit patterns) is standard academic practice.
- **Backtesting hygiene**: crypto's 24/7 market removes session-boundary issues but introduces weekend/holiday liquidity regimes — condition on time-of-week.

Canonical references: Cong, Li, Tang & Yang (2022, *Journal of Econometrics*) "Crypto Wash Trading"; Aoyagi (2021) on exchange segmentation; Urquhart (2016) on BTC market efficiency; Glassnode/CryptoQuant methodology papers.
