---
title: "06. The Volcker Rule and Ring-Fencing: Separating Banking from Risky Activities"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/25_REGULATION_GOVERNANCE/06_volcker_ring_fencing.md
document_type: document
last_reviewed: 2026-11-30
---
# 06. The Volcker Rule and Ring-Fencing: Separating Banking from Risky Activities

## 6.1 Introduction

Two post-crisis reforms aim to ring-fence banks' risky activities from their deposit-taking and payment functions: the **Volcker Rule** (US) prohibits proprietary trading and hedge fund ownership; **ring-fencing** (UK Vickers, EU proposals) structurally separates retail banking from investment banking. Both respond to the same concern: banks that take insured deposits shouldn't engage in risky trading that could require taxpayer bailouts. This chapter develops both frameworks, their mechanics, and their effectiveness.

**Canonical references.. Dodd-Frank §619 (Volcker Rule); UK Financial Services (Banking Reform) Act 2013 (Vickers); EU Liikanen report (2012); "The Volcker Rule" by Skeel; "Ring-fencing" analyses; EBA/BoE implementation guidance.

## 6.2 The Volcker Rule

### 6.2.1 The prohibition

The Volcker Rule (Dodd-Frank §619) prohibits **banking entities** from:

- **Proprietary trading**: trading financial instruments for the bank's own account (not client business).
- **Owning/controlling hedge funds and private equity funds**: banks can't invest in or sponsor hedge funds/PE beyond a de minimis amount (~3% of Tier 1 capital per fund, 3% aggregate).

### 6.2.2 The exemptions

- **Market making**: trading to facilitate client orders — allowed.
- **Underwriting**: trading to facilitate securities issuance — allowed.
- **Hedging**: trading to hedge the bank's own positions — allowed.
- **Government securities**: trading in Treasuries, agency securities — allowed.

The line between market making and proprietary trading is blurry — the "market making exemption" is the main loophole. Regulators require banks to document that trades are for client business.

### 6.2.3 The impact

The Volcker Rule caused:

- **CDO desk closures**: banks shut down proprietary CDO trading — reducing structured finance.
- **Hedge fund divestitures**: banks sold hedge fund stakes (e.g., Goldman Sachs selling its hedge fund business).
- **Market making reduction**: some banks reduced market-making activity — potentially reducing liquidity.
- **Uncertainty**: the market making vs. proprietary line is unclear — banks err on the side of caution.

### 6.2.4 The 2020 amendments

The 2020 Volcker Rule amendments simplified compliance: clarified market making, hedging, and underwriting exemptions; reduced reporting requirements. The rule remains in force but is less burdensome.

## 6.3 Ring-Fencing (UK Vickers)

### 6.3.1 The UK approach

The UK Financial Services (Banking Reform) Act 2013 implemented the **Vickers ring-fence**: UK banks must separate their **retail banking** (deposits, payments, mortgages) from their **investment banking** (trading, M&A, complex derivatives). The ring-fenced retail bank:

- Cannot engage in investment banking activities.
- Cannot pay dividends to the investment bank.
- Must maintain independent capital and governance.
- Cannot be bailed in with the investment bank's liabilities.

### 6.3.2 The mechanics

Banks above a threshold (>$100bn deposits or >$50bn trading assets) must create a ring-fenced entity. The structure:

```
Group
├── Ring-fenced bank (retail: deposits, payments, mortgages)
└── Non-ring-fenced bank (investment: trading, markets, advisory)
```

The two entities share a parent but have separate capital, governance, and operations. Transactions between them are subject to arm's-length rules.

### 6.3.3 The exemptions

Some activities are exempt from ring-fencing:

- **Pension schemes**: can be in either entity.
- **SME lending**: can be in the ring-fenced bank.
- **Sovereign debt**: government bond trading is allowed.

### 6.3.4 The impact

The Vickers ring-fence:

- **Increased costs**: banks must maintain separate operations, IT, and governance — estimated $1–3bn per bank.
- **Reduced flexibility**: the ring-fenced bank can't use group capital or funding as efficiently.
- **Improved safety**: retail depositors are protected from investment banking losses.
- **Partial implementation**: some banks' structures are complex — the ring-fence is not perfectly clean.

## 6.4 EU Ring-Fencing Proposals

### 6.4.1 The Liikanen report (2012)

The EU's High-Level Expert Group (chaired by Erkill Liikanen) proposed **subsidiarization** — requiring EU banks to hold capital and liquidity in each legal entity, preventing capital from flowing to risky subsidiaries. The proposal was less structural than Vickers — it focused on capital allocation rather than activity separation.

### 6.4.2 The BRRD implementation

The EU implemented ring-fencing via the **Bank Recovery and Resolution Directive (BRRD)** — requiring banks to have **resolution plans** (living wills) and **bail-in** powers. The BRRD is more about resolution than structural separation.

### 6.4.3 The current EU approach

The EU has not implemented Vickers-style structural ring-fencing — it relies on resolution planning, bail-in, and capital requirements. The debate continues: some argue structural separation is necessary; others argue it's too costly.

## 6.5 Comparing Volcker and Ring-Fencing

| Feature | Volcker Rule (US) | Vickers (UK) | EU approach |
|---|---|---|---|
| Approach | Activity prohibition | Structural separation | Resolution planning |
| Scope | Proprietary trading, hedge funds | Retail vs. investment banking | All banks |
| Mechanism | Prohibition | Separate legal entity | Bail-in, capital |
| Cost | Moderate | High | Moderate |
| Effectiveness | Partial (market making loophole) | Good (but costly) | Uncertain |

## 6.6 The Debate: Do These Reforms Work?

### 6.6.1 Arguments for

- **Protect depositors**: ring-fencing protects retail depositors from risky activities.
- **Reduce systemic risk**: separating risky activities reduces the chance of bank failure.
- **Level playing field**: all banks face the same rules.

### 6.6.2 Arguments against

- **Cost**: ring-fencing is expensive — reduces bank profitability.
- **Loopholes**: market making exemption allows proprietary trading in disguise.
- **Unintended consequences**: reduced market making → less liquidity; reduced bank lending → less credit.
- **Global coordination**: unilateral rules create competitive disadvantages vs. non-compliant jurisdictions.

### 6.6.3 The evidence

Post-implementation evidence is mixed:

- UK ring-fencing: banks complied but at high cost; retail banking is safer.
- Volcker: proprietary trading declined but market making also declined; the line remains blurry.
- EU: resolution planning is in place but structural separation is limited.

## 6.7 Summary

- **Volcker Rule** prohibits proprietary trading and hedge fund ownership; market making/hedging/underwriting exemptions.
- **Ring-fencing** (UK Vickers) structurally separates retail from investment banking; costly but effective.
- **EU** relies on resolution planning and bail-in rather than structural separation.
- Both reforms aim to protect depositors and reduce systemic risk; effectiveness is debated.
- The market making exemption and global coordination are the key weaknesses.
