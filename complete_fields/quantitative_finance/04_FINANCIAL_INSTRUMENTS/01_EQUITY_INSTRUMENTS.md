---
title: "Equity Instruments: Common, Preferred, ADRs, Warrants, Convertibles, SPACs, Funds, and REITs"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_INSTRUMENTS/01_EQUITY_INSTRUMENTS.md
document_type: document
last_reviewed: 2026-11-30
---
# Equity Instruments: Common, Preferred, ADRs, Warrants, Convertibles, SPACs, Funds, and REITs

## 1. Overview

Equity instruments represent ownership claims on a firm or a portfolio of assets. They range from the plain vanilla common share — a residual claim on cash flows and control rights — to complex hybrid securities that blend debt and equity features. This file catalogs the major equity instruments, their pricing mechanics, their uses, and their risks. Where relevant, we use the state-price and SDF machinery of files 03–05 of this division and the no-arbitrage bounds of 01_NO_ARBITRAGE.md.

## 2. Common Stock

### 2.1 Definition and Rights

A common share is a residual claim: the holder owns a fraction $1/N$ of the firm's equity, with rights to (i) a pro-rata share of dividends declared by the board, (ii) a pro-rata share of residual assets in liquidation, and (iii) voting rights on corporate matters (board elections, mergers, charter amendments). The price of a share is the present value of expected future dividends under the SDF:

$$P_0 = \sum_{t=1}^{\infty} E_0\!\left[m_{t,t+1} D_{t+1}\right] = \sum_{t=1}^{\infty} \frac{E_0[D_{t+1}]}{(1+r)^t} \text{ (under constant discount rate)},$$

or via the Gordon growth model with constant growth $g < r$: $P_0 = D_1/(r-g)$.

### 2.2 Classes of Common Stock

- **Class A vs. Class B:** dual-class structures give insiders (founders, family) super-voting shares (e.g., 10 votes per share) while public shareholders get 1 vote. Examples: Alphabet, Meta, Berkshire Hathaway. The rationale is insulation from short-term market pressure; the cost is potential expropriation of minority shareholders (agency costs).
- **Tracking stocks:** shares that track the performance of a division while the parent retains control — rare today (e.g., the old Liberty Media tracking stocks, now largely unwound).
- **Reverse stock splits and share classes:** used to maintain listing standards or consolidate control.

### 2.3 Preferred Stock

Preferred stock is a hybrid: it has equity's residual-loss position (no guaranteed payments, but priority over common in liquidation and dividends) and debt-like fixed payments. Key features:

- **Cumulative dividends:** unpaid dividends accumulate and must be paid before any common dividend.
- **Callable:** the issuer may redeem at par plus a call premium after a call-protection period.
- **Convertible:** many preferreds are convertible into common at a set ratio — see §5.
- **Participating and convertible:** variants that share in upside.

