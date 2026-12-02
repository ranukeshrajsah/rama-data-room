---
domain_id: AIIS-25-134
title: AI for Low-Resource Languages — Multilingual NLP, Language Preservation and Digital Inclusion
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [low-resource languages, multilingual NLP, cross-lingual transfer, language preservation, underrepresented languages, NLLB, Masakhane, digital language diversity]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/ai_for_low_resource_languages/CH134_AI_FOR_LOW_RESOURCE_LANGUAGES_MULTILINGUAL_PRESERVATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# AI for Low-Resource Languages — Multilingual NLP, Language Preservation and Digital Inclusion

## Abstract

AI for low-resource languages addresses the challenge that most of the world's ~7,000 languages have minimal digital presence — few speakers online, little training data, limited NLP tools. The field encompasses multilingual foundation models (mBERT, XLM-R, mT5, BLOOM, Llama multilingual variants) trained on hundreds of languages, cross-lingual transfer techniques enabling high-resource languages to bootstrap low-resource ones, dedicated low-resource NLP efforts (Masakhane for African languages, XTREME benchmarks), machine translation for underrepresented languages (NLLB-200 covering 200 languages), and language preservation technologies (documentation, speech recognition, text-to-speech for endangered languages). The evidence base is [ESTABLISHED] for high-resource multilingual models (English, Chinese, Spanish, etc.) and for cross-lingual transfer showing promise on benchmarks; it is [EMERGING] for genuinely low-resource languages (hundreds of speakers, minimal data) and for language preservation at scale; and claims that multilingual models achieve equitable performance across all languages are [CONTESTED] — performance varies enormously by language resource level, with the lowest-resource languages still far behind. Open problems include data scarcity, evaluation gaps, script/tokenization challenges, cultural bias, and the tension between standardization and linguistic diversity.

## Keywords

low-resource languages, multilingual NLP, cross-lingual transfer, language preservation, NLLB, Masakhane, digital language diversity, endangered languages

## 1. Motivation: The Digital Language Divide

The world's linguistic diversity (~7,000 languages) is poorly represented in digital spaces and AI training data [ESTABLISHED]. Most NLP research and resources focus on a handful of high-resource languages (English, Chinese, Spanish, French, German, etc.) — creating a *digital language divide* where speakers of low-resource languages are excluded from AI benefits [ESTABLISHED]. Low-resource languages include: languages with few speakers (endangered languages), languages with speakers but little digital content (many African, Asian, indigenous languages), and languages with oral rather than written traditions [ESTABLISHED].

The stakes are high: language is identity, culture, and knowledge transmission — excluding languages from AI risks accelerating language death and digital marginalization [CONTESTED]. AI for low-resource languages serves dual purposes: *inclusion* (enabling speakers to use AI tools) and *preservation* (documenting and revitalizing endangered languages) [ESTABLISHED]. The field intersects computational linguistics, sociolinguistics, language documentation and digital humanities [ESTABLISHED].

## 2. Multilingual Foundation Models

Modern multilingual models are trained on data spanning hundreds of languages [ESTABLISHED]. *mBERT* (Devlin et al., 2019) — BERT pretrained on 104 languages with shared vocabulary — pioneered massively multilingual pretraining [ESTABLISHED]. *XLM-R* (Conneau et al., 2020) — RoBERTa trained on 100 languages with 2.5TB of filtered CommonCrawl data — became the standard multilingual encoder [ESTABLISHED]. *mT5* (Xue et al., 2021) — T5 trained on 101 languages — enabled multilingual generation [ESTABLISHED]. *BLOOM* (Scao et al., 2022) — a 176B-parameter multilingual LLM trained on 46 languages including many African languages — emphasized linguistic diversity [ESTABLISHED]. *Llama* and other LLMs have multilingual capabilities through training data, though performance varies [ESTABLISHED].

These models enable *zero-shot cross-lingual transfer* — performing tasks in languages not seen during task-specific training — but performance degrades sharply for low-resource languages [CONTESTED]. The *curse of multilinguality* — that adding more languages dilutes per-language capacity — is a documented phenomenon [CONTESTED]. Multilingual models are typically evaluated on high-resource languages; low-resource performance is under-measured [CONTESTED].

## 3. Cross-Lingual Transfer and Adaptation

