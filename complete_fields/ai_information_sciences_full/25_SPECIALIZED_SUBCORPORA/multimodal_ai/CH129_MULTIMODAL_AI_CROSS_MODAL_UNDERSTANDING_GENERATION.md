---
domain_id: AIIS-25-129
title: Multimodal AI — Cross-Modal Understanding, Generation and Unified Representation
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [multimodal AI, vision-language models, cross-modal learning, CLIP, diffusion models, audio-visual AI, unified multimodal models, multimodal reasoning]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/multimodal_ai/CH129_MULTIMODAL_AI_CROSS_MODAL_UNDERSTANDING_GENERATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Multimodal AI — Cross-Modal Understanding, Generation and Unified Representation

## Abstract

Multimodal AI develops systems that process and generate across multiple modalities — text, images, audio, video, 3D, sensor data, code, and more — enabling richer understanding and more natural human-AI interaction. The field has been transformed by foundation models: CLIP (Radford et al., 2021) aligned image and text embeddings enabling zero-shot vision; Flamingo (Alayrac et al., 2022) and GPT-4V/Gemini enabled few-shot multimodal reasoning; LLaVA (Liu et al., 2023) and Qwen-VL made open multimodal LLMs widely accessible; diffusion models (Stable Diffusion, DALL-E, Imagen, Sora) enabled high-quality image/video generation. The field spans three capability levels: *understanding* (perceiving and reasoning across modalities — VQA, captioning, retrieval), *generation* (producing content across modalities — text-to-image, image-to-video, text-to-speech), and *unified models* that both understand and generate across modalities in a single architecture. Evidence is [ESTABLISHED] for multimodal understanding on standard benchmarks and for text-to-image generation quality; it is [EMERGING] for unified multimodal models, video generation, and multimodal reasoning; and claims of human-level multimodal understanding are [CONTESTED] — models still struggle with spatial reasoning, temporal consistency, fine-grained detail and hallucination. Open problems include unified architectures, grounded multimodal reasoning, evaluation of generation quality, and alignment across modalities.

## Keywords

multimodal AI, vision-language models, CLIP, diffusion models, cross-modal embeddings, VQA, text-to-image, unified multimodal models, audio-visual AI, multimodal reasoning

## 1. Motivation and Scope

Human perception and communication are inherently multimodal — we see, hear, speak, gesture and read simultaneously, integrating information across senses [ESTABLISHED]. Unimodal AI systems (vision-only, text-only, audio-only) miss cross-modal context: a sarcastic tone changes meaning; a picture clarifies a description; gestures disambiguate speech [ESTABLISHED]. Multimodal AI aims to replicate this integration — processing multiple modalities jointly to achieve richer understanding and more natural interaction [ESTABLISHED].

The scope spans *understanding* (perceiving and reasoning across modalities), *generation* (producing content across modalities), and *interaction* (multimodal dialogue, embodied agents) [ESTABLISHED]. Modalities include: text, images, video, audio (speech, music, sound), 3D (point clouds, meshes, neural radiance fields), sensor data (IMU, depth, thermal), code, and structured data [ESTABLISHED]. The field intersects computer vision (Chapter 41–45), NLP/speech (Chapter 36–40), generative AI (Chapter 32–34), and HCI (Chapter 92) [ESTABLISHED].

## 2. Multimodal Representations and Alignment

The foundation of multimodal AI is *cross-modal representation learning* — mapping different modalities into a shared embedding space where similar concepts are close [ESTABLISHED]. *Contrastive learning* is the dominant approach: CLIP (Radford et al., 2021) trains image and text encoders to maximize similarity for matching pairs and minimize for non-matches — learning aligned embeddings enabling zero-shot classification, retrieval and generation conditioning [ESTABLISHED]. ALIGN (Jia et al., 2021), SigLIP and multilingual variants extend this [ESTABLISHED]. *Fusion architectures* combine modalities at different levels: early fusion (raw inputs concatenated), late fusion (separate processing then combination), and intermediate fusion (cross-attention between modality-specific encoders) [ESTABLISHED].

