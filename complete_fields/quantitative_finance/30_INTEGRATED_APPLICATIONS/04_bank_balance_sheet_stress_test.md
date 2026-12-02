---
title: "04 — Stress-Testing a Bank Balance Sheet: End-to-End Case Study"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/04_bank_balance_sheet_stress_test.md
document_type: document
last_reviewed: 2026-11-30
mandate: "ensure the bank passes the stress test with a comfortable margin; identify vulnerabilities; develop mitigation strategies."
---
# 04 — Stress-Testing a Bank Balance Sheet: End-to-End Case Study

## 4.1 Situation and Mandate

You are the head of stress testing at a mid-size US bank with $50B in assets. The bank must conduct annual stress tests under the **Dodd-Frank Act Stress Test (DFAST)** and the **Comprehensive Capital Analysis and Review (CCAR)**. The Fed's severely adverse scenario is the binding constraint; the bank must maintain a **Tier 1 common equity ratio** above 4.5% under the severely adverse scenario.

**Current position:**
- Tier 1 common equity: $5B (10% of risk-weighted assets).
- Total assets: $50B.
- CET1 ratio: 10%.
- Fed severely adverse scenario: CET1 ratio drops to 6.5% — **above the 4.5% minimum**.

**Mandate:** ensure the bank passes the stress test with a comfortable margin; identify vulnerabilities; develop mitigation strategies.

## 4.2 Stress Test Framework

### 4.2.1 Scenario selection

The Fed's **severely adverse scenario** includes:

- **GDP:** −8.5% peak-to-trough.
- **Unemployment:** rises to 10%.
- **Equity prices:** fall 55%.
- **House prices:** fall 25%.
- **Interest rates:** fall 400 bp.
- **Credit spreads:** widen 500 bp.

### 4.2.2 Risk coverage

The stress test covers:

- **Credit risk:** loans, securities, off-balance-sheet exposures.
- **Market risk:** trading book, AFS securities.
- **Operational risk:** operational losses, litigation.
- **Counterparty risk:** derivatives, repo, securities lending.
- **Liquidity risk:** funding stress, deposit runs.

## 4.3 Credit Risk Modeling

### 4.3.1 Loan portfolio segmentation

Segment the loan portfolio by type and risk:

- **Commercial real estate:** $10B, LTV 65%, cap rate 6%.
- **Commercial & industrial:** $15B, EBITDA leverage 4x, interest coverage 3x.
- **Residential mortgages:** $12B, FICO 720, LTV 70%.
- **Consumer:** $8B, FICO 680, DTI 35%.
- **Credit cards:** $3B, FICO 660, utilization 30%.
- **Other:** $2B.

### 4.3.2 Default and loss models

**Default model:** PD (probability of default) as a function of macro variables:

$$PD = \Phi(\alpha + \beta_1 \cdot GDP + \beta_2 \cdot Unemployment + \beta_3 \cdot House\ Prices + \beta_4 \cdot Credit\ Spreads),$$

where $\Phi$ is the normal CDF. Calibrate using historical default data.

**Loss model:** LGD (loss given default) as a function of collateral and recovery rates:

$$LGD = 1 - \text{recovery\ rate},$$

where recovery rate depends on collateral type, LTV, and economic conditions.

**Worked example:** for commercial real estate, PD under severely adverse scenario:
- GDP −8.5% → PD increases from 2% to 8%.
- House prices −25% → LGD increases from 30% to 50%.
- Expected loss: $10B × 8% × 50% = $400M.

## 4.4 Market Risk Modeling

### 4.4.1 Trading book

The trading book includes:

- **Equities:** $2B, mostly large-cap.
- **Fixed income:** $3B, mostly Treasuries and corporates.
- **Derivatives:** $1B, mostly interest-rate and equity derivatives.
- **FX:** $0.5B.
- **Commodities:** $0.5B.

### 4.4.2 Value-at-Risk (VaR)

Compute VaR under the severely adverse scenario:

- **Equity VaR:** $2B × 55% × 2.33 (99% confidence) = $2.56B.
- **Fixed income VaR:** $3B × 25% × 2.33 = $1.75B.
- **Derivatives VaR:** $1B × 50% × 2.33 = $1.17B.
- **Total market risk VaR:** ~$5B.

### 4.4.3 Stress losses

Market risk losses under severely adverse scenario:

- **Equity losses:** $2B × 55% = $1.1B.
- **Fixed income losses:** $3B × 25% = $0.75B.
- **Derivative losses:** $1B × 50% = $0.5B.
- **Total market risk losses:** ~$2.35B.

## 4.5 Counterparty Risk Modeling

### 4.5.1 Derivatives exposures

The bank has $1B in derivatives with various counterparties. Under the severely adverse scenario:

- **Credit spreads widen:** counterparty credit risk increases.
- **Market moves:** derivatives values change.
- **CVA (credit valuation adjustment):** increases by ~$200M.

### 4.5.2 Repo and securities lending

The bank has $5B in repo and securities lending. Under stress:

- **Haircuts increase:** collateral values fall.
- **Margin calls:** counterparties demand more collateral.
- **Liquidity stress:** difficulty rolling over repo.

## 4.6 Operational Risk Modeling

### 4.6.1 Operational loss events

Model operational losses using historical data and scenario analysis:

- **Fraud:** $50M.
- **Systems failure:** $100M.
- **Legal/litigation:** $200M.
- **Other:** $50M.
- **Total operational losses:** ~$400M.

## 4.7 Stress Test Results

### 4.7.1 Loss projection

Under the severely adverse scenario:

- **Credit losses:** $2B (loans + securities).
- **Market losses:** $2.35B (trading book).
- **Counterparty losses:** $200M (CVA + repo).
- **Operational losses:** $400M.
- **Total losses:** ~$4.95B.

### 4.7.2 Capital impact

- **Pre-tax losses:** $4.95B.
- **Tax benefit:** $1.2B (25% tax rate).
- **After-tax losses:** $3.75B.
- **Capital depletion:** $3.75B.

### 4.7.3 Capital ratios

- **Starting CET1:** $5B (10% of RWA).
- **After losses:** $1.25B (2.5% of RWA).
- **Minimum required:** 4.5% of RWA.
- **Shortfall:** $1B (2% of RWA).

## 4.8 Mitigation Strategies

### 4.8.1 Capital raising

- **Equity issuance:** raise $1B in common equity.
- **Debt issuance:** raise $2B in subordinated debt.
- **Asset sales:** sell $3B in non-core assets.

### 4.8.2 Risk reduction

- **Reduce trading book:** cut trading book by $2B.
- **Reduce credit exposure:** tighten lending standards, sell $5B in loans.
- **Hedge market risk:** increase hedges on trading book.

### 4.8.3 Business adjustments

- **Reduce expenses:** cut costs by $500M/year.
- **Increase revenue:** increase fees, reduce discounting.
- **Retain earnings:** retain all earnings for 2 years.

## 4.9 Governance and Reporting

### 4.9.1 Stress test committee

- **Members:** CFO, CRO, head of stress testing, head of finance.
- **Meetings:** quarterly meetings to review results and strategies.
- **Decisions:** approve stress test results, mitigation strategies, and capital plans.

### 4.9.2 Regulatory reporting

- **DFAST submission:** submit stress test results to the Fed by March 31.
- **CCAR submission:** submit capital plan to the Fed by April 30.
- **Public disclosure:** disclose stress test results in the annual report.

### 4.9.3 Board oversight

- **Board risk committee:** review stress test results and approve strategies.
- **Board audit committee:** review financial reporting and internal controls.
- **Board of directors:** approve capital plan and strategic response.

## 4.10 Implementation Timeline

| Phase | Timeline | Milestones |
|---|---|---|
| Analysis | Months 1–3 | Data collection, model development, scenario analysis |
| Modeling | Months 4–6 | Credit risk models, market risk models, counterparty risk models |
| Testing | Months 7–9 | Run stress tests, analyze results, identify vulnerabilities |
| Mitigation | Months 10–12 | Develop mitigation strategies, implement capital plans |
| Reporting | Month 13 | Submit DFAST/CCAR, disclose results |

## 4.11 Lessons Learned

1. **Stress testing is a process, not a one-time event** — it's an ongoing discipline that requires continuous improvement.
2. **Models are only as good as their assumptions** — challenge assumptions, test sensitivity, and update models regularly.
3. **Capital is expensive** — raising capital is costly; better to manage risk proactively.
4. **Governance matters** — stress testing requires board oversight and senior management commitment.

## 4.12 References

- Federal Reserve, DFAST and CCAR guidance.
- Basel Committee on Banking Supervision, stress testing guidance.
- BCBS 239, Principles for effective risk data aggregation and risk reporting.
- OCC, stress testing guidance.
- FDIC, stress testing guidance.
