---
domain_id: AIIS-26-139
title: Datasets and Benchmarks Catalog — Canonical AIIS Datasets and Evaluation Benchmarks
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-refcollections
keywords: [datasets catalog, benchmarks, ImageNet, MNIST, GLUE, MMLU, HumanEval, SQuAD, Common Crawl, evaluation benchmarks, training datasets]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/26_REFERENCE_COLLECTIONS/CH139_DATASETS_BENCHMARKS_CATALOG.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Datasets and Benchmarks Catalog — Canonical AIIS Datasets and Evaluation Benchmarks

## Abstract

This chapter catalogs canonical datasets and benchmarks across the AIIS corpus. Datasets are organized training/validation/test resources (images, text, speech, graphs, tabular, scientific); benchmarks are standardized evaluation suites measuring model capabilities. Each entry records the entity's name, type (Dataset or Benchmark), primary division, key facts (origin, size class, task, notable role) and status. The catalog covers vision (MNIST→ImageNet lineage, COCO, Open Images), language (GLUE/SuperGLUE, MMLU, HumanEval, GSM8K, BIG-bench, SWE-bench), speech (LibriSpeech, Common Voice), retrieval (MS MARCO, BEIR, Natural Questions), web-scale corpora (Common Crawl, C4, The Pile), scientific (AlphaFold DB, protein/literature corpora), and classical tabular repositories (UCI, OpenML). Benchmarks are flagged where contamination, saturation or Goodhart effects are documented [ESTABLISHED] or suspected [CONTESTED]. Only real, publicly documented resources are listed; proprietary evaluation suites are noted as such. This catalog complements Chapter 101 (AIIS-21-101) on evaluation methodology and Chapter 103 (AIIS-21-103) on foundation-model evaluation.

## Keywords

 datasets, benchmarks, ImageNet, MNIST, GLUE, MMLU, HumanEval, SQuAD, Common Crawl, contamination, evaluation

## 1. Purpose and Schema

The corpus knowledge model defines `Dataset` and `Benchmark` as distinct entities: a dataset is a data resource; a benchmark is an evaluation protocol (dataset + metric + splits + leaderboard, sometimes + task definition). Entries follow: **Name**, **Type**, **Division(s)**, **Key facts**, **Status**. Size figures are approximate and sourced from canonical releases; where figures have grown through revisions they are noted. Status flags documented issues: `[SATURATED]` (near-ceiling performance), `[CONTAMINATED]` (training-data leakage suspected/confirmed), `[DEPRECATED]` (superseded).

## 2. Vision Datasets and Benchmarks

**MNIST** — Dataset; Division 08/04. 70k grayscale handwritten digits (60k train/10k test); the canonical "hello world" of ML since 1998 [ESTABLISHED]; effectively saturated [SATURATED]. Status: [ESTABLISHED].

**CIFAR-10 / CIFAR-100** — Dataset; Division 08. 60k 32×32 color images in 10/100 classes (Krizhevsky, 2009) [ESTABLISHED]. Status: [ESTABLISHED].

**ImageNet / ILSVRC** — Dataset+Benchmark; Division 08. ~1.2M images, 1000 classes; the ImageNet Large Scale Visual Recognition Challenge (2009–2017) drove the deep-learning revolution via AlexNet (2012) [ESTABLISHED]; largely saturated by modern models [SATURATED]. Status: [ESTABLISHED].

**COCO (Common Objects in Context)** — Dataset+Benchmark; Division 08. ~330k images with detection, segmentation, captioning and keypoint annotations (Lin et al., 2014) [ESTABLISHED]. Status: [ESTABLISHED].

**Open Images** — Dataset; Division 08. ~9M images with bounding boxes across 600 classes (Kuznetsova et al., 2020) [ESTABLISHED]. Status: [ESTABLISHED].

**Pascal VOC** — Dataset+Benchmark; Division 08. ~20-class detection/segmentation benchmark (Everingham et al., 2010–2015) [HISTORICAL]. Status: [HISTORICAL].

**Cityscapes / ADE20K / Mapillary** — Dataset family; Division 08/11. Urban scene understanding benchmarks for semantic/instance segmentation and autonomous driving [ESTABLISHED]. Status: [ESTABLISHED].

