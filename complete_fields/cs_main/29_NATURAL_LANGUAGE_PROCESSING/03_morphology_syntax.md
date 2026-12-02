---
id: nlp-03
title: "Morphology and Syntax: The Structure of Words and Sentences"
domain: natural_language_processing
subdomain: morphology_syntax
abstract: "Morphology studies word structure (inflection, derivation, compounding, templatic morphology) and syntax studies sentence structure (constituency, dependency, agreement, word order). This treatise covers the typological diversity of word and sentence structure, computational approaches to morphological analysis and generation (FSTs, neural sequence labeling), parsing architectures from transition-based to graph-based and LLM-era approaches, and the persistent challenges of ambiguity, long-distance dependencies, and cross-linguistic variation."
keywords: [morphology, syntax, parsing, dependency grammar, constituency parsing, morphological analysis, word order, agreement, finite-state transducers, transition-based parsing]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Jurafsky & Martin SLP 3rd ed. ch. 12-18, Manning & Schutze ch. 9-11, Nivre et al. 2020 Universal Dependencies, Kipa et al. UD, Hockenmaier & Toutanova, Chen & Manning 2014 fast transition-based parsing]
evidence_class: widely_accepted_practice
related: [nlp-01, nlp-02, nlp-05]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/03_morphology_syntax.md
document_type: document
last_reviewed: 2026-11-24
---

# Morphology and Syntax: The Structure of Words and Sentences

## 1. Morphology: The Internal Structure of Words

Morphology is the study of how words are formed from smaller meaningful units — morphemes. It occupies the boundary between phonology and syntax: below the word, morphemes combine into words; above, words combine into phrases.

### 1.1 Types of morphological processes

- **Inflection**: grammatical marking without changing core meaning or word class — tense (walk/walked), number (cat/cats), case (German Hund/Hundes/Hunde), person. Inflectional paradigms are typically small (a handful of forms per lexeme).
- **Derivation**: changes word class or core meaning — happy (adj) → happiness (noun), teach → teacher. Derivational morphology is more productive and less predictable.
- **Compounding**: joining whole words — tooth+brush, greenhouse, software.
- **Cliticization and reduplication**: Romance clitics (le, lo, la), Indonesian/Malay reduplication for plurality or intensification.
- **Templatic morphology**: Semitic root-and-pattern systems — Arabic k-t-b 'write' realizes as kataba 'he wrote', yaktubu 'he writes', maktab 'office'. The consonantal root interleaves with vowel patterns; computational handling requires non-concatenative models.
- **Agglutination**: Turkish, Finnish, Hungarian, Japanese attach many morphemes per word — 'evlerinizden' = house-PL-your-PL-ABL 'from your houses'. Each morpheme is cleanly segmentable but words grow long.
- **Fusional morphology**: Romance/Germanic languages fuse multiple features into one affix — Latin am-abam 'I loved' encodes person+number+tense+aspect in one suffix; Spanish -ó similarly fuses.
- **Polysynthesis**: many morphemes per word encoding what other languages spread across sentences — Inuktitut, some Native American languages; one 'word' can be a full clause.

### 1.2 Typological variation and its computational consequences

Morphological complexity determines NLP difficulty. English (weakly fusional) hides most structure in word order and function words; its lexicon is large because variants are separate tokens. Turkish/Finnish have small vocabularies but enormous per-word complexity — OOV is rare but every word is morphologically ambiguous. Chinese has minimal morphology — words rarely change form — but segmentation is the challenge instead. Arabic combines rich morphology with templatic non-concatenativity. No single morphological analyzer design wins everywhere; most production systems are language-specific.

### 1.3 Computational morphological analysis

The classic task decomposition:

- **Lemmatization**: surface form → dictionary lemma (was → be).
- **Morphological analysis**: surface form → lemma + feature bundle (POS, tense, number, case).
- **Generation**: lemma + features → surface form (inflection generator).
- **Segmentation**: split word into morphemes (agglutinative systems especially).

Implementation approaches:

- **Finite-state transducers (FSTs)**: the gold standard for morphological generation/analysis in many languages — Xerox-style two-level morphology (Koskenniemi 1983) compiled to FSTs handles Finnish, Turkish, Arabic efficiently. hfst, foma, and HFST are standard tools.
- **Neural sequence models**: morphological tagging as token classification (BiLSTM-CRF or transformer + linear head); seq2seq transducers for analysis/generation. Handles ambiguity via context.
- **Dictionary + rules**: analyzers like pymorphy2 (Russian), MeCab+UniDic (Japanese), Hunspell (spell-checking morphological data).
- **Subword models**: modern LLMs implicitly learn morphology — token embeddings decompose into morpheme-like units; explicit analyzers increasingly serve as features rather than standalone systems.

