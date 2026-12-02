---
title: Environmental DNA and Passive Acoustic Monitoring Methods
corpus_id: animals
domain: 26_research_methods
subdomain: field_methods
topic: edna-acoustic-monitoring
document_type: methodology
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/26_research_methods/field_methods/environmental_dna_and_acoustic_monitoring.md
---

# Environmental DNA and Passive Acoustic Monitoring Methods

Two non-invasive methods have transformed biodiversity monitoring: environmental DNA (eDNA) detects organisms from genetic material shed into the environment, and passive acoustic monitoring (PAM) records animal sounds continuously. Both enable detection of species without direct observation or capture, particularly valuable for rare, elusive, or sensitive species.

## Environmental DNA (eDNA)

### Principles

Animals shed DNA through skin, hair, faeces, urine, mucus, gametes, and decomposing tissues. This DNA enters water, soil, or air and can be detected by sampling the medium and amplifying species-specific or universal genetic markers. eDNA can detect species presence even when animals are never observed — including rare species, nocturnal species, and species in inaccessible habitats.

### Sampling design

- **Spatial sampling**: replicate water or soil samples across the area of interest; sample size and spacing depend on the organism's movement and DNA persistence.
- **Temporal sampling**: DNA persistence varies — in water, detectable DNA may persist hours to weeks depending on temperature, flow, and degradation; sampling timing matters.

### Laboratory methods

- **Targeted PCR/qPCR**: species-specific primers amplify a diagnostic region; quantitative PCR estimates relative abundance (though absolute abundance estimates are uncertain).
- **Metabarcoding**: universal primers amplify a standard marker (e.g., 12S/16S rRNA for vertebrates, COI for invertebrates) from all organisms in the sample; high-throughput sequencing identifies the community. Provides community-level data but requires reference databases.
- **Shotgun metagenomics**: sequences all DNA in the sample without targeted amplification; most comprehensive but expensive and computationally intensive.

### Applications

- **Species detection**: rare and invasive species detection in water bodies.
- **Biodiversity assessment**: community composition in aquatic ecosystems.
- **Invasive species monitoring**: early detection of invasives (e.g., Asian carp, zebra mussels).
- **Disease surveillance**: detecting pathogens in environmental samples.
- **Ancient DNA**: recovering DNA from sediments for palaeoecological reconstruction.

### Limitations

- **False positives**: contamination from handling, lab reagents, or upstream sources can produce false detections.
- **False negatives**: DNA may degrade before sampling; low-density populations may go undetected.
- **Quantification**: eDNA concentration does not linearly correlate with animal density; abundance estimation is unreliable.
- **Reference databases**: metabarcoding requires comprehensive reference databases; missing or misidentified references cause errors.
- **Spatial resolution**: DNA can travel downstream; positive samples may originate from upstream populations.

## Passive acoustic monitoring (PAM)

### Principles

PAM uses underwater or terrestrial microphones (hydrophones or acoustic sensors) to continuously record animal vocalizations. Recordings are analysed for species presence, abundance, and behaviour. PAM is particularly valuable for marine mammals (whales, dolphins), bats, birds, and frogs — taxa that vocalize frequently and detectably.

### Equipment

- **Hydrophones**: underwater microphones; moored or drifting; record at various depths.
- **Acoustic recorders**: autonomous units (e.g., Song Meter, AudioMoth) programmed to record on schedules; deployed for weeks to months.
- **Sampling rate**: must exceed the Nyquist frequency for target sounds; high-frequency bats require >100 kHz sampling.

### Analysis methods

- **Manual review**: listening to recordings; time-consuming but accurate.
- **Automated detection**: energy detectors, template matching, or machine learning classifiers identify target sounds; can process large datasets.
- **Acoustic indices**: summary statistics of soundscape (e.g., acoustic complexity index, bioacoustic index) as proxies for biodiversity — useful for ecosystem monitoring but indirect.

### Applications

- **Marine mammal monitoring**: long-term monitoring of whale populations, migration timing, and distribution.
- **Bat monitoring**: automated species identification from echolocation calls.
- **Bird monitoring**: dawn chorus recording for species richness and phenology.
- **Frog monitoring**: breeding call detection for population surveys.
- **Noise pollution**: monitoring anthropogenic noise impacts.

### Limitations

- **Detection range**: sound detection depends on source level, ambient noise, and habitat; detection probability varies.
- **Call variability**: individual and contextual variation in calls can cause misclassification.
- **Data volume**: continuous recording generates massive datasets; storage and processing are challenges.
- **Non-vocal species**: species that do not vocalize cannot be detected.

## Integration and best practices

- Combine eDNA and PAM with traditional methods for comprehensive monitoring.
- Use negative controls and blanks to detect contamination.
- Validate eDNA and PAM results against direct observations where possible.
- Report detection probability and effort explicitly.
- Share data and code for reproducibility.

## References

- Taberlet, P., et al. (2018). Environmental DNA. *Molecular Ecology*, 27(17), 3335–3345.
- Thomsen, P. F., & Willerslev, E. (2015). Environmental DNA — an efficient method for biodiversity survey of marine and freshwater ecosystems. *Biodiversity*, 16(1), 50–60.
- Mellinger, D. K., et al. (2007). An overview of passive acoustic monitoring for cetaceans. *Marine Mammal Science*, 23(1), 1–15.
- Walters, C. L., et al. (2014). Passive acoustic monitoring of bats: a review. *Canadian Journal of Zoology*, 92(8), 687–698.
- GBIF. <https://www.gbif.org>.
