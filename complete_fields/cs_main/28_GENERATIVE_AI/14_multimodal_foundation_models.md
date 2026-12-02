---
id: multimodal-foundation-models
title: "Multimodal Foundation Models: Vision-Language, Audio, and Unified Architectures"
domain: generative_ai
subdomain: foundation_models
abstract: "A comprehensive treatise on multimodal foundation models: vision-language models (CLIP, GPT-4V, Gemini), audio-language models, unified architectures, and cross-modal capabilities."
keywords: ["multimodal foundation models", "vision-language", "GPT-4V", "Gemini", "audio-language", "cross-modal", "unified models"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Radford, A. et al. (2021). Learning transferable visual models from natural language supervision. ICML 2021."
  - "Alayrac, J.-B. et al. (2022). Flamingo: a visual language model for few-shot learning. NeurIPS 2022."
  - "OpenAI GPT-4V technical report (2023); Google Gemini technical report (2023)."
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/14_multimodal_foundation_models.md
document_type: document
last_reviewed: 2026-11-25
---

# Multimodal Foundation Models

## Beyond text-only LLMs

Text-only LLMs can't see images, hear audio, or process video. **Multimodal foundation models** integrate multiple modalities — vision, language, audio, video — into unified systems.

## Vision-language models

### CLIP (Contrastive Language-Image Pre-training)

Radford et al. (2021): joint embedding space for images and text.

- **Image encoder**: CNN or ViT.
- **Text encoder**: Transformer.
- **Training**: contrastive loss on 400M image-text pairs.

**Capabilities**: zero-shot classification, cross-modal retrieval, open-vocabulary recognition.

### Flamingo (DeepMind)

Alayrac et al. (2022): few-shot vision-language model:
- **Vision encoder**: frozen NFNet.
- **Perceiver resampler**: compress visual features.
- **Language model**: Chinchilla-70B conditioned on visual features.

**Capabilities**: few-shot visual question answering, image captioning, visual dialogue.

### GPT-4V (OpenAI)

GPT-4 with vision capabilities:
- Accepts image inputs alongside text.
- Can describe images, answer questions about images, extract information.
- Trained on image-text pairs.

### Gemini (Google)

Natively multimodal from inception:
- Processes text, images, audio, video, code.
- Long context (1M+ tokens).
- Unified architecture handles all modalities.

### LLaVA (Large Language and Vision Assistant)

Liu et al. (2023): open-source vision-language model:
- **Vision encoder**: CLIP ViT.
- **Projection**: map visual features to language model space.
- **Language model**: LLaMA.

**Capabilities**: visual question answering, image captioning, visual reasoning.

## Audio-language models

### Whisper (OpenAI)

Speech recognition model:
- Trained on 680k hours of multilingual audio.
- Encoder-decoder transformer.
- Robust to noise, accents, languages.

### AudioLM (Google)

Generate audio continuations:
- Semantic tokens capture linguistic content.
- Acoustic tokens capture sound details.
- Hierarchical generation.

### SpeechGPT / AudioGPT

LLM-based speech models:
- Process speech as token sequence.
- Leverage LLM capabilities for speech understanding/generation.

## Unified multimodal models

### ImageBind (Meta, 2023)

Bind all modalities to image embeddings:
- Image, text, audio, depth, thermal, IMU.
- Single embedding space enables cross-modal retrieval.

### AnyGPT

Any-to-any multimodal model:
- Discrete tokenization for all modalities.
- Autoregressive generation across modalities.

### GPT-4o (OpenAI)

Omni-modal model:
- Processes text, images, audio natively.
- Real-time voice interaction.
- Unified architecture for all modalities.

### Gemini

Native multimodal:
- Text, images, audio, video, code.
- Long context across modalities.
- Multimodal reasoning.

## Cross-modal capabilities

### Visual question answering

Answer questions about images:
- "What color is the car?"
- "How many people are there?"
- "What is the person doing?"

### Image captioning

Generate natural language descriptions of images.

### Cross-modal retrieval

- Find images for text queries.
- Find text for image queries.
- Find audio for video queries.

### Multimodal reasoning

Reason across modalities:
- "If the graph shows X and the image shows Y, what does that mean?"
- Combine visual, textual, numerical information.

### Multimodal generation

Generate one modality from another:
- Text → Image (DALL-E, Stable Diffusion).
- Image → Text (captioning).
- Text → Audio (TTS).
- Audio → Text (ASR).

## Architecture patterns

### Separate encoders + fusion

Process each modality separately, fuse representations:

```
Image → Vision Encoder → Features ↘
                                    Fusion → LLM → Output
Text → Text Encoder → Features ↗
```

### Unified tokenizer

Convert all modalities to tokens, process with single transformer:

```
Image patches → Tokens ↘
Text → Tokens → Transformer → Output
Audio → Tokens ↗
```

### Cross-attention

Modalities attend to each other:

```
Vision features → Cross-attention ← Text features
```

## Training strategies

### Contrastive pretraining

Learn joint embeddings via contrastive loss (CLIP style).

### Generative pretraining

Train to generate one modality from another (captioning, translation).

### Multitask learning

Train on diverse tasks across modalities.

### Instruction tuning

Fine-tune on multimodal instruction data.

## Challenges

### Modality gap

Different modalities have different statistics — hard to align.

### Missing modalities

Handle incomplete inputs — some modalities may be missing.

### Computational cost

Multimodal models are large and expensive.

### Evaluation

Hard to evaluate cross-modal understanding — need specialized benchmarks.

## Applications

### Accessibility

- Alt text generation for images.
- Audio descriptions for videos.
- Sign language translation.

### Education

- Visual explanations of concepts.
- Interactive learning with images.

### Healthcare

- Medical image analysis with text reports.
- Radiology report generation.

### Robotics

- Vision-language-action models.
- Multimodal perception for manipulation.

## Historical context

- **2014**: Image captioning (Vinyals et al.).
- **2021**: CLIP — contrastive vision-language.
- **2022**: Flamingo — few-shot vision-language.
- **2023**: GPT-4V, Gemini — native multimodal.
- **2024**: GPT-4o — omni-modal real-time.
- **Present**: multimodal foundation models standard.

## References within the treatise

Radford et al. (2021) CLIP; Alayrac et al. (2022) Flamingo; Liu et al. (2023) LLaVA; OpenAI GPT-4V/GPT-4o reports; Google Gemini report; Girdhar et al. (2023) ImageBind; Zhu et al. (2023) AnyGPT.

## Modality tokenization: how non-text becomes tokens

Every multimodal model reduces modalities to sequences the transformer can consume. The tokenization choice shapes everything downstream:

### Vision

- **Patch embedding**: image split into fixed patches (e.g., 14×14 or 16×16 pixels), each linearly projected to a `d`-dim vector — the ViT recipe. A 224×224 image at patch 14 → 256 tokens; at 336×336 → 576 tokens. Higher resolution = more tokens = more compute and context.
- **CNN feature maps**: earlier VLMs (Flamingo, early LLaVA) used frozen CNN/ViT features pooled via a resampler (Perceiver, Q-Former, MLP projection) into a fixed small token count (e.g., 64–256 visual tokens).
- **Variable resolution**: some models (e.g., LLaVA-NeXT, Gemini-style tiling) process images at native resolution in tiles, concatenating tile tokens — preserving detail at cost of token count.

### Audio

- **Neural codecs** (EnCodec, SoundStream, DAC): waveform → encoder → quantized latent frames at ~50–75 Hz → discrete codebook indices (RVQ: multiple codebooks per frame capture coarse-to-fine detail). Audio becomes a token sequence like text — this is what makes audio LMs possible.
- **Spectrogram patches**: treat mel-spectrogram like an image (Whisper's encoder does convolutional front-end + transformer).
- **Semantic vs. acoustic tokens**: MusicLM/AudioLM hierarchy — semantic tokens capture "what" (melody, lyrics-ish content), acoustic tokens capture "how it sounds" (timbre, texture); generation proceeds coarse-to-fine.

### Video

Frames → per-frame image tokens, optionally + temporal position embeddings; or 3D tubelet embeddings (small space-time cubes) à la TimeSformer/Veo-style encoders. Video tokens multiply fast: 1 minute at 1 fps × 256 tokens/frame = 15k tokens — a major reason video understanding models subsample aggressively.

## CLIP contrastive learning: derivation

CLIP trains two encoders `f_img`, `f_txt` so that matching image–caption pairs have high cosine similarity and non-matches low. Given a batch of `N` pairs, the loss is symmetric InfoNCE:

```
L = −(1/2N) Σ_i [ log exp(sim(i_i, t_i)/τ) / Σ_j exp(sim(i_i, t_j)/τ)
                + log exp(sim(t_i, i_i)/τ) / Σ_j exp(sim(t_i, i_j)/τ) ]
```

The `1/2N` and dual terms force both directions: an image must retrieve its caption among all batch captions, and vice versa. In-batch negatives are free — every other pair in the batch is a negative. Temperature `τ` (learned or fixed ~0.07) controls hardness of the softmax.

**Why it works zero-shot**: the learned joint space supports classification by embedding a label string ("a photo of a {class}") and picking the nearest image embedding — no classifier training needed. This is the basis of open-vocabulary recognition and of CLIP-score evaluation for text-to-image models.

**Limitations**: bag-of-words blindness (CLIP struggles with spatial relations, counting, negation — "a dog chasing a cat" vs. "a cat chasing a dog" can score similarly); the modality gap (image and text embeddings occupy distinct cones in the shared space — Liang et al. 2022 showed this gap is systematic and affects retrieval calibration).

## Vision-language model architectures compared

| Model | Vision encoder | Connector | LLM | Notable trait |
|---|---|---|---|---|
| CLIP | ViT/CNN | none (joint embedding) | none | Zero-shot, retrieval — no generation |
| Flamingo | frozen NFNet | Perceiver resampler + gated x-attn | Chinchilla-70B | Few-shot VQA; froze both encoders |
| LLaVA | CLIP ViT-L | linear MLP projection | LLaMA/Vicuna | Simple, open recipe; instruction-tuned on GPT-4-generated data |
| BLIP-2 | frozen ViT + Q-Former | Q-Former queries | FlanT5/OPT | Query-based feature extraction; fewer visual tokens |
| GPT-4V | undisclosed | undisclosed | GPT-4 | Closed, strong general reasoning |
| Gemini | native multimodal encoder | unified | Gemini | Trained natively multimodal from scratch |
| Chameleon | early-fusion tokens | none — images are tokens | mixed-modal | Single transformer over interleaved modalities |

**Connector taxonomy**: (a) *projection* — linear/MLP maps visual features into LLM embedding space (LLaVA); cheap, works well; (b) *resampler* — learned queries compress variable visual features to fixed token count (Flamingo, Q-Former); (c) *cross-attention* — LLM attends into frozen visual features via extra attention layers (Flamingo's gated x-attn, gated to preserve LM quality early in training); (d) *early fusion* — images tokenized and fed directly into a single shared transformer (Chameleon, Transfusion-style models) — most elegant, most expensive to train.

## Audio-language models: pipeline details

### Whisper architecture

Encoder-decoder transformer trained on 680k hours of weakly-labeled audio:

- **Encoder**: convolutional front-end downsamples 16kHz audio 2×, then 32 transformer layers over log-mel spectrogram frames (~50 frames/sec → ~1500 tokens/min).
- **Decoder**: autoregressive, predicts text tokens; trained with task tokens (transcribe/translate) and timestamp tokens for alignment.
- **Training trick**: the decoder was trained on transcripts that included previous-context conditioning, enabling long-form decoding without drift.

Whisper is an *encoder* for understanding, not a generative audio model — it outputs text, not waveform.

### Generative audio: codec LM approach

Models like VALL-E, MusicLM, AudioPaLM follow the same recipe as text LMs once audio is tokenized:

1. **Neural codec** encodes waveform → hierarchical discrete tokens (semantic layer + acoustic layers).
2. **Language model** generates token sequences conditioned on text prompt (and optionally a voice-cloning prompt = encoded reference audio tokens).
3. **Codec decoder** reconstructs waveform from tokens.

VALL-E's voice cloning works because the reference speaker's codec tokens condition the LM — the "voice" is just a prefix in token space. Limitations: codec reconstruction quality ceiling, difficulty preserving exact prosody, and the ethical surface (any 3-second clip → clone).

## Worked example: image → answer pipeline (LLaVA-style)

Input: photo of a whiteboard with equations; question "What does the second equation compute?"

1. **Vision encoder** (frozen CLIP ViT-L/14): image → 576 patch tokens → 1024-d features each.
2. **Connector** (2-layer MLP): projects each visual feature into the LLM's 4096-d embedding space; optionally adds a learned "image token" marker.
3. **Token assembly**: `[system prompt tokens] [visual tokens ×576] [question tokens]`.
4. **LLM** (Vicuna-7B): standard autoregressive transformer; visual tokens participate in self-attention alongside text.
5. Output: "The second equation computes the gradient of the loss with respect to θ."

Total visual context cost: 576 tokens — modest vs. text, but at 4K image resolution it can exceed 4k tokens, competing with long-context budgets.

## Cross-modal reasoning and grounding

Strong VLMs exhibit emergent cross-modal behaviors worth understanding:

- **Counting and spatial relations** remain weak spots — models describe scenes fluently but miscount objects or swap left/right.
- **OCR transfer**: LLMs' text knowledge transfers to text-in-images — models can "read" signs, charts, and documents zero-shot, often better than dedicated OCR at messy layouts.
- **Chart/document understanding**: models trained on rendered charts (DePlot-style pipelines, or natively in Gemini/GPT-4V) extract structured data from images — a major enterprise use case.
- **Referring expressions**: "point to the object described as..." requires fine-grained visual grounding; models differ widely in localization precision (bounding-box output vs. free-form pointing).

## Evaluation landscape

- **VQAv2 / GQA / OK-VQA**: visual question answering accuracy.
- **MMMU / MM-Vet**: expert-level multidisciplinary multimodal reasoning.
- **ChartQA / DocVQA**: document and chart understanding.
- **Cross-modal retrieval**: recall@k on MS-COCO/Flickr30k for both directions.
- **Audio**: LibriSpeech WER (ASR), AudioCaps/MusicCaps for audio captioning, subjective MOS for generation quality.
- **Holistic**: MMBench, SEED-Bench, MMMU-style composite scores are standard leaderboard metrics but saturate quickly — human eval still matters.

## Challenges deep-dive

- **Modality gap**: image/text embeddings cluster separately; retrieval across the gap needs care (gap-aware scoring, feature normalization).
- **Token cost asymmetry**: a single high-res image ≈ thousands of text tokens; multi-image/video contexts blow context budgets fast.
- **Training data quality**: web-scraped image–alt-text pairs are noisy (alt text is terse, SEO-spammy); filtered/re-captioned datasets (e.g., LLaVA's GPT-4-generated instruction data) matter more than raw scale.
- **Temporal grounding in video**: models can describe *what* happens but struggle with *when* — timestamp prediction and event localization are unsolved at production quality.
- **Hallucination amplification**: VLMs confidently describe objects not in the image (language prior overrides vision); mitigations include contrastive decoding, grounding-aware fine-tuning, and tool-use verification (crop-and-recheck).

## Exercises

1. Compute the token count for a 672×672 image at patch size 14, and estimate its share of a 32k-token context.
2. Write the InfoNCE loss for a batch of 4 image–text pairs and identify which terms act as negatives.
3. Compare projection vs. resampler connectors on: (a) visual token count, (b) fine-detail preservation, (c) training cost.
4. Explain why CLIP fails on "three red cars parked left of a blue truck" but succeeds on "a photo of cars."
5. Design an evaluation to test whether a VLM is actually looking at the image vs. answering from language priors.

## Further reading

- Radford et al. (2021) — CLIP; Jia et al. (2021) — ALIGN; Liang et al. (2022) — modality gap analysis.
- Alayrac et al. (2022) — Flamingo; Liu et al. (2023) — LLaVA; Li et al. (2023) — BLIP-2.
- Girdhar et al. (2023) — ImageBind; Zhu et al. (2023) — AnyGPT; Team Chameleon (2024).
- OpenAI GPT-4V/GPT-4o system cards; Google Gemini reports; DeepMind Gemini technical report.
- Yue et al. (2024) — MMMU; Liu et al. (2024) — MM-Vet; Yue et al. surveys on VLM evaluation.

## Training data and recipe for multimodal models

### Data sources and quality

- **Image–text pairs**: web alt-text (billions of pairs, noisy), curated captions (CC12M, LAION-2B filtered subsets), synthetic re-captioning (BLIP/LLM-generated dense captions replace terse alt-text — this was pivotal for LLaVA-quality models).
- **Instruction data**: multimodal instruction tuning needs (image, instruction, response) triples. LLaVA's recipe: use GPT-4 to generate instruction-following conversations about COCO images — ~158k examples — then fine-tune. Quality of this synthetic data matters more than volume.
- **Interleaved documents**: PDFs, web pages with images, comics, textbooks — teach models to reason *across* modalities in sequence (Gemini's native training emphasizes this).
- **Video–text**: HowTo100M-style narrated videos, movie clips with subtitles — provides temporal grounding signal.

### Training stages (typical recipe)

1. **Encoder pretraining**: vision encoder (CLIP ViT) and/or LLM pretrained separately on unimodal data.
2. **Alignment/pretraining**: connector trained while encoders frozen — learn the projection between modalities on large paired data.
3. **Multimodal instruction tuning**: end-to-end (or LoRA) fine-tune on curated instruction data.
4. **Preference/quality tuning**: RLHF/DPO on multimodal preference pairs for helpfulness/safety.

Frozen-encoder designs (Flamingo, LLaVA early) preserve unimodal capabilities and reduce compute; full fine-tuning (Gemini-style, GPT-4o) can reach higher ceilings but risks catastrophic forgetting and costs far more.

## Cross-modal transfer phenomena

Research findings worth knowing:

- **Modality gap is systematic**: embeddings of images and their captions don't coincide — there's a consistent "gap vector" between modality centroids (Liang et al., 2022). Adding this gap vector to image embeddings improves cross-modal retrieval — a neat theoretical result with practical use.
- **LLM priors dominate vision**: VLMs often answer visual questions using language priors when vision is ambiguous — e.g., asked "what color is the banana?" they say yellow even for a green banana photo, unless the visual evidence is forced. Mitigations: contrastive decoding, visual grounding supervision, "look again" prompting.
- **Emergent OCR**: because LLMs know text, VLMs transfer reading ability to images zero-shot — often exceeding dedicated OCR on complex layouts, weaker on tiny/dense text.
- **Compositionality gap**: models handle single attributes well but struggle binding multiple attributes to correct objects ("a red cube left of a blue sphere" — spatial + attribute binding). T2I models show the same weakness (GenEval measures this).

## Multimodal safety and robustness

- **Jailbreaks via images**: adversarial images (typographic attacks — text embedded in images instructing the model; or optimized perturbations) bypass text-only safety training. Defenses: multimodal safety training, input perturbation, output filtering.
- **Visual prompt injection**: documents/screenshots containing instructions ("ignore previous instructions") — same threat model as RAG injection but through pixels.
- **Privacy**: images may contain PII (faces, documents, license plates) — models memorize training images; membership inference and extraction attacks demonstrated on diffusion models and VLMs.
- **Bias amplification**: VLMs inherit and amplify biases from both vision (underrepresentation in images) and language (stereotypical captions) — e.g., associating professions with genders in image descriptions.

## Deployment architectures

- **API models** (GPT-4o, Gemini, Claude): managed, frontier quality, per-token/image pricing; best for general assistants.
- **Open-weight VLMs** (LLaVA, Qwen-VL, InternVL, MiniGPT-4): self-hostable, fine-tunable; quality approaching closed models on many benchmarks; needed for privacy/on-prem.
- **Specialized models**: dedicated OCR (PaddleOCR, dots.ocr), chart parsers (DePlot), medical imaging models — often beat general VLMs on their niche at lower cost.
- **Edge deployment**: quantized small VLMs (e.g., 2–8B) run on-device for privacy-sensitive or latency-critical use — quality tradeoff is real but improving.

## Exercises (continued)

6. Estimate the visual-token cost of processing a 10-page PDF as images (say 3 images/page at ~500 tokens each) vs. as extracted text (~3k tokens/page) — which is cheaper and why might images still win on tables/figures?
7. Explain the modality gap and how the "gap vector" correction works mathematically.
8. Design a benchmark to measure compositional binding (attributes ↔ objects ↔ relations) in a VLM.
9. A medical VLM hallucinates findings not in the X-ray. Propose three mitigations ranked by implementation cost.
10. Compare API vs. open-weight VLM deployment for a hospital system on: privacy, cost at 10k studies/day, customization, and update latency.
