---
domain_id: AIIS-25-121
title: Explainable AI — Interpretability, Attribution and Transparency
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [explainable AI, interpretability, attribution, feature importance, saliency maps, counterfactual explanations, mechanistic interpretability, transparency]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/explainable_ai/CH121_EXPLAINABLE_AI_INTERPRETABILITY_ATTRIBUTION_TRANSPARENCY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Explainable AI — Interpretability, Attribution and Transparency

## Abstract

Explainable AI (XAI) is the subfield concerned with making the decisions, representations and behaviors of machine learning systems intelligible to humans. It spans a spectrum from *inherently interpretable* models (linear models, shallow trees, generalized additive models) to *post-hoc* explanations of arbitrary black-box models, including attribution methods that assign importance scores to inputs (LIME, SHAP, Integrated Gradients, Grad-CAM), counterfactual explanations that describe minimal input changes that would alter the output, and the newer discipline of *mechanistic interpretability*, which reverse-engineers the internal circuits and features of neural networks. The evidence base is mature for attribution methods and contested for faithfulness: a large literature [ESTABLISHED] shows that many saliency methods produce visually plausible but unfaithful explanations, while mechanistic interpretability has produced verified discoveries about model internals but only at small scale [EMERGING]. Open problems include defining and measuring "explanation quality," scaling mechanistic analysis to frontier models, connecting explanations to causal understanding, and meeting regulatory demand for explanations under frameworks such as the EU AI Act [ESTABLISHED]. This chapter surveys the taxonomy, principal methods, evaluation evidence, limitations and research frontiers of XAI as a specialized subcorpus.

## Keywords

explainable AI, interpretability, post-hoc explanation, feature attribution, saliency maps, SHAP, LIME, counterfactual explanations, mechanistic interpretability, model transparency

## 1. Defining and Taxonomizing Explainability

XAI resists a single definition. The most widely adopted framing distinguishes *transparency* (the model's mechanics are inspectable), *interpretability* (a human can reason about a model's behavior), and *explainability* (the system produces human-understandable rationales for specific outputs) [ESTABLISHED]. Lipton (2016) decomposed interpretability claims into simulability, decomposability and algorithmic transparency — a taxonomy still used to position methods. Doshi-Velez and Kim (2017) proposed a useful evaluative split: explanation is either an *inference task* (a human performs some downstream task using the explanation) or a *social/process* goal (trust, debugging, safety). Miller (2019) argued that cognitive-science findings on human explanation — selectivity, contrastivity, social interaction — are largely ignored by the ML literature, a critique that remains [CONTESTED] in its implication that faithfulness should be secondary to user utility.

A practical taxonomy divides methods into (a) *self-explanatory models* — inherently transparent architectures such as generalized additive models, decision trees, sparse linear models and rule lists — (b) *model-specific post-hoc* explanations that exploit knowledge of the model class, and (c) *model-agnostic* explanations (LIME, SHAP, Anchors) that treat the predictor as an oracle [ESTABLISHED]. A second orthogonal axis separates *global* explanations (overall model behavior, e.g., partial dependence, global surrogate trees) from *local* explanations (single predictions) [ESTABLISHED].

The normative claim driving much of XAI — that explanations improve trust, debugging and oversight — is [CONTESTED]: randomized studies show that explanations can *increase* trust without increasing accuracy, and users may accept plausible-but-wrong rationales [ESTABLISHED]. A related debate concerns the "right to explanation": Wachter et al. (2017) argued GDPR implies a right to meaningful information about automated decisions, while counterarguments hold that explanations can be misleading and that meaningful contestability requires actionable recourse rather than post-hoc rationales [CONTESTED]. Explanation is also inherently social: Miller (2019) emphasized selectivity, contrastivity and the conversational nature of human explanation, properties largely absent from feature-attribution artifacts — a gap that motivates interactive and dialogue-based explanation systems [EMERGING]. Rudin (2019) argued regulatory pressure should push high-stakes domains toward intrinsically interpretable models rather than post-hoc rationalizations of black boxes, a position contested by practitioners who note performance gaps [CONTESTED].

## 2. Attribution Methods: Saliency, Perturbation and Game-Theoretic Scoring

