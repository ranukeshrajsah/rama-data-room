---
title: "09 — Merger Arbitrage Analysis: End-to-End Case Study"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/09_merger_arbitrage.md
document_type: document
last_reviewed: 2026-11-30
---
# 09 — Merger Arbitrage Analysis: End-to-End Case Study

## 9.1 Situation and Mandate

A hedge fund is evaluating a **merger arbitrage** opportunity: Company A (target) has agreed to be acquired by Company B (acquirer) in a stock-for-stock deal. The deal is expected to close in 6 months, subject to regulatory approval and shareholder votes. The fund must decide whether to take a position.

**Deal terms:**
- Exchange ratio: 1.5 shares of B for each share of A.
- Deal value: $30B.
- Expected close: 6 months.
- Break fee: $1B (3.3% of deal value).

**Current prices:**
- A: $50/share.
- B: $40/share.
- Deal-implied price for A: 1.5 × $40 = $60/share.
- Spread: $60 - $50 = $10/share (20% premium).

## 9.2 Merger Arbitrage Mechanics

### 9.2.1 The arbitrage

The merger arb strategy:

1. **Long target (A):** buy A shares at $50.
2. **Short acquirer (B):** short B shares at $40.
3. **Hedge ratio:** for each share of A, short 1.5 shares of B (to match the exchange ratio).
4. **Hold until deal closes:** receive 1.5 shares of B for each share of A.
5. **Cover short:** use received B shares to cover the short.
6. **Profit:** the spread minus transaction costs, financing costs, and deal risk.

**Worked example:**
- Buy 1,000 shares of A at $50 = $50,000.
- Short 1,500 shares of B at $40 = $60,000.
- Net investment: $50,000 - $60,000 = -$10,000 (short position).
- At close: receive 1,500 shares of B, cover short.
- Profit: 1,500 × ($40 - $40) + 1,000 × ($60 - $50) = $10,000.
- Return: $10,000 / $50,000 = 20% over 6 months.

### 9.2.2 Risk factors

- **Deal risk:** deal may not close (regulatory, shareholder, financing).
- **Spread risk:** spread may widen or narrow before close.
- **Market risk:** A and B may move independently.
- **Financing risk:** cost of carry on the short position.
- **Tax risk:** tax treatment of gains and losses.

## 9.3 Deal Analysis

### 9.3.1 Probability of closing

Estimate the probability of deal completion:

- **Regulatory approval:** 80% (based on similar deals).
- **Shareholder approval:** 90% (based on premium and institutional support).
- **Financing:** 95% (acquirer has committed financing).
- **Other conditions:** 95% (no material adverse change).
- **Overall probability:** 0.8 × 0.9 × 0.95 × 0.95 = ~65%.

### 9.3.2 Expected return

- **If deal closes:** 20% return over 6 months.
- **If deal breaks:** A falls to $45 (pre-deal price), B rises to $42 (market relief).
- **Loss if deal breaks:** buy A at $50, sell at $45 = -$5/share; short B at $40, cover at $42 = -$2/share × 1.5 = -$3/share. Total loss: -$8/share on $50 investment = -16%.

**Expected return:**
- 65% × 20% + 35% × (-16%) = 13% - 5.6% = 7.4% over 6 months.
- Annualized: ~15%.

### 9.3.3 Risk-adjusted return

- **Volatility:** ~15% (deal risk + market risk).
- **Sharpe ratio:** 15% / 15% = 1.0.
- **Maximum drawdown:** ~16% (if deal breaks).

## 9.4 Position Sizing

### 9.4.1 Kelly criterion

- **Win probability:** 65%.
- **Win/loss ratio:** 20% / 16% = 1.25.
- **Kelly fraction:** $f^* = p - q/b = 0.65 - 0.35/1.25 = 0.65 - 0.28 = 0.37$.

**Position size:** 37% of bankroll — aggressive but within risk tolerance.

### 9.4.2 Risk limits

- **Max position:** 5% of portfolio.
- **Max loss:** 2% of portfolio.
- **Max leverage:** 2:1.

## 9.5 Execution

### 9.5.1 Entry

- **Timing:** enter when spread is wide (>15%).
- **Execution:** use limit orders, TWAP, or VWAP to minimize market impact.
- **Hedging:** short B shares to match exchange ratio.

### 9.5.2 Monitoring

- **Deal progress:** monitor regulatory filings, shareholder votes, financing.
- **Market moves:** monitor A and B prices; adjust hedge if needed.
- **Spread:** monitor spread; exit if spread narrows significantly.

### 9.5.3 Exit

- **Deal closes:** receive B shares, cover short, realize profit.
- **Deal breaks:** sell A, cover short, realize loss.
- **Early exit:** if spread narrows or risk changes, exit early.

## 9.6 Economics and P&L

### 9.6.1 Gross return

- **Spread capture:** $10/share × 1,000 shares = $10,000.
- **Financing cost:** $60,000 short × 5% annual × 0.5 year = $1,500.
- **Transaction costs:** $50,000 × 0.1% + $60,000 × 0.1% = $110.
- **Net profit:** $10,000 - $1,500 - $110 = $8,390.
- **Net return:** $8,390 / $50,000 = 16.8% over 6 months.

### 9.6.2 Portfolio impact

- **Position size:** 5% of portfolio ($250M).
- **Expected profit:** $250M × 16.8% = $42M.
- **Risk:** $250M × 16% = $40M maximum loss.

## 9.7 Risk Management

### 9.7.1 Deal risk

- **Monitor deal progress:** regulatory filings, shareholder votes, financing.
- **Scenario analysis:** analyze impact of deal breaking.
- **Hedge:** consider options to hedge deal risk.

### 9.7.2 Market risk

- **Hedge ratio:** maintain hedge ratio to match exchange ratio.
- **Rebalancing:** rebalance hedge if A or B moves significantly.
- **Stop-loss:** set stop-loss if spread narrows or deal risk increases.

### 9.7.3 Liquidity risk

- **Position size:** ensure position is liquid enough to exit.
- **Market impact:** monitor market impact of trades.
- **Contingency:** have contingency plan for early exit.

## 9.8 Lessons Learned

1. **Deal analysis is critical** — thoroughly analyze deal terms, probability of closing, and risks.
2. **Hedge ratio matters** — maintain the correct hedge ratio to minimize market risk.
3. **Timing is important** — enter when spread is wide; exit when deal closes or spread narrows.
4. **Risk management is essential** — manage deal risk, market risk, and liquidity risk.

## 9.9 References

- Baker, M. (1996), "Regulatory Approval and Merger Arbitrage," *Journal of Financial Economics*.
- Mitchell, M. L. and Pulvino, T. (2001), "Characteristics of Risk and Return in Risk Arbitrage," *Journal of Finance*.
- Karolyi, G. A. (2006), "Mergers and Acquisitions and the Value of the Firm," *Handbook of Corporate Finance*.
- Hedge fund industry resources on merger arbitrage.
