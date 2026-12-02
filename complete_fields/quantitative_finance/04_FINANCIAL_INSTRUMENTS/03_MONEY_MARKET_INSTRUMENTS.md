---
title: "Money Market Instruments: T-Bills, Repos, Commercial Paper, CDs, and Federal Funds"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_INSTRUMENTS/03_MONEY_MARKET_INSTRUMENTS.md
document_type: document
last_reviewed: 2026-11-30
---
# Money Market Instruments: T-Bills, Repos, Commercial Paper, CDs, and Federal Funds

## 1. Overview

Money market instruments are short-term debt securities with maturities of one year or less. They are the foundation of short-term funding markets, monetary policy implementation, and cash management. They are characterized by high liquidity, low credit risk (relative to longer-term instruments), and yields that closely track the central bank's policy rate. This file catalogs the major money market instruments: Treasury bills, repurchase agreements (repos), commercial paper, certificates of deposit, federal funds, and other money market instruments. Pricing references the SDF framework and the no-arbitrage bounds of the economics division.

## 2. Treasury Bills

### 2.1 Structure

Treasury bills (T-bills) are short-term U.S. government securities with maturities of 4, 8, 13, 17, 26, or 52 weeks. They are sold at a discount to par and pay par at maturity. The yield is quoted on a **bank discount basis**:

$$r_{bd} = \frac{F - P}{F} \cdot \frac{360}{t},$$

where $F$ is the face value, $P$ is the purchase price, and $t$ is the number of days to maturity. The bank discount basis understates the true yield because it uses $F$ (par) rather than $P$ (purchase price) in the denominator and a 360-day year.

### 2.2 The Bond-Equivalent Yield

The bond-equivalent yield (BEY) converts the bank discount yield to a comparable yield:

$$r_{BEY} = \frac{F - P}{P} \cdot \frac{365}{t}.$$

For T-bills with maturities of 182 days or less, the BEY is the standard quote; for longer maturities, the BEY is less accurate and the effective annual yield should be used.

### 2.3 Uses

- **Cash management:** T-bills are used by corporations and individuals to manage short-term cash.
- **Collateral:** T-bills are used as collateral in repos and other secured lending.
- **Benchmark:** the T-bill rate is the benchmark for short-term interest rates and the risk-free rate in many models.








## 3. Repurchase Agreements (Repos)

### 3.1 Structure

A repo is a collateralized short-term loan: the borrower sells a security to the lender with an agreement to repurchase it at a higher price on a future date. The difference between the sale price and the repurchase price is the interest (the "repo rate").

$$\text{Repo rate} = \frac{P_{repurchase} - P_{sale}}{P_{sale}} \cdot \frac{360}{t}.$$

### 3.2 Types

- **General collateral (GC) repo:** the collateral is not specified; the lender accepts any security of the specified type.
- **Special repo:** the collateral is specified; the lender wants a particular security (e.g., a specific Treasury bond).
- **Triparty repo:** a third party (typically a clearing bank) acts as an intermediary between the borrower and lender, holding the collateral and managing margin.
- **Reverse repo:** the lender's perspective; the lender buys the security with an agreement to sell it back.

### 3.3 Uses

- **Funding:** banks and dealers use repos to fund their securities portfolios.
- **Collateral management:** investors use repos to borrow cash against their securities.
- **Monetary policy:** the Federal Reserve uses repos to manage the money supply and implement monetary policy.

### 3.4 The 2008 Repo Run

The 2008 financial crisis was partly caused by a run on repo: investors who had lent cash via repo demanded their money back, causing fire sales of collateral and a credit crunch. Gorton & Metrick (2012) show that the repo market is a form of "shadow banking" that is vulnerable to runs.

## 4. Commercial Paper

### 4.1 Structure

Commercial paper (CP) is short-term unsecured debt issued by corporations, banks, and other entities. It is sold at a discount to par and matures in 1–270 days. CP is typically issued by investment-grade companies; it is not FDIC-insured.

### 4.2 Pricing

CP is priced off the **CP rate**, which is the yield on CP of a given maturity. The CP rate is typically higher than the T-bill rate because CP is unsecured and carries credit risk. The spread between CP and T-bills reflects the credit risk of the issuer.

### 4.3 Uses

- **Working capital:** corporations use CP to finance short-term working capital needs.
- **Cash management:** investors use CP as a cash equivalent.
- **Bank funding:** banks use CP to fund their loan portfolios.

### 4.4 The 2008 Commercial Paper Freeze