## 2. Syntax: The Structure of Sentences

### 2.1 Grammatical formalisms

Syntax describes how words combine into hierarchical structures. Major frameworks:

- **Phrase structure grammar**: sentences are nested phrases (S → NP VP; NP → Det N). Constituency is the dominant treebank annotation (Penn Treebank).
- **Dependency grammar**: words are nodes; directed labeled edges encode grammatical relations (subject, object, modifier). No phrasal categories needed; captures long-distance relations directly. Universal Dependencies (UD) is the standard cross-linguistic dependency schema — over 100 treebanks in 90+ languages.
- **Head-driven / lexicalized**: each word carries its syntactic potential (HPSG, CCG, lexicalized TAG).
- **Word-order typology**: SOV (Japanese, Turkish, Korean, Latin), SVO (English, French, Spanish), VSO (Arabic, Irish, Welsh), VOS, free word order (Latin, Russian, Finnish — where case marks roles instead). Word order correlates with morphological richness: rich-case languages allow freer order.

### 2.2 Core syntactic phenomena

- **Agreement**: subject–verb ('he walks' vs. 'they walk'), noun–adjective (gender/number/case), and in some languages verb–object or polypersonal agreement.
- **Government and case**: verbs select argument structures ('give' takes agent, theme, recipient); case marking varies by language (nominative-accusative, ergative-absolutive — Basque, Hindi partially — dative, genitive).
- **Movement and long-distance dependencies**: questions ('Who did you say you saw __?'), relative clauses, topicalization create dependencies spanning many words — a central challenge for sequence models.
- **Ellipsis**: VP ellipsis ('John ate, and Mary did too'), gapping, sluicing — meaning recovery requires discourse context.
- **Anaphora**: pronoun/coreference resolution sits at syntax–semantics boundary (see pragmatics treatise).
- **Coordination**: conjunction structure and scope ambiguity ('old men and women').

### 2.3 Ambiguity

Syntax is a study in ambiguity:

- **Attachment ambiguity**: 'I saw the man with the telescope' — did I use the telescope or did the man have it? PP-attachment ambiguity is rampant in English.
- **PP vs. reduced relative**: 'the horse raced past the barn fell' garden-path sentences — human parsers get misled too.
- **Coordination scope**: 'old men and women' — are both old, or only men?
- **Homophony/homography**: 'bank' (river/financial), 'saw' (tool/verb) — POS tagging is the first disambiguation step.
- **Structural ambiguity in dependencies**: non-projective trees (crossing edges) arise in German, Czech, Dutch, Latin — handled naturally by graph-based parsers but problematic for projective transition-based ones.

Human sentence processing research (garden-path effects, constraint-based parsing — MacDonald, Trueswell & Pickering) shows people resolve ambiguity using multiple probabilistic cues simultaneously: lexical frequency, semantic plausibility, discourse context, and structural preferences. This directly inspired probabilistic and neural parsing.

## 3. Parsing: From Rules to Neural Models

Parsing = assigning structure to sentences. Two output traditions:

### 3.1 Constituency parsing

Produces phrase-structure trees (Penn Treebank style). Approaches:

- **Chart parsing**: CKY/Earley algorithms for CFGs — O(n³) for arbitrary CFGs, efficient for binarized grammars.
- **PCFG**: probabilistic context-free grammars trained on treebanks; used in early statistical parsers (Charniak, Collins head-driven models).
- **Lexicalized CFGs**: head-driven probability models (Collins 1997/1999) capture selectional preferences.
- **Neural constituency parsers**: span-based scoring (Kitaev & Klein 2018; Stern et al. 2017), transition-based (Liu & Zhang), and LLM-based approaches. State of the art is encoder + chart decoder over transformer representations, achieving ~96% F1 on PTB.

### 3.2 Dependency parsing

Produces dependency trees (UD schema). Dominant modern approach:

- **Transition-based (arc-eager/arc-standard)**: a stack+buffer machine builds the tree via shift/reduce/left-arc/right-arc actions — fast (linear time), easily batched. Chen & Manning's (2014) neural transition parser showed a simple BiLSTM + pointer-style classifier rivals elaborate models. spaCy, Stanford's neural parser, and UDPipe use variants.
- **Graph-based (biaffine)**: score every possible arc directly with a biaffine attention layer over encoder states; decode with MST (Chu-Liu/Edmonds) for projective trees or approximate decoding for non-projective. Dozat & Manning (2017) biaffine parser is the reference; achieves >97% LAS on UD English.
- **Sequence labeling**: treat dependencies as tagging (head position per token) — simpler but less expressive.

