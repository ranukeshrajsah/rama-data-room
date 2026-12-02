---
id: rf-017
title: "Multimodal AI: Unifying Vision, Language, Audio, and Beyond"
domain: research_frontiers
subdomain: multimodal
abstract: "Multimodal models integrate text, images, audio, video, and other modalities into unified systems. This dossier covers architectures (contrastive, encoder-decoder, unified tokenizers), training data and objectives, emergent capabilities, evaluation challenges, and open problems including grounding, video understanding, and multimodal reasoning."
keywords: [multimodal AI, vision-language models, contrastive learning, CLIP, unified multimodal, video understanding, multimodal reasoning]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Radford et al., 'Learning Transferable Visual Models From Natural Language Supervision' (2021)", "Alayrac et al., 'Flamingo' (2022)", "OpenAI GPT-4V/GPT-4o technical reports", "Google Gemini technical reports"]
evidence_class: experimentally_demonstrated
related: [rf-013, rf-009]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/48_RESEARCH_FRONTIERS/rf-017_multimodal.md
document_type: document
last_reviewed: 2026-11-25
---

# Multimodal AI: Unifying Vision, Language, Audio, and Beyond


## Problem statement

Can AI systems jointly understand and generate across modalities—text, images, audio, video—enabling richer interaction and grounding than text alone?

## Formal formulation

- **Multimodal representation**: shared embedding space or joint sequence modeling across modalities.
- **Tasks**: image captioning, VQA, text-to-image/video/audio generation, cross-modal retrieval, audio-visual speech.
- **Challenge**: modalities have different statistics; alignment vs. fusion trade-off.

## History

- **2014**: Karpathy & Fei-Fei "Deep Visual-Semantic Alignments"—early joint embeddings.
- **2021**: CLIP (Radford et al.)—contrastive image-text pretraining at scale; zero-shot classification breakthrough.
- **2022**: Flamingo (few-shot multimodal), PaLM-E (embodied), BEiT-3, CoCa.
- **2023**: GPT-4V, LLaVA, Gemini—multimodal LLMs mainstream; DALL-E 3, Midjourney, Stable Diffusion 3 text-to-image mature.
- **2024–2025**: GPT-4o/Gemini native audio; Sora video generation; unified omni models (transcribe, translate, generate speech in one model).

## Current knowledge

### Architectures

- **Dual encoders** (CLIP-style): separate image/text encoders, contrastive loss; fast retrieval, weak reasoning.
- **Fusion encoders**: cross-attention between modalities; stronger understanding (ViLBERT, LXMERT).
- **Decoder-only unified**: images/audio tokenized into the LLM vocabulary (Chameleon, Transfusion, Emu3); single model does everything.
- **Diffusion for generation**: text-to-image/video/audio via diffusion transformers.
- **Mixture-of-experts multimodal**: modality-specific experts in shared backbone.

### Data

- Web-scale image-text pairs (LAION, DataComp); synthetic captions; video-text pairs; speech-text pairs.
- Data quality filtering and deduplication are major research areas.

### Emergent capabilities

- Zero-shot visual recognition, in-context visual learning, visual reasoning (chain-of-thought over images), OCR-free document understanding, embodied planning from images.

## Limitations and open questions

- **Grounding**: models can describe without truly "seeing"—spatial reasoning and fine-grained grounding remain weak.
- **Hallucination**: multimodal models hallucinate visual details confidently.
- **Video**: long-video understanding, temporal reasoning, and efficient video generation are unsolved at quality.
- **Evaluation**: benchmarks (MMMU, MathVista, Video-MME) show large gaps vs. human performance on expert tasks.
- **Unified generation+understanding**: models that both perceive and generate at high fidelity in all modalities remain early.
- **Efficiency**: video/audio tokens are expensive; modality compression is active research.
- **3D/spatial**: world models, 3D understanding, embodied AI are the next frontier.

## Evidence

Multimodal models demonstrably transfer knowledge across modalities and achieve strong benchmark scores; detailed spatial/temporal reasoning still lags humans significantly.

## Confidence level

**High confidence multimodal is the dominant paradigm and improving rapidly; moderate on timelines for video/embodied parity.** Text-only models are increasingly a transitional artifact.

## Expanded formal foundations

### The contrastive objective (CLIP-style dual encoders)

