---
title: Animal Tracking, Occurrence, and Acoustic Monitoring Datasets
corpus_id: animals
domain: 32_datasets_and_catalogues
subdomain: databases
topic: tracking-occurrence-datasets
document_type: dataset
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/32_datasets_and_catalogues/tracking_occurrence_datasets.md
---

# Animal Tracking, Occurrence, and Acoustic Monitoring Datasets

Tracking, occurrence, and acoustic monitoring datasets provide data on animal distribution, movement, and behavior. They are essential for conservation, ecology, and management. This document describes the major datasets and platforms.

## Occurrence datasets

### GBIF (Global Biodiversity Information Facility)

- **Scope**: occurrence records for all taxa.
- **Content**: species observations, museum specimens, literature records, and citizen science data.
- **Volume**: >2 billion occurrence records.
- **Sources**: museums, herbaria, citizen science (eBird, iNaturalist), literature, and surveys.
- **Access**: free web interface; API; downloadable datasets.
- **Use**: distribution modeling; biodiversity assessment; conservation planning.
- **Limitations**: data quality varies; sampling bias; taxonomic uncertainty.

### eBird

- **Scope**: bird observations.
- **Content**: species observations, photos, audio recordings, and location data.
- **Volume**: >1 billion observations.
- **Use**: bird distribution; migration tracking; population monitoring; research; education.
- **Quality**: data quality varies; requires validation for scientific use.

### iNaturalist

- **Scope**: all taxa (animals, plants, fungi, etc.).
- **Content**: species observations, photos, and location data.
- **Volume**: >100 million observations.
- **Use**: biodiversity discovery; distribution data; education; research.
- **Quality**: data quality varies; requires validation for scientific use.

### VertNet

- **Scope**: vertebrate specimens.
- **Content**: museum specimen records for mammals, birds, reptiles, and amphibians.
- **Use**: vertebrate distribution; morphological variation; historical biogeography.

### OBIS (Ocean Biodiversity Information System)

- **Scope**: marine species occurrences.
- **Content**: marine species observations from various sources.
- **Use**: marine biodiversity assessment; distribution modeling; conservation planning.

## Tracking datasets

### Movebank

- **Scope**: animal tracking data from telemetry.
- **Content**: GPS tracks, accelerometer data, and associated metadata.
- **Volume**: >10,000 animal tracks from >500 species.
- **Sources**: researchers uploading telemetry data.
- **Access**: free web interface; API; downloadable datasets.
- **Use**: movement ecology; migration tracking; home range analysis; conservation planning.

### Argos

- **Scope**: satellite telemetry data.
- **Content**: location data from ARGOS satellite tags.
- **Use**: marine animal tracking; migration; foraging ecology.

### Birdsnap / MoveApps

- **Scope**: processed tracking data.
- **Content**: analyzed movement data, home ranges, and behavioral classifications.
- **Use**: movement ecology; comparative analysis.

## Acoustic monitoring datasets

### ARBIMON

- **Scope**: acoustic recordings and annotations.
- **Content**: audio recordings of animal vocalizations, species identifications, and metadata.
- **Use**: bioacoustics research; species monitoring; biodiversity assessment.

### WildTrax

- **Scope**: acoustic monitoring data.
- **Content**: audio recordings, species detections, and metadata.
- **Use**: biodiversity monitoring; research; education.

### Xeno-Canto

- **Scope**: bird vocalizations.
- **Content**: audio recordings of bird songs and calls, with species identifications and metadata.
- **Use**: bioacoustics research; species identification; education.

### Macaulay Library

- **Scope**: animal sounds and video.
- **Content**: audio and video recordings of animal vocalizations and behavior.
- **Use**: bioacoustics research; education; species identification.

## Camera trap datasets

### LILA BC (Labeled Information Library of Alexandria: Biology Collections)

- **Scope**: camera trap images.
- **Content**: labeled camera trap images with species identifications.
- **Use**: machine learning training; species identification; ecological research.

### Wildlife Insights

- **Scope**: camera trap images.
- **Content**: camera trap images with AI-assisted species identifications.
- **Use**: biodiversity monitoring; research; conservation.

## How to use tracking and occurrence datasets

### For distribution modeling

- Use GBIF, eBird, or iNaturalist for occurrence data.
- Filter for data quality, spatial accuracy, and temporal relevance.
- Use SDM methods to model distributions.

### For movement ecology

- Use Movebank for tracking data.
- Use GPS and accelerometer data for movement analysis.
- Use hidden Markov models or state-space models for behavioral classification.

### For acoustic monitoring

- Use ARBIMON, WildTrax, or Xeno-Canto for acoustic data.
- Use machine learning classifiers for species identification.
- Use acoustic indices for biodiversity assessment.

### For camera trap analysis

- Use LILA BC or Wildlife Insights for camera trap data.
- Use object detection and classification for species identification.
- Use re-identification for individual tracking.

## References

- GBIF. <https://www.gbif.org>.
- eBird. <https://ebird.org>.
- iNaturalist. <https://www.inaturalist.org>.
- VertNet. <https://vertnet.org>.
- OBIS. <https://obis.org>.
- Movebank. <https://www.movebank.org>.
- Argos. <https://www.argos-system.org>.
- ARBIMON. <https://arbimon.org>.
- WildTrax. <https://wildtrax.ca>.
- Xeno-Canto. <https://xeno-canto.org>.
- Macaulay Library. <https://www.macaulaylibrary.org>.
- LILA BC. <https://lila.science>.
- Wildlife Insights. <https://www.wildlifeinsights.org>.
