---
domain_id: AIIS-23-115
title: Cross-Domain AI Application — Synthesis, Evaluation, and the Future of Applied Intelligence
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24-retry
keywords: [applied AI, domain intelligence, AI evaluation, cross-domain synthesis, AI deployment, domain adaptation, transfer learning, AI impact assessment]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HYPOTHESIS]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/23_APPLIED_AI_DOMAIN_INTELLIGENCE/CH115_CROSS_DOMAIN_AI_APPLICATION_SYNTHESIS_AND_FUTURE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Cross-Domain AI Application — Synthesis, Evaluation, and the Future of Applied Intelligence

## Abstract

This chapter synthesizes the application-domain chapters of Division 23 (Chapters 110–114) into a unified analysis of how AI transfers across domains, where it succeeds and fails, and what patterns govern successful deployment. We identify the **domain-transfer problem**: AI methods that achieve state-of-the-art performance in one domain (e.g., image classification) often fail when transferred to another (e.g., medical diagnosis) due to distribution shift, label noise, causal complexity, and regulatory constraints [ESTABLISHED]. We examine the **deployment gap** — the persistent distance between demonstrated capability and real-world impact — documented across domains: most enterprise AI pilots fail to reach production, most medical AI tools show no outcome improvement in prospective trials, and most scientific AI systems augment rather than replace expert judgment [ESTABLISHED/CONTESTED]. We analyze **domain-specific evaluation challenges**: benchmarks measure narrow competence, not the open-ended judgment, uncertainty handling, and contextual reasoning that characterize expert work [ESTABLISHED]. We conclude with a framework for assessing AI readiness in new domains and connect to the research-frontier chapters (116–120) on where applied AI is heading.

## Keywords

applied AI, domain intelligence, AI evaluation, cross-domain synthesis, AI deployment, domain adaptation, transfer learning, AI impact assessment

## 1. Introduction: The Domain-Transfer Problem

Chapters 110–114 surveyed AI applications across ten domains: scientific discovery, medicine, business, education, government, agriculture, environment, industry, media, transport, and defense/security. A striking pattern emerges: **AI capability is domain-specific, not domain-general** [ESTABLISHED]. A model that achieves superhuman performance on ImageNet does not automatically diagnose disease; a system that masters Go does not understand protein folding; a language model that writes fluent text does not reliably perform legal reasoning [ESTABLISHED].

This is not a failure of AI but a reflection of a deeper truth: **intelligence is domain-relative**. Human experts are also domain-specific — a chess grandmaster cannot diagnose patients; a radiologist cannot argue Supreme Court cases. The question is not whether AI is "generally intelligent" but whether it achieves *sufficient competence* in specific domains to be useful, safe, and economically viable [ESTABLISHED]. This chapter synthesizes the cross-domain patterns and identifies the principles that govern successful AI deployment.

## 2. The Deployment Gap: Capability vs. Impact

The most important finding across application domains is the **deployment gap**: the distance between demonstrated technical capability and realized real-world benefit [ESTABLISHED]. Evidence from multiple domains:

- **Enterprise AI:** Surveys (MIT NANDA 2025, Gartner) find that 70–85% of AI projects fail to reach production or deliver expected ROI; only ~5% of generative-AI pilots achieve significant value [ESTABLISHED/CONTESTED on exact figures].
- **Medical AI:** Hundreds of FDA-cleared AI devices exist, but prospective trials showing outcome improvement are rare; many deployed tools show no measurable benefit or increased clinician burden [ESTABLISHED].
- **Scientific AI:** AlphaFold and materials-discovery systems accelerate research, but the translation from prediction to validated discovery remains bottlenecked by experimental validation [ESTABLISHED].
- **Government AI:** High-profile failures (Robodebt, Dutch childcare) demonstrate that deployment without adequate governance produces harm, not benefit [ESTABLISHED].

The causes are consistent across domains: **data quality and representativeness**, **integration with existing workflows**, **organizational readiness**, **regulatory complexity**, **economic incentives**, and **the gap between benchmark performance and deployment conditions** [ESTABLISHED]. The deployment gap is not a technical problem alone — it is a socio-technical problem requiring organizational, regulatory, and cultural change [CONTESTED].

## 3. Domain-Specific Challenges: A Comparative Analysis

