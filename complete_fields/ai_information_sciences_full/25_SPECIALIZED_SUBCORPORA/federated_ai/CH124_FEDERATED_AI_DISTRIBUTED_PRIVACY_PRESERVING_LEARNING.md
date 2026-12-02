---
domain_id: AIIS-25-124
title: Federated AI — Federated and Privacy-Preserving Distributed Learning
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [federated learning, distributed learning, privacy-preserving ML, FedAvg, secure aggregation, differential privacy, edge AI, cross-device learning]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/federated_ai/CH124_FEDERATED_AI_DISTRIBUTED_PRIVACY_PRESERVING_LEARNING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Federated AI — Federated and Privacy-Preserving Distributed Learning

## Abstract

Federated learning (FL) trains machine learning models on decentralized data without centralizing it: clients (devices, hospitals, banks) train locally and share only model updates with a coordinating server, which aggregates them into a global model. Introduced by McMahan et al. (2017) with FedAvg, FL has become a major subfield motivated by data-privacy regulation (GDPR), data-sovereignty requirements and practical constraints (bandwidth, latency) that make raw-data centralization infeasible. The field encompasses algorithmic variants addressing statistical heterogeneity (FedProx, FedNova, SCAFFOLD), personalization methods, robust aggregation against Byzantine clients, secure aggregation and differential privacy for formal guarantees, and systems research on cross-device vs. cross-silo deployments. Evidence is [ESTABLISHED] for FedAvg-class algorithms on standard benchmarks and for large-scale deployments (e.g., Google's Gboard); it is [EMERGING] for FL with foundation models and [CONTESTED] on whether FL alone provides meaningful privacy — gradient leakage attacks show that shared updates can reveal training data without additional protections. Open problems include personalization at scale, handling extreme non-IID data, formal privacy-utility trade-offs, fairness across clients, and trustworthy evaluation in real deployments.

## Keywords

federated learning, distributed learning, FedAvg, privacy-preserving machine learning, secure aggregation, differential privacy, non-IID data, edge computing

## 1. Motivation and Formal Setting

Centralized ML assumes training data can be pooled on one machine or cluster. Three forces challenge this: *privacy regulation* (GDPR, HIPAA, sector rules restrict data movement), *data sovereignty* (jurisdictions and organizations require data to remain under local control), and *practical constraints* (mobile devices generate data locally but lack bandwidth/storage to upload it; cross-silo data is legally or competitively sensitive) [ESTABLISHED]. FL proposes a middle ground: computation moves to the data rather than data moving to computation [ESTABLISHED].

The canonical FL problem: $K$ clients each hold a local dataset $D_k$ drawn from distribution $P_k$; the goal is to learn a global model $w$ minimizing the weighted empirical risk

$$\min_w \; F(w) = \sum_{k=1}^{K} \frac{n_k}{n} F_k(w), \quad F_k(w) = \frac{1}{n_k} \sum_{i \in D_k} \ell(w; x_i, y_i),$$

where $n_k = |D_k|$ and $n = \sum_k n_k$ [ESTABLISHED]. Two regimes dominate: *cross-device* FL (millions of unreliable mobile/IoT clients, small data each, e.g., Gboard) and *cross-silo* FL (few reliable institutional clients, large sensitive datasets, e.g., hospitals, banks) [ESTABLISHED]. The statistical challenge is that $P_k$ varies across clients — *statistical heterogeneity* or non-IID data — which breaks the IID assumptions underlying most distributed optimization [ESTABLISHED].

## 2. Federated Averaging and Optimization Foundations

FedAvg (McMahan et al., 2017) is the foundational algorithm: in each round, the server broadcasts the current global model; each selected client performs several steps of local SGD on its data; the server averages the returned models weighted by dataset size:

$$w_{t+1} = \sum_{k \in S_t} \frac{n_k}{\sum_{j \in S_t} n_j} w_{k,t},$$

where $S_t$ is the sampled client subset [ESTABLISHED]. FedAvg converges well when clients are IID and perform few local epochs, but *client drift* — local models diverging toward their own optima — degrades convergence under non-IID data or many local steps [ESTABLISHED].

Subsequent work addresses this: *FedProx* (Li et al., 2020) adds a proximal term $\frac{\mu}{2}\|w - w_t\|^2$ to local objectives to limit drift; *FedNova* (Wang et al., 2020) normalizes local updates to correct objective inconsistency from varying local step counts; *SCAFFOLD* (Karimireddy et al., 2020) uses control variates to correct client drift; *FedOpt* (Reddi et al., 2021) applies server-side adaptive optimizers (Adam, momentum) to aggregated updates, improving convergence [ESTABLISHED]. *FedAdam* and related adaptive variants further stabilize training [ESTABLISHED]. Communication compression — quantization, sparsification, sketching — reduces the dominant cost in cross-device FL [EMERGING].

## 3. Statistical Heterogeneity and Personalization

Non-IID data is the central challenge of practical FL. When client distributions differ substantially — different languages on phones, different diseases in hospitals — a single global model underfits local patterns [ESTABLISHED]. Two strategies address this: *federated multitask learning* (e.g., Smith et al., 2017, MOCHA; Marfoq et al., 2021) learns related but distinct models per client or cluster, sharing structure through regularization; and *personalization* methods adapt the global model to each client post-training [ESTABLISHED].

Personalization approaches include: *fine-tuning* the global model locally (FedAvg + local adaptation); *per-client heads* with shared representations (FedPer, Arivazhagan et al., 2019); *meta-learning* formulations (per-FL, Fallah et al., 2020) that optimize for fast adaptation; *mixture-of-experts* approaches where clients select from a shared expert pool (e.g., FedMoE); and *hypersnetwork*-based methods generating client-specific weights [EMERGING]. The right level of personalization — global vs. local vs. clustered — is an open design problem [CONTESTED]. Clustered FL (e.g., CFL, Sattler et al., 2021) groups similar clients and trains per-cluster models [EMERGING].

## 4. Privacy and Security in Federated Learning

FL alone does not guarantee privacy — a critical [ESTABLISHED] finding. Gradient updates can leak sensitive information: *gradient inversion* attacks (Zhu et al., 2019) reconstruct training inputs from shared gradients; *membership inference* attacks determine whether a record was in a client's training set; and *property inference* reveals aggregate attributes. Consequently, FL must be combined with formal privacy mechanisms [ESTABLISHED].

*Secure aggregation* (Bonawitz et al., 2017) uses cryptographic protocols so the server only sees the sum of client updates, not individual updates — protecting against an honest-but-curious server. *Differentially private FL* adds noise to client updates or aggregated updates, providing $(\varepsilon,\delta)$-DP guarantees at a utility cost (see Trustworthy AI chapter; AIIS-25-123) [ESTABLISHED]. *Homomorphic encryption* allows aggregation over encrypted updates but is computationally expensive at scale [EMERGING]. *Trusted execution environments* (TEEs) provide hardware-based isolation but introduce new trust assumptions [EMERGING].

*Byzantine robustness* addresses malicious clients submitting poisoned updates: robust aggregation rules (Krum, trimmed mean, median) limit the influence of outliers [ESTABLISHED]. *Backdoor attacks* — where a malicious client embeds a trigger causing misclassification — are harder to detect and remain an active research area [EMERGING]. The honest assessment is that FL provides *privacy by design* but requires additional mechanisms for *privacy guarantees* and *security guarantees* [ESTABLISHED].

## 5. Systems and Deployment

FL systems must handle unreliable clients, heterogeneous hardware, intermittent connectivity and massive scale [ESTABLISHED]. Cross-device FL (mobile) faces dropout, battery constraints, network heterogeneity and strict latency requirements; systems use client sampling (e.g., select a small fraction per round), asynchronous aggregation, and hierarchical aggregation (edge servers aggregating locally before cloud) to manage scale [ESTABLISHED]. Google reported FL for Gboard next-word prediction across millions of devices (Hard et al., 2018) — the canonical large-scale deployment [ESTABLISHED].

Cross-silo FL (hospitals, banks) faces fewer connectivity issues but stricter privacy/compliance requirements and smaller client counts; it often uses more rounds and heavier local computation [ESTABLISHED]. Frameworks include TensorFlow Federated (TFF), PySyft/OpenMined, Flower, FedML, NVIDIA FLARE and FedScale [ESTABLISHED]. Production deployments span healthcare (MELLODDY consortium for drug discovery, Sheller et al., 2020), finance (anti-money-laundering across banks), and mobile applications (keyboard prediction, emoji suggestion) [ESTABLISHED]. Edge computing infrastructure (Chapter 85; AIIS-17-085) provides the substrate for cross-device FL [ESTABLISHED].

## 6. Federated Foundation Models and Emerging Directions

Applying FL to foundation models — LLMs, vision-language models — is an active frontier [EMERGING]. Challenges include: model size exceeding device memory; communication costs of transmitting large model updates; alignment/fine-tuning under privacy constraints; and evaluation without centralized data. Approaches include federated parameter-efficient fine-tuning (LoRA adapters shared instead of full models), federated instruction tuning, and split learning (partitioning model between client and server) [EMERGING]. *Federated RL* and *federated analytics* extend the paradigm beyond supervised learning [EMERGING].

*Vertical FL* addresses settings where clients share the same samples but different features (e.g., bank and retailer both know a customer but different attributes) — requiring secure multi-party computation or entity alignment [EMERGING]. *Unsupervised/self-supervised FL* trains representations without labels, useful where labeling is centralized-sensitive [EMERGING]. *FL for personalization at scale* — adapting a single global model to millions of users — is an open systems problem [HYPOTHESIS]. *Split learning* partitions a neural network between client and server: the client computes forward passes up to a cut layer and sends activations; the server completes forward and backward passes and returns gradients — reducing client computation but exposing activations to the server, with privacy depending on what's shared [EMERGING]. *Hybrid FL* combines federated training with secure enclaves or homomorphic encryption for stronger guarantees at higher cost [EMERGING].

## 7. Evaluation, Benchmarks and Open Problems

FL evaluation differs from centralized ML: metrics include communication cost (rounds × model size), client participation rates, wall-clock time, and the *fairness* of performance across clients (not just average accuracy) [ESTABLISHED]. Benchmarks include LEAF (Caldas et al., 2018), FedScale, and adaptations of standard datasets to non-IID partitions (Dirichlet splits) [ESTABLISHED]. A critical gap is that simulation benchmarks may not reflect real-world non-IID structure — real heterogeneity is often more complex than Dirichlet partitions [CONTESTED].

Open problems include: convergence guarantees under realistic non-IID and partial participation; privacy-utility-fairness trade-offs under formal DP; detecting and mitigating sophisticated poisoning/backdoor attacks; personalization that doesn't sacrifice global utility; FL for foundation models; and trustworthy evaluation in deployments where the server cannot inspect client data [EMERGING]. A deeper [HYPOTHESIS] question is whether FL's privacy benefits justify its complexity costs compared to simpler alternatives (data anonymization, synthetic data, secure enclaves) in specific deployments.

## 8. Limitations and Failure Modes

FL inherits and amplifies several failure modes [ESTABLISHED]. *Statistical heterogeneity* slows convergence and can produce models worse than local training if not handled. *System heterogeneity* (device capabilities, connectivity) creates stragglers and biases toward powerful devices. *Privacy leakage* through gradients is a serious concern without additional protections. *Poisoning and backdoor attacks* from malicious clients can compromise the global model. *Fairness* across clients is not guaranteed — clients with more data or better connectivity dominate the global model. *Evaluation opacity* — the server cannot inspect client data — makes debugging and auditing difficult. These are not edge cases but structural features of the federated setting [ESTABLISHED].

## 9. Algorithmic Details

FedAvg pseudocode (cross-device, synchronous rounds):

```
Server: initialize w_0
for round t = 1..T:
    S_t = sample K clients (fraction C of total)
    for each client k in S_t (in parallel):
        w_{k,t} = ClientUpdate(w_{t-1}, D_k)
        # ClientUpdate: E local epochs of SGD on D_k
    w_t = Σ_{k∈S_t} (n_k / Σ_j n_j) · w_{k,t}
```

FedProx modifies the local objective to $F_k(w) + \frac{\mu}{2}\|w - w_t\|^2$, where $\mu$ controls the proximal penalty; $\mu=0$ recovers FedAvg and large $\mu$ approximates local-only training — a tunable interpolation between global and local models [ESTABLISHED].

For DP-FL, the standard approach adds Gaussian noise to the aggregated update: after secure aggregation computes $\bar{g} = \frac{1}{K}\sum_k g_k$, the server (or a distributed noise-generation protocol) adds $\mathcal{N}(0, \sigma^2 C^2 I)$ noise calibrated to a target $(\varepsilon,\delta)$ under RDP composition across rounds [ESTABLISHED]. Per-client gradient clipping bounds sensitivity; the noise multiplier trades privacy for utility. *Shuffling* and *amplification by subsampling* improve privacy-utility trade-offs [EMERGING].

## 10. Threat Model and Attack Taxonomy

FL's threat model is richer than centralized ML [ESTABLISHED]. *Honest-but-curious* servers see only aggregated updates (with secure aggregation) but could attempt reconstruction; malicious servers could deviate from protocol; malicious clients could submit crafted updates. Attacks include: *gradient inversion/data reconstruction* (Zhu et al., 2019 — reconstruct inputs from gradients, feasible when batch size is small or model is shallow); *membership inference* (determine if a record was in a client's data); *property inference* (learn aggregate attributes like "client has disease X"); *poisoning* (label flipping, gradient manipulation degrading global model); *backdoor attacks* (Bagdasaryan et al., 2020 — embed triggers causing targeted misclassification while preserving accuracy); and *free-riding* (clients contributing little but benefiting from global model) [ESTABLISHED].

