---
title: Alternative Data Vendors
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/08_ALTERNATIVE_DATA_VENDORS.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Non-traditional data feeds used in quantitative investing: satellite/imagery, credit card transactions, web/app analytics, news and social sentiment, AIS/shipping, geolocation, and other alt-data categories."
---
# Alternative Data Vendors

**Status:** Deep (first pass)
**Scope:** Non-traditional data feeds used in quantitative investing: satellite/imagery, credit card transactions, web/app analytics, news and social sentiment, AIS/shipping, geolocation, and other alt-data categories.

Alternative data has grown from a niche into a multi-billion-dollar industry. The core problem is signal extraction: alt-data is noisy, expensive, and legally fraught, so successful programs depend as much on data hygiene and legal compliance as on modeling. This file catalogs the major vendors by category.

---

## 1. Satellite & Geospatial Data

### 1.1 Vendors

| Vendor | Content | Resolution/Frequency |
|--------|---------|---------------------|
| Planet Labs | Daily global satellite imagery (Dove constellation, ~3–5m resolution) | Daily revisit |
| Orbital Insight | Geospatial analytics: parking-lot car counts, retail foot traffic, oil-tank levels | Derived metrics, daily |
| SpaceKnow | Parking lot / retail occupancy analytics | Daily |
| Descartes Labs | Crop yields, construction activity, supply-chain monitoring | Various |
| Maxar / Airbus | Very-high-res imagery (0.3–1m) | Tasking-based |
| Near Space Labs | Parking-lot analytics | Daily |

### 1.2 Canonical Uses

- **Retail**: parking-lot car counts at Walmart/Target as a leading indicator of same-store sales. The seminal example: funds shorting retail earnings after observing weak lot traffic.
- **Energy**: tank-level monitoring at refineries; oil storage inventory estimation.
- **Commodities**: crop-yield estimation from vegetation indices; mine-truck counts for production tracking.
- **Autos**: dealer lot inventory by make/model.

### 1.3 Methodology

The pipeline is: imagery → computer-vision model (car detection, tank-level regression) → aggregated metric → time series. Errors compound: imagery quality (cloud cover), model accuracy (~95%+ for cars, lower for complex scenes), and panel-matching (tracking the same lot across days despite viewpoint change). Published studies (e.g., on Chinese coal inventories, Brazilian retail) show correlations of 0.7–0.9 with official statistics.

---

## 2. Consumer Transaction Data

### 2.1 Credit/Debit Card

| Vendor | Method | Coverage |
|--------|--------|----------|
| Second Measure (Bloomberg) | Card-issuer panel data | US retailers, weekly/monthly sales indices |
| Earnest Analytics | Anonymized card transaction panels | US + some global, daily |
| Yodlee (Envestnet) | Account-aggregation API | Consumer-authorized transaction data |
| Consumer Edge | Card transaction analytics | US, daily |
| Facteus | Anonymized transaction panel | US, daily |
| Envestnet/Yodlee | Direct-from-bank aggregation | Global |

**Use cases**: nowcasting retail sales, tracking brand-level spend shifts, detecting e-commerce migration. Card data is typically panel-based (thousands of anonymized accounts) — aggregation hides individual identity but preserves merchant-level totals. Look-ahead risk is low (transactions are timestamped), but panel composition changes over time create subtle drift.

### 2.2 Alternative Transaction Sources

| Source | Content |
|--------|---------|
| Earnest/Facteus (above) | Card panels |
| Second Measure | Issuer-reported aggregates |
| App-based (Sensor Tower, data.ai) | App downloads, usage, revenue estimates — proxy for consumer engagement |
| Email receipt data (e.g., Rakuten-like panels) | Item-level purchase detail |

---

## 3. Web, App & Digital Footprint

| Vendor | Metric |
|--------|--------|
| SimilarWeb | Website/app traffic, engagement, referral sources |
| Semrush / Ahrefs | Search traffic, keyword rankings |
| Sensor Tower | App store rankings, downloads, revenue estimates |
| Apptopia | App usage analytics |
| Bloomberg/Refinitiv web-scrape feeds | News sentiment, website changes |
| Google Trends / search data | Query-volume proxies |
| SEC filing text (EDGAR full-text) | 10-K/10-Q language changes — "linguistic risk" |
| GitHub activity | Developer engagement for tech companies |
| Job postings (LinkUp, Burning Glass) | Hiring velocity → revenue growth predictor |

**Canonical uses**: website traffic as a leading indicator of e-commerce revenue; app-download momentum; search-trend nowcasting; job-posting counts as a growth proxy. Studies show web traffic correlates ~0.5–0.8 with quarterly revenue for consumer internet firms.

