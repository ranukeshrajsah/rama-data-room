---
id: nlp-14
title: "Multilingual and Cross-Lingual NLP"
domain: natural_language_processing
subdomain: multilingual_nlp
abstract: "Multilingual NLP handles language diversity — from high-resource languages (English, Chinese, Spanish) to thousands of low-resource languages. This treatise covers language coverage statistics, multilingual pretraining (mBERT, XLM-R, mT5), cross-lingual transfer techniques, zero-shot and few-shot multilingual learning, language identification and routing, code-switching, translation-based vs. shared-representation approaches, evaluation challenges for low-resource languages, and the digital language divide."
keywords: [multilingual NLP, cross-lingual transfer, low-resource languages, mBERT, XLM-R, zero-shot learning, code-switching, language identification, multilingual embeddings]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Conneau et al. 2020 XLM-R, Devlin et al. 2019 mBERT, Artetxe et al. 2019 cross-lingual, Joshi et al. 2020 state and fate of linguistic diversity, Wang et al. 2020 mT5]
evidence_class: widely_accepted_practice
related: [nlp-02, nlp-05, nlp-06]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/14_multilingual_cross_lingual_nlp.md
document_type: document
last_reviewed: 2026-11-25
---

# Multilingual and Cross-Lingual NLP

## 1. The Language Diversity Problem

Humanity speaks ~7,000 languages; NLP serves maybe 100 well. The digital divide is stark: English dominates training data (Common Crawl, Wikipedia), models, and benchmarks — speakers of low-resource languages face degraded performance or exclusion. Joshi et al. (2020) showed NLP resources correlate with economic development — rich-get-richer dynamics.

Language diversity challenges NLP at every level: writing systems (Latin, Cyrillic, Arabic, Devanagari, CJK), morphology (agglutinative Turkish vs. isolating Chinese vs. templatic Arabic), word order (SOV Japanese vs. SVO English vs. VSO Arabic), resource availability (millions of English tokens vs. thousands for most languages).

## 2. Resource Tiers

Languages stratify by resource availability:

- **High-resource**: English, Chinese, Spanish, French, German, Japanese — abundant parallel data, treebanks, pretrained models.
- **Medium-resource**: Hindi, Arabic, Russian, Korean, Turkish, Vietnamese — decent resources but gaps.
- **Low-resource**: most of world's languages — limited text, no treebanks, few speakers online.
- **Extremely low-resource**: endangered languages, unwritten languages — oral only or minimal digital presence.

Resource types needed: raw text (for LM pretraining), labeled data (for supervised tasks), parallel text (for MT), dictionaries/grammars, speech corpora, native speaker annotators.

## 3. Multilingual Pretrained Models

### 3.1 mBERT and XLM-R

- **mBERT** (Devlin et al. 2019): BERT trained on Wikipedia in 104 languages — shared vocabulary, shared parameters. Cross-lingual transfer emerges: fine-tune on English, apply to other languages.
- **XLM-R** (Conneau et al. 2020): RoBERTa trained on Common Crawl in 100 languages — larger, better cross-lingual. State-of-art multilingual encoder ~2020.
- **XLM** (Lample & Conneau 2019): earlier multilingual model with translation language modeling (TLM) objective.

Key insight: shared parameters + shared subword vocabulary → representations align across languages. 'Dog' in English and 'perro' in Spanish end up in similar vector space regions.

### 3.2 Multilingual seq2seq

- **mT5** (Xue et al. 2021): T5 trained on mC4 (multilingual Common Crawl) in 101 languages — unified text-to-text for all tasks.
- **ByT5**: byte-level T5 — handles any script without vocabulary issues.
- **mBART**: multilingual BART for translation/summarization.

### 3.3 Multilingual LLMs

Frontier models increasingly multilingual: LLaMA-3 (8+ languages), Qwen (29+), Aya (101 languages), Bloom (46 languages). Coverage improving but quality varies — high-resource languages near-English performance, low-resource still degraded.

