---
title: "15.11 Natural Language Processing for Finance: Sentiment, Topic Models, LLMs, Embeddings, and RAG"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/11_NLP_FINANCE_SENTIMENT_TOPIC_MODELS_LLM_EMBEDDINGS_RAG.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.11 Natural Language Processing for Finance: Sentiment, Topic Models, LLMs, Embeddings, and RAG

## 15.11.1 Overview

Financial markets are driven by information, and a large fraction of that information is unstructured text: news articles, earnings calls, SEC filings, analyst reports, social media, central bank communications, and regulatory documents. NLP transforms this text into features that predictive models can use. This chapter covers:

1. **Sentiment analysis**: classical lexicon methods to transformer-based classifiers.
2. **Topic models**: LDA to neural topic models.
3. **Embeddings**: word, sentence, and document representations.
4. **Large Language Models (LLMs)**: zero-shot classification, fine-tuning, and financial applications.
5. **Retrieval-Augmented Generation (RAG)**: grounding LLMs in financial documents.
6. **Practical pipelines and pitfalls**.

## 15.11.2 Sentiment Analysis

### 15.11.2.1 Lexicon-Based Methods

The simplest approach: score each word by polarity, aggregate over document.

**General lexicons**: Harvard IV-4, VADER (social media), SentiWordNet.
**Financial lexicons**: **Loughran–McDonald (2011)** — the standard for financial text. It corrects critical errors in general lexicons:
- "liability" is negative in general English but routine in finance.
- "tax" is negative generally but neutral in tax disclosures.
- Negation handling: "not good" ≠ "good".

**Document score**:
$$
S(d) = \frac{\sum_{w \in d} \mathrm{tfidf}(w) \cdot s(w)}{\sum_{w \in d} \mathrm{tfidf}(w)},
$$

where $s(w) \in [-1, 1]$ is word polarity. Aggregate to entity level with decay weights for recency.

**Limitations**: no context, no negation, no sarcasm, treats all mentions equally. Works for large-scale screening but misses nuance.

### 15.11.2.2 Machine Learning Classifiers

Train supervised classifiers on labeled financial text:

- **Features**: TF-IDF, bag-of-words, word embeddings.
- **Models**: logistic regression, SVM, naive Bayes, gradient boosting.
- **Labels**: positive/negative/neutral, or impact score (market reaction).

**Financial sentiment datasets**: Financial PhraseBank (Malo et al. 2014), SemEval financial sentiment tasks, proprietary labeled news.

### 15.11.2.3 Transformer-Based Sentiment

Pretrained transformers fine-tuned on financial text:

- **FinBERT**: BERT pretrained on financial corpora, fine-tuned for sentiment.
- **BloombergGPT**: 50B parameter model trained on financial data.
- **General LLMs**: GPT-4, Claude with financial prompts.

**Advantages**: context-aware, handles negation, understands domain terminology.
**Disadvantages**: computationally expensive, may contain look-ahead bias if pretrained on post-period data.

### 15.11.2.4 Aspect-Based Sentiment

Not all sentiment is equal: "revenue grew but margins fell" has mixed signals. **Aspect-based sentiment analysis (ABSA)** extracts sentiment per aspect (revenue, earnings, guidance, risk, etc.). Useful for earnings-call analysis and 10-K section-level sentiment.

## 15.11.3 Topic Models

### 15.11.3.1 Latent Dirichlet Allocation (LDA)

Generative model: each document $d$ is a mixture $\theta_d \sim \mathrm{Dir}(\alpha)$ over $K$ topics; each topic $k$ is a distribution $\phi_k$ over vocabulary. Words are drawn from topics.

**Inference**: collapsed Gibbs sampling or variational inference.
**Financial applications**:
- Identify themes in 10-K filings (litigation, guidance, supply chain).
- Track topic intensity over time per firm/sector.
- Peer grouping by textual similarity.

**Limitations**: bag-of-words (no word order), fixed number of topics, topics may not align with economic concepts.

### 15.11.3.2 Neural Topic Models

- **ProdLDA**, **ETM** (embedding topic model): use word embeddings.
- **BERTopic**: cluster sentence embeddings, then extract topic representations — often more interpretable than LDA.
- **Structural Topic Models (STM)**: condition topics on covariates (firm size, sector, time).

## 15.11.4 Embeddings

### 15.11.4.1 Word Embeddings

- **Word2Vec** (Mikolov et al. 2013): skip-gram/CBOW — learns word vectors from co-occurrence.
- **GloVe**: global matrix factorization.
- **FastText**: subword information — handles out-of-vocabulary.

Financial applications: word similarity ("revenue" ≈ "sales"), analogy ("buy" - "sell" ≈ "long" - "short"), as features for downstream models.

### 15.11.4.2 Sentence/Document Embeddings

- **Sentence-BERT (SBERT)**: siamese BERT for semantic similarity.
- **Universal Sentence Encoder**: multi-task trained.
- **OpenAI embeddings**: `text-embedding-ada-002` etc.

Applications: document clustering, similarity search, retrieval for RAG, feature extraction for predictive models.

### 15.11.5 Large Language Models (LLMs) for Finance

