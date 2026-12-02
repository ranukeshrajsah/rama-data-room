---
id: retrieval-augmented-generation
title: "Retrieval-Augmented Generation: Grounding LLMs in External Knowledge"
domain: generative_ai
subdomain: architectures
abstract: "A comprehensive treatise on RAG: retrieval mechanisms, vector databases, chunking strategies, reranking, and applications in knowledge-intensive tasks and hallucination reduction."
keywords: ["RAG", "retrieval-augmented generation", "vector database", "semantic search", "grounding", "knowledge retrieval", "hallucination reduction"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Lewis, P. et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. NeurIPS 2020."
  - "Guu, K. et al. (2020). Retrieval augmented language model pre-training. ICML 2020."
  - "Izacard, G. et al. (2023). Atlas: Few-shot learning with retrieval augmented language models. JMLR 2023."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/10_retrieval_augmented_generation.md
document_type: document
last_reviewed: 2026-11-25
---

# Retrieval-Augmented Generation

## The knowledge problem

LLMs have limited parametric knowledge — trained on finite corpus, knowledge cutoff, may hallucinate. **RAG** grounds generation in external knowledge via retrieval.

## RAG architecture

```
Query → Retriever → Relevant Documents → Generator → Response
```

### Components

1. **Retriever**: find relevant documents from corpus.
2. **Generator**: LLM conditioned on retrieved documents.
3. **Corpus**: external knowledge base (documents, databases, APIs).

## Retrieval mechanisms

### Dense retrieval (vector search)

Embed documents and queries into vector space, find nearest neighbors:

```
sim(q, d) = q·d / (||q||·||d||)
```

**Advantages**: semantic matching, handles paraphrases.
**Disadvantages**: requires embedding model, may miss exact matches.

### Sparse retrieval (keyword search)

BM25, TF-IDF: match query terms to document terms.

**Advantages**: exact matching, interpretable.
**Disadvantages**: misses semantic similarity, vocabulary mismatch.

### Hybrid retrieval

Combine dense and sparse:
- **Reciprocal Rank Fusion (RRF)**: combine rankings.
- **Linear combination**: weighted sum of scores.

### Graph retrieval

Use knowledge graphs for structured retrieval — multi-hop reasoning over relations.

## Vector databases

Store document embeddings for efficient similarity search:

- **FAISS** (Meta): fast similarity search library.
- **Pinecone**: managed vector database.
- **Weaviate**: open-source vector database.
- **Milvus**: distributed vector database.
- **Qdrant**: Rust-based vector database.
- **Chroma**: lightweight vector database.

### Indexing

- **Flat index**: brute-force search, exact but slow.
- **IVF** (Inverted File): cluster vectors, search clusters.
- **HNSW** (Hierarchical Navigable Small World): graph-based, fast approximate search.
- **PQ** (Product Quantization): compress vectors for memory efficiency.

## Chunking strategies

Documents must be split into chunks for retrieval:

### Fixed-size chunks

Split by character/token count (e.g., 512 tokens, 50 overlap).

**Pros**: simple, consistent.
**Cons**: may split mid-sentence, lose context.

### Semantic chunking

Split at semantic boundaries (paragraphs, sections).

**Pros**: preserves meaning.
**Cons**: variable chunk sizes, may be too large/small.

### Hierarchical chunking

Multiple levels: document → section → paragraph → sentence.

**Pros**: flexible retrieval at different granularities.
**Cons**: more complex.

### Sliding window

Overlapping chunks preserve context across boundaries.

## Reranking

Initial retrieval returns top-k candidates; reranker refines:

### Cross-encoder reranking

Pass query-document pairs through transformer, score relevance.

**Pros**: more accurate than bi-encoder.
**Cons**: slower (must process each pair).

### Cohere Rerank, ColBERT

Specialized reranking models for efficiency.

## Generation with retrieval

### Prompt construction

Include retrieved documents in prompt:

```
Context:
[Document 1]
[Document 2]
...

Question: {query}
Answer:
```

### Citation generation

Model generates response with citations to retrieved documents — improves trustworthiness.

### Grounding

Model instructed to only use retrieved information — reduces hallucination.

## Advanced RAG

### Multi-hop RAG

Retrieve iteratively — answer requires multiple retrieval steps.

### Adaptive RAG

Model decides when to retrieve — not every query needs retrieval.

### Self-RAG

Model learns when to retrieve and when to generate — self-reflective.

### GraphRAG

Use knowledge graphs for structured retrieval — better for multi-hop reasoning.

### Agentic RAG

LLM agent orchestrates retrieval, reasoning, tool use — see companion agentic treatise.

## Applications

### Question answering

Answer questions using knowledge base — reduces hallucination, provides citations.

### Document summarization

Summarize long documents by retrieving relevant sections.

### Chatbots

Ground chatbot responses in company documentation, FAQs.

### Research assistance

Retrieve relevant papers, synthesize information.

### Customer support

Retrieve relevant support articles, policies.

## Evaluation

### Retrieval metrics

- **Precision@k**: fraction of retrieved docs that are relevant.
- **Recall@k**: fraction of relevant docs retrieved.
- **MRR**: mean reciprocal rank.
- **NDCG**: normalized discounted cumulative gain.

### Generation metrics

- **Faithfulness**: does response match retrieved context?
- **Answer relevance**: does response answer the question?
- **Citation accuracy**: are citations correct?

### Benchmarks

- **Natural Questions**: open-domain QA.
- **TriviaQA**: trivia questions.
- **HotpotQA**: multi-hop reasoning.

## Challenges

### Retrieval quality

Poor retrieval → poor generation. Retrieval is bottleneck.

### Context length

Retrieved documents consume context window — limits how much can be included.

### Latency

Retrieval adds latency — real-time applications need fast retrieval.

### Knowledge freshness

Corpus may be outdated — need regular updates.

## Historical context

- **2020**: RAG introduced (Lewis et al.) for knowledge-intensive NLP.
- **2021**: RETRO (DeepMind) — retrieval-augmented pretraining.
- **2022**: Atlas — few-shot learning with retrieval.
- **2023**: RAG becomes standard for enterprise LLM applications.
- **Present**: RAG + agentic systems = modern AI assistants.

## References within the treatise

Lewis et al. (2020); Guu et al. (2020); Izacard et al. (2023); Gao et al. (2023) RAG survey; Borgeaud et al. (2022) RETRO.

## Formal foundations of retrieval

### Sparse retrieval: BM25 derivation

BM25 scores a document `d` against query `q` as a sum over query terms:

```
score(q,d) = Σ_{t ∈ q} IDF(t) · [ f(t,d)·(k1+1) ] / [ f(t,d) + k1·(1 − b + b·|d|/avgdl) ]
```

where `f(t,d)` is term frequency in the document, `|d|` is document length, `avgdl` is average document length, and `k1 ≈ 1.2–2.0`, `b ≈ 0.75` are tunable constants. The IDF term is:

```
IDF(t) = ln( 1 + (N − n(t) + 0.5) / (n(t) + 0.5) )
```

with `N` documents and `n(t)` containing term `t`. The numerator saturates term-frequency contribution (a term appearing 10 times is not 10× more relevant than appearing once), while the denominator normalizes by document length — long documents don't win merely by containing more words.

**Worked example**: corpus of `N = 10,000` docs, `n("transformer") = 50` → `IDF = ln(1 + 9950.5/50.5) ≈ ln(198) ≈ 5.29`. A 400-token document with `f = 3`, `avgdl = 500`, `k1 = 1.5`, `b = 0.75`:

```
TF-part = 3·2.5 / (3 + 1.5·(0.25 + 0.75·0.8)) = 7.5 / (3 + 1.5·0.85) = 7.5/4.275 ≈ 1.75
score contribution ≈ 5.29 · 1.75 ≈ 9.27
```

### Dense retrieval math

Bi-encoder retrieval embeds query and documents independently:

```
sim(q, d) = cos(E_q(q), E_d(d)) = (E_q·E_d) / (||E_q||·||E_d||)
```

Training uses contrastive loss (InfoNCE): for a batch of `N` query–positive pairs, the loss for query `i` is

```
L_i = −log [ exp(sim(q_i, d_i)/τ) / Σ_j exp(sim(q_i, d_j)/τ) ]
```

where `τ` is a temperature hyperparameter (typically 0.02–0.1). This is the same objective family as CLIP — it pulls matching pairs together and pushes non-matches apart in embedding space.

### Hybrid fusion: Reciprocal Rank Fusion

RRF combines rankings without needing comparable score scales:

```
RRF_score(d) = Σ_r 1 / (k + rank_r(d))
```

with constant `k ≈ 60`. A document ranked 1st by BM25 and 10th by dense search scores `1/61 + 1/70 ≈ 0.0307`, beating a document ranked 5th in both (`2/65 ≈ 0.0308` is close — the formula rewards consistency across rankers). RRF is robust because it only uses ordinal ranks, not raw scores.

## Embedding models in practice

Modern RAG systems use embedding models fine-tuned for retrieval (e.g., E5, BGE, voyage/ text-embedding families, or open models like NV-Embed, GTE). Key practical choices:

- **Dimensionality**: 384–3072 dims. Higher dims improve recall slightly but increase index size and latency; 768–1024 is a common sweet spot.
- **Pooling**: mean-pooling over token embeddings, or specialized [CLS]/last-token pooling depending on the model.
- **Instruction prefixes**: retrieval-tuned models often expect a task prefix like `"Represent this sentence for searching relevant passages: "` — omitting it measurably degrades recall.
- **Matryoshka embeddings**: some models support truncating dimensions (e.g., 1024→256) for faster search with modest quality loss.
- **Domain fine-tuning**: fine-tuning the embedder on in-domain query–passage pairs typically yields larger gains than swapping to a bigger general model.

## Index structures: how ANN search works

Exact nearest-neighbor search over millions of vectors is too slow, so production systems use approximate nearest neighbor (ANN) indexes:

- **HNSW**: builds a multi-layer navigable small-world graph. Layer 0 contains all vectors; upper layers are exponentially sparser "highways." Search descends the layers greedily then explores locally. Offers the best recall/latency tradeoff for most workloads; memory-hungry (stores the full graph).
- **IVF (Inverted File)**: k-means clusters vectors into `nlist` cells at index time. Query is assigned to the `nprobe` nearest centroids and only those cells are searched. Fast but recall depends on `nprobe`; clusters can be imbalanced.
- **Product Quantization (PQ)**: splits each vector into `M` subvectors, each quantized to a codebook of 256 centroids. Compresses vectors ~8–16× (e.g., 768-d float32 → ~96 bytes), enabling billion-scale indexes in RAM. Used inside IVF or HNSW for memory reduction.
- **ScaNN / anisotropic quantization**: quantizes while preserving inner-product ranking better than naive PQ.

**Practical rule**: HNSW + PQ (or HNSW alone if RAM allows) is the default for <100M vectors; IVF-PQ scales to billions with more tuning.

## Chunking: worked example and tradeoffs

Suppose a 20-page policy document (~12,000 tokens). Options:

| Strategy | Chunk size | Overlap | Pros | Cons |
|---|---|---|---|---|
| Fixed tokens | 512 | 64 | Simple, uniform | Splits mid-sentence; context loss at boundaries |
| Fixed chars | 1000 | 200 | Language-agnostic | Arbitrary cuts |
| Semantic (by heading) | variable 300–800 | none | Respects structure | Uneven sizes; some chunks too small to embed well |
| Hierarchical | doc→section→para | via parent pointers | Multi-granularity retrieval | More complex indexing |
| Sentence-window | sentence ± N sentences | N | Small retrieval units, context preserved | More chunks per doc |

A common production pattern: **parent-child / small-to-big** — embed small chunks (128–256 tokens) for precise matching, but return the parent section (~1–2k tokens) to the generator. This decouples retrieval granularity from context budget.

**Metadata filtering**: attach `source`, `date`, `section`, `acl_tags` to each chunk and filter *before* vector search. This is often more reliable than pure semantic similarity for enterprise corpora.

## Query-side improvements

Retrieval quality is often limited by the query, not the index:

- **Query rewriting**: an LLM rewrites the raw user query into a retrieval-optimized form (expanding abbreviations, adding synonyms, decomposing multi-part questions).
- **HyDE (Hypothetical Document Embeddings)**: generate a *hypothetical answer* to the query, embed that instead of the query. The hypothetical answer is stylistically closer to real documents than a question is, improving dense recall.
- **Query expansion / multi-query**: generate several reformulations, retrieve for each, merge results.
- **Step-back prompting**: ask for the general principle first, retrieve on that abstraction.
- **Decomposition**: for multi-hop questions, split into sub-queries and retrieve per sub-query.

## Reranking in detail

Bi-encoder retrieval optimizes for speed, which limits accuracy. Rerankers trade compute for precision:

- **Cross-encoder**: concatenates query + document, runs full transformer attention, outputs a relevance score. Far more accurate than bi-encoders because tokens interact, but costs O(k) forward passes — practical only for k ≈ 20–100 candidates.
- **ColBERT / ColBERTv2**: late-interaction — encodes query and doc separately but stores per-token embeddings; scoring sums max-similarity over query tokens. Middle ground between bi- and cross-encoders.
- **LLM-as-reranker**: prompt an LLM to score or sort candidates; flexible (can use the same model as generator) but slow and expensive at scale.
- **Diversity reranking**: MMR (maximal marginal relevance) penalizes redundancy: `MMR = λ·sim(q,d) − (1−λ)·max sim(d, already_selected)`. Important when top-k results are near-duplicates (e.g., 10 versions of the same FAQ).

## End-to-end worked example

**User query**: "What's our refund policy for annual plans purchased via resellers?"

1. **Rewrite**: → "refund policy annual plan reseller purchase"
2. **Retrieve**: hybrid search over chunk index → top 30 candidates.
3. **Filter**: `metadata.plan_type == "annual" AND metadata.channel == "reseller"` → 12 remain.
4. **Rerank**: cross-encoder scores query vs. each chunk → top 5.
5. **Assemble context**: 5 chunks ≈ 1,800 tokens + system instructions.
6. **Generate**: LLM answers with inline citations `[doc_id]` per claim.
7. **Verify**: check that every numeric claim (e.g., "30-day window") appears verbatim in retrieved text; flag unsupported claims.

Total latency budget: ~50–150 ms embedding + ~30–80 ms ANN + ~200–500 ms rerank + generation time. Reranking and verification are where most engineering effort goes.

## Evaluation metrics formalized

- **Precision@k** = |relevant ∩ retrieved_topk| / k
- **Recall@k** = |relevant ∩ retrieved_topk| / |relevant|
- **MRR** = mean over queries of `1 / rank_of_first_relevant`
- **NDCG@k** = DCG@k / IDCG@k, where `DCG@k = Σ_{i=1}^{k} rel_i / log2(i+1)` and `rel_i` is graded relevance (0–3) of the i-th result; IDCG is the ideal ordering.

For generation quality: **faithfulness** (claims entailed by context — often measured with an NLI model), **answer relevance** (embedding similarity between question and answer), and **context precision/recall** (RAGAS-style metrics decomposing retrieval vs. generation errors).

## Failure modes worth knowing

- **Retrieval miss**: correct chunk never retrieved → generator hallucinates anyway. Fix: better chunking, query rewriting, hybrid search.
- **Context contradiction**: retrieved docs disagree; generator picks arbitrarily. Fix: recency/authority metadata, explicit conflict handling in prompt.
- **Lost-in-middle**: generator ignores mid-context chunks. Fix: rerank order, place most relevant chunks first/last, summarize-then-answer for many chunks.
- **Over-retrieval**: stuffing 20 chunks dilutes attention and invites irrelevant claims. Fix: tighter top-k, MMR diversity.
- **Stale corpus**: docs updated but embeddings not re-indexed. Fix: incremental indexing pipelines with versioning.

## Exercises

1. Compute BM25 for a toy corpus by hand and verify the length normalization effect.
2. Implement RRF fusion for two ranked lists and check that a doc ranked 2nd and 2nd beats one ranked 1st and 20th.
3. Explain why HyDE can hurt when the query is about a niche entity the LLM doesn't know.
4. Design a chunking scheme for API documentation that preserves code examples intact.
5. Given a faithfulness score of 0.6 and answer relevance of 0.9, diagnose which stage (retrieval vs. generation) is more likely broken and why.

## Further reading

- Lewis et al. (2020) — RAG; Guu et al. (2020) — REALM; Borgeaud et al. (2022) — RETRO.
- Gao et al. (2023) — "Retrieval-Augmented Generation for Large Language Models: A Survey."
- Izacard & Grave (2021) — DistillRetrieval; Izacard et al. (2023) — Atlas.
- Yoran et al. (2024) — "Making Retrieval-Augmented Language Models Robust to Irrelevant Context."
- Asai et al. (2024) — Self-RAG; Edge et al. (2024) — GraphRAG.

## RAG system design patterns

Production RAG is rarely a single pipeline — it's a composition of patterns chosen per workload:

### Naive RAG

Query → embed → retrieve top-k → stuff into prompt → generate. The baseline; works for simple QA but brittle (no query rewriting, no reranking, fixed chunk count).

### Advanced RAG

Adds preprocessing and postprocessing: query rewriting/expansion, hybrid retrieval, reranking, context compression (e.g., extractive summarization of chunks before prompting), and self-reflection (generate → critique → regenerate if unsupported claims detected). Most production systems are "advanced RAG" in this sense.

### Modular RAG

Treats retrieval as a pluggable module: the same LLM can use search, SQL, vector DB, or APIs interchangeably depending on query type. Routing logic (classifier or LLM decision) sends "what's our Q3 revenue" to SQL, "summarize this doc" to doc-retrieval, "current weather" to API. This blurs into agentic systems — see the agentic treatise.

### Corrective RAG (CRAG)

Adds a **retrieval evaluator**: after retrieval, a lightweight model grades relevance; if scores are low, the system triggers corrective actions — web search fallback, query reformulation, or "I don't know" abstention rather than hallucinating on bad context. This directly addresses the top production failure mode: confidently answering from irrelevant retrievals.

### Parent-document / small-to-big retrieval

As described in chunking: retrieve small precise chunks, return their parent sections to the generator. LangChain/LlamaIndex popularized this as "small-to-big" or parent-document retrievers — it measurably improves answer completeness because the generator sees surrounding context the small chunk lacks.

### Late-interaction retrieval (ColBERT-style)

Instead of a single vector per document, store per-token embeddings; scoring sums maximum query-token-to-doc-token similarities. Better fine-grained matching (e.g., matching a specific clause inside a long doc) at ~10× storage cost. ColBERTv2 compresses token vectors to make this practical at scale.

## Corpus preprocessing pipeline

Before any retrieval works, the corpus needs ingestion engineering:

1. **Extraction**: PDF/DOCX/pptx → text. Libraries: `pypdf`, `pdfplumber`, `unstructured`, `docling`. Scanned PDFs need OCR (or vision-LM captioning). Tables need structure preservation (HTML/markdown conversion, not flattened text).
2. **Cleaning**: boilerplate removal (headers/footers/nav), encoding fixes, dehyphenation, section boundary detection.
3. **Segmentation**: the chunking strategies above, plus document-structure-aware splitting (keep tables/code blocks atomic — never split a code block across chunks).
4. **Metadata enrichment**: title, section path, timestamps, ACLs, language, doc type — stored alongside embeddings for filtering and citation.
5. **Embedding + indexing**: batch embed → ANN index → store raw text (or pointers to blob storage) alongside vector IDs.
6. **Versioning & refresh**: incremental updates on document change; tombstones for deletions; periodic full re-index when the embedding model changes (embeddings are not comparable across models — a model swap requires re-embedding everything).

A subtle but critical point: **the embedding model defines the index**. Changing embedding models or dimensions invalidates the entire index — version the model identifier with every stored vector.

## Latency and cost engineering

| Stage | Typical latency | Cost driver |
|---|---|---|
| Query embedding | 5–30 ms | Embedding API call or local model |
| ANN search | 5–50 ms | Index size, nprobe/ef params |
| Reranking (cross-encoder, k=50) | 100–500 ms | k × transformer forward passes |
| Context assembly | <5 ms | Token counting |
| Generation | 0.5–5 s | Output tokens × model cost |

Optimizations: cache embeddings for repeated queries; pre-warm ANN; use smaller rerankers (ms-marco MiniLM cross-encoders run ~1 ms/pair on GPU); batch rerank calls; truncate context to the token budget rather than a fixed chunk count; stream generation so first-token latency hides retrieval cost.

## Domain-specific RAG variants

- **Code RAG**: chunk by AST/symbol boundaries (functions, classes) rather than tokens; embed with code-specific models (CodeBERT, Voyage-code); retrieval unit = whole function with docstring + signature.
- **Table RAG**: serialize tables as markdown/HTML in chunks; or use table-specific retrievers that match on schema + cell values.
- **Multimodal RAG**: embed images/figures with CLIP-style models alongside text; retrieve figures for "show me the architecture diagram" queries; requires joint index or parallel indexes with fusion.
- **Temporal RAG**: version documents by effective date; queries about "current policy" filter to latest version; bitemporal indexing (valid-time vs. transaction-time) for audit-heavy domains like legal/finance.

## Exercises (continued)

6. Sketch the CRAG decision flow as a state machine: retrieved → evaluate → {use, reformulate, fallback-web, abstain}.
7. A company switches embedding models. List everything that must be rebuilt and estimate the downtime strategy.
8. Design metadata schema for a legal-document corpus supporting: jurisdiction filter, effective-date range, privilege flag, and matter ID.
9. Compute end-to-end latency budget for a chat product requiring <800ms first-token time with a 70B generator at ~40 tok/s.
10. Compare parent-child retrieval vs. late-interaction (ColBERT) on storage, latency, and answer-quality axes for a 10M-chunk corpus.