Pricing a non-callable, non-convertible preferred with dividend $D$ and required yield $y$ is the perpetuity formula $P = D/y$. With call provisions, price as the minimum of (a) value-to-call and (b) value-as-perpetuity, discounted at the appropriate yield. Preferred yields typically sit 100–300 bp above senior debt of the same issuer (reflecting equity's subordination) but below common equity expected returns (reflecting the fixed dividend and liquidation preference).

**Worked example.** A $25 cumulative preferred pays $1.625/quarter ($6.50/year), is callable at par in year 5, and the market yield for similar preferreds is 7.0%. If rates stay at 7%, perpetuity value = $6.50/0.07 = $92.86 — far above par, so the call is near-certain; price ≈ value-to-call: PV of dividends for 5 years plus par at call, discounted at 7%:

$$P = \sum_{t=1}^{20} \frac{1.625}{(1.07/4)^t} + \frac{100}{(1.07/4)^{20}} \approx 58.9 + 25.8 = \text{par-priced near } \$100+ \text{ premium}.$$

In practice the market would price the preferred near par plus the value of the call option the issuer holds.

## 3. American Depositary Receipts (ADRs)

An ADR is a certificate issued by a U.S. depositary bank representing a specified number of shares of a foreign company. It allows U.S. investors to hold foreign equity without dealing with foreign exchanges, currencies, or settlement conventions.

- **Sponsored Level I:** quoted OTC, no SEC reporting requirement; minimal cost.
- **Level II:** listed on a U.S. exchange, SEC-registered but no capital raise; more liquidity.
- **Level III:** listed and used for a U.S. public offering; full SEC registration.
- **Rule 144A:** privately placed to qualified institutional buyers — the dominant structure for large foreign issuers.

The ADR price equals the underlying share price times the ADR ratio, adjusted for the exchange rate, plus/minus depositary fees. Pricing follows covered interest parity: any deviation from the FX-implied parity is an arbitrage opportunity bounded by transaction costs and withholding taxes. ADRs carry the underlying's equity risk plus currency risk (if unhedged) and depositary-bank counterparty risk (small but nonzero).

## 4. Warrants

A warrant is a long-dated option issued *by the company itself* to purchase newly issued shares at a strike price $K$ before expiry $T$. Unlike exchange-traded options, exercise creates new shares (dilutive) and the proceeds go to the company.

### 4.1 Pricing

A warrant is a call option on the firm's equity, but exercise dilutes existing shareholders. The standard approach (Galai–Schneller 1978) values the warrant as an option on the *total firm value* $V$ rather than the share price: a warrant on $n_w$ shares at strike $K$ is equivalent to an option to buy a fraction $n_w/(N+n_w)$ of the post-exercise firm. With Black–Scholes on firm value:

$$W = \frac{n_w}{N + n_w} \cdot \mathrm{BS\text{-}call}(V, K_{eff}, \sigma_V, r, T),$$

where the effective strike accounts for the cash injection $K n_w$ at exercise. In practice, warrants are priced with the dilution-adjusted formula or with binomial trees on share price plus dilution adjustments.

### 4.2 Uses and Empirics

- **Sweeteners in IPOs and private placements:** warrants attached to bonds or preferreds sweeten the deal for investors.
- **Employee compensation:** stock warrants compensate employees with upside participation.
- **Empirics:** warrants are typically issued at-the-money or slightly out-of-the-money; they are American-style (early exercise is common to capture dividends) and often have lives of 3–10 years.

## 5. Convertible Bonds and Convertible Preferreds

A convertible bond is a straight bond plus an embedded call option on the issuer's stock. The investor accepts a lower coupon in exchange for the conversion right.

### 5.1 Valuation Decomposition

$$P_{conv} = P_{straight} + V_{conversion} - V_{call\ provision},$$

where $P_{straight}$ is the value of an equivalent non-convertible bond (computed at the issuer's straight-debt yield), $V_{conversion}$ is the value of the conversion option (a call on the stock with strike = conversion price, adjusted for dilution), and the issuer's call option reduces value to the holder. Practical valuation uses the **bond-floor + option** approach or a binomial/lattice model with stochastic interest rates and credit spreads. The conversion ratio $CR = 1/P_{conv\ price}$ determines shares received; conversion is optimal when the stock price exceeds the conversion price plus the remaining bond value foregone (the "conversion premium").

### 5.2 Uses

- **Distressed issuers:** firms with high credit risk use converts to offer equity-like upside without issuing straight equity.
- **Tax and accounting:** converts historically offered tax-deductible coupons with equity classification under certain structures (e.g., mandatory converts, equity units).
- **Investor use:** converts offer bond-floor downside protection with equity upside — "half bond, half stock."

## 6. SPACs (Special Purpose Acquisition Companies)

A SPAC is a shell company that raises capital via IPO with the sole purpose of acquiring a private operating company within a defined period (typically 18–24 months). If no deal closes, investors receive their money back plus interest held in trust (typically T-bills).

### 6.1 Structure and Economics

- **IPO proceeds** go into a trust account (usually >$10/share) earning T-bill rates.
- **Sponsors** receive ~20% of the equity (the "promote") for a nominal capital contribution, plus warrants.
- **Shareholders** can redeem for trust value plus interest before the deal vote — a downside floor that makes SPACs attractive to arbitrageurs.
- **De-SPAC:** the merger converts the SPAC into a listed operating company; the target's valuation is negotiated at announcement, often at a significant premium to the trust value (the "PIPE" — private investment in public equity — typically funds part of the deal).

### 6.2 Risks and Criticisms

- **Dilution:** sponsor promote + warrants + PIPE can transfer 30–50% of post-deal equity to sponsors and PIPE investors, leaving public SPAC holders with a small residual claim.
- **Valuation opacity:** targets are private and unaudited at announcement; many de-SPACs have subsequently underperformed.
- **Regulatory response:** SEC rules (2024) tightened disclosure on SPAC conflicts, dilution, and projections.
- **Empirics:** average de-SPAC performance post-merger has been poor relative to IPOs; the SPAC boom of 2020–2021 largely reversed by 2023.

## 7. Exchange-Traded Funds and Exchange-Traded Notes

### 7.1 ETFs

An ETF is a fund whose shares trade on an exchange. The dominant structure is the **open-end ETF with an in-kind creation/redemption mechanism**: authorized participants (APs) create and redeem shares in large blocks by delivering or receiving the underlying portfolio (or a cash substitute). This mechanism keeps the ETF's market price close to its net asset value (NAV) — deviations beyond the trading cost band are arbitraged away.

$$P_{ETF} \approx NAV = \frac{\text{market value of underlying holdings}}{\text{shares outstanding}}.$$

Key varieties:

- **Index ETFs:** track a published index (S&P 500, Nasdaq-100, total market). Physically replicate or use synthetic replication (total return swaps — see 05_DERIVATIVES_PRICING).
- **Smart-beta / factor ETFs:** track factor-tilted indices (value, momentum, low-volatility, quality).
- **Actively managed ETFs:** portfolio managers have discretion within the mandate; must disclose holdings daily in the U.S.
- **Leveraged and inverse ETFs:** daily-reset leverage (2x, 3x) or inverse exposure; path dependence makes them unsuitable for long holding periods.
- **Bond ETFs:** hold fixed income; NAV uses evaluated pricing, and premiums/discounts reflect rate expectations.
- **Commodity and currency ETFs:** physically backed or futures-based (see 07_COMMODITY_INSTRUMENTS.md and 08_CURRENCY_INSTRUMENTS.md).

### 7.2 Exchange-Traded Notes (ETNs)

An ETN is a senior unsecured debt obligation of the issuing bank whose payoff is linked to an index. Unlike ETFs, ETNs have **credit risk** (the issuer can default) and typically no distributions — return is the index return minus fees, paid at maturity or upon early redemption. ETNs are used when an ETF structure is impractical (e.g., certain commodity or volatility indices). The ETN price should equal the discounted expected payoff under the risk-neutral measure, but in practice trades at premiums/discounts reflecting issuer credit risk and liquidity.

### 7.3 Closed-End Funds

Closed-end funds (CEFs) issue a fixed number of shares at IPO; thereafter shares trade on an exchange. Because there is no creation/redemption mechanism, CEFs trade at persistent premiums or discounts to NAV — the discount is a function of sentiment, fees, and leverage. Many CEFs use leverage (preferred shares or margin debt) to boost yield; the leverage amplifies both NAV returns and the discount/premium volatility.

### 7.4 Mutual Funds and UITs

- **Open-end mutual funds:** investors buy/sell at NAV directly from the fund company; no secondary market. Load fees (front-end, back-end, level-load) compensate brokers.
- **Unit investment trusts (UITs):** fixed portfolios bought in units; no management after inception; popular for tax-managed and maturity-date strategies.

## 8. REITs (Real Estate Investment Trusts)

A REIT is a company that owns or finances income-producing real estate. To qualify for pass-through tax treatment (no corporate-level tax), a REIT must (i) invest at least 75% of assets in real estate, (ii) derive at least 75% of gross income from real estate rents/interest, and (iii) distribute at least 90% of taxable income as dividends.

### 8.1 Types

- **Equity REITs:** own and operate properties (offices, apartments, malls, industrial, data centers, cell towers).
- **Mortgage REITs (mREITs):** hold mortgage-backed securities and real-estate loans; earn the spread between asset yields and funding costs — essentially leveraged fixed-income funds. mREITs are rate-sensitive and can be highly volatile (e.g., the 2022–2023 regional-bank crisis hit CRE-exposed mREITs).
- **Hybrid REITs:** mix of equity and mortgage assets.

### 8.2 Pricing

Equity REITs are valued on funds-from-operations (FFO) or adjusted FFO multiples, cap rates (NOI / property value), and dividend yield. They behave like a hybrid of equity and fixed income: sensitivity to interest rates (duration-like), equity beta (property values), and credit (tenant quality). The 2008 crisis demonstrated that REITs are not a safe haven — they are levered real-estate operating companies.

## 9. Comparative Summary

| Instrument | Claim type | Cash flow | Key risk | Liquidity |
|---|---|---|---|---|
| Common stock | Residual equity | Dividends (discretionary) | Market, firm | High (listed) |
| Preferred | Senior equity | Fixed dividend (cumulative) | Rate, credit, call | Moderate |
| ADR | Foreign common | Foreign dividends | FX, market | Moderate |
| Warrant | Dilutive call option | None until exercise | Time, dilution | Low |
| Convertible | Bond + call | Coupon + conversion | Credit, equity | Moderate |
| SPAC | Trust + promote | Interest until deal | Dilution, deal risk | Moderate |
| ETF | Fund share | Dividends/distributions | Tracking, liquidity | High |
| ETN | Bank debt | Index-linked | Issuer credit | Moderate |
| CEF | Fund share (fixed) | Distributions | Discount, leverage | Moderate |
| REIT | Real estate equity | Mandatory dividends | Rates, property | High (large REITs) |

## 10. Canonical References

- Brealey, Myers & Allen, *Principles of Corporate Finance* (equity claims, warrants, converts).
- Damodaran, *Investment Valuation* (warrant and convertible valuation).
- Fama & French factor literature (equity risk premia).
- Black, F., & Scholes, M. (1973), "The Pricing of Options and Corporate Liabilities," *JPE* 81 (embedded options).
- Galai, D., & Schneller, M. (1978), "The Pricing of Options and Warrants," *JF* 33.
- DeAngelo, L. E. (1981), "Competition and Unanimity," *JFE* 9 (warrant valuation).
- Kahan, M., & Klausner, M. (2022), "The Rise and Fall of SPACs," various law review articles.
- SEC SPAC rules, 2024 (Regulation of SPACs).

## 11. Deeper Analysis of Equity Instruments

### 11.1 Common Stock Valuation in Detail

A common share is a residual claim: the holder owns a fraction $1/N$ of the firm's equity, with rights to (i) a pro-rata share of dividends declared by the board, (ii) a pro-rata share of residual assets in liquidation, and (iii) voting rights on corporate matters (board elections, mergers, charter amendments). The price of a share is the present value of expected future dividends under the SDF:

$$P_0 = \sum_{t=1}^{\infty} E_0\!\left[m_{t,t+1} D_{t+1}\right] = \sum_{t=1}^{\infty} \frac{E_0[D_{t+1}]}{(1+r)^t} \text{ (under constant discount rate)},$$

or via the Gordon growth model with constant growth $g < r$: $P_0 = D_1/(r-g)$.

### 11.2 Preferred Stock in Detail

Preferred stock is a hybrid: it has equity's residual-loss position (no guaranteed payments, but priority over common in liquidation and dividends) and debt-like fixed payments. Key features:

- **Cumulative dividends:** unpaid dividends accumulate and must be paid before any common dividend.
- **Callable:** the issuer may redeem at par plus a call premium after a call-protection period.
- **Convertible:** many preferreds are convertible into common at a set ratio — see §5.
- **Participating and convertible:** variants that share in upside.

Pricing a non-callable, non-convertible preferred with dividend $D$ and required yield $y$ is the perpetuity formula $P = D/y$. With call provisions, price as the minimum of (a) value-to-call and (b) value-as-perpetuity, discounted at the appropriate yield. Preferred yields typically sit 100–300 bp above senior debt of the same issuer (reflecting equity's subordination) but below common equity expected returns (reflecting the fixed dividend and liquidation preference).

### 11.3 Warrants in Detail

A warrant is a long-dated option issued *by the company itself* to purchase newly issued shares at a strike price $K$ before expiry $T$. Unlike exchange-traded options, exercise creates new shares (dilutive) and the proceeds go to the company.

The standard approach (Galai–Schneller 1978) values the warrant as an option on the *total firm value* $V$ rather than the share price: a warrant on $n_w$ shares at strike $K$ is equivalent to an option to buy a fraction $n_w/(N+n_w)$ of the post-exercise firm. With Black–Scholes on firm value:

$$W = \frac{n_w}{N + n_w} \cdot \mathrm{BS\text{-}call}(V, K_{eff}, \sigma_V, r, T),$$

where the effective strike accounts for the cash injection $K n_w$ at exercise. In practice, warrants are priced with the dilution-adjusted formula or with binomial trees on share price plus dilution adjustments.

### 11.4 Convertible Bonds in Detail

A convertible bond is a straight bond plus an embedded call option on the issuer's stock. The investor accepts a lower coupon in exchange for the conversion right.

$$P_{conv} = P_{straight} + V_{conversion} - V_{call\ provision},$$

where $P_{straight}$ is the value of an equivalent non-convertible bond (computed at the issuer's straight-debt yield), $V_{conversion}$ is the value of the conversion option (a call on the stock with strike = conversion price, adjusted for dilution), and the issuer's call option reduces value to the holder. Practical valuation uses the **bond-floor + option** approach or a binomial/lattice model with stochastic interest rates and credit spreads. The conversion ratio $CR = 1/P_{conv\ price}$ determines shares received; conversion is optimal when the stock price exceeds the conversion price plus the remaining bond value foregone (the "conversion premium").

### 11.5 SPACs in Detail

A SPAC is a shell company that raises capital via IPO with the sole purpose of acquiring a private operating company within a defined period (typically 18–24 months). If no deal closes, investors receive their money back plus interest held in trust (typically T-bills).

- **IPO proceeds** go into a trust account (usually >$10/share) earning T-bill rates.
- **Sponsors** receive ~20% of the equity (the "promote") for a nominal capital contribution, plus warrants.
- **Shareholders** can redeem for trust value plus interest before the deal vote — a downside floor that makes SPACs attractive to arbitrageurs.
- **De-SPAC:** the merger converts the SPAC into a listed operating company; the target's valuation is negotiated at announcement, often at a significant premium to the trust value (the "PIPE" — private investment in public equity — typically funds part of the deal).

### 11.6 ETFs and ETNs in Detail

An ETF is a fund whose shares trade on an exchange. The dominant structure is the **open-end ETF with an in-kind creation/redemption mechanism**: authorized participants (APs) create and redeem shares in large blocks by delivering or receiving the underlying portfolio (or a cash substitute). This mechanism keeps the ETF's market price close to its net asset value (NAV) — deviations beyond the trading cost band are arbitraged away.

$$P_{ETF} \approx NAV = \frac{\text{market value of underlying holdings}}{\text{shares outstanding}}.$$

Key varieties:

- **Index ETFs:** track a published index (S&P 500, Nasdaq-100, total market). Physically replicate or use synthetic replication (total return swaps).
- **Smart-beta / factor ETFs:** track factor-tilted indices (value, momentum, low-volatility, quality).
- **Actively managed ETFs:** portfolio managers have discretion within the mandate; must disclose holdings daily in the U.S.
- **Leveraged and inverse ETFs:** daily-reset leverage (2x, 3x) or inverse exposure; path dependence makes them unsuitable for long holding periods.
- **Bond ETFs:** hold fixed income; NAV uses evaluated pricing, and premiums/discounts reflect rate expectations.
- **Commodity and currency ETFs:** physically backed or futures-based.

An ETN is a senior unsecured debt obligation of the issuing bank whose payoff is linked to an index. Unlike ETFs, ETNs have **credit risk** (the issuer can default) and typically no distributions — return is the index return minus fees, paid at maturity or upon early redemption.

### 11.7 REITs in Detail

A REIT is a company that owns or finances income-producing real estate. To qualify for pass-through tax treatment (no corporate-level tax), a REIT must (i) invest at least 75% of assets in real estate, (ii) derive at least 75% of gross income from real estate rents/interest, and (iii) distribute at least 90% of taxable income as dividends.

- **Equity REITs:** own and operate properties (offices, apartments, malls, industrial, data centers, cell towers).
- **Mortgage REITs (mREITs):** hold mortgage-backed securities and real-estate loans; earn the spread between asset yields and funding costs — essentially leveraged fixed-income funds. mREITs are rate-sensitive and can be highly volatile (e.g., the 2022–2023 regional-bank crisis hit CRE-exposed mREITs).
- **Hybrid REITs:** mix of equity and mortgage assets.

Equity REITs are valued on funds-from-operations (FFO) or adjusted FFO multiples, cap rates (NOI / property value), and dividend yield. They behave like a hybrid of equity and fixed income: sensitivity to interest rates (duration-like), equity beta (property values), and credit (tenant quality). The 2008 crisis demonstrated that REITs are not a safe haven — they are levered real-estate operating companies.