Attribution methods assign an importance score to each input feature (or region) for a given prediction. Gradient-based saliency, introduced for vision by Simonyan et al. (2014) as the norm of the input gradient, suffers from noise and saturation; refinements include SmoothGrad (smoothed gradients), Guided Backpropagation and Grad-CAM (Selvaraju et al., 2017), which weights activation maps by gradient importance and produces class-discriminative heatmaps [ESTABLISHED]. For transformers, attention rollout and gradient×attention hybrids are common, though the influential finding of Jain and Wallace (2019) — that learned attention weights can be replaced by uniform or random weights with little change in predictions — established that attention is not reliably an explanation [ESTABLISHED].

Perturbation methods estimate importance by masking or altering inputs. Occlusion (Zeiler and Fergus, 2014) and permutation importance (Breiman, 2001) are model-agnostic baselines. LIME (Ribeiro, Singh and Guestrin, 2016) fits an interpretable surrogate (e.g., a sparse linear model) to a locally perturbed neighborhood of the instance; its locality assumption makes it sensitive to kernel width and sampling [ESTABLISHED]. Anchors (Ribeiro, Singh and Guestrin, 2018) extend this with high-precision rules.

The game-theoretic framework SHAP (Lundberg and Lee, 2017) grounds attribution in Shapley values, unifying several earlier methods and offering axiomatic properties (efficiency, symmetry, dummy, additivity). SHAP variants (KernelSHAP, TreeSHAP, DeepSHAP) trade exactness for tractability; TreeSHAP exploits tree structure for polynomial-time exact computation [ESTABLISHED]. Integrated Gradients (Sundararajan, Taly and Yan, 2017) provides a path-integration attribution satisfying completeness and sensitivity axioms; DeepLIFT (Shrikumar et al., 2017) uses reference-based backpropagation. However, Adebayo et al. (2018) demonstrated that many saliency methods produce similar-looking maps for randomly parameterized networks — visual plausibility is not faithfulness — a cautionary [ESTABLISHED] result now standard in the literature.

Formal quality metrics for attribution remain an open problem: faithfulness metrics such as infidelity and sensitivity (Sundararajan et al., 2017) and the ROAR/AOPC deletion/insertion tests measure correlates of faithfulness but can be gamed and do not guarantee human comprehension [ESTABLISHED].

## 3. Counterfactual and Contrastive Explanations

Counterfactual explanations answer "what minimal change to the input would change the outcome?" — a contrastive form of explanation aligned with human cognitive preferences [ESTABLISHED]. Wachter, Mittelstadt and Russell (2017) introduced the optimization formulation: find the closest input (in some distance metric) whose prediction crosses the decision boundary. Because unconstrained counterfactuals may be unrealistic, methods such as DiCE (Mothilal, Sharma and Tan, 2020) generate diverse counterfactual sets with feasibility constraints, and Ustun, Spangher and Liu (2019) proposed feasible recourse with actionable features and causal constraints [ESTABLISHED].

Counterfactuals blur into causal inference when interventions on features are required — a connection explored by the causal-XAI literature (Chapter on Causal AI; AIIS-25-122), which notes that non-causal counterfactuals can suggest impossible changes (e.g., flipping both "age" and "education" independently) [ESTABLISHED]. For text, rationales such as ERASER benchmarks and extractive rationales provide a different form of contrastive evidence. Anchors and rules offer "if-and-only-if" local guarantees, trading precision against coverage [ESTABLISHED]. Counterfactual *generation* as an explanation is [EMERGING] in vision and language, with methods like counterfactual image editing used to interrogate generative models.

## 4. Concept-Based and Representation-Level Explanations

Concept-based XAI explains predictions in terms of human-interpretable concepts rather than raw features. TCAV (Kim et al., 2018) measures directional sensitivity of a model's output to user-defined concepts, expressed as activation-vector directions; Network Dissection (Bau et al., 2017) identifies units selective for objects and scenes; and the linear representation hypothesis — that concepts are encoded as linear directions in activation space — underlies sparse autoencoder (SAE) approaches that decompose activations into interpretable features [EMERGING/ESTABLISHED]. Anthropic's work on scaling monosemantic features with sparse autoencoders (2023–2024) demonstrated that dictionary-learned features can correspond to coherent concepts at scale, though interpretability of individual features remains labor-intensive [EMERGING].

