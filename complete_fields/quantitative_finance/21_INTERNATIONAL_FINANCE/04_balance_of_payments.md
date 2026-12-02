---
title: "21.04 — The Balance of Payments: Accounting, Sustainability, and Adjustment"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/21_INTERNATIONAL_FINANCE/04_balance_of_payments.md
document_type: document
last_reviewed: 2026-11-30
---
# 21.04 — The Balance of Payments: Accounting, Sustainability, and Adjustment

## 1. The Balance of Payments Framework

The **balance of payments (BoP)** is the systematic record of a country's
economic transactions with the rest of the world. It is not a flow of cash in
the accounting sense but a double-entry ledger of economic transactions, and
its structure — current account, capital account, financial account — is the
foundation of international macroeconomics, exchange rate analysis, and
crisis prediction.

This chapter develops the BoP accounting identities, the current/financial
account decomposition, sustainability and adjustment mechanisms, the role
of the BoP in currency crises, and empirical regularities in BoP data.

## 2. Accounting Structure

### 2.1 The master identity

Every international transaction has two sides (a debit and a credit), so the
BoP must sum to zero by construction. The IMF's presentation groups
transactions into three accounts:

- **Current account (CA)** — trade in goods and services, primary income
  (investment income), and secondary income (transfers).
- **Capital account (KA)** — capital transfers (debt forgiveness, migrants'
  transfers of assets) and acquisition/disposal of non-produced, non-financial
  assets (land, patents, natural resources).
- **Financial account (FA)** — transactions in financial assets and
  liabilities: direct investment, portfolio investment, derivatives,
  other investment, and reserve assets.

The identity is:

$$CA + KA + FA = 0 \quad \text{(net errors and omissions aside)}.$$

Equivalently, the **current account balance equals the negative of the
financial account balance** (ignoring the small capital account): a current
account deficit is financed by net capital inflows.

### 2.2 Current account decomposition

$$CA = \underbrace{(X - M)}_{\text{goods}} + \underbrace{(SX - SM)}_{\text{services}}
+ \underbrace{(PI_{\text{in}} - PI_{\text{out}})}_{\text{primary income}}
+ \underbrace{(ST_{\text{in}} - ST_{\text{out}})}_{\text{secondary income}}$$

- **Goods trade** — merchandise exports minus imports (visible trade).
- **Services** — transport, tourism, business services, royalties.
- **Primary income** — income on foreign assets (dividends, interest) minus
  income paid to foreigners on domestic assets.
- **Secondary income** — current transfers: worker remittances, foreign aid,
  insurance claims.

For most countries, goods trade dominates; for financial centers (UK, US),
services and primary income are large. China's current account surplus is
notably a *goods* surplus; the US deficit is a goods deficit partially offset
by a services surplus.

### 2.3 Financial account decomposition

$$FA = \underbrace{FDI}_{\text{direct}} + \underbrace{PI}_{\text{portfolio}}
+ \underbrace{D}_{\text{derivatives}} + \underbrace{OI}_{\text{other}}
+ \underbrace{RA}_{\text{reserves}}.$$

- **FDI** — investment in controlling stakes (>10%) in foreign enterprises:
  factories, subsidiaries, acquisitions.
- **Portfolio investment** — equity and debt securities below the control
  threshold: stocks, bonds, money market instruments.
- **Other investment** — loans, trade credit, currency deposits.
- **Reserve assets** — central bank holdings of foreign exchange, gold, SDRs.

### 2.4 The savings-investment identity

National income accounting gives a fundamental identity:

$$CA = S - I,$$

