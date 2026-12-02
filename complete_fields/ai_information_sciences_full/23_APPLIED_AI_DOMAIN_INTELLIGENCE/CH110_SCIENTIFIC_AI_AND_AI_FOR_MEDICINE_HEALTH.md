---
domain_id: AIIS-23-110
title: Scientific AI and AI for Medicine and Health — Discovery, Prediction, and Clinical Deployment
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24-retry
keywords: [scientific AI, AI for science, drug discovery, medical imaging, clinical decision support, protein structure, AlphaFold, medical AI, digital twins, hypothesis generation]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/23_APPLIED_AI_DOMAIN_INTELLIGENCE/CH110_SCIENTIFIC_AI_AND_AI_FOR_MEDICINE_HEALTH.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Scientific AI and AI for Medicine and Health — Discovery, Prediction, and Clinical Deployment

## Abstract

This chapter covers two of the highest-stakes application domains of AI: **scientific AI** (AI for mathematics, physics, chemistry, biology, materials, astronomy, and earth sciences) and **AI for medicine and health** (imaging, clinical decision support, drug discovery, molecular modeling, personalized medicine, and health information systems). Both domains share a defining pattern: AI systems achieve remarkable performance on narrow, well-specified subtasks while struggling with the open-ended, causal, and uncertainty-laden problems that characterize expert scientific and clinical work [ESTABLISHED]. In scientific AI, landmark systems — AlphaFold's protein-structure prediction (CASP14 victory, 2020), FunSearch/AlphaTensor for mathematical discovery, and weather/climate emulators — demonstrate that machine learning can accelerate discovery, though whether they constitute "AI scientists" remains contested [CONTESTED]. In medicine, AI achieves expert-level performance on specific diagnostic tasks but faces barriers of validation, regulation, equity, and clinical integration that limit real-world impact [ESTABLISHED]. We examine the methodological foundations (surrogate modeling, simulation-based inference, foundation models for science), the evidence base (randomized trials vs. retrospective benchmarks), the regulatory landscape (FDA/EMA frameworks), and the open problems — connecting to Chapters 105 (safety), 107 (fairness in clinical algorithms), 108 (health privacy), 117 (emerging directions), and 120 (open problems).

## Keywords

scientific AI, AI for science, drug discovery, medical imaging, clinical decision support, protein structure, AlphaFold, medical AI, digital twins, hypothesis generation

## 1. Introduction: AI in High-Stakes Domains

Scientific discovery and medical care are the domains where AI's potential benefits are largest and its failure costs most severe. A wrong prediction in materials science wastes research funds; a wrong diagnosis kills patients [ESTABLISHED]. These domains share structural features that distinguish them from consumer AI: (a) ground truth is often unavailable, delayed, or itself uncertain (the "label problem" — we rarely know the true causal state of a patient or material); (b) distribution shift is endemic — models trained on historical data encounter novel diseases, patient populations, and experimental conditions; (c) the cost of false negatives and false positives is asymmetric and ethically charged; and (d) expert oversight is not optional — clinicians and scientists remain legally and ethically responsible [ESTABLISHED].

The central question for both domains is whether AI *augments* expert judgment or *replaces* it — and the evidence increasingly suggests augmentation is the realistic near-term mode [EMERGING consensus]. This chapter surveys the state of the art in each domain, the gap between benchmark performance and clinical/scientific validity, and the governance challenges that determine whether demonstrated capability translates into benefit [ESTABLISHED].

## 2. Scientific AI: AI as a Tool for Discovery

### 2.1 Foundational approaches

Scientific AI encompasses several distinct methodological families [ESTABLISHED]:

**Surrogate and emulation modeling.** When physical simulations are too slow for real-time use or optimization (climate models, CFD, materials DFT), ML models learn to approximate the simulator's input-output mapping. Weather emulators (e.g., FourCastNet, GraphCast, Pangu-Weather) now produce medium-range forecasts competitive with operational numerical models at a fraction of compute cost [ESTABLISHED]. Surrogates enable uncertainty quantification, inverse problems, and design optimization — but inherit simulator biases and can be confidently wrong outside training distributions [ESTABLISHED/CONTESTED].

**Simulation-based inference (SBI).** When the forward model is known but intractable, SBI learns the posterior $p(\theta \mid x)$ over parameters $\theta$ given observations $x$ by training on simulated data — used in cosmology, particle physics, and systems biology [EMERGING]. This connects directly to likelihood-free inference and amortized Bayesian methods (see Chapter 2 and Chapter 49).