Let $f_\theta: \mathcal{I} \to \mathbb{R}^d$ be an image encoder and $g_\phi: \mathcal{T} \to \mathbb{R}^d$ a text encoder, each producing $\ell_2$-normalized embeddings. Given a batch of $N$ matched image–text pairs $(i_k, t_k)$, define the similarity matrix $S_{kj} = \langle f_\theta(i_k), g_\phi(t_j) \rangle / \tau$ where $\tau$ is a learned (or fixed) temperature. The InfoNCE-style symmetric loss is:

$$\mathcal{L} = -\frac{1}{2N}\sum_{k=1}^{N}\left[\log \frac{\exp(S_{kk})}{\sum_{j=1}^{N}\exp(S_{kj})} + \log \frac{\exp(S_{kk})}{\sum_{j=1}^{N}\exp(S_{jk})}\right]$$

The first term treats each image as a query and its paired caption as the positive key among $N$ candidate captions; the second term reverses the roles. Two observations matter for understanding the design:

1. **In-batch negatives.** The denominator sums over the other $N-1$ pairs in the batch, which are assumed unrelated. This makes the effective negative set size scale with batch size — one reason CLIP was trained with batches of tens of thousands, and why large-batch optimization (LARS/AdamW with careful learning-rate schedules) became standard for contrastive training.
2. **Temperature controls hardness.** Small $\tau$ sharpens the softmax, making the loss sensitive to near-misses ("a dog" vs. "a cat"); large $\tau$ flattens gradients. CLIP learned $\tau$ as a parameter; some later work fixed it after observing instability.

### Tokenizing non-text modalities

Unified decoder-only models (Chameleon, Emu3, Transfusion-style hybrids) require every modality to be expressible as a token sequence. Three families of tokenizers dominate:

- **Patch/grid tokenizers.** A ViT-style encoder splits an image into fixed patches (e.g., $14\times14$ pixels), projects each patch through a linear layer or small convnet, and prepends a learned class token. For video, this generalizes to $T \times H \times W$ patch grids, which is why video token counts explode quadrically in both space and time.
- **VQ-VAE / residual quantization.** An encoder compresses an image or audio clip into a latent grid, and a learned codebook maps each latent vector to a discrete token ID. SoundStream and EnCodec apply this to audio at ~50 Hz frame rates; ImageGPT-style models apply it to images. Codebook size typically ranges from $2^{10}$ to $2^{14}$ entries.
- **Native continuous embeddings.** Some fusion models skip discretization entirely: a modality encoder produces continuous vectors that are projected into the LLM's embedding space and concatenated with text embeddings (Flamingo's Perceiver Resampler compresses thousands of visual features into a fixed small set of "visual tokens" via cross-attention). This preserves more information per token but requires the LLM to accept continuous prefix tokens.

### Sequence modeling vs. dual encoding

The field has converged on two complementary regimes:

- **Dual encoders** answer "which of these $N$ items matches?" — retrieval, classification, zero-shot tagging. They cannot generate and their reasoning is shallow, because there is no interaction between modalities beyond a dot product.
- **Sequence models** (encoder-decoder or decoder-only) interleave modality tokens and generate autoregressively. They can describe, answer, reason step-by-step, and produce structured outputs, at the cost of quadratically more compute and weaker retrieval recall per FLOP.

Modern systems increasingly hybridize: a dual encoder provides fast retrieval, and a sequence model re-ranks or reasons over the retrieved candidates.

## Architecture comparison

| Family | Examples | Strengths | Weaknesses | Typical use |
|---|---|---|---|---|
| Dual encoder (contrastive) | CLIP, SigLIP, ALIGN | Millisecond retrieval, zero-shot transfer | No generation, weak compositional reasoning | Search, classification, tagging |
| Cross-attention fusion | ViLBERT, LXMERT, BLIP | Strong VQA/captioning at moderate scale | Expensive joint pretraining | Classic VQA/captioning |
| Perceiver-style resampler | Flamingo | Few-shot multimodal in-context learning | Complex, historically proprietary | Research systems, few-shot tasks |
| Decoder-only unified | Chameleon, Emu3, Show-o | One model perceives+generates | Early quality vs. specialists; token cost | Omni models, research |
| Diffusion for generation | Stable Diffusion 3, Sora-class video, AudioLDM | High-fidelity generation | Poor understanding; separate model needed | Image/video/audio synthesis |
| Encoder-decoder VLM | LLaVA, Qwen-VL, InternVL | Practical understanding+dialogue | Two-stage training artifacts | Production assistants |

