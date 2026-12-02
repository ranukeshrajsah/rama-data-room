---
id: hallucination-reliability
title: "Hallucination and Reliability: Why LLMs Make Things Up and How to Fix It"
domain: generative_ai
subdomain: reliability
abstract: "A detailed treatise on hallucination in LLMs: types of hallucination, causes, detection methods, mitigation strategies (RAG, self-consistency, verification), and the reliability challenge for deployed systems."
keywords: ["hallucination", "LLM reliability", "factual accuracy", "grounding", "verification", "self-consistency", "RAG"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Ji, Z. et al. (2023). Survey of hallucination in natural language generation. ACM Computing Surveys, 55(12)."
  - "Min, S. et al. (2023). FActScore: Fine-grained atomic evaluation of factual precision in long form text generation. EMNLP 2023."
  - "Manakul, P. et al. (2023). SelfCheckGPT: Zero-resource black-box hallucination detection for generative large language models. EMNLP 2023."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/20_hallucination_reliability.md
document_type: document
last_reviewed: 2026-11-25
---

# Hallucination and Reliability

## What is hallucination?

**Hallucination**: LLM generates plausible but false or unsupported information. The model produces text that sounds correct but contains factual errors, fabricated citations, or nonsensical claims.

### Types of hallucination

- **Intrinsic hallucination**: output contradicts the input/context.
- **Extrinsic hallucination**: output cannot be verified from input — fabricated information.
- **Factual hallucination**: false claims about real-world facts.
- **Faithfulness hallucination**: output doesn't faithfully represent source material.

## Why do LLMs hallucinate?

### Training objective mismatch

LLMs are trained to predict plausible text, not verify facts. The training objective rewards fluency, not accuracy.

### Knowledge limitations

- **Knowledge cutoff**: unaware of events after training.
- **Knowledge gaps**: never seen certain facts.
- **Parametric knowledge**: knowledge stored in weights is imperfect.

### Context limitations

- **Lost in the middle**: miss information in middle of long context.
- **Attention failures**: fail to attend to relevant parts.

### Generation dynamics

- **Exposure bias**: train on ground truth, generate own outputs at test time.
- **Mode collapse**: converge to high-probability but possibly wrong outputs.
- **No uncertainty**: model doesn't know what it doesn't know.

## Detection methods

### Self-consistency

Generate multiple responses, check agreement:
- **Sampling**: generate n responses with different seeds.
- **Consistency**: measure agreement across responses.
- **Low consistency**: likely hallucination.

**SelfCheckGPT** (Manakul et al., 2023): zero-resource black-box detection.

### Fact-checking

Verify claims against knowledge base:
- **FActScore** (Min et al., 2023): decompose into atomic facts, verify each.
- **Retrieval**: check if claims appear in retrieved documents.
- **External APIs**: verify against authoritative sources.

### Uncertainty estimation

- **Perplexity**: high perplexity may indicate uncertainty.
- **Entropy**: high entropy in token distribution.
- **Calibration**: does model know when it's uncertain?

### LLM-as-judge

Use stronger model to detect hallucinations in weaker model outputs.

## Mitigation strategies

### Retrieval-augmented generation (RAG)

Ground generation in retrieved documents — reduces hallucination by providing factual basis.

**Best practice**: retrieve relevant docs, instruct model to only use retrieved info.

### Chain-of-thought prompting

Step-by-step reasoning reduces errors:
- "Let's think step by step"
- "Show your reasoning"

### Self-verification

Model checks its own output:
- "Is this answer correct?"
- "Verify each claim"

### Constrained generation

Limit output to verified sources:
- Only cite retrieved documents.
- Use structured output formats.
- Template-based generation.

### Ensemble methods

Generate multiple responses, select most consistent or highest-scoring.

### Fine-tuning for accuracy

Train on high-quality, factual data.
Train with RLHF to penalize hallucination.

## Reliability beyond hallucination

### Consistency

Same question → different answers across sessions. Mitigations: temperature=0, fixed seeds.

### Robustness

Small input changes → large output changes. Mitigations: prompt engineering, ensembling.

### Calibration

Does model know what it doesn't know? Modern LLMs poorly calibrated — overconfident in wrong answers.

### Safety

May generate harmful content despite alignment efforts.

## Evaluation

### Factuality benchmarks

- **TruthfulQA**: measure tendency to generate false statements.
- **FActScore**: fine-grained factual precision.
- **HaluEval**: hallucination detection benchmark.

### Faithfulness metrics

- **Attribution**: can output be traced to sources?
- **Citation accuracy**: are citations correct?

## Best practices for deployment

1. **Use RAG** for knowledge-intensive tasks.
2. **Verify outputs** for critical applications.
3. **Disclose uncertainty** — model should admit when unsure.
4. **Human-in-the-loop** for high-stakes decisions.
5. **Monitor for hallucination** in production.

## The fundamental challenge

Hallucination is not a bug — it's a feature of how LLMs work. The model generates plausible text; factual accuracy is not the training objective. Eliminating hallucination entirely may be impossible without sacrificing fluency.

**Practical goal**: reduce hallucination rate to acceptable levels for specific applications, with appropriate safeguards.

## Historical context

- **2020**: GPT-3 hallucinations documented.
- **2022**: ChatGPT hallucinations become public concern.
- **2023**: Hallucination detection methods emerge.
- **2024**: RAG, verification, self-consistency standard mitigations.
- **Present**: hallucination active research, no complete solution.

## References within the treatise

Ji et al. (2023) hallucination survey; Min et al. (2023) FActScore; Manakul et al. (2023) SelfCheckGPT; Rawte et al. (2023) hallucination taxonomy; Huang et al. (2023) survey on hallucination mitigation.

---

# Part II — Deep dive

## A taxonomy of hallucination

### By relation to source material

| Type | Definition | Example |
|---|---|---|
| Intrinsic | Contradicts the provided context | Context says "the meeting is Tuesday"; answer says "Monday" |
| Extrinsic | Adds information not in context and unverifiable | Context about a company; answer invents a CEO name |
| Factual | False claim about the world | "Water boils at 90°C at sea level" |
| Faithfulness | Misrepresents source structure | Source lists 3 causes; answer claims 5 |

### By task setting

- **Closed-book QA**: hallucination = factual error with no grounding document.
- **Open-book QA / RAG**: hallucination = answer not supported by retrieved passages (even if factually true, it's *unfaithful* to the source — which matters when the source is authoritative).
- **Summarization**: hallucination = detail not present in the source document.
- **Dialogue**: hallucination = fabricated personal details, inconsistent persona facts, invented prior-turn content.

### By detectability

- **Verifiable**: claim can be checked against a knowledge base, document, or computation (e.g., "Python 3.12 released October 2023" — checkable).
- **Unverifiable**: opinion, prediction, or niche fact with no authoritative source — these are inherently risky because even detection fails.

## Why the training objective produces hallucination

### The likelihood–truth mismatch

Language modeling maximizes $\log p(y \mid x)$ over a corpus. The model learns $p(\text{fluent, corpus-like continuation} \mid x)$, which correlates with but is not identical to $p(\text{true} \mid x)$. Three consequences:

1. **Fluency prior**: text that *sounds* authoritative (confident tone, specific numbers, plausible citations) has high likelihood even when false. Fabricated citations are a canonical example — "Smith et al. (2019), *Journal of Applied Whatever*, 45(2):112–130" has exactly the statistical shape of a real citation.
2. **Completion pressure**: given an ambiguous prompt, the model must produce *something*; when its parametric knowledge is insufficient, the highest-likelihood continuation is often a plausible-sounding fabrication rather than an admission of ignorance — because "I don't know" is rarer in much of the training distribution than confident answers.
3. **Exposure to synthetic/confident text**: web-scale corpora contain AI-generated content and confident misinformation, further decoupling fluency from truth.

### Knowledge cutoff and recency

Parametric knowledge is frozen at training time. Questions about events after the cutoff force the model to extrapolate — and extrapolation in language space produces fluent confabulation. Retrieval (RAG) is the standard fix for the recency dimension, though it cannot fix knowledge the retriever fails to surface.

### The "lost in the middle" effect

Liu et al. (2023) showed that models attend strongly to the beginning and end of long contexts but poorly to middle content — a U-shaped attention pattern. In RAG settings with many retrieved passages, relevant evidence placed mid-context is systematically underused, producing answers that ignore available grounding. Mitigations: rerank retrieved passages so the most relevant sit at context boundaries, split long contexts, or use explicit "quote the evidence" prompting.

## Detection methods in detail

### SelfCheckGPT mechanics

SelfCheckGPT (Manakul et al., 2023) exploits a simple observation: when a model hallucinates, its sampled responses diverge; when it knows the answer, samples converge. The method:

1. Generate $N$ responses to the same prompt at nonzero temperature (typically $N = 5$–$10$).
2. For each sentence/claim in a candidate answer, measure its consistency with the other samples — via NLI entailment scores, question-answering overlap, or lexical similarity depending on variant.
3. Claims supported by few or none of the other samples are flagged as hallucination-prone.

Variants: SelfCheck-NLI (natural language inference), SelfCheck-BERTScore (embedding similarity), SelfCheck-Prompt (ask the model to verify each claim), SelfCheck-Question (generate verification questions per claim and check answer consistency).

**Limitation**: consistent hallucinations evade detection — if the model confidently repeats the same false fact across all samples (common for widely-repeated misinformation), consistency is high and the hallucination is invisible to this method.

### FActScore: atomic decomposition

FActScore (Min et al., 2023) decomposes a long-form answer into atomic facts ("Barack Obama was born in Hawaii," "He was the 44th US president") and verifies each against a knowledge source (Wikipedia). The score is the fraction of atomic facts supported by the source. This shifts evaluation from "does the whole answer look right" to "what fraction of claims are verifiable" — revealing that a fluent 500-word biography might contain 30% unsupported claims even when the headline facts are correct.

### Uncertainty quantification

- **Token-level entropy**: high-entropy positions often correspond to factual uncertainty — but also to stylistic choice, so entropy alone is a noisy signal.
- **Semantic entropy** (Kuhn et al., 2023): cluster sampled responses by meaning (via NLI or embeddings), compute entropy over *clusters* rather than tokens. This disentangles "many ways to say the same thing" (low semantic entropy — confident) from "many different answers" (high semantic entropy — uncertain). Semantic entropy is currently the most principled black-box uncertainty signal for LLMs.
- **Calibration**: a well-calibrated model's stated confidence ("I'm 80% sure") matches its empirical accuracy. Modern LLMs are typically overconfident; RLHF tends to worsen calibration because it rewards confident-sounding answers.

## Mitigation strategies: mechanism and limits

### RAG as grounding

Retrieval-augmented generation constrains the output distribution to retrieved evidence:

```
retrieve(x) → passages P
prompt: "Answer using ONLY the following passages. If the answer
         is not in the passages, say 'I don't know.'"
y = model(x, P)
```

Failure modes persist: (a) retriever misses relevant docs → model either abstains or hallucinates anyway; (b) model ignores retrieved content and uses parametric memory ("lost in the middle," instruction noncompliance); (c) retrieved content itself contains errors → faithful reproduction of wrong source.

**Best practice**: require verbatim citations — instruct the model to quote supporting spans, then programmatically verify each quote appears in the retrieved passage. Citation verification catches fabrication mechanically without trusting the model's self-assessment.

### Chain-of-thought and self-verification

CoT prompting reduces hallucination on *reasoning* tasks by externalizing intermediate steps — errors become detectable and each step can be checked. For factual QA, "think step by step" helps less; the relevant technique is **self-verification**: generate answer → generate verification questions → answer them independently → flag inconsistencies. Iterative refinement (generate, critique, revise) reduces but does not eliminate hallucination, and adds latency/cost.

### Constrained and structured generation

When the output space is enumerable, hallucination can be eliminated by construction:

- **Grammar-constrained decoding**: force outputs to match a schema (JSON, SQL, API calls) — the model cannot emit malformed or out-of-vocabulary structures.
- **Copy mechanisms / extractive generation**: restrict output tokens to spans of the input or retrieved documents — guarantees faithfulness by construction, at the cost of flexibility.
- **Tool-grounded generation**: for arithmetic and lookup, force the model to emit calculator/API calls rather than compute in weights — eliminates an entire class of factual errors.

## Reliability engineering for deployment

### Defense-in-depth stack

1. **Input layer**: detect prompts likely to induce hallucination (unanswerable questions, false premises — "Have you stopped beating your wife?" style trick questions).
2. **Generation layer**: RAG grounding, low temperature for factual tasks, citation requirements.
3. **Verification layer**: claim decomposition + retrieval check (FActScore-style) or consistency sampling (SelfCheckGPT-style).
4. **Output layer**: confidence gating — route low-confidence or flagged outputs to abstention ("I can't verify this") or human review.
5. **Monitoring layer**: track hallucination-rate proxies in production (abstention rate, verification-failure rate, user reports).

### Calibration in practice

Temperature scaling on the output distribution can improve calibration post-hoc, but LLM confidence is not directly exposed as a scalar — semantic entropy over samples is the practical proxy. For high-stakes deployments, the honest design assumes the model *will* hallucinate at some rate $r$ and engineers the system so that a hallucinated output is caught before reaching the user: verification, abstention thresholds, and human-in-the-loop escalation for flagged cases.

## Quantifying the residual risk

No mitigation eliminates hallucination; the engineering question is whether residual rate $r$ is acceptable for the application:

| Application | Tolerable hallucination | Mitigation emphasis |
|---|---|---|
| Creative writing | High | Fluency matters most; minimal grounding |
| Customer support FAQ | Low-medium | RAG + citations + abstention |
| Medical/legal advice | Near-zero | Human review mandatory; tools for computation |
| Code generation | Medium | Unit tests as verifier; sandboxed execution |
| Search summarization | Low | Extractive or heavily cited generation |

## Exercises

1. **Semantic vs. token entropy.** Explain why a model answering "What is the capital of France?" with ten paraphrases of "Paris" has low semantic entropy but potentially high token entropy.
2. **Citation verification.** Design a pipeline that verifies model-generated citations: decompose answer into claims, extract quoted spans, check span-in-passage membership. What failure modes remain?
3. **RAG failure analysis.** A RAG system answers incorrectly despite retrieving the correct document. Enumerate three distinct mechanisms that could produce this outcome and a diagnostic for each.
4. **Calibration experiment.** Sketch an experiment measuring whether a model's verbalized confidence ("I am 90% confident") matches empirical accuracy on a factual QA set.

## Further reading

- Ji et al. (2023), *Survey of Hallucination in Natural Language Generation* — standard taxonomy.
- Min et al. (2023), *FActScore* — atomic factual precision.
- Manakul et al. (2023), *SelfCheckGPT* — zero-resource black-box detection.
- Kuhn et al. (2023), *Semantic Uncertainty* — cluster-based uncertainty estimation.
- Liu et al. (2023), *Lost in the Middle* — long-context attention analysis.
- Rawte et al. (2023), *The Troubling Emergence of Hallucination* — survey of causes and mitigations.

## Worked example: a hallucination incident walkthrough

Consider a deployed medical-information assistant answering: *"What dose of acetaminophen is safe for a 20kg child?"*

**Failure path (unmitigated)**: the model, uncertain of the exact weight-based dosing table, produces "200–300 mg every 4–6 hours" — a plausible-sounding range that happens to be the *adult* minimum expressed confusingly. The answer is fluent, confident, and wrong for the stated weight.

**With RAG**: retrieval returns the pediatric dosing monograph; the model quotes "10–15 mg/kg per dose" and computes 200–300 mg — now correct, *but only if the model actually used the retrieved passage*. If retrieval fails (monograph not indexed), the model silently falls back to parametric memory and produces the same wrong answer with higher confidence because the prompt says "use the sources" — false assurance.

**With verification**: the pipeline decomposes the answer into claims ("dose is 10–15 mg/kg," "child weighs 20kg," "calculation yields 200–300mg"), checks each against the retrieved monograph, and verifies the arithmetic via a calculator tool. A mismatch — e.g., model claims 15 mg/kg but monograph says 10–15 — is flagged.

**With abstention gating**: if verification confidence falls below threshold, the system responds "I can't verify the pediatric dosing from available sources; consult a pharmacist" — converting a silent error into an honest limitation.

This layered example illustrates the core reliability principle: *no single layer is sufficient; hallucination is managed, not eliminated.*

## Open research directions

- **Faithfulness by construction**: architectures that structurally cannot emit unsupported claims (extractive-only generation, citation-required decoding) trade flexibility for guarantees.
- **Uncertainty-aware training**: teaching models to express calibrated uncertainty during pretraining/RLHF rather than bolting it on post-hoc.
- **Verifiable domains**: for math, code, and structured data, formal verification (proof checkers, unit tests, type systems) can provide *proof-level* reliability that sampling-based methods cannot.
- **Hallucination as a feature**: some argue the right goal isn't zero hallucination but *honest signaling* — systems that know their uncertainty boundaries and communicate them reliably.

## Domain-specific reliability notes

Hallucination risk varies sharply by domain:

- **Mathematics**: chain-of-thought plus verification (recomputing each step, or routing to a symbolic solver) can achieve near-zero error on well-posed problems; the residual risk is in problem *interpretation*, not computation.
- **Code**: unit tests and type checkers provide executable verification — the most reliable grounding available for generative AI today; hallucinated APIs are caught by the compiler/interpreter.
- **Medicine/law**: highest stakes; hallucination can constitute malpractice-adjacent harm; the standard is human expert review of every output, with the AI as draft-generator not decision-maker.
- **Creative domains**: hallucination is less a defect than a feature — fabricated citations in fiction are intentional; the reliability requirement shifts from factual accuracy to *internal consistency* (the story doesn't contradict itself).

### The abstention spectrum

A practical framing for reliability engineering: systems should offer a *graded* response to uncertainty rather than binary answer/refuse:

1. **Confident answer**: verification passed, sources support claims.
2. **Hedged answer**: answer provided with explicit uncertainty markers ("based on limited sources," "this may be incomplete").
3. **Partial answer**: address the verifiable parts, flag the rest.
4. **Abstention**: "I cannot verify this from available sources."
5. **Escalation**: route to human expert.

Designing for this spectrum — rather than forcing every query into answer-or-refuse — is what separates a reliable system from a brittle one.

### Monitoring hallucination in production

Reliability engineering requires observability. Practical signals include: abstention rate (a sudden spike may indicate retrieval failure or a knowledge-cutoff boundary being crossed), verification-failure rate (claims flagged by the checker), citation-verification failure rate, and user-reported error rate. Trending these metrics over time detects degradation — model updates, retrieval index changes, or prompt modifications can all shift hallucination rates silently. Combined with periodic re-evaluation on fixed factuality suites (TruthfulQA-style items, domain-specific QA sets), monitoring closes the loop between offline evaluation and production reality for deployed systems and their end users alike, turning reliability from an aspiration into a measurable operational property.
