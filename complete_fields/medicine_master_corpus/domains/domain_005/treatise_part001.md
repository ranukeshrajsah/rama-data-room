---
title: "DOMAIN 05 — MEDICAL RESEARCH METHODOLOGY, SCIENTIFIC REASONING AND EVIDENCE-BASED MEDICINE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_005/treatise_part001.md
document_type: treatise
last_reviewed: 2026-11-30
department: "I — Foundations of Medical Science"
domain: 05 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 001"
blueprint_reference: "`blueprint/department_01_foundations.md`"
---
# DOMAIN 05 — MEDICAL RESEARCH METHODOLOGY, SCIENTIFIC REASONING AND EVIDENCE-BASED MEDICINE

## Treatise on How Medical Knowledge Is Generated, Evaluated and Applied

**Department:** I — Foundations of Medical Science
**Domain:** 05 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 001
**Blueprint reference:** `blueprint/department_01_foundations.md`

---







## MASTER CHAPTER HIERARCHY AND WORD ALLOCATION

| Ch | Title | Allocation | Part |
|----|-------|-----------|------|
| 0 | Domain charter, scope and method | 2,000 | 001 |
| 1 | Philosophy of medical science and scientific reasoning | 7,000 | 001 |
| 2 | The scientific method in medicine | 6,000 | 001 |
| 3 | History of medical research methods | 4,000 | 001 |
| 4 | Hypothesis generation and research ideation | 4,000 | 001 |
| 5 | Formulating the research question (PICO, FINER, alternatives) | 4,000 | 001 |
| 6 | Selecting the study design | 6,000 | 001 |
| 7 | Measurement in medicine | 5,000 | 001 |
| 8 | Bias: taxonomy and mechanisms | 7,000 | 001 |
| 9 | Confounding: theory and control | 5,000 | 001 |
| 10 | Causal inference: from Hill to modern methods | 8,000 | 001 |
| 11 | Statistical inference and quantitative design | 6,000 | 002 |
| 12 | Trial methodology and reporting standards | 5,000 | 002 |
| 13 | Research ethics and governance (overview) | 5,000 | 001 |
| 14 | Evidence hierarchies and critical appraisal (overview) | 4,000 | 002 |
| 15 | Evidence synthesis: systematic reviews and meta-analysis | 8,000 | 002 |
| 16 | GRADE, appraisal tools and diagnostic/prognostic test research | 7,000 | 002 |
| 17 | Knowledge translation, implementation and real-world evidence | 5,000 | 002 |
| 18 | Emerging methods: adaptive designs, living reviews, AI | 4,000 | 002 |
| 19 | Metascience, reproducibility and the future of medical evidence | 3,000 | 002 |
| 20 | Synthesis and reference archive | — | later |
| | **Total** | **~98,000 cap → ~75,000 core** | |

---

## TREATISE — PART 001: DOMAIN CHARTER AND CHAPTERS 0–10, 13

### 0.1 Domain charter

This domain concerns the machinery of medical knowledge: how a clinical question becomes a research question, how the research question determines a design, how the design constrains what can be believed about the answer, and how surviving evidence is graded, synthesized, and applied. It sits at the intersection of philosophy of science, epidemiology, statistics, ethics, and clinical practice.

Medicine is unusual among the sciences in that its primary output is not a theory but a decision: whether to prescribe, screen, refer, or refrain. The methodology of medical research is therefore not merely descriptive but normative — it adjudicates between competing claims about what helps patients and what harms them. A poorly designed drug trial can kill; a misunderstood association can misdirect an entire specialty for decades. The corpus treats methodological rigor not as an academic nicety but as a patient-safety imperative.

The domain assumes competence in basic statistics and elementary epidemiology (see companion domains on biostatistics and epidemiology) and develops the integrative reasoning that distinguishes *a study* from *evidence*.

### 0.2 What this domain covers

- The epistemology of medical science: what makes a claim about medicine scientific, and how medical reasoning differs from (and resembles) reasoning in physics or biology.
- The cycle of inquiry: observation → question → hypothesis → design → measurement → analysis → inference → replication → application.
- The taxonomy of study designs and the logic of choice among them.
- Sources of error: bias, confounding, measurement error, and their formal control.
- Causal inference: counterfactuals, randomized and observational methods, instrumental variables, Mendelian randomization, target trial emulation.
- Evidence evaluation: critical appraisal, reporting guidelines, systematic review and meta-analysis, GRADE.
- Translation: implementation science, real-world evidence, knowledge translation.
- Governance: research ethics, regulation, integrity, and reproducibility.

### 0.3 What this domain does not cover

- The content of epidemiology (disease distribution, surveillance) — treated in the epidemiology domain.
- Detailed statistical theory (likelihood theory, Bayesian computation) — treated in the biostatistics domain.
- Clinical-trial operations in depth (pharmacovigilance, regulatory submissions) — summarized here, detailed elsewhere.
- The philosophy of medicine's broader conceptual questions (disease ontology, mind–body) — treated in the philosophy domain (Domain 3).

### 0.4 Terminology and conventions

**Evidence** denotes empirically supported claims, graded by methodological quality. **Internal validity** denotes the degree to which a study's results are unbiased estimates of the causal effect in its own population; **external validity** (generalizability) denotes their applicability elsewhere. **Association** denotes statistical dependence; **causation** denotes that an intervention changes an outcome. These terms are used in their technical senses throughout, and their distinction is never relaxed for rhetorical convenience.

Additional conventions: *effect size* refers to a quantified measure of association or effect (risk ratio, odds ratio, mean difference, hazard ratio); *precision* refers to the narrowness of the uncertainty interval around an estimate; *accuracy* in diagnostics refers to agreement with a reference standard; *reliability* (or reproducibility) refers to consistency of measurement; *validity* refers to whether a measurement or inference measures what it claims to. Where these concepts are commonly conflated in the literature — reliability with validity, precision with accuracy — this treatise insists on the distinction.

### 0.5 The epistemic architecture of clinical medicine

Clinical medicine operates with a layered epistemology that this domain makes explicit:

- **Layer 1 — direct observation.** What the clinician sees, hears, and measures in a patient. Observation is theory-laden but foundational.
- **Layer 2 — diagnostic inference.** Moving from observations to a probabilistic judgment about what disease process is present. This is covered in detail in the clinical reasoning domain but depends on the measurement and bias concepts here.
- **Layer 3 — prognostic inference.** Predicting the likely course of illness under different management strategies.
- **Layer 4 — therapeutic inference.** Deciding what intervention, if any, changes the prognosis favorably.
- **Layer 5 — population inference.** Generalizing from individuals to populations, and from samples to the world.

