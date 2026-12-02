---
title: "02 — Launching an ETF: End-to-End Case Study"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/02_launching_an_etf.md
document_type: document
last_reviewed: 2026-11-30
worked_example: "compute composite score for AAPL:"
---
# 02 — Launching an ETF: End-to-End Case Study

## 2.1 Situation and Mandate

A mid-size asset manager wants to launch a suite of ETFs. The first product is a **low-cost, rules-based equity ETF** tracking a custom index of 200 US large-cap stocks, weighted by a composite score of value, quality, and momentum. Target: $2B AUM within 3 years, expense ratio 0.15%, seed capital $50M.

The ETF must be listed on NYSE Arca, authorized as a UIT or open-end fund under the Investment Company Act of 1940, and distributed through major broker-dealer platforms (Fidelity, Schwab, Vanguard, Robinhood).

## 2.2 Product Design

### 2.2.1 Index methodology

The index is **rules-based** — no discretionary stock selection. The methodology:

1. **Universe:** Russell 1000 constituents (top ~1,000 US stocks by market cap).
2. **Scoring:** each stock receives a composite score:
   - Value: book-to-price, earnings-to-price, cash-flow-to-price (33% each).
   - Quality: ROE, gross margin, accruals ratio (33% each).
   - Momentum: 12-month return excluding most recent month (100%).
3. **Selection:** top 200 stocks by composite score.
4. **Weighting:** equal-weighted or score-weighted (decide based on backtest).
5. **Rebalancing:** quarterly, with banding rules to limit turnover.

**Worked example:** compute composite score for AAPL:
- Value: B/P = 0.08, E/P = 0.05, CF/P = 0.06 → value score = 0.063.
- Quality: ROE = 0.55, GM = 0.45, accruals = 0.10 → quality score = 0.63.
- Momentum: 12-month return = 0.35 (excluding last month).
- Composite: normalize each component to [0,1] cross-sectionally, then weighted average → 0.72.

### 2.2.2 Benchmark and tracking

The ETF must track the index within a **tracking error** of < 0.5% annually. Sources of tracking error:

- **Expense ratio:** 0.15% drag.
- **Trading costs:** bid-ask spreads, commissions, market impact.
- **Cash drag:** cash held for dividends and expenses.
- **Sampling error:** if the ETF holds a subset of index stocks.
- **Timing:** rebalancing at different times than the index.

**Mitigation:** use full replication (hold all 200 stocks), trade at index rebalance times, minimize cash, use futures for cash management.

## 2.3 Legal and Regulatory Structure

### 2.3.1 Fund structure

**Open-end ETF** under the Investment Company Act of 1940:

- **Prospectus:** required disclosure document; must be filed with the SEC.
- **Statement of Additional Information (SAI):** detailed information about the fund.
- **Board of Trustees:** independent board overseeing the fund.
- **Investment adviser:** the asset manager (registered investment adviser).
- **Administrator:** fund administrator for accounting, NAV calculation, shareholder services.
- **Custodian:** custodian bank for holding securities.
- **Distributor:** broker-dealer for selling shares.

### 2.3.2 SEC registration

- **Form N-1A:** registration statement for open-end funds.
- **Rule 35d-1:** ETF naming rules (must disclose underlying index).
- **Relief under the Exchange Act:** ETFs rely on exemptive relief from certain provisions.

### 2.3.3 Exchange listing

- **NYSE Arca listing standards:** minimum share price, public float, market makers.
- **Market maker agreement:** at least two registered market makers must quote the ETF.
- **Creation/redemption:** authorized participants (APs) can create/redeem shares in exchange for the underlying basket.

## 2.4 Operational Setup

### 2.4.1 Portfolio management

- **Portfolio manager:** responsible for tracking the index, managing cash, and executing trades.
- **Trading desk:** executes creation/redemption orders, manages cash, and handles corporate actions.
- **Risk management:** monitors tracking error, concentration, liquidity, and compliance.

### 2.4.2 NAV calculation

- **NAV:** net asset value = (total assets - liabilities) / shares outstanding.
- **Frequency:** calculated daily, typically at 4:00 PM ET.
- **Price:** market price determined by supply/demand; may deviate from NAV.
- **Premium/discount:** monitor premium/discount to NAV; arbitrageurs keep it small.

