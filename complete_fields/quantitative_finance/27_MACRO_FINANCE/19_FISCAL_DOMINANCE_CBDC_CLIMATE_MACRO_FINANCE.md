---
title: "27.19 Fiscal Dominance, CBDC Design, and Climate Macro-Finance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/19_FISCAL_DOMINANCE_CBDC_CLIMATE_MACRO_FINANCE.md
document_type: document
last_reviewed: 2026-11-30
---
# 27.19 Fiscal Dominance, CBDC Design, and Climate Macro-Finance

## 1. Introduction

This file covers three advanced macro-finance topics: (i) **fiscal dominance** — when fiscal policy constrains monetary policy, forcing inflationary finance; (ii) **CBDC design** — central bank digital currency architecture, implications for monetary policy and financial stability; and (iii) **climate macro-finance** — the macroeconomic and financial stability implications of climate change and transition policies. Canonical references: Sargent & Wallace (1981) *Some Unpleasant Monetarist Arithmetic*; BIS CBDC reports; NGFS climate scenarios.

## 2. Fiscal Dominance

### 2.1 Definition

**Fiscal dominance** occurs when the fiscal authority's financing needs constrain the central bank's monetary policy — the central bank is forced to monetize debt or maintain low rates to keep government borrowing costs sustainable.

The opposite is **monetary dominance**: central bank prioritizes price stability, fiscal policy adjusts.

### 2.2 Sargent-Wallace framework

Sargent & Wallace (1981) show that with rational expectations, if fiscal policy is unsustainable (persistent deficits), monetary policy cannot independently control inflation — the **policy ineffectiveness proposition** for monetary policy under fiscal dominance.

Key insight: if government debt grows faster than GDP and cannot be stabilized by fiscal adjustment, the central bank must eventually inflate away the debt or maintain financial repression (negative real rates).

### 2.3 Quantitative indicators

| Indicator | Threshold | Interpretation |
|---|---|---|
| Debt/GDP | >100% and rising | Unsustainable debt dynamics |
| Interest-growth differential | $r - g > 0$ | Debt snowball effect |
| Primary deficit | Persistent >3% GDP | Structural fiscal gap |
| Central bank independence | Low | Fiscal dominance risk |
| Financial repression | Negative real rates | Inflationary finance |

**Worked example 2.1.** Debt/GDP = 130%, real interest rate = 3%, growth = 1%, primary deficit = 4% GDP. Debt dynamics:

$$b_{t+1} = (1 + r - g) b_t - s_t = (1 + 0.03 - 0.01) \times 1.30 - (-0.04) = 1.366$$

Debt grows 6.6%/yr → unsustainable without fiscal adjustment or inflation.

### 2.4 Historical episodes

- **Weimar Germany (1923)**: hyperinflation from fiscal dominance + money printing.
- **Latin America (1980s)**: inflationary finance to fund deficits.
- **Japan (1990s–2000s)**: fiscal dominance → zero rates, QE, yield curve control.
- **US (2020s)**: rising debt/GDP, Fed independence questioned → fiscal dominance risk.

### 2.5 Policy implications

Under fiscal dominance:

- **Inflation risk**: central bank may tolerate higher inflation to reduce debt burden.
- **Financial repression**: negative real rates transfer wealth from savers to government.
- **Currency risk**: foreign investors demand higher risk premium → currency depreciation.

## 3. CBDC Design

### 3.1 Motivation

Central Bank Digital Currency (CBDC) is a digital liability of the central bank — a digital cash for the general public. Motivations:

- **Payment efficiency**: reduce transaction costs, improve settlement.
- **Financial inclusion**: provide access to digital payments.
- **Monetary sovereignty**: counter private cryptocurrencies/stablecoins.
- **Monetary policy**: enable direct transmission (e.g., helicopter money).

### 3.2 Design choices

