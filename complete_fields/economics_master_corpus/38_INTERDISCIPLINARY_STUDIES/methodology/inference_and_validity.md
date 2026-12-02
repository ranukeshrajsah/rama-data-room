---
title: "Inference, Validity, and the Credibility of Economic Evidence"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/38_INTERDISCIPLINARY_STUDIES/methodology/inference_and_validity.md
document_type: document
last_reviewed: 2026-11-30
---
# Inference, Validity, and the Credibility of Economic Evidence

*Methodology note — Economics Master Corpus, section 38_INTERDISCIPLINARY_STUDIES/methodology*

## 1. Validity: internal vs. external

**Internal validity** asks whether the estimated effect is causally identified within the study sample: is the design's identifying assumption satisfied, and does the estimator recover the estimand? **External validity** asks whether the finding generalizes — to other populations, time periods, treatment doses, and institutional settings. Shadish, Cook & Campbell (2002) systematized this taxonomy; in economics the tension is acute because identification strategies trade one for the other. Regression discontinuity has high internal validity (near-random assignment at the cutoff) but low external validity (estimates apply only near the threshold). Structural models promise high external validity through explicit counterfactuals but at the cost of unverifiable specification assumptions. Labor economists studying one training program cannot assume effects transfer to another; the modern literature increasingly reports effects across heterogeneous subgroups precisely because "the effect" is rarely a single number (Angrist & Pischke 2009).

**Statistical significance** vs. **economic significance** is a second, orthogonal distinction. A coefficient can be precisely estimated yet trivially small relative to the outcome's scale or policy stakes. Best practice reports effect sizes in interpretable units (percentage points, dollars, standard deviations), confidence intervals rather than only stars, and often minimum-detectable-effect power analyses. The American Economic Association's reporting guidelines and the Journal of Human Resources' replication standards reflect this shift.






## 2. The reproducibility crisis in economics

Economics faced a credibility reckoning roughly contemporaneous with psychology's. Key developments:

- **Camerer et al. (2016, *Science*)** replicated 18 experimental-economics studies from *Econometrica* and *AER*; about two-thirds of replications found statistically significant effects in the same direction, but effect sizes were on average about 66% of the originals — substantial inflation, consistent with publication bias and/or false positives.
- **Chang & Li (2015)** and subsequent meta-analyses of replications in economics found similar attenuation.
- **Brodeur, Lé, Robbins & Zylberberg (2016)** documented "starEconomics": papers reporting $p < 0.05$ results are disproportionately published, implying selective reporting.
- The **AER Data and Code Availability policy** (2019 onward) and journals' requirement to deposit data and code (AEA Data Editor) moved the field toward verifiable results.
- **Christensen & Miguel (2018)** reviewed credibility reforms and concluded economics was mid-transition — better than psychology, worse than medicine's trial-registration norms.

The structural causes are familiar: researcher degrees of freedom (choice of controls, sample restrictions, functional form, clustering), selective outcome reporting, and the file-drawer problem. Because most economic data are observational and non-experimental, there is no "lab notebook" of all specifications run — unlike registered clinical trials.

## 3. p-hacking and researcher degrees of freedom

Simmons, Nelson & Simonsohn (2011, "False-Positive Psychology") showed how undisclosed flexibility — testing multiple outcomes, optional stopping, covariate selection — inflates false-positive rates to over 30%. The same degrees of freedom exist in observational economics: choice of bandwidth in RD, number of pre-periods in event studies, fixed-effects structures, clustering level (Bertrand, Duflo & Mullainathan 2004 showed clustering matters enormously in panel DiD).

Remedies:
- **Specification curves** (Simonsohn, Simmons & Nelson 2020): report the distribution of estimates across all reasonable specifications rather than one.
- **Multiverse analysis** and **sample-splitting** (Dwork et al. 2015; Andrews, Kitagawa & McCloskey 2024 on valid post-selection inference).
- **Pre-analysis plans** and **pre-registration**: the AEA RCT Registry (founded 2013, now coordinated through the Open Science Framework) requires timing of data collection, hypotheses, and analysis plans for randomized trials. For observational work, OSF pre-registration and registered reports (journals committing to publish results regardless of outcome) are spreading, though slower in economics than in psychology.

## 4. Publication bias and meta-science

Publication bias — journals preferring significant, novel, theory-consistent findings — distorts the literature cumulatively. Diagnostics:

- **Funnel plots** and **Egger's regression test** for asymmetry.
- **PET-PEESE** meta-regression corrections (Stanley & Doucouliagos).
- **p-curve** analysis (Simonsohn, Nelson & Simmons 2014): tests whether the distribution of significant p-values is consistent with real effects vs. p-hacking.
- **Registered reports** remove the incentive to suppress nulls.

