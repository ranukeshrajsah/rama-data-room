---
domain_id: AIIS-16-076
title: "Information Retrieval Foundations and the Retrieval Process"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div16-18
keywords: [information retrieval, relevance, query formulation, document representation, indexing, retrieval models, search behavior, user satisfaction, specialized IR]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/16_INFORMATION_RETRIEVAL_SEARCH/CH076_IR_FOUNDATIONS_AND_RETRIEVAL_PROCESS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Information Retrieval Foundations and the Retrieval Process

## Abstract

Information retrieval (IR) is the science and engineering of finding relevant information within large collections in response to user needs. This chapter establishes the foundations of IR as an information-science discipline: the user–information need–query distinction, the relevance problem and its inherent subjectivity, the canonical retrieval pipeline from document acquisition through indexing, query processing, matching, ranking, and presentation, and the major model families (Boolean, vector, probabilistic, language-model, and learning-to-rank) that instantiate that pipeline. It distinguishes classic IR from adjacent fields such as database querying and recommender systems, surveys the theory of search behavior and interactive retrieval, and catalogs specialized retrieval domains — enterprise, academic, legal, medical, patent, code, multimedia, geospatial, and cross-language — noting how each stresses different assumptions of the core model. [ESTABLISHED]

## Keywords

information retrieval, relevance, information need, query, document representation, inverted index, ranking, search behavior, interactive retrieval, specialized retrieval, enterprise search

## 1. Definition and Scope

Information retrieval is defined in the canonical sense as "the finding and making available of documents that contain information relevant to an information need" (Baeza-Yates & Ribeiro-Neto, *Modern Information Retrieval*, 2nd ed., 2011). The discipline sits at the intersection of information science, computer science, and human–computer interaction [ESTABLISHED]. Its core problem is not data retrieval (returning records that exactly satisfy a formal predicate, as in a relational database) but *relevance judgment*: documents are graded as useful or not, and there is typically no single correct answer [ESTABLISHED].

### 1.1 IR versus Adjacent Disciplines

IR is routinely confused with database querying, recommender systems, web search, question answering, and knowledge-graph lookup. The distinctions matter:

- **Databases (Chapter 81; AIIS-17-081):** a SQL query specifies exact predicates; results are correct or incorrect. IR queries specify *intent*; results are more or less relevant.
- **Recommender systems:** retrieve items for a user, but typically optimize preference prediction rather than explicit need satisfaction, and often use collaborative signals.
- **Web search:** the dominant commercial application of IR, but web search adds ranking factors (authority, click signals, freshness) beyond classical relevance.
- **Question answering (Chapter 80; AIIS-16-080):** retrieves evidence to synthesize an answer rather than to present a ranked list.

### 1.2 The Evolution of the Field

IR as a named discipline crystallized at the Cranfield experiments (1950s–60s), which tested whether controlled indexing and retrieval could match human relevance judgments [HISTORICAL]. The SMART system at Harvard (1958–1968) introduced the vector-space model and automated indexing [HISTORICAL]. Salton's *Automatic Text Processing* (1988) and van Rijsbergen's *Information Retrieval* (1979) codified the probabilistic turn. The TREC conference series (begun 1992) established large-scale, reproducible evaluation with pooled relevance judgments [HISTORICAL]. The web era (1994 onward) shifted emphasis toward scale, link analysis, and learning-to-rank, while the neural era (2017–present) shifted document and query representation from sparse lexical vectors to dense learned embeddings [ESTABLISHED].

## 2. Information Needs, Queries, and Users

### 2.1 The Chain of Intent

The fundamental chain is: an underlying **information need** motivates a **user**, who formulates a **query** (a surrogate for the need), which the system matches against **documents** (surrogates for information content). Taylor's levels of information need (1959) distinguish visceral need, conscious need, formalized need, and compromised need; only the formalized need is observable by the system [HISTORICAL]. This chain explains why query terms are a lossy encoding of intent and why relevance feedback exists [ESTABLISHED].

### 2.2 Query Types and Search Behavior

Empirical studies of web and enterprise search classify queries as navigational, informational, or transactional (Broder, 2002), though later work argues the typology is fluid and intent is multi-faceted [CONTESTED]. Known-item search — where the user knows the target document exists — yields different strategies than exploratory search, where the need itself is discovered through interaction [ESTABLISHED]. Belkin's ASK (Anomalous States of Knowledge) model frames retrieval as resolving an anomaly in the user's knowledge state, supporting the view that relevance is fundamentally user- and situation-dependent [HISTORICAL].

