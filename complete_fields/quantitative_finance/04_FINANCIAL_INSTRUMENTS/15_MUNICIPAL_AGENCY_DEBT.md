---
title: "Municipal and Agency Debt Instruments: Munis, GOs, Revenue Bonds, Agencies, and Supranational Debt"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/04_FINANCIAL_INSTRUMENTS/15_MUNICIPAL_AGENCY_DEBT.md
document_type: document
last_reviewed: 2026-11-30
---
# Municipal and Agency Debt Instruments: Munis, GOs, Revenue Bonds, Agencies, and Supranational Debt

## 1. Overview

Municipal and agency debt instruments are securities issued by state and local governments (municipalities) and government-sponsored enterprises (agencies). They are the backbone of U.S. public finance, funding schools, hospitals, infrastructure, and housing. This file covers general obligation bonds, revenue bonds, agency securities (Fannie Mae, Freddie Mac, Ginnie Mae, FHLB), and supranational debt (World Bank, regional development banks). Pricing references the credit-risk framework of 08_CREDIT_RISK and the tax-equivalent yield mechanics of fixed income.

## 2. Municipal Bonds ("Munis")

### 2.1 Tax Treatment

The defining feature of U.S. municipal bonds is that interest income is exempt from federal income tax (and often state and local tax for in-state investors). This makes munis attractive to high-tax-bracket investors and is the source of their lower yields relative to taxable bonds.

**Tax-equivalent yield:**

$$y_{taxable} = \frac{y_{muni}}{1 - t},$$

where $t$ is the investor's marginal tax rate. A muni yielding 3.0% is equivalent to a taxable bond yielding $3.0\%/(1-0.37) = 4.76\%$ for an investor in the 37% federal bracket. For a California investor in the 13.3% state bracket too, the combined rate is ~45%, giving an equivalent taxable yield of $3.0\%/(1-0.45) = 5.45\%$. This is why munis trade rich (low yield) relative to Treasuries — the tax exemption is capitalized into the price.

### 2.2 The Municipal Market Structure

- **Size:** ~$4 trillion outstanding; over 50,000 distinct issuers — the most fragmented bond market.
- **Issuers:** states, counties, cities, school districts, special districts, and authorities.
- **Regulation:** municipal securities are exempt from SEC registration but are subject to antifraud rules; the MSRB regulates dealers; EMMA is the official disclosure repository.
- **Insurance:** bond insurance (e.g., from Assured Guaranty, Build America Mutual) wraps munis to achieve higher ratings — its use collapsed after the 2008 crisis and the 2013 Detroit bankruptcy.







## 3. General Obligation (GO) Bonds

GO bonds are backed by the full faith and credit (taxing power) of the issuer — property taxes, sales taxes, income taxes. They are the senior obligation of a municipality and are considered the safest muni credit.

- **Unlimited-tax GOs:** backed by unlimited taxing authority — the strongest credit.
- **Limited-tax GOs:** backed by a specific tax source (e.g., property tax levy capped by state law) — weaker than unlimited GOs.
- **Pricing:** rated by Moody's/S&P/Fitch; AAA/AA munis yield close to Treasuries (tax-adjusted); lower-rated GOs yield more.
- **Risks:** pension and OPEB liabilities can overwhelm GO capacity (e.g., Puerto Rico, Detroit, Illinois); state-level fiscal distress can impair even GO credits.

**Worked example.** A city GO bond yields 3.2% tax-exempt. An investor in the 35% federal + 5% state bracket has a 40% marginal rate; the tax-equivalent yield is $3.2\%/0.60 = 5.33\%$. A 10-year Treasury yielding 4.5% taxable is *less* attractive after tax: $4.50\% \times 0.60 = 2.70\%$ after-tax, versus $3.20\%$ tax-free. The muni wins for this investor despite the lower headline yield.

## 4. Revenue Bonds

Revenue bonds are repaid from a specific revenue stream — water/sewer fees, tolls, hospital revenues, lease payments — not from general taxation. They are **not** obligations of the issuer's full faith and credit (though some have a moral-obligation pledge).

- **Essential-service revenue bonds** (water, sewer): strong credits; ratepayers must pay or lose service.
- **Toll revenue bonds:** exposed to traffic volume risk (e.g., Pennsylvania Turnpike bonds).
- **Hospital revenue bonds:** exposed to hospital financial performance; nonprofit hospital credit analysis is its own specialty.
- **Industrial development bonds (IDBs):** private-activity bonds financing factories; exposure to a single company's payments.
- **Build America Bonds (BABs):** 2009–2010 stimulus-era taxable munis where the federal government paid 35% of interest — effectively a federal subsidy delivered through the muni market.