## 4. Cross-Lingual Transfer Techniques

Transfer knowledge from high-resource to low-resource languages:

### 4.1 Zero-shot transfer

Train on English, test on target language without target-language training. Works when: languages are related (Romance languages), task is simple (sentiment), model is multilingual. Fails for: distant languages, complex tasks, language-specific phenomena.

### 4.2 Few-shot transfer

Small amount of target-language data (10-100 examples) dramatically improves over zero-shot. SetFit-style contrastive fine-tuning works cross-lingually.

### 4.3 Pivot/bridge languages

Translate through high-resource pivot: low-resource → English → target. Or train multilingual model where pivot language mediates transfer.

### 4.4 Bilingual dictionary induction

Learn word translations from monolingual embeddings via adversarial training or Procrustes alignment — no parallel text needed. Works for related languages, degrades for distant.

### 4.5 Parallel data creation

- **Bitext mining**: find parallel sentences in monolingual corpora via embedding similarity (LASER, LaBSE).
- **Back-translation**: translate target → source → target to create synthetic parallel data.
- **Crowdsourcing**: translate sentences via platforms — expensive but high quality.
- **Web crawling**: parallel documents (EU legislation in 24 languages, UN documents, subtitles).

## 5. Language Identification and Routing

Before processing multilingual text:

- **Language identification (LID)**: which language(s) in this text? fastText LID, CLD3, langdetect, langid.py — >99% accuracy on clean text, harder on short/mixed/code-switched.
- **Script detection**: writing system often reveals language family.
- **Multilingual routing**: route text to language-specific models vs. multilingual model — trade-off between specialization and coverage.

## 6. Code-Switching

Speakers mix languages mid-sentence: 'I went to the mercado to buy some tortillas' (English-Spanish). Common in immigrant communities, social media, informal speech.

Challenges: language boundaries within sentence, mixed morphology, ambiguous words ('chat' = English conversation vs. French cat), evaluation metrics don't handle mixed text well.

Approaches: multilingual models handle naturally (shared vocabulary), code-switch-specific models, transliteration normalization.

## 7. Evaluation Challenges

- **Benchmark bias**: most benchmarks English-only or translated-from-English — don't capture language-specific phenomena.
- **Human evaluation scarcity**: few native speaker annotators for low-resource languages.
- **Metric validity**: BLEU etc. assume target language structure; chrF better for morphology.
- **Cross-lingual consistency**: does model give same answer in different languages? (XNLI tests this.)
- **Cultural context**: sentiment, humor, politeness norms differ — translated benchmarks miss this.

## 8. Applications and Impact

- **Machine translation**: enable communication across languages — Google Translate supports 100+ languages.
- **Information access**: search, content in local languages — digital inclusion.
- **Education**: language learning tools, multilingual tutoring.
- **Healthcare**: medical information in patient's language — critical for equity.
- **Government**: multilingual public services, accessibility.
- **Preservation**: document endangered languages, support language revitalization.

## 9. Ethical Considerations

- **Digital language divide**: NLP advances widen gap between high/low-resource language speakers.
- **Linguistic colonialism**: imposing majority-language frameworks on minority languages.
- **Data sovereignty**: who owns language data? Indigenous communities' rights to their languages' data.
- **Representation**: NLP models may misrepresent or harm speakers of underrepresented languages.

## 10. Open Problems

- **True multilingualism**: models that perform equally across all languages, not just high-resource.
- **Low-resource adaptation**: techniques requiring minimal data for new languages.
- **Language-specific phenomena**: phenomena without English equivalent (tone in Thai, evidentiality in Turkish, noun classes in Bantu languages).
- **Evaluation**: benchmarks reflecting linguistic diversity, not just translated English tasks.
- **Endangered languages**: NLP for languages with few speakers, oral traditions.
- **Cross-lingual reasoning**: transfer reasoning ability, not just linguistic patterns.

