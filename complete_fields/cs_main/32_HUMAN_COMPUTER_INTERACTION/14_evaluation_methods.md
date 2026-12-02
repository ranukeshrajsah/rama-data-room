---
id: hci-14
title: "HCI Evaluation Methods and Metrics"
domain: human_computer_interaction
subdomain: evaluation
abstract: "HCI evaluation assesses whether systems are usable, useful, and satisfying — guiding design decisions and measuring success. This treatise covers evaluation paradigms (formative vs. summative, quantitative vs. qualitative), methods (usability testing, experiments, surveys, analytics, heuristic evaluation), metrics (task performance, satisfaction, engagement), statistical analysis, and best practices for rigorous HCI evaluation."
keywords: [HCI evaluation, usability testing, user studies, metrics, formative evaluation, summative evaluation, quantitative methods, qualitative methods, experimental design]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Hartson & Rusanov Evaluating Usability, Nielsen Usability Engineering, Lazar et al. Research Methods in HCI, ACM CHI evaluation guidelines]
evidence_class: widely_accepted_practice
related: [hci-01, hci-04, hci-03]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/32_HUMAN_COMPUTER_INTERACTION/14_evaluation_methods.md
document_type: document
last_reviewed: 2026-11-25
---

# HCI Evaluation Methods and Metrics

## 1. Why Evaluate?

Evaluation answers: does the system work for users? Is it usable, useful, satisfying? Evaluation guides design decisions — formative (during development, improve design) vs. summative (after development, assess overall quality). Without evaluation, design is guesswork; with evaluation, design is evidence-based.

## 2. Evaluation Paradigms

### 2.1 Formative vs. summative

- **Formative**: during development — identify problems, guide iteration. Low-fidelity prototypes, usability testing, heuristic evaluation.
- **Summative**: after development — assess overall quality, compare alternatives. Controlled experiments, metrics, benchmarks.

### 2.2 Quantitative vs. qualitative

- **Quantitative**: numerical measures — task time, error rate, SUS score, completion rate.
- **Qualitative**: insights, observations — think-aloud, interviews, thematic analysis.
- **Mixed methods**: combine both — numbers for magnitude, qualitative for understanding.

## 3. Evaluation Methods

### 3.1 Usability testing

Observe users performing tasks:

- **Process**: recruit participants → design tasks → observe + record → analyze.
- **Think-aloud protocol**: users verbalize thoughts — reveals mental processes.
- **Metrics**: task completion, time, errors, satisfaction (SUS).
- **Sample size**: 5 users find ~85% of problems; 8-12 for statistical confidence.
- **Remote testing**: tools (UserTesting, Maze, Lookback) — unmoderated or moderated.

### 3.2 Controlled experiments

Compare conditions systematically:

- **Independent variable**: manipulated factor (interface design, feature).
- **Dependent variable**: measured outcome (time, accuracy, preference).
- **Controls**: randomization, counterbalancing, blinding.
- **Statistics**: hypothesis testing, effect sizes, confidence intervals.
- **Use case**: compare design variants, test hypotheses.

### 3.3 Surveys and questionnaires

Collect self-reported data:

- **Standardized**: SUS, UMUX, NASA-TLX, QUIS, CSUQ.
- **Custom**: task-specific questions.
- **Large-scale**: thousands of respondents — quantitative insights.
- **Limitations**: self-report bias, social desirability, memory.

### 3.4 Heuristic evaluation

Expert review against usability principles:

- **Nielsen's heuristics**: 10 usability principles — visibility, match, control, consistency, error prevention, recognition, flexibility, aesthetics, error recovery, help.
- **Process**: evaluators independently review → compile findings → categorize severity.
- **Advantages**: fast, cheap, no users. **Limitations**: expert bias, misses user-specific issues.

### 3.5 Cognitive walkthrough

Step through task as novice:

- **Process**: define task → walkthrough each step → identify problems.
- **Focus**: learnability — can user figure out what to do?
- **Use case**: new users, complex tasks.

### 3.6 Analytics and log analysis

Analyze usage data:

- **Metrics**: page views, click paths, conversion funnels, session duration.
- **Heatmaps**: visual click/scroll patterns.
- **A/B testing**: compare variants — statistical significance.
- **Use case**: large-scale, real-world behavior — complements lab studies.

### 3.7 Field studies and deployments

Observe real-world use over time:

- **Diary studies**: users log experiences — longitudinal insights.
- **Contextual inquiry**: observe users in natural settings.
- **Long-term deployment**: study adoption, sustained use.

## 4. Metrics

