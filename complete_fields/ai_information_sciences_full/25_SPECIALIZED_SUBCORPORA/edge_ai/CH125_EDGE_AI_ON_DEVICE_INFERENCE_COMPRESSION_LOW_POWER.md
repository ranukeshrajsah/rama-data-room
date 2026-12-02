---
domain_id: AIIS-25-125
title: Edge AI — On-Device Inference, Model Compression and Low-Power Intelligence
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [edge AI, on-device inference, model compression, quantization, pruning, knowledge distillation, TinyML, mobile deep learning, low-power AI]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/edge_ai/CH125_EDGE_AI_ON_DEVICE_INFERENCE_COMPRESSION_LOW_POWER.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Edge AI — On-Device Inference, Model Compression and Low-Power Intelligence

## Abstract

Edge AI refers to running machine learning inference (and increasingly training) on devices at or near the data source — smartphones, IoT sensors, wearables, drones, industrial controllers, vehicles — rather than in centralized cloud data centers. The subfield addresses hard constraints: limited compute (mobile CPUs/GPUs/NPUs, microcontrollers), tight memory budgets, strict latency requirements, intermittent connectivity and energy limits. Core techniques include model compression (quantization to INT8/INT4, pruning, knowledge distillation, low-rank factorization), efficient architectures (MobileNet, EfficientNet, GhostNet, SqueezeNet), hardware-aware neural architecture search, compiler/runtime optimization (TensorFlow Lite, ONNX Runtime, CoreML, NCNN), and specialized low-power inference (TinyML on microcontrollers). The evidence base is [ESTABLISHED] for compression techniques achieving large size/latency reductions with modest accuracy loss on standard benchmarks, and for production deployment at massive scale (smartphones, cameras, hearables). It is [EMERGING] for on-device training/federated learning and [CONTESTED] on how far edge AI can match cloud-scale capability — the capability gap remains substantial for complex reasoning tasks. Open problems include sub-1MB models for microcontrollers, energy-aware training, privacy-preserving edge-cloud collaboration, and benchmarks that reflect real deployment constraints.

## Keywords

edge AI, on-device inference, TinyML, model compression, quantization, pruning, distillation, mobile deep learning, low-power computing, neural network accelerators

## 1. Motivation and Constraints

Centralized cloud AI assumes reliable connectivity, sufficient bandwidth and tolerance for latency — assumptions violated at the edge [ESTABLISHED]. Edge AI addresses use cases where these fail: real-time control loops (autonomous vehicles, industrial robots), privacy-sensitive processing (health data, biometrics), offline operation (remote sensors, aircraft), bandwidth-limited settings (developing regions, satellite links), and battery-constrained devices (wearables, IoT) [ESTABLISHED]. Beyond necessity, edge inference offers latency advantages (no network round-trip), privacy benefits (data stays local), reliability (works offline), and cost savings (no cloud inference fees) [ESTABLISHED].

The constraints are severe [ESTABLISHED]. *Compute*: edge devices range from microcontrollers (ARM Cortex-M, tens of MHz, KB of RAM) through mobile SoCs (multi-core CPUs + NPUs, GB of RAM) to embedded GPUs (Jetson-class, TOPS-scale). *Memory*: model sizes must fit in tens of KB (MCU) to a few GB (mobile). *Energy*: battery-powered devices need milliwatt-to-watt inference; always-on sensing demands microjoule-per-inference budgets. *Latency*: real-time applications need single-digit millisecond inference. *Connectivity*: intermittent or absent. These constraints make naive cloud-scale models infeasible — a 175B-parameter LLM cannot run on a phone regardless of quantization [ESTABLISHED].

## 2. Model Compression: Quantization, Pruning, Distillation

Compression reduces model size and compute while preserving accuracy. *Quantization* reduces numerical precision: post-training quantization (PTQ) converts FP32 weights to INT8 with minimal accuracy loss; quantization-aware training (QAT) simulates quantization during training for better results at lower bit-widths (INT4, binary) [ESTABLISHED]. Jacob et al. (2018) showed 8-bit quantization is essentially lossless for inference; more aggressive schemes (4-bit, mixed-precision, per-channel scales) trade accuracy for size [ESTABLISHED]. *Pruning* removes redundant weights or structures: unstructured pruning zeroes individual weights (requires sparse kernels for speedup); structured pruning removes channels/filters for hardware-friendly speedups [ESTABLISHED]. *Knowledge distillation* (Hinton et al., 2015) trains a small "student" model to match a large "teacher"'s soft outputs, transferring dark knowledge; it is the most effective compression technique for accuracy retention but requires the teacher and adds training complexity [ESTABLISHED]. *Low-rank factorization* decomposes weight matrices into products of smaller matrices [ESTABLISHED].

