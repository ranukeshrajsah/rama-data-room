---
id: nlp-07
title: "Information Extraction and Named Entity Recognition"
domain: natural_language_processing
subdomain: information_extraction_ner
abstract: "Information extraction (IE) converts unstructured text into structured knowledge: named entity recognition (NER), relation extraction, event extraction, coreference resolution, and knowledge base population. This treatise covers entity types and annotation schemes, sequence labeling architectures (CRF, BiLSTM-CRF, transformer token classification), relation and event extraction (pipeline vs. joint models), distant supervision, knowledge graph construction, and applications in search, analytics, and knowledge base completion."
keywords: [information extraction, NER, named entity recognition, relation extraction, event extraction, knowledge graph, distant supervision, coreference, sequence labeling, slot filling]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Jurafsky & Martin SLP ch. 17, Tjong Kim Sang & De Meulder 2003 CoNLL-2003, Lample et al. 2016 NER, Zhang & Lu 2020 deep learning IE survey, Ratner et al. 2017 Snorkel]
evidence_class: widely_accepted_practice
related: [nlp-03, nlp-04, nlp-08]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/07_information_extraction_ner.md
document_type: document
last_reviewed: 2026-11-24
---

# Information Extraction and Named Entity Recognition

## 1. From Text to Structure

Information extraction (IE) transforms unstructured text into machine-readable facts: who did what to whom, when, where. While full semantic parsing remains hard, practical IE systems extract specific relation types reliably. The task family:

- **Named Entity Recognition (NER)**: identify and classify entities — persons, organizations, locations, dates, products, etc.
- **Relation Extraction (RE)**: given entities, extract relations between them ('founded', 'located_in', 'employed_by').
- **Event Extraction (EE)**: identify events and their arguments ('acquisition', 'attack', 'product launch' with participants, time, place).
- **Coreference Resolution**: link mentions referring to the same entity ('John' / 'he' / 'the CEO').
- **Slot Filling**: extract values for schema-defined slots (flight booking: origin, destination, date, passengers).
- **Knowledge Base Population**: integrate extracted facts into knowledge graphs (Wikidata, Freebase successors).

## 2. Named Entity Recognition

### 2.1 Entity types and annotation

Standard schemes: CoNLL-2003 (PER, ORG, LOC, MISC), OntoNotes (18 types + nested entities), ACE (entities + relations + events), domain-specific (GENIA for biomedical, CASIE for cybersecurity). Challenges: nested entities ('University of California, Berkeley' contains 'University of California' and 'Berkeley'), fine-grained types (20+ biomedical entity classes), and emerging entities (new products, organizations).

### 2.2 NER as sequence labeling

NER is typically framed as token classification: each token gets a BIO (Begin-Inside-Outside) tag. Architectures:

- **Feature-based CRF**: hand-crafted features (capitalization, prefixes, dictionary lookups, POS) + linear-chain CRF for sequence consistency — classical baseline (Lafferty et al. 2001).
- **BiLSTM-CRF** (Lample et al. 2016, Ma & Hovy 2016): character-level or word embeddings + BiLSTM captures context; CRF layer enforces tag sequence consistency. Was state-of-art ~2016–2019.
- **Transformer token classification**: BERT/RoBERTa encoder + linear classifier on token representations — current standard. Adding CRF gives small gains.
- **Span-based models**: classify candidate spans directly — handles nested entities naturally.
- **Generative/seq2seq NER**: LLMs prompted to extract entities — flexible for novel types without retraining.

### 2.3 Challenges

- **Ambiguity**: 'Mercury' — planet, element, car brand, Roman god.
- **Low-resource domains**: biomedical, legal, scientific NER have limited annotated data.
- **Multilingual**: entity boundaries differ (Chinese no spaces, Arabic clitics attach to names).
- **Emerging entities**: new names not in training data — gazetteer augmentation, distant supervision.

## 3. Relation Extraction

Given 'Steve Jobs founded Apple in 1976', extract (Jobs, founded, Apple). Approaches:

