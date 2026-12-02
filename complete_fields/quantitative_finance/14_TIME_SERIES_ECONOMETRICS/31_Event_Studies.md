---
title: 29. Event Studies and Abnormal Returns in Financial Time Series
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/31_Event_Studies.md
document_type: document
last_reviewed: 2026-11-30
---
# 29. Event Studies and Abnormal Returns in Financial Time Series

## 29.1 The Event Study Methodology

Event studies measure market reaction to specific events — earnings announcements, regulatory changes, macro releases, corporate actions. Standard in finance; microstructure adds intraday granularity.

### 29.1.1 Steps

1. **Define event:** earnings date, Fed announcement, M&A announcement.
2. **Estimate expected returns:** market model $r_{it} = \alpha_i + \beta_i r_{mt} + \varepsilon_{it}$ over estimation window.
3. **Compute abnormal returns:** $AR_{it} = r_{it} - (\hat\alpha_i + \hat\beta_i r_{mt})$.
4. **Aggregate:** cumulative abnormal returns (CAR) over event window.
5. **Test significance:** $t$-statistic on CAR.

### 29.1.2 Event Windows

- **Estimation window:** typically 120–250 days before event — estimate $\alpha, \beta$.
- **Event window:** typically -1 to +1 days around event — measure reaction.
- **Post-event window:** +2 to +10 days — measure drift.

## 29.2 Market Model vs. Alternatives

- **Market model:** $r_i = \alpha + \beta r_m + \varepsilon$ — standard.
- **Fama-French:** adds size, value, momentum factors.
- **Constant mean:** $r_i = \mu + \varepsilon$ — for short windows.
- **Factor model:** multi-factor expected returns.

## 29.3 Intraday Event Studies

For high-frequency events, use intraday data:

- **Minute-level returns:** capture immediate reaction.
- **Order flow:** measure informed trading around events.
- **Spread/volume:** liquidity changes around events.
- **Volatility:** volatility spike and decay.

### Worked example: Earnings announcement

Stock announces earnings before market open. Event window: -1 day to +1 day. CAR: +5% on announcement day, +2% drift over next week. Volume: 5× normal on announcement day. Spread: widens 2× before, normalizes after. Interpretation: positive earnings surprise → price increase + volume spike + temporary spread widening.

## 29.4 Event Study Pitfalls

- **Confounding events:** other news on same day.
- **Thin trading:** illiquid stocks have stale prices.
- **Volatility clustering:** event-day volatility inflates variance.
- **Multiple testing:** many events → false positives.
- **Anticipation:** market may anticipate event — pre-event drift.

## 29.5 Financial Applications

- **Earnings:** measure earnings surprise effect.
- **M&A:** measure announcement effect on target/acquirer.
- **Regulatory:** measure policy change impact.
- **Macro:** measure Fed announcement effect.
- **Corporate actions:** splits, dividends, buybacks.

## 29.6 Summary

Event studies measure market reaction to specific events using abnormal returns. Market model is standard; intraday data adds granularity. Applications: earnings, M&A, regulatory, macro events. Pitfalls: confounding events, thin trading, volatility clustering, multiple testing. Essential for empirical finance — links time-series econometrics to event-driven analysis.

## References

- MacKinlay, A. C. (1997). Event studies in economics and finance. *Journal of Economic Literature*, 35(1), 13–39.
- Campbell, J. Y., Lo, A. W., & MacKinlay, A. C. (1997). *The Econometrics of Financial Markets*. Princeton University Press.
- Fama, E. F., Fisher, L., Jensen, M. C., & Roll, R. (1969). The adjustment of stock prices to new information. *International Economic Review*, 10(1).