**KITTI / nuScenes / Waymo Open** — Dataset family; Division 11/23. Autonomous-driving benchmarks with LiDAR, camera and radar [ESTABLISHED]. Status: [ESTABLISHED].

## 3. Language Datasets and Benchmarks

**GLUE / SuperGLUE** — Benchmark; Division 07/16. General Language Understanding Evaluation suite of nine NLU tasks (Wang et al., 2019) and its harder successor (Wang et al., 2019b); largely saturated by 2020s models [SATURATED]. Status: [HISTORICAL].

**SQuAD** — Dataset+Benchmark; Division 07/16. Stanford Question Answering over ~100k crowdsourced questions on Wikipedia paragraphs (Rajpurkar et al., 2016); SQuAD 2.0 adds unanswerable questions [ESTABLISHED]. Status: [ESTABLISHED].

**MNLI / MultiNLI** — Dataset+Benchmark; Division 07. Multi-genre natural language inference corpus (Williams et al., 2018) [ESTABLISHED]. Status: [ESTABLISHED].

**WMT (Conference on Machine Translation)** — Benchmark; Division 07. Annual shared task and datasets for machine translation across language pairs [ESTABLISHED]. Status: [ESTABLISHED].

**Common Crawl** — Dataset; Division 07/13/16. Petabyte-scale web crawl used to train GPT-3, GPT-Neo, LLaMA and most open LLMs; noisy but comprehensive [ESTABLISHED]. Status: [ESTABLISHED].

**C4 (Colossal Clean Crawled Corpus)** — Dataset; Division 07. AllenAI's cleaned Common Crawl subset used to train T5 [ESTABLISHED]. Status: [ESTABLISHED].

**The Pile** — Dataset; Division 07. 800GB diverse text corpus (Gao et al., 2020) including books, code, papers, web text [ESTABLISHED]. Status: [ESTABLISHED].

**LAION-5B / LAION-400M** — Dataset; Division 06/08. Large image–text pair corpora scraped from the web (Schuhmann et al., 2022); basis of Stable Diffusion training; documented ethical/safety concerns [CONTESTED]. Status: [ESTABLISHED]/[CONTESTED ethics].

**Wikipedia / WikiText / Wiki-40B** — Dataset family; Division 07/15. Encyclopedia corpora used for pretraining, QA and knowledge tasks [ESTABLISHED]. Status: [ESTABLISHED].

## 4. Foundation-Model Benchmarks

**MMLU (Massive Multitask Language Understanding)** — Benchmark; Division 06/21. 57-subject multiple-choice benchmark (Hendrycks et al., 2021) covering STEM, humanities, social sciences; standard knowledge benchmark, though scores are contested for contamination and format sensitivity [CONTESTED]. Status: [ESTABLISHED]/[CONTESTED interpretation].

**BIG-bench (Beyond the Imitation Game)** — Benchmark; Division 06/21. 200+ diverse tasks probing reasoning, math, multilinguality, bias (Srivastava et al., 2023) [ESTABLISHED]. Status: [ESTABLISHED].

**HumanEval / MBPP** — Benchmark; Division 06. Python code-generation benchmarks with unit-test verification (Chen et al., 2021; Austin et al., 2021) [ESTABLISHED]. Status: [ESTABLISHED].

**GSM8K / MATH** — Dataset+Benchmark; Division 06. Grade-school math word problems (Cobbe et al., 2021) and competition mathematics (Hendrycks et al., 2021b) with verifiable answers [ESTABLISHED]. Status: [ESTABLISHED].

**HellaSwag / PIQA / ARC / Winogrande** — Benchmark family; Division 06/07. Commonsense reasoning benchmarks designed to resist simple heuristics (Zellers et al., 2019; Bisk et al., 2020; Clark et al., 2018; Sakaguchi et al., 2020) [ESTABLISHED]. Status: [ESTABLISHED].

**TruthfulQA** — Benchmark; Division 06/22. Measures propensity to reproduce human misconceptions (Lin et al., 2022) [ESTABLISHED]. Status: [ESTABLISHED].

