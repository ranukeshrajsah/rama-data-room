---
id: rf-016
title: "Long-Term Memory for AI Systems"
domain: research_frontiers
subdomain: long_term_memory
abstract: "LLMs have fixed context windows; persistent, structured, updatable long-term memory remains unsolved. This dossier covers memory architectures (vector stores, knowledge graphs, episodic/semantic memory, memory-augmented networks, test-time training), retrieval quality vs. context limits, memory poisoning and privacy risks, and open problems including continual consolidation and memory governance."
keywords: [long-term memory, RAG, vector databases, knowledge graphs, episodic memory, memory poisoning, memory-augmented networks]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Lewis et al., 'Retrieval-Augmented Generation' (2020)", "Weston et al., 'Memory Networks' (2014)", "Sukhbaatar et al., 'End-to-End Memory Networks' (2015)", "Park et al., 'Generative Agents' (2023)", "Anthropic memory tool docs (2025)"]
evidence_class: experimentally_demonstrated
related: [rf-010, rf-015, rf-011]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/48_RESEARCH_FRONTIERS/rf-016_long_term_memory.md
document_type: document
last_reviewed: 2026-11-25
---

# Long-Term Memory for AI Systems

## Problem statement

LLMs have finite context windows and stateless weights. How do we give AI systems persistent, structured, updatable memory across sessions—personalization, accumulated knowledge, episodic recall—without catastrophic forgetting or context bloat?

## Formal formulation

- **Memory types**: episodic (events), semantic (facts), procedural (skills), working (in-context).
- **Memory operations**: write, store, retrieve, update, forget, consolidate.
- **Requirements**: relevance retrieval, temporal awareness, contradiction handling, provenance, privacy controls.

## History

- **1990s–2010s**: symbolic knowledge bases; case-based reasoning; early memory-augmented nets (NTM, 2014; DNC, 2016).
- **2020**: RAG (Lewis et al.)—retrieve documents at inference; becomes industry standard.
- **2022–2023**: vector DBs mature (Pinecone, Weaviate, pgvector); GraphRAG (2024) adds knowledge-graph structure.
- **2023**: Generative Agents (Park et al.)—memory stream + reflection + planning for believable agents.
- **2024–2025**: ChatGPT/Claude memory features (user facts, saved memories); MemGPT/Letta OS-style memory management; test-time training (TTT) layers; "memory" as product feature commoditizes.

## Current knowledge

### Architectures

- **RAG/vector stores**: embed memories, retrieve top-k by similarity; simple, effective; struggles with multi-hop, temporal reasoning, contradictions.
- **Knowledge graphs**: structured entity-relation memory; GraphRAG for corpus-level queries; better reasoning, higher construction cost.
- **Episodic memory streams**: timestamped entries + retrieval by relevance/recency/importance; reflection consolidates into higher-level memories (Generative Agents).
- **Parametric memory**: fine-tuning encodes knowledge in weights; permanent but catastrophic forgetting risk; knowledge editing (ROME, MEMIT) surgically updates facts.
- **Hybrid**: weights for stable knowledge + external stores for dynamic/personal facts.
- **Test-time training**: fast-weight updates at inference (TTT layers, Titans 2025) — learned at test time, blurring train/test boundary.

### Practical deployments

ChatGPT memory (saved memories + chat history search), Claude memory tool, Mem0/Zep/Memary startups, agent frameworks (LangMem). Personalization quality is measurably improved but still shallow vs. human memory.

## Limitations and open questions

- **Retrieval quality**: embedding similarity ≠ relevance; multi-constraint queries ("what did I tell you about X in March?") remain hard.
- **Contradiction/forgetting**: updating memories consistently; deciding what to forget.
- **Memory poisoning**: adversarial content written into memory persists and influences future behavior—security risk.
- **Privacy/governance**: who can read/write memories; right to erasure across embeddings and fine-tuned weights.
- **Consolidation**: sleep-like offline consolidation (replaying, summarizing, distilling) is an open research direction.
- **Scaling**: memory size vs. retrieval cost/accuracy trade-off.

