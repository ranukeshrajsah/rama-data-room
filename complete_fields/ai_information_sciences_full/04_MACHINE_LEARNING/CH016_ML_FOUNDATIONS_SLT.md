---
domain_id: AIIS-04-016
title: "Foundations of Machine Learning and Statistical Learning Theory"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div04-05-12
keywords: [machine learning, empirical risk minimization, generalization, statistical learning theory, VC dimension, regularization, model selection, distribution shift]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/04_MACHINE_LEARNING/CH016_ML_FOUNDATIONS_SLT.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Foundations of Machine Learning and Statistical Learning Theory

## Abstract

Machine learning is the study of algorithms that improve their performance on a task through experience, without being explicitly programmed for that task. This chapter establishes the formal vocabulary and theoretical scaffolding of the field: the statistical learning framework in which a learning problem is defined by a data-generating distribution, a hypothesis class, and a loss function; the empirical risk minimization principle and its generalization guarantees; the core failure modes of overfitting, underfitting, and distribution shift; and the major theoretical tools—VC dimension, Rademacher complexity, PAC bounds, and modern uniform-convergence arguments—that explain why, and when, learned models generalize. It distinguishes established results from open problems, surveys the classical theory's known limitations in the deep-learning era, and sets the stage for the supervised, unsupervised, reinforcement, and specialized paradigms treated in Chapters 017–020.

## Keywords

machine learning, empirical risk minimization, generalization, statistical learning theory, VC dimension, Rademacher complexity, PAC learning, bias–variance, regularization, distribution shift, out-of-distribution generalization, learning curves

## 1. What Machine Learning Is

### 1.1 Definition and scope

Machine learning (ML) concerns algorithms that construct a function $f: \mathcal{X} \to \mathcal{Y}$ from a set of observed examples, such that $f$ performs well on *new* examples drawn from the same underlying process. Following Mitchell's canonical formulation [ESTABLISHED], a computer program "learns" from experience $E$ with respect to task class $T$ and performance measure $P$ if its performance on $T$, measured by $P$, improves with $E$. This definition subsumes pattern recognition, system identification, data mining, and much of modern artificial intelligence.

The field is conventionally partitioned by the nature of the supervision signal (Chapter 017–018) and by the learning paradigm—supervised, unsupervised, semi-supervised, self-supervised, reinforcement (Chapters 017–019). A useful complementary axis is the *learning problem*: classification, regression, ranking, clustering, density estimation, structured prediction, and sequential decision-making.

### 1.2 Learning systems and their components

A learning system comprises five objects:

1. **Data.** A sample $S = \{(x_i, y_i)\}_{i=1}^{n}$ drawn (ideally i.i.d.) from a joint distribution $P_{XY}$ over inputs $x \in \mathcal{X}$ and targets $y \in \mathcal{Y}$.
2. **Model class (hypothesis space).** A parameterized family $\mathcal{H} = \{h_\theta : \theta \in \Theta\}$. Examples: linear functions, decision trees of bounded depth, neural networks of fixed architecture.
3. **Loss function.** $\ell: \mathcal{Y} \times \mathcal{Y} \to \mathbb{R}_{\ge 0}$ quantifying prediction error (0–1 loss, squared loss, cross-entropy, hinge loss).
4. **Learning algorithm.** A procedure mapping $S$ to a hypothesis $\hat{h} \in \mathcal{H}$.
5. **Performance measure.** Expected risk $R(h) = \mathbb{E}_{(x,y)\sim P_{XY}}[\ell(h(x), y)]$.

### 1.3 Train, validation, test

Because the algorithm designer must tune hyperparameters without contaminating the final estimate of generalization, data are split into **training** (fit parameters), **validation** (select hyperparameters and early-stop), and **test** (report final performance, touched once) sets [ESTABLISHED]. When data are scarce or time-correlated, stratified splits, blocked cross-validation, or temporal holdouts are required. Leakage—information from validation/test entering training through feature engineering, preprocessing, or model selection—is a pervasive source of over-optimistic results [ESTABLISHED].

## 2. The Statistical Learning Framework