Cross-lingual transfer leverages high-resource languages to bootstrap low-resource ones [ESTABLISHED]. *Zero-shot transfer*: training on English, testing on Swahili — works moderately for related tasks but degrades for distant languages [ESTABLISHED]. *Few-shot adaptation*: fine-tuning on small amounts of target-language data — significantly improves performance [ESTABLISHED]. *Pivot-based approaches*: translating through a high-resource pivot language — simple but lossy [ESTABLISHED]. *Multilingual fine-tuning*: training on multiple languages simultaneously to improve cross-lingual generalization [ESTABLISHED]. *Adapter modules*: language-specific adapters on shared multilingual backbones — efficient for adding new languages [EMERGING].

*Curriculum learning* — training first on high-resource languages then low-resource — can improve transfer [EMERGING]. *Contrastive alignment* — aligning representations across languages — improves cross-lingual consistency [EMERGING]. The fundamental challenge is that transfer assumes linguistic similarity — languages with different scripts, morphology, word order, and cultural contexts resist transfer [ESTABLISHED].

## 4. Machine Translation for Low-Resource Languages

Machine translation (MT) for low-resource languages is a major application [ESTABLISHED]. *NLLB-200* (Costa-jussà et al., 2022) — No Language Left Behind — supports 200 languages including many low-resource ones, trained on mined bitext and distilled from larger models [ESTABLISHED]. *Google Translate* covers 130+ languages; *Microsoft Translator* similar coverage [ESTABLISHED]. Quality varies enormously — high for European languages, poor for many African/Asian languages [CONTESTED].

Challenges include: *data scarcity* (little parallel text), *script diversity* (different writing systems), *morphological complexity* (rich inflection in many low-resource languages), *code-switching* (mixing languages), and *dialectal variation* [ESTABLISHED]. *Back-translation* — using target-to-source MT to generate synthetic parallel data — is a key technique for low-resource MT [ESTABLISHED]. *Multilingual pretraining* followed by fine-tuning on available parallel data is standard practice [ESTABLISHED]. Evaluation is hard — reference-based metrics (BLEU, chrF) require reference translations that are scarce for low-resource languages [CONTESTED].

## 5. Language Preservation and Documentation

AI supports language preservation — documenting, reviving and maintaining endangered languages [EMERGING]. *Documentation*: automatic transcription of audio recordings, forced alignment, glossing — accelerating language documentation for linguists [EMERGING]. *Speech technologies*: ASR and TTS for endangered languages — enabling voice interfaces and accessibility [EMERGING]. *Text generation*: generating language learning materials, dictionaries, stories in low-resource languages [EMERGING]. *Machine translation*: enabling communication between speakers of endangered and dominant languages [EMERGING].

Projects include: *Google's Language Atlas* documenting 3,000+ languages, *Endangered Languages Project*, *ELAR* (Endangered Languages Archive), and community-driven efforts (Masakhane, African Languages Technology) [ESTABLISHED]. AI accelerates documentation but doesn't replace human linguistic expertise — community involvement is essential for ethical preservation [CONTESTED]. *Language death* is accelerating — AI could either accelerate it (by privileging dominant languages) or slow it (by enabling digital presence) [CONTESTED].

## 6. Community-Driven NLP: Masakhane and Beyond

Low-resource NLP is increasingly community-driven [ESTABLISHED]. *Masakhane* — a grassroots African NLP community — has produced benchmarks (MasakhaneNER, MasakhaNER), datasets, and models for African languages, emphasizing community ownership and African linguistic expertise [ESTABLISHED]. *AI4Bharat* for Indian languages, *AmericasNLP* for indigenous American languages, *SEACrowd* for Southeast Asian languages — regional initiatives building local NLP capacity [ESTABLISHED]. These efforts emphasize *participatory* approaches — involving native speakers in data creation, evaluation and model development [ESTABLISHED].

The community-driven model addresses a key failure of top-down approaches: outside researchers often lack cultural/linguistic context, producing models that don't serve actual communities [CONTESTED]. *Capacity building* — training local NLP researchers — is as important as building models [ESTABLISHED]. *Sustainability* — ensuring projects continue beyond initial funding — is a persistent challenge [CONTESTED].

## 7. Challenges: Data, Scripts, Morphology and Evaluation

