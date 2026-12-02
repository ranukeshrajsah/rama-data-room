---
title: "Securitized Products: ABS, MBS, CLOs, CDOs, and Covered Bonds"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_INSTRUMENTS/11_SECURITIZED_PRODUCTS.md
document_type: document
last_reviewed: 2026-11-30
---
# Securitized Products: ABS, MBS, CLOs, CDOs, and Covered Bonds

## 1. Overview

Securitized products are securities backed by a pool of assets (loans, mortgages, receivables, etc.) that have been pooled together and sold to investors. They are the foundation of structured finance and were central to the 2008 financial crisis. This file covers asset-backed securities (ABS), mortgage-backed securities (MBS), collateralized loan obligations (CLOs), collateralized debt obligations (CDOs), and covered bonds. Pricing references the credit-risk framework of 08_CREDIT_RISK and the no-arbitrage bounds of 01_NO_ARBITRAGE.md.

## 2. Asset-Backed Securities (ABS)

### 2.1 Structure

ABS are securities backed by a pool of non-mortgage assets, such as auto loans, credit card receivables, student loans, and equipment leases. The issuer pools the assets and issues securities that represent a share of the payments.

- **Pool:** the pool of assets that backs the ABS.
- **Tranches:** the ABS is divided into tranches with different priorities; senior tranches are paid first, junior tranches are paid last.
- **Credit enhancement:** the ABS is enhanced by overcollateralization, subordination, and reserves.

### 2.2 Pricing

ABS are priced based on the expected cash flows from the pool. The price is the present value of the expected cash flows, discounted at the appropriate rate.

$$P = \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t},$$

where $CF_t$ is the expected cash flow at time $t$ and $r$ is the discount rate.

### 2.3 Uses

- **Funding:** banks and other financial institutions use ABS to fund their loan portfolios.
- **Risk transfer:** ABS allow banks to transfer credit risk to investors.
- **Diversification:** ABS provide investors with exposure to a diversified pool of assets.

## 3. Mortgage-Backed Securities (MBS)

### 3.1 Structure

MBS are securities backed by a pool of mortgages. The issuer (typically a government-sponsored enterprise like Fannie Mae or Freddie Mac, or a private issuer) pools mortgages and issues securities that represent a share of the mortgage payments.

- **Pass-through MBS:** the issuer passes through the mortgage payments to investors; investors receive principal and interest payments.
- **Collateralized mortgage obligations (CMOs):** MBS are structured into tranches with different priorities; senior tranches are paid first, junior tranches are paid last.
- **Agency vs. non-agency MBS:** agency MBS are backed by government-sponsored enterprises; non-agency MBS are backed by private issuers.

### 3.2 Pricing

MBS are priced based on the expected cash flows from the pool. The price is the present value of the expected cash flows, discounted at the appropriate rate.

$$P = \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t},$$

where $CF_t$ is the expected cash flow at time $t$ and $r$ is the discount rate.

### 3.3 Uses

- **Funding:** banks and other financial institutions use MBS to fund their mortgage portfolios.
- **Risk transfer:** MBS allow banks to transfer credit risk to investors.
- **Diversification:** MBS provide investors with exposure to a diversified pool of mortgages.

## 4. Collateralized Loan Obligations (CLOs)

### 4.1 Structure

CLOs are securities backed by a pool of corporate loans. The issuer pools the loans and issues tranches with different priorities; senior tranches are paid first, junior tranches are paid last.

- **Senior tranches:** the most senior tranches are paid first; they are typically rated AAA.
- **Mezzanine tranches:** the mezzanine tranches are paid after the senior tranches; they are typically rated AA to B.
- **Equity tranches:** the equity tranches are paid last; they are typically unrated and have the highest risk.

### 4.2 Pricing

CLOs are priced based on the expected cash flows from the pool. The price is the present value of the expected cash flows, discounted at the appropriate rate.

$$P = \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t},$$

where $CF_t$ is the expected cash flow at time $t$ and $r$ is the discount rate.

### 4.3 Uses

- **Funding:** banks and other financial institutions use CLOs to fund their loan portfolios.
- **Risk transfer:** CLOs allow banks to transfer credit risk to investors.
- **Diversification:** CLOs provide investors with exposure to a diversified pool of corporate loans.

## 5. Collateralized Debt Obligations (CDOs)

### 5.1 Structure

CDOs are securities backed by a pool of debt instruments (bonds, loans, ABS, MBS, etc.). The issuer pools the instruments and issues tranches with different priorities; senior tranches are paid first, junior tranches are paid last.