### 3.1 Data characteristics

Domains differ in data availability, quality, and structure [ESTABLISHED]:

| Domain | Data availability | Label quality | Distribution shift | Privacy constraints |
|--------|------------------|---------------|-------------------|-------------------|
| Scientific AI | Moderate (domain-specific) | High (simulation) | Moderate | Low |
| Medicine | High but siloed | Moderate (expert annotation) | High (population variation) | Very high (HIPAA/GDPR) |
| Business | High | Variable | Moderate | Moderate |
| Education | Moderate | Moderate | Moderate | High (FERPA/COPPA) |
| Government | Variable (often siloed) | Variable | Moderate | High |
| Agriculture | Low-moderate (rural connectivity) | Moderate | High (climate variability) | Low |
| Environment | Moderate (satellite/sensor) | Moderate | High (climate change) | Low |
| Industry | High (sensor-rich) | High (automated) | Moderate | Low-moderate |
| Media | Very high | Low (subjective) | High (cultural trends) | Moderate |
| Transport | High (sensor-rich) | High (automated) | High (weather, edge cases) | Low |
| Defense | Variable (classified) | High (sensor-rich) | High (adversarial) | Very high |

This table reveals that **data constraints are the primary determinant of AI feasibility** across domains [ESTABLISHED]. Domains with abundant, high-quality, well-labeled data (industry, transport, business) achieve faster deployment; domains with sparse, biased, or privacy-constrained data (agriculture in developing regions, defense, medicine) face persistent barriers [ESTABLISHED].

### 3.2 Evaluation challenges

Benchmark performance does not predict deployment success [ESTABLISHED]. The evaluation problem varies by domain:

- **Scientific AI:** Evaluation requires mechanistic plausibility, not just predictive accuracy; benchmarks (CASP, materials databases) measure narrow competence [CONTESTED].
- **Medicine:** Evaluation requires prospective clinical trials, not retrospective benchmarks; the gap between internal validation and external performance is documented [ESTABLISHED].
- **Business:** Evaluation requires causal inference (what would have happened without the algorithm), not just predictive accuracy [ESTABLISHED].
- **Education:** Evaluation requires learning outcomes, not engagement metrics; the distinction between learning and performance is critical [CONTESTED].
- **Government:** Evaluation requires equity and legitimacy metrics, not just efficiency [CONTESTED].
- **Defense:** Evaluation requires adversarial robustness and operational security, not just accuracy [ESTABLISHED].

The common thread: **benchmarks measure what is easy to measure, not what matters** [ESTABLISHED]. This is the "Goodhart's law" problem of AI evaluation — when a measure becomes a target, it ceases to be a good measure [ESTABLISHED].

### 3.3 Comparative maturity assessment

Ranking domains by AI maturity reveals a spectrum [EMERGING]: **mature** (business analytics, fraud detection, industrial vision, traffic optimization); **growing** (medical imaging, scientific discovery, education, government services); **emerging** (autonomous vehicles, defense AI, creative AI, environmental monitoring); and **speculative** (AGI applications, autonomous science, general-purpose agents). The maturity ranking correlates with data availability, regulatory clarity, and tolerance for error — not with technical sophistication alone [EMERGING].

### 3.4 Human-AI interaction patterns

Domains differ in how AI interacts with humans [ESTABLISHED]:

- **Augmentation domains** (medicine, science, education): AI assists expert judgment; the challenge is calibration — neither over-trust nor under-trust [ESTABLISHED].
- **Automation domains** (industry, transport, government): AI replaces routine decisions; the challenge is oversight and accountability [ESTABLISHED].
- **Advisory domains** (business, media): AI recommends but humans decide; the challenge is influence and manipulation [CONTESTED].
- **Autonomous domains** (defense, some transport): AI acts without continuous human control; the challenge is meaningful human control and escalation risks [CONTESTED].

The optimal human-AI configuration is domain-specific and contested — there is no universal "human-in-the-loop" answer [CONTESTED].

## 4. Synthesis: Principles for Successful AI Deployment

Across domains, successful AI deployment correlates with several principles [EMERGING]:

