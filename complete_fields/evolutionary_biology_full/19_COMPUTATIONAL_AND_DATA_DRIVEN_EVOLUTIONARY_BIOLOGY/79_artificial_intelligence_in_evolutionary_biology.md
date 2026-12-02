---
domain_id: EV-XVIII-079
title: Artificial Intelligence in Evolutionary Biology
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-compphil
keywords: [machine learning, deep learning, sequence analysis, protein structure, phylogenetics, ancestral reconstruction, generative models, evolutionary forecasting, AI limitations]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/19_COMPUTATIONAL_AND_DATA_DRIVEN_EVOLUTIONARY_BIOLOGY/79_artificial_intelligence_in_evolutionary_biology.md
document_type: document
last_reviewed: 2026-11-25
---

# Artificial Intelligence in Evolutionary Biology


## Abstract

Artificial intelligence and machine learning are transforming evolutionary biology from a discipline that infers evolutionary processes through explicit statistical models into one that learns patterns directly from data. This chapter surveys the principal applications: machine-learning methods for phylogenetic inference, population-genetic demography, and selection detection; deep-learning architectures for sequence analysis, including protein language models that learn evolutionary and structural constraints from raw sequences; AI-assisted prediction of protein structure and evolutionary conservation; machine-learning approaches to ancestral sequence reconstruction and protein engineering; predictive models of protein evolution and viral escape; AI applications in paleontology, including automated morphological classification and fossil identification; evolutionary forecasting—the prediction of future evolutionary trajectories; generative models for biological sequences, including diffusion models and large language models adapted to genomes; and the limitations, biases, interpretability challenges, and validation requirements that accompany AI methods in evolutionary science. Claims about AI's transformative potential are tagged [EMERGING]; established applications are tagged [ESTABLISHED]; contested claims are tagged [CONTESTED].

## Keywords

Machine learning; deep learning; protein language models; phylogenetics; ancestral sequence reconstruction; generative models; evolutionary forecasting; interpretability.

## 1. Machine Learning for Evolutionary Inference

### 1.1 The Shift from Model-Based to Data-Driven Inference

Classical evolutionary inference assumes a parametric model: a demographic model with specified population-size changes, a selection model with a specified dN/dS distribution, a phylogenetic model with a specified substitution process. Machine learning relaxes this assumption by learning the mapping from data to parameters directly, without specifying the model form. This is particularly valuable for complex models where likelihoods are intractable or where the model space is too large to explore exhaustively.

### 1.2 Approximate Bayesian Computation and Neural Posterior Estimation

Simulation-based inference is the dominant ML paradigm in evolutionary biology. Approximate Bayesian computation (ABC) generates synthetic data under candidate parameters, compares summary statistics to observed data, and accepts parameters that produce sufficiently similar summaries. ABC is flexible but suffers from the curse of dimensionality: as summary statistics increase, the acceptance rate plummets. Neural posterior estimation (NPE; Papamakarios and Murray 2016) and neural likelihood estimation replace ABC's rejection step with a learned density estimator or classifier, dramatically improving efficiency. These methods have been applied to demographic inference (e.g., the deep-learning approach of Sheehan et al. 2023, which infers population history directly from the site-frequency spectrum without summary statistics), selection detection, and divergence-time estimation.

### 1.3 Classifiers for Phylogenetic and Population-Genetic Questions

ML classifiers excel at pattern recognition tasks that resist analytical formulation. In phylogenetics, neural networks have been trained to classify tree topologies from sequence data (e.g., TreeRePair, Zhang et al. 2022), to estimate branch lengths, and to detect phylogenetic signal. In population genetics, classifiers distinguish demographic scenarios (bottleneck vs. expansion vs. structure) from summary statistics more accurately than likelihood-based methods in some regimes, though their advantage is contested when the true model is simple. In selection detection, random forests and gradient-boosted trees applied to population-genetic statistics can detect sweeps and background selection with high sensitivity, though they require careful calibration to avoid false positives from demography.

## 2. Deep Learning for Sequence Analysis

### 2.1 Protein Language Models