**SWE-bench** — Benchmark; Division 06/23. Software-engineering benchmark: resolve real GitHub issues verified by tests (Jimenez et al., 2024) [ESTABLISHED]. Status: [ESTABLISHED].

**Chatbot Arena / MT-Bench** — Benchmark; Division 06/19. Crowdsourced pairwise human-preference leaderboards for chat models (Chiang et al., 2024); measures preference, not correctness [CONTESTED as capability measure]. Status: [EMERGING]/[CONTESTED].

**Alpaca / Dolly / ShareGPT-style instruction datasets** — Dataset family; Division 06. Instruction-tuning corpora distilled from teacher models or crowdsourced [ESTABLISHED]; quality varies and distillation provenance is debated [CONTESTED]. Status: [EMERGING].

**GPQA / MMLU-Pro / Humanity's Last Exam** — Benchmark family; Division 06/21. Expert-level and frontier knowledge benchmarks designed to resist saturation (Rein et al., 2023; Wang et al., 2024; Phan et al., 2025) [EMERGING]. Status: [EMERGING].

## 5. Retrieval, QA and IR Datasets

**MS MARCO** — Dataset; Division 16. ~1M real Bing queries with human-judged passages for passage ranking and QA (Bajaj et al., 2016) [ESTABLISHED]. Status: [ESTABLISHED].

**Natural Questions (NQ)** — Dataset; Division 16. Real Google search queries with Wikipedia answer annotations (Kwiatkowski et al., 2019) [ESTABLISHED]. Status: [ESTABLISHED].

**BEIR (Benchmarking IR)** — Benchmark; Division 16. Heterogeneous zero-shot retrieval benchmark across 18 datasets/domains (Thakur et al., 2021) [ESTABLISHED]. Status: [ESTABLISHED].

**HotpotQA / 2WikiMultiHopQA / MuSiQue** — Dataset family; Division 16/06. Multi-hop QA requiring reasoning across documents (Yang et al., 2018; Ho et al., 2020; Trivedi et al., 2022) [ESTABLISHED]. Status: [ESTABLISHED].

**TREC collections / Robust04 / ClueWeb** — Dataset family; Division 16. TREC ad-hoc and web tracks providing graded relevance judgments since 1992 [ESTABLISHED]. Status: [ESTABLISHED].

## 6. Speech and Audio Datasets

**LibriSpeech** — Dataset; Division 07. ~1,000 hours of read English audiobooks with aligned transcripts (Panayotov et al., 2015) [ESTABLISHED]. Status: [ESTABLISHED].

**Common Voice** — Dataset; Division 07. Crowdsourced multilingual speech corpus (Ardila et al., 2020) [ESTABLISHED]. Status: [ESTABLISHED].

**Librispeech-based / Switchboard / Fisher** — Dataset family; Division 07. Conversational speech corpora [ESTABLISHED]/[HISTORICAL]. Status: mixed.

**AudioSet / FSD50K / ESC-50** — Dataset family; Division 07/08. Sound-event classification benchmarks [ESTABLISHED]. Status: [ESTABLISHED].

## 7. Tabular, Graph and Scientific Datasets

**UCI Machine Learning Repository** — Dataset repository; Division 04/13. Hundreds of small classic tabular datasets since 1987 [ESTABLISHED]. Status: [ESTABLISHED].

**OpenML / Kaggle Datasets** — Dataset repositories; Division 04/13. Platforms hosting tens of thousands of datasets with metadata [ESTABLISHED]. Status: [ESTABLISHED].

**OGB (Open Graph Benchmark)** — Benchmark; Division 13. Node/edge/link prediction tasks on large real graphs (Hu et al., 2020) [ESTABLISHED]. Status: [ESTABLISHED].

**Cora / Citeseer / PubMed** — Dataset family; Division 09/13. Citation-network benchmarks for node classification [ESTABLISHED]. Status: [ESTABLISHED].

**AlphaFold Database / UniProt / PDB** — Dataset family; Division 23. Protein structure and sequence databases; AFDB provides ~200M predicted structures [ESTABLISHED]. Status: [ESTABLISHED].

