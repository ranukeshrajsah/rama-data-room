---
title: "Financial Datasets — Crypto, Alternative, and Data Infrastructure"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/03_CRYPTO_ALTERNATIVE_DATASETS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Crypto market data, on-chain data, alternative data sources, and data infrastructure for quantitative finance."
---
# Financial Datasets — Crypto, Alternative, and Data Infrastructure

**Status:** Deep
**Scope:** Crypto market data, on-chain data, alternative data sources, and data infrastructure for quantitative finance.

---

## 1. Crypto Market Data

### 1.1 Exchange Data

#### Binance

- **Coverage:** Spot, futures, options on 300+ pairs.
- **Frequency:** Real-time tick, daily OHLCV.
- **Cost:** Free (rate limits) or paid API.
- **Access:** REST API, WebSocket.
- **Content:** Trades, order book, klines, funding rates, liquidations.
- **Strengths:** Deepest liquidity; comprehensive; free API.
- **Weaknesses:** Exchange-specific; API limits; no fundamentals.

#### Coinbase

- **Coverage:** Spot, futures on ~250 pairs.
- **Frequency:** Real-time tick, daily OHLCV.
- **Cost:** Free (rate limits) or paid.
- **Access:** REST API, WebSocket.
- **Content:** Trades, order book, candles, products.
- **Strengths:** US-regulated; reliable; good API.

#### Kraken

- **Coverage:** Spot, futures on ~200 pairs.
- **Frequency:** Real-time tick, daily OHLCV.
- **Cost:** Free (rate limits) or paid.
- **Access:** REST API, WebSocket.

#### OKX, Bybit, Bitfinex, etc.

- Similar coverage; varying liquidity and API quality.

### 1.2 Aggregated Crypto Data

#### CoinGecko

- **Coverage:** 10,000+ crypto assets, exchanges, markets.
- **Frequency:** Real-time prices, daily history.
- **Cost:** Free (rate-limited) or paid API.
- **Content:** Prices, volumes, market cap, supply, categories, exchanges.
- **Strengths:** Comprehensive; free; easy API.
- **Weaknesses:** No tick data; API limits; aggregation only.

#### CoinMarketCap

- **Coverage:** 20,000+ crypto assets.
- **Frequency:** Real-time prices, daily history.
- **Cost:** Free (rate-limited) or paid API.
- **Content:** Prices, volumes, market cap, supply, listings.
- **Strengths:** Comprehensive; free; easy API.
- **Weaknesses:** API limits; less granular than CoinGecko.

#### Messari

- **Coverage:** Crypto assets, fundamentals, research.
- **Frequency:** Daily, quarterly.
- **Cost:** Free or paid.
- **Content:** Metrics, research reports, asset profiles.
- **Strengths:** Fundamentals; research; metrics.

#### CryptoCompare

- **Coverage:** Crypto prices, exchanges, news.
- **Frequency:** Real-time, daily.
- **Cost:** Free or paid.
- **Content:** Prices, volumes, social stats, news.

### 1.3 Crypto Derivatives Data

- **Deribit:** Options and futures on BTC, ETH.
- **CME:** Bitcoin and Ether futures, options.
- **Binance/Bybit:** Perpetual swaps, quarterly futures.
- **Content:** Implied vols, open interest, funding rates, liquidations.
- **Typical uses:** Volatility modeling, basis trading, funding rate analysis.

---

## 2. On-Chain Data

### 2.1 Blockchain Explorers

#### Etherscan

- **Coverage:** Ethereum mainnet, testnets.
- **Frequency:** Real-time.
- **Content:** Transactions, contracts, tokens, gas prices.
- **Cost:** Free API or paid.
- **Access:** API, web.

#### BscScan, Polygonscan, etc.

- Similar for other EVM chains.

#### Blockchain.com, Blockchair

- **Coverage:** Multiple chains (BTC, ETH, etc.).
- **Frequency:** Real-time.
- **Content:** Transactions, blocks, addresses.
- **Cost:** Free or paid API.

### 2.2 Analytics Platforms

#### Glassnode

- **Coverage:** BTC, ETH on-chain metrics.
- **Frequency:** Daily, hourly.
- **Content:** NVT, MVRV, SOPR, exchange flows, miner metrics, active addresses.
- **Cost:** Paid (~$30+/mo).
- **Strengths:** Comprehensive; professional-grade.
- **Weaknesses:** Paid; limited free tier.

#### CryptoQuant

