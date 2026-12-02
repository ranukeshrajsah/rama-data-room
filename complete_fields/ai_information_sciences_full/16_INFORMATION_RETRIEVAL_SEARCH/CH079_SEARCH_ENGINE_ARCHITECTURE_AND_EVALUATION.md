---
domain_id: AIIS-16-079
title: "Search Engine Architecture and Information Retrieval Evaluation"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div16-18
keywords: [web crawling, inverted index, search engine architecture, ranking pipeline, PageRank, learning to rank, precision, recall, MAP, MRR, NDCG, TREC, evaluation methodology]
evidence_labels: [ESTABLISHED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/16_INFORMATION_RETRIEVAL_SEARCH/CH079_SEARCH_ENGINE_ARCHITECTURE_AND_EVALUATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Search Engine Architecture and Information Retrieval Evaluation

## Abstract

This chapter examines the engineering systems that implement information retrieval at web and enterprise scale, and the evaluation methodology that measures whether they work. On the system side: crawling and the web graph, document processing and near-duplicate detection, index structures (inverted indexes, positional indexes, columnar storage, vector indexes), the query-time pipeline from parsing through first-pass retrieval, feature-based ranking, and result presentation. On the evaluation side: the Cranfield tradition and TREC pooling methodology, human relevance judgments, and the metric suite — precision, recall, F-measure, mean average precision, mean reciprocal rank, normalized discounted cumulative gain, and rank-biased precision — with their assumptions, blind spots, and the emerging challenge of evaluating generative answers rather than ranked lists.

## Keywords

web crawler, inverted index, indexing pipeline, PageRank, link analysis, ranking pipeline, learning to rank, precision, recall, MAP, MRR, NDCG, TREC, relevance judgment, pooled evaluation

## 1. Search Engine System Architecture

A production search engine is a distributed dataflow system with three planes [ESTABLISHED]:

- **Acquisition plane:** crawlers fetch pages, respect robots.txt and crawl-delay policies, and feed a URL frontier scheduler that prioritizes by predicted value (PageRank-like authority, freshness, inlink count, site diversity).
- **Processing plane:** fetched documents are parsed (HTML→text), language-detected, tokenized, spell-checked, near-duplicate-detected, and converted into indexable records; a changedetection subsystem decides what to reindex.
- **Serving plane:** query routers dispatch to shard servers holding partitions of the index; ranking combines lexical, semantic, and feature-based scores; results are blended, personalized, and rendered with snippets.

Scale is the defining constraint: web-scale engines index hundreds of billions of pages and serve tens of thousands of queries per second, requiring index sharding, replication, caching, and aggressive compression [ESTABLISHED].

### 1.1 Crawling and the Web Graph

The web is a directed graph whose edges are hyperlinks. Crawling must solve frontier scheduling (which URL to fetch next), politeness (per-host rate limits), trap avoidance (infinite calendars, session IDs), and freshness (re-crawl frequency by predicted change rate) [ESTABLISHED]. The stored crawl forms a graph exploited by link-analysis algorithms: PageRank models a random surfer's stationary distribution, eigenvector centrality of the link matrix; HITS distinguishes hubs and authorities; TrustRank seeds trust from good domains to combat link spam; and modern engines use hundreds of link/spam/quality features rather than a single PageRank score [ESTABLISHED].

### 1.2 Document Processing

Processing converts raw pages into indexable text: boilerplate removal, main-content extraction, language identification, tokenization and normalization consistent with the index, near-duplicate detection via SimHash or MinHash shingling (documents differing in a few shingles are collapsed), and canonicalization (redirect resolution, parameter stripping) [ESTABLISHED]. Content quality classifiers downweight doorway pages, scraped content, and SEO spam [ESTABLISHED].

### 1.3 Index Structures

- **Inverted index:** term → posting lists of doc IDs with frequencies, positions, and payloads (fields, timestamps). Compression (PForDelta, frame-of-reference, bitpacking) and tiered storage (hot vs. cold postings) are standard [ESTABLISHED].
- **Positional/proximity indexes** support phrase and NEAR queries [ESTABLISHED].
- **Columnar/field indexes** store per-field text and metadata for filtered and field-weighted ranking [ESTABLISHED].
- **Vector indexes** (HNSW, IVF-PQ) store dense embeddings for semantic first-stage retrieval (Chapter 78; AIIS-16-078) [ESTABLISHED].
- **Link and feature stores** hold precomputed quality, freshness, and popularity signals consumed at ranking time [ESTABLISHED].

### 1.4 Query-Time Pipeline

The serving path typically follows a cascade [ESTABLISHED]:

1. **Query understanding:** tokenization, spell correction, segmentation (for CJK), entity recognition, intent classification, and query rewriting/expansion.
2. **Candidate generation:** posting-list intersection/union over shards yields top-$k$ lexical candidates (BM25-class scoring); in parallel, ANN search over vector shards yields semantic candidates; results are fused (RRF or learned fusion).
3. **Feature scoring:** hundreds to thousands of features — BM25 field scores, freshness, click-through models, authority, diversity penalties, personalization — are computed per candidate.
4. **Learning-to-rank / neural rerank:** a ranker (historically LambdaMART over features; increasingly cross-encoder or LTR hybrids) orders candidates.
5. **Presentation:** deduplication, snippet generation, sitelinks, carousel/rich results, and result diversification (MMR-style maximal marginal relevance, freshness blending).

Latency budgets are severe: end-to-end p99 must stay in the tens-to-hundreds of milliseconds, which is why the cascade separates cheap recall stages from expensive precision stages [ESTABLISHED].

## 2. Relevance and Evaluation Foundations

### 2.1 Relevance Judgments

Evaluation requires ground truth: for each query, a set of documents judged relevant or not (TREC uses graded 0–3 judgments for some tracks). Judgments are produced by trained assessors under detailed guidelines; inter-assessor agreement is imperfect — TREC studies report substantial disagreement, which bounds achievable metric agreement [ESTABLISHED].

### 2.2 Pooling

Judging every document for every query is infeasible at web scale. **Pooling** (the TREC method) collects the top results from multiple diverse systems plus sampled documents, and judges only the pool; unjudged documents are treated as nonrelevant, introducing bias toward participating systems [ESTABLISHED]. Pooling works because relevant documents not retrieved by any pooled system are rare for head queries but can be common for rare intents [ESTABLISHED].

### 2.3 Cranfield Legacy

The Cranfield experiments (Cleverdon, 1960s) established controlled collections with known relevant sets — the methodological ancestor of TREC — and revealed early that recall-oriented systems (thesauri, classification) could outperform precision-oriented Boolean systems depending on the metric [HISTORICAL].

## 3. Evaluation Metrics

Let a ranked list for query $q$ have relevant document set $R_q$ (size $|R_q|$), and let $	ext{rel}(d) \in \{0,1\}$ or graded relevance $g(d) \in \{0,\dots,3\}$.

### 3.1 Set-Based Metrics

- **Precision@k:** $P@k = \frac{1}{k}\sum_{i=1}^{k} \text{rel}(d_i)$ — fraction of top-$k$ relevant.
- **Recall@k:** $R@k = \frac{|\{d_1..d_k\} \cap R_q|}{|R_q|}$ — fraction of all relevant retrieved in top-$k$.
- **F-measure:** $F_\beta = \frac{(1+\beta^2)PR}{\beta^2 P + R}$; $\beta=1$ harmonic mean.

Precision and recall trade off through the rank cutoff; neither alone captures ranking quality within the top positions [ESTABLISHED].

### 3.2 Rank-Sensitive Metrics

- **Average Precision (AP):** $AP = \frac{1}{|R_q|}\sum_{k} P@k \cdot \text{rel}(d_k)$ where the sum runs over ranks $k$ where $d_k$ is relevant. **MAP** is the mean over queries. AP rewards relevant documents appearing early and penalizes irrelevant ones interleaved [ESTABLISHED].
- **Mean Reciprocal Rank (MRR):** $MRR = \frac{1}{|Q|}\sum_q \frac{1}{\text{rank}_q}$ where $\text{rank}_q$ is the rank of the first relevant document; appropriate for known-item and navigational search [ESTABLISHED].
- **Normalized Discounted Cumulative Gain (NDCG):** for graded relevance $g_i$ at rank $i$:
  $$\text{DCG}@k = \sum_{i=1}^{k} \frac{2^{g_i} - 1}{\log_2(i+1)}, \qquad \text{NDCG}@k = \frac{\text{DCG}@k}{\text{IDCG}@k}$$
  where IDCG is the ideal ordering's DCG. NDCG handles graded relevance and position discounting; $\log_2$ discount approximates observed examination probability [ESTABLISHED].
- **Rank-Biased Precision (RBP):** $RBP_p = (1-p)\sum_{i=1}^{\infty} p^{i-1} \text{rel}(d_i)$ models a user who examines results with continuation probability $p$; has a residual that estimates the unexamined tail [ESTABLISHED].
- **Expected reciprocal rank and cascade metrics** extend this logic to multi-stage systems [EMERGING].

### 3.3 Metric Selection and Pitfalls

Metric choice encodes assumptions: MRR suits navigational/known-item tasks; MAP suits exhaustive ad hoc retrieval; NDCG suits graded web relevance; RBP suits user-behavior modeling [ESTABLISHED]. Pitfalls [ESTABLISHED]: pooling bias, binary judgments discarding graded distinctions, metric saturation on easy benchmarks, sensitivity to query difficulty (report per-query-type breakdowns), and the gap between offline metrics and online outcomes (clicks, satisfaction, task completion).

## 4. Offline versus Online Evaluation

Offline evaluation on frozen collections is reproducible but suffers distribution shift and cannot measure presentation effects; **online evaluation** uses live traffic: A/B tests, interleaving (team draft merges two systems' results and infers preference from clicks — statistically efficient), and counterfactual evaluation from logged data (doubly robust estimators) [ESTABLISHED]. The standard practice is offline screening followed by online validation; results can diverge sharply when ranking changes alter user behavior (Goodhart effects) [ESTABLISHED].

### 4.1 User-Centered Evaluation

Beyond relevance labels, IR is evaluated through user studies measuring task success, time-on-task, satisfaction, trust, and learning outcomes; established instruments include TREC-style assessor protocols and HCI methods from Chapter 19 (AIIS-19-*; cross-reference by division) [ESTABLISHED].

## 5. Specialized Evaluation Tracks

TREC has instantiated domain-specific methodology: Robust track (hard queries), Web track (ad hoc web), Clinical Decision Support, Entity track, Conversational Assistance (CAsT), Deep Learning (passage and document ranking) tracks [ESTABLISHED]. CLEF and NTCIR provide multilingual and Asian-language counterparts. BEIR aggregates heterogeneous zero-shot benchmarks for neural retrievers [ESTABLISHED]. NIST TREC remains the methodological anchor: controlled collections, shared tasks, and pooled judgments have driven IR research for three decades [HISTORICAL].

### 5.1 Evaluating Generative Retrieval

When systems return synthesized answers rather than lists (Chapter 80; AIIS-16-080), metrics must capture correctness, completeness, citation accuracy, and faithfulness — dimensions absent from classical metrics [EMERGING]. Emerging approaches include answer-equivalence grading (LLM-as-judge with rubric checks), citation precision/recall, and groundedness scoring; reliability of LLM judges remains contested [CONTESTED].

## 6. Index Engineering and Serving Infrastructure

The index is the engine's core asset; its engineering determines cost, latency, and freshness [ESTABLISHED].

### 7.1 Index Construction at Scale

Building a web-scale index is a batch pipeline: documents are parsed into postings, sorted, compressed, and written to immutable segment files; segments are periodically merged (compaction) to bound query-time segment count [ESTABLISHED]. Real-time search requires near-real-time indexing: a transaction log buffers recent documents, and in-memory segments serve fresh content while background merges consolidate [ESTABLISHED]. Index shards are replicated across nodes; shard assignment balances size and query load [ESTABLISHED].

### 7.2 Compression and Storage

Postings compression is essential: doc IDs delta-encoded and bit-packed; frequencies variable-byte or frame-of-reference encoded; positions often omitted for common terms or stored separately [ESTABLISHED]. A web-scale index compresses postings ~10× versus naive storage, making in-memory or NVMe-resident serving feasible [ESTABLISHED]. Columnar storage for doc-values (stored fields, norms, payloads) enables fast field retrieval and scoring [ESTABLISHED].

### 7.3 Query Serving

The serving tier is typically a fleet of shard servers behind routers; each shard independently retrieves top-$k$, and routers merge [ESTABLISHED]. Techniques: caching frequent queries and result pages; early termination (maxscore/WAND) skipping low-scoring postings; block-max indexes storing per-block score upper bounds; approximate query evaluation for tail latency [ESTABLISHED]. p99 latency targets (tens of ms) force trade-offs between exactness and speed [ESTABLISHED].

### 7.4 Freshness vs. Consistency

Crawled content is stale by definition; engines balance crawl frequency (cost, politeness) against freshness needs [ESTABLISHED]. News and trending queries demand minute-level freshness; evergreen content tolerates days [ESTABLISHED]. Index update propagation introduces temporary inconsistency between shards — acceptable for search but problematic for applications needing read-your-writes guarantees [ESTABLISHED].

## 7. Ranking Features and Signals

Modern rankers combine hundreds of features [ESTABLISHED]:

- **Text relevance:** BM25 field scores, phrase matches, proximity, document length.
- **Authority/quality:** PageRank-like link scores, domain quality, spam classifiers, manual ratings.
- **Freshness:** publication/update timestamps, decay functions for news.
- **User signals:** click-through rates, dwell time, pogo-sticking, session context, personalization.
- **Structure:** site diversity, host clustering, sitelink detection.
- **Business:** ads alignment, regional preferences, safe-search filters.

Feature-based LTR (LambdaMART) learns optimal weights from click and judgment data; neural rankers increasingly replace or augment feature engineering [ESTABLISHED]. The tension between relevance and monetization is managed through separate ranking objectives and guardrails [ESTABLISHED].

## 8. Search Engine Economics and Quality

Web search monetizes via advertising aligned to query intent; ranking therefore optimizes a blend of relevance and economic value that is only partially observable [ESTABLISHED]. Quality systems include spam classifiers, manual rater guidelines (Search Quality Evaluator guidelines), and penalty systems; adversarial actors continuously probe rankers (SEO manipulation, negative SEO, content farms) [ESTABLISHED]. Freshness, diversity, and authority features balance the relevance objective against manipulation resistance [ESTABLISHED].

## 9. Crawling, Freshness, and Evaluation Methodology in Depth

### 9.1 Crawl Frontier Scheduling

The crawler's core decision is which URL to fetch next — the frontier scheduling problem [ESTABLISHED]. Priorities include: predicted PageRank/authority, estimated change frequency (news sites crawled more often), site diversity (avoid over-crawling one domain), politeness constraints (per-host rate limits), and recrawl of known URLs vs. discovery of new ones [ESTABLISHED]. Machine-learned schedulers predict which pages will change or be linked, optimizing crawl budget allocation [EMERGING]. The web contains hundreds of billions of pages; crawl budgets are finite, so selection is an economic optimization [ESTABLISHED].

### 9.2 Change Detection and Freshness

Detecting that a page changed without re-downloading everything uses: HTTP conditional requests (ETag/Last-Modified), content hashes (SimHash for near-duplicates), DOM diffing, and change-frequency models [ESTABLISHED]. Freshness requirements vary: news and social media demand minute-level updates; reference content tolerates days; historical content rarely changes [ESTABLISHED]. The crawl-to-index latency pipeline (fetch → parse → index → serve) must be engineered for freshness targets [ESTABLISHED].

### 9.3 Spam, Manipulation, and Quality

Web spam is an adversarial game: content farms, link schemes, cloaking, keyword stuffing, and AI-generated content attempt to game rankers [ESTABLISHED]. Defenses: link analysis (TrustRank, spam detection algorithms), content quality classifiers, manual penalties, and continuous classifier retraining [ESTABLISHED]. The economic incentive for spam persists as long as rankings drive traffic and revenue [ESTABLISHED]. AI-generated content at scale poses new challenges for quality detection [EMERGING].

### 9.4 Evaluation Methodology Evolution

IR evaluation has evolved with the field [HISTORICAL]: Cranfield's controlled collections (1950s–60s); TREC's pooled judgments and shared tasks (1992–present); the shift from ad hoc news collections to web-scale and domain-specific tracks; the neural era's emphasis on zero-shot benchmarks (BEIR) and large-scale test collections (MS MARCO); and now the challenge of evaluating generative answers [ESTABLISHED]. Each methodology encodes assumptions about relevance, users, and systems; understanding these assumptions is essential for interpreting results [ESTABLISHED].

### 9.5 The Limits of Offline Evaluation

Offline evaluation on frozen collections cannot capture: presentation effects (snippets, layouts), user behavior changes (learning, fatigue), real-time freshness, personalization, or the session context of real searches [ESTABLISHED]. The gap between offline metrics and online outcomes is well-documented; systems optimized for offline metrics can underperform online [ESTABLISHED]. Online evaluation (A/B tests, interleaving) is necessary but expensive and ethically constrained [ESTABLISHED].

## 10. Presentation, User Experience, and the Search Session

### 10.1 Result Presentation

Ranking determines order; presentation determines usability [ESTABLISHED]. Key elements: snippets (query-focused excerpts showing why a result matched), title/URL display, rich results (sitelinks, carousels, knowledge panels), highlighting of query terms, and result type indicators (news, video, image) [ESTABLISHED]. Snippet generation is itself an IR problem — selecting the most relevant passage from a document, now often done by neural models [EMERGING].

### 10.2 The Search Session

Search is rarely a single query; it's a session of iterative refinement [ESTABLISHED]. Session patterns: initial broad query → results → reformulation (more specific, different terms) → possibly facet/filter → click → possibly new query [ESTABLISHED]. Systems support this through: query suggestions/autocomplete, related searches, "did you mean" corrections, faceted navigation, and session memory [ESTABLISHED]. Understanding session dynamics is essential for evaluating real-world search quality [ESTABLISHED].

### 10.3 User Satisfaction vs. Relevance

Users don't just want relevant documents; they want to accomplish tasks [ESTABLISHED]. Satisfaction depends on: finding what they need quickly, trusting results, understanding why results were returned, and recovering from failures [ESTABLISHED]. Metrics like task success, time-on-task, and satisfaction surveys complement relevance metrics [ESTABLISHED]. The gap between "relevant" (topical match) and "useful" (task completion) is a persistent challenge [ESTABLISHED].

### 10.4 Accessibility and Inclusion

Search interfaces must be accessible: screen reader compatibility, keyboard navigation, clear language, multilingual support, and low-bandwidth optimization [ESTABLISHED]. Inclusive design considers diverse users: different languages, literacy levels, disabilities, and cultural contexts [ESTABLISHED]. Search quality varies across languages and regions — English-centric systems disadvantage other languages [ESTABLISHED].

## 11. Enterprise and Vertical Search

Beyond web search, the same architectures serve specialized domains [ESTABLISHED]. Enterprise search unifies heterogeneous sources (SharePoint, email, wikis, databases, tickets) behind access control; federated retrieval queries multiple systems and merges results with permission-aware ranking [ESTABLISHED]. Vertical search (patents, legal, medical, e-commerce) applies the same pipeline with domain-specific indexes, ranking features, and evaluation tracks [ESTABLISHED]. The architecture is general; the domain determines the data, features, and evaluation criteria [ESTABLISHED].

## 12. A Worked Example: Capacity Planning a Web-Scale Index

Sections 6–9 described index engineering abstractly; this section sizes a concrete system: a general web index of 20 billion documents serving 2 billion queries/day, to make the latency, storage, and sharding math tangible [ESTABLISHED].

### 12.1 Index size and the storage budget

Assume ~3,000 postings per document on average (unique terms per page times positions), stored compressed at ~2 bytes/posting for doc IDs (delta+bit-packed) plus frequency and position data. Inverted index size:

$$20 \times 10^9 \text{ docs} \times 3{,}000 \text{ postings} \times \sim 2\text{–}4 \text{ bytes} \approx 120\text{–}240 \text{ TB}$$

Add doc-values (stored fields, norms, payloads, ~15–25% overhead) and the forward index needed for features like BM25 document-length normalization — total hot index lands near ~200–300 TB, replicated across shards and replicas. This is why §7.2 compression is not an optimization but a feasibility requirement: at 10 bytes/posting uncompressed the same index would exceed a petabyte [ESTABLISHED]. The practical consequence: postings for rare terms stay in memory or fast NVMe; the hot head of the term distribution (the ~10% of terms appearing in most docs) dominates query traffic and gets replicated on every shard [ESTABLISHED].

### 12.2 Latency budget decomposition

The p99 target is ~200 ms end-to-end (§7.3). Decompose it: network ~20 ms, routing/merge ~20 ms, leaves ~120 ms, ranking features ~30 ms, presentation ~10 ms. The leaf budget is the binding constraint: each query touches postings for ~3–4 query terms plus phrase/proximity checks; with WAND/MaxScore early termination (§7.3), the engine skips the majority of postings lists for common terms — a query containing "the" does not scan its tens of millions of postings [ESTABLISHED].

Shard count follows from throughput: 2B queries/day ≈ 23,000 QPS average, ~60,000 QPS peak. If each shard server sustains ~1,500–2,500 QPS for typical web queries, the fleet needs roughly 30–50 shards per replica set, with two to three replicas for availability — on the order of 100–150 serving nodes for the inverted index alone, plus separate fleets for doc-values, spell correction, and neural reranking (§9) [ESTABLISHED]. These numbers are illustrative but structurally correct: search infrastructure cost is dominated by serving replicas, which is why index compression and query pruning compound into real money [ESTABLISHED].

### 12.3 Freshness and the update pipeline

The index cannot be rebuilt daily at this scale; updates stream in: crawled documents are parsed, indexed into per-shard delta segments, and merged periodically (§9's segment lifecycle), with readers seeing a consistent view via a versioned shard manifest. Freshness is tiered: news verticals merge every few minutes; the general index tolerates hours; the tail of rarely-updated pages may go weeks. The §7.4 consistency trade-off appears concretely: during a merge, a document may be briefly absent or duplicated across segment versions — acceptable for web search, unacceptable for enterprise applications, which is why §11's vertical deployments often pin stronger consistency [ESTABLISHED].

### 12.4 Evaluation at this scale

Offline evaluation (§3) runs on sampled query logs with graded relevance judgments; online A/B tests (§4) measure the metrics that matter — zero-result rate, reformulation rate, dwell time, and satisfaction signals — because offline nDCG improvements of 0.5 points routinely fail to move online metrics when the change interacts with presentation or personalization [ESTABLISHED]. The capacity plan must also budget for evaluation infrastructure: query-log sampling, judgment pipelines, and shadow-index deployments for testing ranking changes without affecting production traffic — costs that are easy to omit from the serving-fleet calculation and expensive to retrofit [EMERGING].

### 12.5 The plan under stress: what breaks first

Capacity plans fail at predictable points, and naming them is part of the exercise. **Query-mix shift**: the 2B queries/day average conceals extreme concentration — head queries (navigational, "gmail login") are trivially cacheable, but a viral event or a breaking-news cycle can shift the mix toward expensive tail queries by an order of magnitude within hours; the fleet must be sized for the *expensive* mix, not the average, which is why autoscaling on latency percentiles rather than CPU utilization is the operational norm [ESTABLISHED]. **Index growth**: 20B documents is a snapshot; web indexes grow ~10–20%/year, and each growth increment compounds the storage, merge, and replication costs calculated above — the plan needs a growth model, not a point estimate [ESTABLISHED]. **The evaluation tail**: offline evaluation (§3) samples queries, but rare failure modes — zero-result queries on long-tail information needs, which are disproportionately the ones users most need answered — require dedicated evaluation tracks (§5) with their own sampling budgets [ESTABLISHED].

Finally, the example's numbers deserve the same skepticism Chapter 101 applies to benchmarks: they are order-of-magnitude planning figures, not measurements. Real capacity planning substitutes the operator's actual query logs, posting statistics, and hardware benchmarks into the same formulas — the point of the worked example is that the *structure* (compress postings, shard by term distribution, budget p99 latency, evaluate offline and online) is what scales, while the specific constants are organization-specific [ESTABLISHED]. A plan that copies these numbers without re-deriving them will be wrong in instructive ways [ESTABLISHED].

### 12.6 The capacity plan as an argument, not an answer

The deepest lesson of the exercise is that a capacity plan is a *negotiated argument* about trade-offs, not a computed optimum. Every number above embeds a choice: 200 ms p99 is a latency target someone chose against a cost target someone else chose; 2 replicas is an availability target balanced against a budget; the 400-day retention is a compliance decision dressed as a storage decision [ESTABLISHED]. The engineer's job is not to compute the "right" answer but to make the trade-offs explicit enough that stakeholders can argue about them intelligently — a plan that says "we need 120 shards" invites rubber-stamping; a plan that says "120 shards buys 99.9% availability at $X/month; 80 shards buys 99.5% at $0.6X, and here's what the 0.4% downtime costs in SLA credits" invites the decision it should [ESTABLISHED].

This is why §8's economics section and §4's offline-vs-online evaluation discussion converge in capacity planning: the system's cost and quality are jointly determined by the same knobs — index size vs. recall, replication vs. availability, freshness vs. merge cost — and the plan is where those trade-offs become budget lines. The worked example's final service is demystification: search infrastructure appears magical at web scale, but it is the same engineering arithmetic as any distributed system, executed at numbers large enough to require the compression, pruning, and sharding techniques of §§6–7 to keep the arithmetic tractable [ESTABLISHED].

### 12.7 Numbers worth memorizing

A few orders of magnitude anchor all future capacity reasoning: postings compress ~10× (§7.2); the head of the term distribution serves most queries while the tail defines index size (§6); WAND/MaxScore skips the majority of postings lists per query (§7.3); p99 latency budgets decompose into network + routing + leaf + ranking + presentation with the leaf dominant (§12.2); and serving cost scales with *replicas × index size*, which is why a 10% index-size reduction is worth more than a 10% hardware price cut [ESTABLISHED]. These heuristics transfer to enterprise and vertical search (§11) at smaller scale — the same arithmetic applies, the constants shrink, and the trade-offs (freshness vs. cost, recall vs. latency) remain structurally identical [ESTABLISHED].

### 12.8 The worked plan as a review artifact

In practice, this capacity plan lives as a living document reviewed quarterly: actual QPS and latency percentiles replace projections, index growth is tracked against the model, and cost-per-query is monitored as the metric that integrates every trade-off above — because a search system's health is ultimately economic (can it serve the required quality at sustainable cost?) as much as technical [ESTABLISHED]. The plan's real audience is not engineers but decision-makers: it translates "we need more shards" into "the index grew 15% and p99 latency is degrading on the news vertical — here's the cost of fixing it versus the revenue at risk," which is the language budgets are allocated in [ESTABLISHED].

## 13. Limitations and Open Problems

1. **Pooling bias and judgment cost** bound evaluation fidelity at scale [ESTABLISHED].
2. **Benchmark saturation:** top systems differ by fractions of a point on MS MARCO dev while real-world gaps persist [ESTABLISHED].
3. **Interactivity:** metrics assume a single ranked list; sessions, reformulation, and mixed media are under-measured [ESTABLISHED].
4. **Evaluation of generative answers** lacks standardized, trusted methodology [EMERGING].
5. **Fairness and representation** in ranking (demographic, source-diversity) is an active research area with contested metrics [CONTESTED].
6. **Causal inference:** most metrics are associational; counterfactual ranking evaluation remains open [EMERGING].

## 14. Conclusion and Synthesis

Search engines are large distributed systems implementing the retrieval models of Chapters 76–78, and evaluation is the discipline that keeps them honest. The metric suite — P/R, MAP, MRR, NDCG, RBP — encodes decades of assumptions about how users examine results; none fully captures satisfaction or task success. As retrieval shifts toward conversational and generative paradigms, evaluation methodology must evolve in parallel, a theme developed in Chapter 80 (AIIS-16-080).

## Cross-References

- Chapter 76 (IR Foundations and the Retrieval Process; AIIS-16-076) — relevance theory and the retrieval pipeline
- Chapter 77 (Classical IR Models; AIIS-16-077) — BM25 and probabilistic scoring used in ranking
- Chapter 78 (Neural and Semantic Information Retrieval; AIIS-16-078) — dense retrieval and ANN indexes engineered here
- Chapter 80 (Conversational and Generative Search; AIIS-16-080) — generative answer evaluation
- Chapter 66 (Information Foundations; AIIS-14-066) — information-theoretic framing of relevance
- Division 19 (HCI and Human-Centered AI) — user studies, satisfaction, and trust measurement

## References / Further Reading

- Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press — Chapters on evaluation and web search.
- Baeza-Yates, R., & Ribeiro-Neto, B. (2011). *Modern Information Retrieval*. Addison-Wesley — evaluation and web IR chapters.
- Voorhees, E. M., & Harman, D. K. (Eds.). *TREC: Experiment and Evaluation in Information Retrieval*. MIT Press, 2005.
- Järvelin, K., & Kekäläinen, J. (2002). Cumulated gain-based evaluation of IR techniques. *ACM TOIS*, 20(4), 422–446.
- Moffat, A., & Zobel, J. (2008). Rank-biased precision for measurement of retrieval effectiveness. *ACM TOIS*, 27(1).
- Craswell, N., et al. (2008). An experimental comparison of click position-bias models. *WSDM '08*.
- Chapelle, O., & Joachims, T. (2011). Unbiased learning-to-rank with biased feedback. *WSDM '11*.
- Brin, S., & Page, L. (1998). The anatomy of a large-scale hypertextual web search engine. *WWW '98*.
- Manku, G. S., Jain, A., & Das Sarma, A. (2007). Detecting near-duplicates for web crawling. *WWW '07*.
- Yue, Y., et al. (2010). Beyond position bias: Examining result attractiveness as a source of presentation bias in clickthrough data. *WWW '10*.