Search behavior research documents predictable patterns: few queries per session (median session length is short in web logs), heavy reliance on the first results page, rapid reformulation after failure, and frequent abandonment [ESTABLISHED]. These behavioral facts constrain system design: ranking quality at the top positions dominates aggregate metrics.

### 2.3 Relevance

Relevance has been formalized along several dimensions [ESTABLISHED]:

- **Topical relevance:** the document is about the query subject — the dominant, computable notion.
- **User relevance:** the document satisfies the user's actual need, which may include novelty, credibility, or format preferences.
- **Situational relevance:** dependence on task, time, and device.
- **Cognitive relevance** (Ingwersen): the cognitive match between document and user, including the user's knowledge state.

The gap between system-computed topical relevance and user-perceived relevance is the central unsolved problem of IR [ESTABLISHED]. Relevance is also multidimensional: Saracevic's (2007) layered model distinguishes system, topical, cognitive, situational, and motivational relevance [ESTABLISHED]. No practical system computes beyond approximations of the first two.

## 3. The Retrieval Process Model

The canonical end-to-end IR pipeline has six stages [ESTABLISHED]:

1. **Document acquisition and preprocessing:** crawling or collection import, format conversion, language detection, text extraction, tokenization, and normalization (stemming, lemmatization, stopword handling). For the web, crawling and deduplication are themselves major subproblems (Chapter 79; AIIS-16-079).
2. **Document representation:** conversion of documents into indexable structures — typically inverted indexes of terms, but also vector representations, metadata fields, and structured indexes (Chapter 78; AIIS-16-078).
3. **Index construction:** building inverted lists, positional indexes, and auxiliary structures; this stage is usually offline and batch-oriented.
4. **Query processing:** parsing, normalization, expansion (thesaurus, pseudo-relevance feedback), spelling correction, and translation (CLIR).
5. **Matching and ranking:** scoring documents against the query under a retrieval model (Chapter 77; AIIS-16-077), producing a ranked list, often with cascaded ranking — fast first-pass retrieval followed by expensive reranking.
6. **Result presentation and interaction:** snippets, highlighting, faceting, pagination, and feedback mechanisms that return the user to stages 4–5.

The process is iterative at the user level: query reformulation and click feedback close the loop, and modern systems exploit this loop at scale through click logs and learning-to-rank [ESTABLISHED].

### 3.1 Indexing and the Inverted Index

The inverted index maps each term to the list of documents containing it (a posting list), optionally with term frequencies, positions, and field weights. For a collection of $N$ documents and vocabulary of size $V$, the index supports efficient retrieval of candidate documents. Compression techniques — delta encoding of doc IDs, variable-byte or PForDelta compression of frequencies — make web-scale indexes feasible [ESTABLISHED]. Positional indexes enable phrase queries and proximity ranking. Modern engines maintain multiple indexes (lexical, vector, metadata) and fuse their results (Chapter 79; AIIS-16-079).

### 3.2 Matching Models at a Glance

Retrieval models differ in what they estimate and how:

| Family | Core quantity estimated | Representative models | Key assumption |
|---|---|---|---|
| Set-theoretic | Boolean membership | Boolean AND/OR/NOT | Exact match suffices |
| Algebraic/vector | Term-weight vectors, cosine similarity | TF-IDF, vector space | Term independence, linear geometry |
| Probabilistic | $P(R \mid d, q)$ relevance probability | Binary independence, BM25, language models | Documents and queries are samples of latent classes |
| Learning | Ranking function $f(q,d)$ minimizing loss | LambdaMART, neural rankers, dense retrievers | Labeled relevance or click data available |

## 4. Retrieval Models: Overview

This chapter sketches the model families; Chapter 77 develops the classical models formally, and Chapter 78 covers learned and neural approaches.

- **Boolean retrieval** implements exact set operations; precise but brittle, with no ranking by default.
- **Vector space and TF-IDF** represent documents and queries as weighted term vectors and rank by cosine similarity; the workhorse of classical IR.
- **Probabilistic models** (BM25, language-model approaches) estimate relevance probability and dominate production lexical retrieval.
- **Learning-to-rank (LTR)** learns ranking functions from labeled data; gradient-boosted trees on hand-crafted features were the standard before neural rerankers [ESTABLISHED].
- **Dense retrieval** embeds queries and documents into a shared semantic space and ranks by inner product or cosine similarity over approximate nearest-neighbor (ANN) indexes [EMERGING→ESTABLISHED].

