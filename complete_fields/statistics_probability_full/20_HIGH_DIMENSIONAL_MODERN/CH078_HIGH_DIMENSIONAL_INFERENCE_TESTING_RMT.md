---
domain_id: STAT-20-078
title: High-Dimensional Inference — Testing, False Discovery Control, Debiased Estimation, and Random Matrix Theory
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p20-21
keywords: [high-dimensional inference, multiple testing, false discovery rate, FDR, FDP, debiased lasso, desparsified estimator, random matrix theory, sample covariance, Marchenko-Pastur, HD testing, model-X knockoffs]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/20_HIGH_DIMENSIONAL_MODERN/CH078_HIGH_DIMENSIONAL_INFERENCE_TESTING_RMT.md
document_type: chapter
last_reviewed: 2026-11-29
---

# High-Dimensional Inference — Testing, False Discovery Control, Debiased Estimation, and Random Matrix Theory

## Abstract

Chapter 077 established that sparse estimators attain minimax-optimal rates when $p \gg n$, but estimation is only half the problem: applied scientists need *inference*—which coordinates are nonzero, what are honest confidence intervals, how many false discoveries are acceptable. This chapter develops high-dimensional inference in the $p/n \to c \in (0,\infty)$ or $p \gg n$ regime. We first explain why the classical $p$-value framework breaks down (asymptotic normality of OLS fails, nuisance parameters proliferate, naive post-lasso confidence intervals are invalid). We then develop the three modern pillars: (i) **debiased/desparsified estimators** that remove the $\ell_1$ shrinkage bias and restore asymptotic normality coordinate-wise (van de Geer et al.; Javanmard & Montanari; Zhang & Zhang); (ii) **false discovery rate control** via the Benjamini–Hochberg procedure, its FDR/FDP guarantees, knockoffs for controlled variable selection with finite-sample FDR (Barber & Candès), and e-values for anytime-valid multiple testing; (iii) **random matrix theory** (Marchenko–Pastur law, Tracy–Widom fluctuations, spiked covariance models) that describes the spectrum of $XX^\top/n$ and underlies high-dimensional PCA, covariance testing, and the double-descent phenomenon. The chapter closes with model-X inference, selective inference, and an honest assessment of what remains conjectural.

## Keywords

high-dimensional inference, multiple testing, false discovery rate, FDR, FDP, debiased lasso, desparsified estimator, random matrix theory, sample covariance, Marchenko-Pastur, HD testing, model-X knockoffs

## 1. Why Classical Inference Fails When $p \approx n$ or $p \gg n$

### 1.1 The breakdown of OLS asymptotics

For fixed $p$, $\sqrt n(\hat\beta_{\mathrm{OLS}} - \beta^*) \to N_p(0, \sigma^2 \Sigma^{-1})$ regardless of $\Sigma$ (under regularity). When $p/n \to c > 0$:

- The OLS estimator's variance $\sigma^2(X^\top X)^{-1}$ has diagonal entries blowing up like $1/(1 - \sqrt{c})^2$ for isotropic designs—the famous $(1-\sqrt c)^{-2}$ inflation (Dobriban & Wager 2018).
- When $p > n$, OLS is undefined (singular Gram matrix) and the best one can do is minimum-norm interpolation $\hat\beta = X^\top(XX^\top)^{-1}y$, which interpolates noise.
- The lasso's KKT conditions show that each nonzero coefficient is biased by $\lambda \, s_j$; naive confidence intervals from the refitted OLS ignore both this bias and the randomness of the selected support, producing anti-conservative coverage that can approach 0% (Leeb & Pötscher 2005; Berk et al. 2013).

### 1.2 What "valid inference" must mean

In the HD regime, valid inference must satisfy one of:

- **Coordinate-wise asymptotic normality:** $\sqrt n(\hat\beta_j - \beta_j^*)/\hat\sigma_j \Rightarrow N(0,1)$ for each $j$, uniformly over a growing set.
- **Simultaneous coverage:** confidence regions covering all $p$ parameters with probability $1 - \alpha$.
- **Error-rate control:** FWER (familywise error) or FDR (false discovery rate) guarantees over many tests.

Each requires different machinery.

## 2. Debiased and Desparsified Estimators

### 2.1 The idea

Write the lasso estimator's first-order expansion. For the Gaussian linear model with population Gram $\Sigma = \mathbb{E}[X^\top X/n]$, the score at the truth is

