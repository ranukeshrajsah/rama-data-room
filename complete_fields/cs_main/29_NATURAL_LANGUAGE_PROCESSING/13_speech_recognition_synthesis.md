---
id: nlp-13
title: "Automatic Speech Recognition and Text-to-Speech"
domain: natural_language_processing
subdomain: speech_recognition_synthesis
abstract: "Speech recognition (ASR) converts audio to text; text-to-speech (TTS) converts text to audio. This treatise covers the speech signal, acoustic features (MFCCs, spectrograms, filterbanks), classical HMM/GMM approaches, the deep learning revolution (CNNs, RNNs, Transformers, Conformer), end-to-end models (wav2vec, Whisper), speaker adaptation, TTS architectures (concatenative, parametric, neural vocoders), voice cloning, multilingual speech, and evaluation metrics (WER, MOS)."
keywords: [ASR, speech recognition, TTS, text-to-speech, acoustic modeling, Whisper, wav2vec, Conformer, vocoder, MFCC, word error rate, speaker diarization]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Jurafsky & Martin SLP ch. 9-11, Radford et al. 2023 Whisper, Baevski et al. 2020 wav2vec, Gulati et al. 2020 Conformer, Shen et al. 2018 natural TTS, van den Oord et al. 2016 WaveNet]
evidence_class: widely_accepted_practice
related: [nlp-02, nlp-05, nlp-12]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/29_NATURAL_LANGUAGE_PROCESSING/13_speech_recognition_synthesis.md
document_type: document
last_reviewed: 2026-11-25
---

# Automatic Speech Recognition and Text-to-Speech

## 1. Speech as Signal and Language

Speech is the primary human communication modality — ASR and TTS bridge the audio-text gap. ASR converts spoken audio → text; TTS converts text → spoken audio. Both face challenges text doesn't: speaker variability (accent, pitch, rate), background noise, channel effects (phone vs. studio), coarticulation (sounds blend), and the mapping between continuous acoustic signal and discrete linguistic units.

Applications: voice assistants, transcription, accessibility (screen readers), call centers, meeting transcription, language learning, dubbing, voice cloning.

## 2. The Speech Signal

### 2.1 Acoustic representation

Raw audio is a waveform — pressure variations over time sampled at 16kHz (telephony) to 48kHz (studio). Key representations:

- **Spectrogram**: time-frequency energy distribution via Short-Time Fourier Transform (STFT). Shows formants (resonance frequencies), harmonics (pitch), temporal structure.
- **Mel spectrogram / log-mel filterbank**: perceptually-weighted frequency scale (mel scale approximates human pitch perception). Standard input for neural models — captures relevant acoustic info compactly.
- **MFCCs** (Mel-Frequency Cepstral Coefficients): classic features — DCT of log-mel spectrum; capture spectral envelope while discarding fine pitch detail. Still used in classical systems and as features.
- **Pitch/prosody**: fundamental frequency (F0), energy, speaking rate — carry emphasis, emotion, question vs. statement.

### 2.2 Linguistic units

Speech → phonemes → words → sentences. Phonemes are the smallest contrastive units ('bat' vs. 'pat' differ in /b/ vs. /p/). ASR must solve:

- **Segmentation**: where do word boundaries fall? (Continuous speech has no silence between words.)
- **Coarticulation**: sounds influence neighbors — 'ten bucks' sounds like 'tem bucks'.
- **Homophones**: 'their/there/they're' — context needed.
- **Disfluencies**: 'um', 'uh', false starts, repetitions — natural speech is messy.

## 3. Classical ASR: HMM/GMM

Pre-2010s dominant architecture:

- **Hidden Markov Models**: model speech as sequence of hidden states (phonemes) emitting acoustic observations. Viterbi decoding finds most likely state sequence.
- **Gaussian Mixture Models**: model acoustic feature distributions per state — 'this spectral pattern → /k/ sound'.
- **Pronunciation lexicon**: maps words → phoneme sequences.
- **Language model**: n-gram or neural LM scores word sequences — resolves acoustic ambiguity.

Pipeline: audio → features → HMM/GMM acoustic model → pronunciation lexicon → language model → word sequence. Complex but effective for constrained domains. Gave way to end-to-end neural models.

## 4. Deep Learning ASR

### 4.1 Hybrid neural/HMM

