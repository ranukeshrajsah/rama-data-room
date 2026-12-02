---
id: nlp-10
title: "Question Answering: From Factoid Retrieval to LLM Reasoning"
domain: natural_language_processing
subdomain: question_answering
abstract: "Question answering (QA) systems answer natural language questions — from extractive span selection to abstractive generation to multi-hop reasoning. This treatise covers QA task types (factoid, list, yes/no, how-to, opinion), architectures (IR+reading comprehension, knowledge base QA, neural readers), datasets (SQuAD, Natural Questions, HotpotQA, TriviaQA), multi-hop and commonsense reasoning, conversational QA, evaluation metrics (EM, F1, ROUGE, human judgment), and the current LLM-based paradigm including retrieval-augmented generation."
keywords: [question answering, reading comprehension, SQuAD, multi-hop QA, RAG, extractive QA, abstractive QA, conversational QA, knowledge base QA]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Jurafsky & Martin SLP ch. 22, Rajpurkar et al. 2016 SQuAD, Yang et al. 2018 HotpotQA, Kwiatkowski et al. 2019 Natural Questions, Lewis et al. 2020 RAG, Gao et al. 2024 RAG survey]
evidence_class: widely_accepted_practice
related: [nlp-07, nlp-08, nlp-11]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/10_question_answering.md
document_type: document
last_reviewed: 2026-11-25
---

# Question Answering: From Factoid Retrieval to LLM Reasoning

## 1. The QA Task Spectrum

Question answering takes a question and returns an answer. Variants span a difficulty gradient:

- **Factoid QA**: short factual answers — 'What is the capital of France?' → 'Paris'. Extractive (span from source) or from knowledge base.
- **List QA**: multiple answers — 'What are the symptoms of flu?'
- **Yes/No QA**: binary verification — 'Is Paris the capital of France?'
- **How-to/Procedural QA**: instructions — 'How do I change a tire?'
- **Opinion/Subjective QA**: 'What do people think of X?'
- **Multi-hop QA**: requires combining facts from multiple sources — 'What is the birthplace of the author of Hamlet?' → Shakespeare → Stratford-upon-Avon.
- **Conversational QA**: multi-turn dialogue with context — follow-up questions ('And when was he born?').
- **Abstractive QA**: generate answers not verbatim in source — summarization-flavored.
- **Commonsense/implicit reasoning**: 'Can you iron a shirt with a candle?' — requires world knowledge.

## 2. Extractive QA and Reading Comprehension

The dominant paradigm ~2016–2020: given a passage and question, extract the answer span.

### 2.1 Architecture

Classic pipeline: retrieve relevant passage → read and extract answer span.

- **BiDAF** (Seo et al. 2017): bidirectional attention flow — attention between question and passage at multiple layers.
- **QANet** (Yu et al. 2018): convolution + self-attention (no recurrence).
- **BERT-based readers**: BERT/RoBERTa fine-tuned on SQuAD-style data — [CLS] + start/end position prediction. Standard until LLMs.
- **Long-document readers**: Longformer, BigBird handle book-length contexts.

### 2.2 Datasets

- **SQuAD** (Rajpurkar et al. 2016): Wikipedia paragraphs + crowdworker questions, answer spans annotated — 100k+ questions. SQuAD 2.0 added unanswerable questions.
- **Natural Questions** (Kwiatkowski et al. 2019): real Google search queries — more natural, harder than SQuAD.
- **TriviaQA, SearchQA**: trivia questions requiring retrieval.
- **MLQA, TyDi QA, XQuAD**: multilingual QA.
- **NarrativeQA, DuoRC, QuAC**: longer contexts, conversational.

Extractive QA saturated quickly — BERT exceeded human performance on SQuAD within a year of release. Progress moved to harder tasks.

## 3. Multi-Hop and Complex Reasoning

### 3.1 Multi-hop QA

Questions requiring evidence from multiple documents/passages:

- **HotpotQA** (Yang et al. 2018): Wikipedia paragraphs, questions requiring 2-hop reasoning; supporting facts annotated for interpretability.
- **2WikiMultiHopQA, MuSiQue**: harder multi-hop datasets.
- **Approaches**: retrieve multiple passages → graph-based reasoning over entity links → iterative retrieval (retrieve, read, identify missing info, retrieve again). Graph neural networks over passage graphs.