Low-resource NLP faces unique technical challenges [ESTABLISHED]. *Data scarcity*: limited text, speech, and parallel data — requiring creative data augmentation, transfer learning, and few-shot methods [ESTABLISHED]. *Script diversity*: many languages use non-Latin scripts (Arabic, Devanagari, Chinese, Ge'ez, etc.) — requiring script-specific tokenization, normalization, and modeling [ESTABLISHED]. *Morphological complexity*: agglutinative and polysynthetic languages (Finnish, Turkish, many African languages) have complex word formation — challenging tokenization and generation [ESTABLISHED]. *Code-switching*: speakers mix languages (e.g., English-Hindi, English-Arabic) — requiring models that handle mixed-language input [ESTABLISHED]. *Dialectal variation*: languages have many dialects with different vocabularies and grammars [ESTABLISHED].

*Evaluation* is particularly hard: benchmarks are scarce, reference data limited, and automatic metrics may not capture linguistic quality [CONTESTED]. *Human evaluation* by native speakers is essential but expensive and hard to scale [CONTESTED]. *Cultural bias*: models trained on dominant-language data encode cultural assumptions that may not transfer [CONTESTED].

## 8. Applications and Impact

AI for low-resource languages enables practical applications [ESTABLISHED]. *Communication*: machine translation enabling cross-language communication, especially for immigrants, refugees, and international development [ESTABLISHED]. *Education*: multilingual educational content, language learning tools, automated grading for low-resource languages [ESTABLISHED]. *Healthcare*: multilingual medical information, patient communication, health literacy [ESTABLISHED]. *Government*: multilingual citizen services, document translation, accessibility [ESTABLISHED]. *Media*: content localization, subtitle translation, accessibility for non-dominant language speakers [ESTABLISHED]. *Research*: enabling NLP research on linguistic diversity, documenting language change [EMERGING].

The impact is potentially transformative — enabling billions of speakers to access AI benefits currently limited to high-resource language speakers [EMERGING]. However, *quality disparities* mean benefits are uneven — high-resource languages within multilingual models get good performance; lowest-resource languages get poor performance [CONTESTED].

## 9. Algorithmic Details and Techniques

Key techniques for low-resource NLP [ESTABLISHED]. *Subword tokenization*: SentencePiece, BPE trained on target-language text — handling morphological complexity better than word-level tokens [ESTABLISHED]. *Multilingual pretraining*: shared vocabulary and parameters across languages, enabling transfer [ESTABLISHED]. *Adapter modules*: small language-specific modules on shared backbones — parameter-efficient adaptation [EMERGING]. *Prompt-based methods*: using multilingual LLMs with prompts in target language — zero/few-shot capabilities [ESTABLISHED]. *Data augmentation*: back-translation, synonym replacement, code-switching augmentation — expanding limited training data [ESTABLISHED]. *Self-training*: using model predictions on unlabeled target-language data as pseudo-labels [ESTABLISHED]. *Cross-lingual embeddings*: aligning word/sentence embeddings across languages for transfer [ESTABLISHED].

*Few-shot learning* — adapting with minimal examples — is crucial for languages with tiny datasets [ESTABLISHED]. *Meta-learning* — learning to learn across languages — can improve adaptation to new languages [EMERGING]. *Unsupervised methods* — learning from monolingual text without parallel data — are essential where parallel corpora are unavailable [EMERGING].

## 10. Benchmarks, Datasets and Evaluation

Evaluation infrastructure for low-resource languages is developing [ESTABLISHED]. *XTREME* (Hu et al., 2020) — Cross-lingual TRansfer Evaluation of Multilingual Encoders — benchmarks transfer across 40 languages and diverse tasks [ESTABLISHED]. *XTREME-R*, *XGLUE*, *IndicGLUE*, *African Languages* benchmarks — regional and task-specific evaluations [ESTABLISHED]. *FLoRes* (Goyal et al., 2022) — machine translation evaluation for low-resource languages with human references [ESTABLISHED]. *MasakhaNER* — named entity recognition for African languages [ESTABLISHED].

*Benchmark gaps*: most benchmarks cover medium-resource languages; truly low-resource languages are underrepresented [CONTESTED]. *Evaluation metrics*: BLEU/chrF for MT, F1 for NER, accuracy for classification — but these may not capture linguistic appropriateness or cultural sensitivity [CONTESTED]. *Human evaluation*: native speaker judgments essential but expensive — community-driven evaluation is emerging [ESTABLISHED]. *Linguistic diversity metrics*: measuring whether models handle dialects, code-switching, morphological variation [EMERGING].

## 11. Limitations and Open Problems

AI for low-resource languages faces fundamental challenges [ESTABLISHED]. *Data scarcity*: the fundamental bottleneck — limited text, speech, parallel data for most languages [ESTABLISHED]. *Evaluation gaps*: benchmarks and metrics underrepresent low-resource languages [CONTESTED]. *Quality disparities*: multilingual models perform poorly on lowest-resource languages [CONTESTED]. *Script/tokenization*: non-Latin scripts and complex morphology challenge standard NLP pipelines [ESTABLISHED]. *Cultural bias*: models encode dominant-culture assumptions [CONTESTED]. *Sustainability*: community projects struggle with funding and continuity [CONTESTED]. *Language death*: AI may accelerate or slow language loss depending on deployment [CONTESTED].

Open problems [EMERGING]: truly low-resource language modeling (hundreds of speakers); unsupervised/speech-based learning for oral languages; evaluation that captures linguistic quality; culturally-aware NLP; and governance ensuring language communities benefit from AI developments.

## 12. The Curse of Multilinguality and Model Capacity

A key [CONTESTED] phenomenon is the *curse of multilinguality*: multilingual models trained on many languages may perform worse on each individual language than monolingual models trained on that language alone — capacity is diluted across languages [CONTESTED]. Conneau et al. (2020) showed this trade-off explicitly; subsequent work on larger models suggests the curse diminishes with scale but doesn't disappear [EMERGING]. This creates a tension: massively multilingual models offer broad coverage but uneven quality; monolingual models offer depth but require per-language resources [CONTESTED].

*Language-specific capacity* — allocating model capacity proportionally to language resource level — is an active research area [EMERGING]. *Mixture-of-experts* architectures with language-specific experts could address this [EMERGING]. *Curriculum strategies* — training order and data mixing ratios — significantly affect multilingual performance [ESTABLISHED]. The fundamental question is whether a single model can achieve equitable performance across languages with vastly different resource levels [CONTESTED].

## 13. Language Technology Infrastructure

Low-resource language technology requires infrastructure beyond models [ESTABLISHED]. *Tokenization*: SentencePiece, BPE trained on target-language text — critical for handling scripts and morphology [ESTABLISHED]. *Unicode and normalization*: handling script variants, combining characters, bidirectional text — essential for many languages [ESTABLISHED]. *Fonts and rendering*: many languages lack digital fonts or have rendering issues [ESTABLISHED]. *Keyboard input*: many languages lack standard keyboard layouts or input methods [ESTABLISHED]. *Speech infrastructure*: audio recording, ASR/TTS for low-resource languages — often requiring custom models [EMERGING]. *Datasets*: text corpora, parallel data, speech corpora — scarce and often community-collected [ESTABLISHED].

*Open-source tools* — Hugging Face tokenizers, FLORES evaluation, Masakhane tools — provide infrastructure but coverage is uneven [ESTABLISHED]. *Community platforms* — Masakhane, AI4Bharat, SEACrowd — coordinate data collection and model development [ESTABLISHED]. The infrastructure gap is often the bottleneck — models are useless without tokenizers, fonts, input methods, and evaluation data [ESTABLISHED].

## 14. Ethical and Political Dimensions

Low-resource language AI has deep ethical and political implications [CONTESTED]. *Language rights*: linguistic diversity is a human right; AI exclusion threatens language survival [CONTESTED]. *Data sovereignty*: who owns language data? Communities may not want their language data used without consent [CONTESTED]. *Cultural appropriation*: outside researchers building models for communities they don't belong to — extracting value without benefit-sharing [CONTESTED]. *Colonial dynamics*: NLP research historically centered Western languages and perspectives — low-resource NLP must avoid repeating these patterns [CONTESTED]. *Participation*: community involvement in data creation, model development, and deployment decisions is essential for ethical practice [ESTABLISHED].

*Benefit sharing*: ensuring communities benefit from AI developments in their languages — through capacity building, economic opportunities, and cultural preservation [CONTESTED]. *Governance*: who decides which languages get AI support? Market forces favor high-resource languages; ethical frameworks must ensure equitable coverage [CONTESTED]. The field is inherently political — technical choices have social consequences [CONTESTED].

## 15. Emerging Approaches: Speech, Multimodal and Beyond

New approaches are expanding low-resource language AI beyond text [EMERGING]. *Speech-based learning*: learning from audio without text — crucial for oral languages and languages with limited writing systems [EMERGING]. *Multimodal low-resource models*: combining speech, images, and limited text for richer representation [EMERGING]. *Self-supervised speech models*: wav2vec 2.0, HuBERT trained on unlabeled speech — enabling ASR for languages with little labeled data [ESTABLISHED]. *Sign languages*: AI for sign language recognition and translation — an underserved modality [EMERGING]. *Multimodal preservation*: documenting languages through audio, video, images — richer than text alone [EMERGING].

*Zero-resource speech processing* — learning speech technologies without any labeled data — is an emerging research area [EMERGING]. *Cross-lingual speech transfer* — leveraging high-resource language speech models for low-resource languages [EMERGING]. These approaches are crucial for the ~half of languages that are primarily oral or have limited written traditions [ESTABLISHED].

## 16. Historical Development and Comparative Positioning

Low-resource NLP has evolved from rule-based machine translation (1950s–90s) through statistical MT (1990s–2010s) to neural MT and multilingual transformers (2017–present) [HISTORICAL]. The deep-learning era brought multilingual pretraining (mBERT, XLM-R) and massively multilingual MT (NLLB-200); community-driven efforts (Masakhane, AI4Bharat) emerged in parallel [HISTORICAL]. The LLM era brought multilingual capabilities to foundation models but with persistent quality disparities [HISTORICAL].

Comparatively, low-resource NLP is harder than high-resource NLP — less data, more diversity, fewer tools — requiring specialized techniques and community involvement [ESTABLISHED]. The field is inherently *socio-technical* — technical challenges intertwined with cultural, political and economic factors [ESTABLISHED].

## 17. Low-Resource Language AI Systems and Tooling

The low-resource language AI ecosystem includes models, datasets, tools and community platforms [ESTABLISHED]. *Multilingual models*: mBERT, XLM-R, mT5, BLOOM, Llama multilingual, Qwen multilingual — accessible via Hugging Face [ESTABLISHED]. *MT systems*: NLLB-200 (Meta), Google Translate, Microsoft Translator, SeamlessM4T — covering hundreds of languages [ESTABLISHED]. *Community tools*: Masakhane tools, AI4Bharat models (IndicTrans, IndicBERT), SEACrowd resources — regional NLP infrastructure [ESTABLISHED]. *Datasets*: FLORES, MasakhaNER, XTREME, IndicGLUE — evaluation and training data [ESTABLISHED]. *Speech tools*: wav2vec 2.0, HuBERT, MMS (Meta's Massively Multilingual Speech) — covering 1,000+ languages [ESTABLISHED]. *Documentation tools*: ELAR, Paradisec, FLEx — software for language documentation [ESTABLISHED].

The tooling landscape is improving but uneven — high-resource languages have mature tools; low-resource languages rely on community projects and emerging models [ESTABLISHED]. *Open-source* resources dominate — commercial investment in low-resource languages is limited by market size [CONTESTED]. *Community governance* — ensuring language communities control their data and models — is an emerging priority [CONTESTED].

## 18. Relation to Other Corpus Areas

AI for Low-Resource Languages intersects NLP (Division 7, Chapters 36–40), Multilingual NLP (Chapter 40; AIIS-07-040), Foundation Models (Division 6), Digital Libraries (Division 18 — language archives), HCI (Chapter 19 — accessibility for language minorities), and Information Organization (Division 15 — language classification). It connects technical NLP to linguistic diversity and digital inclusion.

## 19. Synthesis and Implications for Practice

For practitioners and organizations, multilingual AI deployment requires language-specific evaluation — aggregate benchmarks mask severe disparities between high and low-resource languages [CONTESTED]. Teams should test on target languages, involve native speakers in evaluation, and set realistic expectations: low-resource language performance will lag behind high-resource languages [ESTABLISHED]. For language preservation projects, community partnership is essential — outside researchers should defer to community priorities, data sovereignty, and benefit-sharing [CONTESTED].

For researchers, the fundamental challenge is data scarcity — creative approaches (speech-based learning, cross-lingual transfer, unsupervised methods, community data collection) are needed [EMERGING]. Evaluation infrastructure must expand to cover truly low-resource languages with culturally appropriate metrics [EMERGING].

The deepest implication is about power: who decides which languages get AI support? Market forces favor dominant languages; ethical frameworks must ensure linguistic diversity is valued — AI could either accelerate language death or enable digital rebirth depending on choices made today [CONTESTED].

## Conclusion / Synthesis

AI for low-resource languages addresses a fundamental inequity: most of the world's languages are excluded from AI benefits. Its [ESTABLISHED] progress — multilingual models, cross-lingual transfer, NLLB-200 — has expanded coverage but with significant quality disparities. Its [EMERGING] frontier — community-driven NLP, language preservation, truly low-resource modeling — offers paths to greater inclusion. Its [CONTESTED] question is whether AI will democratize linguistic diversity or further entrench dominant-language hegemony — depending on whether communities are empowered to shape the technology. For the corpus, this subcorpus connects AI capability to linguistic justice and cultural preservation.

Looking ahead, the trajectory points toward greater linguistic inclusivity but with persistent challenges. Speech-based and multimodal approaches may unlock languages with minimal written resources; community-driven initiatives will continue to expand coverage; and foundation models will gradually improve low-resource performance through scale and better data mixing [EMERGING]. Yet the fundamental inequality — that the world's linguistic diversity vastly exceeds digital representation — means progress will be uneven for the foreseeable future [ESTABLISHED]. The field's success will ultimately be measured not by benchmark scores but by whether speakers of marginalized languages can access AI's benefits on their own terms — in their languages, with their cultural contexts, and under their governance [CONTESTED]. For the corpus, this subcorpus connects AI capability to one of the deepest forms of human diversity and the imperative of digital inclusion.

## Cross-References

- Chapter 40 (Low-Resource and Multilingual NLP; AIIS-07-040) — core multilingual NLP techniques
- Chapter 37 (Language Representations; AIIS-07-037) — cross-lingual embeddings
- Chapter 34 (Multimodal Foundation Models; AIIS-06-034) — multilingual multimodal models
- Chapter 88 (Digital Libraries; AIIS-18-088) — language archives and preservation
- Chapter 135 (AI for Accessibility; AIIS-25-135) — accessibility for language minorities
- Chapter 134 itself integrates NLP, sociolinguistics and digital inclusion

## References / Further Reading

- Devlin, J. et al. (2019). "BERT: Pre-training of deep bidirectional transformers for language understanding." NAACL 2019.
- Conneau, A. et al. (2020). "Unsupervised cross-lingual representation learning at scale." ACL 2020.
- Xue, L. et al. (2021). "mT5: A massively multilingual pre-trained text-to-text transformer." NAACL 2021.
- Scao, T. L. et al. (2022). "BLOOM: A 176B-parameter open-access multilingual language model." arXiv:2211.05100.
- Costa-jussà, M. R. et al. (2022). "No language left behind: Scaling human-centered machine translation." arXiv:2207.04672.
- Hu, J. et al. (2020). "XTREME: A massively multilingual multi-task benchmark for evaluating cross-lingual generalization." ICML 2020.
- Goyal, N. et al. (2022). "The FLoRes-101 evaluation benchmark for low-resource and multilingual machine translation." TACL 2022.
- Adelani, D. I. et al. (2021). "MasakhaNER: Named entity recognition for African languages." TACL 2021.
- Nekoto, W. et al. (2020). "Participatory research for low-resourced machine translation: A case study in African languages." FAccT 2020.
- Bird, S. (2020). "Decolonising speech and language technology." Proceedings of ACL 2020.
- Joshi, P. et al. (2020). "State and fate of linguistic diversity and inclusion in the NLP world." ACL 2020.
- Ranathunga, S. & de Silva, N. (2022). "Some languages are more equal than others: Probing deeper into the linguistic disparity in the NLP world." ACL 2022.
- Agarwal, S. et al. (2024). "IndicLLMSuite: A blueprint for a sovereign India." arXiv:2403.06350.
- Bean, A. M. et al. (2024). "Machine translation for 2000+ languages: A practical guide." arXiv:2405.16510.