### 2.1 Risk and empirical risk

For a hypothesis $h$, the **true risk** (expected loss) is

$$R(h) = \mathbb{E}_{(x,y) \sim P_{XY}}\big[\ell(h(x), y)\big].$$

Since $P_{XY}$ is unknown, the **empirical risk** is computed on the sample:

$$\hat{R}_S(h) = \frac{1}{n} \sum_{i=1}^{n} \ell\big(h(x_i), y_i\big).$$

**Empirical risk minimization (ERM)** selects

$$\hat{h} \in \arg\min_{h \in \mathcal{H}} \hat{R}_S(h).$$

ERM is the dominant learning principle, but it is not always optimal: it ignores label noise structure, distributional robustness, and fairness constraints, motivating variants such as regularized ERM, distributionally robust optimization, and robust risk minimization [ESTABLISHED].

### 2.2 Generalization and the ERM decomposition

The central question of learning theory is *generalization*: why does low empirical risk imply low true risk? Decompose the excess risk of $\hat{h}$:

$$R(\hat{h}) - R(h^*) = \underbrace{\big[\hat{R}_S(\hat{h}) - \hat{R}_S(h^*)\big]}_{\text{optimization error}} + \underbrace{\big[\hat{R}_S(h^*) - R(h^*)\big]}_{\text{estimation error}} + \underbrace{\big[R(h^*) - R^*\big]}_{\text{approximation error}},$$

where $h^* = \arg\min_{h\in\mathcal{H}} R(h)$ and $R^* = \inf_h R(h)$ is the Bayes-optimal risk [ESTABLISHED]. Approximation error measures the capacity of $\mathcal{H}$; estimation error measures finite-sample fluctuation; optimization error measures imperfect minimization. Modern deep learning typically has near-zero optimization error (overparameterized networks interpolate training data) yet small estimation error—phenomena classical theory struggled to explain until recently [EMERGING].

## 3. Overfitting, Underfitting, and Capacity

### 3.1 Definitions

A model **overfits** when it captures noise or idiosyncrasies of the training sample rather than the underlying regularity: training error is low, test error high, and the gap grows with model capacity or shrinks with sample size. **Underfitting** is the converse: the model class is too restrictive or optimization fails, so both training and test error remain high. Learning curves—test error versus training-set size—diagnose the regime: steep decline indicates capacity/variance issues; plateau above irreducible error indicates bias [ESTABLISHED].

### 3.2 Bias–variance tradeoff

For squared loss and a squared-error regression setting, the expected test error decomposes as

$$\mathbb{E}\big[(y - \hat{f}(x))^2\big] = \sigma^2 + \underbrace{\big(\mathbb{E}\hat{f}(x) - f(x)\big)^2}_{\text{bias}^2} + \underbrace{\mathbb{E}\big[(\hat{f}(x) - \mathbb{E}\hat{f}(x))^2\big]}_{\text{variance}},$$

where $\sigma^2$ is irreducible noise [ESTABLISHED]. Increasing capacity reduces bias but increases variance; the tradeoff locates the optimal model complexity for a fixed $n$. The decomposition is exact for squared loss; analogues exist for other losses via proper scoring rules, though the neat bias/variance picture breaks down for 0–1 loss and overparameterized interpolating models [CONTESTED in general form; ESTABLISHED for the classical regime].

### 3.3 Regularization

Regularization injects prior knowledge to shrink the effective hypothesis space or penalize complexity:

- **Explicit:** $\ell_{2}$ weight decay, $\ell_{1}$ sparsity (lasso), early stopping, dropout, label smoothing [ESTABLISHED].
- **Implicit:** gradient descent's preference for simple/flat minima, data augmentation, ensembling [ESTABLISHED].
- **Structural:** weight sharing, architectural constraints, quantization [ESTABLISHED].

Formally, regularized ERM minimizes $\hat{R}_S(h) + \lambda \, \Omega(h)$, where $\lambda$ controls the complexity–fit tradeoff [ESTABLISHED].

## 4. Statistical Learning Theory: Guarantees on Generalization

### 4.1 Uniform convergence and VC dimension