Defenses are layered: secure aggregation prevents server-side inspection; robust aggregation (Krum, trimmed mean, coordinate-wise median) limits Byzantine influence; anomaly detection flags suspicious updates; DP bounds information leakage; and audit trails enable post-hoc investigation [ESTABLISHED]. No single defense covers all threats — a [CONTESTED] finding is that robustness, privacy and utility form a three-way trade-off where improving one often degrades another [ESTABLISHED].

## 11. Systems Architecture and Engineering

Production FL systems are complex distributed systems [ESTABLISHED]. Components include: *client runtime* (on-device training code, often via TensorFlow Lite or ONNX Runtime); *aggregation server* (coordinates rounds, aggregates updates); *secure aggregation* module (cryptographic protocols); *model repository* (versioned global models); *orchestration* (scheduling, fault tolerance, client selection); and *monitoring* (convergence, drift, attack detection) [ESTABLISHED]. Cross-device deployments add mobile-specific concerns: battery-aware scheduling, network-aware participation, differential privacy on-device, and federated analytics for debugging without raw data [ESTABLISHED].

Hierarchical FL introduces edge aggregators between clients and cloud — improving latency and reducing cloud load but adding trust assumptions [EMERGING]. *Asynchronous FL* removes the round barrier, improving straggler tolerance but complicating convergence guarantees [EMERGING]. The systems literature increasingly borrows from federated databases and peer-to-peer systems for scalability [EMERGING].