### 3.2 Commonsense and implicit reasoning

- **CommonsenseQA, SocialIQA**: require world knowledge not in text.
- **StrategyQA**: yes/no questions requiring implicit multi-step reasoning ('Would a paper towel melt in the oven?').
- **Approaches**: knowledge graph integration, LLM chain-of-thought, retrieval of commonsense knowledge (ConceptNet, ATOMIC).

## 4. Abstractive and Generative QA

Generate answers rather than extract spans:

- **Sequence-to-sequence models**: T5/BART fine-tuned on QA pairs — generate fluent answers.
- **RAG** (Lewis et al. 2020): retrieve documents → condition generation on retrieved passages — combines parametric knowledge with up-to-date retrieval. Foundation of modern QA systems.
- **Long-form QA**: ELI5, QuALITY — generate paragraph-length answers.

## 5. Knowledge Base QA

Structured approach: parse question → query knowledge base (Freebase, Wikidata, DBpedia).

- **Semantic parsing**: map question to logical form (SPARQL, λ-calculus) → execute query.
- **Datasets**: WebQuestions, ComplexWebQuestions, LC-QuAD.
- **Challenges**: compositional questions, KB coverage gaps, entity linking errors, handling questions outside KB scope.

KB QA gives precise answers when KB covers the domain; neural QA handles open-domain but risks hallucination.

## 6. Conversational QA

Multi-turn dialogue with context:

- **QuAC, CoQA**: question-answering dialogue datasets.
- **Challenges**: coreference resolution ('And when was he born?'), context tracking, answer reformulation, handling unanswerable questions gracefully.
- **Modern approach**: LLM-based dialogue with conversation history — natural but requires careful prompting to avoid hallucination and maintain consistency.

## 7. The LLM Era

Modern QA is dominated by LLMs:

- **Closed-book QA**: parametric knowledge — LLMs answer directly from training. Fast but prone to hallucination, stale knowledge.
- **Open-book/RAG QA**: retrieve relevant documents → LLM reads and answers — more accurate, current, verifiable. Standard for production QA.
- **Agentic QA**: LLM plans multi-step retrieval + reasoning; uses tools (search, calculators, code execution).
- **Evaluation**: exact match (EM) and token F1 vs. reference answers for extractive; ROUGE/BERTScore for abstractive; human evaluation for open-ended.

### 7.1 Failure modes

- **Hallucination**: fluent wrong answers — mitigate via retrieval grounding, citation requirements, self-consistency checks.
- **Unanswerable questions**: LLMs often guess rather than say 'I don't know' — train/prompt for abstention.
- **Adversarial questions**: misleading premises ('Why did Einstein fail his math exam?' — false premise).
- **Overconfidence**: LLMs present guesses as facts — calibration poor.

## 8. Evaluation Metrics

- **Exact Match (EM)**: prediction exactly equals reference — strict.
- **Token F1**: overlap between prediction and reference tokens — standard for extractive QA.
- **ROUGE**: n-gram overlap for abstractive answers.
- **BERTScore**: embedding similarity — semantic rather than lexical.
- **Human evaluation**: correctness, completeness, helpfulness — gold standard.
- **Calibration metrics**: does confidence match accuracy?

## 9. Applications

- **Search engines**: featured snippets, knowledge panels — Google/Bing answer boxes.
- **Virtual assistants**: Siri/Alexa/Google Assistant answer questions.
- **Customer support**: FAQ bots, help desk automation.
- **Education**: tutoring systems, homework help.
- **Enterprise**: internal knowledge bases, document QA for employees.
- **Research**: literature QA, systematic review assistance.
- **Accessibility**: screen readers providing answers, simplified explanations.

## 10. Open Problems

- **Trustworthy QA**: ensuring answers are correct and verifiable — citation, provenance, uncertainty quantification.
- **Multi-modal QA**: questions about images, tables, charts — DocVQA, ChartQA, AI2D.
- **Temporal reasoning**: 'What was the population in 1990?' — requires time-aware retrieval and reasoning.
- **Personalized QA**: answers tailored to user's knowledge level, context, history.
- **Real-time QA**: answering from live data (sports scores, stock prices, news).
- **Evaluation gaps**: benchmarks saturate; need harder, more realistic evaluation.