Each layer has its own methods and its own characteristic errors. The diagnostic layer fails through pattern-recognition errors and premature closure; the prognostic layer through base-rate neglect and overconfidence; the therapeutic layer through confounding and bias; the population layer through ecological fallacy and selection effects. Methodological training is, in essence, training in the error structure of each layer.

### 0.6 The clinician-researcher as a hybrid identity

The production of medical evidence requires people who are simultaneously clinicians (who understand the clinical problem from inside) and researchers (who understand the inferential machinery). This hybrid identity is hard to sustain: clinical demands consume the time research requires, and research training can distance the investigator from clinical intuition. The most productive medical scientists — those who generate the trials and cohorts that change practice — typically maintain dual appointments and dual fluency. This treatise assumes the reader may occupy either role and writes for both.

### 0.7 Scope statement and reader guidance

This domain assumes: (a) basic statistical literacy — the reader should know what a mean, proportion, standard deviation, and confidence interval are; (b) elementary epidemiological concepts — incidence, prevalence, risk; (c) familiarity with the clinical encounter. It does not assume familiarity with causal inference theory, systematic review methodology, or research ethics frameworks; these are developed here. Where a topic is treated in depth elsewhere in the corpus, this treatise gives the methodological essentials and points to the companion domain for depth.

---

## 1. PHILOSOPHY OF MEDICAL SCIENCE AND SCIENTIFIC REASONING

### 1.1 What makes medical knowledge "scientific"?

A body of claims about medicine is scientific when it is empirically testable, revisable in light of evidence, and produced by methods whose error structure is understood. The philosopher Karl Popper's falsificationism — that scientific theories must be capable of being refuted — has been enormously influential in medicine, but medicine resists simple falsificationism: most clinical hypotheses are probabilistic, context-dependent, and cannot be tested in isolation. Medicine is better understood as a *problem-solving enterprise* in which claims gain credibility through convergent lines of evidence — experimental, observational, mechanistic, and clinical — rather than through any single decisive test.

This has a practical consequence often missed: a single randomized trial, however well conducted, rarely settles a question permanently. Medical knowledge is *self-correcting* rather than *self-proving*. Retractions, reversals (e.g., hormone replacement therapy, the "statin–cancer" controversy, antioxidant supplementation), and guideline revisions are not failures of the method but demonstrations of it working — slowly.

### 1.2 Induction, abduction, and deduction in clinical reasoning

Medical reasoning draws on three inferential forms:

- **Deduction** — deriving predictions from theory: "If this patient has X, then we should observe Y." Useful when theory is strong (e.g., physiology).
- **Induction** — generalizing from observations: "We have seen 40 patients respond; therefore the treatment works." The workhorse of clinical research, and the source of its central vulnerability: inductive conclusions are never certain, only increasingly probable.
- **Abduction** — inference to the best explanation: given a puzzling presentation, which diagnosis best explains it? Central to diagnostic reasoning, and the reason clinical diagnosis is sometimes described as *inference to the best explanation* rather than pattern matching.

The research methods in this domain are engineered systems for making induction rigorous: they control for the ways individual minds deceive themselves and each other.

### 1.3 Objectivity and its limits in medicine

Medical science prizes objectivity, but several features resist full objectification:

- **The patient is not an object.** Outcomes are experiences (pain, fatigue, quality of life) reported by the person being studied. Patient-reported outcomes are legitimate measurements, but they carry subjectivity that laboratory values do not.
- **The observer is inside the system.** Unlike astronomy, the clinician-researcher has expectations, incentives, and relationships with patients that can bend observations.
- **Values enter at every stage.** Choosing which outcomes matter, which harms are acceptable, which populations deserve study, and how much uncertainty justifies action are value-laden decisions that no method removes — though good methods make them explicit.

Scientific objectivity in medicine is therefore best understood as *procedural* — achieved through blinding, pre-registration, standardized measurement, peer review, and replication — rather than *absolute*.

### 1.4 The evidence-based medicine (EBM) program

EBM, crystallized by Sackett and colleagues ("Evidence-Based Medicine Working Group," *BMJ*, 1996), defined clinical practice as the conscientious, explicit, and judicious use of current best evidence in decisions about individual patients, integrated with clinical expertise and patient values. Its famous formulation — "external clinical evidence ... can inform but not dictate clinical decisions" — preserves the place of judgment while subordinating it to evidence.

EBM's intellectual lineage runs through Archie Cochrane's insistence (1972) that medicine should evaluate its interventions as carefully as it does pharmaceuticals, through randomized trials; through the epidemiological tradition of Bradford Hill and the Scottish Intercollegiate Guidelines Network; and through the "users' guides to the medical literature" series of Guyatt and colleagues, which operationalized critical appraisal into teachable skills.

EBM's critics (notably Feinstein, and more recently methodologists concerned with "evidence-based" medicine becoming "cookbook" medicine) argue that hierarchies of evidence devalue clinical expertise, pathophysiological reasoning, and the individual patient's narrative. The mainstream response — now institutionalized in frameworks like GRADE — is that evidence quality is *graded by context*: a well-conducted observational study can outweigh a poorly conducted RCT for certain questions (e.g., rare harms, long-term outcomes), and expert opinion can outrank both when evidence is absent or inapplicable.

### 1.5 Falsifiability, paradigms, and the sociology of medical knowledge

