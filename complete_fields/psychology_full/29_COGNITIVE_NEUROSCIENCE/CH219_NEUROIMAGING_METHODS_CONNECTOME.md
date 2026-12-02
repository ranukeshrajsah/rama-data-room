---
domain_id: PSY-29-219
title: Neuroimaging Methods and the Connectome
version: 0.1
status: DRAFT
created: 2026-11-29
last_updated: 2026-11-29
author_agent: psych-agent-157
keywords: [neuroimaging, fMRI, connectome, brain-network, diffusion-MRI, EEG, MEG, neuroimaging-analysis]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: psychology
corpus_path: complete_fields/psychology_full/29_COGNITIVE_NEUROSCIENCE/CH219_NEUROIMAGING_METHODS_CONNECTOME.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Neuroimaging Methods and the Connectome

## Abstract

Neuroimaging has revolutionized cognitive neuroscience by allowing researchers to observe brain structure and function in living humans. This chapter examines the major neuroimaging modalities — structural MRI, functional MRI (fMRI), diffusion MRI (dMRI), EEG/MEG, and PET — their strengths and limitations, and the analytical methods used to interpret neuroimaging data. It covers the connectome — the comprehensive map of neural connections — and network neuroscience approaches that study brain function as interconnected networks rather than isolated regions. The chapter addresses methodological challenges including spatial resolution, temporal resolution, statistical inference, and the replication crisis in neuroimaging. Cross-references are made to Chapter 108 on functional brain organization, Chapter 109 on neural correlates, Chapter 110 on neuropsychology, and Chapter 6 on biological psychology.

## Keywords

neuroimaging; fMRI; connectome; brain network; diffusion MRI; EEG; MEG; neuroimaging analysis

## 1. Structural MRI

### L1 — Foundational

Structural magnetic resonance imaging (MRI) uses strong magnetic fields and radio waves to produce detailed images of brain anatomy [ESTABLISHED]. It provides high spatial resolution (~1mm) and can visualize gray matter, white matter, and cerebrospinal fluid [ESTABLISHED].

### L2 — Undergraduate

Structural MRI is used for: detecting structural abnormalities (tumors, lesions, atrophy), measuring brain volume and cortical thickness, and studying individual differences in brain structure [ESTABLISHED]. Voxel-based morphometry (VBM) and cortical thickness analysis are common methods [ESTABLISHED].

### L3 — Advanced

Structural MRI has limitations: it shows anatomy but not function; resolution is limited for subcortical structures; and individual differences in brain structure are small and hard to interpret [CONTESTED]. The "brain-behavior" correlations from structural MRI are often weak [CONTESTED].

### L4 — Specialist

Multi-modal imaging — combining structural MRI with functional imaging — provides a more complete picture of brain organization [ESTABLISHED]. However, integrating different imaging modalities requires sophisticated analysis methods [EMERGING].

## 2. Functional MRI

### L1 — Foundational

Functional MRI (fMRI) measures brain activity by detecting changes in blood oxygenation (BOLD signal) that accompany neural activity [ESTABLISHED]. It has good spatial resolution (~3mm) but poor temporal resolution (seconds) [ESTABLISHED].

### L2 — Undergraduate

fMRI is used for: mapping brain function during tasks (task-based fMRI), studying resting-state brain networks (resting-state fMRI), and investigating individual differences in brain function [ESTABLISHED]. The BOLD signal is an indirect measure of neural activity — it reflects blood flow changes, not neural firing directly [ESTABLISHED].

### L3 — Advanced

The "BOLD signal" is a complex physiological response influenced by neural activity, blood flow, and metabolism — its relationship to neural activity is not fully understood [CONTESTED]. The "dead salmon" study — showing significant brain activity in a dead salmon — illustrated the importance of multiple comparison correction [ESTABLISHED].

### L4 — Specialist

Multi-voxel pattern analysis (MVPA) and representational similarity analysis (RSA) are advanced fMRI methods that analyze patterns of activity across brain regions rather than individual voxels [ESTABLISHED]. These methods can decode mental states and representational content [ESTABLISHED]. See Chapter 108 on functional brain organization.

## 3. Diffusion MRI

### L1 — Foundational

Diffusion MRI (dMRI) measures the diffusion of water molecules in the brain to infer white matter connectivity [ESTABLISHED]. It provides information about the structural connections between brain regions [ESTABLISHED].

### L2 — Undergraduate

Diffusion tensor imaging (DTI) measures the directionality of water diffusion to infer fiber orientation [ESTABLISHED]. Tractography — tracing fiber pathways — can visualize white matter tracts connecting brain regions [ESTABLISHED].

### L3 — Advanced

dMRI has limitations: it cannot resolve crossing fibers, has limited spatial resolution, and tractography is prone to false positives and negatives [CONTESTED]. The interpretation of connectivity measures is complex [CONTESTED].

### L4 — Specialist