- **Pipeline**: NER → relation classification on entity pairs. Simple but suffers error propagation.
- **Joint models**: extract entities and relations simultaneously — reduces cascading errors.
- **Distant supervision** (Mintz et al. 2009): align knowledge base facts with text mentioning entity pairs — 'any sentence containing (Jobs, founded, Apple) likely expresses that relation'. Generates noisy training data at scale; multi-instance learning handles label noise.
- **Neural RE**: entity pair representations via attention/pooling over sentence; modern systems use transformer encoders + classification heads.
- **Document-level RE**: relations expressed across sentences ('Apple was founded in 1976. Steve Jobs was its CEO.') — requires cross-sentence reasoning; DocRED dataset established this as key challenge.
- **Open relation extraction**: discover relations not in predefined schema — clustering-based, seq2seq generation.

## 4. Event Extraction

Events are complex: 'Apple acquired Beats Electronics for $3 billion in 2014' triggers an ACQUISITION event with arguments (acquirer=Apple, acquired=Beats, price=$3B, time=2014). ACE and MUC defined early schemas; RAMS, WikiEvents extend coverage.

Approach: trigger identification (which word signals the event — 'acquired') → argument role classification (who/what/when/where). Joint models outperform pipelines. Challenges: nested/overlapping events, implicit arguments, cross-sentence arguments, and the long tail of event types.

## 5. Coreference Resolution

Determine which mentions refer to same entity: 'John told Mary that he was leaving' — 'he' → John or Mary? Approaches:

- **Rule-based**: Hobbs' algorithm (syntactic structure + recency + agreement).
- **Mention-ranking**: score candidate antecedents for each mention (learned classifier).
- **End-to-end neural**: span representations + antecedent scoring (Lee et al. 2017) — state of art on OntoNotes.
- **Higher-order/coreference chains**: cluster mentions globally rather than pairwise — handles transitivity ('John saw Bill. He told him.').
- **Document-level context**: transformers capture long-range dependencies; still hard for ambiguous cases and split antecedents.

Coreference is prerequisite for relation/event extraction (entity mentions → canonical entities) and QA (resolving 'he' in questions).

## 6. Knowledge Graphs and IE at Scale
n
Modern IE feeds knowledge graphs:

- **Construction**: extract triples (subject, relation, object) from text at scale — Google's Knowledge Vault, NELL (Never-Ending Language Learner, CMU), DeepDive.
- **Knowledge base population**: add new entities/facts, resolve to existing KB entries (entity linking — Wikipedia/Wikidata mention detection + disambiguation).
- **Entity linking**: map text mentions to KB entries — 'Apple' → company vs. fruit; requires context + KB structure.
- **Open IE**: extract arbitrary relation phrases without schema — ReVerb, OLLIE, neural seq2seq OpenIE; feeds into KB construction.
- **Verification**: extracted facts have confidence scores; KBs track provenance (which sentences support which facts).

## 7. Modern LLM-Era IE

LLMs handle IE via prompting:

- **Zero-shot IE**: 'Extract all person names from this text' — works for common types, variable precision.
- **Structured output**: prompt for JSON schema-conformant extractions — reliable with constrained decoding.
- **Few-shot IE**: examples in prompt teach novel entity types — no fine-tuning needed.
- **Fine-tuned small models**: distill LLM outputs to train efficient specialized NER/RE models — best of both worlds.

Advantages: no annotation needed for new types, handles context implicitly, robust to noisy text. Disadvantages: hallucination (invented entities/relations), inconsistency across runs, cost at scale vs. small models.

## 8. Evaluation

- **NER**: span-level F1 (exact match), entity-level F1.
- **RE**: F1 on relation triples (subject, relation, object).
- **Event extraction**: trigger classification F1 + argument classification F1.
- **Coreference**: MUC, B³, CEAF, LEA metrics — average F1 on mention clusters.
- **Distant supervision**: held-out KB facts as evaluation.

## 9. Applications and Open Problems

Applications: search engines (entity cards), knowledge graphs powering Google/Wikidata, biomedical literature mining (gene-disease relations), financial event extraction, intelligence analysis, legal e-discovery.

Open problems: document-level and cross-document relation extraction, nested/nested entity handling, low-resource domain adaptation, fact verification and provenance, temporal reasoning (when did relations hold), and integrating IE with world knowledge for implicit relations ('the CEO' implies leadership relation without explicit statement).

## 10. Summary

Information extraction converts text to structured knowledge: NER identifies entities, relation and event extraction capture how they interact, coreference links mentions, and the results populate knowledge graphs powering search and analytics. Methods evolved from hand-crafted rules through CRF and BiLSTM-CRF to transformer token classification, biaffine relation models, and now LLM-based extraction. The field remains challenged by ambiguity, document-level context, and the gap between extracted surface facts and true world knowledge.

