---
id: nlp-09
title: "Sentiment Analysis and Opinion Mining"
domain: natural_language_processing
subdomain: sentiment_analysis
abstract: "Sentiment analysis detects and extracts subjective information — opinions, emotions, attitudes — from text. This treatise covers polarity classification, aspect-based sentiment analysis (ABSA), emotion detection, stance detection, sarcasm and negation handling, lexicon-based vs. supervised vs. neural vs. LLM approaches, domain adaptation, multilingual sentiment, and applications in brand monitoring, market research, and social media analytics."
keywords: [sentiment analysis, opinion mining, aspect-based sentiment, emotion detection, stance detection, sarcasm detection, ABSA, polarity classification]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Jurafsky & Martin SLP ch. 23, Liu Bing Sentiment Analysis and Opinion Mining book, Pang & Lee 2008, Rosenthal 2017, Mohammad & Turney 2013]
evidence_class: widely_accepted_practice
related: [nlp-08, nlp-05, nlp-07]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/09_sentiment_analysis.md
document_type: document
last_reviewed: 2026-11-25
---

# Sentiment Analysis and Opinion Mining

## 1. Subjectivity vs. Sentiment

Sentiment analysis (opinion mining) extracts subjective information: attitudes, evaluations, emotions, and opinions toward entities, aspects, or topics. It differs from objective fact extraction — 'The phone has 8GB RAM' is factual; 'The phone is overpriced' is opinion. Subjectivity detection (is this text opinionated?) is a precursor task; sentiment classification (positive/negative/neutral) is the core; fine-grained analysis (aspect, intensity, emotion) extends it.

Applications: brand monitoring, product reviews, market research, political analysis, social media monitoring, customer service analytics, recommendation systems.

## 2. Polarity Classification

The foundational task: given text, predict positive/negative/neutral. Approaches evolved through generations:

### 2.1 Lexicon-based

Use sentiment dictionaries: words tagged with polarity and intensity.

- **SentiWordNet**: WordNet synsets annotated with positivity/negativity/objectivity scores.
- **VADER**: rule-based, tuned for social media — handles intensifiers ('very good'), negation ('not good'), punctuation ('!!!'), and emojis. Still widely used for quick sentiment scoring.
- **AFINN**: manually rated word list (-5 to +5).
- **LIWC**: psychological categories including sentiment.

Lexicon methods: fast, interpretable, no training data needed — but miss context, sarcasm, domain-specific meanings ('sick' = positive in slang, negative literally).

### 2.2 Supervised machine learning

Treat as text classification (see nlp-08): Naive Bayes, SVMs on TF-IDF, then neural models. Requires labeled data; domain-specific (movie reviews ≠ product reviews ≠ tweets). Key datasets: SST (Stanford Sentiment Treebank), IMDB reviews, Yelp, SemEval sentiment tasks.

### 2.3 Deep learning and transformers

CNNs/LSTMs → BERT fine-tuning — current standard. Pretrained language models capture context, negation, and domain adaptation through pretraining. Domain-specific fine-tuning on review corpora still improves over generic models.

### 2.4 LLM-based

Prompt frontier LLMs: 'Analyze the sentiment of this review' — handles nuance, sarcasm, aspect-level without explicit training. Zero-shot works surprisingly well; few-shot examples improve consistency. Costs and consistency issues limit high-volume use; often used for difficult cases or as teacher for distillation.

## 3. Aspect-Based Sentiment Analysis (ABSA)

Fine-grained sentiment: 'The food was excellent but the service was terrible' → food=positive, service=negative. Tasks:

