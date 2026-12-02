---
id: nlp-08
title: "Text Classification: From Naive Bayes to Transformers"
domain: natural_language_processing
subdomain: text_classification
abstract: "Text classification assigns documents or text spans to categories — sentiment, topic, intent, spam, language ID, and hundreds of domain-specific tasks. This treatise covers classical methods (Naive Bayes, logistic regression, SVMs), feature engineering (bag-of-words, TF-IDF, n-grams), neural approaches (CNNs, RNNs, transformers), few-shot and zero-shot classification with LLMs, multi-label and hierarchical classification, evaluation metrics, and real-world deployment concerns."
keywords: [text classification, sentiment analysis, topic classification, TF-IDF, Naive Bayes, transformer classification, multi-label, few-shot, intent classification, spam detection]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Jurafsky & Martin SLP ch. 4-6, Manning & Schutze ch. 3, Joulin et al. 2017 fastText, Devlin et al. 2019 BERT, Zhang et al. 2015 character-level CNN]
evidence_class: widely_accepted_practice
related: [nlp-02, nlp-05, nlp-09]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/08_text_classification.md
document_type: document
last_reviewed: 2026-11-25
---

# Text Classification: From Naive Bayes to Transformers





## 1. The Task

Text classification assigns text to one or more categories: spam/not-spam, positive/negative review, news topic, user intent, language identification, content moderation. It is the most commercially deployed NLP task — every search engine, email filter, content moderator, and recommender system relies on it. The task is formally: given document d and label set L = {l₁, ..., lₖ}, predict argmax P(lᵢ|d).

Variants: binary, multi-class (k>2), multi-label (text belongs to multiple classes simultaneously), hierarchical (classify at multiple levels — e.g., product taxonomy), and ordinal (labels have order — star ratings).

## 2. Classical Methods

### 2.1 Bag-of-words and TF-IDF

The dominant representation for decades: represent document as vector of word counts, weighted by TF-IDF (term frequency × inverse document frequency — rewards terms frequent in this doc but rare across corpus). N-grams extend to word pairs/triples capturing local context ('not good' ≠ 'good'). Limitations: no word order, no semantics ('good' and 'great' unrelated), vocabulary explosion.

### 2.2 Generative classifiers: Naive Bayes

Multinomial Naive Bayes: P(d|c) = ∏ P(wᵢ|c), P(c) class prior. Assumes word independence — crude but surprisingly effective, especially with small data. Bernoulli NB uses presence/absence. Complement NB handles class imbalance. Still a strong baseline for text classification (fast, works with few examples).

### 2.3 Discriminative classifiers

- **Logistic regression**: linear model on TF-IDF features — interpretable, fast, strong baseline.
- **Linear SVMs**: often best classical performer on text (Joachims 1998 showed SVMs excel on high-dimensional sparse data).
- **Random forests/gradient boosting**: on engineered features.
- **k-NN**: similarity-based, rarely used at scale.

Classical methods remain competitive for narrow domains with limited data; they require less compute and are interpretable.

### 2.4 Feature engineering tricks

Character n-grams (capture morphology, robust to typos), word n-grams, POS tags, sentiment lexicons (VADER, SentiWordNet), readability scores, domain-specific gazetteers. Feature selection (chi-squared, mutual information, L1 regularization) combats high dimensionality.

## 3. Neural Approaches

### 3.1 CNNs

Kim (2014) showed CNNs excel at text classification: convolve over word embeddings with multiple filter sizes (2,3,4-grams effectively), max-pool, classify. Captures local patterns; fast training; was state-of-art ~2014-2015.

### 3.2 RNNs/LSTMs

Sequential models read text left-to-right — capture order and long-range dependencies. Variants: bidirectional LSTM, attention pooling. Slower than CNNs but handle longer context. LSTM classifiers were standard ~2015-2018.

### 3.3 Transformer classifiers

BERT/RoBERTa encoder + [CLS] token classification head — current dominant approach:

- Pretrained representations capture semantics, syntax, context.
- Fine-tune on labeled data — often 5-20% relative improvement over classical on benchmarks.
- Handles long documents via hierarchical models or long-context transformers.

Sentence-transformer models (SBERT) produce sentence embeddings for classification via cosine similarity — enables zero-shot/few-shot without fine-tuning.

### 3.4 SetFit and few-shot methods

