---
title: "19 — Alternative Data and Novel Signals in Quantitative Trading"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/19_Alternative_Data_Novel_Signals.md
document_type: document
last_reviewed: 2026-11-30
---
# 19 — Alternative Data and Novel Signals in Quantitative Trading

## 19.1 The Alternative Data Landscape

Alternative data is non-traditional data used to generate investment
signals: satellite imagery, credit card transactions, web scraping,
social media sentiment, on-chain data, and more. The goal: find
predictive signals before they are reflected in prices.

### 19.1.1 Types of alternative data

- **Web and social media**: news sentiment, social media mentions,
  search trends, app downloads.
- **Satellite and geolocation**: parking lot occupancy, nighttime
  lights, shipping activity, foot traffic.
- **Transaction data**: credit card transactions, e-commerce sales,
  point-of-sale data.
- **On-chain data**: exchange flows, whale movements, network
  metrics, DeFi activity.
- **Government and regulatory**: patent filings, regulatory filings,
  government contracts, lobbying data.
- **IoT and sensor data**: weather data, shipping data, supply chain
  data.

## 19.2 Alternative Data in Practice

### 19.2.1 Data sourcing

Alternative data is typically sourced from:

- **Data vendors**: companies that collect and sell alternative data
  (e.g., Bloomberg, Refinitiv, YipitData, Earnest Analytics).
- **Proprietary collection**: firms collect data directly (e.g., web
  scraping, satellite imagery).
- **Partnerships**: partnerships with data owners (e.g., retailers,
  payment processors, telecom companies).

### 19.2.2 Data processing

Alternative data requires significant processing:

- **Cleaning**: remove noise, outliers, and errors.
- **Normalization**: adjust for scale, seasonality, and other effects.
- **Feature engineering**: transform raw data into predictive features.
- **Validation**: test whether the data actually predicts returns.

### 19.2.3 Signal generation

Alternative data is used to generate signals in several ways:

- **Direct signals**: use the data directly as a trading signal
  (e.g., credit card sales predict earnings).
- **Enhancement signals**: use the data to enhance existing signals
  (e.g., satellite data improves earnings forecasts).
- **Risk signals**: use the data to identify risks (e.g., supply chain
  disruptions, regulatory changes).

## 19.3 Challenges and Pitfalls

### 19.3.1 Data quality

Alternative data is often noisy, incomplete, and biased. Poor data
quality can lead to spurious signals and overfitting.

### 19.3.2 Lookahead bias

Alternative data may be revised or updated after the fact; using
revised data introduces lookahead bias. Point-in-time data is essential.

### 19.3.3 Overfitting

Alternative data is high-dimensional; the risk of overfitting is high.
Regularization, cross-validation, and parsimony are essential.

### 19.3.4 Decay

Alternative data signals decay as more investors discover and exploit
them. The half-life of alternative data signals is typically 1–3 years.

## 19.4 References

- López de Prado, *Advances in Financial Machine Learning*, Wiley,
  2018.
- Dixon, Halperin, Bilokon, "Machine Learning in Finance", Springer,
  2020.
- Gu, Kelly, Xiu, "Empirical asset pricing via machine learning",
  *Review of Financial Studies* 33(5), 2020.
- Harvey, Liu, Zhu, "...and the cross-section of expected returns",
  *Review of Financial Studies* 29(1), 2016.
