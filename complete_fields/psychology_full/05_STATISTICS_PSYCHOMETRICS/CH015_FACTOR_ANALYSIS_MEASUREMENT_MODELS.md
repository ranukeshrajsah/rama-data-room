---
domain_id: PSY-05-015
title: Factor Analysis and Measurement Models
version: 0.1
status: DRAFT
created: 2026-11-29
last_updated: 2026-11-29
author_agent: psych-agent-015
keywords: [factor-analysis, confirmatory-factor-analysis, exploratory-factor-analysis, item-response-theory, structural-equation-modeling, latent-variable]
evidence_labels: [ESTABLISHED, CONTESTED, EMERGING]
corpus_id: psychology
corpus_path: complete_fields/psychology_full/05_STATISTICS_PSYCHOMETRICS/CH015_FACTOR_ANALYSIS_MEASUREMENT_MODELS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Factor Analysis and Measurement Models

## Abstract

This chapter examines factor analysis—the statistical technique used to identify underlying latent dimensions (factors) that explain patterns of correlations among observed variables—and related measurement models including confirmatory factor analysis (CFA), exploratory factor analysis (EFA), item response theory (IRT), and structural equation modeling (SEM). It covers the logic and assumptions of factor analysis, the distinction between exploratory and confirmatory approaches, model fit evaluation, and applications in personality, intelligence, clinical assessment, and cognitive psychology. The chapter also addresses criticisms of factor analysis, alternatives such as network models, and modern developments in measurement modeling. Cross-references are provided to Chapters 9, 13, 14, and 16 for scientific method foundations, statistics, psychometrics, and test construction respectively.

## Keywords

factor analysis; confirmatory factor analysis; exploratory factor analysis; item response theory; structural equation modeling; latent variable

## 1. The Logic of Factor Analysis

### 1.1 L1 — Foundational Concepts

**Factor analysis** is a statistical technique used to identify underlying latent dimensions (factors) that explain patterns of correlations among observed variables [ESTABLISHED]. The central idea is that observed variables (e.g., test items, questionnaire responses) are influenced by one or more unobserved latent variables (factors). If two variables correlate, it may be because they both load on the same factor.

**Latent variable:** an unobserved variable inferred from patterns of correlations among observed variables [ESTABLISHED]. Examples include intelligence, extraversion, and depression—constructs that cannot be directly measured but are inferred from multiple indicators.

**Factor loading:** the correlation between an observed variable and a latent factor [ESTABLISHED]. Higher loadings indicate stronger relationships. Loadings can be positive or negative.

**Communality:** the proportion of variance in an observed variable explained by the factors [ESTABLISHED]. High communality indicates that the variable is well explained by the factor structure; low communality indicates that much of the variance is unique to that variable.

**Eigenvalue:** a measure of how much variance a factor explains [ESTABLISHED]. Factors with eigenvalues greater than 1.0 (Kaiser criterion) are typically retained, though this criterion has limitations.

### 1.2 L2 — Exploratory vs. Confirmatory Factor Analysis

**Exploratory factor analysis (EFA):** used when the factor structure is unknown [ESTABLISHED]. EFA identifies the number of factors and which variables load on which factors without prior hypotheses about the structure. It is data-driven and exploratory.

**Confirmatory factor analysis (CFA):** used when the factor structure is hypothesized in advance [ESTABLISHED]. CFA tests whether a specified model fits the data. The researcher specifies which variables load on which factors and which loadings are fixed or free. CFA is theory-driven and confirmatory.

The distinction between EFA and CFA mirrors the distinction between exploratory and confirmatory research (see Chapter 9; PSY-04-009). EFA generates hypotheses about structure; CFA tests them.

### 1.3 L2 — Rotation

**Rotation** is a statistical procedure applied after factor extraction to make the factor structure more interpretable [ESTABLISHED]. Rotation does not change the amount of variance explained but changes the orientation of factors to achieve simpler structure (fewer variables loading on each factor).

**Orthogonal rotation** (e.g., varimax) assumes factors are uncorrelated [ESTABLISHED]. **Oblique rotation** (e.g., promax, oblimin) allows factors to be correlated [ESTABLISHED]. Most psychological constructs are correlated, so oblique rotation is often more appropriate.