Modern compression combines techniques: quantize + prune + distill pipelines achieve 10–100× size reduction with <1–2% accuracy loss on many tasks [ESTABLISHED]. For LLMs, quantization to 4-bit or lower enables running moderately-sized models (7B parameters) on consumer hardware — llama.cpp, GPTQ (Frantar et al., 2022), AWQ (Lin et al., 2024), and EXL2 formats are widely used [EMERGING]. Extreme compression (sub-1MB, binary/ternary weights) for microcontrollers remains challenging, though research on binary/ternary LLMs and 1-bit quantization shows promise [EMERGING]. For vision transformers and multimodal models, structured pruning of attention heads and FFN dimensions combined with INT8 quantization is standard practice [ESTABLISHED]. The compression frontier is pushing toward *lossless* compression for moderate models and *task-specific* compression where only a narrow capability subset is needed [EMERGING].

## 3. Efficient Architectures and Neural Architecture Search

Architecture design for edge efficiency predates compression: SqueezeNet (Iandola et al., 2016) achieved AlexNet-level accuracy at 50× smaller size; MobileNet (Howard et al., 2017) introduced depthwise separable convolutions reducing compute by ~8–9×; ShuffleNet added channel shuffling for better information flow; MobileNetV2/V3 added inverted residuals and squeeze-excitation; EfficientNet (Tan & Le, 2019) scaled dimensions systematically achieving better accuracy-efficiency trade-offs; GhostNet, MnasNet and FBNet optimized for mobile latency [ESTABLISHED]. Transformers for edge (MobileViT, EdgeViT, EfficientFormer) adapt vision transformers to mobile constraints [EMERGING].

*Hardware-aware neural architecture search* (NAS) automates architecture design for specific hardware: Once-for-All (Cai et al., 2020) trains a supernet from which subnets for any latency budget can be extracted; ProxylessNAS, FBNet and MnasNet incorporate measured latency into the search objective [ESTABLISHED]. The result is architectures optimized not just for FLOPs but for actual device performance — a crucial distinction since FLOPs correlate imperfectly with latency on real hardware [ESTABLISHED]. For LLMs, efficient architectures include mixture-of-experts (sparse activation), linear attention variants, state-space models (Mamba) and sliding-window attention — reducing inference cost for edge deployment [EMERGING].

## 4. Runtimes, Compilers and Hardware Acceleration

Edge inference requires optimized software stacks. *Frameworks*: TensorFlow Lite (TFLite), ONNX Runtime, CoreML (Apple), NCNN (Tencent), MNN (Alibaba), TVM and Apache TVM for cross-platform compilation [ESTABLISHED]. *Compilers*: TVM, Glow, NNAPI (Android) and vendor SDKs compile models to device-specific kernels — critical because naive operator implementations leave 5–10× performance on the table [ESTABLISHED]. *Quantization tools*: TFLite's integer quantization, ONNX Runtime's QDQ format, and vendor-specific tools (Qualcomm SNPE, Apple CoreML) handle low-precision inference [ESTABLISHED].

*Hardware accelerators* are increasingly integrated into edge SoCs: Apple Neural Engine, Qualcomm Hexagon DSP, Samsung Exynos NPU, MediaTek APU, Google Edge TPU (Coral), NVIDIA Jetson GPU, and FPGA-based accelerators for custom workloads [ESTABLISHED]. NPUs provide TOPS-scale INT8 inference at milliwatt power — orders of magnitude more efficient than CPU/GPU for CNN workloads [ESTABLISHED]. The software-hardware co-design challenge is mapping model operators to accelerator-supported ops while handling unsupported ops on CPU/GPU fallback [EMERGING]. *Neuromorphic* chips (Intel Loihi, IBM TrueNorth) offer event-driven, ultra-low-power inference for specific workloads — promising but niche [EMERGING].

## 5. TinyML: Machine Learning on Microcontrollers