Neural networks replaced GMMs for acoustic modeling: DNNs → RNNs/LSTMs → CNNs → LSTMs trained to predict HMM states. Language models remained separate (n-gram → RNN → Transformer). Standard ~2012-2018.

### 4.2 End-to-end models

Map audio directly to text/transcripts without explicit HMM/lexicon:

- **CTC** (Connectionist Temporal Classification): align variable-length audio to text without frame-level labels — collapsing repeated predictions. Early end-to-end approach.
- **Attention-based encoder-decoder**: encoder processes audio features, decoder generates text tokens with attention — flexible alignment.
- **Transformer/Conformer**: self-attention over audio frames + convolutional local processing. Conformer (Gulati et al. 2020) combines convolution (local acoustic patterns) + attention (long-range context) — state-of-art architecture.
- **RNN-Transducer**: streaming-friendly architecture — encoder + predictor + joint network; standard for on-device ASR.

### 4.3 Self-supervised and large-scale models

- **wav2vec 2.0** (Baevski et al. 2020): self-supervised pretraining on unlabeled audio — learn speech representations, fine-tune on small labeled data. Breakthrough for low-resource languages.
- **Whisper** (Radford et al. 2023): OpenAI's model trained on 680k hours of multilingual audio — encoder-decoder Transformer handling 99 languages, multiple tasks (transcription, translation, language ID, timestamps). Robust to noise, accents, diverse domains. Open-sourced, became standard for general ASR.
- **Conformer-Transducer, ContextNet**: streaming/low-latency variants for real-time applications.

## 5. ASR Challenges

- **Accents and dialects**: non-native accents, regional dialects — models trained on standard speech underperform. Whisper improved but gaps remain.
- **Noise and reverberation**: background noise, echo, multiple speakers — need robust training (noise augmentation) or enhancement preprocessing.
- **Speaker diarization**: who said what? — separate task of segmenting audio by speaker; pyannote, NVIDIA NeMo.
- **Code-switching**: speakers mixing languages mid-sentence — multilingual models help.
- **Domain adaptation**: medical terminology, technical jargon, names — fine-tuning on domain data or contextual biasing.
- **Low-resource languages**: wav2vec self-supervision + multilingual transfer help; still challenging for truly low-resource.
- **Streaming/latency**: real-time transcription requires low-latency models — RNN-T, streaming Conformers.

## 6. Evaluation

- **Word Error Rate (WER)**: (substitutions + deletions + insertions) / total words. Standard metric — lower is better. Human transcription ~4-5% WER; good systems ~5-10% on clean speech, higher on noisy.
- **Character Error Rate (CER)**: for languages without word boundaries (Chinese, Japanese).
- **Real-time factor (RTF)**: processing speed vs. audio duration — must be <1 for real-time.
- **Speaker-attributed WER**: for diarization tasks.

## 7. Text-to-Speech

TTS converts text → natural speech. Approaches evolved through generations:

### 7.1 Concatenative synthesis

Record speech units (phonemes, diphones, words), concatenate with signal processing to smooth transitions. Natural timbre but robotic prosody, limited flexibility — can't say words not in database.

### 7.2 Parametric synthesis

Model speech parameters (spectral envelope, pitch, duration) statistically — HMM-based synthesis. Flexible (can synthesize any text) but buzzy/robotic quality.

### 7.3 Neural TTS — current standard

Modern neural TTS generates high-quality, natural speech:

- **Tacotron 2** (Shen et al. 2018): encoder-decoder generates mel spectrograms from text; vocoder converts to waveform. Attention mechanism aligns text to audio — handles variable-length output.
- **FastSpeech**: non-autoregressive variant — faster, more controllable duration/pitch.
- **VITS** (Kim et al. 2021): end-to-end VAE + normalizing flows + adversarial training — generates waveforms directly, state-of-art quality.
- **YourTTS, XTTS**: multilingual, voice-cloning variants — clone voice from short sample.
- **Neural vocoders**: WaveNet (van den Oord et al. 2016) — autoregressive waveform generation, high quality but slow; improved by Parallel WaveNet, WaveGlow, HiFi-GAN (fast, high-quality GAN-based).

### 7.4 Voice cloning and personalization

