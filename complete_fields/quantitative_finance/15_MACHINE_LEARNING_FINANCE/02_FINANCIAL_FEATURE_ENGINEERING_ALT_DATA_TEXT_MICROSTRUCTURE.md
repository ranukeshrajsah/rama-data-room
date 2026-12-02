---
title: "15.2 Financial Feature Engineering II: Alternative Data, Text, and Microstructure Features"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/02_FINANCIAL_FEATURE_ENGINEERING_ALT_DATA_TEXT_MICROSTRUCTURE.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.2 Financial Feature Engineering II: Alternative Data, Text, and Microstructure Features

## 1.2.1 Overview and Scope

Chapter 15.1 covered features derived from prices and volumes. This chapter covers the three remaining major families:

1. **Alternative data** — non-market data: fundamentals, macro series, satellite/credit-card/geolocation panel data, supply-chain graphs.
2. **Text and NLP features** — news, filings, social media, transcripts: bag-of-words through transformer embeddings.
3. **Market microstructure features** — order-book imbalance, trade-sign statistics, realized kernels, queue metrics.

The unifying theme is *information arrival*: prices are a sufficient statistic only if markets are efficient; most alpha in modern quant funds comes from acquiring and structuring information before the marginal trader does. Each section gives the mathematical construction, the practical pipeline, and the specific leakage/availability pitfalls.








## 1.2.2 Alternative Data: Fundamentals and Structured Panel Data

### 1.2.2.1 Fundamentals as features

For equity cross-sections, the canonical alternative data are accounting fundamentals from 10-K/10-Q filings (Compustat/FactSet). Raw levels (revenue, assets) are scale-confounded; use ratios and growth rates:

- **Profitability**: ROE $= \text{NI}/\text{equity}$, ROA, gross margin, operating margin, EBITDA margin.
- **Leverage**: debt/equity, net debt/EBITDA, interest coverage.
- **Efficiency**: asset turnover, inventory turnover, days sales outstanding.
- **Growth**: year-over-year and quarter-over-quarter changes in revenue, earnings, book value; accruals $= (\Delta\text{current assets} - \Delta\text{cash}) - (\Delta\text{current liabilities} - \Delta\text{debt}) - \text{depreciation}$.
- **Valuation**: earnings yield $E/P$, book-to-market, sales-to-price, cash-flow-to-price, EV/EBITDA — these are *expected-return* predictors, not risk predictors.

Two structural issues dominate:

**Reporting lag.** Fundamentals for fiscal quarter $q$ are published weeks after quarter end (and later for small caps). The feature timestamp must be the *filing availability date*, not the fiscal period end. Using period-end dates leaks up to ~45 days of returns into "known" fundamentals — a classic backtest killer. Construct an availability table: for each `(ticker, fiscal_period)` store `filing_date`; join fundamentals to prices on `filing_date`, not `period_end`.

**Restatements and point-in-time data.** Vendor databases store the *latest restated* values, which contain information from later revisions. True point-in-time (PIT) databases store every vintage. If only latest-vintage data exist, shrink features toward the cross-sectional mean and avoid features most prone to restatement (goodwill, deferred tax assets).

### 1.2.2.2 Macro and regime features

Macroeconomic series enter as slow-moving regime variables. Standard set: policy rate, 2s10s curve slope, credit spreads (HY OAS, IG OAS), VIX term structure, CPI/PCE inflation, unemployment, payrolls, PMI, dollar index. Transformations:

- **Changes and surprises**: $\Delta x_t$, and $x_t - \mathbb{E}_{t-1}[x_t]$ where the expectation uses only data released before $t$ (e.g., survey consensus or a trailing AR forecast).
- **Regime dummies**: yield-curve inversion, credit-spread percentile, VIX percentile — coarse but robust.
- **Interactions**: sector exposures differ by regime; a gradient-boosted model will discover this if regime variables are included, but explicit interactions (e.g., `HY_spread × asset_beta`) help shallow models.

**Release calendars are mandatory.** Macro data are revised and released on schedules; a "January CPI" value is not knowable on January 1. Maintain a release-date table and timestamp every macro feature by its release time (many releases hit at 8:30 ET — features usable only for decisions after that time).

### 1.2.2.3 Novel panel alternative data