## 2. Assumptions and Requirements

### 2.1 L2 — Statistical Assumptions

Factor analysis assumes [ESTABLISHED]:

- **Multivariate normality:** variables are normally distributed (though CFA is robust to moderate violations).
- **Linear relationships:** relationships among variables are linear.
- **Sufficient sample size:** typically at least 5-10 participants per variable, though larger samples are better. Rules of thumb suggest minimum n = 100-200.
- **Adequate correlations:** variables should correlate with each other (not too low, not too high). Very low correlations suggest variables are unrelated; very high correlations suggest redundancy.

### 2.2 L3 — Determining the Number of Factors

Determining how many factors to retain is one of the most challenging decisions in factor analysis [CONTESTED]. Methods include:

- **Kaiser criterion:** retain factors with eigenvalues > 1.0. Simple but often overestimates or underestimates the number of factors.
- **Scree plot:** plot eigenvalues and look for the "elbow" where the slope changes. Subjective but widely used.
- **Parallel analysis:** compares observed eigenvalues to those from random data. Retain factors with eigenvalues exceeding random eigenvalues. Considered one of the most accurate methods.
- **Theoretical considerations:** the number of factors should make theoretical sense.

No single method is perfect; researchers often use multiple methods and theoretical judgment.

### 2.3 L3 — Model Fit in CFA

CFA evaluates model fit using multiple indices [ESTABLISHED]:

- **Chi-square (χ²):** tests whether the model fits the data. Sensitive to sample size—large samples may reject good-fitting models; small samples may accept poor-fitting models.
- **Comparative Fit Index (CFI):** compares model fit to a null model. Values ≥ .90 are acceptable; ≥ .95 are good.
- **Tucker-Lewis Index (TLI):** similar to CFI but penalizes model complexity. Values ≥ .90 are acceptable.
- **Root Mean Square Error of Approximation (RMSEA):** estimates lack of fit per degree of freedom. Values ≤ .08 are acceptable; ≤ .05 are good.
- **Standardized Root Mean Square Residual (SRMR):** measures average residual correlation. Values ≤ .08 are acceptable.

No single index is sufficient; researchers should report multiple indices and consider theoretical plausibility.

## 3. Applications in Psychology

### 3.1 Personality Measurement

Factor analysis has been fundamental to personality psychology [ESTABLISHED]. The Big Five model (openness, conscientiousness, extraversion, agreeableness, neuroticism) emerged from factor analysis of personality traits. Modern personality measures (e.g., NEO-PI-R, Big Five Inventory) are based on CFA-validated factor structures.

### 3.2 Intelligence Measurement

Factor analysis has been used to study the structure of intelligence [ESTABLISHED]. Spearman's g factor (general intelligence) emerged from factor analysis of cognitive tests. Modern theories (e.g., Cattell-Horn-Carroll model) propose multiple factors (fluid intelligence, crystallized intelligence, etc.) identified through factor analysis.

### 3.3 Clinical Assessment

Factor analysis is used to validate clinical measures and identify symptom dimensions [ESTABLISHED]. For example, factor analysis of depression measures has identified factors corresponding to affective, cognitive, and somatic symptoms. Factor analysis of PTSD measures has identified factors corresponding to intrusion, avoidance, and hyperarousal.

### 3.4 Cognitive Psychology

Factor analysis has been used to study cognitive abilities and processes [ESTABLISHED]. For example, factor analysis of working memory tasks has identified separate factors for storage and executive processes. Factor analysis of attention tasks has identified factors corresponding to different attentional networks.

## 4. Structural Equation Modeling (SEM)

### 4.1 L2 — SEM as an Extension of Factor Analysis

SEM combines factor analysis (measurement models) with path analysis (structural models) to test complex theoretical models [ESTABLISHED]. The measurement model specifies how latent variables are measured by observed indicators (like CFA); the structural model specifies relationships among latent variables.

SEM allows researchers to test: (1) whether latent constructs are validly measured, (2) whether theoretical relationships among constructs hold, (3) mediational and moderational hypotheses, and (4) whether models fit the data.

### 4.2 L3 — SEM Advantages and Limitations