**Foundation models for science.** Large pretrained models are being adapted across scientific domains: protein language models (ESM, ProtTrans), molecular foundation models (Uni-Mol, MoLFormer), materials models, and scientific LLMs trained on literature. Their advantage is transfer — a model pretrained on millions of proteins generalizes to downstream tasks (function prediction, design) with minimal fine-tuning [EMERGING].

### 2.2 Landmark achievements

**Protein structure prediction.** AlphaFold2's victory at CASP14 (2020) — predicting protein 3D structures from amino-acid sequences with near-experimental accuracy — is widely regarded as the most consequential AI-for-science result to date [ESTABLISHED]. The AlphaFold Database now provides predicted structures for over 200 million proteins, effectively solving a 50-year grand challenge for many use cases [ESTABLISHED]. Impact spans drug discovery, enzyme design, and evolutionary biology. Limitations: predictions are static snapshots (proteins are dynamic), confidence varies by protein class, and the model predicts structure from sequence — it does not predict function, interactions, or folding pathways [ESTABLISHED/CONTESTED on scope].

**Mathematical discovery.** AlphaGeometry (DeepMind, 2024) solved olympiad-level geometry problems by combining a language model with a symbolic deduction engine — a neuro-symbolic approach (see Chapter 15). FunSearch discovered new mathematical constructions (e.g., for the cap set problem) by evolving programs in a code-search loop [ESTABLISHED]. These systems demonstrate that LLM-guided search can produce novel mathematics, though they augment rather than replace mathematical intuition [EMERGING].

**Materials and chemistry.** GNoME (Google DeepMind, 2023) predicted 2.2 million new stable crystal structures — expanding the known stable-materials count by an order of magnitude — with a subset experimentally validated [ESTABLISHED]. AI-accelerated materials discovery pipelines now combine generative models, active learning, and robotic synthesis [EMERGING].

**Drug discovery.** Insilico Medicine's AI-discovered molecule for idiopathic pulmonary fibrosis entered clinical trials (2023); BenevolentAI's baricitinib repurposing for COVID-19 was identified by AI in early 2020 [ESTABLISHED/HISTORICAL]. The realistic assessment: AI accelerates target identification, molecule generation, and trial design, but the attrition rate from preclinical to approved drug remains ~90% — AI has not fundamentally altered the underlying biology bottleneck [CONTESTED].

### 2.3 The "AI scientist" question

Whether AI systems can conduct autonomous scientific research — generating hypotheses, designing experiments, interpreting results — is a frontier question [CONTESTED]. Current systems (e.g., Sakana AI's "AI Scientist" prototype, 2024) can generate research ideas and write papers, but quality control, novelty assessment, and the ability to recognize genuinely surprising results remain limited [EMERGING]. The deeper question — whether scientific discovery requires understanding that current AI lacks — connects to Chapter 117's discussion of AGI and to Chapter 5's philosophy-of-mind debates [CONTESTED].

## 3. AI for Medicine and Health

### 3.1 Medical imaging

AI achieves expert-level or superhuman performance on narrow imaging tasks [ESTABLISHED]: diabetic retinopathy detection (FDA-cleared IDx-DR, 2018), chest X-ray triage, mammography screening, dermatology classification, and radiology report generation. The pattern is consistent: high performance on curated datasets, degradation on real-world data with distribution shift [ESTABLISHED]. Regulatory approvals exist for hundreds of AI medical devices, predominantly radiology [ESTABLISHED]. Key challenges: the "last mile" problem (integration into clinical workflow), alert fatigue from false positives, automation bias (over-reliance on AI recommendations — documented in studies where clinicians defer to incorrect AI outputs), and dataset biases producing disparities across patient demographics [ESTABLISHED/CONTESTED].

### 3.2 Clinical decision support and predictive analytics

CDS systems range from rule-based alerts to ML risk predictors (sepsis prediction, deterioration detection, readmission risk). The evidence base is mixed: many deployed CDS tools show no measurable outcome improvement in randomized trials; some increase alert burden without reducing harm [ESTABLISHED]. The sepsis-prediction literature illustrates the problem — Epic's Sepsis Model, widely deployed, was found in a 2021 JAMA Internal Medicine study to have poor sensitivity/specificity in external validation despite strong internal performance [ESTABLISHED]. Predictive models for clinical deterioration (e.g., Epic's Deterioration Index) show promise but require careful implementation [EMERGING].