- **Senior tranches:** the most senior tranches are paid first; they are typically rated AAA.
- **Mezzanine tranches:** the mezzanine tranches are paid after the senior tranches; they are typically rated AA to B.
- **Equity tranches:** the equity tranches are paid last; they are typically unrated and have the highest risk.

### 5.2 Pricing

CDOs are priced based on the expected cash flows from the pool. The price is the present value of the expected cash flows, discounted at the appropriate rate.

$$P = \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t},$$

where $CF_t$ is the expected cash flow at time $t$ and $r$ is the discount rate.

### 5.3 Uses

- **Funding:** banks and other financial institutions use CDOs to fund their loan portfolios.
- **Risk transfer:** CDOs allow banks to transfer credit risk to investors.
- **Diversification:** CDOs provide investors with exposure to a diversified pool of debt instruments.

## 6. Covered Bonds

### 6.1 Structure

Covered bonds are bonds backed by a pool of assets (typically mortgages or public-sector loans) that are held in a separate legal entity (the "cover pool"). The issuer remains liable for the bond, but the cover pool provides additional protection to investors.

- **Dual recourse:** investors have a claim on both the issuer and the cover pool; if the issuer defaults, investors can claim the cover pool assets.
- **Overcollateralization:** the cover pool is typically larger than the bond issuance, providing a buffer against losses.
- **Segregation:** the cover pool is legally segregated from the issuer's other assets, protecting it from the issuer's creditors.

### 6.2 Pricing

Covered bonds are priced as a combination of a straight bond and a call option on the cover pool. The price is the present value of the expected cash flows, discounted at the appropriate rate.

$$P = \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t},$$

where $CF_t$ is the expected cash flow at time $t$ and $r$ is the discount rate.

### 6.3 Uses

- **Funding:** banks use covered bonds to fund mortgage lending and public-sector lending.
- **Investor protection:** covered bonds are considered safer than unsecured bonds because of the dual recourse and overcollateralization.
- **Regulatory treatment:** covered bonds receive preferential regulatory treatment under Basel III and other regulations.

## 7. The Role of Securitized Products in the Economy

Securitized products are the foundation of structured finance: they allow banks to transfer credit risk to investors, provide investors with exposure to a diversified pool of assets, and facilitate the flow of credit in the economy. They were central to the 2008 financial crisis, when the securitization of subprime mortgages led to a credit crunch.

## 8. The Risks of Securitized Products

- **Credit risk:** securitized products are exposed to the credit risk of the underlying assets; if the assets default, the investors lose money.
- **Liquidity risk:** securitized products are typically illiquid; they cannot be easily sold before maturity.
- **Complexity risk:** securitized products are complex; investors may not fully understand the risks.
- **Counterparty risk:** securitized products are typically OTC; the investor is exposed to the counterparty's credit risk.
- **Regulatory risk:** regulatory changes can affect the treatment of securitized products, which can affect their value.

## 9. Comparative Summary

| Product | Underlying | Tranches | Use |
|---|---|---|---|
| ABS | Non-mortgage assets | Yes | Funding, risk transfer, diversification |
| MBS | Mortgages | Yes | Funding, risk transfer, diversification |
| CLOs | Corporate loans | Yes | Funding, risk transfer, diversification |
| CDOs | Debt instruments | Yes | Funding, risk transfer, diversification |
| Covered bonds | Mortgages/public-sector loans | No | Funding, investor protection |

## 10. Canonical References

- Fabozzi, F. J. (ed.), *The Handbook of Mortgage-Backed Securities* (MBS).
- Fabozzi, F. J. (ed.), *The Handbook of Structured Finance* (structured products).
- Gorton, G. B., & Metrick, A. (2012), "Securitized Banking and the Run on Repo," *Journal of Financial Economics* 104.
- Gorton, G. B., & Strahan, P. E. (2014), "Securitization and the Real Estate Crisis," *Journal of Financial Economics* 114.
- Acharya, V. V., & Schnabl, P. (2010), "Do Global Banks Take More Risk? Evidence from Arbitrage," *Journal of Financial Economics* 97.

## 11. Deeper Analysis of Securitized Products

### 11.1 Asset-Backed Securities in Detail

ABS are securities backed by a pool of non-mortgage assets, such as auto loans, credit card receivables, student loans, and equipment leases. The issuer pools the assets and issues securities that represent a share of the payments.

- **Pool:** the pool of assets that backs the ABS.
- **Tranches:** the ABS is divided into tranches with different priorities; senior tranches are paid first, junior tranches are paid last.
- **Credit enhancement:** the ABS is enhanced by overcollateralization, subordination, and reserves.

