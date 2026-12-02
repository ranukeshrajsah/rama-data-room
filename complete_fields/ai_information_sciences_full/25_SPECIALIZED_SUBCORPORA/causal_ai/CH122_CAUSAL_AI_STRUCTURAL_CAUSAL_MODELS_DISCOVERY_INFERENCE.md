---
domain_id: AIIS-25-122
title: Causal AI — Causal Discovery, Inference and Structural Causal Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [causal AI, causal inference, structural causal models, causal discovery, interventions, counterfactuals, do-calculus, invariant causal prediction]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/causal_ai/CH122_CAUSAL_AI_STRUCTURAL_CAUSAL_MODELS_DISCOVERY_INFERENCE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Causal AI — Causal Discovery, Inference and Structural Causal Models

## Abstract

Causal AI is the subfield of artificial intelligence that equips learning systems with explicit models of cause and effect rather than relying solely on statistical association. It draws on two complementary traditions: the *structural causal model* (SCM) framework of Pearl and collaborators — directed acyclic graphs, the do-calculus, and counterfactual semantics — and the *potential outcomes* framework of Rubin and Neyman for observational causal inference. Within machine learning, causal methods address problems that association-based learning cannot: distinguishing correlation from causation under confounding, estimating the effect of interventions, generalizing across environments, and supporting counterfactual reasoning. Key components include causal discovery algorithms (constraint-based, score-based and continuous-optimization approaches such as PC, GES, NOTEARS and LiNGAM), causal effect estimation (propensity methods, doubly robust estimators, causal forests, double/debiased machine learning), invariant causal prediction, causal representation learning, and the integration of causal reasoning with deep learning and LLMs. The evidence base is [ESTABLISHED] for theory and classical methods; causal discovery at scale and causal representation learning remain [EMERGING]; whether deep-learned causal representations capture true causal structure is [CONTESTED]. This chapter surveys the field's foundations, algorithms, applications and open problems.

## Keywords

causal AI, causal inference, structural causal models, causal discovery, interventions, counterfactuals, do-calculus, confounding, invariant prediction

## 1. Motivation: Why Association Is Not Enough

Machine learning's dominant paradigm — empirical risk minimization over observational data — learns $P(Y \mid X)$, a conditional distribution that conflates causal effects with spurious correlations [ESTABLISHED]. Classic failure examples illustrate the stakes: models that predict pneumonia risk from hospital identifiers, credit models that learn zip-code proxies for race, and reinforcement learners that exploit simulator glitches rather than the intended task [ESTABLISHED]. The fundamental problem is confounding: a variable $Z$ that influences both treatment $T$ and outcome $Y$ induces an association between $T$ and $Y$ that does not reflect the causal effect of $T$ on $Y$. Without assumptions about the data-generating process, no algorithm can distinguish $T \to Y$ from $T \leftarrow Z \to Y$ — this is the *fundamental problem of causal inference* [ESTABLISHED].

Causal AI's premise is that by encoding causal assumptions — via directed graphs, invariance conditions, or intervention data — one can identify effects that pure association cannot. This is increasingly practical because modern systems face exactly these failures: distribution shift, shortcut learning, unfair discrimination and unanswerable "what if" questions [ESTABLISHED]. The subfield bridges statistics (causal inference), computer science (causal discovery algorithms), and machine learning (causal regularization, domain generalization) [ESTABLISHED].

## 2. The Structural Causal Model Framework

Pearl's structural causal model (SCM) represents the data-generating process as a set of structural equations

$$X_i = f_i(\mathrm{PA}_i, U_i),$$

