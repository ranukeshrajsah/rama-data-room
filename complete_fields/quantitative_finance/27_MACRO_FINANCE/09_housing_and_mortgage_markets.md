---
title: "09 — Housing and Mortgage Markets: Macro-Financial Linkages and Quantitative Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/09_housing_and_mortgage_markets.md
document_type: document
last_reviewed: 2026-11-30
empirical: "Mian–Sufi (2011) show that states with larger housing booms had larger consumption booms and deeper busts — the collateral channel amplifies housing cycles."
---
# 09 — Housing and Mortgage Markets: Macro-Financial Linkages and Quantitative Models

## 9.1 Housing as the Largest Asset Class

Residential real estate is the largest asset class for most households (~60–70% of household wealth in the US) and a critical collateral for credit. Housing cycles are longer and more volatile than business cycles, making them a key source of macro-financial instability.

**Wealth composition (US, 2023):**

- Housing: ~$45T (60% of household assets)
- Equities: ~$40T (30%)
- Bonds/cash: ~$15T (10%)

A 10% decline in housing prices destroys ~$4.5T of household wealth — larger than the equity crash of 2000–02 or 2008.

## 9.2 Housing Wealth Effects

The **housing wealth effect** is the response of consumption to changes in housing wealth. Estimates vary:

- **Mian–Sufi–Paleja (2013):** ~2–3 cents of consumption per dollar of housing wealth (short-run).
- **Case–Quigley–Shiller (2005):** ~7 cents per dollar (long-run).
- **Long-run elasticity:** ~0.04–0.07.

The mechanism: housing wealth relaxes borrowing constraints and increases perceived permanent income. The effect is **larger for leveraged households** (those with mortgages) and **smaller for outright owners** (who are less credit-constrained).

## 9.3 The Housing Collateral Channel

Housing is the primary collateral for mortgage credit. Higher house prices → higher collateral values → more borrowing capacity → more consumption and investment. This is the **housing collateral channel**:

$$\text{borrowing capacity} = \text{LTV} \times \text{house price} - \text{existing debt}.$$

A 10% rise in house prices increases borrowing capacity by ~$4,500 for a median-priced home ($450k) at 80% LTV — enough to fund a car, home improvement, or tuition.

**Empirical:** Mian–Sufi (2011) show that states with larger housing booms had larger consumption booms and deeper busts — the collateral channel amplifies housing cycles.

## 9.4 Mortgage Markets: Structure and Securitization

### 9.4.1 The US mortgage system

The US mortgage market is dominated by **government-sponsored enterprises (GSEs)**: Fannie Mae and Freddie Mac, which guarantee and securitize ~60% of mortgages. The **Federal Housing Administration (FHA)** and **Department of Veterans Affairs (VA)** guarantee another ~10%. Private-label securitization is ~30%.

**Mortgage types:**

- **Fixed-rate (30y):** the dominant US product; borrowers lock in rates.
- **Adjustable-rate (ARM):** rates reset periodically; popular in high-rate environments.
- **Interest-only:** no principal for a period; higher risk.
- **Reverse mortgage:** for homeowners 62+; converts home equity to income.

### 9.4.2 Securitization and MBS

Mortgages are pooled into **mortgage-backed securities (MBS)** and sold to investors. The GSEs guarantee principal and interest, so MBS are relatively safe. Private-label MBS (pre-2008) were riskier and contributed to the crisis.

**Prepayment risk:** borrowers can prepay when rates fall, shortening MBS duration. This makes MBS pricing complex — the **prepayment model** is the key input.

**The 2008 crisis:** private-label MBS collapsed when housing prices fell and defaults rose. The GSEs were taken into conservatorship; the Fed bought ~$1.25T of MBS under QE.

## 9.5 Housing Cycles: Drivers and Predictors

### 9.5.1 Demand drivers

- **Income:** housing affordability = income / (price × interest rate).
- **Interest rates:** mortgage rates are the key affordability variable; a 1% rise in rates reduces affordability ~10%.
- **Demographics:** household formation, migration, aging.
- **Credit:** mortgage credit availability; loose lending standards fuel booms.
- **Investor demand:** buy-to-let, foreign buyers, institutional investors.

### 9.5.2 Supply drivers

- **Construction:** housing starts, permits, completions.
- **Land use regulation:** zoning, permits, environmental review — the "regulatory tax" on housing.
- **Materials and labor:** construction costs; shortages raise prices.