The most consequential AI development in evolutionary biology is the protein language model: a transformer or recurrent neural network trained to predict masked amino acids in protein sequences, learning statistical regularities that reflect evolutionary constraint, structural propensity, and functional requirement. ESM-1b/2 (Rives et al. 2021; Lin et al. 2023), ProtTrans (Elnaggar et al. 2021), and similar models produce per-residue embeddings that capture evolutionary and structural information without explicit alignment or structure. These embeddings have been used for remote homology detection, function prediction, variant effect prediction, and protein design [EMERGING].

The key insight is that language models trained on evolutionary data implicitly learn evolutionary relationships: residues that covary across homologs reflect structural or functional constraints; the model's attention patterns can identify functionally important positions; and the learned representation space organizes proteins by function and evolution more accurately than handcrafted features. Whether this constitutes "understanding" evolution or merely statistical compression remains philosophically contested [CONTESTED].

### 2.2 DNA Language Models and Genomic Foundation Models

DNA language models extend the approach to nucleotide sequences. Models like DNABERT (Ji et al. 2021), Nucleotide Transformer (Dalla-Torre et al. 2023), and HyenaDNA (Nguyen et al. 2024) are trained on reference genomes and can predict regulatory elements, splice sites, and variant effects. These models face a fundamental challenge: the genome's information content is dominated by non-coding sequence with unclear function, and the training data—reference genomes—are biased toward well-studied organisms. The field is actively developing approaches to incorporate evolutionary information explicitly, such as training on multiple sequence alignments rather than single genomes [EMERGING].

### 2.3 Variant Effect Prediction

Predicting the functional consequence of genetic variants is a central problem in medical and evolutionary genetics. Traditional methods rely on conservation scores (e.g., GERP, phastCons) and physicochemical properties; deep-learning methods like AlphaMissense (Cheng et al. 2023), EVE (Frazer et al. 2021), and REVEL integrate language-model representations with population-frequency data to predict pathogenicity. These models achieve high accuracy on benchmark datasets but face criticism for training on biased data (mostly European-ancestry variants) and for providing scores without mechanistic explanation. In evolutionary biology, variant effect prediction is used to infer which mutations are likely deleterious, informing estimates of effective population size and the strength of purifying selection.

## 3. Protein Structure and Evolutionary Conservation

### 3.1 Structure Prediction and Its Evolutionary Implications

AlphaFold2 (Jumper et al. 2021) and its successors revolutionized structural biology by predicting protein structures from sequence with near-experimental accuracy. For evolutionary biology, this has three implications. First, structure prediction enables comparative structural genomics: one can now predict structures for thousands of proteins across species and compare them, identifying structurally conserved regions that reflect functional constraint. Second, structure provides a mechanistic bridge between sequence evolution and phenotype: mutations that destabilize structure are likely deleterious; mutations at functional sites are likely constrained; structural proximity predicts epistasis. Third, structure prediction enables "evolutionary" analyses that were previously impossible, such as predicting how ancestral proteins would fold [EMERGING].

AlphaFold's confidence metrics (pLDDT, PAE) are themselves informative: low-confidence regions often correspond to intrinsically disordered regions that evolve rapidly; high-confidence regions are structurally constrained. However, AlphaFold predicts a single structure (or a small ensemble), whereas real proteins are dynamic; the relationship between predicted structure and evolutionary constraint is imperfect [CONTESTED].

### 3.2 Evolutionary Conservation Prediction

Predicting which sites in a protein are under evolutionary constraint is a long-standing problem. Traditional methods use phylogenetic conservation (rate of substitution across species); ML methods augment this with structural features (solvent accessibility, secondary structure, contact density), functional annotations, and language-model embeddings. Methods like EVmutation (Hopf et al. 2017) use the statistical patterns learned by protein language models to predict the effects of mutations; DeepSequence (Riesselman et al. 2018) uses variational autoencoders trained on natural sequences to score variant effects without explicit alignment. These methods achieve high accuracy but share the limitation of all ML: they predict correlation, not mechanism, and their performance degrades for proteins unlike those in the training data.

### 3.3 Predicting Functional Sites and Domains