1. **Start with the problem, not the technology.** Successful deployments identify a specific, measurable problem before selecting AI methods [ESTABLISHED].
2. **Invest in data infrastructure.** Data quality, representativeness, and governance are prerequisites, not afterthoughts [ESTABLISHED].
3. **Design for the deployment context.** Models must handle real-world distribution shift, integration constraints, and organizational workflows [ESTABLISHED].
4. **Measure what matters.** Evaluation must align with actual outcomes (learning, health, safety, equity), not proxy metrics [ESTABLISHED].
5. **Maintain human oversight.** Meaningful human control preserves accountability and handles edge cases [ESTABLISHED].
6. **Iterate and monitor.** Continuous evaluation, drift detection, and retraining are essential for sustained performance [ESTABLISHED].
7. **Address equity explicitly.** Disparities in access, performance, and impact must be measured and mitigated [ESTABLISHED].

## 5. The Future of Applied AI: Toward Domain-General Intelligence?

The trajectory of applied AI raises a fundamental question: will AI become more domain-general through foundation models and transfer learning, or will domain-specific expertise remain necessary? [CONTESTED]

**Arguments for increasing generality:** Foundation models (LLMs, vision-language models) demonstrate broad capability across tasks; transfer learning reduces the data and compute needed for new domains; multimodal models integrate text, image, and structured data [EMERGING].

**Arguments for persistent specificity:** Scientific and medical domains require causal reasoning, mechanistic understanding, and uncertainty quantification that current models lack; the "last mile" of deployment requires domain expertise that general models cannot provide; regulatory and ethical constraints are domain-specific [CONTESTED].

The most likely trajectory is **hybrid**: foundation models provide general capabilities, while domain-specific fine-tuning, retrieval, and human expertise handle the specialized requirements [EMERGING]. This connects to Chapter 117's discussion of emerging AI directions and Chapter 120's open problems.

## 6. A Framework for Domain Readiness

The cross-domain analysis suggests a practical framework for assessing whether AI is ready for a given domain [EMERGING]. A domain is "AI-ready" when it satisfies several conditions:

**Data readiness.** Sufficient quantity, quality, and representativeness of training data; clear provenance and governance; and mechanisms for handling sensitive data (privacy, security) [ESTABLISHED]. Domains lacking these (e.g., rare diseases, low-resource languages, developing-world agriculture) face fundamental barriers regardless of algorithmic sophistication [ESTABLISHED].

**Task decomposability.** The problem can be decomposed into subtasks where AI excels (prediction, classification, generation) while humans retain responsibility for judgment, ethics, and accountability [EMERGING]. Domains requiring holistic judgment (complex negotiation, novel scientific discovery, emergency command) are less amenable to current AI [CONTESTED].

**Evaluation feasibility.** Meaningful metrics exist that align with actual outcomes; evaluation can be conducted prospectively; and feedback loops allow continuous improvement [ESTABLISHED]. Domains where outcomes are delayed, confounded, or politically contested (education, criminal justice) face evaluation challenges [CONTESTED].

**Institutional capacity.** Organizations have the data infrastructure, technical expertise, governance frameworks, and change-management capacity to integrate AI [ESTABLISHED]. The "pilot purgatory" phenomenon — projects that succeed technically but fail organizationally — is the dominant failure mode [ESTABLISHED].

**Regulatory clarity.** Clear rules exist for deployment, liability, and accountability; or the regulatory environment is stable enough for long-term investment [ESTABLISHED]. Domains with evolving or absent regulation (autonomous vehicles, medical AI, foundation models) carry additional risk [CONTESTED].

**Equity considerations.** Deployment does not exacerbate existing inequalities; affected communities have voice in design and deployment decisions; and benefits are distributed fairly [CONTESTED]. The history of algorithmic harm (Chapter 107) demonstrates that technical success without equity analysis produces injustice [ESTABLISHED].

## 7. Lessons from Deployment Failures

The documented failures across domains share recurring patterns [ESTABLISHED]:

1. **The pilot-to-production gap.** Systems that work in controlled environments fail in production due to distribution shift, integration issues, and organizational resistance [ESTABLISHED].
2. **The benchmark-to-reality gap.** Performance on curated benchmarks overestimates real-world performance; external validation is essential [ESTABLISHED].
3. **The automation bias trap.** Human operators over-trust AI outputs, failing to catch errors; or under-trust, ignoring valid recommendations [ESTABLISHED].
4. **The feedback loop problem.** Deployed systems change the data-generating process, degrading future performance or creating self-fulfilling prophecies [ESTABLISHED].
5. **The governance vacuum.** Systems deployed without clear accountability, appeal mechanisms, or monitoring produce harm [ESTABLISHED].
6. **The equity blind spot.** Systems optimized for average performance disadvantage minority groups, vulnerable populations, or low-resource contexts [ESTABLISHED].