- **Satellite imagery**: parking-lot car counts (Orbital Insight), crop yields, construction activity. Delivered as weekly/monthly panel per location; join to firms via store-location mapping. Features: year-over-year growth in counts, deviation from seasonal pattern.
- **Card transactions**: aggregated consumer spend by merchant category (Second Measure, Yodlee). Feature: same-store-sales growth estimates, merchant-level revenue trends. Privacy thresholds and sampling noise are large; prefer aggregates over long windows.
- **Geolocation/web traffic**: foot-traffic indices, app downloads, web visits (Similarweb). Correlate with same-store sales with ~1-quarter lead.
- **Job postings**: LinkedIn/Indeed counts by firm — leading indicator of growth and of cost pressure.
- **Supply-chain graph**: customer–supplier edges from filings; features propagate along the graph (see Chapter 15.12 on GNNs).

Common pitfalls: short history (5–8 years typical), survivorship in vendor coverage (only large caps are tracked), and revision (vendors restate). Treat alt-data features as *noisy proxies* and down-weight via shrinkage or by including them only in ensemble diversity.

## 1.2.3 Text Features from News, Filings, and Social Media

### 1.2.3.1 Document-level sentiment pipeline

The classical NLP pipeline: tokenization → stopword removal → TF-IDF or BM25 weighting → sentiment lexicon or trained classifier → aggregate to document/entity level → rolling mean over a window.

**Lexicon-based** scores (Loughran–McDonald financial sentiment dictionary is the standard for 10-K/10-Q text; it corrects the known failure of general dictionaries like Harvard-IV on financial negation — e.g., "liability" is negative in general English but routine in finance). Document score:

$$
S(d) = \frac{\sum_{w \in d} \mathrm{tfidf}(w)\, s(w)}{\sum_{w \in d} \mathrm{tfidf}(w)},
$$

where $s(w) \in [-1,1]$ is the lexicon polarity. Aggregate to asset level: for news item mentioning asset $i$ at time $t$ with score $s_{i,t}$, feature is

$$
\mathrm{NEWS}_{i,t}^{(h)} = \frac{\sum_{k=0}^{h-1} w_k\, s_{i,t-k}}{\sum_k w_k},
$$

with decay weights $w_k = \rho^k$, $\rho \approx 0.9$ daily — recent news matters more, but a single extreme headline shouldn't dominate; also include a count feature $N_{i,t}^{(h)}$ (news intensity is itself informative — attention proxy).

**Negation and context.** "not bad" vs. "bad" — lexicons fail on negation and on forward-looking statements ("expects to miss"). Modern pipelines use transformer classifiers (see §1.2.3.3).

### 1.2.3.2 Topic models

Latent Dirichlet Allocation (LDA) models each document $d$ as a mixture $\theta_d \sim \mathrm{Dir}(\alpha)$ over $K$ topics, each topic a distribution $\phi_k$ over vocabulary; the generative story gives posterior topic proportions via collapsed Gibbs sampling or variational inference. For finance, $K \approx 50$–$200$ topics trained on 10-Ks or news corpora yield interpretable themes (litigation, guidance, supply chain, crypto exposure). Features: the document's topic vector, or topic-*intensity* time series per firm (share of filings mentioning a topic, smoothed). Useful downstream: theme momentum — e.g., firms whose filings increasingly mention "AI capex" underperformed/overperformed depending on era.

More modern: BERTopic / neural topic models using embedding clustering; and structural topic models (STM) that condition topics on covariates (firm size, sector).

### 1.2.3.3 Transformer-based text features

Pretrained language models produce contextual embeddings $\mathbf{e}(d) \in \mathbb{R}^{768}$ (or 1024/1536) for each document. For finance:

- **Fine-tuned classifiers**: fine-tune a small transformer (FinBERT, a BERT variant pretrained on financial corpora) on labeled earnings-call sentiment or news impact data; output $p(\text{positive})$.
- **Embedding features**: average token embeddings over a document, then reduce to 20–50 dims via PCA; feed to downstream model. Works for clustering peers and measuring textual similarity.
- **Zero-shot LLM features**: prompt a large LLM to score documents on custom dimensions (risk tone, guidance specificity, management confidence). Cost and reproducibility are concerns; cache results and version the prompt.

**Look-ahead trap**: transformer models pretrained on data through 2023 contain information about the backtest period ("GPT-4 knows the 2022 crypto crash"). For rigorous backtests, either use models trained strictly before the test window, or treat text embeddings as research-grade signals and validate on post-training data.

### 1.2.3.4 Earnings calls and filings specifics

