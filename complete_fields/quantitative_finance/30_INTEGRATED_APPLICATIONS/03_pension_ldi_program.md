---
title: "03 — Running a Pension Liability-Driven Investment (LDI) Program"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/03_pension_ldi_program.md
document_type: document
last_reviewed: 2026-11-30
current_liability: "£6B at 1.5% real yields and 3% inflation."
---
# 03 — Running a Pension Liability-Driven Investment (LDI) Program

## 3.1 Situation and Mandate

A UK defined-benefit pension scheme with £5B in assets and £6B in liabilities (deficit £1B) wants to implement a **liability-driven investment (LDI)** program. The scheme's liabilities are mostly index-linked gilts and swaps; assets are 40% equities, 30% bonds, 20% property, 10% alternatives. The sponsor wants to reduce the deficit over 10 years while managing risk.

**Objectives:**
1. **Hedge interest-rate risk:** match the duration of assets to liabilities.
2. **Hedge inflation risk:** match inflation-linked liabilities with index-linked assets.
3. **Reduce equity risk:** lower equity exposure as funding improves.
4. **Improve liquidity:** maintain enough liquidity for benefit payments and collateral calls.

## 3.2 Liability Analysis

### 3.2.1 Cash flow projection

Project benefit payments over 30 years:

- **Retirees:** £300M/year, declining slowly.
- **Deferred members:** £100M/year in 5–10 years, growing.
- **Active members:** £50M/year in 10–20 years.

Total projected outflows: £6B nominal, but the **present value** depends on discount rates.

### 3.2.2 Discount rate and liability value

The liability value is the present value of future benefit payments, discounted at a **gilt yield curve + inflation assumptions**:

$$L = \sum_{t=1}^{T} \frac{CF_t}{(1 + r_t)^t} \times (1 + \pi_t)^t,$$

where $CF_t$ is the cash flow, $r_t$ is the gilt yield, and $\pi_t$ is the inflation assumption.

**Current liability:** £6B at 1.5% real yields and 3% inflation.

### 3.2.3 Sensitivity analysis

- **Interest-rate sensitivity:** a 1% fall in yields increases liabilities by ~£600M (10% of liabilities).
- **Inflation sensitivity:** a 1% rise in inflation increases liabilities by ~£400M (7% of liabilities).
- **Longevity risk:** a 1-year increase in life expectancy increases liabilities by ~£200M (3% of liabilities).

## 3.3 LDI Strategy

### 3.3.1 Interest-rate hedging

**Goal:** match the duration of assets to liabilities.

- **Current duration:** assets ~8 years, liabilities ~15 years → **duration gap** ~7 years.
- **Target:** reduce duration gap to ~2 years.
- **Tools:** gilts, index-linked gilts, interest-rate swaps, gilt repo.

**Implementation:**
1. **Buy gilts:** increase gilt holdings to £2B (from £500M).
2. **Enter swaps:** receive fixed, pay floating on £1B notional, 10-year maturity.
3. **Use repo:** finance gilt purchases with repo to maintain liquidity.

**Worked example:** buy £1B of 10-year gilts at 1.5% yield; enter a swap to receive fixed 1.5% and pay floating on £1B notional. This hedges interest-rate risk on £1B of liabilities.

### 3.3.2 Inflation hedging

**Goal:** match inflation-linked liabilities with index-linked assets.

- **Inflation-linked liabilities:** ~£3B (50% of liabilities).
- **Current index-linked assets:** ~£500M.
- **Target:** increase index-linked assets to £2.5B.

**Tools:** index-linked gilts, inflation swaps, linkers.

**Implementation:**
1. **Buy index-linked gilts:** increase holdings to £1.5B.
2. **Enter inflation swaps:** receive inflation, pay fixed on £1B notional.
3. **Use linkers:** invest in inflation-linked corporate bonds.

### 3.3.3 Equity risk reduction

**Goal:** reduce equity exposure as funding improves.

- **Current equity exposure:** 40% (£2B).
- **Target:** reduce to 20% (£1B) over 5 years.
- **Trigger:** reduce equity when funding ratio > 90%.

**Implementation:**
1. **Sell equities:** reduce equity holdings by £200M/year.
2. **Buy bonds:** invest proceeds in gilts and linkers.
3. **Rebalance:** maintain target allocation.

## 3.4 Liquidity Management

### 3.4.1 Benefit payments

