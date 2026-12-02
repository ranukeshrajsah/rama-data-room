---
domain_id: PSY-05-013
title: Descriptive and Inferential Statistics
version: 0.1
status: DRAFT
created: 2026-11-29
last_updated: 2026-11-29
author_agent: psych-agent-013
keywords: [descriptive-statistics, inferential-statistics, hypothesis-testing, p-value, effect-size, statistical-significance]
evidence_labels: [ESTABLISHED, CONTESTED, EMERGING]
corpus_id: psychology
corpus_path: complete_fields/psychology_full/05_STATISTICS_PSYCHOMETRICS/CH013_DESCRIPTIVE_INFERENTIAL_STATISTICS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Descriptive and Inferential Statistics

## Abstract

This chapter provides a comprehensive treatment of statistics as used in psychological research, covering both descriptive statistics (measures of central tendency, variability, and distribution shape) and inferential statistics (hypothesis testing, confidence intervals, effect sizes, and statistical power). It examines the logic of null hypothesis significance testing, its limitations, and the ongoing reform movement toward estimation-based inference. The chapter also covers common statistical tests used in psychology (t-tests, ANOVA, chi-square, correlation, regression), assumptions and violations, and the interpretation of results. Cross-references are provided to Chapters 9, 10, 11, 14, and 15 for scientific method foundations, experimental designs, correlational research, psychometrics, and factor analysis respectively.

## Keywords

descriptive statistics; inferential statistics; hypothesis testing; p-value; effect size; statistical significance

## 1. Descriptive Statistics

### 1.1 The Role of Descriptive Statistics

Descriptive statistics summarize and describe the characteristics of a dataset [ESTABLISHED]. They provide the first look at data, revealing patterns, outliers, and distributional properties that inform subsequent inferential analysis. In psychology, descriptive statistics are used to characterize samples (age, gender, education), report outcome measures (means, standard deviations), and present results in accessible form.

### 1.2 L1 — Measures of Central Tendency

**Mean:** the arithmetic average, calculated by summing all values and dividing by the number of values [ESTABLISHED]. The mean is the most commonly used measure of central tendency but is sensitive to outliers and extreme values. In psychology, means are reported for most continuous variables (e.g., mean reaction time, mean anxiety score).

**Median:** the middle value when data are ordered from lowest to highest [ESTABLISHED]. The median is less sensitive to outliers than the mean and is preferred for skewed distributions. In psychology, medians are often reported for reaction times and income.

**Mode:** the most frequently occurring value [ESTABLISHED]. The mode is the only measure of central tendency appropriate for nominal data (e.g., most common diagnosis). A distribution can have one mode (unimodal), two modes (bimodal), or many modes (multimodal).

**Choosing among measures:** the choice depends on the level of measurement and distribution shape [ESTABLISHED]. For interval/ratio data with symmetric distributions, the mean is appropriate. For skewed distributions, the median is preferred. For nominal data, only the mode is meaningful.

### 1.3 L1 — Measures of Variability

**Range:** the difference between the highest and lowest values [ESTABLISHED]. Simple but sensitive to outliers.

**Variance:** the average squared deviation from the mean [ESTABLISHED]. Variance is calculated by summing squared deviations and dividing by n-1 (sample variance) or n (population variance). Squaring deviations makes all values positive but weights extreme deviations heavily.

**Standard deviation (SD):** the square root of variance [ESTABLISHED]. The SD is in the same units as the original data, making it interpretable. A larger SD indicates greater spread. In psychology, SD is reported alongside means to indicate variability (e.g., "Mean anxiety score was 45.2 (SD = 12.3)").

**Interquartile range (IQR):** the range of the middle 50% of data (from the 25th to the 75th percentile) [ESTABLISHED]. Less sensitive to outliers than range or SD.

**Coefficient of variation (CV):** the SD divided by the mean, expressed as a percentage [ESTABLISHED]. Useful for comparing variability across variables with different units or scales.

### 1.4 L2 — Distribution Shape

The shape of a distribution describes how data are distributed around the center [ESTABLISHED]. Key characteristics include:

**Symmetry:** a symmetric distribution has equal tails on both sides (e.g., normal distribution). An asymmetric or skewed distribution has a longer tail on one side. **Positive skew** (right skew) means the tail extends to the right—common for income, reaction times, and some clinical measures. **Negative skew** (left skew) means the tail extends to the left—common for ceiling effects in tests.