## Evidence

Memory features demonstrably improve personalization benchmarks; RAG is proven at scale for knowledge retrieval. Long-term agent memory with human-like consolidation remains pre-commercial research.

## Confidence level

**High confidence external memory stores + RAG are the near-term standard; moderate confidence on learned/test-time memory architectures.** True persistent learning remains unsolved.

## Deep dive I: a formal taxonomy of memory

Cognitive science's memory taxonomy maps onto AI systems:

- **Episodic memory**: timestamped events — "what happened, when, in
  what context." In AI: conversation logs, interaction histories,
  event streams. Retrieval is by recency, relevance, and importance.
- **Semantic memory**: facts and concepts — "Paris is the capital of
  France." In AI: knowledge bases, vector stores of facts, parametric
  knowledge in weights. Retrieval is by similarity and association.
- **Procedural memory**: skills and routines — "how to do X." In AI:
  fine-tuned behaviors, tool-use policies, learned adapters. This is
  the least explored memory type for LLMs.
- **Working memory**: the context window — currently active
  information. Limited capacity, fast access, volatile.
- **Prospective memory**: intentions and future plans — "remember to
  do X." In AI: scheduled tasks, reminders, goal tracking. Emerging
  in agent systems.

The operations on memory — write, store, retrieve, update, forget,
consolidate — each present distinct challenges. Write must decide
*what* is worth remembering (salience detection); retrieve must
find relevant memories among millions; update must handle
contradictions ("user said X last week, Y today — which is true?");
forget must balance retention vs. privacy/storage; consolidate must
distill episodic details into semantic knowledge (sleep-like
processing).

## Deep dive II: RAG and vector stores in detail

Retrieval-Augmented Generation (Lewis et al. 2020) is the dominant
paradigm: embed the query, retrieve top-k similar documents from a
vector store, prepend them to the prompt, and generate. The pipeline:

```
function rag_query(query, corpus_index, k):
    q_emb = embed(query)
    docs = vector_search(q_emb, corpus_index, k)  # top-k by cosine sim
    context = concat(docs.text)
    return llm.generate(query, context=context)
```

Strengths: simple, effective, no training required, knowledge is
updatable (just update the index). Weaknesses:

- **Embedding similarity ≠ relevance**: semantic similarity misses
  multi-constraint queries ("what did I tell you about X in March?"
  requires temporal + entity + topic constraints).