## 11. Summary

Question answering evolved from extractive span selection (SQuAD era) through multi-hop reasoning (HotpotQA) to LLM-based generative QA with retrieval augmentation. The field's trajectory mirrors NLP broadly: specialized models → general-purpose LLMs + retrieval. Core challenges remain hallucination, trustworthy verification, handling unanswerable questions, and evaluation beyond surface metrics. RAG has emerged as the dominant paradigm for production QA, combining parametric knowledge with up-to-date retrieval.

## 12. Deep Dive: Extractive QA Architecture

### 12.1 The BiDAF model in detail

BiDAF (Seo et al. 2017) was the first model to exceed human performance on SQuAD. Its architecture:

1. **Character-level CNN + word embeddings**: each token gets a representation combining word embedding + character CNN (captures morphology).
2. **Contextual BiLSTM**: passage and question encoded separately by bidirectional LSTMs — captures sequential context.
3. **Attention layer**: question-to-passage and passage-to-question attention — the model learns which passage words are relevant to the question.
4. **Attention-flow layer**: the key innovation — passage representations are updated by question-aware attention at multiple granularities (word-level, phrase-level via modeling layer).
5. **Output layer**: two separate classifiers predict start and end positions of the answer span — softmax over all passage positions.

Training: cross-entropy on start and end positions independently. The model learns to identify answer boundaries rather than generate text — hence "extractive."

### 12.2 BERT-based readers

BERT fine-tuned on SQuAD simplified the architecture: input = [CLS] question [SEP] passage [SEP]; output = start/end position logits from the final hidden states. The [CLS] token aggregates question-passage interaction via self-attention. This achieved ~93 F1 on SQuAD v1.1 — surpassing human performance (~86.8 F1) within a year of BERT's release.

Key insight: **pretraining transfers** — BERT's masked language modeling on Wikipedia/BookCorpus taught it enough about language structure that fine-tuning on 100k QA examples sufficed for near-human performance. This pattern (pretrain → fine-tune) became the template for all subsequent NLP tasks.

### 12.3 Long-document QA

Standard transformers have 512-token limits — books, legal documents, and codebases exceed this. Solutions:

- **Longformer/BigBird**: sparse attention patterns (local + global tokens) extend context to 4k-16k tokens.
- **Retrieve-then-read**: retrieve relevant passages first (BM25/dense retrieval), then QA on the subset — the RAG pattern.
- **Hierarchical models**: encode paragraphs independently, aggregate for document-level QA.
- **Recurrent memory transformers**: process long documents in chunks with memory carryover.

## 13. Deep Dive: Multi-Hop Reasoning

### 13.1 HotpotQA structure

HotpotQA questions require combining evidence from two Wikipedia paragraphs:

Q: "What is the birthplace of the director of Inception?"
- Hop 1: identify director of Inception → Christopher Nolan.
- Hop 2: find birthplace of Christopher Nolan → London.

Each question is annotated with supporting facts (the two paragraphs) — enabling evaluation of reasoning, not just answer accuracy.

### 13.2 Multi-hop architectures

- **Graph-based**: build entity graph from retrieved passages, reason over graph paths.
- **Iterative retrieval**: retrieve → read → identify missing info → retrieve again — the "retrieve, read, retrieve" loop.
- **Memory-augmented**: transformer with external memory storing intermediate facts.
- **Decomposition**: LLM breaks question into sub-questions, answers each, combines.

### 13.3 Why multi-hop is hard

Single-hop QA finds the answer in one passage; multi-hop requires **information integration** across documents. The model must: (a) identify what information is needed, (b) retrieve relevant evidence, (c) combine facts correctly, (d) handle cases where evidence is split or implicit. Error compounding: if hop 1 retrieves wrong evidence, hop 2 fails — cascading errors.

## 14. Deep Dive: Knowledge Base QA

### 14.1 Semantic parsing approach

KB QA maps questions to structured queries:

Q: "What movies did Spielberg direct?"
→ SPARQL: SELECT ?film WHERE { ?film wdt:P57 wd:Q8886 }  (P57 = director, Q8886 = Spielberg)

