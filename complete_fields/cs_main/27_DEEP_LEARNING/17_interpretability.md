---
id: interpretability
title: "Interpretability and Explainable AI: Methods for Understanding Neural Networks"
domain: deep_learning
subdomain: interpretability
abstract: "A comprehensive treatise on neural network interpretability: feature visualization, saliency maps, SHAP, LIME, attention analysis, and the challenges of explaining black-box models."
keywords: ["interpretability", "explainable AI", "XAI", "SHAP", "LIME", "saliency maps", "attention visualization", "feature importance"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Ribeiro, M. T., Singh, S., & Guestrin, C. (2016). Why should I trust you? Explaining the predictions of any classifier. KDD 2016."
  - "Lundberg, S. M. & Lee, S.-I. (2017). A unified approach to interpreting model predictions. NeurIPS 2017."
  - "Selvaraju, R. R. et al. (2017). Grad-CAM: Visual explanations from deep networks via gradient-based localization. ICCV 2017."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/27_DEEP_LEARNING/17_interpretability.md
document_type: document
last_reviewed: 2026-11-25
---

# Interpretability and Explainable AI

## Why interpretability matters

Neural networks are **black boxes**: millions of parameters, complex nonlinear transformations, opaque decision process. Interpretability is needed for:

- **Trust**: users need to understand why model made prediction.
- **Debugging**: identify failure modes, biases, errors.
- **Regulation**: GDPR "right to explanation", healthcare/finance requirements.
- **Safety**: ensure model behaves as intended, detect harmful behavior.
- **Science**: understand what models learn, advance knowledge.

## Types of interpretability

### Global interpretability

Understand model behavior overall:
- **Feature importance**: which features matter most.
- **Decision rules**: extract rules from model.
- **Concept activation**: what concepts does model detect.

### Local interpretability

Understand individual predictions:
- **Saliency maps**: which input regions matter for this prediction.
- **Counterfactuals**: what minimal change would flip prediction.
- **LIME/SHAP**: local linear approximation.

## Feature visualization

### Activation maximization

Optimize input to maximize neuron/filter activation:

```
x* = argmax_x a_i(x)
```

where `a_i` = activation of neuron i. Reveals what neuron detects.

### DeepDream

Amplify patterns in image:
- Choose layer, optimize image to maximize activations.
- Produces hallucinatory, artistic images revealing learned features.

### Feature inversion

Reconstruct input from activations:
- Optimize input to match target activations.
- Reveals what information is preserved in representation.

### Network dissection

Bau et al. (2017): align network units with human-interpretable concepts:
- Segment image into objects.
- Measure which units activate for which concepts.
- Quantify interpretability of each unit.

## Saliency maps

Highlight input regions important for prediction.

### Gradient-based saliency

Compute gradient of output w.r.t. input:

```
Saliency = |∂y/∂x|
```

Regions with high gradient = important for prediction.

### Grad-CAM (Gradient-weighted Class Activation Mapping)

Selvaraju et al. (2017): use gradients to weight feature maps:

```
L^c = ReLU(Σ_k α_k^c A^k)
```

where:
- `A^k` = feature map k
- `α_k^c` = importance weight for class c (global average of gradients)
- `ReLU` = keep only positive contributions

Produces class-discriminative localization map.

### Integrated Gradients

Sundararajan et al. (2017): integrate gradients along path from baseline to input:

```
IG_i(x) = (x_i - x'_i) × ∫_0^1 ∂F(x' + α(x - x'))/∂x_i dα
```

where `x'` = baseline (e.g., black image). Satisfies axioms: sensitivity, implementation invariance, completeness.

### SmoothGrad

Add noise to input, average gradients — reduces noise in saliency maps.

## LIME (Local Interpretable Model-agnostic Explanations)

Ribeiro et al. (2016): approximate model locally with interpretable model.

### Algorithm

1. Perturb input (e.g., mask superpixels in image).
2. Get predictions for perturbed samples.
3. Weight samples by similarity to original.
4. Fit interpretable model (linear, decision tree) to weighted samples.
5. Explanation = interpretable model coefficients.

**Advantages**: model-agnostic, works for any classifier.
**Disadvantages**: local approximation may not capture global behavior, sensitive to perturbation method.

## SHAP (SHapley Additive exPlanations)

Lundberg & Lee (2017): unified framework based on Shapley values from game theory.

### Shapley values

Fair allocation of prediction among features:

```
φ_i = Σ_{S⊆N\{i}} [|S|!(|N|-|S|-1)!/|N|!] [f(S∪{i}) - f(S)]
```

where `N` = all features, `S` = subset, `f(S)` = prediction using only features in S.

### Properties

- **Local accuracy**: sum of SHAP values = prediction - baseline.
- **Missingness**: missing feature gets 0 attribution.
- **Consistency**: if feature importance increases, SHAP value increases.

### Implementations

- **KernelSHAP**: model-agnostic, uses sampling.
- **TreeSHAP**: exact for tree-based models, fast.
- **DeepSHAP**: for deep networks, based on DeepLIFT.
- **GradientSHAP**: combines SHAP with gradients.

## Attention visualization

For transformer models, visualize attention weights:

### What attention shows

- Which tokens attend to which tokens.
- Syntactic relationships (dependency parsing).
- Semantic relationships (coreference).
- Positional patterns.

### Limitations

Attention weights don't always correspond to importance — model may use attention for other purposes (e.g., positional encoding). Interpretability is partial.

### Analysis techniques

- **Attention rollout**: aggregate attention across layers.
- **Attention flow**: track information flow through network.
- **Head analysis**: individual heads specialize in different patterns.

## Concept-based explanations

### TCAV (Testing with Concept Activation Vectors)

Kim et al. (2018): test if model uses human-defined concepts:

1. Collect examples of concept (e.g., "stripes").
2. Train linear classifier to distinguish concept examples.
3. Measure directional derivative of model output along concept direction.

Quantifies sensitivity of model to concept.

### Concept bottleneck models

Force model to predict human-interpretable concepts first, then final prediction from concepts.

## Counterfactual explanations

What minimal change would flip prediction?

```
Original: "This movie is great" → Positive
Counterfactual: "This movie is terrible" → Negative
```

**Methods**:
- **Wachter et al.**: optimize for minimal change flipping prediction.
- **DiCE**: diverse counterfactual explanations.
- **FACE**: feasible and actionable counterfactuals.

## Probing classifiers

Train simple classifier on intermediate representations to test what information is encoded:

- **Syntax probing**: does representation encode grammatical structure?
- **Semantic probing**: does representation encode meaning?
- **Bias probing**: does representation encode demographic information?

## Challenges

### Faithfulness vs. plausibility

Explanation should be **faithful** (reflects actual model behavior) and **plausible** (understandable to humans). Tradeoff: simple explanations may be plausible but unfaithful.

### Evaluation of explanations

How to evaluate explanation quality?
- **Comprehensiveness**: does removing important features change prediction?
- **Sufficiency**: do important features alone suffice for prediction?
- **Stability**: are explanations consistent across similar inputs?
- **Human evaluation**: do explanations help users?

### Scalability

Interpretability methods can be expensive — SHAP requires many model evaluations, attention visualization requires storing attention weights.

## Practical guidelines

1. **Start simple**: use built-in feature importance, saliency maps.
2. **Match method to audience**: technical users vs. domain experts vs. end users.
3. **Combine methods**: global + local, multiple perspectives.
4. **Validate explanations**: test if explanations are faithful.
5. **Document limitations**: acknowledge interpretability is partial.

## Applications

- **Healthcare**: explain diagnoses to doctors/patients.
- **Finance**: explain credit decisions (regulatory requirement).
- **Legal**: explain predictions for due process.
- **Autonomous systems**: explain decisions for safety/debugging.
- **Content moderation**: explain why content was flagged.

## Historical context

- **1990s**: Rule extraction from neural networks.
- **2014**: DeepLIFT, layer-wise relevance propagation.
- **2016**: LIME — model-agnostic local explanations.
- **2017**: SHAP — unified framework, Grad-CAM for vision.
- **2018+**: TCAV, concept-based explanations.
- **Present**: interpretability active research area, especially for LLMs.

## References within the treatise

Ribeiro et al. (2016) LIME; Lundberg & Lee (2017) SHAP; Selvaraju et al. (2017) Grad-CAM; Sundararajan et al. (2017) Integrated Gradients; Kim et al. (2018) TCAV; Bau et al. (2017) Network Dissection; Lipton (2018) mythos of interpretability.

---

# Part II: Formal Foundations and Worked Examples

## Shapley values: derivation and intuition

SHAP's foundation is the Shapley value from cooperative game theory. Consider a prediction function $f$ over features $N = \{1, \dots, n\}$. The Shapley value for feature $i$ is

$$\phi_i = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|!\,(|N|-|S|-1)!}{|N|!}\,\big[f(S \cup \{i\}) - f(S)\big],$$