These lessons are not domain-specific — they recur across medicine, business, government, and beyond [ESTABLISHED].

## 8. Comparative Case Synthesis: What Separates Successes from Failures

### 8.1 The anatomy of a successful deployment

Cross-domain comparison reveals a recurring template for deployments that deliver durable value [ESTABLISHED]. Successful systems share six features: (1) a narrowly bounded problem with a measurable baseline; (2) data that was collected for the purpose it is now used for, or whose biases are understood and corrected; (3) human workflows redesigned around the AI rather than the AI bolted onto existing processes; (4) evaluation against real outcomes rather than proxy metrics; (5) governance structures — owners, appeal paths, monitoring — established before deployment rather than after incidents; and (6) organizational learning capacity to adapt when distribution shift degrades performance [ESTABLISHED].

Documented exemplars span domains: Waymo's geofenced robotaxi operations (bounded scope, HD maps, remote assistance, conservative expansion); Epic's sepsis early-warning model deployed across hundreds of hospitals with continuous validation (though with documented alert-fatigue problems that illustrate even "successful" deployments require ongoing tuning); UPS's ORION routing system saving hundreds of millions of gallons of fuel annually; and predictive-maintenance programs at airlines and manufacturers that achieved measurable downtime reductions once data pipelines matured [ESTABLISHED].

### 8.2 The anatomy of a failed or stalled deployment

Failures exhibit a mirror-image pattern: ambitious scope, proxy-metric evaluation, unchanged human workflows, governance added post hoc, and organizational resistance to the changes the system implies [ESTABLISHED]. The IBM Watson for Oncology case is instructive: technically impressive recommendations failed clinically because the system was trained on a small, non-representative corpus at a single institution, recommended treatments inconsistent with guidelines, and required oncologists to reconcile contradictory outputs — the "last mile" problem in a high-stakes domain [HISTORICAL/ESTABLISHED]. Google's 2020 medical-imaging retreat and the broader pattern of health-AI pilots that never reached production illustrate the pilot-to-production gap [ESTABLISHED]. The recruitment-AI tools documented by the EEOC and academic studies — systems that down-ranked qualified candidates because training data encoded historical hiring bias — demonstrate how seemingly neutral objectives produce discriminatory outcomes when historical data embeds past injustice [ESTABLISHED].

### 8.3 The generality–specificity trade-off in practice

The §5 question — general models versus domain expertise — resolves differently by domain in practice [EMERGING]. Where the problem is *linguistic or perceptual* (document processing, image classification, translation, code generation), foundation models transfer remarkably well and fine-tuning adds domain vocabulary rather than domain reasoning [ESTABLISHED]. Where the problem is *causal, mechanistic, or high-stakes* (clinical diagnosis, infrastructure control, drug interaction), general models provide useful priors but require domain-specific validation, mechanistic constraints, and expert oversight that cannot be fine-tuned away [CONTESTED]. The emerging architecture pattern — foundation model plus retrieval over domain corpora plus domain-specific verification layer plus human-in-the-loop — is converging across deployments as the practical answer [EMERGING].

### 8.4 The scaling question

Whether applied AI improves with scale remains genuinely contested. Scaling laws for training compute are well documented for language and vision benchmarks [ESTABLISHED], but evidence that larger models deploy better in domain contexts is mixed: larger models bring broader capability but also greater opacity, higher inference cost, and harder validation [CONTESTED]. The inference-cost economics now matter as much as training cost: a model that is 2% more accurate but 10× more expensive to run may be uneconomic for high-volume applications, favoring smaller distilled models — a reversal of the training-era "bigger is better" heuristic [EMERGING]. The research direction of *small language models* and *domain-specific foundation models* is partly driven by this economic logic [EMERGING].

### 8.5 Implications for the corpus

