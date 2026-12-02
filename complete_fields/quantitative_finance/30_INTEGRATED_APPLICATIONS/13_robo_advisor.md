---
title: "13 — Building a Robo-Advisor: End-to-End Case Study"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/13_robo_advisor.md
document_type: document
last_reviewed: 2026-11-30
business_model: "charge an annual management fee (0.25%) on AUM; provide automated portfolio management, rebalancing, and tax-loss harvesting."
---
# 13 — Building a Robo-Advisor: End-to-End Case Study

## 13.1 Situation and Mandate

A fintech startup wants to launch a **robo-advisor** — an automated investment platform that provides portfolio management to retail investors. The platform will use algorithms to construct and manage portfolios based on client risk tolerance, goals, and time horizon. Target: 100,000 clients within 3 years, $5B AUM, management fee 0.25%.

**Business model:** charge an annual management fee (0.25%) on AUM; provide automated portfolio management, rebalancing, and tax-loss harvesting.

## 13.2 Product Design

### 13.2.1 Client onboarding

- **Risk assessment:** questionnaire to determine risk tolerance (conservative, moderate, aggressive).
- **Goal setting:** retirement, savings, education, or general investing.
- **Time horizon:** short-term (<5 years), medium-term (5–15 years), long-term (>15 years).
- **Account types:** taxable, IRA, 401(k), Roth IRA.

### 13.2.2 Portfolio construction

- **Asset allocation:** based on risk tolerance and time horizon.
- **Asset classes:** US equities, international equities, US bonds, international bonds, TIPS, REITs, commodities.
- **Implementation:** ETFs and index funds (low-cost, diversified).

**Example allocation (moderate risk, 10-year horizon):**
- US equities: 40%
- International equities: 20%
- US bonds: 25%
- International bonds: 10%
- TIPS: 3%
- REITs: 2%

### 13.2.3 Rebalancing

- **Frequency:** quarterly or when allocation deviates >5% from target.
- **Method:** sell overweight assets, buy underweight assets.
- **Tax efficiency:** use tax-loss harvesting to offset gains.






## 13.3 Technology Platform

### 13.3.1 Architecture

- **Frontend:** web and mobile apps for client onboarding, account management, and reporting.
- **Backend:** portfolio management engine, trading engine, risk engine, reporting engine.
- **Data:** market data feeds, client data, performance data.
- **Infrastructure:** cloud computing (AWS, Azure, GCP), databases, APIs.

### 13.3.2 Portfolio management engine

- **Optimization:** mean-variance optimization, risk parity, HRP.
- **Constraints:** minimum investment, maximum position size, liquidity constraints.
- **Rebalancing:** automatic rebalancing based on rules.
- **Tax optimization:** tax-loss harvesting, asset location.

### 13.3.3 Trading engine

- **Order management:** execute trades, manage orders, handle rejections.
- **Best execution:** route orders to best venues, minimize market impact.
- **Settlement:** handle settlement, corporate actions, dividends.
- **Reconciliation:** reconcile positions, cash, and transactions.

### 13.3.4 Risk engine

- **Risk metrics:** VaR, expected shortfall, maximum drawdown, beta.
- **Stress testing:** test portfolios under stress scenarios.
- **Compliance:** ensure compliance with regulations and client agreements.
- **Monitoring:** monitor portfolio risk, drift, and performance.

## 13.4 Regulatory Compliance

### 13.4.1 SEC registration

- **Investment adviser registration:** register as investment adviser with the SEC.
- **Form ADV:** file Form ADV with the SEC.
- **Disclosure:** provide Form ADV Part 2A (brochure) and Part 2B (brochure supplement).

### 13.4.2 Fiduciary duty

- **Duty of care:** act in the best interest of clients.
- **Duty of loyalty:** avoid conflicts of interest.
- **Disclosure:** disclose conflicts of interest and fees.

### 13.4.3 State regulations

- **Blue sky laws:** comply with state securities laws.
- **Notice filings:** file notice with state securities regulators.
- **Client agreements:** provide client agreements, privacy policies.

## 13.5 Economics and Unit Economics

### 13.5.1 Revenue model

- **Management fee:** 0.25% of AUM annually.
- **Advisory fee:** 0.25% of AUM annually (waived for first $10k).
- **Transaction fees:** none (commission-free).

### 13.5.2 Cost structure

- **Technology:** $5M/year.
- **Compliance:** $2M/year.
- **Marketing:** $3M/year.
- **Personnel:** $10M/year.
- **Total costs:** $20M/year.

### 13.5.3 Break-even

- **Break-even AUM:** $20M / 0.25% = $8B.
- **Target AUM:** $5B — **below break-even**.
- **Need to reduce costs or increase fees** to achieve profitability.

### 13.5.4 Unit economics

- **Average account size:** $50k.
- **Number of accounts:** 100,000.
- **Total AUM:** $5B.
- **Revenue:** $5B × 0.25% = $12.5M.
- **Cost per account:** $20M / 100,000 = $200.
- **Revenue per account:** $12.5M / 100,000 = $125.
- **Loss per account:** $75 — **unsustainable**.

## 13.6 Implementation

### 13.6.1 Development phases

| Phase | Timeline | Milestones |
|---|---|---|
| Design | Months 1–3 | Product design, technology stack, regulatory plan |
| Legal | Months 4–6 | SEC registration, state registrations, client agreements |
| Technology | Months 7–12 | Platform development, testing, security |
| Pilot | Months 13–15 | Pilot with 1,000 clients, gather feedback |
| Launch | Month 16 | Public launch, marketing, customer acquisition |
| Scale | Months 17–36 | Scale to 100,000 clients, $5B AUM |

### 13.6.2 Team

- **Engineering:** 10–15 engineers for platform development.
- **Investment:** 3–5 investment professionals for portfolio management.
- **Compliance:** 2–3 compliance professionals for regulatory compliance.
- **Marketing:** 3–5 marketing professionals for customer acquisition.
- **Operations:** 5–10 operations professionals for client service.

## 13.7 Risk Management

### 13.7.1 Investment risk

- **Market risk:** portfolios are exposed to market risk.
- **Model risk:** models may be inaccurate or fail.
- **Operational risk:** errors in trading, rebalancing, or reporting.

### 13.7.2 Operational risk

- **Technology risk:** system outages, data breaches, cyber attacks.
- **Compliance risk:** regulatory violations, client complaints.
- **Reputational risk:** negative press, client dissatisfaction.

### 13.7.3 Business risk

- **Competition:** competition from other robo-advisors and traditional advisers.
- **Regulatory risk:** regulatory changes, enforcement actions.
- **Market risk:** market downturns, client withdrawals.

## 13.8 Lessons Learned

1. **Unit economics are critical** — the business model must be profitable; low fees require scale.
2. **Regulatory is complex** — robo-advisors face significant regulatory requirements.
3. **Technology is the moat** — invest in technology to differentiate and scale.
4. **Client experience matters** — provide excellent client experience to retain clients.

## 13.9 References

- SEC, robo-advisor guidance and regulations.
- FINRA, robo-advisor supervision and compliance.
- Industry reports on robo-advisor market and business models.
- Academic research on robo-advisors and automated investing.