### 4.1 Key Structural Protections

- **Rate covenants:** require revenues to cover debt service by a minimum ratio (e.g., 1.25x).
- **Additional bonds tests:** prevent dilution of existing bondholders.
- **Reserve funds:** debt-service reserves (often funded by bank letters of credit).
- **Flow of funds:** bond documents specify the priority of payments — debt service before operations.

## 5. Agency Securities

### 5.1 Government-Sponsored Enterprises (GSEs)

- **Fannie Mae (FNMA) and Freddie Mac (FHLMC):** purchase conforming mortgages from lenders, guarantee them, and issue MBS and debt. After the 2008 conservatorship they are in federal conservatorship under FHFA; their senior debt trades close to Treasuries on the assumption of implicit government backing.
- **Ginnie Mae (GNMA):** a government agency (not a corporation) that guarantees MBS backed by government-insured mortgages (FHA, VA, USDA loans). Explicitly government-backed — the gold standard of agency MBS.
- **Farmer Mac (FARM):** guarantees agricultural mortgages.
- **TVA and other federal agencies:** issue debt directly.

### 5.2 Federal Home Loan Banks (FHLBs)

The 11 regional FHLBs are cooperatives owned by member banks and thrifts. They raise funds by issuing **discount notes** (very short-term) and **consolidated obligations** (bonds), then lend to members secured by mortgage collateral. FHLB debt is not explicitly guaranteed but carries an implicit federal backing; it is a core holding of money market funds.

### 5.3 Agency Debt vs. Agency MBS

- **Agency debt** (discount notes, consolidated obligations, Fannie/Freddie senior/subordinated debt): senior unsecured obligations of the GSEs; post-2008 they trade with a small spread to Treasuries.
- **Agency MBS:** pass-through securities backed by conforming mortgages; prepayment risk is the dominant analytical problem (see the prepayment models in 07_FIXED_INCOME and the OAS framework).

## 6. Supranational and Subnational Debt

### 6.1 Supranationals

- **World Bank (IBRD/IDA):** AAA-rated; issues bonds in major currencies to fund development lending.
- **Regional development banks:** Inter-American Development Bank, Asian Development Bank, African Development Bank, European Investment Bank (EIB), European Bank for Reconstruction and Development — typically AAA/AA.
- **Pricing:** trade at small spreads to sovereign curves of comparable rating; the "supranational spread" reflects the absence of a taxing authority but strong capital structures.
- **Uses:** fund development projects; investors use them for high-grade diversification with slightly higher yield than agencies in some cases.

### 6.2 U.S. Territory and State Debt

- **Puerto Rico:** GO and COFINA bonds — the largest municipal default in U.S. history (2015–2017 Title III restructuring under PROMESA). A cautionary case study in subnational fiscal distress.
- **State general obligation bonds:** rated by the big three; full faith and credit of the state; some states (Illinois, New Jersey, Connecticut) trade at distressed levels due to pension burdens.
- **Local GO bonds:** rated locally; property-tax-backed; generally strong but exposed to regional economic decline.

## 7. Pricing and Analysis Framework

### 7.1 Yield and Tax-Equivalent Yield

Munis are quoted on yield-to-maturity or yield-to-call. The tax-equivalent yield formula (above) is the standard comparison tool. For AMT-sensitive investors (subject to the Alternative Minimum Tax), private-activity bonds carry AMT risk and must be compared on an after-AMT basis.

### 7.2 Duration and Convexity

Standard fixed-income analytics apply: modified duration for rate sensitivity, convexity for large rate moves, and key-rate durations for non-parallel curve moves. Muni curves often trade **steep** — short munis yield less than short Treasuries tax-adjusted at the long end — creating "roll-down" opportunities.

### 7.3 Credit Analysis

- **GO credits:** analyze tax base, debt burden (debt per capita, debt service as % of revenue), pension liabilities (funded ratio, amortization), and demographic trends.
- **Revenue credits:** analyze the revenue stream's stability (essential services vs. discretionary), rate adequacy, and flow-of-funds protections.
- **Rating agencies:** Moody's, S&P, Fitch provide ratings; notches within a rating reflect security-specific features (insurance, reserve funds, structural protections).

### 7.4 The "Muni-Treasury Ratio"

The ratio of muni yields to Treasury yields (the "muni ratio") fluctuates with tax policy expectations, supply/demand, and risk sentiment. Ratios of 70–90% are typical for high-grade munis; ratios above 100% signal distress or tax-policy uncertainty.

## 8. Risks and Recent Developments

