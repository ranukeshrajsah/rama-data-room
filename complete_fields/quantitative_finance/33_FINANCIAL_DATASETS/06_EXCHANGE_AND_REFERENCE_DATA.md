---
title: "Exchange & Reference Data Catalog"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/06_EXCHANGE_AND_REFERENCE_DATA.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Exchange-traded and reference datasets — NYSE, Nasdaq, LSE, Deutsche Börse/Xetra, CME, Eurex — covering equities, fixed income, FX, futures, options, and benchmarks."
---
# Exchange & Reference Data Catalog

**Status:** Deep (first pass)
**Scope:** Exchange-traded and reference datasets — NYSE, Nasdaq, LSE, Deutsche Börse/Xetra, CME, Eurex — covering equities, fixed income, FX, futures, options, and benchmarks.

Exchange data is the ground truth for price formation. Unlike vendor databases (WRDS, Bloomberg), exchange feeds capture every order, trade, and auction event at microsecond resolution. This file catalogs the major venues and their data products.

---

## 1. US Equity Exchanges

### 1.1 NYSE (Intercontinental Exchange)

| Product | Content |
|---------|---------|
| NYSE Integrated / Pillar | Full-depth order book, all order types, auctions (opening/closing/halts) |
| NYSE TAQ-equivalent feeds | Consolidated via CTA (Tape A) for NYSE-listed names |
| NYSE Arca | ETF listing venue — dominant for ETF creation/redemption data |
| Data products | NYSE OpenBook (real-time depth), NYSE Trades, NYSE Imbalance feeds |

Key research uses: auction imbalance analysis, ETF NAV premium/discount, index inclusion effects (S&P 500 adds happen on NYSE), market-maker quoting behavior.

### 1.2 Nasdaq

| Product | Content |
|---------|---------|
| TotalView-ITCH 5.0 | Full-depth Nasdaq order book (ITCH protocol) — the canonical Nasdaq feed |
| BX/PSX/GMX | Other Nasdaq venues (BX = Boston exchange, PSX = Philadelphia, GMX = Members Exchange) |
| Consolidated via UTP | Tape C for Nasdaq-listed names |

Nasdaq ITCH is the workhorse dataset for limit-order-book research: reconstruct the book from Add/Modify/Delete/Execute messages, compute queue position, measure order arrival rates, and estimate adverse selection. Academic papers on HFT almost universally use Nasdaq TotalView (e.g., Hasbrouck & Saar 2013).

### 1.3 Cboe (BATS → Cboe Global Markets)

| Product | Content |
|---------|---------|
| Cboe One / BYX / BZX / EDGX / EDGA | Four equities exchanges + one options exchange |
| Cboe One Depth | Consolidated depth feed |
| Options: Cboe Options Exchange (C1) | SPX, VIX options — the primary venue for index options |

Cboe is critical for volatility research because SPX options trade there; OptionMetrics data largely reflects Cboe quotes.

### 1.4 Other US Venues

| Venue | Notes |
|-------|-------|
| IEX | IEX Exchange — 350µs coil delay, famous for the "Flash Boys" story; IEX data enables latency-arbitrage research |
| MEMX | Members Exchange — newest US equities exchange |
| MIAX / MIAX Pearl / GEMX / MRX | Options exchanges — major for options microstructure |
| FINRA ADF / TRF | Off-exchange (dark) trade reporting — essential for off-exchange share estimates |

---

## 2. European Equity Exchanges

### 2.1 London Stock Exchange Group (LSEG)

| Venue | Content |
|-------|---------|
| LSE (SETStradedirect) | UK equities — full order book via Millennium Exchange data feeds |
| Turquoise | Pan-European dark pool + lit order book |
| Borsa Italiana, Oslo Børs | Milan and Oslo listings |
| Refinitiv tick history | Consolidated tick data across European venues via LSEG |

### 2.2 Deutsche Börse

| Venue | Content |
|-------|---------|
| Xetra | German equities — flagship European lit market |
| Börse Frankfurt, Tradegate | Additional German venues |
| Eurex | Europe's largest derivatives exchange — see §4.2 |

### 2.3 Euronext

Pan-European group: Euronext Amsterdam, Brussels, Dublin, Lisbon, Oslo, Paris, plus Euronext Derivatives (LIFFE legacy) for index futures/options. The Optiq matching engine generates unified feeds across all venues — a single data contract covers multiple countries.