where $f(S)$ is the model's expected prediction when only features in $S$ are "present." The weight $\frac{|S|!(|N|-|S|-1)!}{|N|!}$ is the probability that, in a random ordering of all features, feature $i$ appears exactly after the set $S$ — so $\phi_i$ is the **average marginal contribution** of feature $i$ across all possible orderings in which it could be added. This is why Shapley values are uniquely determined by four axioms: efficiency (contributions sum to $f(N) - f(\emptyset)$), symmetry (identical features get identical values), dummy (irrelevant features get zero), and additivity (values add across ensemble members).

### Worked example: SHAP for a 3-feature model

Suppose a loan approval model uses features $N = \{\text{income}, \text{debt}, \text{age}\}$ and outputs approval probability. For a specific applicant, define $f(S)$ as the model's prediction when only features in $S$ are observed (others marginalized over the data distribution). Say the values are: $f(\emptyset) = 0.5$ (base rate), $f(\{\text{income}\}) = 0.7$, $f(\{\text{debt}\}) = 0.4$, $f(\{\text{age}\}) = 0.55$, $f(\{\text{income},\text{debt}\}) = 0.6$, $f(\{\text{income},\text{age}\}) = 0.75$, $f(\{\text{debt},\text{age}\}) = 0.45$, $f(\{\text{income},\text{debt},\text{age}\}) = 0.8$.

