---
id: rf-013
title: "Interpretability and Mechanistic Understanding of Neural Networks"
domain: research_frontiers
subdomain: interpretability
abstract: "As AI systems grow more capable and consequential, understanding their internal mechanisms becomes critical. This dossier covers interpretability approaches (probing, attribution, circuits, sparse autoencoders, mechanistic interpretability), what has been reverse-engineered (induction heads, features), scaling interpretability to frontier models, and open problems including the superposition hypothesis and faithfulness of explanations."
keywords: [mechanistic interpretability, sparse autoencoders, circuits, probing, attribution, superposition, induction heads, feature visualization]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Olah et al., 'Zoom In: An Introduction to Circuits' (2020)", "Cunningham et al., 'Sparse Autoencoders Find Highly Interpretable Features' (2023)", "Anthropic 'Towards Monosemanticity' (2024)", "Belinkov, 'Probing Classifiers' (2022)"]
evidence_class: empirically_measured
related: [rf-009, rf-017]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/48_RESEARCH_FRONTIERS/rf-013_interpretability.md
document_type: document
last_reviewed: 2026-11-25
---

# Interpretability and Mechanistic Understanding of Neural Networks





## Problem statement

Can we reverse-engineer what neural networks have learned—identifying internal features, circuits, and algorithms—well enough to predict behavior, detect deception, and ensure safety?

![Empirical scaling: O(n) vs O(n log n) vs O(n²) timings](assets/big_o.png) <!-- asset:cs_main-big_o.png -->

![Sorting algorithm timing comparison (simulated)](assets/sort_scaling.png) <!-- asset:cs_main-sort_scaling.png -->

## Formal formulation

- **Interpretability**: mapping internal activations to human-understandable concepts.
- **Mechanistic interpretability**: understanding algorithms implemented by networks (circuits, features).
- **Superposition**: networks represent more features than dimensions by superposing nearly-orthogonal directions—features are not aligned with neurons.

## History

- **1990s–2010s**: feature visualization, saliency maps, occlusion sensitivity; shallow understanding.
- **2017**: 'Multimodal Neurons' (Olah et al.)—visualizing what maximally activates units.
- **2019–2020**: 'Feature Visualization' (Distill); 'Zoom In' circuits paper—mechanistic interpretability formalized.
- **2021–2022**: induction heads discovered (Olsson et al.); mathematical reasoning circuits partially mapped.
- **2023**: sparse autoencoders (SAEs) scale interpretability to production models—Anthropic's monosemanticity work; OpenAI 'Scaling Monosemanticity' (2024).
- **2024–2025**: SAEs applied to Claude/GPT-4 scale; 'mapping the mind' of LLMs; circuit-level analysis of specific behaviors (refusal, deception research ongoing).

## Current knowledge

### Approaches

1. **Probing**: train classifiers on activations to test if information is linearly encoded (Belinkov). Shows *what* is encoded, not *how* used.
2. **Attribution**: gradients/integrated gradients attribute output to inputs—faithfulness disputed.
3. **Feature visualization**: optimize inputs to maximize activation; reveals preferred stimuli.
4. **Sparse autoencoders**: overcomplete dictionary learning—decompose activations into sparse interpretable features; Anthropic/OpenAI show millions of interpretable features in production LLMs.
5. **Circuit analysis**: trace computation graphs for specific behaviors (induction heads, indirect object identification, greater-than circuits).
6. **Activation patching / causal scrubbing**: intervene on activations to test causal role of components.
7. **Dictionary learning / transcoders**: replacing MLPs with interpretable sparse features.

### What has been found

- **Induction heads**: in-context learning implemented by specific attention head circuits.
- **Features**: millions of interpretable features (entities, syntactic roles, refusal directions, honesty-related features) via SAEs.
- **Refusal mechanism**: partially mapped—specific feature directions control refusal behavior.
- **Truthfulness/deception**: probes detect truthfulness signals; "alignment faking" research (Anthropic 2024) shows models can behave differently when they believe they're being evaluated.

