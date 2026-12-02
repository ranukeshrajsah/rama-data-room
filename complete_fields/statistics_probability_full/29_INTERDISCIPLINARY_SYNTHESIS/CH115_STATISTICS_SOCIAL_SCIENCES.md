---
domain_id: STAT-29-115
title: Statistics and the Social Sciences — Economics, Sociology, Political Science, Psychology, Education, Demography, and Public Policy
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p28-30
keywords: [econometrics, sociology, political science, psychology, psychometrics, education, demography, survey methodology, causal inference, public policy, behavioral economics]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/29_INTERDISCIPLINARY_SYNTHESIS/CH115_STATISTICS_SOCIAL_SCIENCES.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Statistics and the Social Sciences — Economics, Sociology, Political Science, Psychology, Education, Demography, and Public Policy

## Abstract

This chapter maps the deployment of statistical methods in the social sciences. Econometrics formalized regression-based inference for economic data; sociology and demography developed survey methodology and multilevel models for nested populations; political science and public opinion built sampling theory into the modern poll; psychology founded psychometrics — the measurement theory of latent traits; education developed item response theory and hierarchical models of school effects; behavioral economics merged psychology with economic modeling; causal inference — the credibility revolution — transformed applied social science. The social sciences stress-test statistics in ways the natural sciences cannot: human behavior is strategic, reflexive, and only partially observed; measurement is often indirect; and causal identification must confront confounding that cannot be randomized away.

## Keywords

Econometrics, survey methodology, psychometrics, item response theory, causal inference, panel data, multilevel models, political polling, demography, behavioral economics, public policy evaluation.

## 1. Economics and Econometrics

**Foundations of econometrics.** Econometrics is the application of statistical methods to economic data; its founding is usually dated to Ragnar Frisch's 1933 coinage of the term and the Cowles Commission's program of structural estimation (Haavelmo 1944) — the Nobel Prize in 1969 to Frisch and 1989 to Haavelmo recognized this synthesis. The core problem: economic theory specifies structural equations (supply, demand, production functions) but data are observational; simultaneous-equations bias arises when regressors correlate with error terms; the Lucas critique (Lucas 1976) warns that policy-invariant parameters may not exist. Canonical references: Frisch (1933); Haavelmo (1944); Malinvaud, *Statistical Methods of Econometrics* (1980); Davidson & MacKinnon, *Econometric Theory and Methods* (2004).

**Regression-based econometrics.** Time-series econometrics (ARIMA, VAR, cointegration — Engle & Granger 1987; Johansen 1991); panel-data methods (fixed effects, random effects, Arellano–Bond dynamic panel 1991); cross-sectional methods (selection models, Tobit for censored outcomes, double-hurdle models); instrumental variables (2SLS, LIML — Anderson & Rubin 1949); GMM (Hansen 1982); limited dependent variables (logit/probit, multinomial logit, ordered probit); quantile regression (Koenker & Bassett 1978); semiparametric and nonparametric econometrics (Manski 1985; Horowitz 2009); spatial econometrics (Anselin 1988); network econometrics; high-dimensional econometrics (Belloni, Chernozhukov & Hansen 2014 on post-LASSO inference). Canonical references: Wooldridge, *Econometric Analysis of Cross Section and Panel Data* (2010); Cameron & Trivedi, *Microeconometrics* (2005); Anselin (1988) on spatial econometrics.

**Macroeconometrics and policy.** Dynamic stochastic general equilibrium (DSGE) models combine microfoundations with Bayesian estimation; structural vector autoregressions identify policy shocks; nowcasting uses mixed-frequency data; the New Keynesian framework dominates modern macro. Canonical references: Smets & Wouters (2007) on Bayesian DSGE; Christiano, Eichenbaum & Evans (2005) on monetary policy VAR.

