---
title: "DOMAIN 05 — MEDICAL RESEARCH METHODOLOGY, SCIENTIFIC REASONING AND EVIDENCE-BASED MEDICINE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_005/treatise_part007.md
document_type: treatise
last_reviewed: 2026-11-30
department: "I — Foundations of Medical Science"
domain: 05 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 007"
blueprint_reference: "`blueprint/department_01_foundations.md`"
---
# DOMAIN 05 — MEDICAL RESEARCH METHODOLOGY, SCIENTIFIC REASONING AND EVIDENCE-BASED MEDICINE

## Treatise on How Medical Knowledge Is Generated, Evaluated and Applied

**Department:** I — Foundations of Medical Science
**Domain:** 05 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 007
**Blueprint reference:** `blueprint/department_01_foundations.md`

---

## TREATISE — PART 007: SCIENTIFIC COMMUNICATION, RESEARCH WRITING AND GRANT CRAFT; AI/ML METHODS AND REGULATION

*Covers introduced Chapters 25–26: scientific communication as a research method — the structure of the research article, reporting guidelines as rhetorical and epistemic devices, peer review and its pathologies, preprints and scholarly infrastructure, authorship and contributorship, research writing craft; grant writing and research funding — the grant as a genre, study sections, funding mechanisms, team science, research careers and mentorship; artificial intelligence and machine learning in medical research — prediction vs. causation, model development and validation, leakage and overfitting, fairness and bias, explainability, foundation models and clinical NLP, regulatory frameworks (FDA/EMA/IMDRF), and the methodological questions AI raises for evidence-based medicine.*

---

## 25. SCIENTIFIC COMMUNICATION, RESEARCH WRITING AND GRANT CRAFT

### 25.1 Communication as a methodological problem

The research process does not end at analysis; it ends when findings enter the literature and are used. Communication is therefore not decoration on top of research — it is the final stage of the research pipeline, and it has its own methodological discipline. A perfectly designed study communicated badly is, for practical purposes, no study at all: knowledge that cannot be found, understood, or trusted does not exist.

The methodological problems of scientific communication are specific. **Findings must be findable** — indexed, accurately titled, and described in language the intended audience uses. **Claims must be proportionate** — a study that communicates beyond its evidence (a limitation that will become central in the AI sections of Chapter 26) corrupts the literature more efficiently than any single analytical error. **Methods must be reproducible** — the paper is the permanent record of what was done; if the methods section cannot support replication, the study's contribution is unverifiable. And **uncertainty must be communicated** — confidence intervals, limitations, and alternative interpretations are not modesty; they are the epistemic content that lets readers calibrate trust.

This chapter treats scientific communication not as a writing course but as a research method: the choices about what to report, how to frame claims, where to publish, and how to respond to critique are methodological decisions with consequences for what the field believes.

### 25.2 The research article: anatomy and logic

The IMRaD structure — Introduction, Methods, Results, and Discussion — is the dominant format, and it is best understood as an argument rather than a template. Each section does specific epistemic work:

**Introduction** establishes the gap: what is known, what is not, and why the gap matters. A good introduction moves from the broad problem to the specific question with a logic that makes the study's necessity evident. The most common failure is the "funnel" introduction that spends two pages on disease burden before revealing the actual question in paragraph six — a format optimized for word count, not clarity.

**Methods** is the reproducibility contract. It must specify what was done with enough precision that another team could replicate it — and enough honesty that deviations and limitations are visible. The reporting guidelines (CONSORT for trials, STROBE for observational studies, PRISMA for reviews, STARD for diagnostic accuracy, TRIPOD for prediction models, CHEERS for economic evaluations, COREQ for qualitative research) operationalize this contract as checklists. Treating guidelines as bureaucratic hoops is a methodological error: they encode the accumulated lessons about what must be reported for a study to be interpretable.

**Results** reports what was found — and only what was found. The discipline is to present data, not interpretation: effect estimates with confidence intervals, tables and figures that let readers see the data, and no claims about meaning. The common failure is "results creep" — interpretation leaking into results, which pre-empts the discussion and hides the distinction between observation and inference.

**Discussion** interprets: what the findings mean, how they relate to prior work, what the limitations are, and what follows. The strongest discussions engage seriously with contrary findings and explain why their study differs. The weakest discuss only supporting evidence and minimize limitations — a pattern reviewers should treat as a red flag, not a stylistic flaw.

The structure is not sacred — some questions need different architectures (a negative-results paper, a methods paper, a replication report) — but the underlying logic is invariant: establish the gap, describe the method, report the data, interpret honestly.

### 25.3 Reporting guidelines as epistemic instruments

