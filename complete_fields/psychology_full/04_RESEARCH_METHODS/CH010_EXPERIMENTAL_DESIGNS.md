---
domain_id: PSY-04-010
title: Experimental Research Designs
version: 0.1
status: DRAFT
created: 2026-11-29
last_updated: 2026-11-29
author_agent: psych-agent-010
keywords: [experimental-design, independent-variable, dependent-variable, randomization, control-group, factorial-design]
evidence_labels: [ESTABLISHED, CONTESTED, EMERGING]
corpus_id: psychology
corpus_path: complete_fields/psychology_full/04_RESEARCH_METHODS/CH010_EXPERIMENTAL_DESIGNS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Experimental Research Designs

## Abstract

This chapter provides a comprehensive treatment of experimental research designs in psychology: the logic of manipulating variables to establish causal inference, the major design families (between-subjects, within-subjects, factorial, mixed, quasi-experimental), and the procedural controls—random assignment, blinding, control groups—that protect internal validity. It examines how experimental design choices trade off internal validity, external validity, statistical power, and ethical feasibility. The chapter also covers specialized experimental paradigms used in cognitive, social, clinical, and developmental psychology, as well as modern developments such as preregistered experiments, online experimentation, and sequential and adaptive designs. Cross-references are provided to Chapters 9, 11, 12, and 13 for scientific method foundations, non-experimental designs, qualitative methods, and statistical analysis respectively.

## Keywords

experimental design; independent variable; dependent variable; randomization; control group; factorial design

## 1. The Logic of Experimentation

### 1.1 Why experiments establish causation

Experimental designs are uniquely powerful in psychology because they can establish causal relationships through *manipulation and control* [ESTABLISHED]. By randomly assigning participants to conditions that differ only in the independent variable, the experimenter ensures that any systematic difference in the dependent variable is attributable to the manipulation rather than to pre-existing differences between groups. This logic—formalized in the potential outcomes framework (see Chapter 13; PSY-05-013) and rooted in R. A. Fisher's agricultural experiments—underlies the randomized controlled trial (RCT), the gold standard of causal inference.

The causal claim rests on three pillars [ESTABLISHED]: (1) **temporal precedence**—the independent variable is manipulated before the dependent variable is measured; (2) **covariation**—changes in the independent variable are associated with changes in the dependent variable; and (3) **elimination of alternative explanations**—random assignment and control procedures rule out confounds. Experiments are the only design family that can, in principle, satisfy all three simultaneously.

### 1.2 L1 — Foundational Terminology

**Independent variable (IV):** the factor manipulated by the researcher. It can be categorical (e.g., drug vs. placebo) or continuous (e.g., dose level). **Dependent variable (DV):** the outcome measured. It can be behavioral (reaction time), self-report (questionnaire score), physiological (heart rate, EEG amplitude), or observational (coded behavior). **Control group:** a group that does not receive the experimental treatment, providing a baseline against which treatment effects are judged. **Placebo control:** a condition that mimics the treatment procedure without the active ingredient, controlling for expectancy effects. **Random assignment:** assigning participants to conditions by chance so that groups are equivalent in expectation on all variables, measured and unmeasured.

### 1.3 L2 — The Manipulation Check

A manipulation check verifies that the independent variable actually produced the intended psychological state [ESTABLISHED]. For example, a study manipulating "cognitive load" might include a secondary task to verify that the high-load group was indeed more cognitively taxed; a study manipulating mood might include a mood rating to confirm the induction worked. Without manipulation checks, a null result is ambiguous: it could mean the hypothesis is wrong or that the manipulation failed. Manipulation checks are a standard feature of well-designed experiments [ESTABLISHED].

## 2. Between-Subjects, Within-Subjects, and Mixed Designs

### 2.1 Between-subjects designs

In a **between-subjects design**, different participants are assigned to different levels of the independent variable [ESTABLISHED]. Each participant experiences only one condition. Advantages include: no carryover effects (practice, fatigue, sensitization), independence of observations, and suitability for manipulations that cannot be repeated (e.g., a single drug administration). Disadvantages include: larger required sample sizes (each condition needs adequate n), potential confounding by individual differences (mitigated but not eliminated by random assignment), and inability to examine individual differences in response to the manipulation.

### 2.2 Within-subjects designs