### 4.1 Task performance metrics

- **Completion rate**: % users completing task.
- **Task time**: average/median completion time.
- **Error rate**: errors per task/user — frequency, severity.
- **Efficiency**: time vs. expert baseline.
- **Learnability**: time to proficiency — learning curve.

### 4.2 Satisfaction metrics

- **SUS**: System Usability Scale — 0-100 score.
- **UMUX**: 2-item usability measure.
- **NPS**: Net Promoter Score — likelihood to recommend.
- **CSUQ**: Computer System Usability Questionnaire — satisfaction, learnability.
- **Qualitative**: interviews, open-ended feedback.

### 4.3 Engagement metrics

- **Session duration**: time spent.
- **Feature usage**: which features used.
- **Return rate**: repeat usage.
- **Task success**: goal completion.

### 4.4 Accessibility metrics

- **WCAG compliance**: automated + manual testing.
- **Task completion with assistive tech**: screen reader users.
- **Time with assistive tech**: compare to baseline.

## 5. Experimental Design

### 5.1 Within-subjects vs. between-subjects

- **Within-subjects**: same users test all conditions — less variance, but learning/carryover effects.
- **Between-subjects**: different users per condition — no carryover, but more participants needed.

### 5.2 Randomization and counterbalancing

- **Random assignment**: reduce bias, ensure comparable groups.
- **Counterbalancing**: control order effects — Latin square for multiple conditions.

### 5.3 Statistical analysis

- **Descriptive**: means, medians, distributions.
- **Inferential**: t-tests, ANOVA, chi-square — hypothesis testing.
- **Effect size**: Cohen's d, eta-squared — practical significance.
- **Confidence intervals**: uncertainty estimation.
- **Non-parametric**: for non-normal data — Mann-Whitney, Kruskal-Wallis.

### 5.4 Sample size

- **Usability testing**: 5-12 users find most problems.
- **Quantitative studies**: power analysis — effect size, alpha, power determine N.
- **Rule of thumb**: 20-30 per group for detecting medium effects.

## 6. Remote and Unmoderated Testing

- **Tools**: UserTesting, Maze, Lookback, Userlytics.
- **Advantages**: scale, diversity, lower cost, faster recruitment.
- **Disadvantages**: less control, technical issues, no observation of non-verbal cues.
- **Best practices**: clear tasks, screen recording, follow-up questions.

## 7. Evaluation Challenges

- **Ecological validity**: lab studies ≠ real-world use — field studies needed.
- **Hawthorne effect**: users behave differently when observed.
- **Novelty effect**: initial enthusiasm doesn't predict long-term use — longitudinal studies.
- **Subjective measures**: satisfaction self-reports — bias, inconsistency.
- **Generalizability**: findings from specific users/tasks may not generalize.
- **AI evaluation**: evaluating AI systems — transparency, trust, long-term effects.

## 8. Best Practices

- **Define goals**: clear research questions, hypotheses, success criteria.
- **Match method to question**: usability testing for problems, experiments for comparisons, analytics for scale.
- **Triangulate**: combine methods — qualitative + quantitative, lab + field.
- **Iterate**: evaluate early and often — formative during development.
- **Report rigorously**: methods, participants, results, limitations — reproducibility.
- **Involve users**: participatory evaluation — users as co-researchers.
- **Consider ethics**: informed consent, privacy, debriefing — responsible research.

## 9. Emerging Evaluation Topics

- **AI/ML systems**: evaluating AI transparency, trust, fairness, long-term effects.
- **AR/VR**: evaluating immersive experiences — presence, comfort, usability in 3D.
- **Voice/conversational**: evaluating dialogue quality, task success, user satisfaction.
- **Longitudinal**: evaluating sustained use, learning, behavior change over time.
- **Cross-cultural**: evaluating across cultures — localization, cultural differences.

## 10. Summary

HCI evaluation assesses usability, usefulness, and satisfaction: paradigms (formative vs. summative, quantitative vs. qualitative); methods (usability testing, controlled experiments, surveys, heuristic evaluation, cognitive walkthrough, analytics, field studies); metrics (task performance, satisfaction, engagement, accessibility); experimental design (within/between subjects, randomization, statistics); remote testing tools. Challenges include ecological validity, novelty effects, subjective measures, generalizability. Best practices: define goals, match method to question, triangulate methods, iterate, report rigorously, involve users, consider ethics. Rigorous evaluation is essential for evidence-based design — measuring what matters, not just what's easy to measure.

## 11. Standardized Instruments in Detail

### 11.1 System Usability Scale (SUS)

