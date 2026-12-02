---
title: "Debt Instruments: Bonds, TIPS, Floating Rate, Perpetuals, Covered Bonds, Sukuk, and Securitized Debt"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_INSTRUMENTS/02_DEBT_INSTRUMENTS.md
document_type: document
last_reviewed: 2026-11-30
---
# Debt Instruments: Bonds, TIPS, Floating Rate, Perpetuals, Covered Bonds, Sukuk, and Securitized Debt

## 1. Overview

Debt instruments are contracts in which the issuer borrows principal and pays interest (coupon) over a defined term. They are the largest asset class in global markets (~$130 trillion outstanding) and the foundation of fixed-income pricing, credit risk modeling, and monetary policy transmission. This file catalogs the major debt instruments: fixed-rate bonds, Treasury Inflation-Protected Securities (TIPS), floating-rate notes (FRNs), perpetual bonds, covered bonds, sukuk (Islamic bonds), and the securitized debt markets (MBS, ABS, CLOs). Pricing references the SDF framework of 04_FINANCIAL_ECONOMICS files and the no-arbitrage bounds of 01_NO_ARBITRAGE.md.

## 2. Fixed-Rate Bonds

### 2.1 Structure

A fixed-rate bond pays a fixed coupon $C$ per year (or semi-annually) on face value $F$, plus principal $F$ at maturity $T$. The price is the present value of cash flows under the risk-neutral measure (or the SDF):

$$P = \sum_{t=1}^{T} \frac{C/2}{(1+y/2)^{2t}} + \frac{F}{(1+y/2)^{2T}},$$

where $y$ is the yield to maturity (YTM). For a par bond ($P = F$), the coupon equals the yield; for a discount bond, coupon < yield; for a premium bond, coupon > yield.

### 2.2 Key Metrics

- **Duration:** $D = -\frac{1}{P}\frac{dP}{dy}$ — sensitivity of price to yield changes. Macaulay duration is the weighted-average time to cash flows; modified duration adjusts for compounding.
- **Convexity:** $C = \frac{1}{P}\frac{d^2P}{dy^2}$ — second-order sensitivity; positive convexity means price rises more than it falls for a given yield change.
- **Yield to maturity vs. spot rate:** YTM is a single discount rate that equates price to cash flows; the spot curve is the set of zero-coupon rates for each maturity. A bond's cash flows should be discounted at spot rates, not YTM, for accurate pricing.
- **Accrued interest:** the portion of the coupon earned since the last payment date; the dirty price = clean price + accrued interest.

### 2.3 Bond Indices and Benchmarks

Major bond indices (Bloomberg Barclays Aggregate, ICE BofA indices) track total returns of investment-grade bonds. Benchmarks include U.S. Treasuries, investment-grade corporates, high-yield, municipal bonds, and emerging-market debt. The yield curve (Treasury yields by maturity) is the foundation of fixed-income pricing and monetary policy analysis.

## 3. Treasury Inflation-Protected Securities (TIPS)

TIPS are U.S. Treasury bonds whose principal is indexed to the Consumer Price Index (CPI). The principal adjusts with inflation; the coupon rate is fixed but applied to the adjusted principal.

### 3.1 Mechanics

- **Principal adjustment:** the principal is multiplied by the ratio of the current CPI to the base CPI. If CPI rises 2% per year, the principal grows 2% per year.
- **Coupon payment:** the fixed coupon rate is applied to the adjusted principal. If the coupon is 1.5% and the principal has grown 10%, the coupon payment is $1.5% \times 1.10F = 1.65\%F$.
- **Deflation floor:** the principal cannot fall below par at maturity (the "deflation floor"); if cumulative deflation exceeds cumulative inflation, the investor receives par at maturity.
- **Tax treatment:** the inflation adjustment is taxable as it accrues, even though it is not received until maturity — a "phantom income" problem.

### 3.2 Pricing

TIPS are priced off the **real yield curve** (the yield on inflation-indexed bonds). The real yield is the nominal yield minus expected inflation. TIPS provide a direct hedge against inflation risk, but they are subject to interest-rate risk (real yields can rise or fall) and the deflation floor adds an embedded option.

### 3.3 Uses

- **Inflation hedging:** TIPS protect against unexpected inflation; they are used by pension funds, insurance companies, and individuals with inflation-indexed liabilities.
- **Real return benchmarking:** the TIPS yield is the benchmark for real returns in the economy.

## 4. Floating-Rate Notes (FRNs)

FRNs are bonds whose coupon resets periodically based on a reference rate (e.g., SOFR, LIBOR, or a Treasury bill rate) plus a spread. The coupon is:

$$C_t = R_{ref,t} + s,$$