Reporting guidelines deserve a deeper methodological treatment because they are frequently misunderstood. A checklist is not a bureaucratic form; it is a distillation of what the field has learned about what must be transparent for a study to be interpretable. CONSORT's requirement to report allocation concealment exists because trials without it have been shown to exaggerate effects. STROBE's requirement to report loss to follow-up exists because differential loss biases estimates. PRISMA's requirement for a flow diagram exists because invisible selection decisions hide bias.

The methodological significance is that reporting guidelines are **evidence-based instruments for preventing bias in the literature**. They convert methodological knowledge — "this design feature matters because its absence biases results" — into reporting requirements. A study that omits a checklist item is not merely incomplete; it may be uninterpretable, because the reader cannot assess whether a known source of bias is present.

The EQUATOR Network maintains the guidelines; adherence is checkable. Journals increasingly require completed checklists at submission. The mature position is that checklists are necessary but not sufficient: they ensure the minimum is reported, not that the reporting is honest, the analysis correct, or the claims proportionate. They are the floor of transparency, not the ceiling of quality.

### 25.4 Peer review: its function and its pathologies

Peer review is the credentialing mechanism of science — the process by which claims are evaluated by experts before entering the literature. It is also, as Part 19 documented, imperfect: reviewers miss errors, reject valid work, accept flawed work, and introduce their own biases. The methodological question is not whether peer review is good or bad but what it actually does and what its limits are.

**What peer review does well**: it filters out work with fatal flaws (inadequate methods, missing controls, fraudulent data that reviewers happen to catch); it improves papers through revision — most published papers are substantially better than their first drafts; and it provides expert evaluation that no algorithm currently matches for methodological judgment.

**What peer review does poorly or not at all**: it cannot reliably detect fraud (reviewers lack access to raw data); it is systematically biased against work that challenges consensus, contradicts reviewers' own findings, or comes from less prestigious institutions; it is unreliable — the same paper sent to different reviewers gets different verdicts; and it creates perverse incentives — the pressure to publish positive, novel, well-written results distorts what gets submitted and accepted.