$$\hat\Sigma(\hat\beta - \beta^*) = \frac{1}{n}X^\top \varepsilon - \lambda \hat z,$$

where $\hat z$ is a subgradient of $\|\hat\beta\|_1$ with $\|\hat z\|_\infty \le 1$. The bias term $\lambda \hat z$ does not vanish at rate $\sqrt n$. The fix: find a matrix $\hat\Theta \approx \Sigma^{-1}$ (or column vectors $\hat\theta_j \approx \Theta e_j$) and form

$$\hat b = \hat\beta + \hat\Theta \frac{X^\top(y - X\hat\beta)}{n}, \qquad \text{(desparsified/debiased lasso)}.$$

Substituting the expansion,

$$\sqrt n(\hat b_j - \beta_j^*) = \frac{\hat\theta_j^\top X^\top \varepsilon /\sqrt n}{\sqrt n \,\hat\theta_j^\top \hat\Sigma \hat\theta_j} \cdot \frac{1}{1} + o_p(1) \Rightarrow N\left(0, \frac{\sigma^2 \theta_j^\top \Sigma \theta_j}{(\theta_j^\top \Sigma \theta_j)^2}\right),$$

which is asymptotically pivotal once $\hat\theta_j$ converges to the $j$-th row of $\Sigma^{-1}$ (or a good approximation). The variance is estimable, yielding asymptotically valid confidence intervals and $p$-values for each coordinate.

### 2.2 Constructing $\hat\Theta$: nodewise regression

van de Geer, Bühlmann & Zhou (2014) and Javanmard & Montanari (2014) construct $\hat\Theta$ column-by-column by regressing each predictor $X_j$ on the others $X_{-j}$ via the lasso:

$$\hat\gamma_j \in \arg\min \left\{ \frac{1}{2n}\|X_j - X_{-j}\gamma\|_2^2 + \lambda_j \|\gamma\|_1 \right\},$$

then setting $\hat\Theta_j$ proportional to $(-\hat\gamma_j, 1)$ normalized so $\hat\Theta_j^\top \hat\Sigma_j = e_j$. This is exactly **nodewise regression**, the same construction used to estimate the precision matrix in the neighborhood-selection interpretation of the Gaussian graphical model (Meinshausen & Bühlmann 2006). The conditions needed: restricted eigenvalue-type conditions on each $X_{-j}$, sparsity of each row of $\Theta = \Sigma^{-1}$ (the *precision* must be sparse, not $\beta$ alone), and $s_\Theta \log p /\sqrt n \to 0$ for asymptotic normality.

### 2.3 Zhang–Zhang and alternative constructions

Zhang & Zhang (2014) proposed a one-step estimator using a different approximate inverse; Belloni, Chernozhukov & Hansen (2014) embedded the construction in double/debiased machine learning, allowing the nuisance $\hat\Theta$ and $\hat\beta$ to be estimated by *any* ML method satisfying rate conditions. The unifying principle is **Neyman orthogonality** (Chapter 080 develops this fully): the score must be insensitive to first-order errors in nuisance estimation.

### 2.4 Properties and limitations

- Debiased estimators achieve coordinate-wise $\sqrt n$-asymptotics even when $p \gg n$, at the cost of requiring precision-matrix sparsity.
- They do not solve *simultaneous* inference over all $p$ coordinates; multiple-testing correction is still needed (Section 3).
- The variance estimator can be unstable when $\theta_j^\top \Sigma \theta_j$ is small (near-singular precision directions).
- For logistic regression, generalized linear models, and Cox models, analogous debiasing constructions exist (van de Geer et al. 2014; Fang et al. 2017; Zhang & Bradic 2018).

## 3. Multiple Testing and False Discovery Control

### 3.1 The testing problem

Suppose we test $H_{0,j}: \beta_j^* = 0$ for $j = 1, \dots, p$ using debiased statistics $T_j = \sqrt n\, \hat b_j / \hat\sigma_j \approx N(0,1)$ under $H_{0,j}$. Naive application of Bonferroni ($\alpha/p$ per test) controls FWER but is extremely conservative when signals are sparse and $p$ huge. The modern default is FDR control.

### 3.2 FDR, FDP, and the BH procedure

Let $V$ = number of false rejections, $R$ = total rejections, $m_0$ = number of true nulls. Define

$$\mathrm{FDP} = \frac{V}{R \vee 1}, \qquad \mathrm{FDR} = \mathbb{E}[\mathrm{FDP}].$$

