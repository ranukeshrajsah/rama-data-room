---
title: "22 — Alternative Data and NLP Pipelines for Quantitative Finance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/22_alternative_data_nlp_pipelines.md
document_type: document
last_reviewed: 2026-11-30
setup: predict next-day stock returns from earnings call transcripts.
---
# 22 — Alternative Data and NLP Pipelines for Quantitative Finance

## 22.1 The Alternative Data Landscape

**Alternative data** is any non-traditional data source used to generate alpha. Categories:

| Category | Examples | Frequency | Cost |
|---|---|---|---|
| **Satellite imagery** | Parking lot counts, crop yields, ship tracking | Daily/weekly | High |
| **Credit card transactions** | Consumer spending patterns | Daily | High |
| **Web scraping** | Prices, job postings, product reviews | Real-time | Low-medium |
| **Social media** | Twitter, Reddit, StockTwits sentiment | Real-time | Low |
| **News/NLP** | Earnings calls, SEC filings, news articles | Real-time | Medium |
| **Geolocation** | Foot traffic, mobile location data | Daily | High |
| **Sensor data** | Weather, traffic, energy consumption | Real-time | Medium |
| **Government data** | Patent filings, regulatory filings, economic indicators | Monthly/quarterly | Low |

## 22.2 NLP for Financial Text

### 22.2.1 The NLP pipeline

1. **Data acquisition:** scrape or purchase text data (news, filings, earnings calls, social media).
2. **Preprocessing:** clean text, tokenize, remove boilerplate, handle encoding.
3. **Feature extraction:** embeddings (Word2Vec, GloVe, BERT, FinBERT), sentiment scores, topic models.
4. **Modeling:** classification (sentiment), regression (return prediction), information extraction (entities, events).
5. **Backtesting:** evaluate predictive power on historical data.

### 22.2.2 Financial sentiment models

- **FinBERT:** BERT pretrained on financial text (earnings calls, filings, news) — SOTA for financial sentiment.
- **FinGPT:** LLM fine-tuned on financial data for sentiment and analysis.
- **BloombergGPT:** LLM trained on Bloomberg's financial corpus.
- **Custom models:** fine-tune BERT/Llama on proprietary data for specific tasks.

### 22.2.3 Sentiment scoring

- **Document-level:** classify entire document as positive/negative/neutral.
- **Aspect-level:** extract sentiment toward specific entities (company, product, market).
- **Event-level:** identify events (earnings, M&A, regulatory) and their sentiment.
- **Temporal:** track sentiment changes over time.

## 22.3 Worked Example: Earnings Call Sentiment

**Setup:** predict next-day stock returns from earnings call transcripts.

**Pipeline:**
1. Download 10,000 earnings call transcripts (2015–2023).
2. Preprocess: remove boilerplate, segment into speaker turns.
3. Fine-tune FinBERT on labeled data (positive/negative/neutral sentences).
4. Score each call: average sentiment of management discussion + Q&A.
5. Compute IC with next-day returns.

**Results:**
- IC: 0.025 — statistically significant but modest.
- Long-short portfolio: 8% annualized return, Sharpe 1.1.
- Sentiment is most predictive for **small-cap and mid-cap** stocks with less analyst coverage.

## 22.4 Alternative Data Integration

### 22.4.1 Data vendors

- **Satellite:** Planet Labs, Maxar, Orbital Insight, RS Metrics.
- **Credit card:** Second Measure, Yodlee, Earnest Analytics.
- **Web scraping:** Thinknum, Quiver Quantitative, Kaggle datasets.
- **Social media:** Sentieo, Bloomberg, RavenPack.
- **Geolocation:** SafeGraph, Placer.ai, Foursquare.

### 22.4.2 Data quality challenges

- **Survivorship bias:** vendors may only provide data for surviving companies.
- **Look-ahead bias:** data may be revised; use point-in-time data.
- **Coverage:** alternative data often covers only large caps or specific sectors.
- **Cost:** high-quality alternative data is expensive ($50k–$500k/year).

### 22.4.3 Alpha decay

Alternative data alpha decays faster than traditional factors as more funds use it. Typical half-life: 6–18 months for widely available data; longer for proprietary or unique data.

## 22.5 Regulatory and Ethical Considerations

- **Material nonpublic information (MNPI):** alternative data may inadvertently capture MNPI — e.g., satellite images of a factory before earnings.
- **Privacy:** credit card and geolocation data raise privacy concerns; comply with GDPR, CCPA.
- **Fairness:** alternative data may proxy for protected characteristics; monitor for disparate impact.
- **Disclosure:** some jurisdictions require disclosure of alternative data use.

## 22.6 Practical Workflow

1. **Identify hypothesis:** what economic mechanism does the data capture?
2. **Evaluate data:** coverage, history, cost, quality, look-ahead bias.
3. **Build pipeline:** acquire, clean, process, and store data.
4. **Feature engineering:** extract predictive features.
5. **Backtest:** evaluate on historical data with walk-forward validation.
6. **Monitor:** track performance, decay, and data quality.
7. **Scale:** if successful, expand coverage or improve pipeline.

## 22.7 References

- López de Prado, M. (2018), *Advines in Financial Machine Learning*, Wiley — alternative data chapter.
- RavenPack, alternative data research.
- Eagle Alpha, alternative data marketplace.
- Financial Times, "Alternative data" special reports.
- Academic papers on satellite imagery and credit card data for stock prediction.