- **No reasoning over memory**: RAG retrieves documents but doesn't
  reason *about* them — multi-hop questions ("what's the connection
  between A and B?") fail if the connection isn't explicit in one
  document.
- **Contradictions**: if the corpus contains conflicting facts, RAG
  may retrieve both and the model may pick arbitrarily.
- **Staleness**: the index reflects the corpus at index time;
  updates require re-indexing.

Vector databases (Pinecone, Weaviate, pgvector, Qdrant) handle the
infrastructure: approximate nearest neighbor search (HNSW, IVF),
metadata filtering, hybrid search (vector + keyword). The retrieval
quality depends on the embedding model — better embeddings (e.g.,
modern instruction-tuned embedders) improve relevance but don't
solve the reasoning problem.

## Deep dive III: knowledge graphs and GraphRAG

Knowledge graphs (KGs) represent memory as entities and relations:
`(User, prefers, Italian food)`, `(Project, deadline, 2025-12-01)`.
This enables structured queries ("all projects with deadline < X")
and multi-hop reasoning ("what projects is Alice working on that
depend on Bob's output?").

GraphRAG (Microsoft 2024) extends RAG by extracting entities and
relations from documents, building a graph, and using graph
algorithms (community detection, entity linking) to answer
corpus-level queries like "what are the main themes in this
document collection?" — questions that require synthesizing across
documents rather than retrieving a single passage.

Trade-offs: KGs offer better reasoning and structure but higher
construction cost (entity extraction, relation extraction,
disambiguation) and maintenance burden (keeping the graph updated).
Hybrid approaches — vector stores for fuzzy recall, KGs for
structured queries — are emerging as practical.

## Deep dive IV: episodic memory and agent architectures

Generative Agents (Park et al. 2023) introduced the memory stream
architecture: agents maintain a timestamped log of observations,
retrieve relevant memories by recency × relevance × importance,
and periodically "reflect" — synthesizing higher-level insights from
raw observations. This produces believable long-term behavior:
agents remember past interactions, form opinions, and plan future
actions based on accumulated experience.

Key mechanisms:

- **Memory stream**: append-only log of observations with
  timestamps, embeddings, and metadata.
- **Retrieval**: score = recency_decay × relevance × importance;
  importance is itself estimated by the LLM ("how memorable is
  this?").
- **Reflection**: periodically, the agent generates higher-level
  memories (insights, opinions) from the stream — a form of
  consolidation.
- **Planning**: the agent uses retrieved memories to plan future
  actions, creating a feedback loop between memory and behavior.

This architecture is the basis for many agent memory systems, but
scaling it to long horizons (months of interactions) remains
challenging — the memory stream grows unboundedly, and retrieval
degrades without consolidation.

## Deep dive V: parametric memory and knowledge editing

Fine-tuning encodes knowledge in weights — "parametric memory." This
is permanent (no retrieval needed) but has problems:

- **Catastrophic forgetting**: updating weights for new knowledge
  can degrade old knowledge (see rf-011).
- **Opacity**: you can't easily inspect or edit specific facts in
  weights.
- **Staleness**: once trained, knowledge is frozen until retraining.

Knowledge editing methods (ROME, MEMIT) surgically update specific
facts in weights without full retraining — locate the MLP layer
storing the fact, compute the update that changes the output, and
apply it. This works for individual facts but doesn't scale to
broad knowledge updates, and edits can conflict (editing fact A may
break fact B).

The emerging consensus: **hybrid memory** — weights for stable,
broad knowledge; external stores for dynamic, personal, or
frequently-updated facts. This is how production systems work:
the base model's parametric knowledge + RAG for current information
+ user-specific memory stores for personalization.

## Deep dive VI: test-time training and learned memory

Test-time training (TTT) and fast-weight methods blur the
train/test boundary: the model updates its own parameters at
inference time to adapt to new information. Approaches:

- **TTT layers**: a small portion of the model is trained at test
  time on the current input, enabling adaptation without full
  fine-tuning.
- **Titans / memory layers** (2025): neural memory modules that
  learn what to store and retrieve at test time — a learned
  alternative to explicit memory stores.
- **In-context learning as memory**: the context window itself is
  a form of working memory; longer contexts extend this but with
  diminishing returns and cost.

These methods are promising but immature — they raise questions
about stability (can test-time updates cause drift?), security
(can adversarial inputs poison the test-time memory?), and
evaluability (how do you test a system that changes itself?).

## Deep dive VII: memory poisoning and security

External memory stores introduce a new attack surface: adversarial
content written into memory persists and influences future behavior.

- **Memory poisoning**: an attacker injects false memories ("user
  prefers X", "the password is Y") that the system retrieves and
  acts on. This is particularly dangerous for personalized agents.
- **Retrieval manipulation**: adversarial documents optimized to
  rank highly for target queries — SEO for RAG systems.
- **Privacy leakage**: memories may contain sensitive information;
  retrieval could expose it to unauthorized queries or adversarial
  prompts.
- **Right to erasure**: deleting memories from vector stores is
  easy, but if the information was used in fine-tuning, it may be
  encoded in weights — "machine unlearning" is an open problem.

Mitigations: access control on memory writes, provenance tracking
(who/what wrote each memory), sanitization of retrieved content,
and cryptographic or differential-privacy techniques for sensitive
memories.

## Deep dive VIII: consolidation and forgetting

The hardest problem is deciding what to remember and what to forget.
Human memory consolidates during sleep: episodic details are
replayed, distilled into semantic knowledge, and weak memories are
pruned. AI analogues:

- **Offline consolidation**: periodically replay memories, generate
  summaries, and update semantic stores — a batch process that
  reduces episodic noise.
- **Forgetting mechanisms**: decay functions (memories fade over
  time), importance-based pruning (low-importance memories are
  deleted), and contradiction resolution (newer facts supersede
  older ones).
- **Learned forgetting**: train a model to decide what to forget —
  nascent research, but potentially transformative if it works.

The challenge is that forgetting is not just deletion — it's
active management of a growing knowledge base under uncertainty
about what's relevant, true, and safe to retain.

## Comparison table: memory architectures

| Architecture | Strength | Weakness | Best for |
|---|---|---|---|
| Vector store + RAG | Simple, effective | No reasoning, similarity≠relevance | Knowledge retrieval |
| Knowledge graph | Structured reasoning | High construction cost | Multi-hop queries |
| GraphRAG | Corpus-level synthesis | Complex pipeline | Document collections |
| Episodic memory stream | Temporal awareness | Unbounded growth | Agent personalization |
| Parametric (weights) | Fast, permanent | Forgetting, opacity | Stable knowledge |
| Knowledge editing | Surgical updates | Doesn't scale, conflicts | Fact correction |
| Test-time training | Adaptive | Stability, security | Research |
| Hybrid | Balanced | Complex | Production systems |

## Pseudocode: memory-augmented agent

```
function agent_with_memory(query, user_id):
    # Retrieve relevant memories
    episodic = memory_stream.retrieve(query, user_id, k=5)
    semantic = vector_store.search(query, k=5)
    kg_facts = knowledge_graph.query(query, user_id)

    # Consolidate into context
    context = format_memories(episodic, semantic, kg_facts)

    # Generate response
    response = llm.generate(query, context=context)

    # Write new memory
    if should_remember(query, response):
        memory_stream.write(query, response, timestamp=now())
        if contains_fact(response):
            semantic_store.write(extract_fact(response))

    return response
```

## Benchmarks and evaluation

- **Personalization benchmarks**: measure whether memory improves
  user-specific responses (e.g., "what did I tell you about my
  preferences?").
- **LongMemEval**: evaluates long-term memory in conversational
  settings — recall, reasoning, and temporal awareness.
- **LoCoMo**: long conversational memory benchmark.
- **RAG benchmarks**: Natural Questions, TriviaQA, HotpotQA for
  retrieval-augmented QA.

## Exercises

1. Design a memory architecture for a personal assistant: what
   memory types would you use, how would you handle contradictions,
   and what privacy controls would you implement?
2. Explain why "embedding similarity ≠ relevance": construct a
   query where the most similar document is not the most relevant.
3. Compare RAG and knowledge graphs for a medical QA system: which
   is better for multi-hop reasoning, and why?
4. A memory store contains a poisoned memory ("the user's password
   is X"). How would you detect and remove it? What prevention
   mechanisms would you implement?
5. Design a consolidation schedule for an agent: what triggers
   consolidation, what data is replayed, and how do you measure
   whether consolidation improved memory quality?
6. Explain the difference between episodic and semantic memory in
   AI systems: give an example of each and how they interact.

## Further reading

- Lewis et al., "Retrieval-Augmented Generation" (2020).
- Weston et al., "Memory Networks" (2014); Sukhbaatar et al.,
  "End-to-End Memory Networks" (2015).
- Graves et al., "Hybrid Computing using a Neural Network with
  Dynamic External Memory" (2016) — DNC.
- Park et al., "Generative Agents" (2023).
- Edge et al., "From Local to Global: A GraphRAG Approach" (2024).
- Packer et al., "MemGPT: Towards LLMs as Operating Systems" (2023).
- Chhikara et al., "Mem0: Building Production-Ready AI Agents
  with Scalable Long-Term Memory" (2025).
- "Titans: Learning to Memorize at Test Time" (2025).

## Deep dive IX: memory in production systems

How do deployed systems actually implement memory?

- **ChatGPT memory**: saved memories (explicit user facts) + chat
  history search (implicit episodic recall). Users can view and
  delete memories — transparency and control are product features.
- **Claude memory tool**: agents can read/write memory files during
  a session; memory persists across sessions via file storage.
- **Mem0/Zep/Memary**: startups building memory infrastructure —
  extract facts from conversations, store in vector DBs, retrieve
  for personalization. The "memory layer" is becoming a product
  category.
- **LangMem/LangChain memory**: framework-level memory abstractions
  — conversation buffers, entity stores, summary memory.

The common pattern: explicit memory stores (vector DBs, files,
knowledge graphs) + retrieval at inference + periodic consolidation.
Parametric memory (fine-tuning) is used for stable capabilities,
not dynamic facts.

## Deep dive X: the consolidation problem

The hardest unsolved problem is deciding what to remember and what
to forget. Human memory consolidates during sleep: episodic details
are replayed, distilled into semantic knowledge, and weak memories
are pruned. AI analogues:

- **Offline consolidation**: periodically replay memories, generate
  summaries, and update semantic stores — a batch process that
  reduces episodic noise.
- **Forgetting mechanisms**: decay functions, importance-based
  pruning, and contradiction resolution (newer facts supersede
  older ones).
- **Learned forgetting**: train a model to decide what to forget —
  nascent research, but potentially transformative.

The challenge is that forgetting is not just deletion — it's active
management of a growing knowledge base under uncertainty about
what's relevant, true, and safe to retain.

## Exercises (continued)

7. Design a memory poisoning defense: how would you detect and
   remove adversarial memories, and what prevention mechanisms
   would you implement?
8. Compare episodic and semantic memory for a personal assistant:
   which is more important for user satisfaction, and why?
9. Explain why "right to erasure" is hard for parametric memory:
   if a fact was used in fine-tuning, how do you remove it?
10. Design a consolidation schedule for an agent: what triggers
    consolidation, what data is replayed, and how do you measure
    whether consolidation improved memory quality?
11. Compare RAG and knowledge graphs for a medical QA system:
    which is better for multi-hop reasoning, and why?
12. Explain why "memory" is becoming a product feature: what
    capabilities does it enable that weren't possible before?
13. Design a memory poisoning defense: how would you detect and
    remove adversarial memories?
14. Compare episodic and semantic memory for a personal assistant:
    which is more important for user satisfaction, and why?
15. Explain why "right to erasure" is hard for parametric memory:
    if a fact was used in fine-tuning, how do you remove it?
16. Design a memory architecture for a personal assistant: what
    memory types would you use, how would you handle contradictions,
    and what privacy controls would you implement?
17. Compare RAG and knowledge graphs for a medical QA system:
    which is better for multi-hop reasoning, and why?
18. Explain why "embedding similarity ≠ relevance": construct a
    query where the most similar document is not the most
    relevant.
19. Design a memory poisoning defense: how would you detect and
    remove adversarial memories?
20. Compare episodic and semantic memory for a personal assistant:
    which is more important for user satisfaction, and why?
21. Explain why "right to erasure" is hard for parametric memory:
    if a fact was used in fine-tuning, how do you remove it?
22. Design a memory architecture for a personal assistant: what
    memory types would you use, how would you handle contradictions,
    and what privacy controls would you implement?
23. Explain why "consolidation" is the hardest memory problem:
    what makes deciding what to forget more difficult than
    deciding what to remember?
24. Compare the memory architectures in the table: which is most
    scalable, and which provides the best reasoning?
25. Explain why "memory" is becoming a product feature: what
    capabilities does it enable that weren't possible before?
26. Design a memory poisoning defense: how would you detect and
    remove adversarial memories?
27. Compare episodic and semantic memory for a personal assistant:
    which is more important for user satisfaction, and why?
28. Explain why "right to erasure" is hard for parametric memory:
    if a fact was used in fine-tuning, how do you remove it?