## Worked example: building a zero-shot image classifier

Suppose we have a CLIP-style model with image encoder $f$ and text encoder $g$. To classify an image $i$ into one of classes $\{c_1,\dots,c_K\}$:

1. Compute $v = f(i) / \|f(i)\|$.
2. For each class, build a prompt string — e.g., `"a photo of a {class}"` — and compute $t_k = g(\text{prompt}_k) / \|g(\text{prompt}_k)\|$.
3. Predict $\hat{k} = \arg\max_k \langle v, t_k \rangle$.
4. Calibration trick: prompt ensembling — average text embeddings over several phrasings ("a photo of a dog", "a picture of a dog", "an image containing a dog") before computing similarities. This typically adds several points of accuracy on ImageNet-style evals because it averages out prompt sensitivity.
5. Failure mode to watch: classes whose names are ambiguous in text ("keyboard" as instrument vs. computer part) produce averaged embeddings and lower confidence; hierarchical or attribute-rich prompts help.

## Worked example: text-to-image retrieval ranking

Given a caption query $q$ and a corpus of $M$ images with cached embeddings $v_1,\dots,v_M$, compute $s_m = \langle g(q), v_m \rangle$ for all $m$ via a single matrix multiplication — $O(Md)$, embarrassingly parallel. Ranking by $s_m$ gives recall@$k$ numbers that CLIP-style models report on benchmarks like COCO and Flickr30k. The failure mode: retrieval optimizes bag-of-concepts similarity, so compositional queries ("a dog to the left of a cat, both wearing hats") retrieve images containing the right objects but wrong relations. This is the classic grounding gap noted in the limitations.

## Pseudocode: a minimal multimodal forward pass (decoder-only style)

```
def multimodal_forward(text_ids, image, audio=None):
    # 1. Tokenize non-text modalities
    img_tokens = vision_encoder(image)          # [P, d] continuous or VQ ids
    if audio is not None:
        aud_tokens = audio_encoder(audio)       # [A, d]
    # 2. Project into shared embedding space
    tokens = embed(text_ids)                     # [T, d]
    tokens = concat([BOI] + img_tokens + tokens + [EOI], axis=0)
    # 3. Run transformer over interleaved sequence
    hidden = transformer(tokens)                 # causal attention
    # 4. Generate text autoregressively; optionally emit image/audio tokens
    return lm_head(hidden)
```

Key design detail: modality boundaries are usually marked by special tokens (e.g., `<|image|>`, `<|audio|>`), and position embeddings must generalize across sequences of wildly different lengths — RoPE-style relative positions handle this better than learned absolute positions.

## Counterexamples and failure modes

- **Spatial reasoning failures.** Models asked "how many objects are in the image?" or "is the cup to the left of the plate?" fail at rates far above human baselines even on simple synthetic scenes. The embedding captures what is present, not where it is.
- **Counting and OCR edge cases.** Multimodal LLMs miscount crowded scenes and struggle with dense or stylized text; OCR-specialized pipelines still beat general VLMs on document extraction.
- **Adversarial/unusual images.** Rotated, mirrored, or physically implausible images (a fork with three prongs) cause confident misdescription; models over-rely on texture priors.
- **Negation and quantifiers.** "A photo with no people" retrieves images with people surprisingly often, because negation is a known weakness of bag-of-concepts contrastive training.
- **Temporal confusion in video.** Models often describe what frames contain rather than what happens; action ordering errors are common even when per-frame recognition is perfect.

## Exercises

1. Derive the gradient of the image-to-text InfoNCE term with respect to one embedding $v_k$. Show that it equals $(1 - p_{kk})\, t_k - \sum_{j\ne k} p_{kj}\, t_j$ where $p_{kj}$ is the softmax over text similarities, and interpret each term.
2. A VQ-VAE image tokenizer uses a codebook of size 8192 and an $8\times$ spatial downsampling factor. How many discrete tokens represent a $224\times224$ image? Compare against a patch tokenizer with $16\times16$ patches. Which yields fewer tokens, and what information is lost in each?
3. Design a retrieval evaluation that would expose the compositional-grounding failure described above. What metrics beyond recall@$k$ would you report?
4. Explain why in-batch negatives require large batch sizes for contrastive learning, and describe one technique (e.g., memory banks, momentum encoders, hard-negative mining) that mitigates the need.

