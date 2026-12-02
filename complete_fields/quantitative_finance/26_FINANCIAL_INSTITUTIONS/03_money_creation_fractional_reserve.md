---
title: 03. Money Creation and Fractional Reserve Banking
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/26_FINANCIAL_INSTITUTIONS/03_money_creation_fractional_reserve.md
document_type: document
last_reviewed: 2026-11-30
---
# 03. Money Creation and Fractional Reserve Banking

## 3.1 Introduction

Banks create money — not by printing it, but by creating deposits through lending. When a bank makes a loan, it credits the borrower's deposit account; the borrower can then spend that money, creating new purchasing power. This is the **money multiplier** mechanism of fractional reserve banking. This chapter develops the mechanics of money creation, the money multiplier, the debate about whether banks "create" or "intermediate" money, and the implications for monetary policy.

**Canonical references.. "The Bankers' New Clothes" (Admati & Hellwig); "Where Does Money Come From?" (McLeay, Radia & Thomas, Bank of England); "Money Creation in the Modern Economy" (BoE Quarterly Bulletin); Werner on credit creation; "The Mystery of Banking" (Smith).

## 3.2 The Traditional View: Banks as Intermediaries

### 3.2.1 The textbook model

The traditional textbook view:

1. Households deposit money in banks.
2. Banks lend out a fraction (the reserve requirement) of deposits.
3. Borrowers spend the loans, creating deposits elsewhere.
4. The process repeats — the **money multiplier** amplifies the initial deposit.

The money multiplier formula:

$$
m = \frac{1}{rr},
$$

where $rr$ is the reserve requirement. If $rr = 10\%$, the multiplier is 10× — a $1 deposit creates $10 of money.

### 3.2.2 The critique

The traditional view has problems:

- **Reserve requirements are not binding**: most modern banks hold excess reserves — the multiplier doesn't work as described.
- **Loans create deposits, not the other way around**: banks don't wait for deposits to lend — they create deposits by lending.
- **The central bank sets the monetary base**: the central bank's balance sheet determines reserves, not the other way around.

## 3.3 The Modern View: Banks Create Money

### 3.3.1 The Bank of England's view

The Bank of England's 2014 Quarterly Bulletin paper "Money Creation in the Modern Economy" clarified the modern view:

- **Banks create money by making loans**: when a bank makes a loan, it credits the borrower's deposit account — creating new money.
- **Deposits are not "stored" in banks**: deposits are simply IOUs — the bank's liability to the depositor.
- **The central bank creates reserves**: the central bank's balance sheet determines the monetary base; banks create deposits on top.

### 3.3.2 The mechanics

When a bank makes a $1,000 loan:

1. The bank credits the borrower's deposit account with $1,000 — **new money created**.
2. The borrower spends the $1,000 — the recipient's bank credits their account — **more money**.
3. The loan is an asset for the bank; the deposit is a liability.

The bank has created $1,000 of new money out of thin air — backed by the borrower's promise to repay.

### 3.3.3 The role of reserves

Reserves (deposits at the central bank) are needed for:

- **Settlement**: banks settle interbank payments with reserves.
- **Regulatory requirements**: reserve requirements (where they exist).
- **Monetary policy**: the central bank sets the price of reserves (the policy rate).

But reserves do **not** constrain lending — banks can lend first and find reserves later (or borrow them in the interbank market).

## 3.4 The Money Multiplier in Practice

### 3.4.1 Why the multiplier doesn't work

The traditional money multiplier ($1/rr$) doesn't apply because:

- **Reserve requirements are not binding**: banks hold excess reserves.
- **The central bank sets the monetary base**: the central bank's balance sheet determines reserves.
- **Loans create deposits**: the direction of causality is reversed.

### 3.4.2 What actually determines money supply?

The money supply is determined by:

- **Credit demand**: borrowers' willingness to take loans.
- **Bank lending standards**: banks' willingness to lend.
- **Interest rates**: the cost of borrowing.
- **Monetary policy**: the central bank's policy rate affects lending rates.

The central bank influences money creation indirectly — by setting rates and reserve requirements — but doesn't directly control the money supply.

## 3.5 Fractional Reserve and Bank Runs

### 3.5.1 The maturity mismatch

Banks borrow short (deposits, which can be withdrawn anytime) and lend long (loans, mortgages — illiquid). This **maturity mismatch** creates liquidity risk: if depositors withdraw, the bank may not have cash to pay them.

### 3.5.2 The Diamond-Dybvig model

The Diamond-Dybvig model (1983) formalizes bank runs:

- **Early depositors**: withdraw before the bank's assets mature — get paid in full.
- **Late depositors**: wait — if too many withdraw early, the bank fails and late depositors get nothing.

The model shows that bank runs are **self-fulfilling**: if depositors believe others will withdraw, they withdraw too — causing the run. Deposit insurance and lender of last resort break this equilibrium.

### 3.5.3 Deposit insurance and lender of last resort

- **Deposit insurance**: government guarantees deposits up to a limit — removes the incentive to run.
- **Lender of last resort**: central bank provides emergency liquidity — prevents solvent banks from failing due to liquidity.

## 3.6 The Role of the Central Bank

### 3.6.1 The monetary base

The central bank controls the **monetary base** — currency + bank reserves. By buying/selling assets (QE/QT), it changes the monetary base.

### 3.6.2 The transmission mechanism

Monetary policy transmits to the economy via:

- **Interest rates**: policy rate → bank lending rates → borrowing costs.
- **Credit conditions**: QE/QT → asset prices → wealth effect → spending.
- **Expectations**: forward guidance → inflation expectations → wage/price setting.

### 3.6.3 The limits of monetary policy

Monetary policy can't directly control money creation — it influences it via rates and expectations. In a liquidity trap (zero rates), conventional policy loses effectiveness.

## 3.7 Worked Example: Money Creation in Action

**Scenario**: A bank has $100 in reserves and makes a $1,000 loan.

**Process:**

1. Bank credits borrower's account $1,000 — **$1,000 new money created**.
2. Borrower spends $1,000 — recipient's bank credits $1,000 — **more money**.
3. Bank needs $1,000 in reserves for settlement — borrows from another bank or the central bank.

**Result**: the banking system has created $1,000 of new money — backed by the borrower's loan. The central bank's role is to provide the reserves and set the price (interest rate) at which banks borrow them.

## 3.8 The Debate: Do Banks Create or Intermediate Money?

### 3.8.1 The "banks create money" view

Bank of England, Post-Keynesians, and many economists argue banks create money by lending — deposits are a consequence of lending, not a prerequisite.

### 3.8.2 The "banks intermediate" view

Mainstream economists argue banks intermediate existing savings — they collect deposits and lend them out. The money multiplier is a simplification but the direction is: deposits → loans.

### 3.8.3 The resolution

The truth is nuanced:

- **Individual banks** create deposits by lending — they don't wait for deposits.
- **The banking system as a whole** creates money — but constrained by credit demand and capital requirements.
- **The central bank** controls the monetary base — the ultimate constraint on money creation.

## 3.9 Summary

- **Money creation**: banks create money by making loans — crediting deposit accounts.
- **Fractional reserve**: banks hold a fraction of deposits as reserves; lend the rest.
- **Money multiplier**: traditional $1/rr$ doesn't apply — reserve requirements aren't binding.
- **Bank runs**: Diamond-Dybvig model — self-fulfilling runs; deposit insurance and LOLR prevent them.
- **Central bank**: controls monetary base, sets policy rate, influences money creation indirectly.