where $S$ is national saving and $I$ is national investment (both including
the government's budget balance via $S = S_p + S_g$). A current account
deficit means the country invests more than it saves — it borrows from
abroad. This identity is the workhorse of BoP sustainability analysis: a
persistent $CA < 0$ requires either rising foreign liabilities or falling
foreign assets — both eventually unsustainable.

**Worked example.** Suppose a country has $S = 20\%$ of GDP and $I = 25\%$.
Then $CA = -5\%$ of GDP — a deficit financed by $5\%$ of GDP in net capital
inflows. If the deficit persists for 10 years with no adjustment, the stock
of net foreign liabilities grows by $50\%$ of GDP, eventually requiring
either higher saving, lower investment, or a discrete adjustment (depreciation
or default).

## 3. Sustainability and Adjustment

### 3.1 Sustainability analysis

A BoP position is sustainable if the present value of future trade surpluses
can service the accumulated external debt:

$$\frac{CA}{Y} = -\frac{r - g}{1 + g} \cdot \frac{NFA}{Y},$$

where $NFA$ is net foreign assets (negative for a debtor), $r$ the real
interest rate on external liabilities, and $g$ the growth rate of GDP. The
sustainable current account ratio is the level that keeps $NFA/Y$ constant.
A country running a deficit larger than the sustainable level is accumulating
external debt at an unsustainable rate.

### 3.2 Adjustment mechanisms

External adjustment — reducing a deficit or surplus — operates through:

**Expenditure-switching** — policies that change the relative price of
foreign vs domestic goods:
- **Real depreciation** — nominal depreciation plus stable prices raises
  export competitiveness and reduces import demand.
- **Trade policy** — tariffs, quotas (rare in the WTO era, used in crises).

**Expenditure-reducing** — policies that reduce domestic absorption:
- **Contractionary fiscal policy** — lower $G$ or higher $T$ reduces $Y$ and
  import demand.
- **Contractionary monetary policy** — higher $i$ reduces demand and
  appreciates the currency (which works against expenditure-switching under
  a float).

**Expenditure-increasing** — for surplus countries:
- **Expansionary fiscal policy** — raise $G$, lower $T$.
- **Exchange rate appreciation** — revaluation or nominal appreciation.

### 3.3 The transfer problem

Post-WWI, Keynes and Ohlin debated how Germany could transfer reparations to
allies: through a trade surplus (expenditure-switching via depreciation) or
through reduced domestic absorption (expenditure-reducing). The modern
answer combines both: a real depreciation improves competitiveness, but if
demand for exports is inelastic (Marshall–Lerner condition fails), the
deficit may initially *worsen* before improving — the **J-curve effect**.

### 3.4 The J-curve

After a real depreciation, the trade balance initially deteriorates because:

- Import prices rise immediately (inelastic demand → higher import bill).
- Export volumes respond slowly (contracts, capacity constraints).
- After 6–18 months, volumes adjust and the trade balance improves.

Empirical evidence supports the J-curve for major deprecations, with the
turning point typically at 4–8 quarters.

## 4. BoP Crises and the Role of the BoP in Crisis Prediction

### 4.1 The anatomy of a BoP crisis

A BoP crisis unfolds in stages:

1. **Large and persistent deficit** — $CA/Y < -4\%$ sustained for years.
2. **Financing dependence** — deficit financed by short-term capital inflows
   (portfolio debt, bank lending) rather than stable FDI.
3. **Rising external vulnerability** — external debt/GDP rising, reserves
   falling, current account increasingly dependent on capital flows.
4. **Trigger** — a shock (terms of trade, global risk-off, contagion)
   causes capital inflows to reverse.
5. **Crisis** — forced adjustment: sharp depreciation, reserve loss, IMF
   program, or default.

### 4.2 Early warning indicators

Empirical models (Kaminsky, Lizondo, Reinhart 1998; Frankel & Rose 1996)
identify leading indicators of BoP/currency crises:

- **Current account/GDP** — deficits > 4–5% of GDP are warning signs.
- **External debt/GDP** — rising short-term external debt is dangerous.
- **Real exchange rate overvaluation** — deviation from PPP predicts
  depreciation.
- **Reserve adequacy** — reserves/imports < 3 months is risky.
- **Credit growth** — rapid domestic credit expansion precedes crises.
- **Fiscal deficit** — twin deficits correlation.
- **Contagion** — crises cluster regionally.

### 3.3 The IMF's role

The IMF provides:

- **Surveillance** — Article IV consultations monitor member BoP.
- **Lending** — standby arrangements, extended fund facility for BoP support.
- **Conditionality** — adjustment programs requiring fiscal consolidation,
  monetary tightening, structural reforms.
- **Data standards** — SDDS, GDDS for data dissemination.

Criticism: IMF programs impose procyclical austerity, worsening recessions;
conditionality can be politically toxic; moral hazard if bailouts are
expected.

## 5. The US and China's BoP Positions

### 5.1 The US: persistent deficit

The US has run current account deficits continuously since the early 1980s,
reaching ~$1 trillion annually (4–5% of GDP) in the 2020s. The deficit is
structural: low saving (government + household), strong investment demand,
and the dollar's reserve currency status allowing deficit financing at low
cost. The flip side is the world's largest net foreign liability position
(~$18 trillion, ~65% of GDP) — sustainable only as long as foreign investors
continue to finance it willingly.

### 5.2 China: persistent surplus

China ran surpluses for two decades (peaking at ~10% of GDP in 2007), then
declined as domestic demand grew and the yuan appreciated. The surplus
reflected high saving (household + corporate), export-led growth strategy,
and capital controls preventing outflows. Since ~2018, China's current
account has been roughly balanced.

### 5.3 Global imbalances

The US deficit and China's (historical) surplus are two sides of global
imbalances. Other large surplus countries: Germany, Japan, oil exporters.
Deficit countries: UK, India, Turkey, many EM. The sustainability of these
imbalances is a perennial policy concern — adjustment requires either
surplus-country rebalancing (higher demand) or deficit-country adjustment
(austerity + depreciation).

## 6. BoP Accounting in Practice

### 6.1 Data sources

- **IMF BoP Statistics** — standardized presentation for all member countries.
- **National central banks** — quarterly and annual BoP data.
- **BIS** — banking and financial statistics.
- **World Bank** — WDI database.

### 6.2 Timing and revisions

BoP data are released with a lag (quarterly, ~3 months) and revised
substantially. High-frequency proxies: trade data (monthly), port data,
shipping indices, SWIFT flows.

### 6.3 Common data pitfalls

- **Goods vs services confusion** — "exports" often means goods only.
- **Sign conventions** — credit positive, debit negative; net vs gross.
- **Valuation** — BoP uses market prices, not cost.
- **Timing** — accrual vs cash basis differences.
- **Gold** — monetary gold is in the financial account, not goods.

## 7. Worked Example: BoP Identity Check

For the US in 2023 (approximate, $ billions):

- Current account: -$690
- Capital account: -$10
- Financial account: +$700 (net lending)

Check: $CA + KA + FA = -690 - 10 + 700 = 0$ ✓ (approximately, subject to
statistical discrepancy).

The US borrowed $700B net from abroad to finance its current account deficit —
the world financed the US deficit, not the other way around.

## 8. Key References

- IMF, *Balance of Payments and International Investment Position Manual*
  (BPM6, 2009) — the authoritative standard.
- Obstfeld, M. and Rogoff, K., *Foundations of International Macroeconomics*
  (1996) — textbook treatment.
- Kaminsky, G., Lizondo, S., and Reinhart, C. M., "Leading Indicators of
  Currency Crises," *IMF Staff Papers* 45(1), 1998.
- Frankel, J. A. and Rose, A. K., "Currency Crashes in Emerging Markets:
  An Empirical Treatment," *Journal of International Economics* 41(3–4),
  1996.
- Eichengreen, B., *Global Imbalances and the Lessons of Bretton Woods*
  (2011).