## 12. Evaluation in Practice and Deployment Evidence

Real-world FL evaluation extends beyond accuracy: metrics include communication cost, energy consumption, time-to-convergence, client participation rates, fairness across clients, and privacy budget consumed [ESTABLISHED]. Production case studies: Google Gboard (next-word prediction, emoji suggestion — Hard et al., 2018), Apple's differential-privacy-preserving emoji suggestions, MELLODDY (federated drug discovery across pharma — Sheller et al., 2020), and banking consortia for fraud/AML detection [ESTABLISHED]. These deployments reveal practical challenges: non-IID data is more complex than Dirichlet partitions; client participation is unpredictable; debugging without data access is hard; and regulatory compliance requires demonstrable privacy guarantees, not just architectural separation [ESTABLISHED].

A [CONTESTED] finding is that FL's benefits may be overstated for some use cases: when data can be legally shared with proper anonymization, centralized training with DP may be simpler and more accurate than FL; FL's value is highest when data *cannot* move for legal or competitive reasons [CONTESTED].

## 13. Open Problems and Research Agenda

Open problems [EMERGING] include: FL with foundation models (communication-efficient fine-tuning, federated instruction tuning); vertical FL at scale; FL under formal privacy with minimal utility loss; detecting sophisticated backdoors; personalization that preserves global utility; FL for reinforcement learning and sequential decision-making; and trustworthy evaluation without centralized data inspection. A [HYPOTHESIS] frontier is *federated world models* — training shared world models across distributed agents without centralizing their experience [EMERGING].