Probing classifiers assess whether internal representations encode properties such as syntax, truthfulness or demographics (Belinkov, 2022 survey), though the "probing paradox" — high probe accuracy may reflect information rather than use — is [CONTESTED]. Representation geometry (e.g., analyzing embedding spaces for concept structure) extends this analysis [EMERGING].

## 5. Mechanistic Interpretability

Mechanistic interpretability (MI) reverse-engineers the algorithms implemented by neural networks — a paradigm distinct from behavioral attribution [ESTABLISHED]. Early results identified "circuits" such as the indirect object identification (IOI) circuit in GPT-2 small (Wang et al., 2023) and induction heads responsible for in-context copying (Elhage et al., 2021). The "superposition" hypothesis — that networks pack more features than dimensions by storing them in near-orthogonal directions — was formalized in Toy Models of Superposition (Elhage et al., 2022), motivating sparse autoencoder feature discovery [EMERGING]. Crosscoders and transcoders extend SAE analysis to multi-layer features [EMERGING].

Scaling MI to frontier-scale models is the central challenge: feature counts grow combinatorially, automated interpretability pipelines are immature, and verified findings cover a small fraction of model behavior [EMERGING]. Nevertheless, MI has produced notable verified discoveries, including features and circuits associated with behaviors such as deception-relevant representations and refusal mechanisms in safety research [EMERGING]. Whether MI can yield reliable safety guarantees at deployment scale is [HYPOTHESIS].

## 6. Inherently Interpretable Models and Glass-Box Approaches

An alternative strategy constrains the model class for transparency. GAMs (Lou et al., 2013; InterpretML by Nori et al., 2019) model the response as a sum of univariate shape functions, capturing nonlinearity while remaining inspectable. Explainable boosting machines (EBM/Lou et al., 2013) and NAMs (Agarwal et al., 2021) generalize this. The broader glass-box toolkit includes falling-rule lists (Wang and Rudin, 2015), sparse scoring systems, and monotonic additive models — each trading flexibility for a transparent functional form whose parameters can be read directly [ESTABLISHED]. Self-explaining neural networks (Alvarez-Melis and Jaakkola, 2018) co-train a predictor with an explanation generator under faithfulness regularization, an approach that remains [EMERGING] because ensuring the explanation reflects the decision process is difficult. In practice, glass-box models are most credible where the accuracy gap is small — tabular data with moderate dimensionality — and least credible in high-dimensional perceptual domains [ESTABLISHED]. Rule-based systems (Chapter 13; AIIS-03-013) and decision trees remain competitive where interpretability is paramount, though accuracy gaps on complex data persist [ESTABLISHED]. "Glass-box" concept learners such as concept bottleneck models (Koh et al., 2020) force predictions through an intermediate layer of human-named concepts, enabling both explanation and intervention — at the cost of concept annotation and potential information loss [ESTABLISHED].

## 7. Historical Development and Comparative Positioning

Explainability concerns predate deep learning: rule-based expert systems were prized for their transparent inference traces (Chapter 13; AIIS-03-013), and early work on decision-tree induction explicitly valued interpretability [HISTORICAL]. The neural-network era initially treated interpretability as secondary; the 2013–2017 period produced the first wave of modern methods — occlusion, guided backprop, LIME, DeepLIFT, Grad-CAM and SHAP — roughly in that order [HISTORICAL]. The 2018 sanity-check critique and the 2019 attention critique forced methodological maturation: subsequent work emphasized axiomatic properties (completeness, sensitivity) and benchmark suites for attribution faithfulness [ESTABLISHED]. The 2021–2024 period saw the rise of (a) transformer-specific interpretability (mechanistic circuits), (b) concept and SAE-based approaches, and (c) regulatory-driven "glass-box" deployments [EMERGING].

Comparatively, model-agnostic methods (LIME, SHAP, Anchors) maximize portability at the cost of faithfulness guarantees tied to surrogate quality; gradient methods are fast but model-specific and often unfaithful under saturation; perturbation methods are simple and faithful-ish but computationally expensive and sensitive to masking strategy [ESTABLISHED]. Inherently interpretable models invert the trade-off: guaranteed transparency at measurable accuracy cost [ESTABLISHED]. Concept bottleneck and self-explaining neural networks occupy a middle ground whose benefits [CONTESTED] depend on whether intermediate representations remain meaningful.

