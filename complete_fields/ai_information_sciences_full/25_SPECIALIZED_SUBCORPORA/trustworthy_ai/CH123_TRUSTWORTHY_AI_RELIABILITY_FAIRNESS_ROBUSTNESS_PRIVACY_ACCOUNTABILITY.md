---
domain_id: AIIS-25-123
title: Trustworthy AI — Reliability, Fairness, Robustness, Privacy and Accountability
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [trustworthy AI, AI reliability, fairness, robustness, privacy, accountability, AI governance, safety]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/trustworthy_ai/CH123_TRUSTWORTHY_AI_RELIABILITY_FAIRNESS_ROBUSTNESS_PRIVACY_ACCOUNTABILITY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Trustworthy AI — Reliability, Fairness, Robustness, Privacy and Accountability

## Abstract

Trustworthy AI is the umbrella subfield concerned with building AI systems that are *lawful, ethical and robust* — a formulation adopted by the European Commission's High-Level Expert Group on AI (HLEG, 2019), which enumerated seven requirements: human agency and oversight, technical robustness and safety, privacy and data governance, transparency, diversity/non-discrimination/fairness, societal and environmental well-being, and accountability. In practice, the trustworthiness agenda decomposes into technical properties (accuracy, calibration, robustness to adversarial and distributional shift, privacy preservation, fairness across protected groups) and socio-technical properties (explainability, accountability, human oversight, governance). This chapter surveys the major pillars: reliability and calibration, adversarial robustness and distribution shift, fairness definitions and impossibility results, privacy-preserving learning, accountability and audit, and the governance frameworks (NIST AI RMF, ISO/IEC 42001, EU AI Act) that operationalize trustworthiness. The evidence base is [ESTABLISHED] for individual properties in controlled settings and [CONTESTED] for whether they compose into "trustworthiness" at system level; fairness definitions in particular are provably incompatible in general [ESTABLISHED impossibility results]. Open problems include trustworthy evaluation at scale, compositional guarantees across the ML lifecycle, and empirical validation that governance mechanisms change outcomes [EMERGING].

## Keywords

trustworthy AI, reliability, calibration, adversarial robustness, distribution shift, fairness, privacy, accountability, AI governance, safety

## 1. Framing Trustworthiness

The concept of "trustworthy AI" is itself contested: it bundles normative commitments (fairness, dignity, accountability) with technical ones (robustness, accuracy, privacy), and different stakeholders weight these differently [CONTESTED]. The HLEG (2019) framework is the most influential formalization, listing seven key requirements and mapping them to assessment questions. A complementary framing decomposes trustworthiness into *technical robustness* (the system performs reliably under perturbations and shifts), *fundamental rights* (respect for privacy, non-discrimination, human dignity), and *societal* dimensions (environmental impact, labor effects) [ESTABLISHED]. Standards bodies have operationalized subsets: ISO/IEC 42001 (AI management systems, 2023) specifies organizational controls; NIST AI RMF (2023) provides a risk-management lifecycle (Govern, Map, Measure, Manage); the EU AI Act (2024) imposes legal obligations by risk tier [ESTABLISHED].

A key theoretical point is that trustworthiness properties are not independent: fairness interventions can reduce robustness; privacy noise can degrade accuracy and fairness; robustness techniques can increase privacy leakage surface; explainability constraints can conflict with accuracy [ESTABLISHED]. Understanding these trade-offs — sometimes called "impossibility" or "trade-off" results — is central to the field [ESTABLISHED]. Whether a single system can simultaneously satisfy all trustworthiness criteria is [CONTESTED] and likely depends on the application domain and stakes [EMERGING].

## 2. Reliability, Calibration and Uncertainty

Reliability concerns whether a system's outputs are correct, stable and predictable across conditions. *Calibration* — the alignment between predicted probabilities and empirical frequencies — is a core metric; modern deep networks are notoriously miscalibrated [ESTABLISHED]. Guo et al. (2017) showed temperature scaling (a single-parameter post-hoc calibration) substantially improves calibration on modern networks, while more expressive methods (isotonic regression, Dirichlet calibration, Bayesian approaches) handle richer miscalibration [ESTABLISHED]. *Selective prediction* (rejecting low-confidence inputs) and *conformal prediction* provide distribution-free coverage guarantees for prediction sets — a [ESTABLISHED] method for uncertainty quantification with finite-sample guarantees [ESTABLISHED].

