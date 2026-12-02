---
title: "17 — Central Bank Digital Currency (CBDC) and Fintech-Driven Monetary Transmission"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/17_cbdc_fintech_macro.md
document_type: document
last_reviewed: 2026-11-30
---
# 17 — Central Bank Digital Currency (CBDC) and Fintech-Driven Monetary Transmission

## 17.1 What Is a CBDC?

A **central bank digital currency (CBDC)** is a digital liability of the central bank — a digital form of central bank money available to households and businesses. Unlike commercial bank deposits, CBDC is a direct claim on the central bank, like physical cash but programmable and instantaneously transferable.

Two architectures dominate:

- **Retail CBDC (general purpose):** accessible to the public — like a digital dollar or digital euro.
- **Wholesale CBDC:** restricted to financial institutions — for interbank settlement.

## 17.2 Design Choices

### 17.2.1 Account-based vs. token-based

- **Account-based:** balances held in accounts at the central bank or intermediaries; identity-linked; programmable limits possible.
- **Token-based:** bearer instruments like cash; privacy-preserving but harder to control.

Most designs are **hybrid**: intermediated accounts with central bank ledger, two-tier distribution through commercial banks.

### 17.2.2 Remuneration

- **Interest-bearing:** CBDC pays interest — competes with bank deposits; risks disintermediation.
- **Non-interest-bearing:** like cash — avoids competition with deposits; may limit adoption.
- **Tiered:** small balances earn interest, large balances don't — balances adoption vs. bank stability.

### 17.2.3 Holding limits

Caps on CBDC holdings (e.g., €3,000 in some designs) prevent flight from bank deposits during stress. Limits preserve the **two-tier banking system**.

## 17.3 Motives for Issuing CBDC

1. **Payment efficiency:** instant, low-cost, 24/7 settlement.
2. **Financial inclusion:** access for unbanked populations.
3. **Monetary sovereignty:** counter private digital currencies (stablecoins, crypto).
4. **Programmability:** smart contracts, conditional transfers, targeted stimulus ("helicopter money" with expiry).
5. **Resilience:** backup to commercial payment systems.
6. **Data:** better visibility into economic activity.

## 17.4 Risks

### 17.4.1 Disintermediation

If households move deposits to CBDC, banks lose funding → lending contracts → credit crunch. Mitigants: holding limits, non-interest-bearing design, two-tier architecture.

### 17.4.2 Privacy and surveillance

CBDC gives the state visibility into all transactions — a privacy concern. Designs range from fully transparent (account-based) to privacy-preserving (zero-knowledge proofs, offline tokens).

### 17.4.3 Cybersecurity

A nationwide digital currency is a high-value target — quantum computing, hacking, and operational failures are systemic risks.

### 17.4.4 Monetary policy transmission

CBDC could **strengthen** transmission (direct policy tool, faster pass-through) or **weaken** it (disintermediation reduces bank lending channel).

## 17.5 Global Status

| Jurisdiction | Status | Type |
|---|---|---|
| China (e-CNY) | Live since 2020 | Retail, account-based, intermediated |
| EU (digital euro) | Preparation phase | Retail, two-tier, holding limits |
| US | Research only | Undecided |
| UK | Consultation | Retail, likely intermediated |
| Japan | Pilot | Wholesale + retail experiments |
| Bahamas (Sand Dollar) | Live | Retail |
| Nigeria (eNaira) | Live | Retail, low adoption |

China's e-CNY is the most advanced: ~260M wallets, used in retail payments, integrated with Alipay/WeChat Pay.

## 17.6 Implications for Quant Finance

1. **Payments disruption:** CBDC could disintermediate payment processors (Visa, Mastercard, PayPal).
2. **Banking disruption:** deposit flight risk affects bank valuations and credit.
3. **Monetary policy:** programmable money enables targeted stimulus and negative rates without cash.
4. **Stablecoin competition:** well-designed CBDCs could displace private stablecoins — regulatory tailwind for central banks.
5. **Data advantage:** real-time transaction data improves nowcasting (file 14).

## 17.7 Worked Example: CBDC and Deposit Flight

**Scenario:** eurozone launches digital euro with €3,000 holding limit and 1% interest.

**Model:** banks lose deposits up to the limit per household. Eurozone households hold ~€10T in deposits. If 20% of eligible deposits migrate:

- Migration: 20% × min(deposits, €3,000 cap) — roughly €300B.
- Bank funding cost rises ~50 bp as they replace stable deposits with wholesale funding.
- Lending rates rise ~25 bp → credit growth slows ~1%.

**Mitigation:** holding limits + non-interest-bearing tiered design keep migration < €100B — manageable.

## 17.8 References

- BIS (2020), "Central Bank Digital Currencies: Foundational Principles and Core Features."
- ECB (2023), "Digital Euro: Progress Report."
- Auer, R. et al. (2020), "CBDCs: Drivers, Approaches, and Technologies," *BIS Quarterly Review*.
- Carapella, F. and Flemming, J. (2020), "Central Bank Digital Currency: A Literature Review," *FEDS Notes*.
- IMF (2023), "How Might a Digital Euro Work?"