The **Benjamini–Hochberg (BH) procedure** (Benjamini & Hochberg 1995): order $p$-values $p_{(1)} \le \dots \le p_{(p)}$, find

$$\hat k = \max\left\{ k : p_{(k)} \le \frac{k}{p}\, q \right\},$$

reject $H_{0,(1)}, \dots, H_{0,(\hat k)}$. Under independence (or positive regression dependence, Benjamini & Yekutieli 2001), BH controls $\mathrm{FDR} \le q \cdot m_0/p \le q$ for any $q \in (0,1)$, and is *asymptotically optimal* among FDR-controlling procedures under sparse alternatives (Storey, Taylor & Siegmund 2004; the BH threshold adapts to the unknown proportion of non-nulls $\pi_1 = 1 - m_0/p$).

Key properties:

- FDR is an *expectation* of a proportion; FDP can still be large in a single experiment. For FDP control with high probability, use the **Benjamini–Yekutieli (2001)** or **Storey–Taylor–Siegmund (2004)** modifications, or the recent **e-BH** procedure.
- BH requires (approximately) independent or positively dependent test statistics. Arbitrary dependence is handled by BY at cost $\log p$ factor.
- Storey's $q$-value (Storey 2003) estimates the FDR of each rejection threshold, giving a per-hypothesis significance measure.

### 3.3 Model-X knockoffs: finite-sample FDR for variable selection

When the goal is variable *selection* rather than testing a fixed set of hypotheses, Barber & Candès (2015) introduced **knockoffs**: for each predictor $X_j$, construct a knockoff $\tilde X_j$ such that $(X, \tilde X)$ is exchangeable in distribution conditional on $y$ (specifically, the joint distribution of $(X_j, \tilde X_j)$ mimics that of $(X_j, X_k)$ for any $k$). Fit any penalized regression (lasso, elastic net) on the augmented design $[X, \tilde X]$, then form statistics $W_j$ comparing $|\hat\beta_j|$ vs $|\hat\beta_{\tilde j}|$. The **model-X knockoff+** filter at threshold $T$ controls $\mathrm{FDR} \le q$ *finite-sample* under only the assumption that the covariate distribution $X \sim P_X$ is known (or estimable) — no assumption on $y|X$ is needed beyond the exchangeability construction. Extensions: Gaussian knockoffs via SDP or equi-correlated construction (Candès et al. 2018), deep knockoffs for non-Gaussian $X$ (Romano, Sesia & Candès 2020), and knockoffs for the fixed-X setting.

Knockoffs are the current gold standard when $p$ is moderate-to-large and a valid FDR guarantee on selected variables is required, though construction cost is $O(p^3)$ for SDP and the method needs a good model for $P_X$.

### 3.4 E-values and anytime-valid multiple testing

The BH procedure is a *fixed-sample* procedure. For sequential or adaptive analyses, **e-values** (Vovk & Wang 2021; Ramdas et al. 2023) provide an alternative: an e-variable $E$ satisfies $\mathbb{E}_{H_0}[E] \le 1$, and products of e-values remain e-values under dependence. The **e-BH** procedure (Wang & Ramdas 2022) controls FDR under arbitrary dependence by thresholding e-values; it is also *anytime-valid*—valid under optional stopping, unlike $p$-value procedures. This connects high-dimensional inference to the sequential-analysis framework of Chapter 082.

## 4. Random Matrix Theory: The Spectrum of High-Dimensional Covariance

### 4.1 The Marchenko–Pastur law

Let $X \in \mathbb{R}^{n \times p}$ have iid entries with mean 0, variance $\sigma^2$, and consider the sample covariance $S = X^\top X / n$ (or $XX^\top/n$; the nonzero spectra coincide up to factor $p/n$). When $p/n \to c \in (0, \infty)$, the empirical spectral distribution of $S$ converges almost surely to the **Marchenko–Pastur distribution** $F_{MP}(c, \sigma^2)$, supported on

$$\left[\sigma^2(1 - \sqrt c)^2,\ \sigma^2(1 + \sqrt c)^2\right].$$

For $c < 1$ there is also an atom of mass $1 - 1/c$ at 0 (the $p - n$ zero eigenvalues). The law is universal: it depends on the entry distribution only through the first two moments. When $c \to 0$ it concentrates at $\sigma^2$; when $c \to \infty$ (i.e., $n/p \to 0$) it spreads over a growing interval—precisely the spectral picture of the curse of dimensionality.