For income ($i = 1$), the Shapley value sums over subsets $S \subseteq \{\text{debt}, \text{age}\}$:

- $S = \emptyset$, weight $= \frac{0!\,2!}{3!} = \frac{1}{3}$: contribution $0.7 - 0.5 = 0.2$, weighted $0.0667$.
- $S = \{\text{debt}\}$, weight $= \frac{1!\,1!}{3!} = \frac{1}{6}$: contribution $0.6 - 0.4 = 0.2$, weighted $0.0333$.
- $S = \{\text{age}\}$, weight $= \frac{1!\,1!}{3!} = \frac{1}{6}$: contribution $0.75 - 0.55 = 0.2$, weighted $0.0333$.
- $S = \{\text{debt},\text{age}\}$, weight $= \frac{2!\,0!}{3!} = \frac{1}{3}$: contribution $0.8 - 0.45 = 0.35$, weighted $0.1167$.

$\phi_{\text{income}} = 0.0667 + 0.0333 + 0.0333 + 0.1167 = 0.25$. Applying the same procedure to debt gives $\phi_{\text{debt}} = -0.05$ (its marginal contributions are negative in most orderings, since adding debt information lowers predicted approval), and $\phi_{\text{age}} = 0.10$. Check efficiency: $f(\emptyset) + \phi_{\text{income}} + \phi_{\text{debt}} + \phi_{\text{age}} = 0.5 + 0.25 - 0.05 + 0.10 = 0.80 = f(N)$, as the efficiency axiom requires.

This example reveals SHAP's key property: **interaction effects are distributed fairly**. Income's contribution is larger when combined with debt and age than alone, reflecting that high income matters more for someone with low debt.

## Computational complexity and approximations

Exact Shapley values require $2^{n-1}$ coalition evaluations — feasible for $n \le 20$ but exponential beyond that. Practical approximations:

- **KernelSHAP**: approximates SHAP via weighted linear regression on sampled coalitions, using the Shapley kernel weights. Model-agnostic but sampling-based; needs hundreds to thousands of model evaluations per explanation.
- **TreeSHAP**: for tree ensembles, computes exact SHAP values in polynomial time by traversing tree paths — orders of magnitude faster and exact.
- **DeepSHAP / GradientSHAP**: adapt SHAP to deep networks via DeepLIFT-style backpropagation or gradient sampling; faster but approximate.
- **Permutation importance**: simpler but lacks SHAP's fairness axioms.

## Grad-CAM derivation

Grad-CAM produces a class-discriminative heatmap by weighting feature maps with their importance to the target class. For class $c$ and feature map $A^k$ from the last convolutional layer:

$$\alpha_k^c = \frac{1}{Z}\sum_i\sum_j \frac{\partial y^c}{\partial A^k_{ij}}$$

is the global-average-pooled gradient — how much a small change in feature map $k$ affects class $c$'s score. The heatmap is

$$L^c = \mathrm{ReLU}\left(\sum_k \alpha_k^c A^k\right).$$