TinyML targets ML on microcontrollers — devices with <1MB memory, <100MHz clocks and milliwatt budgets [ESTABLISHED]. The TinyML movement (TinyML Foundation, tinyML Summit) standardizes benchmarks and tools; MCUNet (Lin et al., 2020) introduced TinyEngine and MCUNetV2/V3 achieving ImageNet-scale models under 512KB; CMSIS-NN provides optimized kernels for ARM Cortex-M; TFLite Micro is the dominant runtime [ESTABLISHED]. Typical TinyML workloads: keyword spotting, gesture recognition, anomaly detection on vibration/audio sensors, predictive maintenance [ESTABLISHED]. Accuracy is limited by extreme compression — typically smaller, simpler models than mobile — but sufficient for narrow tasks [ESTABLISHED].

On-device *training* on microcontrollers is emerging: research demonstrates fine-tuning and even training small models on-device (e.g., "Train on Tiny Devices" — Lin et al., 2022; FATE framework), enabling personalization without data leaving the device [EMERGING]. Energy harvesting and intermittent computing add further constraints requiring fault-tolerant training algorithms [EMERGING].

## 6. Edge–Cloud Collaboration and Hybrid Architectures

Pure edge inference has capability limits; pure cloud has latency/privacy/connectivity issues. *Hybrid* architectures split inference: simple queries handled on-device, complex ones offloaded to cloud — using early-exit networks, cascaded models or learned routers [ESTABLISHED]. *Split computing* partitions a model between device and edge/cloud at a chosen layer, balancing latency and capability [ESTABLISHED]. *Federated learning* (Chapter 124; AIIS-25-124) enables collaborative training across edge devices without data centralization [ESTABLISHED]. *Edge caching* of model outputs and *model update* mechanisms allow devices to stay current without full retraining [ESTABLISHED]. The orchestration problem — deciding what runs where, when to offload, how to handle network variability — is an active systems research area [EMERGING].

## 7. Applications and Deployment Evidence

Edge AI is deployed at massive scale [ESTABLISHED]. *Smartphones*: face recognition (Face ID), computational photography (HDR, night mode), on-device Siri/Google Assistant, real-time translation, photo search — all running on NPUs [ESTABLISHED]. *IoT/smart home*: wake-word detection, occupancy sensing, predictive maintenance on industrial equipment [ESTABLISHED]. *Healthcare*: on-device ECG analysis, fall detection wearables, privacy-preserving health monitoring [ESTABLISHED]. *Automotive*: ADAS perception (pedestrian detection, lane keeping), in-cabin monitoring — though full autonomy typically uses vehicle-mounted compute rather than "edge" in the IoT sense [ESTABLISHED]. *Agriculture*: pest detection on drones, soil sensors with on-device analytics [ESTABLISHED]. *Retail*: shelf monitoring, cashierless checkout vision systems [ESTABLISHED]. Evidence shows edge inference achieving production-grade accuracy for narrow tasks; general-purpose edge intelligence comparable to cloud LLMs remains aspirational [CONTESTED].

## 8. Benchmarks, Metrics and Evaluation

Edge AI evaluation must capture deployment constraints, not just accuracy [ESTABLISHED]. *MLPerf Tiny* benchmarks TinyML inference on microcontrollers across vision/audio tasks; *MLPerf Mobile/Edge* benchmarks smartphone and edge inference [ESTABLISHED]. Key metrics: *latency* (single-item and batch), *energy per inference* (joules or millijoules), *memory footprint* (peak RAM, model size), *accuracy*, and *thermal throttling* behavior under sustained load [ESTABLISHED]. A critical [CONTESTED] finding is that FLOPs/parameters correlate poorly with real latency/energy — memory access, operator support and hardware utilization matter more; benchmarks must measure on target hardware [ESTABLISHED].

Standard accuracy benchmarks (ImageNet, COCO) are necessary but insufficient — edge deployments need task-specific evaluation under real conditions (lighting, occlusion, sensor noise) that may differ from training distributions [EMERGING]. *Robustness* to quantization (accuracy drop from FP32→INT8), *calibration* under compression, and *fairness* across device tiers (budget vs. flagship phones may get different model quality) are emerging evaluation concerns [EMERGING].

## 9. Algorithmic Details

*Quantization* maps real-valued weights/activations to low-precision integers. Post-training quantization computes scale and zero-point per tensor or channel: $x_{\text{int}} = \mathrm{round}(x / s) + z$, where $s = (x_{\max} - x_{\min})/(q_{\max} - q_{\min})$; inference accumulates in INT32 and requantizes outputs [ESTABLISHED]. QAT inserts fake-quantization nodes during training so the model learns weights robust to rounding — enabling INT4 and lower bit-widths with acceptable accuracy [ESTABLISHED]. Mixed-precision quantization assigns different bit-widths per layer based on sensitivity analysis [EMERGING].