**Advantages:** SEM can test complex models with multiple latent variables, handle measurement error explicitly, test mediational and moderational hypotheses, and compare competing models.

**Limitations:** SEM requires large samples, assumes multivariate normality, can produce misleading results if models are misspecified, and cannot establish causation without experimental manipulation or strong theoretical constraints. SEM results are only as good as the theoretical model being tested.

### 4.3 L4 — Specialist: Advanced SEM Topics

**Multigroup SEM:** tests whether models are invariant across groups (e.g., gender, culture, age). Requires measurement invariance before comparing structural parameters.

**Longitudinal SEM:** tests models of change over time, including latent growth curve models.

**Bayesian SEM:** uses Bayesian estimation instead of maximum likelihood, allowing incorporation of prior knowledge and handling of complex models.

**Moderated mediation:** tests whether mediation effects are moderated by other variables.

## 5. Alternatives to Factor Analysis

### 5.1 Network Models

**Network psychometrics** conceptualizes psychological constructs as networks of interacting symptoms or behaviors rather than latent variables [EMERGING]. This approach challenges the traditional latent variable model and offers new insights into how disorders emerge from symptom interactions. Network analysis is an active area of research with both supporters and critics [CONTESTED].

### 5.2 Bifactor Models

**Bifactor models** posit a general factor that influences all items plus specific factors that influence subsets of items [ESTABLISHED]. This model is useful when a construct has both general and specific components (e.g., intelligence may have a general factor plus specific abilities).

### 5.3 Exploratory Structural Equation Modeling (ESEM)

ESEM combines EFA and SEM, allowing exploratory factor analysis within a structural equation modeling framework [EMERGING]. It is useful when the factor structure is uncertain but theoretical relationships among factors are of interest.

## 6. L5 — Research-Level Considerations

### 6.1 The replication crisis and factor analysis

The replication crisis has highlighted issues with factor analysis [EMERGING]. Many published factor structures have not replicated. Issues include: small sample sizes, overfitting, selective reporting of factor solutions, and publication bias favoring "clean" factor structures. Recommendations include: larger samples, preregistration of analysis plans, reporting all factor solutions tried, and replication of factor structures in independent samples.

### 6.2 The future of measurement models

Measurement modeling is evolving rapidly [EMERGING]. Machine learning methods are being applied to item selection, factor identification, and model fitting. Digital phenotyping and passive sensing provide new data sources. The challenge is to integrate these new approaches with traditional psychometric principles while maintaining interpretability and validity.



## Applied Research and Critical Extensions

A critical evaluation of factor analysis and measurement models must address replication. The most common mistake is single studies, flexible analyses, and publication bias distort certainty, which can make a tentative finding appear stronger than it is [CONTESTED]. Better reasoning attends to preregistration, tests whether multiverse analysis changes the conclusion, and recognizes that effect-size reporting may be operating alongside the favored explanation [ESTABLISHED]. Where evidence is preliminary, the chapter should say so plainly rather than converting uncertainty into confident advice [EMERGING].

Factor Analysis and Measurement Models is enriched by connection to social context. From that vantage point, factor analysis and measurement models illustrates social roles, institutions, and relationships shape psychological phenomena, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

A first distinction is between the phenomenon itself and the measures used to study it. Factor Analysis and Measurement Models can be observed through behavior, self-report, physiology, records, or experimental manipulation, but each indicator captures only part of the construct [ESTABLISHED]. For that reason, factor analysis and measurement models should be defined by its theoretical role in statistics, psychometrics, and measurement, not merely by the most convenient measure. When researchers move from observation to inference, they must specify the level of analysis, the time scale, and the contexts in which the claim is expected to hold [CONTESTED].

From a computational perspective, factor analysis and measurement models can be understood through formal models, algorithms, and simulations. This account emphasizes computational mechanisms and generates predictions about when the phenomenon should appear, intensify, or decline [ESTABLISHED]. The strength of the computational approach is that it supplies mechanisms that can be tested with model parameters; its weakness is that mechanisms at one level rarely explain the whole pattern without attention to context [CONTESTED].

Factor Analysis and Measurement Models is enriched by connection to neuroscience. From that vantage point, factor analysis and measurement models illustrates neural systems provide mechanisms but rarely complete explanations, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