where $\mathrm{PA}_i$ are the parents of variable $X_i$ in a directed acyclic graph (DAG) $\mathcal{G}$, $U_i$ are exogenous noise variables, and $f_i$ are mechanisms. The DAG encodes assumed causal structure; the SCM supports three levels of the *causal hierarchy* (Pearl, 2018): (1) association — $P(Y \mid X)$; (2) intervention — $P(Y \mid do(T=t))$, the distribution under a forced intervention; and (3) counterfactuals — $P(Y_{T=t} \mid X, Y_{T=t'})$, statements about what would have happened under different treatment for the same unit [ESTABLISHED].

Interventions are formalized by the $do$-operator: $do(T=t)$ replaces the equation for $T$ with the constant $t$, severing incoming arrows. The *do-calculus* (Pearl, 1995) provides three rules for transforming interventional expressions into observational ones, enabling identification of causal effects from passive data under graph-based assumptions. The *back-door criterion* and *front-door criterion* give graphical conditions under which $P(Y \mid do(T))$ is identifiable [ESTABLISHED]. Counterfactuals require the full SCM (or at least abduction–action–prediction semantics): infer exogenous variables from observed data, apply the intervention, and re-evaluate — the three-step *abduction–action–prediction* algorithm [ESTABLISHED].

Two extensions deserve note. *Mediation analysis* decomposes total effects into natural direct and indirect effects through intermediate variables, using nested counterfactuals — feasible under sequential ignorability assumptions but sensitive to unmeasured confounding of the mediator–outcome relation [ESTABLISHED]. *Transportability* and *external validity* ask whether a causal effect estimated in one population or environment transports to another, formalized via selection diagrams and requiring assumptions about which mechanisms are invariant [ESTABLISHED]. *Causal fairness* (Section 6) is another application: counterfactual fairness asks whether a decision would change under a counterfactual protected attribute, which requires a causal model of how protected attributes relate to other features [ESTABLISHED].

An alternative and complementary framework is Rubin's *potential outcomes*: each unit has potential outcomes $Y(1), Y(0)$ for treatment levels, the observed outcome is $Y = T \cdot Y(1) + (1-T) \cdot Y(0)$, and causal effects are contrasts such as the average treatment effect $\tau = \mathbb{E}[Y(1) - Y(0)]$. The fundamental problem — only one potential outcome is ever observed per unit — is addressed by ignorability/unconfoundedness assumptions and propensity-score or outcome-regression methods [ESTABLISHED]. The two frameworks are largely equivalent in expressive power for many problems, though SCMs extend more naturally to counterfactuals, mediation and multi-step interventions [ESTABLISHED; CONTESTED on which is "better"].

## 3. Causal Discovery: Learning Structure from Data

Causal discovery asks which DAGs are consistent with observed data. *Constraint-based* methods test conditional independencies implied by the graph: the PC algorithm (Spirtes and Glymour, 1991) skeletonizes the graph via independence tests and orients edges using v-structures and Meek rules, recovering the DAG up to its Markov equivalence class under the causal sufficiency assumption [ESTABLISHED]. FCI (Spirtes, Meek and Richardson, 1995) relaxes causal sufficiency to allow latent confounders, outputting a PAG (partial ancestral graph). *Score-based* methods search the space of DAGs maximizing a penalized likelihood — GES (Chickering, 2002) uses greedy equivalence search; exact methods exist for small graphs but are NP-hard in general [ESTABLISHED].

*Continuous-optimization* methods reformulate the acyclicity constraint: NOTEARS (Zheng et al., 2018) replaces the combinatorial constraint with a smooth equality $h(W) = \mathrm{tr}(e^{W \circ W}) - d = 0$ on the weighted adjacency matrix, enabling gradient-based structure learning; DAG-GNN, GOLEM and related variants extend this to nonlinear models [EMERGING]. *Functional* methods assume specific SCM forms: LiNGAM (Shimizu et al., 2006) identifies linear non-Gaussian acyclic models via independent component analysis, exploiting non-Gaussianity to orient edges beyond the Markov class [ESTABLISHED]. *Score-based* differentiable methods like DCDI (Brouillard et al., 2020) combine continuous optimization with discrete constraints.

Key [CONTESTED] issues: discovery is generally only possible up to Markov equivalence without additional assumptions; finite-sample independence tests are unreliable in high dimensions; latent confounders, selection bias and feedback loops violate standard assumptions; and scaling to hundreds of variables remains hard [ESTABLISHED]. The field increasingly embraces *interventional* and *multi-environment* data for identifiability [EMERGING].

## 4. Causal Effect Estimation and Causal Machine Learning

Once structure or assumptions are fixed, effect estimation is a statistical problem. Classical approaches include outcome regression, inverse-propensity weighting (IPW), and doubly robust estimators (AIPW) that combine both for robustness to either model being wrong [ESTABLISHED]. Modern causal ML provides flexible learners: *causal forests* (Wager and Athey, 2018; Athey, Tibshirani and Wager, 2019) estimate heterogeneous treatment effects via generalized random forests; *double/debiased machine learning* (Chernozhukov et al., 2018) uses Neyman-orthogonal scores to debias ML-based nuisance estimates; meta-learners (S-, T-, X-, R-learners; Künzel et al., 2019) decompose effect estimation into regression tasks [ESTABLISHED].

Deep learning extends this: TARNet, CFR (Yao et al., 2018) and Dragonnet (Shi, Blei and Veitch, 2019) learn balanced representations for treatment-effect estimation; GANITE and related generative approaches model counterfactual outcomes; targeted learning (van der Laan and Rose, 2011) provides a general framework for efficient estimation with ML nuisance functions [ESTABLISHED]. In reinforcement learning, causal methods address confounded offline RL, reward hacking and credit assignment — e.g., causal RL and counterfactual data augmentation [EMERGING].

For time-series and dynamical systems, *PCMCI* (Runge et al., 2019) and related methods discover lagged causal graphs in high-dimensional time series, widely used in climate and neuroscience [ESTABLISHED]. Granger causality, while popular, is distinct from structural causality and can mislead under latent confounding [ESTABLISHED caution].

## 5. Invariance, Generalization and Causal Representation Learning

A major ML motivation for causality is *out-of-distribution* and *domain* generalization. The *invariant causal prediction* (ICP) framework (Peters, Bühlmann and Meinshausen, 2016) posits that causal features are those whose conditional distribution $P(Y \mid X_S)$ remains invariant across environments; identifying the invariant set allows robust prediction under shift [ESTABLISHED]. Follow-ups include anchor regression (Rothenhäusler et al., 2021) and nonlinear ICP variants [EMERGING].

*Causal representation learning* (CRL) asks whether high-dimensional observations (pixels, text) can be mapped to latent variables corresponding to the true causal factors — the subject of Schölkopf et al.'s (2021) position paper arguing that independent component analysis assumptions are insufficient and that interventions or temporal structure are needed for identifiability [EMERGING]. Recent work on *causal disentanglement* and *object-centric* representations shows partial progress, but identifiability guarantees remain limited to specific model classes [EMERGING; CONTESTED]. The connection between causality and foundation models — whether LLMs internally represent causal structure — is an active [EMERGING] question; early probing studies find mixed evidence [CONTESTED].

## 6. Causal AI for Fairness, Explainability and Safety

Causal fairness reframes discrimination: rather than forbidding use of protected attributes, it identifies and blocks *causal pathways* from protected attributes to outcomes (e.g., the "causal fairness" approach of Kusner et al., 2017, using counterfactual fairness) [ESTABLISHED]. This connects to XAI: counterfactual explanations are inherently causal queries — "what if this feature had been different?" — and causal explanations (e.g., "the decision was caused by feature X through pathway Y") provide more faithful rationales than associational attributions [EMERGING; Chapter on Explainable AI; AIIS-25-121]. In safety, causal reasoning supports *reward hacking* detection (does the agent optimize the intended objective or a proxy?), robust RL under confounded rewards, and *causal oversight* of learned agents [EMERGING]. Causal methods also inform dataset auditing: identifying spurious correlations and shortcut features before deployment [ESTABLISHED].

## 7. Applications and Evidence of Impact

Causal methods are deployed in several high-value settings [ESTABLISHED]. In medicine and epidemiology, causal inference underpins evidence synthesis (target trial emulation, Hernán and Robins, 2016) and is increasingly used with ML for heterogeneous treatment effects in clinical trials and observational studies. In technology companies, uplift modeling (estimating the causal effect of marketing interventions) is a mature application of causal ML. In economics, causal forests and DML have become standard tools for policy evaluation. In climate science, PCMCI and causal discovery methods analyze teleconnections; in neuroscience, causal connectivity methods are contested but widely used [CONTESTED]. In fairness and recourse, causal counterfactuals inform "actionable" explanations [EMERGING]. Evidence of *causal discovery* succeeding on real-world high-dimensional data remains limited — most successes are on simulated or moderate-dimensional benchmarks [ESTABLISHED].

## 8. Limitations, Assumptions and Failure Modes

Causal methods inherit strong assumptions that are often unverifiable: causal sufficiency (no latent confounders), correct functional form (linearity, additivity, specific noise distributions), faithfulness (no exact cancellations), and correct specification of the graph [ESTABLISHED]. Violations produce silently wrong answers — worse than association, which at least estimates something defined [ESTABLISHED]. Finite-sample performance of independence tests degrades in high dimensions; discovery algorithms are sensitive to test choice and significance thresholds [ESTABLISHED]. Deep causal models add optimization and representation-learning failure modes: learned graphs may reflect inductive biases rather than true structure [CONTESTED]. The gap between *identifiability in principle* and *reliable estimation in practice* is the field's central tension [ESTABLISHED].

## 9. Algorithmic Details and Pseudocode

Constraint-based discovery (PC) proceeds in phases: (1) estimate the skeleton by testing marginal and conditional independencies $X_i \perp X_j \mid S$ for conditioning sets $S$ up to a bound on size; (2) orient v-structures — unshielded triples $X_i - X_k - X_j$ where $X_i \perp X_j$ marginally but not given $X_k$ imply $X_i \to X_k \leftarrow X_j$; (3) apply Meek's rules to propagate orientations without creating new v-structures or cycles; (4) output the completed PDAG representing the Markov equivalence class [ESTABLISHED]. Complexity is polynomial in the number of variables for bounded conditioning-set size but exponential worst-case in graph density and conditioning-set cardinality; in practice, independence-test reliability dominates [ESTABLISHED].

NOTEARS minimizes a least-squares loss subject to the smooth acyclicity constraint:

$$\min_{W} \; \frac{1}{2n}\|X - XW\|_F^2 + \lambda \|W\|_1 \quad \text{s.t.} \quad h(W) = \mathrm{tr}\!\left(e^{W \circ W}\right) - d = 0,$$

where $W$ is the weighted adjacency matrix, the $\ell_1$ penalty induces sparsity, and $h(W)=0$ iff $W$ is acyclic [ESTABLISHED]. The constraint is enforced via augmented Lagrangian or augmented Lagrangian-style penalties; NOTEARS assumes linear Gaussian SEMs, with NOTEARS-ML and nonlinear extensions following [EMERGING].

For effect estimation, the augmented IPW (AIPW) estimator for the average treatment effect combines outcome regression $\hat{m}(x,t) = \mathbb{E}[Y \mid X=x, T=t]$ and propensity $\hat{e}(x) = P(T=1 \mid X=x)$:

$$\hat{\tau}_{\mathrm{AIPW}} = \frac{1}{n}\sum_i \left[ \hat{m}(x_i,1) - \hat{m}(x_i,0) + \frac{T_i}{\hat{e}(x_i)}(Y_i - \hat{m}(x_i,1)) - \frac{1- T_i}{1-\hat{e}(x_i)}(Y_i - \hat{m}(x_i,0)) \right],$$

which is doubly robust: consistent if either nuisance model is correct [ESTABLISHED]. Doubly robust learners such as targeted maximum likelihood estimation (TMLE; van der Laan and Rubin, 2006) update initial estimates to solve the efficient influence curve equation, improving finite-sample behavior [ESTABLISHED].

## 10. Benchmarks, Evaluation and Tooling

Causal discovery is evaluated on synthetic benchmarks (e.g., the CauseMe suite, linear/nonlinear SEMs with known ground truth), semi-synthetic data (real covariates with simulated outcomes, as in ACIC and IBM Causal Inference Benchmarks), and a small number of real-world datasets where effects are approximately known (e.g., the Infant Health and Development Program, Lalonde dataset, smoking–health debates) [ESTABLISHED]. Standard metrics include structural Hamming distance, SHD to the true DAG or its Markov equivalence class, and edge F1; for effect estimation, RMSE of CATE, PEHE (precision in estimating heterogeneous effects) and policy risk [ESTABLISHED]. A persistent critique is that synthetic benchmarks with known DAGs may not reflect real-data complexity, and that many published discovery results would not survive latent confounders or nonstationarity [CONTESTED].

Open-source tooling includes `causal-learn` (Python, implementing PC, FCI, GES, NOTEARS variants), `dowhy` (EconML/DoWhy for effect estimation), `econml` (heterogeneous effects), `tigramite` (PCMCI for time series), and `pgmpy` for probabilistic graphical models [ESTABLISHED]. Industrial adoption is growing in tech (uplift modeling, marketplace experimentation) and science, though causal discovery specifically is less deployed than effect estimation [ESTABLISHED].

## 11. Open Problems and Research Agenda

Open problems include: scaling causal discovery to thousands of variables with latent confounders; causal discovery from interventional and multi-environment data at scale; identifiability of causal representations from raw observations; causal reasoning in LLMs (do models truly support interventions, or only pattern-match causal language?); combining causal and symbolic reasoning in neuro-symbolic systems (Chapter on Neuro-symbolic AI; AIIS-25-127); causal benchmarks that distinguish real causal reasoning from associational shortcuts; and causal RL for safe agentic systems (Chapter on Agentic AI; AIIS-25-128). A further [HYPOTHESIS] frontier is *causal foundation models* — pretrained systems with explicit causal world models supporting counterfactual simulation, analogous to world models in robotics [EMERGING]. Two cross-cutting challenges deserve emphasis. First, *benchmark realism*: the field needs benchmarks drawn from real observational data with known effects — currently scarce because randomized ground truth is expensive — to distinguish genuine causal reasoning from test-set overfitting [EMERGING]. Second, *uncertainty quantification*: causal estimates should carry calibrated uncertainty reflecting both statistical noise and structural-assumption uncertainty; most current methods report only the former, understating epistemic risk [EMERGING]. A third is *human–causal-AI interaction*: systems that present causal graphs and allow stakeholders to interrogate assumptions — aligning with XAI principles — rather than outputting opaque point estimates [EMERGING].

## 12. Causal AI in the Age of Foundation Models

Foundation models create both opportunities and confounders for causal AI [EMERGING]. On one hand, LLMs encode vast causal knowledge acquired from text — they answer interventional queries plausibly, generate causal diagrams, and can serve as components in causal discovery pipelines (e.g., extracting causal structure from literature or generating candidate confounders) [EMERGING]. On the other hand, their causal reasoning is unverified: studies probing LLMs on causal questions find they can be fooled by wording, can endorse non-causal associations, and their internal representations of causality are poorly understood [CONTESTED]. There is active research on (a) *causal prompting* — eliciting structured causal reasoning through careful prompting; (b) *causal finetuning* — training models on synthetic interventional data to improve causal judgment; (c) *causal agents* — systems that use LLMs for causal discovery, experiment design and hypothesis generation; and (d) *verifying* LLM causal claims against SCMs or experimental data [EMERGING]. The scientific-AI literature increasingly treats LLMs as hypothesis generators whose causal claims must be validated by downstream experimentation (see Scientific AI chapter; AIIS-25-126) [EMERGING]. Whether LLMs can be made to reason causally *reliably* — rather than rhetorically — is an open [HYPOTHESIS].

## 13. Relation to Other Corpus Areas

Causal AI intersects Division 4 (specialized ML paradigms include causal ML, Chapter 20; AIIS-04-020), Division 9 (knowledge representation and probabilistic reasoning, Chapters 46–50), Division 21 (evaluation, robustness and safety), and the Trustworthy AI subcorpus (fairness and accountability, AIIS-25-123). Its methods feed XAI (counterfactual explanations), agentic systems (causal planning and credit assignment), and scientific AI (causal discovery in genomics, climate and economics) (AIIS-25-126).

## 14. Practical Deployment Considerations

Deploying causal methods requires discipline absent from typical predictive pipelines [ESTABLISHED]. *Assumption elicitation* — documenting why causal sufficiency, functional forms or invariance conditions are believed — should be as routine as documenting model architectures. *Sensitivity analysis* is essential: because identification often hinges on untestable assumptions, reporting how estimates change under plausible violations (e.g., unmeasured confounding bounds, via tools such as E-values or sensitivity parameters) is best practice [EMERGING]. *Interventional data* — randomized experiments, natural experiments, instrumental variables, regression discontinuities — remains the gold standard for validating observational causal claims, and causal discovery should prioritize collecting such data where feasible [ESTABLISHED]. *Temporal ordering* provides cheap causal information (causes precede effects) that should constrain discovery [ESTABLISHED]. Finally, *communication* matters: causal graphs and effect estimates are more interpretable to domain experts than black-box predictors, making stakeholder involvement in assumption specification both possible and necessary [EMERGING].

## Conclusion / Synthesis

Causal AI supplies the conceptual machinery — interventions, counterfactuals, invariance — that association-based learning lacks, and its methods are increasingly practical for effect estimation and domain generalization. The [ESTABLISHED] core is the SCM/potential-outcomes theory and classical estimators; the [EMERGING] frontier is scalable discovery, deep causal representations and integration with foundation models; the [CONTESTED] question is whether learned causal structure from high-dimensional data reflects true mechanisms or sophisticated shortcuts. For the corpus, causal AI is foundational to trustworthy deployment, explainability and robust autonomous systems.

## Cross-References

- Chapter 20 (Specialized Learning Paradigms; AIIS-04-020) — causal ML and domain adaptation
- Chapter 49 (Reasoning Methods; AIIS-09-049) — probabilistic and causal reasoning
- Chapter 50 (Uncertainty, Knowledge Acquisition and Explanation; AIIS-09-050) — probabilistic graphical models
- Chapter 93 (Human–AI Interaction; AIIS-19-093) — explanation and recourse interfaces
- Chapter 121 (Explainable AI; AIIS-25-121) — counterfactual and causal explanations
- Chapter 123 (Trustworthy AI; AIIS-25-123) — fairness, robustness and accountability
- Chapter 128 (Agentic AI; AIIS-25-128) — causal planning and credit assignment

## References / Further Reading

- Pearl, J. (2000). *Causality: Models, Reasoning, and Inference*. Cambridge University Press.
- Pearl, J. (2009). *Causality* (2nd ed.). Cambridge University Press.
- Pearl, J. (2018). "Theoretical implications of recent advances in causal inference." *Annual Review of Statistics and Its Application*, 5, 29–55.
- Peters, J., Janzing, D. & Schölkopf, B. (2017). *Elements of Causal Inference*. MIT Press.
- Spirtes, P., Glymour, C. & Scheines, R. (2000). *Causation, Prediction, and Search* (2nd ed.). MIT Press.
- Spirtes, P., Meek, C. & Richardson, T. (1995). "Using d-separation to identify causal structure." UAI 1995.
- Chickering, D. M. (2002). "Optimal structure identification with greedy search." JMLR 3, 507–554.
- Zheng, X. et al. (2018). "DAGs with NO TEARS: Continuous optimization for structure learning." NeurIPS 2018.
- Shimizu, S. et al. (2006). "A linear non-Gaussian acyclic model for causal discovery." JMLR 7, 2003–2030.
- Runge, J. et al. (2019). "Detecting and quantifying causal associations in large nonlinear time series datasets." Science Advances 5(11), eaau4996.
- Peters, J., Bühlmann, P. & Meinshausen, N. (2016). "Causal inference by using invariant prediction." J. R. Stat. Soc. B 78(5), 947–1012.
- Schölkopf, B. et al. (2021). "Towards causal representation learning." Proc. IEEE 109(5), 612–634.
- Wager, S. & Athey, S. (2018). "Estimation and inference of heterogeneous treatment effects using random forests." JASA 113(523), 1228–1242.
- Chernozhukov, V. et al. (2018). "Double/debiased machine learning for treatment and structural parameters." Econometrics Journal 21(1), C1–C68.
- Künzel, S. R. et al. (2019). "Metalearners for estimating heterogeneous treatment effects." PNAS 116(10), 4156–4165.
- Yao, L. et al. (2018). "Representation learning for treatment effect estimation from observational data." NeurIPS 2018.
- Shi, C., Blei, D. & Veitch, V. (2019). "Adapting neural networks for the estimation of treatment effects." NeurIPS 2019.
- Kusner, M. J. et al. (2017). "Counterfactual fairness." NeurIPS 2017.
- Hernán, M. A. & Robins, J. M. (2016). *Causal Inference: What If*. Chapman & Hall/CRC.