*Distillation* minimizes the Kullback–Leibler divergence between student and teacher softened outputs: $\mathcal{L} = \alpha \cdot T^2 \cdot \mathrm{KL}(\sigma(z_t/T) \| \sigma(z_s/T)) + (1-\alpha) \cdot \mathrm{CE}(y, z_s)$, where $T$ is temperature softening the distribution to expose dark knowledge [ESTABLISHED]. Feature-based distillation additionally matches intermediate representations [ESTABLISHED]. *Pruning* criteria include weight magnitude (smallest weights removed), Taylor expansion (sensitivity of loss to weight removal), and structured criteria (channel importance via batchnorm scaling factors — Liu et al., 2017) [ESTABLISHED]. Iterative pruning with retraining (Han et al., 2015) achieves large sparsity; one-shot pruning is faster but less accurate [ESTABLISHED].

## 10. Hardware Platforms and Accelerator Landscape

The edge hardware spectrum spans three tiers [ESTABLISHED]. *Microcontroller class* (ARM Cortex-M, RISC-V): <1MB SRAM, tens of MHz, milliwatt power — runs TinyML models via CMSIS-NN and TFLite Micro; used in sensors, wearables, industrial IoT [ESTABLISHED]. *Mobile/embedded SoC class* (smartphone chips, Jetson, Raspberry Pi): GB-scale memory, integrated NPUs/GPUs, watt-scale power — runs quantized CNNs, transformers and small LLMs via TFLite/ONNX/CoreML [ESTABLISHED]. *Edge server class* (NVIDIA Jetson AGX, Intel Xeon edge, FPGA clusters): TOPS-to-PFLOPS scale, runs larger models, multi-model inference, and federated aggregation [ESTABLISHED].

*Neural accelerators* include: NPUs integrated in SoCs (Apple Neural Engine ~35 TOPS in recent iPhones, Qualcomm Hexagon, MediaTek APU, Samsung NPU) optimized for INT8 CNN inference; discrete accelerators (Google Coral Edge TPU, Hailo-8, Intel Movidius); GPU-based edge inference (Jetson Orin ~275 TOPS INT8); and FPGA/ASIC custom accelerators for specific workloads [ESTABLISHED]. The software challenge is operator coverage — accelerators support a subset of ops; unsupported ops fall back to CPU, creating bottlenecks [EMERGING]. Compiler stacks (TVM, Glow, vendor SDKs) map model graphs to accelerator kernels; achieving peak utilization requires hardware-aware graph optimization [ESTABLISHED].

## 11. Privacy, Security and Trust at the Edge

Edge inference has inherent privacy advantages — raw data need not leave the device — but introduces new attack surfaces [ESTABLISHED]. *Model extraction*: attackers can query the on-device model to steal its parameters or replicate its function; defenses include rate limiting, output perturbation and watermarking [EMERGING]. *Adversarial examples*: physical-world attacks (patches, adversarial glasses) can fool edge vision models; on-device models may be *more* vulnerable due to aggressive compression reducing robustness margin [CONTESTED]. *Data poisoning* during on-device training/federated learning can implant backdoors [EMERGING]. *Side channels*: power/EM analysis can leak model details or input data on untrusted hardware [EMERGING].

*Secure enclaves* (ARM TrustZone, Intel SGX) provide isolated execution for sensitive inference; *trusted execution* combined with encrypted models protects IP on untrusted devices [ESTABLISHED]. *Federated learning* (Chapter 124) enables collaborative training without data sharing but requires secure aggregation for privacy guarantees [ESTABLISHED]. The privacy story is nuanced: edge inference reduces data transmission but doesn't eliminate privacy risks — metadata, model updates and inference outputs can still leak information [ESTABLISHED].

## 12. On-Device Learning and Personalization

Static edge models degrade as user behavior and environments change; on-device adaptation addresses this [EMERGING]. Approaches include: *local fine-tuning* on-device using small amounts of user data (e.g., personalizing a keyboard model to typing style); *federated learning* aggregating updates across devices without centralizing data; *test-time adaptation* adjusting to distribution shift during inference; *continual learning* updating models over time without catastrophic forgetting [EMERGING]. Constraints are severe: limited compute for training, battery drain, and catastrophic forgetting if not managed [ESTABLISHED].