Earnings-call transcripts have Q&A sections where sentiment is sharper than prepared remarks. Features: sentiment of management answers vs. analyst questions, specificity of guidance (numeric vs. vague — measurable via count of forward numbers), and "linguistic complexity" (fog index, unreadability) which correlates with obfuscation around bad news.

## 1.2.4 Market Microstructure Features

Microstructure features exploit the *order flow* rather than the price path. They are the highest-frequency, shortest-horizon signals — typically predictive over seconds to minutes, but also useful as daily risk features (informed trading probability, liquidity fragility).

### 1.2.4.1 Order-book imbalance

For a limit order book with best bid/ask prices $b_t, a_t$ and displayed sizes $q^b_t, q^a_t$ at the top level (or aggregated over $k$ levels):

$$
\mathrm{OBI}_t = \frac{q^b_t - q^a_t}{q^b_t + q^a_t} \in [-1, 1].
$$

Multi-level version weights by distance from mid: $\mathrm{OBI}_t^{(k)} = \frac{\sum_{j=1}^{k} w_j q^b_{t,j} - \sum_j w_j q^a_{t,j}}{\sum_j w_j (q^b_{t,j} + q^a_{t,j})}$ with $w_j$ decaying in ticks. Empirically, OBI predicts short-horizon price moves with $R^2 \approx 0.6$–$0.8$ at the best-quote level for liquid futures/equities (Cont, Kukanov, Stoikov 2014).

**Queue-reactive features**: order arrival rates $\lambda^b, \lambda^a$, cancellation rates, and the imbalance in *flow* (not just state): $\frac{\lambda^b - \lambda^a}{\lambda^b + \lambda^a}$. These lead OBI because flow imbalance precedes book movement.

### 1.2.4.2 Trade-sign and order-flow toxicity

Classify each trade as buyer- or seller-initiated via the Lee–Ready algorithm (compare trade price to quote midpoint; tick test for ties) or the modern Ellis–Michaely–O'Hara / bulk-volume classification for trade-only data. Signed order flow:

$$
OF_t = \sum_{i \in \text{trades in window}} q_i \cdot \mathrm{sign}_i,
$$

where $q_i$ is trade size. **Order-flow imbalance** over window $\tau$: $OFI_\tau = \sum_i \epsilon_i q_i$, $\epsilon_i = \pm 1$. Cont–Kukanov–Stoikov show price changes over short intervals are approximately linear in OFI: $\Delta P \approx \lambda \cdot OFI + \text{noise}$.