- **Coverage:** BTC, ETH on-chain metrics.
- **Frequency:** Daily, hourly.
- **Content:** Exchange flows, whale metrics, mining data, derivatives.
- **Cost:** Free tier or paid.
- **Strengths:** Good free tier; derivatives data.

#### Dune Analytics

- **Coverage:** All EVM chains, DeFi protocols.
- **Frequency:** Real-time, daily.
- **Content:** Custom SQL queries on-chain; protocol metrics.
- **Cost:** Free or paid.
- **Access:** Web UI, API.
- **Strengths:** Flexible; community queries; free tier.

#### Nansen

- **Coverage:** Wallet labels, smart money, token flows.
- **Frequency:** Real-time.
- **Content:** Labeled wallets, whale tracking, token flows.
- **Cost:** Paid (~$100+/mo).
- **Strengths:** Smart money; wallet labels.

#### Arkham

- **Coverage:** Wallet intelligence, entity labels.
- **Frequency:** Real-time.
- **Content:** Entity labels, wallet clustering, transaction graphs.
- **Cost:** Free or paid.
- **Strengths:** Entity attribution; free tier.

### 2.3 DeFi Data

#### DeFiLlama

- **Coverage:** TVL, yields, protocols, chains.
- **Frequency:** Daily.
- **Content:** TVL by protocol/chain, yields, fees, revenue.
- **Cost:** Free API.
- **Access:** API, web.
- **Strengths:** Free; comprehensive; real-time.

#### Yield aggregators

- **Aave, Compound, MakerDAO:** Protocol-specific data via APIs.
- **Content:** Supply/borrow rates, utilization, collateral factors.

#### Liquidation data

- **Sources:** DeFiLlama, protocol APIs, on-chain analysis.
- **Content:** Liquidation events, amounts, prices.
- **Typical uses:** Risk management, cascade analysis.

---

## 3. Alternative Data

### 3.1 Satellite Imagery

#### Planet Labs

- **Coverage:** Daily global satellite imagery.
- **Frequency:** Daily.
- **Cost:** Commercial (~$5k+/mo).
- **Content:** High-resolution imagery, analytics.
- **Typical uses:** Retail parking lots, factory activity, agriculture, supply chain.

#### Orbital Insight

- **Coverage:** Geospatial analytics.
- **Frequency:** Daily.
- **Content:** Parking lot counts, construction activity, shipping.
- **Cost:** Commercial.
- **Strengths:** Pre-built analytics; easy integration.

#### RS Metrics

- **Coverage:** Geospatial analytics.
- **Frequency:** Daily.
- **Content:** Parking, industrial activity, agriculture.
- **Cost:** Commercial.

### 3.2 Web and Mobile Data

#### SimilarWeb

- **Coverage:** Website traffic, app usage.
- **Frequency:** Daily, monthly.
- **Content:** Visits, page views, bounce rate, demographics.
- **Cost:** Commercial.
- **Typical uses:** E-commerce tracking, consumer demand, app analytics.

#### Sensor Tower

- **Coverage:** Mobile app downloads, usage.
- **Frequency:** Daily, monthly.
- **Content:** Downloads, active users, revenue estimates.
- **Cost:** Commercial.
- **Typical uses:** Mobile app companies, consumer demand.

#### App Annie (data.ai)

- **Coverage:** App store rankings, downloads, revenue.
- **Frequency:** Daily.
- **Cost:** Commercial.

#### Google Trends

- **Coverage:** Search interest.
- **Frequency:** Daily, weekly, monthly.
- **Cost:** Free.
- **Content:** Search volume index by keyword/geography.
- **Typical uses:** Sentiment proxy, demand forecasting, nowcasting.

### 3.3 Social Media and Sentiment

#### StockTwits

- **Coverage:** Retail investor sentiment, cashtags.
- **Frequency:** Real-time.
- **Cost:** Free API or paid.
- **Content:** Messages, sentiment scores, follower counts.

#### Reddit

- **Coverage:** r/wallstreetbets, r/stocks, etc.
- **Frequency:** Real-time.
- **Cost:** Free API (rate-limited).
- **Content:** Posts, comments, upvotes, sentiment.

#### Twitter/X

- **Coverage:** Real-time social media.
- **Frequency:** Real-time.
- **Cost:** Paid API or free (limited).
- **Content:** Tweets, sentiment, engagement.

#### GDELT

- **Coverage:** Global news, events.
- **Frequency:** Real-time, 15-minute updates.
- **Cost:** Free.
- **Content:** News articles, events, sentiment, themes.
- **Strengths:** Free; comprehensive; real-time.

#### RavenPack

