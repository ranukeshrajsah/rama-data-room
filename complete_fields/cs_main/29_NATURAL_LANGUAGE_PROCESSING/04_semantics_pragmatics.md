---
id: nlp-04
title: "Semantics and Pragmatics: Meaning in Language"
domain: natural_language_processing
subdomain: semantics_pragmatics
abstract: "Semantics is the study of meaning composition in language; pragmatics is the study of meaning in context. This treatise covers formal semantics (lambda calculus, Montague grammar, model theory), lexical semantics (word senses, frames, distributional semantics), compositional meaning, and pragmatic phenomena (reference, presupposition, implicature, speech acts, common ground). It examines how computational systems represent and process meaning, from explicit logical forms to learned distributed representations, and the limits of each approach."
keywords: [semantics, pragmatics, compositionality, logical form, lambda calculus, implicature, presupposition, coreference, speech acts, distributional semantics, frames]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Stanford Encyclopedia of Philosophy entries on semantics/pragmatics, Jurafsky & Martin SLP ch. 17-23, Montague 1973, Grice 1975 Logic and Conversation, Kamp & Reyle DRT, Fillmore frame semantics, Clark & Brennan grounding]
evidence_class: widely_accepted_practice
related: [nlp-01, nlp-05, nlp-10]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/04_semantics_pragmatics.md
document_type: document
last_reviewed: 2026-11-24
---

# Semantics and Pragmatics: Meaning in Language

## 1. The Meaning Problem

What does it mean to 'understand' a sentence? Linguistics has produced two complementary answers:

- **Semantics**: the context-independent meaning contribution of words and how they compose — 'The dog barked' means a particular state of affairs regardless of who says it.
- **Pragmatics**: the context-dependent interpretation — who is speaking, to whom, what is shared knowledge, what is being done by uttering.

The famous distinction is illustrated by 'It's cold in here.' Semantically it states a temperature fact; pragmatically it may be a request to close a window. No NLP system can be said to 'understand' language without addressing both layers.

## 2. Formal Semantics

### 2.1 Compositionality

The principle of compositionality — the meaning of a complex expression is determined by the meanings of its parts and how they're combined — is the foundation of formal semantics. Frege's principle; Church's lambda calculus provides the machinery.

### 2.2 Lambda calculus and Montague grammar

Montague grammar (1970s) applied lambda calculus to natural language: each word maps to a logical form; composition is function application. 'Every dog chases some cat' translates into nested quantifiers over individuals:

`∀x (dog(x) → ∃y (cat(y) ∧ chase(x,y)))`

This handles quantifier scope ambiguity rigorously — the two readings correspond to different logical forms. Montague's PTQ (proper treatment of quantification) grammar remains the reference for formal semantic composition.

### 2.3 Model theory and truth conditions

Semantics as truth conditions (Tarski, model-theoretic semantics): a sentence is true iff it corresponds to a state of affairs in a model. Computationally, this underlies theorem-proving approaches to NLI (natural language inference) — translate premise/hypothesis to logic, check entailment. Limited by the coverage problem: natural language exceeds first-order logic's expressive power (intensionality, modality, tense).

### 2.4 Discourse Representation Theory (DRT)

Kamp & Reyle's DRT handles anaphora and temporal structure by building discourse representation structures — boxes containing conditions on discourse referents. 'A man walked in. He sat down.' introduces a referent for 'a man' that 'he' binds to. DRT is the computational standard for dynamic semantics.

### 2.5 Situation semantics and event semantics

Situation semantics (Barwise & Perry) and event semantics (Davidson, Kamp) treat meaning as relations to situations/events rather than simple truth values — enabling analysis of perception reports, causation, and temporal modification.

## 3. Lexical Semantics

### 3.1 Word sense

Words are polysemous: 'bank' has river and financial senses; 'run' has dozens. WSD (word sense disambiguation) is a classic NLP task — classify each token's sense. Approaches evolved from Lesk algorithm (dictionary gloss overlap) to supervised classifiers to contextual embeddings (which implicitly disambiguate). Modern LLMs handle sense implicitly.

### 3.2 Lexical relations

- **Synonymy/antonymy**: similarity and opposition.
- **Hypernymy/hyponymy**: 'dog' IS-A 'animal' — WordNet encodes this hierarchy; crucial for inference.
- **Meronymy**: part-whole (wheel–car).
- **Entailment**: 'rooster' entails 'bird' — WordNet's structure approximates this.