### 4.2 Spiked covariance models and phase transitions

When the population covariance $\Sigma$ has a few large eigenvalues (spikes) $\ell_1 > \dots > \ell_r$ above the bulk, the sample eigenvalues behave differently:

- **BBP phase transition** (Baik, Ben Arous & Péché 2005; Johnstone 2001): a spike $\ell$ is *detectable* in the sample spectrum only if $\ell > \sigma^2(1 + \sqrt c)$—below this threshold it is swallowed by the bulk; above it, the sample eigenvalue converges to $\ell(1 + c\sigma^2/(\ell - \sigma^2))$, a biased-upward location. This gives a sharp detection threshold for high-dimensional PCA.
- **Tracy–Widom fluctuations:** the largest *bulk* eigenvalue fluctuates on scale $n^{-2/3}$ around the edge $\sigma^2(1+\sqrt c)^2$ with Tracy–Widom (GOE/GUE) distribution; Johnstone (2001) used this to derive exact tests for sphericity/covariance structure.

### 4.3 Applications to HD inference

- **PCA:** optimal shrinkage of sample eigenvalues under spiked models (Donoho, Gavish & Johnstone 2018; Gavish & Donoho 2017) improves on naive PCA by accounting for the $c$-dependent bias.
- **Covariance testing:** tests of $\Sigma = \sigma^2 I$ (sphericity), diagonal structure, or low rank use the edge of the MP law and Tracy–Widom calibration (Johnstone 2001; Onatski, Moreira & Hallin 2013).
- **Double descent:** for ridgeless/least-squares interpolation with $p > n$, prediction risk exhibits a peak at $p \approx n$ then *decreases* again as $p \to \infty$ in some regimes (Belkin et al. 2019; Hastie, Montanari, Rosset & Tibshirani 2022)—a phenomenon invisible to classical asymptotics and only partially explained by RMT.
- **Covariance estimation:** optimal shrinkage estimators (Ledoit & Wolf 2004, 2012; Ledoit & Péché 2011) combine sample covariance with structured targets under Stein-type loss, effective when $p/n$ is moderate.

## 5. Model-X Inference and Selective Inference

### 5.1 Model-X knockoffs (recap)

Section 3.3 covered model-X knockoffs. The broader **model-X** philosophy (Candès et al. 2018; Bates, Candès & Lei 2020) conditions on the covariate distribution $P_X$ and treats $X$ as random, constructing valid inference under minimal assumptions on $y|X$. This is the cleanest framework for high-dimensional variable selection because it does not require sparsity or restricted eigenvalue conditions for *validity*—only for *power*.

### 5.2 Selective inference

A complementary approach asks: given that we selected variables via lasso and then want a confidence interval for a selected coefficient, what is the correct sampling distribution? **Selective inference** (Lee et al. 2016; Tibshirani et al. 2016; Fithian, Sun & Taylor 2014) conditions on the selection event $\{\hat S = S\}$, which is a polyhedral constraint $\{Ay \le b\}$ on $y$, and derives truncated-Gaussian confidence intervals that are valid *conditionally* on having selected the variable. These intervals are wider than naive ones but honest; they require the same RE-type conditions for computational tractability and lose power when selection is aggressive.

## 6. High-Dimensional Bayesian Inference

Two distinct meanings:

- **Bayesian high-dimensional estimation:** spike-and-slab priors (George & McCulloch 1993) or horseshoe priors (Carvalho, Polson & Scott 2010) on $\beta$ with $p \gg n$; posterior contraction rates can match minimax $s\log p/n$ under sparsity (Castillo, Schmidt-Hieber & van der Vaart 2015; Bhattacharya, Pati & Yang 2015). The horseshoe's heavy tails near zero and near infinity give near-minimax risk while remaining a continuous shrinkage prior.
- **Bayesian multiple testing:** posterior inclusion probabilities (PIPs) replace $p$-values; Bayesian FDR control thresholds PIPs (Newton, Mazumder & Baldini 2022). Chapter 079 develops the full modern Bayesian toolkit; the point here is that Bayesian HD inference faces the same bias–variance and multiple-comparison issues as frequentist HD inference, with different calibration.

## 7. Open Problems and Limitations