*Reliability* also encompasses failure modes beyond accuracy: graceful degradation under missing data, out-of-distribution detection (detecting inputs far from training distribution), and monitoring for drift in production [ESTABLISHED]. Metrics include expected calibration error (ECE), Brier score, selective risk-coverage curves, and OOD detection scores (e.g., Mahalanobis distance, energy scores) [ESTABLISHED]. The challenge is that reliability guarantees are typically *marginal* (over the test distribution) rather than *conditional* (per subgroup or instance), which matters for high-stakes deployment [EMERGING].

## 3. Robustness: Adversarial and Distributional

Robustness has two main senses. *Adversarial robustness* addresses inputs crafted to fool the model: $\ell_p$-bounded perturbations, adversarial examples (Szegedy et al., 2014; Goodfellow et al., 2015), and defenses including adversarial training (Madry et al., 2018), certified defenses (interval bound propagation, randomized smoothing — Cohen et al., 2019), and detection [ESTABLISHED]. A key [ESTABLISHED] finding is the *accuracy–robustness trade-off*: improving adversarial robustness often reduces clean accuracy, and vice versa (Tsipras et al., 2019). Whether adversarial robustness is necessary for deployment depends on threat model — for many applications, the relevant threats are distributional shift and data poisoning rather than $\ell_\infty$ perturbations [CONTESTED].

*Distributional robustness* addresses performance under distribution shift: covariate shift ($P(X)$ changes), label shift ($P(Y)$ changes), concept drift ($P(Y \mid X)$ changes), and subpopulation shift [ESTABLISHED]. Methods include domain adaptation, invariant risk minimization (Arjovsky et al., 2019 — though its effectiveness is [CONTESTED]), distributionally robust optimization (DRO; Sagawa et al., 2020), and OOD generalization techniques [EMERGING]. The deeper challenge is that *no method can guarantee robustness to arbitrary shift* — robustness is always relative to an assumed shift family [ESTABLISHED].

## 4. Fairness: Definitions, Metrics and Impossibility

Fairness is the most contested pillar of trustworthy AI. Multiple incompatible definitions exist [ESTABLISHED]: *demographic parity* (equal positive rates across groups), *equalized odds* (equal TPR and FPR across groups; Hardt et al., 2016), *equal opportunity* (equal TPR), *calibration within groups*, *individual fairness* (similar individuals get similar outcomes), and *counterfactual fairness* (decision unchanged under counterfactual protected attribute; Kusner et al., 2017) [ESTABLISHED]. Kleinberg et al. (2017) proved that calibration and equalized odds are incompatible when base rates differ across groups — an impossibility result showing fairness criteria conflict in general [ESTABLISHED].

Mitigation operates at three stages: *pre-processing* (reweighting, resampling, fair representations), *in-processing* (fairness constraints or penalties during training), and *post-processing* (adjusting thresholds or scores) [ESTABLISHED]. The choice of fairness metric is value-laden and context-dependent; there is no universally "correct" definition [CONTESTED]. Intersectionality matters: group-level fairness can mask disparities at intersections of protected attributes [ESTABLISHED]. Measurement itself is fraught: protected attributes may be missing, proxies abound, and ground-truth labels may encode historical discrimination [ESTABLISHED]. The field increasingly recognizes fairness as a socio-technical problem requiring domain expertise and stakeholder participation, not merely an algorithmic fix [CONTESTED/EMERGING].

## 5. Privacy and Data Protection

Privacy-preserving learning addresses the risk that models leak information about training data. *Differential privacy* (Dwork, 2006) provides a rigorous guarantee: a mechanism is $(\varepsilon,\delta)$-DP if outputs are statistically indistinguishable under datasets differing in one record; DP-SGD (Abadi et al., 2016) applies this to deep learning via gradient clipping and noise addition [ESTABLISHED]. The privacy–utility trade-off is real: meaningful privacy budgets degrade accuracy, especially for small datasets or rare subgroups [ESTABLISHED]. *Federated learning* (McMahan et al., 2017) keeps data local and shares only model updates — a privacy-*enhancing* but not privacy-*guaranteeing* technique without additional protections (see Federated AI chapter; AIIS-25-124) [ESTABLISHED].

