---
title: Remote Sensing and Drone-Based Methods for Animal Surveys
corpus_id: animals
domain: 26_research_methods
subdomain: field_methods
topic: remote-sensing-drones
document_type: methodology
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/26_research_methods/field_methods/remote_sensing_and_drones.md
---

# Remote Sensing and Drone-Based Methods for Animal Surveys

Remote sensing — the acquisition of information about animals and habitats from a distance — encompasses satellite imagery, aerial photography, and unmanned aerial vehicles (drones). These methods enable surveys of large or inaccessible areas, repeated monitoring over time, and detection of animals that are difficult to observe from the ground.

## Satellite remote sensing

### Data types

- **Optical imagery**: visible and near-infrared wavelengths; resolution ranges from metres (commercial) to hundreds of metres (free, e.g., Landsat, Sentinel-2).
- **Synthetic aperture radar (SAR)**: active microwave sensing; penetrates clouds and darkness; used for habitat mapping and some animal detection.
- **Thermal infrared**: detects heat signatures; useful for large animals (e.g., elephants, whales) but limited resolution.

### Applications

- **Habitat mapping**: land cover, vegetation type, water bodies, and habitat fragmentation.
- **Animal detection**: large animals (elephants, whales, seals) can be detected in high-resolution imagery; automated detection algorithms are improving.
- **Population estimation**: counts of large animals from satellite imagery; uncertainty remains high for smaller species.
- **Change detection**: monitoring habitat change over time.

### Limitations

- **Resolution**: most freely available imagery is too coarse for individual animal detection; commercial very-high-resolution imagery is expensive.
- **Cloud cover**: optical imagery is unavailable under cloud cover.
- **Detection bias**: animals under canopy, in dense habitat, or at night are undetectable.
- **Interpretation**: satellite imagery shows habitat and large animals, not behaviour or demographics.

## Aerial photography and manned aircraft

- **Fixed-wing aircraft**: survey large areas; used for marine mammal surveys, large mammal counts, and habitat mapping.
- **Helicopters**: hover capability for detailed observation; used for large mammal surveys and anti-poaching.
- **Balloon and kite aerial photography**: low-cost, low-altitude imaging for small areas.

## Drone (UAV) methods

### Advantages

- **High resolution**: drones can capture centimetre-scale imagery at low altitude.
- **Flexibility**: can fly at specific times, altitudes, and locations; repeat surveys easily.
- **Cost-effective**: much cheaper than manned aircraft for small areas.
- **Safety**: reduces risk to observers in dangerous terrain or for dangerous animals.

### Applications

- **Animal detection and counting**: large mammals, birds, reptiles; thermal cameras for nocturnal surveys.
- **Nest and burrow monitoring**: seabird colonies, turtle nests, ground-nesting birds.
- **Individual identification**: high-resolution imagery can capture individual markings for re-identification.
- **Behavioural observation**: video recording of behaviour from above.
- **Habitat assessment**: vegetation structure, water quality, erosion.

### Limitations

- **Regulation**: drone use is regulated by aviation authorities; permits often required.
- **Flight time**: battery life limits coverage to small areas per flight.
- **Animal disturbance**: drones can disturb animals; altitude and approach must be managed.
- **Data processing**: imagery requires photogrammetry, object detection, and manual review.
- **Weather**: wind, rain, and temperature affect flight.

### Best practices

- Obtain required permits and follow aviation regulations.
- Maintain safe altitude to minimize disturbance; test species-specific responses.
- Use thermal cameras for nocturnal or cryptic species.
- Process imagery with photogrammetry software (e.g., Pix4D, Agisoft) and object detection algorithms.
- Report flight parameters (altitude, speed, camera settings) for reproducibility.

## Data analysis

- **Object detection**: machine learning algorithms (e.g., YOLO, Faster R-CNN) detect animals in imagery; accuracy depends on resolution and training data.
- **Counting**: manual counts, automated counts, or distance sampling from aerial transects.
- **Photogrammetry**: 3D reconstruction of terrain and habitat from overlapping images.
- **Change detection**: comparing imagery across time to detect habitat or population change.

## References

- Anderson, K., et al. (2013). The use of unmanned aerial systems in marine mammal and seabird surveys. *Journal of Unmanned Vehicle Systems*, 1(2), 131–143.
- Mulero-Pázmány, M., et al. (2014). Remote sensing with unmanned aerial vehicles. *Journal of Field Ornithology*, 85(4), 345–362.
- Ripper, D., et al. (2014). Use of an unmanned aircraft system for photogrammetry and remote sensing applications. *Photogrammetric Engineering & Remote Sensing*, 80(4), 341–350.
- Whitehead, K., et al. (2020). Applications of drone technology for biodiversity conservation. *Biological Conservation*, 250, 108742.
- Civil Aviation Safety Authority (or equivalent national authority). Drone regulations.