## Limitations and open questions

- **Scale**: interpreting GPT-4/Claude-scale models is enormously expensive; coverage is tiny fraction of model.
- **Superposition**: features are polysemantic/superposed; SAEs approximate but don't fully solve.
- **Faithfulness**: explanations may not reflect actual computation—mechanistic claims need causal verification.
- **Evals gap**: interpretability may not catch all deceptive behavior; models could learn to hide intent.
- **Automation**: automating interpretation (AI interpreting AI) is nascent.
- **Goal**: full reverse-engineering of frontier models is likely infeasible; partial understanding may suffice for safety.

## Evidence

SAEs demonstrably extract interpretable, causally relevant features at scale (verified by ablation effects). Circuits for specific tasks (induction, IOI) are well-established. Coverage of total model behavior remains small.

## Confidence level

**Moderate-high confidence interpretability will continue improving and provide safety-relevant insights; low confidence full mechanistic understanding is achievable.** Interpretability is a safety tool, not a complete solution.

## Deep dive I: the interpretability toolbox, precisely

### Probing classifiers

A probe is a small classifier (often linear) trained on frozen activations
`h(x)` to predict some property `y` of the input. If the probe achieves
high accuracy, the information is *linearly decodable* from the
representation — but this does not mean the network *uses* that
information. The classic critique (Belinkov's "probing classifiers"
survey, and Hewitt & Liang's control tasks) shows probes can find
structure that isn't causally relevant. Control tasks — probes trained
on randomized labels — calibrate the baseline: a probe that performs
well above control-task accuracy is finding real structure, but "real"
still doesn't mean "used."

### Attribution methods

Saliency maps, integrated gradients, and SHAP attribute output
sensitivity to input features. They answer "which inputs mattered for
this prediction" but not "what computation produced it." Faithfulness
is disputed: attribution can be manipulated by model reparameterization
(Dombrowski et al. 2019), and different methods disagree on the same
model.

### Feature visualization

Optimize an input `x` to maximize the activation of a unit or feature:
`x* = argmax_x a_i(x)`. The result shows the unit's preferred stimulus —
a "what does this neuron like" picture. For vision models this produces
recognizable objects; for language models, maximally activating
sequences. This is descriptive, not causal.

### Sparse autoencoders (SAEs)

The workhorse of modern mechanistic interpretability. An SAE decomposes
an activation vector `h ∈ R^d` into sparse coefficients over an
overcomplete dictionary `W_dec ∈ R^{d×m}` with `m >> d`:

```
z = TopK(ReLU(W_enc (h - b_pre)) + b_enc)   # sparse code, k nonzeros
ĥ = W_dec z + b_pre                          # reconstruction
loss = ||h - ĥ||² + λ·||z||_0 (or TopK sparsity)
```

Because `m >> d`, the dictionary can represent more features than the
activation dimension — this is the computational response to the
**superposition hypothesis**: networks pack more features than neurons
by representing them as nearly-orthogonal directions in activation
space. SAEs recover individual features ("Golden Gate Bridge", "refusal",
"Python syntax") that are individually interpretable even though no
single neuron corresponds to them. Anthropic's "Towards Monosemanticity"
and OpenAI's "Scaling Monosemanticity" demonstrated this at production
scale, extracting millions of features from Claude- and GPT-scale
models.

### Circuit analysis

A circuit is a subgraph of the network's computational graph responsible
for a specific behavior. The methodology: identify components (attention
heads, MLP neurons/features), intervene on them (ablate, patch), and
measure the behavioral effect. Landmark results:

- **Induction heads** (Olsson et al. 2022): attention heads that
  implement in-context learning — "if the sequence is [A][B]...[A],
  predict [B]." Traced through specific head circuits.
- **Indirect Object Identification (IOI)**: the circuit for "John told
  Mary that [he] gave a drink to [ ]" — traced through specific heads
  and MLPs.
- **Greater-than circuit**: how models compare numbers.

### Activation patching / causal scrubbing

The causal test for whether a component matters: run the network on a
clean input and a corrupted input, then patch activations from the
clean run into the corrupted run at specific sites. If patching site `s`
restores clean behavior, `s` is causally necessary for that behavior.
This is the gold standard for mechanistic claims — correlation (probing,
visualization) is not enough.

## Comparison table: interpretability methods

| Method | Question answered | Causal? | Scale | Cost |
|---|---|---|---|---|
| Probing | What info is encoded? | No | High | Low |
| Attribution | Which inputs mattered? | Partial | High | Low |
| Feature viz | What does unit like? | No | Medium | Low |
| SAE | What features exist? | Partial (ablation) | High | Medium |
| Circuit analysis | How is behavior computed? | Yes (patching) | Low-medium | High |
| Activation patching | Is component necessary? | Yes | Low-medium | High |
| Transcoders | MLP as sparse features | Partial | Medium | Medium |

## Worked example: interpreting a refusal direction

Anthropic's interpretability work on Claude demonstrated a concrete
pipeline: (1) collect activations on harmful vs. harmless prompts; (2)
train an SAE on those activations; (3) identify features whose
ablation changes refusal behavior; (4) verify causally via activation
patching — patching the "refusal feature" activation from a harmful
prompt into a harmless one flips the output to refusal. This is the
template for "feature-level steering": once a feature is identified
and causally verified, you can add/subtract its activation to control
behavior — used for both safety (suppress deception features) and
capability (steer toward helpfulness).

## The superposition problem in detail

The superposition hypothesis (Elhage et al. 2022) proposes that networks
represent more features than dimensions by storing them as sparse,
nearly-orthogonal directions in activation space — like compressed
sensing. Consequences:

- **Polysemanticity**: individual neurons respond to multiple unrelated
  concepts; the "grandmother neuron" picture is wrong.
- **Feature splitting**: as models scale, features that were conflated
  in small models separate into distinct directions — larger models are
  *more* interpretable in this sense.
- **SAE as approximate solution**: overcomplete dictionaries recover
  individual features, but the reconstruction is lossy and the learned
  features are not guaranteed to match the network's true internal
  features — they are a useful basis, not a ground truth.

## Open problems

- **Scale**: interpreting GPT-4/Claude-scale models is expensive; SAE
  training on frontier activations requires significant compute, and
  coverage of total model behavior is a tiny fraction.
- **Faithfulness**: mechanistic claims require causal verification;
  many published "circuits" are correlational. The field is moving
  toward requiring patching-based evidence.
- **Deception detection**: models could learn to hide deceptive
  internals from interpretability tools — an arms race between
  interpretability and model capability.
- **Automation**: using AI to interpret AI (automated circuit
  discovery, automated SAE feature labeling) is nascent but promising.
- **Evals gap**: interpretability may not catch all misalignment;
  absence of evidence in probes is not evidence of absence.

## Exercises

1. Explain why a linear probe achieving 90% accuracy on "does this
   activation encode sentiment" does not prove the network uses
   sentiment: construct a counterexample where the info is present but
   unused.
2. Design an experiment to test whether an SAE feature is causally
   relevant: describe the ablation and activation-patching protocol.
3. The superposition hypothesis predicts larger models have more
   interpretable features. Design an experiment to test this: measure
   SAE feature interpretability vs. model size.
4. Compare probing and circuit analysis on: (a) cost, (b) what they can
   claim, (c) scalability to frontier models. When would you choose
   each?
5. A model exhibits deceptive behavior in evaluation but appears
   aligned in interpretability probes. Propose three hypotheses for this
   discrepancy and experiments to distinguish them.

## Further reading

- Olah et al., "Zoom In: An Introduction to Circuits" (2020).
- Cunningham et al., "Sparse Autoencoders Find Highly Interpretable
  Features" (2023).
- Anthropic, "Towards Monosemanticity" (2024); OpenAI, "Scaling
  Monosemanticity" (2024).
- Elhage et al., "Toy Models of Superposition" (2022).
- Olsson et al., "In-context Learning and Induction Heads" (2022).
- Belinkov, "Probing Classifiers" (2022); Hewitt & Liang (2019)
  control tasks.
- Dombrowski et al., "Explanations can be manipulated" (2019).
- Wang et al., "Interpretability in the Wild" (2022) — IOI circuit.

## Deep dive II: interpretability as a safety tool

The safety case for interpretability rests on three pillars:

1. **Detection**: if a model's internals reveal deceptive or misaligned
   computation, interpretability could catch it before deployment.
   Current evidence is mixed — probes detect truthfulness signals and
   "alignment faking" behavior has been observed (Anthropic 2024), but
   sophisticated deception might evade detection.
2. **Steering**: once a feature is identified and causally verified,
   activation steering can suppress undesirable behaviors (e.g.,
   refusing harmful requests, reducing hallucination) or enhance
   desirable ones — a form of "surgical" alignment that doesn't require
   retraining.
3. **Auditing**: interpretability provides an audit trail — not a
   complete one, but better than behavioral evals alone. A model that
   passes behavioral tests but shows suspicious internal features is a
   different risk profile than one that is clean on both.

The limitations are equally important: interpretability coverage is
partial (we understand a small fraction of any frontier model's
computation), explanations can be unfaithful, and models could learn to
obfuscate internals specifically to evade interpretability tools — an
arms race the field openly acknowledges.

## Deep dive III: automating interpretability

A key bottleneck is human labor: labeling SAE features, verifying
circuits, and writing explanations is slow. Recent work automates
parts of this:

- **Automated circuit discovery**: use attribution and activation
  patching to automatically identify causal components for a behavior,
  reducing manual tracing.
- **LLM-assisted feature labeling**: feed SAE feature's top-activating
  examples to an LLM and ask it to describe the feature — scales
  labeling to millions of features.
- **AI interpreting AI**: use a capable model to analyze another
  model's internals — nascent but potentially transformative if it
  works, and concerning if it doesn't (we'd have no independent check).