- **Coverage:** News sentiment, events.
- **Frequency:** Real-time.
- **Content:** Sentiment scores, event tags, relevance.
- **Cost:** Commercial.
- **Strengths:** Professional-grade; machine learning.

### 3.4 Supply Chain and Trade

#### Panjiva (S&P Global)

- **Coverage:** Global trade data, supplier relationships.
- **Frequency:** Monthly.
- **Content:** Bill of lading data, supplier-customer links.
- **Cost:** Commercial.
- **Typical uses:** Supply chain analysis, revenue prediction, competitive intelligence.

#### ImportGenius

- **Coverage:** US import records, supplier data.
- **Frequency:** Real-time, monthly.
- **Content:** Shipment data, supplier profiles.
- **Cost:** Commercial.

#### ImportYeti

- **Coverage:** US import records.
- **Frequency:** Real-time.
- **Cost:** Free or paid.
- **Content:** Shipment data, supplier profiles.

### 3.5 Credit Card and Consumer Data

#### Second Measure (Bloomberg)

- **Coverage:** US consumer spending.
- **Frequency:** Weekly, monthly.
- **Content:** Transaction data by merchant/category/geography.
- **Cost:** Commercial.
- **Typical uses:** Consumer demand, earnings prediction, macro nowcasting.

#### Yodlee

- **Coverage:** US consumer spending, bank transactions.
- **Frequency:** Daily, weekly.
- **Content:** Transaction data, account balances.
- **Cost:** Commercial.

#### Earnest Research

- **Coverage:** US consumer spending.
- **Frequency:** Weekly.
- **Content:** Credit/debit card transactions.
- **Cost:** Commercial.

### 3.6 ESG and Alternative

#### MSCI ESG

- **Coverage:** Global ESG ratings.
- **Frequency:** Annual, quarterly.
- **Content:** ESG scores, controversies, governance.
- **Cost:** Commercial.

#### Sustainalytics (Morningstar)

- **Coverage:** Global ESG ratings.
- **Frequency:** Annual.
- **Content:** ESG risk ratings, controversies.
- **Cost:** Commercial.

#### ISS ESG

- **Coverage:** Global ESG data.
- **Frequency:** Annual, quarterly.
- **Content:** ESG scores, governance, controversies.
- **Cost:** Commercial.

---

## 4. Data Infrastructure

### 4.1 Market Data Platforms

- **Bloomberg B-PIPE:** Real-time data feed.
- **Refinitiv Eikon/Workspace:** Real-time data.
- **ICE Data Services:** Fixed income, commodities.
- **CME DataMine:** Futures, options.

### 4.2 Database Technologies

- **Time-series:** InfluxDB, TimescaleDB, kdb+, ClickHouse.
- **Columnar:** Parquet, Arrow, DuckDB.
- **Document:** MongoDB, Elasticsearch.
- **Graph:** Neo4j, TigerGraph.

### 4.3 Data Quality Tools

- **Great Expectations:** Data validation.
- **dbt:** Data transformation.
- **Airflow:** Workflow orchestration.
- **Prefect:** Workflow management.

### 4.4 Cloud Data Platforms

- **AWS:** S3, Redshift, Athena, Glue.
- **GCP:** BigQuery, Dataflow, Pub/Sub.
- **Azure:** Blob Storage, Synapse, Data Factory.

---

## 5. Data Licensing and Compliance

### 5.1 Vendor Agreements

- **Redistribution:** Restrictions on sharing data.
- **Usage limits:** Number of users, queries, internal vs. external.
- **Audit rights:** Vendors may audit usage.
- **Termination:** Data must be deleted on termination.

### 5.2 Regulatory Compliance

- **MiFID II:** Transaction reporting, record keeping.
- **MAR:** Market abuse, insider trading.
- **GDPR:** Personal data protection (EU).
- **CCPA:** Consumer privacy (California).
- **Data localization:** Some countries require local storage.

### 5.3 Data Security

- **Encryption:** At rest and in transit.
- **Access control:** Role-based, MFA.
- **Audit trails:** Who accessed what, when.
- **Incident response:** Breach notification, forensics.

---

## 6. Implementation Notes

- **Python:** `ccxt` (crypto exchanges), `web3.py` (on-chain), `thegraph` (DeFi data), `defillama` (DeFiLlama API).
- **Storage:** Parquet for historical; ClickHouse for tick data; DuckDB for analytics; kdb+ for HFT.
- **Validation:** Cross-check prices across exchanges; verify on-chain data with multiple sources; check for API limits.
- **Performance:** Use WebSocket for real-time; batch API calls; cache frequently accessed data.
