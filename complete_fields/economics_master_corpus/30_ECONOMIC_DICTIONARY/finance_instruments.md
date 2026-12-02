---
title: "Finance Instruments — Thematic Note"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/30_ECONOMIC_DICTIONARY/finance_instruments.md
document_type: document
last_reviewed: 2026-11-30
---
# Finance Instruments — Thematic Note

This note organizes the financial instruments now catalogued in `dictionary.csv` (category `financial_instruments` plus related entries) into a coherent map of the modern financial system. It complements `institutional_financial_concepts.md` (which covers concepts and institutions) by focusing on the instruments themselves: what they are, how they are structured, and where they sit in the risk/return landscape.

## 1. Equities

Equity instruments represent residual ownership claims on firms.

- **Common stock** — residual claim on assets and earnings; voting rights; unlimited upside and downside.
- **Preferred stock** — hybrid of debt and equity; fixed dividends; priority in liquidation; typically non-voting.
- **Depositary receipts (ADR/GDR)** — certificates representing foreign shares, enabling cross-border investment.
- **Real estate investment trusts (REITs)** — companies owning income-producing property; must distribute ~90% of taxable income as dividends.
- **Master limited partnerships (MLPs)** — pass-through tax structures common in energy infrastructure.

Equity issuance mechanisms include IPOs, follow-on offerings, rights issues, private placements, PIPEs, SPACs, and direct listings. Corporate actions — buybacks, dividends, splits, spin-offs — redistribute value to shareholders.



## 2. Debt Instruments

Debt instruments are fixed or floating claims on issuers.

- **Government debt**: treasury bills (<1y), notes (1–10y), bonds (>10y); in the US the longest-dated bonds are often called "bonds" colloquially.
- **Corporate debt**: investment-grade and high-yield bonds; commercial paper (short-term); medium-term notes; syndicated and bilateral loans.
- **Structured variants**: callable, putable, convertible, zero-coupon, floating-rate notes, inflation-linked (TIPS/linkers), and perpetual bonds.
- **Sovereign and supranational**: eurobonds, samurai/panda/bulldog bonds, agency and MDB bonds.
- **Islamic finance**: sukuk — asset-backed certificates structured to comply with Sharia prohibitions on interest.

