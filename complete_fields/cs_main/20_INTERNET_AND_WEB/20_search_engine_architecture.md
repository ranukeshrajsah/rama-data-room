---
id: web-020
title: "Search Engine Architecture: Crawling, Indexing, and Ranking at Scale"
domain: internet_and_web
subdomain: search_infrastructure
abstract: "How search engines work: the crawling infrastructure, index construction (inverted index, sharding), ranking algorithms (PageRank, ML models), query processing, and the scale challenges of indexing the entire web."
keywords: [search engine, crawling, indexing, inverted index, PageRank, ranking, Google, Bing, query processing]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Brin & Page, 'The Anatomy of a Large-Scale Hypertextual Web Search Engine', 1998", "Google Search documentation", "Bing documentation", "Manning, Raghavan & Schütze, 'Introduction to Information Retrieval', 2008"]
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/20_search_engine_architecture.md
document_type: document
last_reviewed: 2026-11-25
---

# Search Engine Architecture

## 1. The search engine's job

Search engines answer queries against the entire web — billions of pages, milliseconds response time. This requires massive infrastructure: crawling the web, indexing content, ranking results, and serving queries at scale.

## 2. Crawling

### 2.1 The crawler

A crawler (spider, bot) fetches web pages systematically:

- **Seed URLs**: start with known pages.
- **Frontier queue**: priority queue of URLs to crawl — high-priority pages first.
- **Fetcher**: HTTP requests to fetch pages.
- **Parser**: extract links, content, metadata.
- **Deduplication**: avoid re-crawling same content.

Google's crawler is called **Googlebot**; Bing's is **Bingbot**. Crawler politeness (respecting robots.txt, rate limiting) is essential — aggressive crawling can overload servers.

### 2.2 Crawl scheduling

- **Priority**: important pages (high PageRank, fresh content) crawled more often.
- **Freshness**: news sites crawled frequently; static content less often.
- **Politeness**: respect robots.txt, crawl-delay headers.
- **Distributed crawling**: thousands of machines crawling in parallel.

### 2.3 robots.txt and sitemaps

- **robots.txt**: tells crawlers what they can/can't crawl — not a security mechanism (honor system).
- **Sitemaps**: XML files listing all pages — help crawlers discover content.

## 3. Indexing

### 3.1 The inverted index

The core data structure: maps terms → documents containing them.

```
"the" → [doc1, doc5, doc9, ...]
"search" → [doc1, doc3, doc7, ...]
"engine" → [doc3, doc7, doc12, ...]
```

Each posting list stores document IDs and positions — enables fast term lookup. The index is distributed across thousands of machines — sharded by term or document.

### 3.2 Index construction

- **Parsing**: extract text, links, metadata from HTML.
- **Tokenization**: split text into terms (words, phrases).
- **Stemming**: reduce words to root form ("running" → "run").
- **Stop word removal**: remove common words ("the", "a", "is").
- **Indexing**: build inverted index — massive distributed computation.

### 3.3 Index storage

- **Sharding**: index split across machines — by term range or document hash.
- **Replication**: multiple copies for redundancy and query parallelism.
- **Compression**: posting lists compressed — variable-byte encoding, bitmap compression.

## 4. Ranking

### 4.1 PageRank

The foundational algorithm (Brin & Page, 1998): pages are ranked by link popularity — pages linked by important pages are important.

PageRank is computed iteratively: PR(A) = (1-d)/N + d × Σ(PR(B)/L(B)) for all pages B linking to A, where d is damping factor (~0.85), N is total pages, L(B) is links from B.

PageRank is no longer the sole ranking signal — modern search uses hundreds of signals — but remains foundational.

### 4.2 Modern ranking signals

- **Content relevance**: term frequency, inverse document frequency, proximity.
- **Link signals**: PageRank-like authority, anchor text.
- **User signals**: click-through rate, dwell time, pogo-sticking.
- **Freshness**: recency for time-sensitive queries.
- **Location**: local results for location-aware queries.
- **ML models**: neural networks learning ranking from user behavior.

### 4.3 Query processing

- **Query understanding**: spell correction, synonym expansion, intent classification.
- **Retrieval**: find candidate documents from index — fast but approximate.
- **Ranking**: score candidates — machine learning models.
- **Result assembly**: format results, snippets, rich results.

## 5. Scale challenges

- **Crawl scale**: billions of pages, trillions of links — petabytes of data.
- **Index scale**: hundreds of billions of terms — distributed across thousands of machines.
- **Query scale**: billions of queries per day — milliseconds response time.
- **Freshness**: breaking news indexed in seconds — near-real-time updates.