## 11. Summary

Multilingual NLP addresses language diversity: from mBERT/XLM-R multilingual encoders to mT5 seq2seq models to multilingual LLMs, the field has made progress on cross-lingual transfer. Techniques include zero-shot/few-shot learning, pivot languages, bitext mining, and back-translation. Persistent challenges — resource inequality, evaluation bias, language-specific phenomena, and the digital divide — mean NLP remains English-centric despite technical advances. The ethical imperative is clear: language technology should serve all languages, not just those with abundant digital resources.

## 12. Deep Dive: mBERT and XLM-R Architecture

### 12.1 Shared vocabulary and parameters

mBERT (Devlin et al. 2019) trained BERT on Wikipedia in 104 languages:

- **Vocabulary**: shared 110k WordPiece vocabulary across all languages — 'cat' in English, 'chat' in French, 'gato' in Spanish get different tokens but share the embedding matrix.
- **Parameters**: single BERT-base model (110M params) — no per-language parameters.
- **Pretraining**: masked language modeling on concatenated multilingual Wikipedia — model sees all languages mixed.

The key insight: **shared parameters force cross-lingual alignment**. When the model learns that 'dog' and 'perro' occupy similar semantic contexts, their embeddings converge in vector space. This enables zero-shot transfer — fine-tune on English NER, apply to Spanish without Spanish training data.

### 12.2 XLM-R improvements

XLM-R (Conneau et al. 2020) improved on mBERT:

- **Training data**: Common Crawl (2.5TB) vs. Wikipedia (~100GB) — 100x more data.
- **Languages**: 100 languages vs. 104 (similar coverage, better balance).
- **Architecture**: RoBERTa-style (no NSP, larger batches, longer training).
- **Vocabulary**: 250k SentencePiece — better coverage of non-Latin scripts.

XLM-R showed that **data scale matters more than architectural sophistication** for multilingual pretraining. It became the standard multilingual encoder for cross-lingual tasks ~2020-2023.

### 12.3 Cross-lingual alignment mechanisms

How do multilingual models align representations across languages?

- **Shared subwords**: related languages share vocabulary items — 'tion' appears in English/French/Spanish technical terms.
- **Cognates**: similar words across languages ('nation', 'nation', 'nación') get similar embeddings.
- **Parallel contexts**: multilingual pretraining sees semantically similar sentences in different languages — model learns to map them to similar representations.
- **Translation language modeling (TLM)**: XLM's objective — mask tokens in both languages of a parallel sentence pair, force model to use cross-lingual context.

## 13. Deep Dive: Cross-Lingual Transfer Methods

### 13.1 Zero-shot transfer pipeline

Train on high-resource source language → test on low-resource target without target training:

1. **Pretrained multilingual encoder**: XLM-R/mBERT provides shared representations.
2. **Source training**: fine-tune on English labeled data — model learns task.
3. **Direct transfer**: apply to target language text — works if representations aligned.
4. **Performance**: typically 60-80% of supervised target-language performance for related languages, 30-50% for distant languages.

### 13.2 Few-shot adaptation

Small target-language data dramatically improves:

- **10-100 examples**: fine-tune on target language — often matches zero-shot English performance.
- **SetFit-style**: contrastive learning on few examples — efficient for low-resource.
- **Prompt-based**: multilingual LLM with target-language examples in prompt — no fine-tuning needed.

### 13.3 Pivot language strategies

When direct transfer fails (distant languages), use pivot:

- **Translate through pivot**: source → pivot (English) → target — for MT.
- **Pivot training**: train model on source+pivot, then transfer to target via pivot similarity.
- **Pivot embeddings**: align target embeddings to pivot space via dictionary induction.

### 13.4 Bilingual dictionary induction

Learn word translations without parallel text:

1. Train monolingual embeddings for source and target languages.
2. Align embedding spaces via orthogonal Procrustes transformation (find rotation matrix minimizing distance).
3. Nearest neighbors in aligned space = candidate translations.