In a **within-subjects design**, the same participants experience all levels of the independent variable [ESTABLISHED]. Advantages include: greater statistical power (each participant serves as their own control, removing between-person variance), smaller sample sizes, and the ability to examine individual differences in response patterns. Disadvantages include: **order effects** (performance changes due to practice, fatigue, or habituation), **carryover effects** (experience in one condition affects performance in another), and potential **demand characteristics** (participants guessing the hypothesis and adjusting behavior). Order effects are addressed through **counterbalancing**—systematically varying the order of conditions across participants.

### 2.3 Mixed designs

**Mixed designs** combine between-subjects and within-subjects factors [ESTABLISHED]. For example, a study might compare two therapy types (between-subjects) measured at three time points (within-subjects). Mixed designs are common in clinical trials (treatment group vs. control group, measured repeatedly over time) and developmental studies (age groups compared on tasks with multiple trials). They offer flexibility but require careful attention to which effects are tested at which level of analysis.

### 2.4 L3 — Advanced: Choosing between design types

The choice between between- and within-subjects designs involves trade-offs that are not always obvious [CONTESTED]. Within-subjects designs offer more power but risk carryover; between-subjects designs are cleaner but need larger samples. When the independent variable involves learning or practice (e.g., studying different study strategies), within-subjects designs are problematic because learning in one condition transfers to the next—participants may apply strategies learned in condition A to condition B. When the independent variable involves drug administration or emotional induction, within-subjects designs may be infeasible due to carryover or ethical concerns. Researchers must justify their choice explicitly.

## 3. Factorial and Complex Designs

### 3.1 Factorial designs

A **factorial design** manipulates two or more independent variables simultaneously [ESTABLISHED]. With two variables (A and B), each with two levels, a 2×2 factorial has four conditions: A1B1, A1B2, A2B1, A2B2. Factorial designs allow examination of **main effects** (the effect of each variable averaged across levels of the other) and **interactions** (the effect of one variable depending on the level of the other).

Interactions are often the most interesting findings. For example, research on stress and performance shows that moderate stress can enhance performance on simple tasks but impair performance on complex tasks—the interaction between stress level and task complexity [ESTABLISHED]. Factorial designs are essential for testing moderator hypotheses: does the effect of X depend on level of Y?

### 3.2 L2 — Within- and between-subjects factorial designs

Factorial designs can be entirely between-subjects (each participant in one cell), entirely within-subjects (each participant in all cells), or mixed. A 2×2 mixed design might have treatment (between) × time (within). The choice affects analysis: between-subjects factors are tested against between-subjects error, while within-subjects factors are tested against within-subjects error.

### 3.3 L4 — Specialist: Advanced experimental designs

**Latin square designs** control for order effects when counterbalancing is impractical, using a balanced incomplete block structure. **Split-plot designs** combine between- and within-subjects factors in agricultural-inspired layouts. **Response surface methodology** maps continuous relationships between multiple variables. **Micro-randomized trials** (used in mobile health research) randomize intervention components at the individual decision-point level. These designs extend the logic of experimentation to complex, dynamic contexts.

## 4. Quasi-Experimental and Non-Randomized Designs

### 4.1 The problem of non-randomization

Not all causal questions can be addressed with randomized experiments [ESTABLISHED]. Ethical constraints prevent random assignment to harmful conditions (e.g., smoking, trauma). Practical constraints prevent randomization of naturally occurring variables (e.g., personality traits, genetic variants, neighborhood conditions). Political or logistical constraints may prevent randomization even when it would be ethical.

### 4.2 Quasi-experimental designs

**Quasi-experimental designs** examine causal relationships when random assignment is impossible [ESTABLISHED]. Major types include:

- **Nonequivalent control group design:** groups that differ systematically are compared (e.g., treated vs. untreated patients who differ in severity). Internal validity is threatened by selection bias.
- **Regression discontinuity design (RDD):** participants just above and just below a cutoff (e.g., a test score threshold for program eligibility) are compared. The assumption is that individuals near the cutoff are essentially equivalent, making the cutoff a quasi-random assignment. RDDs have high internal validity when the cutoff is sharp and manipulation is not possible.
- **Interrupted time series:** measurements before and after an intervention at the group level, examining whether the intervention changed the trend. Used in policy evaluation.
- **Difference-in-differences:** comparing changes over time between a treatment and control group, assuming parallel trends would have occurred absent treatment.
- **Propensity score matching:** statistically matching treated and untreated participants on observed covariates to approximate random assignment. Addresses selection on observables but not unobservables.

### 4.3 L3 — Advanced: Internal validity threats in quasi-experiments

