---
id: nlp-02
title: "Text Processing: Tokenization, Normalization, and Preprocessing Pipelines"
domain: natural_language_processing
subdomain: text_processing
abstract: "Text processing is the layer of NLP that converts raw character streams into structured units suitable for downstream analysis. This treatise examines tokenization (whitespace, rule-based, subword, and learned approaches), normalization (case folding, Unicode handling, stemming and lemmatization), sentence and paragraph segmentation, encoding (UTF-8, byte-level models), and the engineering of preprocessing pipelines — including why 'raw' input is never truly raw, the trade-offs between aggressive normalization and information preservation, and how modern language models have shifted the boundary of what preprocessing is necessary."
keywords: [tokenization, normalization, stemming, lemmatization, Unicode, byte-level BPE, sentence segmentation, preprocessing pipeline, subword tokenization]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [Jurafsky & Martin SLP 3rd ed. ch. 2-3, Manning & Schutze ch. 2, Kudo & Richardson 2018 SentencePiece, Sennrich et al. 2016 BPE, Unicode Standard, ICU documentation]
evidence_class: widely_accepted_practice
related: [nlp-01, nlp-05, nlp-14]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/02_text_processing.md
document_type: document
last_reviewed: 2026-11-24
---

# Text Processing: Tokenization, Normalization, and Preprocessing Pipelines



## 1. Why Text Processing Is Non-Trivial

Natural language arrives as bytes — sequences of characters in some encoding — and almost every NLP system needs it as *units*: words, sentences, or subword tokens. The conversion is deceptively hard because writing systems differ fundamentally. English separates words with spaces; Chinese, Japanese, and Thai do not; Arabic script connects letters within words; emoji and combining marks break naive character assumptions; and even English 'words' are contested — is "don't" one word or two? Is "New York" one entity? The preprocessing layer encodes every linguistic and engineering decision that follows, so errors here propagate irreversibly downstream.

A useful framing: preprocessing is a **lossy compression with explicit trade-offs**. Every normalization step discards information (case, original spelling, punctuation) in exchange for generalization (matching "The" and "the" to one vocabulary entry). The art is choosing which information to keep, which to discard, and which to preserve in parallel channels (e.g., keep original tokens alongside normalized ones).

## 2. Character Encoding

Before tokenization comes encoding. Unicode assigns code points to characters; UTF-8 is the dominant on-the-wire encoding, using 1–4 bytes per code point. Key practical points:

- **NFC vs. NFD normalization**: Unicode permits multiple byte sequences for visually identical text (e.g., "é" as one code point U+00E9 vs. "e" + combining acute U+0301). NFC composes; NFD decomposes. Failing to normalize means "café" written two ways won't match in a vocabulary. NFC is the usual recommendation for NLP.
- **Byte-level fallback**: modern tokenizers (GPT-2's byte-level BPE, SentencePiece) operate on UTF-8 bytes, guaranteeing no out-of-vocabulary characters — any Unicode string decomposes into bytes that the model can represent.
- **Invalid UTF-8 and mojibake**: scraped web text frequently contains encoding errors; a robust pipeline detects and repairs (e.g., ftfy library) or replaces invalid sequences.

## 3. Tokenization

### 3.1 What a token is

Linguists distinguish orthographic words (space-delimited), morphological words (stem + affixes), and lexemes (dictionary headwords). NLP tokenizers historically approximated 'words' via whitespace plus punctuation rules, but that approximation fails across languages and registers. Modern systems increasingly use **subword tokens** — units between characters and words.

### 3.2 Word-level tokenization

The classical approach: split on whitespace, then separate punctuation. English tokenizers (NLTK, spaCy, Stanford CoreNLP) implement rule sets handling contractions ("don't" → "do" + "n't"), hyphens, decimals, URLs, and abbreviations ("Mr."). spaCy's tokenizer is a learned/rule hybrid trained on treebank conventions. Word-level vocabularies suffer from open-vocabulary problems: rare words, typos, and morphological variants each need entries.

### 3.3 Subword tokenization

Subword methods solve the open-vocabulary problem by segmenting words into pieces drawn from a fixed vocabulary of ~8k–256k units:

- **Byte-Pair Encoding (BPE)**: iteratively merge the most frequent adjacent symbol pairs in a corpus. Original algorithm (Gage 1994); popularized for NMT by Sennrich et al. (2016). GPT-2/3/4 and RoBERTa use byte-level BPE.
- **WordPiece**: like BPE but merges by maximizing likelihood under a language model rather than frequency — used by BERT and DistilBERT.
- **Unigram Language Model (ULM)**: SentencePiece's alternative — start with all substrings, iteratively prune to maximize corpus likelihood; used by T5, ALBERT, XLNet, mT5.
- **SentencePiece** (Kudo & Richardson 2018): treats the input as a raw character stream (whitespace-agnostic, directly encodable as a single sequence), essential for languages without spaces — it learns its own word-boundary marker ('▁'). This is why mT5/mT0 handle Japanese and Thai natively.

Subword trade-offs: smaller vocabularies → longer sequences (more compute) but better morphology generalization; larger vocabularies → shorter sequences, weaker rare-word handling. Typical modern vocabularies: BERT 30k WordPieces, GPT-4o ~200k, LLaMA-3 128k.

### 3.4 Character-level and byte-level

Character/byte-level models skip subword tokenization entirely — every character or byte is a token. This eliminates OOV completely and handles any script, but sequences become very long (bytes ×4 for CJK in UTF-8) and the model must learn morphology from scratch. ByT5 and CANINE explored byte-level transformers; ByT5 shows strong multilingual robustness at higher compute cost. Modern LLMs keep byte-level *input encoding* (so no OOV at the byte layer) but then apply subword merges.

### 3.5 Language-specific segmentation

For scripts without whitespace:

- **Chinese**: word segmentation is itself a tagging task (characters → word spans). Tools: jieba (dictionary + dynamic programming), pkuseg, LTP, and neural segmenters. Ambiguity is real: "" can segment two ways.
- **Japanese**: morphological analysis bundles segmentation with POS tagging — MeCab, Janome, Sudachi, fugashi/unidic, and KyTea use dictionary + Viterbi/CRF-style decoding.
- **Thai**: dictionary-max-match plus learned models (newmm, deepcut).
- **Korean**: spaces exist between eojeol (word-like units) but morphological analysis within them is needed.

Multilingual pipelines often sidestep explicit segmentation via SentencePiece's learned boundaries, though dedicated segmenters still win on precision tasks.

## 4. Sentence and Discourse Segmentation

Sentence segmentation (sentencization) matters because many downstream components operate per sentence: parsers, NER, some classifiers.

- **Rule-based**: split on terminal punctuation followed by whitespace + capital letter. Fails on abbreviations ("Mr.", "e.g."), decimals ("3.14"), ellipses, and quotes.
- **Statistical/learned**: train a classifier on punctuation + capitalization + length features; tools like spaCy's sentencizer and NLTK's Punkt (unsupervised, learns abbreviation types from corpus statistics) handle most cases. Punkt is still widely used.
- **Paragraph/topic segmentation**: TextTiling (lexical-cohesion-based), C99, and neural discourse segmenters detect topic shifts — used in summarization and IR.

Discourse-level units — utterances, turns, documents — are defined by the application (chat turns, paragraphs, sections).

## 5. Normalization and Stemming

### 5.1 Case and whitespace

Case folding: lowercasing helps matching but destroys information (proper nouns, sentence starts). Strategies: aggressive lowercase for retrieval/classification; preserve case for NER/QA. Whitespace normalization (collapse runs, strip) is nearly universal.

### 5.2 Punctuation and numbers

Punctuation stripping removes signal for sentiment ("!!!", "?!") and syntax. Better practice: map punctuation to tokens rather than delete ("!" → `<EXCL>`), preserving it as a feature. Numbers: normalize digits ("1,000" → `1000`), handle dates/ordinals; some systems replace all numbers with a placeholder for privacy or generalization.

### 5.3 Stemming and lemmatization

Both reduce inflected forms to a canonical stem:

- **Stemming** applies suffix-stripping rules without dictionary lookup. The Porter stemmer (1980) and its faster Snowball successor (used in NLTK, spaCy, Elasticsearch) work well for English IR but produce non-words ("running" → "run", but "university" → "univers" — actually "univers" stems poorly) and don't transfer well across languages.
- **Lemmatization** uses a morphological analyzer + dictionary to produce real lexemes: "better" → "good", "was" → "be", "mice" → "mouse". Requires POS context ("saw" noun vs. verb). spaCy, NLTK WordNet lemmatizer, and Stanford lemmatizer implement this; many languages have dedicated analyzers (morfologik, pymorphy2 for Russian, MeCab+UniDic for Japanese).
- **Choice matters**: IR systems historically lemmatized/stemmed to match variants; modern dense retrievers and LLMs mostly skip this — subwords already absorb morphology and embeddings capture variant similarity.

### 5.4 Other normalizations

- **Spelling correction**: noisy-channel models (Kernighan et al. 1990; brills's classifier; SymSpell for speed; neural seq2seq correctors). Important for search-as-you-type, ASR output, OCR.
- **Text canonicalization**: Unicode confusable folding ("l" with Cyrillic ''), leetspeak normalization, HTML/markup stripping.
- **Code-switching**: mixed-language text needs language identification first (fastText LID, CLD3, langdetect).

## 6. Pipeline Engineering

A modern preprocessing pipeline typically:

1. Decode bytes → Unicode (UTF-8, with error handling).
2. Unicode-normalize (NFC) and optionally fold confusables.
3. Language identification (if multilingual input).
4. Tokenize (whitespace+rules or learned subword tokenizer; explicit segmenters where needed).
5. Normalize selectively (lowercase, punctuation mapping, digit handling) based on task.
6. Lemmatize/stem only if the model requires it (legacy IR/classical ML; usually skip for transformers).
7. Encode to IDs via vocabulary lookup, handling rare/subword fallback.

Key engineering principles: **idempotence** (same input → same output), **reversibility where needed** (keep offsets/mappings to original text — spaCy's token attributes and most tokenizers' offset mappings enable highlighting spans back in raw text), and **task-conditional normalization** (NER wants case; sentiment may want punctuation tokens; MT wants faithful surface forms).

## 7. The LLM Shift

Pretrained language models have compressed the traditional pipeline: byte-level tokenizers eliminate OOV; subword vocabularies subsume stemming; context resolves most ambiguity; instruction-tuned models accept raw text directly. Remaining preprocessing is mostly *output-side* — parsing model responses, extracting structured fields, validating JSON — plus domain-specific cleaning (HTML boilerplate removal, deduplication). The frontier has moved from "how do we tokenize" to "what do we feed the model and how do we verify what it produced."

## 8. Open Problems

- **Tokenization fairness**: studies (e.g., Petrov et al., 2023) show subword tokenizers fragment non-English and low-resource text more, causing worse performance per compute — a real equity issue in multilingual deployment.
- **Meaningful units**: whether 'words' or 'subwords' are the right inductive bias remains unsettled; character-level and byte-level models challenge the assumption entirely.
- **Streaming/low-latency**: incremental tokenization for real-time ASR/LLM serving requires tokenizer state machines.
- **Personalized/messy text**: social media, chat, and clinical text violate every orthographic assumption; dedicated normalizers still help.

## 9. Summary

Text processing is the unglamorous foundation of NLP: encoding, tokenization, segmentation, and normalization determine what information survives to reach the model. The field has evolved from hand-written rules through statistical segmentation to learned subword tokenizers, and is now being reshaped by byte-level models and LLMs that consume rawer input. Mastery of this layer — including its trade-offs and failure modes — remains essential for building reliable systems.

## 10. Deep Dive: BPE Algorithm Step by Step

Byte-Pair Encoding is simple enough to implement in an afternoon, yet subtle enough that details matter. Here is the full algorithm on a toy corpus.

### 10.1 The merge procedure

Given a corpus, first represent each word as a sequence of its characters (or bytes, for byte-level BPE). For "low" occurrences, count every adjacent pair. The merge step:

1. Initialize vocabulary V with all base symbols (bytes or characters) plus an end-of-word marker (</w> in the original Sennrich formulation; SentencePiece uses ▁).
2. Repeat until vocabulary size reaches the target (e.g., 32,000–256,000):
   a. Count frequencies of all adjacent symbol pairs in the *current segmentation* of the corpus.
   b. Select the most frequent pair (ties broken deterministically).
   c. Merge all occurrences of that pair into a new symbol; add it to V.

Example on corpus {"low lower lowest newer wider", each counted once}:

- Pairs: (l,o)×3... actually let's count: "low"→l-o-w; "lower"→l-o-w-e-r; "lowest"→l-o-w-e-s-t; "newer"→n-e-w-e-r; "wider"→w-i-d-e-r. Most frequent pair: (l,o) appears in low, lower, lowest = 3; (e,r) in lower, newer, wider = 3. Say we merge (l,o)→"lo": corpus becomes lo-w, lo-w-e-r, lo-w-e-s-t, n-e-w-e-r, w-i-d-e-r.
- Next most frequent: (w,e) appears in lower, lowest, newer = 3 → merge "we".
- Then (e,r) = 3 → "er". Now: lo-w, lo-w-er, lo-w-e-s-t... continuing, merges like "lo"+"w"→"low" eventually form because the whole "low" prefix is shared by three words.

The result is a vocabulary where frequent subwords ("low", "new", "ing") are single tokens and rare material stays split. Encoding a new string applies the learned merges in rank order — deterministic and fast.

### 10.2 Why BPE works linguistically

BPE approximates **morphological productivity**: morphemes that co-occur frequently across word forms ("un", "ing", "tion", "ed") get merged because they appear as frequent adjacent pairs in many different words. It also captures frequent spelling patterns and character n-grams that correlate with phonology and orthography. But BPE knows nothing about meaning — "cat" and "cats" may share "cat"+"s" tokens by luck of frequency, while morphologically real but rare splits may be missed. Unigram LM tokenization (SentencePiece) partially addresses this by optimizing corpus likelihood rather than raw frequency, which tends to produce more balanced segmentations.

### 10.3 Byte-level BPE specifics

GPT-2 introduced byte-level BPE: the alphabet is the 256 UTF-8 bytes, mapped to printable characters via a reversible transformation, so *any* byte sequence is representable. This eliminates the unknown-token problem entirely — even adversarial or corrupted input is tokenizable — at the cost of longer sequences for non-ASCII text (CJK characters often take 3+ tokens each in UTF-8). Sequence length is a direct compute cost: transformer attention scales ~quadratically with sequence length in compute, so tokenization efficiency has real economic impact. A recent strand of work ("superBPE" style research, and tokenizer-free models like ByT5, MegaByte, MambaByte) explores skipping the subword layer entirely.

## 11. Deep Dive: Tokenizer Fairness — The Petrov et al. Finding

A 2023 study (Petrov et al., "Language Model Tokenizers Introduce Unfairness Between Languages") measured how many tokens different languages need to express the same content. Findings:

- English is the most token-efficient language in mainstream vocabularies; languages like Thai, Telugu, and Amharic may need **several times more tokens** for equivalent text.
- Because transformer compute scales with token count, non-English users pay more per request for equivalent service, and context windows effectively shrink.
- The effect compounds: lower-resource languages have less training data AND higher tokenization cost — a double penalty.

Mitigations in practice: larger vocabularies (LLaMA-3's 128k, GPT-4o's ~200k tokenizers improved multilingual efficiency), tokenizer training with multilingual balancing, and byte-level fallbacks ensuring no OOV. SentencePiece-based models (T5, mT5) handle Japanese/Chinese better than early GPT tokenizers because they learned boundaries over raw character streams rather than relying on whitespace.

## 12. Deep Dive: Normalization Decisions by Task

The same raw text deserves different preprocessing per downstream task. Concrete decision table:

| Task | Lowercase? | Keep punctuation? | Lemmatize? | Why |
|------|-----------|-------------------|------------|-----|
| Sentiment analysis | Usually yes | Map to tokens (not delete) | No | "!!!" and "?" carry sentiment signal; case rarely matters |
| NER | **No** — preserve | Strip or separate | No | "Apple" (company) vs "apple" (fruit) is a case distinction |
| Information retrieval (BM25) | Yes | Strip | Yes (stem/lemma) | Matching variants matters more than precision |
| Machine translation | No | Keep | No | Output must be fluent surface forms; source fidelity matters |
| Parsing | No | Strip to tokens | Sometimes | Parser needs POS context; punctuation mostly irrelevant |
| LLM prompting | No | Keep | No | Modern LLMs consume raw text; only domain boilerplate removal needed |
| Clinical/PII pipelines | Case-preserving | Keep | No | De-identification requires exact surface spans |

The general principle: **preserve information the task might need, discard only what is provably irrelevant, and never destructively transform before storing offsets.** spaCy's design embodies this — tokens keep `text`, `lower_`, `norm`, `lemma_`, `pos_` as separate attributes, so downstream consumers choose which layer to use.

## 13. Deep Dive: Sentence Segmentation Algorithms

### 13.1 Punkt in detail

Punkt (Kiss & Strunk, 2006) is unsupervised — it learns abbreviation types and sentence-break statistics from raw text without annotation. Its algorithm:

1. **Tokenize** into words + punctuation candidates.
2. **Type orthography**: classify tokens as words, sentence-final punctuation, abbreviations, ellipses, etc., using orthographic heuristics (all-caps, periods, internal periods like "e.g.").
3. **Learn abbreviation types**: tokens followed by periods that appear in non-sentence-final positions frequently are marked as abbreviations ("Mr.", "Dr.", "Inc.").
4. **Collocation statistics**: compute P(next token is capitalized | current token ends sentence) vs. continuation, using corpus counts — the "sentential" vs. "non-sentential" period distinction.
5. **Decode**: Viterbi-style pass picks break points maximizing the orthographic + collocation score.

Punkt remains the default in NLTK and handles most English text well; it fails on heavy abbreviation use, all-caps text, and languages with different punctuation conventions.

### 13.2 Learned segmenters

Modern toolkits (spaCy, Stanza, UDPipe) train supervised sentence boundary detectors — typically token classification with features (punctuation type, capitalization, token length, prefix/suffix). Stanza's segmenter uses a BiLSTM-CRF; spaCy trains a CNN tagger. Supervised models beat Punkt on messy text but need per-language training data. For documents, **paragraph-level** structure is usually taken from markup (newlines, HTML blocks) rather than inferred.

## 14. Deep Dive: Pipeline Engineering Patterns

### 14.1 Idempotence and reversibility

Two invariants every production pipeline should satisfy:

- **Idempotence**: f(f(x)) = f(x). If you run the pipeline twice on its own output, nothing changes. This matters for retries, distributed processing, and testing. Violations arise from non-idempotent steps like repeated stemming applied to already-stemmed text.
- **Reversibility (span alignment)**: every transformation should preserve a mapping to character offsets in the original input. Tokenizers expose `offset_mapping` (HuggingFace tokenizers return `(start, end)` per token); spaCy exposes `token.idx`. This enables highlighting model outputs back in raw text — essential for citation, auditing, and UI. If your pipeline destroys offsets (e.g., aggressive normalization without storing originals), downstream alignment becomes guesswork.

### 14.2 Schema design

A robust text-processing output schema looks like:

```
{
  "text": "original surface form",
  "tokens": [{"text": "...", "start": 0, "end": 5, "lemma": "...", "pos": "...", "norm": "..."}],
  "sentences": [{"start_token": 0, "end_token": 12}],
  "language": "en",
  "metadata": {"source": "...", "encoding": "utf-8", "normalization": ["nfkc", "lowercase"]}
}
```

Keeping raw + processed versions side-by-side (the `text` vs. `norm` vs. `lemma` pattern) costs little storage and saves enormous debugging pain.

### 14.3 Streaming and incremental processing

For real-time ASR or LLM serving, tokenizers run incrementally — a tokenizer state machine consumes partial input and emits tokens as boundaries become unambiguous. SentencePiece's protobuf model and HuggingFace's `tokenizers` Rust core both support incremental encoding. The failure mode to avoid: a tokenizer that waits for the full input before emitting anything introduces latency proportional to document length; incremental designs emit per-sentence or per-N-token.

## 15. Deep Dive: Exercises

1. **Implement unigram tokenization.** Write a Python function implementing the unigram (SentencePiece-style) pruning algorithm on a toy corpus of 10 sentences. Compare its segmentation to BPE on the same data — where do they differ and why?

2. **Punkt by hand.** Take the sentence "Dr. Smith paid $3.14 for the e.g. rare book. It was old." Walk through how Punkt would classify each punctuation mark and where it might err.

3. **Normalization audit.** For a medical discharge summary, list which normalizations are safe (lowercase for search index) and which are forbidden (case-folding before NER, stemming before de-identification). Justify each.

4. **Tokenizer math.** A 100-word English sentence averages ~1.3 tokens/word with a 32k BPE vocab; the same sentence in Telugu needs ~3 tokens/word. Compute the attention-cost ratio if attention scales quadratically with sequence length.

5. **Offset mapping.** Given input "Hello,  WORLD!" and a pipeline that lowercases and collapses whitespace, compute the offset map from normalized tokens back to original character positions. What data structure makes this efficient?

## 16. Deep Dive: Common Failure Modes

- **Emoji and ZWJ sequences**: "👨‍👩‍👧‍👦" is multiple code points joined by zero-width joiners; naive per-character tokenization fragments it. NFC does not compose ZWJ sequences — only grapheme-cluster libraries (regex `\X`, ICU BreakIterator) handle them correctly.
- **Combining marks**: "café" (NFC) vs. "café" (NFD) differ byte-wise; missing NFC normalization causes duplicate vocabulary entries and failed matches.
- **Right-to-left text**: Arabic/Hebrew require bidi handling; tokenizers treat logical order while renderers need visual order — preprocessing must preserve logical order and let the UI layer handle display.
- **Numbers and dates**: "1,000" vs. "1000" vs. "1 000" (French thousands separator) — normalizing numbers requires locale awareness.
- **URLs and emails**: "john@example.com" is one token orthographically but three words semantically; most pipelines protect them with placeholder tokens or dedicated NER.
- **Mojibake**: UTF-8 bytes decoded as Latin-1 produce "Ã©" for "é"; detection requires heuristic scans (ftfy, charset detection) before normalization.