Identifying functionally important regions—active sites, binding interfaces, post-translational modification sites—is essential for understanding molecular evolution. ML methods trained on structural and sequence features can predict these sites with high accuracy, enabling large-scale analyses of how functional sites evolve. For example, predicting which residues are under positive selection in a protein family requires identifying which positions are functionally important; ML predictions of functional importance provide a prior that improves selection-detection power. The integration of structure prediction, language models, and evolutionary analysis is an active frontier [EMERGING].

## 4. AI-Assisted Phylogenetics

### 4.1 Neural Networks for Tree Inference

Phylogenetic tree inference is a search problem over a super-exponential space; ML offers two complementary approaches. The first is amortized inference: train a neural network on simulated data (trees + sequences) to predict the tree directly from sequences, bypassing explicit likelihood evaluation. Methods like TreeRePair (Zhang et al. 2022) and phyloformer use transformer architectures to predict quartet topologies, which are then assembled into trees. These methods are fast—orders of magnitude faster than maximum likelihood on large datasets—but their accuracy on real data, where the true model is unknown, remains to be established [EMERGING].

The second approach is learned heuristics for tree search: neural networks that guide the choice of which tree rearrangements to try next, reducing the search space. This is analogous to learned heuristics in combinatorial optimization and has shown promise in preliminary studies but is not yet widely adopted.

### 4.2 Quartet-Based and Supertree Methods

Quartet methods decompose the phylogenetic problem into local four-taxon questions, which are easier to answer; ML classifiers can predict quartet topologies from sequence features with high accuracy. These predictions can then be assembled into trees via supertree methods (e.g., ASTRAL). The advantage is that quartet inference is embarrassingly parallel and scales to massive datasets; the disadvantage is that quartet methods can be inconsistent under some models and may not capture long-range phylogenetic signal. Hybrid approaches that combine ML quartet prediction with likelihood-based tree search are an active area of development.

### 4.3 Model Selection and Substitution Model Discovery

Substitution model selection is traditionally done by comparing a finite set of predefined models via likelihood ratios or information criteria. ML offers the possibility of learning the substitution process directly from data: neural networks can learn site-specific rate matrices, among-lineage rate variation, and even non-Markovian dependencies that violate standard model assumptions. This is philosophically significant: it relaxes the assumption that evolution follows a simple Markov process, allowing the data to reveal more complex patterns. However, learned models are opaque—interpreting what the network has learned about evolution is difficult—and their generalization to new datasets is uncertain [EMERGING].

## 5. Ancestral Sequence Reconstruction with ML

### 5.1 Traditional ASR and Its Limitations

Ancestral sequence reconstruction (ASR) infers the sequences of ancestral proteins or genes from extant homologs and a phylogenetic tree. Traditional ASR uses maximum likelihood or Bayesian methods under a substitution model, reconstructing each site independently. This approach has two limitations: it assumes sites evolve independently (ignoring epistasis), and it provides point estimates or marginal distributions rather than joint distributions over sequences (ignoring the fact that only certain combinations of residues are viable).

### 5.2 ML-Based ASR

ML approaches to ASR address both limitations. Variational autoencoders (VAEs) and other generative models can learn the joint distribution of residues in a protein family, enabling reconstruction of ancestral sequences that respect epistatic constraints. Methods like EVE-based ASR and phylogeny-aware language models generate ancestral sequences by sampling from the learned distribution conditioned on phylogenetic position [EMERGING]. These methods can produce more "realistic" ancestral sequences—sequences that are more likely to fold and function—than traditional ASR, which may reconstruct individual sites that are individually likely but jointly implausible.

The experimental validation of ASR is a particular strength of this field: reconstructed ancestral proteins can be synthesized and tested for function, providing direct evidence about evolutionary history. Studies have shown that ASR can resurrect ancestral enzymes with activities not present in any extant descendant, revealing evolutionary trajectories inaccessible to forward prediction. ML-based ASR extends this by producing sequences that are more likely to be functional, increasing the success rate of experimental resurrection [EMERGING].

### 5.3 Protein Engineering and Directed Evolution

