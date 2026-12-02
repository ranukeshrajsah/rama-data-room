---
title: "04. Deposit Insurance and Bank Runs: The Safety Net"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/26_FINANCIAL_INSTITUTIONS/04_deposit_insurance_bank_runs.md
document_type: document
last_reviewed: 2026-11-30
---
# 04. Deposit Insurance and Bank Runs: The Safety Net

## 4.1 Introduction

Deposit insurance and lender-of-last-resort facilities are the two pillars of the banking safety net — they prevent bank runs and protect depositors from losses. Deposit insurance guarantees deposits up to a limit; the lender of last resort provides emergency liquidity to solvent banks. Together they break the Diamond-Dybvig bank-run equilibrium and have been central to financial stability since the Great Depression. This chapter develops the deposit insurance framework, the bank run dynamics, the lender of last resort, and the moral hazard trade-offs.

**Canonical references.. Diamond & Dybvig (1983); "It's Time to End Too-Big-to-Fail" (Volcker); FDIC history; "Lender of Last Resort" by Bagehot; "Deposit Insurance" by Demirgüç-Kunt & Kane; Laeven & Valencia on systemic banking crises.

## 4.1 Deposit Insurance

### 4.1.1 The US system: FDIC

The Federal Deposit Insurance Corporation (FDIC) insures deposits up to **$250,000 per depositor, per bank, per account type**. Coverage includes:

- Checking and savings accounts.
- Money market deposit accounts.
- Certificates of deposit (CDs).
- IRA accounts.

Not covered: stocks, bonds, mutual funds, annuities, safe deposit boxes.

### 4.1.2 The EU system

The EU Deposit Guarantee Scheme (DGSD) requires member states to insure deposits up to **€100,000 per depositor, per bank**. Each country has its own scheme (e.g., Germany's Einlagensicherung, France's Fonds de Garantie des Dépôts).

### 4.1.3 Funding the insurance fund

Deposit insurance is funded by:

- **Risk-based premiums**: banks pay premiums proportional to their risk — riskier banks pay more.
- **Assessments**: levies on insured banks.
- **Government backing**: implicit or explicit government guarantee (US: full faith and credit; EU: varies).

### 4.1.4 The payout process

If a bank fails:

1. **Payout**: insured depositors get their money back — usually within days.
2. **Uninsured depositors**: may lose money — they bear the risk.
3. **Resolution**: the failed bank is resolved — assets sold, liabilities settled.
4. **Insurance fund**: covers insured deposits; recovers from the failed bank's assets.

## 4.2 The Bank Run Problem

### 4.2.1 The Diamond-Dybvig model

The Diamond-Dybvig model (1983) formalizes bank runs:

- **Setup**: a bank takes deposits, invests in long-term assets (loans), holds some liquid reserves.
- **Early depositors**: withdraw before assets mature — get paid in full from reserves.
- **Late depositors**: wait — if too many withdraw early, reserves run out and the bank fails.

The model shows that **bank runs are self-fulfilling**: if depositors believe others will withdraw, they withdraw too — causing the run. There are two equilibria: no run (all depositors wait) and run (all depositors withdraw).

### 4.2.2 Real-world bank runs

- **Great Depression**: thousands of bank runs — ~9,000 banks failed 1930–1933.
- **Savings and loan crisis**: 1980s–1990s — S&L failures.
- **2008**: Northern Rock (UK), Washington Mutual (US) — high-profile runs.
- **2023**: Silicon Valley Bank, Signature Bank, First Republic — the fastest bank runs in history.

### 4.2.3 Modern bank runs

Modern runs are faster — digital banking allows instant withdrawals. The 2023 SVB collapse saw $40bn withdrawn in a single day — a speed unprecedented in banking history.

## 4.3 The Lender of Last Resort

### 4.3.1 Bagehot's principle

Walter Bagehot's *Lombard Street* (1873) established the lender of last resort principle: **lend freely at a penalty rate against good collateral**. The central bank should provide emergency liquidity to solvent banks facing liquidity stress — preventing solvent banks from failing due to temporary liquidity problems.

### 4.3.2 The discount window

Central banks provide emergency lending through the **discount window** (Fed), **standing repo facility** (ECB), or similar mechanisms. Banks borrow against collateral at a penalty rate.