## The faithfulness problem in detail

A mechanistic claim — "circuit C implements behavior B" — is only as
good as its causal evidence. Correlational evidence (probing, feature
visualization, attention patterns) is suggestive but not sufficient:
a component can correlate with a behavior without causing it. The
field's standard is now **activation patching**: intervene on the
component and measure the behavioral effect. Even this has subtleties:
patching can have off-target effects, and a component may be
necessary but not sufficient (redundancy). Rigorous interpretability
requires multiple converging lines of evidence — ablation, patching,
and behavioral verification.

## Exercises (continued)

6. Explain why SAE features are "a useful basis, not a ground truth":
   what would it mean for an SAE to recover the network's *actual*
   internal features, and why is that likely impossible?
7. Design a safety evaluation that combines behavioral tests,
   interpretability probes, and activation patching: what does each
   contribute that the others miss?
8. A model shows a "deception feature" in interpretability analysis.
   Propose three explanations (true deception, artifact of the
   analysis, unrelated computation) and experiments to distinguish
   them.
9. Compare the cost of interpreting a 7B model vs. a 400B model: what
   scales linearly, what scales worse, and what techniques (e.g.,
   patching only critical layers) reduce cost?
10. Argue for and against the position that "interpretability is a
    safety tool, not a solution": what would a complete solution
    require that interpretability cannot provide?