The classical approach bounds the *uniform deviation* between empirical and true risk:

$$\sup_{h \in \mathcal{H}} \big| R(h) - \hat{R}_S(h) \big|.$$

For binary classification with the 0–1 loss, the **VC dimension** $d_{VC}(\mathcal{H})$ is the largest set of points the class can shatter. The Vapnik–Chervonenkis inequality states, with probability $\ge 1-\delta$ over the sample,

$$R(\hat{h}) \le \hat{R}_S(\hat{h}) + O\!\left(\sqrt{\frac{d_{VC} \log(n/d_{VC}) + \log(1/\delta)}{n}}\right).$$

The bound depends on complexity only through $d_{VC}$ and decreases as $1/\sqrt{n}$ [ESTABLISHED]. VC theory explains why infinite hypothesis classes can still learn (e.g., halfspaces in $\mathbb{R}^d$ have $d_{VC} = d+1$), and why the effective sample size—not raw parameter count—governs generalization [ESTABLISHED]. Its limits: bounds are loose for modern overparameterized networks ($d_{VC}$ can exceed $n$ yet generalization is excellent), and it says little about *which* ERM solution is found [EMERGING critique].

### 4.2 PAC learning and sample complexity

Probably Approximately Correct (PAC) learning asks: how many examples suffice for some algorithm to achieve error $\le \epsilon$ with probability $\ge 1-\delta$? For finite classes of size $|\mathcal{H}|$, $n = O\big(\frac{\log|\mathcal{H}| + \log(1/\delta)}{\epsilon^2}\big)$ samples suffice for ERM [ESTABLISHED]. The **No Free Lunch theorem** formalizes the converse: averaged over all possible data distributions, no learning algorithm outperforms any other—generalization is only possible because real-world distributions are structured [ESTABLISHED].

### 4.3 Rademacher complexity and modern bounds

**Rademacher complexity** measures how well a function class can fit random noise:

$$\mathfrak{R}_n(\mathcal{H}) = \mathbb{E}_{\sigma, S}\left[ \sup_{h \in \mathcal{H}} \frac{1}{n} \sum_{i=1}^{n} \sigma_i\, h(x_i) \right], \quad \sigma_i \in \{\pm 1\} \text{ i.i.d.}$$

It yields data-dependent, often tighter bounds via the symmetrization argument [ESTABLISHED]. Variants—local Rademacher complexity, margin bounds for neural networks, PAC-Bayes bounds—attempt to explain deep-network generalization [EMERGING; PAC-Bayes is ESTABLISHED as a framework but its practical tightness is open].

### 4.4 The double-descent phenomenon

Classical theory predicts test error should worsen as model size exceeds the interpolation threshold ($n$ parameters). Empirically, for many architectures, test error follows a **double-descent** curve: it first rises near the interpolation point, then *decreases again* in the overparameterized regime, sometimes below the classical optimum [EMERGING—robustly observed but theoretically understood only in restricted settings]. Interpolating models can generalize when the data have low-dimensional or hierarchical structure; benign overfitting analyses show this is possible for linear models and specific kernels, and remains an active research area for deep networks [EMERGING/HYPOTHESIS].

## 5. Learning Curves, Model Selection, and Validation

### 5.1 Learning curves

Plotting training and validation error against training-set size reveals the learning regime. A widening gap with growing $n$ signals variance (need regularization or more data); flat high error signals bias (need capacity or better features). Power-law scaling $E(n) \approx a n^{-\alpha} + c$ is common across many domains and underlies scaling-law analyses of large models [ESTABLISHED empirically; theory incomplete].

### 5.2 Model selection

Given candidate models and hyperparameters, selection uses validation error (or cross-validation error $\mathrm{CV} = \frac{1}{K}\sum_k \hat{R}_{S_k}(h_{-k})$). The selection itself introduces an optimism bias of order $\sqrt{\log M / n}$ when comparing $M$ models—why nested validation or held-out test sets matter [ESTABLISHED]. Information criteria (AIC, BIC) trade likelihood against effective parameter count but assume well-specified parametric models; they are unreliable for deep learning [ESTABLISHED as critique].

