---
domain_id: AIIS-31-CASE-01
title: Case Study — Retrieval-Augmented Generation in Production
author_agent: agent-support-collections
status: draft
created: 2026-11-29
last_updated: 2026-11-29
keywords: [RAG, retrieval-augmented generation, enterprise AI, vector search]
evidence_labels: [ESTABLISHED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/31_CASE_STUDIES_APPLICATIONS/rag_in_production.md
document_type: document
last_reviewed: 2026-11-29
---

# Case Study — Retrieval-Augmented Generation in Production

## Problem / Context

Enterprises adopting LLM assistants face a core tension: foundation models are knowledgeable but stale, proprietary, and prone to fabrication; organizational knowledge lives in documents, tickets, wikis, and databases that models were never trained on. Retrieval-Augmented Generation (RAG; Lewis et al., 2020) emerged as the dominant architectural answer: retrieve relevant internal evidence at query time and condition generation on it, so answers are grounded, current, and attributable.

Publicly documented deployments (e.g., Perplexity's cited-answer product, enterprise copilots at firms such as Morgan Stanley and Klarna's support infrastructure, and countless internal assistants) follow the same pattern: an LLM plus an external retrieval stack, with citations as the user-facing trust mechanism.

## Method / Architecture

A canonical production RAG pipeline has five stages:

1. **Ingestion** — connectors pull documents (PDFs, Confluence, Jira, SharePoint, databases) into a processing queue.
2. **Parsing and chunking** — documents are converted to text, cleaned, and split into overlapping chunks (typically 300–1,000 tokens). Chunking strategy strongly affects recall; structure-aware splitting (by heading, table, code block) outperforms naive fixed-size splits.
3. **Indexing** — chunks are embedded with a dense encoder (e.g., a transformer bi-encoder) and stored in a vector database (FAISS, Pinecone, Weaviate, pgvector); metadata (source, timestamp, ACL) is attached for filtering.
4. **Retrieval** — a user query is embedded and searched against the index via approximate nearest neighbors (HNSW/IVF); hybrid retrieval combines dense vectors with sparse lexical scores (BM25). Results are optionally reranked by a cross-encoder or LLM.
5. **Generation** — retrieved chunks plus the query are placed in a prompt instructing the LLM to answer only from context and cite sources; citations link back to chunk metadata.

Advanced variants add query rewriting/expansion, HyDE-style hypothetical-document retrieval, multi-hop retrieval loops, and graph-based retrieval over knowledge graphs ("GraphRAG").

## Data

The corpus is the organization's own content — the defining feature of enterprise RAG. Typical composition: policy documents, support tickets, product manuals, code repositories, CRM notes. Quality issues mirror general document corpora: scanned PDFs, stale versions, duplicated content, and access-control requirements that complicate indexing (per-user ACL filtering at retrieval time is a hard engineering problem).

## Evaluation

Production RAG is evaluated on three separable axes:

- **Retrieval quality** — recall@k and nDCG against judged query sets; hybrid sparse+dense systems consistently beat either alone on heterogeneous corpora.
- **Answer quality** — faithfulness (does the answer reflect retrieved context?), answer relevance, and citation correctness, often scored by LLM-as-judge plus human spot-checks.
- **End-user outcomes** — deflection rate (tickets resolved without escalation), time-to-answer, and user satisfaction.

Benchmark suites (RAGAS-style metrics, BEIR for retrieval) exist but do not transfer cleanly to private corpora; most serious deployments maintain internal golden query sets.

## Results

Documented patterns across public deployments:

- **Support deflection** — LLM assistants with retrieval resolve a substantial fraction of routine support queries; Klarna reported its AI assistant handling the equivalent of ~700 full-time agents' chat volume (company statements, 2024). Exact figures are vendor-reported and not independently audited.
- **Search-with-sources** — Perplexity demonstrated that citation-grounded retrieval answers are preferred by users over ungrounded generation, validating the "answer + sources" UX.
- **Enterprise copilots** — finance and professional-services firms deployed internal RAG assistants for document Q&A; reported gains are in analyst hours saved, with hallucination risk managed by mandatory citations and abstention prompts.

## Lessons Learned

- **Retrieval is the bottleneck, not generation.** Most production failures trace to missing, stale, or badly chunked source material — invest in ingestion quality before model tuning.
- **Citations are the trust contract.** Systems that show verifiable sources measurably increase user trust and enable audit; citation fidelity must itself be evaluated.
- **Hybrid retrieval is the safe default.** Dense vectors miss exact terms (product codes, names); BM25 misses paraphrase. Combining both with reranking is standard practice.
- **Abstention matters.** Prompting models to say "I don't have that in the documents" reduces hallucination more effectively than any post-hoc filter.
- **Evaluation is continuous.** Corpus drift, model updates, and query distribution shifts degrade quality silently; golden sets and production monitoring are operational requirements, not optional.

## Failure Modes and Operational Details

Production RAG failures cluster into recognizable patterns: (1) **retrieval misses** — the right document exists but chunking, indexing, or query formulation fails to surface it; mitigated by hybrid retrieval, query expansion, and larger top-k with reranking. (2) **Context overload** — stuffing too many chunks degrades generation quality and inflates cost; context-window budgeting and reranking are mandatory. (3) **Stale or conflicting sources** — multiple document versions produce contradictory answers; metadata filtering by recency and authority helps but doesn't eliminate the problem. (4) **ACL leakage** — retrieving documents a user shouldn't see is a security failure; production systems filter at query time, which adds latency and complexity. (5) **Citation fabrication** — models cite plausible-but-wrong sources; citation verification (does the cited chunk actually support the claim?) is an active engineering area.

## Cross-References

- Division 06 chapters on RAG pipelines and retrieval methods (AIIS-06-*)
- Division 16 chapters on dense retrieval, hybrid search, and evaluation (AIIS-16-*)
- Division 17 chapters on vector databases and data infrastructure (AIIS-17-*)
- `32_OPEN_PROBLEMS_RESEARCH_AGENDA/open_problems.md` — hallucination and retrieval reliability

## References

- Lewis, P., et al. (2020). "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." *NeurIPS 2020*.
- Thakur, N., et al. (2021). "BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models." *NeurIPS 2021 Datasets and Benchmarks*.
- Edge, D., et al. (2024). "From Local to Global: A Graph RAG Approach to Query-Focused Summarization." *arXiv:2404.16130* (Microsoft Research).
- Company disclosures: Perplexity engineering/press materials; Klarna AI assistant announcements (2024).
