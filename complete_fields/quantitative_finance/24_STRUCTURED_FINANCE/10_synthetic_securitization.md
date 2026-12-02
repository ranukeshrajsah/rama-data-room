---
title: "10. Synthetic Securitization: CDS-Based Structures and Balance-Sheet Relief"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/24_STRUCTURED_FINANCE/10_synthetic_securitization.md
document_type: document
last_reviewed: 2026-11-30
---
# 10. Synthetic Securitization: CDS-Based Structures and Balance-Sheet Relief

## 10.1 Introduction

Synthetic securitization transfers the credit risk of a loan or bond portfolio using credit derivatives — typically credit default swaps (CDS) — without selling the underlying assets. The assets remain on the originator's balance sheet; only the credit risk is transferred to investors. Synthetic securitization is used for balance-sheet relief, regulatory capital arbitrage, hedging, and creating tranched exposure to credit portfolios. It was also a major crisis vector — synthetic CDOs of subprime tranches concentrated correlation risk. This chapter develops the mechanics, the structures, the uses, and the risks.

**Canonical references.. "Synthetic Securitization" literature; BCBS securitization framework; O'Kane on synthetic CDOs; "The Monster That Ate Wall Street"; Gorton on securitization; credit derivatives literature (Hull, O'Kane, Schonbucher).

## 10.2 How Synthetic Securitization Works

### 10.2.1 The basic mechanics

In a synthetic securitization:

1. The **originator** retains the loan/bond portfolio on its balance sheet.
2. The originator (or an SPV) **sells credit protection** on the portfolio via CDS — transferring the credit risk to investors.
3. Investors receive a **premium** (the CDS spread) for bearing the credit risk.
4. If a loan defaults, the protection seller (investor) pays the loss; the originator is made whole.
5. The originator retains the **interest income** and the **prepayment/market risk** — only the credit risk is transferred.

### 10.2.2 Cash vs. synthetic comparison

| Feature | Cash securitization | Synthetic securitization |
|---|---|---|
| Assets | Sold to SPV | Retained on balance sheet |
| Credit risk | Transferred | Transferred via CDS |
| Interest income | Goes to investors | Stays with originator |
| Prepayment risk | Transferred | Retained |
| Market risk | Transferred | Retained |
| Funding | Assets fund the deal | No funding needed |
| Legal | True sale required | No true sale needed |

### 10.2.3 The tranched synthetic CDO

The synthetic structure can be **tranched** like a cash CDO: the credit risk is sliced into equity, mezzanine, and senior tranches, each protected by CDS at different attachment/detachment points. Investors in senior tranches get a lower premium for bearing less risk; equity investors get a higher premium for first-loss risk.

## 10.3 Uses of Synthetic Securitization

### 10.3.1 Balance-sheet relief and capital arbitrage

Banks use synthetic securitization to **reduce regulatory capital**: by transferring credit risk via CDS, the bank reduces the risk weight on the retained portfolio. This was a major driver pre-2008 — banks could securitize loans synthetically, get capital relief, and keep the interest income.

### 10.3.2 Hedging

Banks use synthetic securitization to **hedge specific credit exposures**: buy CDS protection on a loan or portfolio to reduce concentration risk or hedge a specific name.

### 10.3.3 Funding and liquidity

Synthetic structures can provide **funding** — the premium received from protection buyers can fund the portfolio, though this is less common.

### 10.3.4 Creating tranched exposure

Investors can gain **tranched exposure** to a credit portfolio via synthetic CDOs — e.g., a fund buys the equity tranche of a synthetic CDO on investment-grade loans, earning a high yield for first-loss risk.

## 10.4 Synthetic CDO Structures

### 10.4.1 Funded vs. unfunded synthetic CDOs

- **Funded synthetic CDO**: the SPV issues notes to investors; proceeds are used to buy collateral (typically government bonds) that fund the CDS payments. Investors' money is at risk.
- **Unfunded synthetic CDO**: no notes issued; investors post collateral or provide a letter of credit to cover potential CDS payments. More capital-efficient but less common.

### 10.4.2 The cash flow mechanics