## 6. Distribution Shift and Out-of-Distribution Generalization

### 6.1 Types of shift

Real deployments violate the i.i.d. assumption. Standard taxonomy [ESTABLISHED]:

- **Covariate shift:** $P_{XY}(x)$ changes while $P(y|x)$ is stable. Correctable via importance weighting $w(x) = p_{test}(x)/p_{train}(x)$.
- **Label shift / prior shift:** $P(y)$ changes; $P(x|y)$ stable. Correctable via EM-based prior estimation (Saerens–Latinne–Decaestecker).
- **Concept drift:** $P(y|x)$ itself changes over time (e.g., fraud patterns). Requires continual adaptation.
- **Domain generalization:** target domain unknown at training; requires invariance-inducing methods.

### 6.2 Out-of-distribution (OOD) generalization

OOD generalization—performance on inputs from a distribution differing from training—is among the hardest open problems in ML. Approaches include invariant risk minimization (IRM), distributionally robust optimization (DRO) over $f$-divergence or Wasserstein balls, domain adaptation (Chapter 020), and foundation-model pretraining which empirically improves OOD robustness [EMERGING]. No method reliably dominates; IRM's assumptions are contested [CONTESTED].

### 6.3 Evaluation under shift

Standard practice should report performance stratified by subgroup, domain, and perturbation type; calibration under shift (Chapter 017); and worst-group error, not just average accuracy [EMERGING consensus; HYPOTHESIS as universal standard].

## 7. Limitations of the Classical Framework

1. **Optimization gap:** classical bounds assume ERM is solved; modern training relies on SGD dynamics with implicit regularization not captured by ERM alone [ESTABLISHED].
2. **I.I.D. assumption:** nearly all guarantees fail under dependence, adversarial inputs, or shift [ESTABLISHED].
3. **Loss alignment:** optimizing surrogate losses (cross-entropy for accuracy) can misalign with deployment metrics [ESTABLISHED].
4. **Reward/label quality:** guarantees inherit data quality; noisy labels degrade rates [ESTABLISHED].
5. **Computational tractability:** ERM is NP-hard even for simple classes; efficient algorithms are approximation or heuristics [ESTABLISHED].

## 8. Open Problems

- A predictive theory of deep-network generalization without vacuous bounds [EMERGING/HYPOTHESIS].
- Principled extrapolation beyond training distribution [HYPOTHESIS].
- Learnability under adversarial or strategic manipulation [EMERGING].
- Sample-efficient lifelong learning without catastrophic forgetting [EMERGING; see Chapter 020].
- Unifying optimization dynamics (SGD, flat minima, grokking) with generalization [EMERGING].

## 9. Worked Derivations: From Uniform Convergence to Sample Complexity

### 9.1 Finite-class PAC bound, step by step

The cleanest generalization guarantee applies when $\mathcal{H}$ is finite. Fix $\epsilon > 0$ and consider a *bad* hypothesis $h$ with true risk $R(h) > \epsilon$. Hoeffding's inequality bounds the probability that its empirical risk falls below $\epsilon/2$:

$$\Pr\big[\hat{R}_S(h) \le \epsilon/2\big] \le \exp\big(-2n(\epsilon/2)^2\big) = \exp(-n\epsilon^2/2),$$

since the loss is bounded in $[0,1]$ and empirical risk is an average of $n$ independent terms [ESTABLISHED]. For ERM to fail with empirical risk $\le \epsilon/2$ while true risk $> \epsilon$, *some* bad hypothesis must appear good. Taking a union bound over all $h \in \mathcal{H}$:

$$\Pr[\text{ERM fails}] \le |\mathcal{H}| \cdot \exp(-n\epsilon^2/8),$$

using a slightly tighter split of the error budget between the two risk levels. Solving for $n$ so the failure probability is $\le \delta$ gives the sample complexity

$$n \ge \frac{8}{\epsilon^2}\Big(\log|\mathcal{H}| + \log(1/\delta)\Big).$$