## 11. Deep Dive: BIO Tagging in Detail

### 11.1 The tagging scheme

Named entity recognition is cast as token classification. The standard scheme is **BIO** (Begin-Inside-Outside):

- `O` — outside any entity.
- `B-PER` — beginning of a person entity.
- `I-PER` — inside (continuation of) a person entity.
- Similarly for ORG, LOC, MISC, and domain-specific types.

Example: "Barack Obama visited Paris in 2008."

```
Barack    B-PER
Obama     I-PER
visited   O
Paris     B-LOC
in        O
2008      B-MISC   (or I-MISC depending on scheme)
.         O
```

Variants: **BIOES** (adds E- for entity end and S- for single-token entities) gives the CRF more boundary information; **BILOU** similar. BIO remains most common because it balances expressiveness and simplicity.

### 11.2 Why sequence labeling works for NER

NER has strong **locality**: entity boundaries are usually determined by nearby words (capitalization, prefixes like "Mc", suffixes like "son"/"berg", context words like "said"). Sequence labeling exploits this — the CRF or transformer sees the whole sentence but the label of each token depends mostly on a window around it. This is why NER is "solved" for major languages/domains while deeper tasks (relation extraction, event extraction) remain hard — they require reasoning across entity boundaries.

### 11.3 Nested entities and the BIO limitation

BIO cannot represent nested entities: "University of California, Berkeley" contains both the full ORG and inner "Berkeley" (LOC). Solutions:

- **Multi-label tagging**: each token gets multiple labels — complex, rarely used.
- **Span-based models**: enumerate candidate spans, classify each as entity or not — handles nesting naturally but is O(n²) in spans.
- **Layered decoding**: extract outermost entities first, then recursively extract inner entities — used in some biomedical NER.
- **LLM prompting**: "extract all entities including nested ones" — flexible but inconsistent.

For most applications, flat NER suffices — nested entities are mainly an issue in biomedical and legal text.

## 12. Deep Dive: CRF and BiLSTM-CRF Architecture

### 12.1 Linear-chain CRF

A linear-chain CRF models the label sequence y = (y₁..yₙ) given input x = (x₁..xₙ):

P(y|x) = (1/Z(x)) exp(Σᵢ [A_{yᵢ₋₁,yᵢ} + B_{yᵢ}(xᵢ)])

where A is a transition matrix (learned label-pair scores) and B is the emission score (feature-based or neural). The partition function Z(x) normalizes over all possible label sequences — computed efficiently via the forward-backward algorithm in O(n·k²) for k labels.

CRFs excel at **sequence consistency**: they learn that I-PER must follow B-PER or I-PER, that O cannot follow I-PER directly (must pass through B or E). This constraint propagation fixes many local classifier errors.

### 12.2 BiLSTM-CRF pipeline

The classic neural NER (Lample et al. 2016, Ma & Hovy 2016):

1. **Character-level encoding**: each word's characters → BiLSTM or CNN → character representation (captures morphology: "-son", "Mc-", "-berg").
2. **Word-level encoding**: word embeddings (pretrained) concatenated with char representation → BiLSTM over the sentence → contextual token representations.
3. **CRF decoding**: linear layer + CRF over token representations → best label sequence via Viterbi.

This architecture was state-of-the-art ~2016-2019, achieving ~90% F1 on CoNLL-2003 English NER. It was supplanted by transformer-based models (BERT+linear) which leverage pretraining on massive corpora — simpler architecture, better representations, higher accuracy (~92-93% F1).

### 12.3 Transformer token classification today

Current standard: pretrained encoder (BERT, RoBERTa, DeBERTa, or domain-specific like BioBERT/PubMedBERT) + linear classification head + optional CRF. For multilingual NER, mBERT or XLM-R. For domain-specific, fine-tuning on small annotated sets (few hundred sentences often suffices with good pretrained models). Adding a CRF gives ~0.5-1 F1 point improvement — worth it for sequence consistency.

## 13. Deep Dive: Relation Extraction Architectures

### 13.1 Pipeline vs. joint

**Pipeline**: NER first, then relation classification on entity pairs. Simple, modular, but suffers error propagation — NER errors cascade into RE. For "Barack Obama founded Obama Foundation," if NER misses "Obama Foundation" as ORG, RE can't extract the relation.

**Joint models**: extract entities and relations simultaneously. Modern approaches:

- **Table-filling**: create an n×n table where cell (i,j) holds the relation between tokens i and j — handles overlapping relations.
- **Span-based joint**: enumerate entity spans and relation spans jointly — handles nested entities and relations.
- **Seq2seq generation**: generate relation triples directly from text — flexible for open relation schemas.

### 13.2 Distant supervision in detail

Distant supervision (Mintz et al. 2009, Riedel et al. 2010) aligns knowledge base facts with text:

1. Take a KB fact: (Barack_Obama, born_in, Hawaii).
2. Find all sentences mentioning both "Barack Obama" and "Hawaii."
3. Label each such sentence as expressing born_in — noisy because not every co-mention asserts the relation.

This generates millions of noisy training examples from existing KBs (Freebase, Wikidata). The noise is handled by **multi-instance learning** (at least one sentence per entity pair expresses the relation) or **attention-based denoising** (learn to weight reliable sentences). Distant supervision powered early large-scale RE systems; modern systems use it for pretraining then fine-tune on clean data.

### 13.3 Document-level RE

DocRED established that many relations require cross-sentence reasoning: "Apple was founded in 1976. Steve Jobs was its CEO." requires linking "its" → Apple across sentences, then extracting (Jobs, CEO_of, Apple). Document-level RE needs coreference resolution + cross-sentence attention — transformer models with document-level encoding (Longformer, BigBird) handle this partially, but accuracy remains well below sentence-level.

## 14. Deep Dive: Coreference Resolution Algorithms

### 14.1 Mention-pair scoring

The dominant neural approach (Lee et al. 2017, higher-order variants):

1. **Detect mentions**: all noun phrases and pronouns (from a constituency/dependency parse or learned mention detector).
2. **Represent mentions**: span representations from a transformer encoder (BERT/RoBERTa) — capture context.
3. **Score pairs**: for each mention, score all preceding mentions as potential antecedents using a feedforward network over [mention_rep, antecedent_rep, distance_features, speaker_features].
4. **Cluster**: greedy or learned clustering — each mention links to its highest-scoring antecedent, forming clusters.

### 14.2 Evaluation metrics

- **MUC**: measures how well system clusters match gold clusters — link-based.
- **B³**: mention-level precision/recall — for each mention, check if its cluster-mates match gold.
- **CEAF**: entity-level alignment — optimal one-to-one mapping between system and gold clusters.
- **LEA**: link-based entity-aware — combines link quality with entity consistency.

Reported scores are typically the average F1 across metrics. State-of-the-art on OntoNotes ~80% F1 — human performance ~85-90%, so there's still a gap on hard cases (split antecedents, cataphora, bridging references).

### 14.3 Why coreference is hard

- **Ambiguity**: "John told Mary that he was leaving" — "he" could be either.
- **Bridging**: "I entered the room. The ceiling was high." — "the ceiling" is new but inferable from "room."
- **Cataphora**: forward reference — "When he arrived, John was tired." — "he" precedes "John."
- **Split antecedents**: "John and Mary arrived. They were tired." — "they" refers to both jointly.
- **World knowledge**: "The trophy doesn't fit in the suitcase because it's too big" — "it" = trophy (Winograd schema) requires physical reasoning.

## 15. Deep Dive: Knowledge Graph Construction

### 15.1 The pipeline

1. **Document ingestion**: crawl/ingest text (web pages, PDFs, databases).
2. **Entity linking**: map mentions to KB entries (Wikidata QIDs) — disambiguate via context + KB structure.
3. **Relation extraction**: extract (subject, predicate, object) triples — schema-based or open.
4. **Fact consolidation**: merge duplicate facts, resolve conflicts (different sources disagree), assign confidence scores.
5. **Provenance tracking**: store which text spans support each fact — enables verification and updates.

### 15.2 Open IE vs. schema-based

**Schema-based**: predefined relation types (born_in, employed_by, located_in) — precise but limited coverage.

**Open IE**: extract arbitrary relation phrases — ReVerb patterns ("X was born in Y"), OLLIE (open language learning IE), neural seq2seq (generate triples directly). Produces noisy but comprehensive extractions; requires clustering/normalization to consolidate relations ("born in", "was born in", "birthplace" → same relation).

### 15.3 Knowledge graph applications