SetFit: fine-tune sentence transformers on small labeled sets (10-100 examples) using contrastive learning — achieves near-full-data performance with minimal labels. Critical for low-resource domains.

## 4. Zero-Shot and Few-Shot Classification

LLMs enable classification without task-specific training:

- **Prompting**: 'Classify this review as positive or negative: ...' — frontier models perform well on common categories.
- **Embedding similarity**: encode text and class descriptions, classify by nearest centroid — truly zero-shot.
- **Instruction-tuned models**: follow classification instructions in natural language.
- **LLM-as-judge**: use LLM to label data for training smaller models (distillation).

Advantages: no annotation cost, handles novel categories instantly, natural language label descriptions. Disadvantages: cost per inference, inconsistency, hallucination risk on edge cases, privacy (sending data to API).

## 5. Real-World Classification Tasks

- **Sentiment analysis**: polarity (pos/neg/neutral), aspect-based (sentiment toward specific features — 'battery life is great but screen is dim'), emotion detection (Ekman 6 emotions, Plutchik wheel), stance detection. Sarcasm and negation remain hard.
- **Topic classification**: news categories, document routing.
- **Intent classification**: user goals in chatbots/voice assistants — 'book flight' vs. 'check weather'. Often paired with slot filling for task-oriented dialogue.
- **Spam/phishing detection**: adversarial — spammers adapt; needs continuous retraining.
- **Content moderation**: toxicity, hate speech, CSAM detection — high stakes, requires careful evaluation for bias against protected groups.
- **Language identification**: which language is this text? fastText LID, CLD3 — essential preprocessing step.
- **Authorship attribution**: who wrote this? Stylometry — forensic and academic applications.
- **Duplicate detection**: near-duplicate documents via embeddings + similarity thresholds.

## 6. Evaluation

- **Accuracy**: misleading with class imbalance.
- **Precision/Recall/F1**: per-class and macro/micro/weighted averages. Macro-F1 treats all classes equally — important for imbalanced multi-class.
- **ROC-AUC / PR-AUC**: threshold-independent evaluation.
- **Confusion matrix**: identify systematic errors.
- **Calibration**: predicted probabilities match true frequencies — important for downstream decisions.
- **Human evaluation**: for subjective tasks (sentiment, toxicity) — inter-annotator agreement (Cohen's kappa, Krippendorff's alpha) sets ceiling.

## 7. Deployment Concerns

- **Class imbalance**: spam, fraud, rare diseases — use class weights, oversampling, threshold tuning, or focal loss.
- **Concept drift**: language and categories evolve — 'covid' wasn't a category in 2019; retraining pipelines needed.
- **Adversarial robustness**: attackers craft inputs to evade classifiers — adversarial training, ensemble methods.
- **Bias and fairness**: toxicity classifiers flag dialects (African American English flagged as more toxic — Sap et al. 2019); demographic parity audits needed.
- **Latency/cost**: transformer inference expensive at scale — distill to smaller models, use classical methods where sufficient.
- **Interpretability**: regulatory requirements (GDPR, healthcare) may require explainable predictions — LIME, SHAP, attention visualization (though attention ≠ explanation).

## 8. Open Problems

- **Fine-grained categories**: distinguishing subtle categories (e.g., 100+ product types) — hierarchical classification, label descriptions help.
- **Multi-modal classification**: text + image + metadata jointly.
- **Explainability**: why did the classifier choose this label?
- **Continual learning**: update models without catastrophic forgetting.
- **Privacy**: federated learning for sensitive text (medical, legal).
- **Cross-lingual transfer**: train on English, apply to low-resource languages — multilingual models help but gap remains.

## 9. Summary

Text classification is NLP's most deployed task: from Naive Bayes on TF-IDF to transformer fine-tuning and LLM prompting. The core trade-offs — accuracy vs. data requirements, interpretability vs. performance, cost vs. quality — drive method selection. Modern practice often combines approaches: LLMs for zero-shot prototyping, fine-tuned transformers for production, classical methods for high-volume low-latency tasks. Persistent challenges include class imbalance, concept drift, bias, and the interpretability gap.

## 10. Deep Dive: Naive Bayes and TF-IDF Mathematics

### 10.1 Multinomial Naive Bayes derivation

Given document d = {w₁, w₂, ..., wₙ} and class c, NB assumes words are generated independently given the class:

P(c|d) ∝ P(c) · ∏ᵢ P(wᵢ|c)

