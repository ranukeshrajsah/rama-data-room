---
title: "27.20 Inequality, Secular Stagnation, and Demographic Transition in Macro-Finance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/20_INEQUALITY_SECULAR_STAGNATION_DEMOGRAPHICS.md
document_type: document
last_reviewed: 2026-11-30
---
# 27.20 Inequality, Secular Stagnation, and Demographic Transition in Macro-Finance

## 1. Introduction

This file covers three structural macro-finance topics: (i) **income/wealth inequality** — its macroeconomic consequences and financial market implications; (ii) **secular stagnation** — chronic demand deficiency and low natural rates; and (iii) **demographic transition** — aging populations, dependency ratios, and their impact on savings, investment, and asset prices. Canonical references: Piketty (2014) *Capital in the Twenty-First Century*; Summers (2014) *Secular Stagnation*; Modigliani life-cycle hypothesis.

## 2. Inequality and Macro-Finance

### 2.1 Piketty's $r > g$ framework

Piketty's central thesis: if return on capital $r$ exceeds economic growth $g$, wealth concentration increases:

$$\frac{d\alpha}{dt} = s \cdot r - g \cdot \alpha$$

where $\alpha$ is capital share of income, $s$ is savings rate. If $r > g$, $\alpha$ rises → inequality grows.

### 2.2 Financial market implications

- **Asset price inflation**: concentrated wealth → more capital chasing assets → higher valuations.
- **Low natural rate**: inequality → higher savings → lower $r^*$ → lower yields.
- **Political risk**: inequality → populism → policy uncertainty → risk premium.

### 2.3 Quantitative evidence

- **Top 1% wealth share**: US ~35% (2020), up from ~25% (1980).
- **Capital share**: US ~35% (2020), up from ~25% (1970).
- **Savings rate**: top 1% saves ~30% of income vs. bottom 90% ~5% → inequality raises aggregate savings.

**Worked example 2.1.** If top 1% wealth = $40T, saves 30% of $3T income = $900B/year. Bottom 90% wealth = $60T, saves 5% of $12T income = $600B/year. Top 1% generates 60% of investable savings despite being 1% of population — concentrated capital drives asset prices.

## 3. Secular Stagnation

### 3.1 Definition

**Secular stagnation**: chronic excess of desired saving over desired investment → persistent low natural interest rate $r^*$ → inability to achieve full employment without bubbles or fiscal deficits.

Causes:

- **Aging**: older populations save more, invest less.
- **Inequality**: rich save more than poor.
- **Technology**: capital-light tech (software, AI) requires less investment.
- **Debt overhang**: high debt → deleveraging → low demand.

### 3.2 Evidence

- **Natural rate**: US $r^*$ estimated 0.5–1.5% (Laubach-Williams), down from 2–3% pre-2008.
- **Real rates**: negative real rates 2010–2021.
- **Growth**: potential GDP growth 1.8% (2010s) vs. 3% (1980s–2000s).

### 3.3 Policy implications

- **Monetary policy**: limited room — rates near zero → QE, forward guidance.
- **Fiscal policy**: deficit spending to boost demand.
- **Structural reforms**: raise $r^*$ via investment, productivity, demographics.

**Worked example 3.1.** If $r^* = 1% and inflation target = 2%, nominal rate = 3%. After a 2% recession shock, real rate = 1% - 2% = -1% → still above $r^*$ → monetary policy can't stimulate → need fiscal policy.

## 4. Demographic Transition

### 4.1 Aging populations

| Country | Median age 2020 | Projected 2050 | Old-age dependency ratio |
|---|---|---|---|
| Japan | 48.4 | 55.1 | 70% |
| Italy | 47.3 | 53.8 | 65% |
| Germany | 47.1 | 52.5 | 55% |
| US | 38.5 | 42.0 | 35% |
| China | 38.4 | 48.0 | 45% |

### 4.2 Macroeconomic effects

- **Savings**: life-cycle hypothesis — save in working years, dissave in retirement → aging reduces aggregate savings.
- **Investment**: fewer workers → lower capital accumulation → lower growth.
- **Fiscal**: pension/healthcare costs rise → fiscal pressure.
- **Asset prices**: pension funds shift to bonds → lower equity risk premium? Or higher demand for safe assets → lower yields.

### 4.3 Quantitative models
n
**Overlapping generations (OLG)**: households live $T$ periods, work first $T_w$ periods. Aggregate capital:

$$K_t = s_t L_t$$

where $s_t$ is savings rate, $L_t$ is labor. Aging → $L_t$ falls → $K_t$ falls → output falls → growth slows.

**Worked example 4.1.** Japan 1990–2020: working-age population fell 10%, GDP growth fell from 4% to 1%. Capital-labor ratio rose (more capital per worker) → productivity rose but total output fell. Asset prices: Nikkei flat for 30 years despite productivity gains — demographic headwind.

## 5. Canonical References

- Piketty, T. (2014). *Capital in the Twenty-First Century*, Harvard.
- Summers, L. (2014). *Secular stagnation*, IMF Fourteenth Annual Research Conference.
- Blanchard, O., Summers, L. (2020). *The Secular Stagnation Debate*, AEA Papers.
- Modigliani, F. (1986). *Life cycle, individual thrift, and the wealth of nations*, Nobel lecture.
- UN World Population Prospects (2022).
- Laubach, T., Williams, J. (2016). *Measuring the natural rate of interest*, Brookings.

## 6. Exercises

1. For $r = 5\%$, $g = 2\%$, compute steady-state capital share $\alpha$ using Piketty's formula. What if $r$ falls to 3%?
2. Estimate natural rate for an economy with: aging population (dependency ratio 50%), inequality (top 1% share 40%), low investment rate. Compare to US pre-2008.
3. OLG model: 60-year lifespan, 40 working years, savings rate 10%. Compute steady-state capital-output ratio. How does aging (55-year lifespan) affect it?
4. Design a fiscal policy response to secular stagnation: specify spending, taxation, and structural reforms.
