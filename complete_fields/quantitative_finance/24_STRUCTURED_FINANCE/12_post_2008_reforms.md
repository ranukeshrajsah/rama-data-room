---
title: "12. Post-2008 Reforms: Risk Retention, Volcker, and the Securitization Reset"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/24_STRUCTURED_FINANCE/12_post_2008_reforms.md
document_type: document
last_reviewed: 2026-11-30
---
# 12. Post-2008 Reforms: Risk Retention, Volcker, and the Securitization Reset

## 12.1 Introduction

The 2008 crisis exposed fundamental flaws in securitization: originate-to-distribute removed skin-in-the-game, ratings were gamed, and correlation risk was hidden. Post-crisis reforms — Dodd-Frank in the US, CRR/CRD in Europe, Basel III globally — sought to realign incentives and reduce systemic risk. This chapter develops the key reforms: risk retention ("skin in the game"), the Volcker Rule, the Basel III securitization framework, and the broader reset of the securitization market.

**Canonical references.. Dodd-Frank Act (2010); BCBS *Revisions to the Basel securitisation framework* (2014, 2016); "The Monster That Ate Wall Street"; FCIC report; "Confidence Game"; European CRR securitization framework; SEC risk retention rules.

## 12.2 The Core Problems the Reforms Addressed

### 12.2.1 Originate-to-distribute

Banks originated loans with the intent to sell them — they didn't bear the credit risk, so underwriting was lax. The "originate-to-distribute" model severed the link between lending standards and loan performance.

### 12.2.2 Ratings arbitrage

Banks and investors relied on ratings that were often wrong — the issuer-pays model and the complexity of structured products made ratings unreliable.

### 12.2.3 Hidden leverage and correlation

Securitization created leverage and concentrated correlation risk — CDO-squared and synthetic CDOs hid the true risk.

### 12.2.4 Opacity

Investors didn't know what was in the pools — loan-level data was incomplete, and the structures were too complex to analyze.

## 12.3 Risk Retention ("Skin in the Game")

### 12.3.1 The US risk retention rule (Dodd-Frank §941)

The US risk retention rule requires originators of asset-backed securities to retain **5% of the credit risk** — either:

- **Vertical slice**: 5% of each tranche.
- **Horizontal slice**: a first-loss piece equal to 5% of the pool.
- **L-shaped**: a combination.

The retained risk must be held for the life of the securities — the originator can't hedge or sell it. The rule applies to most ABS issuers, with exemptions for certain assets (QM mortgages, some auto, etc.).

### 12.3.2 The EU risk retention rule (CRR Art. 6)

The EU requires a **5% net economic interest** retention — similar to the US rule but with different mechanics. The originator must retain a vertical slice or horizontal first-loss piece.

### 12.3.3 The intent and the effect

Risk retention aims to align incentives — originators bear losses if loans perform poorly. In practice:

- Some originators retain the risk but hedge it indirectly.
- The rule may have reduced securitization volumes (the retained risk is capital-intensive).
- Private-label RMBS issuance remains low partly due to risk retention costs.

## 12.4 The Volcker Rule

### 12.4.1 The prohibition

The Volcker Rule (Dodd-Frank §619) prohibits banks from:

- **Proprietary trading**: trading for the bank's own account (not client business).
- **Owning/controlling hedge funds and private equity funds**: banks can't invest in or sponsor hedge funds/PE beyond a small de minimis amount.

### 12.4.2 The impact on securitization

The Volcker Rule affected:

- **CDO desks**: banks' CDO trading desks were shut down or spun off — reducing the market for structured products.
- **Hedge fund investments**: banks couldn't invest in hedge funds that held structured products — reducing demand.
- **Market making exemption**: banks can engage in market making for clients, but the line between market making and proprietary trading is blurry — the rule created uncertainty.

### 12.4.3 The effect

The Volcker Rule contributed to the decline in structured finance — banks exited the business, and the market became more institutional-investor-driven.

## 12.5 The Basel III Securitization Framework

### 12.5.1 The SEC-IRBA and SEC-SA

Basel III reformed securitization capital with two approaches:

- **SEC-IRBA** (Internal Ratings-Based Approach): for banks with approved models — risk weight based on the underlying pool's capital requirement.
- **SEC-SA** (Standardized Approach): for banks without models — risk weight based on the pool's average risk weight and attachment/detachment points.

### 12.5.2 The risk weight formula

The SEC-SA formula:

$$
K_{\text{SA}} = \frac{EAD \times K_A \times W}{1 - K_A} \times \text{tranche adjustment},
$$

where $K_A$ is the pool's capital charge, $W$ is a supervisory parameter (depends on asset class), and the tranche adjustment reflects attachment/detachment. Senior tranches get low risk weights; equity tranches get high.

### 12.5.3 The leverage ratio and other requirements

- **Leverage ratio**: securitization exposures count toward the leverage ratio — a backstop for banks using internal models.
- **Large exposures**: securitization exposures count toward single-counterparty limits.
- **Risk retention**: Basel III doesn't mandate risk retention but recognizes it for capital relief.

### 12.5.4 The effect

The Basel III securitization framework made securitization more capital-intensive — banks must hold more capital against securitized exposures, reducing the arbitrage incentive.

## 12.6 Other Reforms

### 12.6.1 Risk-weighted assets and the leverage ratio

Basel III increased overall capital requirements and added the leverage ratio — reducing banks' ability to lever up securitization positions.

### 12.6.2 The clearing mandate

Dodd-Frank and EMIR mandated central clearing for standardized OTC derivatives — reducing bilateral counterparty risk but increasing margin costs.

### 12.6.3 The rating agency reforms

Dodd-Frank created the Office of Credit Ratings, required agencies to disclose methodologies, and imposed liability for negligent ratings — attempting to fix the issuer-pays conflict.

### 12.6.4 Transparency and disclosure

Post-crisis rules require more disclosure: loan-level data for RMBS, transaction-level data for CLOs, and prospectus details for all securitizations. This improved transparency but increased compliance costs.

## 12.7 The Securitization Market Reset

### 12.7.1 What survived

- **Agency RMBS**: Fannie/Freddie/Ginnie dominate — government-guaranteed, high quality.
- **CMBS**: commercial real estate securitization recovered — conservative underwriting.
- **CLOs**: leveraged loan CLOs thrived — active management, actual loans, good performance.
- **Covered bonds**: European covered bonds grew — dual recourse, conservative.
- **Auto ABS**: stable — prime borrowers, short maturities.

### 12.7.2 What died

- **Private-label subprime RMBS**: collapsed ~95% — never recovered.
- **CDO-squared**: gone — correlation of correlations was too dangerous.
- **Synthetic CDOs of subprime**: gone — the crisis vector.
- **CDOs of CDO tranches**: gone — too opaque, too risky.

### 12.7.3 The new landscape

The securitization market is smaller, safer, and more institutional. Private-label RMBS is a niche; CLOs and covered bonds dominate; the originate-to-distribute model has been replaced by more conservative structures.

## 12.8 Summary

- **Risk retention** (5% skin-in-the-game) aligns originator incentives; reduces securitization volume.
- **Volcker Rule** prohibits proprietary trading and hedge fund ownership; shrank bank structured finance.
- **Basel III securitization framework** (SEC-IRBA/SEC-SA) increased capital for securitized exposures.
- **Rating agency reforms** (OCR, disclosure, liability) attempted to fix issuer-pays conflict.
- **Market reset**: agency RMBS, CMBS, CLOs, covered bonds survived; private-label subprime and CDO-squared died.