**Kurtosis:** describes the peakedness or flatness of the distribution [ESTABLISHED]. **Leptokurtic** distributions are more peaked with heavier tails (more outliers); **platykurtic** distributions are flatter with lighter tails; **mesokurtic** distributions have the same kurtosis as the normal distribution.

**Normality:** the normal (Gaussian) distribution is bell-shaped, symmetric, and defined by its mean and SD [ESTABLISHED]. Many statistical tests assume normality, though most are robust to moderate violations with adequate sample sizes. Tests of normality include the Shapiro-Wilk test and visual inspection of histograms and Q-Q plots.

### 1.5 L2 — Data Visualization

Effective data visualization is essential for communicating psychological findings [ESTABLISHED]. Common visualizations include:

- **Histograms:** bar charts showing the frequency distribution of continuous data.
- **Box plots:** display median, quartiles, and outliers compactly.
- **Scatter plots:** display the relationship between two variables.
- **Bar charts:** display means or frequencies for categorical variables.
- **Line graphs:** display change over time or conditions.

Visualization choices can influence interpretation [CONTESTED]. Truncated axes, selective scaling, and inappropriate chart types can mislead. Best practices include using appropriate chart types for the data, labeling axes clearly, and avoiding manipulations that distort the data.

## 2. Inferential Statistics

### 2.1 The Logic of Statistical Inference

Inferential statistics use sample data to make inferences about populations [ESTABLISHED]. Because samples are imperfect representations of populations, there is always uncertainty in these inferences. Statistical inference quantifies this uncertainty and provides tools for testing hypotheses and estimating parameters.

### 2.2 L1 — Sampling and Sampling Distributions

**Sampling error:** the difference between a sample statistic and the population parameter it estimates [ESTABLISHED]. Sampling error is inevitable but can be minimized through random sampling and large samples.

**Sampling distribution:** the distribution of a sample statistic across many samples of the same size from the same population [ESTABLISHED]. The Central Limit Theorem states that, regardless of the population distribution, the sampling distribution of the mean approaches normality as sample size increases (typically n ≥ 30 is sufficient for most purposes).

**Standard error (SE):** the standard deviation of the sampling distribution [ESTABLISHED]. The SE of the mean is calculated as SD/√n. Smaller SEs indicate more precise estimates. The SE is used to construct confidence intervals and test hypotheses.

### 2.3 L2 — Hypothesis Testing

**Null hypothesis (H₀):** the default assumption that there is no effect or no relationship [ESTABLISHED]. For example, "There is no difference between groups" or "The correlation is zero."

**Alternative hypothesis (H₁ or Ha):** the hypothesis that there is an effect or relationship [ESTABLISHED]. Can be directional (one-tailed: "Group A is greater than Group B") or non-directional (two-tailed: "Group A differs from Group B").

**Test statistic:** a value calculated from sample data that measures the discrepancy between observed data and the null hypothesis [ESTABLISHED]. Examples include t, F, χ², and z. Larger test statistics (in absolute value) provide stronger evidence against the null.

**p-value:** the probability of obtaining a test statistic as extreme as or more extreme than the observed value, assuming the null hypothesis is true [ESTABLISHED]. A p-value of .05 means that if the null were true, there is a 5% chance of observing a result this extreme or more extreme. **Important:** the p-value is NOT the probability that the null hypothesis is true, and it does NOT indicate the size or importance of the effect.

**Statistical significance:** conventionally, a result is "statistically significant" if p < .05 [ESTABLISHED]. This threshold is arbitrary and has been increasingly criticized [CONTESTED]. Many journals now require reporting exact p-values and confidence intervals rather than relying solely on the .05 threshold.

**Type I and Type II errors:** A **Type I error** (false positive) occurs when the null is rejected but is actually true; its probability is α (usually set at .05). A **Type II error** (false negative) occurs when the null is not rejected but is actually false; its probability is β. **Statistical power** is 1 - β, the probability of correctly rejecting a false null [ESTABLISHED].

### 2.4 L2 — Common Statistical Tests

**t-test:** compares means between two groups or conditions [ESTABLISHED]. Types include independent-samples t-test (between-subjects), paired-samples t-test (within-subjects), and one-sample t-test (comparing a sample mean to a known value).