### 3.3 Drug discovery and molecular AI

Beyond §2.2, AI for drug discovery spans: target identification (genomics, proteomics), molecular generation (diffusion models for 3D molecular structure — e.g., EquiBind, DiffSBDD), ADMET prediction, clinical trial design and patient matching, and real-world evidence analysis [ESTABLISHED/EMERGING]. The bottleneck has shifted from molecule generation to *validation* — generating candidate molecules is now cheap; demonstrating efficacy and safety is not [EMERGING]. Foundation models for biology (AlphaFold, ESM, molecular LLMs) are creating a "protein engineering" capability analogous to LLMs for language [EMERGING].

### 3.4 Personalized medicine and clinical NLP

Personalized medicine uses genomic, phenotypic, and longitudinal data to tailor treatment. AI contributes via polygenic risk scores (limited clinical utility so far), pharmacogenomics (drug-response prediction), and digital phenotyping from wearables and EHRs [EMERGING]. Clinical NLP extracts structured information from unstructured notes — enabling cohort identification, trial matching, and population-health analytics [ESTABLISHED]. The "foundation model for medicine" direction — large models trained on medical text, images, and structured data — is emerging rapidly (e.g., Med-PaLM, GPT-4-class medical models) but faces regulatory and safety challenges [EMERGING].

### 3.5 Health information systems and population health

AI in HIS includes: clinical documentation automation, medical coding, prior authorization, claims processing, and population-health surveillance [ESTABLISHED]. The equity implications are significant: algorithms used for resource allocation (e.g., the Optum/UnitedHealthcare algorithm that prioritized white patients over sicker Black patients, exposed in a 2019 Science investigation) demonstrate how ostensibly neutral cost-prediction models encode racial bias [ESTABLISHED]. See Chapter 107 for the fairness analysis; here we note the clinical stakes [ESTABLISHED].

## 4. Cross-Cutting Challenges

### 4.1 Validation and the evidence gap

The dominant methodological problem in both domains is the gap between retrospective benchmark performance and prospective clinical/scientific validity [ESTABLISHED]. Benchmarks (e.g., CheXpert, MedMNIST, CASP) are curated, clean, and often unrepresentative of deployment conditions. The field's maturation requires: external validation on diverse populations, prospective randomized trials, continuous post-market monitoring, and transparent reporting of failures [EMERGING]. The FDA's predetermined change control plan (PCCP) framework for AI/ML devices — allowing manufacturers to update algorithms within pre-specified bounds — is an attempt to manage this [ESTABLISHED].

### 4.2 Regulatory frameworks

Medical AI is regulated as a medical device (FDA 510(k)/De Novo/PMA pathways; EU MDR/IVDR). The FDA's AI/ML-based SaMD action plan (2021) and PCCP framework attempt to adapt device regulation to continuously learning systems [ESTABLISHED]. The core tension: traditional device regulation assumes a fixed product; ML systems evolve, and the "locked algorithm" vs. "adaptive algorithm" distinction determines regulatory burden [CONTESTED]. Software as a Medical Device (SaMD) classification depends on intended use — a CDS tool that recommends vs. one that merely displays information faces different requirements [ESTABLISHED].

### 4.3 Equity and access

Both domains face documented disparities: medical AI models trained predominantly on lighter-skinned patients underperform on darker skin; genomic databases are overwhelmingly European-ancestry; scientific datasets underrepresent researchers and institutions from the Global South [ESTABLISHED]. The result is a risk that AI widens rather than narrows health and scientific inequality [EMERGING]. Mitigations — diverse training data, federated learning across institutions, open scientific data — are active but incomplete [EMERGING].

### 4.4 The human-AI collaboration question

The evidence on human-AI collaboration in medicine is nuanced: AI assistance improves performance when it augments human judgment, but can degrade it when humans defer excessively (automation bias) or when AI errors are correlated with human blind spots [ESTABLISHED/CONTESTED]. The design challenge — how to present AI outputs to preserve appropriate trust and skepticism — connects to Chapter 19's HAI framework [ESTABLISHED].

## 5. Epidemiology, Public Health, and Digital Health