Works well for related languages (Romance, Germanic); degrades for distant languages (English-Japanese) or languages with different writing systems.

## 14. Deep Dive: Bitext Mining and Parallel Data

### 14.1 The parallel data problem

MT and cross-lingual transfer need parallel sentences — scarce for low-resource languages. Solutions:

- **Bitext mining**: find parallel sentences in monolingual corpora via embedding similarity.
  - Embed sentences in both languages with multilingual encoder (LaBSE, LASER).
  - Find nearest neighbors across languages — high similarity = candidate parallel pair.
  - Filter by threshold + verification.
- **Web sources**: EU legislation (24 languages), UN documents (6 languages), subtitles (OpenSubtitles), religious texts (JW.org, Bible translations).
- **Back-translation**: translate monolingual target text → source → creates synthetic parallel pairs.

### 14.2 LASER and LaBSE

- **LASER** (Artetxe & Schwenk 2019): sentence embeddings trained on parallel data — 93 languages, bitext mining.
- **LaBSE** (Feng et al. 2020): language-agnostic BERT sentence embeddings — 109 languages, better for bitext mining.

These enable mining parallel data from monolingual web crawls — critical for low-resource MT.

## 15. Deep Dive: Code-Switching

### 15.1 Phenomena

Code-switching mixes languages within discourse:

- **Intra-sentential**: "I went to the mercado to buy tortillas" (English matrix, Spanish embedded).
- **Inter-sentential**: "How are you? Estoy bien, gracias." (alternating sentences).
- **Tag-switching**: "The food was good, pero el servicio was terrible."
- **Borrowing**: loanwords fully integrated — "computer" in many languages.

### 15.2 Computational challenges

- **Language identification**: standard LID assumes single language per document — fails on mixed text.
- **Tokenization**: different languages have different tokenization needs — mixed text needs multilingual tokenizer.
- **Morphology**: mixed morphological systems — English 'the' + Spanish 'mercado' in same noun phrase.
- **Evaluation**: metrics assume single target language — code-switched output hard to evaluate.

### 15.3 Approaches

- **Multilingual models**: shared vocabulary handles mixed text naturally — XLM-R, mT5 process code-switched input without special handling.
- **Code-switch-specific models**: trained on code-switched corpora (LinCE benchmark).
- **Transliteration normalization**: normalize spelling variants across scripts.

## 16. Deep Dive: Low-Resource Language Strategies

### 16.1 Data creation

- **Crowdsourcing**: translate sentences via platforms (Mechanical Turk, Toloka) — expensive but high quality.
- **Community collaboration**: work with native speaker communities — data sovereignty, cultural sensitivity.
- **Synthetic data**: back-translation, self-training on unlabeled text.
- **Transfer from related languages**: Hindi helps Marathi; Spanish helps Catalan.

### 16.2 Model adaptation

- **Multilingual pretraining**: include low-resource languages in pretraining corpus — even small amounts help.
- **Adapter modules**: train small language-specific adapters on frozen multilingual model — parameter-efficient.
- **Vocabulary extension**: add language-specific tokens to shared vocabulary.
- **Prompting**: multilingual LLM with target-language instructions — no fine-tuning.

### 16.3 Evaluation without benchmarks

- **Human evaluation**: native speaker judges — expensive but necessary.
- **Cross-lingual consistency**: does model give same answer in English and target language? (XNLI-style)
- **Back-translation evaluation**: translate output back to English, compare with English reference.
- **Intrinsic evaluation**: perplexity on target-language text — proxy for understanding.

## 17. Deep Dive: Exercises

1. **Cross-lingual transfer design.** Design a system for sentiment analysis in Swahili (low-resource) using English training data. Specify: model choice, adaptation strategy, evaluation method.

2. **Bitext mining.** Given monolingual corpora in English and Hindi, describe how to mine parallel sentence pairs using LaBSE embeddings. What threshold would you use and why?