ML is transforming protein engineering—the design of proteins with desired properties. Traditional directed evolution uses random mutagenesis and screening; ML-guided approaches use learned fitness landscapes to predict which mutations will improve function, enabling more efficient search. Methods like ProteinGym benchmarks, ESM-based fitness prediction, and diffusion models for protein design (e.g., RFdiffusion, Watson et al. 2023) can generate novel proteins with specified properties. In evolutionary biology, these methods enable "evolutionary experiments" that would be impossible in the lab: testing hypotheses about evolutionary trajectories, exploring the space of possible proteins, and understanding the constraints that shape evolution [EMERGING].

## 6. Predictive Models of Protein Evolution

### 6.1 Forecasting Evolutionary Trajectories

Predicting how proteins will evolve is a central goal with applications in vaccine design, antibiotic resistance surveillance, and understanding evolutionary constraints. ML models trained on historical sequence data can forecast future mutations: which sites are likely to mutate next, which mutations are likely to be beneficial, and how the fitness landscape will change. For viruses, this is operationally critical: predicting which influenza or SARS-CoV-2 variants will emerge informs vaccine strain selection. Models like EVE, which learns the fitness landscape of a protein family, can predict the effects of unseen mutations; more sophisticated models integrate population-genetic dynamics to forecast allele frequencies over time [EMERGING].

The challenge is that evolutionary prediction is fundamentally limited by contingency: the same starting point can lead to many different futures depending on stochastic events, environmental changes, and historical accidents. ML models trained on historical data may learn patterns that are specific to the training period and fail to generalize to novel selective regimes. This is not a failure of the method but a reflection of evolution's inherent unpredictability [CONTESTED].

### 6.2 Viral Evolution and Immune Escape

Viral evolution is a particularly active area for ML prediction because of its public-health importance. Models predict which viral mutations will confer immune escape, which variants will be more transmissible, and which epitopes are likely targets of future immune responses. These predictions inform vaccine design and surveillance. However, viral evolution is driven by complex interactions between viral genetics, host immunity, and epidemiological dynamics—factors that are difficult to model jointly. ML models that integrate sequence data with epidemiological data are an active frontier [EMERGING].

### 6.3 Long-Term Evolutionary Forecasting

Beyond viruses, predicting long-term evolutionary trajectories—millions of years into the future or reconstructing billions of years into the past—is far more speculative. ML models can extrapolate trends (e.g., increasing genome size, increasing complexity) but cannot predict contingent events (mass extinctions, key innovations). The philosophical question of whether evolution is predictable at all remains open: if evolution is driven by contingent historical accidents, then long-term prediction is impossible in principle, not merely in practice [CONTESTED].

## 7. AI in Paleontology

### 7.1 Automated Fossil Identification

Paleontology is undergoing an AI transformation parallel to biology's. Deep-learning models trained on fossil images can classify specimens to species or higher taxa, identify fragmentary material, and flag specimens that don't match any known taxon. Convolutional neural networks applied to images of foraminifera, ostracods, and vertebrate fossils achieve high accuracy on well-represented groups but struggle with rare taxa and fragmentary specimens. The advantage is speed: a model can classify thousands of specimens per hour, enabling analyses of museum collections that would take decades manually. The disadvantage is that models inherit the biases of their training data—well-studied groups are overrepresented, and rare or novel morphologies are systematically misclassified.

### 7.2 Morphological Classification and Phylogenetics

Automated morphological classification extends beyond species identification to phylogenetic inference: ML models can extract phylogenetically informative characters from images or 3D scans, cluster specimens by morphology, and even infer phylogenetic trees directly. Methods like deep learning for landmark detection, geometric morphometrics combined with neural networks, and end-to-end phylogenetic inference from images are active research areas [EMERGING]. The promise is that morphological data—long considered inferior to molecular data for phylogenetics—can be quantitatively analyzed at scale, potentially resolving relationships that molecular data cannot (e.g., for extinct lineages with no molecular data).

### 7.3 Fossil Reconstruction and Virtual Paleontology