A distinct subdomain applies AI to population-level health rather than individual patients. **Epidemiological modeling** uses ML to forecast disease spread (COVID-19 forecasting models ranged from statistical time-series to mechanistic hybrids; the CDC's ensemble approach combined multiple models), identify outbreak drivers, and allocate resources [ESTABLISHED]. **Digital epidemiology** mines search queries, social media, mobility data, and wearables for early outbreak signals — Google Flu Trends famously failed by overestimating flu prevalence for years, a cautionary tale about model drift and data-shift in public health [HISTORICAL/ESTABLISHED]. **Genomic surveillance** uses ML to track pathogen evolution (e.g., Nextstrain, Pango lineage classification for SARS-CoV-2) — now standard infrastructure [ESTABLISHED]. **Digital health** encompasses AI in wearables (arrhythmia detection via Apple Watch ECG, FDA-cleared 2018), remote patient monitoring, and AI-assisted triage (e.g., Babylon Health's failed NHS rollout — a case study in overpromising and regulatory gaps) [ESTABLISHED/CONTESTED].

## 6. Scientific AI Infrastructure, Benchmarks, and Evaluation

Both domains depend on data infrastructure that is itself an information-science problem (see Divisions 13–18). **Scientific datasets** are fragmented, heterogeneous, and often locked behind paywalls or institutional silos — the FAIR principles (Findable, Accessible, Interoperable, Reusable) and open-science mandates (NIH Data Management and Sharing Policy, 2023; EU Open Science policy) attempt to fix this [ESTABLISHED]. **Benchmarks** for scientific AI range from curated task datasets (ImageNet-style for molecules, materials project databases) to community challenges (CASP, D3R Grand Challenges for drug design, Kaggle competitions) [ESTABLISHED]. The evaluation problem is acute: scientific validity requires not just predictive accuracy but *mechanistic plausibility* — a model that predicts protein-ligand binding without understanding the physics may fail on novel chemotypes [CONTESTED].

**AI for mathematics and formal verification** is an adjacent frontier: systems like Lean 4 with AI-assisted proof search, GPT-f based provers, and AlphaProof (2024, achieving silver-medal level at IMO 2024) demonstrate that neural-symbolic systems can produce machine-checkable mathematical proofs — a domain where correctness is decidable, unlike most scientific AI [EMERGING/ESTABLISHED].

## 7. Translational Pathways: From Model to Medicine

### 7.1 The validation ladder and its failures

Medical AI follows a validation ladder that is well understood in principle but frequently bypassed in practice: retrospective validation on curated datasets → prospective validation on real-world data → shadow-mode deployment (AI runs alongside clinicians without influencing care) → pilot deployment with outcomes monitoring → scaled deployment with post-market surveillance [ESTABLISHED]. The documented failures cluster at the transitions between rungs: models validated retrospectively fail prospectively because real-world data differs in acquisition protocols, patient populations, and documentation practices [ESTABLISHED]. The Obermeyer et al. (2019) analysis of a widely used health-risk algorithm — which systematically underestimated Black patients' needs because it predicted healthcare *cost* rather than illness — exemplifies how a technically accurate model can encode institutional bias [ESTABLISHED].

The sepsis-prediction literature provides the most studied deployment case: Sendak et al. (2024) documented the real-world integration of a sepsis model across multiple hospitals, finding that implementation required extensive workflow redesign, alert-tuning to reduce false positives, and ongoing clinician engagement — the technical model was necessary but nowhere near sufficient [ESTABLISHED]. The Babylon Health NHS failure — a much-hyped AI triage service that was shut down after safety concerns — illustrates the opposite pattern: aggressive deployment ahead of evidence, regulatory capture by optimism, and eventual collapse [HISTORICAL/ESTABLISHED].

### 7.2 Regulatory pathways for learning systems

The FDA's AI/ML Software as a Medical Device (SaMD) framework — action plan 2021, proposed regulatory framework 2023–2024 — attempts to regulate systems that *learn and change* after approval, a category traditional device regulation did not contemplate [ESTABLISHED]. The core mechanism is the **Predetermined Change Control Plan (PCCP)**: manufacturers specify in advance what changes the model may undergo (retraining on new data, threshold adjustments) and how those changes will be validated, allowing iterative updates within bounded parameters without new submissions for each change [ESTABLISHED/EMERGING]. This is a genuinely novel regulatory technology — adaptive regulation of adaptive systems — but its effectiveness depends on whether PCCP boundaries are specified tightly enough to prevent drift into unsafe territory [CONTESTED]. The EU's AI Act classifies most medical AI as high-risk, imposing conformity assessments that overlap with but do not replace medical-device regulation — creating dual-compliance complexity [ESTABLISHED].

### 7.3 Equity and access in medical AI