Advanced dMRI methods — multi-shell acquisition, constrained spherical deconvolution, and connectome mapping — provide more accurate estimates of connectivity [EMERGING]. The Human Connectome Project has generated detailed maps of human brain connectivity [ESTABLISHED].

## 4. EEG and MEG

### L1 — Foundational

Electroencephalography (EEG) measures electrical activity at the scalp with high temporal resolution (milliseconds) but poor spatial resolution [ESTABLISHED]. Magnetoencephalography (MEG) measures magnetic fields generated by neural activity with good temporal and spatial resolution [ESTABLISHED].

### L2 — Undergraduate

EEG is used for: studying neural oscillations (alpha, beta, theta, gamma), event-related potentials (ERPs), and clinical applications (epilepsy, sleep, coma) [ESTABLISHED]. MEG provides better spatial localization than EEG but is more expensive and less widely available [ESTABLISHED].

### L3 — Advanced

EEG's poor spatial resolution limits its ability to localize brain activity; MEG improves this but still has limitations for deep brain structures [CONTESTED]. Source localization methods attempt to estimate the neural sources of scalp-recorded signals but are inherently uncertain [CONTESTED].

### L4 — Specialist

EEG is increasingly used for brain-computer interfaces, neurofeedback, and real-time monitoring of cognitive states [EMERGING]. However, the reliability and validity of these applications are still being established [EMERGING].

## 5. The Connectome

### L1 — Foundational

The connectome is the comprehensive map of neural connections in the brain — the "wiring diagram" of neural circuits [ESTABLISHED]. It includes structural connections (anatomical pathways) and functional connections (co-activation patterns) [ESTABLISHED].

### L2 — Undergraduate

Connectomics aims to map all neural connections in the brain, analogous to genomics mapping all genes [ESTABLISHED]. The Human Connectome Project has generated detailed connectomes for hundreds of individuals [ESTABLISHED].

### L3 — Advanced

The connectome is not static: connections change with development, learning, and experience [ESTABLISHED]. Individual differences in connectome organization are associated with differences in cognition, behavior, and disease risk [ESTABLISHED].

### L4 — Specialist

Network neuroscience analyzes the brain as a network of nodes (brain regions) and edges (connections), using graph theory to characterize network properties [ESTABLISHED]. Small-world organization, modularity, and hub regions are key network features [ESTABLISHED]. See Chapter 108 on functional brain organization.

## 6. Neuroimaging Analysis and Statistics

### L1 — Foundational

Neuroimaging data analysis involves preprocessing (motion correction, normalization), statistical analysis (GLM for task fMRI, connectivity analysis for resting-state), and multiple comparison correction [ESTABLISHED].

### L2 — Undergraduate

The general linear model (GLM) is the standard analysis method for task-based fMRI, testing hypotheses about brain activity during specific conditions [ESTABLISHED]. Resting-state fMRI analyzes spontaneous brain activity to identify functional networks [ESTABLISHED].

### L3 — Advanced

The replication crisis in neuroimaging — concerns about small sample sizes, flexible analysis pipelines, and publication bias — has led to calls for larger samples, pre-registration, and open data [ESTABLISHED]. Many published neuroimaging findings may not replicate [CONTESTED].

### L4 — Specialist

Machine learning and multivariate pattern analysis are increasingly used to decode mental states and predict behavior from neuroimaging data [EMERGING]. However, these methods require careful validation to avoid overfitting [EMERGING].

## 7. Limitations and Future Directions

### L1 — Foundational

Neuroimaging has significant limitations: it shows correlation not causation, has limited spatial/temporal resolution, and may not capture the full complexity of brain function [CONTESTED].

### L2 — Undergraduate

The "reverse inference" problem — inferring cognitive processes from brain activity patterns — is a major limitation: the same brain region can be involved in multiple processes [CONTESTED].

### L3 — Advanced

The gap between neuroimaging findings and clinical applications remains large: most neuroimaging findings are not yet useful for diagnosis or treatment [CONTESTED]. Translational neuroscience aims to bridge this gap [EMERGING].

### L4 — Specialist

Future neuroimaging may integrate multiple modalities, larger samples, and causal methods (TMS, lesions, optogenetics in animals) to provide more complete understanding of brain function [EMERGING]. See Chapter 110 on neuropsychology for clinical applications.

## 8. Synthesis

Neuroimaging has transformed cognitive neuroscience but faces significant methodological and interpretive challenges. The connectome and network neuroscience offer new frameworks for understanding brain organization, but the translation of neuroimaging findings to clinical practice remains limited. Future directions include: (1) improving spatial and temporal resolution; (2) addressing the replication crisis; (3) developing causal methods; and (4) integrating neuroimaging with other levels of analysis [EMERGING].

## Cross-References

See Chapter 108 (Functional Brain Organization; PSY-29-108) for brain networks. See Chapter 109 (Neural Correlates; PSY-29-109) for brain-behavior relationships. See Chapter 110 (Neuropsychology; PSY-29-110) for clinical applications. See Chapter 6 (Biological Psychology; PSY-06-018) for neural mechanisms.