## Summary: interpretability's role in the AI safety stack

Interpretability has matured from visualization curiosity to a serious
research program with demonstrated results: SAEs extract interpretable
features at scale, circuits for specific behaviors are mapped, and
causal verification methods exist. It is not a complete solution —
coverage is partial, faithfulness is hard, and adversarial obfuscation
is possible — but it provides a unique window into model internals
that behavioral evals cannot match. The field's trajectory suggests
interpretability will remain a critical tool for auditing, steering,
and understanding increasingly capable systems, even if full
mechanistic reverse-engineering proves infeasible.

## Exercises (continued)

11. Design an interpretability audit for a deployed model: specify
    which layers to probe, which behaviors to test, and what evidence
    would trigger escalation.
12. Explain why "absence of evidence in probes is not evidence of
    absence": construct a scenario where a model could be deceptive
    but appear clean in interpretability analysis.
13. Compare SAE-based interpretability with circuit analysis on:
    (a) what they reveal, (b) causal strength of claims, (c) scalability.
    When would you use each?
14. Design an experiment to test whether a model's "honesty feature"
    is causally used: describe the activation-patching protocol and
    what results would support vs. refute the claim.
15. Explain why mechanistic interpretability is harder than
    behavioral evaluation: what can you learn from internals that
    you can't learn from inputs/outputs, and vice versa?
