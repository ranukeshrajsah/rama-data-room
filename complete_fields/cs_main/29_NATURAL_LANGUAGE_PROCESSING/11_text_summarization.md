---
id: nlp-11
title: "Text Summarization: Extractive, Abstractive, and Neural Approaches"
domain: natural_language_processing
subdomain: text_summarization
abstract: "Text summarization condenses documents into shorter representations preserving key information. This treatise covers extractive vs. abstractive summarization, single-document vs. multi-document, supervised and unsupervised methods, neural architectures (sequence-to-sequence, pointer-generator, transformer), evaluation challenges (ROUGE, human judgment, factual consistency), domain-specific summarization (news, scientific, legal, medical), and LLM-based approaches including their hallucination risks."
keywords: [text summarization, abstractive summarization, extractive summarization, ROUGE, pointer-generator, multi-document summarization, summarization evaluation, LLM summarization]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Jurafsky & Martin SLP ch. 22, Nallapati et al. 2016 summarization, See et al. 2017 pointer-generator, Rush et al. 2015 neural attention, Lin 2004 ROUGE, Zhang et al. 2020 BERTSUM]
evidence_class: widely_accepted_practice
related: [nlp-10, nlp-05, nlp-07]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/11_text_summarization.md
document_type: document
last_reviewed: 2026-11-25
---

# Text Summarization: Extractive, Abstractive, and Neural Approaches

## 1. The Task

Summarization produces a shorter text capturing essential information from longer input. Applications: news digests, meeting notes, document abstracts, search result snippets, legal case summaries, medical literature reviews, email/thread summarization. Key dimensions:

- **Extractive**: select and concatenate existing sentences/spans — guaranteed fluent (copied text) but limited coherence.
- **Abstractive**: generate novel text paraphrasing content — fluent and concise but risks hallucination/inaccuracy.
- **Single-document vs. multi-document**: summarize one text vs. synthesize across many (news clusters, research corpora, meeting transcripts).
- **Query-focused vs. generic**: summarize relevant to specific question vs. general overview.
- **Aspect/domain-specific**: summarize specific aspects (product reviews by feature) or domains (scientific papers, legal documents, medical records).

## 2. Extractive Summarization

### 2.1 Classical methods

- **Lead baseline**: first N sentences — surprisingly strong for news (inverted pyramid structure) but fails elsewhere.
- **Frequency/centrality**: score sentences by word frequency, TF-IDF, or graph centrality.
- **TextRank/LexRank**: PageRank-style — sentences as nodes, similarity as edges; central sentences selected. Unsupervised, language-independent.
- **Supervised classification**: train sentence classifier (features: position, length, cue words, similarity to title/centroid) — sumBasic, classifier-based methods.
- **MMR (Maximal Marginal Relevance)**: balance relevance vs. diversity — avoid redundant sentences.

Extractive methods are robust and fast but produce disjointed summaries — selected sentences may not flow together.

### 2.2 Modern extractive

BERTSUM (Zhang et al. 2020): BERT encoder + sentence classification — state-of-art extractive on CNN/DailyMail. Neural extractive models learn what makes sentences summary-worthy from labeled data. Still limited to extractive ceiling — can't paraphrase or synthesize.

## 3. Abstractive Summarization

Generate novel text — the harder, more valuable task.

### 3.1 Early neural models

- **RNN encoder-decoder** (Rush et al. 2015): first neural abstractive summarizer — attention mechanism for source alignment.
- **Pointer-generator networks** (See et al. 2017): hybrid extractive-abstractive — can copy words from source (pointer) or generate new words; coverage mechanism prevents repetition. Major advance — handled OOV and improved factual accuracy.
- **Copy mechanism**: allows model to copy entities, numbers, names verbatim — critical for factual accuracy.

### 3.2 Transformer models

- **BART/T5**: pre-trained seq2seq transformers fine-tuned on summarization — strong baseline.
- **PEGASUS** (Zhang et al. 2020): pretraining objective 'gap sentence generation' — mask important sentences, generate them — specifically designed for summarization. State-of-art ~2020.
- **Long-document models**: Longformer, BigBird handle book-length inputs; hierarchical models process section-by-section.

### 3.3 Factual consistency challenges

Abstractive summarization hallucinates: generates plausible but incorrect content (wrong numbers, entities, relations). Mitigations:

- **Copy mechanisms**: force copying of entities/numbers from source.
- **Factual consistency metrics**: FactCC, SummaC detect inconsistencies vs. source.
- **Constrained decoding**: limit generation to source-supported content.
- **Post-editing**: verify and correct generated summaries against source.

## 4. Multi-Document Summarization

Summarize information across multiple documents — news clusters, research paper collections, meeting transcripts spanning hours.

Challenges: redundancy across documents, complementary information synthesis, identifying main themes vs. details, scaling to many documents.

Approaches: hierarchical models (document → cluster → summary), graph-based methods (cross-document relations), extract-then-abstractive pipelines, and LLM prompting ('Summarize these articles').

## 5. Evaluation — The Hard Problem

### 5.1 ROUGE

ROUGE-N: n-gram overlap between system and reference summaries. ROUGE-1 (unigrams), ROUGE-2 (bigrams), ROUGE-L (longest common subsequence). Standard but flawed — rewards lexical overlap, penalizes valid paraphrases, doesn't measure factual correctness.

### 5.2 Other metrics

- **BLEU, METEOR**: similar n-gram approaches.
- **BERTScore**: embedding similarity — semantic rather than lexical.
- **MoverScore**: contextualized word mover's distance.
- **Factual consistency metrics**: FactCC, SummaC, QAFactEval — check whether summary claims are supported by source.
- **Human evaluation**: informativeness, coherence, fluency — gold standard but expensive.

### 5.3 Evaluation challenges

- **Reference variance**: multiple valid summaries exist; single reference penalizes alternatives.
- **Factual correctness**: ROUGE doesn't measure whether summary is true to source.
- **Domain specificity**: news summarization metrics don't transfer to medical/legal.

## 6. LLM-Based Summarization

Modern frontier: prompt LLMs for summarization:

- **Zero-shot**: 'Summarize this article in 3 sentences' — works well for general text.
- **Few-shot**: examples guide style/length/format.
- **Chain-of-thought**: 'Identify key points, then summarize' — improves coverage.
- **Iterative/map-reduce**: summarize chunks, then combine — handles long documents exceeding context.
- **Instruction-tuned**: models trained specifically for summarization tasks.

Advantages: handles any domain/format without training, follows complex instructions (tone, audience, length), multi-lingual. Disadvantages: hallucination risk (especially abstractive), cost at scale, inconsistency, need for verification.

## 7. Domain-Specific Summarization

- **News**: headline + lead paragraph — well-studied, CNN/DailyMail benchmarks.
- **Scientific papers**: abstract generation, related work summarization — requires technical accuracy, citation preservation.
- **Legal**: case summaries, contract summarization — precision critical, defined terms must be preserved.
- **Medical**: patient record summarization, literature reviews — accuracy paramount, HIPAA compliance.
- **Meetings**: transcript → action items, decisions, key points — speaker attribution, temporal ordering.
- **Email/chat**: thread summarization — Quip, Shortwave-style features.
- **Code**: code summarization, documentation generation — separate subfield.

## 8. Applications

- **News aggregation**: Google News, Apple News digests.
- **Search engines**: featured snippets, 'People also ask'.
- **Productivity**: email summaries, meeting notes (Otter.ai, Fireflies), document digests.
- **Research**: literature review assistance, paper abstracts.
- **Legal/medical**: case summaries, patient record summarization — high-stakes, requires verification.
- **Accessibility**: simplified summaries for low-literacy users, screen reader aids.

## 9. Open Problems

- **Factual reliability**: ensuring summaries don't hallucinate — critical for high-stakes domains.
- **Long-document handling**: books, corpora exceeding context windows.
- **Personalization**: summaries tailored to reader's knowledge/interests.
- **Multi-modal**: summarize text + images + tables jointly.
- **Evaluation**: metrics correlating with human judgment on factual accuracy, not just fluency.
- **Interactive summarization**: user-guided summarization — 'focus on X aspect'.
- **Compression limits**: how much can be removed while preserving meaning? Information-theoretic bounds.

## 10. Summary

Text summarization condenses documents preserving key information: extractive methods select existing sentences (robust but limited), abstractive methods generate novel text (fluent but hallucination-prone). Neural models (pointer-generator, PEGASUS, transformers) and LLMs have dramatically improved quality. Core challenges remain factual consistency, evaluation beyond ROUGE, long-document handling, and domain-specific accuracy. Applications span news, research, productivity, and high-stakes domains where verification is critical.