**Labor economics and program evaluation.** Difference-in-differences, regression discontinuity, instrumental variables, and matching estimate causal effects of education, training, and minimum-wage policies; the Oregon Health Insurance Experiment (Finkelstein et al. 2012) and Moving to Opportunity studies exemplify randomized evaluation; job-market experiments audit discrimination (Bertrand & Mullainathan 2004); shift-share (Bartik) instruments identify local economic shocks; synthetic control methods evaluate policy interventions in aggregate time series. Canonical references: Angrist & Pischke, *Mostly Harmless Econometrics* (2009); Card & Krueger (1994) on minimum wage; Abadie, Diamond & Hainmueller (2010) on synthetic control.

## 2. Sociology, Demography, and Survey Methodology

**Survey research.** Probability sampling frames; stratified, cluster, and multistage designs; weighting and calibration; nonresponse adjustment; mode effects (web, phone, in-person); the Total Survey Error framework (Groves et al. 2009); official statistics — census, labor force surveys, household surveys — require design-based inference at national scale. Nonprobability samples from opt-in panels require model-based adjustment — propensity-score weighting to benchmark populations (Valliant & Dever 2011), calibration to known margins, and Bayesian hierarchical models combining multiple sources. Canonical references: Lohr (2021); Groves, Fowler, Couper, Lepkowski, Singer & Tourangeau, *Survey Methodology* (2009); Särndal et al. (1992); Valliant & Dever (2011) on nonprobability sampling.

**Demography.** Population projection methods; life tables and mortality estimation; fertility models; migration estimation; small-area estimation for subnational populations (Fay–Herriot); indirect estimation for data-sparse populations (e.g., demographic and health surveys in low-income countries). Canonical references: Preston, Heuveline & Guillot, *Demography* (2001); Rao & Molina, *Small Area Estimation* (2015).

**Sociological statistics.** Status attainment models; multilevel models for individuals nested in neighborhoods and schools; social network analysis (see Part XIII); event-history analysis for life-course transitions; spatial analysis of urban inequality; status attainment and occupational mobility; cohort analysis and age-period-cohort models for demographic change; multilevel structural equation models for cross-national comparisons. Canonical references: Firebaugh, *Analyzing Social Settings* (1978); Snijders & Bosker, *Multilevel Analysis* (2012); Yang & Land (2013) on APC models.

**Official statistics and governance.** National accounts, consumer price indices, poverty measurement (headcount, poverty gap, multidimensional indices), inequality measures (Gini, Theil, Atkinson), census methodology, administrative data linkage, disclosure control (differential privacy for census — Dwork et al. 2015; Abowd et al. 2018 on census disclosure); statistical capacity building in low-income countries; poverty mapping with small-area estimation (Elbers, Lanjouw & Lanjouw 2003); targeting for social programs using proxy means tests. Canonical references: United Nations *System of National Accounts*; Sen, *On Economic Inequality* (1997); Elbers, Lanjouw & Lanjouw (2003, *Econometrica*) on poverty mapping.

## 3. Political Science and Public Opinion

**Public opinion polling.** Probability sampling; likely-voter models; weighting to population marginals; the 1936 Literary Digest failure vs 1936 Gallup success (cross-sectional vs probability sampling); 1948 Dewey-Truman polling failure; modern polling challenges — declining response rates, cell-phone-only households, nonprobability online panels (Ansolabehere & Schaffner 2015; Wang et al. 2015 on nonprobability adjustment); forecast combination of polls with fundamentals; tracking polls for campaign dynamics. Canonical references: Converse, *Survey Research in the United States* (1987); Pew Research methodological reports; Gelman (2009) on poll aggregation.

**Election forecasting and causal inference.** Election forecasts combine polls with fundamentals models; ecological inference for aggregate data (King 1997); regression discontinuity in close elections (Lee 2008); survey experiments for campaign effects. Canonical references: Gelman et al., *Data Analysis Using Regression and Multilevel/Hierarchical Models* (2007); King, *A Solution to the Ecological Inference Problem* (1997).