### 2.4 Other European Venues

| Venue | Region |
|-------|--------|
| SIX Swiss Exchange | Switzerland |
| Nasdaq Nordic/Baltic | Sweden, Finland, Denmark, Baltics |
| Borsa Italiana | Italy |
| Vienna SE, Budapest SE | CEE |

**MiFID II note**: since 2018, all EU equity trades must be reported to an APA (approved publication arrangement); consolidated tape is still incomplete in Europe — researchers often assemble venue-level feeds manually.

---

## 3. Asia-Pacific Exchanges

| Exchange | Coverage | Data Products |
|----------|----------|---------------|
| HKEX | Hong Kong + Shanghai/Shenzhen Stock Connect | Orion order book, derivatives (HSI futures/options), daily market data via HKEX Data Marketplace |
| Tokyo Stock Exchange (JPX) | Japan equities | arrowhead full-depth feed |
| Singapore Exchange (SGX) | Singapore + FTSE index derivatives | Full order book, DTCC-cleared FX futures |
| ASX | Australia | ASX Trade24 full-depth |
| NSE India / BSE India | India | Full order-book feeds; huge retail order flow makes microstructure studies interesting |
| Shanghai/Shenzhen SSE/SZSE | China A-shares | Level-2 feeds licensed separately; foreign access restricted |
| KRX | Korea | Full-depth feeds |

---

## 4. Derivatives Exchanges

### 4.1 CME Group

| Venue | Products |
|-------|----------|
| CME | Interest rate futures (SOFR, Fed Funds), equity index futures (E-mini S&P 500, Nasdaq-100), FX futures, agricultural futures, energy |
| CBOT | Treasury futures (ZN, ZB, ZF), grain futures, equity index options on futures |
| NYMEX | Crude oil (CL), natural gas (NG), RBOB gasoline — the world's oil price discovery venue |
| COMEX | Gold (GC), silver (SI), copper futures |

CME Globex provides near-24h electronic trading. CME DataMine sells historical tick data (terabytes); academic access via WRDS `cme` databases or direct licenses. Key datasets: settlement prices (end-of-day official), Market Profile, Market-on-Close volume.

### 4.2 Eurex (Deutsche Börse)

Europe's dominant derivatives venue: EURO STOXX 50 futures/options (FESX/OESX), Bund futures (FGBL), Schatz, Bobl; Eurex Equity and Interest Rate perimeters. Since the US moved to SOFR, Eurex EURIBOR futures remain the reference for legacy EURIBOR exposure. Eurex total-return futures and dividend futures are widely used in equity repo/hedging.

### 4.3 ICE (Intercontinental Exchange)

Futures on Brent crude, gasoil, softs; ICE Endex for European power/gas; ICE Futures Europe. ICE data via ICE Data Services / LSEG (acquisition completed 2025).

### 4.4 Other Derivatives Venues

| Venue | Focus |
|-------|-------|
| Cboe Futures Exchange (CFE) | VIX futures/options, SPX weeklys, volatility complex |
| CME FX futures | Major currency futures (6E, 6J, 6B) |
| SGX | FTSE Asia Pacific index futures, iron ore, USD/CNH |
| HKEX | HSI, H-shares index futures, RMB deliverable futures |
| ASX 24 | SPI 200, AUD rates, grains |

---

## 5. Fixed Income & Benchmark Data

| Source | Content |
|--------|---------|
| Tradeweb / MarketAxess | Electronic corporate bond trading — TRACE post-trade data augmented |
| FINRA TRACE | See `05_WRDS_DATABASES_DEEP_DIVE.md` §6 |
| ICE BofA indices | US corporate/Govt/MBS index levels + OAS (via FRED for daily series) |
| S&P DJI / Bloomberg Barclays | Global aggregate indices (license required) |
| Refinitiv/LSEG benchmarks | World Government Bond Index, Global Aggregate |
| TreasuryDirect | US Treasury auction results, yield curves — free |
| FRED | H.15 rates, treasury yields, swap rates (partial) — free |

---

## 6. Reference Data

Reference data (identifiers, calendars, corporate actions, index membership) is as valuable as prices:

| Source | Content |
|--------|---------|
| WRDS `crsp`/`comp` link tables | Security-master linkage |
| OpenFIGI (Bloomberg) | Free FIGI identifiers for securities |
| GLEIF | Legal Entity Identifiers (LEI) — free, global |
| SEC EDGAR | Company facts, CIK mapping |
| S&P Capital IQ / FactSet | Corporate actions, index constituents history |
| Exchange calendars | Trading days, holidays, early closes — critical for return alignment |

---

## 7. Practical Access Notes

- **Direct exchange licenses** are expensive (six figures for tick data) and require exchange membership or data-vendor agreements. Most practitioners access via aggregators (Bloomberg, Refinitiv, ICE, Polygon.io, Databento).
- **Databento** (formerly DBN) is the modern standard for programmatic tick data: normalized feeds from CME, Nasdaq ITCH, Cboe, IEX, OPRA (options) with a single API.
- **Polygon.io** offers REST/WebSocket tick data for equities, options, indices — popular for retail/medium-scale quant.
- **Academic access**: WRDS provides CRSP/TAQ/OptionMetrics/CME/TRACE; exchange-direct feeds are generally unavailable to academics.
- **Cost hierarchy**: end-of-day data (hundreds–thousands/yr) << intraday tick (tens of thousands) << full-depth tick (six figures+).

## 8. Data Feed Technologies & Vendors

### 8.1 Feed Protocols

| Protocol | Use | Venues |
|----------|-----|--------|
| ITCH/OUCH | Nasdaq order book / order entry | Nasdaq TotalView |
| Pillar | NYSE order book / order entry | NYSE |
| Optiq | Euronext matching | Euronext group |
| Millennium | LSE order book | London Stock Exchange |
| Xetra Enhanced Trading Interface | Deutsche Börse | Xetra |
| CME MDP 3.0 | CME Globex market data | CME/CBOT/NYMEX/COMEX |
| Eurex EOBI | Eurex order book | Eurex |
| FIX (Financial Information eXchange) | Order routing / execution | All venues |
| OUCH | Nasdaq order entry | Nasdaq |

### 8.2 Aggregator Vendors

| Vendor | Coverage | Access |
|--------|----------|--------|
| Bloomberg B-PIPE / Data License | Global consolidated | Terminal/API |
| Refinitiv/LSEG Elektron | Global | API/SDK |
| ICE Consolidated Feed | ICE venues + third-party | Direct/API |
| Databento (DBN) | CME, Nasdaq ITCH, Cboe, IEX, OPRA | API/WebSocket |
| Polygon.io | US equities, options, indices | REST/WebSocket |
| dxFeed | Global consolidated | API |
| Rithmic | Futures (CME, Eurex) | API |
| Interactive Brokers API | Multi-asset execution | API |

### 8.3 PCAP & Raw Capture

For the highest-fidelity research, some venues offer raw packet capture (PCAP) of multicast feeds — used for clock synchronization studies and ultra-low-latency research. This is typically restricted to exchange members and academic partnerships.

### 8.4 Academic Access Programs

| Program | Access |
|---------|--------|
| WRDS | CRSP, TAQ, OptionMetrics, TRACE, CME via university subscription |
| Nasdaq Data Link (Quandl) | Some free datasets; premium for tick data |
| Databento | Free credits for academic/research use; academic pricing |
| Polygon.io | Free tier for limited historical data |
| WRDS-CME partnership | CME data via WRDS for academic users |

## 9. Practical Data Engineering Notes

- **Clock synchronization**: for multi-venue tick data, nanosecond-precision timestamps are essential; use PTP (Precision Time Protocol) or GPS-disciplined clocks.
- **Data normalization**: different venues use different symbology (OSI, RIC, ticker, ISIN); maintain a symbol-mapping table.
- **Corporate actions in tick data**: splits/dividends affect tick prices; apply adjustment factors or use total-return feeds.
- **Auction data**: opening/closing auctions are a large fraction of daily volume; handle auction imbalance feeds separately from continuous trading.
- **Regulatory data**: MiFID II APA data (EU), CAT (US equities, when live), and FINRA trade reporting provide off-exchange visibility.

Canonical references: Hasbrouck & Saar (2013, *Journal of Finance*) for Nasdaq ITCH; Menkveld (2013, *High Frequency Trading and the New Market Makers*) for European equities; Pagnotta & Philippon (2018) on exchange data economics; exchange documentation (Nasdaq ITCH spec, CME MDP 3.0 spec).