- **Interest-rate risk:** like all bonds, munis lose value when rates rise; the 2022–2023 rate shock produced the worst muni drawdown in decades.
- **Credit risk:** pension-driven distress (Illinois, New Jersey, Connecticut, Puerto Rico, Detroit, Stockton, Harrisburg) shows GO bonds are not risk-free.
- **Liquidity risk:** the muni market is notoriously illiquid — trades are negotiated, inventory is thin, and round-trips can cost 1–2 points.
- **Tax-policy risk:** changes to federal tax rates or the tax exemption itself (periodically proposed in Congress) would reprice the entire market.
- **Climate risk:** municipal issuers face growing exposure to climate hazards (hurricanes, wildfires, floods) affecting both their economies and their insurance costs.

## 9. Worked Example: GO Bond Relative Value

An investor holds a 10-year Treasury yielding 4.3% and considers a 10-year AAA muni yielding 3.0% with duration 8.2. In a 37% federal bracket:

- Treasury after-tax yield: $4.3\% \times (1-0.37) = 2.71\%$.
- Muni tax-exempt yield: $3.00\%$.
- Advantage: $3.00\% - 2.71\% = 0.29\%$ — the muni wins by 29 bp after tax.

If rates fall 50 bp, the muni gains approximately $8.2 \times 0.005 = 4.1\%$ in price; the Treasury gains $8.2 \times 0.005 \times (1-0.37) = 2.6\%$ after-tax — the muni also wins on the price move because its tax advantage applies to capital gains too (muni capital gains on secondary sales are generally taxable, but the income stream is not — a subtlety that matters for high-turnover strategies).

## 10. Canonical References
n- Fabozzi, F. J. (ed.), *The Handbook of Municipal Bonds* (standard muni text).
- Green, R. C., Hein, S. K., & Mosiac, J. (2007), "Segmented or Integrated Market for Municipal Bonds?" *Journal of Money, Credit and Banking*.
- Schwert, M. (2017), "Municipal Bond Liquidity and Default Risk," *Journal of Financial Economics* 122.
- Grinblatt, M., & Longstaff, F. A. (2000), "The Allocation of Debt and Equity," *Journal of Finance* 55 (muni clientele effects).
- Haddad, V., & Muir, T. (2021), "Do Intermediaries Matter for Aggregate Asset Prices?" *Journal of Finance* (agency/MBS channel).

## 11. Deeper Analysis of Municipal and Agency Debt Instruments

### 11.1 Municipal Bonds in Detail

The defining feature of U.S. municipal bonds is that interest income is exempt from federal income tax (and often state and local tax for in-state investors). This makes munis attractive to high-tax-bracket investors and is the source of their lower yields relative to taxable bonds.

**Tax-equivalent yield:**

$$y_{taxable} = \frac{y_{muni}}{1 - t},$$

where $t$ is the investor's marginal tax rate. A muni yielding 3.0% is equivalent to a taxable bond yielding $3.0\%/(1-0.37) = 4.76\%$ for an investor in the 37% federal bracket.

The municipal market structure:

- **Size:** ~$4 trillion outstanding; over 50,000 distinct issuers — the most fragmented bond market.
- **Issuers:** states, counties, cities, school districts, special districts, and authorities.
- **Regulation:** municipal securities are exempt from SEC registration but are subject to antifraud rules; the MSRB regulates dealers; EMMA is the official disclosure repository.
- **Insurance:** bond insurance (e.g., from Assured Guaranty, Build America Mutual) wraps munis to achieve higher ratings.

### 11.2 General Obligation Bonds in Detail

GO bonds are backed by the full faith and credit (taxing power) of the issuer — property taxes, sales taxes, income taxes. They are the senior obligation of a municipality and are considered the safest muni credit.

- **Unlimited-tax GOs:** backed by unlimited taxing authority — the strongest credit.
- **Limited-tax GOs:** backed by a specific tax source (e.g., property tax levy capped by state law) — weaker than unlimited GOs.
- **Pricing:** rated by Moody's/S&P/Fitch; AAA/AA munis yield close to Treasuries (tax-adjusted); lower-rated GOs yield more.
- **Risks:** pension and OPEB liabilities can overwhelm GO capacity (e.g., Puerto Rico, Detroit, Illinois); state-level fiscal distress can impair even GO credits.

### 11.3 Revenue Bonds in Detail

Revenue bonds are repaid from a specific revenue stream — water/sewer fees, tolls, hospital revenues, lease payments — not from general taxation. They are **not** obligations of the issuer's full faith and credit (though some have a moral-obligation pledge).