**Post-publication review** — PubPeer, Retraction Watch, and journal-mandated expressions of concern — has emerged as a necessary complement, catching what pre-publication review misses. **Open peer review** (reviewers' reports published alongside papers) and **registered reports** (peer review of protocols before data collection, with in-principle acceptance of the final paper) are methodological reforms that address specific pathologies: transparency of the review process and removal of publication bias based on results.

### 25.5 Preprints and scholarly infrastructure

The preprint has become a major feature of medical research communication. Posting a manuscript before peer review accelerates dissemination — critical during COVID-19 — but introduces risks: unreviewed claims can be widely cited and acted on; preprints bypass the filtering function of peer review; and the boundary between preprint and publication is often blurred in practice. The methodological position is that preprints are a *communication* innovation whose *evidentiary* status remains that of an unreviewed claim — they should be labeled as such and not treated as equivalent to peer-reviewed publications.

**Scholarly infrastructure** — DOI registration, ORCID identifiers, data repositories, citation metrics — is the plumbing that makes research findable and attributable. **Citation metrics** (impact factor, h-index, altmetrics) are widely used but methodologically problematic: they measure attention, not quality; they are gameable (citation cartels, salami slicing); and they distort incentives toward safe, popular topics over important, difficult ones. The **DORA declaration** (San Francisco Declaration on Research Assessment) is the methodological corrective: evaluate research on its content, not its container.

### 25.6 Authorship, contributorship, and research integrity in writing

Authorship is a methodological-ethical problem, not a clerical one. The ICMJE criteria define authorship as requiring substantial contribution, drafting or revision, approval, and accountability — criteria designed to prevent **honorary authorship** (credit without contribution) and **ghost authorship** (contribution without credit, often by industry writers). **CRediT** (Contributor Roles Taxonomy) extends this by specifying fourteen contributorship roles — conceptualization, methodology, software, validation, formal analysis, investigation, resources, data curation, writing, visualization, supervision, project administration, funding acquisition — allowing precise attribution.

**Paper mills** — industrial-scale producers of fabricated or manipulated manuscripts — represent the extreme of research-integrity failure in communication. They exploit the publish-or-perish incentive structure and the volume of the literature. Detection relies on forensic methods — image analysis, statistical forensics, text analysis — because the fraud is designed to evade review. The methodological point is that communication infrastructure (journals, preprints, repositories) is itself an attack surface for research misconduct, and integrity requires defending the infrastructure as well as the analysis.

### 25.7 The grant as a genre: writing fundable research

The grant proposal is a distinct genre with its own conventions, and writing one well is a methodological skill. The structure is usually: **specific aims** (what will be done and why it matters), **significance** (why the question matters to the field and to patients), **innovation** (what is new — method, question, approach), **approach** (how it will be done — design, methods, analysis, timeline), **preliminary data** (evidence the team can execute), and **environment/mentorship** (for career-development awards).

The methodological content of a strong grant is the **research plan**: the specific aims must be answerable by the proposed methods; the methods must be appropriate to the aims; the analysis plan must be specified in advance (the SAP logic applied to grants); and the milestones must be realistic. Funders increasingly require **rigor and reproducibility plans** — authentication of key resources, power analyses, plans for data management and sharing — reflecting the same standards applied to publications.

**Team science** is the dominant mode: large grants require assembled teams with complementary expertise, and the grant must demonstrate that the team — not just the PI — can execute. **Mentorship** in grants (career-development K-awards and similar) makes the mentor-mentee relationship a methodological object: the proposal must show a credible plan for developing the candidate's independence.

### 25.8 Funding mechanisms and research careers

Medical research is funded through several mechanisms with different logics. **Project grants** (R01-equivalents, project awards) fund a specific question for a defined period; they are the workhorse of investigator-initiated research. **Program-project grants** fund integrated programs of related projects. **Career-development awards** fund the scientist as well as the science. **Center grants** fund infrastructure and collaborative science. **Contract research** — industry-sponsored trials and studies — operates under different incentives and has its own methodological literature (Part 18's discussion of funding bias).

**Peer review of grants** has its own pathologies: reviewers reward safe, incremental proposals over risky, innovative ones; preliminary data requirements disadvantage early-career and high-risk/high-reward science; and the study-section format can entrench consensus. **Alternative funding models** — funding the question rather than the team, funding registered reports, funding replication — are methodological reforms aimed at the same biases that afflict publication.

**Research careers** have their own methodological dimension: the skills required — grant writing, team leadership, mentorship, translation — are learned, and the pipeline leaks at predictable points (the transition to independence, the mid-career plateau, the loss of women and underrepresented minorities). Methodological training that ignores career craft produces scientists who can design rigorous studies but cannot sustain the infrastructure to conduct them.

### 25.9 The writing process: drafting, revision, and the rhetoric of science

The craft of scientific writing has a process dimension that is methodologically relevant. **Drafting** — producing a complete first version before extensive revision — is more efficient than line-by-line polishing, because revision requires seeing the whole argument. **Reverse outlining** — extracting the topic sentence of each paragraph to check the argument's logic — is a diagnostic tool for structural problems that line editing cannot fix. **Writing for the reader** — the "given-new" contract (each sentence's new information should be placed where the reader expects it) — determines whether a technically correct paper is actually understandable.

The rhetoric of science deserves methodological attention because it is not decoration: the choice of verbs ("demonstrates" vs. "suggests" vs. "is consistent with"), the framing of limitations (as caveats vs. as threats), and the ordering of evidence (leading with the strongest or the most surprising finding) all shape what readers believe — and can shape it beyond what the data support. A paper that says "our findings demonstrate that X causes Y" when the design supports only association is not a stylistic choice; it is a misrepresentation. The methodological discipline is to match linguistic certainty to epistemic certainty — the same discipline applied to statistics, applied to sentences.

**Revision** is where most scientific writing quality is made. External feedback — from co-authors, mentors, colleagues — catches what the writer cannot see. **Read-aloud revision** catches sentences that are grammatically correct but semantically broken. **The "so what" test** — asking of every paragraph whether it advances the argument — eliminates the padding that dilutes findings. And **the abstract-last principle** — writing the abstract only after the paper is finished — prevents the abstract from promising more than the paper delivers.

### 25.10 Journals, impact, and the politics of publication

Where a paper is published is a methodological decision, not merely a logistical one. Journal choice affects **visibility** (who will find and read it), **credibility** (what the venue signals about quality), **access** (open access vs. subscription), and **timeliness** (review speed). The methodological considerations include: does the journal's scope match the paper's contribution? Does the journal's peer-review process match the paper's needs (a methods paper may need different review than a clinical trial)? Is the journal's reputation commensurate with the claims being made?

The **impact factor** and related metrics are methodologically problematic as measures of journal quality — they measure citation frequency, which reflects popularity, field size, and review speed as much as quality — but they are widely used as proxies. The **DORA declaration** and **San Francisco Declaration on Research Assessment** argue for evaluating research on its content, not its container. **Predatory journals** — publishers that accept papers with minimal or no review for a fee — exploit the publish-or-perish incentive and the open-access funding model; they are identifiable by aggressive solicitation, rapid "review," and lack of editorial transparency, and publishing in them damages the author's credibility and can contaminate systematic reviews.

**Open access** is a methodological-reform movement as much as an economic one: making research freely available increases access, accelerates science, and enables text-mining and meta-research — but it shifts costs to authors (article processing charges) and has enabled predatory publishing. The **Plan S** initiative and **cOAlition S** represent policy-level attempts to make open access the default; their methodological significance is that they change what "published" means — from a commodity sold to libraries to a public good funded by research budgets.

### 25.11 Grant writing in depth: the study-section game

The grant review process is itself a methodological object worth understanding. **Study sections** — standing committees of experts who review proposals — operate with their own dynamics: reviewers develop reputations for being tough or lenient; consensus emerges through discussion; and the group's collective judgment may diverge from individual assessments. **Paylines** — the funding percentile below which proposals are not funded — create a threshold effect: a proposal just above the line is funded, one just below is not, regardless of the small difference in quality.

The methodological implications for applicants are real. **Preliminary data** requirements favor established investigators and incremental work over risky innovation; early-career scientists must often choose between feasible-but-boring and innovative-but-unfundable. **The "fundability" of a proposal** depends not only on its methodological quality but on its fit with current priorities, the review panel's composition, and the political economy of the funding agency. **Resubmission** is common and methodologically significant: a revised proposal that addresses reviewer concerns is not the same study as the original — the review process itself shapes the research.

**Alternative review models** — patient involvement in review, community-based participatory review, funding without preliminary data for high-risk proposals — are methodological reforms aimed at the biases of the traditional system. The NIH's **All of Us** program, the **Patient-Centered Outcomes Research Institute (PCORI)**, and the **Cochrane Collaboration's** funding models represent different attempts to align research funding with patient priorities rather than investigator curiosity alone.

### 25.12 Mentorship and the research career as methodology

The development of a research career is a methodological process — the acquisition of skills, the building of networks, the navigation of institutions — and it deserves the same analytical attention as study design. **Mentorship** is the primary mechanism: effective mentors provide technical guidance (how to design, analyze, write), career guidance (how to navigate institutions, build a portfolio), and advocacy (sponsorship for opportunities). The methodological literature on mentorship identifies specific practices: regular meetings, progressive responsibility, protected time for writing, and honest feedback.

**Team science** has become the dominant mode of large-scale medical research, and it introduces methodological challenges: who gets credit, how decisions are made, how conflicts are resolved, and how the team's collective intelligence is harnessed rather than diluted. **Large consortia** — UK Biobank, All of Us, UKCTAS — require governance structures that are themselves methodological objects: data access committees, analysis working groups, publication policies, and authorship criteria.

The pipeline leaks at predictable points: the transition from postdoc to independence, the mid-career plateau, the loss of women and underrepresented minorities at senior levels. **Methodological training** that ignores career craft produces scientists who can design rigorous studies but cannot sustain the infrastructure to conduct them. The mature position is that research methodology includes not only how to do science but how to build the conditions under which science can be done.

### 25.13 The ethical dimensions of scientific communication

Scientific communication carries ethical obligations that extend beyond accuracy. **Authorship** must reflect genuine contribution; **acknowledgment** must credit non-author contributions; **conflicts of interest** must be disclosed; **data availability** statements must be honest about what can and cannot be shared; and **corrections and retractions** must be issued when errors are discovered — promptly and visibly, not buried.

**Salami slicing** — dividing one study's results into multiple publications to inflate publication counts — is a form of research waste and a distortion of the literature. **Duplicate publication** — publishing the same data in multiple venues — is outright misconduct. **Citation manipulation** — excessive self-citation, citation cartels, coercive citation — distorts the metric ecosystem. **Image manipulation** — altering figures to enhance results — is fraud that automated screening increasingly detects.

The methodological point is that the literature is only as trustworthy as the integrity of its contributors. Communication is the final stage of research, and it is where the research enterprise's ethical standards are either upheld or abandoned.

### 25.14 The future of scientific communication

Several forces are reshaping how medical research is communicated. **Living systematic reviews** and **living guidelines** make evidence a continuous product rather than a periodic publication — a methodological shift from documents to processes. **Registered reports** and **results-blind review** attack publication bias at its root by reviewing methods before results are known. **Open peer review** and **published reviewer reports** make the evaluation process itself transparent and auditable. **Preprints** have normalized rapid dissemination, with the methodological consequence that the boundary between "published" and "unpublished" has blurred — requiring new norms about how unreviewed work is cited and weighted.

**Altmetrics and social media** have changed the attention economy of science: papers can go viral before review, and public engagement is now a recognized component of research impact — with the methodological risk that popularity is mistaken for quality. **AI-assisted writing and review** is emerging across the pipeline — from literature screening to manuscript drafting to reviewer response — raising the same questions about intellectual contribution and accountability that AI raises everywhere else in this domain.

The methodological constant beneath all these changes is the same: communication is the final stage of research, and its quality determines whether the research matters. The tools change; the discipline — proportionate claims, honest methods, transparent uncertainty — does not.

---

## 26. ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING IN MEDICAL RESEARCH METHODS

### 26.1 AI/ML as a research method: what it can and cannot do

Artificial intelligence and machine learning are not a single method but a family of techniques for finding patterns in data too complex for conventional statistics — deep learning for imaging, natural language processing for clinical text, reinforcement learning for sequential decisions, foundation models for general-purpose prediction. In medical research they appear at every stage: hypothesis generation from literature, data extraction from records, prediction model development, trial design optimization, and evidence synthesis.

The methodological question is the same as for every method: **what can this technique establish, and under what conditions?** AI/ML is exceptional at prediction — finding patterns that generalize within a defined data distribution. It is not, by itself, a causal method: a model that predicts an outcome from covariates does not identify why the outcome occurs, and a model that associates a treatment with a benefit does not establish that the treatment causes it. The distinction between **prediction and causation** — central to this entire domain — is the methodological fault line on which most AI/ML claims in medicine founder.

### 26.2 Prediction vs. causation: the core methodological distinction

A machine-learning model trained to predict mortality from EHR data learns the statistical regularities of the training population. It may achieve excellent discrimination — ranking patients by risk accurately — while encoding the biases of the healthcare system that produced the data: if Black patients were historically undertreated for pain, the model learns that Black patients report less pain; if women were historically underdiagnosed for cardiovascular disease, the model learns that women have lower cardiac risk. The model is not "wrong" — it accurately predicts outcomes in a biased system — but the predictions are then used as if they describe biology rather than system behavior.

This is the **label bias** problem: prediction models trained on outcomes that reflect healthcare disparities will reproduce and amplify those disparities. The methodological response is not to abandon prediction but to specify what is being predicted — disease biology or healthcare-system outcomes — and to evaluate fairness explicitly (Section 26.6).

The causal question is different: does intervention X cause outcome Y? AI/ML can assist causal inference — doubly robust methods use ML for nuisance estimation, causal forests estimate heterogeneous treatment effects, reinforcement learning informs adaptive trial design — but the causal identification still rests on the assumptions of the underlying design (randomization, exchangeability, instrument validity), not on the ML algorithm. An ML model cannot rescue an observational design from unmeasured confounding; it can only estimate the associations more flexibly.

### 26.3 Model development: the pipeline and its pitfalls

A clinical prediction model follows a defined methodological pipeline: **problem definition** (what is predicted, in whom, for what decision), **data assembly** (sources, inclusion, missing data), **feature engineering** (variables, preprocessing), **model development** (algorithm selection, hyperparameter tuning), **validation** (internal, temporal, geographic, external), **calibration** (does predicted probability match observed frequency?), and **implementation** (integration into workflow, monitoring).

The pitfalls are well-documented and recur across the literature. **Data leakage** — information from the future or from the outcome itself entering the predictors — produces inflated performance that collapses in deployment. **Overfitting** — models that memorize training data rather than learning generalizable patterns — is the central threat, addressed by cross-validation, regularization, and external validation but never eliminated. **Spectrum bias** — models validated in populations different from deployment populations — is the most common cause of real-world failure. **The winner's curse** — reporting the best-performing model from many tried without correcting for multiplicity — inflates apparent performance.

The **TRIPOD+AI** reporting guideline (Part 16) specifies what must be reported for prediction-model studies; **PROBAST** provides risk-of-bias assessment; **SPIRIT-AI** and **CONSORT-AI** extend trial reporting to AI interventions. These guidelines exist because the AI literature has repeated every methodological error that plagued earlier prediction research — small samples, no external validation, no calibration assessment, no fairness analysis — at larger scale and faster speed.

### 26.4 Validation: the make-or-break step

External validation — testing the model in data not used for development — is the single most important methodological step and the most frequently skipped. A model developed in one hospital system may fail in another because of differences in case-mix, coding practices, documentation, or population. **Temporal validation** (testing on later data from the same site) detects drift; **geographic validation** (testing in other sites) detects transportability failure; **domain validation** (testing across different EHR systems or countries) is the strongest test.

The methodological standard emerging from the literature is that a prediction model should not be considered validated until it has been tested in at least one independent dataset, ideally with calibration assessment — not just discrimination (AUC) but whether predicted probabilities match observed frequencies. A model with AUC 0.85 that is miscalibrated is clinically dangerous: it systematically over- or under-estimates risk, and clinicians acting on it make systematically wrong decisions.

### 26.5 Fairness, bias, and the social determinants of algorithmic harm

AI/ML systems can discriminate — not through intent but through data. **Demographic parity**, **equalized odds**, and **calibration across groups** are the formal fairness criteria, and they are mathematically incompatible in general (you cannot satisfy all simultaneously). The methodological problem is deeper: fairness metrics measure statistical parity, but the harms of algorithmic bias are distributional and contextual — a model that is "fair" on average may still harm specific subgroups in specific contexts.

**Proxy discrimination** — models using variables correlated with protected attributes (zip code as proxy for race, prior healthcare utilization as proxy for socioeconomic status) — evades simple fairness checks. **Historical bias** — models trained on data reflecting past discrimination — reproduces it. **Deployment bias** — models changing behavior in ways that alter the data they were trained on (e.g., a triage model that redirects patients, changing future training data) — is a feedback-loop problem analogous to the performativity of economic models.

The methodological response is multi-layered: explicit fairness evaluation alongside discrimination and calibration; subgroup analysis as standard practice; documentation of known limitations; and governance structures that make bias assessment an ongoing responsibility rather than a one-time validation step.

### 26.6 Explainability, interpretability, and the limits of "the model said so"

Clinical AI systems must explain their outputs — not because explanation is philosophically required but because clinicians, patients, and regulators need to understand *why* a recommendation was made to trust it, override it appropriately, and detect errors. **Explainable AI (XAI)** methods — SHAP values, LIME, attention visualization, counterfactual explanations — provide post-hoc explanations of model behavior, but their reliability is contested: explanations can be unstable, misleading, or wrong even when the underlying prediction is correct.

The deeper methodological point is that **interpretability is a property of the model class, not a feature added afterward**. Linear models, logistic regression, and decision trees are inherently interpretable; deep neural networks are not, and post-hoc explanations are approximations that may not reflect the model's actual reasoning. For high-stakes clinical decisions, the choice between a slightly less accurate interpretable model and a more accurate black box is a methodological-ethical trade-off that TRIPOD+AI and regulatory frameworks increasingly require be made explicit.

### 26.7 Foundation models and clinical NLP

Large language models (LLMs) and foundation models represent a qualitative shift: models trained on massive text corpora that can perform many tasks with minimal task-specific data. In medical research they are being applied to literature synthesis, clinical note summarization, patient communication, clinical trial matching, and — more controversially — clinical decision support.

The methodological challenges are substantial. **Hallucination** — generating plausible but false content — is a known failure mode with potentially lethal consequences in clinical contexts. **Training-data contamination** — models trained on data that includes the evaluation set — inflates apparent performance. **Temporal cutoff** — models cannot know events after their training cutoff, making them unreliable for current medical knowledge without retrieval augmentation. **Bias amplification** — foundation models trained on the internet's text reproduce and amplify the biases of their training data, including medical misinformation.

**Retrieval-augmented generation (RAG)** — grounding model outputs in retrieved authoritative sources — is a methodological mitigation, not a solution: it reduces but does not eliminate hallucination, and the quality of the retrieved sources becomes a new methodological dependency. **Evaluation of LLMs in medicine** is itself an unsolved methodological problem: benchmarks measure performance on curated tasks, not clinical utility; and the rapid pace of model development means published evaluations are obsolete within months.

### 26.8 AI in clinical trials and regulatory frameworks

AI/ML is entering clinical trials at multiple points: **eligibility screening** (matching patients to trials via NLP on records), **endpoint assessment** (AI-derived imaging endpoints, digital biomarkers), **adaptive randomization** (ML-informed treatment assignment), **monitoring** (anomaly detection in safety data), and **as the intervention itself** (AI diagnostic or therapeutic devices).

The regulatory frameworks are evolving rapidly. **FDA** has issued guidance on AI/ML-based medical devices (the "Predetermined Change Control Plan" approach for continuously learning models), clinical decision support software (the CDS guidance distinguishing decision support from diagnosis), and good machine-learning practice (GMLP) principles. **EMA** has adopted a similar risk-based approach with reflection papers on AI. **IMDRF** (International Medical Device Regulators Forum) provides harmonized principles for AI/ML medical devices globally.

The methodological core of AI regulation is **locked vs. adaptive algorithms**: a locked algorithm has fixed parameters after deployment; an adaptive algorithm continues learning from new data. Locked algorithms fit traditional regulatory frameworks; adaptive algorithms challenge them because the device that was approved is not the device that is deployed. The emerging solution — predetermined change control plans specifying what may change and how changes are validated — is a methodological innovation in its own right, attempting to bring continuous learning under regulatory governance.

### 26.9 The methodological questions AI raises for evidence-based medicine

The deepest contribution of AI to this domain may be the questions it forces the field to confront:

**Does AI change what counts as evidence?** A prediction model validated on historical data is a different epistemic object than a randomized trial — it describes associations in a population, not causal effects in individuals. Whether AI-derived evidence should enter GRADE-style frameworks, and how it should be rated, is an open methodological question.

**Can AI conduct research?** AI systems are being used for hypothesis generation, literature review, data analysis, and even manuscript drafting. The methodological question is whether AI-assisted research is research — whether the intellectual work that justifies authorship and accountability is present when the analysis is delegated to an algorithm.

**Does AI change the evidence ecosystem?** AI can accelerate evidence synthesis — automated screening, extraction, and meta-analysis — but it can also flood the literature with low-quality AI-generated papers (paper mills already use AI to scale fraud). The infrastructure of evidence production is itself becoming an AI deployment target, with both promise and peril.

**What is the role of the clinician-researcher?** As AI takes over more of the analytical pipeline, the clinician's role shifts from data analyst to question-asker, interpreter, and ethical guardian. The methodological skills required — asking the right questions, judging whether AI output is trustworthy, knowing when to override — are different from the skills of the statistical era, and training must evolve accordingly.

### 26.10 Specific ML methods used in medical research

The machine-learning toolbox applied to medical problems is diverse, and each family has different strengths and failure modes:

**Supervised learning** — training on labeled examples to predict outcomes — is the dominant approach. **Logistic regression** and **regularized linear models** (LASSO, ridge, elastic net) remain competitive with complex methods on tabular clinical data and are preferred when interpretability matters. **Tree-based methods** — random forests, gradient boosting (XGBoost, LightGBM) — dominate structured-data prediction and handle nonlinearities and interactions naturally. **Support vector machines** and **k-nearest neighbors** are classical methods with specific niches. **Neural networks** — multilayer perceptrons for tabular data, convolutional networks for imaging, recurrent and transformer architectures for sequences and text — excel at unstructured data (images, waveforms, text) but require large datasets and carry the highest overfitting and opacity risks.

**Unsupervised learning** — finding structure without labels — is used for patient stratification, anomaly detection, and dimensionality reduction. **Clustering** algorithms (k-means, hierarchical, Gaussian mixtures) identify subgroups; **autoencoders** learn compressed representations; **topic modeling** extracts themes from text corpora.

**Reinforcement learning** — learning sequential decision policies through trial-and-error — is applied to treatment optimization (e.g., sepsis management, ventilation strategies) but faces severe constraints in medicine: exploration is dangerous (you cannot randomly try harmful actions on patients), sample efficiency is poor (clinical episodes are expensive), and reward specification is ethically fraught. **Contextual bandits** — a simpler variant that chooses among actions given context without long-term planning — are more tractable and are being piloted in adaptive trial designs.

**Semi-supervised and self-supervised learning** — using large amounts of unlabeled data with small labeled sets — addresses medicine's label scarcity: expert annotation is expensive, and much clinical data is unlabeled. **Federated learning** — training models across institutions without sharing raw data — addresses privacy constraints but introduces new methodological problems (non-IID data, heterogeneity across sites).

### 26.11 Evaluation metrics and their misuse

The metrics used to evaluate medical AI are themselves methodological objects, and their misuse is common:

**Discrimination** — AUC-ROC for classification, C-index for survival — measures ranking ability but says nothing about calibration. A model can have excellent discrimination and be clinically useless if miscalibrated.

**Calibration** — agreement between predicted probabilities and observed frequencies — is assessed by calibration plots, calibration-in-the-large, and calibration slope. It is the most clinically important property and the most frequently ignored in AI papers.

**Decision-analytic evaluation** — decision curves, net benefit, clinical utility — assesses whether using the model improves decisions compared to alternatives (treat all, treat none, treat by a simpler rule). This is the metric that matters most clinically and the one least reported.

**Fairness metrics** — demographic parity, equalized odds, calibration across groups — measure whether the model performs equitably across subgroups. As noted, these are mathematically incompatible in general, forcing explicit trade-off decisions.

**Robustness and drift** — performance degradation over time, across sites, or under distribution shift — is assessed by temporal and geographic validation. A model that was accurate at deployment may degrade as practice patterns change.

The methodological error is reporting only the metrics that favor the model — typically discrimination on the development dataset — while omitting calibration, decision utility, fairness, and external validation. TRIPOD+AI requires reporting all of these; the literature's failure to comply is a documented problem.

### 26.12 Deployment, monitoring, and post-market surveillance

A model that passes validation is not finished; it must be monitored in deployment. **Data drift** — changes in the input distribution (new documentation practices, different patient populations, EHR upgrades) — degrades performance silently. **Concept drift** — changes in the relationship between predictors and outcomes (new treatments, evolving standards of care) — degrades performance semantically. **Feedback loops** — the model's own recommendations changing clinician behavior and thus future training data — create dynamic instability.

**Post-market surveillance** for AI devices is methodologically immature: traditional adverse-event reporting assumes a static device, but AI systems change (or their data changes) continuously. The FDA's Predetermined Change Control Plan approach attempts to address this by specifying in advance what changes are permitted and how they will be validated — a methodological innovation that brings continuous learning under regulatory governance.

**Monitoring infrastructure** — dashboards tracking performance metrics, alerts for degradation, periodic revalidation — is a research method in its own right: ongoing evaluation of whether the model continues to deliver its promised benefit in real-world conditions. The learning health system vision requires this monitoring to be systematic, not ad hoc.

### 26.13 A worked example: sepsis prediction

Consider a widely studied problem: early prediction of sepsis from EHR data — a canonical AI-in-medicine application that illustrates both the promise and the pitfalls.

**Problem and data.** Sepsis is time-critical; early recognition improves outcomes. The task is to predict sepsis onset from vital signs, laboratory values, and clinical notes in the hours before diagnosis. Training data come from EHRs — tens of thousands of ICU stays with time-series measurements.

**Model development.** A gradient-boosted model or recurrent neural network processes time-series data to produce hourly risk scores. The model is trained to predict sepsis onset within a defined window (e.g., next 6 hours) using features available at each time point.

**Validation.** Internal validation (cross-validation within the development site) typically shows excellent performance — AUC 0.85–0.95. External validation in a different hospital system typically shows degradation — AUC 0.70–0.80 — because of differences in documentation, case-mix, and sepsis definition. Calibration is often poor: the model overestimates risk in low-prevalence populations.

**Deployment challenges.** The model generates alerts; clinicians override most of them because the alert burden is too high (false positives) or because they disagree with the prediction. The alert fatigue problem — too many false alarms leading to ignored true alarms — is the central deployment failure. Models trained on retrospective data may not account for the fact that clinicians will change behavior in response to alerts (the model's predictions alter the data it was trained on).

**The methodological lesson.** Sepsis prediction illustrates the full pipeline: excellent discrimination in development, degraded performance externally, poor calibration in deployment, and alert fatigue that negates clinical benefit. The model is not "wrong" — it accurately learns the patterns in its training data — but the patterns do not generalize to the clinical decision context. The methodological discipline — external validation, calibration assessment, decision-analytic evaluation, and deployment monitoring — is what separates a publishable model from a clinically useful one.

### 26.14 AI in evidence synthesis and automated research

AI is being applied to the evidence-synthesis pipeline itself: automated title/abstract screening for systematic reviews, data extraction from full texts, risk-of-bias assessment, and even draft meta-analysis. The methodological promise is real — screening is the most labor-intensive stage of systematic reviews, and automation could accelerate living reviews and expand coverage. The methodological risks are equally real: a screening algorithm trained on past reviews inherits their biases; extraction errors propagate silently into synthesis; and the opacity of deep-learning classifiers makes it hard to audit why a study was excluded.

The emerging standards require **human verification of AI outputs** — AI as a screening aid, not a screening replacement — and **transparent reporting of AI methods** in review protocols. The methodological principle is the same as everywhere else in this domain: AI can assist the research process but cannot substitute for the judgment that makes research trustworthy. A systematic review whose screening was delegated entirely to an unvalidated algorithm is not a systematic review; it is an algorithmic summary with a methodology section attached.

**AI-assisted research conduct** extends further: large language models can draft manuscripts, generate code, perform statistical analyses, and respond to reviewer comments. The methodological question is where assistance becomes delegation — and whether the intellectual work that justifies authorship (conception, analysis, interpretation, accountability) is present when the heavy lifting is done by an algorithm. The ICMJE authorship criteria require substantial intellectual contribution; whether prompting an LLM constitutes such contribution is an open question that authorship guidelines have not yet addressed.

### 26.15 The mature methodological position

AI/ML is a powerful tool for medical research — for prediction, for pattern discovery, for scaling evidence synthesis — but it is not a methodological panacea. Its predictions are associations, not causes; its validations are dataset-specific, not universal; its explanations are approximations, not truths; and its biases are inherited from the systems that produced its training data. The methodological discipline this domain has developed — the insistence on asking the right question, choosing the right design, validating before trusting, and reporting honestly — applies to AI with the same force as to any other method. The tool changes; the discipline does not.

---

*Part 008 continues the deepening: sample-size and power calculations in depth, GRADE evidence-profile worked examples, and remaining methodological frontiers toward the domain synthesis.*
