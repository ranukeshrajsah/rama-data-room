---
title: Individual Re-Identification and Animal Recognition
corpus_id: animals
domain: 27_computational_zoology
subdomain: machine_learning
topic: individual-reidentification
document_type: methodology
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/machine_learning/individual_reidentification.md
---

# Individual Re-Identification and Animal Recognition

Individual re-identification (re-ID) is the task of recognizing the same animal across different images, videos, or observations. It is fundamental to population monitoring, behavioural ecology, conservation, and citizen science. Deep learning has dramatically improved re-ID accuracy, enabling automated processing of large camera-trap and photo databases.

## Why re-identification matters

- **Population estimation**: mark–recapture and spatial capture–recapture require identifying individuals across encounters.
- **Behavioural ecology**: tracking individuals over time reveals social structure, movement, and life history.
- **Conservation**: monitoring endangered species, identifying poaching targets, and tracking individuals for protection.
- **Citizen science**: platforms like Wildbook automate re-ID for whale sharks, zebras, giraffes, and big cats.

## Traditional methods

### Natural markings

Many species have unique natural markings: spot patterns (leopards, whale sharks, manta rays), stripe patterns (zebras, tigers), fin shapes (sharks, cetaceans), and facial features (primates). Manual or semi-automated matching used pattern descriptors, edge detection, and geometric hashing.

### Artificial marks

Physical tags (bands, PIT tags, collars) provide unambiguous identification but require capture. Photographic re-ID of tagged animals uses tag numbers or colors.

### Geometric morphometrics

Landmark-based methods quantify shape variation (e.g., whale flukes, sea turtle carapaces) and match individuals by shape similarity. They are robust to lighting and pose changes but require consistent landmark placement.

## Deep learning approaches

### Convolutional neural networks (CNNs)

CNNs learn hierarchical features from images and can be trained for re-ID as a classification or metric learning problem:

- **Classification**: each individual is a class; the network learns to distinguish individuals. Works well when training data are abundant per individual.
- **Metric learning**: learn an embedding space where images of the same individual are close and different individuals are far apart. Triplet loss or contrastive loss trains the network. More flexible than classification; can handle new individuals without retraining.
- **Siamese networks**: twin networks process two images and output similarity; trained to recognize same vs. different individuals.

### Key architectures

- **ResNet, DenseNet**: standard backbones for feature extraction.
- **ReID-specific networks**: PCB (Part-based Convolutional Baseline), OSNet (omni-scale network), and others designed for person re-ID, adapted for animals.
- **Vision transformers (ViTs)**: increasingly used for re-ID; capture global context and long-range dependencies.

### Training data

Re-ID requires labeled data: images with known individual identities. Sources include:

- **Existing databases**: Wildbook, LILA BC, and species-specific datasets.
- **Citizen science**: eBird, iNaturalist, and camera-trap platforms provide labeled images.
- **Synthetic data**: data augmentation (rotation, flipping, color jitter, cutout) expands training sets.
- **Active learning**: the model identifies uncertain matches for human verification, improving efficiency.

## Challenges

- **Pose variation**: animals appear in different orientations; side vs. frontal views, lying vs. standing.
- **Occlusion**: vegetation, other animals, or the animal's own body parts obscure identifying features.
- **Lighting and weather**: day/night, rain, snow, and shadows affect image quality.
- **Age and growth**: juveniles change appearance as they grow; markings may change (e.g., whale shark spots become more numerous with age).
- **Similar individuals**: some individuals are genuinely hard to distinguish (e.g., identical twins, animals with faint markings).
- **Viewpoint dependence**: side profiles vs. frontal views may require different models or view-specific training.
- **Domain shift**: models trained on one population or camera setup may fail on another.

## Species-specific considerations

- **Cetaceans**: fluke patterns, dorsal fin shapes, and scars provide identification; underwater images are challenging.
- **Big cats**: spot/stripe patterns are highly distinctive; camera traps provide consistent side views.
- **Primates**: facial features and body markings; individual recognition is possible but challenging.
- **Birds**: plumage patterns, leg bands, and vocalizations; many birds have subtle individual differences.
- **Reptiles and amphibians**: scale patterns, dorsal markings, and scarring; many species lack distinctive markings.

## Performance evaluation

Metrics include:

- **Rank-1 accuracy**: percentage of queries where the correct match is the top result.
- **Mean Average Precision (mAP)**: average precision across all queries.
- **Cumulative Matching Characteristic (CMC)**: probability that the correct match is in the top-k results.

Performance varies widely by species, image quality, and dataset size. State-of-the-art systems achieve >90% rank-1 accuracy for some species (e.g., whale sharks, zebras) but lower for others.

## Ethical and practical considerations

- **Data privacy**: location data from images can reveal sensitive information about endangered species.
- **Bias**: models may perform worse for certain populations, ages, or sexes.
- **Human verification**: automated re-ID should be verified by humans for high-stakes decisions (e.g., law enforcement).
- **Model transparency**: deep learning models are black boxes; interpretability methods (e.g., Grad-CAM) can reveal which features the model uses.

## References

- Taïgaard, M., et al. (2020). Re-identification of animals in camera trap images using deep learning. *Methods in Ecology and Evolution*, 11(12), 1674–1684.
- Schneider, S., et al. (2019). pasto: an R package for pattern-oriented spatial modelling. *Methods in Ecology and Evolution*, 10(3), 396–401.
- Weinstein, B. G. (2018). A computer vision for animal ecology. *Journal of Animal Ecology*, 87(3), 533–545.
- Wildbook. <https://www.wildbook.org>.
- LILA BC (Labeled Information Library of Alexandria: Biology Collections). <https://lila.science>.