Three lessons generalize far beyond this toy: (i) complexity enters only logarithmically, so exponentially large classes remain learnable; (ii) the $1/\epsilon^2$ rate is minimax-optimal for worst-case distributions; (iii) the bound is distribution-free, which is why it is loose on structured data [ESTABLISHED].

### 9.2 From finite to infinite classes: the role of growth functions

For infinite classes, replace $|\mathcal{H}|$ by the **growth function** $\Pi_{\mathcal{H}}(n)$, the maximum number of distinct labelings the class can induce on $n$ points. Sauer's lemma bounds it via VC dimension: $\Pi_{\mathcal{H}}(n) \le \sum_{i=0}^{d_{VC}} \binom{n}{i} \le (en/d_{VC})^{d_{VC}}$ for $n > d_{VC}$ [ESTABLISHED]. Substituting into the union bound yields the VC inequality quoted in Section 4.1: the $\log|\mathcal{H}|$ term becomes $O(d_{VC} \log n)$, giving the familiar $O(\sqrt{d_{VC}/n})$ rate up to logarithmic factors [ESTABLISHED].

Worked example: linear classifiers in $\mathbb{R}^d$ have $d_{VC} = d+1$. With $d = 100$ features and desired error $\epsilon = 0.05$ at confidence $1-\delta = 0.95$, the VC bound suggests $n \approx O(d/\epsilon^2) \approx 4{,}000$–$40{,}000$ samples depending on constants—a pessimistic but correct-order estimate; in practice far fewer suffice because real data are not adversarially arranged [ESTABLISHED].

### 9.3 Why the bounds are loose—and why that matters

The bounds above pay three prices: worst-case distributions, worst-case hypothesis selection, and bounded-loss assumptions. Modern models violate all three assumptions productively. A ResNet-50 has effective capacity far exceeding its sample count (ImageNet: 1.2M images vs. millions of parameters), yet generalizes; PAC-Bayes and compression-based bounds attempt to recover non-vacuous guarantees by measuring *effective* complexity—the number of bits needed to describe the learned weights plus the prior [EMERGING]. The practical takeaway: classical bounds remain reliable for *ordering* model complexity and diagnosing variance, but their absolute numbers should not be quoted as predictions [ESTABLISHED as engineering guidance].

## 10. Empirical Phenomena the Classical Theory Must Explain

### 10.1 Double descent in detail

The double-descent curve has three regimes [EMERGING]: (i) *underparameterized*—classical bias–variance tradeoff holds, test error decreases as capacity grows; (ii) *interpolation threshold*—test error peaks when the model can just barely fit the training data, corresponding to maximal variance; (iii) *overparameterized*—test error decreases again, sometimes below the classical optimum. Observed across linear regression with random features, kernel machines, and deep networks; most robustly documented in wide networks trained with SGD on real datasets [EMERGING].

### 10.2 Benign overfitting

**Benign overfitting**—perfect training fit coexisting with good test error—has been proven possible for: (a) linear regression when the data covariance has a spiked spectrum (a few large eigenvalues plus many small ones); (b) certain kernels and minimum-norm interpolators [ESTABLISHED in these restricted settings]. The mechanism: the interpolator fits noise only in directions where the data have little variance, so the noise contribution to test error vanishes as $n$ grows [ESTABLISHED for linear models]. Whether analogous guarantees hold for deep networks trained by SGD is a leading open problem [HYPOTHESIS].

### 10.3 Grokking and delayed generalization

A striking recent phenomenon: networks trained on algorithmic tasks (e.g., modular arithmetic) first memorize the training set—achieving 100% train and ~0% test accuracy—then, after extended training, abruptly transition to perfect generalization (**grokking**) [EMERGING]. Grokking reveals that optimization time itself acts as an implicit regularizer: the memorizing solution is learned first because it is easy to find, while the generalizing solution requires the optimizer to discover structure. The delay shrinks with weight decay strength, supporting the view that regularization—explicit or implicit—controls which of many zero-training-error solutions is reached [EMERGING; mechanisms under active investigation].

## 11. Statistical Learning in the Age of Foundation Models

### 11.1 Pretraining as a new inductive prior