The SUS is a 10-item Likert questionnaire (5-point agreement) developed by Brooke in 1986. Items alternate positive and negative polarity to reduce acquiescence bias. Scoring: sum the odd-numbered item scores minus 5 each, and for even items subtract the score from 5; sum all ten and multiply by 2.5 → 0–100 scale. A score of 68 is approximately the population mean; 80+ is "good," 90+ "excellent." Interpret bands cautiously — the scale is ordinal in origin and the percentile interpretation depends on the reference population.

SUS strengths: validated across thousands of studies, brief (~2 minutes), robust to small samples. Weaknesses: measures perceived usability, not performance; scores are sensitive to recruitment population; individual-item wording can confuse non-native speakers.

### 11.2 NASA-TLX (Task Load Index)

A multidimensional workload measure with six subscales: mental demand, physical demand, temporal demand, performance, effort, frustration. Users rate each 0–100, then perform pairwise comparisons to weight the subscales. Raw TLX (unweighted) is often used in practice. TLX captures *cost* of interaction — a system can be usable yet demanding; combining SUS (quality) with TLX (cost) gives a fuller picture.

### 11.3 Other instruments

- **UMUX-LITE**: 2 items ("capable of accomplishing my goals," "easy to use"), 7-point scale; correlates strongly with SUS but is faster.
- **CSUQ**: 19 items across system usefulness, information quality, interface quality — useful for summative comparisons.
- **UEQ (User Experience Questionnaire)**: 26 items on pragmatic and hedonic quality — captures experience beyond usability.
- **AttrakDiff**: 28 items on pragmatic quality, hedonic quality (stimulation, identification), and attractiveness — used heavily in HCI research.
- **SEQ (Single Ease Question)**: one post-task item on perceived difficulty — cheap per-task measure for within-session diagnostics.

## 12. Experimental Design: Formal Structure

### 12.1 Hypothesis specification

A rigorous experiment begins with falsifiable hypotheses. For comparing two interfaces A and B on task time:

- $H_0$: $\mu_A = \mu_B$ (no difference in mean task time)
- $H_1$: $\mu_A \neq \mu_B$ (or directional)

The **independent variable** is the manipulated factor (interface design); **dependent variables** are measured outcomes (time, errors, SUS). **Confounds** are uncontrolled variables that correlate with both — e.g., if design A is always tested first, order effects confound the result.

### 12.2 Within vs. between subjects, formally

In a within-subjects design with $n$ participants and $k$ conditions, each participant contributes $k$ observations — statistical power comes from $n \times k$ measurements, but observations within a participant are correlated (violating independence assumptions of naive t-tests). Analysis requires repeated-measures ANOVA or mixed-effects models accounting for participant random effects.

In a between-subjects design, each participant contributes one observation; independence holds, but you need larger $n$ to detect the same effect. The standard rule: within-subjects is more efficient *if* carryover effects can be controlled (counterbalancing) and the task is repeatable.

### 12.3 Counterbalancing designs

For $k$ conditions, a **Latin square** ensures each condition appears in each position exactly once across $k$ participant groups. For $k=3$ (A, B, C), the square:

| Group | Position 1 | Position 2 | Position 3 |
|-------|-----------|-----------|-----------|
| 1     | A         | B         | C         |
| 2     | B         | C         | A         |
| 3     | C         | A         | B         |