## 14. Historical Development and Comparative Positioning

Federated learning emerged from three converging threads [HISTORICAL]: distributed optimization research (parallel SGD, 2011–2014), privacy-preserving data mining (secure multiparty computation, differential privacy), and mobile/edge computing (data generated on devices). McMahan et al.'s 2017 paper "Communication-Efficient Learning of Deep Networks from Decentralized Data" crystallized the field by showing FedAvg works on real mobile keyboard data [HISTORICAL]. Early work (2017–2019) focused on FedAvg variants and non-IID convergence; 2019–2021 brought personalization, robust aggregation and secure aggregation; 2021–2024 expanded to foundation models, vertical FL and production deployments [HISTORICAL].

Comparatively, FL sits between *data anonymization* (perturb data, centralize) and *secure multi-party computation* (compute on encrypted data): FL shares model updates (less leakage than raw data but more than DP-protected aggregates), while MPC shares nothing but pays heavy cryptographic cost [ESTABLISHED]. FL's advantage is scalability and practicality; its disadvantage is weaker formal guarantees without add-ons [ESTABLISHED]. Split learning and split federated learning partition models between client and server, trading FL's update-sharing for activation-sharing — useful for resource-constrained clients but with different privacy properties [EMERGING].

## 15. Fairness and Equity in Federated Settings