where P(c) is the class prior and P(wᵢ|c) = count(wᵢ in class c docs) / total words in class c docs, with Laplace smoothing to handle unseen words:

P(wᵢ|c) = (count(wᵢ, c) + α) / (total_words_c + α·V)

α=1 (Laplace) or α<1 ( Lidstone). For text classification, features are word counts or TF-IDF weights — NB works with both but performs best with raw counts since the model assumes multinomial generation.

Example: classifying "great movie" as positive vs. negative:
- P(pos) = 0.6, P(neg) = 0.4 (prior from training data).
- P("great"|pos) = 0.02, P("movie"|pos) = 0.05; P("great"|neg) = 0.005, P("movie"|neg) = 0.03.
- Score_pos = 0.6 · 0.02 · 0.05 = 0.0006; Score_neg = 0.4 · 0.005 · 0.03 = 0.00006 → predict positive.

NB fails when the independence assumption is badly violated — e.g., "not good" where "not" and "good" are strongly dependent. Despite this, NB remains a strong baseline for short texts and low-resource settings.

### 10.2 TF-IDF weighting

Term frequency-inverse document frequency:

TF-IDF(t, d) = tf(t,d) · log(N / df(t))

- tf(t,d) = count of term t in document d (or normalized variants).
- df(t) = number of documents containing t.
- N = total documents.

Intuition: "the" appears in every document → df ≈ N → IDF ≈ 0 → weight ≈ 0 (correctly ignored). "photosynthesis" appears in few biology docs → high IDF → high weight (informative). Sublinear TF variants (1 + log tf) prevent long documents from dominating.

TF-IDF is sparse, high-dimensional (vocab size ~10⁴-10⁶), and works well with linear models (logistic regression, SVM). Its limitation: no semantic similarity — "good" and "great" are orthogonal dimensions despite similar meaning.

### 10.3 BM25 — the probabilistic retrieval model

BM25 (Robertson & Zaragoza 2009) is the ranking function behind Elasticsearch/Lucene:

score(d, q) = Σ_{t∈q} IDF(t) · (tf(t,d)·(k₁+1)) / (tf(t,d) + k₁·(1−b+b·|d|/avgdl))