Quasi-experiments face threats that true experiments avoid [ESTABLISHED]: **selection bias** (groups differ before treatment), **history effects** (events coinciding with treatment), **maturation** (natural changes over time), **regression to the mean** (extreme scorers improve regardless of treatment), and **instrumentation** (measurement changes over time). Each quasi-experimental design has specific assumptions that must be justified; sensitivity analyses examine how robust conclusions are to violations.

## 5. Control Procedures and Internal Validity

### 5.1 Random assignment

Random assignment is the cornerstone of experimental control [ESTABLISHED]. It ensures that groups are equivalent in expectation on all variables—measured and unmeasured—eliminating selection bias as an explanation for group differences. Randomization does not guarantee equivalence in any particular sample (that would be an ecological fallacy); it guarantees that any pre-existing differences are randomly distributed across conditions, so they contribute only to error variance, not systematic bias.

### 5.2 Blinding

**Blinding** (or masking) prevents knowledge of condition assignment from influencing behavior or measurement [ESTABLISHED]. **Single-blind** designs keep participants unaware of their condition; **double-blind** designs keep both participants and experimenters unaware; **triple-blind** designs additionally keep data analysts unaware. Blinding is essential in clinical trials (placebo-controlled, double-blind) and in studies where experimenter expectancies could influence outcomes (e.g., subtle cues in instruction delivery, coding of behavior).

### 5.3 Control groups and comparison conditions

The choice of control condition is a scientific judgment with major consequences [CONTESTED]. A **no-treatment control** establishes whether the treatment works at all but cannot separate specific from nonspecific effects. An **attention control** (equal contact time without active ingredients) controls for placebo and expectancy effects. An **active control** (a different treatment) tests whether the treatment is superior to alternatives. **Waitlist control** is common in clinical trials but introduces ethical questions about withholding treatment. The appropriate control depends on the research question: "Does X work?" requires a different comparison than "Is X better than Y?"

### 5.4 L2 — Placebo and nocebo effects

Placebo effects—improvements due to expectation rather than active treatment—are robust phenomena in psychology and medicine [ESTABLISHED]. Nocebo effects—worsening due to negative expectations—are equally real. Experimental design must account for these effects: without placebo controls, apparent treatment effects may reflect expectancy rather than the active ingredient. Open-label placebos (where patients know they are receiving placebo) show that placebo effects persist even without deception [EMERGING], challenging traditional accounts.

## 6. Experimental Paradigms in Psychological Science

### 6.1 Cognitive psychology paradigms

Cognitive psychology relies on tightly controlled laboratory paradigms [ESTABLISHED]: **reaction time tasks** (measuring processing speed and mental operations), **Stroop tasks** (measuring interference between automatic and controlled processes), **n-back tasks** (measuring working memory), **visual search tasks** (measuring attentional selection), and **serial recall tasks** (measuring memory and learning). These paradigms isolate specific cognitive processes through careful stimulus control and timing precision.

### 6.2 Social psychology paradigms

Social psychology frequently uses deception to create realistic social situations [ESTABLISHED]. Classic paradigms include the **Asch conformity paradigm** (judging line lengths under social pressure), the **Milgram obedience paradigm** (administering supposed electric shocks to a learner), the **Stanford prison experiment** (role-playing guards and prisoners—now viewed critically; see Chapter 3; PSY-02-003), and the **bystander intervention paradigm** (helping behavior in emergencies). Deception raises ethical issues requiring careful debriefing and institutional review.

### 6.3 Clinical and developmental paradigms

Clinical psychology uses **randomized controlled trials (RCTs)** to evaluate treatments, often with waitlist or treatment-as-usual controls [ESTABLISHED]. Developmental psychology uses **longitudinal designs** with experimental manipulations at specific ages, **microgenetic designs** (intensive observation during periods of rapid change), and **cross-sectional experimental designs** comparing age groups. These paradigms balance experimental control with developmental realism.

## 7. Modern Developments in Experimental Design

### 7.1 Online experimentation

The rise of online platforms (Amazon Mechanical Turk, Prolific, custom recruitment) has transformed experimental psychology [EMERGING]. Online experiments enable larger samples, greater diversity, and faster data collection. However, they introduce new challenges: attention and engagement are harder to monitor, technical problems can affect data quality, and the laboratory-to-online generalization gap requires validation studies. Many journals now require reporting of online data quality checks.

### 7.2 Preregistered and registered experiments

Preregistration—depositing hypotheses, design, and analysis plans before data collection—has become increasingly standard [EMERGING]. Registered Reports, in which journals commit to publishing results regardless of outcome, eliminate publication bias for the studies that use them. See Chapter 9 (The Scientific Method in Psychology; PSY-04-009) for the broader context.