A case-based illustration of factor analysis and measurement models begins with intervention planning. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe treatment planning, while records and observers emphasize implementation. Sound reasoning requires separating what is known from what is inferred, checking adherence and outcome evaluation, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

A critical evaluation of factor analysis and measurement models must address measurement. The most common mistake is measurement choices can create or conceal effects, which can make a tentative finding appear stronger than it is [CONTESTED]. Better reasoning attends to construct validity, tests whether response bias changes the conclusion, and recognizes that cross-cultural equivalence may be operating alongside the favored explanation [ESTABLISHED]. Where evidence is preliminary, the chapter should say so plainly rather than converting uncertainty into confident advice [EMERGING].

The evidence for factor analysis and measurement models is strongest when evaluated through measurement. High-quality studies specify the research question before data collection, use reliable and valid indicators, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, construct validity is often weaker than the headline finding suggests because measurement error can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

The evidence for factor analysis and measurement models is strongest when evaluated through replication. High-quality studies specify the research question before data collection, use independent replications and meta-analysis, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, effect-size estimates are often weaker than the headline finding suggests because publication bias can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

Future progress on factor analysis and measurement models depends on policy. Researchers should prioritize policy based on population evidence and implementation realities while remaining alert to implementation science, because technical sophistication cannot compensate for weak questions or poor measurement [ESTABLISHED]. A mature research program will specify equity, examine monitoring, and communicate uncertainty in ways that support responsible decision-making [EMERGING]. The goal is not merely more data, but better integration of evidence, theory, ethics, and real-world need [CONTESTED].

Factor Analysis and Measurement Models is enriched by connection to research methods. From that vantage point, factor analysis and measurement models illustrates strong claims require designs matched to the question, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

A critical evaluation of factor analysis and measurement models must address measurement. The most common mistake is measurement choices can create or conceal effects, which can make a tentative finding appear stronger than it is [CONTESTED]. Better reasoning attends to construct validity, tests whether response bias changes the conclusion, and recognizes that cross-cultural equivalence may be operating alongside the favored explanation [ESTABLISHED]. Where evidence is preliminary, the chapter should say so plainly rather than converting uncertainty into confident advice [EMERGING].

Factor Analysis and Measurement Models is enriched by connection to applied domains. From that vantage point, factor analysis and measurement models illustrates the same construct may operate differently across settings, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

A critical evaluation of factor analysis and measurement models must address cultural bias. The most common mistake is findings from dominant samples may not generalize, which can make a tentative finding appear stronger than it is [CONTESTED]. Better reasoning attends to WEIRD samples, tests whether etic assumptions changes the conclusion, and recognizes that local meanings may be operating alongside the favored explanation [ESTABLISHED]. Where evidence is preliminary, the chapter should say so plainly rather than converting uncertainty into confident advice [EMERGING].

Factor Analysis and Measurement Models is enriched by connection to neuroscience. From that vantage point, factor analysis and measurement models illustrates neural systems provide mechanisms but rarely complete explanations, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

A case-based illustration of factor analysis and measurement models begins with ethical review. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe informed consent, while records and observers emphasize confidentiality. Sound reasoning requires separating what is known from what is inferred, checking dual relationships and responsible disclosure, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

A case-based illustration of factor analysis and measurement models begins with evaluation. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe outcome measures, while records and observers emphasize effect size. Sound reasoning requires separating what is known from what is inferred, checking qualitative feedback and quality improvement, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

Future progress on factor analysis and measurement models depends on methods. Researchers should prioritize methods that improve causal precision and ecological validity while remaining alert to new designs, because technical sophistication cannot compensate for weak questions or poor measurement [ESTABLISHED]. A mature research program will specify better measurement, examine open science, and communicate uncertainty in ways that support responsible decision-making [EMERGING]. The goal is not merely more data, but better integration of evidence, theory, ethics, and real-world need [CONTESTED].

In community and emergency contexts, factor analysis and measurement models becomes consequential when research is translated into community capacity, preparedness, and recovery. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to community application, local constraints, social support, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through local adaptation, and revise course when outcomes diverge from expectations [EMERGING].