### 4.1 Retrieval as Estimation

All probabilistic and learned models can be viewed as estimating the relevance probability $P(R \mid q, d)$ or a surrogate score $s(q,d)$ such that higher scores correspond to higher expected utility. The differences lie in: (a) the evidence used (term presence, term frequency, document length, field weights, link/authority features, learned embeddings); (b) the inductive biases encoded; and (c) how the score is normalized and fused [ESTABLISHED].

### 4.2 Evaluation in Brief

Retrieval is evaluated against human relevance judgments using pooled assessments (TREC methodology) and metrics including precision, recall, MAP, MRR, and NDCG; Chapter 79 develops the metric suite formally [ESTABLISHED]. A persistent caveat: benchmark relevance is topical and judged by trained assessors, not necessarily aligned with end-user satisfaction [ESTABLISHED].

## 5. Information Seeking Theory and Interaction

Information seeking is a cognitive process in which a person constructs meaning, not merely collects documents. Belkin's levels-of-abstraction framework and Marchionini's information-seeking process model describe stages of need articulation, query formulation, evaluation of results, and sense-making [HISTORICAL]. Wilson's nested model places information behavior inside cognitive, affective, and situational contexts [HISTORICAL].

Interactive IR research treats the session as a sequence of decisions under uncertainty. Features that measurably improve outcomes include query suggestion, faceted navigation, result clustering, and explicit feedback controls; conversely, opaque ranking and filter bloat increase abandonment [ESTABLISHED]. "Search as learning" framing (Marchionini) emphasizes that the deliverable is a mental model, not a document list — a perspective that anticipates conversational and generative search (Chapter 80; AIIS-16-080) [HYPOTHESIS→EMERGING].

## 6. Specialized Retrieval Domains

Each specialization stresses different parts of the canonical model:

- **Enterprise search** must unify heterogeneous sources (SharePoint, email, tickets, databases) behind access control; federated retrieval with permission-aware ranking is the central challenge [ESTABLISHED].
- **Academic/scholarly search** emphasizes citation networks, metadata quality, and known-item retrieval of papers; systems like Google Scholar and Semantic Scholar add citation-based ranking and paper recommendations [ESTABLISHED].
- **Legal retrieval** requires high recall (missing a controlling precedent is costly), exact entity/date citation matching, and jurisdiction filtering; TREC Legal tracks benchmarked this [ESTABLISHED].
- **Medical/clinical retrieval** demands precision and evidence quality; queries are often formulated by clinicians and patients with very different vocabularies; UMLS-style concept normalization is standard practice [ESTABLISHED].
- **Patent search** combines keyword and classification (IPC/CPC) search; prior-art retrieval favors exhaustive recall and structured field search [ESTABLISHED].
- **Code search** retrieves over token- and AST-level representations; semantic code embeddings and hybrid lexical/semantic approaches are active research areas [EMERGING].
- **Multimedia retrieval** extends the model to images, video, and audio via content-based features, multimodal embeddings, and metadata fusion [ESTABLISHED].
- **Geospatial/temporal retrieval** adds spatiotemporal filters and event detection; temporal IR ("what happened in 1997") remains underexplored [EMERGING].
- **Cross-language IR (CLIR)** translates queries or documents; early approaches used machine translation, modern ones use multilingual embeddings [ESTABLISHED].

### 6.1 Common Failure Modes Across Domains

Vocabulary mismatch between query and document remains the dominant failure mode of lexical retrieval; semantic mismatch persists even in dense retrieval when intent is compositional or context-dependent [ESTABLISHED]. Corpus shift — queries that differ systematically from training data — degrades learned systems silently, and relevance labels in specialized domains are expensive to obtain [ESTABLISHED].

## 7. Query Processing, Field Weighting, and Result Diversification

The matching stage of the pipeline is where theoretical models meet engineering pragmatics. Production systems layer many adjustments on top of the base scoring model [ESTABLISHED].

### 7.1 Query Processing