Pipeline:
1. **Entity linking**: "Spielberg" → Wikidata Q8886.
2. **Relation detection**: "direct" → P57 (director).
3. **Query generation**: construct SPARQL/λ-calculus expression.
4. **Execution**: run query against KB, format results.

### 14.2 Neural semantic parsing

Seq2seq models map questions directly to logical forms:
- Input: "What movies did Spielberg direct?"
- Output: (query (director ?x Steven_Spielberg))

Trained on question-logicalform pairs (LC-QuAD, WEBQSP). Challenges: compositional generalization (handle novel combinations of known relations), KB coverage gaps, handling questions outside KB scope.

### 14.3 KB QA vs. neural QA trade-offs

| Aspect | KB QA | Neural QA (RAG) |
|--------|-------|-----------------|
| Precision | High (structured) | Lower (generative) |
| Coverage | Limited to KB | Open-domain |
| Interpretability | High (explicit query) | Low (neural) |
| Hallucination | None (KB facts only) | Possible |
| Setup cost | High (KB construction) | Lower (retrieval index) |
| Temporal updates | Manual KB updates | Re-index documents |

Modern systems often combine: KB for structured facts, neural QA for unstructured text, RAG for hybrid.

## 15. Deep Dive: RAG Architecture in Detail

### 15.1 The retrieval-generation pipeline

Retrieval-Augmented Generation (Lewis et al. 2020) combines parametric knowledge (LLM weights) with non-parametric knowledge (retrieved documents):

1. **Indexing**: chunk documents (512-1024 tokens), embed with dense retriever (DPR, Contriever, or OpenAI embeddings), store in vector database (FAISS, Pinecone, Weaviate).
2. **Retrieval**: embed query → find top-k most similar chunks via cosine similarity → return passages.
3. **Generation**: prompt LLM with question + retrieved passages → generate answer conditioned on evidence.
4. **Citation**: include source references for verification.

### 15.2 RAG variants

- **Naive RAG**: retrieve once, generate once — simple but brittle.
- **Advanced RAG**: query rewriting, multi-query retrieval, reranking, iterative retrieval.
- **Modular RAG**: hybrid retrieval (dense + sparse), parent-child chunking, metadata filtering.
- **Agentic RAG**: LLM plans retrieval strategy, uses tools, self-corrects.

### 15.3 RAG failure modes

- **Retrieval misses**: relevant docs not retrieved → LLM answers from parametric knowledge (may hallucinate).
- **Context overflow**: too many retrieved docs → LLM loses focus or exceeds context window.
- **Conflicting evidence**: retrieved docs disagree → LLM picks one arbitrarily.
- **Stale index**: vector DB not updated → answers reflect old information.
- **Adversarial documents**: poisoned retrieval corpus → LLM generates attacker-controlled content.

## 16. Deep Dive: QA Evaluation Metrics

### 16.1 Exact Match and F1

For extractive QA with reference answer(s):

- **EM**: prediction exactly equals any reference answer — strict, binary.
- **Token F1**: F1 over token overlap between prediction and reference — partial credit.

Example: reference "Paris", prediction "Paris, France" → EM=0 (not exact), F1=0.67 (2/3 tokens match).

### 16.2 Abstractive metrics

For generative QA:
- **ROUGE**: n-gram overlap (ROUGE-1 unigram, ROUGE-2 bigram, ROUGE-L longest common subsequence) — measures content coverage.
- **BERTScore**: embedding similarity — semantic rather than lexical match.
- **BLEURT**: learned metric trained on human judgments.
- **Human evaluation**: correctness, completeness, helpfulness — gold standard.

### 16.3 Calibration and abstention

Modern QA systems should know when they don't know:
- **Abstention**: return "I don't know" or "insufficient information" when confidence is low.
- **Calibration**: predicted confidence should match actual accuracy — 80% confident answers should be ~80% correct.
- **Uncertainty quantification**: ensemble methods, self-consistency (multiple samples agree), retrieval confidence scores.

## 17. Deep Dive: Exercises

1. **Extractive QA walkthrough.** For passage "The Eiffel Tower is located in Paris. It was completed in 1889." and question "When was the Eiffel Tower completed?", trace through BiDAF: which passage tokens get highest start/end attention?

