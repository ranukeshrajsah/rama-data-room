---
id: uncertainty-bayesian-networks
title: "Reasoning Under Uncertainty: Bayesian Networks and Probabilistic Inference"
domain: artificial_intelligence
subdomain: reasoning
abstract: "A rigorous treatment of probabilistic reasoning: Bayesian networks, conditional independence, exact and approximate inference algorithms, learning structure and parameters, and applications of probabilistic graphical models."
keywords: ["Bayesian networks", "probabilistic inference", "Bayesian inference", "graphical models", "MCMC", "uncertainty"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Pearl, J. (1988). Probabilistic Reasoning in Intelligent Systems. Morgan Kaufmann."
  - "Koller & Friedman (2009). Probabilistic Graphical Models: Principles and Techniques. MIT Press."
  - "Neapolitan, R. E. (2004). Learning Bayesian Networks. Pearson."
evidence_class: mathematically_proven
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/25_ARTIFICIAL_INTELLIGENCE/11_uncertainty_bayesian_networks.md
document_type: document
last_reviewed: 2026-11-25
---

# Reasoning Under Uncertainty: Bayesian Networks

## The need for probabilistic representation

Real-world reasoning requires handling partial observability, noisy evidence, and causal structure. Symbolic logic cannot express "probably" or "even if"; probability theory provides the formal foundation. A **Bayesian network (BN)** is a directed acyclic graph (DAG) where nodes are random variables and edges encode direct dependencies, together with a **conditional probability distribution (CPD)** `P(X_i | parents(X_i))` for each node.

The joint distribution factorizes as:

```
P(X_1,...,X_n) = Π_i P(X_i | Pa(X_i))
```

This factorization encodes **conditional independence**: a node is independent of its non-descendants given its parents. The graph structure therefore compactly represents the distribution — a BN with `n` binary variables needs only `O(n·k)` parameters for bounded in-degree `k`, versus `2^n` for the full joint table.

## Exact inference

Given evidence `E = e`, inference computes `P(X | e)` via the chain rule applied to the factorization. The key algorithms:

- **Variable elimination (VE)**: sum out variables one at a time, caching intermediate factors. Complexity exponential in the **treewidth** of the moral graph; efficient for sparse networks.
- **Belief propagation (BP)**: message passing on the factor graph; exact on trees, approximate on loopy graphs. **Junction tree algorithm** converts the network to a tree of cliques, exact but exponential in clique size.
- **Bucket elimination**: generalization of VE with bucket ordering heuristics.

 Pearl's **causal inference** extensions compute interventions `P(Y | do(X=x))` by graph surgery (removing incoming edges to X) — distinguishing observation from intervention, the basis of causal Bayesian networks.

## Approximate inference

For large networks, exact inference is infeasible:

- **Sampling**: direct prior sampling; **likelihood weighting** for evidence; **Gibbs sampling** (iteratively sample each variable from its conditional given neighbors); **Metropolis-Hastings**.
- **Variational inference**: approximate the posterior by a simpler distribution (e.g., mean-field) minimizing KL divergence; scales to large models. Used in modern probabilistic programming (Pyro, NumPyro, Stan).
- **Loopy belief propagation**: often works well in practice despite lack of guarantees.
- **Particle filters**: sequential Monte Carlo for temporal models (dynamic Bayesian networks, HMMs).

## Learning

BN learning has two components:

- **Parameter learning**: given structure, estimate CPDs from data via maximum likelihood (closed form for discrete variables) or Bayesian methods (Dirichlet priors; posterior predictive). EM handles missing data.
- **Structure learning**: discovering the DAG from data is NP-hard (Chickering 1996, for general scores). Constraint-based methods (PC algorithm, FCI for latent confounders) use conditional independence tests; score-based methods maximize a score like BDeu or BIC over DAG space using local search (hill climbing, simulated annealing); hybrid methods combine both. Ordering-based methods search over topological orderings. Modern tools: `bnlearn`, `pgmpy`, Tetrad.

Interventional data (from experiments) identifies causal structure better than observational data; constraint-based methods like FCI handle latent variables but with weaker identifiability guarantees.

## Related graphical models

- **Markov random fields (MRFs)**: undirected graphs encoding symmetric dependencies; used in image analysis (Ising models), spatial statistics.
- **Factor graphs**: bipartite representation unifying directed/undirected models; basis of BP algorithms.
- **Dynamic Bayesian networks (DBNs)**: extend BNs over time (HMMs are a special case); used in robotics, speech, bioinformatics.
- **Influence diagrams**: BNs augmented with decision and utility nodes — the graphical representation of sequential decision making under uncertainty.

## Applications

- **Medical diagnosis**: QMR-DT (Heckerman et al., 1992), Pathfinder; modern clinical decision support.
- **Risk assessment**: reliability engineering, fraud detection, credit scoring.
- **Bioinformatics**: gene regulatory networks, protein structure (early applications).
- **Recommender systems**: probabilistic models of user behavior.
- **Causal inference**: epidemiology, economics (Pearl's framework; used in policy evaluation).
- **Probabilistic programming**: BNs are a special case of the broader PP paradigm (Stan, Pyro, Anglican) enabling flexible model specification.

## Strengths and limitations

**Strengths**: principled handling of uncertainty, explicit causal structure, interpretable parameters, well-understood inference. **Limitations**: structure learning is hard and data-hungry; exact inference scales poorly with treewidth; continuous variables require discretization or specialized distributions; representing high-dimensional dependencies (images, text) is infeasible — which is why deep learning has largely displaced BNs for perception, while BNs remain valuable for structured, low-dimensional, auditable reasoning.

## Bayesian networks formalism

A Bayesian network is a directed acyclic graph (DAG) where nodes represent random variables and edges represent direct dependencies. Each node has a conditional probability table (CPT) specifying the probability of its states given its parents. The joint distribution factorizes as

`P(X1, ..., Xn) = Π_i P(Xi | Parents(Xi))`.

This factorization allows efficient representation and inference. For example, a network with 10 binary variables has `2^10 = 1024` joint states, but if each node has at most 3 parents, the number of parameters is manageable.

## Inference algorithms

Exact inference computes posterior probabilities by enumerating or factoring the joint distribution. Variable elimination is a common algorithm: it eliminates variables one by one by summing over their values and multiplying factors. This can be efficient for sparse networks but may suffer from exponential complexity in the treewidth.

Belief propagation is a message-passing algorithm that works on trees and polytree networks. For general DAGs, it is approximate. Junction tree algorithms convert the network into a tree of clusters for exact inference. These algorithms are powerful but may be expensive for large networks.

Approximate inference uses sampling or variational methods. Gibbs sampling iteratively samples each variable conditioned on its neighbors. Metropolis-Hastings is more general but may mix slowly. Variational inference approximates the posterior with a simpler distribution, such as a mean-field approximation. These methods scale to large networks but provide approximate results.

## Learning Bayesian networks

Learning a Bayesian network involves two tasks: structure learning and parameter learning. Structure learning identifies the DAG; parameter learning estimates the CPTs.

Structure learning can be constraint-based (using conditional independence tests), score-based (optimizing a scoring function such as BIC), or hybrid. Constraint-based methods are fast but may be sensitive to test errors. Score-based methods are more robust but can be computationally expensive. Hybrid methods combine both.

Parameter learning can be done with complete data (using maximum likelihood or Bayesian estimation) or incomplete data (using EM or MCMC). With complete data, the MLE for a CPT entry is the empirical frequency. With incomplete data, EM iteratively estimates missing values and updates parameters.

## Worked example: medical diagnosis

Consider a Bayesian network for medical diagnosis. Nodes represent symptoms (fever, cough, fatigue) and diseases (flu, COVID, pneumonia). Edges represent causal relationships: diseases cause symptoms. CPTs specify the probability of symptoms given diseases.

Inference computes the posterior probability of diseases given observed symptoms. For example, if a patient has fever and cough, the network can compute `P(Flu | Fever, Cough)`. This requires marginalizing over unobserved variables and applying Bayes' rule.

Learning can be done from electronic health records. Structure learning identifies relationships between diseases and symptoms. Parameter learning estimates probabilities from historical data. However, data may be incomplete or biased, requiring careful preprocessing.

## Comparison of inference methods

| Method | Exactness | Scalability | Best use |
|---|---|---|---|
| Variable elimination | Exact | Low-medium | Small networks |
| Belief propagation | Exact on trees | Medium | Sparse networks |
| Junction tree | Exact | Low | Complex networks |
| Gibbs sampling | Approximate | High | Large networks |
| Variational inference | Approximate | High | Very large networks |

## Applications

Bayesian networks are used in medical diagnosis, risk assessment, fraud detection, and recommendation systems. They provide a principled way to handle uncertainty and support explanation through probability calculations.

## Exercises

1. Construct a simple Bayesian network and compute a posterior probability.
2. Compare variable elimination and Gibbs sampling for a medium-sized network.
3. Explain how structure learning works in Bayesian networks.
4. Discuss the challenges of learning from incomplete data.
5. Propose a hybrid system that combines Bayesian networks with machine learning.

## Practical recommendations

Choose the simplest network structure that captures the domain. Use exact inference for small networks and approximate inference for large ones. Validate parameters with domain experts. Test for accuracy, calibration, and robustness. Document assumptions and limitations. Finally, integrate Bayesian networks with other AI components rather than treating them as isolated.

## Deeper mathematical foundations

Bayesian networks are based on Bayes' theorem: `P(A|B) = P(B|A)P(A)/P(B)`. This simple formula allows updating beliefs in light of new evidence. In a Bayesian network, the joint distribution factorizes according to the graph structure, enabling efficient computation.

The Markov condition states that a node is conditionally independent of its non-descendants given its parents. This allows the joint distribution to be factorized as a product of local conditional probabilities. This factorization is the key to efficient inference.

D-separation is a graphical criterion for determining conditional independence. Two nodes are d-separated if all paths between them are blocked by a collider or a non-collider in the conditioning set. This criterion allows reasoning about independence without computing probabilities.

## Inference algorithms in detail

Variable elimination is a general algorithm for exact inference. It eliminates variables one by one by summing over their values and multiplying factors. The order of elimination affects efficiency: eliminating variables with high connectivity first can reduce complexity. The complexity is exponential in the treewidth of the network.

Belief propagation is a message-passing algorithm that works on trees and polytree networks. For general DAGs, it is approximate. Junction tree algorithms convert the network into a tree of clusters for exact inference. These algorithms are powerful but may be expensive for large networks.

Approximate inference uses sampling or variational methods. Gibbs sampling iteratively samples each variable conditioned on its neighbors. Metropolis-Hastings is more general but may mix slowly. Variational inference approximates the posterior with a simpler distribution, such as a mean-field approximation. These methods scale to large networks but provide approximate results.

## Learning Bayesian networks in detail

Structure learning can be constraint-based, score-based, or hybrid. Constraint-based methods use conditional independence tests to identify edges. They are fast but may be sensitive to test errors. Score-based methods optimize a scoring function such as BIC or AIC. They are more robust but can be computationally expensive. Hybrid methods combine both.

Parameter learning can be done with complete data (using maximum likelihood or Bayesian estimation) or incomplete data (using EM or MCMC). With complete data, the MLE for a CPT entry is the empirical frequency. With incomplete data, EM iteratively estimates missing values and updates parameters.

## Case studies

In medicine, Bayesian networks are used for diagnosis, prognosis, and treatment planning. They combine medical knowledge with patient data to compute probabilities of diseases and outcomes. However, they require large amounts of data and careful validation.

In finance, Bayesian networks are used for fraud detection, credit scoring, and risk assessment. They model dependencies between variables such as income, credit history, and transaction patterns. However, they may be vulnerable to adversarial attacks.

In engineering, Bayesian networks are used for fault diagnosis, reliability analysis, and predictive maintenance. They model dependencies between components and failure modes. However, they may be limited by the quality of the underlying models.

## Exercises: advanced Bayesian network problems

1. Implement variable elimination for a small Bayesian network.
2. Compare exact and approximate inference for a medium-sized network.
3. Explain how d-separation works in Bayesian networks.
4. Design a structure learning algorithm for a specific domain.
5. Discuss the challenges of learning from incomplete data.

## Practical recommendations

Choose the simplest network structure that captures the domain. Use exact inference for small networks and approximate inference for large ones. Validate parameters with domain experts. Test for accuracy, calibration, and robustness. Document assumptions and limitations. Finally, integrate Bayesian networks with other AI components rather than treating them as isolated.

A useful test is to ask whether the network can handle uncertainty and provide explanations. If it cannot, consider adding probabilistic reasoning or explanation facilities. If it cannot scale, consider approximate inference or hybrid approaches. If it cannot handle change, consider incremental learning and updating. Bayesian networks are ultimately about building systems that are not only accurate but also trustworthy and maintainable.

## A worked inference example

Suppose a Bayesian network has three binary variables: `Disease` (D), `Fever` (F), and `Cough` (C). The CPTs are:

- `P(D=1) = 0.1`
- `P(F=1|D=1) = 0.8`, `P(F=1|D=0) = 0.1`
- `P(C=1|D=1) = 0.6`, `P(C=1|D=0) = 0.3`

Given `F=1` and `C=1`, we want `P(D=1|F=1,C=1)`. Using Bayes' rule:

`P(D=1|F=1,C=1) = P(F=1,C=1|D=1)P(D=1) / P(F=1,C=1)`.

Assuming conditional independence given D, `P(F=1,C=1|D=1) = P(F=1|D=1)P(C=1|D=1) = 0.8*0.6 = 0.48`. Similarly, `P(F=1,C=1|D=0) = 0.1*0.3 = 0.03`. Then:

`P(D=1|F=1,C=1) = 0.48*0.1 / (0.48*0.1 + 0.03*0.9) = 0.048 / (0.048 + 0.027) ≈ 0.64`.

This example illustrates how Bayesian networks combine prior knowledge with evidence to update beliefs.

## Practical considerations

When building a Bayesian network, start with domain knowledge to define the structure. Use data to estimate parameters, but validate with experts. Choose inference methods based on network size and accuracy requirements. For large networks, consider approximate inference or hybrid approaches. Always test for calibration and robustness.

A Bayesian network is not a black box; it provides a transparent representation of probabilistic dependencies. This makes it suitable for domains where explanation and auditability are important, such as medicine, finance, and engineering. However, it requires careful modeling and validation to ensure that the learned probabilities are accurate and reliable.

## References within the treatise




Pearl (1988); Koller & Friedman (2009); Neapolitan (2004); Heckerman et al. (1992); Chickering (1996); Pearl (2009) *Causality* for causal extensions.

## Variable elimination: a precise trace

Variable elimination (VE; Zhang & Poole 1994) is the workhorse exact-inference algorithm and worth understanding mechanically. Given query `P(X | e)`, it computes the unnormalized posterior as a product of factors — one per CPT — then eliminates all non-query, non-evidence variables by summing them out, one at a time:

```
1. Restrict every factor to evidence assignments (drop incompatible rows).
2. While uneliminated variables remain:
     pick variable v; let F = all factors mentioning v
     new_factor = Σ_v ∏_{f ∈ F} f     (sum-product over v's values)
     replace F by new_factor in the factor set
3. Normalize the remaining product over X to get P(X | e).
```

The magic is that intermediate factors *memoize* shared subcomputations — the same trick as dynamic programming. Complexity is governed not by network size but by the **induced width** (treewidth of the moral graph under the elimination ordering): each elimination step materializes a factor over the union of scopes of the factors involving `v`, so the largest such scope size dominates memory and time. Good orderings (min-fill, min-degree) keep induced width small on sparse graphs; adversarial orderings can make even a 20-node network exponential. This is why exact inference is excellent for medical/diagnostic networks (low treewidth by construction) and hopeless for grid-like MRFs over images (treewidth ~ image width).

A subtlety: VE computes *marginals*; computing `P(X,Y | e)` for many pairs independently re-does work — junction-tree algorithms instead calibrate once and answer all marginals in the cliques containing the variables.

## d-separation, colliders, and explaining away

Three canonical patterns govern BN reasoning:

- **Chain/fork (common cause/effect)**: `A → B → C` or `A ← B → C`. A and C are dependent marginally but **independent given B** — observing the mediator blocks the path.
- **Collider**: `A → C ← B`. A and B are marginally independent but **dependent given C** — this is *explaining away*: observing C=1 (a common effect) makes A and B compete as explanations. Medical example: two diseases (flu, pneumonia) both cause fever; observing fever makes the diseases *negatively* correlated — learning the patient has flu *lowers* the probability of pneumonia, holding other evidence fixed. This is exactly the non-intuitive inference that makes BNs powerful and that naive Bayes cannot express.
- **The explaining-away computation**: with `P(F|Flu)=0.8`, `P(F|Pneu)=0.6`, equal priors, `P(F=1) = 0.5·0.8 + 0.5·0.6 = 0.7`. Then `P(Flu=1|F=1) = 0.8·0.5/0.7 ≈ 0.571`, and `P(Pneu=1|F=1,Flu=1) = 0.6·0.5/(0.6·0.5 + 0.4·0.5·? )` — more precisely, conditioning on both diseases: `P(F=1|Flu=1,Pneu=1) ≈ 1 − (0.2·0.4) = 0.92` (independence given parents), so `P(Pneu=1|F=1,Flu=1) = 0.6·P(Pneu=1)·P(Flu=1)/P(F=1,Flu=1)` reduces to showing Pneumonia's posterior *drops* once Flu explains the fever.

## Structure learning mechanics

**Constraint-based** methods like the **PC algorithm** (Spirtes & Glymour) work by testing conditional independencies: start with a complete graph, remove edges `X—Y` if `X ⊥ Y | S` for some conditioning set `S`, then orient v-structures (`X→Z←Y` when `X ⊥̸ Y` but both connect to Z). PC is polynomial in tests but each test needs data; errors compound. **FCI** extends it to latent confounders by allowing bidirected edges `X↔Y` (unobserved common cause) and marking uncertain orientations.

**Score-based** methods search DAG space maximizing `score(G) = log P(data|G) − penalty(G)`. BIC penalizes `|params|·log(n)/2`; BDeu adds Dirichlet priors. Search is over equivalence classes (CPDAGs) because many DAGs encode the same distribution — the space is still super-exponential, so hill climbing with edge add/delete/reverse moves and random restarts is standard (the `bnlearn` package). Chickering (1996) proved exact structure learning is NP-hard even with infinite data; with finite data the score surface has local optima, making restarts and order-based search (Teyssier & Koller) important.

**Hybrid** methods (MMHC, max-min hill climbing) use PC-style independence tests to restrict the search space, then score-based hill climbing within it — faster than pure score search, more robust than pure constraint methods.

## Approximate inference in practice

- **Gibbs sampling**: for each variable in turn, sample from `P(X_i | X_{−i}, e)` — computable locally from the Markov blanket (parents, children, children's other parents). Guaranteed to converge to the posterior for finite discrete chains but can mix slowly when variables are strongly correlated (e.g., explaining-away clusters).
- **Metropolis-Hastings**: propose a change to one or more variables, accept with probability `min(1, P(new)/P(old) · proposal_ratio)`. More general than Gibbs (works for continuous variables via proposals like Gaussian random walks) but typically mixes worse.
- **Variational inference**: choose a tractable family `q(x;φ)` (mean-field: `q = ∏ q_i(x_i)`; structured: `q` shares the graph) and minimize `KL(q || p)` — equivalent to maximizing the evidence lower bound (ELBO). Deterministic, fast, but biased when the true posterior is multimodal (mean-field notoriously underestimates variance).
- **Loopy BP**: run belief propagation on graphs with cycles. No guarantees, but empirically strong on sparse, weakly-loopy networks — and it powers much of modern probabilistic programming inference when combined with variational methods.
- **Particle methods**: sequential Monte Carlo maintains weighted samples; resampling concentrates mass on likely regions. Standard for temporal models (DBNs, HMMs) where the state space is large.

## Exercises (continued)

1. For the chain `A → B → C` with all binary variables, write the CPT factorization and compute `P(A=1, C=1)` by variable elimination, eliminating B first. Show the intermediate factor.
2. Construct a 4-node collider example `T1 → Accident ← T2` and compute `P(T1=careless | Accident=1, T2=careless)` vs `P(T1=careless | Accident=1)` — demonstrate explaining away numerically.
3. Explain why exact inference is exponential in *treewidth*, not node count; give an example of a 100-node network with treewidth 2 (tractable) and argue why a 20-node grid has treewidth ~5.
4. Compare PC algorithm and BIC hill-climbing on: (a) runtime, (b) robustness to finite-sample independence-test errors, (c) ability to represent latent confounders.
5. Describe when variational inference fails badly (multimodal posteriors) and which alternative (e.g., annealed importance sampling, sequential Monte Carlo) would recover.

## Further reading

- Koller & Friedman (2009), *Probabilistic Graphical Models* — the definitive modern text (MIT Press).
- Pearl (1988), *Probabilistic Reasoning in Intelligent Systems* — the founding monograph.
- Neapolitan (2004), *Learning Bayesian Networks* — structure-learning focus.
- Murphy (2012), *Machine Learning: A Probabilistic Perspective*, Ch. 12 — accessible treatment.
- Spirtes, Glymour & Scheines (2000), *Causation, Prediction, and Search* — constraint-based causal discovery.