**ImageNet-21K / JFT-300M** — Dataset family; Division 08. Larger internal/web image corpora used for pretraining (Sun et al., 2017; Sun et al., 2023) [ESTABLISHED]. Status: [ESTABLISHED].

## 8. Web-Scale, Multilingual and Scientific Corpora

**OpenWebText / RedPajama / SlimPajama** — Dataset family; Division 07. Open reproductions and extensions of WebText-style corpora enabling open LLM pretraining (Gokaslan & Cohen, 2019; Together AI; AI2) [ESTABLISHED]. Status: [ESTABLISHED].

**Dolma / FineWeb / DCLM / RefinedWeb** — Dataset family; Division 07. Recent large-scale open pretraining corpora with documented filtering pipelines (Soldaini et al., 2024; Penedo et al., 2024; Li et al., 2024; Together AI) [EMERGING]. Status: [EMERGING].

**mC4 / OSCAR / MADLAD-400** — Dataset family; Division 07. Multilingual Common Crawl derivatives covering hundreds of languages [ESTABLISHED]. Status: [ESTABLISHED].

**Project Gutenberg / Books3 / BookCorpus** — Dataset family; Division 07. Literary corpora used in early LLM training [ESTABLISHED]/[HISTORICAL]. Status: mixed.

**arXiv / PubMed / Semantic Scholar corpora** — Dataset family; Division 23/06. Scientific literature corpora enabling domain-adaptive pretraining and scientific QA [ESTABLISHED]. Status: [ESTABLISHED].

**Crossref / OpenAlex / CORE metadata dumps** — Dataset family; Division 15/18. Scholarly metadata enabling bibliometric and research-graph analysis [ESTABLISHED]. Status: [ESTABLISHED].

**MIMIC-III / MIMIC-IV / eICU / PhysioNet** — Dataset family; Division 23. De-identified ICU and clinical datasets requiring credentialed access [ESTABLISHED]. Status: [ESTABLISHED].

**UK Biobank / All of Us / TCGA / GTEx** — Dataset family; Division 23. Population-scale biomedical and genomic resources with access controls [ESTABLISHED]. Status: [ESTABLISHED].

**Adult / Census Income / California Housing / Credit Default** — Dataset family; Division 04. Classic tabular benchmarks for classification/regression; the Adult dataset's demographic attributes make it a fairness-evaluation staple [ESTABLISHED]. Status: [ESTABLISHED].

**XTREME / XTREME-R / XNLI / TyDi QA / MLQA / XQuAD** — Benchmark family; Division 07. Cross-lingual transfer benchmarks covering classification, QA, NER and retrieval across dozens of languages [ESTABLISHED]. Status: [ESTABLISHED].

**WikiANN / UD treebanks / FLORES-200** — Dataset family; Division 07. Multilingual NER annotations, universal-dependency parses and parallel sentences [ESTABLISHED]. Status: [ESTABLISHED].

**ANLI / HANS / ContractNLI / ContractNLI-style legal benchmarks** — Benchmark family; Division 07/22. Adversarial NLI and contract-understanding benchmarks probing robustness and legal reasoning [ESTABLISHED]. Status: [ESTABLISHED].

## 9. Additional Vision, Language and Multimodal Resources

**Fashion-MNIST / KMNIST / EMNIST** — Dataset family; Division 08. MNIST-derived benchmarks extending digit recognition to clothing, Japanese characters and letters/digits [ESTABLISHED]. Status: [ESTABLISHED].

**VQA v2 / GQA / OK-VQA** — Dataset family; Division 08/06. Visual question answering benchmarks requiring joint image-language reasoning; GQA adds compositional scene graphs (Hudson & Manning, 2019) [ESTABLISHED]. Status: [ESTABLISHED].

**DocVQA / ChartQA / OCR-VQA** — Benchmark family; Division 16/06. Document and chart understanding benchmarks requiring reading visual text and reasoning over structured layouts [ESTABLISHED]. Status: [ESTABLISHED].

**WMT14–WMT23 / IWSLT / FLORES-200** — Dataset+Benchmark family; Division 07. Machine-translation test sets across language pairs; FLORES-200 (Goyal et al., 2022) provides parallel data for 200 languages enabling low-resource evaluation [ESTABLISHED]. Status: [ESTABLISHED].