with k₁≈1.2 (term frequency saturation) and b≈0.75 (document length normalization). BM25 outperforms TF-IDF for retrieval because it saturates term frequency (a term appearing 10× isn't 10× more important than 5×) and normalizes for document length.

## 11. Deep Dive: Transformer Fine-Tuning for Classification

### 11.1 Architecture

Modern text classification uses a pretrained encoder (BERT, RoBERTa, DeBERTa) + classification head:

1. Input: [CLS] + tokens + [SEP].
2. Encoder produces contextual embeddings for all positions.
3. [CLS] embedding (or mean-pooling over tokens) → linear layer → softmax over classes.

Training: fine-tune all parameters on labeled data with cross-entropy loss. Typical recipe: 2-4 epochs, learning rate 2e-5 (much smaller than pretraining's 1e-4), batch size 16-32, warmup 10% of steps.

### 11.2 Why pretraining helps

The pretrained encoder already knows syntax, semantics, and common-sense associations from its pretraining corpus. Fine-tuning on 1k labeled examples adapts these representations to the specific classification task — often matching or exceeding models trained from scratch on 100k+ examples. This is **transfer learning**: knowledge from general text understanding transfers to specific classification.

### 11.3 Practical variants

- **Frozen encoder + trained head**: freeze BERT weights, train only classification head — faster, less overfitting, but lower ceiling.
- **Adapter layers**: insert small trainable modules between frozen layers — parameter-efficient fine-tuning (PEFT).
- **Prompt-based**: reformulate classification as text generation ("Classify: [text] → [label]") — enables zero/few-shot with instruction-tuned models.
- **SetFit**: contrastive fine-tuning of sentence transformers on small labeled sets — trains the encoder to bring same-class examples together and push different-class apart; achieves near-full-data performance with 10-100 examples.

## 12. Deep Dive: Multi-Label and Hierarchical Classification

### 12.1 Multi-label classification

When documents can belong to multiple classes simultaneously (a news article tagged with both "politics" and "economy"), the problem changes:

- Output: independent sigmoid per class (not softmax) — P(cᵢ=1|d) for each class.
- Loss: binary cross-entropy summed over classes.
- Threshold tuning: default 0.5 threshold may be suboptimal — tune per-class thresholds on validation data.
- Evaluation: micro-F1 (global TP/FP/FN), macro-F1 (per-class average), subset accuracy (all labels correct).

### 12.2 Hierarchical classification

When classes form a tree (product taxonomy: Electronics > Phones > Smartphones), predictions should respect hierarchy:

- **Local classifiers**: train one classifier per level — errors propagate down.
- **Global classifiers**: single model predicts full path — may produce inconsistent paths (predict "Phones" but not "Electronics").
- **Hierarchy-aware loss**: penalize predictions inconsistent with tree structure.
- **Label embeddings**: encode hierarchy structure into label representations.

Hierarchical classification is common in e-commerce (product categorization), biomedical (MeSH terms), and content moderation (policy categories).

## 13. Deep Dive: Real-World Classification Pipelines

### 13.1 Spam detection pipeline

1. **Feature extraction**: TF-IDF on subject+body, character n-grams (catch obfuscation), sender reputation, URL features, header analysis.
2. **Classifier**: gradient-boosted trees or logistic regression on features — fast, interpretable.
3. **Ensemble**: combine multiple classifiers + rules + blacklists.
4. **Feedback loop**: user marks spam/not-spam → retrain daily.
5. **Adversarial robustness**: spammers evolve — need continuous monitoring, adversarial training, honeypots.

Modern spam filters (Gmail, Outlook) use deep learning on top of classical features — transformer models classify email content, but the system also uses sender reputation, link analysis, and user feedback signals.

### 13.2 Content moderation pipeline

1. **Multi-stage**: cheap filters first (hash matching for known CSAM, simple keyword rules), then ML classifiers (toxicity, hate speech, violence), then human review for edge cases.
2. **Bias auditing**: toxicity classifiers show demographic bias (African American English flagged as more toxic — Sap et al. 2019); need dialect-aware evaluation.
3. **Threshold calibration**: high precision for auto-removal, high recall for human review queue.
4. **Adversarial attacks**: users evade detection via misspellings, emojis, coded language — need robust models + continuous updates.

### 13.3 Intent classification in dialogue systems

Task-oriented dialogue: user says "I need to book a flight to Paris next Friday" → intent=book_flight, slots={destination:Paris, date:next Friday}. Modern approach: fine-tuned transformer for intent + slot filling (joint model) or LLM-based extraction. Key challenges: out-of-scope intents, multi-intent utterances, code-switching.

## 14. Deep Dive: Evaluation Metrics Deep Dive

### 14.1 The confusion matrix

For binary classification:

| | Predicted + | Predicted − |
|---|---|---|
| Actual + | TP | FN |
| Actual − | FP | TN |

- Precision = TP/(TP+FP) — of predicted positives, how many are correct?
- Recall = TP/(TP+FN) — of actual positives, how many did we find?
- F1 = 2·P·R/(P+R) — harmonic mean.
- Accuracy = (TP+TN)/(TP+FP+TN+FN) — misleading with imbalance.

### 14.2 Macro vs. micro vs. weighted

For multi-class:

- **Micro-F1**: aggregate TP/FP/FN across all classes — dominated by majority classes.
- **Macro-F1**: average per-class F1 — treats all classes equally; important for imbalanced data.
- **Weighted-F1**: per-class F1 weighted by class frequency — between micro and macro.

For imbalanced classification (rare disease detection, fraud), macro-F1 or balanced accuracy is more informative than accuracy.

### 14.3 Calibration

Predicted probabilities should match true frequencies: if the model says "80% confident" on 100 examples, ~80 should be positive. Calibration matters for downstream decisions (threshold setting, risk scoring). Methods: temperature scaling, Platt scaling, isotonic regression. Modern neural networks are often overconfident — calibration is an active research area.

## 15. Deep Dive: Exercises

1. **NB computation.** Compute Multinomial NB prediction for "excellent service and great food" with classes pos/neg. Assume P(pos)=0.5, P(word|pos) values: excellent=0.01, service=0.05, and=0.1, great=0.02, food=0.03; P(word|neg) values: excellent=0.001, service=0.02, and=0.08, great=0.001, food=0.02. Show all steps.

2. **TF-IDF by hand.** Given 3 documents and term "cat" appearing in doc1 twice, doc2 once, doc3 zero times, compute TF-IDF for "cat" in doc1 and doc2.

3. **Multi-label thresholding.** For a 3-class multi-label problem with predicted probabilities [0.6, 0.4, 0.7], which labels are predicted at threshold 0.5? How would you tune thresholds if class 2 is rare?

4. **Fine-tuning recipe.** For fine-tuning BERT-base on 5k labeled examples for sentiment classification, specify: learning rate, batch size, epochs, warmup steps, weight decay. Justify each choice.

5. **Bias audit design.** Design an evaluation to test whether a toxicity classifier is biased against African American English. What datasets would you use? What metrics?

## 16. Deep Dive: Landmark Classification Systems

| System | Year | Method | Domain |
|--------|------|--------|--------|
| **Naive Bayes email filter** | 1990s | NB on word counts | Spam detection |
| **SpamAssassin** | 2001 | Rule-based + Bayesian | Email spam |
| **Joachims SVM** | 1998 | Linear SVM on TF-IDF | Text categorization theory |
| **Kim CNN** | 2014 | CNN on word embeddings | Sentence classification |
| **fastText** | 2016 | Bag of n-grams + linear | Language ID, sentiment |
| **BERT fine-tuning** | 2019 | Pretrained transformer | GLUE tasks |
| **SetFit** | 2022 | Contrastive sentence embeddings | Few-shot classification |
| **GPT-4 zero-shot** | 2023 | LLM prompting | General classification |

## 17. Deep Dive: Text Classification in Practice

### 17.1 Choosing the right approach

Decision framework for classification tasks:

| Scenario | Recommended approach |
|----------|---------------------|
| <100 labeled examples | LLM prompting or SetFit |
| 100-10k examples | Fine-tuned transformer (BERT/RoBERTa) |
| >10k examples, simple task | TF-IDF + logistic regression/SVM |
| High-volume, low-latency | Classical methods or distilled model |
| Novel categories | LLM zero-shot or few-shot |
| Domain-specific jargon | Domain-adapted model or few-shot LLM |
| Interpretability required | Logistic regression on TF-IDF + LIME |

### 17.2 Common pitfalls

- **Training on test distribution**: models trained on clean data fail on messy real-world input.
- **Ignoring class imbalance**: 99% accuracy can mean predicting majority class always.
- **Single threshold**: default 0.5 threshold may be suboptimal — tune on validation.
- **No calibration**: predicted probabilities overconfident — temperature scaling helps.
- **Concept drift**: categories evolve — "covid" wasn't a topic in 2019.

### 17.3 Monitoring and maintenance

Production classifiers need: prediction logging (input + output + confidence), drift detection (input distribution changes), performance monitoring (sample human labels periodically), and retraining pipelines (automated or scheduled). Without monitoring, accuracy degrades silently as language and categories evolve.

## 18. Deep Dive: Formal Foundations

### 18.1 Generative vs. discriminative models

Classical text classification splits into two statistical traditions. **Generative** models such as Naive Bayes learn the class-conditional distribution $P(x \mid y)$ and prior $P(y)$, then apply Bayes' rule:

$$P(y \mid x) = \frac{P(y)\,P(x \mid y)}{P(x)} \propto P(y)\prod_{i=1}^{n} P(x_i \mid y)$$

under the conditional-independence assumption. The independence assumption is almost always false for text — words in a document are strongly correlated — yet NB often works well because the errors can cancel out, and it is extremely sample-efficient.

**Discriminative** models such as logistic regression and SVMs model $P(y \mid x)$ directly, optimizing the decision boundary rather than the data distribution. They typically achieve higher accuracy when enough labeled data exists but can overfit on tiny datasets. The modern transformer fine-tuning paradigm sits squarely on the discriminative side: a pretrained encoder produces contextual embeddings $h = f_\theta(x)$ and a linear head predicts $P(y \mid x) = \mathrm{softmax}(W h + b)$.

### 18.2 Naive Bayes estimation with smoothing

Maximum-likelihood estimates of $P(x_i = v \mid y)$ are zero whenever a word never appeared in training for class $y$, which would zero out the entire posterior for any document containing an unseen word. Laplace (add-one) smoothing fixes this:

$$\hat{P}(x_i = v \mid y) = \frac{\mathrm{count}(v, y) + \alpha}{\mathrm{count}(y) + \alpha |V|}$$

where $|V|$ is the vocabulary size and $\alpha$ is typically 1. For the log-posterior, this contributes a term $\sum_i \log \hat{P}(x_i \mid y)$; in practice, one precomputes per-class log-priors $\log \hat{P}(y) = \log(\mathrm{count}(y)/N)$ and per-class-per-term log-probabilities, then classifies by summing lookups — an $O(|x| \cdot K)$ operation for $K$ classes.

**Worked example.** Suppose training contains 100 spam and 900 ham messages. A message contains the words `free`, `money`, `winner` with counts $\mathrm{count}(\text{free}, \text{spam})=80$, $\mathrm{count}(\text{free})=100$. With $|V|=10{,}000$ and $\alpha=1$: $\hat{P}(\text{free}\mid\text{spam}) \approx 81/10100 \approx 0.008$, versus $\hat{P}(\text{free}\mid\text{ham})$ much smaller. The log-ratio accumulates across all terms, and the prior term $\log(100/1000) = -\log 10$ penalizes spam once — a reminder that strong lexical evidence must overcome the class prior.

### 18.3 Logistic regression: objective and gradient

For binary classification with $p = \sigma(w^\top \phi(x) + b)$ and label $y \in \{0,1\}$, the regularized negative log-likelihood is

$$\mathcal{L}(w) = -\big[y \log p + (1-y)\log(1-p)\big] + \frac{\lambda}{2}\|w\|^2.$$

Because $\partial p / \partial z = p(1-p)$ where $z = w^\top\phi(x)+b$, the gradient simplifies beautifully:

$$\frac{\partial \mathcal{L}}{\partial w} = (p - y)\,\phi(x) + \lambda w.$$

Each update moves the weights opposite to the signed prediction error — a perceptron-like rule with smooth probabilities. For multi-class problems, softmax regression replaces $p$ with $p_k = e^{z_k}/\sum_j e^{z_j}$ and the gradient becomes $(p - y_{\text{onehot}}) \otimes \phi(x)$ per class. Stochastic gradient descent with mini-batches is the standard optimizer; convergence to a global optimum is guaranteed for convex logistic loss, though in practice early stopping acts as implicit regularization.

### 18.4 Capacity, regularization, and generalization

A linear classifier over $d$ features has VC dimension $d+1$, meaning it can shatter any $d+1$ points in general position — capacity grows linearly with feature count. TF-IDF vectors live in $|V| \approx 10^4$–$10^6$ dimensions, so unregularized linear models can memorize training data. Remedies, in order of increasing sophistication: (1) L2 regularization shrinking weights toward zero; (2) feature selection / $\chi^2$ or mutual-information filtering; (3) dimensionality reduction via truncated SVD (LSA); (4) early stopping on validation loss; (5) ensembling to reduce variance. Deep models invert the trade-off — a transformer has effectively unlimited capacity relative to typical dataset sizes, so generalization depends on pretraining, dropout, weight decay, and fine-tuning on small learning rates.

### 18.5 Probability calibration

Raw softmax outputs are often poorly calibrated: a model may report 0.9 confidence while being correct only 70% of the time at that confidence level. **Expected Calibration Error (ECE)** measures this by binning predictions by confidence and averaging $|\mathrm{accuracy} - \mathrm{confidence}|$ per bin. The standard post-hoc fix is **temperature scaling**: divide logits by a scalar $T > 0$ learned on a held-out calibration set, $\hat{p} = \mathrm{softmax}(z/T)$. $T=1$ is unchanged; $T>1$ softens overconfident distributions. Isotonic regression and Platt scaling offer non-parametric alternatives when enough calibration data exists. Calibration matters whenever probabilities drive downstream decisions — abstention thresholds, human-escalation rules, or risk-weighted routing.

### 18.6 Exercises

1. **Naive Bayes by hand.** Given a two-class toy corpus with vocabulary `{good, bad, movie}` and Laplace $\alpha=1$, compute the predicted class for the document `good movie good` and show the log-posterior computation.
2. **Gradient check.** For logistic regression with a single feature $x=2$, label $y=1$, weights $w=0.5$, $b=0$: compute $p$, the loss, and $\partial\mathcal{L}/\partial w$. Verify that one gradient step with learning rate 0.1 reduces the loss.
3. **ECE computation.** Ten predictions with confidences and correctness are given in a table; bin them into [0.5,0.7) and [0.7,1.0], compute per-bin accuracy and confidence, and derive ECE.
4. **Calibration vs. accuracy.** Explain why a model can have high accuracy but poor ECE, and describe a scenario where poor calibration is more harmful than poor accuracy.