The distributional question — who benefits from medical AI — is as consequential as the technical question [CONTESTED]. Documented disparities: training data overrepresents Western, insured, tertiary-care populations; deployment concentrates in well-resourced health systems that can afford integration; and algorithmic performance degrades for underrepresented groups in ways that are often invisible until post-deployment analysis [ESTABLISHED/CONTESTED]. The dermatology-AI literature is instructive: models trained predominantly on lighter skin tones show degraded performance on darker skin, and the datasets used to train them systematically underrepresent the populations most affected by skin disease [ESTABLISHED]. The "data colonialism" critique — that AI datasets extract value from populations without returning benefits — applies acutely to global-health applications where Western institutions collect data from low-resource settings [CONTESTED].

### 7.4 The clinician-AI relationship

The human factors of clinical AI are as important as the algorithms: automation bias (over-reliance on AI recommendations), deskilling (loss of diagnostic skill through disuse), alert fatigue (desensitization to warnings), and the "black box" problem (clinicians unable to understand or contest AI reasoning) are documented phenomena that determine whether AI augments or degrades clinical care [ESTABLISHED]. The emerging design response — explainable AI, confidence calibration, "AI as colleague" metaphors rather than "AI as oracle" — attempts to preserve clinician agency while capturing AI's pattern-recognition advantages [EMERGING]. The deeper question — whether AI will eventually *replace* clinical judgment or remain a tool — is unresolved and connects to Chapter 117's AGI discussion and Chapter 120's scenarios [CONTESTED].

### 7.5 Scientific AI's translational pathway

Scientific AI faces a parallel but distinct translational challenge: the path from model prediction to scientific discovery to practical application is longer and more uncertain than in medicine [ESTABLISHED]. AlphaFold's protein-structure predictions were validated crystallographically within months for some targets, but the path from structure to drug is measured in years and billions of dollars — AI accelerates one step in a long chain [ESTABLISHED]. The materials-discovery analog (GNoME's 2.2 million predicted stable crystals) faces the same bottleneck: predicted stability does not equal synthesizability, and synthesizability does not equal utility [ESTABLISHED]. The emerging recognition — that AI for science must integrate with robotic laboratories, high-throughput screening, and domain-expert iteration rather than replace them — is producing "self-driving laboratories" that close the loop between prediction and experiment [EMERGING].

### 7.6 The workforce and education dimension

The translational pathway depends on a workforce that spans both domains: clinicians who can interpret AI outputs, data scientists who understand clinical constraints, and researchers who can translate between computational and domain expertise [ESTABLISHED]. The documented bottleneck is the "translation gap" — few individuals possess both the technical depth to evaluate AI systems and the domain expertise to judge their outputs [CONTESTED]. Medical schools and data-science programs are responding with interdisciplinary curricula, but the pipeline remains narrow [EMERGING]. The analogous problem in scientific AI is the "last-mile" researcher: the domain scientist who can recognize when an AI prediction is scientifically implausible despite statistical confidence [CONTESTED]. The emerging response — embedded data scientists in clinical teams, "AI fellowships" for clinicians, and collaborative research platforms — represents a cultural as much as an educational challenge [EMERGING].

### 7.7 The reimbursement and business-model problem

A practical barrier to medical AI deployment that receives less attention than technical validation is the reimbursement and business-model question: who pays for AI-augmented care, and under what payment structure? [CONTESTED] Current reimbursement models pay for procedures and visits, not for AI software; value-based care models create incentives for outcomes improvement but are themselves contested and unevenly implemented [CONTESTED]. The result is a deployment paradox: AI systems that demonstrably improve outcomes may not be adopted because the payment system does not reward the improvement [CONTESTED]. The emerging responses — CPT codes for AI-assisted services, FDA-cleared "digital therapeutics" with dedicated reimbursement pathways, and hospital AI budgets separate from clinical budgets — represent partial solutions to an unresolved economic problem [EMERGING].

### 7.8 The trust and adoption dimension

Beyond validation, regulation, and economics, medical AI adoption depends on clinician and patient trust — a factor that is poorly understood and difficult to engineer [CONTESTED]. Clinicians may distrust AI recommendations due to opacity, past errors, or professional-identity concerns; patients may distrust AI-mediated care due to privacy fears or preference for human judgment [CONTESTED]. The documented evidence is mixed: some studies show clinicians trust AI when it demonstrably improves outcomes; others show persistent skepticism that limits adoption even when AI is accurate [CONTESTED]. The design implications are significant: explainability, confidence calibration, and "human-in-the-loop" interfaces that preserve clinician agency appear to improve trust and adoption [EMERGING]. The deeper question — whether trust in AI can be built through transparency or must be earned through demonstrated reliability over time — connects to Chapter 19's human-centered AI analysis and Chapter 106's ethical foundations [CONTESTED].