---

## 4. News, Sentiment & Social

| Vendor | Content |
|--------|---------|
| RavenPack | News sentiment scores for equities — standard academic dataset |
| Bloomberg sentiment feeds | News analytics on terminal |
| Refinitiv/LSEG news analytics | Event detection, sentiment |
| AlphaSense / Tegus | Expert-call transcripts, filings search |
| StockTwits / Twitter/X firehoses | Social sentiment (noisy, manipulation-prone) |
| GDELT | Free global news event database — 100+ languages |
| Earnings call transcripts | NLP on management tone (Li 2010 "tone" measure) |

**Key issue**: sentiment is regime-dependent and crowded. RavenPack-style scores are better as features in ML models than standalone signals. Text-derived measures require careful timestamp alignment (news arrives before price, but the feed latency differs by vendor).

---

## 5. AIS & Maritime Data

Automatic Identification System (AIS) broadcasts vessel position, speed, heading, and destination every few seconds — a public-ish feed historically restricted but increasingly available.

| Vendor | Content |
|--------|---------|
| MarineTraffic / Kpler / Vortexa | Tanker/crude tracking — oil supply disruption signals |
| IMF PortWatch | Free port-call and trade-volume estimates — used during COVID supply-chain studies |
| exactEarth / Spire Maritime | Raw AIS + analytics |
| Clarksons / Baltic Exchange | Shipping indices (BDI, tanker rates) |

**Use cases**: commodity supply-chain nowcasting (tanker counts at ports → oil inventories), shipping-rate indices → inflation expectations, port congestion → supply-chain stress. IMF PortWatch became a standard free dataset during COVID-19 for tracking trade disruption in near-real-time.

---

## 6. Other Alt-Data Categories

| Category | Vendors | Use |
|----------|---------|-----|
| Geolocation/mobility | Advan, Foursquare, Veraset | Foot traffic, migration patterns |
| Weather | Tomorrow.io, DTN | Commodity demand (agriculture, energy) |
| Supply chain | Panjiva (S&P), ImportGenius | Bill-of-lading trade flows |
| Patent/IP | PatSnap,IFI | Innovation → growth |
| ESG text | Truvalue Labs, RepRisk | Controversy monitoring |
| Web prices | Trackers (e.g., price-tracking panels) | Inflation nowcasting (CPI alternatives) |
| Satellite AIS | exactEarth + imagery | Ship-tracking fusion |

---

## 7. Data Procurement & Pilot Process

### 7.1 The Alt-Data Buying Cycle

1. **Hypothesis**: define the investment thesis ("parking-lot traffic predicts retail earnings misses").
2. **Vendor screening**: 5–10 vendors per category; request samples and methodology docs.
3. **Pilot (3–6 months)**: license a small sample; test signal on historical + live data.
4. **Evaluation**: rank IC at multiple horizons, turnover-adjusted Sharpe of a simple signal, capacity estimate.
5. **Negotiation**: enterprise license; negotiate redistribution rights, termination clauses, audit rights.
6. **Integration**: ingest into feature store; document lineage for model risk.
7. **Monitoring**: track alpha decay; set sunset criteria (e.g., IC < 0.02 for 2 consecutive quarters).

### 7.2 Pilot Evaluation Metrics

| Metric | Threshold | Notes |
|--------|-----------|-------|
| Rank IC (1m) | > 0.03 | Monthly rebalancing horizon |
| IC decay | < 50% at 3m | Signal persistence |
| Coverage | > 80% of target universe | Missing data handling |
| Point-in-time integrity | 100% | No restatements |
| Capacity | > $100M AUM | Slippage-adjusted |
| Crowding | Low–medium | Vendor disclosure |

### 7.3 Build vs. Buy

| Approach | Pros | Cons |
|----------|------|------|
| Buy vendor data | Fast, legal, aggregated | Expensive, crowded, black-box |
| Build in-house | Unique, cheaper at scale | Engineering cost, legal risk, maintenance |
| Hybrid | Vendor for broad coverage, in-house for niche | Best of both, more complex |

Many funds build proprietary scrapers for niche data (e.g., specific job boards, patent filings) while buying broad feeds (credit cards, satellite).

## 8. Case Studies

### 8.1 Satellite Parking Lots → Retail Earnings

Orbital Insight/SpaceKnow parking-lot counts at Walmart, Target, and other retailers became a canonical alt-data success story. Funds observed lot-traffic declines weeks before earnings misses. The signal worked because: (a) parking lots are a leading indicator of same-store sales; (b) satellite coverage is global and unbiased; (c) the data was novel and uncrowded initially.