## Further reading

- Radford et al. (2021), "Learning Transferable Visual Models From Natural Language Supervision" — the CLIP paper; read the loss section and ablations on batch size and data scale.
- Alayrac et al. (2022), "Flamingo" — Perceiver Resampler and gated cross-attention for few-shot multimodal in-context learning.
- Liu et al. (2023), "Visual Instruction Tuning" (LLaVA) — the canonical two-stage recipe for turning a text LLM into a VLM.
- Bai et al. (2023), "Qwen-VL" family papers — practical encoder-decoder-style VLM design at scale.
- Tong et al. (2024), "Cambrian-1" — systematic study of vision-centric design choices in MLLMs.
- Yue et al. (2024), "MMMU" benchmark paper — expert-level multimodal evaluation showing the human–model gap.
- Recent surveys: "A Survey on Multimodal Large Language Models" (Li et al., 2024) for taxonomy and open problems.

## Data engineering at scale

The performance of multimodal models is dominated by data engineering, arguably more than by architecture. Three pipeline stages recur across systems:

1. **Collection.** Web crawls produce image–text pairs from alt-text, captions, and surrounding HTML. LAION-5B (≈5.85B pairs) became the de facto pretraining corpus for open CLIP-style models; DataComp showed that careful filtering of a fixed pool can outperform simply scaling noisy data. Video–text pairs come from platforms with transcripts or ASR (YouTube-scale), and speech–text pairs from audiobooks and podcasts.
2. **Filtering.** Standard filters include CLIP-score thresholds (keep pairs whose image and text embeddings are similar), language identification, deduplication via perceptual hashes or embedding clustering, NSFW and watermark removal, and resolution/quality gates. The surprising finding from DataComp-style ablations is that *which* filter you apply matters more than corpus size: aggressive caption-quality filtering often beats 10× more raw data.
3. **Re-captioning.** Weak pairs are often upgraded: a strong VLM generates a detailed caption for the image, and the synthetic caption replaces or augments the original alt-text. This "caption relabeling" step measurably improves downstream retrieval and VQA, because alt-text is terse and noisy while generated captions are dense and grammatical. The risk is self-distillation — training on a model's own outputs can amplify its biases and reduce diversity.

A further subtlety is **concept coverage vs. concept frequency**. Web data massively over-represents common objects (people, food, vehicles) and under-represents scientific diagrams, rare animals, non-Latin scripts, and specialized domains. Long-tail augmentation through synthetic generation and targeted crawling is an active area, as is **multilingual multimodality** — most public corpora are English-centric even when images are global.

## Evaluation landscape

Multimodal evaluation has matured into several tiers, each exposing different failure modes:

- **Perception benchmarks.** Image classification (ImageNet zero-shot), OCR (TextVQA, DocVQA), counting, attribute recognition. VLMs now saturate many of these.
- **Reasoning benchmarks.** MMMU (college-level multimodal questions), MathVista (math with diagrams), MMMU-Pro, and domain sets for medicine, law, and science. These show the largest human–model gaps — often 30–50 points below human expert baselines.
- **Hallucination benchmarks.** POPE, HallusionBench, AMBER measure whether models mention objects/attributes not present. Object hallucination rates remain high for smaller open models.
- **Video benchmarks.** Video-MME, MVBench, LongVideoBench test temporal understanding; models degrade sharply as video length grows beyond a few minutes.
- **Generative benchmarks.** GenEval, DPG-Bench, and human preference (Elo-style) for text-to-image; for video, VBench decomposes quality into ~16 dimensions (subject consistency, motion smoothness, aesthetic quality, etc.).
- **Embodied/agentic evals.** Whether a model can act on visual observations — navigation, manipulation planning — is evaluated through simulators (Habitat, ALFRED) rather than static benchmarks.

A recurring methodological problem: many benchmarks are contaminated by web-scale training data, so leaderboard gains partly reflect memorization. Held-out synthetic evaluations and "needle" tests (specific facts planted in long contexts) are increasingly used to combat this.

## Efficiency and modality compression