For the AIIS corpus, the cross-domain analysis suggests a consistent evidentiary posture: treat benchmark performance as an upper bound, deployment evidence as the real test, and domain expertise as the scarce resource that determines whether capability converts to value [ESTABLISHED]. Chapters 110–114 supply the domain detail; Chapter 117–120 supply the forward-looking analysis; the connective tissue is the recurring lesson that **AI deployment is primarily an organizational and evaluative problem wearing a technical costume** [ESTABLISHED].

### 8.6 The frontier-model disruption of the deployment calculus

The emergence of frontier foundation models (GPT-4-class, Claude, Gemini) has altered the cross-domain deployment calculus in ways that postdate most domain-specific analyses [EMERGING]. For domains where the bottleneck was *language processing* — document analysis, report generation, clinical note summarization, legal contract review, code generation — frontier models offer capabilities that previously required custom training, compressing development timelines from months to days [ESTABLISHED]. For domains where the bottleneck is *physical interaction, causal reasoning, or high-stakes judgment* — manufacturing control, medical diagnosis, autonomous navigation — frontier models provide useful components (vision-language understanding, code generation for control systems, retrieval over technical documentation) but do not remove the need for domain-specific validation and safety engineering [CONTESTED]. The practical consequence is a bifurcation: "prompt-and-retrieve" deployments for information-heavy domains versus "train-and-validate" deployments for safety-critical domains — a distinction that the domain-readiness framework in §6 helps formalize [EMERGING].

### 8.7 The measurement infrastructure gap

A cross-cutting deficiency across all domains is the absence of shared measurement infrastructure for deployment outcomes: there is no equivalent of clinical-trials infrastructure for AI deployment, no standardized reporting for real-world performance degradation, and no systematic mechanism for aggregating deployment evidence across organizations [ESTABLISHED]. The result is that each deployment repeats the same evaluation work, lessons learned in one organization do not transfer to others, and the field's empirical knowledge accumulates far more slowly than its technical capability [CONTESTED]. Emerging responses — industry consortia for shared evaluation, regulatory post-market surveillance requirements (EU AI Act), and academic-industry deployment registries — represent partial solutions, but the infrastructure gap remains a first-order constraint on the field's ability to learn from deployment [EMERGING].

### 8.8 The equity dimension of deployment at scale

A final cross-domain concern is the distributional effect of successful deployment: even when AI systems work as intended, their benefits may concentrate among already-advantaged actors while costs diffuse to the less advantaged [CONTESTED]. In business, firms with better data infrastructure capture disproportionate AI value; in medicine, well-resourced health systems deploy first; in agriculture, larger farms adopt precision technology while smallholders lag; in government, wealthy jurisdictions procure sophisticated systems while poorer ones cannot [ESTABLISHED/CONTESTED]. The "AI divide" — analogous to the digital divide but specifically concerning AI capability and benefit — is an emerging policy concern that connects to Chapter 107's fairness analysis and Chapter 109's governance discussion [CONTESTED]. The methodological implication is that deployment evaluation must be distributional by design: aggregate metrics can mask regressive effects, and "success" that widens inequality may be a failure in welfare terms even when technically successful [CONTESTED].

The cumulative picture across §8.1–8.8 is consistent: applied AI's central challenge is not capability but *fit* — the match between what models can do, what organizations can integrate, what regulators will permit, and what societies will accept. The domains surveyed in Chapters 110–114 each illustrate different facets of this fit problem; the synthesis here is that no single domain escapes it, and the solutions are as much institutional as technical [ESTABLISHED]. This is the corpus's central applied-AI thesis: AI is not a product but a socio-technical system whose success depends on the ecosystem into which it is deployed [ESTABLISHED].

For the corpus reader, the synthesis suggests a consistent evaluative posture across all applied-AI chapters: prioritize deployment evidence over benchmark claims, institutional readiness over technical capability, and distributional outcomes over aggregate metrics [ESTABLISHED]. These standards are not pessimistic — they are the same standards that distinguish engineering from marketing, and applying them consistently is what makes the corpus's applied-AI analysis trustworthy [ESTABLISHED].

## 9. Conclusion

Applied AI is neither a universal solution nor a narrow tool — it is a collection of domain-specific capabilities that must be carefully matched to problems, contexts, and constraints. The deployment gap is the defining challenge: technical capability exists, but realizing value requires solving organizational, regulatory, and human factors that are as complex as the AI itself. The future of applied AI depends not on more powerful models alone but on better integration of AI with human expertise, institutional processes, and societal values [CONTESTED].

