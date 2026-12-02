---
domain_id: AIIS-29-147
title: Mathematical Notation Guide — Symbols and Conventions Used Across the AIIS Corpus
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-refcollections
keywords: [mathematical notation, symbols, conventions, LaTeX, probability, linear algebra, optimization]
evidence_labels: [ESTABLISHED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/29_GLOSSARIES_DICTIONARIES/CH147_MATHEMATICAL_NOTATION_GUIDE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Mathematical Notation Guide — Symbols and Conventions Used Across the AIIS Corpus

## Abstract

This chapter catalogs the mathematical notation used across the AIIS corpus, organized by domain: linear algebra, probability and statistics, information theory, optimization and machine learning, deep learning and neural networks, NLP/IR retrieval, graph and knowledge representation, and information-science measurement. Each entry gives the symbol, its meaning, the domain(s) where it appears and canonical usage notes. The guide assumes standard conventions from the referenced literatures (probability: Casella & Berger; ML: Shalev-Shwartz & Ben-David; deep learning: Goodfellow et al.; IR: Manning et al.) and flags places where conventions vary across communities — e.g., $\mathcal{L}$ for loss vs likelihood, $P$ vs $p$ for probability, bold vs italic vectors. The guide serves as a lookup for readers encountering unfamiliar symbols in division chapters and as a consistency reference for corpus authors. Notation conventions are corpus-wide unless a chapter states otherwise.

## Keywords

mathematical notation, symbols, conventions, linear algebra, probability, information theory, optimization, machine learning

## 1. Purpose and Conventions

The corpus uses a consistent notation scheme: scalars in italic ($x$, $\theta$), vectors in bold lowercase ($\mathbf{x}$, $\boldsymbol{\theta}$) or italic with arrows in some texts, matrices in bold uppercase ($\mathbf{W}$, $\mathbf{X}$), sets in calligraphic ($\mathcal{X}$, $\mathcal{D}$), and functions/operators in roman or script ($\mathcal{L}$, $\mathbb{E}$). Probability is denoted $P(\cdot)$ or $p(\cdot)$; expectation $\mathbb{E}[\cdot]$; variance $\mathrm{Var}(\cdot)$; covariance $\mathrm{Cov}(\cdot,\cdot)$. Where conventions differ across source literatures, the most common corpus usage is given with alternatives noted †.

## 2. Linear Algebra and Tensors

**$\mathbf{x} \in \mathbb{R}^d$** — A $d$-dimensional real vector; input features or activations (ML/DL).

**$\mathbf{X} \in \mathbb{R}^{n \times d}$** — Data matrix with $n$ samples, $d$ features; rows are instances (ML/DL).

**$\mathbf{W} \in \mathbb{R}^{d_{\text{in}} \times d_{\text{out}}}$** — Weight matrix mapping inputs to outputs; parameters of linear layers (DL).

**$\mathbf{W}^\top$** — Transpose; for symmetric matrices equals inverse-related operations (LA).

**$\mathbf{W}^{-1}$** — Matrix inverse; exists only for square nonsingular matrices (LA).

**$\mathbf{I}_n$** — Identity matrix of size $n$; multiplicative identity (LA).

**$\|\mathbf{x}\|$** — Norm; $L_1$, $L_2$ (Euclidean), $L_\infty$ variants used for regularization and distances (LA/ML).

**$\langle \mathbf{x}, \mathbf{y} \rangle$** — Inner product/dot product; similarity measure (LA/ML).

**$\mathbf{X}^\top \mathbf{X}$** — Gram matrix; covariance-like second-moment matrix (LA/ML).

**$\mathrm{diag}(\mathbf{x})$** — Diagonal matrix with vector entries on the diagonal (LA).

**$\mathrm{tr}(\mathbf{A})$** — Trace; sum of diagonal elements (LA).

**$\lambda_i, \mathbf{v}_i$** — Eigenvalue/eigenvector pair: $\mathbf{A}\mathbf{v}_i = \lambda_i \mathbf{v}_i$ (LA).

**$\mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^\top$** — Singular value decomposition; basis for PCA, embeddings, recommendation (LA/ML).

**$\odot$ or $\circ$** — Hadamard (elementwise) product; also composition † (LA).

**$\otimes$** — Kronecker product or tensor product; multi-way array operations (LA/Tensors).

**$\mathcal{T} \in \mathbb{R}^{d_1 \times \cdots \times d_k}$** — Tensor of order $k$; generalization of matrices (Tensors/DL).

**$\mathrm{softmax}(\mathbf{z})_i$** — $\frac{e^{z_i}}{\sum_j e^{z_j}}$; converts logits to probabilities (DL/NLP).

**$\sigma(\cdot)$** — Sigmoid activation $\frac{1}{1+e^{-x}}$; also standard deviation † (DL/Stats).

## 3. Probability and Statistics

**$P(A)$ or $p(a)$** — Probability of event $A$ or value $a$; capital for events, lowercase for densities/distributions †.

**$P(A \mid B)$** — Conditional probability of $A$ given $B$ (Stats/ML).

**$p(\boldsymbol{\theta} \mid \mathcal{D})$** — Posterior distribution of parameters given data; Bayesian inference (Stats/ML).

**$p(\mathcal{D} \mid \boldsymbol{\theta})$** — Likelihood of data given parameters (Stats/ML).

**$p(\boldsymbol{\theta})$** — Prior distribution over parameters (Stats/Bayes).

**$\mathbb{E}[X]$** — Expectation; mean of random variable $X$ (Stats).

**$\mathrm{Var}(X)$, $\mathrm{Cov}(X,Y)$** — Variance and covariance (Stats).

**$X \sim \mathcal{N}(\mu, \sigma^2)$** — $X$ distributed as Gaussian/normal with mean $\mu$, variance $\sigma^2$ (Stats).

**$X \sim \mathrm{Bernoulli}(p)$** — Binary outcome with success probability $p$ (Stats/ML).

**$X \sim \mathrm{Categorical}(\mathbf{p})$** — Multiclass outcome over categories with probabilities $\mathbf{p}$ (Stats/NLP).

**$X \sim \mathrm{Poisson}(\lambda)$** — Count distribution with rate $\lambda$ (Stats).

**$X \sim \mathrm{Uniform}(a,b)$** — Uniform distribution on $[a,b]$ (Stats).

**$X_i \overset{\text{iid}}{\sim} \mathcal{D}$** — Independent identically distributed samples from distribution $\mathcal{D}$ (Stats/ML).

**$\hat{\theta}$** — Estimated parameter; maximum-likelihood or posterior estimate (Stats/ML).

**$\theta^*$** — Optimal/true parameter value (Stats/ML).

**$\alpha, \beta$** — Significance level and statistical power; also Beta distribution parameters † (Stats).

**$p$-value** — Probability of observed data under null hypothesis (Stats/Eval).

**Confidence interval** — Range estimate with coverage probability $1-\alpha$ (Stats).

**$\chi^2$** — Chi-squared statistic/test; also distribution (Stats).

**$r$ or $\rho$** — Pearson or Spearman correlation coefficient (Stats).

**$z$-score** — Standardized value $(x-\mu)/\sigma$ (Stats).

## 4. Information Theory

**$H(X)$** — Shannon entropy: $-\sum_x p(x)\log p(x)$; uncertainty measure in bits/nats (Info Theory).

**$H(X \mid Y)$** — Conditional entropy; remaining uncertainty in $X$ given $Y$ (Info Theory).

**$I(X;Y)$** — Mutual information: $H(X) - H(X \mid Y)$; shared information (Info Theory).

**$D_{\mathrm{KL}}(P \| Q)$** — Kullback–Leibler divergence: $\sum_x p(x)\log\frac{p(x)}{q(x)}$; asymmetric distribution distance (Info Theory/ML).

**$H(p,q)$ or $\mathcal{L}_{\mathrm{CE}}$** — Cross-entropy loss: $-\sum p(x)\log q(x)$; standard classification/NLP loss (ML/NLP).

**$I(X;Y) \leq \min\{H(X),H(Y)\}$** — Mutual information bounds (Info Theory).

**Rate $R$, distortion $D$** — Rate–distortion tradeoff parameters (Info Theory).

**Channel capacity $C$** — Maximum reliable transmission rate (Info Theory).

## 5. Optimization and Machine Learning

**$\mathcal{L}(\boldsymbol{\theta})$ or $J(\boldsymbol{\theta})$** — Loss/objective function to minimize; sometimes risk $R$ † (ML).

**$\hat{R}(\boldsymbol{\theta})$** — Empirical risk; average loss on training data (ML/SLT).

**$R(\boldsymbol{\theta})$** — Expected risk; population loss (ML/SLT).

**$\nabla_{\boldsymbol{\theta}} \mathcal{L}$** — Gradient of loss w.r.t. parameters; descent direction (ML/DL).

**$\eta$ or $\alpha$** — Learning rate; step size for parameter updates (ML/DL).

**$\boldsymbol{\theta} \leftarrow \boldsymbol{\theta} - \eta \nabla \mathcal{L}$** — Gradient descent update (ML/DL).

**$\boldsymbol{	heta}_{t+1} = \boldsymbol{\theta}_t - \eta_t \mathbf{g}_t$** — SGD update with stochastic gradient $\mathbf{g}_t$ (ML/DL).

**$m_t, v_t$** — Adam optimizer's first/second moment estimates (DL).

**$\beta_1, \beta_2$** — Exponential decay rates for Adam moments (DL).

**$\lambda$** — Regularization strength (L1/L2); also eigenvalue † (ML/LA).

**$\ell_1, \ell_2$ norms** — Sparsity-inducing vs shrinkage regularization (ML).

**$\mathcal{H}$** — Hypothesis class; set of functions learner can represent (SLT/ML).

**$\mathrm{VCdim}(\mathcal{H})$** — Vapnik–Chervonenkis dimension; capacity measure (SLT/ML).

**$\epsilon$** — Approximation/accuracy parameter; PAC learnability tolerance (SLT).

**$\delta$** — Confidence parameter; probability of failure bound (SLT/Stats).

**PAC** — Probably Approximately Correct; $\Pr[\mathrm{err} \leq \epsilon] \geq 1-\delta$ framework (SLT).

**ERM vs SRM** — Empirical vs structural risk minimization; regularization as SRM (SLT/ML).

**$f: \mathcal{X} \to \mathcal{Y}$** — Function mapping inputs to outputs; model (ML).

**$y = f(\mathbf{x}; \boldsymbol{\theta})$** — Parametric model notation (ML/DL).

## 6. Deep Learning and Neural Networks

**$\mathbf{h}^{(l)}$** — Hidden activations at layer $l$ (DL).

**$\mathbf{z}^{(l)} = \mathbf{W}^{(l)} \mathbf{h}^{(l-1)} + \mathbf{b}^{(l)}$** — Affine layer pre-activation (DL).

**$\mathbf{a} = \sigma(\mathbf{z})$** — Activation output (DL).

**$\mathcal{L}_{\mathrm{CE}} = -\sum_c y_c \log \hat{y}_c$** — Cross-entropy loss for classification (DL/NLP).

**$\mathcal{L}_{\mathrm{MSE}} = \frac{1}{n}\sum (y_i - \hat{y}_i)^2$** — Mean squared error regression loss (ML/DL).

**$\mathbf{Q}, \mathbf{K}, \mathbf{V}$** — Query, key, value matrices in attention; $\mathrm{Attention}(Q,K,V) = \mathrm{softmax}(QK^\top/\sqrt{d_k})V$ (DL/NLP).

**$d_k, d_v, d_{\text{model}}$** — Attention/key/value/model dimensions (DL).

**$n_{\text{ctx}}$ or $T$** — Context/sequence length; attention cost scales as $O(T^2 d)$ (DL).

**$\mathbf{e}_i$ or $\mathbf{x}_i$** — Token embedding vector at position $i$ (NLP/DL).

**$\mathrm{softmax}(\mathbf{z}/\tau)$** — Temperature-scaled softmax; $\tau$ controls sharpness (NLP/DL).

**$T$** — Temperature; also sequence length † (DL/NLP).

**Dropout rate $p$** — Probability of unit deactivation (DL).

**BatchNorm parameters $\gamma, \beta$** — Scale/shift learned in normalization (DL).

**Residual: $\mathbf{h}_{l+1} = \mathbf{h}_l + f(\mathbf{h}_l)$** — Skip connection (DL).

**$\mathcal{N}(0,1)$ initialization** — Standard weight init; Xavier/He variants scale by fan-in (DL).

## 7. NLP, IR and Retrieval Notation

**$\mathrm{tf}(t,d)$, $\mathrm{df}(t)$, $\mathrm{idf}(t)$** — Term frequency, document frequency, inverse document frequency (IR).

**$\mathrm{BM25}(q,d) = \sum_{t \in q} \mathrm{idf}(t) \frac{\mathrm{tf}(t,d)(k_1+1)}{\mathrm{tf}(t,d)+k_1(1-b+b|d|/\mathrm{avgdl})}$** — BM25 scoring function; $k_1, b$ hyperparameters (IR).

**$\cos(\mathbf{u},\mathbf{v})$** — Cosine similarity between vectors; standard retrieval similarity (IR/ML).

**$\mathrm{Precision} = \frac{TP}{TP+FP}$, $\mathrm{Recall} = \frac{TP}{TP+FN}$, $F_1 = \frac{2PR}{P+R}$** — Core IR/eval metrics (IR/Eval).

**$\mathrm{AP}, \mathrm{MAP}, \mathrm{MRR}, \mathrm{NDCG}$** — Ranking metrics: average precision, mean AP, mean reciprocal rank, normalized discounted cumulative gain (IR/Eval).

**$\mathrm{BLEU} = \mathrm{BP} \cdot \exp(\frac{1}{4}\sum_{n=1}^4 \log p_n)$** — Bilingual evaluation metric for MT (NLP/Eval).

**$\mathrm{ROUGE}_n$** — Recall-oriented n-gram overlap metric for summarization (NLP/Eval).

**$\mathrm{WER} = \frac{S+D+I}{N}$** — Word error rate: substitutions+deletions+insertions over reference words (NLP/Speech).

**$\mathrm{Perplexity} = \exp(-\frac{1}{T}\sum_t \log p(x_t \mid x_{<t}))$** — LM quality measure (NLP).

**$\mathbf{v}_d, \mathbf{v}_q$** — Document and query vectors in vector space model (IR).

**$RRF(d) = \sum_r \frac{1}{k + \mathrm{rank}_r(d)}$** — Reciprocal rank fusion for hybrid retrieval (IR).

## 8. Graphs, Knowledge and Agents

**$G = (V, E)$** — Graph with vertex set $V$ and edge set $E$ (Graphs/KR).

**$A \in \{0,1\}^{|V|\times|V|}$ or $\mathbb{R}^{|V|\times|V|}$** — Adjacency matrix (binary or weighted) (Graphs).

**$D$ or $\Delta$** — Degree matrix; diagonal of node degrees (Graphs).

**$L = D - A$** — Graph Laplacian; spectral clustering/community detection (Graphs).

**$(s_t, a_t, r_t, s_{t+1})$** — MDP transition tuple: state, action, reward, next state (RL/Agents).

**$\pi(a \mid s)$** — Policy: probability of action $a$ in state $s$ (RL/Agents).

**$Q(s,a)$** — Action-value function; expected return of action in state (RL).

**$V(s)$** — State-value function; expected return from state (RL).

**$G_t = \sum_{k=0}^{\infty} \gamma^k r_{t+k}$** — Discounted return; $\gamma \in [0,1]$ discount factor (RL).

**$\gamma$** — Discount factor; trades immediate vs future rewards (RL).

**$\alpha$** — Learning rate in TD updates; also significance † (RL/Stats).

**$\delta_t = r_t + \gamma V(s_{t+1}) - V(s_t)$** — Temporal-difference error (RL).

**$\nabla_\theta J(\theta)$** — Policy gradient; REINFORCE/PPO objective gradient (RL).

## 9. Information Science and Measurement

**$\mathrm{Precision@k}, \mathrm{Recall@k}, \mathrm{nDCG@k}$** — Cutoff evaluation metrics (IR/Eval).

**$\mathrm{F1@k}$** — F1 at rank cutoff (IR/Eval).

**$\mathrm{MRR} = \frac{1}{|Q|}\sum_q \frac{1}{\mathrm{rank}_q}$** — Mean reciprocal rank (IR).

**$\mathrm{NDCG} = \frac{\mathrm{DCG}}{\mathrm{IDCG}}$** — Normalized discounted cumulative gain (IR).

**$\mathrm{DCG} = \sum_{i=1}^k \frac{2^{rel_i}-1}{\log_2(i+1)}$** — Discounted cumulative gain (IR).

**$\mathrm{idf}(t) = \log\frac{N}{\mathrm{df}(t)}$** — Inverse document frequency (IR).

**$\mathrm{tf\text{-}idf}(t,d) = \mathrm{tf}(t,d) \cdot \mathrm{idf}(t)$** — Term weighting (IR).

**$H, I, D_{KL}$** — Entropy, mutual information, KL divergence for information measurement (Info Theory).

**$\kappa$** — Cohen's kappa; inter-annotator agreement (IS/Eval).

**$\alpha$ (Krippendorff)** — Inter-rater reliability coefficient (IS/Eval).

## 10. Additional Statistical and Systems Notation

**$\bar{x}, s^2$** — Sample mean and variance (Stats).

**$\hat{p}$** — Estimated proportion/probability (Stats/IR).

**$z = \frac{\hat{p}-p_0}{\sqrt{p_0(1-p_0)/n}}$** — Z-test statistic for proportions (Stats/Eval).

**$\mathrm{SE}(\hat{\theta})$** — Standard error of an estimator (Stats).

**$\mathrm{CI}_{1-\alpha}$** — $(1-\alpha)$ confidence interval (Stats).

**$\mathrm{R}^2 = 1 - \frac{SS_{\mathrm{res}}}{SS_{\mathrm{tot}}}$** — Coefficient of determination (Stats/ML).

**$\mathrm{AIC}, \mathrm{BIC}$** — Akaike/Bayesian information criteria for model selection (Stats/ML).

**$\mathrm{MDL}$** — Minimum description length; compression-based model selection (Stats/ML/IS).

**$\mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$** — Multivariate Gaussian with mean vector and covariance matrix (Stats/ML).

**$\mathrm{softmax}(\mathbf{z})$** — See Section 2; repeated for completeness (DL/NLP).

**$\mathbf{1}$** — All-ones vector/matrix; indicator notation (LA/ML).

**$\mathbb{I}[\cdot]$** — Indicator function: 1 if condition holds, else 0 (ML/Stats).

**$\arg\min_{\boldsymbol{\theta}} \mathcal{L}(\boldsymbol{\theta})$** — Optimization objective notation (ML/DL).

**$\partial \mathcal{L} / \partial \boldsymbol{\theta}$** — Partial derivatives/gradient components (ML/DL).

**$O(\cdot), \Omega(\cdot), \Theta(\cdot)$** — Asymptotic complexity bounds (Algorithms/INF).

**$\tilde{O}(\cdot)$** — Soft-O hiding logarithmic factors (Algorithms).

**$P(X=x)$, $p(x)$** — Discrete probability mass vs continuous density † (Stats).

**$\mathcal{N}(0, \mathbf{I})$** — Standard multivariate normal; common init/noise prior (Stats/DL).

**$\mathrm{KL}(q \| p)$** — KL divergence direction matters; forward vs reverse † (Info Theory).

**$\beta$-VAE, $\beta$-divergence** — Generalized ELBO with KL weight (DL).

**$\mathcal{L}_{\mathrm{NCE}}$** — Noise-contrastive estimation loss (ML/NLP).

**$\mathrm{InfoNCE}$** — Contrastive predictive-coding loss (ML/DL).

## 11. Causal Inference, Time Series and Evaluation Notation

**$\mathrm{do}(X=x)$** — Pearl's intervention operator; distinguishes $P(Y \mid \mathrm{do}(X))$ from observational $P(Y \mid X)$ (Causal/Stats).

**$P(y \mid \mathrm{do}(x))$** — Interventional distribution; causal effect of setting $X=x$ (Causal).

**$Y(x)$ or $Y_x$** — Potential outcome under treatment $x$; Rubin causal model notation (Causal).

**$\tau = \mathbb{E}[Y(1) - Y(0)]$** — Average treatment effect (ATE) (Causal).

**$\mathrm{ATE}, \mathrm{ATT}, \mathrm{ATC}$** — Average treatment effects: overall, on treated, on controls (Causal).

**$\mathrm{OR}, \mathrm{RR}, \mathrm{HR}$** — Odds ratio, risk ratio, hazard ratio; effect measures (Stats/Causal).

**$\hat{\tau}, \hat{\beta}$** — Estimated causal effects/coefficients (Causal/Stats).

**$\mathbf{X} \perp\!\!\!\perp T \mid \mathbf{Z}$** — Conditional independence given covariates $\mathbf{Z}$; ignorability/selection-on-observables (Causal).

**$f(t), y_t$** — Time-indexed functions/series; $t$ denotes time (Time Series).

**$\Delta y_t = y_t - y_{t-1}$** — First difference; stationarity transformation (Time Series).

**$\mathrm{MA}(q), \mathrm{AR}(p), \mathrm{ARMA}(p,q)$** — Moving-average/autoregressive models (Time Series).

**$\mathrm{AUC} = \int_0^1 \mathrm{TPR}(\mathrm{FPR})\,d(\mathrm{FPR})$** — Area under ROC curve (Eval).

**$\mathrm{ECE} = \sum_{m=1}^M \frac{|B_m|}{n} |\mathrm{acc}(B_m) - \mathrm{conf}(B_m)|$** — Expected calibration error over bins (Eval).

**$\mathrm{Brier} = \frac{1}{n}\sum (p_i - y_i)^2$** — Brier score; probabilistic prediction error (Eval).

**$\mathrm{NDCG@}k$** — Normalized discounted cumulative gain at cutoff $k$ (IR/Eval).

**$\mathrm{hit@}k$** — Whether relevant item appears in top-$k$ (IR/Eval).

**$\kappa, \alpha_K$** — Inter-annotator agreement coefficients (IS/Eval).

**$\mathrm{Cohen's}\ \kappa = \frac{p_o - p_e}{1 - p_e}$** — Agreement beyond chance (IS/Eval).

## 12. Neural Architecture and Generative Notation

**$\mathbf{W}_Q, \mathbf{W}_K, \mathbf{W}_V, \mathbf{W}_O$** — Attention projection matrices for queries, keys, values, outputs (DL/NLP).

**$\mathrm{MultiHead}(Q,K,V) = \mathrm{Concat}(\mathrm{head}_1,\ldots,\mathrm{head}_h)\mathbf{W}^O$** — Multi-head attention (DL/NLP).

**$\mathbf{h}_{\text{CLS}}$** — Classification token representation (BERT-style) (NLP/DL).

**$\mathcal{L}_{\mathrm{CL}} = -\log \frac{\exp(\mathrm{sim}(\mathbf{z}_i,\mathbf{z}_j)/\tau)}{\sum_k \exp(\mathrm{sim}(\mathbf{z}_i,\mathbf{z}_k)/\tau)}$** — Contrastive loss (SimCLR/MoCo) (DL).

**$\mathcal{L}_{\mathrm{ELBO}} = \mathbb{E}[\log p(\mathbf{x} \mid \mathbf{z})] - D_{\mathrm{KL}}(q(\mathbf{z}\mid\mathbf{x}) \| p(\mathbf{z}))$** — Evidence lower bound for VAEs (DL).

**$\boldsymbol{\epsilon}_\theta(\mathbf{x}_t, t)$** — Noise-prediction network in diffusion models (DL).

**$\mathbf{x}_t = \sqrt{\bar{\alpha}_t}\mathbf{x}_0 + \sqrt{1-\bar{\alpha}_t}\boldsymbol{\epsilon}$** — Forward diffusion process (DL).

**$\mathcal{L}_{\mathrm{simple}} = \mathbb{E}_{t,\mathbf{x}_0,\boldsymbol{\epsilon}}[\|\boldsymbol{\epsilon} - \boldsymbol{\epsilon}_\theta(\mathbf{x}_t,t)\|^2]$** — DDPM training objective (DL).

**$\mathbf{z} = \mathrm{Enc}(\mathbf{x})$, $\hat{\mathbf{x}} = \mathrm{Dec}(\mathbf{z})$** — Autoencoder encode/decode (DL).

**$q(\mathbf{z} \mid \mathbf{x}) = \mathcal{N}(\boldsymbol{\mu}, \mathrm{diag}(\boldsymbol{\sigma}^2))$** — VAE approximate posterior (DL).

**$\mathcal{L}_{\mathrm{GAN}} = \mathbb{E}[\log D(\mathbf{x})] + \mathbb{E}[\log(1-D(G(\mathbf{z})))]$** — GAN minimax objective (DL).

**$J(\boldsymbol{\theta}) = \mathbb{E}_{\tau \sim \pi_\theta}[R(\tau)]$** — Policy objective; expected return (RL).

**$\hat{A}_t = R_t - V(s_t)$ or GAE** — Advantage estimate / generalized advantage estimation (RL).

**$\mathcal{L}_{\mathrm{PPO}} = \mathbb{E}[\min(r_t(\theta)\hat{A}_t, \mathrm{clip}(r_t(\theta),1-\epsilon,1+\epsilon)\hat{A}_t)]$** — PPO clipped objective (RL).

## 13. Hypothesis Testing, Effect Sizes and Bibliometrics

**$H_0, H_1$** — Null and alternative hypotheses in significance testing (Stats/Eval).

**$\alpha = 0.05$** — Conventional significance threshold; Type-I error rate (Stats/Eval).

**$\beta$, power $= 1-\beta$** — Type-II error rate and test power (Stats/Eval).

**$t$-statistic, $F$-statistic, $\chi^2$** — Test statistics for means, variances, independence (Stats).

**Cohen's $d = \frac{\bar{x}_1 - \bar{x}_2}{s_p}$** — Standardized mean difference effect size (Stats/Eval).

**$\eta^2, \omega^2$** — Variance-explained effect sizes (Stats).

**$\mathrm{OR} = \frac{a/b}{c/d}$** — Odds ratio from $2\times2$ contingency table (Stats/Causal).

**$\kappa$** — Cohen's kappa agreement; also condition number † (IS/Eval/LA).

**Impact factor** — Mean citations per article over window; journal metric (IS/Bibliometrics).

**$h$-index** — Largest $h$ such that $h$ papers each have ≥$h$ citations (IS/Bibliometrics).

**$i10$-index** — Papers with ≥10 citations (IS/Bibliometrics).

**Citation count $c_i$, $C = \sum c_i$** — Raw citation metrics (IS/Bibliometrics).

**$\mathrm{P/R/F1}$ at rank $k$** — Cutoff evaluation metrics (IR/Eval).

**$\mathrm{MRR} = \frac{1}{|Q|}\sum_{q=1}^{|Q|} \frac{1}{\mathrm{rank}_q}$** — Mean reciprocal rank (IR/Eval).

**$\mathrm{nDCG}@k = \frac{\mathrm{DCG}@k}{\mathrm{IDCG}@k}$** — Normalized discounted cumulative gain (IR/Eval).

## 14. Quick-Reference Table

| Symbol | Meaning | Domain |
|--------|---------|--------|
| $\mathbf{x}, \mathbf{X}$ | Vector, data matrix | LA/ML |
| $\boldsymbol{\theta}$ | Model parameters | ML/DL |
| $\mathcal{L}$ | Loss/objective function | ML/DL |
| $\nabla$ | Gradient operator | ML/DL |
| $\eta$ | Learning rate | ML/DL |
| $\mathbb{E}$ | Expectation | Stats |
| $P(\cdot), p(\cdot)$ | Probability | Stats |
| $H(X)$ | Shannon entropy | Info Theory |
| $D_{\mathrm{KL}}$ | KL divergence | Info Theory/ML |
| $\mathrm{softmax}$ | Logits→probabilities | DL/NLP |
| $Q,K,V$ | Attention query/key/value | DL/NLP |
| $\mathrm{tf}, \mathrm{idf}, \mathrm{BM25}$ | Retrieval statistics/function | IR |
| $P@k, R@k, \mathrm{NDCG}$ | Ranking metrics | IR/Eval |
| $\pi, Q, V, \gamma$ | Policy, action-value, state-value, discount | RL |
| $G=(V,E), A, L$ | Graph, adjacency, Laplacian | Graphs/KR |
| $\mathrm{do}(\cdot)$ | Intervention operator | Causal |
| $\mathbb{R}^d, \mathcal{X}, \mathcal{Y}$ | Spaces/sets | LA/ML |
| $\|\cdot\|$ | Norm | LA/ML |
| $\sigma$ | Sigmoid/standard deviation † | DL/Stats |
| $\odot, \otimes$ | Elementwise/Kronecker product | LA/Tensors |
| $\mathrm{softmax}(z/\tau)$ | Temperature-scaled softmax | NLP/DL |
| $\hat{\theta}, \theta^*$ | Estimate, optimum | Stats/ML |
| $\alpha, \beta, \delta, \epsilon$ | Significance, power, confidence, tolerance | Stats/SLT |
| $\mathrm{VCdim}$ | Capacity measure | SLT |
| $\mathrm{Perplexity}$ | LM quality | NLP |
| $\mathrm{BLEU}, \mathrm{ROUGE}, \mathrm{WER}$ | Generation metrics | NLP/Eval |
| $\mathrm{MAP}, \mathrm{MRR}, \mathrm{NDCG}$ | Ranking metrics | IR/Eval |
| $\mathrm{AUC}, \mathrm{ECE}, \mathrm{Brier}$ | Calibration/discrimination | Eval |
| $\mathrm{do}, \mathrm{ATE}$ | Causal operators/effects | Causal |
| $\mathbf{z}, \boldsymbol{\epsilon}$ | Latent, noise variables | DL |

## 15. Conventions and Caveats

Notation varies across source literatures: probability uses $P$/$p$ interchangeably †; loss functions appear as $\mathcal{L}$, $J$, $\ell$ †; vectors bold vs plain †; matrices uppercase bold vs plain †; subscripts for layers ($^{(l)}$) vs time steps ($_t$) are usually distinguished. The corpus adopts the conventions above unless a chapter explicitly states otherwise. Readers should verify symbol definitions in each chapter's local notation section where provided.

## Conclusion

This guide catalogs the mathematical vocabulary of the AIIS corpus. It complements the Master Glossary (CH144) and Technical Terminology (CH145) by covering formal symbols; the reference catalogs (CH136–140) ground these abstractions in concrete algorithms, models, architectures and datasets.

## Cross-References

- Chapter 144 (Master Glossary; AIIS-29-144)
- Chapter 145 (Technical Terminology; AIIS-29-145)
- Chapter 146 (Acronyms; AIIS-29-146)
- Chapter 02 division (AIIS-02-xxx) — mathematical foundations

## References / Further Reading

- Casella, G. & Berger, R. L. (2002). *Statistical Inference* (2nd ed.). Duxbury. — probability/stats notation.
- Shalev-Shwartz, S. & Ben-David, S. (2014). *Understanding Machine Learning*. Cambridge. — SLT/ML notation.
- Goodfellow, I., Bengio, Y. & Courville, A. (2016). *Deep Learning*. MIT Press. — DL notation.
- Manning, C. D., Raghavan, P. & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge. — IR notation.
- Sutton, R. S. & Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2nd ed.). MIT Press. — RL notation.
- Cover, T. M. & Thomas, J. A. (2006). *Elements of Information Theory* (2nd ed.). Wiley. — information theory notation.