The 2008 financial crisis was partly caused by a freeze in the commercial paper market: investors stopped buying CP because they feared defaults, causing a credit crunch. The Federal Reserve responded by creating the Commercial Paper Funding Facility (CPFF) to provide liquidity to the CP market.

## 5. Certificates of Deposit (CDs)

### 5.1 Structure

Certificates of deposit (CDs) are time deposits offered by banks. They pay a fixed interest rate for a fixed term (from 1 month to 5 years) and are FDIC-insured up to $250,000 per depositor per bank.

### 5.2 Types

- **Time CDs:** fixed-term CDs with a fixed interest rate.
- **Money market CDs:** CDs with a variable interest rate that adjusts with market rates.
- **Brokered CDs:** CDs sold through brokers; they are not FDIC-insured if sold through a broker.
- **Jumbo CDs:** CDs with deposits over $100,000; they typically pay higher rates but are not FDIC-insured.

### 5.3 Uses

- **Savings:** individuals use CDs to save for short-term goals.
- **Cash management:** corporations use CDs to manage short-term cash.
- **Benchmark:** the CD rate is a benchmark for short-term interest rates.

## 6. Federal Funds

### 6.1 Structure

Federal funds are overnight loans between banks. The federal funds rate is the interest rate at which banks lend to each other overnight. It is the primary tool of monetary policy: the Federal Reserve sets a target for the federal funds rate and uses open market operations to achieve it.

### 6.2 The Federal Funds Market

The federal funds market is the market for overnight loans between banks. Banks with excess reserves lend to banks with reserve deficits; the federal funds rate is the interest rate on these loans.

### 6.3 Uses

- **Monetary policy:** the Federal Reserve uses the federal funds rate to implement monetary policy.
- **Bank funding:** banks use federal funds to manage their reserve positions.
- **Benchmark:** the federal funds rate is the benchmark for short-term interest rates.

## 7. Other Money Market Instruments

### 7.1 Banker's Acceptances

Banker's acceptances are time drafts drawn on a bank and guaranteed by the bank. They are used in international trade finance and are typically issued in maturities of 30, 60, 90, or 180 days.

### 7.2 Eurodollars

Eurodollars are U.S. dollar deposits held in banks outside the United States. They are used by corporations and banks to manage short-term cash and are typically issued in maturities of 1 month to 1 year.

### 7.3 Repurchase Agreements (Repos)

Repos are covered in detail in §3; they are the largest money market instrument by volume.

### 7.4 Money Market Mutual Funds

Money market mutual funds are mutual funds that invest in money market instruments. They are used by individuals and corporations to manage short-term cash and are typically yield slightly more than bank savings accounts.

## 8. Comparative Summary

| Instrument | Issuer | Maturity | Credit risk | Use |
|---|---|---|---|---|
| T-bills | U.S. government | 4–52 weeks | None (sovereign) | Cash management, collateral |
| Repos | Banks, dealers | Overnight–1 year | Collateralized | Funding, collateral management |
| Commercial paper | Corporations, banks | 1–270 days | Credit | Working capital, cash management |
| CDs | Banks | 1 month–5 years | Credit (FDIC-insured) | Savings, cash management |
| Federal funds | Banks | Overnight | Credit | Monetary policy, bank funding |
| Banker's acceptances | Banks | 30–180 days | Credit (bank-guaranteed) | Trade finance |
| Eurodollars | Banks (offshore) | 1 month–1 year | Credit | Cash management |
| Money market funds | Mutual funds | Overnight | Credit (diversified) | Cash management |

## 9. The Role of Money Markets in Monetary Policy

Money markets are the foundation of monetary policy implementation: the Federal Reserve uses open market operations (buying and selling securities) to influence the federal funds rate, which in turn affects short-term interest rates and the economy. The 2008 financial crisis showed that money markets can freeze when investors lose confidence, requiring the Federal Reserve to intervene with emergency lending facilities.

## 10. Canonical References

- Stigum, M., & Crescenzi, A., *The Money Market* (standard money market text).
- Mishkin, F. S., *The Economics of Money, Banking, and Financial Markets* (money market instruments).
- Gorton, G. B., & Metrick, A. (2012), "Securitized Banking and the Run on Repo," *Journal of Financial Economics* 104.
- Kuttner, K. N. (2001), "Monetary Policy Under De Facto and De Jure Forward Guidance," *Journal of Monetary Economics*.
- Bernanke, B. S., & Gertler, M. (1995), "Inside the Black Box: The Credit Channel of Monetary Policy Transmission," *Journal of Economic Perspectives*.

## 11. Deeper Analysis of Money Market Instruments

### 11.1 Treasury Bills in Detail