- **Essential-service revenue bonds** (water, sewer): strong credits; ratepayers must pay or lose service.
- **Toll revenue bonds:** exposed to traffic volume risk (e.g., Pennsylvania Turnpike bonds).
- **Hospital revenue bonds:** exposed to hospital financial performance; nonprofit hospital credit analysis is its own specialty.
- **Industrial development bonds (IDBs):** private-activity bonds financing factories; exposure to a single company's payments.
- **Build America Bonds (BABs):** 2009–2010 stimulus-era taxable munis where the federal government paid 35% of interest — effectively a federal subsidy delivered through the muni market.

### 11.4 Agency Securities in Detail

- **Fannie Mae (FNMA) and Freddie Mac (FHLMC):** purchase conforming mortgages from lenders, guarantee them, and issue MBS and debt. After the 2008 conservatorship they are in federal conservatorship under FHFA; their senior debt trades close to Treasuries on the assumption of implicit government backing.
- **Ginnie Mae (GNMA):** a government agency (not a corporation) that guarantees MBS backed by government-insured mortgages (FHA, VA, USDA loans). Explicitly government-backed — the gold standard of agency MBS.
- **Farmer Mac (FARM):** guarantees agricultural mortgages.
- **TVA and other federal agencies:** issue debt directly.

The 11 regional FHLBs are cooperatives owned by member banks and thrifts. They raise funds by issuing **discount notes** (very short-term) and **consolidated obligations** (bonds), then lend to members secured by mortgage collateral. FHLB debt is not explicitly guaranteed but carries an implicit federal backing; it is a core holding of money market funds.

### 11.5 Supranational and Subnational Debt in Detail

- **World Bank (IBRD/IDA):** AAA-rated; issues bonds in major currencies to fund development lending.
- **Regional development banks:** Inter-American Development Bank, Asian Development Bank, African Development Bank, European Investment Bank (EIB), European Bank for Reconstruction and Development — typically AAA/AA.
- **Pricing:** trade at small spreads to sovereign curves of comparable rating; the "supranational spread" reflects the absence of a taxing authority but strong capital structures.
- **Uses:** fund development projects; investors use them for high-grade diversification with slightly higher yield than agencies in some cases.

- **Puerto Rico:** GO and COFINA bonds — the largest municipal default in U.S. history (2015–2017 Title III restructuring under PROMESA). A cautionary case study in subnational fiscal distress.
- **State general obligation bonds:** rated by the big three; full faith and credit of the state; some states (Illinois, New Jersey, Connecticut) trade at distressed levels due to pension burdens.
- **Local GO bonds:** rated locally; property-tax-backed; generally strong but exposed to regional economic decline.

### 11.6 Pricing and Analysis Framework

Munis are quoted on yield-to-maturity or yield-to-call. The tax-equivalent yield formula is the standard comparison tool. For AMT-sensitive investors (subject to the Alternative Minimum Tax), private-activity bonds carry AMT risk and must be compared on an after-AMT basis.

Standard fixed-income analytics apply: modified duration for rate sensitivity, convexity for large rate moves, and key-rate durations for non-parallel curve moves. Muni curves often trade **steep** — short munis yield less than short Treasuries tax-adjusted at the long end — creating "roll-down" opportunities.

Credit analysis:

- **GO credits:** analyze tax base, debt burden (debt per capita, debt service as % of revenue), pension liabilities (funded ratio, amortization), and demographic trends.
- **Revenue credits:** analyze the revenue stream's stability (essential services vs. discretionary), rate adequacy, and flow-of-funds protections.
- **Rating agencies:** Moody's, S&P, Fitch provide ratings; notches within a rating reflect security-specific features (insurance, reserve funds, structural protections).

The ratio of muni yields to Treasury yields (the "muni ratio") fluctuates with tax policy expectations, supply/demand, and risk sentiment. Ratios of 70–90% are typical for high-grade munis; ratios above 100% signal distress or tax-policy uncertainty.

### 11.7 Risks and Recent Developments

- **Interest-rate risk:** like all bonds, munis lose value when rates rise; the 2022–2023 rate shock produced the worst muni drawdown in decades.
- **Credit risk:** pension-driven distress (Illinois, New Jersey, Connecticut, Puerto Rico, Detroit, Stockton, Harrisburg) shows GO bonds are not risk-free.
- **Liquidity risk:** the muni market is notoriously illiquid — trades are negotiated, inventory is thin, and round-trips can cost 1–2 points.
- **Tax-policy risk:** changes to federal tax rates or the tax exemption itself (periodically proposed in Congress) would reprice the entire market.
- **Climate risk:** municipal issuers face growing exposure to climate hazards (hurricanes, wildfires, floods) affecting both their economies and their insurance costs.