### 7.3 Adaptive and sequential designs

**Sequential designs** allow data collection to stop early when sufficient evidence is obtained, improving efficiency [EMERGING]. **Adaptive designs** modify the experiment based on interim data—e.g., dropping ineffective conditions, adjusting sample sizes, or reallocating participants to promising conditions. These designs require careful statistical planning to maintain validity but can reduce costs and participant burden.

### 7.4 L5 — Research: The replication crisis and experimental design

The replication crisis has prompted reevaluation of experimental design practices [EMERGING]. Many failed replications involved underpowered original studies, flexible analysis plans, or undisclosed researcher degrees of freedom. Recommendations include: a priori power analysis, preregistration, reporting all conditions and measures, using larger samples, and conducting multiverse analyses (reporting results across reasonable analytical choices). The crisis has also highlighted that some effects are genuinely fragile—small, context-dependent, or moderated by unidentified factors.



## Applied Research and Critical Extensions

The evidence for experimental research designs is strongest when evaluated through mechanism. High-quality studies specify the research question before data collection, use mediation, moderation, and process measures, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, mechanistic evidence is often weaker than the headline finding suggests because boundary conditions can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

A case-based illustration of experimental research designs begins with implementation science. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe fidelity, while records and observers emphasize adaptation. Sound reasoning requires separating what is known from what is inferred, checking supervision and sustainability, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

A case-based illustration of experimental research designs begins with case formulation. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe assessment questions, while records and observers emphasize collateral information. Sound reasoning requires separating what is known from what is inferred, checking standardized measures and clinical judgment, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

In technology and digital life, experimental research designs becomes consequential when research is translated into digital assessment, intervention, and user experience. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to technology application, local constraints, data quality, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through privacy, and revise course when outcomes diverge from expectations [EMERGING].

Future progress on experimental research designs depends on theory. Researchers should prioritize theory that integrates levels without losing explanatory clarity while remaining alert to multilevel models, because technical sophistication cannot compensate for weak questions or poor measurement [ESTABLISHED]. A mature research program will specify mechanism, examine boundary conditions, and communicate uncertainty in ways that support responsible decision-making [EMERGING]. The goal is not merely more data, but better integration of evidence, theory, ethics, and real-world need [CONTESTED].

The evidence for experimental research designs is strongest when evaluated through causal designs. High-quality studies specify the research question before data collection, use randomized and quasi-experimental designs, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, random assignment is often weaker than the headline finding suggests because control conditions can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

A case-based illustration of experimental research designs begins with intervention planning. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe treatment planning, while records and observers emphasize implementation. Sound reasoning requires separating what is known from what is inferred, checking adherence and outcome evaluation, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

In public health and policy, experimental research designs becomes consequential when research is translated into prevention, population intervention, and policy design. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to policy application, local constraints, implementation fidelity, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through equity, and revise course when outcomes diverge from expectations [EMERGING].

A first distinction is between the phenomenon itself and the measures used to study it. Experimental Research Designs can be observed through behavior, self-report, physiology, records, or experimental manipulation, but each indicator captures only part of the construct [ESTABLISHED]. For that reason, experimental research designs should be defined by its theoretical role in psychological research and scientific methods, not merely by the most convenient measure. When researchers move from observation to inference, they must specify the level of analysis, the time scale, and the contexts in which the claim is expected to hold [CONTESTED].

In clinical and counseling, experimental research designs becomes consequential when research is translated into assessment, case conceptualization, and intervention planning. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to clinical decision-making, local constraints, therapeutic alliance, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through risk management, and revise course when outcomes diverge from expectations [EMERGING].

Future progress on experimental research designs depends on intervention. Researchers should prioritize testing interventions for durability, equity, and implementation while remaining alert to adaptive interventions, because technical sophistication cannot compensate for weak questions or poor measurement [ESTABLISHED]. A mature research program will specify personalization, examine fidelity, and communicate uncertainty in ways that support responsible decision-making [EMERGING]. The goal is not merely more data, but better integration of evidence, theory, ethics, and real-world need [CONTESTED].

A case-based illustration of experimental research designs begins with evaluation. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe outcome measures, while records and observers emphasize effect size. Sound reasoning requires separating what is known from what is inferred, checking qualitative feedback and quality improvement, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

Experimental Research Designs is enriched by connection to social context. From that vantage point, experimental research designs illustrates social roles, institutions, and relationships shape psychological phenomena, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