- **Simultaneous inference:** coordinate-wise CIs + BH is standard, but joint confidence regions over all $p$ coordinates with good power remain hard; selective inference is exact but conservative.
- **Non-Gaussian / heavy-tailed designs:** most RE and RMT results assume sub-Gaussian rows; heavy tails require robust preprocessing or different theory.
- **Model misspecification:** debiased estimators assume the linear model; under misspecification they estimate a projection parameter whose interpretation requires care.
- **Computation of valid inference:** SDP knockoffs cost $O(p^3)$; approximate constructions (equi-correlated, deep knockoffs) trade exactness for scalability.
- **Double descent theory:** the general conditions under which interpolation can beat regularization remain an active research area (Bartlett et al. 2020; Hastie et al. 2022).

## 8. Synthesis

High-dimensional inference is the discipline of drawing valid conclusions when $p$ is comparable to or exceeds $n$. Classical $p$-values and confidence intervals fail because regularization bias, selection randomness, and spectral degeneracy invalidate fixed-$p$ asymptotics. Three modern toolkits restore rigor: (i) debiased/desparsified estimators that remove $\ell_1$ bias and restore coordinate-wise normality via approximate precision-matrix estimation (nodewise regression, Neyman-orthogonal scores); (ii) FDR-controlling procedures—BH for testing, model-X knockoffs for selection under finite-sample guarantees, e-values for anytime-valid sequential settings—that replace FWER conservatism with error-rate control appropriate to large-scale discovery; and (iii) random matrix theory, which describes the limiting spectrum of $XX^\top/n$, yields exact phase transitions for spike detection, calibrates covariance tests, and explains phenomena like double descent. Chapter 079 takes up the Bayesian branch of high-dimensional and modern inference; Chapter 080 develops the causal counterpart.

## Cross-References

- Chapter 077 (High-Dimensional Statistics I: Foundations and Sparse Estimation; STAT-20-077) — estimation theory underlying this chapter.
- Chapter 079 (Modern Bayesian Statistics; STAT-20-079) — Bayesian HD inference, shrinkage priors, posterior calibration.
- Chapter 080 (Causal Machine Learning and Modern Causal Inference; STAT-20-080) — doubly robust and orthogonal estimation in high dimensions.
- Chapter 082 (Sequential, Adaptive, and Online Inference; STAT-20-082) — e-values, anytime-valid testing, confidence sequences.
- Chapter 006 (Statistical Inference; Part VI) — classical hypothesis testing and multiple comparisons foundations.
- Chapter 016 (Computational Statistics; Part XVI) — numerical algorithms for large-scale optimization.

## References / Further Reading