Evaluation: labeled attachment score (LAS), unlabeled (UAS) for dependencies; constituent F1 (PARSEVAL) for trees. Modern parsers are >95% accurate on major languages; the residual errors concentrate on genuinely ambiguous or low-resource constructions.

### 3.3 Grammar induction and unsupervised parsing

Learning grammar from raw text without treebanks remains hard — the classic 'poverty of stimulus' problem. Methods include PCFG induction (EM-trained), neural unsupervised parsing via variational autoencoders or attention-based structure discovery, and bootstrapping from small annotated seeds. UD's cross-lingual design enables transfer: train a parser on high-resource languages, adapt to low-resource ones via delexicalization, shared subword features, and multi-task learning. Universal Dependencies also enables truly multilingual parsing — one model parses 100+ languages.

## 4. Beyond the Sentence: Syntax in Discourse

- **Cross-sentential dependencies**: anaphora, ellipsis resolution, and centering (Grosz, Joshi & Weinstein's centering theory — tracking the 'center' of attention across sentences) require discourse-level syntax.
- **Information structure**: topic–comment, focus, givenness — marked by word order (topicalization, clefting), prosody, and case (Japanese wa/ga). Parsing must preserve these distinctions.
- **Rhetorical Structure Theory**: discourse relations (elaboration, contrast, cause) organized hierarchically — RST parsing is a separate task.

## 5. Where Syntax Meets Semantics and Pragmatics

Syntax does not determine meaning alone. The same surface structure yields different readings via quantifier scope ('Every student read a book'), event structure, and presupposition. Conversely, meaning constrains syntax: selectional preferences (animate subjects for 'chase') resolve attachment. Modern end-to-end models learn syntax implicitly — whether they acquire human-like grammatical representations is an active research question (probing studies show transformers encode dependency and constituency information, but causality is debated).

## 6. Open Problems

- **Low-resource morphology**: agglutinative and templatic languages still lack robust analyzers at scale.
- **Non-projectivity and free word order**: cross-linguistically common; graph-based parsers handle but training data remains thin.
- **Robustness**: parsers degrade on noisy text (social media, ASR output, code-switched speech).
- **Interpretability**: neural parsers are accurate but opaque; extracting explicit grammatical knowledge is hard.
- **Theory-agnostic parsing**: reconciling constituency and dependency views — UD increasingly treats them as convertible projections of the same structure.

## 7. Summary

Morphology and syntax are the structural backbone of language: morphology builds words from morphemes across wildly different typologies, and syntax builds sentences through constituency and dependency structures riddled with ambiguity. Computational approaches evolved from hand-written rules through statistical models (PCFGs, transition parsers, biaffine graphs) to neural architectures achieving near-human accuracy on major treebanks. The remaining challenges — low-resource languages, noisy text, interpretability, and the theory–practice gap — define the current research frontier at this layer of language.

## 8. Deep Dive: Transition-Based Dependency Parsing in Detail

### 8.1 The arc-standard machine

Arc-standard parsing is the dominant transition-based algorithm because it is simple, correct, and fast. The parser state is a triple (S, B, A):

- **S** — stack of already-attached tokens (initially contains a ROOT symbol).
- **B** — buffer of remaining input tokens.
- **A** — set of arcs built so far.

Four actions:

| Action | Precondition | Effect |
|--------|-------------|--------|
| SHIFT | buffer nonempty | move B[0] to top of S |
| LEFT-ARC(l) | \|S\| ≥ 2 | add arc top(S)→second(S) labeled l; pop second(S) |
| RIGHT-ARC(l) | \|S\| ≥ 2 | add arc second(S)→top(S) labeled l; pop top(S) |
| FINISH | buffer empty, \|S\| = 1 | terminate |

For the sentence "Dogs chase cats" (correct parse: chase→root, dogs→nsubj, cats→obj), a valid sequence is:

1. SHIFT "Dogs" — S=[ROOT, Dogs], B=[chase, cats]
2. SHIFT "chase" — S=[ROOT, Dogs, chase]
3. LEFT-ARC(nsubj): Dogs→chase, pop Dogs — S=[ROOT, chase]
4. SHIFT "cats" — S=[ROOT, chase, cats]
5. RIGHT-ARC(obj): chase→cats, pop cats — S=[ROOT, chase]
6. FINISH — wait, chase still needs to attach to ROOT: LEFT-ARC(root) then FINISH.

Each step is O(1); parsing n tokens takes O(n) actions. The neural model scores each action with a classifier over the top-of-stack and buffer-head representations — typically a BiLSTM or transformer encoder producing contextual embeddings hᵢ, then an MLP scoring the four actions (or 2n+2 actions for arc-eager variants that attach without shifting).

### 8.2 Why transition-based won on speed

- **Linear time**: O(n) actions regardless of ambiguity — no chart, no exhaustive search.
2. **Incremental**: can process streaming input token-by-token.
3. **Easy batching**: pad sequences, run the whole batch through the encoder once, decode actions in lockstep.
4. **Memory efficient**: O(n) stack, no O(n²) chart.

The trade-off: transition-based parsers are **projective by construction** in arc-standard form — they cannot produce crossing dependencies without extensions (arc-swapping, swap-based algorithms like Covington non-projective variants). Graph-based parsers handle non-projectivity natively via global scoring + MST decoding.

### 8.3 The biaffine graph parser

Dozat & Manning (2017) score every possible dependency arc independently using a biaffine attention layer:

score(i→j) = hᵢᵀ W hⱼ + b

where hᵢ, hⱼ are contextual token representations (from a BiLSTM or transformer encoder), W is a learned matrix (often decomposed as W = U·Vᵀ for efficiency), and b is a bias. A second biaffine layer scores arc labels. Decoding finds the maximum-scoring **projective** tree via the Chu-Liu/Edmonds maximum spanning arborescence algorithm — O(n²) in practice with good constants. For non-projective trees, the MST is not guaranteed; approximate decoding or the "second-order" / "higher-order" variants improve this. State-of-the-art parsers (e.g., Stanza's biaffine, Trankit's) achieve ~97–98% LAS on UD_English-EWT.

### 8.4 Projectivity explained

A dependency tree is **projective** if every arc's subtree forms a contiguous span of the sentence — no arc "jumps over" another without including it. English is ~98% projective; German, Czech, and Dutch have substantial non-projective rates (center-embedded clauses, extraposition). Arc-standard parsers are projective by construction; graph parsers handle non-projective naturally via MST over the full arc set. The MST finds the globally best tree (projective or not) — in practice, MST trees are projective ~99% of the time on English anyway.

## 9. Deep Dive: Morphological Analysis as Sequence Tagging

### 9.1 The tagging formulation

Treat morphological analysis as token classification: each input token gets a label = lemma + morphological features. For "running" → label could be `run+V+PRS+PART+SG` or the pipeline decomposes into three subtasks (lemma, POS, feats) with separate classifiers. Modern implementations:

- **BiLSTM-CRF**: character-level CNN or BiLSTM over characters → word representation; word-level BiLSTM → contextual features; linear-CRF decoder enforcing label-sequence constraints (e.g., feature bundles must be coherent). This was the standard from ~2016–2020 (the "Stanford tagger" lineage).
- **Transformer + linear head**: encoder (BERT/mBERT for multilingual) → per-token softmax over morphological labels. Simpler, benefits from pretraining; standard in Stanza, UDPipe 2.0.
- **Seq2seq transducers**: for generation (lemma+feats → surface form), an encoder-decoder model trained on aligned pairs; useful for low-resource languages where tagging data is thin.

### 9.2 Multi-task learning across morphology and syntax

State-of-the-art pipelines (Stanza, UDPipe 2.0, Trankit) train a single transformer encoder multi-task: POS tagging, morphological features, lemma prediction, dependency parsing, and sometimes NER jointly. The shared encoder learns representations useful across tasks; per-task heads are cheap linear layers. This is the dominant modern architecture and explains why "just run the pipeline" beats assembling separate analyzers.

### 9.3 Low-resource morphology strategies

For languages with <1k annotated sentences:

- **Cross-lingual transfer**: train on related/high-resource languages, transfer via shared subword embeddings or multilingual encoders (mBERT, XLM-R).
- **Unsupervised morphological induction**: Morfessor, Morfessor 2.0, and seq2seq models trained on raw text to discover morpheme boundaries.
- **FST bootstrapping**: a small hand-built FST generator + neural disambiguator.
- **Self-training**: pseudo-label raw text with a weak model, retrain on the expanded set.

## 10. Deep Dive: Agreement and Long-Distance Dependencies

### 10.1 Agreement phenomena

Agreement is the spread of grammatical features between words:

- **Subject-verb**: English present-tense -s marks 3rd singular ("he walks"); past tense has no agreement. German marks person/number/gender more richly.
- **Noun-adjective**: Romance/Germanic adjectives agree in gender/number/case with nouns ("petit chat" / "petite chatte" / "petits chats").
- **Polypersonal agreement**: many languages mark subject AND object on the verb (Basque, Algonquian) — one verb form encodes multiple arguments.
- **Long-distance agreement**: verbs agree with subjects separated by clauses ("The men who the women saw *were* tall" — "were" agrees with "men" not "women").

Computationally, agreement is a **feature-copying** phenomenon: the model must propagate features across arbitrary distances. Transformers handle this via attention — subject and verb tokens attend to each other regardless of distance — but errors concentrate on long-distance cases in low-resource languages.

### 10.2 Long-distance dependencies beyond agreement

- **Wh-movement**: "Who did you say you saw __?" — "who" is object of "saw" three clauses away.
- **Topicalization**: "That movie, I really liked __."
- **Ellipsis**: "John ate, and Mary did __ too." — the elided VP must be reconstructed from context.
- **Control/raising**: "John tried to leave" — "John" is subject of both "tried" and "leave" semantically, though only syntactically subject of "tried."

These are the constructions where sequence models struggle most because they require **structure-aware** reasoning. Explicit parsers handle them better because the tree structure encodes the dependency directly; LLMs handle them via learned patterns but fail systematically on novel combinations.

## 11. Deep Dive: Ambiguity Resolution in Practice

### 11.1 Lexical ambiguity (word sense)

"I saw the bank." — financial institution or riverbank? POS tagging helps ("bank" as noun in both cases doesn't disambiguate); word sense disambiguation (WSD) requires context. Modern approach: contextual embeddings + classifier, or just let the LM's next-token prediction implicitly resolve via the following words.

### 11.2 Structural ambiguity

"The horse raced past the barn fell." — garden-path: first parse "the horse raced past the barn" as a complete sentence, then "fell" is unexpected. Humans get garden-pathed too; parsers recover via reanalysis. "I saw the man with the telescope" — PP-attachment: does "with the telescope" modify "saw" (I used a telescope) or "man" (the man had a telescope)? Selectional preferences (telescope→seeing verb) and corpus statistics resolve most cases.

### 11.3 Quantifier scope

"Every student read a book." — ∀x∃y or ∃y∀x? Syntax alone is ambiguous; semantics and pragmatics resolve (usually ∀x∃y for this sentence, but context can flip it). Neural models learn typical scope preferences but fail on marked cases.

## 12. Deep Dive: Exercises

1. **Transition parsing trace.** Given the arc-standard algorithm, write the action sequence for "The cat sat." Show every stack state and arc created. Then try "The cat that the dog chased slept" — where does the algorithm need LEFT-ARC vs RIGHT-ARC?

2. **Projectivity check.** For the sentence "The man who the woman saw left," identify whether the dependency arc woman→saw creates a non-projective tree. Draw the tree and check the projectivity criterion.

3. **Morphological segmentation.** Segment the Turkish word "evlerinizden" (from your houses) into morphemes. Compare with the Finnish equivalent "taloistasi" — how does agglutination differ between the two?

4. **Biaffine scoring.** Given token representations h₁, h₂, h₃ (each a 4-dim vector) and a learned weight matrix W (4×4), compute scores for all possible arcs i→j. Which arc does the MST select if we also have bias b = 0.1 for all arcs?

5. **Ambiguity enumeration.** For "old men and women," enumerate all constituent structures consistent with English syntax. How many readings does coordination scope create? Which does a PCFG prefer and why?

## 13. Deep Dive: Real-World Parser Systems

| System | Architecture | Language | Notes |
|--------|-------------|----------|-------|
| **spaCy** | Transition-based (arc-eager) + CNN/transformer encoder | 70+ | Industrial standard; fast, accurate enough for production; `en_core_web_trf` uses RoBERTa |
| **Stanza** | Biaffine graph + BiLSTM/transformer | 70+ | UD-native; multi-task (POS, morph, lemma, deps, NER); Python-first |
| **UDPipe 2.0** | Biaffine + transformer | 100+ | UDPipe models per treebank; fast C++ core |
| **Trankit** | Biaffine + XLM-R | 100+ | Transformer-based; strong on low-resource via multilingual pretraining |
| **CoreNLP** | Transition-based + neural | English-centric | Java; still used in academic pipelines; constituency + dependency |
| **Berkeley Neural Parser** | Span-based constituency | English | SOTA-ish on PTB; not dependency |
| **LALR/CFG parsers** | Earley/CKY variants | Any with grammar | Used where explicit grammar required (DSLs, formal verification) |

For most production NLP, **spaCy or Stanza** is the right choice — both are pip-installable, fast enough for batch processing, and handle the full pipeline (tokenize → POS → morph → lemma → deps → NER) in one call.