- **Annual outflow:** ~£300M/year.
- **Liquidity buffer:** maintain £500M in liquid assets (gilts, cash, repo).
- **Repo facility:** £1B repo facility with banks for emergency liquidity.

### 3.4.2 Collateral calls

- **Swap collateral:** post collateral when swap values move against the scheme.
- **Margin calls:** maintain sufficient liquidity for margin calls.
- **Stress testing:** test liquidity under adverse scenarios (rate rises, credit spreads widen).

### 3.4.3 Rebalancing

- **Frequency:** quarterly rebalancing.
- **Thresholds:** rebalance when allocation deviates > 5% from target.
- **Costs:** transaction costs, market impact, taxes.

## 3.5 Risk Management

### 3.5.1 Interest-rate risk

- **DV01:** measure sensitivity to interest rates.
- **Duration gap:** measure mismatch between asset and liability duration.
- **Key rate duration:** measure sensitivity to different parts of the yield curve.

### 3.5.2 Inflation risk

- **Inflation sensitivity:** measure sensitivity to inflation changes.
- **Linker exposure:** measure exposure to index-linked assets.
- **Inflation swaps:** measure exposure to inflation swaps.

### 3.5.3 Credit risk

- **Credit exposure:** measure exposure to corporate bonds, swaps, repos.
- **Counterparty risk:** measure exposure to swap counterparties.
- **Stress testing:** test credit risk under adverse scenarios.

### 3.5.4 Liquidity risk

- **Liquidity coverage:** measure ability to meet benefit payments and collateral calls.
- **Repo capacity:** measure ability to raise liquidity via repo.
- **Stress testing:** test liquidity under adverse scenarios.

## 3.6 Governance and Oversight

### 3.6.1 Investment committee

- **Members:** trustee representatives, sponsor representatives, investment consultants.
- **Meetings:** quarterly meetings to review performance, risk, and strategy.
- **Decisions:** approve investment strategy, risk limits, and rebalancing.

### 3.6.2 Risk committee

- **Members:** risk manager, investment manager, external consultant.
- **Meetings:** monthly meetings to review risk metrics and stress tests.
- **Decisions:** approve risk limits, hedging strategy, and contingency plans.

### 3.6.3 Reporting

- **Monthly:** report to trustees on performance, risk, and strategy.
- **Quarterly:** report to sponsor on funding status and LDI progress.
- **Annually:** report to regulator on compliance and governance.

## 3.7 Economics and Performance

### 3.7.1 Expected return

- **Current return:** ~5% (equities 8%, bonds 3%, property 5%, alternatives 6%).
- **LDI return:** ~3% (gilts 1.5%, linkers 2%, swaps 3%, equities 8%).
- **Liability return:** ~4% (gilts 1.5%, inflation 3%, longevity 1%).
- **Surplus return:** ~1% (LDI return - liability return).

### 3.7.2 Risk reduction

- **Interest-rate risk:** reduce from £600M to £200M per 1% rate change.
- **Inflation risk:** reduce from £400M to £150M per 1% inflation change.
- **Equity risk:** reduce from £2B to £1B equity exposure.

### 3.7.3 Funding improvement

- **Current funding ratio:** 83% (£5B assets / £6B liabilities).
- **Target funding ratio:** 95% over 10 years.
- **Expected improvement:** ~1% per year from surplus return and de-risking.

## 3.8 Implementation Timeline

| Phase | Timeline | Milestones |
|---|---|---|
| Analysis | Months 1–3 | Liability analysis, sensitivity analysis, strategy design |
| Implementation | Months 4–9 | Buy gilts, enter swaps, reduce equities |
| Monitoring | Months 10–12 | Monitor risk, rebalance, report |
| Optimization | Year 2+ | Optimize hedging, reduce costs, improve funding |

## 3.9 Lessons Learned

1. **LDI is not just about hedging** — it's about managing the entire liability profile: interest rates, inflation, longevity, and liquidity.
2. **Liquidity is critical** — collateral calls can be large and sudden; maintain sufficient liquidity.
3. **Governance matters** — LDI is a long-term strategy; good governance ensures it stays on track.
4. **Costs matter** — swaps, repo, and transaction costs can erode returns; negotiate good terms.

## 3.10 References

- Pensions Institute, LDI guidance.
- UK Pensions Regulator, LDI guidance.
- Bank of England, LDI and collateral guidance.
- ICAEW, LDI accounting guidance.
- Pensions & Investments, LDI industry resources.