**Decay**: by ~2018, the signal was widely known; alpha compressed but didn't disappear because the underlying economic link remains.

### 8.2 Credit Card Data → Consumer Spending Nowcast

Second Measure and Earnest card-panel data enabled weekly nowcasts of retailer revenue. Used by macro funds for GDP nowcasting and by equity funds for earnings prediction. The signal is strongest at monthly/quarterly horizons where card data aggregates match financial-reporting periods.

### 8.3 Web Traffic → E-commerce Revenue

SimilarWeb traffic data for Amazon, Shopify merchants, and DTC brands correlates with revenue. Most useful for smaller e-commerce firms not covered by credit-card panels.

### 8.4 Job Postings → Growth Prediction

LinkUp/Burning Glass job-posting counts predict revenue growth for service firms — hiring leads revenue by 1–2 quarters. Particularly useful for SaaS and professional-services companies.

### 8.5 AIS → Commodity Supply Chains

Kpler/Vortexa tanker tracking for crude oil, IMF PortWatch for container trade. During COVID-19, PortWatch became a standard free dataset for tracking supply-chain disruption in near-real-time.

## 9. Alt-Data Taxonomy Summary

| Category | Data Type | Update Frequency | Typical Cost | Signal Horizon |
|----------|-----------|------------------|--------------|----------------|
| Satellite | Parking lots, crops, oil tanks | Daily | $50k–500k/yr | Weeks–months |
| Credit card | Transaction panels | Daily–weekly | $50k–300k/yr | Weeks–months |
| Web/app | Traffic, downloads, engagement | Daily | $20k–200k/yr | Days–months |
| News/sentiment | News scores, transcripts | Real-time–daily | $30k–150k/yr | Hours–days |
| AIS/maritime | Vessel tracking, port calls | Real-time–daily | $20k–100k/yr | Days–weeks |
| Job postings | Hiring velocity | Weekly | $10k–50k/yr | Months |
| Search trends | Query volumes | Daily | Free–$20k/yr | Days–weeks |
| Supply chain | Bills of lading, supplier data | Weekly–monthly | $30k–200k/yr | Months |
| ESG text | Controversies, disclosures | Daily–weekly | $30k–150k/yr | Months |
| Geolocation | Foot traffic, mobility | Daily | $50k–300k/yr | Days–weeks |

### 9.1 Regulatory Trends

- **SEC marketing rule (2020)**: restricts use of third-party ratings in fund marketing.
- **MNPI enforcement**: SEC has brought cases involving alt-data derived from non-public sources (e.g., the 2021 "alternative data" enforcement actions).
- **GDPR/CCPA**: consumer-level data requires privacy compliance; aggregation thresholds help.
- **EU AI Act**: may affect ML models trained on personal data.
- **MiCA**: crypto alt-data falls under EU crypto regulation.

### 9.2 The "Data Moat" Question

As alt-data becomes commoditized, the competitive advantage shifts from data access to:

1. **Signal extraction**: better models on the same data.
2. **Proprietary data**: building unique datasets competitors can't access.
3. **Speed**: faster ingestion and signal generation.
4. **Combination**: fusing multiple alt-data sources for orthogonal signals.
5. **Domain expertise**: understanding what the data means economically.

## 10. Evaluation & Governance Framework

A systematic alt-data evaluation should cover:

1. **Coverage & history**: How far back? Which tickers/regions? Panel vs. census?
2. **Frequency & latency**: Daily? Intraday? Publication lag?
3. **Point-in-time integrity**: Were revisions restated? Is the panel survivorship-free?
4. **Signal test**: Rank IC vs. forward returns at 1d/1w/1m horizons; decay profile.
5. **Capacity & crowding**: How many funds use it? Alpha decay timeline.
6. **Legal**: GDPR/CCPA for consumer data; terms of service for scraped data; "material non-public information" (MNPI) risk under SEC Rule 10b-5 if data derives from non-public sources.
7. **Cost**: $50k–$500k+/yr for quality feeds; pilot before full deployment.

**MNPI caution**: alt-data that aggregates non-public information (e.g., credit-card panels from a single issuer's customers) can create MNPI exposure — vendors mitigate via aggregation thresholds (e.g., minimum cohort sizes), but funds must document their reliance.

Canonical references: "Alternative Data" surveys by J.P. Morgan/ Eagle Alpha; Kakushadze (2016) survey; Groeger (2021) on alt-data evaluation; IMF PortWatch methodology notes.