In a funded synthetic CDO on a loan portfolio:

1. SPV issues senior/mezzanine/equity notes.
2. Proceeds buy collateral (e.g., Treasury bonds) — the "collateral pool."
3. The originator's loan portfolio is the "reference portfolio" — credit protection is sold on it via CDS.
4. CDS premiums flow to noteholders (senior gets most, equity gets residual).
5. If a reference loan defaults, the SPV sells collateral to pay the CDS settlement — noteholders take the loss per the tranche structure.

### 10.4.3 The correlation problem

Synthetic CDOs are entirely dependent on the **correlation model** — the tranche pricing uses the Gaussian copula (Chapter 04) to model joint defaults. This is why synthetic CDOs were so dangerous in 2008: the correlation assumption was wrong, and the tranching amplified the error.

## 10.5 Synthetic Securitization in the Crisis

### 10.5.1 The synthetic CDO boom

2003–2007 saw explosive growth in synthetic CDOs — primarily **CDO-squared** (CDOs of CDO tranches) and synthetic CDOs of subprime RMBS tranches. Banks used them for capital relief; investors sought yield.

### 10.5.2 Why synthetic CDOs failed

- **Correlation**: the Gaussian copula assumed ~20–30% correlation; actual subprime correlation went to ~1 in the crisis.
- **CDO-squared**: correlation of correlations — a CDO of CDO tranches had correlation risk the model couldn't handle.
- **Opacity**: the reference portfolios were complex and opaque — investors didn't know what they owned.
- **Leverage**: the tranching created leveraged exposure to the tail.

### 10.5.3 The aftermath

Synthetic CDO issuance collapsed ~95% post-2008. The market has partially recovered for investment-grade and loan portfolios, but synthetic CDO-squared is gone.

## 10.6 Modern Synthetic Securitization

### 10.6.1 Regulatory treatment

Post-crisis rules (Basel III securitization framework) treat synthetic securitizations similarly to cash — capital relief is limited, risk retention applies, and the correlation model must be robust.

### 10.6.2 Current uses

- **Balance-sheet relief**: still used by banks for capital management, but with stricter rules.
- **Hedging**: CDS protection on specific exposures.
- **Tranched products**: synthetic CLOs and index tranches (CDX/iTraxx tranches) remain active.

### 10.6.3 Index tranches

CDX and iTraxx index tranches are synthetic securitizations on index portfolios — the most liquid synthetic products. They are used for hedging and relative value trading.

## 10.7 Synthetic vs. Cash: When to Use Which

| Use case | Preferred |
|---|---|
| Balance-sheet relief | Synthetic (if capital rules allow) |
| Funding | Cash (assets fund the deal) |
| Hedging specific exposure | Synthetic (CDS) |
| Tranched exposure for investors | Either (cash for transparency, synthetic for leverage) |
| Regulatory capital | Cash (cleaner true sale) |
| Portfolio doesn't exist yet | Synthetic (reference portfolio) |

## 10.8 Risks of Synthetic Securitization

### 10.8.1 Model risk

The correlation model is the critical input — a wrong correlation assumption misprices tranches and creates hidden risk.

### 10.8.2 Counterparty risk

The CDS protection seller faces counterparty risk — if the originator defaults, the protection may not pay. Mitigated by collateral and netting.

### 10.8.3 Basis risk

The reference portfolio may not match the actual portfolio — the CDS settles on the reference, not the actual loans. Basis risk arises if they diverge.

### 10.8.4 Legal risk

Synthetic securitization doesn't require true sale — but the CDS documentation must be robust. Disputes over credit events can arise.

## 10.9 Summary

- **Synthetic securitization** transfers credit risk via CDS without selling assets; assets stay on balance sheet.
- **Uses**: capital relief, hedging, tranched exposure, funding.
- **Structures**: funded/unfunded; tranched like cash CDOs.
- **Crisis vector**: synthetic CDOs of subprime tranches concentrated correlation risk → collapse.
- **Modern use**: index tranches, loan portfolio synthetics, hedging — with stricter regulation.
- **Key risk**: correlation model + counterparty + basis risk.