Before matching, queries undergo: tokenization and normalization consistent with the index; language detection and stemming/lemmatization; stopword removal (sometimes selective, since stopwords can carry meaning in phrases); spelling correction (edit-distance or noisy-channel models over the vocabulary); query segmentation for unsegmented scripts (Chinese, Japanese, Thai); entity recognition to boost navigational intent; and operator parsing (quotes for phrases, minus for exclusion, site: filters) [ESTABLISHED]. Each step can introduce errors that cascade: an over-aggressive stemmer merges distinct terms; a bad spelling correction changes intent; an over-eager expansion floods results with noise [ESTABLISHED].

### 7.2 Field Weighting and Document Zones

Real documents have structure: title, headings, body, metadata, anchors. Indexes store fields separately; scoring applies per-field boosts (a title match outweighs a body match) and zone weighting (matches near the document start or in headings count more) [ESTABLISHED]. The vector-space model generalizes to weighted fields by concatenating field vectors with weights; BM25 implementations (Lucene) compute per-field scores and combine them linearly [ESTABLISHED]. Choosing field weights is part science (training on relevance data) and part art (editorial judgment) [ESTABLISHED].

### 7.3 Proximity, Phrases, and Structure

Positional indexes enable phrase queries ("information retrieval") and proximity operators (NEAR/5). Proximity-aware scoring — rewarding documents where query terms co-occur closely — improves precision for multi-term queries; Markov random field models and field-weighted extensions of BM25 formalize this [ESTABLISHED]. Structural constraints (section filters, date ranges, file-type filters) are implemented as metadata predicates rather than ranking signals [ESTABLISHED].

### 7.4 Result Diversification

A ranked list optimized purely for relevance can return near-duplicates — ten versions of the same page, or ten pages from one domain. Diversification techniques include maximal marginal relevance (MMR):

$$\text{MMR}(d) = \lambda \, \text{sim}(d, q) - (1-\lambda) \max_{d' \in S} \text{sim}(d, d')$$

which trades relevance against novelty relative to already-selected documents $S$ [ESTABLISHED]. Cluster-based, xQuAD (explicit intent coverage), and learned diversification approaches are used in web search; the goal is covering the user's possible intents rather than maximizing per-document relevance [ESTABLISHED].

### 7.5 Personalization and Context

User context — location, device, history, time — modifies ranking: "pizza" near noon on mobile implies delivery, not recipes [ESTABLISHED]. Personalization uses long-term profiles, session context, and collaborative signals; it raises privacy concerns and filter-bubble risks that are actively debated [CONTESTED]. Federated and enterprise search add access-control constraints: results must be filtered by permissions, ideally before ranking to avoid leaking existence of restricted documents [ESTABLISHED].

## 8. The Research Landscape and Emerging Directions

### 8.1 Core Research Communities and Venues

IR research is concentrated in SIGIR, CIKM, WSDM, ECIR, and TOIS; evaluation methodology is stewarded by TREC, CLEF, and NTCIR; the neural turn is tracked across these venues plus NeurIPS/ICLR/ACL for embedding and LLM-adjacent work [ESTABLISHED]. The field has always been evaluation-driven: progress is measured on shared benchmarks, which focuses effort but also creates benchmark-overfitting incentives [ESTABLISHED].

### 8.2 Historical Arc

The field's development can be summarized in phases [HISTORICAL]: the Cranfield era (1950s–60s) established controlled evaluation and the recall/precision trade-off; the SMART/vector-space era (1960s–80s) introduced term weighting and feedback; the probabilistic era (1970s–90s) reframed retrieval as estimation; the web era (1990s–2010s) brought scale, link analysis, and LTR; the neural era (2017–present) replaced lexical representations with learned embeddings; the generative era (2022–present) moves from ranked lists to synthesized answers (Chapter 80) [ESTABLISHED]. Each phase preserved prior machinery as substrate rather than replacement — BM25 persists inside neural pipelines [ESTABLISHED].

### 8.3 Emerging Directions

- **Agentic and conversational retrieval:** systems that iterate, reformulate, and verify rather than returning a single ranked list [EMERGING].
- **Multimodal retrieval:** unified search across text, images, audio, video, and structured data [EMERGING].
- **Personalized and contextual retrieval:** adapting ranking to individual users, tasks, and situations [EMERGING].
- **Verified and trustworthy retrieval:** provenance, citation, and fact-checking integrated into ranking [EMERGING].
- **Efficient neural retrieval:** smaller models, quantization, and distillation to reduce the cost of dense retrieval [EMERGING].
- **IR for AI systems:** retrieval as infrastructure for LLMs (RAG) and agents, creating feedback between the two fields [EMERGING].