| Family | Scope | Faithfulness basis | Cost | Main weakness |
|---|---|---|---|---|
| Inherently interpretable models | Global | Architectural guarantee | Low inference cost | Accuracy gap on complex data |
| Gradient saliency (Grad-CAM, IG) | Local | Axiomatic (IG) / heuristic | Low | Saturation, noise, visual plausibility ≠ faithfulness |
| Perturbation (LIME, occlusion) | Local | Surrogate fidelity | Medium–high | Instability, masking artifacts |
| Game-theoretic (SHAP) | Local/global | Axiomatic (Shapley) | High (exact), tractable approx. | Feature independence assumptions |
| Counterfactual (DiCE, Wachter) | Local | Optimization objective | Medium | Realism/causality of suggested changes |
| Concept/SAE | Representation | Concept alignment | Medium | Concept annotation, interpretability labor |
| Mechanistic interpretability | Internal | Circuit verification | Very high | Does not scale yet |

## 8. Limitations and Failure Modes

Several failure modes recur across the literature [ESTABLISHED]. Attribution methods can highlight features that are correlated with but causally irrelevant to the prediction; they can be unstable across similar inputs; adversarial perturbations can produce misleading explanations ("adversarial explanations"); and explanations generated by LLMs about other LLMs are plausibly-worded but unverified rationalizations. Faithfulness metrics themselves can be optimized without improving human understanding — a Goodhart-type concern [CONTESTED]. Distribution shift degrades both model and explanation validity: an attribution faithful on training data may mislead under drift [EMERGING]. Interpretability does not imply fairness or safety: a fully transparent model can still be discriminatory or harmful [ESTABLISHED]. Finally, explanations are audience-dependent — a heatmap useful to an ML engineer is noise to an end user — complicating the notion of a single "best" explanation [ESTABLISHED].

## 9. Algorithmic Details

To make the attribution families concrete, consider Integrated Gradients. Given a model $f$ and input $x$ with a baseline $x'$ (typically a zero or mean input), the attribution of feature $i$ is