Solutions: massive distributed systems, custom hardware (Google's TPUs for ML), data centers worldwide, sophisticated caching.

## 6. Alternative search engines

- **Bing**: Microsoft's engine — powers Yahoo, DuckDuckGo uses Bing's index.
- **DuckDuckGo**: privacy-focused, uses Bing's index.
- **Brave Search**: independent index — privacy-focused.
- **Mojeek**: independent crawler — small index.
- **Yandex**: Russian engine — strong in Russia/CIS.

Google dominates (~90% market share) but alternatives exist for privacy, independence, or regional focus.

## 7. SEO (Search Engine Optimization)

SEO is the practice of optimizing websites for search rankings:

- **Technical SEO**: crawlability, site speed, mobile-friendliness, structured data.
- **Content SEO**: quality content, keyword optimization, freshness.
- **Link building**: earning backlinks — authority signals.
- **Local SEO**: Google Business Profile, local citations.

SEO is a cat-and-mouse game — search engines update algorithms to reward quality and penalize manipulation.

## 8. The future of search

- **AI-powered search**: neural networks, transformers — semantic understanding.
- **Conversational search**: voice assistants, chatbots — natural language queries.
- **Zero-click search**: featured snippets, knowledge panels — answers without clicks.
- **Multimodal search**: images, video, voice — beyond text.

## 9. Summary

Search engines are massive distributed systems: crawlers fetch the web, indexers build inverted indexes, rankers score results using PageRank and ML models, and query processors serve billions of searches daily. The architecture is a triumph of distributed systems — petabytes of data, thousands of machines, millisecond response time. Understanding search engine architecture explains how the web's information is organized and retrieved — and why SEO is both art and science.

## 10. PageRank in detail

### 10.1 The model

PageRank models the web as a directed graph: pages are nodes, hyperlinks are edges. The random-surfer model says a user browses by either following a random link on the current page (probability d, the damping factor, typically 0.85) or teleporting to a random page (probability 1−d). PageRank is the stationary distribution of this Markov chain — the long-run fraction of time the surfer spends on each page.

The iterative update:

PR(A) = (1−d)/N + d × Σ_{B ∈ backlinks(A)} PR(B) / L(B)

where L(B) is the number of outgoing links on page B. Two design choices matter:

- **Link equity division**: page B distributes its rank equally among all its links — a link from a page with 10,000 links is worth ~1/10,000 of that page's rank. This is why "link farms" with massive outbound links are nearly worthless.
- **Teleportation**: the (1−d)/N term guarantees every page has nonzero rank and makes the system converge — without it, pages in link cycles could starve disconnected components.

### 10.2 Worked example

Three pages: A links to B; B links to A and C; C links to A. N=3, d=0.85. Initialize PR = (1/3, 1/3, 1/3).

Iteration 1:
- PR(A) = 0.05 + 0.85×(PR(B)/2 + PR(C)/1) = 0.05 + 0.85×(1/6 + 1/3) = 0.05 + 0.425 = 0.475
- PR(B) = 0.05 + 0.85×(PR(A)/1) = 0.05 + 0.283 = 0.333
- PR(C) = 0.05 + 0.85×(PR(B)/2) = 0.05 + 0.1417 = 0.192

Converged values (after ~20 iterations): approximately PR(A)≈0.476, PR(B)≈0.312, PR(C)≈0.212. Page A wins because both B and C point to it — corroborated authority beats raw link count.

### 10.3 Variants and descendants

- **Topic-sensitive PageRank**: teleport to pages in a topic rather than uniformly — the ancestor of topic-sensitive ranking.
- **TrustRank**: seed "good" pages, propagate trust — used historically to fight link spam.
- **HITS** (Kleinberg): hub and authority scores — pages that link to authorities (hubs) vs pages linked by hubs.
- **SALSA**: random walks alternating between documents and terms — bridges PageRank and tf-idf ideas.

Modern engines almost certainly use learned link-graph features rather than raw PageRank, but the *structure* — importance propagates along edges — persists inside the ML ranking models.

## 11. The inverted index in depth

### 11.1 Basic structure

For each term t: posting list = [(docID, positions, tf, …)]. Positions enable **phrase queries** ("New York" requires adjacent positions); term frequency feeds ranking.

### 11.2 TF-IDF and BM25

Raw term frequency is misleading — common words appear everywhere. **TF-IDF** weights a term by how often it appears in the doc (tf) times how rare it is across the corpus (idf = log(N/df)). **BM25** is the modern standard: a probabilistic model with term-frequency saturation (tf has diminishing returns — the 100th occurrence isn't 100× the 1st) and document-length normalization (long docs don't win just by containing more terms). BM25 and its learned descendants are the baseline every neural ranker is compared against.

### 11.3 Index compression

Posting lists dominate index size — trillions of entries. Standard techniques:

- **Delta + variable-byte encoding**: store docID gaps (usually small) as variable-length integers.
- **Bitmaps / Roaring bitmaps**: for high-df terms, a bitmap over docID space with run-length compression beats lists.
- **Impact-ordered indexes**: sort postings by score contribution so top-ranked docs are found first — enables early termination (WAND/MaxScore algorithms skip postings that can't beat the current k-th result).

The last point matters for latency: a query doesn't need to score all 10 million docs containing "the" — block-max indexes bound the best possible score per block and prune aggressively.

### 11.4 Index sharding strategies

- **Document-partitioned**: each machine holds all terms for a subset of docs. Query fans out to all shards, results merge. Simple; every query touches every shard.
- **Term-partitioned**: each machine owns a range of terms. Query routes only to shards holding its terms. Less fan-out, but skewed terms ("the") concentrate load — mitigated by replicating hot terms.
- Real systems use hybrid schemes plus replication for query parallelism.

## 12. The query processing pipeline

A query like `best budget laptops 2026` flows through:

1. **Query analysis**: tokenize, spell-correct ("lap tops"→"laptops"), expand synonyms, classify intent (navigational/informational/transactional), detect freshness needs.
2. **Retrieval**: candidate generation — typically a two-stage funnel. First stage uses cheap signals (BM25 over a subset of the index, or learned sparse retrieval like SPLADE) to pull ~hundreds of candidates in milliseconds. Second stage applies expensive ranking.
2b. **Candidate sources beyond the text index**: entity index (knowledge graph), image/video indexes, fresh-news index, local/business listings.
3. **Ranking**: hundreds of features feed learned models — gradient-boosted trees and neural rankers score candidates on relevance, authority, freshness, personalization, predicted engagement.
4. **Post-processing**: deduplicate near-identical pages, apply safe-search and policy filters, assemble SERP features (featured snippet, knowledge panel, related searches, local pack).
5. **Logging**: impressions, clicks, dwell feed back into ranking training data — the system learns from its own outputs.

Latency budget is brutal: end-to-end ~200–300ms including retrieval and ranking, at thousands of queries per second per data center.

## 13. Freshness and near-real-time indexing

News queries demand minutes-level freshness — recrawling the whole web daily can't deliver it. Solutions:

- **Change detection**: cheap signals (HTTP ETag/Last-Modified, content hash of fetched pages) decide whether a page changed enough to reindex.
- **Priority recrawl**: breaking-news domains, trending queries' result pages, and pages with high churn get recrawled on minutes-scale schedules.
- **Real-time indexing pipelines**: stream parsed documents into the index rather than batch rebuilds — the index must support incremental updates, deletions, and segment merges like a log-structured store.
- **Query-time freshness signals**: even without reindexing, engines blend "date of crawl" and "date in content" features so fresher cached copies rank higher.

## 14. Crawling at scale — engineering details

- **Frontier management**: the URL frontier is a distributed priority queue, often sharded by domain to enforce politeness. Scheduling weighs: PageRank-like importance, predicted freshness, last-crawl age, and per-domain rate limits.
- **Politeness**: per-host token buckets cap request rates; robots.txt is parsed and cached (with the nuance that robots.txt is advisory — honored voluntarily, and disallowed pages can still be indexed URL-only via links).
- **Rendering**: modern crawlers execute JavaScript (headless Chromium) because much of the web is client-rendered — this multiplies fetch cost, so rendering is reserved for pages where static HTML lacks content.
- **Duplicate detection**: simhash/MinHash fingerprints catch near-duplicate pages across the web; canonicalization (rel=canonical, redirect chains) picks the preferred URL.
- **Distributed architecture**: crawlers run in many data centers; DNS-based IP rotation isn't for evasion here — it's for distributing load and respecting that different vantage points see different content (geo-targeting).

## 15. From ranking to answers: the SERP layer

Modern search doesn't just rank links — it *answers*. The SERP pipeline includes:

- **Featured snippets**: extractive answers pulled from top pages — requires passage-level retrieval and answer-worthiness classification.
- **Knowledge panels/graph**: entity-centric results from structured knowledge bases (the descendant of Freebase, now largely learned from the web itself).
- **AI Overviews / generative answers**: LLM-generated summaries grounded in retrieved sources — the newest stage, with citation requirements to keep it anchored.
- **Verticals**: images, videos, news, shopping, maps each have dedicated indexes and ranking models behind one query interface.

This is why "SEO" has become "search experience optimization" — the goal isn't just position 1 on a blue link but eligibility for the answer surfaces above it.

## 16. Anti-abuse and index quality

The open web invites manipulation, so engines run continuous adversarial processes:

- **Spam classifiers**: detect link schemes, auto-generated content, cloaking (showing different content to crawler vs user), and scaled-content abuse.
- **Manual actions**: human reviewers penalize egregious cases.
- **Core updates**: periodic broad re-ranking changes that demote whole classes of low-value content — communicated at a high level but never with exact rules.
- **Index bloat control**: pages with no search value are kept out of or pruned from the index entirely — crawling everything doesn't mean indexing everything.

## 17. Exercises

1. **PageRank by hand**: Compute two iterations of PageRank for a 4-page graph of your design; verify convergence behavior.
2. **Inverted index**: Build a toy inverted index (term → postings with positions) for a paragraph, then answer a phrase query and a boolean AND query by hand.
3. **BM25 intuition**: Explain why a 10,000-word document containing "apple" twice should score lower than a 200-word document containing it twice — which BM25 component produces this?
4. **Pipeline design**: Sketch the stages and rough latency budget for a search engine serving 10k QPS with a 50B-document index.
5. **Freshness trade-off**: Argue for and against indexing every page in real time — what breaks?

## 18. Further reading

- Brin & Page, *The Anatomy of a Large-Scale Hypertextual Web Search Engine* (1998) — the foundational paper.
- Manning, Raghavan & Schütze, *Introduction to Information Retrieval* — the standard textbook.
- *Information Retrieval* (Manning et al., 2008) — deeper treatment of BM25, indexing, evaluation.
- Google Search Central documentation for the operator-facing view.
- Papers on learned sparse retrieval (SPLADE) and neural ranking for the modern ML layer.

## 19. Evaluating search quality

### 19.1 Offline metrics

- **Precision@k / Recall@k**: of the top-k results, what fraction are relevant / of all relevant docs, what fraction appear in top-k. Recall needs a known relevant set — expensive to build at web scale.
- **MAP / NDCG**: rank-aware metrics. NDCG discounts relevance by position via a logarithmic gain — a relevant doc at rank 1 counts more than at rank 10, matching user behavior (most clicks are on the first few results). NDCG is the workhorse metric for ranking experiments.
- **MRR**: mean reciprocal rank — for navigational queries where only the first correct answer matters.

### 19.2 Online metrics (A/B testing)

Offline metrics correlate imperfectly with user satisfaction. Online experiments measure: **CTR** (did users click?), **long-click / dwell time** (did they stay?), **pogo-sticking** (quick return to SERP = bad result), **session success** (did the search lead to a completed task?). Modern engines optimize long-term engagement metrics, not just immediate clicks — a clickbait result that gets an instant bounce ranks worse than a slightly-less-clicked result that satisfies.

### 19.3 Interleaving

For comparing two rankers, **interleaving** mixes their result lists and measures which engine's items users prefer — more statistically sensitive than A/B testing for ranking changes because every user sees both systems' outputs.

## 20. Beyond web pages: vertical and specialized search

- **Image search**: computer-vision embeddings map images and text queries into a shared space; results ranked by embedding similarity plus text metadata. Reverse image search matches by visual fingerprint.
- **Video search**: speech transcripts (ASR), OCR of frames, scene embeddings, and metadata feed a multimodal index — queries can match spoken content, not just titles.
- **News search**: near-real-time indexing plus authority/freshness weighting; "Top stories" clustering groups duplicate coverage of the same event.
- **Local search**: business index + geo-spatial index (quadtrees/geohashes); ranking blends relevance, distance, prominence, and review quality. Google Business Profile data dominates this vertical.
- **Scholarly search** (Google Scholar, Semantic Scholar): citation-graph-aware ranking — papers cited by important papers rank higher, echoing PageRank in academia.
- **Code search** (GitHub, grep.app): token/AST-aware indexing over repositories — ranking by stars, recency, and match quality.

Each vertical reuses the crawl→index→rank skeleton but swaps the content extraction, index type, and ranking signals.

## 21. Autocomplete and query suggestion

Before a query is even submitted, engines predict it: **autocomplete/suggest** shows completions as you type. This is itself a ranking problem — a language model over query logs predicts the most likely completions, personalized by location, history, and trending topics. Suggestion quality measurably affects search success: good suggestions rescue typos, teach vocabulary, and shorten query formulation. The same infrastructure powers "related searches" and "people also ask" — all are retrieval-over-queries rather than retrieval-over-documents.

## 22. The economics of crawling the web

Scale has real costs that shape architecture:

- **Bandwidth**: fetching the entire web repeatedly consumes enormous egress; change-detection and conditional requests (ETag/If-Modified-Since) cut fetch volume dramatically.
- **Storage**: the raw crawl alone is petabyte-scale; the compressed index is smaller but still vast — hence heavy compression and tiered storage (hot index on SSD, cold postings on disk).
- **Compute**: ranking ML models run on accelerators at query time — cost per query must stay fractions of a cent at billions of queries/day.
- **Energy**: data centers are among the largest electricity consumers; efficiency (better caching = fewer recomputations) is both an engineering and business concern.

These economics explain why small players can't replicate Google: the barrier isn't the algorithm (published) but the infrastructure to run it at web scale.