**ANOVA (Analysis of Variance):** compares means across three or more groups or conditions [ESTABLISHED]. One-way ANOVA tests a single independent variable; factorial ANOVA tests multiple independent variables and their interactions. Post-hoc tests (e.g., Tukey's HSD) identify which specific group differences are significant.

**Chi-square test:** tests relationships between categorical variables [ESTABLISHED]. Used for contingency tables (e.g., diagnosis × treatment outcome) and goodness-of-fit tests (e.g., whether observed frequencies match expected frequencies).

**Correlation:** measures the strength and direction of linear relationships between continuous variables [ESTABLISHED]. Pearson's r assumes interval data and linearity; Spearman's rho is for ordinal data; point-biserial correlation is for one continuous and one dichotomous variable.

**Regression:** predicts a continuous outcome from one or more predictors [ESTABLISHED]. Simple regression uses one predictor; multiple regression uses several. Regression coefficients indicate the change in outcome per unit change in predictor, controlling for other predictors.

### 2.5 L2 — Confidence Intervals

**Confidence interval (CI):** a range of values within which the population parameter is likely to fall [ESTABLISHED]. A 95% CI means that if the study were repeated many times, 95% of the CIs would contain the true parameter. CIs provide more information than p-values alone—they show both the precision of the estimate and the range of plausible values.

### 2.6 L3 — Effect Sizes

**Effect size:** quantifies the magnitude of an effect, independent of sample size [ESTABLISHED]. Common measures include:

- **Cohen's d:** standardized mean difference (for t-tests). d = 0.2 is small, 0.5 is medium, 0.8 is large (conventional benchmarks).
- **r:** correlation coefficient (for correlations).
- **η² (eta-squared):** proportion of variance explained (for ANOVA).
- **Odds ratio:** ratio of odds of an event in one group vs. another (for categorical outcomes).
- **Risk ratio:** ratio of risk of an event in one group vs. another.

Effect sizes are essential for interpreting practical significance [ESTABLISHED]. A statistically significant result may have a trivial effect size, while a non-significant result in a small study may have a large effect size that failed to reach significance due to low power.

### 2.7 L3 — Statistical Power and Sample Size

**Statistical power** depends on: effect size (larger effects are easier to detect), sample size (larger samples provide more power), significance level (stricter α reduces power), and the variability of the outcome [ESTABLISHED]. **Power analysis** is used before data collection to determine the sample size needed to detect an effect of a given size with a given probability.

Underpowered studies are common in psychology [EMERGING]. Small samples increase the risk of false negatives and inflate effect size estimates (winner's curse). The replication crisis has highlighted the importance of adequate power.

### 2.8 L3 — Assumptions and Violations

Most statistical tests assume certain conditions [ESTABLISHED]: **normality** (data or residuals are normally distributed), **homogeneity of variance** (groups have equal variances), **independence** (observations are independent), and **linearity** (for regression and correlation). Violations can affect the validity of results. Solutions include using robust statistical methods, transforming data, or using non-parametric alternatives (e.g., Mann-Whitney U instead of t-test, Kruskal-Wallis instead of ANOVA).

### 2.9 L4 — Advanced Topics

**Multiple comparisons:** when multiple tests are conducted, the probability of Type I errors increases [ESTABLISHED]. Corrections include Bonferroni correction (dividing α by the number of tests), false discovery rate (FDR) control, and hierarchical testing.

**Multivariate statistics:** techniques for analyzing multiple dependent variables simultaneously [ESTABLISHED]. MANOVA (multivariate ANOVA), canonical correlation, and multivariate regression extend univariate methods to multiple outcomes.

**Structural equation modeling (SEM):** tests complex models of relationships among latent variables [ESTABLISHED]. SEM combines factor analysis (measurement models) and path analysis (structural models) to test theoretical models. See Chapter 15 (Factor Analysis and Measurement Models; PSY-05-015) for details.

**Bayesian statistics:** provides an alternative to frequentist hypothesis testing [EMERGING]. Bayesian methods update prior beliefs with data to produce posterior probabilities. Advantages include more intuitive interpretation, ability to quantify evidence for hypotheses, and solutions to some problems with p-values. Disadvantages include the need to specify prior distributions and less familiarity among researchers.

### 2.10 L5 — The Replication Crisis and Statistical Reform

The replication crisis has prompted major reforms in statistical practice [EMERGING]. Key recommendations include:

- Report effect sizes and confidence intervals, not just p-values.
- Use preregistration to distinguish confirmatory from exploratory analyses.
- Conduct power analysis and use adequate sample sizes.
- Report all measures and conditions, not just significant results.
- Use replication as the ultimate test of a finding.
- Consider Bayesian methods as an alternative to p-value testing.
- Be transparent about analytical choices (multiverse analysis).

The American Statistical Association's 2016 statement on p-values and the subsequent "Redefine Statistical Significance" proposal (moving to α = .005) reflect ongoing debates about statistical thresholds [CONTESTED].

## 3. Statistical Software and Reporting

### 3.1 Common Software

Psychological research commonly uses SPSS, R, SAS, Stata, and JASP for statistical analysis [ESTABLISHED]. R is increasingly popular due to its flexibility, open-source nature, and extensive package ecosystem. JASP provides a user-friendly interface for common analyses.

### 3.2 Reporting Standards

The APA Publication Manual provides guidelines for reporting statistical results [ESTABLISHED]. Key requirements include: reporting descriptive statistics, test statistics, degrees of freedom, exact p-values, effect sizes, and confidence intervals. Tables and figures should be clearly labeled and interpretable without reference to the text.



## Applied Research and Critical Extensions

Descriptive and Inferential Statistics is enriched by connection to neuroscience. From that vantage point, descriptive and inferential statistics illustrates neural systems provide mechanisms but rarely complete explanations, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

Descriptive and Inferential Statistics is enriched by connection to research methods. From that vantage point, descriptive and inferential statistics illustrates strong claims require designs matched to the question, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

From a clinical perspective, descriptive and inferential statistics can be understood through symptom patterns, risk, and intervention targets. This account emphasizes clinical mechanisms and generates predictions about when the phenomenon should appear, intensify, or decline [ESTABLISHED]. The strength of the clinical approach is that it supplies mechanisms that can be tested with psychopathology and resilience; its weakness is that mechanisms at one level rarely explain the whole pattern without attention to context [CONTESTED].

A case-based illustration of descriptive and inferential statistics begins with intervention planning. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe treatment planning, while records and observers emphasize implementation. Sound reasoning requires separating what is known from what is inferred, checking adherence and outcome evaluation, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

From a social perspective, descriptive and inferential statistics can be understood through interaction, norms, roles, and collective influence. This account emphasizes social mechanisms and generates predictions about when the phenomenon should appear, intensify, or decline [ESTABLISHED]. The strength of the social approach is that it supplies mechanisms that can be tested with interpersonal processes; its weakness is that mechanisms at one level rarely explain the whole pattern without attention to context [CONTESTED].

A case-based illustration of descriptive and inferential statistics begins with intervention planning. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe treatment planning, while records and observers emphasize implementation. Sound reasoning requires separating what is known from what is inferred, checking adherence and outcome evaluation, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

At L1, learners should be able to define descriptive and inferential statistics, give a concrete example, identify at least one competing explanation, and recognize what evidence would falsify the claim [ESTABLISHED]. The concept matters because it links basic psychological processes to assessment, intervention, policy, or technology. A useful definition is not the shortest possible definition; it is one that guides prediction, measurement, and ethical action without pretending that human complexity can be reduced to one variable [CONTESTED].

The evidence for descriptive and inferential statistics is strongest when evaluated through causal designs. High-quality studies specify the research question before data collection, use randomized and quasi-experimental designs, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, random assignment is often weaker than the headline finding suggests because control conditions can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

A case-based illustration of descriptive and inferential statistics begins with case formulation. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe assessment questions, while records and observers emphasize collateral information. Sound reasoning requires separating what is known from what is inferred, checking standardized measures and clinical judgment, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

In technology and digital life, descriptive and inferential statistics becomes consequential when research is translated into digital assessment, intervention, and user experience. A practitioner should begin with the population, setting, and outcome of interest rather than importing a technique mechanically [ESTABLISHED]. Useful application requires attention to technology application, local constraints, data quality, and the possibility that the same construct operates differently outside the original sample [CONTESTED]. The best interventions combine evidence with stakeholder input, monitor fidelity through privacy, and revise course when outcomes diverge from expectations [EMERGING].

A case-based illustration of descriptive and inferential statistics begins with ethical review. Consider a realistic scenario in which the problem is initially ambiguous: the client, student, employee, or community member may describe informed consent, while records and observers emphasize confidentiality. Sound reasoning requires separating what is known from what is inferred, checking dual relationships and responsible disclosure, and avoiding premature labels [ESTABLISHED]. The case should then be followed through to intervention or decision-making so that the reader can see how theory changes practice and how practice tests theory [EMERGING].

Descriptive and Inferential Statistics is enriched by connection to development. From that vantage point, descriptive and inferential statistics illustrates developmental timing changes prevalence, mechanism, and intervention, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

From a biological perspective, descriptive and inferential statistics can be understood through neural, hormonal, and genetic systems. This account emphasizes brain mechanisms and generates predictions about when the phenomenon should appear, intensify, or decline [ESTABLISHED]. The strength of the biological approach is that it supplies mechanisms that can be tested with physiological pathways; its weakness is that mechanisms at one level rarely explain the whole pattern without attention to context [CONTESTED].

The scope of Descriptive and Inferential Statistics is easier to understand when it is contrasted with neighboring topics. It is not identical to a diagnosis, a single behavior, a cultural stereotype, or a general value judgment; rather, it is a researchable pattern that can be described, measured, and tested [ESTABLISHED]. This chapter therefore treats descriptive and inferential statistics as a system of concepts whose meaning depends on theory, method, and context. Such an approach supports precise questions and prevents overgeneralization from one setting to all settings [EMERGING].

Future progress on descriptive and inferential statistics depends on theory. Researchers should prioritize theory that integrates levels without losing explanatory clarity while remaining alert to multilevel models, because technical sophistication cannot compensate for weak questions or poor measurement [ESTABLISHED]. A mature research program will specify mechanism, examine boundary conditions, and communicate uncertainty in ways that support responsible decision-making [EMERGING]. The goal is not merely more data, but better integration of evidence, theory, ethics, and real-world need [CONTESTED].

Descriptive and Inferential Statistics is enriched by connection to development. From that vantage point, descriptive and inferential statistics illustrates developmental timing changes prevalence, mechanism, and intervention, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

The evidence for descriptive and inferential statistics is strongest when evaluated through causal designs. High-quality studies specify the research question before data collection, use randomized and quasi-experimental designs, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, random assignment is often weaker than the headline finding suggests because control conditions can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

Future progress on descriptive and inferential statistics depends on theory. Researchers should prioritize theory that integrates levels without losing explanatory clarity while remaining alert to multilevel models, because technical sophistication cannot compensate for weak questions or poor measurement [ESTABLISHED]. A mature research program will specify mechanism, examine boundary conditions, and communicate uncertainty in ways that support responsible decision-making [EMERGING]. The goal is not merely more data, but better integration of evidence, theory, ethics, and real-world need [CONTESTED].

The evidence for descriptive and inferential statistics is strongest when evaluated through measurement. High-quality studies specify the research question before data collection, use reliable and valid indicators, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, construct validity is often weaker than the headline finding suggests because measurement error can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

Descriptive and Inferential Statistics is enriched by connection to neuroscience. From that vantage point, descriptive and inferential statistics illustrates neural systems provide mechanisms but rarely complete explanations, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

Descriptive and Inferential Statistics is enriched by connection to social context. From that vantage point, descriptive and inferential statistics illustrates social roles, institutions, and relationships shape psychological phenomena, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

Descriptive and Inferential Statistics is enriched by connection to clinical application. From that vantage point, descriptive and inferential statistics illustrates basic findings become useful only when translated safely, because psychological phenomena are rarely confined to a single level or discipline [ESTABLISHED]. Integration is useful only when it respects each domain's methods and limits: neural data do not erase individual history, and social context does not make biology irrelevant [CONTESTED]. Cross-domain synthesis therefore works best when it identifies shared constructs, competing explanations, and the conditions under which one account predicts better than another [EMERGING].

The evidence for descriptive and inferential statistics is strongest when evaluated through measurement. High-quality studies specify the research question before data collection, use reliable and valid indicators, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, construct validity is often weaker than the headline finding suggests because measurement error can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

The evidence for descriptive and inferential statistics is strongest when evaluated through mechanism. High-quality studies specify the research question before data collection, use mediation, moderation, and process measures, and report effect sizes rather than only significance tests [ESTABLISHED]. In practice, however, mechanistic evidence is often weaker than the headline finding suggests because boundary conditions can bias results [CONTESTED]. Reviewers should therefore ask whether the evidence is causal or merely associational, whether measures are equivalent across groups, and whether replications preserve both the effect and its boundary conditions [EMERGING].

## 4. Conclusion

Statistics provide the mathematical foundation for psychological inference. Descriptive statistics summarize data; inferential statistics generalize from samples to populations. The logic of hypothesis testing—null vs. alternative, p-values, Type I and Type II errors—underlies most psychological research, but it has well-documented limitations. Modern reforms emphasize effect sizes, confidence intervals, power analysis, preregistration, and replication. The goal of statistics in psychology is not to produce "significant" results but to quantify uncertainty and provide the most accurate estimates possible of psychological phenomena.