Foundation models (Chapter 033) upend the classical picture: instead of learning $f$ from a task-labeled sample $S$, they first learn representations from unlabeled data at a scale ($10^9$–$10^{13}$ tokens) where ERM-style guarantees are vacuous, then adapt via prompting or fine-tuning on small labeled sets [EMERGING]. The statistical-learning account becomes two-stage: pretraining shapes the *prior* over functions (which hypotheses are "close" to the pretrained weights), and adaptation performs empirical risk minimization within that prior [EMERGING as formalization]. This explains a recurring empirical observation: few-shot and zero-shot performance improves with pretraining scale even when downstream sample sizes are tiny—because the effective hypothesis class has been pre-filtered by the pretraining distribution [EMERGING].

### 11.2 Why pretraining transfers

Transfer is not magic; it reflects that real-world tasks share structure [ESTABLISHED]: (i) *shared input statistics*—language and vision have regularities (syntax, geometry) that recur across tasks; (ii) *shared output semantics*—next-token prediction implicitly trains world knowledge, reasoning primitives, and instruction following; (iii) *implicit multi-task learning*—web corpora contain instructions, explanations, and answers embedded in documents, so the next-token objective supervises many latent tasks simultaneously [EMERGING]. Counter-evidence: transfer fails for tasks requiring capabilities absent from pretraining (novel formal systems, rare professional judgments), and can hurt when pretraining biases conflict with task requirements [ESTABLISHED].

### 11.3 Evaluation debt in the foundation-model era

Classical validation assumed a fixed test distribution; foundation models are evaluated on dynamic benchmarks that saturate within months, on contamination-contaminated data (test items appearing in pretraining corpora), and via LLM-judged metrics of uncertain reliability [EMERGING]. The statistical guarantees of Sections 4–5 apply only to the final evaluation stage, not to the opaque pretraining stage; this asymmetry—rigorous theory for adaptation, empirical scaling laws for pretraining—is the defining epistemic feature of current ML practice [EMERGING]. It motivates the dedicated treatment in Chapters 032–035 and the evaluation chapters of Division 21 [ESTABLISHED].

## 12. Sample-Complexity Planning: From Bounds to Budgets

### 13.1 A worked planning exercise

A team wants to train a classifier for a rare disease with target sensitivity ≥95% at fixed specificity. Base rate $\pi = 0.005$. Historical rule of thumb: need ~50 positive examples per class for stable logistic regression [ESTABLISHED as heuristic]. At 0.5% prevalence, 50 positives require ~10,000 labeled patients—an expensive dataset. This is the real-world face of the $1/\epsilon^2$ sample complexity: rare classes dominate cost [ESTABLISHED].

Options ranked by statistical efficiency [ESTABLISHED]: (i) **enrich positives**—oversample cases, adjust for prevalence at inference (importance weighting or prior correction $p_{adj} = \frac{p \cdot \pi_{target}/\pi_{train}}{p \cdot \pi_{target}/\pi_{train} + (1-p)(1-\pi_{target})/(1-\pi_{train})}$); (ii) **use unlabeled data**—semi-supervised or self-supervised pretraining reduces labeled-data needs (Chapter 018); (iii) **transfer**—pretrain on related conditions (Chapter 020); (iv) **accept wider intervals**—report sensitivity with confidence bounds rather than point estimates [ESTABLISHED].

### 13.2 Learning-curve extrapolation

Before committing to a data-collection budget, fit the learning curve $E(n) = a n^{-\alpha} + c$ on pilot data (train on subsets of size $n/8, n/4, n/2$ and extrapolate) [EMERGING]. If the curve plateaus at $c$ well above target error, more data won't help—fix the model or features instead. If $\alpha$ is steep, data collection pays off. This "should we collect more data?" analysis prevents the two classic wastes: collecting data when the bottleneck is model capacity, and tuning architecture when the bottleneck is data [ESTABLISHED as practice].

### 13.3 When theory says "stop"