### 8.4 Persistent Foundational Questions

Despite the technological churn, foundational questions remain open [ESTABLISHED]: How should relevance be defined for a specific user in a specific situation? Can evaluation capture user satisfaction rather than topical match? How should systems balance precision and recall when the cost of errors is asymmetric (legal, medical)? What is the right unit of retrieval — document, passage, entity, fact, or answer? These questions connect IR to information science's broader concerns with human information behavior (Chapter 66; AIIS-14-066) and to the design of human-centered systems (Division 19).

## 9. Collections, Corpora, and the IR Testbed

### 9.1 What IR Systems Retrieve From

IR collections span a vast range [ESTABLISHED]:

- **News collections:** TREC's original collections (AP, WSJ, FT) — homogeneous, well-edited text.
- **Web collections:** ClueWeb, Common Crawl, MS MARCO passages — heterogeneous, noisy, massive.
- **Enterprise collections:** email, tickets, wikis, documents — permissioned, domain-specific.
- **Scientific collections:** PubMed, arXiv, patents, clinical trials — structured metadata + full text.
- **Multimedia collections:** image/video/audio with metadata — requires multimodal retrieval.
- **Code collections:** repositories, documentation, Stack Overflow — semi-structured, domain-specific.

Each collection type stresses different retrieval assumptions: news favors recency; enterprise favors permissions; scientific favors metadata; code favors structure [ESTABLISHED].

### 9.2 The TREC Legacy

TREC (Text REtrieval Conference, 1992–present) established the evaluation methodology that still dominates IR research [HISTORICAL]. Its contributions: pooled relevance judgments, shared tasks with defined topics, annual tracks for specialized domains, and public test collections enabling reproducible comparison [ESTABLISHED]. TREC tracks have explored: ad hoc retrieval, routing, filtering, NLP, genomics, legal, clinical decision support, entity search, conversational assistance, and deep learning [ESTABLISHED]. The conference's rigor — controlled collections, blind assessment, published results — set the standard for empirical IR [ESTABLISHED].

### 9.3 IR as a Benchmark Discipline

IR's evaluation-driven culture influenced ML broadly: benchmarks, leaderboards, and shared tasks became standard practice [ESTABLISHED]. The neural IR community adopted this culture, creating benchmarks (MS MARCO, BEIR, MTEB) that enabled rapid progress but also created overfitting incentives [ESTABLISHED]. The tension between benchmark performance and real-world utility is a persistent theme across the field [ESTABLISHED].

## 10. Comparison with Adjacent Retrieval Paradigms

### 10.1 IR versus Database Querying

The boundary between IR and database querying is instructive [ESTABLISHED]. A SQL query asks "which records satisfy this predicate?" — exact, complete, correct-or-incorrect. An IR query asks "which documents might be relevant?" — approximate, ranked, graded. The relational model optimizes for precision and integrity; IR optimizes for recall and usefulness under uncertainty [ESTABLISHED]. Modern systems blur this: full-text search in databases, SQL over search indexes, and "retrieval" over structured data (entity lookup, faceted navigation) [ESTABLISHED].

### 10.2 IR versus Recommender Systems

Recommenders retrieve items for users but differ fundamentally: they optimize preference prediction (what will this user like?) rather than need satisfaction (what does this user need now?); they rely heavily on collaborative signals (what similar users chose); and they often lack explicit queries [ESTABLISHED]. The techniques overlap — embeddings, ranking, evaluation — but the objectives and evaluation differ [ESTABLISHED].

### 10.3 IR versus Knowledge Graph Lookup

Knowledge graphs (Chapter 48; AIIS-09-048) enable structured retrieval: entity lookup, relationship traversal, fact retrieval. They complement text IR: graphs provide precision and structure; text provides coverage and nuance [ESTABLISHED]. Hybrid systems combine both — graph-enhanced retrieval, entity-aware ranking, and knowledge-graph-augmented generation (Chapter 80) [EMERGING].

### 10.4 IR as Infrastructure for AI

Modern AI systems depend on IR infrastructure: RAG retrieves evidence for LLMs; agents use search tools; embeddings power semantic search [EMERGING]. IR is becoming infrastructure for AI, not just a standalone discipline — the retrieval pipeline of Chapter 76 is the first stage of most RAG systems (Chapter 80) [EMERGING].