| Design choice | Options | Trade-offs |
|---|---|---|
| Architecture | Account-based vs. token-based | Privacy vs. programmability |
| Access | Direct (central bank) vs. indirect (via banks) | Disintermediation risk |
| Interest | Interest-bearing vs. non-interest | Bank disintermediation |
| Holding limits | Caps vs. unlimited | Financial stability |
| Privacy | Anonymous vs. KYC | AML/CFT compliance |
| Offline | Online-only vs. offline capability | Security vs. usability |

### 3.3 Quantitative implications

- **Bank disintermediation**: if CBDC offers higher yield than deposits, banks lose funding → credit crunch risk.
- **Flight to safety**: during crises, depositors may flee banks to CBDC → systemic risk.
- **Monetary policy**: negative rates become feasible (cash equivalent).
- **Payment system**: reduces dependence on private payment providers.

**Worked example 3.1.** CBDC with 2% interest vs. bank deposits 0.5%. Depositors shift $1T from banks to CBDC → banks lose funding → lending declines → credit crunch. Mitigation: holding limits, non-interest-bearing CBDC, or tiered remuneration.

### 3.4 Global CBDC landscape

| Country | Status | Design |
|---|---|---|
| China (e-CNY) | Pilot | Account-based, two-tier |
| EU (digital euro) | Preparation | Privacy-focused, holding limits |
| US | Research | No decision |
| UK | Consultation | Retail + wholesale |
| Sweden (e-krona) | Pilot | Account-based |

## 4. Climate Macro-Finance

### 4.1 Climate and macroeconomics

Climate change affects macro variables:

- **Output**: physical damage reduces productive capacity.
- **Inflation**: food/energy price shocks from climate events.
- **Fiscal**: disaster relief, adaptation spending.
- **Financial stability**: asset price declines, credit losses.

### 4.2 NGFS scenarios

NGFS provides standardized climate scenarios:

- **Orderly**: early policy action, smooth transition → moderate economic impact.
- **Disorderly**: delayed action, abrupt transition → severe short-term impact.
- **Hot house**: no policy, severe physical risk → long-term catastrophic.

### 4.3 Climate macro-financial risks

| Risk | Mechanism | Macro impact |
|---|---|---|
| Transition risk | Carbon pricing, stranded assets | GDP -5–15%, inflation spike |
| Physical risk | Extreme weather, sea level | GDP -2–10%, fiscal costs |
| Financial risk | Bank losses, insurance withdrawal | Credit crunch, recession |
| Sovereign risk | Climate vulnerability | Debt sustainability risk |

**Worked example 4.1.** Disorderly transition: carbon price $200/ton by 2030 → energy costs +50% → inflation +3% → central bank hikes → GDP -5% → fiscal deficit +3% GDP → debt/GDP +10pp → fiscal dominance risk.

### 4.4 Climate policy tools

- **Carbon pricing**: tax or cap-and-trade → internalize externality.
- **Green fiscal policy**: subsidies for clean tech, carbon border adjustment.
- **Macroprudential**: climate risk capital requirements, stress tests.
- **Central bank mandates**: climate considerations in monetary policy.

## 5. Canonical References

- Sargent, T., Wallace, N. (1981). *Some unpleasant monetarist arithmetic*, FRB Minneapolis.
- BIS (2023). *Annual Economic Report* — CBDC chapters.
- NGFS (2023). *Climate Scenarios for central banks and supervisors*.
- Turner, A. (2022). *Between Debt and the Devil*, Princeton.
- Kelton, S., et al. (2020). *Modern Monetary Theory*, Norton.
- ECB (2023). *Digital euro progress report*.

## 6. Exercises

1. Debt/GDP = 150%, r = 4%, g = 1%, primary deficit = 5% GDP. Is debt sustainable? What fiscal adjustment needed for stability?
2. Design a CBDC with 1.5% interest vs. bank deposits 0.5%. Estimate deposit flight and bank lending impact.
3. NGFS disorderly scenario: carbon price $200/ton by 2030. Estimate impact on US GDP, inflation, and federal deficit.
4. Compare fiscal dominance risks in: (a) Japan 1990s, (b) US 2020s, (c) emerging market with dollar debt. Which is most vulnerable?