From a clinical perspective, experimental research designs can be understood through symptom patterns, risk, and intervention targets. This account emphasizes clinical mechanisms and generates predictions about when the phenomenon should appear, intensify, or decline [ESTABLISHED]. The strength of the clinical approach is that it supplies mechanisms that can be tested with psychopathology and resilience; its weakness is that mechanisms at one level rarely explain the whole pattern without attention to context [CONTESTED].

A case-based illustration of experimental research designs begins with case formulation. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe assessment questions, while records and observers emphasize collateral information. Sound reasoning requires separating what is known from what is inferred, checking standardized measures and clinical judgment, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

Experimental Research Designs is enriched by connection to clinical application. From that vantage point, experimental research designs illustrates basic findings become useful only when translated safely, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

In workplace and organizations, experimental research designs becomes consequential when research is translated into selection, development, leadership, and team effectiveness. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to organizational application, local constraints, performance management, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through employee wellbeing, and revise course when outcomes diverge from expectations [EMERGING].

From a cultural perspective, experimental research designs can be understood through shared meanings, institutions, and local practices. This account emphasizes cultural mechanisms and generates predictions about when the phenomenon should appear, intensify, or decline [ESTABLISHED]. The strength of the cultural approach is that it supplies mechanisms that can be tested with meaning systems; its weakness is that mechanisms at one level rarely explain the whole pattern without attention to context [CONTESTED].

At L1, learners should be able to define experimental research designs, give a concrete example, identify at least one competing explanation, and recognize what evidence would falsify the claim [ESTABLISHED]. The concept matters because it links basic psychological processes to assessment, intervention, policy, or technology. A useful definition is not the shortest possible definition; it is one that guides prediction, measurement, and ethical action without pretending that human complexity can be reduced to one variable [CONTESTED].

In clinical and counseling, experimental research designs becomes consequential when research is translated into assessment, case conceptualization, and intervention planning. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to clinical decision-making, local constraints, therapeutic alliance, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through risk management, and revise course when outcomes diverge from expectations [EMERGING].

Future progress on experimental research designs depends on intervention. Researchers should prioritize testing interventions for durability, equity, and implementation while remaining alert to adaptive interventions, because technical sophistication cannot compensate for weak questions or poor measurement [ESTABLISHED]. A mature research program will specify personalization, examine fidelity, and communicate uncertainty in ways that support responsible decision-making [EMERGING]. The goal is not merely more data, but better integration of evidence, theory, ethics, and real-world need [CONTESTED].

A critical evaluation of experimental research designs must address oversimplification. The most common mistake is complex phenomena are often reduced to single causes or labels, which can make a tentative finding appear stronger than it is [CONTESTED]. Better reasoning attends to multicausality, tests whether context changes the conclusion, and recognizes that heterogeneity may be operating alongside the favored explanation [ESTABLISHED]. Where evidence is preliminary, the chapter should say so plainly rather than converting uncertainty into confident advice [EMERGING].

A case-based illustration of experimental research designs begins with intervention planning. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe treatment planning, while records and observers emphasize implementation. Sound reasoning requires separating what is known from what is inferred, checking adherence and outcome evaluation, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

From a computational perspective, experimental research designs can be understood through formal models, algorithms, and simulations. This account emphasizes computational mechanisms and generates predictions about when the phenomenon should appear, intensify, or decline [ESTABLISHED]. The strength of the computational approach is that it supplies mechanisms that can be tested with model parameters; its weakness is that mechanisms at one level rarely explain the whole pattern without attention to context [CONTESTED].

A critical evaluation of experimental research designs must address cultural bias. The most common mistake is findings from dominant samples may not generalize, which can make a tentative finding appear stronger than it is [CONTESTED]. Better reasoning attends to WEIRD samples, tests whether etic assumptions changes the conclusion, and recognizes that local meanings may be operating alongside the favored explanation [ESTABLISHED]. Where evidence is preliminary, the chapter should say so plainly rather than converting uncertainty into confident advice [EMERGING].

## 8. Conclusion

Experimental research designs are the primary tool for establishing causal relationships in psychology. Their power derives from manipulation and control—random assignment, blinding, and appropriate comparison conditions—but their application requires careful judgment about design choices, control conditions, and the trade-offs between internal validity, external validity, and statistical power. The field's methodological reforms—preregistration, larger samples, transparent reporting—strengthen the inference that experiments provide. When randomization is impossible, quasi-experimental designs offer partial solutions with explicit assumptions. The experimental method remains psychology's most powerful tool for answering causal questions, provided it is applied with the rigor that the complexity of human behavior demands.