Zero-shot voice cloning: provide short audio sample → synthesize speech in that voice. Used for accessibility (custom voices for people who can't speak), entertainment (AI voice actors), personalization.

## 8. Speech Translation and Multimodal

- **Speech-to-speech translation**: ASR → MT → TTS pipeline, or end-to-end models (Meta's SeamlessM4T). Latency vs. quality trade-off.
- **Speech-to-text translation**: ASR + MT — common in meeting tools.
- **Emotional/prosodic TTS**: generate speech with emotion, emphasis, question intonation — controllable via style embeddings or prompts.

## 9. Applications

- **Voice assistants**: Siri, Alexa, Google Assistant — wake word + ASR + dialogue + TTS.
- **Transcription**: meeting notes (Otter, Fireflies), legal/medical transcription, podcast transcription.
- **Accessibility**: screen readers, voice control for motor impairments, communication aids for speech disorders.
- **Call centers**: automated transcription, sentiment analysis on calls.
- **Language learning**: pronunciation assessment, speaking practice.
- **Dubbing**: film/TV dubbing with voice preservation — Netflix, YouTube auto-dubbing.
- **Voice interfaces**: hands-free computing, in-car systems, smart home control.

## 10. Open Problems

- **Robustness**: noise, accents, overlapping speech, far-field audio.
- **Low-resource languages**: self-supervised learning helps but gaps remain.
- **Expressive TTS**: natural emotion, emphasis, conversational prosody — improving but not solved.
- **Real-time processing**: low-latency ASR/TTS for natural conversation.
- **Privacy**: on-device processing for sensitive audio (medical, legal).
- **Evaluation**: subjective quality metrics for TTS (MOS — Mean Opinion Score); WER doesn't capture everything.
- **Ethical concerns**: voice cloning misuse (deepfakes), consent for voice data, accessibility benefits vs. surveillance risks.

## 11. Summary

ASR and TTS bridge speech and text: ASR evolved from HMM/GMM through hybrid neural models to end-to-end Transformers (Conformer, Whisper) achieving near-human accuracy on clean speech; TTS progressed from concatenative through parametric to neural models (Tacotron, VITS) producing natural, cloneable voices. Persistent challenges — noise robustness, accents, low-resource languages, expressive prosody — keep the field active. Applications span voice assistants, accessibility, transcription, and multilingual communication.

## 12. Deep Dive: MFCC and Acoustic Features

### 12.1 MFCC computation

Mel-Frequency Cepstral Coefficients are the classic speech features:

1. **Pre-emphasis**: boost high frequencies (H(z) = 1 − 0.97z⁻¹) to compensate for spectral rolloff.
2. **Framing**: split audio into 25ms windows with 10ms overlap.
3. **Windowing**: apply Hamming/Hann window to each frame.
4. **FFT**: compute power spectrum per frame.
5. **Mel filterbank**: apply ~26-40 triangular filters spaced on mel scale (perceptual pitch scale).
6. **Log**: take log of filterbank energies.
7. **DCT**: discrete cosine transform → cepstral coefficients.
8. **Liftering + delta**: optional cepstral smoothing + delta features (first/second derivatives capture dynamics).

MFCCs capture spectral envelope (formants) while discarding fine pitch detail — useful for phoneme classification but lossy for prosody/emotion. Modern neural models use raw spectrograms or learn features end-to-end.

### 12.2 Log-mel spectrogram for neural models

Modern ASR/TTS uses log-mel spectrograms directly:

- 80 mel bins (typical), 25ms window, 10ms hop.
- Log compression of mel energies.
- Normalization: per-utterance mean/variance or global statistics.

These preserve more information than MFCCs — pitch harmonics, fine spectral detail — enabling end-to-end learning of relevant features. Whisper, Conformer, and Tacotron all use log-mel spectrograms as input.

### 12.3 Prosodic features

Pitch (F0), energy, speaking rate, pauses carry meaning beyond words:
- Questions rise in pitch at end; statements fall.
- Emphasis increases energy and duration.
- Sarcasm often marked by exaggerated prosody.
- Emotion correlates with pitch range, rate, energy.

TTS must synthesize these prosodic features for naturalness; ASR should ideally use them for disambiguation (homophones) though most systems ignore prosody.

## 13. Deep Dive: CTC and RNN-Transducer

### 13.1 Connectionist Temporal Classification

CTC enables end-to-end training without frame-level alignment:

1. Audio frames → encoder → sequence of per-frame predictions over vocabulary + blank symbol.
2. Collapse repeated predictions and remove blanks → final transcript.

Example: audio "cat" → frames predict [c, c, a, a, t, t, blank, blank] → collapse → "cat".

CTC handles variable-length alignment: audio length ≠ text length; the model learns where to emit characters. Limitation: conditional independence assumption — each frame's prediction is independent given audio, which is violated in practice (language model needed separately).

### 13.2 RNN-Transducer (RNN-T)

RNN-T is the streaming-friendly alternative:

- **Encoder**: processes audio frames → acoustic representations.
- **Predictor**: processes previous output tokens → linguistic representations.
- **Joint network**: combines encoder + predictor outputs → next token distribution.

The transducer can emit tokens at any frame or "blank" to advance — naturally streaming. It's the architecture behind many on-device ASR systems (Google's streaming ASR, NVIDIA's streaming models) because it processes audio incrementally with low latency.

### 13.3 Attention-based encoder-decoder

The most flexible architecture: encoder processes entire audio → attention decoder generates text tokens autoregressively. Like machine translation but audio→text instead of text→text. Whisper uses this — full audio context, flexible alignment, handles variable-length input. Downside: needs full audio before decoding (not streaming-friendly).

## 14. Deep Dive: Whisper Architecture

### 14.1 Model design

Whisper (Radford et al. 2023) is an encoder-decoder Transformer:

- **Encoder**: processes 30-second audio chunks → log-mel spectrogram → Transformer encoder.
- **Decoder**: autoregressively generates text tokens with cross-attention to encoder.
- **Tasks**: transcription, translation (to English), language ID, timestamp prediction — all via special tokens in decoder input.
- **Sizes**: tiny (39M), base (74M), small (244M), medium (769M), large (1550M) — large-v2/v3 current standard.

### 14.2 Training data

680,000 hours of multilingual audio collected from web — weakly supervised (transcripts from video subtitles, not manually verified). This massive weakly-labeled dataset enabled robust performance across accents, noise, and domains. The key insight: **scale beats precision** — weak labels at massive scale outperform clean labels at small scale for ASR.

### 14.3 Capabilities and limitations

Strengths: 99 languages, robust to noise/accents, multiple tasks, open-source, runs locally.
Limitations: hallucination on silence/music (generates plausible text), struggles with heavy accents in low-resource languages, timestamp accuracy imperfect, no speaker diarization (separate task).

## 15. Deep Dive: Neural TTS Architectures

### 15.1 Tacotron 2 pipeline

Tacotron 2 (Shen et al. 2018) generates mel spectrograms from text:

1. **Text encoder**: character embeddings → BiLSTM → text representations.
2. **Attention decoder**: autoregressive — attends to text, predicts mel frames one at a time.
3. **Post-net**: refine mel spectrogram predictions.
4. **Vocoder**: WaveNet converts mel → waveform.

The attention mechanism learns text-audio alignment implicitly — no explicit duration model needed. Handles variable-length output naturally.

### 15.2 FastSpeech — non-autoregressive

FastSpeech removes autoregression for speed:

1. **Duration predictor**: predicts how many frames each phoneme/character occupies.
2. **Length regulator**: expand encoder outputs according to durations.
3. **Decoder**: parallel mel spectrogram generation.

Much faster than Tacotron (non-autoregressive = parallel generation) but slightly lower quality. FastSpeech 2 added variance adapters for pitch/energy control.

### 15.3 VITS — end-to-end waveform generation

VITS (Kim et al. 2021) generates waveforms directly, skipping separate vocoder:

- **Posterior encoder**: waveforms → latent z.
- **Prior encoder**: text → latent z' (flow-based normalizing flows for expressiveness).
- **Decoder**: z' → waveform.
- **Adversarial training**: discriminator ensures realism.

End-to-end training avoids cascading errors between acoustic model and vocoder; state-of-art quality with fast inference.

### 15.4 Voice cloning

Zero-shot voice cloning: provide 3-10 seconds of reference audio → extract speaker embedding → condition TTS on that embedding → synthesize speech in cloned voice. Used by XTTS, YourTTS, ElevenLabs. Ethical concerns: consent, deepfake potential.

## 16. Deep Dive: Evaluation Metrics

### 16.1 Word Error Rate (WER)

WER = (S + D + I) / N

- S = substitutions, D = deletions, I = insertions, N = total reference words.

Example: reference "the cat sat", hypothesis "the dog sat on" → S=1 (cat→dog), D=0, I=1 (on) → WER = 2/3 = 67%.

WER penalizes all errors equally — a wrong word counts same as a missing word. For languages without word boundaries, use Character Error Rate (CER).

### 16.2 Real-time factor

RTF = processing_time / audio_duration. RTF < 1 means faster than real-time (required for live transcription). RTF > 1 means can't keep up.

### 16.3 Mean Opinion Score (MOS) for TTS

Human listeners rate naturalness 1-5:
- 5: completely natural, indistinguishable from human.
- 4: natural with slight artifacts.
- 3: somewhat natural but noticeable issues.
- 2: robotic but intelligible.
- 1: unintelligible.

Modern neural TTS achieves MOS ~4.0-4.5 — approaching human speech (~4.5). Subjective but gold standard for quality.

## 17. Deep Dive: Exercises

1. **WER computation.** Compute WER for reference "the quick brown fox jumps over the lazy dog" vs. hypothesis "the quick brown fox jump over lazy dog". Count substitutions, deletions, insertions.

2. **MFCC walkthrough.** Trace 25ms of audio at 16kHz through MFCC extraction — how many samples, how many frames, what dimensionality results?

3. **CTC alignment.** For audio predicting [h, e, l, l, o, blank] over 10 frames, what final transcript does CTC produce? What if predictions are [h, h, e, l, l, o, o, blank, blank, blank]?

4. **TTS architecture comparison.** Compare Tacotron 2 vs. VITS on: training complexity, inference speed, quality, controllability. Which for real-time voice assistant?

5. **Robustness design.** Design an ASR pipeline for a drive-thru restaurant (noise, accents, domain vocabulary). What preprocessing, model choice, and post-processing?

## 18. Deep Dive: Landmark Speech Systems

| System | Year | Approach | Significance |
|--------|------|----------|--------------|
| **Dragon NaturallySpeaking** | 1997 | HMM/GMM | First consumer ASR |
| **Siri** | 2011 | HMM → DNN | Voice assistant mainstream |
| **Google Voice** | 2012 | DNN acoustic model | Mobile ASR |
| **Deep Speech 2** | 2015 | End-to-end RNN | Baidu's breakthrough |
| **wav2vec 2.0** | 2020 | Self-supervised | Low-resource breakthrough |
| **Conformer** | 2020 | Conv + attention | SOTA architecture |
| **Whisper** | 2022 | 680k hours weakly-labeled | Open-source standard |
| **Tacotron 2** | 2018 | Attention + WaveNet | Natural TTS |
| **VITS** | 2021 | End-to-end VAE + flows | SOTA TTS quality |
| **XTTS/ElevenLabs** | 2023 | Voice cloning | Zero-shot cloning |

## 19. Deep Dive: Formal Derivations

### 19.1 From waveform to MFCCs

MFCC extraction is a fixed signal-processing pipeline, and understanding each stage explains both its power and its limits.

1. **Pre-emphasis.** Speech spectra tilt toward low frequencies; a first-order filter $y[n] = x[n] - \alpha x[n-1]$ with $\alpha \approx 0.97$ flattens the spectrum and boosts high-frequency formants. At 16 kHz this is a single multiply-add per sample.

2. **Framing and windowing.** Speech is quasi-stationary over ~25 ms. Frames of 400 samples (25 ms at 16 kHz) are extracted every 160 samples (10 ms hop), giving 100 frames per second. Each frame is multiplied by a Hamming window $w[n] = 0.54 - 0.46\cos(2\pi n / (N-1))$ to reduce spectral leakage at frame boundaries.

3. **Spectral analysis.** The windowed frame is zero-padded and transformed: $X(k) = \sum_{n=0}^{N-1} x[n] w[n] e^{-j 2\pi kn/N}$. The power spectrum $|X(k)|^2$ is passed through ~26–40 triangular **Mel filters**. The Mel scale approximates human pitch perception: $\mathrm{mel}(f) = 2595 \log_{10}(1 + f/700)$, nearly linear below 1 kHz and logarithmic above — matching the cochlea's frequency resolution.

4. **Log and DCT.** Log energies $\log \sum_k |X(k)|^2 H_m(k)$ decorrelate the filterbank outputs; a discrete cosine transform compresses them into cepstral coefficients. Keeping the first 13 MFCCs discards fine spectral detail while retaining the envelope that carries phonetic identity. Appending deltas ($\Delta$, $\Delta\Delta$) captures frame-to-frame dynamics — crucial for plosives and diphthongs.

**Limitation:** MFCCs discard phase and fine spectral structure, which is why modern systems replaced them with learned filterbanks (SincNet) or raw-waveform frontends (wav2vec). The pipeline remains the baseline for comparison and for resource-constrained deployment.

### 19.2 CTC: alignment without supervision

Connectionist Temporal Classification solves the core ASR problem: audio frames (~100/sec) and text characters/words have no alignment. CTC introduces a **blank** symbol and defines the probability of a transcript $\pi$ as the sum over all frame-level paths that collapse to $\pi$ after (a) removing repeats and (b) deleting blanks.

For a path $z = z_1 \ldots z_T$ over vocabulary $V \cup \{\text{blank}\}$, the collapse function $\mathcal{B}$ maps e.g. `h-he-llo--o` → `hello`. The transcript probability is

$$P(\pi \mid x) = \sum_{z:\, \mathcal{B}(z) = \pi} \prod_{t=1}^{T} p(z_t \mid x, t),$$

computed efficiently by a forward-backward recursion over an extended label sequence with blanks inserted between every character. Training maximizes $\log P(\pi \mid \text{audio})$ by gradient ascent; at inference, beam search over CTC outputs (with optional language-model fusion) produces the transcript. The blank symbol lets the model "wait" during silence and long vowels — a learned alignment emerges without ever seeing frame-level labels.

### 19.3 Worked WER example

Reference: `the cat sat on the mat` (6 words). Hypothesis: `the cat sat on a mat` (6 words). Alignment via Levenshtein edit distance at word level: substitute `the`→`a` costs 1 → WER = 1/6 ≈ 0.167. A deletion example: hypothesis `the cat sat mat` deletes `on` → also 1/6. Insertions count symmetrically. WER below ~5% is considered near-human for clean read speech; conversational speech remains substantially harder, and WER can exceed 100% on pathological outputs because insertions add to the numerator without bound.

### 19.4 Source-filter model of speech production

The classical account (Fant, 1960) models speech as a **source** (glottal pulses for voiced sounds, noise for unvoiced) filtered by the **vocal tract** — a time-varying resonator whose formant frequencies encode vowels and consonant manner. This explains why MFCCs work: they capture the spectral envelope, i.e., the filter, while ignoring pitch (the source). Modern neural TTS inverts this: Tacotron-style models predict mel-spectrograms (the filter output) and a vocoder (WaveNet, HiFi-GAN, VITS flow) reconstructs the waveform — effectively learning the source-filter decomposition end-to-end.

### 19.5 Speaker and channel adaptation

ASR error rates vary dramatically across accents, microphones, and noise conditions. Adaptation techniques include: **speaker adaptation** (fine-tune on a few minutes of enrollment audio, or use i-vector/x-vector conditioning), **noise robustness** (SpecAugment time/frequency masking during training — a cheap augmentation that dramatically improves noisy-speech WER), and **domain adaptation** (fine-tune on in-domain transcripts). Whisper's training recipe — 680k hours of weakly labeled multilingual audio with noise and accents naturally present — is essentially large-scale robustness training, which is why it generalizes far better than models trained on clean read speech.

### 19.6 Exercises

1. **Mel filterbank.** Compute the Mel values for 100 Hz, 1000 Hz, and 8000 Hz. At what frequency does the Mel scale reach 1000 mel?
2. **CTC collapse.** Apply the collapse rule to the paths `c-ca-at--` and `--cc--aa--tt--`; state the resulting transcripts and explain why `cat` cannot be produced from `c-a-t` with single blanks removed incorrectly.
3. **Frame counting.** For 5 seconds of 16 kHz audio with 25 ms frames and 10 ms hop, how many frames result? How many MFCC coefficients per frame with deltas?
4. **Robustness ablation.** SpecAugment masks two frequency bands (up to 27 mel bins) and two time spans per utterance. Explain why this improves noisy-condition WER without hurting clean-speech WER.
