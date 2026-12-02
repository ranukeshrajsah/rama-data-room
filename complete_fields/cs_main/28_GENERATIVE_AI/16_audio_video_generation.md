---
id: audio-video-generation
title: "Audio and Video Generation: Speech Synthesis, Music, and Video Diffusion"
domain: generative_ai
subdomain: generative_models
abstract: "A comprehensive treatise on audio and video generation: text-to-speech, music generation, voice cloning, video diffusion models, and applications in content creation."
keywords: ["audio generation", "video generation", "text-to-speech", "music generation", "voice cloning", "video diffusion", "Sora", "stable audio"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Oord, A. v. d. et al. (2016). WaveNet: A generative model for raw audio. arXiv:1609.03499."
  - "Chen, N. et al. (2025). Stable Audio Open. arXiv:2407.14358."
  - "OpenAI Sora technical report (2024); Google Veo technical report (2024)."
evidence_class: empirically_measured
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/16_audio_video_generation.md
document_type: document
last_reviewed: 2026-11-25
---

# Audio and Video Generation

## Audio generation landscape

### Speech synthesis (TTS)

Convert text to natural speech:

- **WaveNet** (DeepMind, 2016): autoregressive, high quality.
- **Tacotron** (Google): seq2seq with attention.
- **FastSpeech** (Microsoft): non-autoregressive, fast.
- **VALL-E** (Microsoft, 2023): neural codec language model — voice cloning.
- **Bark** (Suno): transformer-based TTS with voice cloning.

### Music generation

Generate music from text prompts:

- **MusicLM** (Google): text-to-music, long-form.
- **AudioLM** (Google): hierarchical audio generation.
- **Stable Audio** (Stability AI): open-source music generation.
- **Suno**: consumer music generation.

### Sound effects

Generate environmental sounds, Foley:
- **AudioGen** (Meta): text-to-audio.
- **Stable Audio**: sound effects + music.

## Voice cloning

### Neural codec approach

- **Encode**: audio → discrete tokens (neural codec).
- **Language model**: generate token sequence.
- **Decode**: tokens → audio waveform.

**VALL-E**: clone voice from 3 seconds of audio, generate speech in that voice.

### Challenges

- **Consent**: voice cloning without consent is unethical/illegal.
- **Deepfakes**: fake audio of real people.
- **Quality**: preserving speaker characteristics.

## Video generation

### Early approaches

- **VideoGAN**: GAN-based video generation.
- **DVD-GAN**: dual discriminator for video.

### Diffusion-based video generation

Extend image diffusion to video:

- **Make-A-Video** (Meta, 2022): text-to-video via image diffusion + temporal layers.
- **Imagen Video** (Google): cascaded diffusion for video.
- **Sora** (OpenAI, 2024): diffusion transformer for video — photorealistic, up to 1 minute.
- **Veo** (Google, 2024): high-quality video generation.
- **Runway Gen-3**: commercial video generation.

### Architecture

- **Spatial-temporal attention**: attend across space and time.
- **3D convolutions**: process video volumes.
- **Latent diffusion**: operate in compressed video latent space.
- **Diffusion transformers**: replace U-Net with transformer.

### Challenges

- **Temporal consistency**: objects must persist across frames.
- **Physics**: realistic motion, physics simulation.
- **Long duration**: generate minutes of coherent video.
- **Compute**: video is much larger than images — expensive.

## Applications

### Content creation

- **Marketing**: product videos, advertisements.
- **Entertainment**: movie previsualization, animation.
- **Education**: educational videos, tutorials.

### Accessibility

- **Audio descriptions**: describe videos for visually impaired.
- **Subtitles**: automatic subtitle generation.
- **Sign language**: generate sign language videos.

### Communication

- **Podcasts**: AI-generated podcast content.
- **Audiobooks**: text-to-speech narration.
- **Voice assistants**: natural speech synthesis.

### Music production

- **Background music**: generate royalty-free music.
- **Sound design**: create sound effects.
- **Prototyping**: quick music demos.

## Evaluation

### Audio quality

- **MOS** (Mean Opinion Score): human ratings.
- **WER** (Word Error Rate): for speech recognition.
- **FAD** (Fréchet Audio Distance): compare audio distributions.

### Video quality

- **FVD** (Fréchet Video Distance): compare video distributions.
- **Temporal consistency**: measure frame-to-frame coherence.
- **Human evaluation**: realism, coherence, adherence to prompt.

## Challenges

### Quality vs. control

High-quality generation often sacrifices controllability.

### Consistency

Maintaining consistency across audio/video is hard.

### Cost

Video generation is expensive — minutes of compute per second of video.

### Ethics

- **Deepfakes**: fake audio/video of real people.
- **Copyright**: training data may include copyrighted content.
- **Consent**: voice/image cloning without permission.

## Historical context

- **2016**: WaveNet — neural audio generation.
- **2020**: GPT-3-style audio models.
- **2022**: Make-A-Video — text-to-video.
- **2023**: VALL-E — voice cloning, MusicLM — music generation.
- **2024**: Sora, Veo — high-quality video generation.
- **Present**: audio/video generation rapidly improving, approaching production quality.

## References within the treatise

Oord et al. (2016) WaveNet; Chen et al. (2025) Stable Audio; OpenAI Sora report; Google Veo report; Google MusicLM; Microsoft VALL-E; Meta Make-A-Video.

## Audio generation: signal-processing foundations

### Why raw waveform generation is hard

A 44.1kHz stereo waveform produces ~88,200 samples/second — generating one second of audio autoregressively means ~100k+ sequential predictions per second of output, far beyond practical LM decode rates. Two families of solutions emerged:

1. **Efficient sequence models over waveform/spectrogram**: WaveNet, SampleRNN — compress time via dilated convolutions or hierarchical RNNs.
2. **Discrete tokenization + language modeling**: neural codecs (EnCodec, SoundStream, DAC) compress audio to ~50–75 tokens/second, making audio tractable for transformer LMs — the dominant modern approach.

### WaveNet mechanics

WaveNet (van den Oord et al., 2016) models `p(x_t | x_{<t})` over quantized μ-law samples (256 levels) using a stack of **dilated causal convolutions**:

```
Receptive field grows exponentially with dilation: layers with dilations 1,2,4,...,512
cover ~2,000+ samples of context with only ~30 layers.
```

Each layer applies a gated activation `tanh(W_f * x) ⊙ σ(W_g * x)` plus a skip connection; softmax over 256 amplitude bins produces the next-sample distribution. Original WaveNet needed ~4.7s of context and sequential sampling — impressive quality but slow. Wavenet-style vocoders now typically serve as the *decoder* inside codec pipelines rather than standalone generators.

### Neural audio codecs (EnCodec/SoundStream/DAC)

The codec is an autoencoder with a quantization bottleneck:

1. **Encoder**: 1D convs downsample waveform → latent at ~75 Hz.
2. **Residual Vector Quantization (RVQ)**: latent vector quantized to nearest of 1024 codebook entries; residual quantized again by a second codebook, etc. — typically 4–8 codebooks. RVQ gives coarse-to-fine reconstruction: codebook 1 carries phoneme-level content, later books add timbre/detail.
3. **Decoder**: dequantized latents → convs → waveform. Uses adversarial + reconstruction + commitment losses (SoundStream/EnCodec recipe) for perceptual quality at low bitrates (~6 kbps for decent speech).

Once audio = discrete tokens, everything the text-LM world learned applies: prompting, instruction tuning, RLHF (DPO on preference pairs for audio quality), KV caching, batching.

## Text-to-speech: architectural generations

### Tacotron family (seq2seq)

- **Tacotron 1/2** (Google, 2017–18): character/phoneme encoder + attention decoder predicting mel-spectrogram frames, then a WaveNet vocoder. Attention failures (skipped/repeated words) motivated fixes.
- **Tacotron 2** improved with location-sensitive attention + CBHG encoder; near-human MOS on some metrics.
- **FastSpeech 1/2** (Microsoft): **non-autoregressive** — duration predictor + feed-forward transformer generates all mel frames in parallel. ~270× faster than Tacotron; duration errors handled by variance adaptor.
- **VITS** (2021): end-to-end VAE + normalizing-flow + GAN — generates waveform directly, no separate vocoder, single-stage training, strong quality/efficiency.

### LLM-based TTS (VALL-E and successors)

Treat TTS as conditional language modeling over codec tokens:

1. Phonemize/encode text.
2. LM generates acoustic codec tokens autoregressively (or semi-autoregressive: coarse tokens then fine).
3. Codec decoder → waveform.

**VALL-E** (Microsoft, 2023): 3-second reference clip → codec-encoded "voice prompt"; LM continues in that voice for arbitrary text. 60k hours training data. Quality jump over prior TTS because the codec LM inherits LLM scaling — more data, bigger model, better prosody.

**Zero-shot voice cloning implications**: any voice can be cloned from seconds of audio; consent frameworks (e.g., requiring explicit speaker verification) are an active mitigation area.

### Diffusion/prosody TTS

- **NaturalSpeech 2/3**, **E2-TTS**, **F5-TTS**: diffusion or flow-matching over mel/waveform latents conditioned on text + speaker embedding; strong prosody, simpler training than codec LMs.
- **StyleTTS 2**: style diffusion + adversarial training, explicit prosody/style encoders — disentangles content, speaker, emotion.

### Evaluation for speech

- **MOS** (subjective 1–5 mean opinion score) — gold standard but expensive.
- **WER via ASR round-trip**: synthesize → transcribe → compare — proxy for intelligibility.
- **Speaker similarity**: embedding cosine between synthesized and reference voice.
- **UTMOS/DNSMOS**: learned MOS predictors for automated eval.

## Music generation: hierarchical tokenization

MusicLM's insight: music has **two timescales of information** — semantic (melody, harmony, rhythm structure ~"what song is this") and acoustic (timbre, instrumentation, production ~"how it sounds"). Generating both jointly is hard; MusicLM generates hierarchically:

1. Text caption → **semantic tokens** (SoundStream's first RVQ levels, ~25 Hz) via one LM.
2. Semantic tokens → **acoustic tokens** (remaining RVQ levels) via a second LM.
3. Acoustic tokens → waveform via SoundStream decoder.

Benefits: the semantic LM can be trained on text–music pairs (captions are scarce, so intermediate supervision helps); the acoustic LM handles fine detail without needing text alignment.

**Suno/Udio** (consumer systems): generate full songs — vocals + instruments + lyrics — typically via latent-diffusion or codec-LM hybrids with strong prompt adherence to genre/mood descriptors. **Stable Audio** (Stability AI): latent diffusion over audio spectrograms, open weights, strong for sound effects and short music loops.

## Video generation: extending image diffusion to time

### Core challenge

An image is `H×W×3`; a video is `T×H×W×3` — 100×+ more data per sample, plus the temporal dimension must be *coherent*: objects persist, physics holds, motion is smooth. Naive per-frame generation produces flickering messes.

### Architectural strategies

- **Temporal layers on image models** (Make-A-Video, early approaches): inflate 2D convs/attention to 3D (space-time), or add temporal attention blocks between spatial ones; train on image-text data + unlabeled video for temporal coherence.
- **Latent video diffusion**: VAE compresses video volumes (e.g., 8×8×4 spatiotemporal compression) — diffusion operates on compact latents, making 5-second clips tractable.
- **Diffusion Transformers (DiT)**: replace UNet with transformer over spatiotemporal patches; Sora popularized DiT for video — scales predictably, handles variable resolutions/aspect ratios via patchification + positional embeddings.
- **Cascaded pipelines** (Imagen Video, early Veo): low-res base model → super-resolution temporal/spatial stages; each stage specialized.

### Temporal consistency techniques

- **Motion modules** (AnimateDiff): pretrained motion modules injected into frozen image diffusion — animates any SD checkpoint without video training data.
- **First-frame conditioning**: generate image 1 with text-to-image model, then image-to-video model animates it — guarantees first-frame prompt adherence.
- **Sparse frame attention**: attend to keyframes/subsampled frames to reduce `O(T²)` temporal attention cost.
- **Trajectory/water-tight physics**: emerging work on physics-aware losses and world-model-style training for consistent object permanence.

### Sora/Veo-class systems

Reported capabilities (OpenAI Sora, 2024; Google Veo, 2024; Runway Gen-3): up to ~1 minute of coherent video (Sora demos up to 60s), complex scene dynamics, multi-shot consistency, audio in later versions (Veo 2, Sora 2). These are described as **diffusion transformers trained on video+image+text at scale** — the recipe is qualitatively "image diffusion + time," but the engineering (data curation, variable-length training, compute) is the moat.

## Worked example: TTS synthesis pipeline

Input: text "The quarterly revenue grew twelve percent." + 5s voice reference.

1. **Text normalization**: "twelve percent" → phonemes `/ðə ˈkwɔːrtərli ˈrɛvənu ɡruː twɛlv pərˈsɛnt/`.
2. **Reference encoding**: codec-encode the 5s clip → speaker prompt tokens (first RVQ levels capture voice identity).
3. **LM generation**: text tokens + speaker prompt → autoregressive acoustic tokens (~75/s × ~2.5s audio ≈ 190 frames × 8 codebooks ≈ 1,500 tokens).
4. **Decoding**: RVQ-dequantize → codec decoder → 24kHz waveform.
5. **Post**: loudness normalization, optional denoise/declip.

Latency: streaming variants emit tokens as text arrives (first audio in ~200–500ms); batch/offline synthesis is near-real-time on modern GPUs.

## Worked example: video generation pipeline

Input: prompt "a timelapse of a city street transitioning from dawn to night."

1. Text encoder → conditioning embeddings.
2. Sample initial latent noise `z_0` of shape `T'×H'×W'×C` in compressed video-latent space (e.g., 5s @ 24fps → temporal dim ~60 frames → compressed ~8 latent frames).
3. Denoise over ~30–50 steps with 3D/space-time attention; CFG applied.
4. VAE decode → pixel video.
5. Optional: temporal super-resolution stage (e.g., 16→24 fps interpolation), spatial upscaler.

Compute: minutes of A100/H100 time per clip at frontier quality — why APIs charge per-second-of-video.

## Cross-modal audio-visual generation

Emerging frontier: **joint audio-video generation** — models that generate synchronized sound *with* video (Veo 2, Sora 2, Movie Gen). The naive approach (generate video, then generate audio conditioned on it) produces mismatched lip-sync/foley; unified models train on audio-video pairs so sound emerges jointly. Lip-sync-specific models (e.g., latent-sync approaches) post-process video to match generated speech.

## Ethical and legal landscape

- **Voice cloning consent**: regulations emerging (e.g., Tennessee ELVIS Act 2024, NO FAKES Act proposals); platform-level voice verification (provenance credentials) is the technical mitigation.
- **Music copyright**: training on copyrighted recordings is litigated (RIAA suits vs. Suno/Udio, 2024); output-side similarity filtering is imperfect.
- **Video deepfakes**: political misinformation risk drove watermarking requirements (C2PA) and detection-model arms races.
- **Artist compensation**: opt-in/licensed training data marketplaces emerging as a market-based fix.

## Exercises

1. Compute the autoregressive cost of generating 10s of 16kHz audio at raw waveform level vs. codec-token level (~75 tokens/s, 8 codebooks).
2. Explain why RVQ's coarse-to-fine structure suits hierarchical music generation (MusicLM) — which codebook levels map to "semantic" vs. "acoustic"?
3. A video model produces flickering backgrounds. Diagnose: is this a temporal-attention problem, a latent-space problem, or a decoding problem? Propose one fix for each hypothesis.
4. Compare Tacotron-style, codec-LM, and diffusion TTS on: training data efficiency, inference latency, voice-cloning ease, prosody control.
5. Design an evaluation suite for a video-generation API covering: visual quality, temporal consistency, physics plausibility, prompt adherence, and audio sync.

## Further reading

- van den Oord et al. (2016) — WaveNet; van den Oord et al. (2018) — Parallel WaveNet; Kalchbrenner et al. (2018) — WaveRNN.
- Défossez et al. (2022) — EnCodec; Zeghidour et al. (2021) — SoundStream; Kumar et al. (2023) — DAC.
- Wang et al. (2023) — VALL-E; Zhang et al. (2023) — VALL-E X; Google MusicLM (Agostinelli et al. 2023); Evans et al. (2024) — Stable Audio.
- Blattmann et al. (2023) — Stable Video Diffusion; Guo et al. (2023) — Animatediff; OpenAI Sora report (2024); Google Veo report (2024); Polyak et al. (2024) — Movie Gen.
- Wang et al. (2023) — NeRF/3D-aware generation context; surveys on audio generation (e.g., Huang et al. 2023).

## Codec tokenization deep-dive

The neural codec is the enabling technology for modern audio generation. Understanding its structure clarifies everything downstream:

### RVQ structure

Residual Vector Quantization splits each latent frame into `n_q` codebook indices:

```
latent frame v → q_1 = argmin_k ||v − c_k^(1)||     (coarse content)
residual r_1 = v − c_{q_1}^(1)
q_2 = argmin_k ||r_1 − c_k^(2)||                   (finer detail)
...repeat for n_q codebooks (typically 4–8, 1024 entries each)
```

Decoding sums the selected codebook vectors. Empirically, the **first 1–2 codebooks capture linguistic/phonetic content** (which phone, which note) while **later codebooks carry timbre, texture, and fine acoustic detail**. This is why:

- ASR/semantic models can work on just the first codebook levels.
- Voice cloning needs the full stack (timbre lives in the fine codes).
- MusicLM's "semantic tokens" = first levels; "acoustic tokens" = all levels.

### Bitrate and quality tradeoffs

SoundStream/EnCodec operate at ~3–24 kbps depending on bandwidth setting — comparable to MP3 but learned end-to-end for perceptual quality (trained with multi-scale STFT + adversarial losses). At 6 kbps, speech is transparent-ish; music needs 12–24 kbps. Lower bitrate = fewer tokens/sec-equivalent capacity = faster LM generation but lossy detail.

### Codec vs. spectrogram representations

- **Codec tokens**: discrete, LM-friendly, compact (~75 tokens/s), but quantization loses fine detail (breath, subtle timbre).
- **Spectrogram latents** (diffusion TTS, Stable Audio): continuous, higher fidelity, but need diffusion-style generation rather than autoregressive LM.
- **Hybrid**: some systems use codec tokens for content + continuous latents for detail (e.g., naturalSpeech-style factorization).

## Speech generation beyond TTS

### Voice conversion

Transform one speaker's voice into another's while preserving content: encode source → extract content representation (phonetic/posterior features) → decode with target speaker's embedding. Modern versions use the same codec-LM machinery — "voice conversion" = TTS with content from audio instead of text.

### Emotion and style control

- **StyleTTS 2 / EmoKnob-style**: explicit style encoders separate content from emotion/prosody; control via style vector arithmetic or reference clips.
- **Prompt-based**: newer TTS models accept natural-language style prompts ("say this excitedly," "whispered") — the LM conditions on text + style description jointly.
- **Fine-grained prosody**: duration/pitch/energy predictors (FastSpeech variance adaptor) or diffusion-based prosody models give explicit control over rhythm and intonation.

### Singing voice synthesis

Generate singing from score + lyrics: models like DiffSinger, SOFA, and singing-voice codecs handle pitch (MIDI notes), phoneme timing, and vibrato explicitly — harder than speech because pitch is continuous and expressive, not just linguistic.

## Video generation: deeper mechanics

### Why video is not "image diffusion × T"

Three specific difficulties beyond raw scale:

1. **Temporal coherence**: each frame must agree with neighbors — naive independent generation flickers. Solutions: temporal attention/convolutions, optical-flow consistency losses, first-frame conditioning.
2. **Motion complexity**: objects move, deform, occlude — the model must learn physics-like regularities from data. Current models approximate this statistically; complex interactions (fluid, cloth, crowds) remain weak.
3. **Duration scaling**: attention over spacetime is `O((T·H·W)²)` naive; even with compression, long videos strain memory — hence cascaded/short-clip + extension approaches.

### Cascaded vs. monolithic architectures

- **Cascaded** (Imagen Video, early Veo): base model generates low-res short clip → temporal super-res → spatial super-res → possibly frame interpolation. Each stage is smaller/faster; errors compound but each is debuggable.
- **Monolithic DiT** (Sora-style): single large transformer over spacetime latents; simpler conceptually, scales with compute; quality ceiling higher but training/inference cost extreme.
- **Hybrid**: base image model + lightweight temporal modules (AnimateDiff, MotionCtrl) — cheapest path to video, quality below frontier monolithic models.

### Evaluation challenges specific to video

- **FVD** (Fréchet Video Distance): I3D/VideoMAE feature-space analogue of FID — standard but insensitive to physics plausibility.
- **Temporal consistency metrics**: flow-warp error (does frame t+1 match warped frame t?), object tracking persistence.
- **Physics benchmarks**: emerging evals test conservation (does a ball bounce realistically?), material behavior, cause-effect.
- **Human eval dominates**: current video models are judged primarily by human preference — automated metrics lag perceived quality.

## World models and simulation

Video generation is converging with **world models** — models that simulate environment dynamics given actions, not just text prompts:

- **GameNGen / DIAMOND-style**: generate playable game frames in real time from actions — a diffusion model as game engine.
- **Genie-style**: latent action models learn environment dynamics from unlabeled video, enabling prompt→playable-world.
- **Robotics**: video-prediction models as simulators for policy training (cheaper than physics engines for some tasks).

This reframes video generation: the same architecture that makes a pretty clip can serve as a learned simulator — a major research direction with implications for robotics, autonomous driving, and entertainment.

## Production deployment considerations

- **Latency**: real-time video gen (>24fps) is research-stage; current APIs are minutes-per-clip — positioned for previsualization, advertising, content creation rather than interactive use.
- **Cost**: frontier video gen costs ~$0.50–2.00 per second of output at API prices — a 30s clip can cost $15–60.
- **Content moderation**: video deepfakes are the highest-risk generative modality — provenance watermarking (C2PA), platform detection, and legal frameworks are active battlegrounds.
- **Iteration workflow**: professional use involves prompt iteration, first-frame control, camera-motion control (e.g., motion brush), and editing — the "tool" is the model + control interfaces, not just text prompt.

## Exercises (continued)

6. Compute token throughput: a codec LM generating 30s of audio at 75 tokens/s × 8 codebooks — how many autoregressive steps, and how does RVQ depth affect generation strategy (coarse-first vs. joint)?
7. Explain why first-frame conditioning solves prompt-adherence for video but introduces a new failure mode (what if the first frame is bad?).
8. Compare cascaded vs. monolithic video diffusion on: training complexity, inference cost, error modes, quality ceiling.
9. Design an eval for "physics plausibility" in generated video — what specific tests would you run?
10. A startup wants real-time avatar video for video calls. Compare: video-diffusion generation, image-diffusion + warping, and codec-based approaches on latency, quality, and cost.