$$\mathrm{IG}_i(x) = (x_i - x'_i) \times \int_{\alpha=0}^{1} \frac{\partial f\big(x' + \alpha (x - x')\big)}{\partial x_i}\, d\alpha,$$

approximated by $m$ discrete steps of the gradient. The completeness axiom guarantees $\sum_i \mathrm{IG}_i = f(x) - f(x')$ [ESTABLISHED], which distinguishes it from vanilla gradients whose attributions do not sum to the output change.

SHAP's KernelSHAP approximates Shapley values by weighted linear regression over coalitions: each coalition $S \subseteq N$ of features yields a prediction $f(S)$ (missing features marginalized), and values are fit by

$$\min_{\phi} \sum_{S \subseteq N} \pi_x(S)\left[ f(S) - \sum_{i \in S} \phi_i \right]^2,$$

with Shapley kernel weights $\pi_x(S) \propto \frac{(n-1)}{\binom{n}{|S|} |S| (n - |S|)}$ [ESTABLISHED]. Exact computation is exponential in $n$, motivating TreeSHAP (polynomial exact for trees) and sampling approximations for deep networks.

LIME's local surrogate solves

$$\xi(x) = \arg\min_{g \in G} \mathcal{L}(f, g, \pi_x) + \Omega(g),$$

where $\pi_x$ is an exponential kernel on perturbed samples and $\Omega$ penalizes complexity (e.g., $\ell_1$ for sparse linear explanations) [ESTABLISHED]. Its instability — small perturbations of the sample set yield different explanations — motivated work on stabilizing surrogates and deterministic variants [ESTABLISHED].

## 10. Evaluation: Faithfulness, Stability and Human Utility

Evaluating explanations proceeds on three levels [ESTABLISHED]. *Functionally-grounded* metrics test properties without humans: sensitivity and infidelity (Sundararajan et al., 2017) measure how attributions respond to input perturbations and how well they approximate the function's curvature; deletion/insertion tests (Petsiuk et al., 2018; same as ROAR-family) measure prediction degradation as top-attributed features are removed; and axiomatic checks verify completeness/sensitivity guarantees.

*Human-grounded* evaluation uses crowd workers to predict model outputs from explanations, measuring "simulatability" — a measure of whether explanations enable mental models [ESTABLISHED]. Studies consistently show explanations help only modestly over no explanation for prediction tasks, and that users over-trust [ESTABLISHED]. *Application-grounded* evaluation measures downstream outcomes — debugging speed, error detection, decision quality — where results are mixed and domain-dependent [CONTESTED]. Stability metrics (e.g., consistency under resampling, LIME reproducibility) are widely used but have limited construct validity [ESTABLISHED]. A persistent gap is the absence of a single metric correlating with explanation utility across methods and domains [EMERGING].

## 11. Applications and Deployment Practice

XAI is deployed most heavily in credit scoring, healthcare, recidivism and fraud detection, where adverse-action explanations are legally required in some jurisdictions [ESTABLISHED]. SHAP values dominate tabular explanations; Grad-CAM-style heatmaps dominate vision products; LLM-based rationales increasingly accompany AI outputs but are verbalized rather than verified [EMERGING]. In safety-critical ML, XAI supports incident analysis (which features drove the anomalous prediction), dataset auditing and bias detection via subgroup attribution [ESTABLISHED]. Mechanistic interpretability is being applied experimentally to frontier-model safety: detecting deception, identifying circuits that mediate harmful compliance, and auditing sparse-autoencoder features for risky behaviors [EMERGING]. Deployment practice increasingly favors "explanation-by-design" — shipping interpretable models alongside black-box ones — consistent with Rudin's (2019) recommendation [CONTESTED].

## 12. Regulatory, Applied and Research Agenda

Regulation increasingly mandates explanation-like artifacts: the EU AI Act requires transparency for certain systems, GDPR Article 22 grants rights around automated decisions, and sector rules (e.g., credit adverse-action notices) demand specific rationales [ESTABLISHED]. In practice, organizations deploy explanation dashboards and LLM-generated rationales; the epistemic status of LLM-produced explanations of their own behavior is [HYPOTHESIS] at best, since post-hoc verbal rationalization is not evidence of the actual decision process [ESTABLISHED caution].

Open problems [HYPOTHESIS/EMERGING]: defining explanation quality axioms that capture human utility and faithfulness simultaneously; scaling mechanistic interpretability to trillion-parameter models; causal explanations that respect the data-generating process; evaluating explanations under distribution shift; and reconciling the tension between model performance and transparency — whether an "accuracy–interpretability trade-off" is fundamental or an artifact of current architectures [CONTESTED].

## 13. XAI for Generative and Foundation Models

Explainability for generative models and foundation models is an active frontier. For image diffusion models, attribution methods (e.g., cross-attention maps between text tokens and image regions) are widely used to localize which prompts or regions influenced generation, though their faithfulness is [CONTESTED] [EMERGING]. For LLMs, interpretability tools include logit-lens analyses of intermediate layers, probing for encoded knowledge and truthfulness, sparse-autoencoder feature dictionaries, and circuit-level analysis of behaviors such as induction, copying and in-context learning [EMERGING]. Self-explanation — prompting a model to describe its reasoning — is convenient but epistemically weak: chain-of-thought traces are not guaranteed to reflect the computation that produced the answer, and models can produce faithful-looking but post-hoc rationales [ESTABLISHED caution; EMERGING debate]. Benchmarks for LLM interpretability (e.g., simulatability suites) remain immature compared with those for classical ML [EMERGING].

## 14. Open Research Problems

The research agenda for XAI [EMERGING] includes: (1) *unified explanation semantics* — a formal language in which explanations from different methods can be compared and composed; (2) *faithfulness under shift* — methods whose attributions remain valid under distribution change; (3) *causal grounding* — explanations that identify not just relevant features but the mechanisms by which features influence outcomes, connecting XAI to causal discovery (Chapter on Causal AI; AIIS-25-122); (4) *scalable mechanistic interpretability* — automated pipelines that enumerate, describe and verify features and circuits in frontier-scale models; (5) *interactive explanation* — systems where users interrogate models through dialogue, counterfactual queries and targeted perturbation rather than receiving static artifacts; (6) *explanation-aware training* — objectives that improve interpretability during training rather than bolting it on post-hoc; and (7) *evaluation infrastructure* — benchmarks measuring whether explanations actually improve human decision-making in realistic workflows rather than proxy tasks [EMERGING]. A deeper [HYPOTHESIS] question is whether explanation is even the right interface for oversight of highly capable systems, or whether verifiable guarantees (formal methods, sandboxing, behavioral testing) will dominate in safety-critical deployments.

## Conclusion / Synthesis

XAI is a mature subcorpus for post-hoc attribution methods and an emerging one for mechanistic interpretability and causal explanations. The strongest [ESTABLISHED] results concern method taxonomy, axiomatic attribution frameworks, and the demonstrated failure modes of naive saliency. The most consequential [CONTESTED] question is whether post-hoc explanations can support trustworthy deployment or whether only inherently interpretable models suffice for high-stakes decisions. For the corpus, XAI connects to fairness (Chapter on Trustworthy AI; AIIS-25-123), causal inference (Chapter on Causal AI; AIIS-25-122), safety/oversight (Division 21), and HCI work on explanation interfaces (Chapter 93; AIIS-19-093).

## Cross-References

- Chapter 93 (Human–AI Interaction, Trust and Oversight; AIIS-19-093) — explanation interfaces and trust calibration
- Chapter 101 (AI Evaluation Foundations; AIIS-21-101) — evaluation methodologies relevant to XAI faithfulness metrics
- Chapter 50 (Uncertainty, Knowledge Acquisition and Explanation; AIIS-09-050) — classical explanation in knowledge-based systems
- Chapter 127 (Neuro-symbolic AI; AIIS-25-127) — mechanistic interpretability and transparent reasoning hybrids
- Chapter 123 (Trustworthy AI; AIIS-25-123) — transparency as a trustworthiness requirement
- Causal AI subcorpus (AIIS-25-122) — causal explanations and counterfactual inference

## References / Further Reading

- Doshi-Velez, F. & Kim, B. (2017). "Towards a rigorous science of interpretable machine learning." arXiv:1702.08608.
- Lipton, Z. C. (2016). "The mythos of model interpretability." arXiv:1606.03490.
- Miller, T. (2019). "Explanation in artificial intelligence: Insights from the social sciences." Artificial Intelligence, 267, 1–38.
- Rudin, C. (2019). "Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead." Nature Machine Intelligence, 1(5), 206–215.
- Ribeiro, M. T., Singh, S. & Guestrin, C. (2016). "Why should I trust you?" KDD 2016, 1135–1144.
- Lundberg, S. M. & Lee, S.-I. (2017). "A unified approach to interpreting model predictions." NeurIPS 2017.
- Sundararajan, M., Taly, A. & Yan, Q. (2017). "Axiomatic attribution for deep networks." ICML 2017.
- Selvaraju, R. R. et al. (2017). "Grad-CAM: Visual explanations from deep networks." ICCV 2017.
- Adebayo, J. et al. (2018). "Sanity checks for saliency maps." NeurIPS 2018.
- Jain, S. & Wallace, B. C. (2019). "Attention is not explanation." NAACL 2019.
- Elhage, N. et al. (2021). "A mathematical framework for transformer circuits." Transformer Circuits Thread.
- Wang, K. et al. (2023). "Interpretability in the wild: A circuit for indirect object identification in GPT-2 small." ICLR 2023.
- Elhage, N. et al. (2022). "Toy models of superposition." Transformer Circuits Thread, Anthropic.
- Kim, B. et al. (2018). "Interpretability beyond feature attribution: Quantitative testing with concept activation vectors." ICML 2018.
- Koh, P. W. et al. (2020). "Concept bottleneck models." ICML 2020.
- Wachter, S., Mittelstadt, B. & Russell, C. (2017). "Counterfactual explanations without opening the black box." Harvard Journal of Law & Technology, 31(2), 841–887.
- Mothilal, R. K., Sharma, A. & Tan, C. (2020). "Explaining machine learning classifiers through diverse counterfactual explanations." FAT* 2020.