### 15.11.5.1 Zero-Shot Classification

Prompt LLMs to classify text without training:

```
Classify the sentiment of this earnings call excerpt as positive, negative, or neutral.
Consider guidance, risks, and management tone.

Excerpt: "We expect revenue to grow 10-15% driven by strong demand in Asia. However, margin pressure from input costs remains a concern."

Sentiment:
```

**Advantages**: no labeled data needed, handles nuance, customizable prompts.
**Disadvantages**: expensive at scale, non-deterministic, potential look-ahead bias.

### 15.11.5.2 Fine-Tuned LLMs

Fine-tune open-source LLMs (LLaMA, Mistral) on financial tasks:
- Sentiment classification.
- Earnings call summarization.
- Risk factor extraction.
- Numerical reasoning (e.g., "What was revenue growth?").

### 15.11.5.3 Financial LLM Applications

- **Earnings call analysis**: summarize key points, extract guidance, detect tone shifts.
- **10-K/10-Q analysis**: risk factor changes, MD&A sentiment, accounting policy changes.
- **News summarization**: real-time news → structured signals.
- **Regulatory compliance**: detect unusual language in filings, insider trading signals.
- **Chatbots**: financial Q&A, research assistance.

## 15.11.6 Retrieval-Augmented Generation (RAG)

### 15.11.6.1 RAG Architecture

RAG grounds LLM outputs in retrieved documents:

1. **Indexing**: chunk financial documents (filings, reports, transcripts), embed chunks, store in vector database.
2. **Retrieval**: given query, retrieve top-k most similar chunks via embedding similarity.
3. **Generation**: LLM generates answer conditioned on retrieved chunks.

$$
\text{Answer} = \text{LLM}(\text{query}, \text{retrieved\_chunks}).
$$

### 15.11.6.2 Financial RAG Applications

- **Research assistant**: "What did management say about margins in Q3?" → retrieve 10-Q chunks → generate answer with citations.
- **Compliance checking**: "Does this filing violate disclosure rules?" → retrieve relevant regulations + filing text.
- **Due diligence**: aggregate information across filings, news, transcripts.
- **Trading signals**: retrieve relevant news/filings for a stock → LLM extracts sentiment/impact.

### 15.11.6.3 RAG Challenges

- **Chunking strategy**: too small loses context, too large dilutes relevance.
- **Retrieval quality**: embedding similarity may miss semantically relevant but lexically different content.
- **Hallucination**: LLM may generate unsupported claims; need citation verification.
- **Look-ahead bias**: retrieved documents must respect time boundaries for backtesting.

## 15.11.7 Practical NLP Pipeline for Finance

1. **Data collection**: news feeds, EDGAR filings, earnings transcripts, social media (with licensing).
2. **Preprocessing**: entity linking (ticker, company name), deduplication, timestamp normalization.
3. **Feature extraction**:
   - Sentiment scores (lexicon + transformer).
   - Topic vectors (LDA/BERTTopic).
   - Embeddings (SBERT).
   - Custom features (guidance specificity, risk mentions, tone shifts).
4. **Aggregation**: rolling means with decay, cross-sectional normalization.
5. **Validation**: purged CV, check for look-ahead bias in training data.

## 15.11.8 Worked Example: Earnings Call Sentiment Feature

1. **Data**: 500 companies, quarterly earnings calls 2018–2023.
2. **Pipeline**: transcript → Q&A section extraction → FinBERT sentiment → aggregate to firm-quarter score.
3. **Feature**: sentiment change vs. previous quarter, sentiment vs. price reaction divergence.
4. **Validation**: does sentiment predict next-quarter returns? IC = 0.02, significant at 5%.
5. **Integration**: add to cross-sectional model alongside fundamentals.

## 15.11.9 Pitfalls

- **Look-ahead bias**: LLMs pretrained on post-period data contain future information.
- **Entity ambiguity**: "Apple" could be company or fruit; need entity linking.
- **Temporal decay**: news from 6 months ago is less relevant; use decay weights.
- **Regime dependence**: sentiment-return relationship may change over time.
- **Cost**: LLM inference at scale is expensive; cache results, use smaller models for screening.

## 15.11.10 References

- Loughran, T. and McDonald, B. (2011), "When Is a Liability Not a Liability?" *Journal of Finance*.
- Malo, P. et al. (2014), "Good Debt or Bad Debt: Detecting Semantic Orientations in Economic Texts," *Journal of the American Society for Information Science*.
- Blei, D. M., Ng, A. Y., and Jordan, M. I. (2003), "Latent Dirichlet Allocation," *JMLR*.
- Mikolov, T. et al. (2013), "Efficient Estimation of Word Representations in Vector Space," *ICLR Workshop*.
- Reimers, N. and Gurevych, I. (2019), "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks," *EMNLP*.
- Lewis, P. et al. (2020), "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," *NeurIPS* — RAG.
- Wu, S. et al. (2023), "BloombergGPT: A Large Language Model for Finance," *arXiv*.
- Lopez-Lira, A. and Tang, Y. (2023), "Can ChatGPT Forecast Stock Price Movements?" *arXiv*.