WordNet (Miller, Princeton) is the foundational lexical database: ~117k synsets for English, used for WSD, similarity, and as knowledge source.

### 3.3 Frames and scripts

Fillmore's frame semantics: words evoke structured scenarios — 'buy' evokes a commercial transaction frame with roles (buyer, seller, goods, money). FrameNet catalogs ~1,200 frames for English. Frames capture selectional preferences and implicit arguments: 'John bought a car from Mary for $5000' vs. 'Mary sold John a car' — same event, different perspective. Scripts (Schank & Abelson) extend this to event sequences: 'restaurant script' — enter, sit, order, eat, pay, leave.

### 3.4 Distributional semantics

Firth's maxim 'You shall know a word by the company it keeps' operationalized: word meaning = distribution in corpus. Word embeddings (word2vec, GloVe) learn vectors capturing this; contextual embeddings (ELMo, BERT) refine per-occurrence. Distributional semantics explains how machines learn meaning without explicit logical forms — but critiques note distribution captures usage, not reference or truth.

## 4. Pragmatics: Meaning in Context

### 4.1 Reference and deixis

Referring expressions pick out entities in context: 'the red car', 'that one', 'he'. Deixis anchors meaning to context — 'here', 'now', 'I', 'this' have no fixed referent. Computational reference resolution: given 'John told Bill that he should leave', does 'he' = John or Bill? Winograd schemas test this; coreference resolution systems (e.g., neural mention-ranking models) tackle it.

### 4.2 Presupposition