Economics-specific concern: the "credibility revolution" in applied micro (Angrist & Pischke's term for the shift to design-based identification) improved internal validity but created a new bias — designs that *can* identify causal effects are disproportionately studied, potentially skewing what we know about the world toward conveniently instrumentable questions.

## 5. Multiplicity and inference after selection

Running many tests inflates family-wise error. In economics this arises in event studies (dozens of leads/lags), subgroup analyses, and multiple outcomes. Approaches:

- **Multiple-testing corrections**: Bonferroni, Holm, and especially **Romano–Wolf stepdown** (2005, 2010) which respects dependence among test statistics and is the standard in applied micro.
- **False discovery rate** control (Benjamini–Hochberg) when the goal is screening many hypotheses.
- **Pre-specified primary outcomes** in trials and PAPs.
- **Heterogeneity-robust inference**: the recent econometrics literature (Armstrong & Kolesár; Cattaneo, Jansson & Ma) develops valid inference for RD and other designs under weaker assumptions.

## 6. Robustness as a genre

Modern applied papers include robustness sections almost ritualistically: alternative samples, alternative estimators, alternative clustering, placebo tests, falsification exercises. The deeper point (Leamer 1983's specification-search critique; Leamer's "honest" intervals) is that robustness is not a checklist but a statement about which assumptions the conclusions survive. The strongest papers make the *binding* assumption explicit and show what would overturn the result.

## 7. Reproducibility infrastructure

The practical toolkit now available:

- **Replication packages**: AEA requires code+data for published papers; *AEJ: Applied* and *AEJ: Economic Policy* publish registered replication studies.
- **OpenICPSR**, Harvard Dataverse, and journal repositories.
- **Version control** (git) for analysis code; **containerization** (Docker) for computational reproducibility.
- **Statcheck-style automated checks** of reported statistics against tables.
- Pre-registration via **OSF** and the **AEA RCT Registry**.

## 8. Confidence intervals, uncertainty communication, and the limits of stars

The move from null-hypothesis significance testing to interval estimation is the single most consequential inference reform. A 95% confidence interval communicates both precision and plausible range; a star communicates only whether $p<0.05$. Economists increasingly report: (a) confidence intervals for all main estimates; (b) standard errors clustered at the appropriate level (cluster-robust inference, Cameron & Miller 2015); (c) wild cluster bootstrap when clusters are few (Cameron, Gelbach & Miller 2008); (d) randomization inference where applicable; and (e) Bayesian credible intervals where the model supports them.

The interpretation matters: a confidence interval is not a statement about the probability that the true parameter lies inside it, but a statement about the procedure. Many applied papers still misinterpret intervals; the credibility revolution's next stage is better uncertainty *communication*, not just better computation.

## 9. Bayesian vs. frequentist inference in economics

The methodological debate continues. Frequentist design-based inference (the credibility revolution's dominant mode) emphasizes objectivity and design; Bayesian inference emphasizes coherent uncertainty propagation and the ability to incorporate prior information and hierarchical structure. In practice, the frontier is hybrid: Bayesian hierarchical models for partial pooling in panel and synthetic-control settings, empirical Bayes for shrinkage in many-treatment problems (e.g., hundreds of policies evaluated simultaneously), and Bayes factors for model comparison. The key insight (Imbens 2010, "Better LATE than Nothing"): Bayesian methods are most powerful when paired with strong identification — priors cannot rescue a design that lacks exogenous variation.

## 9. Statistical power and the economics of null results

Statistical power — the probability of detecting an effect that exists — is chronically low in economics because effects are small relative to noise and data are expensive. Low power interacts dangerously with publication bias: only the lucky significant results get published, so the published literature systematically overstates effect sizes (the "winner's curse" of empirical work). Two implications follow. First, **minimum detectable effect (MDE)** calculations should precede study design; a study that cannot detect economically meaningful effects is not worth running. Second, **precise null results are valuable**: a well-powered study that finds no effect provides more information than an underpowered study that finds significance. The credibility revolution has begun to reward null results in registered reports and replication studies, but the incentive structure still favors positive findings.

## 10. What "credible" looks like now

The post-credibility-revolution norm in applied economics: (1) a transparent design whose identifying assumption is stated and defended; (2) pre-specified or specification-curve analysis; (3) multiple-testing-aware inference; (4) public data and code; (5) honest reporting of economic significance alongside statistical significance; (6) sensitivity analyses bounding unobserved confounding. Papers failing these norms face desk rejection at top journals; the frontier is moving toward Bayesian and design-based reporting that makes uncertainty quantification explicit rather than binary significance claims.

The field's trajectory — from "trust the regression" to "show me the design" — mirrors medicine's evidence-based turn. The remaining open problems are incentive problems: null results are still less publishable, and the career returns to methodological hygiene are diffuse while the returns to novel findings are concentrated.