AI is also applied to reconstructing fossil organisms from fragmentary remains: predicting soft-tissue anatomy from skeletal remains, reconstructing colors and patterns, and generating 3D models of extinct organisms. These applications are more speculative—based on statistical correlations rather than direct evidence—and their results should be interpreted cautiously. The most rigorous applications are those that use ML to automate measurements (e.g., landmark placement, linear measurements) rather than to infer unobservable properties.

## 8. Generative Models for Biological Sequences

### 8.1 Language Models as Generative Models

Protein and DNA language models are inherently generative: trained to predict masked tokens, they can generate novel sequences by autoregressive sampling. This capability has been harnessed for protein design—generating sequences that fold into desired structures, have desired functions, or explore the space of possible proteins. Diffusion models, which generate data by iteratively denoising random noise, have been adapted to protein structure generation (e.g., RFdiffusion) and sequence generation, offering an alternative to autoregressive models with potentially better global coherence [EMERGING].

### 8.2 Generating Evolutionary Scenarios

Generative models can also generate evolutionary scenarios: synthetic genomes under specified demographic and selective models, hypothetical ancestral sequences, or "what-if" evolutionary trajectories. This is useful for simulation-based inference (generating training data) and for exploring the space of possible evolutionary outcomes. However, generative models learn the distribution of their training data; they cannot generate evolutionary scenarios that are fundamentally different from those in the training set. For truly novel evolutionary questions—e.g., "what would happen if a new selective pressure arose?"—generative models are limited by their training distribution.

### 8.3 Synthetic Data and Privacy

Generative models can generate synthetic genomic data that preserves population-level statistics while protecting individual privacy. This is valuable for sharing sensitive genomic data (e.g., from endangered species, indigenous populations, or clinical cohorts) while enabling research. However, synthetic data may not preserve the full complexity of real data—rare variants, structural variation, and complex linkage patterns may be poorly represented—and analyses on synthetic data may not generalize to real data [EMERGING].

## 9. Limitations, Bias, Interpretability, and Validation

### 9.1 Limitations of AI in Evolutionary Biology

AI methods in evolutionary biology face fundamental limitations. First, they learn from data: if the training data are biased (e.g., toward well-studied organisms, European-ancestry humans, or laboratory model systems), the models will inherit those biases. Second, they predict correlation, not causation: a model that predicts protein function from sequence does not explain why that sequence has that function. Third, they are opaque: neural networks are notoriously difficult to interpret, making it hard to know what evolutionary principles they have learned. Fourth, they may fail catastrophically on out-of-distribution data: proteins unlike those in the training set, evolutionary scenarios unlike those in history, or organisms from underrepresented groups. Fifth, they require large amounts of data: many evolutionary questions involve small datasets (rare species, ancient lineages, unique events) where ML methods have little to learn from.

### 9.2 Bias and Fairness

Bias in evolutionary AI is not merely a technical issue but a scientific one. Genomic databases are biased toward certain taxa (model organisms, crops, pathogens) and certain populations (European ancestry). Models trained on these data will perform poorly on underrepresented groups, potentially reinforcing existing biases in evolutionary understanding. For example, a variant-effect predictor trained mostly on European variants may systematically misclassify variants in African or Asian populations. Addressing this requires not just more diverse training data but also explicit methods for bias detection and correction—an active area of research [EMERGING].

### 9.3 Interpretability and Explainable AI

The interpretability problem is acute in evolutionary biology because the goal is not just prediction but understanding: we want to know not just which mutations are deleterious but why; not just which tree is correct but what evolutionary processes produced it. Explainable AI methods—attention visualization, SHAP values, concept activation vectors, mechanistic interpretability—attempt to extract human-understandable explanations from neural networks. In evolutionary biology, these have been used to identify which sequence features drive predictions, which residues are most important for function, and which evolutionary patterns the model has learned. However, interpretability methods themselves are imperfect: they may identify correlates rather than causes, and their outputs may be as opaque as the models they explain [CONTESTED].

### 9.4 Validation of AI-Based Findings