Treasury bills (T-bills) are short-term U.S. government securities with maturities of 4, 8, 13, 17, 26, or 52 weeks. They are sold at a discount to par and pay par at maturity. The yield is quoted on a **bank discount basis**:

$$r_{bd} = \frac{F - P}{F} \cdot \frac{360}{t},$$

where $F$ is the face value, $P$ is the purchase price, and $t$ is the number of days to maturity. The bank discount basis understates the true yield because it uses $F$ (par) rather than $P$ (purchase price) in the denominator and a 360-day year.

The bond-equivalent yield (BEY) converts the bank discount yield to a comparable yield:

$$r_{BEY} = \frac{F - P}{P} \cdot \frac{365}{t}.$$

For T-bills with maturities of 182 days or less, the BEY is the standard quote; for longer maturities, the BEY is less accurate and the effective annual yield should be used.

### 11.2 Repurchase Agreements in Detail

A repo is a collateralized short-term loan: the borrower sells a security to the lender with an agreement to repurchase it at a higher price on a future date. The difference between the sale price and the repurchase price is the interest (the "repo rate").

$$\text{Repo rate} = \frac{P_{repurchase} - P_{sale}}{P_{sale}} \cdot \frac{360}{t}.$$

- **General collateral (GC) repo:** the collateral is not specified; the lender accepts any security of the specified type.
- **Special repo:** the collateral is specified; the lender wants a particular security (e.g., a specific Treasury bond).
- **Triparty repo:** a third party (typically a clearing bank) acts as an intermediary between the borrower and lender, holding the collateral and managing margin.
- **Reverse repo:** the lender's perspective; the lender buys the security with an agreement to sell it back.

The 2008 financial crisis was partly caused by a run on repo: investors who had lent cash via repo demanded their money back, causing fire sales of collateral and a credit crunch. Gorton & Metrick (2012) show that the repo market is a form of "shadow banking" that is vulnerable to runs.

### 11.3 Commercial Paper in Detail

Commercial paper (CP) is short-term unsecured debt issued by corporations, banks, and other entities. It is sold at a discount to par and matures in 1–270 days. CP is typically issued by investment-grade companies; it is not FDIC-insured.

CP is priced off the **CP rate**, which is the yield on CP of a given maturity. The CP rate is typically higher than the T-bill rate because CP is unsecured and carries credit risk. The spread between CP and T-bills reflects the credit risk of the issuer.

The 2008 financial crisis was partly caused by a freeze in the commercial paper market: investors stopped buying CP because they feared defaults, causing a credit crunch. The Federal Reserve responded by creating the Commercial Paper Funding Facility (CPFF) to provide liquidity to the CP market.

### 11.4 Certificates of Deposit in Detail

Certificates of deposit (CDs) are time deposits offered by banks. They pay a fixed interest rate for a fixed term (from 1 month to 5 years) and are FDIC-insured up to $250,000 per depositor per bank.

- **Time CDs:** fixed-term CDs with a fixed interest rate.
- **Money market CDs:** CDs with a variable interest rate that adjusts with market rates.
- **Brokered CDs:** CDs sold through brokers; they are not FDIC-insured if sold through a broker.
- **Jumbo CDs:** CDs with deposits over $100,000; they typically pay higher rates but are not FDIC-insured.

### 11.5 Federal Funds in Detail

Federal funds are overnight loans between banks. The federal funds rate is the interest rate at which banks lend to each other overnight. It is the primary tool of monetary policy: the Federal Reserve sets a target for the federal funds rate and uses open market operations to achieve it.

The federal funds market is the market for overnight loans between banks. Banks with excess reserves lend to banks with reserve deficits; the federal funds rate is the interest rate on these loans.

### 11.6 Other Money Market Instruments

- **Banker's acceptances:** time drafts drawn on a bank and guaranteed by the bank. They are used in international trade finance and are typically issued in maturities of 30, 60, 90, or 180 days.
- **Eurodollars:** U.S. dollar deposits held in banks outside the United States. They are used by corporations and banks to manage short-term cash and are typically issued in maturities of 1 month to 1 year.
- **Money market mutual funds:** mutual funds that invest in money market instruments. They are used by individuals and corporations to manage short-term cash and are typically yield slightly more than bank savings accounts.

Money markets are the foundation of monetary policy implementation: the Federal Reserve uses open market operations (buying and selling securities) to influence the federal funds rate, which in turn affects short-term interest rates and the economy. The 2008 financial crisis showed that money markets can freeze when investors lose confidence, requiring the Federal Reserve to intervene with emergency lending facilities.