where $R_{ref,t}$ is the reference rate at the reset date and $s$ is the spread (in basis points) that reflects the issuer's credit risk.

### 4.1 Pricing

FRNs are priced close to par at reset dates because the coupon adjusts to current market rates. Between reset dates, the price fluctuates with the expected path of the reference rate and the issuer's credit spread. The key risk is **credit risk** — the issuer may default — and **spread risk** — the spread may widen or narrow.

### 4.2 Uses

- **Interest-rate risk management:** FRNs are used by investors who want exposure to credit risk without interest-rate risk.
- **Liability matching:** banks and corporations use FRNs to match floating-rate liabilities.
- **Cash management:** FRNs are used as cash equivalents because they reset frequently and are relatively low-risk.

## 5. Perpetual Bonds

Perpetual bonds (or "consols") are bonds with no maturity date — they pay a fixed coupon forever. The price is the present value of an infinite stream of coupons:

$$P = \frac{C}{y},$$

where $C$ is the annual coupon and $y$ is the yield. Perpetual bonds are highly sensitive to interest rates: a small change in $y$ has a large effect on $P$ (duration is infinite).

### 5.1 Uses

- **Bank capital:** many banks issue perpetual bonds as Tier 1 or Tier 2 capital; the perpetual nature means they never mature, which is attractive for regulatory capital.
- **Insurance:** insurance companies issue perpetual bonds to match the long duration of their liabilities.
- **Infrastructure:** infrastructure projects issue perpetual bonds to finance long-lived assets.

### 5.2 Risks

- **Interest-rate risk:** perpetual bonds are highly sensitive to interest rates; a 1% increase in yields can reduce the price by 10% or more.
- **Call risk:** many perpetual bonds are callable; the issuer may call the bond if rates fall, which limits the upside for investors.
- **Credit risk:** perpetual bonds are exposed to the issuer's credit risk; if the issuer defaults, the investor loses the entire principal.

## 6. Covered Bonds

Covered bonds are bonds backed by a pool of assets (typically mortgages or public-sector loans) that are held in a separate legal entity (the "cover pool"). The issuer remains liable for the bond, but the cover pool provides additional protection to investors.

### 6.1 Structure

- **Dual recourse:** investors have a claim on both the issuer and the cover pool; if the issuer defaults, investors can claim the cover pool assets.
- **Overcollateralization:** the cover pool is typically larger than the bond issuance, providing a buffer against losses.
- **Segregation:** the cover pool is legally segregated from the issuer's other assets, protecting it from the issuer's creditors.

### 6.2 Uses

- **Funding:** banks use covered bonds to fund mortgage lending and public-sector lending.
- **Investor protection:** covered bonds are considered safer than unsecured bonds because of the dual recourse and overcollateralization.
- **Regulatory treatment:** covered bonds receive preferential regulatory treatment under Basel III and other regulations.

## 7. Sukuk (Islamic Bonds)

Sukuk are Islamic bonds that comply with Shariah law. They differ from conventional bonds in that they cannot pay or receive interest (riba); instead, they represent ownership in an underlying asset or a share of profits.

### 7.1 Types

- **Ijara sukuk:** lease-based sukuk; the issuer leases an asset to the investor and pays rent.
- **Mudaraba sukuk:** profit-sharing sukuk; the investor provides capital and the issuer provides expertise; profits are shared according to a pre-agreed ratio.
- **Musharaka sukuk:** partnership sukuk; the investor and issuer share ownership of an asset and profits.
- **Sukuk al-ijarah:** lease sukuk; the most common type; the issuer leases an asset to the investor and pays rent.

### 7.2 Pricing

Sukuk are priced similarly to conventional bonds, but the coupon is replaced by rent or profit share. The key difference is that sukuk represent ownership in an underlying asset, not just a debt claim.

## 8. Securitized Debt

Securitization is the process of pooling assets (mortgages, auto loans, credit card receivables, etc.) and issuing securities backed by the pool. The securities are called **asset-backed securities (ABS)** or **mortgage-backed securities (MBS)**.

### 8.1 Mortgage-Backed Securities (MBS)

MBS are securities backed by a pool of mortgages. The issuer (typically a government-sponsored enterprise like Fannie Mae or Freddie Mac, or a private issuer) pools mortgages and issues securities that represent a share of the mortgage payments.

- **Pass-through MBS:** the issuer passes through the mortgage payments to investors; investors receive principal and interest payments.
- **Collateralized mortgage obligations (CMOs):** MBS are structured into tranches with different priorities; senior tranches are paid first, junior tranches are paid last.
- **Agency vs. non-agency MBS:** agency MBS are backed by government-sponsored enterprises; non-agency MBS are backed by private issuers.

### 8.2 Asset-Backed Securities (ABS)