FL introduces fairness dimensions absent in centralized ML [EMERGING]. *Client fairness*: clients with more data, better connectivity or easier distributions contribute more to the global model and may receive disproportionate benefit — a "rich get richer" dynamic [ESTABLISHED]. *Group fairness*: demographic disparities can be amplified if protected groups are concentrated in certain clients (e.g., non-IID by geography correlating with demographics) [EMERGING]. *Participation fairness*: clients unable to participate (old devices, poor connectivity) are systematically excluded [ESTABLISHED].

Mitigations include weighted aggregation schemes that account for client heterogeneity, clustered FL that respects client similarity, incentive mechanisms rewarding contribution, and DP noise allocation strategies that don't disproportionately harm small-data clients [EMERGING]. Measuring fairness in FL is harder than centralized because the server cannot inspect client data distributions — requiring federated fairness metrics computed from shared statistics [EMERGING]. The deeper [CONTESTED] question is whether FL's privacy benefits can be realized without exacerbating existing inequalities in who benefits from AI systems.

## 16. Relation to Other Corpus Areas

Federated AI intersects privacy (Trustworthy AI; AIIS-25-123), edge computing (Edge AI; AIIS-25-125), distributed systems (Division 17), MLOps (Chapter 100; AIIS-20-100), and multi-agent systems (Division 10). It is a specialized instance of distributed learning that prioritizes data locality and privacy over raw throughput.

## 17. Federated Analytics and Beyond Supervised Learning

The federated paradigm extends beyond model training to *federated analytics* — computing statistics (counts, histograms, quantiles, frequent itemsets) across distributed data without centralization [ESTABLISHED]. Applications include privacy-preserving census, epidemiological surveillance and business intelligence across competitors [ESTABLISHED]. Federated analytics often uses secure aggregation plus differential privacy, and is simpler than FL because it computes fixed statistics rather than iterative optimization [ESTABLISHED].

*Federated reinforcement learning* trains policies across distributed agents without sharing trajectories — relevant to robotics swarms and multi-agent systems (Chapter 54; AIIS-10-054) but complicated by non-stationarity and credit assignment [EMERGING]. *Federated unsupervised learning* learns representations without labels, useful where labeling is sensitive or distributed [EMERGING]. *Federated Bayesian optimization* and *federated causal inference* extend the paradigm to decision-making and effect estimation [EMERGING]. These extensions share FL's core challenges — heterogeneity, privacy, communication — but add domain-specific complications.

## 18. Synthesis and Implications for Practice