2. **Multi-hop decomposition.** Break "What is the nationality of the author of One Hundred Years of Solitude?" into sub-questions. What retrieval queries would each hop need?

3. **RAG pipeline design.** Design a RAG system for a company's internal documentation (10k PDFs). Specify: chunking strategy, embedding model, vector DB, retrieval k, reranking, prompt template, citation format.

4. **KB QA parsing.** Convert "Which universities did Einstein attend?" into a SPARQL query for Wikidata. What entity linking and relation mapping steps are needed?

5. **Evaluation design.** For an open-domain QA system, design an evaluation that tests: (a) factual accuracy, (b) abstention on unanswerable questions, (c) citation correctness, (d) temporal awareness.

## 18. Deep Dive: Landmark QA Systems

| System | Year | Approach | Benchmark |
|--------|------|----------|-----------|
| **DeepQA** | 2013 | IR + ML features | TREC QA |
| **BiDAF** | 2017 | Bidirectional attention | SQuAD 83 F1 |
| **BERT SQuAD** | 2018 | Transformer fine-tune | SQuAD 93 F1 |
| **HotpotQA baseline** | 2018 | Multi-hop graph | HotpotQA 60 F1 |
| **RAG** | 2020 | Retrieve + generate | NQ, TriviaQA |
| **DPR** | 2020 | Dense passage retrieval | Open-domain QA |
| **GPT-3 few-shot** | 2020 | LLM prompting | TriviaQA ~70% |
| **GPT-4** | 2023 | LLM + knowledge | MMLU, GPQA |
| **RAG-LLM hybrid** | 2023–24 | Retrieval + LLM | Production systems |

The trajectory shows a clear pattern: specialized extractive models → general-purpose LLMs with retrieval → hybrid systems combining parametric and non-parametric knowledge.

## 19. Deep Dive: Building a Production QA System

### 19.1 Architecture decision tree

For a document QA system (e.g., "Ask questions about our product documentation"):

1. **Corpus size <10k docs, stable**: fine-tuned extractive model on domain data.
2. **Corpus 10k-1M docs, frequent updates**: RAG with dense retrieval + LLM generation.
3. **Structured data available**: KB QA for precise answers + neural QA for unstructured.
4. **Real-time requirements**: pre-computed answers for common questions + LLM for novel.
5. **High-stakes domain**: human-in-loop verification, citation requirements, abstention.

### 19.2 RAG implementation checklist

- **Chunking**: 512-1024 tokens per chunk, overlap 50-100 tokens for context continuity.
- **Embedding**: OpenAI text-embedding-3-large, Cohere embed-v3, or open-source BGE/E5.
- **Vector DB**: Pinecone, Weaviate, Qdrant, or FAISS for self-hosted.
- **Retrieval**: top-k=5-10, hybrid search (dense + BM25), reranking (cross-encoder).
- **Generation**: GPT-4/Claude with citation-required prompt.
- **Evaluation**: answer correctness (human or LLM-judge), citation accuracy, abstention rate.

### 19.3 Common production issues

- **Retrieval misses**: relevant docs not in top-k → improve embeddings, query rewriting.
- **Context overflow**: too many docs → rerank harder, summarize retrieved docs first.
- **Conflicting sources**: docs disagree → present both with sources, let user decide.
- **Stale index**: docs updated but index not refreshed → scheduled reindexing.
- **Adversarial docs**: malicious content in corpus → content filtering, provenance tracking.

## 20. Deep Dive: Evaluation Metrics and Reader Internals

### 20.1 Exact Match and token-level F1

Extractive QA evaluation compares predicted answer spans to gold answers. **Exact Match (EM)** is the fraction of predictions identical to at least one gold answer:

$$\mathrm{EM} = \frac{1}{N}\sum_{i=1}^{N} \mathbb{1}[\hat{a}_i = a_i].$$

EM is strict — "the Eiffel Tower" vs. "Eiffel Tower" scores zero. **Token-level F1** softens this by computing precision and recall over bag-of-words tokens:

$$P = \frac{|\hat{a} \cap a|}{|\hat{a}|}, \qquad R = \frac{|\hat{a} \cap a|}{|a|}, \qquad F_1 = \frac{2PR}{P+R},$$