Statistical theory provides three principled stopping rules [ESTABLISHED]: (i) **VC-style bounds**—if the bound already meets the target at current $n$, more data is unnecessary (rare in deep learning where bounds are vacuous); (ii) **learning-curve plateau**—error stops improving with $n$; (iii) **diminishing returns**—the marginal error reduction per additional labeled example falls below its cost. The last is an economic, not statistical, criterion—and often the binding one in production [ESTABLISHED].

### 13.4 Uncertainty quantification as a first-class output

Modern practice increasingly treats the model's uncertainty estimate as important as its prediction [EMERGING]. Conformal prediction gives distribution-free coverage guarantees under exchangeability: for any model, wrap predictions in prediction sets with guaranteed 90% coverage on i.i.d. data [ESTABLISHED]. Under distribution shift, coverage degrades gracefully with the shift magnitude—quantified via weighted conformal methods [EMERGING]. This matters for high-stakes decisions: "the model predicts positive with 95% confidence" should come with a calibrated interval, not a bare point estimate [ESTABLISHED].

## 13. Conclusion / Synthesis

Machine learning reduces to a well-defined statistical problem—choose a hypothesis minimizing expected loss under an unknown distribution—but its central mystery is why empirical success so often implies generalization. The classical theory (VC dimension, PAC, uniform convergence) provides real guarantees for simple regimes; modern practice operates largely outside its explanatory power, in the overparameterized, non-i.i.d., computation-heavy regime. The chapters that follow treat the concrete paradigms—supervised, unsupervised, self-supervised, and reinforcement learning (Chapters 017–019) and specialized transfer/federated/meta-learning settings (Chapter 020)—each of which inherits and complicates this foundation.

## Cross-References

- Chapter 017 (Supervised Learning; AIIS-04-017) — applies ERM, calibration, and ranking to the canonical supervised setting.
- Chapter 018 (Unsupervised, Semi-, Weakly, and Self-Supervised Learning; AIIS-04-018) — extends the framework to missing-label regimes.
- Chapter 019 (Reinforcement Learning; AIIS-04-019) — replaces i.i.d. data with sequential, agent-generated experience.
- Chapter 020 (Specialized Paradigms, Classical Algorithms, and ML Engineering; AIIS-04-020) — domain adaptation, continual learning, federated learning, and the classical algorithm zoo.
- Division 02 (Mathematical and Computational Foundations) — probability, optimization, and information theory underlying all bounds cited here.
- Division 05 (Deep Learning and Neural Networks) — the architectures whose generalization motivated the modern theory.

## References / Further Reading

- Mitchell, T. M. (1997). *Machine Learning*. McGraw-Hill. (canonical task/performance/experience formulation)
- Vapnik, V. N. (1998). *Statistical Learning Theory*. Wiley. (VC dimension, structural risk minimization)
- Shalev-Shwartz, S., & Ben-David, S. (2014). *Understanding Machine Learning: From Theory to Algorithms*. Cambridge University Press.
- Mohri, M., Rostamizadeh, A., & Talwalkar, A. (2018). *Foundations of Machine Learning* (2nd ed.). MIT Press.
- Bousquet, O., Boucheron, S., & Lugosi, G. (2004). "Introduction to statistical learning theory." In *Advanced Lectures on Machine Learning*.
- Zhang, C., Bengio, S., Hardt, M., Recht, B., & Vinyals, O. (2017). "Understanding deep learning requires rethinking generalization." *ICLR*.
- Belkin, M., Hsu, D., Ma, S., & Mandal, S. (2019). "Reconciling modern machine-learning practice and the classical bias–variance trade-off." *PNAS*.
- Krizhevsky, A. (2009). "Learning multiple layers of features from tiny images." (double-descent-adjacent empirical work)
- Recht, B., Roelofs, R., Schmidt, L., & Shankar, V. (2019). "Do CIFAR-10 classifiers generalize to CIFAR-10?" *ICML*.
- Quionero-Candela, J., Sugiyama, M., Schwaighofer, A., & Lawrence, N. D. (Eds.) (2009). *Dataset Shift in Machine Learning*. MIT Press.
- Vapnik, V. N. (2000). *The Nature of Statistical Learning Theory* (2nd ed.). Springer.