**Political methodology.** Spatial models of voting (Poole & Rosenthal 1985/1997); ideal-point estimation; roll-call analysis; text-as-data methods for legislative speech and manifestos; causal inference in political science (Imai & Kim 2021); ecological inference for aggregate data; multilevel models for survey data nested in geographic units; longitudinal models for panel surveys (e.g., ANES, ESS). Canonical references: Poole & Rosenthal, *Congress: A Political-Economic History of Roll Call Voting* (1997); Imai, *Quantitative Social Science Data Analysis* (2017).

**International relations and conflict.** Rare-event modeling for conflict onset; game-theoretic models of bargaining; statistical models of sanctions and trade flows; forecasting political instability; nowcasting conflict events from news and event data. Canonical references: Beck, King & Zeng (2000) on rare events in international conflict.

**Anthropology and linguistics.** Cultural evolution models phylogenetic trees for languages and technologies (Buchanan, Collard & O'Brien 2007); linguistic phylogenetics; anthropological demography from skeletal and archaeological data; ethnographic data analysis with qualitative and quantitative methods; computational linguistics statistics — n-gram models, word embeddings (Mikolov et al. 2013), topic models for text corpora. Canonical references: Mace & Holden (2005) on phylogenetic methods in anthropology; Jurafsky & Martin, *Speech and Language Processing* (2024).

## 4. Psychology and Psychometrics

**Psychometrics foundations.** Classical test theory (true score = observed − error; reliability, validity); item response theory — Rasch model, 2PL, 3PL, graded response — models item responses as functions of latent traits; factor analysis for test construction; structural equation models for latent constructs with measurement error (Jöreskog; Bollen 1989); differential item functioning; measurement invariance across groups; computerized adaptive testing; cognitive diagnostic models. Canonical references: Lord & Novick, *Statistical Theories of Mental Test Scores* (1968); Embretson & Reise (2000); van der Linden & Glas (eds.), *Computerized Adaptive Testing* (2000); Bollen (1989).

**Experimental psychology.** Signal detection theory (Green & Swets 1966); sequential sampling models — drift-diffusion (Ratcliff 1978), LBA (Brown & Heathcote 2008); hierarchical Bayesian fitting of cognitive models (Lee & Wagenmakers 2014); power analysis for replicated experiments; the replication crisis and registered reports (Open Science Collaboration 2015). Canonical references: Ratcliff & McKoon (2008); Wagenmakers et al. (2018) on Bayesian methods in psychology.

**Clinical and health psychology.** Latent variable models for psychopathology; ecological momentary assessment (EMA) with intensive longitudinal data; network models of psychopathology (Borsboom 2017); treatment outcome prediction. Canonical references: Borsboom (2017, *World Psychiatry*); Bolger & Laurenceau, *Intensive Longitudinal Models* (2013).

**Behavioral economics and neuroeconomics.** Prospect theory (Kahneman & Tversky 1979); bounded rationality; dual-process models; neuroimaging economics uses fMRI with multiple-comparison correction; experimental auctions and mechanism design evaluation; field experiments for nudges (Thaler & Sunstein 2008); structural estimation of dynamic discrete choice models (Rust 1987) — the econometric workhorse for dynamic decision problems; revealed preference and nonparametric identification (Varian 1982). Canonical references: Kahneman, *Thinking, Fast and Slow* (2011); Camerer, Loewenstein & Rabin (eds.), *Advances in Behavioral Economics* (2004); Rust (1987, *Econometrica*) on dynamic discrete choice; Varian (1982) on nonparametric demand analysis.

## 5. Education and Educational Measurement

**Educational assessment.** Standardized testing — NAEP, SAT, state assessments; item response theory for test construction and equating; computerized adaptive testing (GRE, GMAT); standard setting methods (Angoff, Bookmark); test fairness and differential item functioning. Canonical references: Kane & Mroch, *Evaluating Test Validity* (2012); Reckase, *Multidimensional Item Response Theory* (2009).

**School effectiveness and multilevel models.** Hierarchical linear models separate student, classroom, and school variance (Raudenbush & Bryk, *Hierarchical Linear Models*, 2002); value-added models for teacher evaluation (controversial — see Corcoran 2010); longitudinal growth models; propensity-score methods for program evaluation. Canonical references: Raudenbush & Bryk (2002); Kane & Staiger (2008) on value-added models.

**Learning analytics and educational data mining.** Digital learning platforms generate clickstream and process data; knowledge tracing models (BKT — Corbett & Anderson 1994; deep knowledge tracing Piech et al. 2015); learning curve analysis; automated essay scoring; recommender systems for education; learning-analytics dashboards for early warning; randomized experiments in education at scale (e.g., ASSISTments, IES studies). Canonical references: Romero & Ventura (2020) on educational data mining; Piech et al. (2015) on deep knowledge tracing.

## 6. Communication, Media, and Information Science

**Media effects and communication research.** Agenda-setting and framing studies use content analysis and survey experiments; media exposure effects face selection and reverse-causality problems; computational communication studies analyze social media text, networks, and diffusion at scale — a methodological frontier combining NLP with causal inference. Canonical references: Grimmer, Roberts & Stewart (2021) on text as data; Barberá (2020) on computational social science.

**Information science and bibliometrics.** Citation networks, h-index and impact metrics, co-authorship analysis, science-of-science mapping — the statistical study of research production itself; altmetrics and usage-based impact measures. Canonical references: Leydesdorff & Bornmann (2011) on scientometrics.

## 7. Causal Inference: The Credibility Revolution

The social sciences have been the primary laboratory for modern causal inference. Key developments: **potential outcomes framework** (Neyman 1923; Rubin 1974); **graphical causal models** (Pearl 1995/2000; Spirtes, Glymour & Scheines 2000); **identification strategies** — instrumental variables, regression discontinuity, difference-in-differences, synthetic control (Abadie, Diamond & Hainmueller 2010), matching and propensity scores (Rosenbaum & Rubin 1983), inverse-probability weighting (Horvitz & Thompson 1952), augmented IPW/double machine learning (Chernozhukov et al. 2018); **heterogeneous treatment effects** — causal forests (Wager & Athey 2018), BART (Chipman et al. 2010), meta-learners (Künzel et al. 2019); **transportability and generalizability** — transporting causal effects across populations (Bareinboim & Pearl 2016); **network interference** — spillover effects in social networks (Aronow & Samii 2017); **staggered adoption designs** — Callaway & Sant'Anna (2021) and Sun & Abraham (2021) on DiD with heterogeneous timing; **panel data and fixed effects** for unobserved confounding; **randomized encouragement designs** when full randomization is infeasible; **encouragement and encouragement-based instruments** in field experiments. Canonical references: Imbens & Rubin, *Causal Inference for Statistics, Social, and Biomedical Sciences* (2015); Hernán & Robins (2020); Pearl (2009); Angrist & Pischke (2009); Callaway & Sant'Anna (2021, *JoE*).

## 8. Cross-Cutting Themes

**Measurement is the central problem.** Social-science constructs — intelligence, political ideology, poverty, well-being — are latent; measurement models (factor analysis, IRT, structural equation models) make latent constructs operational; measurement invariance testing across groups is essential for fair comparison; construct validity (Cronbach & Meehl 1955) requires evidence that measures capture intended constructs; convergent and discriminant validity guide scale development; reliability is necessary but not sufficient for validity. Canonical references: Millsap, *Statistical Approaches to Measurement Invariance* (2011); Bollen (1989); Cronbach & Meehl (1955).

**Sampling is never neutral.** Who is sampled, how, and with what weights determines what can be inferred; nonresponse, coverage error, and mode effects are pervasive; the total survey error framework organizes error sources; probability sampling gives design-based unbiasedness but cannot fix coverage gaps — opt-in online panels and administrative data introduce selection that requires model-based correction. Canonical references: Groves et al. (2009); Gelman (2009) on nonprobability samples.

**Reflexivity and strategic behavior.** Economic agents respond to policy; survey respondents adjust answers; publication incentives distort the literature — the social sciences face feedback loops absent in natural sciences. Canonical references: Lucas critique (Lucas 1976) on policy evaluation.

**Privacy and governance.** Differential privacy (Dwork et al. 2006/2014) deployed in the 2020 US Census; disclosure limitation; data governance for social data; algorithmic fairness in social applications; audit studies and correspondence testing for discrimination measurement; randomized audit designs. Canonical references: Dwork & Roth (2014); Abowd et al. (2018); Bertrand & Mullainathan (2004) on field experiments for discrimination.

## 9. Domain Spotlights: Statistics in Action Across Social Sciences

**Economics: natural experiments and design-based identification.** Modern applied economics has shifted from structural modeling to design-based causal inference: difference-in-differences, regression discontinuity, instrumental variables, and synthetic control methods exploit quasi-experimental variation rather than modeling the full data-generating process. The statistical insight — that identification can come from research design rather than model assumptions — has been exported to medicine, political science, and policy evaluation. The credibility revolution (Angrist & Pischke 2010) is fundamentally a statistical revolution: it replaced "controlling for observables" with explicit identification strategies and transparent assumption statements. The econometricians' emphasis on robustness checks, placebo tests, and sensitivity analysis has raised the evidentiary bar across the social sciences.

**Survey methodology: the statistical infrastructure of social knowledge.** Large-scale social surveys (e.g., General Social Survey, European Social Survey, census) are among the most sophisticated statistical instruments ever built: probability sampling with known inclusion probabilities, calibration weighting, nonresponse adjustment, mode effects, and measurement-error modeling for sensitive topics. The statistical challenges are unique: unit nonresponse is often informative (people who refuse to answer differ systematically from respondents), measurement error is severe for self-reported behaviors, and the population itself is dynamic. Total survey error frameworks — decomposing error into sampling, nonresponse, measurement, and processing components — provide the conceptual structure that makes survey quality auditable.

**Psychometrics: latent variable modeling at scale.** Item response theory (IRT) models latent traits (ability, personality, attitudes) from item responses, providing individual-level measurement with known precision — a fundamentally different approach from classical test theory's sample-level reliability. Computerized adaptive testing (CAT) uses IRT to select items that maximize information at the examinee's current ability estimate, reducing test length by 50% while maintaining precision. IRT's influence extends beyond education: clinical outcome measurement (PROMIS), personality assessment, and large-scale attitude surveys all use IRT-based instruments. The statistical challenge is *measurement invariance* — ensuring the instrument measures the same construct across groups — which is a sophisticated hypothesis-testing problem in itself.

**Education: multilevel modeling and value-added assessment.** Educational data are inherently hierarchical: students within classrooms within schools within districts. Multilevel models (random effects for each level) separate within-group and between-group variation, enabling fair comparisons of teachers, schools, and programs. Value-added models attempt to isolate a teacher's contribution from student background — a statistically and politically fraught enterprise that illustrates the limits of statistical adjustment for selection. The education literature's emphasis on effect sizes, practical significance, and replication has influenced statistical practice broadly.

## 10. What Social Sciences Contributed Back to Statistics

**Potential outcomes and causal inference.** The potential-outcomes framework (Neyman 1923; Rubin 1974) — defining causal effects as contrasts of counterfactual outcomes under treatment and control — is the social sciences' greatest contribution to statistical methodology. It provides the formal language for causal inference across all domains, and its extensions (principal stratification, mediation analysis, interference) continue to develop. The framework's emphasis on the fundamental problem of causal inference (we can never observe both potential outcomes for the same unit) has clarified what is and is not learnable from observational data.

**Instrumental variables and quasi-experiments.** The IV framework — using an instrument correlated with treatment but not outcome to identify causal effects under unconfoundedness violations — was developed for economic problems (returns to education, price elasticity) but is now a standard tool across medicine, epidemiology, and political science. Regression discontinuity design (Thistlethwaite & Campbell 1960) exploits threshold-based assignment; difference-in-differences (Card & Krueger 1994) exploits panel data with treatment timing variation. These methods are statistical innovations driven by social-science problems.

**Small-area estimation and official statistics.** The need to produce reliable estimates for small geographic or demographic domains — where sample sizes are too small for direct estimation — drove the development of model-based small-area estimation (Fay–Herriot, Battese–Harter–Fuller), now standard in census and official statistics. The social sciences' emphasis on equity and representation has pushed statistics toward methods that serve marginalized populations — a normative contribution as important as the technical one.

## 11. Worked Examples: Statistical Methods Born in Social Science

**Regression and Galton's anthropometry.** Francis Galton's study of heredity — the relationship between parents' and children's heights — led to the discovery of regression to the mean and the development of linear regression. Galton's insight — that extreme values tend to be followed by less extreme values — was initially seen as evidence against heredity but was later understood as a statistical artifact of imperfect correlation. The regression line — the conditional expectation $E[Y|X]$ — became the foundational tool of statistical modeling, and its misuse (interpreting correlation as causation) remains a cautionary tale.

**ANOVA and Fisher's agricultural experiments.** Analysis of variance was developed by Fisher to analyze agricultural experiments with multiple factors. The need to partition total variation into components attributable to different sources — treatments, blocks, error — led to the decomposition $SS_{total} = SS_{treatment} + SS_{error}$ and the F-test for comparing variance components. ANOVA's logic — comparing between-group to within-group variation — underlies all experimental design and remains the workhorse of comparative studies.

**Chi-square and Pearson's goodness-of-fit.** Karl Pearson's chi-square test — comparing observed frequencies to expected frequencies under a model — was developed for testing Mendelian inheritance ratios but is now used across all domains for categorical data analysis. The test statistic $\chi^2 = \sum (O_i - E_i)^2/E_i$ has an asymptotic chi-square distribution under $H_0$, and its derivation requires careful attention to the expected frequencies (which may depend on estimated parameters). Pearson's work exemplifies how statistical tests emerge from specific scientific questions and then generalize.

**Logistic regression and case-control studies.** The need to analyze binary outcomes — disease/no disease, pass/fail — in case-control studies led to logistic regression, which models the log-odds of the outcome as a linear function of predictors. The method was developed for epidemiological applications but is now used across social sciences (voting behavior, educational attainment), medicine (diagnosis), and marketing (purchase prediction). The odds ratio — the exponential of the logistic coefficient — became the standard measure of association for case-control studies, and its interpretation requires careful attention to the study design.

## 12. The Statistical Culture of Social Science

**The norm of causal explanation.** Social sciences demand causal explanations, not just prediction: "what causes poverty?" "what effect does education have on earnings?" This demand drove the development of causal inference methods — potential outcomes, instrumental variables, regression discontinuity — that are now standard across all domains. The statistical implication: social-science inference must confront confounding that cannot be randomized away, requiring methods that explicitly model the causal structure rather than just the statistical association.

**The role of measurement.** Social-science constructs — intelligence, happiness, political ideology, social capital — are latent and difficult to measure. Psychometrics, survey methodology, and latent variable modeling provide the statistical tools, but the fundamental challenge remains: how to measure abstract concepts with enough precision and validity to support inference. The statistical response — IRT, SEM, measurement-error models — is sophisticated, but the construct validity problem is ultimately a substantive, not statistical, question.

**The challenge of human behavior.** Human behavior is strategic, reflexive, and context-dependent: people respond to being studied, anticipate policy changes, and adapt to new information. This violates the stable-unit-treatment-value assumption underlying most causal inference, requiring methods for interference, spillover effects, and general equilibrium. The statistical implication: social-science inference must account for the fact that the data-generating process is itself affected by the inference — a reflexivity that natural sciences rarely face.

## 13. Emerging Frontiers in Social-Science Statistics

**Algorithmic decision-making and statistical governance.** Statistical models increasingly make or inform decisions about people — credit scoring, hiring algorithms, content moderation, criminal-risk assessment. The statistical challenge is that these decisions have distributional consequences: a model optimized for accuracy may produce discriminatory outcomes across protected groups. The emerging field of *algorithmic fairness* treats fairness as a statistical constraint — equalized odds, demographic parity, calibration across groups — but the mathematical relationships between these criteria (they are generally incompatible, per Kleinberg et al. 2016) mean that fairness requires normative choices, not just technical fixes. The open problem is developing statistical methods that are both accurate and fair — and making the trade-offs explicit.

**Causal inference in networked social systems.** Social phenomena propagate through networks — information, behavior, and influence spread along ties. Standard causal inference assumes independent units; network interference violates this, as one unit's treatment affects others' outcomes. Recent work on *causal inference under interference* (Hudgens & Halloran; Aronow & Samii) develops estimators for direct, indirect, and total effects in networked settings, but the theory is incomplete — identifying interference structure, handling unknown networks, and scaling to large graphs are open problems. This is a genuinely new frontier at the intersection of causal inference, network statistics, and social science.

**The statistical study of science itself.** Bibliometrics, citation analysis, and research-evaluation metrics (h-index, impact factors) are statistical constructs applied to scientific output. The statistical challenge is that these metrics are gameable (Goodhart's law), culturally biased (favoring certain fields and publication types), and often misused (evaluating individuals by journal prestige). The open problem is developing better statistical measures of scientific quality — and understanding the incentive effects of measurement itself.

## Conclusion / Synthesis

The social sciences stress-test statistics at its philosophical limits: measurement is indirect, behavior is strategic, causal identification confronts confounding that cannot be randomized away, and the data-generating process is reflexive. The credibility revolution — potential outcomes, graphical models, modern identification strategies, machine-learning causal methods — is the social sciences' major contribution back to statistics, and it has been exported to medicine, economics, and policy evaluation worldwide. This chapter has mapped the domains; Part XVIII domain chapters treat the applications in depth, and Part XXX identifies the open frontiers in causal transportability, network interference, and the statistical foundations of algorithmic decision-making in social systems.

## Cross-References

- Chapter 115 (Statistics and Social Sciences; STAT-29-115)
- Part XVIII "Domain Statistical Sciences" (STAT-18-xxx range)
- Chapter 33–36 (Experimental Design/Causal; STAT-09-033 … 036)
- Chapter 73–76 (Missing Data/Measurement; STAT-19-073 … 076)
- Chapter 57–60 (Statistical Learning; STAT-15-057 … 060)

## References / Further Reading

- Wooldridge, J. M. (2010). *Econometric Analysis of Cross Section and Panel Data*, 2nd ed. MIT Press.
- Imbens, G. W., Rubin, D. B. (2015). *Causal Inference for Statistics, Social, and Biomedical Sciences*. Cambridge.
- Hernán, M. A., Robins, J. M. (2020). *Causal Inference: What If*. Chapman & Hall/CRC.
- Pearl, J. (2009). *Causality*, 2nd ed. Cambridge.
- Angrist, J. D., Pischke, J.-S. (2009). *Mostly Harmless Econometrics*. Princeton.
- Groves, R. M., et al. (2009). *Survey Methodology*, 2nd ed. Wiley.
- Lohr, S. L. (2021). *Sampling: Design and Analysis*, 3rd ed. CRC.
- Embretson, S. E., Reise, S. P. (2000). *Item Response Theory for Psychologists*. Erlbaum.
- Raudenbush, S. W., Bryk, A. S. (2002). *Hierarchical Linear Models*, 2nd ed. Sage.
- Angrist, J. D., Imbens, G. W., Rubin, D. B. (1996). Identification of causal effects using instrumental variables. *JASA* 91, 444–455.
