---
title: "12. Crisis Management, Stress Testing, Model Risk, and Operational Resilience"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/25_REGULATION_GOVERNANCE/12_crisis_stress_model_risk_operational_resilience.md
document_type: document
last_reviewed: 2026-11-30
---
# 12. Crisis Management, Stress Testing, Model Risk, and Operational Resilience

## 12.1 Introduction

This chapter covers the remaining pillars of financial regulation and governance: crisis management frameworks (how authorities respond to systemic crises), stress testing requirements (CCAR, EBA), model risk regulation (SR 11-7), and operational resilience (the ability to withstand operational disruptions). These frameworks ensure that financial institutions can survive crises, manage risks, and maintain critical functions.

**Canonical references.. Dodd-Frank stress testing (CCAR/DFAST); EBA stress tests; SR 11-7 (Fed model risk); BCBS operational resilience principles; "Stress Testing" by Tarashev; "Operational Resilience" by Deloitte/PwC.

## 12.1 Crisis Management Frameworks

### 12.1.1 The crisis management toolkit

When a systemic crisis hits, authorities have a toolkit:

- **Emergency liquidity**: central bank lending (discount window, standing repo).
- **Fiscal support**: government guarantees, recapitalization, asset purchases.
- **Resolution**: bail-in, bridge banks, asset separation (Chapter 07).
- **Macroprudential easing**: release CCyB, lower LTV/DTI limits, QE.
- **International coordination**: FSB, IMF, swap lines between central banks.

### 12.1.2 The 2008 playbook

The 2008 crisis established the modern playbook:

1. **Liquidity provision**: Fed lent to banks, bought commercial paper, guaranteed money market funds.
2. **Fiscal support**: TARP recapitalized banks, guaranteed AIG, bought toxic assets.
3. **Monetary easing**: rates cut to zero, QE launched.
4. **Resolution**: Lehman failed (disorderly), others rescued (bailout).
5. **Regulatory reform**: Dodd-Frank, Basel III.

### 12.1.3 The COVID-19 playbook

The 2020 COVID crisis used a similar but faster playbook:

- **Liquidity**: Fed facilities reopened, corporate bond purchases.
- **Fiscal**: massive stimulus (CARES Act).
- **Monetary**: rates cut, QE expanded.
- **No major bank failures**: the system was more resilient post-2008.

## 12.2 Stress Testing

### 12.2.1 The purpose

Stress testing evaluates how banks would perform under adverse scenarios — severe recessions, market crashes, interest rate spikes. It's a forward-looking risk assessment, not a historical simulation.

### 12.2.2 The US framework: CCAR and DFAST

- **DFAST** (Dodd-Frank Act Stress Test): annual stress test for all large banks — assesses capital adequacy under adverse scenarios.
- **CCAR** (Comprehensive Capital Analysis and Review): for the largest banks — combines stress test results with capital planning and dividend approval.

Banks must submit capital plans; the Fed reviews and can reject dividends/buybacks if the bank wouldn't remain well-capitalized under stress.

### 12.2.3 The EU framework: EBA stress tests

The European Banking Authority conducts **EU-wide stress tests** — biennial exercises covering all significant banks. Results inform supervisory decisions and market confidence.

### 12.2.4 The scenarios

Stress test scenarios include:

- **Baseline**: moderate growth.
- **Adverse**: recession, market decline, rate changes.
- **Severely adverse**: deep recession, market crash, rate spike.

Scenarios are designed by regulators — banks must project losses, revenues, and capital under each.

### 12.2.5 The impact

Stress tests have become a key supervisory tool — banks' capital plans are constrained by stress test results. They also provide transparency — results are published, affecting market confidence.

## 12.3 Model Risk Regulation: SR 11-7

### 12.3.1 The Fed's model risk guidance

SR 11-7 (Federal Reserve Supervision and Regulation Letter 11-7) establishes model risk management standards for US banks. It requires:

- **Model inventory**: all models must be inventoried and classified by risk.
- **Validation**: independent validation of models — conceptual soundness, ongoing monitoring, outcomes analysis.
- **Governance**: model risk management framework — policies, procedures, roles.
- **Use restrictions**: models must be used within their validated scope.

### 12.3.2 The three lines of defense

- **First line**: business units use models.
- **Second line**: model validation team validates models.
- **Third line**: internal audit provides independent assurance.

### 12.3.3 Model risk in practice

Model risk is pervasive — every model (credit scoring, VaR, prepayment, XVA) has risk. SR 11-7 requires banks to manage this risk explicitly — a major compliance burden.

## 12.4 Operational Resilience

### 12.4.1 The concept

Operational resilience = the ability to **withstand, adapt to, and recover from** operational disruptions — cyber attacks, IT failures, natural disasters, pandemics. It's the ability to maintain critical functions under stress.

### 12.4.2 The regulatory framework

- **UK**: FCA/PRA operational resilience rules — banks must identify important business services, set impact tolerances, and test resilience.
- **EU**: DORA (Digital Operational Resilience Act, 2025) — comprehensive operational resilience framework for financial entities.
- **US**: FFIEC guidelines, SEC cyber rules, Fed guidance.

### 12.4.3 The key requirements

- **Impact tolerance**: maximum tolerable disruption to important business services.
- **Mapping**: understand dependencies (people, processes, technology, third parties).
- **Testing**: scenario testing, penetration testing, disaster recovery testing.
- **Third-party risk**: manage risks from cloud providers, outsourcing.
- **Incident reporting**: report major incidents to regulators.

### 12.4.4 The cyber dimension

Cyber risk is the dominant operational risk — banks are prime targets. Operational resilience includes:

- **Cybersecurity**: prevent, detect, respond to cyber attacks.
- **Third-party risk**: cloud providers, payment processors.
- **Ransomware**: recovery from ransomware attacks.
- **Data protection**: GDPR/privacy compliance.

## 12.5 Worked Example: A Bank's Stress Test

**Scenario**: severely adverse — GDP −6%, unemployment 10%, house prices −25%, equity markets −40%.

**Bank's projections:**

- **Credit losses**: $8bn (vs. $2bn baseline) — mortgages, CRE, consumer.
- **Trading losses**: $3bn — market risk, counterparty risk.
- **Net interest income**: −$1bn — lower rates.
- **Total losses**: $12bn.

**Capital check**: starting CET1 12% → after losses 8.5% — above the 4.5% minimum but below the 10.5% with buffers. The Fed may restrict dividends until capital is rebuilt.

## 12.6 Summary

- **Crisis management** = liquidity provision, fiscal support, resolution, macroprudential easing — the 2008/COVID playbooks.
- **Stress testing** = CCAR/DFAST (US), EBA (EU) — forward-looking capital assessment under adverse scenarios.
- **SR 11-7** = Fed model risk guidance: inventory, validation, governance, three lines of defense.
- **Operational resilience** = withstand operational disruptions: cyber, IT failures, third-party risk; DORA (EU), FCA/PRA (UK).
- These frameworks ensure banks can survive crises, manage risks, and maintain critical functions.