- Barber, R. F., & Candès, E. J. (2015). Controlling the false discovery rate via knockoffs. *Annals of Statistics*, 43(5), 2055–2085.
- Bates, S., Candès, E., Lei, L., Romano, Y., & Sesia, M. (2020). Testing for outliers with conformal $p$-values. *Annals of Statistics*, 48(1), 423–447.
- Baik, J., Ben Arous, G., & Péché, S. (2005). Phase transition of the largest eigenvalue for nonnull complex sample covariance matrices. *Annals of Probability*, 33(5), 1643–1697.
- Belkin, M., Hsu, D., Ma, S., & Mandal, S. (2019). Reconciling modern machine-learning practice and the classical bias–variance trade-off. *Proceedings of the National Academy of Sciences*, 116(32), 15849–15854.
- Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society, Series B*, 57(1), 289–300.
- Benjamini, Y., & Yekutieli, D. (2001). The control of the false discovery rate in multiple testing under dependency. *Annals of Statistics*, 29(4), 1165–1188.
- Belloni, A., Chernozhukov, V., & Hansen, C. (2014). Inference on treatment effects after selection among high-dimensional controls. *Review of Economic Studies*, 81(2), 608–650.
- Berk, R., Brown, L., Buja, A., Zhang, K., & Zhao, L. (2013). Valid post-selection inference. *Annals of Statistics*, 41(2), 802–837.
- Bhattacharya, A., Pati, D., & Yang, Y. (2015). Bayesian fractional posteriors and shrinkage priors. *Annals of Statistics*, 43(2), 791–837.
- Candès, E., Fan, Y., Janson, L., & Lv, J. (2018). Panning for gold: model-X knockoffs for high-dimensional controlled variable selection. *Journal of the Royal Statistical Society, Series B*, 80(3), 551–577.
- Castillo, I., Schmidt-Hieber, J., & van der Vaart, A. (2015). Bayesian linear regression with sparse priors. *Annals of Statistics*, 43(5), 1986–2018.
- Dobriban, E., & Wager, S. (2018). High-dimensional asymptotics of prediction: ridge regression and classification. *Annals of Statistics*, 46(1), 247–279.
- Donoho, D., Gavish, M., & Johnstone, I. (2018). Optimal shrinkage of eigenvalues in the spiked covariance model. *Annals of Statistics*, 46(4), 1742–1778.
- Fang, E. X., Ning, Y., & Liu, H. (2017). Asymptotic normality of regularized $M$-estimators with applications to the high-dimensional logistic regression model. *Preprint / arXiv:1703.08552*.
- Fithian, W., Sun, D., & Taylor, J. (2014). Optimal inference after model selection. *arXiv:1410.2597*.
- Gavish, M., & Donoho, D. L. (2017). Optimal shrinkage of singular values. *IEEE Transactions on Information Theory*, 63(4), 2137–2152.
- George, E. I., & McCulloch, R. E. (1993). Variable selection via Gibbs sampling. *Journal of the American Statistical Association*, 88(423), 881–889.
- Hastie, T., Montanari, A., Rosset, S., & Tibshirani, R. J. (2022). Surprises in high-dimensional ridgeless least squares interpolation. *Annals of Statistics*, 50(2), 949–986.
- Johnstone, I. M. (2001). On the distribution of the largest eigenvalue in principal components analysis. *Annals of Statistics*, 29(2), 295–327.
- Javanmard, A., & Montanari, A. (2014). Confidence intervals and hypothesis testing for high-dimensional regression. *Journal of Machine Learning Research*, 15, 2869–2909.
- Ledoit, O., & Péché, S. (2011). Eigenvectors of some large sample covariance matrix ensembles. *Probability Theory and Related Fields*, 151(1–2), 233–264.
- Ledoit, O., & Wolf, M. (2004). A well-conditioned estimator for large-dimensional covariance matrices. *Journal of Multivariate Analysis*, 88(2), 365–411.
- Lee, J. D., Sun, D. L., Sun, Y., & Taylor, J. E. (2016). Exact post-selection inference, with application to the lasso. *Annals of Statistics*, 44(3), 907–927.
- Leeb, H., & Pötscher, B. M. (2005). Model selection and inference: facts and fiction. *Econometric Theory*, 21(1), 21–59.
- Meinshausen, N., & Bühlmann, P. (2006). High-dimensional graphs and variable selection with the Lasso. *Annals of Statistics*, 34(3), 1436–1462.
- Onatski, A., Moreira, M. J., & Hallin, M. (2013). Asymptotic power of sphericity tests for high-dimensional data. *Annals of Statistics*, 41(3), 1204–1231.
- Ramdas, A., Grünwald, P., Vovk, V., & Shafer, G. (2023). Game-theoretic statistics and safe anytime-valid inference. *Statistical Science*, 38(4), 576–601.
- Romano, Y., Sesia, M., & Candès, E. (2020). Deep knockoffs. *Journal of the American Statistical Association*, 115(532), 1581–1598.
- Storey, J. D. (2003). The positive false discovery rate: a Bayesian interpretation and the $q$-value. *Annals of Statistics*, 31(6), 2013–2035.
- Storey, J. D., Taylor, J. E., & Siegmund, D. (2004). Strong control, conservative point estimation and simultaneous conservative consistency of false discovery rates: a unified approach. *Journal of the Royal Statistical Society, Series B*, 66(1), 187–205.
- Tibshirani, R. J., Taylor, J., Lockhart, R., & Tibshirani, R. (2016). Exact post-selection inference for sequential regression procedures. *Journal of the American Statistical Association*, 111(514), 600–620.
- van de Geer, S., Bühlmann, P., & Zhou, S. (2014). The adaptive and the honest approach to confidence intervals in lasso regression. *Statistical Science*, 29(4), 576–592.
- Wang, R., & Ramdas, A. (2022). False discovery rate control with e-values. *Journal of the Royal Statistical Society, Series B*, 84(3), 822–852.
- Wainwright, M. J. (2019). *High-Dimensional Statistics: A Non-Asymptotic Viewpoint*. Cambridge University Press.
- Zhang, C.-H., & Bradic, J. (2018). High-dimensional robust $M$-estimation: beyond consistency. *Annals of Statistics*, 46(1), 342–374.
- Zhang, C.-H., & Zhang, S. S. (2014). Confidence intervals for low dimensional parameters in high dimensional linear models. *Journal of the Royal Statistical Society, Series B*, 76(1), 217–242.