*Personalization* is a key edge AI value proposition — a model that adapts to individual users (voice, gesture, health patterns) without sending personal data to the cloud [ESTABLISHED]. Techniques include hypernetwork-generated personalized weights, adapter modules per user, and few-shot on-device fine-tuning [EMERGING]. The privacy-preserving personalization loop — local adaptation + federated aggregation — is an active research area [EMERGING].

## 13. Historical Development and Comparative Positioning

Edge AI emerged from mobile deep learning (2015–2017: MobileNet, SqueezeNet, deep compression by Han et al.), matured with mobile NPUs (2017–2020: iPhone X Face ID, Pixel Visual Core, Hexagon DSPs) and TinyML (2019–present: TinyML Foundation, TFLite Micro), and is now expanding to edge LLMs (2023–present: llama.cpp, MLX, quantized small language models on phones) [HISTORICAL]. The trajectory shows a consistent pattern: each hardware generation enables ~10× more efficient inference, and model efficiency improves ~2× per year, but the capability gap with cloud models persists [ESTABLISHED].

Comparatively, edge inference trades capability for latency/privacy/energy — it's not a replacement for cloud but a complement. The optimal split depends on task complexity, latency requirements and privacy sensitivity [ESTABLISHED]. "Edge-first" vs. "cloud-first" is a design choice, not a universal answer [CONTESTED].

## 14. Limitations and Open Problems

Edge AI faces fundamental limitations [ESTABLISHED]. *Capability gap*: edge models are orders of magnitude smaller than cloud models, limiting performance on complex reasoning, open-vocabulary tasks and multimodal understanding. *Memory wall*: even compressed models may not fit ultra-constrained devices. *Energy wall*: battery-powered devices can't sustain high-throughput inference. *Heterogeneity*: thousands of device types with different accelerators complicate optimization — "write once, run anywhere" is aspirational [CONTESTED]. *Update burden*: deploying model updates to millions of devices is an engineering challenge [ESTABLISHED].

Open problems [EMERGING]: sub-1MB foundation models for MCUs; energy-aware training and adaptation; privacy-preserving edge-cloud collaboration beyond FL; hardware-software co-design automation; robustness guarantees under quantization and pruning; and benchmarks that capture real deployment diversity. A [HYPOTHESIS] frontier is *edge-native foundation models* — small models architected from scratch for edge constraints rather than compressed from cloud models, potentially with different capabilities optimized for local tasks [EMERGING].

## 15. System Design Patterns and Deployment Trade-offs

Edge AI intersects distributed systems (Division 17), infrastructure (Chapter 97; AIIS-20-097), MLOps (Chapter 100), federated learning (Chapter 124; AIIS-25-124), robotics (embedded control — Chapter 132; AIIS-25-132), and hardware (Chapter 97 covers accelerators; neuromorphic in Division 12). It is the deployment-facing counterpart to model compression research in Division 5.

## 16. Relation to Other Corpus Areas

Edge AI system design involves recurring patterns [ESTABLISHED]. *Cascade architectures*: a small fast model handles easy cases, escalating uncertain inputs to larger models or cloud — saving compute while maintaining accuracy (e.g., early-exit networks, model cascades). *Ensemble at edge*: multiple small specialized models may outperform one large model for narrow tasks while fitting memory budgets [EMERGING]. *Split inference*: partitioning a model across device and edge server balances latency and capability; the optimal split point depends on network conditions and task complexity [ESTABLISHED]. *Model caching and update*: edge devices cache models locally and receive updates via delta compression or federated aggregation — reducing bandwidth and enabling offline operation [ESTABLISHED]. *Multi-tenant edge*: shared edge servers (e.g., 5G MEC, retail edge boxes) serve multiple models and clients, requiring scheduling and isolation [EMERGING].

Trade-offs are fundamental: smaller models are faster but less accurate; more aggressive compression saves resources but reduces robustness; local processing preserves privacy but limits capability; cloud offloading enables complex reasoning but introduces latency and privacy risks [ESTABLISHED]. The design space is large and deployment-specific — there is no universal optimal configuration [ESTABLISHED]. *Energy-aware inference* — dynamically adjusting model precision or skipping computation based on battery state — is an emerging technique for battery-constrained devices [EMERGING].

## 17. Synthesis and Implications for Practice