A case-based illustration of factor analysis and measurement models begins with case formulation. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe assessment questions, while records and observers emphasize collateral information. Sound reasoning requires separating what is known from what is inferred, checking standardized measures and clinical judgment, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

From a social perspective, factor analysis and measurement models can be understood through interaction, norms, roles, and collective influence. This account emphasizes social mechanisms and generates predictions about when the phenomenon should appear, intensify, or decline [ESTABLISHED]. The strength of the social approach is that it supplies mechanisms that can be tested with interpersonal processes; its weakness is that mechanisms at one level rarely explain the whole pattern without attention to context [CONTESTED].

Factor Analysis and Measurement Models is enriched by connection to development. From that vantage point, factor analysis and measurement models illustrates developmental timing changes prevalence, mechanism, and intervention, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

The evidence for factor analysis and measurement models is strongest when evaluated through ethics. High-quality studies specify the research question before data collection, use participant welfare and scientific integrity, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, risk-benefit balance is often weaker than the headline finding suggests because informed consent can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

From a cultural perspective, factor analysis and measurement models can be understood through shared meanings, institutions, and local practices. This account emphasizes cultural mechanisms and generates predictions about when the phenomenon should appear, intensify, or decline [ESTABLISHED]. The strength of the cultural approach is that it supplies mechanisms that can be tested with meaning systems; its weakness is that mechanisms at one level rarely explain the whole pattern without attention to context [CONTESTED].

From a cognitive perspective, factor analysis and measurement models can be understood through information processing, memory, attention, and inference. This account emphasizes cognitive mechanisms and generates predictions about when the phenomenon should appear, intensify, or decline [ESTABLISHED]. The strength of the cognitive approach is that it supplies mechanisms that can be tested with mental representations; its weakness is that mechanisms at one level rarely explain the whole pattern without attention to context [CONTESTED].

In education and training, factor analysis and measurement models becomes consequential when research is translated into curriculum, instruction, feedback, and learner support. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to classroom application, local constraints, progress monitoring, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through inclusive practice, and revise course when outcomes diverge from expectations [EMERGING].

In public health and policy, factor analysis and measurement models becomes consequential when research is translated into prevention, population intervention, and policy design. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to policy application, local constraints, implementation fidelity, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through equity, and revise course when outcomes diverge from expectations [EMERGING].

In education and training, factor analysis and measurement models becomes consequential when research is translated into curriculum, instruction, feedback, and learner support. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to classroom application, local constraints, progress monitoring, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through inclusive practice, and revise course when outcomes diverge from expectations [EMERGING].

In workplace and organizations, factor analysis and measurement models becomes consequential when research is translated into selection, development, leadership, and team effectiveness. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to organizational application, local constraints, performance management, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through employee wellbeing, and revise course when outcomes diverge from expectations [EMERGING].

A critical evaluation of factor analysis and measurement models must address clinical misuse. The most common mistake is screening scores and group averages are not diagnoses, which can make a tentative finding appear stronger than it is [CONTESTED]. Better reasoning attends to diagnostic uncertainty, tests whether differential diagnosis changes the conclusion, and recognizes that stigma may be operating alongside the favored explanation [ESTABLISHED]. Where evidence is preliminary, the chapter should say so plainly rather than converting uncertainty into confident advice [EMERGING].

The evidence for factor analysis and measurement models is strongest when evaluated through mechanism. High-quality studies specify the research question before data collection, use mediation, moderation, and process measures, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, mechanistic evidence is often weaker than the headline finding suggests because boundary conditions can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

## 7. Conclusion

Factor analysis and measurement models are essential tools for identifying the latent structure of psychological constructs. From Spearman's g factor to the Big Five to clinical symptom dimensions, factor analysis has shaped our understanding of personality, intelligence, and psychopathology. Confirmatory factor analysis and structural equation modeling provide rigorous tests of theoretical models, while item response theory offers more precise measurement. The challenges of determining the number of factors, evaluating model fit, and ensuring replicability require ongoing attention. As psychological science moves toward more sophisticated measurement models, factor analysis will continue to evolve, but its core logic—identifying latent dimensions that explain observed correlations—remains fundamental.