Thomas Kuhn's concept of *paradigm* — a shared framework of assumptions within which "normal science" operates until anomalies accumulate into a crisis and a new paradigm emerges — maps onto medicine's history: miasma theory → germ theory; humoral medicine → scientific medicine; authority-based → evidence-based practice. The sociology of scientific knowledge (e.g., Latour's *Laboratory Life*) reminds us that scientific facts are *constructed* through instruments, institutions, and social negotiation — while not denying that the underlying reality constrains what can be constructed. Both insights matter for methodologists: instrumentation and peer review shape what counts as a result, but the patient either responds or does not.

### 1.6 The distinction between science and technology in medicine

Much of what is called "medical science" is actually medical *technology*: the development of imaging devices, surgical techniques, drugs, and information systems. Technology evaluation requires different methods (engineering validation, usability, health economics) than scientific discovery requires. Conflating "does this device work as specified?" (a technical question) with "does using it improve patient outcomes?" (a clinical question) is a common and consequential error — a device can function perfectly and still harm patients.

### 1.7 Uncertainty as a constitutive feature

All medical knowledge is uncertain, and the methods of this domain exist largely to *quantify* rather than eliminate uncertainty. Confidence intervals, p-values, prediction intervals, and Bayesian posterior probabilities are different formalizations of the same epistemic situation: we do not know, and here is how much we don't. The mature clinician-scientist treats uncertainty as data, not as embarrassment.

### 1.8 Realism vs. instrumentalism in medical explanation

Should we believe that a statin lowers cardiovascular events *because* it inhibits HMG-CoA reductase? The mechanistic account is plausible and partially verified, but clinical inference formally requires only that the intervention, on average, changes the outcome. This distinction — between *realist* explanations (mechanisms are real) and *instrumentalist* ones (the intervention works, mechanism aside) — matters practically: some effective interventions (e.g., aspirin for preeclampsia prevention, deep brain stimulation for Parkinson's) were adopted before, or despite incomplete, mechanistic understanding. Methodology's job is to establish effects; mechanism is corroboration, not prerequisite.

---

## 2. THE SCIENTIFIC METHOD IN MEDICINE

### 2.1 The canonical cycle

The scientific method in medicine follows a recognizable cycle, though rarely in strict linear order:

1. **Observation and anomaly detection** — clinical observations, epidemiological patterns, laboratory surprises, or failures of existing theory generate questions.
2. **Question formulation** — the observation is sharpened into an answerable question (see Chapter 5 on PICO).
3. **Hypothesis generation** — candidate explanations or interventions are proposed (Chapter 4).
4. **Study design** — the design is chosen to discriminate among hypotheses while controlling error (Chapter 6).
5. **Protocol and ethics review** — methods are fixed in advance; ethical approval is obtained (Chapter 13).
6. **Execution and measurement** — data are collected under standardized protocols (Chapter 7).
7. **Analysis and inference** — data are analyzed with pre-specified methods; uncertainty is quantified (Chapter 11).
8. **Interpretation** — results are placed in context: bias, confounding, chance, generalizability.
9. **Replication and synthesis** — independent confirmation, systematic review, meta-analysis.
10. **Translation** — evidence informs guidelines, practice, and new questions.

Steps 4 and 7–9 are where medical methodology is most developed and most contested.

### 2.2 Observation and the role of the case report

The case report and case series — detailed descriptions of unusual presentations, unexpected responses, or novel harms — remain the lowest rung of the evidence hierarchy but historically the highest source of hypotheses. Virtually every major medical advance began as an observation someone found strange: penicillin's effect on staphylococcal contamination (Fleming, 1928), the link between thalidomide and phocomelia, the association between Helicobacter pylori and ulcers (Marshall and Warren). The case report's role is generative, not confirmatory: it proposes, it does not prove.

Modern counterparts — pharmacovigilance databases, spontaneous adverse event reports, "real-world" data mining — serve the same hypothesis-generating function at population scale.

### 2.3 Experimentation in medicine: the special problem of the human subject

Medicine's experiments are performed on humans who can refuse, whose outcomes depend on belief as well as biology, and whose participation must be voluntary. This generates constraints absent in other sciences:

- **Consent and equipoise** — trials are ethical only when genuine uncertainty exists about which arm is better, and participants must understand and agree to randomization.
- **Blinding** — because expectation affects outcomes (placebo effects, nocebo effects, observer bias), trials attempt to blind participants, providers, and assessors.
- **Standardization vs. realism** — the tighter the protocol, the cleaner the inference but the less the result resembles real practice (see target trial emulation, Part 2).

### 2.4 From bench to bedside: the translational pipeline

Medical science operates along a continuum:

- **T0 — basic science**: mechanisms in cells, animals, or in vitro.
- **T1 — translation to humans**: first-in-human safety, pharmacokinetics, proof-of-mechanism.
- **T2 — translation to patients**: efficacy trials in defined populations.
- **T3 — translation to practice**: effectiveness in real settings, implementation.
- **T4 — translation to population health**: population-level outcomes, policy.

The pipeline leaks at every stage. The famous "valley of death" between T1 and T2 — where promising preclinical findings fail in humans — reflects both biological differences between species and the different inferential standards of each stage. Methodologists increasingly argue that *all* stages should be viewed as evidence-generating, with preclinical evidence explicitly graded rather than assumed.

### 2.5 Peer review, publication, and self-correction

Peer review is medicine's primary quality-control mechanism — imperfect, slow, and vulnerable to bias, but still the best available filter. Its failures are instructive: the Surgisphere COVID-19 retractions (2020) showed that extraordinary claims can pass peer review when urgency overrides scrutiny; replication projects (psychology's Open Science Collaboration, cancer biology's Reproducibility Project) showed that a substantial fraction of published findings do not replicate.

Self-correction mechanisms — retractions, corrections, replication studies, living systematic reviews — are thus not optional add-ons but essential infrastructure. This domain treats *the health of the correction system* as a first-class methodological concern (see metascience chapter, Part 2).

### 2.6 Medical science as a collective enterprise

No individual can generate, evaluate, and apply medical knowledge alone. The enterprise depends on institutions: universities, hospitals, funding agencies, regulatory bodies, ethics committees, journals, and professional societies. Methodology cannot be separated from this institutional ecology — conflicts of interest, publication incentives, and regulatory capture all shape what evidence gets produced and believed. Methodological training therefore includes an understanding of *science policy* as much as of statistics.

### 2.7 The limits of the scientific method in medicine

Certain medical questions resist the standard cycle: rare diseases where trials are infeasible; surgical procedures where sham controls are unethical; palliative care where outcomes are existential rather than measurable; and the experience of illness itself. For these, medicine relies on alternative epistemic strategies — mechanistic reasoning, expert consensus, patient testimony, and qualitative research — which are legitimate but must be labeled as such, not dressed as randomized evidence. Intellectual honesty about *which kind of knowing* is being invoked is itself a methodological virtue.

---

## 3. HISTORY OF MEDICAL RESEARCH METHODS (BRIDGE)

The methodological tools used today were hard-won. James Lind's 1747 scurvy trial — twelve sailors, six treatments, the citrus group recovering — is often cited as the first controlled clinical comparison, though its design would fail modern standards. The modern RCT crystallized with the 1948 streptomycin trial for tuberculosis (Bradford Hill's design), which established randomization, concealed allocation, and objective outcome assessment as the template for therapeutic evaluation.

The evidence-based medicine movement of the 1990s–2000s (Cochrane Collaboration founded 1993; Sackett's working group; the Users' Guides) converted methodological ideals into a global infrastructure of systematic reviews, reporting guidelines (CONSORT 1996, PRISMA 2009/2020, STROBE 2007, STARD 2003/2015), and critical appraisal tools. The history of this domain is therefore also the history of *standardization* — the replacement of idiosyncratic judgment with shared, checkable procedures.

---

## 4. HYPOTHESIS GENERATION AND RESEARCH IDEATION

### 4.1 The sources of hypotheses

Medical hypotheses arise from several distinct sources, each with characteristic strengths and biases:

- **Clinical observation and case reports** — the bedside generates anomalies: unexpected responses, paradoxical presentations, clusters of rare events. This is medicine's oldest and still most generative source.
- **Epidemiological patterns** — geographic clusters, temporal trends, demographic gradients, and "natural experiments" (e.g., the observation that populations with high fish intake had low cardiovascular mortality seeded the omega-3 literature).
- **Basic science and mechanism** — molecular, cellular, and animal findings generate candidate interventions and biomarkers. The translational gap means these hypotheses are necessary but not sufficient.
- **Failure of existing theory** — when a treatment that "should" work doesn't, or a disease behaves unexpectedly, the anomaly points to missing biology.
- **Serendipidity** — penicillin, warfarin (from spoiled sweet clover), sildenafil (from angina research), and lithium's antimanic effect were all discovered by accident. Methodology cannot manufacture serendipity but can preserve the openness to notice it.
- **Reanalysis and data mining** — secondary analysis of existing datasets generates hypotheses cheaply but multiplies the multiple-comparisons problem (see statistical inference chapter).
- **Patient and public input** — patients identify outcomes that matter (fatigue, cognition, treatment burden) that investigator-driven research neglects. The James Lind Alliance priority-setting partnerships institutionalize this.

### 4.2 From observation to hypothesis: the sharpening process

A raw observation ("patients on drug X seem to do better") must be converted into a testable hypothesis. The standard sharpening requires specifying: the **population** of interest, the **exposure or intervention**, the **comparator**, and the **outcome** — the skeleton of PICO (Chapter 5). A hypothesis that cannot be stated in these terms is not yet a research hypothesis; it is a hunch.

### 4.3 Falsifiability and the asymmetry of evidence

Karl Popper's insight that scientific hypotheses must be *falsifiable* — capable in principle of being shown wrong — remains foundational, though medicine softens it: clinical hypotheses are probabilistic and context-bound, so "falsification" typically means "the evidence strongly disfavors," not "the hypothesis is dead." Still, the asymmetry is real: a single well-conducted refutation can overturn a hypothesis supported by a thousand anecdotes, while a thousand positive observations can be explained by a single confounder. This asymmetry is why medicine privileges experimental over observational evidence for causal questions.

### 4.4 The role of negative results

Negative findings — "treatment X does not improve outcome Y" — are as informative as positive ones but systematically underpublished. The file-drawer problem (studies with null results remaining unpublished) distorts the literature and is a major source of bias in evidence synthesis (addressed in Part 002). Methodologically mature researchers treat negative results as contributions, not failures.

### 4.5 Hypothesis generation vs. hypothesis testing

A crucial methodological distinction: the process of *generating* a hypothesis from the same data used to *test* it is circular and invalid. If you mine a dataset for associations and then test the "significant" ones in the same data, you have not tested anything — you have described noise. Legitimate hypothesis generation from data requires either (a) hypothesis generation in one dataset and testing in an independent one, or (b) explicit multiplicity correction and replication. This is the statistical form of the scientific method's demand that hypotheses precede tests.

### 4.6 The creativity problem

Methodology can discipline hypothesis *testing* but not hypothesis *generation*. The generation of good questions — the recognition that a clinical puzzle has a tractable answer — depends on broad reading, clinical immersion, methodological sophistication, and luck. This domain therefore treats question formulation as a skill distinct from technical design skill, and addresses it explicitly in the next chapter.

---

## 5. FORMULATING THE RESEARCH QUESTION

### 5.1 Why the question comes first

The research question is the fixed point around which everything else organizes: it determines the design, the population, the measurement, the analysis, and the interpretation. A poorly formulated question produces a well-executed study that answers the wrong thing. The history of medicine is littered with rigorous answers to trivial questions and sloppy answers to vital ones.

### 5.2 FINER criteria for a good question

A useful mnemonic for evaluating whether a question is worth pursuing (Feinstein/Hulley):

- **F**easible — can it be answered with available time, money, participants, and expertise?
- **I**nteresting — does it matter to science, patients, or policy?
- **N**ovel — does it add something not already known?
- **E**thical — can it be studied within ethical constraints?
- **R**elevant — will the answer change practice or understanding?

A question failing on any dimension should be reformulated or abandoned. In practice, feasibility and ethics are the most common killers; novelty and relevance the most commonly neglected.

### 5.3 PICO and its variants

The dominant framework for structuring clinical questions is **PICO**:

- **P** — Patient/Population/Problem: who is the question about? (e.g., "adults with type 2 diabetes and established cardiovascular disease")
- **I** — Intervention/Exposure/Index test: what is being done or measured? (e.g., "SGLT2 inhibitor")
- **C** — Comparator: compared to what? (e.g., "placebo" or "standard care")
- **O** — Outcome: what is measured? (e.g., "major adverse cardiovascular events at 3 years")

Variants adapt PICO to other question types: **PECO** (exposure questions), **PIRT** (prognostic: Population, Index, Reference standard, Time), and frameworks for qualitative research (SPIDER: Sample, Phenomenon of Interest, Design, Evaluation, Research type). Diagnostic questions replace the intervention with an index test and specify the reference standard.

PICO's power is its discipline: it forces the researcher to specify the comparison explicitly. "Does drug X work?" is not a research question; "Does drug X, compared to placebo, reduce MACE in adults with T2DM and established CVD?" is. The difference is the entire study.

### 5.4 Types of clinical questions

Clinical questions divide by what they ask:

- **Therapy/harm** — does an intervention help or hurt? → comparative effectiveness designs.
- **Diagnosis** — does a test accurately identify disease? → diagnostic accuracy designs.
- **Prognosis** — what is the likely course? → cohort designs with prediction modeling.
- **Etiology/harm** — what causes disease? → cohort, case-control, or experimental designs.
- **Prevention** — does an intervention prevent disease in at-risk people? → trial or cohort designs.

Each question type has a preferred design hierarchy, developed in Chapter 6.

### 5.5 From question to testable hypothesis

The final step converts the question into a hypothesis with a directional prediction and a measurable outcome. "SGLT2 inhibitors reduce MACE" is a hypothesis; "the hazard ratio for MACE will be <1.0 in the treatment arm" is a testable form. The choice of outcome measure — the specific variable that operationalizes "MACE" — is a measurement decision with profound consequences (Chapter 7).

### 5.6 Question quality determines evidence quality

A well-formulated question does not guarantee a good study, but a badly formulated question guarantees a wasted one. The methodology of this domain therefore begins where clinical thinking begins: with the disciplined formulation of what we actually want to know.

---

## 6. SELECTING THE STUDY DESIGN

### 6.1 The design question

Once the question is formulated, the researcher must choose a design — the architecture that determines what inferences are possible. The choice is constrained by: the question type (therapy vs. diagnosis vs. prognosis vs. etiology), the feasibility of randomization, the rarity of the exposure or outcome, the required follow-up time, ethical constraints, and resources.

### 6.2 The experimental–observational spectrum

At one pole are **experimental designs** — randomized controlled trials (RCTs) — where the investigator assigns exposure, enabling causal inference through randomization. At the other are **observational designs** — cohort, case-control, cross-sectional — where exposure is observed, not assigned, and causal inference must be reconstructed statistically. Between them lie quasi-experimental designs (natural experiments, instrumental variables, regression discontinuity) and pragmatic trials that blur the boundary.

The fundamental trade-off: **internal validity vs. external validity, feasibility vs. causal certainty**. RCTs maximize internal validity but sacrifice generalizability (strict eligibility criteria), feasibility (cost, time), and sometimes ethics (no equipoise for established treatments). Observational studies are cheaper, faster, more generalizable, and sometimes the only option — but their causal claims are always contestable.

### 6.3 Design selection for therapy questions

For "does intervention X improve outcome Y in population Z?":

- **First choice: RCT** — when feasible, ethical, and the outcome can be measured in reasonable time.
- **Pragmatic trial** — when the question is about effectiveness in real-world conditions rather than efficacy under ideal conditions.
- **Observational cohort or target trial emulation** — when randomization is infeasible, unethical, or the exposure is not assignable (e.g., environmental exposures, surgical techniques in routine use).
- **Case series/case reports** — hypothesis generation only, never confirmation.

### 6.4 Design selection for diagnostic questions

For "does test T accurately identify disease D?":

- **Cross-sectional diagnostic accuracy study** — all patients receive both the index test and a reference standard; sensitivity and specificity are computed.
- **Cohort or case-control designs** — when the reference standard is invasive or the disease is rare.
- Key requirement: comparison against a credible **reference standard** (the "gold standard"), and reporting per STARD guidelines.

### 6.5 Design selection for prognosis questions

For "what is the likely course of disease D, and what predicts it?":

- **Prospective cohort** — the workhorse; follows patients forward, measuring predictors and outcomes.
- **Retrospective cohort** — using existing data; faster but prone to missing-data and measurement problems.
- **Prediction model development/validation** — requires large cohorts, prespecified analysis, and external validation.

### 6.6 Design selection for etiology/harm questions

For "does exposure E cause outcome O?":

- **RCT** — for modifiable exposures where randomization is ethical.
- **Cohort** — for rare outcomes or long latency; measures incidence directly.
- **Case-control** — for rare diseases or outcomes; efficient but prone to recall and selection bias.
- **Mendelian randomization** — for lifetime exposures where RCTs are impossible; uses genetic variants as instrumental variables (Chapter 10).

### 6.7 The role of systematic review as a "design"

When the question has already been studied, the appropriate "study" may be a **systematic review** — a research design in its own right that synthesizes existing evidence. Part 002 treats this in depth.

### 6.8 Design is not destiny

A perfectly chosen design executed poorly produces worse evidence than a suboptimal design executed well. Design selection is necessary but not sufficient; execution quality — protocol adherence, data quality, analysis integrity — determines whether the design's theoretical advantages are realized. This is why critical appraisal tools (Part 002) assess *conduct*, not just *design*.

---

## 7. MEASUREMENT IN MEDICINE

### 7.1 The measurement problem

All medical research reduces, ultimately, to measurement: of exposures, outcomes, covariates, and the patients themselves. Measurement error is the silent killer of medical inference — it attenuates true effects, creates spurious ones, and renders precise estimates meaningless. The adage "garbage in, garbage out" applies with particular force in medicine, where the "garbage" is often a blood pressure reading taken by a tired nurse at 3 a.m.

### 7.2 Types of measurement

Medical measurements span several levels:

- **Physical quantities** — height, weight, blood pressure, temperature, laboratory analytes. These have objective referents but still carry instrument error, biological variability, and standardization problems.
- **Clinical signs** — observed findings (a murmur, a rash, a gait abnormality). These require trained observers and carry inter-rater variability.
- **Patient-reported outcomes** — symptoms, quality of life, functional status. These capture what matters to patients but are subjective and susceptible to response bias, recall bias, and placebo effects.
- **Composite endpoints** — combinations of outcomes (e.g., MACE = death + MI + stroke). These increase statistical efficiency but can obscure which component is affected and can be gamed by weighting choices.
- **Biomarkers** — molecular or imaging measures used as surrogate endpoints. Surrogates are efficient but dangerous: a biomarker can improve while the clinical outcome worsens (the "surrogate endpoint fallacy" — e.g., the CAST trial where encainide/flecainide suppressed arrhythmias but increased mortality).

### 7.3 Validity and reliability

Every measurement must be evaluated on two dimensions:

- **Reliability** (reproducibility) — does the measurement give consistent results? Assessed by test-retest reliability, inter-rater reliability (e.g., Cohen's kappa, intraclass correlation coefficient), and internal consistency.
- **Validity** — does the measurement measure what it claims? Types include content validity, criterion validity (correlation with a reference standard), construct validity (correlation with theoretical predictions), and consequential validity (does using it improve decisions?).

A measurement can be reliable without being valid (a scale that consistently reads 5 kg too heavy) and valid without being perfectly reliable (a noisy but unbiased measure). Both matter: reliability sets the ceiling on validity, and poor reliability attenuates effect estimates toward the null.

### 7.4 Sources of measurement error

- **Instrument error** — calibration drift, faulty equipment, assay variability.
- **Observer error** — inter-rater and intra-rater variability; reduced by blinding, training, and standardized protocols.
- **Patient factors** — biological variability (diurnal rhythms, acute illness), adherence to measurement protocols, literacy and language barriers.
- **Context effects** — "white coat hypertension," "white coat effect" on cognitive testing, digit preference in reading monitors.
- **Digit preference and rounding** — humans and instruments round to preferred values (0, 5), creating heaping in data.

### 7.5 Surrogate endpoints: the central measurement dilemma

Surrogate endpoints — biomarkers intended to substitute for clinical outcomes — are the most consequential and dangerous measurement choice in medicine. They enable smaller, faster trials but risk the surrogate fallacy: the intervention improves the surrogate but not (or harms) the clinical outcome. The FDA's "surrogate endpoint" pathway and the validation frameworks (e.g., the "Prentice criteria" for surrogate validity) attempt to formalize when a surrogate is trustworthy. The general rule: surrogates are acceptable for approval when the biological pathway is well understood and the surrogate-outcome relationship is strong; they are dangerous when the mechanism is uncertain or the surrogate is several steps removed from the outcome.

### 7.6 Measurement standardization and harmonization

The rise of multi-center trials, international consortia, and big-data research has made measurement standardization a first-order problem. Initiatives like the **PhenX** toolkit (standardized measures for epidemiological studies), the **OMOP CDM** (Observational Medical Outcomes Partnership common data model), and the **FAIR principles** (Findable, Accessible, Interoperable, Reusable) attempt to make measurements comparable across sites and time. Without harmonization, "the same" variable measured differently in different studies cannot be pooled — a major obstacle to meta-analysis.

### 7.7 The patient as measurement instrument

Patient-reported outcomes (PROs) treat the patient as the instrument of measurement. This is methodologically legitimate — arguably the only way to capture symptoms, function, and quality of life — but requires validated instruments (e.g., PROMIS, EQ-5D), attention to literacy and cultural adaptation, and awareness that PROs are susceptible to response shift (patients recalibrate what "good" means as their condition changes). The FDA now routinely requires PROs in trials, recognizing that clinician-assessed outcomes miss what matters most to patients.

### 7.8 Missing data: the measurement problem that won't go away

No medical study achieves complete measurement. Missing data — from loss to follow-up, skipped visits, incomplete questionnaires, assay failures — is the most common and least appreciated threat to validity. The methodological literature (Rubin's taxonomy of missing completely at random / at random / not at random) provides the framework, and modern methods (multiple imputation, inverse probability weighting, pattern-mixture models) provide the tools. The cardinal rule: **missing data is a problem to be modeled, not ignored** — complete-case analysis is almost always biased when missingness is related to outcomes.

---

## 8. BIAS: TAXONOMY AND MECHANISMS

### 8.1 What bias is

**Bias** is a systematic error — a tendency for the study's results to deviate from the truth in a particular direction, in expectation, even with infinite sample size. Bias is distinct from random error (which averages out with sample size) and from confounding (which is bias from a third variable, though the distinction is partly terminological). The methodological literature divides bias into three great families: **selection bias**, **information bias** (measurement bias), and **confounding bias** (treated in Chapter 9).

### 8.2 Selection bias

Selection bias arises when the study sample is systematically different from the population to which results are generalized, or when the compared groups differ in ways unrelated to the exposure of interest. Subtypes include:

- **Sampling bias** — the sample is not representative of the target population (e.g., a study of hospital patients generalizing to community dwellers).
- **Volunteer bias** — participants who volunteer differ systematically from non-volunteers (healthier, more educated, more motivated).
- **Attrition bias / loss to follow-up** — differential dropout between arms; if sicker patients drop out of the treatment arm, the treatment looks better than it is.
- **Survivor bias** — studying only survivors of a disease or exposure, missing those who died or were lost.
- **Berkson's bias** — hospital-based studies can produce spurious negative associations because hospitalization selects for multiple conditions.
- **Referral bias / Neyman bias** — prevalent cases over-represent long-duration, less-lethal cases, distorting etiology studies.
- **Healthy worker effect** — occupational studies find lower mortality because the employed are healthier than the general population.
- **Prevalence-incidence bias** — cross-sectional studies of prevalent cases miss rapidly fatal cases and over-represent slow ones.

### 8.3 Information bias (measurement bias)

Information bias arises when exposure or outcome is measured differently or inaccurately in compared groups:

- **Recall bias** — cases remember exposures better than controls (classic in case-control studies of rare exposures).
- **Observer bias** — unblinded assessors measure outcomes differently by group.
- **Interviewer bias** — interviewers probe differently based on hypotheses.
- **Instrument bias** — systematic measurement error (e.g., a scale that reads high in one group).
- **Misclassification bias** — exposure or outcome is misclassified; differential misclassification (different in each group) biases the effect estimate, while nondifferential misclassification usually biases toward the null (though not always — nondifferential misclassification of a confounder can bias away from null).
- **Verification bias / work-up bias** — in diagnostic studies, the reference standard is applied differently depending on the index test result, inflating accuracy.
- **Detection bias / ascertainment bias** — one group is monitored more closely, so more outcomes are detected (e.g., screened patients have more "diagnoses" of indolent disease — the overdiagnosis problem).

### 8.4 Publication and reporting bias

These are biases of the *literature*, not the individual study, but they are among the most consequential:

- **Publication bias** — positive results are more likely to be published than null results, distorting the evidence base toward false positives.
- **Outcome reporting bias** — within published studies, outcomes that favor the intervention are reported while unfavorable ones are omitted or buried.
- **Selective analysis reporting** — multiple analyses are conducted but only the "significant" ones are reported.
- **Spin** — conclusions that overstate findings relative to the data.

Reporting guidelines (CONSORT, STROBE, PRISMA, STARD, TRIPOD) and trial registries (ClinicalTrials.gov, WHO ICTRP) are the countermeasures; Part 002 treats them in depth.

### 8.5 Bias vs. confounding: the terminological minefield

The literature uses "bias" loosely. Strictly: **bias** is systematic error from the study's conduct; **confounding** is distortion from a third variable associated with both exposure and outcome; **chance** is random error. Confounding is often listed as a type of bias, but methodologically it is distinct because it can be controlled by design (randomization, restriction, matching) or analysis (adjustment, stratification), whereas many biases cannot be removed after the fact. This treatise reserves "bias" for the former and treats confounding separately in Chapter 9.

### 8.6 Detecting and correcting bias

Bias cannot be measured directly — only its sources can be identified and controlled:

- **Design controls** — randomization, blinding, allocation concealment, standardized protocols, intention-to-treat analysis.
- **Analytic controls** — adjustment, stratification, sensitivity analyses, quantitative bias analysis (e.g., probabilistic bias analysis, E-values).
- **Reporting controls** — pre-registration, registered reports, reporting guidelines, data sharing.
- **Synthesis controls** — risk-of-bias assessment, sensitivity analyses excluding high-bias studies, funnel plots for publication bias.

The mature reader of medical literature asks not "is this study biased?" (almost all are, somewhat) but "is the bias large enough, and in what direction, to change the conclusion?"

---

## 9. CONFOUNDING: THEORY AND CONTROL

### 9.1 What confounding is

**Confounding** occurs when a third variable — the confounder — is associated with both the exposure and the outcome, creating a spurious association (or masking a real one). The classic example: ice cream sales and drowning deaths are both caused by hot weather; ice cream does not cause drowning. In medicine: smoking is associated with coffee drinking and with lung cancer; failing to account for smoking makes coffee look carcinogenic.

A confounder must satisfy three conditions: (1) it is associated with the exposure; (2) it is a risk factor for the outcome; (3) it is not on the causal pathway between exposure and outcome (if it is, it is a mediator, not a confounder — adjusting for it blocks the effect you want to measure).

### 9.2 Confounding vs. bias vs. chance

Confounding is sometimes called "confounding bias" but is analytically distinct: it is a distortion of the *estimand* (the quantity you are trying to estimate) rather than an error in measurement. The target of inference in an observational study is usually the *causal effect* — what would happen if exposure were assigned — and confounding is the gap between the observed association and that causal effect.

### 9.3 Strategies for controlling confounding

**Design strategies:**

- **Randomization** — the gold standard; on average, balances all confounders, known and unknown, at baseline.
- **Restriction** — limiting the study to a homogeneous stratum of a confounder (e.g., studying only never-smokers).
- **Matching** — pairing exposed and unexposed subjects on confounders (propensity score matching is a modern generalization).
- **Stratification** — analyzing within strata of the confounder and combining (e.g., Mantel-Haenszel).

**Analytic strategies:**

- **Multivariable adjustment** — regression models including confounders as covariates.
- **Propensity score methods** — modeling the probability of exposure given covariates, then matching, weighting, or stratifying on it (Chapter 10).
- **Instrumental variables** — using a variable that affects exposure but not outcome except through exposure (Chapter 10).
- **Sensitivity analysis** — quantifying how strong an unmeasured confounder would need to be to explain away the observed association (E-values, Rosenbaum bounds).

### 9.4 Residual and unmeasured confounding

No observational study measures all confounders. **Residual confounding** — distortion from confounders that were unmeasured, mismeasured, or imperfectly controlled — is the irreducible uncertainty of observational research. The key question is not whether residual confounding exists (it always does) but whether it is *plausibly large enough* to explain the observed effect. Methods like E-values (VanderWeele & Ding, 2017) formalize this: "how strong would an unmeasured confounder need to be, on both exposure and outcome, to fully explain this association?"

### 9.5 Confounding by indication

A special and pernicious form: **confounding by indication** (or channeling bias) occurs when the reason for treatment — the indication — is itself a risk factor for the outcome. Patients prescribed a drug are sicker than those not prescribed it, so the drug looks harmful even if beneficial. This is the central problem in pharmacoepidemiology and is why active-comparator designs and new-user designs have become standard.

### 9.6 The causal diagram framework

Modern causal inference uses **directed acyclic graphs (DAGs)** to formalize confounding, mediation, and colliders. A DAG makes explicit which variables must (and must not) be adjusted for: confounders (common causes) must be blocked; mediators (variables on the causal pathway) must not be blocked; colliders (common effects) must not be conditioned on (conditioning on a collider *induces* association — Berkson's bias is a collider bias). Learning to draw the DAG for a research question is now considered a core methodological skill.

### 9.7 Confounding in randomized trials

Randomization does not eliminate confounding — it balances confounders *on average* across arms. In any given trial, chance imbalance can occur, and baseline confounders can still be adjusted for in analysis. More importantly, **post-randomization confounding** — variables affected by treatment that also affect outcome — cannot be controlled by randomization and requires careful causal reasoning (e.g., adjusting for a mediator blocks the effect; adjusting for a collider induces bias).

---

## 10. CAUSAL INFERENCE: FROM HILL TO MODERN METHODS

### 10.1 The problem of causal inference

The fundamental problem of causal inference (Holland, 1986): for any individual, we can observe the outcome *with* treatment or *without* it, but never both. The causal effect is therefore a *counterfactual* — a comparison between two worlds, only one of which is observed. All causal inference methods are strategies for estimating this counterfactual from incomplete data.

### 10.2 Bradford Hill's viewpoints

Sir Austin Bradford Hill's 1965 presidential address to the Section of Occupational Medicine articulated nine "viewpoints" for judging whether an association is causal:

1. **Strength** — stronger associations are more likely causal (though weak causes can be real).
2. **Consistency** — the association is seen across different studies, populations, and methods.
3. **Specificity** — the cause produces a specific effect (rarely satisfied in chronic disease; Hill himself noted this is the weakest viewpoint).
4. **Temporality** — the cause precedes the effect (the only *necessary* criterion).
5. **Biological gradient** — dose-response relationship strengthens causality.
6. **Plausibility** — a biological mechanism makes the association credible.
7. **Coherence** — the association does not conflict with known natural history and biology.
8. **Experiment** — experimental evidence (RCT) confirms the association.
9. **Analogy** — similar agents produce similar effects.

Hill emphasized these are *viewpoints*, not criteria — no single one is necessary or sufficient, and they are best used collectively. Temporality is the only logical requirement; the rest are probabilistic guides. Modern causal inference has formalized much of this into the **potential outcomes framework** and **structural causal models**, but Hill's viewpoints remain the practical vocabulary of causal judgment in medicine.

### 10.3 The potential outcomes framework (Rubin causal model)

The modern formalization: each individual has two potential outcomes — Y(1) if treated, Y(0) if untreated — and the individual causal effect is Y(1) − Y(0). Since only one is observed, the *average treatment effect* (ATE) is estimated by comparing groups. Randomization ensures that, on average, the treated and untreated groups have the same distribution of potential outcomes — the "ignorability" or "exchangeability" assumption. In observational studies, this assumption must be argued, not assumed.

### 10.4 Causal inference in randomized trials

In an RCT, randomization creates exchangeability: the only systematic difference between arms is the treatment. The analysis then estimates the ATE (or the effect in the treated, depending on the estimand). Key methodological choices include:

- **Intention-to-treat (ITT)** — analyze all randomized participants in their assigned arm, preserving randomization's protection. The primary analysis for superiority trials.
- **Per-protocol** — analyze only those who adhered; biased by post-randomization selection but informative for efficacy-under-adherence.
- **As-treated** — analyze by actual treatment received; generally discouraged due to confounding.
- **Estimands** — the ICH E9(R1) framework formalizes what is being estimated: treatment effect in the population, handling of intercurrent events (e.g., rescue medication, discontinuation), and population-level vs. individual-level effects.

### 10.5 Causal inference in observational studies

When randomization is impossible, causal inference requires assumptions:

- **Exchangeability/ignorability** — conditional on measured covariates, treatment is as-if-random. This is the key untestable assumption.
- **Positivity** — every covariate pattern has both treated and untreated individuals.
- **Consistency** — the observed outcome equals the potential outcome under the observed treatment.
- **No interference** — one person's treatment does not affect another's outcome (violated in infectious disease, social networks, cluster effects).

Methods for observational causal inference include:

- **Propensity score methods** — model P(treatment | covariates), then match, weight (IPW), or stratify. Balances measured confounders but cannot address unmeasured ones.
- **Outcome regression / g-computation** — model E[Y | treatment, covariates] and standardize.
- **Doubly robust methods** — combine propensity and outcome models; consistent if either is correct.
- **Instrumental variables (IV)** — a variable Z affects treatment but affects outcome only through treatment. IV estimates the effect in "compliers" (those who would take treatment if encouraged by Z). Mendelian randomization is the medical application (below).
- **Regression discontinuity** — exploits a threshold (e.g., a biomarker cutoff for treatment eligibility) as-if-random near the threshold.
- **Difference-in-differences** — compares changes over time between treated and untreated groups, assuming parallel trends.
- **Target trial emulation** — explicitly mimics a hypothetical RCT using observational data, specifying eligibility, treatment strategies, assignment, follow-up, and analysis as if randomization had occurred (Hernán & Robins). This has become the gold standard for causal inference from observational data.

### 10.6 Mendelian randomization

**Mendelian randomization (MR)** uses genetic variants as instrumental variables to infer causal effects of modifiable exposures on outcomes. Because genetic variants are fixed at conception and (mostly) unrelated to confounders, they mimic randomization. MR has been used to show, for example, that LDL cholesterol causally affects cardiovascular disease (supporting statins), that alcohol consumption causally harms health (contradicting the "J-curve" observational literature), and that BMI causally affects type 2 diabetes.

MR's assumptions — relevance (variant affects exposure), independence (variant unrelated to confounders), exclusion restriction (variant affects outcome only through exposure) — are testable only partially (via sensitivity analyses like MR-Egger, weighted median, MR-PRESSO). MR is powerful for lifetime exposures but cannot capture time-varying effects or non-linear dose-response.

### 10.7 The role of mechanism in causal inference

Modern causal inference is sometimes criticized for being "mechanism-free" — it can establish that X causes Y without explaining how. In medicine, mechanism matters: it predicts effect modification, identifies subgroups, suggests new interventions, and provides biological plausibility. The mature view integrates both: causal inference establishes *whether* an effect exists; mechanism explains *why*, predicts *for whom*, and suggests *what next*. Bradford Hill's "plausibility" and "coherence" viewpoints are the historical expression of this integration.

### 10.8 Causal inference is a skill, not a recipe

No algorithm can decide whether an observational association is causal. The analyst must reason about the causal structure (DAGs), the plausibility of assumptions, the presence of unmeasured confounding, and the coherence of the evidence across methods. This is why causal inference is taught as much through case studies and counterexamples as through formulas — and why "causal inference" is increasingly recognized as a distinct methodological discipline within medicine.

---

## 13. RESEARCH ETHICS AND GOVERNANCE (OVERVIEW)

*(Full treatment in the ethics and regulatory domains; methodological essentials here.)*

### 13.1 The ethical foundation

Medical research is unique in that it uses human beings as the means to knowledge. This generates obligations that do not arise in physics or biology: respect for persons (autonomy), beneficence (maximizing benefits, minimizing harms), justice (fair distribution of research burdens and benefits), and respect for communities. These are codified in the **Nuremberg Code** (1947), the **Declaration of Helsinki** (1964, revised repeatedly), the **Belmont Report** (1979), and national regulations (e.g., the U.S. Common Rule, EU Clinical Trial Regulation).

### 13.2 Informed consent

The cornerstone of research ethics: participants must understand what the study involves, what are the risks and benefits, that participation is voluntary, and that they may withdraw. Consent must be informed (comprehension, not just signature), voluntary (free from coercion), and ongoing (not a one-time event). Special provisions apply to vulnerable populations: children (assent + parental permission), incapacitated adults (legally authorized representatives), prisoners, pregnant women, and economically disadvantaged populations (who may be unduly influenced by payment).

### 13.3 Equipoise and the ethics of randomization

Randomized trials are ethical only under **clinical equipoise** — genuine uncertainty in the expert community about which arm is superior. If the evidence already favors one treatment, randomizing patients to the inferior arm is unethical. This creates a dynamic: as evidence accumulates, equipoise can be lost mid-trial, triggering early stopping (see data monitoring committees). The tension between "research ethics" (generate knowledge) and "clinical ethics" (give best care) is resolved by equipoise: when we don't know, the trial *is* the best care.

### 13.4 Institutional review and oversight

**Institutional Review Boards (IRBs)** / **Research Ethics Committees (RECs)** review protocols for ethical acceptability before research begins. They assess: scientific validity (a study that cannot answer its question is unethical because it exposes participants to risk without benefit), risk-benefit ratio, consent process, vulnerable population protections, and data safety monitoring. **Data Safety Monitoring Boards (DSMBs)** review accumulating data during trials for safety and efficacy, with authority to recommend stopping.

### 13.5 Good Clinical Practice (GCP)

**GCP** is the international quality standard for clinical trials, codified by the International Council for Harmonisation (ICH) in E6(R2). It covers: trial management, data integrity, safety reporting, informed consent, investigator qualifications, monitoring, and documentation. GCP compliance is required for regulatory submissions and is the basis for trusting trial data.

### 13.6 Research integrity

Beyond formal ethics, research integrity addresses: fabrication and falsification of data, plagiarism, authorship disputes, conflicts of interest (especially industry funding), ghostwriting, salami slicing (fragmenting one study into many publications), and p-hacking (selective analysis to achieve significance). These are not victimless academic sins — they directly harm patients by propagating false evidence into clinical practice.

### 13.7 Big data, genomics, and emerging ethical challenges

Modern research raises new ethical questions: genomic data is identifiable and has implications for relatives; biobanks create governance challenges; AI/ML research may embed bias; decentralized trials raise questions about who monitors remote participants; and the use of routinely collected health data for research without explicit consent is contested. Methodology must evolve alongside these challenges.

---

*End of Part 001. Next installment (Part 002) covers statistical inference and quantitative design, trial methodology and reporting standards, evidence hierarchies and critical appraisal, systematic reviews and meta-analysis, GRADE, diagnostic-test research, prognostic research, knowledge translation and implementation, real-world evidence, living reviews, AI in evidence synthesis, and the reproducibility crisis.*
