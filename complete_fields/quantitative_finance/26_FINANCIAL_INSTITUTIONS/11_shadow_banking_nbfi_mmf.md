---
title: "11. Shadow Banking, Non-Bank Financial Intermediation, and Money Market Funds"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/26_FINANCIAL_INSTITUTIONS/11_shadow_banking_nbfi_mmf.md
document_type: document
last_reviewed: 2026-11-30
---
# 11. Shadow Banking, Non-Bank Financial Intermediation, and Money Market Funds

## 11.1 Introduction

Shadow banking — non-bank financial intermediation (NBFI) — is credit intermediation outside the regulated banking system. It includes money market funds, hedge funds, securitization, repo markets, and other non-bank lenders. NBFI has grown to rival traditional banking in size, but with less regulation and more run risk. This chapter develops the NBFI landscape, money market funds (the most systemically important NBFI), the run dynamics, and the regulatory response.

**Canonical references.. "Shadow Banking" by Gorton & Metrick; FSB NBFI monitoring; "Runs on Money Market Funds" by Schmidt, Timmermann & Wermers; "The New Shadow Banking" literature; SEC MMF reform.

## 11.1 Non-Bank Financial Intermediation (NBFI)

### 11.1.1 The definition

NBFI = credit intermediation by non-bank entities — institutions that borrow short and lend long (or invest) without a banking license. The FSB categorizes NBFI into:

- **Collective investment vehicles**: mutual funds, ETFs, hedge funds, money market funds.
- **Securitization**: mortgage-backed securities, CLOs, ABS.
- **Repo markets**: collateralized short-term funding.
- **Hedge funds**: levered investment vehicles.
- **Finance companies**: non-bank lenders (auto finance, consumer finance).
- **Broker-dealers**: securities firms.

### 11.1.2 The size

NBFI manages ~$200tn+ globally — comparable to or larger than traditional banking (~$150tn). The growth has been dramatic — NBFI now intermediates a large share of global credit.

### 11.1.3 The advantages

- **Efficiency**: less regulation → lower costs.
- **Specialization**: NBFIs specialize in specific credit types.
- **Innovation**: NBFIs pioneer new products and models.
- **Competition**: NBFIs compete with banks — lower costs for borrowers.

### 11.1.4 The risks

- **Run risk**: NBFIs can face runs — less deposit insurance, less LOLR.
- **Leverage**: NBFIs use leverage — amplifying losses.
- **Opacity**: less transparency — harder for regulators to monitor.
- **Contagion**: NBFI stress can transmit to the regulated system.

## 11.2 Money Market Funds (MMFs)

### 11.2.1 The structure

MMFs are mutual funds that invest in short-term, high-quality instruments — providing near-cash returns with daily liquidity:

- **Government MMFs**: invest in Treasury bills, repos — safest.
- **Prime MMFs**: invest in commercial paper, CDs, repos — higher yield, more risk.
- **Tax-exempt MMFs**: invest in municipal securities.

MMFs aim to maintain a **stable NAV** — typically $1.00 per share — making them a cash alternative.

### 11.2.2 The economics

MMFs earn:

- **Management fee**: ~0.1–0.3% of AUM.
- **Spread**: the difference between asset yields and the $1 NAV.

MMFs are huge — ~$5tn globally — and systemically important.

### 11.2.3 The run risk

MMFs face **run risk**:

- **First-mover advantage**: early redeemors get $1/share; late redeemors may get less if NAV falls below $1.
- **Gates and fees**: in stress, MMFs can impose redemption gates or liquidity fees.
- **Fire sales**: forced asset sales to meet redemptions — transmitting stress.

The 2008 crisis saw a **run on prime MMFs** — investors fled to government MMFs. The 2020 COVID crisis saw another MMF stress — the Fed had to intervene.

## 11.3 The MMF Reform

### 11.3.1 US reforms (2014, 2023)

Post-2008 and post-2020 reforms:

- **Floating NAV**: prime MMFs must use floating NAV — no fixed $1/share (government MMFs can keep $1).
- **Liquidity fees and gates**: MMFs can impose fees/gates in stress.
- **Enhanced liquidity requirements**: higher daily/weekly liquid asset requirements.
- **Stress testing**: MMFs must stress test.

### 11.3.2 EU reforms (MMFR)

The EU Money Market Fund Regulation (2017):

- **VNAV funds**: variable NAV funds for riskier assets.
- **CNAV funds**: constant NAV for government MMFs.
- **Liquidity requirements**: daily and weekly liquid assets.
- **Stress testing**: required.

## 11.4 The Repo Market

### 11.4.1 The structure

Repo (repurchase agreement) is collateralized short-term lending:

- **Cash borrower** (e.g., a bank) posts securities as collateral.
- **Cash lender** (e.g., a MMF) provides cash.
- **Repo rate**: the interest rate — typically near the policy rate.
- **Term**: overnight to several months.

### 11.4.2 The size

The global repo market is ~$10tn+ — a critical source of short-term funding for banks and dealers.

### 11.4.3 The risks

- **Fire sales**: if a repo counterparty fails, collateral may be sold at a loss.
- **Margin calls**: collateral value changes → margin calls → liquidity stress.
- **Concentration**: repo is concentrated among a few large players.
- **Opacity**: repo is largely bilateral and opaque — regulators have limited visibility.

## 11.5 The FSB NBFI Framework

### 11.5.1 The monitoring framework

The FSB monitors NBFI risks through:

- **NBFI monitoring framework**: collects data on NBFI activities.
- **Vulnerabilities assessment**: identifies systemic risks.
- **Policy recommendations**: recommends policies to address NBFI risks.

### 11.5.2 The key vulnerabilities

- **Leverage**: NBFIs use leverage — amplifying losses.
- **Maturity mismatch**: borrow short, lend long — run risk.
- **Liquidity transformation**: illiquid assets funded by liquid liabilities.
- **Interconnectedness**: NBFIs are connected to banks and markets — contagion risk.

### 11.5.3 The policy responses

- **MMF reform**: liquidity requirements, floating NAV.
- **Securitization rules**: risk retention, capital requirements.
- **Repo regulation**: margin requirements, transparency.
- **NBFI monitoring**: enhanced data collection and supervision.

## 11.6 Worked Example: A MMF Run

**Scenario**: A prime MMF holds commercial paper from a bank that defaults. The MMF's NAV falls below $1. Investors panic — redeem $50bn in a day.

**Consequences:**

- MMF imposes redemption gate — limits withdrawals.
- MMF sells assets at fire-sale prices — losses crystallize.
- Commercial paper market freezes — issuers can't roll over debt.
- Fed intervenes — provides liquidity, guarantees MMF assets.

This is the MMF run dynamic — similar to a bank run but in the shadow banking system.

## 11.7 Summary

- **NBFI** = non-bank credit intermediation; ~$200tn, rivaling traditional banking.
- **Risks**: run risk, leverage, opacity, contagion — less regulated than banks.
- **MMFs** = money market funds; ~$5tn; run risk; reform (floating NAV, liquidity fees).
- **Repo** = collateralized short-term funding; ~$10tn; fire sale and margin call risks.
- **FSB framework** = monitors NBFI risks; policy recommendations for MMF, repo, securitization.
- NBFI is a growing systemic risk — the "shadow banking" challenge for regulators.