*Cross-modal retrieval* — finding images given text or vice versa — is a mature application of aligned embeddings [ESTABLISHED]. *Zero-shot transfer* — using text descriptions to classify images without image training data — is a key CLIP capability [ESTABLISHED]. *Multimodal embeddings* enable unified search across text, images, audio and video — powering modern retrieval systems (Chapter 78; AIIS-16-078) [ESTABLISHED]. The limitation is that contrastive alignment captures *semantic* similarity but not *fine-grained* correspondence — CLIP knows "a dog" but struggles with spatial relations ("dog left of cat") [CONTESTED].

## 3. Vision-Language Models and Multimodal LLMs

Vision-language models (VLMs) extend LLMs to process images alongside text [ESTABLISHED]. *Early fusion* approaches (Flamingo, Alayrac et al., 2022) inject visual features into LLM context via cross-attention, enabling few-shot multimodal reasoning [ESTABLISHED]. *Late fusion* approaches (LLaVA, Liu et al., 2023; Qwen-VL, Qwen2-VL) project visual features into LLM embedding space, treating images as "foreign tokens" — simpler and widely adopted [ESTABLISHED]. GPT-4V/GPT-4o, Gemini, Claude, and open models (LLaVA, InternVL, Qwen-VL, MiniCPM-V) demonstrate strong multimodal understanding [ESTABLISHED].

VLMs enable: *visual question answering* (VQA), *image captioning*, *document understanding* (OCR + reasoning), *GUI understanding* (computer use agents — Chapter 128), *multimodal reasoning* (solving problems requiring both text and images), and *multimodal retrieval* [ESTABLISHED]. Capabilities vary widely — proprietary models (GPT-4o, Gemini) lead benchmarks but open models are closing the gap [EMERGING]. Key limitations: *hallucination* (describing objects not in image), *spatial reasoning* deficits, *fine-grained detail* limitations, and *temporal understanding* for video [ESTABLISHED].

## 4. Multimodal Generation: Images, Video, Audio

Multimodal *generation* produces content across modalities [ESTABLISHED]. *Text-to-image*: diffusion models dominate — Stable Diffusion (Rombach et al., 2022), DALL-E 2/3, Imagen (Saharia et al., 2022), Midjourney — generating photorealistic images from text prompts [ESTABLISHED]. *Image-to-image*: style transfer, inpainting, super-resolution, image editing (Chapter 44; AIIS-08-044) [ESTABLISHED]. *Text-to-video*: Sora (OpenAI, 2024), Runway Gen-3, Pika — generating coherent video from text; quality improving rapidly but temporal consistency and physics remain challenging [EMERGING]. *Audio generation*: text-to-speech (XTTS, ElevenLabs), music generation (MusicGen, Suno), sound effects — high quality for speech, improving for music/audio [ESTABLISHED]. *Multimodal generation*: models generating multiple modalities jointly — e.g., generating image + caption, or video + audio [EMERGING].

*Unified multimodal models* — single architectures that both understand and generate across modalities — are emerging: Chameleon (Meta, 2024), Emu3, Transfusion, Show-o — early-token-based unified models showing promise but lagging specialized models [EMERGING]. The trend toward *any-to-any* models (accept any modality, generate any modality) is a major research direction [EMERGING].

## 5. Audio-Visual and Speech-Language Models

Audio-visual AI processes sound and vision jointly [ESTABLISHED]. *Speech recognition* (ASR) and *text-to-speech* (TTS) are mature — Whisper (Radford et al., 2023) enables robust multilingual ASR; modern TTS produces near-human speech [ESTABLISHED]. *Audio-language models* (e.g., AudioPaLM, Qwen-Audio) process audio and text jointly for tasks like audio captioning, sound event detection, and spoken question answering [EMERGING]. *Audio-visual models* integrate sight and sound — e.g., lip reading, speaker verification, audio-visual speech separation, video understanding with audio context [ESTABLISHED]. *Music understanding* — genre classification, mood detection, recommendation — uses audio embeddings and multimodal models [ESTABLISHED].