ABS are securities backed by a pool of non-mortgage assets, such as auto loans, credit card receivables, student loans, and equipment leases. The structure is similar to MBS: the issuer pools the assets and issues securities that represent a share of the payments.

### 8.3 Collateralized Loan Obligations (CLOs)

CLOs are securities backed by a pool of corporate loans. The issuer pools the loans and issues tranches with different priorities; senior tranches are paid first, junior tranches are paid last. CLOs are used by banks to offload credit risk and by investors to earn yield.

### 8.4 The 2008 Financial Crisis

The 2008 financial crisis was caused by the securitization of subprime mortgages: banks pooled subprime mortgages and issued MBS, which were then repackaged into CMOs and other structured products. When housing prices fell and borrowers defaulted, the MBS and CMOs lost value, causing losses for investors and financial institutions.

## 9. Comparative Summary

| Instrument | Coupon | Maturity | Key risk | Use |
|---|---|---|---|---|
| Fixed-rate bond | Fixed | Defined | Interest-rate, credit | Funding, investment |
| TIPS | Fixed (real) | Defined | Real interest-rate, deflation | Inflation hedging |
| FRN | Floating | Defined | Credit, spread | Cash management, liability matching |
| Perpetual | Fixed | None | Interest-rate, credit | Bank capital, insurance |
| Covered bond | Fixed | Defined | Interest-rate, credit | Funding, investor protection |
| Sukuk | Fixed (rent/profit) | Defined | Credit, Shariah compliance | Islamic finance |
| MBS | Fixed (pass-through) | Defined | Prepayment, credit | Mortgage funding |
| ABS | Fixed (pass-through) | Defined | Prepayment, credit | Asset funding |
| CLO | Fixed (tranche) | Defined | Credit, liquidity | Credit risk transfer |

## 10. Canonical References

- Fabozzi, F. J. (ed.), *Bond Markets, Analysis, and Strategies* (standard fixed-income text).
- Tuckman, B., & Serrat, A. (2011), *Fixed Income Securities: Tools for Today's Markets*, Wiley.
- Hull, J. C., *Options, Futures, and Other Derivatives* (embedded options).
- Black, F., & Scholes, M. (1973), "The Pricing of Options and Corporate Liabilities," *JPE* 81.
- Merton, R. C. (1974), "On the Pricing of Corporate Debt: The Risk Structure of Interest Rates," *JF* 29.
- Leland, H. E. (1994), "Corporate Debt Value, Bond Covenants, and Optimal Capital Structure," *JF* 49.
- Gorton, G. B., & Metrick, A. (2012), "Securitized Banking and the Run on Repo," *JF* 67.

## 11. Deeper Analysis of Debt Instruments

### 11.1 Fixed-Rate Bond Pricing in Detail

A fixed-rate bond pays a fixed coupon $C$ per year (or semi-annually) on face value $F$, plus principal $F$ at maturity $T$. The price is the present value of cash flows under the risk-neutral measure (or the SDF):

$$P = \sum_{t=1}^{T} \frac{C/2}{(1+y/2)^{2t}} + \frac{F}{(1+y/2)^{2T}},$$

where $y$ is the yield to maturity (YTM). For a par bond ($P = F$), the coupon equals the yield; for a discount bond, coupon < yield; for a premium bond, coupon > yield.

Key metrics:

- **Duration:** $D = -\frac{1}{P}\frac{dP}{dy}$ — sensitivity of price to yield changes. Macaulay duration is the weighted-average time to cash flows; modified duration adjusts for compounding.
- **Convexity:** $C = \frac{1}{P}\frac{d^2P}{dy^2}$ — second-order sensitivity; positive convexity means price rises more than it falls for a given yield change.
- **Yield to maturity vs. spot rate:** YTM is a single discount rate that equates price to cash flows; the spot curve is the set of zero-coupon rates for each maturity. A bond's cash flows should be discounted at spot rates, not YTM, for accurate pricing.
- **Accrued interest:** the portion of the coupon earned since the last payment date; the dirty price = clean price + accrued interest.

### 11.2 TIPS in Detail

TIPS are U.S. Treasury bonds whose principal is indexed to the Consumer Price Index (CPI). The principal adjusts with inflation; the coupon rate is fixed but applied to the adjusted principal.

- **Principal adjustment:** the principal is multiplied by the ratio of the current CPI to the base CPI. If CPI rises 2% per year, the principal grows 2% per year.
- **Coupon payment:** the fixed coupon rate is applied to the adjusted principal. If the coupon is 1.5% and the principal has grown 10%, the coupon payment is $1.5\% \times 1.10F = 1.65\%F$.
- **Deflation floor:** the principal cannot fall below par at maturity (the "deflation floor"); if cumulative deflation exceeds cumulative inflation, the investor receives par at maturity.
- **Tax treatment:** the inflation adjustment is taxable as it accrues, even though it is not received until maturity — a "phantom income" problem.