Credit risk is measured via ratings (S&P, Moody's, Fitch), credit spreads over risk-free rates, and CDS-implied default probabilities. Securitization transforms loans into tradable securities (see Section 4).

## 3. Derivatives

Derivatives derive value from an underlying asset, rate, or index.

- **Forwards and futures**: OTC forwards are bespoke; exchange-traded futures are standardized, margined, and cleared. Futures exist for equities, rates, FX, and commodities.
- **Options**: calls and puts; American vs. European exercise; exotic variants (barrier, Asian, lookback, digital, Bermudan). Pricing anchored by Black-Scholes-Merton and no-arbitrage relations (put-call parity, covered interest parity).
- **Swaps**: interest-rate swaps (fixed vs. floating), currency swaps, credit default swaps, total-return swaps, variance/volatility swaps, and commodity swaps.
- **Strategy instruments**: collars, straddles/strangles, butterflies, condors, calendars, verticals — combinations for defined-risk exposure to volatility, direction, or carry.

Key Greeks — delta, gamma, vega, theta — measure sensitivity to price, convexity, volatility, and time. Dynamic hedging replicates option payoffs; in practice, transaction costs and jumps break perfect replication.

## 4. Structured Products and Securitization

Securitization pools assets and tranched them by seniority:

- **ABS** — auto loans, credit cards, student loans.
- **MBS/RMBS/CMBS** — residential and commercial mortgages; prepayment risk is the defining feature.
- **CDOs/CLOs** — tranched pools of bonds or leveraged loans; CLOs remain a large, liquid market.
- **Covered bonds** — dual-recourse instruments backed by a cover pool; popular in Europe.

Credit enhancement comes from subordination, overcollateralization, excess spread, and insurance wraps. The 2008 crisis demonstrated how correlation and opacity can destroy structured products.

## 5. Foreign Exchange

- **Spot FX** — immediate delivery; the deepest market (~$7.5 trillion/day).
- **Forwards and NDFs** — OTC contracts for future exchange; non-deliverable forwards settle in USD for restricted currencies.
- **FX options and swaps** — used for hedging and speculation.
- **Mechanisms**: covered interest parity links spot, forward, and interest rates; triangular arbitrage enforces cross-rate consistency.

## 6. Commodities

- **Physical vs. paper**: spot markets for oil, gas, metals, and agri products vs. futures/options on exchanges (ICE, CME, LME).
- **Benchmarks**: Brent and WTI crude; gold; copper (Dr. Copper); Henry Hub gas.
- **Structures**: commodity swaps, EFPs (exchange of futures for physical), and commodity indices (e.g., GSCI, BCOM).

## 7. Funds and Collective Vehicles

- **Mutual funds** — priced once daily at NAV; actively or passively managed.
- **ETFs** — exchange-traded baskets; index, sector, factor, and actively managed variants.
- **Hedge funds** — private, lightly regulated vehicles using leverage and derivatives; fee structures (2% + 20%) and terms (lock-ups, gates, side pockets).
- **Private equity and venture capital** — illiquid stakes in private companies; carried interest as the key incentive.
- **Pension and sovereign wealth funds** — large, long-horizon institutional allocators.

## 8. Alternative and ESG-Linked Instruments

- **Catastrophe bonds** — principal at risk upon trigger events; transfer insurance risk to capital markets.
- **Weather derivatives** — payoff linked to temperature, rainfall, or snow.
- **Green, social, and sustainability-linked bonds** — labelled use-of-proceeds bonds (green/social) vs. KPI-linked coupon adjustments (SLBs).
- **Impact and ESG mandates** — screening, tilting, and engagement strategies layered onto conventional instruments.

## 9. Payment and Settlement Systems

- **Correspondent banking and nostro/vostro accounts** — the traditional cross-border payment plumbing.
- **Real-time gross settlement (RTGS)** — TARGET2, Fedwire, CHAPS.
- **Net settlement** — CHIPS (US), EUROSIC.
- **CLS Bank** — PvP (payment-versus-payment) elimination of FX settlement (Herstatt) risk.
- **SWIFT** — messaging network, not a payment system per se, but the backbone of cross-border instructions.
- **Fintech rails** — cards (Visa/Mastercard), ACH, SEPA, mobile money (M-Pesa), stablecoins, and CBDCs — increasingly competing with or augmenting traditional systems.

## 10. Instruments in Systemic-Risk Context

Several instruments double as bank-capital or resolution tools:

- **CoCos (contingent convertibles)** — debt that converts to equity or is written down at a trigger.
- **Bail-in debt** — creditor claims used to recapitalize failing banks under BRRD-style regimes.
- **TLAC/MREL** — total loss-absorbing capacity requirements for G-SIBs and EU banks.
- **Living wills** — pre-packaged resolution plans.

## Cross-Cutting Themes

- **No-arbitrage** is the organizing principle: put-call parity, covered interest parity, and futures-spot relations all prevent riskless profit.
- **Risk transformation** is the core economic function: maturity transformation (banks), credit transformation (securitization), and liquidity transformation (funds).
- **Information and incentives** determine instrument design — tranching exists to sort investors by risk appetite; fees align manager-investor interests imperfectly.
- **Regulation shapes the instrument set**: Basel capital rules, MiFID/EMIR derivatives rules, prospectus regimes, and Sharia/ESG constraints all redirect flows.

For historical depth on specific episodes (South Sea, tulip mania, 1929, 1987, 1997 Asia, 2008 GFC, 2020 COVID), see `29_HISTORICAL_CASE_STUDIES` and the `economic_history_terms` entries in `dictionary.csv`. For the institutions that issue, trade, clear, and regulate these instruments, see `32_INSTITUTIONS` and `36_FINANCIAL_SYSTEM_ARCHIVE/financial_institutions_archive.md`.
