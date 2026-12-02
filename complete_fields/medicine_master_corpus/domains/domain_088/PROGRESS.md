---
title: "DOMAIN 088 — PROGRESS RECORD"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_088/PROGRESS.md
document_type: meta
last_reviewed: 2026-11-30
domain: "Artificial Intelligence, Machine Learning and Computational Medicine"
department: "XVIII — Medical Technology and Digital Health"
target: "~75,000 words"
status: IN PROGRESS
---
# DOMAIN 088 — PROGRESS RECORD

**Domain:** Artificial Intelligence, Machine Learning and Computational Medicine
**Department:** XVIII — Medical Technology and Digital Health
**Target:** ~75,000 words
**Status:** IN PROGRESS

## Installments

| Part | File | Coverage | Words (approx) | Status |
|------|------|----------|----------------|--------|
| 001 | treatise_part001.md | Domain charter, master chapter hierarchy, history, medical data, ML taxonomy, deep learning/training/evaluation, imaging/NLP/predictive/drug-discovery applications, technical detail, synthesis | ~5,183 | complete |
| 002 | treatise_part002.md | CDS AI, diagnostic/FDA devices, genomics/proteomics, drug repurposing, federated learning, ethics/liability, regulation, validation, safety/data quality, XAI/Human-AI collaboration, implementation, case studies, future directions, methodological appendix | ~5,053 | complete |
| 003 | treatise_part003.md | AI/ML fundamentals: learning paradigms, architectures, training paradigms, evaluation metrics, validation taxonomy, drift/monitoring, missingness/leakage/bias/splitting/harmonization/synthetic data/privacy | ~3,189 | complete |
| 004 | treatise_part004.md | Evaluation and validation science: estimands, discrimination/calibration, decision curves/net benefit, validation design, subgroup/fairness, uncertainty, reporting guidelines, prospective trials, monitoring, evidence lifecycle | ~6,886 | complete |
| 005 | treatise_part005.md | Computational medicine and emerging AI: systems biology/network medicine, QSP/PBPK, hybrid/causal models, digital twins/in silico trials, real-time physiological AI, foundation/multimodal/agentic systems, validation/governance | ~6,973 | complete |
| 006 | treatise_part006.md | Model pathologies (CG-06): pathology taxonomy, shortcut learning, label leakage, dataset shift taxonomy, confounding/indication/target misspecification, adversarial fragility, fairness failure modes and impossibility results, silent failure/OOD/abstention, case material (chest X-ray, sepsis EWS, dermatology, readmission), mitigation limits, foundation-model pathologies, incident reporting | ~6,919 | complete |
| 007 | treatise_part007.md | Clinical applications and special populations (CG-12–CG-18): diagnostic reasoning AI, treatment/prognosis models and causal limits, surgical/procedural AI, pediatrics, geriatrics, pregnancy, rare disease, low-resource/global health, health equity/intersectionality, research methodology (CG-19), readiness framework and reference tables (CG-23) | ~6,746 | complete |

## Completed sections (through Part 007)

- Domain charter, scope, boundaries and working definition of medical AI
- Full 23-chapter-group hierarchy aligned to Department XVIII blueprint
- Historical development from symbolic expert systems to deep learning and LLM-era medicine
- Medical data anatomy: imaging, EHR/structured data, clinical text, waveforms, omics
- ML taxonomy: supervised, unsupervised/self-supervised, reinforcement, generative/foundation models
- Deep learning foundations: CNNs, temporal/transformer architectures, GNNs, representation learning
- Training, validation, metrics, calibration, interpretability, uncertainty and deployment architecture
- Clinical applications: medical imaging, clinical NLP, predictive analytics, drug discovery
- Clinical decision support AI architecture, workflow integration, alert fatigue and automation bias
- Diagnostic AI and FDA/SaMD framing, imaging and risk-model devices, post-market change control
- AI in genomics/proteomics, protein modeling, drug repurposing, trial optimization and pharmacovigilance
- Federated learning, privacy-preserving training and its limits
- AI ethics: bias/fairness, transparency/explainability, accountability, liability, consent, labor/environmental ethics
- Regulatory frameworks: FDA SaMD/good machine learning practice, EU AI Act, reporting guidelines, post-market surveillance
- Safety: data quality, distribution shift, shortcut learning, adversarial risk, rare diseases, incident response
- Human-AI collaboration, clinician/patient literacy, implementation science and organizational governance
- Case studies: diabetic retinopathy screening, sepsis prediction, computational pathology
- Future directions: foundation/multimodal models, agentic systems, causal/personalized AI, adaptive regulation, global health equity
- Methodological appendix for rigorous evaluation and open questions for future installments
- Learning paradigms and architectures for clinical data: supervised/unsupervised/semi-supervised/self-supervised/RL, CNN/RNN/transformer/U-Net/ViT/GNN/foundation models, weak supervision, MIL, active learning, transfer/few-shot learning, prompting/RAG/CoT/RLHF
- Evaluation metrics and data substrate: discrimination, calibration, clinical utility, fairness metrics, validation taxonomy, drift, missingness, leakage, bias taxonomy, splitting strategy, harmonization/federated learning, synthetic data, privacy/governance
- Evaluation and validation science: estimands and prediction targets, reference-standard quality, discrimination/ranking metrics, calibration and Brier decomposition, threshold operating points, decision curves/net benefit, cost/resource consequences, internal/external/temporal/geographic/site/prospective validation, cluster-aware splitting, subgroup and intersectional fairness, uncertainty/OOD detection, reporting guidelines, evidence synthesis, prospective trial designs, post-deployment monitoring, model cards, negative results/retirement
- Computational medicine and emerging AI: mechanistic vs statistical traditions, systems biology/network medicine, multi-omics, perturbation/causal networks, QSP/PBPK, mechanism-based PD, AI in QSP, hybrid mechanistic–statistical models, causal inference/counterfactuals, digital twins, in silico trials/synthetic populations, real-time physiological AI/streaming/closed-loop systems, foundation/multimodal/RAG/agentic systems, scenario planning, multiscale modeling, uncertainty propagation, interpretability, open problems, data infrastructure/open science, validation/governance, implementation/learning health systems, workforce/translation
- Model pathologies: taxonomy of failure modes, shortcut learning mechanisms and detection, label leakage forms and prevention, dataset shift taxonomy (covariate/prior/concept/label/compound), confounding by indication and target misspecification, selection/verification/spectrum bias, adversarial fragility and robustness testing, fairness impossibility results and mitigation limits, silent failure/OOD detection/abstention, case material, mitigation limits, foundation-model pathologies, pathology-aware evaluation design, incident reporting
- Clinical applications and special populations: differential diagnosis AI approaches and evaluation problems, treatment/prognosis models and causal-effect estimation limits, surgical/procedural AI maturity and pathologies, pediatrics/geriatrics/pregnancy/rare disease/low-resource settings/health equity considerations, intersectionality and community governance, reproducibility/living evidence/registries/grading AI evidence, application-readiness framework, readiness and special-population reference tables