3. **Code-switch handling.** For the sentence "I want to order a pizza con pepperoni," how would a multilingual tokenizer segment it? What language identification challenges arise?

4. **Dictionary induction.** Given English and French monolingual embeddings, compute the Procrustes alignment for the word pair (cat, chat). What does the rotation matrix represent?

5. **Ethical evaluation.** Design an evaluation framework for an NLP system serving speakers of endangered languages. What communities should be involved? What metrics matter beyond accuracy?

## 18. Deep Dive: Multilingual Model Comparison

| Model | Languages | Parameters | Architecture | Best for |
|-------|-----------|------------|--------------|----------|
| **mBERT** | 104 | 110M | BERT encoder | Cross-lingual classification |
| **XLM-R** | 100 | 270M/550M | RoBERTa encoder | General multilingual NLP |
| **XLM** | 100 | 570M | Transformer + TLM | Translation + understanding |
| **mT5** | 101 | 300M-13B | T5 seq2seq | Multilingual generation |
| **ByT5** | 100+ | 300M-1.2B | Byte-level T5 | Any script, no vocab issues |
| **mBART** | 50+ | 610M | BART seq2seq | Translation, summarization |
| **Aya** | 101 | 13B | LLM decoder | Multilingual instruction following |
| **BLOOM** | 46 | 176B | LLM decoder | Multilingual generation |
| **LLaMA-3** | 8+ | 8B-405B | LLM decoder | High-resource multilingual |

## 19. Deep Dive: Formal Foundations of Cross-Lingual Transfer

### 19.1 The resource inequality

Of roughly 7,000 living languages, the overwhelming majority are "low-resource" by NLP standards — lacking large text corpora, labeled datasets, and evaluation benchmarks. Joshi et al.'s analysis (2020) categorized languages by data availability: a small set of "head" languages (English, Chinese, Spanish, etc.) enjoy abundant resources; a "torso" has moderate coverage; and a long "tail" has almost nothing. The consequence is stark: models trained predominantly on English transfer unevenly — transfer quality correlates with linguistic similarity, script relatedness, and data volume in the pretraining mixture. Truly low-resource languages may receive effectively zero downstream capability despite appearing nominally in a multilingual model's language list.

### 19.2 Procrustes alignment of word embeddings

Cross-lingual word embeddings learn a shared vector space where translation equivalents are close. Given monolingual embeddings $X \in \mathbb{R}^{n \times d}$ (source language) and $Y \in \mathbb{R}^{m \times d}$ (target language) plus a seed dictionary of $k$ translation pairs, the classic approach (Mikolov et al., 2013) learns an orthogonal transformation $W$ minimizing

$$\min_{W^\top W = I} \|X_s W - Y_s\|_F^2,$$

where $X_s, Y_s$ are the aligned subsets of seed pairs. The orthogonality constraint preserves the monolingual geometry — important because monolingual embedding spaces encode syntactic/semantic regularities that should not be distorted. The solution is obtained via SVD: compute $M = X_s^\top Y_s$, decompose $M = U \Sigma V^\top$, then $W = UV^\top$. The orthogonal Procrustes solution guarantees the closest rotation/reflection aligning the two spaces.

**Worked example (2-D).** Let $X_s = \{(1,0), (0,1)\}$ (English "cat","dog") and $Y_s = \{(0,1), (-1,0)\}$ (their translations). Then $X_s^\top Y_s = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, whose SVD yields $U=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, $V=I$ (up to sign conventions), giving $W$ as a 90° rotation. Applying $W$ to all English vectors places them in the target space — after which nearest-neighbor lookup performs bilingual lexicon induction, and downstream classifiers trained on English embeddings can be applied to target-language text by embedding it with the target model and projecting through the shared space.