## 8. Conclusion and Open Problems

Scientific AI and medical AI demonstrate AI's capacity to accelerate discovery and augment expert judgment, but neither has achieved autonomous operation in safety-critical settings. The established results — AlphaFold, medical imaging approvals, drug-discovery pipelines — are real but narrow; the broader claims of AI-driven scientific revolution and clinical transformation remain contested. The open problems: causal reasoning in scientific discovery, uncertainty quantification for clinical decisions, validation under distribution shift, regulatory adaptation to learning systems, and equitable access. These connect to Chapter 105 (safety), Chapter 117 (emerging AI directions including world models and autonomous research), Chapter 118 (emerging information science), and Chapter 120 (open problems).

## Cross-References

- Chapter 105 (AI Security, Adversarial, Verification, Assurance; AIIS-21-105) — safety and verification for medical/scientific AI
- Chapter 107 (Fairness and Algorithmic Discrimination; AIIS-22-107) — algorithmic bias in clinical allocation
- Chapter 108 (Privacy, Data Rights; AIIS-22-108) — health data protection, HIPAA/GDPR
- Chapter 117 (Emerging AI Directions; AIIS-24-117) — autonomous research, world models, AI scientists
- Chapter 118 (Emerging Information Science Directions; AIIS-24-118) — machine-readable science, scientific knowledge infrastructure
- Chapter 120 (Open Problems and Future Scenarios; AIIS-24-120) — long-term trajectory of scientific and medical AI

## References / Further Reading

- Jumper, J. et al. (2021). "Highly accurate protein structure prediction with AlphaFold." *Nature* 596: 583–589.
- Varadi, M. et al. (2022). "AlphaFold Protein Structure Database." *Nucleic Acids Research*.
- Lam, E. (2025). "AlphaGeometry." *Nature*.
- Romera-Paredes, B. et al. (2024). "Mathematical discoveries from program search with large language models." *Nature*.
- Merchant, A. et al. (2023). "Scaling deep learning for materials discovery." *Nature* (GNoME).
- Bi, K. et al. (2023). "Accurate medium-range global weather forecasting with 3D neural networks." *Nature* (Pangu-Weather).
- Lam, H. et al. (2023). "Domain-specific language model pretraining for biomedical NLP." *Nature Medicine* (GatorTron).
- Topol, E. (2019). *Deep Medicine: How Artificial Intelligence Can Make Healthcare Human Again*. Basic Books.
- Rajpurkar, P. et al. (2022). "AI in health and medicine." *Nature Medicine*.
- FDA (2021). "Artificial Intelligence/Machine Learning (AI/ML)-Based Software as a Medical Device (SaMD) Action Plan."
- EMA (2023). Reflection paper on AI in medicinal product lifecycle.
- Obermeyer, Z. et al. (2019). "Dissecting racial bias in an algorithm used to manage the health of populations." *Science*.
- Seyyed-Kalantari, L. et al. (2021). "Underdiagnosis bias of artificial intelligence algorithms applied to chest radiographs." *Nature Medicine*.
- Sendak, M. et al. (2024). "Real-world integration of a sepsis prediction model." *JAMA Internal Medicine*.
- NIST (2024). AI RMF Generative AI Profile.
- NIH Bridge2AI program documentation.
- Insilico Medicine pipeline publications (Nature Biotechnology, 2024).
- FDA (2025). Proposed framework for AI-enabled device software functions (PCCP guidance).
- BMJ / Nature Medicine studies on dermatology AI performance across skin tones (e.g., Groh et al. 2021; Daneshjou et al. 2022).
- Sendak, M. et al. (2020). "A pathway for translating machine learning into healthcare delivery." *npj Digital Medicine*.
- Kelly, C. J. et al. (2019). "Key challenges for delivering clinical impact with AI." *BMC Medicine*.
- Futoma, J. et al. (2020). "The myth of generalisability in clinical research and machine learning in health care." *The Lancet Digital Health*.
- Chen, J. H. & Asch, S. M. (2017). "Machine learning and prediction in medicine." *New England Journal of Medicine*.