## Remaining

- Expand all chapters toward the ~75,000-word domain target; current coverage is ~40,952 words across seven parts and remains uneven rather than exhaustive.
- Deepen CG-05 further: loss functions, optimization dynamics, regularization, uncertainty quantification, causal ML, multimodal fusion internals and model compression/deployment constraints.
- Deepen CG-06 further: quantitative worked examples of shortcut detection, formal leakage-prevention pipelines, adversarial robustness benchmarks specific to clinical modalities, fairness metric conflicts under intersectionality, and foundation-model pathology evaluation.
- Deepen CG-11 further: item-level TRIPOD+AI/PROBAST/DECIDE-AI/CONSORT-AI/SPIRIT-AI/STARD-AI/CLAIM detail, formal calibration equations, head-to-head trial designs and quantitative worked examples.
- Deepen CG-12–CG-18 further: case-level detail on deployed diagnostic/prognostic systems, formal causal-identification assumptions for treatment-effect models, regulatory pathways for autonomous/assistive surgical devices, and quantitative equity-stratified performance data.
- Deepen CG-19 further: detailed TRIPOD+AI/PROBAST/DECIDE-AI reporting mechanics, registry design, living-review methodology, and AI-specific risk-of-bias tools.
- Deepen CG-20 selectively: agentic evaluation, closed-loop safety, foundation-model privacy/memorization, causal discovery limits and real-world physiological monitoring.
- Add CG-23 synthesis/reference archive: algorithm tables, metrics tables, regulatory pathway tables, reporting guideline tables, glossary expansion, bibliography/cross-references (two seed tables added in Part 007: readiness by application domain; special-population considerations).
- Add more case material and quantitative examples where appropriate, while preserving educational—not clinical—framing.
- Quality audit for consistency with blueprint, terminology and corpus cross-domain boundaries.

## Unresolved questions carried forward

- How should continuously updating medical AI be validated and regulated without sacrificing safety?
- What liability allocation best reflects developer, institution, clinician and regulator responsibilities?
- How can fairness be operationalized when demographic parity, calibration and clinical utility conflict?
- How should generative AI be evaluated for clinical reasoning rather than linguistic fluence?
- How can federated learning preserve privacy without masking site-level bias or governance gaps?
- How can rare-disease and low-resource settings benefit from AI without widening inequity?
- How should mechanistic and digital-twin models be validated for counterfactual claims that cannot be directly observed?
- How should agentic systems be governed when errors can compound across tool use, memory and planning steps?
- How can hybrid mechanistic–statistical models communicate uncertainty across learned and encoded components?
- How can shortcut forensics reliably identify which features a model uses, not just that shortcuts exist?
- How should fairness trade-offs be adjudicated when demographic parity, calibration and clinical utility conflict across intersectional groups?
- What evidence standard is appropriate for rare diseases and low-resource settings where traditional trials are infeasible?
- How should foundation-model pathologies (memorization, prompt sensitivity, pretraining shortcut entrenchment) be evaluated and disclosed?

## Continuity instructions for next installment

Continue with CG-20 advanced/emerging research (agentic evaluation, foundation-model governance, causal discovery) or expand CG-23 synthesis/reference archive (algorithm tables, metrics tables, regulatory pathway tables, reporting guideline tables, glossary). Maintain the corpus discipline established in Parts 001–007: distinguish algorithmic performance, analytical validity, clinical validity and clinical utility; distinguish prediction, simulation and counterfactual claims; treat labels as claims rather than ground truth; emphasize external/prospective evidence and subgroup analysis; apply the Part 006 pathology framework (shortcut learning, leakage, shift, fairness, silent failure) to every new application context; never present educational content as clinical guidance.