Other privacy risks include *membership inference* (determining whether a record was in training data; Shokri et al., 2017), *model inversion* and *attribute inference* attacks [ESTABLISHED]. Defenses include DP training, federated learning, secure enclaves, homomorphic encryption (limited practicality), and data minimization [ESTABLISHED]. Regulatory frameworks — GDPR, CCPA — impose legal privacy obligations independent of technical guarantees [ESTABLISHED]. The [CONTESTED] question is whether technical privacy (DP, FL) suffices for ethical privacy, or whether governance and consent are the real protections.

## 6. Accountability, Transparency and Human Oversight

Accountability asks: who is responsible when an AI system harms someone? This decomposes into *answerability* (can the decision be explained?), *auditability* (can the system's behavior be inspected?), and *redress* (can affected parties contest decisions?) [ESTABLISHED]. Mechanisms include explainability (Chapter 121; AIIS-25-121), logging and provenance, human-in-the-loop oversight, and governance structures assigning responsibility [ESTABLISHED]. *Transparency* has multiple senses: model transparency (inspectable internals), data transparency (known training data), and process transparency (documented development) — the EU AI Act emphasizes documentation and conformity assessment for high-risk systems [ESTABLISHED].

Human oversight is required for high-risk AI under the EU AI Act; meaningful oversight requires more than nominal human presence — it requires that humans have the authority, competence and time to intervene effectively [CONTESTED/EMERGING]. The "automation bias" literature shows humans tend to over-rely on algorithmic recommendations, undermining nominal oversight [ESTABLISHED]. Accountability also extends to *organizational* responsibility: deployers, developers and users may share liability differently across jurisdictions [CONTESTED].

## 7. Governance Frameworks and Standards

Formal governance frameworks operationalize trustworthiness [ESTABLISHED]. *NIST AI RMF* (2023) structures risk management as Govern–Map–Measure–Manage, with profiles for specific sectors; it is voluntary but widely adopted [ESTABLISHED]. *ISO/IEC 42001* (2023) specifies requirements for AI management systems — organizational processes, documentation, monitoring — analogous to ISO 27001 for security [ESTABLISHED]. The *EU AI Act* (2024) imposes legally binding obligations tiered by risk: unacceptable-risk practices are banned; high-risk systems require conformity assessment, risk management, data governance and human oversight; limited-risk systems require transparency disclosures [ESTABLISHED]. The *UNESCO Recommendation on AI Ethics* and OECD AI Principles provide non-binding normative frameworks [ESTABLISHED].

A persistent gap is the *implementation* gap: frameworks specify what should be done but provide limited guidance on how to measure whether it has been done [EMERGING]. Third-party auditing, conformity assessment bodies and AI incident databases (e.g., the AI Incident Database) are emerging infrastructure [EMERGING]. The [CONTESTED] question is whether governance frameworks can keep pace with rapidly evolving capabilities — regulatory lag is a structural concern [EMERGING].

## 8. Compositional Trustworthiness and System-Level Guarantees

Individual trustworthiness properties do not compose trivially. A system can be fair but not private; private but not robust; robust but not explainable; explainable but not accurate enough to be trustworthy [ESTABLISHED]. *Compositional* guarantees — certifying that a pipeline of models preserves desired properties — are largely open. For example, differentially private training followed by non-private fine-tuning can leak information; robust models can still be manipulated through prompt injection in agentic systems (Chapter 128; AIIS-25-128); fairness at the model level does not ensure fairness in the socio-technical system including data collection and deployment decisions [ESTABLISHED].

The emerging paradigm of *assurance cases* — structured arguments linking evidence to safety claims, borrowed from safety-critical engineering — offers a framework for system-level trustworthiness [EMERGING]. NIST and others advocate "AI assurance" combining technical evaluation, governance documentation and independent review [EMERGING]. Whether such frameworks can scale to foundation models with billions of parameters and opaque supply chains is [CONTESTED].

## 9. Empirical Evidence and Open Problems

Empirical evidence on trustworthy AI is mixed. *Established* findings: modern networks are miscalibrated; adversarial examples exist and are transferable; fairness criteria conflict; privacy attacks are practical; explanations can increase unwarranted trust [ESTABLISHED]. *Emerging* findings: scalable differential privacy is feasible for moderate utility loss; conformal prediction provides useful uncertainty; fairness interventions can be effective when the right metric is chosen [EMERGING]. *Contested* claims: that robustness training meaningfully improves real-world safety; that fairness metrics translate to societal benefit; that explainability improves decisions [CONTESTED].

Open problems include: trustworthy evaluation at scale (benchmarks that measure real-world trustworthiness rather than proxies); compositional assurance; trustworthy foundation models (aligning capabilities with values at scale); empirical validation that governance mechanisms change outcomes; and the fundamental tension between capability and control — more capable systems may be harder to make trustworthy [HYPOTHESIS].

The HLEG framework also includes *societal and environmental well-being* — a dimension often neglected in technical treatments. This encompasses labor-market displacement, environmental costs of training (energy, water, e-waste), dual-use risks, and the concentration of AI power in a few actors [ESTABLISHED]. Unlike accuracy or privacy, these harms are diffuse, long-horizon and hard to attribute to specific technical choices, making them resistant to the metrics-driven approaches that dominate the field [CONTESTED]. Some researchers argue they belong to AI ethics and governance rather than "trustworthy AI" per se; others argue that ignoring them renders the trustworthiness label hollow [CONTESTED].

## 10. Relation to Other Corpus Areas

Trustworthy AI intersects every division: fairness and ethics (Division 22, Chapter 106; AIIS-22-106), evaluation and safety (Division 21, Chapter 101; AIIS-21-101), HCI and oversight (Chapter 93; AIIS-19-093), privacy-preserving learning (Federated AI; AIIS-25-124), and all specialized subcorpora. It is the integrative subcorpus that connects technical properties to normative commitments.

## 11. Algorithmic Details

*Calibration* methods: temperature scaling divides logits by a scalar $T$ fitted on validation data to minimize NLL; isotonic regression fits a monotone mapping; Dirichlet calibration (Kull et al., 2019) generalizes temperature scaling with a matrix transformation and is more expressive for multi-class problems [ESTABLISHED]. *Conformal prediction* constructs prediction sets $C(x)$ with guaranteed marginal coverage $P(Y \in C(X)) \geq 1 - \alpha$ using quantiles of nonconformity scores on a calibration set — distribution-free but marginal, not conditional [ESTABLISHED].

*Differential privacy* in deep learning: DP-SGD clips per-sample gradients to norm $C$, adds Gaussian noise $\mathcal{N}(0, \sigma^2 C^2 I)$, and tracks a privacy budget via Rényi differential privacy composition; the noise multiplier $\sigma$ is chosen to achieve a target $(\varepsilon, \delta)$ under the moments accountant (Abadi et al., 2016) [ESTABLISHED]. Pseudocode:

```
for each batch B_t:
    for each sample x_i in B_t:
        g_i = ∇L(θ; x_i)
        g_i = g_i * min(1, C / ||g_i||)        # clip
    g_bar = (1/|B|) * (Σ g_i + N(0, σ²C²I))    # average + noise
    θ = θ - η * g_bar
```

*Fairness metrics* are computed on confusion matrices per group $g$: demographic parity requires $P(\hat{Y}=1 \mid G=g)$ equal across $g$; equalized odds requires $P(\hat{Y}=1 \mid Y=y, G=g)$ equal for all $y,g$; calibration requires $P(Y=1 \mid \hat{p}=p, G=g)$ equal. These formal definitions make incompatibility provable: when base rates $P(Y=1 \mid G=g)$ differ, calibration plus equal TPR/FPR cannot all hold simultaneously unless the predictor is trivial [ESTABLISHED].

## 12. Benchmarks, Evaluation and Audit Practice

Trustworthy AI is evaluated through specialized benchmarks and audits. *Robustness* benchmarks include ImageNet-C/ImageNet-P (corruptions, perturbations), adversarial attack suites (AutoAttack — Croce and Hein, 2020), and OOD benchmarks (ImageNet-O, iNaturalist shifts) [ESTABLISHED]. *Fairness* evaluation uses benchmark datasets with protected attributes (Adult, COMPAS, CelebA, Law School) and metrics across groups; tools include Fairlearn, AIF360, and What-If Tool [ESTABLISHED]. *Privacy* evaluation uses membership-inference attack success rates as an empirical proxy for privacy leakage [ESTABLISHED]. *Reliability* uses calibration curves, ECE, selective risk and OOD detection AUROC [ESTABLISHED].

*Audit practice* is emerging: algorithmic audits (both internal and external), conformity assessments under the AI Act, model cards and datasheets for datasets (Mitchell et al., 2019; Gebru et al., 2021), and AI incident reporting [EMERGING]. A persistent gap is that benchmarks measure *proxy* properties — a model can score well on fairness metrics while producing unjust outcomes, or pass robustness benchmarks while failing under real-world shift [CONTESTED]. Third-party audits face access limitations: auditors rarely get full model access, training data or deployment context, weakening their conclusions [EMERGING].

## 13. Historical Development and Comparative Positioning

Trustworthy AI emerged from several strands converging in the mid-2010s: the adversarial ML literature (2014–2015), algorithmic fairness work catalyzed by ProPublica's COMPAS investigation (2016) and subsequent impossibility results (2017), differential privacy maturation (Dwork 2006 → DP-SGD 2016 → deployment in industry), and explainability research (2016–2018) [HISTORICAL]. The term "trustworthy AI" crystallized with the HLEG guidelines (2019) and was operationalized by NIST AI RMF (2023), ISO/IEC 42001 (2023) and the EU AI Act (2024) [HISTORICAL]. Earlier strands include safety engineering (system safety, dependability) and technology assessment, which provide methodological precedent but address different failure models [HISTORICAL].

Comparatively, *reliability* is the most technically mature pillar; *fairness* is the most contested; *privacy* has the strongest formal guarantees (DP) but weakest deployment adoption; *accountability* is the least technically developed, relying on governance rather than algorithms [ESTABLISHED]. The field's trajectory suggests trustworthiness will be delivered as *processes and governance* more than as properties of individual models [EMERGING].

## 14. Applications and Case Evidence

Trustworthy AI methods are deployed across sectors [ESTABLISHED]. *Healthcare*: calibrated diagnostic models, fairness audits for clinical risk scores, privacy-preserving federated training across hospitals (e.g., the MELLODDY project, Sheller et al., 2020). *Finance*: fair lending compliance, adversarial robustness for fraud detection, explainability for adverse-action notices [ESTABLISHED]. *Criminal justice*: risk-assessment audits (COMPAS, PSA), though deployment remains controversial [CONTESTED]. *Content moderation*: robustness to adversarial manipulation, fairness across demographic groups, privacy in user data [ESTABLISHED]. *Autonomous systems*: safety cases, runtime monitoring, formal verification (Chapter 128; AIIS-25-128). Evidence of *societal* benefit from fairness/robustness interventions is thinner than evidence of technical metric improvement [CONTESTED].

## 15. Trustworthy Foundation Models and Frontier Challenges

Foundation models strain the trustworthiness framework in ways classical ML did not [EMERGING]. Their scale makes full evaluation infeasible — benchmarks sample behavior but cannot certify it; their generality means a single model serves many contexts, complicating context-specific assurance; their training data is vast and partially opaque, weakening data-governance claims; and their capabilities (code generation, tool use, persuasion) create risks beyond discrimination and privacy, including misuse, manipulation and autonomous harm [EMERGING]. The EU AI Act's high-risk categories may not cleanly capture foundation models' diffuse risks, and conformity assessment bodies face novel technical challenges [CONTESTED].

Emerging approaches include: *model cards* and *system cards* documenting capabilities and limitations (Mitchell et al., 2019; Anthropic, OpenAI system cards); *red teaming* as a trustworthiness practice (Ganguli et al., 2022); *constitutional AI* and RLHF as alignment mechanisms — though whether these produce genuine trustworthiness or surface compliance is [CONTESTED]; *interpretability* tools for auditing internals (Chapter 121; AIIS-25-121); and *third-party evaluation* by independent auditors (e.g., METR, Apollo Research) [EMERGING]. The deepest [HYPOTHESIS] question is whether trustworthiness can be *engineered* at all for systems whose behavior emerges from scale, or whether it requires fundamentally different architectures — e.g., formally verified components, constrained action spaces, or human-in-the-loop architectures that bound autonomy [EMERGING].

## 16. Synthesis and Implications for Practice

For practitioners, the trustworthiness agenda translates into concrete engineering and governance practices [EMERGING]. *Measure what matters*: deploy calibration monitoring, drift detection, fairness audits and privacy budgets as first-class observability signals, not afterthoughts [ESTABLISHED]. *Document assumptions*: model cards, datasheets and system cards should record training data, intended use, known limitations and evaluated risks — enabling downstream accountability [ESTABLISHED]. *Design for contestability*: high-stakes systems should support human review, appeal mechanisms and override paths — trustworthiness includes the ability to challenge decisions [CONTESTED]. *Adversarial thinking*: assume attackers will probe ML systems; build adversarial robustness, anomaly detection on inputs, and incident response for ML failures [ESTABLISHED]. *Privacy by design*: minimize data collection, apply DP where feasible, and prefer federated or on-device processing when appropriate [ESTABLISHED].

For researchers, the open problems are substantial: compositional guarantees across pipelines, trustworthy evaluation at foundation-model scale, fairness metrics that connect to justice outcomes, and empirical studies of whether governance frameworks change behavior [EMERGING]. For policymakers, the challenge is translating principles into enforceable requirements without stifling innovation — the EU AI Act's risk-tiered approach is one model, but implementation guidance remains thin [EMERGING]. The deepest implication is cultural: trustworthiness cannot be bolted on post-hoc; it must be embedded in development processes, organizational incentives and accountability structures from the start [CONTESTED].

## Conclusion / Synthesis

Trustworthy AI is best understood not as a single property but as a *portfolio* of technical and socio-technical commitments whose interactions are complex and often conflicting. The [ESTABLISHED] core includes calibration methods, adversarial robustness techniques, fairness impossibility results, differential privacy guarantees and governance frameworks. The [EMERGING] frontier includes compositional assurance, trustworthy foundation models and empirical governance evaluation. The [CONTESTED] question is whether "trustworthiness" can be achieved as a system property or remains an aspiration assembled from imperfect components. For the corpus, this subcorpus is the connective tissue between technical AI, ethics, law and society.

## Cross-References

- Chapter 106 (Ethical Foundations of AI; AIIS-22-106) — normative foundations of trustworthiness
- Chapter 101 (AI Evaluation Foundations; AIIS-21-101) — evaluation methodologies
- Chapter 93 (Human–AI Interaction; AIIS-19-093) — oversight, trust calibration and accountability interfaces
- Chapter 121 (Explainable AI; AIIS-25-121) — transparency and explanation
- Chapter 124 (Federated AI; AIIS-25-124) — privacy-preserving distributed learning
- Chapter 123 itself integrates with all specialized subcorpora

## References / Further Reading

- High-Level Expert Group on AI (2019). "Ethics Guidelines for Trustworthy AI." European Commission.
- NIST (2023). "AI Risk Management Framework." NIST AI 100-1.
- ISO/IEC 42001:2023. "Information technology — Artificial intelligence — Management system."
- European Parliament and Council (2024). "Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (AI Act)."
- Guo, C. et al. (2017). "On calibration of modern neural networks." ICML 2017.
- Vovk, V., Gammerman, A. & Shafer, G. (2005). *Algorithmic Learning in a Random World*. Springer.
- Szegedy, C. et al. (2014). "Intriguing properties of neural networks." ICLR 2014.
- Goodfellow, I. J., Shlens, J. & Szegedy, C. (2015). "Explaining and harnessing adversarial examples." ICLR 2015.
- Madry, A. et al. (2018). "Towards deep learning models resistant to adversarial attacks." ICLR 2018.
- Cohen, J. M., Rosenfeld, E. & Kolter, J. Z. (2019). "Certified adversarial robustness via randomized smoothing." ICML 2019.
- Tsipras, D. et al. (2019). "Robustness may be at odds with accuracy." ICLR 2019.
- Hardt, M., Price, E. & Srebro, N. (2016). "Equality of opportunity in supervised learning." NeurIPS 2016.
- Kleinberg, J., Mullainathan, S. & Raghavan, M. (2017). "Inherent trade-offs in the fair determination of risk scores." ITCS 2017.
- Kusner, M. J. et al. (2017). "Counterfactual fairness." NeurIPS 2017.
- Dwork, C. (2006). "Differential privacy." ICALP 2006.
- Abadi, M. et al. (2016). "Deep learning with differential privacy." CCS 2016.
- Shokri, R. et al. (2017). "Membership inference attacks against machine learning models." IEEE S&P 2017.
- McMahan, H. B. et al. (2017). "Communication-efficient learning of deep networks from decentralized data." AISTATS 2017.
- Arjovsky, M., Bottou, L., Gulrajani, I. & Lopez-Paz, D. (2019). "Invariant risk minimization." arXiv:1907.02893.
- Sagawa, S. et al. (2020). "Distributionally robust neural networks." ICLR 2020.