- **Aspect/target extraction**: identify what is being evaluated ('food', 'service', 'battery').
- **Aspect sentiment classification**: polarity toward each aspect.
- **Aspect category detection**: map mentions to categories (food → FOOD#QUALITY).

Datasets: SemEval ABSA tasks (restaurant/laptop domains), MAMS (multi-aspect multi-sentiment). Approaches: sequence labeling for aspect extraction (BIO tags), joint models for aspect+sentiment, transformer-based with aspect-aware attention.

Challenges: implicit aspects ('waited forever' implies service aspect), aspect-sentiment misalignment, multiple aspects in one sentence, domain transfer (restaurant aspects ≠ laptop aspects).

## 4. Emotion Detection

Beyond polarity: detect specific emotions — Ekman's 6 basic emotions (joy, sadness, anger, fear, disgust, surprise), Plutchik's wheel, or dimensional models (valence-arousal-dominance). Distinguish emotion (felt by author) from sentiment (evaluation toward target). Approaches: supervised classifiers on emotion-labeled data (ISEAR, DailyDialog), lexicon methods (NRC Emotion Lexicon, EmoLex), and LLMs (prompted emotion classification works well).

Challenges: emotion vs. sentiment distinction, mixed emotions, cultural variation in emotional expression, sarcasm masking true emotion.

## 5. Stance Detection

Detect author's position toward a target: favor/against/neutral — e.g., stance toward 'universal healthcare' in a tweet. Related to sentiment but target-specific: 'I love this policy' could be positive sentiment but anti-target stance depending on context. SemEval stance tasks established benchmarks. Approaches: supervised classification with target-aware features, transformer models, LLM prompting.

## 6. Hard Problems

### 6.1 Sarcasm and irony

'Great, another meeting' said negatively — requires understanding intent vs. literal meaning. Sarcasm detection: supervised classifiers on sarcasm-labeled data (being sarcastic requires context the text may lack), LLMs handle better via world knowledge but still imperfect. Related: irony, hyperbole, understatement, rhetorical questions.

### 6.2 Negation

'not good' vs. 'good' — negation flips polarity; scope matters ('not only good but great' ≠ negative). Transformers handle local negation well; long-distance negation ('I can't say it's not bad') remains hard.

### 6.3 Domain and genre variation

Sarcasm common in reviews/social media, rare in news. Domain-specific sentiment ('sick beat' in music = positive). Cross-domain transfer degrades — fine-tuning on target domain helps.

### 6.4 Multilingual sentiment

Sentiment expressions are culturally specific — idioms, intensifiers, politeness conventions differ. Multilingual models transfer reasonably; language-specific fine-tuning better. Code-switched text (mixed languages in one sentence — common in social media) is especially hard.

## 7. Applications and Systems

- **Brand monitoring**: track sentiment toward products/companies across social media, reviews, news — real-time dashboards with alerts on sentiment shifts.
- **Market research**: analyze consumer opinions at scale — product development, competitive intelligence.
- **Political analysis**: public opinion tracking, election sentiment.
- **Customer service**: route complaints, detect churn risk, measure satisfaction.
- **Recommendation systems**: sentiment features improve recommendations.
- **Financial analysis**: sentiment from earnings calls, news → stock prediction signals (mixed evidence on predictive power).
- **Healthcare**: patient sentiment in reviews, mental health indicators from language patterns (depression detection — ethically fraught, requires clinical validation).

## 8. Evaluation Challenges

- **Inter-annotator agreement**: sentiment annotation subjective — agreement rates 70-85%; establishes ceiling.
- **Dataset biases**: review datasets skew toward extreme opinions; neutral is underrepresented.
- **Metric choice**: accuracy on balanced test sets; macro-F1 for imbalanced; correlation with human judgments for aspect-level.
- **Adversarial evaluation**: negation, sarcasm, domain shifts — stress-test models.

## 9. Open Problems

- **Fine-grained emotion**: detecting complex emotional states beyond basic categories.
- **Causal sentiment**: why is the author positive/negative? Reason extraction.
- **Temporal sentiment**: how sentiment evolves over time (product reviews, longitudinal social media).
- **Cross-lingual/cross-cultural**: sentiment norms differ across cultures.
- **Explainability**: which words/phrases drove the sentiment prediction?
- **Trustworthiness**: sentiment analysis for mental health, hiring — high-stakes applications require clinical/ethical validation beyond accuracy metrics.

## 10. Summary

Sentiment analysis extracts opinions and emotions from text: polarity classification evolved from lexicons through supervised ML to transformers and LLMs; aspect-based analysis provides fine-grained opinions about specific features; emotion and stance detection extend the task. Persistent challenges — sarcasm, negation, domain variation, cultural differences — keep the field active. Applications span brand monitoring, market research, customer service, and social analytics, with growing attention to ethical deployment in sensitive domains.

## 11. Deep Dive: VADER and Lexicon Methods

### 11.1 VADER's heuristic scoring

VADER (Hutto & Gilbert, 2014) is a rule-based sentiment analyzer tuned for social media. It combines:

- **Lexicon**: ~7,500 words/phrases/emoji/emoticons with human-rated sentiment intensities (-4 to +4).
- **Heuristics**:
  - Intensifiers: "very good" boosts "good" by ~0.293; "extremely" by ~0.5.
  - Negation: "not good" flips "good" — BUT "not bad" is tricky (double negation).
  - Punctuation: "!" boosts, "?" reduces, "..." reduces.
  - Capitalization: ALL CAPS increases intensity.
  - Emoji/emoticons: ":)", "😢" directly contribute sentiment.
  - Degree modifiers: "somewhat", "barely", "absolutely" scale the base score.

The final score is normalized to [-1, +1] via a softmax-like squashing function. VADER correlates well with human judgments on social media text (~0.8 Pearson on its validation set) but fails on sarcasm, complex negation, and domain-specific usage.

### 11.2 When lexicons beat ML

Lexicon methods excel when: (a) no labeled data exists (new domain, low-resource language), (b) interpretability is required (explain which words drove the sentiment), (c) speed matters (VADER processes ~10k docs/sec on CPU vs. ~100/sec for BERT). They fail when context matters — "This movie was bad. I loved every minute" is positive despite "bad" — or when sentiment is implicit ("The battery died after 2 hours" is negative without sentiment words).

### 11.3 Hybrid approaches

Modern systems often combine: lexicon features as inputs to ML classifiers, lexicon scores as one signal among many, or lexicon-based weak supervision for distant learning. The lexicon provides a strong inductive bias — sentiment is often lexically marked — while ML captures context and negation.

## 12. Deep Dive: Aspect-Based Sentiment Analysis

### 12.1 The ABSA pipeline

Given "The food was delicious but the service was slow and the ambience was perfect":

1. **Aspect extraction**: identify aspect terms — "food", "service", "ambience".
2. **Aspect category mapping**: map terms to categories — food→FOOD#QUALITY, service→SERVICE#GENERAL, ambience→AMBIENCE#GENERAL.
3. **Aspect sentiment classification**: food→positive ("delicious"), service→negative ("slow"), ambience→positive ("perfect").
4. **Aspect-level opinion pairs**: (food, positive, "delicious"), (service, negative, "slow"), (ambience, positive, "perfect").

### 12.2 ABSA architectures

- **Sequence labeling**: BIO-tag aspect terms, then classify sentiment per span — simple but loses aspect-category mapping.
- **Joint models**: extract aspects and classify sentiment simultaneously — aspect-aware attention lets sentiment classification focus on aspect-relevant context.
- **Span-based**: enumerate candidate aspect spans, classify each as aspect + sentiment — handles nested/multiple aspects.
- **Prompting**: "Extract aspects and their sentiments from this review" — LLMs handle ABSA well zero-shot.

### 12.3 ABSA challenges

- **Implicit aspects**: "I waited 45 minutes for my food" implies service aspect without naming it.
- **Aspect-sentiment misalignment**: "The food was bad but the service made up for it" — food=negative, service=positive, but "made up for it" could be misattributed.
- **Domain transfer**: restaurant aspects (food, service, ambience) ≠ laptop aspects (battery, screen, keyboard) — need domain-specific models or category-agnostic representations.
- **Multiple opinions per aspect**: "The food was great but overpriced" — food has both positive (quality) and negative (price) aspects.

## 13. Deep Dive: Emotion Detection Frameworks

### 13.1 Categorical vs. dimensional models

**Categorical** (discrete labels):
- Ekman's 6 basic emotions: joy, sadness, anger, fear, disgust, surprise — claimed universal across cultures.
- Plutchik's wheel: 8 primary emotions (joy, trust, fear, surprise, sadness, disgust, anger, anticipation) + dyads (combinations like "awe" = fear+surprise).
- GoEmotions (Google, 2020): 27 emotion labels + neutral — finer-grained, trained on Reddit comments.

**Dimensional** (continuous axes):
- **Valence-Arousal-Dominance (VAD)**: pleasure-displeasure × activation-deactivation × control-lack of control. "Ecstasy" = high V, high A, high D; "serenity" = high V, low A, high D.
- **PAD model** (Mehrabian): Pleasure-Arousal-Dominance — similar but different theoretical basis.

Dimensional models capture emotional gradations categorical models miss — "slightly annoyed" vs. "furious" are both "anger" categorically but differ dimensionally.

### 13.2 Emotion vs. sentiment

Emotion detection differs from sentiment: "I hate this beautiful painting" expresses negative emotion (hate) but positive sentiment toward the painting (beautiful). Emotion is about the author's felt state; sentiment is about evaluation toward a target. Many emotion datasets conflate the two — a known annotation problem.

### 13.3 Practical emotion detection

- **Supervised**: fine-tune transformer on emotion-labeled data (ISEAR, DailyDialog, GoEmotions) — ~85-90% accuracy on 6-class Ekman.
- **Lexicon**: NRC Emotion Lexicon (~14k words with emotion associations), EmoLex — fast but context-blind.
- **LLM prompting**: "What emotion does this text express?" — handles nuance well but inconsistent across runs.
- **Dimensional regression**: predict VAD scores directly — needs dimensional annotation (AffectNet, SSEC).

## 14. Deep Dive: Sentiment Analysis Math and Metrics

### 14.1 Star-rating prediction as ordinal regression

Product reviews often have 1-5 star ratings — ordinal classification. Treating as 5-class softmax ignores ordering (predicting 1-star when true is 5-star is worse than 4-star). Solutions:

- **Ordinal regression**: cumulative link models — P(rating ≤ k) for k=1..4; predict highest k with P > 0.5.
- **Earth Mover's Distance loss**: penalize predictions proportional to distance from true rating — 1-star prediction for 5-star truth has higher loss than 4-star.
- **Regression**: predict rating as continuous value, round for classification.

### 14.2 Aspect-level evaluation

For ABSA, metrics include:
- **Aspect term extraction F1**: exact span match.
- **Aspect sentiment accuracy**: correct polarity per aspect.
- **Aspect-category-sentiment triple F1**: all three correct.
- **Triplet F1** (SemEval 2016+): (aspect_term, aspect_category, sentiment_polarity) all correct — strictest metric.

### 14.3 Calibration and confidence

Sentiment predictions need calibrated confidence for downstream decisions — a "95% confident negative" review should be more reliably negative than "55% confident." Modern models are often overconfident; temperature scaling on validation data improves calibration.

## 15. Deep Dive: Sarcasm and Irony Deep Dive

### 15.1 Types of non-literal sentiment

- **Sarcasm**: saying the opposite of what you mean, usually with negative intent — "Oh great, another delay" (negative despite "great").
- **Irony**: outcome differs from expectation — "The fire station burned down" (ironic, not sarcastic per se).
- **Hyperbole**: extreme exaggeration — "I'm so hungry I could eat a horse" (not literal).
- **Understatement**: downplaying — "The bomb was a bit loud" (understating destruction).
- **Rhetorical questions**: "Is the Pope Catholic?" (obvious yes, not seeking information).
- **Litotes**: negation of opposite — "not bad" meaning "good."

### 15.2 Detection approaches

- **Supervised**: classifiers trained on sarcasm-labeled data — but sarcasm is context-dependent; isolated tweets lack context.
- **Context-aware**: use conversation history, user profile, situational context — transformer models with longer context windows help.
- **LLM-based**: LLMs handle sarcasm better via world knowledge and theory of mind — "Great, another meeting" is recognizable as sarcastic given typical meeting sentiment.
- **Multi-modal**: sarcasm often signaled by tone, facial expression — text-only detection is fundamentally limited.

### 15.3 Why sarcasm is hard

Sarcasm requires **theory of mind**: inferring that the speaker means the opposite of what they say, which requires modeling the speaker's intent and the hearer's likely interpretation. "Great, another meeting" is only sarcastic if the speaker actually dislikes meetings — world knowledge and context. Without context, the literal reading (positive) is the default. This is why sarcasm detection F1 scores remain ~70-80% even with modern models — the task is genuinely ambiguous.

## 16. Deep Dive: Exercises

1. **VADER walkthrough.** Compute VADER-style sentiment for "This is not a good movie!!!" — trace intensifier, negation, and punctuation effects. What final score range results?

2. **ABSA extraction.** For "The battery life is amazing but the screen is too dim and the price is steep," extract aspect-polarity pairs. Which aspects are implicit vs. explicit?

3. **Emotion classification.** Classify "I can't believe they cancelled the concert AGAIN" into Ekman emotions. Is it anger, sadness, or surprise? How does context change the answer?

4. **Sarcasm analysis.** For each utterance, determine if it's sarcastic and why: (a) "What a beautiful day" during a storm. (b) "I love waiting in line." (c) "The food was cold and the service was slow — just what I ordered."

5. **Stance vs. sentiment.** For the target "electric vehicles," classify stance in: "EVs are great for the environment but the charging infrastructure is terrible." Sentiment is mixed; what's the stance? Explain the difference.

## 17. Deep Dive: Sentiment Analysis Systems

| System | Approach | Strengths | Weaknesses |
|--------|----------|-----------|------------|
| **VADER** | Rule-based lexicon | Fast, interpretable, social-media tuned | No context, sarcasm-blind |
| **TextBlob** | Lexicon + Naive Bayes | Simple API, pattern-based | Outdated, English-only |
| **BERT fine-tuned** | Transformer classification | High accuracy, context-aware | Needs labeled data, slower |
| **DistilBERT sentiment** | Distilled transformer | Faster, smaller | Slightly lower accuracy |
| **GPT-4 prompted** | LLM zero-shot | Handles nuance, sarcasm, ABSA | Cost, inconsistency, privacy |
| **ABSA models** | Aspect-aware transformers | Fine-grained opinions | Complex pipeline, domain-specific |
| **GoEmotions** | 27-class transformer | Fine-grained emotions | Reddit-specific, English-only |

## 18. Deep Dive: Sentiment Analysis in Production

### 18.1 Brand monitoring pipeline

Real-world brand monitoring system:

1. **Data collection**: social media APIs (Twitter/X, Reddit, reviews), news mentions, forum posts.
2. **Preprocessing**: language ID, deduplication, spam filtering, PII removal.
3. **Sentiment classification**: transformer model fine-tuned on domain data (product reviews for product sentiment).
4. **Aspect extraction**: identify what's being evaluated (battery, screen, price, service).
5. **Aggregation**: group by aspect, time, geography, demographics.
6. **Alerting**: spike detection — sudden negative sentiment surge triggers alert.
7. **Visualization**: dashboards showing sentiment trends, aspect breakdown, competitor comparison.

### 18.2 Handling volume and latency

Social media generates millions of posts daily — can't run expensive models on all. Strategy: cheap filters first (keyword matching, lexicon scoring) → expensive models only on relevant subset → human review for high-stakes mentions (influencer posts, viral content).

### 18.3 Multilingual sentiment

Global brands need sentiment across languages: 

- **Multilingual models**: XLM-R, mT5 handle multiple languages — transfer reasonably.
- **Language-specific fine-tuning**: better accuracy but requires per-language data.
- **Translation approach**: translate to English → analyze → map back — loses nuance.
- **Cultural adaptation**: sentiment expressions differ — Japanese indirectness, German directness.

### 18.4 Ethical considerations

- **Privacy**: analyzing public posts is generally OK; private messages require consent.
- **Bias**: sentiment models may misclassify dialects or cultural expressions.
- **Mental health**: sentiment analysis for depression detection requires clinical validation — accuracy metrics insufficient.
- **Manipulation**: sentiment data could be used for targeted manipulation — ethical guidelines needed.

## 19. Deep Dive: Formal Task Definitions

### 19.1 Document-level polarity classification

The simplest formulation maps a document $d$ to a polarity label: $f(d) \in \{\text{positive}, \text{negative}, \text{neutral}\}$. Two complications make this deceptively hard. First, **mixed sentiment**: "The battery life is terrible but the screen is gorgeous" expresses both polarities; collapsing to one label discards information. Second, **implicit sentiment**: "I waited 40 minutes for a table at a restaurant with a two-star rating" conveys negativity without evaluative adjectives. Document-level systems trained on movie reviews (Pang & Lee's classic dataset) generalize poorly to these cases because review corpora are unusually homogeneous.

A refinement is **star prediction as regression**: predict the 1–5 star rating rather than a class, which preserves ordinality and gives finer-grained evaluation. Squared-error or ordinal-loss objectives outperform cross-entropy for this variant.

### 19.2 Aspect-based sentiment analysis (ABSA)

ABSA decomposes opinion into structured tuples. A standard formulation extracts quadruples $(t, a, s, o)$:

- **Target $t$**: the entity or product the opinion is about ("the hotel", "its Wi-Fi").
- **Aspect/category $a$**: the attribute under evaluation ("service", "battery", "price", "food quality").
- **Sentiment $s$**: polarity toward the aspect — positive, negative, neutral, or a fine-grained scale.
- **Opinion term $o$**: the word or phrase expressing the sentiment ("rude", "overpriced", "delicious").

This mirrors the pipeline stages: **aspect term extraction** (sequence labeling — find opinion-bearing noun phrases), **aspect category classification** (map terms to a schema), **aspect sentiment classification** (classify polarity given the aspect context), and **opinion term extraction** (identify evaluative spans). The SemEval shared tasks (2014–2016) standardized these sub-tasks and established benchmarks such as SemEval-2014 Task 4 (restaurant and laptop reviews).

### 19.3 Emotion detection vs. sentiment

Sentiment asks "is this good or bad?"; emotion detection asks "what feeling does this express?" Ekman's six basic emotions — anger, disgust, fear, happiness, sadness, surprise — remain a common taxonomy, though psychological research treats them as categories of expression rather than universal inner states. The GoEmotions dataset extends this to 27/28 fine-grained labels (admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise). Emotion classification differs from sentiment in important ways: emotions can be positive-valence yet negative for the experiencer (excitement before surgery), and many real texts are emotionally neutral, so a "neutral" class is essential.

### 19.4 Stance detection and sarcasm

**Stance detection** assigns a position toward a *target* rather than evaluating the text itself: $f(d, t) \in \{\text{favor}, \text{against}, \text{neutral}\}$. "This policy will bankrupt small farms" is against a farm-subsidy bill even though it contains no explicit evaluation words. Stance requires world knowledge and often indirect inference — the Fake News Challenge and the SemEval stance tasks operationalized this.

**Sarcasm** is evaluated as incongruity: the literal sentiment of an utterance conflicts with its intended meaning, usually resolvable only through context. "Great, another meeting that could have been an email" is literally positive, pragmatically negative. Detection systems use contrastive features (sentiment of text vs. sentiment of context), punctuation and hashtag cues (`#not`), and increasingly LLMs prompted with surrounding context. Sarcasm annotation is notoriously low-agreement: even trained annotators disagree, which bounds achievable F1.

### 19.5 Lexical compositionality: negation, intensifiers, diminishers

A surprising amount of sentiment signal lives in modifiers. Negation typically flips or dampens polarity: "not good" is negative though "good" is positive. NegEx-style algorithms scope negation cues to the following few tokens. Intensifiers amplify ("very", "extremely", "absolutely"), diminishers attenuate ("slightly", "somewhat", "barely"), and degree adverbs interact multiplicatively with polarity strength. Lexicon-based systems like VADER encode these rules explicitly — VADER's compound score is a normalized sum of valence scores with booster/dampener adjustments — which is why VADER remains competitive on short social-media text despite having no learned parameters.

### 19.6 A worked ABSA example

Input: *"The pasta was divine, but our waiter forgot our order twice and the bill included a bogus charge."*

Extracted tuples:

| Target | Aspect | Sentiment | Opinion term |
|--------|--------|-----------|--------------|
| pasta | food quality | positive | "divine" |
| waiter | service | negative | "forgot our order twice" |
| bill | billing | negative | "bogus charge" |

A document-level classifier forced to emit one label would likely output negative, discarding the positive food signal; the ABSA decomposition preserves all three evaluations and their targets, enabling per-aspect dashboards and targeted product feedback.

### 19.7 Exercises

1. **ABSA annotation.** Annotate three sentences from a hotel review site into (target, aspect, sentiment, opinion term) tuples. Identify at least one case where aspect term and category differ.
2. **Negation scope.** Apply NegEx-style rules to "The room was not exactly clean, but not dirty either" — trace which tokens are negated and what polarity results.
3. **Sarcasm.** Collect five sarcastic social-media posts and, for each, state the incongruity between literal and intended sentiment and what context would resolve it.
4. **Emotion vs. sentiment.** Give an example utterance that is emotionally intense but sentiment-neutral, and one that is emotionally flat but clearly positive or negative.