Modern variants (VecMap, Artetxe et al. 2018) remove the seed dictionary entirely via **self-learning**: start with a noisy or identity alignment, iteratively retrieve mutual nearest neighbors as a pseudo-dictionary, re-estimate $W$, and repeat until convergence — often matching supervised alignment quality.

### 19.3 Shared-representation pretraining

Transformer multilingual models learn cross-lingual alignment implicitly during pretraining:

- **mBERT**: trained with masked language modeling on Wikipedia in 104 languages with a shared WordPiece vocabulary. Alignment emerges because translation equivalents appear in similar masked-LM contexts; analysis shows mBERT representations cluster by meaning more than by language.
- **XLM (Lample & Conneau, 2019)**: adds a **translation language modeling (TLM)** objective — given parallel sentences, mask tokens in one language and predict them conditioned on the other, directly forcing cross-lingual representation sharing.
- **XLM-R (Conneau et al., 2020)**: drops TLM entirely and shows that massive-scale MLM alone (2.5 TB of Common Crawl in 100 languages) achieves stronger transfer — a finding that shifted the field toward "scale beats clever objectives."
- **mT5 / ByT5**: extend the encoder-decoder T5 recipe multilingual; ByT5 operates on raw bytes, eliminating vocabulary-coverage issues for unwritten or rare scripts at the cost of longer sequences.

### 19.4 Tokenization as a cross-lingual bottleneck

Subword tokenizers trained on mixed-language corpora allocate vocabulary unevenly: high-resource languages get efficient tokens while low-resource languages fragment into many subwords. Two measurable symptoms: **fertility** (average tokens per word — much higher for morphologically rich or low-resource languages) and **compression ratio**. A single English word might be one token; the equivalent in a low-resource language might be five — inflating sequence length, truncating effective context, and degrading downstream performance. Mitigations include byte-level tokenizers (ByT5), language-specific vocabularies, and tokenizer-free character models — each trading efficiency against coverage.

### 19.5 Zero-shot and few-shot transfer strategies

- **Zero-shot classification**: train on English labeled data, apply to target language — works when the model's multilingual representations align and the label space is language-independent.
- **Translate-train**: machine-translate the training set into the target language, then train — effective when MT quality is high but compounds translation errors.
- **Translate-test**: translate test inputs to English, run English model, translate output back — simpler but lossy for generation tasks.
- **Pivot through English**: for language pairs without direct parallel data, pivot via a high-resource bridge language.
- **Few-shot prompting**: modern multilingual LLMs accept instructions in the target language with a handful of examples — collapsing much of the classic adaptation machinery into prompting, provided the model's pretraining covered the language adequately.

### 19.6 Evaluation challenges

Cross-lingual benchmarks include XNLI (natural language inference in 15 languages), MLQA (extractive QA across languages), and the XTREME/XTREME-R suites (covering classification, retrieval, structured prediction, QA). Key findings: English scores overestimate multilingual performance by large margins; performance degrades with linguistic distance from English; and some tasks (retrieval, token-level labeling) transfer far worse than sentence classification. For truly low-resource languages, community-based evaluation — involving native speakers in benchmark creation — is essential, since translated benchmarks can encode source-language biases.

### 19.7 Exercises

1. **Alignment math.** Given seed pairs forming $X_s^\top Y_s = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$, compute the SVD and the Procrustes solution $W$. Why does an orthogonal constraint matter here?
2. **Fertility analysis.** A tokenizer yields 1.1 tokens/word on English but 3.8 on Finnish. For a 512-token context window, how many words of Finnish fit vs. English? What accuracy risks does this create?
3. **Strategy selection.** You must deploy sentiment analysis for Amharic with zero labeled Amharic data but a working English model and moderate-quality MT. Compare translate-train vs. translate-test vs. zero-shot multilingual classifier on cost, error modes, and expected accuracy ordering.
4. **Benchmark critique.** A paper reports "multilingual accuracy" averaged over 10 languages where 9 are Indo-European. Identify two statistical and two linguistic flaws in this evaluation design.