For practitioners, edge AI deployment requires hardware-aware engineering from the start: profile on target devices, choose compression levels that preserve task-critical accuracy, and design fallbacks for unsupported operators [ESTABLISHED]. The "measure on device" principle is non-negotiable — FLOPs and parameter counts poorly predict real latency and energy; only on-device benchmarks (MLPerf Tiny/Mobile) reflect deployment reality [ESTABLISHED]. Teams should adopt cascade architectures where possible — small fast models handling easy cases, escalating to larger models or cloud only when needed — to maximize the efficiency frontier [EMERGING].

Privacy-sensitive applications (health, biometrics, personal data) should default to on-device processing where feasible; bandwidth-constrained or offline settings (remote sensors, vehicles, developing regions) make edge inference a necessity rather than a choice [ESTABLISHED]. For battery-powered devices, energy budgeting is as important as latency — inference must fit within power envelopes that may be measured in milliwatts [ESTABLISHED]. Model update strategies — delta compression, federated aggregation, staged rollouts — are critical for maintaining fleet-wide model currency without overwhelming bandwidth [EMERGING].

The capability gap between edge and cloud will narrow but likely persist — edge AI will excel at narrow, well-defined tasks while cloud handles open-ended reasoning; the art is in the orchestration between them [CONTESTED].

## Conclusion / Synthesis

Edge AI makes intelligence ubiquitous by bringing inference to where data is generated, under severe resource constraints. Its [ESTABLISHED] toolkit — compression, efficient architectures, hardware-aware NAS, optimized runtimes — delivers production-grade performance for narrow tasks at scale. Its [EMERGING] frontiers — on-device training, edge-cloud collaboration, edge foundation models — promise broader capability. Its [CONTESTED] question is how much of cloud AI's capability can be replicated at the edge, and whether the gap will close or persist as a fundamental constraint. For the corpus, edge AI is essential for understanding AI deployment beyond the data center.

## Cross-References

- Chapter 97 (Model Infrastructure, Accelerators and Distributed Training; AIIS-20-097) — hardware acceleration
- Chapter 98 (Model Optimization, Compression and Efficiency; AIIS-20-098) — compression techniques
- Chapter 100 (MLOps/LLMOps; AIIS-20-100) — deployment and lifecycle
- Chapter 124 (Federated AI; AIIS-25-124) — collaborative on-device learning
- Chapter 132 (AI for Robotics; AIIS-25-132) — embedded robotic inference
- Chapter 85 (Information Systems, Cloud and Edge; AIIS-17-085) — edge infrastructure

## References / Further Reading

- Howard, A. G. et al. (2017). "MobileNets: Efficient convolutional neural networks for mobile vision applications." arXiv:1704.04861.
- Tan, M. & Le, Q. V. (2019). "EfficientNet: Rethinking model scaling for convolutional neural networks." ICML 2019.
- Iandola, F. N. et al. (2016). "SqueezeNet: AlexNet-level accuracy with 50x fewer parameters and <0.5MB model size." arXiv:1602.07360.
- Jacob, B. et al. (2018). "Quantization and training of neural networks for efficient integer-arithmetic-only inference." CVPR 2018.
- Hinton, G., Vinyals, O. & Dean, J. (2015). "Distilling the knowledge in a neural network." arXiv:1503.02531.
- Lin, J. et al. (2020). "MCUNet: Tiny deep learning on IoT devices." NeurIPS 2020.
- Lin, J. et al. (2022). "On-device training under 256KB memory." NeurIPS 2022.
- Cai, H. et al. (2020). "Once-for-all: Train one network and specialize it for efficient deployment." ICLR 2020.
- Sandler, M. et al. (2018). "MobileNetV2: Inverted residuals and linear bottlenecks." CVPR 2018.
- Howard, A. et al. (2019). "Searching for MobileNetV3." ICCV 2019.
- Ma, N. et al. (2018). "ShuffleNet V2: Practical guidelines for efficient CNN architecture design." ECCV 2018.
- Han, S., Pool, J., Tran, J. & Dally, W. (2015). "Learning both weights and connections for efficient neural networks." NeurIPS 2015.
- Courbariaux, M., Bengio, Y. & David, J.-P. (2015). "BinaryConnect: Training deep neural networks with binary weights during propagations." NeurIPS 2015.
- MLCommons (2023). "MLPerf Tiny benchmark suite." mlcommons.org.
- Banbury, C. R. et al. (2021). "Benchmarking TinyML systems: Challenges and direction." MLSys 2021.