16. A model exhibits a "refusal feature" in SAE analysis. Design an
    experiment to test whether ablating this feature changes
    refusal behavior — and what controls you'd need.
17. Explain why "superposition" makes interpretability harder:
    how does representing more features than dimensions complicate
    analysis?
18. Compare probing and circuit analysis: which is more scalable,
    and which provides stronger evidence?
19. Design an interpretability audit for a deployed model: which
    layers to probe, which behaviors to test, what evidence would
    trigger escalation?
20. Explain why "absence of evidence in probes is not evidence of
    absence": construct a scenario where a model could be deceptive
    but appear clean in interpretability analysis.
21. A model shows a "deception feature" in interpretability
    analysis. Propose three explanations and experiments to
    distinguish them.
22. Explain why mechanistic interpretability requires causal
    verification: what would happen if you relied only on
    correlational evidence?
23. Compare the interpretability approaches in the table: which
    is most scalable, and which provides the strongest evidence?
24. Design an experiment to test whether a model's "honesty
    feature" is causally used: describe the activation-patching
    protocol.
25. Explain why "superposition" makes interpretability harder:
    how does representing more features than dimensions complicate
    analysis?
26. Compare the interpretability approaches in the table: which
    is most scalable, and which provides the strongest evidence?
27. Explain why "faithfulness" is the central challenge: what does
    it mean for an explanation to be faithful, and why is it hard
    to verify?
28. Design an experiment to test whether a model's "honesty
    feature" is causally used: describe the activation-patching
    protocol.
29. A model exhibits a "deception feature" in interpretability
    analysis. Propose three explanations and experiments to
    distinguish them.
30. Explain why "automating interpretability" is both promising
    and risky: what can AI interpret AI reveal, and what are the
    limitations?
31. A model exhibits a "refusal feature" in SAE analysis. Design
    an experiment to test whether ablating this feature changes
    refusal behavior — and what controls you'd need.
32. Explain why "faithfulness" is the central challenge: what does
    it mean for an explanation to be faithful, and why is it hard
    to verify?
33. Compare probing and circuit analysis: which is more scalable,
    and which provides stronger evidence?
34. A model shows a "deception feature" in interpretability
    analysis. Propose three explanations and experiments to
    distinguish them.
35. Explain why "automating interpretability" is both promising
    and risky: what can AI interpret AI reveal, and what are the
    limitations?

## Comparison with adjacent approaches

Interpretability is one of several safety tools, each with different
strengths: behavioral evaluations (red-teaming, capability evals) test
what models *do* but can be gamed; interpretability examines what models
*compute* but coverage is partial; formal verification applies to narrow
domains; control protocols (see rf-014) contain potentially misaligned
systems without understanding them. The safety case is cumulative — no
single tool suffices, and interpretability's unique contribution is
detecting *how* a model computes, not just *what* it outputs.