**CNN/DailyMail / XSum / SAMSum** — Dataset family; Division 07. Abstractive summarization corpora (news and dialogue) [ESTABLISHED]. Status: [ESTABLISHED].

**GLUE diagnostic / Adversarial GLUE / Dynabench** — Benchmark family; Division 07. Adversarially collected and dynamically updated evaluation sets probing robustness beyond static benchmarks (Kiela et al., 2021) [EMERGING]. Status: [EMERGING].

**ReClor / LogiQA / ProofWriter** — Benchmark family; Division 06. Logical reasoning benchmarks testing multi-step deduction [ESTABLISHED]. Status: [ESTABLISHED].

**GAIA / AgentBench / WebArena / OSWorld** — Benchmark family; Division 10/06. Agentic benchmarks evaluating tool use, web navigation and computer operation in realistic environments [EMERGING]. Status: [EMERGING].

**SciQ / PubMedQA / BioASQ / MedQA** — Dataset family; Division 23. Scientific and biomedical QA benchmarks [ESTABLISHED]. Status: [ESTABLISHED].

## 10. Emerging and Specialized Evaluation Resources

**LiveBench / LiveCodeBench** — Benchmark family; Division 06/21. Continuously updated benchmarks designed to resist contamination by refreshing questions over time (White et al., 2024; Jain et al., 2024) [EMERGING]. Status: [EMERGING].

**MLE-bench / RE-Bench** — Benchmark family; Division 06/23. ML-engineering and AI-research benchmarks evaluating agents on realistic data-science and research tasks (Chan et al., 2024; Wijk et al., 2024) [EMERGING]. Status: [EMERGING].

**MMMU / MMMU-Pro** — Benchmark family; Division 06/08. Massive Multidiscipline Multimodal Understanding benchmark with college-level questions across 30 subjects (Yue et al., 2024) [ESTABLISHED]. Status: [ESTABLISHED].

**MathVista / MathVerse** — Benchmark family; Division 06/08. Visual mathematical reasoning benchmarks combining diagrams and text (Lu et al., 2024; Zhang et al., 2024) [ESTABLISHED]. Status: [ESTABLISHED].

**Video-MME / MVBench / Perception Test** — Benchmark family; Division 08. Long-video understanding benchmarks testing temporal reasoning beyond short clips [EMERGING]. Status: [EMERGING].

**BigCodeBench / DS-1000 / RepoBench** — Benchmark family; Division 06/23. Code-generation benchmarks with realistic libraries and repository-level context [ESTABLISHED]. Status: [ESTABLISHED].

**HealthBench / MedQA-USMLE / PubMedQA** — Benchmark family; Division 23. Medical QA and clinical reasoning benchmarks; HealthBench (OpenAI, 2025) evaluates health conversations against physician rubrics [EMERGING]. Status: [EMERGING].

**WildBench / Arena-Hard** — Benchmark family; Division 06/19. Real-user interaction benchmarks and harder arena-style evaluations [EMERGING]. Status: [EMERGING].

## 11. Dataset Documentation and Curation Practices

Responsible dataset creation involves documented practices this catalog assumes: datasheets for datasets (Gebru et al., 2021) recording motivation, composition, collection process, uses and maintenance; data statements documenting demographic composition (Bender & Friedman, 2018); consent and licensing metadata; version control and deprecation policies; and contamination audits where models train on web-scale data [ESTABLISHED as practice]. Benchmarks increasingly adopt leaderboards with contamination checks (e.g., dynamic evaluation, held-out splits) though enforcement is uneven [EMERGING].

## 12. Catalog Maintenance and Licensing Notes