- **Google Knowledge Graph**: powers knowledge panels — built from structured data + web extraction.
- **Wikidata**: community-maintained; ~100M items; powers Wikipedia infoboxes.
- **Biomedical**: Hetionet, PrimeKG — gene-disease-drug relations for drug discovery.
- **Enterprise**: company knowledge graphs for search, recommendation, fraud detection.

## 16. Deep Dive: Exercises

1. **BIO tagging.** Tag "Barack Obama met Angela Merkel in Berlin on Tuesday." with BIO labels for PER and LOC. Where would BIO fail and why?

2. **CRF constraint.** Given transition scores A, explain why the CRF would never produce "B-PER I-ORG" — what transition constraint prevents it?

3. **Distant supervision noise.** For KB fact (Jobs, founded, Apple), list three sentences mentioning both entities that do NOT express the relation — why is distant supervision noisy?

4. **Coreference chains.** For "John told Bill that he should leave. He agreed.", identify all mentions and draw the coreference clusters. Which ambiguities exist?

5. **Relation extraction.** Given "The FDA approved the drug in 2020," extract (subject, relation, object) triples under both schema-based and open IE. How would you normalize "approved" vs. "granted approval for"?

## 17. Deep Dive: Evaluation Benchmarks

| Benchmark | Task | Scale | Notes |
|-----------|------|-------|-------|
| **CoNLL-2003** | NER (PER/ORG/LOC/MISC) | ~15k sentences | Classic English benchmark; saturated |
| **OntoNotes** | NER + coref + parsing | ~3M words | Multi-domain; standard for coref |
| **ACE 2005** | Entities + relations + events | ~6k docs | Rich annotation; government/military domains |
| **DocRED** | Document-level RE | ~5k docs | Cross-sentence relations; ~40% need doc context |
| **TACRED** | Relation classification | ~106k instances | 41 relation types + no_relation |
| **WikiEvents** | Event extraction | ~5k docs | Event triggers + arguments |
| **GENIA** | Biomedical NER | ~2k abstracts | 5 entity types; domain-specific |
| **Few-NERD** | Few-shot NER | ~188k sentences | 66 entity types; tests generalization |

The field's evaluation has shifted from single-sentence benchmarks to document-level and cross-document tasks — reflecting real-world deployment where context matters.

## 18. Deep Dive: Practical IE Pipeline Design

### 18.1 End-to-end pipeline example

Consider extracting company acquisition facts from news articles:

1. **Document preprocessing**: HTML boilerplate removal, encoding normalization, sentence segmentation.
2. **NER**: transformer token classifier → entities (ORGANIZATION, MONEY, DATE, PERSON).
3. **Coreference resolution**: link "the company" → "Apple Inc." across sentences.
4. **Relation extraction**: for each entity pair, classify relation (acquired, acquired_by, merger_with).
5. **Event extraction**: identify ACQUISITION events with arguments (acquirer, acquired, price, date).
6. **Entity linking**: map mentions to Wikidata QIDs — "Apple" → Q312.
7. **Knowledge graph insertion**: create triples (Apple, acquired, Beats) with provenance (source URL, sentence).
8. **Deduplication**: merge with existing facts, resolve conflicts by confidence + recency.

### 18.2 Error analysis priorities

IE errors compound: NER misses entity → RE can't extract relation → KG missing fact. Prioritize fixing earliest-stage errors — a 5% NER improvement may yield 10% end-to-end improvement. Monitor per-stage precision/recall, not just final accuracy.

### 18.3 Confidence and provenance

Every extracted fact should carry: confidence score (model probability), provenance (source document + span), timestamp (extraction time), and supporting evidence count (how many sources agree). This enables downstream verification, conflict resolution, and trust calibration.

## 19. Deep Dive: LLM-Based IE Trade-offs

### 19.1 When to use LLMs

- **Novel entity types**: no training data — prompt "extract all chemical compounds."
- **Complex schemas**: nested relations, event arguments — LLM handles structure naturally.
- **Low-volume**: hundreds of documents — LLM cost acceptable.
- **Messy input**: OCR errors, code-switched text — LLM robust to noise.

### 19.2 When to use specialized models

- **High-volume**: millions of documents — small model cost-effective.
- **Consistent schema**: fixed relation types — specialized model more reliable.
- **Latency**: real-time extraction — small model faster.
- **Privacy**: sensitive data — local model avoids API.

### 19.3 Hybrid approach

Best practice: use LLM to generate training data for specialized models (distillation), or use specialized models for bulk extraction + LLM for edge cases/human review queue.