For practitioners, federated learning is most valuable when data *cannot* be centralized — legal constraints (GDPR, HIPAA), competitive sensitivity, or physical distribution [ESTABLISHED]. When data *can* be shared with proper anonymization, centralized training with differential privacy may be simpler and equally private — FL's value proposition is strongest under strict data-sovereignty requirements [CONTESTED]. Deployment requires careful engineering: client sampling strategies, communication compression, fault-tolerant aggregation, and monitoring for drift and attacks [ESTABLISHED]. Teams should assume non-IID data and plan for personalization or clustered approaches rather than expecting a single global model to serve all clients [ESTABLISHED].

Privacy claims must be precise: FL alone provides *architectural* privacy (data stays local) but not *formal* privacy (updates can leak information) — production deployments should combine secure aggregation, differential privacy, and access controls [ESTABLISHED]. For cross-device deployments at scale, expect to invest heavily in systems engineering — orchestration, straggler tolerance, and battery-aware scheduling dominate the engineering effort [ESTABLISHED]. For cross-silo deployments (hospitals, banks), the focus shifts to governance — establishing trust among competitors, defining data usage agreements, and ensuring regulatory compliance [EMERGING].

The research frontier — federated foundation models, vertical FL, formal privacy-utility trade-offs — will determine whether FL becomes a general-purpose paradigm or remains a niche solution for specific constraints [EMERGING].

## Conclusion / Synthesis

Federated learning operationalizes a crucial compromise: collaborative model improvement without data centralization. Its [ESTABLISHED] core — FedAvg and its variants — works well under moderate heterogeneity, and large-scale deployments prove feasibility. Its [EMERGING] frontiers — foundation-model FL, vertical FL, formal privacy-utility trade-offs — are active research areas. Its [CONTESTED] questions — whether FL provides real privacy, whether its complexity is justified — require honest assessment. For the corpus, federated AI is essential infrastructure for privacy-preserving AI at scale.

## Cross-References

- Chapter 100 (MLOps/LLMOps and AI Economics; AIIS-20-100) — deployment and lifecycle management
- Chapter 85 (Information Systems, Cloud and Edge; AIIS-17-085) — edge infrastructure for FL
- Chapter 55 (Agent Memory and Governance; AIIS-10-055) — decentralized state and governance
- Chapter 123 (Trustworthy AI; AIIS-25-123) — privacy, security and accountability
- Chapter 125 (Edge AI; AIIS-25-125) — on-device learning and inference
- Chapter 106 (Ethical Foundations; AIIS-22-106) — privacy rights and data governance

## References / Further Reading

- McMahan, H. B. et al. (2017). "Communication-efficient learning of deep networks from decentralized data." AISTATS 2017.
- Kairouz, P. et al. (2021). "Advances and open problems in federated learning." Foundations and Trends in ML, 14(1–2), 1–210.
- Li, T. et al. (2020). "Federated optimization in heterogeneous networks." MLSys 2020.
- Wang, J. et al. (2020). "Tackling the objective inconsistency problem in heterogeneous federated optimization." NeurIPS 2020.
- Karimireddy, S. P. et al. (2020). "SCAFFOLD: Stochastic controlled averaging for federated learning." ICML 2020.
- Reddi, S. et al. (2021). "Adaptive federated optimization." ICLR 2021.
- Bonawitz, K. et al. (2017). "Practical secure aggregation for privacy-preserving machine learning." CCS 2017.
- Zhu, L., Liu, Z. & Han, S. (2019). "Deep leakage from gradients." NeurIPS 2019.
- Hard, A. et al. (2018). "Federated learning for mobile keyboard prediction." arXiv:1811.03604.
- Caldas, S. et al. (2018). "LEAF: A benchmark for federated settings." arXiv:1812.01097.
- Smith, V. et al. (2017). "Federated multi-task learning." NeurIPS 2017.
- Fallah, A., Mokhtari, A. & Ozdaglar, A. (2020). "Personalized federated learning with theoretical guarantees." NeurIPS 2020.
- Sheller, M. J. et al. (2020). "Federated learning in medicine: facilitating multi-institutional collaborations without sharing patient data." Scientific Reports 10, 12598.
- Bagdasaryan, E. et al. (2020). "How to backdoor federated learning." AISTATS 2020.
- Krum, P. et al. (2017). "Zeno: Byzantine-tolerant distributed stochastic gradient descent." ICDS 2017.