Presuppositions are backgrounded assumptions taken for granted: 'John stopped smoking' presupposes John smoked; 'The king of France is bald' presupposes a king of France exists. Presupposition survives negation ('John didn't stop smoking' still presupposes he smoked) — distinguishing it from entailment. Accommodation: hearers silently accept presuppositions unless contradicted. Computational handling is nascent — presupposition projection through complex sentences remains hard.

### 4.3 Implicature (Gricean)

Grice's cooperative principle: speakers obey maxims of Quantity (be informative), Quality (be truthful), Relation (be relevant), Manner (be clear). Violating them generates implicatures: 'Some students passed' implicates 'not all' (Quantity); answering 'Is she a good programmer?' with 'She writes clean code' implicates 'yes' via relevance. Scalar implicatures (some/not-all, or/and) follow from lexical scales. Computing implicature requires reasoning about speaker intentions — a major LLM capability frontier.

### 4.4 Speech acts

Austin and Searle: utterances perform actions — 'I promise', 'I apologize', 'Could you pass the salt?' (indirect request). Speech act theory models illocutionary force. Computational dialogue systems must classify acts (question, command, statement, greeting) — a standard dialogue act tagging task.

### 4.5 Common ground and grounding

Clark & Brennan: conversation requires establishing mutual knowledge — 'grounding' utterances through acknowledgment ('uh-huh', 'yeah'). Misunderstandings arise from divergent common ground. Dialogue systems track this via dialogue state — what's been established, what's pending.

### 4.6 Discourse structure and coherence

Beyond sentences, discourse coherence involves rhetorical relations (elaboration, contrast, cause — RST), entity continuity (centering theory — the 'center' of attention shifts across sentences), and information structure (given/new, topic/focus). Summarization and QA depend on discourse understanding.

## 5. Computational Approaches to Meaning

### 5.1 Explicit meaning representations

AMR (Abstract Meaning Representation): sentences → rooted DAGs of concepts and relations, stripping syntax for pure meaning ('The dog chased the cat' → (chase-01 :ARG0 (dog) :ARG1 (cat))). Used in semantic parsing tasks.

Logical forms, DRT boxes, frame instantiations: explicit, interpretable, but coverage-limited — constructing them automatically (semantic parsing) remains hard. Neural semantic parsers map text → logic using seq2seq models.

### 5.2 Learned distributed representations

Embeddings and transformers represent meaning implicitly: 'king − man + woman ≈ queen' shows relational structure is encoded; contextual embeddings disambiguate polysemy. LLMs build internal representations that probe as semantic (entity tracking, causal reasoning on synthetic tests) — but whether they represent meaning as truth-conditional or as statistical association is debated.

### 5.3 Knowledge-enhanced methods

Knowledge graphs (Wikidata, ConceptNet, DBpedia) provide structured meaning: entities, relations, attributes. RAG (retrieval-augmented generation) injects KG/knowledge-base facts into generation. Neuro-symbolic approaches combine neural fluency with symbolic reasoning.

## 6. Evaluation: How Do We Know Meaning Is Captured?

- **Semantic textual similarity**: cosine similarity of embeddings — correlates with human judgment on STS benchmarks.
- **Natural language inference**: does premise entail hypothesis? (SNLI, MNLI) — tests semantic reasoning.
- **Winograd schemas**: pronoun resolution requiring world knowledge — hard for shallow models, improving with scale.
- **Compositional generalization**: SCAN, CFQ benchmarks test whether models systematically combine known parts into new meanings — transformers fail at higher complexity, revealing shallow compositionality.
- **Truthfulness evaluation**: TruthfulQA probes whether models generate false-but-plausible statements.

## 7. Open Problems

1. **Reference and grounding**: machines lack situated reference — they can describe 'the red car' but not point to it.
2. **Implicature computation**: reasoning about what speakers intend, not just what they say — still unreliable.
3. **Compositionality gap**: transformers memorize patterns more than compose meanings systematically.
4. **Meaning vs. form**: embeddings capture distributional similarity; whether that's sufficient for reference, truth, and understanding is philosophically and empirically unresolved.
5. **Multilingual semantics**: meaning representations shared across languages — interlingua approaches vs. multilingual embeddings — underexplored.
6. **Grounded semantics**: connecting symbols to perception/action (embodied AI) — the missing link between language and the world.

## 8. Summary

Semantics and pragmatics address the core question of language: how words and sentences come to mean something. Formal semantics provides rigorous compositional machinery (lambda calculus, DRT, model theory); lexical semantics catalog meaning relations; pragmatics handles the context-dependent layer — reference, presupposition, implicature, speech acts. Computational systems approximate meaning through explicit logical forms (limited coverage) or learned distributed representations (broad coverage, opaque). The deepest open problem is whether statistical models can capture the full richness of human meaning — reference, intention, and truth — or whether meaning requires grounding in the world.

## 9. Deep Dive: Lambda Calculus Composition Walkthrough

### 9.1 From words to formulas

Compositional semantics assigns each word a typed lambda expression; phrase meanings combine via function application (β-reduction). Walk through "Every dog chases some cat":

Lexicon (simplified):

- `dog` → λx. dog(x)  (a predicate over individuals)
- `chase` → λy.λx. chase(x,y)  (x chases y)
- `every` → λP.λQ. ∀x(P(x) → Q(x))
- `some` → λP.λQ. ∃x(P(x) ∧ Q(x))

Composition proceeds bottom-up:

1. "dog chases some cat" is a VP needing a subject — in Montague's PTQ, quantifiers are treated as operators on whole sentences. "Every dog" yields λQ. ∀x(dog(x) → Q(x)); apply to the proposition "some cat is chased-by-dog..." Actually the cleaner derivation: treat "every dog" as quantifying over the VP "chases some cat":
   - VP "chases some cat" = λx. ∃y(cat(y) ∧ chase(x,y)) — 'x chases some cat'.
   - "Every dog" + VP → ∀x(dog(x) → ∃y(cat(y) ∧ chase(x,y))).
   
   Reading A: every dog chases some (possibly different) cat.
   
   For the other scope: "some cat" first quantifies over "every dog chases __": λP.∃y(cat(y) ∧ P(y)) applied to λy.∀x(dog(x) → chase(x,y)) → ∃y(cat(y) ∧ ∀x(dog(x) → chase(x,y))).
   
   Reading B: there exists a cat that every dog chases — the famous scope ambiguity. Lambda calculus makes the two readings formally distinct; Montague grammar systematically generates both via quantifier raising.

### 9.2 Why this matters computationally

Explicit logical forms are interpretable — you can verify entailment, check consistency, and debug. They fail on coverage: natural language uses tense, modality, intension, vague predicates, and context dependence that first-order logic cannot express without heavy machinery. This motivated DRT's discourse referents and situation semantics' possible worlds. In practice, neural systems bypass explicit LFs entirely — the model learns to map text→meaning implicitly — at the cost of interpretability and systematic reasoning.

## 10. Deep Dive: Discourse Representation Theory

### 10.1 DRS structure

A Discourse Representation Structure is a pair ⟨U, K⟩: a set of discourse referents U and a set of conditions K constraining them. "A man walked in. He sat down." produces:

```
[x]
man(x), walk_in(x)
---
[x, y]
sit_down(y), y = x    (or coreference constraint linking y to x)
```

The second sentence's pronoun "he" introduces a new referent y that must be resolved — DRT treats anaphora as a constraint satisfaction problem over the growing DRS.

### 10.2 Accessibility and binding

A referent is accessible to a pronoun if it was introduced in an accessible DRS — roughly, if it's in scope (not inside an inaccessible subordinate box). This formalizes constraints like: "If a man comes, he will leave" — "he" can bind to "a man" because the conditional's antecedent box is accessible within its scope. DRT handles donkey anaphora ("Every farmer who owns a donkey beats it") where the pronoun's quantifier scope is non-obvious — a classic failure of simple first-order translations.

### 10.3 Computational status

DRT-inspired representations power some semantic parsing and NLI systems, but coverage remains limited. Neural models learn anaphora implicitly — coreference resolution + contextual embeddings handle most cases — though systematic failures persist on nested quantification and long-distance dependencies.

## 11. Deep Dive: WordNet and Lexical Knowledge

### 11.1 Structure

WordNet organizes English into **synsets** — sets of synonymous words sharing a meaning. ~117,000 synsets linked by relations: hypernymy (is-a), hyponymy (has-instance), meronymy (part-of), antonymy, entailment, derivation. "dog" → hypernym "canine" → "carnivore" → "animal" → "organism" → "entity".

### 11.2 Applications and limits

WordNet powers: word sense disambiguation (Lesk's algorithm — choose the sense whose gloss overlaps most with context words), semantic similarity (Wu-Palmer, path-based measures — 'dog' vs. 'cat' distance through 'animal'), query expansion in IR, and early NLI systems.

Limits: English-only (multilingual extensions like Open Multilingual Wordnet exist but are sparse), static (doesn't update with usage), coverage gaps (slang, neologisms, domain terms), and inability to represent context-dependent sense — 'bank' is always river+finance regardless of sentence. Modern embeddings subsume much of WordNet's similarity function implicitly; WordNet survives mainly for interpretability and formal lexical tasks.

### 11.3 Frames and scripts in practice

FrameNet's ~1,200 frames with semantic roles (Buyer, Seller, Goods, Money for Commerce_buy) enable structured semantic parsing. Scripts (Schank & Abelson's restaurant script) model stereotyped event sequences — entering, sitting, ordering, eating, paying — enabling inference about unstated steps. Computational uses: script learning from corpora ( Chambers & Jurafsky), event prediction, and commonsense reasoning datasets like SWAG/ HellaSwag (which test script knowledge implicitly).

## 12. Deep Dive: Implicature — Grice in Detail

### 12.1 The maxims formalized

Grice's cooperative principle decomposes into four maxims:

- **Quantity**: make your contribution as informative as required, but not more.
- **Quality**: do not say what you believe false or lack evidence for.
- **Relation**: be relevant.
- **Manner**: be orderly, brief, unambiguous.

Implicatures arise when a speaker *appears* to violate a maxim — the hearer assumes cooperation and infers the reason. "Some students passed" — if the speaker knew all passed, saying "some" would violate Quantity; the implicature "not all" follows. This is **scalar implicature**: "some" is weaker than "all" on the quantity scale ⟨some, most, all⟩.

### 12.2 Types

- **Conversational implicature**: context-dependent, cancellable ("Some students passed — in fact, all did").
- **Conventional implicature**: encoded in the word itself — "but" implicates contrast regardless of context.
- **Presupposition vs. implicature**: presuppositions survive negation and are backgrounded; implicatures are inferred and cancellable.

### 12.3 Computational challenges

Computing implicature requires **theory of mind**: inferring what the speaker knows, intends, and expects the hearer to know. LLMs approximate this via learned patterns — they produce appropriate implicatures in common cases (answering "Did you enjoy the movie?" with "The acting was nice" implicates mixed feelings) but fail on novel or adversarial cases requiring genuine pragmatic reasoning. The "literal vs. intended" gap remains a key benchmark for evaluating pragmatic competence.

## 13. Deep Dive: Exercises

1. **Lambda composition.** Translate "Every cat chased some mouse" into lambda calculus. Show both scope readings formally and explain which is more likely pragmatically.

2. **DRS construction.** Build the DRS for "A dog barked. It scared a cat. The cat ran away." Track discourse referents and show how anaphora links them.

3. **WordNet traversal.** Using WordNet relations, compute the Wu-Palmer similarity between "dog" and "wolf" vs. "dog" and "airplane." Show your path calculations.

4. **Implicature generation.** For each utterance, state the implicature and the maxim invoked: (a) "The soup is warm." (b) "Some of the guests left early." (c) "It's cold in here." (d) "John is a genius — and a great cook."

5. **Presupposition projection.** Does "If John stopped smoking, he will be healthier" presuppose John smoked? What about "John might have stopped smoking"? Explain using projection rules.

## 14. Deep Dive: Meaning Representation Benchmarks

| Benchmark | Tests | What it reveals |
|-----------|-------|-----------------|
| **SNLI/MNLI** | NLI (entailment/contradiction/neutral) | Basic semantic reasoning; models >90% but fail on adversarial |
| **Winograd Schema** | Pronoun resolution with world knowledge | Whether models use meaning vs. surface patterns; improved with scale |
| **SCAN** | Compositional generalization (commands → actions) | Systematic compositionality; transformers fail at length splits |
| **CFQ** | Complex compositional queries | Same — compositional gap persists |
| **TruthfulQA** | Truthfulness vs. plausibility | Whether models prefer true over merely likely answers |
| **HellaSwag** | Commonsense inference | Script/event knowledge; near-human with large models |
| **WiC** | Word-in-context disambiguation | Contextual sense resolution |
| **WSC** | Winograd-style coreference | Pronoun resolution requiring world knowledge |

These benchmarks collectively probe whether models capture meaning as truth-conditional structure or merely statistical association — the central empirical question of the field.

## 15. Deep Dive: Common Pitfalls in Semantic Analysis

### 15.1 Confusing entailment with relatedness

Semantic similarity ≠ entailment. "Dog" and "cat" are similar (both animals) but neither entails the other. NLI systems must distinguish: premise "A dog barked" entails "An animal made noise" but not "A cat meowed." Embedding similarity conflates these — high cosine similarity doesn't guarantee entailment. This is why NLI benchmarks exist separately from similarity benchmarks.

### 15.2 Scope ambiguity traps

"Every student read a book" has two readings — ∀∃ (each student read some book) vs. ∃∀ (there's one book all students read). Most NLP systems default to ∀∃ without considering context. Similarly "Two men lifted a piano" — one piano together or each lifted their own? Pragmatic inference usually resolves these, but compositional parsers must enumerate both readings.

### 15.3 Presupposition vs. assertion confusion

"John stopped smoking" asserts John stopped; presupposes John smoked. Negation doesn't cancel presupposition: "John didn't stop smoking" still presupposes he smoked. Systems that treat presupposition as ordinary entailment will wrongly conclude "John didn't stop" → "John didn't smoke" (wrong — he continued). This distinction is critical for NLI and QA.

### 15.4 Metaphor and figurative language

"Time is money" is metaphorical — literal truth-condition analysis fails. "He drowned in work" — no actual drowning. Distributional semantics partially captures figurative usage ("drown in work" clusters with "overwhelmed"), but explicit metaphor processing remains hard. LLMs handle common metaphors via pattern matching but fail on novel or culture-specific figures.

### 15.5 Deixis without context

"This is better" — better than what? Deictic expressions require context that text alone lacks. Embeddings capture typical usage patterns but can't resolve "this" without referent. Multimodal systems (vision + text) partially address this by grounding deixis in perception.

## 16. Deep Dive: Further Reading and Resources

For deeper exploration of semantics and pragmatics:

- **Stanford Encyclopedia of Philosophy**: entries on "Formal Semantics," "Pragmatics," "Presupposition," "Implicature" — rigorous philosophical treatments.
- **Jurafsky & Martin SLP 3rd ed., Chapters 17-23**: computational semantics and pragmatics — the standard NLP textbook treatment.
- **Kamp & Reyle, "From Discourse to Logic"**: definitive DRT reference.
- **Grice, "Logic and Conversation" (1975)**: foundational pragmatics paper.
- **Fillmore, "Frame Semantics" (1982)**: frame theory original.
- **WordNet documentation**: Princeton's lexical database — synsets, relations, API.
- **FrameNet**: Berkeley's frame database — semantic roles, frame elements.
- **AMR specifications**: Abstract Meaning Representation guidelines and corpus.

The philosophical literature (Frege, Russell, Kripke, Kaplan) provides the theoretical foundations; the computational literature (lambda calculus parsers, semantic role labeling, coreference systems) provides the engineering practice. Understanding both is essential for building systems that genuinely process meaning.