## Cross-References

- Chapter 110 (Scientific AI and AI for Medicine and Health; AIIS-23-110) — high-stakes domain applications
- Chapter 111 (AI for Business, Economics, and Education; AIIS-23-111) — market and learning applications
- Chapter 112 (AI for Government, Agriculture, Environment; AIIS-23-112) — public-sector and environmental applications
- Chapter 113 (AI for Industry, Manufacturing, Media, Arts; AIIS-23-113) — industrial and creative applications
- Chapter 114 (AI for Transport, Defense, Security, Emergency; AIIS-23-114) — safety-critical and adversarial applications
- Chapter 116 (Research History; AIIS-24-116) — historical patterns of AI deployment
- Chapter 117 (Emerging AI Directions; AIIS-24-117) — foundation models, AGI implications for applied domains
- Chapter 120 (Open Problems and Future Scenarios; AIIS-24-120) — long-term trajectory of applied AI

## References / Further Reading

- Brynjolfsson, E. & McAfee, A. (2014). *The Second Machine Age*. W.W. Norton.
- Autor, D. H. (2015). "Why are there still so many jobs?" *Journal of Economic Perspectives*.
- Acemoglu, D. & Restrepo, P. (2019). "Automation and new tasks." *Journal of Economic Perspectives*.
- Eloundou, T. et al. (2024). "GPTs are GPTs." *Science*.
- MIT NANDA (2025). "The GenAI Divide: State of AI in Business 2025."
- Gartner (2024). "Hype Cycle for AI."
- Davenport, T. H. & Ronanki, R. (2018). "Artificial intelligence for the real world." *Harvard Business Review*.
- Amershi, S. et al. (2019). "Guidelines for human-AI interaction." *CHI*.
- Parasuraman, R. & Riley, V. (1997). "Humans and automation." *Human Factors*.
- Endsley, M. R. (2017). "From here to autonomy." *Human Factors*.
- Kleinberg, J. et al. (2018). "Human decisions and machine predictions." *QJE*.
- Sendak, M. et al. (2024). "Real-world integration of a sepsis prediction model." *JAMA Internal Medicine*.
- Rajpurkar, P. et al. (2022). "AI in health and medicine." *Nature Medicine*.
- Topol, E. (2019). *Deep Medicine*. Basic Books.
- Gebru, T. et al. (2021). "Datasheets for datasets." *CACM*.
- Bommasani, R. et al. (2021). "On the opportunities and risks of foundation models." *arXiv*.
- Jordan, M. I. & Mitchell, T. M. (2015). "Machine learning: Trends, perspectives, and prospects." *Science*.
- Crawford, K. (2021). *Atlas of AI*. Yale University Press.
- O'Neil, C. (2016). *Weapons of Math Destruction*. Crown.
- Eubanks, V. (2018). *Automating Inequality*. St. Martin's Press.
- Selwyn, N. (2024). "On the limits of artificial intelligence in education." *Nordic Journal of Educational Technology*.
- UNESCO (2023). "Guidance for generative AI in education."
- NIST AI RMF (2023) and Generative AI Profile (2024).
- ISO/IEC 42001:2023 AI management systems.
- EU AI Act (2024).
- OECD AI Principles (2019; updated 2024).
- Stanford HAI AI Index reports (annual).
- Nature Machine Intelligence / Nature special issues on applied AI.
- ACM Computing Surveys surveys on AI deployment and evaluation.
- Journal of Machine Learning Research deployment studies.
- Wong, A. et al. (2021). "External validation of a widely implemented proprietary sepsis prediction model." *JAMA Internal Medicine*.
- Komorowski, M. et al. (2018). "The artificial intelligence clinician learns optimal treatment strategies." *Nature Medicine*.
- Besse, M. B. et al. (2018). "Counterfactual explanations without opening the black box." *Harvard Data Science Review*.
- Raji, I. D. et al. (2020). "Closing the AI accountability gap." *FAT*.
- Suresh, H. et al. (2021). "Beyond the accuracy metric." *CHI* (human-centered AI evaluation).
- Chouldechova, A. (2017). "Fair prediction with disparate impact." *Big Data* (COMPAS analysis lineage).
