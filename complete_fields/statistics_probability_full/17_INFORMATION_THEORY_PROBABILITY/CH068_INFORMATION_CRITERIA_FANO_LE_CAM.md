---
domain_id: STAT-17-068
title: Information Criteria, Fano's Inequality, and Le Cam's Theory — AIC, BIC, MML, and Information-Theoretic Lower Bounds on Inference
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p17b
keywords: [Akaike information criterion, BIC, minimum message length, Takeuchi information criterion, cross-validation, Fano inequality, Le Cam deficiency, statistical experiments, local asymptotic normality, minimax lower bounds, statistical distinguishability]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/17_INFORMATION_THEORY_PROBABILITY/CH068_INFORMATION_CRITERIA_FANO_LE_CAM.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Information Criteria, Fano's Inequality, and Le Cam's Theory — AIC, BIC, MML, and Information-Theoretic Lower Bounds on Inference

## Abstract

Chapter 66 established the basic lower-bound machinery (Fano's inequality, the Le Cam two-point method); this chapter develops the full information-theoretic apparatus of statistical inference in two directions. First, **model selection as information**: AIC derived from expected KL divergence rather than ad-hoc penalty, BIC from marginal-likelihood asymptotics, MML from two-part codes, Takeuchi's TIC correcting AIC under misspecification, and the deep equivalence between information criteria, cross-validation, and MDL-style prequential coding. Second, **the limits of distinguishability**: Fano's inequality as a converse theorem, Le Cam's theory of statistical experiments — deficiency, randomization, LAN limit experiments — and the information-theoretic lower bounds (mutual information, Fano-type, metric-entropy) that determine when estimation and testing are possible at all. The chapter closes with the connections to machine learning generalization and to channel coding, showing that the same entropy quantities govern both.

## Keywords
Akaike information criterion; Bayesian information criterion; minimum message length; Takeuchi information criterion; cross-validation; Fano inequality; Le Cam deficiency; statistical experiments; local asymptotic normality; minimax risk; metric entropy.

## 1. AIC: Model Selection as KL Minimization

Akaike's insight (1973) was to define model quality not by goodness-of-fit on the observed sample but by **expected KL divergence** to the true distribution. Let $p_0$ be the true density and $\hat p$ a candidate model (possibly misspecified). The expected log-likelihood ratio per observation is

$$E_{p_0}\left[\log \frac{p_0(X)}{\hat p(X)}\right] = D_{KL}(p_0 \| \hat p) + \text{const},$$

so the model minimizing KL risk is the best predictor. The **Akaike information criterion**

$$\mathrm{AIC} = -2\log L(\hat\theta_{MLE}) + 2k$$

(where $k$ = number of free parameters) is an *estimator* of $-2 \times$ (expected KL risk), derived by a Taylor expansion of the log-likelihood around the truth: the maximized log-likelihood overestimates the expected log-likelihood by approximately $k$ (one unit per parameter), and doubling gives the $2k$ penalty [ESTABLISHED].

The statistical content is subtle and often misread:

- **AIC is not consistent** in the classical sense — it does not select the true model with probability → 1 as $n \to \infty$; it selects the model with the best *predictive* KL, which may be a simpler approximation when the truth is complex or outside the candidate set [ESTABLISHED]. This is a feature for prediction, a bug for explanation.
- **The penalty $2k$ counts effective parameters**, not nominal ones — in regular models; under misspecification or nonregular models (mixtures, change-points) the penalty changes (Takeuchi 1976; below).
- **AIC is asymptotically equivalent to leave-one-out cross-validation** (Stone 1977; Shao 1993): both estimate the same KL risk. The equivalence is exact in the limit and explains why CV and AIC usually agree, while also explaining their disagreement in small samples or with dependent data [ESTABLISHED].

## 2. BIC, MML, and the Bayesian–Frequentist Divide

**BIC** (Schwarz 1978) arises from the Laplace approximation to the Bayesian marginal likelihood:

$$\log p(x^n \mid \mathcal M) = \log L(\hat\theta) - \frac{k}{2}\log n + O(1),$$

so $\mathrm{BIC} = -2\log L + k\log n$ approximates $-2\log$ (marginal likelihood) with a unit-information (or Jeffreys-type) prior. Unlike AIC, BIC is **consistent**: it selects the true model with probability → 1 when the truth is in the candidate set — at the cost of tending to underfit when the truth is complex or approximately represented [ESTABLISHED].

**MML** (Minimum Message Length; Wallace & Boulton 1968; Wallace & Freeman 1987) is the two-part-code criterion of Chapter 67 specialized: minimize $L(\theta) + L(x^n \mid \theta)$ where the parameter code uses a prior-based quantization. MML's parameter cost is not a fixed $k$ or $k\log n$ but the *actual* description length, including the cost of stating which prior/quantization — making it a true compression criterion rather than a penalty heuristic [ESTABLISHED].

**Takeuchi's TIC** (1976) corrects AIC under model misspecification. When $\hat\theta$ converges to the KL-projection $\theta^*$ rather than the truth, the asymptotic variance of the score changes: the correct penalty is

$$\mathrm{TIC} = -2\log L(\hat\theta) + 2\,\mathrm{tr}\!\left(I(\hat\theta)^{-1} J(\hat\theta)\right),$$

where $I$ = expected Fisher information and $J$ = variance of the score (the "bread" and "meat" of the sandwich covariance). Under correct specification $J = I$ and TIC reduces to AIC; under misspecification the trace term adjusts for the effective dimension — the same sandwich estimator that appears in robust standard errors (Huber–White) [ESTABLISHED].

**AICc** (Hurvich & Tsai 1989) adds a small-sample correction $+ \frac{2k(k+1)}{n-k-1}$ that is essential when $n$ is comparable to $k$ — the practical fix for AIC's optimism in small samples [ESTABLISHED].

## 3. Cross-Validation: The Empirical Mirror

The information criteria are *analytic approximations* to a more direct idea: estimate predictive KL by actually holding out data. **$K$-fold cross-validation** trains on $n - n/K$ points, evaluates log-loss on the held-out fold, and averages; **leave-one-out CV** is the $K = n$ limit. The connection:

- CV estimates $E[\text{predictive log-loss}]$ directly, with no asymptotic expansion; AIC/TIC/BIC are its large-sample surrogates.
- For dependent data (time series, spatial), random $K$-fold CV leaks information across the dependence boundary — blocked or forward-chaining CV is required; this is a case where the *criterion* is fine but the *estimation method* fails [ESTABLISHED].
- **AIC vs. CV disagreement** diagnoses model-class misspecification: if AIC (KL-optimal) and CV (predictive) disagree strongly, the model class is probably wrong for the data-generating process [ESTABLISHED].
- **The prequential connection.** The switch-code length of Chapter 67 — cumulative log-loss of sequential one-step-ahead predictions — is exactly an *online* form of cross-validation: each prediction uses only past data, making it immune to leakage by construction. The prequential code length is the finite-sample quantity that AIC/BIC asymptotically approximate [ESTABLISHED].

## 4. Fano's Inequality: A Converse Theorem

Fano's inequality (Chapter 66, Section 5) states, for estimating a discrete parameter $\Theta$ taking $M$ values from data $X$ with error probability $P_e$:

$$H(\Theta \mid X) \le H(P_e) + P_e \log(M-1).$$

Its role in statistics is as a **converse**: it converts an *upper* bound on available information into a *lower* bound on error. The operational form: to achieve $P_e \le \epsilon$ on $M$ equiprobable hypotheses, the data must supply mutual information

$$I(\Theta; X) \ge (1-\epsilon)\log M - h(\epsilon) \approx (1-\epsilon)\log M$$

for small $\epsilon$ — roughly one nat of information per nat of resolved uncertainty [ESTABLISHED].

Applications in inference:

- **Classification and community detection.** The Fano bound gives the information-theoretic threshold below which *no* algorithm can recover labels — the basis of the Kesten–Stigum / detectability thresholds in stochastic block models and of the sparse-PCA phase transitions [ESTABLISHED].
- **Multiple testing.** With $M$ hypotheses and family-wise error control, Fano-type bounds translate the number of true signals into the required information — connecting to the higher-criticism and FDR literature (Chapter 78 territory).
- **Channel coding duality.** Fano's inequality is the converse half of Shannon's channel coding theorem: reliable communication at rate $R$ requires $R < C$; the same inequality, read backward, says that if $I(X;Y)$ is too small relative to the message entropy, error must be large — the exact statement that *data processing cannot create information* [ESTABLISHED].

## 5. Le Cam's Theory: Experiments, Deficiency, and LAN

Chapter 66 gave the two-point method; Le Cam's full theory (Le Cam 1986; van der Vaart 1998) treats statistical inference as the comparison of **experiments** — pairs $(\Theta, \{P_\theta\})$ — and asks when one experiment is more informative than another.

- **Deficiency.** Experiment $\mathcal E_1$ is *at least as informative as* $\mathcal E_2$ (written $\mathcal E_2 \preceq \mathcal E_1$ or $\Delta(\mathcal E_2, \mathcal E_1) = 0$) if there exists a Markov kernel (randomization) $K$ such that $K P_{1,\theta} = P_{2,\theta}$ for all $\theta$ — i.e., experiment 2 can be simulated from experiment 1 by post-processing. The **deficiency** $\Delta(\mathcal E_1, \mathcal E_2)$ is the smallest total-variation distance achievable by such a kernel; $\Delta = 0$ means experiment 1 is sufficient for experiment 2 [ESTABLISHED].
- **The comparison theorem.** For any decision problem, the minimax risk under experiment 1 is no larger than under experiment 2 when $\mathcal E_2 \preceq \mathcal E_1$ — post-processing cannot improve risk, which is exactly the data-processing inequality at the level of experiments [ESTABLISHED].
- **LAN and limit experiments.** For regular parametric models, Le Cam's **local asymptotic normality** theorem says the experiment converges locally to a Gaussian shift experiment: under $P_{\theta_0 + h/\sqrt n}$, the log-likelihood ratio is asymptotically $N(-\tfrac12 h^T I h, h^T I h)$-distributed — a Gaussian experiment with Fisher information $I$ as its covariance. The LAN limit is *the* canonical experiment: all regular experiments are asymptotically equivalent to it, and minimax risks are computed exactly in the limit (Hajek–Le Cam convolution theorem, local asymptotic minimaxity) [ESTABLISHED].
- **Contiguity and testing.** Two sequences of experiments are *contiguous* if every event with probability → 0 under one also has probability → 0 under the other — the precise condition under which no test can separate them. Le Cam's third lemma relates contiguity to the likelihood-ratio limit experiment [ESTABLISHED].

The practical content: Le Cam's theory explains *why* asymptotic efficiency is well-defined (all regular estimators are compared to the same Gaussian limit), *why* nonparametric problems have slower rates (their LAN limit is non-Gaussian or nonexistent), and *when* two models are statistically indistinguishable (deficiency → 0) [ESTABLISHED].

## 6. Statistical Distinguishability and Information-Theoretic Lower Bounds

The unifying question: given data $X^n$ and a parameter space $\Theta$, when can we estimate $\theta$ to accuracy $\epsilon$? The lower-bound toolkit:

- **Metric entropy / packing.** Cover $\Theta$ with $\epsilon$-balls; if $M(\epsilon)$ is the packing number, Fano's inequality gives $P_e \ge 1 - \frac{I(\Theta;X^n) + h(P_e)}{\log M(\epsilon)}$ — estimation error is bounded below by the ratio of available information to the log of the number of distinguishable alternatives [ESTABLISHED].
- **Mutual information bounds.** For any channel $p(x|\theta)$, $I(\Theta;X^n) \le \sup_\theta D_{KL}(p_\theta^n \| p_{\theta_0}^n)$-type quantities; bounding this by the KL diameter of the model class gives the information budget for the whole problem — the basis of the Yang–Barron (1999) minimax-rate theory, which shows the MDL/Bayes redundancy *equals* the minimax estimation rate [ESTABLISHED].
- **Testing lower bounds.** For $H_0$ vs. $H_1$, the sum of errors is bounded below by the affinity/Hellinger affinity (Chapter 66); for composite hypotheses the bound is the least favorable pair — the pair minimizing distinguishability [ESTABLISHED].
- **The I-MMSE bridge.** For Gaussian channels, $\frac{d}{d\,\mathrm{snr}} I(X;\sqrt{\mathrm{snr}}X + Z) = \frac12 \mathrm{mmse}(\mathrm{snr})$ (Guo–Shamai–Verdú 2005) — the derivative of information equals half the minimum mean-square error. This exact identity converts information bounds into estimation bounds and vice versa, and is the sharpest known link between the two [ESTABLISHED].

## 7. Connections to Machine Learning and Coding Theory

The information-theoretic view unifies statistics, learning, and communication:

- **Generalization as compression.** A model that compresses the data (small two-part code, low prequential loss) generalizes; overfitting is precisely the failure to compress — the model memorizes noise rather than structure. The **Occam's razor** justification of regularization is MDL: the penalty term is the price of describing the model, and the "effective number of parameters" of Chapter 67/68's criteria is the code length [ESTABLISHED].
- **Channel coding = estimation.** Shannon's channel coding theorem says reliable communication is possible iff rate $<$ capacity; the estimation analogue is that consistent estimation is possible iff the information supplied exceeds the parameter entropy — Fano's inequality is the converse, the achievability is the existence of efficient estimators (MLE, Bayes) [ESTABLISHED].
- **PAC and VC as special cases.** The PAC framework's sample-complexity bounds are finite-sample versions of the same information budget: the number of distinguishable hypotheses is controlled by the VC dimension (a combinatorial entropy), and the required sample size is $\log(\text{number of hypotheses})/\epsilon^2$-type — the Fano bound with a different counting of alternatives [ESTABLISHED].
- **Deep learning and information planes.** The IB/Lagrangian view of representation learning (Chapter 67) connects to rate–distortion: each layer is a test channel, and the DPI guarantees information can only decrease through depth — the formal statement of the *information bottleneck* that deep networks must navigate [ESTABLISHED].

## 8. Extensions: DIC, WAIC, and Focused Selection

The classical criteria all penalize a *global* measure of fit; modern Bayesian workflow uses criteria aimed at prediction:

- **DIC** (Deviance Information Criterion; Spiegelhalter et al. 2002) approximates the posterior predictive deviance minus an effective-parameter count $p_D = \overline{D(\theta)} - D(\bar\theta)$, where the overline denotes posterior averaging. DIC is easy to compute from MCMC output but is not a true predictive criterion — it uses the same data for fitting and evaluation [ESTABLISHED].
- **WAIC** (Watanabe–Akaike Information Criterion; Watanabe 2010) replaces DIC's plug-in deviance with the log pointwise predictive density $\sum_i \log E_{\theta|x}[p(y_i|\theta)]$ (posterior-averaged likelihood) minus a variance-based complexity penalty. WAIC is asymptotically equivalent to leave-one-out CV for regular models and remains valid under weak priors and some misspecification — the current default in Stan-based workflows [ESTABLISHED].
- **Focused criteria.** Bernardo & Smith's *expected information gain* and the *leave-one-out* predictive criterion select models by their information about *quantities of interest* rather than the whole distribution — the Bayesian analogue of AIC's "predict the future" philosophy, and the right notion when different parameters matter differently [ESTABLISHED].
- **The unified view.** All of these are estimators of the same object — expected log predictive density, or its KL-risk equivalent. They differ in what they assume (asymptotic normality, correct specification, posterior propriety) and in how they count complexity. Choosing among them is itself a model-selection problem, which is why cross-validation remains the honest referee: it makes almost no assumptions and directly estimates the target quantity [ESTABLISHED].

## 9. Synthesis

Information criteria turn model selection into the estimation of KL risk — AIC for prediction, BIC for consistency, MML for compression, TIC for misspecification, CV for honesty, and DIC/WAIC for Bayesian workflows. Fano's inequality is the converse theorem that converts information into error bounds; Le Cam's theory of experiments — deficiency, randomization, LAN — gives the asymptotic geometry in which efficiency and impossibility are decided; metric entropy and mutual information supply the finite-sample lower bounds. Together they answer the two questions every statistical procedure must face: *which model should I trust?* and *is the problem even solvable with this data?*

## Cross-References
- Chapter 5 (Axiomatic Probability; STAT-02-005)
- Chapter 21 (Statistical Inference Foundations; STAT-06-021)
- Chapter 22 (Point Estimation; STAT-06-022)
- Chapter 24 (Hypothesis Testing; STAT-06-024)
- Chapter 57 (Statistical Learning Foundations; STAT-15-057)
- Chapter 60 (Machine Learning Theory; STAT-15-060)
- Chapter 65 (Entropy and Information Measures; STAT-17-065)
- Chapter 66 (Divergences, Information Geometry, and Information-Theoretic Lower Bounds; STAT-17-066)
- Chapter 67 (Information Theory and Statistical Inference I; STAT-17-067)
- Chapter 77 (High-Dimensional Statistics Foundations; STAT-20-077)

## References / Further Reading
- Akaike, H. (1973). Information theory and an extension of the maximum likelihood principle. In *Proceedings of the 2nd International Symposium on Information Theory*.
- Schwarz, G. (1978). Estimating the dimension of a model. *Annals of Statistics* 6(2): 461–464.
- Takeuchi, K. (1976). Distribution of information statistics and criteria for adequacy of models. *Mathematical Sciences and Applications* 5: 37–41.
- Hurvich, C. M., & Tsai, C.-L. (1989). Regression and time series model selection in small samples. *Biometrika* 76(2): 297–307.
- Wallace, C. S., & Freeman, P. R. (1987). Estimation and inference by compact coding. *Journal of the Royal Statistical Society B* 49(3): 240–252.
- Stone, M. (1977). An asymptotic equivalence of choice of model by cross-validation and Akaike's criterion. *Journal of the Royal Statistical Society B* 39(1): 44–47.
- Shao, J. (1993). Linear model selection by cross-validation. *Journal of the American Statistical Association* 88(422): 486–494.
- Le Cam, L. (1986). *Asymptotic Methods in Statistical Decision Theory*. Springer.
- van der Vaart, A. W. (1998). *Asymptotic Statistics*. Cambridge University Press. — LAN, contiguity, efficiency.
- Hajek, J., & Le Cam, L. (1973). *Local Asymptotic Minimax and Admissibility in Large Sample Estimation*. Benjamin.
- Tsybakov, A. B. (2009). *Introduction to Nonparametric Estimation*. Springer. — Metric entropy and Fano lower bounds.
- Yang, Y., & Barron, A. (1999). Information-theoretic determination of minimax rates of convergence. *Annals of Statistics* 27(5): 1564–1599.
- Cover, T. M., & Thomas, J. A. (2006). *Elements of Information Theory* (2nd ed.). Wiley. — Fano, channel coding.
- MacKay, D. J. C. (2003). *Information Theory, Inference, and Learning Algorithms*. Cambridge. — MDL and inference.
- Grünwald, P. D. (2007). *The Minimum Description Length Principle*. MIT Press.
- Guo, D., Shamai, S., & Verdú, S. (2005). Mutual information and minimum mean-square error in Gaussian channels. *IEEE Trans. Information Theory* 51(4): 1261–1282.
- Polyanskiy, Y., & Wu, Y. (2025). *Information Theory: From Coding to Learning*. Cambridge University Press. — Modern unification.
- Burnham, K. P., & Anderson, D. R. (2002). *Model Selection and Multimodel Inference* (2nd ed.). Springer. — Practical AIC/BIC.
- Spiegelhalter, D. J., Best, N. G., Carlin, B. P., & van der Linde, A. (2002). Bayesian measures of model complexity and fit. *Journal of the Royal Statistical Society B* 64(4): 583–639. — DIC.
- Watanabe, S. (2010). Asymptotic equivalence of Bayes cross validation and widely applicable information criterion in singular learning theory. *Journal of Machine Learning Research* 11: 3571–3594. — WAIC.