### 4.3.3 LOLR vs. deposit insurance

- **Deposit insurance**: protects depositors — removes the incentive to run.
- **LOLR**: protects banks — provides liquidity to prevent failure.

Both are needed: deposit insurance prevents runs; LOLR prevents solvent banks from failing due to liquidity.

## 4.4 Moral Hazard

### 4.4.1 The moral hazard problem

Deposit insurance and LOLR create **moral hazard**: banks may take more risk because depositors and taxpayers bear the cost of failure.

- **Deposit insurance**: banks may take more risk — depositors don't care if the bank fails.
- **LOLR**: banks may rely on emergency lending — taking more liquidity risk.
- **Too big to fail**: large banks may take more risk — they expect a bailout.

### 4.4.2 Mitigating moral hazard

- **Risk-based premiums**: charge riskier banks more — aligns incentives.
- **Supervision**: regulators monitor bank risk-taking.
- **Resolution**: credible resolution regimes reduce bailout expectations.
- **Capital requirements**: require banks to hold capital against risk — skin in the game.

### 4.4.3 The too-big-to-fail problem

Large banks may be **too big to fail** — their failure would be systemic, so they expect a bailout. This creates moral hazard: they take more risk than they would if they faced failure. Post-crisis reforms (Dodd-Frank, ring-fencing, resolution regimes) aim to reduce TBTF.

## 4.5 The Safety Net's Evolution

### 4.5.1 Pre-1933: no deposit insurance

Before the FDIC (1933), there was no deposit insurance — bank runs were common, and thousands of banks failed during the Great Depression.

### 4.5.2 1933–2008: deposit insurance + LOLR

The FDIC and the Fed's LOLR role stabilized the system — bank runs became rare. But moral hazard grew — banks took more risk.

### 4.5.3 Post-2008: expanded safety net

Post-crisis:

- **Higher deposit insurance limits**: $250k (from $100k).
- **Resolution regimes**: bail-in, living wills, TLAC.
- **Macroprudential tools**: CCyB, LTV/DTI limits.
- **Stress testing**: CCAR, EBA.

### 4.5.4 The 2023 banking stress

The 2023 SVB/Signature/First Republic failures tested the safety net:

- **Deposit insurance**: covered insured deposits; uninsured depositors at SVB lost money (later partially protected by a systemic risk exception).
- **LOLR**: Fed provided emergency liquidity.
- **Resolution**: banks were resolved over a weekend — orderly but fast.
- **Moral hazard**: the failures showed that uninsured depositors still bear risk — but also that the safety net works for insured deposits.

## 4.6 International Variations

| Country | Deposit insurance limit | Funding | Coverage |
|---|---|---|---|
| US | $250k | Risk-based premiums + govt backing | Insured deposits |
| EU | €100k | National schemes | Insured deposits |
| UK | £85k | FSCS (industry-funded) | Insured deposits |
| Switzerland | CHF 100k | esisuisse | Insured deposits |
| Japan | ¥10mm | DICJ | Insured deposits |

## 4.7 Worked Example: A Bank Run

**Scenario**: A bank has $1bn deposits, $900mm in loans (illiquid), $100mm in reserves. Rumors spread that the bank is insolvent.

**Run dynamics:**

- Day 1: $100mm withdrawn — reserves exhausted.
- Day 2: $200mm withdrawn — bank borrows from LOLR.
- Day 3: $500mm withdrawn — LOLR insufficient; bank fails.

**With deposit insurance:** insured depositors don't run — they know they're protected. The run is prevented. Uninsured depositors may still run — but they're a smaller group.

## 4.8 Summary

- **Deposit insurance** = government guarantee of deposits up to a limit; funded by risk-based premiums.
- **Bank runs** = self-fulfilling withdrawals; Diamond-Dybvig model explains the dynamics.
- **LOLR** = central bank emergency lending to solvent banks; Bagehot's principle.
- **Moral hazard** = safety net encourages risk-taking; mitigated by risk-based premiums, supervision, resolution.
- **Too big to fail** = large banks expect bailouts; post-crisis reforms aim to reduce this.
- The safety net has evolved — higher limits, resolution regimes, macroprudential tools — but remains essential.