The convergence of speech and language models — *speech-language models* that process speech directly without ASR intermediate — is an emerging paradigm enabling more natural voice interaction (Chapter 38; AIIS-07-038) [EMERGING]. *Real-time multimodal interaction* — voice + vision + text in natural conversation — is approaching production readiness in consumer assistants [EMERGING].

## 6. Multimodal Reasoning and Understanding

Multimodal reasoning — combining information across modalities to answer questions or solve problems — is a frontier capability [EMERGING]. Tasks include: *visual math* (solving problems shown in images), *diagram understanding* (interpreting charts, graphs, technical drawings), *multimodal commonsense* (inferring context from combined modalities), *spatial reasoning* (understanding 3D relationships), and *temporal reasoning* (understanding sequences and causality) [ESTABLISHED]. Benchmarks include MMMU (multimodal multitask understanding), MathVista (visual math), MM-Vet, and Video-MME [ESTABLISHED].

Current models show moderate multimodal reasoning but struggle with: *compositional* reasoning across modalities, *causal* understanding of dynamic scenes, *fine-grained* spatial relations, and *long-horizon* video understanding [CONTESTED]. The gap between *perception* (recognizing what's in an image) and *reasoning* (understanding why, predicting what happens next) remains significant [ESTABLISHED]. Multimodal chain-of-thought — reasoning step-by-step across modalities — is an active research area [EMERGING].

## 7. Unified Multimodal Models and Any-to-Any AI

The frontier is *unified multimodal models* — single architectures handling all modalities for both understanding and generation [EMERGING]. Approaches include: *early-fusion tokenization* (converting all modalities to discrete tokens — Chameleon, Emu3, Show-o), *diffusion-based unified models* (Transfusion, LaViDa), and *mixture-of-experts* architectures with modality-specific experts [EMERGING]. Benefits: shared representations enabling cross-modal transfer, simpler deployment (one model vs. many), and emergent cross-modal capabilities [EMERGING]. Challenges: training complexity, modality interference (one modality degrading another), and evaluation difficulty [ESTABLISHED].

*Any-to-any* models — accepting any input modality and generating any output modality — represent the ultimate goal: a single AI system that sees, hears, reads, speaks and generates across all modalities [HYPOTHESIS]. Current systems are far from this — most handle 2–3 modalities with limited generation capabilities [ESTABLISHED]. The path forward likely involves larger-scale training, better modality alignment, and architectural innovations [EMERGING].

## 8. Evaluation and Benchmarks

Multimodal evaluation is complex because success depends on cross-modal integration, not single-modality accuracy [ESTABLISHED]. *Understanding benchmarks*: VQA v2, GQA, OK-VQA, TextVQA, MMMU, MM-Vet, MMBench — testing visual question answering and multimodal reasoning [ESTABLISHED]. *Generation benchmarks*: FID/CLIP scores for image quality, human preference studies, task-specific metrics (OCR accuracy for text rendering, temporal consistency for video) [ESTABLISHED]. *Cross-modal benchmarks*: Flickr30k, COCO retrieval, audio-visual event detection [ESTABLISHED]. *Holistic benchmarks*: MMMU-Pro, MM-Vet, and comprehensive evaluations testing multiple capabilities [ESTABLISHED].

A persistent challenge is *metric validity*: automated metrics (CLIP score, FID) correlate imperfectly with human judgment; human evaluation is expensive and subjective [CONTESTED]. *Hallucination* evaluation — detecting when models describe nonexistent content — is critical for trustworthiness [ESTABLISHED]. *Fairness* across modalities and cultures — ensuring multimodal models don't encode biases from any modality — is an emerging concern [EMERGING].

## 9. Limitations and Open Problems

Multimodal AI faces significant limitations [ESTABLISHED]. *Hallucination*: VLMs describe objects/scenes not present in images — a critical trustworthiness issue [ESTABLISHED]. *Spatial reasoning*: models struggle with 3D relationships, depth, occlusion and spatial transformations [ESTABLISHED]. *Temporal consistency*: video generation produces inconsistent frames, morphing objects, physics violations [EMERGING]. *Fine-grained detail*: models miss small text, subtle expressions, precise counts [ESTABLISHED]. *Modality gaps*: some modalities (e.g., touch, smell, proprioception) are poorly represented — limiting embodied AI [ESTABLISHED]. *Alignment*: cross-modal alignment captures semantic similarity but misses causal/physical relationships [CONTESTED]. *Compute*: multimodal models are large and expensive — limiting accessibility [ESTABLISHED].

Open problems [EMERGING]: unified any-to-any architectures; grounded multimodal reasoning (connecting perception to action/knowledge); evaluation that captures real-world multimodal complexity; reducing hallucination; improving spatial/temporal reasoning; and multimodal models for low-resource languages/cultures.

## 10. Algorithmic Details

*Contrastive alignment* (CLIP) trains encoders $f_I$ (image) and $f_T$ (text) with a symmetric InfoNCE loss over batch pairs:

$$\mathcal{L} = -\frac{1}{2N}\sum_{i=1}^{N}\left[\log\frac{e^{\langle f_I(x_i), f_T(y_i)\rangle/\tau}}{\sum_{j=1}^{N} e^{\langle f_I(x_i), f_T(y_j)\rangle/\tau}} + \log\frac{e^{\langle f_T(y_i), f_I(x_i)\rangle/\tau}}{\sum_{j=1}^{N} e^{\langle f_T(y_i), f_I(x_j)\rangle/\tau}}\right],$$

where $\tau$ is temperature and the denominator contrasts against all other pairs in the batch — learning embeddings where matching pairs are close and non-matching are far [ESTABLISHED].

*Cross-attention fusion* (Flamingo-style) inserts gated cross-attention layers into the LLM: visual features from a frozen encoder attend to text tokens, with learned gating controlling information flow — enabling few-shot multimodal conditioning without retraining the LLM [ESTABLISHED]. *Late-fusion projection* (LLaVA-style) projects visual features into the LLM's embedding space via a learned adapter, treating images as additional tokens — simpler but less expressive for fine-grained interaction [ESTABLISHED].

*Diffusion generation* iteratively denoises latent representations: a forward process adds Gaussian noise $q(x_t|x_{t-1}) = \mathcal{N}(\sqrt{1-\beta_t}x_{t-1}, \beta_t I)$; a learned reverse process $p_\theta(x_{t-1}|x_t)$ predicts denoising — conditioned on text embeddings via cross-attention [ESTABLISHED]. Classifier-free guidance (Ho & Salimans, 2022) improves prompt adherence by interpolating between conditional and unconditional predictions [ESTABLISHED]. Latent diffusion (Rombach et al., 2022) operates in compressed latent space for efficiency [ESTABLISHED].

## 11. Multimodal Data and Training

Multimodal training requires aligned data across modalities [ESTABLISHED]. *Image-text pairs*: LAION-5B (5.8B pairs), Conceptual Captions, COCO — scraped or curated image-caption datasets [ESTABLISHED]. *Video-text*: HowTo100M, WebVid — instructional videos with narrations [ESTABLISHED]. *Audio-text*: AudioSet, speech corpora — audio clips with descriptions or transcripts [ESTABLISHED]. *3D-text*: ShapeNet captions, Objaverse — 3D models with descriptions [ESTABLISHED]. Data quality varies enormously — noisy captions, irrelevant images, biased distributions — requiring filtering, deduplication and quality scoring [ESTABLISHED].

*Scaling laws* for multimodal models suggest performance improves with data, compute and parameters — but multimodal scaling is less well-understood than unimodal, with modality-specific bottlenecks (e.g., video data is scarcer than image-text) [EMERGING]. *Curriculum learning* — training on easier examples first — and *mixture-of-data* strategies improve multimodal training [EMERGING]. The data provenance and licensing of multimodal datasets (especially scraped image-text pairs) raises copyright concerns [CONTESTED].

## 12. 3D, Spatial and Embodied Multimodality

Extending multimodality to 3D and physical space is an emerging frontier [EMERGING]. *3D understanding*: models processing point clouds, meshes, neural radiance fields (NeRF), and 3D Gaussian splatting — enabling spatial reasoning, scene understanding and embodied interaction (Chapter 43; AIIS-08-043) [ESTABLISHED]. *Spatial multimodal models*: systems combining vision, language and spatial representations — e.g., PaLM-E (Driess et al., 2023) integrating embodied sensor data with language; RT-2 (Brohan et al., 2023) grounding language in robot actions [ESTABLISHED]. *World models*: learned models predicting how environments evolve — multimodal world models integrating visual, proprioceptive and linguistic information [EMERGING].

The challenge is that 3D/embodied data is scarcer and noisier than 2D image-text data — limiting model scale and capability [ESTABLISHED]. *Simulation* provides synthetic training data (Chapter 60; AIIS-11-060) but sim-to-real transfer remains challenging [ESTABLISHED]. *Multimodal spatial reasoning* — understanding "left of," "behind," "inside" across modalities — is a known weakness of current models [CONTESTED].

## 13. Multimodal AI in Industry and Applications

Multimodal AI is deployed across industries [ESTABLISHED]. *Search and retrieval*: Google Lens, Bing Visual Search, Pinterest visual search — image-text retrieval at scale [ESTABLISHED]. *Content moderation*: detecting harmful content across text, images and video — multimodal classifiers for CSAM, violence, misinformation [ESTABLISHED]. *Accessibility*: image description for visually impaired (Be My Eyes, Seeing AI), real-time captioning, sign language translation [ESTABLISHED]. *Healthcare*: radiology report generation from images, pathology slide analysis with text reports, multimodal diagnostic assistance [ESTABLISHED]. *Autonomous vehicles*: fusing camera, lidar, radar and text/map data for perception and planning [ESTABLISHED]. *Retail*: visual search, virtual try-on, product recognition [ESTABLISHED]. *Entertainment*: content recommendation across modalities, AI-generated media, interactive experiences [ESTABLISHED].

The most impactful applications combine multimodal understanding with action — agents that see, hear and act (Chapter 128; AIIS-25-128) [EMERGING]. *Multimodal interfaces* — voice + vision + touch — are becoming standard in consumer devices [ESTABLISHED].

## 14. Ethical and Societal Considerations

Multimodal AI raises unique ethical concerns [ESTABLISHED]. *Bias amplification*: biases in any modality can propagate — e.g., image classifiers encoding racial/gender biases affecting downstream multimodal decisions [ESTABLISHED]. *Deepfakes and synthetic media*: multimodal generation enables convincing fake images, videos, audio — threatening information integrity (Chapter 21; AIIS-21-101) [ESTABLISHED]. *Privacy*: multimodal models can infer sensitive attributes (health, emotion, identity) from seemingly innocuous inputs [ESTABLISHED]. *Cultural bias*: training data skewed toward Western/English content produces culturally biased models [ESTABLISHED]. *Accessibility paradox*: multimodal AI can assist disabled users but also create new barriers if not designed inclusively (Chapter 135; AIIS-25-135) [CONTESTED].

*Provenance and authentication* — verifying whether media is AI-generated — is an active research area (Chapter 22; AIIS-22-106) [EMERGING]. *Multimodal watermarking* — embedding detectable signals in generated content — offers partial mitigation [EMERGING]. The societal impact of multimodal AI on creativity, journalism, education and trust in visual evidence is profound and contested [CONTESTED].

## 15. Historical Development and Comparative Positioning

Multimodal AI has evolved through distinct phases [HISTORICAL]. *Early fusion* (2010s): separate modality processing with late fusion — e.g., CNN+RNN for image captioning. *Attention era* (2017–2020): attention mechanisms enabled cross-modal interaction — show-and-tell captioning, VQA with attention. *Contrastive era* (2021): CLIP demonstrated large-scale cross-modal alignment enabling zero-shot transfer. *Foundation model era* (2022–present): Flamingo, GPT-4V, Gemini, LLaVA brought multimodal reasoning to LLMs; diffusion models revolutionized generation [HISTORICAL].

Comparatively, multimodal AI differs from unimodal in its *integration challenge* — aligning representations across fundamentally different data types — and its *emergent capabilities* — cross-modal reasoning that neither modality alone could achieve [ESTABLISHED]. The field is converging toward unified models that blur the boundaries between understanding and generation [EMERGING].

## 16. Multimodal AI Systems and Tooling

The multimodal AI ecosystem includes major platforms and tools [ESTABLISHED]. *Foundation models*: OpenAI GPT-4o/GPT-5, Google Gemini, Anthropic Claude, Meta LLaMA, Mistral, Qwen — offering multimodal APIs for understanding and generation [ESTABLISHED]. *Open-source models*: LLaVA, InternVL, Qwen-VL, MiniCPM-V, BLIP-2, OpenFlamingo — accessible multimodal models for research and deployment [ESTABLISHED]. *Generation tools*: Stable Diffusion ecosystem (Automatic1111, ComfyUI), DALL-E, Midjourney, Runway, Pika, Sora — image/video generation platforms [ESTABLISHED]. *Audio tools*: Whisper (ASR), XTTS/ElevenLabs (TTS), MusicGen, AudioLM — speech and audio generation [ESTABLISHED]. *Frameworks*: Hugging Face Transformers, PyTorch, JAX/Flax, TensorFlow — for building and fine-tuning multimodal models [ESTABLISHED]. *Evaluation tools*: lmms-eval, OpenCompass, MMMU evaluation suites — standardized multimodal benchmarking [ESTABLISHED].

The tooling landscape is consolidating around a few dominant model families, but the field remains fragmented — no single platform covers all modalities and capabilities [EMERGING]. *Multimodal agent frameworks* — combining VLMs with tools for computer use, robotics and research — are emerging (Chapter 128; AIIS-25-128) [EMERGING].

## 17. Relation to Other Corpus Areas

Multimodal AI intersects Computer Vision (Division 8), NLP/Speech (Division 7), Generative AI (Division 6), HCI (multimodal interfaces — Chapter 92), Agents (multimodal agents — Chapter 128), and Robotics (embodied multimodal — Chapter 132). It is the integrative subcorpus connecting perceptual and linguistic AI.

## 18. Synthesis and Implications for Practice

For practitioners, multimodal AI is most valuable when the task genuinely requires cross-modal integration — visual question answering, document understanding, accessibility tools, content moderation — rather than when unimodal approaches suffice [ESTABLISHED]. Teams should evaluate hallucination carefully: VLMs confidently describe nonexistent objects, making verification essential for high-stakes applications [ESTABLISHED]. Generation use cases require content moderation, provenance tracking, and disclosure — AI-generated media carries legal and ethical obligations [ESTABLISHED].

For deployment, consider modality-specific risks: image models may encode visual biases, audio models may struggle with accents and dialects, video models may produce temporally inconsistent output [CONTESTED]. Multimodal systems amplify both capabilities and risks — a system that sees, hears and generates can deceive, surveil and manipulate more effectively than unimodal tools [ESTABLISHED]. The design principle should be *multimodal for good*: accessibility, education, healthcare, and creative expression — not surveillance or deception [CONTESTED].

The frontier — unified any-to-any models, grounded multimodal reasoning, real-time multimodal interaction — will determine whether multimodal AI becomes a general-purpose interface or remains a collection of specialized tools [EMERGING].

## Conclusion / Synthesis

Multimodal AI integrates vision, language, audio and other modalities into unified systems capable of richer understanding and more natural interaction. Its [ESTABLISHED] achievements — CLIP-style alignment, vision-language models, high-quality image generation — have transformed AI capabilities. Its [EMERGING] frontiers — unified any-to-any models, multimodal reasoning, video generation — promise even greater integration. Its [CONTESTED] questions — whether models truly understand cross-modal relationships or merely correlate patterns, and how to evaluate multimodal quality — remain open. For the corpus, multimodal AI represents the convergence of perceptual and linguistic intelligence.

Looking ahead, the convergence toward unified any-to-any models promises a future where a single system can see, hear, read, speak and create across all modalities — blurring the boundaries between understanding and generation, perception and action [EMERGING]. The critical challenges — hallucination, spatial reasoning, temporal consistency, and evaluation — must be addressed for multimodal AI to achieve its potential responsibly [ESTABLISHED]. As multimodal systems become more capable, their risks amplify: deepfakes, surveillance, manipulation, and bias across modalities demand proportionate safeguards and governance [CONTESTED]. For the corpus, multimodal AI represents the integration of perceptual and linguistic intelligence — the foundation for AI systems that interact with the world as richly as humans do.

## Cross-References

- Chapter 34 (Multimodal Foundation Models; AIIS-06-034) — foundation model architectures
- Chapter 41 (Computer Vision Foundations; AIIS-08-041) — visual perception
- Chapter 44 (Visual Generation; AIIS-08-044) — image generation
- Chapter 38 (Speech Intelligence; AIIS-07-038) — audio processing
- Chapter 128 (Agentic AI; AIIS-25-128) — multimodal agents
- Chapter 132 (AI for Robotics; AIIS-25-132) — embodied multimodal AI
- Chapter 129 itself integrates vision, language, audio and generation

## References / Further Reading

- Radford, A. et al. (2021). "Learning transferable visual models from natural language supervision." ICML 2021.
- Alayrac, J.-B. et al. (2022). "Flamingo: A visual language model for few-shot learning." NeurIPS 2022.
- Liu, H. et al. (2023). "Visual instruction tuning." NeurIPS 2023.
- Bai, J. et al. (2023). "Qwen-VL: A versatile vision-language model for understanding, localization, text reading, and beyond." arXiv:2308.12966.
- Rombach, R. et al. (2022). "High-resolution image synthesis with latent diffusion models." CVPR 2022.
- Saharia, C. et al. (2022). "Photorealistic text-to-image diffusion models with deep language understanding." NeurIPS 2022.
- OpenAI (2024). "Sora: Creating video from text." openai.com/sora.
- Radford, A. et al. (2023). "Robust speech recognition via large-scale weak supervision." ICML 2023.
- Team, Q. et al. (2024). "Qwen2 technical report." arXiv:2407.10671.
- Li, J. et al. (2022). "BLIP-2: Bootstrapping language-image pre-training with frozen image encoders and large language models." ICML 2023.
- Jia, C. et al. (2021). "Scaling up visual and vision-language representation learning with noisy text supervision." ICML 2021.
- Yue, X. et al. (2024). "MMMU: A massive multi-discipline multimodal understanding and reasoning benchmark." CVPR 2024.
- Yu, W. et al. (2024). "MM-Vet: Evaluating large multimodal models for integrated capabilities." ICML 2024.
- Team, C. et al. (2024). "Chameleon: Mixed-modal early-fusion foundation models." arXiv:2405.09818.
- Xie, J. et al. (2024). "Show-o: One single transformer to unify multimodal understanding and generation." ICLR 2025.
- Wang, X. et al. (2023). "TabPedia: Towards comprehensive visual table understanding with concept synergy." NeurIPS 2023.
