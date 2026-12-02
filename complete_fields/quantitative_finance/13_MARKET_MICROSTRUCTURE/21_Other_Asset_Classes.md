---
title: 21. Microstructure of Other Asset Classes
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/21_Other_Asset_Classes.md
document_type: document
last_reviewed: 2026-11-30
---
# 21. Microstructure of Other Asset Classes

## 21.1 Futures Markets

Futures microstructure differs from equities:

- **Centralized:** single exchange per contract (CME, ICE) — less fragmentation than equities.
- **Leverage:** margin requirements amplify price impact and liquidation cascades.
- **Basis:** futures trade at premium/discount to spot — arbitrage keeps them aligned.
- **Roll yield:** commodity futures exhibit term-structure effects.
- **HFT dominance:** futures are the most HFT-intensive markets — ES, NQ, ZB dominate volume.

### 21.1.1 Key Differences

| Feature | Equities | Futures |
|---|---|---|
| Venues | 16+ exchanges, dark pools | 1 exchange per contract |
| Fragmentation | High | Low |
| Tick size | $0.01 | Contract-specific ($0.25 for ES) |
| Hours | 6.5h/day | ~23h/day (Globex) |
| Margin | None (cash) | Daily mark-to-market |
| Expiry | None | Quarterly/ monthly contracts |

## 21.2 Fixed Income / Bonds

Bond microstructure is fundamentally different:

- **Dealer-intermediated:** OTC market — trades negotiated with dealers, not centralized exchange.
- **Illiquid:** most bonds trade rarely; on-the-run issues liquid, off-the-run illiquid.
- **TRACE:** post-trade reporting to FINRA — transparency after the fact.
- **Electronic shift:** MarketAxess, Tradeweb automate dealer-to-client and dealer-to-dealer.
- **Benchmark:** evaluated vs. Treasury curve or agency MBS models.

### 21.2.1 Bond Liquidity

Bond liquidity varies enormously:

- **On-the-run Treasuries:** most liquid — tight spreads, deep books.
- **Off-the-run Treasuries:** less liquid — wider spreads.
- **Corporate bonds:** illiquid — spreads 50–500bp, size-dependent.
- **MBS:** complex prepayment risk — dealer-intermediated.

## 21.3 Foreign Exchange (FX)

FX is the largest market (~$7.5 trillion/day) and most decentralized:

- **OTC:** no central exchange — trades negotiated bilaterally or via ECNs (EBS, Refinitiv Matching).
- **24/5:** trades Sunday 5pm ET to Friday 5pm ET.
- **Interbank:** major banks intermediate; retail via brokers.
- **Spot vs. forward:** spot settles T+2; forwards for hedging.
- **Fixings:** WM/R 4pm London fix — benchmark for NAV and index tracking.

### 21.3.1 FX Microstructure

- **Tiered market:** top-tier banks quote tightest; smaller banks wider.
- **Last look:** dealers can reject trades within ~100ms — controversial practice.
- **Prime brokerage:** gives clients access to multiple liquidity providers.
- **Algorithmic:** execution algos similar to equities (TWAP, VWAP, POV).

## 21.4 Options Markets

Options microstructure adds complexity:

- **Multiple strikes/expiries:** thousands of contracts per underlying.
- **Wide spreads:** less liquid than underlying; market makers quote two-sided.
- **Volatility surface:** implied vol varies by strike/expiry — arbitrage constraints.
- **Assignment/exercise:** American options can be exercised early — early exercise premium.
- **Pin risk:** options near strike at expiry — uncertain assignment.

### 21.4.1 Options Market Making

Market makers quote options and hedge with underlying — **delta hedging**. The option's gamma/theta create dynamic hedging needs. Volatility arbitrage: trade option vs. hedged position when implied vol deviates from realized.

## 21.5 Cryptocurrencies

Crypto microstructure is emerging:

- **Fragmented:** hundreds of exchanges — no consolidated tape.
- **24/7:** continuous trading, no halts.
- **Thin liquidity:** smaller than traditional markets; higher impact.
- **DeFi:** on-chain AMMs (Uniswap) — different microstructure (constant product, impermanent loss).
- **Manipulation:** wash trading, pump-and-dump common.

## 21.6 Comparative Summary

| Market | Structure | Fragmentation | HFT share | Key challenge |
|---|---|---|---|---|
| U.S. equities | Exchanges + ATS | High | ~50% volume | Dark pools, PFOF |
| Futures | Single exchange | Low | ~70% volume | Margin, expiry |
| Bonds | OTC dealer | Medium | Low | Illiquidity, opacity |
| FX | OTC ECN | Medium | ~40% | Last look, tiering |
| Options | Exchanges | Medium | ~50% | Vol surface, gamma |
| Crypto | Exchanges + DeFi | High | ~80% | Thin, manipulation |

## 21.7 Summary

Microstructure principles — order flow, adverse selection, price impact, liquidity — are universal, but market structure varies dramatically. Equities are fragmented and HFT-dominated; futures centralized and leveraged; bonds OTC and illiquid; FX decentralized and tiered; options complex with vol surface; crypto emerging and manipulation-prone. The same models (Kyle, Glosten-Milgrom, Avellaneda-Stoikov) apply with asset-specific calibration.

## References

- O'Hara, M. (1995). *Market Microstructure Theory*. Blackwell.
- BIS Triennial Central Bank Survey on FX turnover.
- SEC/FINRA rules on options and bond markets.
- Cartea, Á., Jaimungal, S., & Penalva, J. (2015). *Algorithmic and High-Frequency Trading*.