ABS are priced based on the expected cash flows from the pool. The price is the present value of the expected cash flows, discounted at the appropriate rate.

$$P = \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t},$$

where $CF_t$ is the expected cash flow at time $t$ and $r$ is the discount rate.

### 11.2 Mortgage-Backed Securities in Detail

MBS are securities backed by a pool of mortgages. The issuer (typically a government-sponsored enterprise like Fannie Mae or Freddie Mac, or a private issuer) pools mortgages and issues securities that represent a share of the mortgage payments.

- **Pass-through MBS:** the issuer passes through the mortgage payments to investors; investors receive principal and interest payments.
- **Collateralized mortgage obligations (CMOs):** MBS are structured into tranches with different priorities; senior tranches are paid first, junior tranches are paid last.
- **Agency vs. non-agency MBS:** agency MBS are backed by government-sponsored enterprises; non-agency MBS are backed by private issuers.

MBS are priced based on the expected cash flows from the pool. The price is the present value of the expected cash flows, discounted at the appropriate rate.

$$P = \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t},$$

where $CF_t$ is the expected cash flow at time $t$ and $r$ is the discount rate.

### 11.3 Collateralized Loan Obligations in Detail

CLOs are securities backed by a pool of corporate loans. The issuer pools the loans and issues tranches with different priorities; senior tranches are paid first, junior tranches are paid last.

- **Senior tranches:** the most senior tranches are paid first; they are typically rated AAA.
- **Mezzanine tranches:** the mezzanine tranches are paid after the senior tranches; they are typically rated AA to B.
- **Equity tranches:** the equity tranches are paid last; they are typically unrated and have the highest risk.

CLOs are priced based on the expected cash flows from the pool. The price is the present value of the expected cash flows, discounted at the appropriate rate.

$$P = \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t},$$

where $CF_t$ is the expected cash flow at time $t$ and $r$ is the discount rate.

### 11.4 Collateralized Debt Obligations in Detail

CDOs are securities backed by a pool of debt instruments (bonds, loans, ABS, MBS, etc.). The issuer pools the instruments and issues tranches with different priorities; senior tranches are paid first, junior tranches are paid last.

- **Senior tranches:** the most senior tranches are paid first; they are typically rated AAA.
- **Mezzanine tranches:** the mezzanine tranches are paid after the senior tranches; they are typically rated AA to B.
- **Equity tranches:** the equity tranches are paid last; they are typically unrated and have the highest risk.

CDOs are priced based on the expected cash flows from the pool. The price is the present value of the expected cash flows, discounted at the appropriate rate.

$$P = \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t},$$

where $CF_t$ is the expected cash flow at time $t$ and $r$ is the discount rate.

### 11.5 Covered Bonds in Detail

Covered bonds are bonds backed by a pool of assets (typically mortgages or public-sector loans) that are held in a separate legal entity (the "cover pool"). The issuer remains liable for the bond, but the cover pool provides additional protection to investors.

- **Dual recourse:** investors have a claim on both the issuer and the cover pool; if the issuer defaults, investors can claim the cover pool assets.
- **Overcollateralization:** the cover pool is typically larger than the bond issuance, providing a buffer against losses.
- **Segregation:** the cover pool is legally segregated from the issuer's other assets, protecting it from the issuer's creditors.

Covered bonds are priced as a combination of a straight bond and a call option on the cover pool. The price is the present value of the expected cash flows, discounted at the appropriate rate.

$$P = \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t},$$

where $CF_t$ is the expected cash flow at time $t$ and $r$ is the discount rate.

### 11.6 The Role of Securitized Products in the Economy

Securitized products are the foundation of structured finance: they allow banks to transfer credit risk to investors, provide investors with exposure to a diversified pool of assets, and facilitate the flow of credit in the economy. They were central to the 2008 financial crisis, when the securitization of subprime mortgages led to a credit crunch.

### 11.7 The Risks of Securitized Products

- **Credit risk:** securitized products are exposed to the credit risk of the underlying assets; if the assets default, the investors lose money.
- **Liquidity risk:** securitized products are typically illiquid; they cannot be easily sold before maturity.
- **Complexity risk:** securitized products are complex; investors may not fully understand the risks.
- **Counterparty risk:** securitized products are typically OTC; the investor is exposed to the counterparty's credit risk.
- **Regulatory risk:** regulatory changes can affect the treatment of securitized products, which can affect their value.
