---
id: idc-004
title: "Computational Linguistics and Natural Language Processing"
domain: "Interdisciplinary Computing"
subdomain: "Linguistics and AI"
abstract: "Computational linguistics and NLP: syntax and semantics, statistical language models, deep learning for language, machine translation, information extraction, and the computational analysis of human language."
keywords: ["computational linguistics", "NLP", "natural language processing", "syntax", "semantics", "machine translation", "information extraction", "language models"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Jurafsky & Martin, 'Speech and Language Processing' (2024)."
  - "Manning & Schütze, 'Foundations of Statistical Natural Language Processing' (1999)."
  - "Vaswani et al., 'Attention is All You Need' (2017)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["idc-005", "idc-011", "idc-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/40_INTERDISCIPLINARY_COMPUTING/04_computational_linguistics.md
document_type: document
last_reviewed: 2026-11-25
---

# Computational Linguistics and Natural Language Processing

## 1. Computational Linguistics

### 1.1 Levels of Analysis

- **Phonology**: Sounds, phonemes.
- **Morphology**: Word structure.
- **Syntax**: Sentence structure.
- **Semantics**: Meaning.
- **Pragmatics**: Context, intent.

### 1.2 Formal Grammars

- **Regular**: Finite automata.
- **Context-free**: Pushdown automata.
- **Context-sensitive**: Linear bounded automata.
- **Unrestricted**: Turing machines.

## 2. Statistical NLP

### 2.1 Language Models

- **N-gram**: Count-based.
- **Neural**: Word embeddings, RNNs.
- **Transformer**: Attention-based.

### 2.2 Probabilistic Models

- **HMM**: Hidden Markov models for POS tagging.
- **CRF**: Conditional random fields for sequence labeling.
- **MaxEnt**: Maximum entropy models.

## 3. Deep Learning for NLP

### 3.1 Word Representations

- **Word2Vec**: Skip-gram, CBOW.
- **GloVe**: Global vectors.
- **FastText**: Subword information.
- **ELMo**: Contextual embeddings.

### 3.2 Sequence Models

- **RNN**: Recurrent neural networks.
- **LSTM/GRU**: Long short-term memory.
- **Transformer**: Self-attention.

### 3.3 Pre-trained Models

- **BERT**: Bidirectional encoder.
- **GPT**: Generative pre-trained transformer.
- **T5**: Text-to-text transfer.
- **BART**: Denoising autoencoder.

## 4. Core NLP Tasks

### 4.1 Tokenization

- **Word**: Split into words.
- **Subword**: BPE, WordPiece, SentencePiece.
- **Character**: Character-level.

### 4.2 Part-of-Speech Tagging

Assign grammatical category to words.

### 4.3 Named Entity Recognition (NER)

Identify entities (person, organization, location).

### 4.4 Parsing

- **Constituency**: Phrase structure tree.
- **Dependency**: Dependency relations.

### 4.5 Coreference Resolution

Identify mentions referring to same entity.

### 4.6 Sentiment Analysis

Classify sentiment (positive, negative, neutral).

## 5. Machine Translation

### 5.1 Statistical MT

- **IBM models**: Alignment, translation.
- **Phrase-based**: Phrase translation.

### 5.2 Neural MT

- **Seq2seq**: Encoder-decoder.
- **Attention**: Attention mechanism.
- **Transformer**: Self-attention.

### 5.3 Multilingual

- **Multilingual models**: XLM-R, mBERT.
- **Zero-shot**: Translation without parallel data.

## 6. Information Extraction

### 6.1 Relation Extraction

Identify relationships between entities.

### 6.2 Event Extraction

Identify events and participants.

### 6.3 Knowledge Graph Construction

Extract structured knowledge from text.

## 7. Applications

- **Search**: Web search, document retrieval.
- **Chatbots**: Conversational AI.
- **Question answering**: Extract answers.
- **Summarization**: Automatic text summarization.
- **Sentiment analysis**: Opinion mining.

## 8. Challenges

- **Ambiguity**: Words have multiple meanings.
- **Context**: Understanding requires context.
- **World knowledge**: Requires external knowledge.
- **Low-resource languages**: Limited data.

## 9. Summary

Computational linguistics and NLP analyze human language using computational methods. Statistical NLP uses probabilistic models, while deep learning employs neural networks and transformers. Core tasks include tokenization, POS tagging, NER, parsing, coreference resolution, and sentiment analysis. Machine translation has evolved from statistical to neural approaches. Applications span search, chatbots, question answering, summarization, and sentiment analysis. Challenges include ambiguity, context, world knowledge, and low-resource languages.

## 10. Formal Language Theory

### 10.1 The Chomsky Hierarchy

Formal language theory classifies grammars by expressive power. Regular grammars (right-linear productions) are recognized by finite automata and generate patterns like $a^*b^*$. Context-free grammars (CFGs) add a single nonterminal on the left-hand side, generating nested structures like balanced parentheses $S \to (S) \mid \varepsilon$; they are recognized by pushdown automata and are the standard model for phrase-structure syntax. Mildly context-sensitive formalisms (tree-adjoining grammars, combinatory categorial grammars) capture cross-serial dependencies that CFGs cannot. Mildly context-sensitive and beyond lie the mildly context-sensitive formalisms. Context-sensitive grammars (production $\alpha A \beta \to \alpha \gamma \beta$) require linear-bounded automata; unrestricted grammars map to Turing machines and can generate any recursively enumerable language — which is why natural language, with its unbounded creativity, cannot be fully captured by any finite grammar. This theoretical framing motivates why practical parsers use weighted/probabilistic grammars and statistical disambiguation rather than pure formal grammar.

### 10.2 Probabilistic Context-Free Grammars

A PCFG assigns probabilities to productions, making parse trees a probability distribution: $P(T) = \prod_{(A \to \beta) \in T} p(A \to \beta)$. The CKY algorithm computes the highest-probability parse in $O(n^3 |G|)$ time using dynamic programming over chart items $[i,j,A]$ = "nonterminal $A$ spans words $i..j$". Probabilistic parsing solved the ambiguity problem of CFGs (English sentences have exponentially many parses) by preferring the most probable one — though in practice, richer models (lexicalized PCFGs, neural parsers) vastly outperform vanilla PCFGs.

## 11. N-Gram Language Models and Smoothing

### 11.1 Maximum-Likelihood N-Grams

An n-gram model estimates $P(w_i \mid w_{i-n+1}, ..., w_{i-1})$ by counting: $\hat{P}(w_i \mid h) = C(h, w_i) / C(h)$ where $h$ is the history. The model is Markovian — it ignores context beyond $n-1$ words — and suffers sparsity: most $n$-gram histories never appear in training data. Maximum likelihood assigns zero probability to unseen events, which is catastrophic for perplexity and generation.

### 11.2 Smoothing

Smoothing redistributes probability mass. Additive (Laplace) smoothing adds $\alpha$ to every count: $P_{add}(w|h) = (C(h,w)+\alpha)/(C(h)+\alpha V)$. Kneser–Ney smoothing is the standard for speech and early MT: it discounts higher-order counts and backs off to lower-order distributions weighted by *continuation counts* — how many distinct words a context precedes — rather than raw counts, which better models the fact that some words are predictable function words while content words are diverse. Interpolated Kneser–Ney achieves the best empirical perplexities among count-based models and was the dominant language model in production MT for a decade before neural models displaced it.

### 11.3 Perplexity

Perplexity is the standard intrinsic metric: $\text{PPL} = \exp\left(-\frac{1}{N}\sum_{i=1}^N \log P(w_i \mid \text{context}_i)\right)$, the exponentiated average negative log-likelihood. Lower is better; random guessing over a vocabulary of size $V$ gives PPL $= V$. Important caveat: perplexity correlates imperfectly with downstream task quality — a model can improve PPL without improving translation or QA.

## 12. Sequence Labeling: HMMs, CRFs, and Neural Taggers

### 12.1 HMM POS Tagging

An HMM treats tags as hidden states and words as emissions: $P(w, t) = \prod_i P(w_i \mid t_i) \prod_i P(t_i \mid t_{i-1})$. Viterbi decoding finds the most probable tag sequence in $O(T^2 N)$ time. The Markov assumption — emission depends only on current tag, transition only on previous tag — is a crude approximation: "lead" as noun vs verb depends on context beyond one tag.

### 12.2 CRFs

Conditional Random Fields model $P(\mathbf{y} \mid \mathbf{x})$ directly, allowing arbitrary feature functions of the entire observation sequence (word identity, capitalization, suffixes, neighboring words). Training maximizes log-likelihood via gradient ascent; decoding uses Viterbi. CRFs dominated sequence labeling (NER, chunking, POS) through the 2010s because they combine discriminative training with structured output — they model the *conditional* distribution of labels given words rather than the joint, avoiding generative modeling assumptions. Modern neural taggers (BiLSTM-CRF, transformer+CRF) replace hand-crafted features with learned representations but retain the CRF decoding layer because it enforces label-sequence constraints (e.g., IOB tag validity).

## 13. Word Embeddings and Distributional Semantics

### 13.1 The Distributional Hypothesis

"You shall know a word by the company it keeps" (Firth, 1957): words with similar contexts have similar meanings. Word2Vec operationalizes this: skip-gram predicts context words from a center word (or CBOW predicts the center from context) using a shallow network; the hidden-layer weights become dense vectors where cosine similarity reflects distributional similarity. The famous arithmetic analogy ($\vec{king} - \vec{man} + \vec{woman} \approx \vec{queen}$) emerges because the model learns linear subspaces for semantic relations — though the effect is weaker and less reliable than popular accounts suggest.

### 13.2 From Static to Contextual

Static embeddings give every occurrence of "bank" the same vector — a fatal flaw for polysemy. Contextual embeddings (ELMo, then BERT) produce a vector per token occurrence conditioned on the sentence. BERT's masked language model objective — predict randomly masked tokens from bidirectional context — forces the model to encode syntax, semantics, and coreference into its representations. Subsequent models scale this: RoBERTa (more data, longer training), ALBERT (parameter sharing), DeBERTa (disentangled attention). The practical consequence: fine-tuning a pretrained encoder on a few hundred labeled examples now matches or beats task-specific models trained from scratch on thousands — the foundation-model paradigm.

## 14. The Transformer Architecture

### 14.1 Self-Attention Mathematics

Given input representations $X \in \mathbb{R}^{n \times d}$, self-attention computes queries, keys, values: $Q = XW_Q$, $K = XW_K$, $V = XW_V$, then

$$\text{Attention}(Q,K,V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

The $QK^T$ matrix computes pairwise compatibility scores; softmax normalizes each row into weights summing to 1; multiplying by $V$ produces a weighted mixture where each position aggregates information from all others. Scaling by $\sqrt{d_k}$ prevents softmax saturation when dot products grow large. Multi-head attention runs several such projections in parallel with different learned projections, letting the model attend to different relation types (syntactic, coreferential, positional) simultaneously.

### 14.2 Positional Information and Efficiency

Transformers have no inherent sequence order — positional encodings (sinusoidal or learned) inject position. The original Vaswani et al. model alternates self-attention and position-wise feed-forward layers with residual connections and layer normalization. Complexity is $O(n^2)$ in sequence length for full attention, which motivates efficient variants: sparse attention, linear attention (kernelized), and retrieval-augmented approaches. Rotary position embeddings (RoPE) and ALiBi are now standard for extrapolating to longer contexts.

### 14.3 Encoder vs Decoder

Encoder-only models (BERT, RoBERTa) excel at understanding tasks (classification, NER, QA extraction). Decoder-only models (GPT family) are generative: trained with causal (left-to-right) masking, they model $P(w_t \mid w_{<t})$ and generate text autoregressively. Encoder-decoder models (T5, BART) map input to output via cross-attention — natural for translation and summarization. The decoder-only paradigm has dominated recent scaling because a single model can be prompted for any task, blurring the line between "NLP system" and "general language model."

## 15. Machine Translation: Evolution and Evaluation

### 15.1 Statistical MT Pipeline

Phrase-based SMT decomposed translation into: translation model (phrase translation probabilities from aligned corpora via IBM Model 4 / HMM alignments), language model (target-side fluency), and decoding (beam search maximizing $P(e|f) \propto P(f|e)P(e)$). The system was modular, interpretable, and data-hungry — Google Translate served billions of users on this architecture for years.

### 15.2 Neural MT

Seq2seq with attention (Bahdanau, Luong) replaced phrase tables with continuous representations. The Transformer (Vaswani et al., 2017) made training parallelizable and set the modern architecture. Multilingual models (mBERT, XLM-R, M2M-100, NLLB) share parameters across languages, enabling zero-shot translation between pairs never seen in training. Quality is measured by BLEU (n-gram precision with brevity penalty), chrF (character n-grams, more robust for morphologically rich languages), and COMET (neural metric trained to correlate with human judgments). BLEU's known weakness — rewarding literal n-gram overlap while penalizing valid paraphrase — is why neural metrics have largely replaced it for model selection.

### 15.3 Low-Resource Strategies

Back-translation (translate target-side monolingual text to source, creating synthetic parallel data), multilingual transfer (pivot through a high-resource language), and self-supervised pretraining on monolingual data are the standard toolkit. Truly low-resource pairs remain hard: evaluation itself is unreliable because reference translations are scarce and noisy.

## 16. Information Extraction and Knowledge Graphs

### 16.1 Pipeline Stages

Modern IE pipelines: document segmentation → sentence splitting → tokenization → NER → relation extraction → coreference → event extraction → knowledge-graph population. End-to-end neural models (e.g., for relation extraction) jointly encode entity pairs and relations, replacing pipelined approaches whose errors compound. Distant supervision generates training data by aligning knowledge-base facts with text mentioning the entities — noisy labels, but scalable; multi-instance learning handles the noise by assuming at least one sentence per entity pair expresses the relation.

### 16.2 Knowledge Graph Construction

Entities and relations are normalized to ontologies (schema.org, Wikidata properties, domain ontologies like GO for biology). The construction pipeline reconciles surface forms ("IBM," "International Business Machines," "Big Blue") via entity linking to a knowledge base (Wikipedia/Wikidata anchors). Temporal knowledge graphs add validity intervals to facts ("wasCEO of" has start/end dates) — essential for question answering over time-varying facts.

## 17. Question Answering and Retrieval-Augmented Generation

Reading comprehension (SQuAD-style extractive QA) predicts answer spans from context — solved to superhuman levels on benchmarks, though benchmark saturation hides brittleness to adversarial and out-of-domain inputs. Open-domain QA retrieves relevant documents (BM25 + dense retrievers like DPR) then extracts or generates answers. Retrieval-augmented generation (RAG) couples a retriever with a generator: the LLM conditions on retrieved passages, reducing hallucination and enabling citation — now the dominant architecture for enterprise Q&A. Evaluation pitfalls: extractive metrics (EM, F1) don't measure faithfulness; LLM-as-judge metrics are scalable but inherit the judge's biases.

## 18. Speech Processing and Dialogue Systems

ASR converts audio to text: modern systems use convolutional front-ends (log-Mel spectrograms) feeding conformer or transformer encoders, trained with connectionist temporal classification (CTC) or attention-based encoder-decoder loss on thousands of hours of transcribed speech. WER (word error rate) is the metric, but it penalizes all errors equally — a homophone error matters less than a negation flip, which is why task-specific metrics exist. TTS inverts the pipeline: text → acoustic features → neural vocoder (e.g., WaveNet-style autoregressive or GAN/diffusion vocoders). Dialogue systems add turn-taking, intent classification, slot filling, and dialogue-state tracking — the latter is the hard part, since state must persist across turns and handle corrections ("no, I meant Tuesday"). Spoken language understanding inherits all of NLP's ambiguity problems plus disfluencies ("um," false starts, self-corrections) that written text lacks, which is why ASR post-processing and spoken-dialogue training data remain specialized.

## 19. Evaluation, Bias, and Robustness

NLP evaluation has three intertwined problems. First, benchmark saturation: models exceed human performance on standard test sets, yet fail on adversarial inputs, typographical errors, and distribution shifts — benchmarks measure capability on a narrow slice. Second, bias: models trained on web text reproduce demographic, cultural, and linguistic biases (e.g., sentiment classifiers performing worse on African American Vernacular English; coreference systems linking "the doctor/nurse" to gendered pronouns). Mitigations include counterfactually augmented data, bias benchmarks (Winogender, StereoSet), and explicit fairness constraints. Third, robustness: small perturbations (character swaps, paraphrase) can flip predictions — certified defenses and adversarial training help but rarely eliminate the problem. The deeper issue is that NLP metrics (accuracy, F1, BLEU, ROUGE) measure agreement with reference annotations, not correctness or helpfulness — which is why human evaluation and task-specific rubrics remain necessary for high-stakes deployment.

## 20. Tokenization and Subword Representations

Tokenization is the interface between raw text and model input, and its choices matter more than they appear. Word-level tokenization gives semantic units but explodes vocabulary size and fails on rare words and morphology. Character-level avoids OOV but produces very long sequences and forces the model to relearn morphology from scratch. Subword tokenization — byte-pair encoding (BPE), WordPiece, SentencePiece (unigram language model) — splits text into units between these extremes: frequent words stay whole, rare words decompose into meaningful fragments ("unhappiness" → "un", "happiness"), and any string is representable. The trade-offs: BPE is greedy and deterministic given merge ranks; SentencePiece's unigram model samples segmentations probabilistically and treats the input as a raw stream without pre-tokenization, which handles languages without whitespace (Chinese, Japanese, Thai) more gracefully. Tokenization affects everything downstream: sequence length (cost), morphological fidelity, cross-lingual transfer (shared subwords across related languages), and even fairness (token counts differ across languages, biasing multilingual model comparisons).

## 21. Cross-Lingual Transfer and Multilingual Models

Multilingual models exploit shared subword vocabularies and transformer capacity to transfer knowledge across languages. mBERT and XLM-R pretrain on concatenated Wikipedia dumps in ~100 languages; because related languages share subwords and syntactic patterns, representations transfer — a model fine-tuned on English NER often performs reasonably on typologically similar languages zero-shot. The hard cases are linguistically distant languages (agglutinative, tonal, non-Latin script) and true low-resource languages with little pretraining data. Massively multilingual models (e.g., PaLM, GPT-class models trained on web-scale multilingual corpora) push this further but exhibit the "curse of multilinguality" — capacity shared across languages dilutes per-language performance. Practical guidance: for a target language, fine-tune on whatever labeled data exists even if small; use translate-train (translate training data to target language) or translate-test (translate test inputs to a high-resource language and back) as baselines; and always evaluate per-language rather than reporting a single aggregate score, which hides catastrophic failures on minority languages.

## 22. Exercises

1. Derive the CKY recurrence for PCFG parsing and compute its time complexity; explain why grammar binarization is required.
2. Implement add-k smoothing for a bigram model on a toy corpus and compute the perplexity of a held-out sentence; then explain what Kneser–Ney would change.
3. Write the self-attention computation for a 3-token sequence with $d_k = 2$ by hand (or in code): compute $QK^T$, apply softmax, multiply by $V$.
4. Compare HMM and CRF sequence labeling: what does each model, what does each assume, and why did CRFs replace HMMs for NER?
5. Explain why masked-language-model pretraining (BERT) and causal-language-model pretraining (GPT) produce models suited to different downstream tasks, and how instruction tuning changes the picture.
6. A BLEU score of 35 for English–French MT — interpret it, and explain two ways a better model could score lower on BLEU while being preferred by humans.

## 23. Further Reading

- Jurafsky & Martin, *Speech and Language Processing* (3rd ed., draft online) — the definitive modern text.
- Manning & Schütze, *Foundations of Statistical NLP* (1999) — classic, still relevant for foundations.
- Goldberg, *Neural Network Methods for NLP* (2020) — concise deep-learning-focused treatment.
- Vaswani et al., "Attention Is All You Need" (2017); Devlin et al., "BERT" (2019); Brown et al., "Language Models are Few-Shot Learners" (2020) — the transformer lineage.
- Eisenstein, "Introduction to Natural Language Processing" (2023, MIT Press Open Access) — modern, free, and up to date on LLM-era NLP.
- For historical foundations: Chomsky's *Syntactic Structures* (1957) and the papers introducing Word2Vec (Mikolov et al., 2013) are worth reading in original form.
- For multilingual and low-resource work, the *Proceedings of ACL* and *TACL* are the primary venues; shared tasks (WMT, XTREME) provide standardized benchmarks.