TIPS are priced off the **real yield curve** (the yield on inflation-indexed bonds). The real yield is the nominal yield minus expected inflation. TIPS provide a direct hedge against inflation risk, but they are subject to interest-rate risk (real yields can rise or fall) and the deflation floor adds an embedded option.

### 11.3 Floating-Rate Notes in Detail

FRNs are bonds whose coupon resets periodically based on a reference rate (e.g., SOFR, LIBOR, or a Treasury bill rate) plus a spread. The coupon is:

$$C_t = R_{ref,t} + s,$$

where $R_{ref,t}$ is the reference rate at the reset date and $s$ is the spread (in basis points) that reflects the issuer's credit risk.

FRNs are priced close to par at reset dates because the coupon adjusts to current market rates. Between reset dates, the price fluctuates with the expected path of the reference rate and the issuer's credit spread. The key risk is **credit risk** — the issuer may default — and **spread risk** — the spread may widen or narrow.

### 11.4 Perpetual Bonds in Detail

Perpetual bonds (or "consols") are bonds with no maturity date — they pay a fixed coupon forever. The price is the present value of an infinite stream of coupons:

$$P = \frac{C}{y},$$

where $C$ is the annual coupon and $y$ is the yield. Perpetual bonds are highly sensitive to interest rates: a small change in $y$ has a large effect on $P$ (duration is infinite).

Perpetual bonds are used by banks and insurance companies to meet regulatory capital requirements; the perpetual nature means they never mature, which is attractive for regulatory capital. They are also used by infrastructure projects to finance long-lived assets.

### 11.5 Covered Bonds in Detail

Covered bonds are bonds backed by a pool of assets (typically mortgages or public-sector loans) that are held in a separate legal entity (the "cover pool"). The issuer remains liable for the bond, but the cover pool provides additional protection to investors.

- **Dual recourse:** investors have a claim on both the issuer and the cover pool; if the issuer defaults, investors can claim the cover pool assets.
- **Overcollateralization:** the cover pool is typically larger than the bond issuance, providing a buffer against losses.
- **Segregation:** the cover pool is legally segregated from the issuer's other assets, protecting it from the issuer's creditors.

Covered bonds are used by banks to fund mortgage lending and public-sector lending; they are considered safer than unsecured bonds because of the dual recourse and overcollateralization; they receive preferential regulatory treatment under Basel III and other regulations.

### 11.6 Sukuk in Detail

Sukuk are Islamic bonds that comply with Shariah law. They differ from conventional bonds in that they cannot pay or receive interest (riba); instead, they represent ownership in an underlying asset or a share of profits.

- **Ijara sukuk:** lease-based sukuk; the issuer leases an asset to the investor and pays rent.
- **Mudaraba sukuk:** profit-sharing sukuk; the investor provides capital and the issuer provides expertise; profits are shared according to a pre-agreed ratio.
- **Musharaka sukuk:** partnership sukuk; the investor and issuer share ownership of an asset and profits.
- **Sukuk al-ijarah:** lease sukuk; the most common type; the issuer leases an asset to the investor and pays rent.

Sukuk are priced similarly to conventional bonds, but the coupon is replaced by rent or profit share. The key difference is that sukuk represent ownership in an underlying asset, not just a debt claim.

### 11.7 Securitized Debt in Detail

Securitization is the process of pooling assets (mortgages, auto loans, credit card receivables, etc.) and issuing securities backed by the pool. The securities are called **asset-backed securities (ABS)** or **mortgage-backed securities (MBS)**.

- **Pass-through MBS:** the issuer passes through the mortgage payments to investors; investors receive principal and interest payments.
- **Collateralized mortgage obligations (CMOs):** MBS are structured into tranches with different priorities; senior tranches are paid first, junior tranches are paid last.
- **Agency vs. non-agency MBS:** agency MBS are backed by government-sponsored enterprises; non-agency MBS are backed by private issuers.

ABS are securities backed by a pool of non-mortgage assets, such as auto loans, credit card receivables, student loans, and equipment leases. The structure is similar to MBS: the issuer pools the assets and issues securities that represent a share of the payments.

CLOs are securities backed by a pool of corporate loans. The issuer pools the loans and issues tranches with different priorities; senior tranches are paid first, junior tranches are paid last. CLOs are used by banks to offload credit risk and by investors to earn yield.

The 2008 financial crisis was caused by the securitization of subprime mortgages: banks pooled subprime mortgages and issued MBS, which were then repackaged into CMOs and other structured products. When housing prices fell and borrowers defaulted, the MBS and CMOs lost value, causing losses for investors and financial institutions.