## 11. Limitations and Open Problems

1. **Relevance gap:** system relevance approximates topical match; user and situational relevance remain poorly modeled [ESTABLISHED].
2. **Evaluation fidelity:** pooled judgments, assessor disagreement (TREC studies show substantial inter-assessor disagreement), and benchmark staleness limit conclusions [ESTABLISHED].
3. **Long-tail and zero-shot needs:** rare intents, new domains, and personalized needs defeat models trained on aggregate click data [ESTABLISHED].
4. **Multi-intent and exploratory queries:** single-score ranking assumes a dominant intent [CONTESTED as to how much this matters in practice].
5. **Freshness vs. stability:** web-scale indexes trade index freshness against ranking stability; recency-sensitive queries expose this tension [ESTABLISHED].
6. **Interpretability:** neural rankers offer little explanation for why a document was retrieved, complicating debugging, compliance, and trust [ESTABLISHED].
7. **Evaluation of generative retrieval:** as systems move from ranked lists to synthesized answers (Chapter 80), classical IR metrics lose direct applicability [EMERGING].

## 12. Conclusion and Synthesis

Information retrieval is the science of bridging the gap between human information needs and large document collections through representation, indexing, matching, and ranking. Its foundations — the user–need–query chain, relevance theory, the retrieval process model, and the model families from Boolean to dense retrieval — remain stable even as the machinery evolves [ESTABLISHED]. Specialized domains reveal that IR is less a single technology than a family of techniques adapted to corpus structure, query vocabulary, and consequence asymmetry. The field's deepest open problem is unchanged since Cranfield: relevance is fundamentally about the user, and the user is not in the index [ESTABLISHED]. Subsequent chapters develop the classical models (Chapter 77), neural and semantic retrieval (Chapter 78), engine architecture and evaluation (Chapter 79), and the conversational/generative frontier (Chapter 80).

## Cross-References

- Chapter 77 (Classical Information Retrieval Models; AIIS-16-077) — formal treatment of Boolean, vector-space, probabilistic, and language-model retrieval
- Chapter 78 (Neural and Semantic Information Retrieval; AIIS-16-078) — dense embeddings, ANN indexes, hybrid retrieval, reranking
- Chapter 79 (Search Engine Architecture and IR Evaluation; AIIS-16-079) — crawling, indexing infrastructure, ranking pipelines, metrics
- Chapter 80 (Conversational and Generative Search; AIIS-16-080) — QA, RAG, grounded generation
- Chapter 48 (Knowledge Graphs; AIIS-09-048) — structured retrieval over entity graphs as an alternative to text retrieval
- Chapter 61 (Data Foundations and Lifecycle; AIIS-13-061) — corpus provenance, data quality, and metadata that underpin retrieval collections
- Chapter 66 (Information Foundations; AIIS-14-066) — information-theoretic views of relevance and entropy

## References / Further Reading

- Baeza-Yates, R., & Ribeiro-Neto, B. (2011). *Modern Information Retrieval* (2nd ed.). Addison-Wesley.
- Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press.
- Salton, G., & McGill, M. J. (1983). *Introduction to Modern Information Retrieval*. McGraw-Hill.
- van Rijsbergen, C. J. (1979). *Information Retrieval* (2nd ed.). Butterworths.
- Robertson, S. E., & Zaragoza, H. (2009). The probabilistic relevance framework: BM25 and beyond. *Foundations and Trends in Information Retrieval*, 3(4), 333–389.
- Belkin, N. J. (1980). Anomalous states of knowledge as a basis for information retrieval. *Canadian Journal of Information Science*, 5, 133–143.
- Saracevic, T. (2007). Relevance: A review of the literature and a framework for thinking on the notion in information science. *Journal of the American Society for Information Science and Technology*, 58(13), 2076–2098.
- Broder, A. (2002). A taxonomy of web search. *SIGIR Forum*, 36(2), 3–10.
- Sanderson, M., & Croft, W. B. (2012). The history of information retrieval. *Foundations and Trends in Information Retrieval*, 4(3), 197–398.
- Hersh, W. (2009). *Information Retrieval for Health and Medicine: A Case-Based Approach*. Springer.
- TREC proceedings and task overviews (trec.nist.gov), 1992–present.