The ReLU keeps only features with positive influence on class $c$ — regions that *increase* the class score. This is "class-discriminative" in the sense that the map highlights what the model sees as evidence *for* class $c$ specifically, not just what is salient in the image.

**Guided Grad-CAM** combines Grad-CAM's localization with Guided Backpropagation's fine detail: element-wise multiply the upsampled Grad-CAM map with the guided backprop saliency to get sharp, class-specific visualizations.

## Integrated Gradients: axiomatic attribution

Integrated Gradients satisfies three axioms that naive gradients violate:

- **Sensitivity**: if changing an input feature changes the output, that feature should have nonzero attribution.
- **Implementation invariance**: attributions depend only on the input-output function, not the network architecture used to compute it.
- **Completeness**: attributions sum to $f(x) - f(x')$, where $x'$ is a baseline.

The method integrates gradients along the straight-line path from baseline $x'$ to input $x$:

$$\mathrm{IG}_i(x) = (x_i - x'_i) \int_0^1 \frac{\partial F(x' + \alpha(x - x'))}{\partial x_i}\,d\alpha,$$

approximated by $m$ discrete steps (typically 50–300). The baseline choice matters enormously: for images, a black image or blurred version works; for text, masking tokens or using a neutral embedding. Poor baseline choice yields misleading attributions — e.g., attributing importance to background pixels that merely differ from black.

## Counterfactual explanations in detail

Counterfactual explanations answer "what is the smallest change to the input that would flip the prediction?" Formally, for input $x$ with prediction $f(x) = y$, find $x'$ minimizing a distance $d(x, x')$ subject to $f(x') = y' \neq y$. For images this might be "change the dog's breed"; for tabular data "increase income by $5,000$."

Methods differ in how they define $d$ and handle constraints:

- **Wachter et al. (2017)**: optimize $\arg\min_{x'} \ell(f(x'), y') + \lambda d(x, x')$ — differentiable, works for any model, but may produce unrealistic counterfactuals.
- **DiCE**: generates *diverse* counterfactuals by sampling from a mixture, showing multiple ways to flip the prediction.
- **FACE**: restricts counterfactuals to the data manifold (feasible) and prefers *actionable* changes (features a user can actually modify).
- **Adversarial examples as counterfactuals**: technically minimal perturbations that flip predictions, but usually imperceptible and not actionable — a key distinction between "explanation" and "attack."

## Attention and transformer interpretability

For transformer models, attention weights are the most accessible interpretability signal but also the most misinterpreted. Key findings from the literature:

- Attention weights correlate with syntactic dependencies (heads specialize in dependency relations) and coreference, but this is not guaranteed.
- Models can achieve high accuracy with *scrambled* or *uniform* attention — attention is not necessary for the computation, only sufficient in many cases.
- **Attention rollout** (Abnar & Zuidema, 2020) multiplies attention matrices across layers to approximate token-to-token information flow, correcting for the fact that raw attention ignores residual connections.
- **Attention flow** (Vig & Belinkov, 2019) computes net information flow through the network, revealing which tokens ultimately influence which predictions.
- Individual heads specialize: some track position, some track syntax, some track semantics — but specialization varies by model and layer.

The practical guidance: use attention visualization as a *hypothesis generator* ("this head might track entities"), then verify with causal interventions (ablate the head, measure output change) before drawing conclusions.

## Evaluation of explanations

How do we know an explanation is good? Several quantitative metrics:

- **Comprehensiveness**: remove the top-$k$ attributed features; if prediction confidence drops sharply, the explanation identified truly important features.
- **Sufficiency**: keep only the top-$k$ features; if prediction is preserved, the explanation captured the essential evidence.
- **Stability**: explanations for similar inputs should be similar; high variance indicates the explanation method is noisy.
- **Faithfulness correlation**: across many inputs, do higher attributions correlate with higher actual feature importance (measured by perturbation)?
- **Human utility**: do explanations help users make better decisions or catch model errors? This is task-dependent and requires user studies.

No single metric suffices; a good explanation should score well on faithfulness metrics *and* be actionable for the intended audience.

## Exercises

1. Compute the SHAP values for the 3-feature loan example using the permutation formula and verify they match the coalition-sum derivation above.
2. For Integrated Gradients, explain why using a random baseline instead of a black image for a photo classifier might produce counterintuitive attributions.
3. Implement a minimal Grad-CAM for a small CNN: extract feature maps from the last conv layer, compute gradients of the target class score, pool them globally, and produce the heatmap.
4. Design an experiment to test whether a transformer's attention heads actually track syntactic dependencies: what ablation would you perform and what metric would you measure?
5. Compare counterfactual explanations (Wachter) with adversarial examples: what makes one an "explanation" and the other an "attack," and can the same optimization produce both?

## Further reading

- Lundberg & Lee (2017), NeurIPS — SHAP unified framework.
- Ribeiro et al. (2016), KDD — LIME.
- Selvaraju et al. (2017), ICCV — Grad-CAM.
- Sundararajan et al. (2017), ICML — Integrated Gradients.
- Kim et al. (2018), ICML — TCAV concept activation vectors.
- Abnar & Zuidema (2020), *ACL* — Attention rollout analysis.
- Lipton (2018), *Queue* — "The mythos of model interpretability."

---

# Part III: Interpretability in Practice and for LLMs

## Choosing the right explanation method

A practical decision tree for practitioners:

- **Tabular data, any model**: start with SHAP (TreeSHAP if tree-based, KernelSHAP otherwise) — it satisfies fairness axioms and produces per-feature attributions users understand. Supplement with partial dependence plots for global behavior.
- **Images, CNNs**: Grad-CAM for class-discriminative localization, Integrated Gradients for pixel-level attribution satisfying completeness, SmoothGrad if raw gradients are noisy.
- **Transformers / NLP**: attention visualization for hypothesis generation, then probing classifiers and causal ablation for verification. Do not present attention weights as explanations without validation.
- **Any model, counterfactual questions**: DiCE or FACE for diverse, feasible, actionable counterfactuals — especially useful in recourse scenarios ("what can I change to get approved?").
- **Regulated decisions**: combine global (feature importance) and local (per-decision) explanations; document the method's known limitations.

## Interpretability for large language models

LLM interpretability is an active research frontier with unique challenges: the input is discrete tokens, the output is free-form text, and the model's "decision" is a sequence of generations rather than a single classification. Current approaches include:

- **Activation patching / causal tracing**: identify which internal components (attention heads, MLP neurons) causally mediate specific behaviors by ablating or transplanting activations and measuring output changes. Used to localize factual recall, indirect object identification, and in-context learning circuits.
- **Probing classifiers**: train simple models on intermediate representations to test whether specific information (syntax, semantics, truthfulness, demographic attributes) is linearly decodable. Findings show syntax and some semantics are encoded early; higher-level reasoning is distributed.
- **Sparse autoencoders (SAEs)**: decompose residual-stream activations into sparse, interpretable features — an emerging technique for discovering "features" analogous to neurons in vision models. Used to find features corresponding to concepts like "golden gate bridge" or "code syntax."
- **Chain-of-thought faithfulness**: even when LLMs produce plausible reasoning traces, the stated reasoning may not reflect the actual computation — a critical caveat for using CoT as an explanation.

## Regulatory and ethical context

The GDPR's "right to explanation" (Article 22) and sector-specific rules (FDA guidance on AI/ML medical devices, ECOA fair lending requirements, EU AI Act risk tiers) have made interpretability a compliance requirement rather than an academic nicety. Key compliance patterns: document the model's intended use and limitations; provide explanations at the level of the decision (per-applicant adverse action reasons in lending, per-diagnosis evidence in healthcare); ensure explanations are faithful — a plausible but unfaithful explanation is worse than none because it creates false confidence. The EU AI Act specifically mandates transparency obligations for high-risk systems, including "meaningful information about the logic involved" — though the precise interpretation of "meaningful" remains contested.

## Limitations and honest caveats

No interpretability method is complete. Saliency maps highlight correlation, not causation; SHAP values depend on the choice of background distribution; attention weights are not explanations per se; counterfactuals may be unrealistic. The deepest limitation is that **interpretability is not a solved property of models** — it is a property of the *explanation method applied to a model*, and different methods can give contradictory explanations for the same prediction. Practitioners should treat explanations as evidence to be weighed alongside other validation (robustness tests, fairness audits, human review), not as ground truth about model behavior.

## Exercises

6. For a credit scoring model, design an explanation pipeline that satisfies both GDPR (meaningful information about logic) and ECOA (specific adverse action reasons): which methods would you combine and why?
7. Explain why sparse autoencoders might reveal more interpretable features than raw neuron activations in an LLM, and what computational cost this imposes.
8. A healthcare team wants to use Grad-CAM heatmaps to justify diagnoses to patients. What are three ways this could go wrong, and how would you mitigate each?
9. Compare the faithfulness of attention visualization vs. activation patching for identifying which model components cause a specific output: which is more causally grounded and why?