Validation is the crux: how do we know that an AI-based evolutionary inference is correct? The gold standard is experimental validation—synthesizing predicted ancestral proteins and testing their function, or experimentally evolving proteins and comparing to predictions. For phylogenetics, validation against known relationships (e.g., well-established clades) and simulation studies (where the true tree is known) is standard. For population genetics, validation against independent data types (e.g., archaeological records, historical documents) provides external checks. For ML methods specifically, validation requires careful attention to training/test splits that respect the hierarchical structure of biological data (e.g., splitting by species, not by sequence, to avoid data leakage). The field is developing standards for reporting AI-based results: model cards, data statements, and reproducibility checklists analogous to those in clinical AI [EMERGING].

## 10. Ethics, Governance, and the Future of AI in Evolutionary Biology

### 10.1 Ethical Considerations

AI in evolutionary biology raises ethical questions distinct from those in clinical or industrial AI. Genomic data can reveal information about individuals and populations: predictions of disease risk, ancestry, or evolutionary relationships can have social consequences. The use of AI to analyze genomic data from indigenous populations, endangered species, or clinical cohorts requires careful attention to consent, privacy, and potential misuse. Moreover, AI systems trained on biased data can perpetuate biases in evolutionary understanding: if training data overrepresent certain populations or organisms, the resulting models will systematically underperform on underrepresented groups, potentially reinforcing existing inequities in science.

### 10.2 Governance and Standards

The governance of AI in evolutionary biology is still developing. Professional societies (e.g., the Society for Molecular Biology and Evolution, the Society for the Study of Evolution) are developing guidelines for AI use; journals are developing policies for reporting AI-based results; and funding agencies are requiring data-management plans that include AI components. The key challenges are transparency (how were models trained? what data were used?), reproducibility (can results be reproduced?), and accountability (who is responsible when AI-based conclusions are wrong?). The field is borrowing from clinical AI governance: model cards, data statements, and algorithmic impact assessments are being adapted for evolutionary applications.

### 10.3 Open Science and Community Standards

The development of AI in evolutionary biology has been accelerated by open science practices: open-source software (PyTorch, TensorFlow, JAX), open datasets (UniProt, PDB, GenBank), and open models (ESM, ProtTrans, Nucleotide Transformer). These resources have democratized access to AI methods, enabling researchers without deep learning expertise to apply them to evolutionary questions. However, open science also creates challenges: the quality of open models varies enormously, documentation is often inadequate, and the computational resources required to train or fine-tune models are substantial. Community standards for model evaluation, benchmarking, and reporting are still developing, and the field would benefit from standardized benchmarks for evolutionary AI tasks (e.g., a "ProteinGym" for variant effect prediction, a "TreeGym" for phylogenetic inference).

### 10.4 The Future of AI in Evolutionary Biology

The future of AI in evolutionary biology is likely to be one of integration rather than replacement: AI will augment traditional methods, not replace them. The most promising applications are those that combine AI's pattern-recognition strength with evolutionary biology's mechanistic understanding: using AI to generate hypotheses that are then tested with statistical models and experiments, using AI to explore vast sequence spaces that would be impossible to search manually, and using AI to identify patterns that human analysts would miss. The challenge is to ensure that AI augments rather than replaces biological understanding: that we use these powerful tools to ask better questions, not just to get answers faster.

## 11. Synthesis and Outlook

AI is not replacing evolutionary biology but transforming it: from a discipline that infers evolutionary processes through explicit models to one that learns patterns directly from data, from a field that predicts based on statistical regularities to one that generates novel hypotheses and designs experiments. The most successful applications—protein language models, structure prediction, variant effect prediction—leverage AI's pattern-recognition strength while grounding it in biological knowledge. The most speculative applications—long-term evolutionary forecasting, generative models of evolutionary scenarios—highlight the fundamental limits of prediction in a contingent, historical science. The field's future lies in integrating AI with traditional evolutionary methods: using ML to generate hypotheses that are then tested with statistical models and experiments, using AI to explore vast sequence spaces that would be impossible to search manually, and using AI to identify patterns that human analysts would miss. The challenge is to ensure that AI augments rather than replaces biological understanding: that we use these powerful tools to ask better questions, not just to get answers faster.