### 2.4.3 Creation/redemption

- **Creation:** APs deliver the underlying basket + cash in exchange for ETF shares.
- **Redemption:** APs deliver ETF shares in exchange for the underlying basket + cash.
- **Basket:** the portfolio of securities that represents the index.
- **Cash component:** cash or cash equivalents to cover expenses and dividends.

## 2.5 Distribution and Marketing

### 2.5.1 Platform distribution

- **Broker-dealer platforms:** Fidelity, Schwab, Vanguard, TD Ameritrade, Robinhood.
- **RIA platforms:** Orion, Black Diamond, Addepar.
- **Wirehouses:** Morgan Stanley, Merrill Lynch, UBS.

### 2.5.2 Marketing strategy

- **Index methodology:** publish the index methodology on the website.
- **Performance:** publish NAV, market price, and performance vs. benchmark.
- **Education:** provide educational materials on the index and ETF.
- **Sales support:** provide materials for financial advisors to recommend the ETF.

### 2.5.3 Seeding and launch

- **Seed capital:** $50M initial investment to create shares.
- **Market makers:** sign agreements with at least two market makers.
- **APs:** sign agreements with at least three authorized participants.
- **Launch date:** announce launch date; begin trading on NYSE Arca.

## 2.6 Economics and Fee Structure

### 2.6.1 Revenue model

- **Expense ratio:** 0.15% of AUM annually.
- **Revenue:** $2B AUM × 0.15% = $3M/year.
- **Costs:** portfolio management, administration, marketing, legal, compliance.
- **Break-even:** ~$500M AUM to cover fixed costs.

### 2.6.2 Fee comparison

- **Competitors:** Vanguard Total Stock Market ETF (0.03%), iShares Core S&P 500 ETF (0.03%), Schwab U.S. Broad Market ETF (0.03%).
- **Differentiation:** custom index, active tilts, factor exposure.
- **Pricing:** 0.15% is higher than broad-market ETFs but lower than active ETFs (0.5–1.0%).

### 2.6.3 Profitability

- **Year 1:** $500M AUM → $750k revenue → breakeven.
- **Year 2:** $1B AUM → $1.5M revenue → profitable.
- **Year 3:** $2B AUM → $3M revenue → strong profitability.

## 2.7 Risk Management

### 2.7.1 Tracking risk

- **Tracking error:** monitor daily; target < 0.5% annually.
- **Active share:** monitor active share vs. benchmark.
- **Concentration:** monitor concentration in top holdings.

### 2.7.2 Liquidity risk

- **Creation/redemption:** ensure APs can create/redeem efficiently.
- **Basket liquidity:** ensure underlying securities are liquid.
- **Market liquidity:** ensure ETF shares trade with tight spreads.

### 2.7.3 Operational risk

- **NAV calculation:** ensure NAV is calculated accurately and timely.
- **Corporate actions:** handle splits, dividends, spinoffs correctly.
- **Compliance:** ensure compliance with SEC rules and exchange rules.

## 2.8 Launch Timeline

| Phase | Timeline | Milestones |
|---|---|---|
| Design | Months 1–3 | Index methodology, prospectus, legal structure |
| Regulatory | Months 4–6 | SEC registration, exchange listing, exemptive relief |
| Operational | Months 7–9 | Fund setup, AP agreements, market maker agreements |
| Launch | Month 10 | Seed capital, first trade, press release |
| Scale | Months 11–36 | Grow AUM to $2B, expand distribution |

## 2.9 Lessons Learned

1. **Index methodology is the product** — the index must be well-designed, transparent, and differentiated. A bad index can't be saved by good marketing.
2. **Regulatory is the bottleneck** — SEC registration and exemptive relief take 6–12 months; start early.
3. **Distribution is everything** — an ETF without distribution is just a fund; get on major platforms early.
4. **Fees matter** — in a commoditized market, fees are the main differentiator; 0.15% is competitive but not the lowest.

## 2.10 References

- ETF.com, ETF industry resources.
- SEC, Investment Company Act of 1940 and related regulations.
- NYSE Arca, ETF listing standards.
- ICI (Investment Company Institute), ETF statistics.
- Morningstar, ETF research and analysis.