with token counts typically normalized (lowercased, punctuation stripped, articles removed in the original SQuAD implementation). When multiple gold answers exist, the max F1 over golds is used.

**Worked example.** Question: "Where was the treaty signed?" Gold answer: "Paris, France". Prediction A: "Paris" → tokens {paris} vs {paris, france}: P = 1/1 = 1.0, R = 1/2 = 0.5, F1 = 2·1·0.5/1.5 ≈ 0.67, EM = 0. Prediction B: "in Paris, France, on June 28" → common tokens {paris, france}: P = 2/5 = 0.4, R = 2/2 = 1.0, F1 = 0.57, EM = 0. Notice prediction A scores higher despite being less complete — token F1 rewards conciseness, which is why SQuAD systems also track answer-length distributions.

### 20.2 Answerability and abstention

SQuAD 2.0 introduced unanswerable questions — questions whose answer does not appear in the passage. A robust system must learn to **abstain** rather than hallucinate a span. Architecturally this is a three-way decision: (1) predict a start/end span; (2) predict the null span (CLS token or dedicated no-answer logit); (3) compare calibrated scores. Modern implementations add a learned "answerability" head trained with a threshold tuned for the desired precision–coverage trade-off. In production RAG systems, abstention maps to "I couldn't find that in the documents" plus offered alternatives — far preferable to a confident wrong answer.

### 20.3 Extractive reader internals

The canonical neural reader encodes question $q$ and context $c$ jointly (concatenated or via cross-attention), producing contextual vectors $h_i$ for each context token. Two output heads predict start and end positions:

$$s_i = w_s^\top h_i, \qquad e_j = w_e^\top h_j, \qquad \mathrm{score}(i,j) = s_i + e_j \;\text{for } i \le j.$$

Training maximizes the log-probability of the gold span under softmax distributions over start and end positions independently. Inference is a constrained search: the highest-scoring valid span, optionally with a length prior penalizing very long or very short spans. Improvements over this baseline include: **coattention** (BiDAF-style, letting question and context attend to each other), **self-attention encoders** (BERT/RoBERTa replace the recurrent or convolutional encoder entirely), and **query-aware contextualization** (models like REALM that jointly pretrain retriever and reader).

### 20.4 Generative readers and citation

Abstractive QA (Seq2Seq, BART, T5 fine-tunes, and modern LLMs) generates answers token-by-token rather than selecting spans. This enables answers that synthesize multiple passages but introduces hallucination risk. Production systems mitigate this with **citation-required generation**: the prompt demands each claim be followed by `[doc_id]` references, and a post-hoc verifier checks that cited spans actually support the claim. Chain-of-thought and self-consistency decoding further improve multi-hop accuracy by making intermediate reasoning explicit and voting over sampled reasoning paths.

### 20.5 Multi-hop reasoning structure

Multi-hop datasets (HotpotQA, 2WikiMultiHopQA, MuSiQue) require combining two or more supporting facts, typically across two Wikipedia paragraphs. Two solution families dominate: **graph/iterative retrieval**, which alternates retrieval and reasoning — fetch first-hop evidence, rewrite the query conditioned on it, fetch second-hop evidence; and **joint encoding**, which concatenates top-k passages into one long context and lets a transformer reason globally. The iterative approach scales better but accumulates retrieval errors; joint encoding is more robust per-question but bounded by context length and noise from irrelevant passages.

### 20.6 Exercises

1. **F1 by hand.** Compute EM and F1 for gold "the Treaty of Versailles" vs. predictions "Treaty of Versailles" and "the Treaty of Versailles, signed in 1919".
2. **Span scoring.** Given start logits [2.1, 0.5, 3.0, 1.2] and end logits [1.0, 2.5, 0.3, 1.8] over a 4-token context, find the highest-scoring valid span and compute its softmax probability under the independence assumption.
3. **Abstention design.** Propose a decision rule combining span score and answerability probability that achieves ≥95% precision on answerable questions while abstaining on unanswerable ones; state what validation data you need.
4. **Multi-hop trace.** For a HotpotQA-style question requiring two hops, write the retrieval queries a system would issue at each hop and identify where error compounding occurs.
