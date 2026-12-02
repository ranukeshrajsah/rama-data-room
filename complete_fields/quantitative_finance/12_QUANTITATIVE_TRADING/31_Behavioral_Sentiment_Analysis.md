---
title: "31 — Behavioral and Sentiment Analysis in Quantitative Trading"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/31_Behavioral_Sentiment_Analysis.md
document_type: document
last_reviewed: 2026-11-30
---
# 31 — Behavioral and Sentiment Analysis in Quantitative Trading

## 31.1 Sentiment as an Alpha Source

Investor sentiment — fear, greed, optimism, pessimism — affects asset
prices and creates trading opportunities. Quantitative sentiment
analysis uses text data (news, social media, analyst reports) and
market data (put-call ratios, short interest, fund flows) to measure
sentiment and generate signals.

### 31.1.1 Text-based sentiment

- **News sentiment**: analyze news articles for positive/negative
tone; positive news predicts positive returns.
- **Social media sentiment**: analyze Twitter, Reddit, StockTwits
  for sentiment; retail sentiment can predict short-term moves.
- **Analyst sentiment**: analyze analyst reports for tone and
  conviction; upgrades and downgrades predict returns.

### 31.1.2 Market-based sentiment

- **Put-call ratio**: high put-call ratios indicate pessimism; low
  ratios indicate optimism.
- **Short interest**: high short interest indicates bearish sentiment;
  low short interest indicates bullish sentiment.
- **Fund flows**: inflows to mutual funds indicate optimism; outflows
  indicate pessimism.
- **VIX**: high VIX indicates fear; low VIX indicates complacency.

## 31.2 Sentiment Strategies

### 31.2.1 Contrarian sentiment

Trade against extreme sentiment: buy when sentiment is very negative
(panic), sell when sentiment is very positive (euphoria). Contrarian
strategies profit from overreaction.

### 31.2.2 Momentum sentiment

Trade with sentiment: buy when sentiment is improving, sell when
sentiment is deteriorating. Momentum strategies profit from
underreaction.

### 31.2.3 Sentiment timing

Use sentiment to time entries and exits: enter when sentiment is
favorable, exit when sentiment turns unfavorable.

## 31.3 Sentiment Risk Management

### 31.3.1 Sentiment risk

Extreme sentiment indicates elevated risk: high optimism precedes
crashes, high pessimism precedes rallies. Sentiment indicators can
be used as risk signals.

### 31.3.2 Sentiment crowding

High sentiment correlation indicates crowding: when everyone is
bullish or bearish, the trade is crowded and vulnerable to reversal.

## 31.4 References

- Tetlock, "Giving content to investor sentiment: the role of media
  in the stock market", *Journal of Finance* 62(3), 2007.
- Baker & Wurgler, "Investor sentiment and the cross-section of stock
  returns", *Journal of Finance* 61(4), 2006.
- Da, Engelberg, Gao, "In search of attention", *Journal of Finance*
  66(5), 2011.
- López de Prado, *Advances in Financial Machine Learning*, Wiley,
  2018.