## 11. Deep Dive: Pointer-Generator Networks

### 11.1 Architecture walkthrough

The pointer-generator network (See et al. 2017) was the first abstractive model to handle out-of-vocabulary words and produce factually grounded summaries. It combines two mechanisms at each decoding step:

1. **Generator**: standard seq2seq attention — compute context vector cₜ from encoder states, then P_vocab(w) = softmax(V'·[sₜ, cₜ]) over vocabulary.
2. **Pointer**: attention distribution P_attn(w) over source positions — "copy" mechanism that can reproduce any source word regardless of vocabulary.

The generation probability p_gen ∈ [0,1] decides which to use:

p_gen = σ(w*·sₜ + w_c·cₜ + w_x·xₜ + b)

Final distribution: P(w) = p_gen · P_vocab(w) + (1−p_gen) · Σ_{i: xᵢ=w} P_attn(i)

If p_gen ≈ 1, generate from vocabulary; if ≈ 0, copy from source. The model learns when to copy (entities, numbers, rare words) vs. generate (paraphrases, function words).

### 11.2 Coverage mechanism

Repetition was a major problem — models would generate "the the the" or repeat phrases. The coverage mechanism tracks cumulative attention:

covₜ = Σ_{t'=0}^{t-1} a_{t'}

and feeds it into the attention computation, penalizing positions already attended to. This reduced repetition significantly and improved ROUGE scores.

### 11.3 Why pointer-generator mattered

Before pointer-generator, abstractive models had to generate every word from a fixed vocabulary — they couldn't copy rare entity names or numbers, producing hallucinated or garbled entities. Pointer-generator solved this by allowing verbatim copying, dramatically improving factual accuracy on CNN/DailyMail (ROUGE-1 ~39 vs. ~35 for prior models).

## 12. Deep Dive: PEGASUS Pretraining

### 12.1 Gap Sentence Generation (GSG)

PEGASUS (Zhang et al. 2020) introduced a summarization-specific pretraining objective:

1. Select "important" sentences from a document (sentences with high ROUGE overlap with the rest of the document — proxy for summary-worthiness).
2. Mask those sentences entirely.
3. Train the model to generate the masked sentences given the remaining context.

This forces the model to learn **information condensation** — identifying key content and generating it concisely — directly relevant to summarization. Standard MLM (mask random tokens) teaches local reconstruction; GSG teaches global summarization.

### 12.2 Results and significance

PEGASUS achieved state-of-the-art on CNN/DailyMail, XSum, and Gigaword — significantly outperforming BART/T5 which used generic pretraining. The insight: **task-specific pretraining objectives** beat generic ones when the downstream task is well-defined. This pattern repeated with Gopher, FLAN, and instruction-tuned models — pretraining aligned with the target task improves fine-tuning efficiency.

## 13. Deep Dive: ROUGE Metrics in Detail

### 13.1 ROUGE-N computation

ROUGE-N measures n-gram overlap between system summary S and reference summary R:

ROUGE-N = Σ_{gram∈R} Count_match(gram) / Σ_{gram∈R} Count(gram)

where Count_match is the clipped count (min of system and reference counts for each n-gram).

Example: S = "the cat sat", R = "the cat sat on the mat"
- ROUGE-1: unigrams in R: {the×2, cat, sat, on, mat}. Matches: the=min(1,2)=1, cat=1, sat=1, on=0, mat=0 → 3/6 = 0.5
- ROUGE-2: bigrams in R: {the cat, cat sat, sat on, on the, the mat}. Matches: the cat=1, cat sat=1, others 0 → 2/5 = 0.4

### 13.2 ROUGE-L

Longest Common Subsequence — measures longest matching sequence of words (not necessarily contiguous). For S = "the cat sat" and R = "the cat sat on the mat", LCS = "the cat sat" (length 3) → ROUGE-L = 3/6 = 0.5.

### 13.3 Limitations

ROUGE rewards lexical overlap, penalizing valid paraphrases. "The feline rested" vs. "The cat sat" has low ROUGE despite same meaning. It doesn't measure factual consistency — a summary can score high ROUGE while containing hallucinated details. This motivated neural metrics (BERTScore, MoverScore) and factual consistency metrics (FactCC, SummaC).

## 14. Deep Dive: Factual Consistency Evaluation

### 14.1 The hallucination problem

Abstractive summarization hallucinates: generates plausible but incorrect content. Examples:
- Wrong numbers: "revenue grew 30%" when source says 20%.
- Wrong entities: "Apple CEO Tim Cook" when source says "Microsoft CEO Satya Nadella."
- Wrong relations: "X acquired Y" when source says "Y acquired X."

### 14.2 Consistency metrics

- **FactCC** (Kryscinski et al. 2020): BERT-based classifier checking whether summary claims are supported by source — trained on synthetic consistent/inconsistent pairs.
- **SummaC** (Laban et al. 2022): sentence-level consistency — check each summary sentence against source sentences via NLI models.
- **QAFactEval** (Fabbri et al. 2022): generate questions from summary, answer using source — if answers differ, inconsistency.
- **AlignScore**: unified metric combining multiple consistency signals.

### 14.3 Mitigation strategies

- **Copy mechanisms**: force copying of entities/numbers — pointer-generator approach.
- **Constrained decoding**: restrict generation vocabulary to source-supported tokens.
- **Post-editing**: verify summary against source, correct errors.
- **Factuality-aware training**: train with consistency rewards (RLHF on factual accuracy).
- **Extractive fallback**: when abstractive confidence is low, fall back to extractive summary.

## 15. Deep Dive: Multi-Document Summarization

### 15.1 The challenge

Multi-document summarization synthesizes information across multiple texts — news clusters about the same event, research papers on a topic, meeting transcripts spanning hours.

Challenges:
- **Redundancy**: multiple documents say the same thing — summary shouldn't repeat.
- **Complementary info**: different documents contribute different facts — summary should synthesize.
- **Main theme vs. details**: identify what's central vs. peripheral.
- **Scale**: 100+ documents exceed context windows.

### 15.2 Approaches

- **Hierarchical**: summarize each document → summarize the summaries (map-reduce).
- **Graph-based**: build document similarity graph, identify central documents, extract key sentences.
- **Extract-then-abstractive**: extract key sentences across documents → abstractive model synthesizes.
- **LLM prompting**: "Summarize these 10 articles about X" — handles moderate document counts; for 100+, chunk and iterate.

### 15.3 Evaluation

Multi-document summarization lacks standard benchmarks — DUC datasets (news clusters) are dated; recent work uses synthetic datasets or human evaluation. ROUGE still used but even less reliable with multiple references.

## 16. Deep Dive: Domain-Specific Summarization

### 16.1 Scientific paper summarization

- **Abstract generation**: paper → abstract — requires capturing contribution, method, results.
- **Related work summarization**: multiple papers → field overview.
- **Challenges**: technical terminology, citation preservation, distinguishing contribution from background.
- **Datasets**: arXiv abstracts (200k+ papers), PubMed.

### 16.2 Legal summarization

- **Case summaries**: court opinions → plain-language summaries — requires legal expertise.
- **Contract summarization**: identify key clauses, obligations, risks.
- **Challenges**: precision critical, defined terms must be preserved, jurisdiction-specific conventions.

### 16.3 Medical summarization

- **Clinical notes**: doctor-patient conversation → structured note.
- **Literature reviews**: multiple papers → synthesis of findings.
- **Challenges**: accuracy paramount, HIPAA compliance, specialized terminology, avoiding diagnostic errors.

### 16.4 Meeting summarization

- **Transcript → notes**: identify decisions, action items, key points.
- **Speaker attribution**: who said what matters.
- **Challenges**: disfluencies, overlapping speech, topic shifts, temporal ordering.

## 17. Deep Dive: Exercises

1. **Pointer-generator walkthrough.** For source "Apple CEO Tim Cook announced new products" and target "Cook announced products", trace the p_gen decision at each decoding step. When would the model copy "Tim Cook" vs. generate "Cook"?

2. **ROUGE computation.** Compute ROUGE-1, ROUGE-2, ROUGE-L for system summary "The company reported strong earnings" vs. reference "The firm announced better-than-expected quarterly results." Show all calculations.

3. **Consistency check.** Given source "Revenue grew 20% to $1B" and summary "Revenue grew 30% to $1B," which consistency metric would catch this? Design a simple check.

4. **Multi-document pipeline.** Design a system to summarize 50 news articles about a breaking event. Specify: clustering, deduplication, extraction, synthesis, and evaluation steps.

5. **Domain adaptation.** Compare summarizing a scientific paper abstract vs. a legal contract clause. What changes in: preprocessing, model choice, evaluation, and verification?

## 18. Deep Dive: Landmark Summarization Systems

| System | Year | Approach | Benchmark |
|--------|------|----------|-----------|
| **Lead-3** | Baseline | First 3 sentences | CNN/DM ROUGE-1 ~40 |
| **TextRank** | 2004 | Graph centrality | Unsupervised baseline |
| **Rush et al.** | 2015 | RNN encoder-decoder | First neural abstractive |
| **Pointer-generator** | 2017 | Copy mechanism | CNN/DM ROUGE-1 ~39 |
| **Transformer** | 2017 | Self-attention | Foundation for all |
| **BART** | 2019 | Denoising pretraining | Strong baseline |
| **PEGASUS** | 2020 | Gap sentence generation | SOTA ~2020 |
| **BERTSUM** | 2020 | BERT extractive | Extractive SOTA |
| **GPT-3/GPT-4** | 2020–23 | LLM prompting | Zero-shot summarization |
| **Claude/Gemini** | 2024 | LLM instruction | Production summarization |

## 19. Deep Dive: Summarization System Design

### 19.1 Choosing extractive vs. abstractive

| Use case | Recommended | Why |
|----------|-------------|-----|
| Legal documents | Extractive | Precision critical, no paraphrasing risk |
| News digests | Abstractive | Concise, fluent, covers multiple articles |
| Meeting notes | Abstractive + extractive hybrid | Key points abstractive, action items extractive |
| Medical records | Extractive | Accuracy paramount, no hallucination risk |
| Search snippets | Extractive | Must reflect exact document content |
| Email threads | Abstractive | Synthesize discussion into summary |

### 19.2 Production pipeline considerations

- **Input length**: documents exceeding context window need chunking + hierarchical summarization.
- **Factual verification**: high-stakes domains need consistency checking (FactCC, SummaC) or human review.
- **Style control**: prompt engineering for tone, length, audience — "summarize for executives" vs. "summarize for engineers."
- **Multi-document**: cluster related documents first, then summarize cluster — avoids mixing unrelated topics.
- **Evaluation**: ROUGE for research, human evaluation for production quality, factual consistency for safety.

### 19.3 Common failure modes

- **Hallucinated details**: numbers, names, dates not in source — mitigate with copy mechanisms or verification.
- **Omitted key information**: misses critical facts — improve with extractive pre-selection or coverage-aware decoding.
- **Repetition**: same point repeated — coverage mechanisms, diversity penalties.
- **Wrong focus**: summarizes minor details, misses main point — better importance scoring, query-focused summarization.
- **Length drift**: ignores length constraints — enforce via decoding constraints or post-editing.

## 20. Deep Dive: Formal Evaluation and Model Mechanics

### 20.1 ROUGE metrics derived

ROUGE (Recall-Oriented Understudy for Gisting Evaluation) measures n-gram overlap between a candidate summary $S$ and reference summary(s) $R$. For unigram overlap, **ROUGE-1** is

$$\mathrm{ROUGE\mbox{-}1} = \frac{\sum_{w \in V} \min\big(\mathrm{count}_S(w),\, \mathrm{count}_R(w)\big)}{\sum_{w \in V} \mathrm{count}_R(w)},$$

where the denominator counts reference tokens — making ROUGE a *recall*-oriented measure: a short summary that mentions only the most important words can still score well if those words appear in the reference, which is why ROUGE-1 alone is gameable. **ROUGE-2** extends the same clipped-count formula to bigrams, rewarding fluent adjacent-word matches. **ROUGE-L** uses the Longest Common Subsequence instead of fixed n-grams, giving credit for in-order matches regardless of gaps:

$$\mathrm{ROUGE\mbox{-}L} = \frac{\mathrm{LCS}(S, R)}{\max(|S|, |R|)}$$

in its F-measure variant. Standard practice reports ROUGE-1/2/L F-measures; on CNN/DailyMail, extractive baselines reach roughly ROUGE-1 ≈ 40 while strong abstractive models reach ≈ 44–47, though these numbers have plateaued and now carry limited discriminative power among frontier systems.

**Worked example.** Reference: "the cat sat on the mat." Candidate: "cat sat on mat." Unigram counts: ref {the:2, cat:1, sat:1, on:1, mat:1}, cand {cat:1, sat:1, on:1, mat:1}. Clipped overlap = 4 (missing both "the"); ROUGE-1 recall = 4/6 ≈ 0.67, precision = 4/4 = 1.0, F1 ≈ 0.80. The candidate drops function words — ROUGE penalizes this only mildly, illustrating why ROUGE rewards content-word coverage over fluency.

### 20.2 Beyond n-grams: why ROUGE fails

ROUGE has well-documented blind spots. It cannot detect **factual errors**: a summary that contradicts the source but shares vocabulary scores highly. It penalizes valid **paraphrase**: rewording lowers n-gram overlap even when meaning is preserved. It is insensitive to **order and coherence** beyond LCS, and it assumes a single gold reference when many valid summaries exist. Modern complements include: **BERTScore** (cosine similarity of contextual token embeddings), **MoverScore** (Earth-mover distance over contextualized representations), **FactCC/SummaC** (NLI-based factual consistency), and ultimately human evaluation on dimensions of informativeness, coherence, and faithfulness. The SummEval benchmark (Fabbri et al., 2021) showed that combining multiple automatic metrics correlates better with human judgment than any single metric.

### 20.3 The pointer-generator mechanism

See et al.'s pointer-generator network (2017) unified extraction and generation. At each decoding step $t$, the model computes a generation probability

$$p_{\mathrm{gen}} = \sigma\big(w_c^\top c_t + w_h^\top h_t^* + w_x^\top x_t + b\bigr),$$

where $c_t$ is the context vector, $h_t^*$ the decoder state, and $x_t$ the decoder input. The final distribution over the vocabulary mixes a generated word and copied source words:

$$P(w) = p_{\mathrm{gen}} \cdot P_{\mathrm{vocab}}(w) + (1 - p_{\mathrm{gen}}) \sum_{i:\, w_i = w} a_i^t,$$

where $a_i^t$ is the attention weight on source position $i$. When $p_{\mathrm{gen}} \to 0$ the model copies verbatim — essential for rare entities (names, numbers) the decoder vocabulary cannot produce. The **coverage mechanism** tracks cumulative attention $c_t = \sum_{t'<t} a^{t'}$ and adds a coverage loss $\sum_i \min(c_i^t, a_i^t)$ to discourage attending repeatedly to the same source span — a direct attack on the repetition failure mode.

### 20.4 Pretrained seq2seq summarizers

The BART/T5 paradigm reframes summarization as text reconstruction: **BART** corrupts documents with sentence permutation, token masking, and document rotation, then trains a denoising autoencoder; summarization fine-tuning follows. **PEGASUS** uses a more targeted objective — gap-sentence generation — where entire sentences are masked and the model must regenerate them from the remaining document, teaching exactly the skill needed for salience-focused compression. **BERTSUM** stays extractive but upgrades sentence scoring with BERT contextual embeddings plus an inter-sentence transformer layer. All three families remain strong baselines; instruction-tuned LLMs now exceed them zero-shot on many benchmarks but introduce the faithfulness risks discussed above.

### 20.5 Hierarchical and query-focused summarization

Long documents exceeding the context window require **hierarchical summarization**: chunk the document, summarize each chunk (map), then summarize the chunk summaries (reduce) — the same map-reduce pattern popularized by early distributed systems. **Query-focused summarization** conditions generation on an information need ("summarize only the financial results"), implemented either by retrieval filtering (keep only relevant sentences/paragraphs) or by prepending the query to the decoder input. Query-focused extractive methods score sentences by similarity to the query plus positional priors — TextRank generalized to a query-biased random walk.

### 20.6 Exercises

1. **ROUGE computation.** Compute ROUGE-1 precision, recall, and F1 for reference "the quick brown fox jumps over the lazy dog" vs. candidate "the quick brown fox jumped over a lazy dog" (count each content token).
2. **Coverage loss.** Given attention distributions over 5 source positions at steps t=1..3, compute the coverage vector at t=4 and identify which source position is being over-attended.
3. **Pointer decision.** For a rare entity token absent from the decoder vocabulary but present at source position 7, explain what values of $p_{\mathrm{gen}}$ and $a_7$ would let the model copy it, and why the vocabulary softmax alone cannot emit it.
4. **Metric audit.** A summarization system scores ROUGE-1 = 45 but human raters flag 30% of outputs as containing unsupported claims. Explain the discrepancy and propose an evaluation protocol that would have caught it.
