---
domain_id: AIIS-26-137
title: Models Catalog — Canonical AI and Information Science Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-refcollections
keywords: [models catalog, statistical models, neural network models, foundation models, pretrained models, language models, vision models, reference catalog]
evidence_labels: [ESTABLISHED, EMERGING, HISTORICAL, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/26_REFERENCE_COLLECTIONS/CH137_MODELS_CATALOG.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Models Catalog — Canonical AI and Information Science Models

## Abstract

This chapter catalogs canonical models in the AIIS corpus — named model families, architectures-as-models and statistical models that recur across divisions. Each entry records the model's name, type (Model), primary division, key facts (origin, defining mechanism, scale class where public, notable results), and status. The catalog distinguishes *named pretrained models* (BERT, GPT, CLIP, Stable Diffusion, Whisper), *architectural families* treated as model templates (transformers, CNNs, diffusion models), *statistical/classical models* (naive Bayes, Gaussian mixture, HMM), and *symbolic/historical models* (MYCIN, DENDRAL) retained for lineage. Only real, publicly documented models are listed; entries cite canonical papers or official releases. Status labels mark established workhorses, historical systems, emerging models and contested claims (e.g., model capabilities versus benchmark performance). The catalog is deliberately selective — covering the models most frequently referenced in Chapters 1–135 — and serves as a lookup index rather than an exhaustive registry; the knowledge graph directories maintain the machine-readable version.

## Keywords

models, pretrained models, foundation models, BERT, GPT, CLIP, diffusion models, statistical models, model catalog, transformer

## 1. Purpose and Entry Schema

The corpus knowledge model defines `Model` as a distinct entity from `Algorithm` (a procedure) and `Architecture` (a structural template). In practice the boundary is porous — a "model" often denotes a pretrained instance of an architecture — and this catalog treats named, downloadable pretrained systems as models, while architectural families are cataloged in Chapter 138. Each entry follows the schema: **Name**, **Type**, **Division(s)**, **Key facts**, **Status**. "Key facts" include origin, mechanism, approximate scale where publicly disclosed, and canonical results. Scale figures are reported as released by the authors and are indicative, not audited.

## 2. Classical Statistical and Symbolic Models

**Naive Bayes Classifier** — Model; Division 04/07. Probabilistic classifier with conditional-independence assumption; the canonical baseline for text categorization since the 1990s (McCallum et al., 1998) [ESTABLISHED]. Status: [ESTABLISHED].

**Gaussian Mixture Model (GMM)** — Model; Division 04/13. Weighted mixture of Gaussians fit by EM; standard density-estimation and clustering model [ESTABLISHED]. Status: [ESTABLISHED].

**Hidden Markov Model (HMM)** — Model; Division 07. Stochastic state-sequence model with emissions; dominated speech recognition before neural acoustic models [HISTORICAL for ASR, ESTABLISHED for general sequence modeling]. Origin: Baum & Petrie (1966). Status: [HISTORICAL]/[ESTABLISHED].

**Support Vector Machine (as a model)** — Model; Division 04. Kernel-based max-margin model; still competitive on small/medium tabular and text data [ESTABLISHED]. Status: [ESTABLISHED].

**MYCIN** — Model/System; Division 03. Early rule-based expert system for bacterial infection diagnosis (Shortliffe, ~1970s); ~600 production rules with certainty factors; landmark of the expert-systems era [HISTORICAL]. Status: [HISTORICAL].

**DENDRAL** — Model/System; Division 03. Mass-spectrometry analysis expert system (Buchanan, Feigenbaum & Lederberg, 1965); among the first AI programs; lineage of knowledge engineering [HISTORICAL]. Status: [HISTORICAL].

**ELIZA / PARRY** — Model/System; Division 07/01. Early conversational agents (Weizenbaum, 1966; Colby, 1970s) demonstrating pattern-matching dialogue; historical landmarks in NLP and the Turing-test debate [HISTORICAL]. Status: [HISTORICAL].

## 3. Neural and Deep Learning Model Families

**Multilayer Perceptron (MLP)** — Model; Division 05. Fully connected feedforward network; the canonical "vanilla" neural model [ESTABLISHED]. Status: [ESTABLISHED].

**Convolutional Neural Networks (CNN family)** — Model family; Division 08. LeNet (1998) → AlexNet (2012) → VGG → GoogLeNet/Inception → ResNet (2015) → DenseNet → EfficientNet (Tan & Le, 2019); established image-classification lineage [ESTABLISHED]. Status: [ESTABLISHED].

**Recurrent Models: RNN, LSTM, GRU** — Model family; Division 07/05. Elman RNN, LSTM (Hochreiter & Schmidhuber, 1997) and GRU (Cho et al., 2014) dominated sequence modeling before transformers [HISTORICAL for mainstream NLP, ESTABLISHED for structured sequence tasks]. Status: [HISTORICAL]/[ESTABLISHED].

**Autoencoders / Variational Autoencoders (VAE)** — Model family; Division 05/06. Encoder–decoder bottleneck models; VAE (Kingma & Welling, 2014; Rezende et al., 2014) casts the bottleneck as a latent distribution enabling sampling [ESTABLISHED]. Status: [ESTABLISHED].

**Generative Adversarial Networks (GAN family)** — Model family; Division 06. Generator–discriminator minimax game (Goodfellow et al., 2014); variants DCGAN, StyleGAN, CycleGAN; largely superseded by diffusion for image generation [HISTORICAL/ESTABLISHED]. Status: [HISTORICAL]/[EMERGING niche].

**Graph Neural Networks (GCN, GAT, GraphSAGE)** — Model family; Division 09/13. Message-passing models over graph-structured data; Kipf & Welling GCN (2017), Veličković et al. GAT (2018), Hamilton et al. GraphSAGE (2017) [ESTABLISHED]. Status: [ESTABLISHED].

**Mixture-of-Experts (MoE)** — Model family; Division 05/06. Sparse activation routing inputs to subsets of experts; Shazeer et al. (2017) sparsely-gated MoE; GShard, Switch Transformer, Mixtral and DeepSeekMoE scaled this to frontier LLMs [EMERGING→ESTABLISHED]. Status: [EMERGING].

**State-Space Models (S4, Mamba)** — Model family; Division 05. Structured state-space sequence models with linear-time recurrence; S4 (Gu et al., 2022), Mamba (Gu & Dao, 2023) challenge transformer dominance on long sequences [EMERGING]. Status: [EMERGING].

## 4. Pretrained Language and Multimodal Models

**word2vec / GloVe** — Model family; Division 07. Static word embeddings via skip-gram/CBOW (Mikolov et al., 2013) and global co-occurrence factorization (Pennington et al., 2014); foundation of neural NLP [ESTABLISHED]; now largely superseded by contextual embeddings [HISTORICAL]. Status: [HISTORICAL]/[ESTABLISHED].

**ELMo / ULMFiT** — Model family; Division 07. Contextualized embeddings (Peters et al., 2018) and discriminative fine-tuning (Howard & Ruder, 2018); the immediate precursors of the pretrained-LM paradigm [HISTORICAL]. Status: [HISTORICAL].

**BERT** — Model; Division 07. Bidirectional encoder pretrained with masked-LM and next-sentence prediction (Devlin et al., 2019); ~340M parameters (base); established the "pretrain then fine-tune" paradigm [ESTABLISHED]. Status: [ESTABLISHED].

**GPT family (GPT-1/2/3, GPT-3.5/4 lineage)** — Model family; Division 06/07. Autoregressive decoder-only transformers scaled with data and parameters (Radford et al., 2018–2019; Brown et al., 2020); the GPT-3.5/4 series popularized instruction-following chat systems via RLHF [ESTABLISHED]. Status: [ESTABLISHED]. Note: GPT-4 technical details remain partially undisclosed [CONTESTED where claims exceed public evidence].

**T5 / mT5** — Model family; Division 07. Text-to-text transfer transformer (Raffel et al., 2020); unified all NLP tasks as text generation; mT5 extends multilinguality [ESTABLISHED]. Status: [ESTABLISHED].

**RoBERTa / ALBERT / DeBERTa** — Model family; Division 07. BERT variants optimizing pretraining (Liu et al., 2019), parameter sharing (Lan et al., 2020) and disentangled attention (He et al., 2021) [ESTABLISHED]. Status: [ESTABLISHED].

**LLaMA / LLaMA 2 / LLaMA 3 (Meta)** — Model family; Division 06. Open-weight decoder-only transformers (Touvron et al., 2023); catalyzed the open-model ecosystem; LLaMA 3 released openly under community license [ESTABLISHED]. Status: [ESTABLISHED].

**Mistral / Mixtral** — Model family; Division 06. Open-weight efficient transformers and MoE models (Jiang et al., 2023); strong performance per parameter [ESTABLISHED]. Status: [ESTABLISHED].

**Gemma / Gemma 2** — Model family; Division 06. Google's open-weight model family derived from Gemini research [ESTABLISHED]. Status: [ESTABLISHED].

**DeepSeek-V3 / DeepSeek-R1** — Model family; Division 06. Open-weight MoE LLM and reasoning-tuned variant (DeepSeek-AI, 2024–2025); demonstrated competitive open reasoning at low cost [ESTABLISHED]; claims of distillation training methods remain partially documented [CONTESTED in detail]. Status: [ESTABLISHED]/[CONTESTED details].

**Claude / Gemini / GPT-4-class frontier models** — Model family; Division 06. Proprietary frontier models from Anthropic, Google and OpenAI; capabilities documented via system cards and limited technical reports [CONTESTED where claims are vendor-reported only]. Status: [CONTESTED for internal details]/[ESTABLISHED for public behavior].

**Small Language Models (Phi, TinyLlama, Gemma-small, distilled models)** — Model family; Division 06/20. Compact models trained on curated or synthetic data (e.g., Microsoft's Phi series, 2023–2024) showing capability at <10B parameters [EMERGING]. Status: [EMERGING].

**Whisper** — Model; Division 07. Multitask speech model performing ASR, translation, language ID and timestamps (Radford et al., 2023); trained on ~680k hours of weakly labeled audio; open weights [ESTABLISHED]. Status: [ESTABLISHED].

**Wav2Vec 2.0 / HuBERT** — Model family; Division 07. Self-supervised speech representation models learning from raw audio (Baevski et al., 2020; Hsu et al., 2021) [ESTABLISHED]. Status: [ESTABLISHED].

**CLIP** — Model; Division 08/06. Contrastive image–text model aligning visual and language embeddings (Radford et al., 2021); enables zero-shot classification and is the basis of text-conditioned image generation [ESTABLISHED]. Status: [ESTABLISHED].

**ALIGN / SigLIP / BLIP family** — Model family; Division 08. Large-scale vision–language contrastive and generative models (Jia et al., 2021; Zhai et al., 2023; Li et al., 2022) [ESTABLISHED]. Status: [ESTABLISHED].

**Stable Diffusion (SD 1.x/SDXL/SD3)** — Model family; Division 06/08. Latent diffusion models generating images via iterative denoising conditioned on text (Rombach et al., 2022; Podell et al., 2023; Esser et al., 2024) [ESTABLISHED]. Status: [ESTABLISHED].

**DALL·E 2/3, Imagen, Midjourney, FLUX** — Model family; Division 06. Proprietary/commercial text-to-image systems; Imagen (Saharia et al., 2022) uses cascaded diffusion; FLUX is an open-weight rectified-flow model [ESTABLISHED]. Status: [ESTABLISHED].

**LLaVA / Qwen-VL / GPT-4V-class VLMs** — Model family; Division 06/08. Vision–language models combining vision encoders with LLM decoders for image understanding and grounding (Liu et al., 2023; Bai et al., 2023) [ESTABLISHED]. Status: [ESTABLISHED].

**Whisper-based / Seamless / AudioLM-class speech models** — Model family; Division 07. Speech-to-text, speech-to-speech and audio-language models enabling multilingual spoken interaction [EMERGING]. Status: [EMERGING].

**Code models (Codex lineage, StarCoder, Code Llama, DeepSeek-Coder)** — Model family; Division 06/23. LLMs trained or fine-tuned on code corpora enabling code generation and repair [ESTABLISHED]. Status: [ESTABLISHED].

**Embedding models (text-embedding-3, BGE, E5, GTE, Instructor)** — Model family; Division 16/06. Sentence/document encoders producing dense retrieval embeddings; trained with contrastive objectives on query–passage pairs [ESTABLISHED]. Status: [ESTABLISHED].

## 5. Scientific and Domain-Specific Models

**AlphaFold 2 / AlphaFold 3** — Model; Division 23/11. Protein-structure prediction via Evoformer/structure module (Jumper et al., 2021); AF3 (Abramson et al., 2024) extends to complexes, nucleic acids and ligands; widely validated in CASP14/15 [ESTABLISHED]. Status: [ESTABLISHED].

**AlphaGo / AlphaZero / MuZero** — Model+Algorithm systems; Division 03/04. Deep RL + MCTS systems achieving superhuman Go, chess and shogi (Silver et al., 2016–2018); MuZero learns dynamics without known rules [ESTABLISHED]. Status: [ESTABLISHED].

**DQN / Rainbow / Agent57-class RL models** — Model family; Division 04. Deep Q-networks and successors for Atari and beyond (Mnih et al., 2015; Hessel et al., 2018) [ESTABLISHED]. Status: [ESTABLISHED].

**Weather/climate models (GraphCast, Pangu-Weather, FourCastNet)** — Model family; Division 23. Data-driven weather forecasting models matching or exceeding NWP baselines on medium-range tasks (Lam et al., 2023; Bi et al., 2023; Pathak et al., 2022) [EMERGING→ESTABLISHED]. Status: [EMERGING].

**AlphaMissense / protein language models (ESM, ProtTrans)** — Model family; Division 23. Protein language models pretrained on sequence corpora enabling function prediction and variant effect estimation (Rives et al., 2021; Elnaggar et al., 2021) [ESTABLISHED]. Status: [ESTABLISHED].

## 6. Application-Specific and Domain Model Families

**Recommender models (matrix factorization → deep recommenders)** — Model family; Division 16/23. From classical collaborative filtering (Koren et al., 2009) through two-tower retrieval models and sequential recommenders (SASRec, Kang & McAuley, 2018) to LLM-based recommenders; the dominant models of e-commerce and content platforms [ESTABLISHED]. Status: [ESTABLISHED].

**Ranking models (LambdaMART, neural rankers)** — Model family; Division 16. Learning-to-rank models optimizing NDCG/MAP via gradient boosting (LambdaMART, Burges, 2010) or neural scoring; the engine of web search ranking [ESTABLISHED]. Status: [ESTABLISHED].

**Time-series models (ARIMA → Prophet → deep forecasters → TSFMs)** — Model family; Division 23. Classical statistical forecasters (Box–Jenkins ARIMA), Facebook Prophet (Taylor & Letham, 2018), deep models (DeepAR, N-BEATS) and transformer time-series foundation models (Chronos, TimesFM, 2024) [ESTABLISHED/EMERGING]. Status: mixed.

**World models (Dreamer, MuZero, Genie-class)** — Model family; Division 04/11/23. Models learning environment dynamics for planning and imagination-based RL; MuZero (Schrittwieser et al., 2020) learns without known rules; Genie (DeepMind, 2024) generates interactive worlds from video [EMERGING]. Status: [EMERGING].

**Object detection models (R-CNN family, YOLO, DETR)** — Model family; Division 08. Region-based (Fast/Faster/Mask R-CNN, Ren et al., 2015–2017), single-shot (YOLO, Redmon et al., 2016) and transformer-based (DETR, Carion et al., 2020) detectors; trade-offs among accuracy, speed and architectural simplicity [ESTABLISHED]. Status: [ESTABLISHED].

**Segmentation models (U-Net, DeepLab, SAM)** — Model family; Division 08. U-Net (Ronneberger et al., 2015) encoder–decoder with skip connections dominates medical imaging; DeepLab variants use atrous convolutions; Segment Anything Model (Kirillov et al., 2023) enables promptable zero-shot segmentation [ESTABLISHED]. Status: [ESTABLISHED].

**OCR/document models (Tesseract → TrOCR → Donut → multimodal LLMs)** — Model family; Division 07/16. Optical character recognition evolved from classical pipelines to end-to-end transformer models (Donut, Kim et al., 2022) and vision–language models [ESTABLISHED/EMERGING]. Status: mixed.

**Anomaly/fraud detection models (isolation forests → deep SVDD → reconstruction)** — Model family; Division 13/23. Unsupervised and semi-supervised detectors for rare-event identification in transactions, networks and industrial systems [ESTABLISHED]. Status: [ESTABLISHED].

**Graph embedding models (DeepWalk, node2vec, TransE)** — Model family; Division 09/13. Embedding nodes/relations into vector spaces for link prediction and node classification; TransE (Bordes et al., 2013) models relations as translations; superseded in some tasks by GNNs [ESTABLISHED]. Status: [ESTABLISHED].

**Translation models (Transformer base/big, M2M-100, NLLB)** — Model family; Division 07. Sequence-to-sequence transformers; M2M-100 (Fan et al., 2021) and No Language Left Behind (Costa-jussà et al., 2022) extend coverage to hundreds of languages [ESTABLISHED]. Status: [ESTABLISHED].

**Diffusion language models (LLaDA, Mercury-class)** — Model family; Division 06. Masked-diffusion text generation as an alternative to autoregressive decoding (Nie et al., 2025) [EMERGING]. Status: [EMERGING].

## 7. Robotics, Scientific and Generative-Media Models

**Vision–Language–Action models (RT-2, OpenVLA, π0)** — Model family; Division 11. Models mapping camera images and language instructions directly to robot actions, fine-tuned from VLMs (Brohan et al., 2023; Kim et al., 2024; Black et al., 2024) [EMERGING]. Status: [EMERGING].

**PaLM-E / embodied multimodal models** — Model family; Division 11. Multimodal models integrating continuous sensorimotor inputs with language for embodied reasoning (Driess et al., 2023) [EMERGING]. Status: [EMERGING].

**Genomic and single-cell models (Evo, Nucleotide Transformer, scGPT, Geneformer)** — Model family; Division 23. DNA/protein language models and single-cell foundation models pretrained on genomic and transcriptomic corpora (Nguyen et al., 2024; Dalla-Torre et al., 2025; Theodoris et al., 2023) [EMERGING]. Status: [EMERGING].

**Scientific language models (Galactica, Llemma, DeepSeekMath)** — Model family; Division 23/06. LLMs pretrained or fine-tuned on scientific corpora for mathematics, code and literature tasks [ESTABLISHED]. Status: [ESTABLISHED] (Galactica withdrawn after safety issues — historical caution [HISTORICAL]).

**AlphaGeometry / Minerva-class math models** — Model family; Division 06/23. LLM and neuro-symbolic hybrids for olympiad geometry and competition mathematics (Trinh et al., 2024) [ESTABLISHED]. Status: [ESTABLISHED].

**Molecule/property models (GNN fingerprints, ChemBERTa, MolFormer)** — Model family; Division 23. Graph and language models over molecular structures for property prediction and generation [ESTABLISHED]. Status: [ESTABLISHED].

**Video generation models (Sora-class, Runway Gen, Pika, Kling, HunyuanVideo)** — Model family; Division 06/08. Text/image-to-video diffusion and transformer models; capabilities advancing rapidly with mixed documentation quality [EMERGING]. Status: [EMERGING].

**Audio/music generation models (AudioLM, MusicGen, AudioCraft, Suno/Udio-class)** — Model family; Division 07/06. Audio-language models and music generation systems [EMERGING]. Status: [EMERGING].

**3D asset generation models (Point-E, Shap-E, TripoSR, Hunyuan3D)** — Model family; Division 08/06. Text/image-to-3D generative models [EMERGING]. Status: [EMERGING].

## 8. Model Families as Abstract Templates

Beyond named instances, the corpus treats several architectural templates as "model families" whose members are instantiated per task: transformer encoder–decoders (T5 lineage), decoder-only LMs (GPT/LLaMA lineage), diffusion models (DDPM/DDIM/flow-matching lineage), energy-based models, normalizing flows, neural ODEs and reservoir/echo-state models. These are cataloged structurally in Chapter 138 and discussed developmentally in the division chapters; the boundary between "architecture" and "model family" is acknowledged as conventional rather than principled [ESTABLISHED as convention].

## 8a. Catalog Maintenance and Versioning Notes

Model catalogs face a versioning problem absent from algorithm catalogs: the same architecture name denotes radically different systems across releases. "GPT-4" spans multiple snapshots; "LLaMA" spans generations with different licenses and capabilities; benchmark-topping open models are superseded within months. The catalog therefore records *families and lineages* rather than pinned versions, with release years as approximate anchors. Readers requiring reproducibility should consult model cards, technical reports and Hugging Face model cards for exact checkpoints, licenses and evaluation provenance. A recurring entry-level hazard is *name collisions*: multiple unrelated systems share names across organizations (e.g., "Gemini" denotes both Google's model family and earlier projects), and catalog entries disambiguate by organization. Another hazard is *capability inflation*: vendor marketing language ("reasoning," "agentic," "world model") is not standardized, and this catalog labels entries conservatively — a model is described by its documented mechanism and validated results, not its marketed capabilities [ESTABLISHED as cataloging principle]. Where a model's internal architecture is undisclosed (frontier proprietary systems), entries describe observable behavior and public documentation only, marked [CONTESTED] where claims exceed evidence.

## 9. Limitations and Contested Status Claims

Three cautions apply to the catalog. First, vendor-reported benchmark claims for frontier models are frequently not independently reproducible; entries for proprietary models mark such claims [CONTESTED]. Second, "capability" claims based on benchmark scores are increasingly contested given evidence of benchmark contamination and memorization (Chapter 21 lineage; also Chapters on evaluation) [CONTESTED]. Third, the rapid turnover of model families means the catalog is a snapshot; version pinning and dated references are essential for reproducibility [ESTABLISHED as practice].

## Conclusion / Synthesis

The AIIS model landscape comprises three strata: classical statistical models that remain interpretable baselines; deep architectures that are templates for thousands of trained instances; and named pretrained models — especially transformer LMs, vision–language models and diffusion systems — that have become shared infrastructure. This catalog indexes the canonical entries; Chapters 137–140 provide algorithms, architectures, datasets and software context for interpreting them.

## Cross-References

- Chapter 136 (Algorithms Catalog; AIIS-26-136) — procedures underlying model training and inference
- Chapter 138 (Architectures Catalog; AIIS-26-138) — structural templates for these models
- Chapter 139 (Datasets and Benchmarks Catalog; AIIS-26-139) — data and evaluation context
- Chapter 101 (AI Evaluation Foundations; AIIS-21-101) — benchmark methodology
- Chapter 121 (Explainable AI; AIIS-25-121) — interpretability of these models

## References / Further Reading

- Devlin, J. et al. (2019). "BERT: Pre-training of Deep Bidirectional Transformers." NAACL-HLT 2019.
- Brown, T. B. et al. (2020). "Language Models are Few-Shot Learners." NeurIPS 2020.
- Vaswani, A. et al. (2017). "Attention Is All You Need." NeurIPS 2017.
- Radford, A. et al. (2021). "Learning Transferable Visual Models From Natural Language Supervision" (CLIP). ICML 2021.
- Rombach, R. et al. (2022). "High-Resolution Image Synthesis with Latent Diffusion Models." CVPR 2022.
- Radford, A. et al. (2023). "Robust Speech Recognition via Large-Scale Weak Supervision" (Whisper). ICML 2023.
- Jumper, J. et al. (2021). "Highly Accurate Protein Structure Prediction with AlphaFold." Nature 596.
- Touvron, H. et al. (2023). "LLaMA: Open and Efficient Foundation Language Models." arXiv:2302.13971.
- Raffel, C. et al. (2020). "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer" (T5). JMLR 21(140).
- Goodfellow, I. et al. (2014). "Generative Adversarial Nets." NeurIPS 2014.
- Hochreiter, S. & Schmidhuber, J. (1997). "Long Short-Term Memory." Neural Computation 9(8).
- Shortliffe, E. H. (1976). *Computer-Based Medical Consultations: MYCIN*. Elsevier. — historical.