### 9.5.3 Predictors of housing cycles

- **Price-to-rent ratio:** housing is expensive when price/rent is high.
- **Price-to-income ratio:** housing is expensive when price/income is high.
- **Building permits:** leading indicator of supply.
- **Mortgage applications:** leading indicator of demand.
- **Inventory:** months of supply; low inventory → rising prices.

## 9.6 Quantitative Housing Models

### 9.6.1 User cost of housing

The **user cost** of owning a home is the annual cost of holding it:

$$UC = P \cdot \left[ r + \delta + \text{tax} - \mathbb{E}(\Delta P/P) \right] + \text{maintenance} + \text{insurance},$$

where $P$ is the house price, $r$ the mortgage rate, $\delta$ depreciation, $\text{tax}$ property taxes, and $\mathbb{E}(\Delta P/P)$ expected price appreciation. When user cost < rent, buying is cheaper than renting.

**Empirical:** user cost models explain ~60% of rent-price variation but miss bubbles and crashes.

### 9.6.2 Housing price models

- **Error-correction:** house prices revert to fundamentals (income, rents, rates) over time.
- **VAR models:** house prices, rents, income, rates interact dynamically.
- **Agent-based:** households buy/sell based on expectations, affordability, and social influence — generates bubbles and crashes.

## 9.7 Housing and Monetary Policy

Housing is the **primary transmission channel** for monetary policy in many economies:

1. **Rate hikes → mortgage rates rise → affordability falls → demand falls → prices fall.**
2. **Rate cuts → mortgage rates fall → refinancing → wealth effect → consumption rises.**

**The "housing wealth effect" on monetary policy:** central banks watch housing because it is the largest asset and the main collateral. A housing bust can cause a deep recession (2008) even if other sectors are healthy.

**Macroprudential tools:** LTV/DTI limits, countercyclical capital buffers for banks, and higher capital requirements for mortgage lending.

## 9.8 Housing Bubbles and Crashes

**Housing bubbles** are sustained deviations of prices from fundamentals, driven by credit, expectations, and speculation. The **Leamer index** (housing starts) and **Case–Shiller** are key indicators.

**Bubble indicators:**

- Price-to-rent > 2 standard deviations above mean.
- Price-to-income > 2 standard deviations above mean.
- Mortgage credit growth > 10% per year.
- Low inventory + rising prices.

**Crashes:** when the bubble pops, prices fall 20–30%, defaults rise, banks fail, and the economy enters recession. The 2008 crisis is the canonical example.

## 9.9 International Housing Markets

- **US:** largest market, GSE-dominated, fixed-rate mortgages.
- **UK:** high price-to-income, buy-to-let investors, Help to Buy.
- **Australia:** mining boom + immigration → housing boom; high household debt.
- **Canada:** Toronto/Vancouver bubbles; foreign buyer taxes; stress tests.
- **China:** state land sales, shadow banking, ghost cities — unique dynamics.

**Cross-country:** housing is the largest source of household wealth globally; housing cycles are synchronized through global capital flows and commodity prices.

## 9.10 Practical Quant Applications

1. **Housing REITs:** equity exposure to housing; sensitive to rates, credit, and demographics.
2. **MBS:** prepayment risk is the key modeling challenge; use PSA models or empirical prepayment curves.
3. **Mortgage credit:** monitor credit standards (SLOOS), delinquency rates, and foreclosure starts.
4. **Housing cycle:** monitor Case–Shiller, building permits, mortgage applications — leading indicators.
5. **Macro link:** housing is the largest credit channel; housing busts → banking crises → recessions.

## 9.11 References

- Case, K. E., Quigley, J. M., and Shiller, R. J. (2005), "Comparing Wealth Effects: The Stock Market Versus the Housing Market," *Brookings Papers on Economic Activity*.
- Mian, A. and Sufi, A. (2011), "Household Leverage and the Recession of 2007–09," *IMF Economic Review*.
- Poterba, J. M. (1984), "Tax Subsidies to Owner-Occupied Housing," *QJE* 99(4).
- Glaeser, E. L. and Gyourko, J. (2005), "Urban Decline and Durable Housing," *AER* 95(1).
- IMF (2012), "Global Financial Stability Report."
- BIS (2014), "Housing and the Business Cycle."