**VPIN** (Volume-Synchronized Probability of Informed Trading, Easley–López de Prado–O'Hara): bucket volume into equal-volume buckets, compute buy/sell imbalance $V_\tau^B - V_\tau^S$ per bucket, then

$$
\mathrm{VPIN}_t = \frac{1}{n}\sum_{\tau = t-n+1}^{t} \frac{|V_\tau^B - V_\tau^S|}{V_\tau},
$$

with $n = 50$ buckets typical. High VPIN precedes volatility spikes and flash-crash-like events; used both as a signal and as a *risk-off* feature. Caveats: bucket size must adapt to volume regime; classification errors in bulk data bias VPIN.

### 1.2.4.3 Realized kernels and jump-robust estimators

Tick data are contaminated by microstructure noise (bid–ask bounce). Realized variance $RV$ is biased upward at ultra-high frequency; the **realized kernel** (Barndorff-Nielsen et al.) applies a kernel-weighted autocovariance correction:

$$
RK_t = \sum_{h=-H}^{H} k\!\left(\frac{h}{H+1}\right) \Gamma_{t,h}, \qquad
\Gamma_{t,h} = \sum_{j} r_{t,j}\, r_{t,j-h},
$$

with Bartlett or Parzen kernel $k$ and bandwidth $H$ growing with sample size. Simpler practical alternative: **two-scale realized variance** (Zhang–Mykland–Aït-Sahalia) averages RV over sparse subsamples.

**Jump detection**: bipower variation $BV_t = \frac{\pi}{2}\sum_j |r_{t,j}||r_{t,j-1}|$ is robust to jumps; the ratio $RV_t/BV_t - 1$ estimates the jump contribution. Features: jump-robust volatility, jump intensity, and signed jump variation.

### 1.2.4.4 Additional microstructure features

- **Spread**: quoted spread $(a_t - b_t)/m_t$ (relative to mid $m_t$), effective spread $2|P_t - m_{t-1}|/m_{t-1}$, and their rolling means/percentiles.
- **Depth**: total visible size within $x$ bps of mid; depth imbalance.
- **Trade size distribution**: mean/median trade size, fraction of volume in odd lots, large-trade indicator frequency.
- **Autocorrelation of returns**: $\mathrm{corr}(r_{t,i}, r_{t,i-1})$ at tick level — strongly negative for liquid names (bid–ask bounce), informative about trading costs.
- **Kyle's lambda**: regression coefficient of price change on signed volume, $\Delta P_t = \lambda\, OFI_t + e_t$ — price impact per unit flow; a direct measure of adverse selection.

## 1.2.5 Feature Assembly, Alignment, and Storage

Combining these families requires care:

1. **Timestamps**: store every observation with exchange timestamp (not receipt time); for news/text, use *first-publication* time. When merging, use **as-of joins**: a feature value is visible to the model only if its timestamp ≤ decision time.
2. **Frequency harmonization**: tick → 1s/1min bars → daily features. Use proper sampling (last price in interval, VWAP, sum of volume) and carry forward only short gaps.
3. **Missingness semantics**: missing fundamentals = not yet filed (carry last value, flag staleness in days); missing news = zero count (not NaN). Encode staleness explicitly: `days_since_filing`, `days_since_last_news` are features themselves.
4. **Cross-sectional alignment**: for daily equity models, build a panel where every feature exists for every stock-date or is explicitly missing; vectorized backends (pandas `merge_asof`, Polars `join_asof`) handle this efficiently.

## 1.2.6 Worked Example: Multi-Source Feature Set for a Daily Equity Model

Universe: 800 US equities, 2015–2024. Decision time: 15:55 ET (5 minutes before close). Target: next-day open-to-open return.

**Feature groups**:

| Group | Features (examples) | Source |
|---|---|---|
| Price/volume | Ch. 15.1 set (~40) | Bars |
| Microstructure daily aggregates | mean OBI, VPIN avg, effective spread mean, Kyle lambda | Tick/L2 archive |
| Fundamentals | 15 ratios + growth + accruals, PIT-joined | Compustat PIT |
| Macro | 12 series, changes + percentile ranks | FRED, release calendar |
| News | sentiment 1d/5d decay, article count, Loughran-McDonald tone | News archive |
| Filings text | 10-Q sentiment, topic vector (top 10 topics), fog index | EDGAR |
| Alt panel | web-traffic YoY, card-spend growth | Vendor |

**Validation step**: compute per-feature cross-sectional IC and, crucially, *information coefficient by vintage* — recompute fundamentals IC using only data that were actually available at each historical date. A feature whose IC collapses under PIT joining was leaking.

**Final matrix**: ~800 stocks × ~2,500 days × ~120 features ≈ 240M cells — store sparse (many alt-data cells empty) in Parquet partitioned by year; feature computation in a DAG (e.g., `featuretools`, custom Spark/Polars jobs) with unit tests on synthetic data.

## 1.2.7 Pitfalls Checklist

- Publication/filing/release timestamps before period timestamps.
- Vendor restatements: prefer PIT databases.
- News sentiment trained on post-period data: check pretraining cutoffs.
- Microstructure features at daily frequency: aggregate carefully; VPIN bucket size must be recalibrated per regime.
- Alt-data survivorship: vendor coverage is biased toward large caps.
- Feature count explosion: ~120 well-chosen features beat ~1,000 noisy ones; screen by IC and redundancy.

## 1.2.8 References

- Cont, R., Kukanov, A., and Stoikov, S. (2014), "The Price Impact of Order Book Events," *Journal of Financial Econometrics*.
- Easley, D., López de Prado, M., and O'Hara, M. (2012), "Flow Toxicity and Liquidity in a High-frequency World," *Review of Financial Studies*.
- Loughran, T. and McDonald, B. (2011), "When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks," *Journal of Finance*.
- Barndorff-Nielsen, O. E. et al. (2008), "Designing Realized Kernels to Measure the Ex-Post Variation of Equity Prices in the Presence of Noise," *Econometrica*.
- Zhang, L., Mykland, P. A., and Aït-Sahalia, Y. (2005), "A Tale of Two Time Scales," *Journal of the American Statistical Association*.
- Kelly, B. and Xiu, D. (2023), "Financial Machine Learning," *Foundations and Trends in Finance* — comprehensive survey of feature sources.
- Blei, D. M., Ng, A. Y., and Jordan, M. I. (2003), "Latent Dirichlet Allocation," *Journal of Machine Learning Research*.
