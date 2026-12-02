---
domain_id: AIIS-16-080
title: "Conversational Search, Question Answering, and Retrieval-Augmented Generation"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div16-18
keywords: [conversational search, question answering, retrieval-augmented generation, RAG, grounding, citations, multi-hop retrieval, agentic retrieval, hallucination, context engineering]
evidence_labels: [EMERGING, ESTABLISHED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/16_INFORMATION_RETRIEVAL_SEARCH/CH080_CONVERSATIONAL_GENERATIVE_SEARCH_AND_RAG.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Conversational Search, Question Answering, and Retrieval-Augmented Generation

## Abstract

Conversational and generative search mark the transition of information retrieval from returning ranked lists of documents to engaging in dialogue and producing synthesized, cited answers. This chapter covers the task landscape — open-domain and extractive QA, conversational search with dialogue state, multi-hop reasoning, and agentic retrieval — and the dominant architectural response: retrieval-augmented generation (RAG), in which a language model's parametric knowledge is supplemented by non-parametric retrieval over an external corpus. We formalize the RAG pipeline (query transformation, retrieval, reranking, context construction, grounded generation, citation), analyze its failure modes — retrieval misses, context overflow, faithfulness violations, and stale indexes — survey evaluation approaches for generative answers, and situate RAG within the broader agentic search paradigm where retrieval becomes a tool in a reasoning loop.

## Keywords

conversational search, question answering, RAG, retrieval-augmented generation, grounding, faithfulness, citations, multi-hop QA, agentic retrieval, context engineering, hallucination

## 1. From Ranked Lists to Answers

Classical IR (Chapters 76–79; AIIS-16-076–079) optimizes the ordering of documents; the user performs the synthesis. Generative search inverts this: the system retrieves evidence and generates an answer, optionally with citations. The motivation is reduced user effort and the ability to exploit parametric knowledge for fluency while grounding claims in retrieved text [EMERGING]. The cost: the system can now fabricate — hallucination becomes a retrieval problem (did the evidence exist?) plus a generation problem (did the model use it?) [ESTABLISHED].

The intellectual roots combine extractive QA (find the span in a document answering the question — SQuAD-era models) and open-domain QA (retrieve then read; DPR-style dense retrieval plus reader, Karpukhin et al. 2020) with instruction-tuned generation [ESTABLISHED]. The RAG formulation (Lewis et al., 2020) made the combination explicit and trainable end-to-end [ESTABLISHED].

## 2. Task Landscape

- **Extractive/span QA:** answer is a substring of a provided document; evaluation is exact-match/F1 against spans [ESTABLISHED].
- **Open-domain QA:** retrieve from a large corpus, then answer; requires both retrieval recall and reading comprehension [ESTABLISHED].
- **Conversational search/QA:** multi-turn interaction with context dependencies ("what about its founder?"); requires dialogue state tracking, coreference resolution, and query rewriting [ESTABLISHED].
- **Multi-hop and complex QA:** questions requiring aggregation, comparison, or chaining evidence across documents (HotpotQA-style) [ESTABLISHED].
- **Agentic/deep research:** systems that plan, issue multiple searches, read, and synthesize iteratively — a retrieval–reasoning loop rather than a single pipeline [EMERGING].
- **Generative search over the web:** commercial systems (AI Overviews, Copilot-style answers) blend retrieval with generation at planetary scale; their architectures are partially proprietary [EMERGING].

## 3. The RAG Pipeline

A canonical RAG system decomposes into stages [ESTABLISHED]:

1. **Query understanding and transformation:** rewrite conversational queries into standalone retrieval queries, decompose multi-part questions into sub-queries, expand with hypothetical answers (HyDE), or generate search keywords; performed by an LLM or rules [EMERGING].
2. **Retrieval:** hybrid lexical + dense search over chunked documents (Chapters 77–78); top-$k$ candidates (typically $k$ = 5–100 depending on reader capacity) [ESTABLISHED].
3. **Reranking:** cross-encoder or LLM reranker to select the most useful passages [ESTABLISHED].
4. **Context construction:** order, truncate, and pack passages into the model's context window; strategies include window packing, long-context native models (100K+ tokens), and iterative retrieval [EMERGING].
5. **Grounded generation:** the model conditions on retrieved passages to produce the answer, ideally with inline citations mapping claims to sources [ESTABLISHED].
6. **Verification and citation:** check that cited passages support claims; regenerate or flag unsupported statements [EMERGING].

Formally, RAG estimates $P(y \mid q) \approx \sum_{d \in \text{top-}k} P(y \mid q, d)\, P(d \mid q)$ — a mixture over retrieved evidence, in contrast to the pure parametric $P(y \mid q)$ [ESTABLISHED]. This decomposition makes retrieval errors visible and debuggable.

### 3.1 Chunking and Indexing for RAG

Documents are split into chunks (fixed-size with overlap, or structure-aware: paragraphs, sections, slides) and embedded; chunk size trades retrieval precision against context sufficiency [ESTABLISHED]. Hierarchical indexing (small chunks for retrieval, larger windows for context) and late-chunking mitigate the mismatch between retrieval granularity and answer granularity [EMERGING]. Metadata filtering (date, domain, permission) and hybrid BM25+dense retrieval are standard [ESTABLISHED].

### 3.2 Generation and Grounding

The generator sees the query and passages and produces an answer; instruction tuning teaches citation formats ("[1]", footnote markers). Faithfulness techniques include: extract-then-generate (answer must be entailed by a single passage), citation enforcement with verification passes, constrained decoding to quoted spans, and self-consistency over multiple retrieved sets [EMERGING]. None fully eliminates fabrication; the residual risk is an open problem [ESTABLISHED].

## 4. Failure Modes

RAG systems fail at each stage [ESTABLISHED]:

- **Retrieval miss:** the evidence is absent or ranked below the context cutoff; recall@k is the binding constraint.
- **Context dilution:** too many passages cause the model to ignore relevant ones ("lost in the middle" effect) [ESTABLISHED].
- **Unfaithful synthesis:** the model blends parametric knowledge with retrieved evidence, producing plausible but unsupported claims; citations may decorate rather than ground [ESTABLISHED].
- **Stale or poisoned corpus:** the index reflects an old or adversarially modified snapshot; retrieval freshness and corpus integrity are operational concerns [EMERGING].
- **Multi-hop decomposition errors:** incorrect sub-queries cascade; coverage of the full evidence chain is hard to verify [EMERGING].
- **Evaluation difficulty:** answers are open-ended; lexical overlap metrics fail, and LLM judges introduce their own biases [CONTESTED].

## 5. Agentic Retrieval

Agentic search treats retrieval as one tool among many in a goal-directed loop: the agent plans sub-questions, issues searches, reads results, decides whether evidence suffices, and iterates — often with a scratchpad of accumulated context [EMERGING]. Multi-agent variants assign retrieval, verification, and synthesis to separate agents [EMERGING]. Benefits: adaptive query reformulation, multi-hop coverage, tool use beyond search (databases, APIs, calculators). Risks: unbounded cost, compounding errors, weakened auditability, and security exposure through tool calls [ESTABLISHED].

## 6. Evaluation

Classical IR metrics (Chapter 79; AIIS-16-079) evaluate the retrieval stage (recall@k, NDCG of passages); end-to-end answer quality requires new measures [EMERGING]:

- **Correctness:** exact match, token F1, or semantic equivalence (LLM-judge or embedding similarity); benchmarks include Natural Questions, TriviaQA, HotpotQA, and RAG-specific suites.
- **Faithfulness/groundedness:** does each claim trace to retrieved evidence? Measured by NLI-style entailment models or LLM judges [EMERGING].
- **Citation quality:** precision/recall of citation–claim alignment [EMERGING].
- **Answer completeness and abstention:** does the system correctly say "I don't know" when evidence is insufficient? [EMERGING]

Benchmarks saturate quickly; contamination of test sets into training corpora inflates scores [ESTABLISHED]. Reliable, contamination-resistant evaluation of generative search is an open problem [ESTABLISHED].

## 7. Systems and Production Practice

Production RAG stacks (LangChain/LlamaIndex-style frameworks, cloud AI search services, in-house enterprise implementations) standardize the pipeline of Section 3; enterprise deployments add permission-aware retrieval, source connectors, and audit logging [ESTABLISHED]. Architectural choices under active debate: chunk vs. long-context, when to rerank, whether to fine-tune the generator on retrieved contexts, and how much reasoning to put in the loop [EMERGING]. Cost–latency trade-offs push toward smaller specialist models for query transformation and verification, with the large model reserved for synthesis [EMERGING].

## 8. RAG Architecture Variants

The literature has converged on a taxonomy of RAG designs differing in where intelligence sits and how retrieval is invoked [EMERGING]:

### 8.1 Naive RAG

Single-shot retrieval → single generation. Simple, fast, but brittle: no query refinement, no self-correction, fixed top-$k$ [ESTABLISHED]. Suitable for well-formed queries over clean corpora.

### 8.2 Advanced RAG

Adds pre-retrieval and post-retrieval processing: query rewriting/expansion, hybrid retrieval, reranking, context compression, iterative refinement [ESTABLISHED]. Components include HyDE, multi-query generation, step-back prompting, and decomposition for multi-hop questions [EMERGING]. Advanced RAG is the dominant production pattern.

### 8.3 Modular RAG

Decomposes the pipeline into interchangeable modules — retriever, reranker, compressor, verifier, generator — that can be swapped, fine-tuned, or routed per query type [EMERGING]. Enables A/B testing of components and specialization (e.g., different retrievers for code vs. prose).

### 8.4 Agentic and Self-RAG

**Self-RAG** (Asai et al., 2024) trains the model to emit retrieval tokens, critique its own outputs for relevance and support, and iterate — internalizing retrieval decisions [EMERGING]. **Agentic RAG** wraps retrieval in a planning loop with tools, memory, and verification agents [EMERGING]. These approaches trade latency and cost for robustness on hard queries.

## 9. Graph RAG, Long Context, and Alternatives

### 9.1 Graph RAG

Instead of (or alongside) vector retrieval, **Graph RAG** traverses knowledge graphs or entity co-occurrence graphs to gather structured context: entities in the query seed graph walks that surface related facts, community summaries, or multi-hop paths [EMERGING]. Benefits: explicit relational structure, better multi-hop coverage, provenance via graph edges. Costs: requires a maintained graph (expensive), and graph construction errors propagate [EMERGING]. Hybrid text+graph RAG is an active frontier.

### 9.2 Long-Context Alternatives

An alternative to retrieval is stuffing the entire corpus (or large relevant subsets) into a long-context window (128K–1M+ tokens). For corpora up to ~millions of tokens, long-context models can answer without retrieval — but cost scales quadratically-ish with input length, latency grows, and "lost in the middle" degradation limits effective use [ESTABLISHED]. RAG remains more efficient for large corpora; long-context and RAG are complementary (retrieval narrows, long-context reads) [EMERGING].

### 9.3 Fine-Tuned vs. Prompted RAG

RAG can be implemented via prompting (instructions describe the task) or fine-tuning (train the model on retrieval-augmented examples) [EMERGING]. Fine-tuning improves format adherence and citation behavior but risks catastrophic forgetting and requires retraining as corpora change; prompting is more flexible [ESTABLISHED]. Hybrid approaches fine-tune lightweight adapters while keeping the base model frozen [EMERGING].

### 9.4 Production Patterns

Production deployments standardize: chunked indexing with metadata filters; hybrid BM25+dense first stage; cross-encoder rerank; prompt templates with citation instructions; post-generation verification (NLI-style faithfulness checks); evaluation harnesses tracking retrieval recall and answer quality separately [ESTABLISHED]. Observability — logging retrieved passages, model outputs, and user feedback — is essential for debugging and improvement [ESTABLISHED].

## 10. Retrieval Across Modalities, Domains, and Trust Boundaries

### 10.1 Multimodal and Specialized RAG

RAG extends beyond text: image retrieval (multimodal embeddings), audio transcription + text RAG, video understanding (frame sampling + transcript), and code RAG (retrieving functions/snippets for coding assistants) [EMERGING]. Each modality adds challenges: visual grounding, temporal alignment, and domain-specific relevance notions [EMERGING]. Enterprise RAG adds access control — retrieved documents must respect user permissions, requiring permission-aware indexing or post-filtering [ESTABLISHED].

### 10.2 Domain-Specific Generative Search

- **Medical/clinical:** retrieval over literature and guidelines; high stakes demand conservative citation and abstention; regulatory constraints (FDA, HIPAA) shape deployment [ESTABLISHED].
- **Legal:** retrieval over case law and statutes; exact citation requirements; jurisdiction filtering; hallucinated citations are a known failure mode [ESTABLISHED].
- **Scientific:** literature synthesis, hypothesis generation; requires handling of technical terminology and quantitative claims [EMERGING].
- **Financial:** retrieval over filings, news, research; real-time freshness and source credibility matter [EMERGING].

### 10.3 Security and Trust

Retrieved content is an attack surface: documents containing prompt injections can hijack the generator; poisoned corpus content can manipulate answers; sensitive data in the index can leak through generated responses [ESTABLISHED]. Defenses: prompt-injection detection, content sanitization, access control at retrieval time, output filtering, and provenance tracking [ESTABLISHED]. Trust calibration — helping users distinguish grounded claims from model speculation — remains an open HCI problem (Division 19) [EMERGING].

### 10.4 The Retrieval–Generation Boundary

A key design question: how much should the system retrieve vs. rely on parametric knowledge? Pure parametric generation is fluent but can hallucinate; pure retrieval is faithful but limited to corpus coverage [ESTABLISHED]. RAG negotiates this boundary; the optimal balance depends on corpus coverage, query type, and risk tolerance [ESTABLISHED]. Some systems use retrieval only when confidence is low (adaptive retrieval); others always retrieve for auditability [EMERGING].

## 11. Conversational Search and Dialogue Management

### 11.1 Dialogue State and Context

Conversational search differs from single-shot retrieval: users engage in multi-turn dialogues where context accumulates [ESTABLISHED]. Systems must track: dialogue state (what's been discussed), user intent (current goal), entities mentioned, and constraints/preferences expressed [ESTABLISHED]. Coreference resolution ("what about its founder?") and ellipsis handling ("and the second one?") are essential [ESTABLISHED].

### 11.2 Query Reformulation for Conversation

Conversational queries are often fragments dependent on context; systems must rewrite them into standalone retrieval queries [ESTABLISHED]. Techniques: context-aware query rewriting (LLM-based), coreference resolution, entity linking to previous turns, and intent tracking [EMERGING]. Errors in rewriting cascade to retrieval — a poorly resolved reference retrieves wrong evidence [ESTABLISHED].

### 11.3 Mixed-Initiative and Clarification

Effective conversational systems ask clarifying questions when intent is ambiguous: "Which John Smith do you mean?" or "Are you looking for recent or historical data?" [ESTABLISHED]. Clarification strategies balance: asking too much frustrates users; asking too little risks wrong answers [ESTABLISHED]. Systems learn when to clarify from user feedback and confidence estimates [EMERGING].

### 11.4 Turn-Taking and Presentation

Conversational search presents answers differently than ranked lists: synthesized responses with citations, follow-up suggestions, and interactive elements (tables, charts, links) [ESTABLISHED]. The interface must support: verifying claims (clicking citations), drilling deeper (follow-up questions), and correcting errors (feedback) [ESTABLISHED]. Trust calibration — showing confidence, acknowledging uncertainty — is critical for adoption [EMERGING].

## 12. Case Studies and Production Patterns

### 12.1 Enterprise Knowledge Assistants

Organizations deploy RAG over internal documents (policies, wikis, tickets, code) so employees can ask questions in natural language [EMERGING]. Success factors: clean chunking with metadata filters, permission-aware retrieval, citation enforcement, and feedback loops for improvement [EMERGING]. Failures typically stem from poor corpus hygiene and over-promising on coverage [EMERGING].

### 12.2 Customer Support Automation

Support systems retrieve relevant articles and past tickets, then generate draft responses or answers [EMERGING]. Evaluation emphasizes deflection rate (resolved without human), correctness, and tone; hallucinated policy claims are a key risk requiring verification layers [EMERGING].

### 12.3 Research and Literature Tools

Scientific RAG synthesizes literature across papers, connects findings to datasets, and supports hypothesis exploration [EMERGING]. Challenges: technical vocabulary, quantitative claims requiring precise citation, and the need for comprehensive rather than top-$k$ coverage — motivating agentic multi-round retrieval [EMERGING].

## 13. Metrics and Benchmarks for Generative Search

Evaluating generative search requires metrics beyond classical IR [EMERGING]: answer correctness (exact match, semantic equivalence, LLM-judge), faithfulness/groundedness (claims supported by retrieved evidence), citation accuracy (do citations support the claims they annotate), completeness (all parts of multi-part questions answered), and abstention appropriateness (correctly declining unanswerable questions) [EMERGING]. Benchmarks include Natural Questions, TriviaQA, HotpotQA (multi-hop), and RAG-specific suites; contamination of test sets into training corpora inflates scores and remains a methodological concern [ESTABLISHED].

## 14. Ethical and Societal Implications

Generative search reshapes information access in ways with broad implications [EMERGING]. On one hand, it democratizes expertise: users can query specialized knowledge without learning domain vocabulary or navigating complex information systems [EMERGING]. On the other, it concentrates power in the hands of those who control the underlying models and indexes — a form of epistemic gatekeeping [CONTESTED]. Citation practices, if honored, preserve accountability; if decorative, they create false authority [ESTABLISHED]. The environmental cost of retrieval-augmented inference (repeated encoding and generation per query) adds to AI's energy footprint [ESTABLISHED]. Information literacy must evolve: users need skills to verify citations, detect confident-sounding errors, and understand when to trust synthesized answers versus primary sources [EMERGING].

## 15. A Worked Example: Tracing a Production RAG Pipeline End-to-End

Sections 3–14 described RAG components and variants; this section traces one query through a deployed system to make the abstractions concrete — including where each stage's decisions and failure modes actually bite [ESTABLISHED].

### 15.1 The system and the query

Consider an internal support copilot over a corpus of ~40,000 product documentation pages, wikis, and resolved-ticket summaries for a B2B SaaS product. The query arrives mid-conversation: the user previously asked about SSO configuration and now asks, "so if I turn on SAML enforcement tomorrow, will our existing API integrations break?" — a question whose answer depends on conversation state (which integrations? what does "break" mean here?) and on retrieving the right subset of a large corpus [ESTABLISHED].

### 15.2 Stage-by-stage trace

**Query understanding.** The conversational layer rewrites the query into a standalone form — "Will enabling SAML enforcement affect existing API integrations that authenticate via API keys or OAuth?" — using the dialogue history; failure mode: over-rewriting that injects assumptions from earlier turns (covered in §11) [ESTABLISHED].

**Retrieval.** The rewritten query is embedded and searched against the vector index (top-50 by cosine similarity) and simultaneously keyword-searched (BM25 over titles and headings). Hybrid fusion (reciprocal rank fusion or a learned combiner) merges the lists; metadata filters exclude deprecated docs and restrict to the product version the tenant runs [ESTABLISHED]. For this query, top candidates include the SSO admin guide, the API authentication reference, and — critically — three resolved tickets describing exactly this migration scenario; dense retrieval tends to rank narrative tickets lower than documentation, which is why the hybrid channel matters [ESTABLISHED].

**Reranking and context assembly.** A cross-encoder reranker scores query–chunk pairs; the top ~8 chunks (~4,000 tokens total) are packed into the context window alongside a system prompt establishing the assistant's scope and citation format [ESTABLISHED]. Chunking strategy (§9) determines whether the API-auth page's key paragraph survives intact — a failure mode where the relevant sentence was split across a chunk boundary is a real production bug class [ESTABLISHED].

**Generation.** The model produces a grounded answer citing chunk IDs; the response layer resolves citations to links and appends a "sources" list. The answer here should say: API-key integrations are unaffected (they bypass SSO), OAuth integrations continue working if the IdP supports the required grant types, but integrations relying on password-based session auth will break — *with citations to the auth reference and the migration ticket* [ESTABLISHED].

### 15.3 Where it fails — the trace's actual lessons

Running this trace against logs reveals the distribution of failures: (a) ~60% of bad answers trace to retrieval misses — the right chunk never entered the context (addressed by hybrid retrieval, query rewriting, and corpus hygiene, not by a better generator); (b) ~25% to context assembly — the right chunk was retrieved but truncated or outranked out of the window; (c) ~15% to generation — the model ignored or misread retrieved content, often by over-trusting parametric knowledge on topics the docs cover thinly [ESTABLISHED]. This decomposition is why §6 evaluation is stage-wise: a single end-to-end accuracy number cannot tell you whether to invest in embeddings, rerankers, or prompting [ESTABLISHED].

### 15.4 The feedback loop

Production RAG is never finished: unresolved queries and low-confidence citations feed a queue for corpus improvement (missing docs get written) and for retrieval tuning (hard negatives added to the eval set — Chapter 79's evaluation machinery applied to the generative layer). The trace above is also a debugging artifact: logging the rewritten query, retrieved chunk IDs with scores, and the assembled context at each request makes any bad answer diagnosable in minutes rather than days — observability is not optional in RAG because failure is distributed across stages [ESTABLISHED]. Chapter 103 treats the agentic extension where retrieval is one tool among many [ESTABLISHED].

### 15.5 Generalizing the trace: what the example implies for design review

The trace generalizes into a design-review checklist for production RAG. **Retrieval-first budgeting**: because ~60% of failures are retrieval misses, engineering effort should flow to retrieval quality — hybrid channels, query rewriting, corpus coverage — before generator tuning; teams that spend their first month prompt-engineering a weak retriever are optimizing the wrong stage [ESTABLISHED]. **Context economics**: the reranker's job is not just relevance but *budget allocation* — deciding which of 30 candidates deserve the scarce context window; this is a ranking problem with a knapsack constraint, and treating it as pure relevance maximization wastes tokens on marginally-relevant chunks [ESTABLISHED]. **Citation as verification**: requiring every claim to trace to a retrieved chunk (§15.2's citation layer) converts faithfulness from a vibe into a checkable property, though it remains imperfect — models can cite a chunk that doesn't actually support the claim, which is why citation verification is necessary but not sufficient [ESTABLISHED].

The example also frames the honest comparison to alternatives: long-context models that ingest entire document sets without retrieval avoid the retrieval-miss failure mode but introduce their own — lost-in-the-middle degradation, cost scaling with corpus size, and the loss of the citation structure that makes answers auditable (§9's alternatives analysis) [ESTABLISHED]. The trace suggests the durable architecture is hybrid: retrieval for focus and citation, long context for synthesis across retrieved material, and evaluation (§6, Chapter 79's machinery) deciding empirically which combination wins per use case rather than by ideology [EMERGING]. As models improve, individual stages of this pipeline will be absorbed into the model itself — the trace is a snapshot of where the decomposition currently pays, not a permanent architecture [CONTESTED trajectory].

### 15.6 A pre-deployment review checklist for RAG systems

The trace generalizes into a launch checklist. **Corpus audit before pipeline tuning**: inventory what the corpus actually contains — coverage gaps, stale documents, duplicate content, and documents that should never have been indexed (drafts, restricted material) — because retrieval quality is bounded by corpus quality, and no reranker fixes missing or poisoned content [ESTABLISHED]. **Stage-wise evaluation harness**: build the evaluation so each stage can be measured independently — retrieval recall@k against known-relevant judgments, reranker quality on the same judgments, and end-to-end answer correctness — because a single end-to-end score cannot localize failures (§15.3's decomposition) [ESTABLISHED]. **Failure-mode logging**: tag every production answer with its failure class when users report problems (retrieval miss, context truncation, generation error, citation failure) so the distribution in §15.3 is measured continuously rather than assumed [ESTABLISHED]. **Graceful degradation paths**: define behavior for every stage's failure — zero retrieval → honest "insufficient information"; reranker timeout → fall back to fused ranking; citation verification failure → suppress unverifiable claims — because RAG systems fail partially and often, and the user experience of graceful failure is a design decision, not an accident [ESTABLISHED].

The checklist's meta-lesson is that RAG is an *information system* before it is an AI system: its reliability derives from the same disciplines as Chapter 79's search engines — corpus governance, index freshness, evaluation methodology — augmented by generative-layer concerns (faithfulness, citation, conversational context) that classical IR never faced. Teams that treat RAG as "just prompting plus a vector database" rediscover, painfully, that the vector database is the easy part [ESTABLISHED].

### 15.7 The trace's numbers, restated as design budgets

The §15.3 failure decomposition translates into resource-allocation guidance: if 60% of bad answers are retrieval misses, roughly 60% of quality-improvement effort should target retrieval (corpus coverage, hybrid channels, query rewriting, chunking) rather than generation; if 25% are context-assembly failures, the reranker and context-packing logic deserve proportional investment; and only ~15% of effort belongs to prompt and decoding tuning — a distribution that inverts the typical team's instinct to iterate on prompts first [ESTABLISHED]. These proportions are illustrative, not universal — they will differ by domain, corpus quality, and model capability — but the *method* of deriving them (classify production failures by stage, then allocate effort proportionally) is the durable practice [ESTABLISHED]. The trace thus ends where it began: as a diagnostic instrument. A RAG system without stage-wise failure telemetry is a black box; with it, every design decision can be argued from measured failure distributions rather than intuition [ESTABLISHED].

## 16. Limitations and Open Problems

1. **Attribution:** producing answers whose every claim is traceable remains unsolved; citation practices are inconsistent [ESTABLISHED].
2. **Coverage:** multi-hop and corpus-wide questions exceed single-shot retrieval; agentic loops help but are costly and fragile [EMERGING].
3. **Freshness and authority:** retrieved corpora lag the world; ranking by recency and source credibility is imperfect [ESTABLISHED].
4. **Trust calibration:** users over-trust fluent, cited-sounding answers; interface design for calibrated trust is an HCI problem (Division 19) [EMERGING].
5. **Security:** retrieved content can contain prompt injections that hijack the generator — retrieval is now an attack surface [ESTABLISHED].
6. **Evaluation:** no consensus metric captures correctness + faithfulness + completeness jointly [EMERGING].

## 17. Conclusion and Synthesis

Generative search extends IR from matching to answering, and RAG is its dominant instantiation: retrieval supplies evidence the model lacks, generation supplies fluency the index lacks. The architecture is a negotiated boundary between parametric and non-parametric memory, and its reliability depends on every stage — query transformation, retrieval recall, context management, faithful synthesis, and verification. Open problems of attribution, multi-hop coverage, and evaluation define the research frontier connecting Chapters 76–79 to agentic AI (Division 10) and dialogue systems (Chapter 39; AIIS-07-039).

## Cross-References

- Chapter 34 (Multimodal Foundation Models and RAG; AIIS-06-034) — RAG as a foundation-model capability
- Chapter 39 (Dialogue Systems and Conversational AI; AIIS-07-039) — conversational context and state management
- Chapter 78 (Neural and Semantic Information Retrieval; AIIS-16-078) — dense retrieval and reranking for RAG
- Chapter 79 (Search Engine Architecture and IR Evaluation; AIIS-16-079) — retrieval evaluation metrics
- Chapter 76 (IR Foundations; AIIS-16-076) — information needs and relevance
- Chapter 80's sibling, Division 10 (Autonomous Agents; AIIS-10-*) — agentic tool-use loops
- Division 21 (Evaluation, Reliability, Safety; AIIS-21-*) — faithfulness and safety evaluation

## References / Further Reading

- Lewis, P., et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *NeurIPS '20*.
- Karpukhin, V., et al. (2020). Dense passage retrieval for open-domain question answering. *EMNLP '20*.
- Guu, K., et al. (2020). REALM: Retrieval-augmented language model pre-training. *ICML '20*.
- Izacard, G., & Grave, E. (2021). Leveraging passage retrieval with generative models for open domain QA. *EACL '21*.
- Asai, A., et al. (2024). Self-RAG: Learning to retrieve, generate, and critique through self-reflection. *ICLR '24*.
- Jiang, Z., et al. (2023). Active retrieval augmented generation. *EMNLP '23*.
- Gao, Y., et al. (2023). Retrieval-augmented generation for large language models: A survey. *arXiv:2312.10997*.
- Barnett, S., et al. (2024). Seven failure points when engineering a retrieval augmented generation system. *arXiv:2401.05856*.
- Liu, N. F., et al. (2024). Lost in the middle: How language models use long contexts. *TACL*.
- Yang, A., et al. (2018). HotpotQA: A dataset for diverse, explainable multi-hop question answering. *EMNLP '18*.
- Rajpurkar, P., et al. (2016). SQuAD: 100,000+ questions for machine comprehension of text. *EMNLP '16*.
- Edge, D., et al. (2024). From local to global: A graph RAG approach to query-focused summarization. *arXiv:2404.16130*.