Token economics dominate multimodal deployment. A $224\times224$ image at $14\times14$ patches costs 256 vision tokens; a minute of 24 fps video naively costs tens of thousands. Strategies to compress:

- **Perceiver-style pooling** (Flamingo): cross-attend visual features down to 64–256 latent tokens regardless of input resolution.
- **Adaptive token budgets**: spend more tokens on informative regions (e.g., via attention-based pruning or Q-Former-style learned queries).
- **Hierarchical video encoding**: encode keyframes with a VLM, compress inter-frame motion with a cheaper model, or use temporal pooling layers.
- **Discrete tokenizers with smaller vocabularies**: fewer bits per modality token but more tokens — the trade-off is sequence length vs. per-token information.
- **Early-exit / mixture routing**: route easy questions to the dual encoder, reserve the full VLM for hard cases.

The frontier question is whether a single omni model can maintain per-modality quality while sharing parameters — current evidence suggests modality-specific capacity helps, which is why mixture-of-experts designs route tokens to modality experts.

## Case study: a document-understanding pipeline

Consider production document AI (receipts, forms, papers). A common architecture:

1. **Layout detection** — a detection model finds text regions, tables, figures (specialized, not a general VLM).
2. **OCR** — an OCR engine (or VLM with strong OCR) extracts text per region.
3. **Structure assembly** — a layout-aware model (e.g., Donut-style encoder-decoder trained on document images) reconstructs reading order and table structure without explicit OCR.
4. **Reasoning** — an LLM consumes the assembled text+structure to answer questions or extract fields.

This staged design outperforms end-to-end VLM prompting on dense tables because specialized stages have inductive biases the general model lacks. It illustrates a general principle: multimodal systems will likely remain *compositions* of specialists even as omni models improve — the question is where the boundaries sit.

## Additional exercises

5. Estimate the FLOPs of a transformer forward pass over a sequence containing 256 image tokens + 512 text tokens at hidden size $d=4096$, $L=32$ layers, using $\approx 2 \cdot \text{params} \cdot T$ for the MLP/attention projections and $4Td^2L$ for attention scores. How does doubling image resolution (4× tokens) change total cost?
6. A retrieval system reports recall@10 = 0.85 on COCO but fails compositional queries. Propose two concrete architecture or data interventions and predict which helps more, with justification.
7. Compare InfoNCE with sigmoid (binary) contrastive losses used in some later CLIP variants. When might the pairwise sigmoid loss be preferable?
8. Why do VQ-VAE tokenizers for images typically achieve worse generation quality than diffusion models operating in pixel/latent space? Discuss the information-theoretic and optimization reasons.

## Additional further reading

- Jia et al. (2021), "Scaling Up Visual and Vision-Language Representation Learning With Noisy Text Supervision" (ALIGN) — contrastive pretraining at web scale.
- Zhai et al. (2023), "Sigmoid Loss for Language Image Pre-Training" — pairwise loss alternative to softmax InfoNCE.
-alayrac-style few-shot analysis: Tsimpoukelli et al. (2021), "Multimodal Few-Shot Learning with Frozen Language Models" — early evidence that frozen LMs can condition on visual prefixes.
- Chen et al. (2022), "PaLI" — jointly scaled vision+language encoder-decoder.
- Tong et al. (2024), "Eyes Wide Shut?" and related hallucination studies — systematic measurement of object hallucination in MLLMs.
- Surveys on video LLMs (e.g., "A Survey on Video Multimodal Large Language Models", 2024) for temporal modeling techniques.

## Synthesis

The field's trajectory is best understood as a convergence of three threads: (1) data pipelines that turn the web into aligned multimodal corpora, (2) architectures that erase the boundary between perception and language modeling, and (3) evaluation that keeps pace with capability. Each thread has a clear bottleneck — data curation quality, token-cost economics, and benchmark contamination respectively. The most credible near-term advances are not new architectures but better orchestration: retrieval-augmented perception, tool-using VLMs that call OCR or specialist vision models, and inference-time techniques (chain-of-thought over images, self-consistency voting) that buy reasoning ability without retraining. The deeper open problem — whether multimodal grounding requires architectural inductive biases that current transformer stacks lack — remains genuinely unresolved, and it is the crux separating today's impressive-but-shallow multimodal assistants from systems that could reliably act in the physical world.