Dataset catalogs carry legal and ethical dimensions absent from algorithm catalogs. **Licensing heterogeneity**: datasets range from permissive (CC0, MIT) to research-only (ImageNet's original terms) to restricted-access (MIMIC credentialed access) — catalog entries note access class but readers must verify current terms before use [ESTABLISHED]. **Deprecation and drift**: URLs break, hosting platforms change terms, and datasets are silently updated or removed; persistent identifiers (DOIs via Zenodo, Hugging Face revisions) and archived snapshots mitigate but do not eliminate rot [ESTABLISHED]. **Ethical provenance**: web-scraped corpora (LAION, Common Crawl derivatives) contain documented privacy, consent and content-safety concerns; the catalog marks such entries [CONTESTED] rather than endorsing them [ESTABLISHED as cataloging practice]. **Contamination audits**: for any dataset used in LLM evaluation, readers should check for documented overlap with pretraining corpora — tools like the GPT-3 contamination analyses and benchmark maintainers' own disclosures provide partial coverage [EMERGING].

## 13. Cross-Cutting Issues: Contamination, Saturation and Goodhart Effects

Three documented pathologies recur across the catalog. **Benchmark contamination**: pretraining corpora (Common Crawl etc.) contain benchmark test items, inflating scores; studies show substantial overlap between LLM training data and major benchmarks [ESTABLISHED]. **Saturation**: classical benchmarks (MNIST, GLUE, ImageNet classification) are near-ceiling for modern models, losing discriminative power [ESTABLISHED]. **Goodhart effects**: optimizing for leaderboard metrics produces models that exploit annotation artifacts rather than capabilities — documented in NLI (Gururangan et al., 2018) and QA [CONTESTED extent]. Mitigations include dynamic/private benchmarks (LiveBench, held-out evals), contamination audits, and human-preference evaluation — all discussed in Chapters 101–103.

## 14. Limitations and Open Problems

Catalog entries are snapshots; benchmark ecosystems evolve rapidly and version pinning is essential [ESTABLISHED]. Dataset documentation is uneven — many web-scale corpora lack full provenance documentation, raising reproducibility and ethics concerns [CONTESTED]. Low-resource languages and domains remain underrepresented relative to English web text [ESTABLISHED]. Open problems include contamination-resistant benchmarking, meaningful capability measurement beyond multiple-choice formats, and benchmarks aligned with real deployment tasks rather than proxies [EMERGING].

## Conclusion / Synthesis

Datasets and benchmarks are the empirical substrate of AIIS: they define what systems learn and how progress is measured. This catalog indexes the canonical resources; Chapters 101–103 treat evaluation methodology, while division chapters embed dataset context within each domain.

## Cross-References

- Chapter 101 (AI Evaluation Foundations; AIIS-21-101) — benchmark methodology and pitfalls
- Chapter 103 (Foundation Model and Agent Evaluation; AIIS-21-103) — LLM/agent benchmark landscape
- Chapter 139 companion chapters 136–138 (Algorithms, Models, Architectures; AIIS-26-136/137/138)
- Chapter 107 (Fairness and Algorithmic Discrimination; AIIS-22-107) — dataset bias issues

## References / Further Reading

- Deng, J. et al. (2009). "ImageNet: A Large-Scale Hierarchical Image Database." CVPR 2009.
- Lin, T.-Y. et al. (2014). "Microsoft COCO." ECCV 2014.
- Wang, A. et al. (2019). "GLUE: A Multi-Task Benchmark." ICLR 2019.
- Hendrycks, D. et al. (2021). "Measuring Massive Multitask Language Understanding (MMLU)." ICLR 2021.
- Chen, M. et al. (2021). "Evaluating Large Language Models Trained on Code (HumanEval)." arXiv:2107.03374.
- Cobbe, K. et al. (2021). "Training Verifiers to Solve Math Word Problems (GSM8K)." arXiv:2110.14168.
- Rajpurkar, P. et al. (2016). "SQuAD: 100,000+ Questions for Machine Comprehension." EMNLP 2016.
- Thakur, N. et al. (2021). "BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval." NeurIPS 2021.
- Jimenez, C. E. et al. (2024). "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?" ICLR 2024.
- Gao, L. et al. (2020). "The Pile: An 800GB Dataset of Diverse Text for Language Modeling." arXiv:2101.00027.
- Srivastava, A. et al. (2023). "Beyond the Imitation Game Benchmark (BIG-bench)." TMLR.
- Schuhmann, C. et al. (2022). "LAION-5B: An Open Large-Scale Dataset for Training Next Generation Image-Text Models." NeurIPS 2022.
- Chiang, W.-L. et al. (2024). "Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference." ICML 2024.