This controls first-order position effects. For complex designs, counterbalance using software (e.g., `psychoPy`, `jsPsych` randomization or the `latin.square` function in R's `psycho` package).

### 12.4 Statistical analysis pipeline

1. **Data screening**: check for outliers (>3 SD from mean or extreme values), missing data patterns, and violations of normality (Shapiro-Wilk test).
2. **Descriptive statistics**: mean, median, SD, IQR, distribution shape — always report alongside inferential tests.
3. **Inferential tests**: choose based on design —
   - Two independent groups: independent-samples t-test (or Mann-Whitney U for non-normal).
   - Paired observations: paired t-test (or Wilcoxon signed-rank).
   - Multiple groups: one-way ANOVA (or Kruskal-Wallis).
   - Repeated measures: repeated-measures ANOVA or linear mixed-effects model.
4. **Effect sizes**: Cohen's $d$ for t-tests ($d = (\bar{x}_1 - \bar{x}_2)/s_{pooled}$), $\eta^2$ for ANOVA — report alongside p-values because statistical significance ≠ practical significance.
5. **Confidence intervals**: 95% CI for the effect estimate; if it excludes the null value, the effect is significant at α=0.05.
6. **Multiple comparisons**: if testing multiple dependent variables, apply Bonferroni or Holm correction to control family-wise error rate.

### 12.5 Sample size and power

Power analysis determines required $n$ before data collection:

$$n = \frac{2(z_{1-\alpha/2} + z_{1-\beta})^2 \sigma^2}{\delta^2}$$

for a two-group comparison, where $\delta$ is the expected effect size, $\sigma$ the SD, $\alpha$ the significance level (typically 0.05), and $1-\beta$ the desired power (typically 0.80). For usability testing with qualitative goals, 5 users per iteration is the standard heuristic; for quantitative comparisons, 20–30 per group detects medium effects ($d \approx 0.5$).

## 13. Usability Testing: Methodological Detail

### 13.1 Recruitment and sampling

- **Target population**: match participants to intended users — recruiting only students for a medical device study produces unrepresentative findings.
- **Sample size heuristics**: Nielsen's "5 users find 85% of problems" applies to *problem discovery* in formative studies; it does not support statistical inference.
- **Diversity**: include range of ages, technical expertise, and accessibility needs — a homogeneous sample hides problems that affect edge cases.

### 13.2 Task design

Tasks must be:

- **Goal-oriented, not step-oriented**: "Find and book a flight to Paris for next Friday" not "Click the search button."
- **Realistic**: based on actual user goals, not artificial exercises.
- **Unambiguous**: avoid tasks where reasonable users might interpret differently.
- **Sequenced**: simple warm-up → core tasks → edge cases.

Provide a task card or script; do not demonstrate the interface first unless testing learnability specifically.

### 13.3 Moderation and observation

- **Think-aloud**: ask participants to verbalize thoughts — reveals mental models and confusion points. Caveat: thinking aloud can alter behavior (reactivity).
- **Retrospective probing**: after each task, ask "What were you thinking when you clicked X?" — less reactive but relies on memory.
- **Screen + face recording**: capture both interaction and emotional reactions (frustration, confusion).
- **Metrics to record**: task completion (yes/no/partial), time on task, errors (count + severity), assistance requested, satisfaction rating.

### 13.4 Analysis

- **Quantitative**: compute completion rate, mean/median time, error rate per task; compare across tasks or conditions.
- **Qualitative**: thematic analysis of think-aloud transcripts and post-task interviews — code for themes (confusion, delight, workaround, abandonment).
- **Severity rating**: classify each problem by frequency (how many users hit it), impact (how much it blocks the task), and persistence (does it recur). Nielsen's severity scale: 0 (not a problem) to 4 (usability catastrophe).

## 14. Heuristic Evaluation: Methodological Detail

Nielsen's 10 heuristics provide a checklist, but effective heuristic evaluation requires:

- **Multiple evaluators**: 3–5 evaluators find ~75% of problems; single evaluators find ~35%.
- **Independent evaluation**: evaluators work separately before comparing findings to avoid groupthink.
- **Severity rating**: each problem rated 0–4; prioritize fixes by severity × frequency.
- **Task-based walkthrough**: evaluators perform realistic tasks while noting heuristic violations — finds problems that pure checklist review misses.

Common heuristic violations in modern interfaces:

- **Visibility of system status**: no loading indicator, unclear save status, ambiguous progress.
- **Match between system and real world**: jargon, technical error messages, unnatural ordering.
- **User control and freedom**: no undo, no cancel, dead-end navigation.
- **Consistency and standards**: different buttons for same action, inconsistent terminology.
- **Error prevention**: no confirmation for destructive actions, ambiguous form fields.
- **Recognition rather than recall**: hidden commands, required memorization of codes.
- **Flexibility and efficiency**: no shortcuts for experts, no customization.
- **Aesthetic and minimalist design**: cluttered interface, competing visual elements.
- **Help users recognize, diagnose, and recover from errors**: cryptic error messages, no suggested fixes.
- **Help and documentation**: no help, outdated docs, hard to find.

## 15. Analytics and A/B Testing: Methodological Detail

### 15.1 Log analysis

- **Event tracking**: define events precisely (what counts as a "click," "view," "conversion").
- **Funnels**: track drop-off at each step of a multi-step process (e.g., checkout flow).
- **Cohort analysis**: compare behavior of users acquired in different periods or via different channels.
- **Sessionization**: define what constitutes a "session" (30-min timeout is common).

### 15.2 A/B testing

- **Hypothesis**: specific, measurable prediction ("Variant B will increase checkout completion by 5%").
- **Randomization**: assign users randomly to variants — check for sample ratio mismatch (SRM) to detect assignment bugs.
- **Sample size**: power analysis for the expected effect size; run until statistical significance *and* practical significance (effect size exceeds minimum detectable effect).
- **Duration**: run for at least one full business cycle (week) to capture weekly patterns; avoid peeking at results and stopping early (inflates false positives).
- **Multiple testing**: if testing multiple metrics, apply correction; pre-register primary metric.
- **Novelty and primacy effects**: new features attract attention initially — run long enough for effects to stabilize.

### 15.3 Interpreting A/B results

- **Statistical significance**: p < 0.05 means the observed difference is unlikely under the null hypothesis — but does not mean the effect is large or important.
- **Practical significance**: effect size matters more than p-value; a 0.1% improvement with p < 0.001 may not justify implementation cost.
- **Confidence intervals**: report 95% CI for the effect estimate; if it includes zero, the effect is not statistically significant.
- **Segment analysis**: check if the effect is consistent across user segments (new vs. returning, mobile vs. desktop) — overall significance may mask heterogeneous effects.

## 16. Emerging Evaluation Challenges

### 16.1 Evaluating AI systems

- **Transparency evaluation**: can users understand what the AI is doing? Measure comprehension, not just satisfaction.
- **Trust calibration**: measure appropriate reliance — do users accept correct outputs and reject incorrect ones at rates matching system reliability?
- **Long-term effects**: does AI assistance degrade user skill over time? Longitudinal studies needed.
- **Fairness evaluation**: measure disparate impact across demographic groups; fairness metrics (demographic parity, equalized odds) require careful interpretation.

### 16.2 Evaluating immersive systems (AR/VR)

- **Presence**: sense of "being there" — measure via presence questionnaires (IPQ, PQ) and behavioral indicators.
- **Comfort**: cybersickness, fatigue, eye strain — measure via SSQ (Simulator Sickness Questionnaire) and physiological signals.
- **Interaction in 3D**: spatial targeting, menu navigation, gesture recognition accuracy.
- **Ecological validity**: lab VR ≠ real-world AR; field studies needed.

### 16.3 Evaluating voice and conversational systems

- **Task success**: did the user accomplish their goal? Measure completion rate and turns-to-completion.
- **Dialogue quality**: coherence, relevance, appropriateness — measure via user ratings and expert evaluation.
- **Error recovery**: how gracefully does the system handle misunderstandings? Measure recovery rate and user frustration.
- **User satisfaction**: post-interaction ratings, willingness to use again.

## 17. Best Practices for Rigorous Evaluation

1. **Define research questions first**: what decision will this evaluation inform? Match methods to questions.
2. **Pilot test**: run a small pilot to refine tasks, timing, and measures before full data collection.
3. **Triangulate methods**: combine quantitative (metrics, experiments) with qualitative (interviews, observations) for comprehensive understanding.
4. **Report transparently**: methods, participants, materials, results, limitations — enable replication and meta-analysis.
5. **Consider ethics**: informed consent, privacy protection, debriefing, vulnerable populations — follow institutional review board (IRB) guidelines.
6. **Iterate**: evaluate early and often — formative evaluation during development, summative evaluation after release.
7. **Involve stakeholders**: users, designers, developers — participatory evaluation improves relevance and buy-in.

## 18. Exercises

1. Design a usability test for a mobile banking app's fund-transfer feature. Specify participants, tasks, metrics, and analysis plan.
2. A/B test results show Variant B has p = 0.03 for conversion rate but the effect size is Cohen's h = 0.05 (small). Should you implement B? Justify your answer.
3. Calculate SUS scores for three participants with raw scores of 45, 68, and 82. Interpret each score and identify which participant had the worst usability experience.
4. Design a heuristic evaluation study for a healthcare portal. Specify evaluators, tasks, severity rating process, and how you would prioritize fixes.
5. A field study of a collaborative document editor finds that users report high satisfaction but analytics show low feature adoption. Explain this discrepancy and propose a mixed-methods study to investigate.

## 19. Further Reading

- Nielsen, *Usability Engineering* (1993).
- Hartson & Rusanov, *Evaluating Usability* (2014).
- Lazar, Feng & Hochheiser, *Research Methods in Human-Computer Interaction* (2017).
- Brooke, "Sus: A Quick and Dirty Usability Scale" (Usability Evaluation in Industry, 1996).
- Hart & Staveland, "Development of NASA-TLX" (1988).
- ACM SIGCHI, "Evaluation Methods in HCI" course materials.
- Kohavi, Tang & Xu, *Trustworthy Online Controlled Experiments* (2020).
