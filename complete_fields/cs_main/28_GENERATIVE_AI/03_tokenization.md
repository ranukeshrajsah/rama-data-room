---
id: tokenization
title: "Tokenization: From Characters to Subwords in Language Models"
domain: generative_ai
subdomain: foundations
abstract: "A detailed treatise on tokenization: why tokenization matters, subword algorithms (BPE, WordPiece, SentencePiece, Unigram), vocabulary design, and the impact of tokenization on model performance and fairness."
keywords: ["tokenization", "BPE", "WordPiece", "SentencePiece", "subword", "vocabulary", "byte pair encoding"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Sennrich, R., Haddow, B., & Birch, A. (2016). Neural machine translation of rare words with subword units. ACL 2016."
  - "Kudo, T. & Richardson, J. (2018). SentencePiece: A simple and language independent subword tokenizer. EMNLP 2018."
  - "Radford, A. et al. (2019). Language models are unsupervised multitask learners. OpenAI technical report."
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/03_tokenization.md
document_type: document
last_reviewed: 2026-11-25
---

# Tokenization

## Why tokenize?

Neural networks process numerical vectors, not raw text. **Tokenization** converts text into discrete units (tokens) that can be embedded and processed.

### Tokenization choices

- **Characters**: smallest units — huge vocabulary issues resolved but sequences very long.
- **Words**: natural units — vocabulary too large, out-of-vocabulary (OOV) problem.
- **Subwords**: balance between words and characters — handles rare words, morphology.

Modern LLMs use **subword tokenization** — vocabulary of ~30k-200k tokens covering common words and subword units.

## Subword algorithms

### Byte Pair Encoding (BPE)

Sennrich et al. (2016): iteratively merge most frequent character pairs.

**Algorithm**:
1. Start with character vocabulary.
2. Count all adjacent pairs in corpus.
3. Merge most frequent pair into new token.
4. Repeat until vocabulary size reached.

**Example**: "low" appears often → merge "l"+"o" → "lo", then "lo"+"w" → "low".

**Advantages**: simple, effective, handles rare words via subwords.
**Disadvantages**: greedy (may not be optimal), corpus-dependent.

### WordPiece

Used in BERT: like BPE but uses likelihood-based merging criterion instead of frequency.

**Algorithm**: merge pair that maximizes likelihood of training data under language model.

### SentencePiece

Kudo & Richardson (2018): language-independent tokenizer:
- Treats input as raw sentence (no pre-tokenization).
- Supports BPE and Unigram algorithms.
- Works for any language, including those without whitespace.

Used in T5, XLNet, ALBERT.

### Unigram LM

Kudo (2018): probabilistic tokenization:
- Start with large vocabulary of substrings.
- Iteratively remove tokens to maximize likelihood.
- Sample tokenization during training (regularization).

Used in T5, mT5.

### Byte-level BPE (GPT-2/3/4)

Radford et al. (2019): BPE on UTF-8 bytes — guarantees no OOV, handles any text.

**Advantages**: no OOV, handles emojis/code/rare characters.
**Disadvantages**: longer sequences (bytes → tokens), may split words awkwardly.

## Vocabulary design

### Vocabulary size tradeoffs

- **Small vocabulary** (10k-30k): shorter sequences? No — longer sequences (more tokens per word), faster training, less memory.
- **Large vocabulary** (50k-200k): shorter sequences, better representation of rare words, more memory/compute for embeddings.

Modern LLMs: 32k-200k tokens (GPT-4 ~100k, LLaMA ~32k).

### Special tokens

Reserved tokens for model control:
- `[PAD]`: padding to fixed length.
- `[BOS]`/`[EOS]`: beginning/end of sequence.
- `[UNK]`: unknown token (rare with byte-level).
- `[SEP]`: separator (BERT).
- `[CLS]`/`[MASK]`: BERT-specific.

### Tokenizer artifacts

Tokenization creates artifacts:
- "unbelievable" → "un", "belie", "vable" — model must learn composition.
- Numbers, punctuation may be split oddly.
- Non-English languages may be underrepresented.

## Impact on model performance

### Sequence length

Tokenization determines sequence length — affects compute (`O(n²)` for attention) and context window.

### Rare words

Subword tokenization handles rare words — model sees subword units, composes meaning.

### Multilingual

Byte-level BPE handles any language but may be inefficient for non-English — multilingual tokenizers (mBERT, XLM-R) use larger vocabularies.

### Fairness

Tokenization can encode biases:
- Certain dialects/accents may tokenize differently.
- Non-English languages may have worse tokenization efficiency.
- Token-level processing may miss character-level patterns.

## Tokenization in practice

### Encoding/decoding

```
text → tokens → token IDs → model → token IDs → tokens → text
```

### Chat templates

LLMs use special tokens for conversation structure:

```
<|im_start|>user
Hello<|im_end|>
<|im_start|>assistant
Hi there!<|im_end|>
```

Different models use different chat formats — must match training format for best results.

### Token counting

Token count ≠ word count — affects API pricing (charged per token), context limits.

## Modern developments

### Token-free models

Research into models that don't require tokenization:
- **ByT5**: operates on bytes directly.
- **CANINE**: character-level with tokenization-free pretraining.
- **Charformer**: learns tokenization as part of model.

### Efficient tokenization

- **Tokenizers library** (HuggingFace): fast Rust-based tokenizers.
- **Streaming tokenization**: tokenize on-the-fly for large datasets.

## Evaluation

How to evaluate tokenizer quality?
- **Compression**: fewer tokens for same text = better.
- **Downstream performance**: model performance on tasks.
- **Fairness**: equal treatment across languages/dialects.
- **Speed**: tokenization speed matters for large-scale training.

## Historical context

- **1990s**: Word-level tokenization standard.
- **2012**: BPE for neural MT (Sennrich et al.).
- **2018**: WordPiece (BERT), SentencePiece.
- **2019**: Byte-level BPE (GPT-2) — becomes standard.
- **Present**: subword tokenization universal, token-free research ongoing.

## References within the treatise

Sennrich et al. (2016); Kudo & Richardson (2018); Radford et al. (2019); Kudo (2018) Unigram; Wu et al. (2016) Google NMT tokenizer; HuggingFace tokenizers documentation.

---

## BPE in full detail: algorithm and worked example

### The training algorithm

Byte Pair Encoding starts from the smallest units — in byte-level BPE, individual bytes (256 symbols); in character-level, characters. Given a corpus, count all adjacent symbol pairs, merge the most frequent pair into a new symbol, and repeat until the vocabulary reaches the target size `V`. Formally, if corpus symbols are a sequence over alphabet `Σ`, each iteration selects:

```
(a,b)* = argmax_{(a,b)} count(a·b in corpus)
V ← V ∪ {ab}
replace all occurrences of a·b with ab in the corpus
```

The merge list (ordered pairs → new token ID) is the trained artifact; encoding new text applies merges greedily by rank, and decoding is deterministic concatenation.

### Worked example

Corpus (pre-tokenized words with frequencies):

```
lower: 5, newer: 6, widest: 3, newerest: 2
```

Initialize the vocabulary as characters. Pair counts include `(e,r)` at high frequency. Iteration 1 merges `e r` → `er` (highest count). Iteration 2 merges `er s` → `ers`. Iteration 3 merges `i n` → `in`, then `er est` → `erest`, and so on. Final merges yield tokens like `low`, `er`, `est`, `new`, `wid`. Encoding "lower" applies merges in rank order — `l o w e r` decomposes as `low|er` or `l|ower` depending on merge order — illustrating that BPE is deterministic but not necessarily linguistically intuitive.

### Properties and quirks

- **Merge order matters**: encoding is a greedy application of ranked merges; the same string can segment differently across languages or registers.
- **Frequency bias**: common subwords dominate the vocabulary; rare strings fragment into many tokens.
- **No spaces**: GPT-style byte-level BPE encodes spaces as part of tokens (`Ġthe` in GPT-2 notation), so leading-space variants of words get separate token IDs — doubling effective vocabulary usage for common words.

## WordPiece vs. BPE vs. SentencePiece vs. Unigram

| Algorithm | Training signal | Encoding | Typical use |
|---|---|---|---|
| BPE | Merge frequency | Greedy rank-order merges | GPT family, RoBERTa |
| WordPiece | Maximize corpus likelihood of segmentation | Greedy longest-match with score | BERT, DistilBERT |
| SentencePiece (BPE mode) | Same as BPE | Language-independent, no pre-tokenization | T5, LLaMA, ALBERT |
| SentencePiece (Unigram mode) | Probabilistic LM over segmentations | Viterbi-best segmentation | ALBERT, some T5 variants |
| Byte-level | Raw bytes | Lossless by construction | GPT-2/3/4, LLaMA-3 |

**Key distinction**: BPE and WordPiece are deterministic merge/greedy schemes; Unigram treats segmentation as inference in a probabilistic model where each vocabulary item has a score `s(x) = log P(x)` and the best segmentation maximizes `Σ s(x_i)`. Unigram can represent segmentation ambiguity and supports **subword regularization**: sample segmentations during training for robustness.

## Vocabulary size: the real tradeoff

Vocabulary size `V` interacts with three quantities:

1. **Embedding parameters**: `V × d_model` for input + (tied or untied) output. For `d_model = 4096` and `V = 128k`, embeddings alone are ~1B parameters — significant for small models.
2. **Sequence length**: larger vocabularies produce shorter sequences (fewer tokens per word), reducing attention cost `O(T²)` and KV-cache memory, but each token is "harder" to predict (larger softmax).
3. **Per-token prediction difficulty**: the information content per token rises with vocab size; optimal `V` balances embedding cost against sequence-length savings. Empirically, frontier models moved from ~32k (GPT-2) to ~100k–256k (LLaMA-3, Qwen) as models grew.

Rule of thumb: `V ≈ 2^d` for byte-level `d`-bit granularity, but practical vocabularies are tuned on tokenizer fertility (tokens per word) benchmarks across target languages.

## Tokenization artifacts and fairness

- **Language inequality**: English text averages ~4 chars/token in English-trained tokenizers; the same model may need 2–3× more tokens for morphologically rich languages (Turkish, Finnish, Tamil) or low-resource scripts, inflating cost and degrading quality. This is a documented fairness concern.
- **Code and math**: whitespace-heavy or symbol-dense text tokenizes inefficiently; models trained on code-heavy corpora develop specialized token merges.
- **Numbers**: digit-level vs. multi-digit tokenization changes arithmetic ability; some tokenizers split every digit (better arithmetic), others merge digit runs.
- **Punctuation and emoji**: emoji and rare symbols may be split into byte sequences, producing many tokens.

### Measuring tokenizer quality

Standard metrics: **fertility** (tokens per word), **bytes per token**, **compression ratio** on held-out text, and downstream-task deltas when swapping tokenizers. A good multilingual tokenizer is evaluated on a *balanced* corpus, not English web text.

## Chat templates and special tokens

Modern LLMs don't just tokenize raw text — they tokenize a **serialized conversation**:

```
<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n
<|im_start|>user\nHello<|im_end|>\n
<|im_start|>assistant\nHi!<|im_end|>
```

Special tokens (`<|im_start|>`, `<|fim_prefix|>`) are reserved vocabulary entries never produced by BPE merges. The chat template is part of the model's contract: fine-tuning data must use the exact same serialization, or the model sees out-of-distribution tokens. Fill-in-the-middle (FIM) training uses `<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>` for code infilling.

## Token-free and alternative approaches

- **Character-level models**: avoid vocabulary entirely but require much longer sequences and more compute per character; historical char-RNNs showed viability at small scale but transformers made subword standard.
- **Byte-level transformers**: operate directly on bytes — maximally general, but sequence lengths grow ~4× vs. subword.
- **Token-free research** (patch-based or byte-level transformer variants) aims to remove the discrete vocabulary bottleneck; no dominant production alternative exists yet.

## Exercises

1. Implement BPE training on a toy corpus of 10 words; list the first 5 merges and show the final tokenization of two held-out words.
2. Compute the embedding parameter cost for vocabularies 32k vs. 128k at `d_model=4096` with tied vs. untied output heads.
3. Explain why a model trained primarily on English might need 3× more tokens to process the same content in Japanese, and what that implies for API pricing fairness.
4. Design an experiment measuring whether tokenizer fertility correlates with downstream accuracy on a multilingual benchmark.

## Further reading

Sennrich et al. (2016); Kudo & Richardson (2018); Radford et al. (2019); Kudo (2018) subword regularization; Rust et al. (2021) "How Good is Your Tokenizer?"; Petrov et al. (2023) tokenizer fertility studies.

## Deep dive: how modern tokenizers are actually built

### Byte-level BPE pipeline (GPT-2/3/4, LLaMA-3)

1. **Byte mapping**: all 256 byte values map to printable Unicode characters, so any byte sequence — including invalid UTF-8 fragments — round-trips losslessly. This is why byte-level tokenizers never produce `<unk>` tokens.
2. **Pre-tokenization regex**: a pattern (e.g., GPT-2's `'s|'t|'re|'ve|'m|'ll|'d| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+`) splits text into chunks *before* BPE runs. This prevents merges across word boundaries and keeps numbers/punctuation grouped — a crucial inductive bias.
3. **BPE training**: run merge iterations on the pre-tokenized corpus until `V` symbols exist.
4. **Special tokens**: appended at the end of the vocabulary (IDs `V-1`, `V-2`, ...) for chat markers, padding, EOS.

### SentencePiece specifics

SentencePiece treats the input as a raw sentence stream — no whitespace pre-tokenization — and escapes whitespace as `▁` (U+2581). This makes it language-agnostic: it works on Chinese, where "words" aren't space-delimited, as naturally as on English. Its unigram mode trains a token-level language model and prunes vocabulary by likelihood; BPE mode mirrors standard BPE.

### Worked comparison on the same string

Take `"unbelievable"`. A BPE tokenizer might produce `["un", "believ", "able"]`; WordPiece might prefer `["un", "##belie", "##vable"]` (note `##` marks continuation); a unigram tokenizer picks whichever segmentation has highest LM probability. Different choices change token count (cost), context window usage, and even model behavior — some models handle morphological decomposition better when subwords align with morphemes.

## The economics of tokenization

Tokenization is an economic layer as much as a technical one:

- **API pricing**: most providers bill per token. A user writing in a language with poor tokenizer coverage pays more for the same semantic content — a measurable fairness and accessibility issue documented in tokenizer-fertility studies.
- **Context windows**: "128k context" means 128k *tokens*, not characters or words. English averages ~4 chars/token; code ~3; dense CJK ~1–2. Effective context in characters varies ~4× across languages.
- **Training cost**: sequence length `T` enters attention cost quadratically; shorter tokenizations directly reduce FLOPs. This partly explains the industry push toward larger vocabularies.

### Numeric example

A 100,000-character English document at ~4 chars/token ≈ 25,000 tokens — comfortably inside a 32k context. The same document translated into a language with ~1.5 chars/token fertility ≈ 67,000 tokens — exceeds the window. The information content is identical; only the tokenizer differs. This asymmetry is why multilingual serving benchmarks report "effective context" per language.

## Failure modes and debugging

When an LLM behaves oddly, tokenization is a first suspect:

- **Invisible characters**: zero-width spaces, BOMs, or homoglyphs become distinct byte sequences and can confuse the model or hide prompt injections.
- **Truncated multibyte characters**: naive string slicing mid-UTF-8-sequence produces invalid tokens.
- **Numbers**: `"1,000,000"` vs `"1000000"` tokenize differently; arithmetic reliability varies with digit grouping.
- **Chat template mismatch**: forgetting to add `<|im_start|>` markers turns a multi-turn dialog into one ambiguous blob.
- **Detokenization errors**: rare byte sequences can decode to mojibake; always round-trip test `decode(encode(x)) == x` for byte-level tokenizers.

A standard debugging step is `tokenizer.encode(prompt)` → inspect token IDs and `tokenizer.convert_ids_to_tokens` → verify segmentation matches expectation before blaming the model.

## Exercises (continued)

5. Implement unigram segmentation given token scores and show the Viterbi-style dynamic program that finds the best segmentation.
6. Compute the token-count and cost difference for a fixed document in English vs. a hypothetical 1.5 chars/token language at a given API price per token.
7. Write the regex pre-tokenization pattern's effect on `"hello-world 123"` — show which chunks BPE would see.

## Closing synthesis

Tokenization is the boundary layer between continuous text and discrete computation. Every LLM capability claim implicitly assumes a tokenizer; every fairness and efficiency debate about LLMs runs through token counts. Mastering BPE merges, vocabulary sizing, and chat-template serialization is therefore not optional plumbing — it is part of understanding how language models actually read the world.

## A compact reference: tokenizer checklist

When evaluating or building a tokenizer, verify: (1) lossless round-trip `decode(encode(x))` on arbitrary bytes; (2) no `<unk>` fallback for in-vocabulary languages; (3) fertility measured on a balanced multilingual corpus; (4) special-token IDs reserved and never emitted by merges; (5) chat template and FIM markers documented and versioned; (6) normalization (NFC/NFKC) policy stated explicitly; (7) digits handling decided deliberately for arithmetic tasks; (8) pre-tokenization regex reviewed for the target languages — a regex tuned on English whitespace fails on scripts without spaces.

## Historical evolution and why it matters

Early neural MT used word-level vocabularies with explicit `<unk>` handling for rare words — any word outside the top ~30k became unknown, crippling morphology-rich languages. Sennrich et al. (2016) introduced BPE to NMT, showing that rare words could be composed from frequent subwords, dramatically improving translation of unseen words. Google’s production system (Wu et al., 2016) adopted a mixed word/character scheme. WordPiece (Schuster & Nakajima, 2012) powered BERT. Radford et al. (2019) moved to byte-level BPE for GPT-2, eliminating `<unk>` entirely and making the tokenizer lossless over arbitrary text. SentencePiece (Kudo & Richardson, 2018) removed language-specific pre-tokenization, enabling multilingual and code models. Each step traded a little linguistic interpretability for robustness and generality — the same tradeoff that defines modern tokenization.

### Why "just use characters" never won

Character-level sequences are ~4–5× longer than subword sequences. Since attention cost is quadratic in sequence length, a character model pays ~16–25× the attention FLOPs for the same text — prohibitive at LLM scale. Subwords hit the sweet spot: short enough sequences to be efficient, long enough units to carry semantic signal. Byte-level models revisit this tradeoff at the extreme end, betting that hardware and architecture improvements will eventually make byte sequences affordable; current evidence suggests they remain several-fold slower for equivalent quality.

## Exercises (final set)

8. Given merge rules `[(e,r),(er,s),(l,o)]` applied to `"lower stores"`, show the token IDs step by step and identify where the encoding is ambiguous.
9. Argue whether a larger vocabulary always reduces serving cost; identify the regime where it does not.
10. Propose a tokenizer-fairness metric for an API provider and defend it against gaming.

## Worked exercise: full BPE pipeline on a micro-corpus

Corpus: `"the cat sat", "the dog sat", "a cat sat"` (each once). Byte-level init. Pair counts: `( ,t)` appears in " the"→`Ġthe` contexts; let's track word-internal pairs: `t-h-e` gives `(t,h)` count 2 (two "the"), `(h,e)` count 2; `c-a-t` gives `(c,a)` 2, `(a,t)` 2 ("cat" twice); `s-a-t` gives `(s,a)` 2, `(a,t)` +1 → `(a,t)` total 3; `d-o-g` gives `(d,o)` 1, `(o,g)` 1; `Ġ-a` etc. Iteration 1 merges `(a,t)` → `at` (count 3). Iteration 2: recount — `sat` becomes `s at`? No: `sat` = `s`,`a`,`t` → after merge `s`,`at`; `cat` = `c`,`a`,`t` → `c`,`at`. `(c,a)` no longer adjacent; `(a,t)` gone. Next highest: `(t,h)` or `(h,e)` at 2. Merge `(t,h)` → `th`. Then `(h,e)` no longer adjacent in `the`? `the` = `t`,`h`,`e` → after `(t,h)` merge: `th`,`e`; pair `(th,e)` count 2 → merge to `the`. Final vocab additions: `at`, `th`, `the`, plus `dog` pieces. Encoding "the cat sat" → `the`, `Ġ`? Actually space-prefixed: `Ġthe` may merge separately depending on pre-tokenization. This exercise shows how merges cascade: early merges reshape later pair counts — a detail students often miss when implementing BPE naively.
