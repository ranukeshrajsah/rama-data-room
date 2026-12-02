---
title: Animal Movement Ecology and Tracking Technologies
corpus_id: animals
domain: 26_research_methods
subdomain: field_methods
topic: animal-movement-ecology
document_type: methodology
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/26_research_methods/field_methods/animal_movement_ecology_tracking.md
---

# Animal Movement Ecology and Tracking Technologies

Movement ecology studies how and why animals move through space and time. Movement is fundamental to survival, reproduction, and evolution — animals must find food, mates, and suitable habitat while avoiding predators and competitors. Modern tracking technologies have revolutionized our understanding of animal movement, revealing migrations, dispersal patterns, and home ranges that were previously invisible.

## Why study movement?

- **Survival**: Animals must move to find food, water, and shelter
- **Reproduction**: Movement is essential for finding mates and raising offspring
- **Dispersal**: Movement allows gene flow and colonization of new areas
- **Migration**: Seasonal movements allow animals to exploit seasonal resources
- **Home range**: The area an animal uses is determined by resource distribution and social factors

## Tracking technologies

### VHF (Very High Frequency) radio telemetry

- **How it works**: Animal is fitted with a radio transmitter; researchers track the signal with a receiver
- **Range**: Typically 1–5 km depending on terrain and transmitter power
- **Data**: Location fixes (manual or automated)
- **Applications**: Home range estimation, habitat use, survival studies
- **Limitations**: Limited range; requires researcher presence; cannot track remote animals

### GPS (Global Positioning System) telemetry

- **How it works**: Animal is fitted with a GPS collar or tag that records location via satellite
- **Data**: High-resolution location data (typically every few minutes to hours)
- **Range**: Global coverage; can track remote animals
- **Applications**: Migration studies, home range estimation, habitat use, survival
- **Limitations**: Battery life (typically months to years); collar size limits use to medium-large animals; cost

### Argos satellite telemetry

- **How it works**: Animal is fitted with a transmitter that sends signals to Argos satellites
- **Data**: Location data transmitted via satellite; global coverage
- **Applications**: Long-distance migration, marine animal tracking
- **Limitations**: Lower accuracy than GPS; higher cost; requires satellite coverage

### Acoustic telemetry

- **How it works**: Animal is fitted with an acoustic transmitter; receivers detect the signal
- **Data**: Presence/absence data at receiver locations; can estimate movement paths
- **Applications**: Fish and marine animal tracking, habitat use, migration
- **Limitations**: Limited range (typically <1 km per receiver); requires receiver array; cannot track long-distance movements

### Satellite imagery and remote sensing

- **How it works**: Satellite imagery and remote sensing data are used to track animal movements indirectly
- **Applications**: Tracking animal movements via habitat changes, counting animals from space
- **Limitations**: Cannot track individual animals; requires large animals or aggregations; cloud cover and resolution limitations

## Movement analysis methods

### Home range estimation

- **Minimum convex polygon (MCP)**: Simplest method; draws polygon around all locations
- **Kernel density estimation (KDE)**: More sophisticated; estimates probability density of animal locations
- **Brownian bridge movement model (BBMM)**: Accounts for temporal autocorrelation; estimates movement paths
- **Local convex hull (LoCoH)**: Handles complex home range shapes

### Migration analysis

- **Step selection functions**: Model movement decisions based on habitat and other factors
- **State-space models**: Separate movement from observation error; estimate true movement paths
- **Hidden Markov models (HMM)**: Identify behavioural states (e.g., foraging, travelling, resting)

### Dispersal analysis

- **Dispersal kernels**: Describe the distribution of dispersal distances
- **Isolation-by-distance**: Genetic structure increases with geographic distance
- **Landscape genetics**: Genetic structure is influenced by landscape features

## Movement ecology concepts

### Home range

- The area an animal uses during its normal activities
- Determined by resource distribution, social factors, and predation risk
- Can be estimated from tracking data using various methods

### Migration

- Seasonal movements between different areas
- Driven by resource availability, breeding, or climate
- Can be long-distance (e.g., Arctic tern ~70,000 km/year) or short-distance

### Dispersal

- Movement from birthplace to breeding site
- Important for gene flow and colonization
- Can be natal (first dispersal) or breeding dispersal (between breeding seasons)

### Site fidelity

- Tendency to return to the same site
- Can be strong (e.g., sea turtles returning to natal beaches) or weak
- Influenced by resource availability, predation risk, and social factors

### Movement corridors

- Linear features that facilitate movement between areas
- Can be natural (rivers, mountain passes) or human-made (hedgerows, road underpasses)
- Important for connectivity and gene flow

## Applications

### Conservation

- Identifying critical habitats and movement corridors
- Designing protected area networks
- Understanding population connectivity and gene flow
- Predicting species responses to habitat fragmentation and climate change

### Wildlife management

- Managing human–wildlife conflict
- Designing wildlife crossings and corridors
- Understanding disease spread and transmission

### Basic research

- Understanding animal behaviour and ecology
- Testing ecological and evolutionary hypotheses
- Studying animal cognition and decision-making

## Challenges and limitations

### Tag effects

- Tags can affect animal behaviour, survival, and reproduction
- Tag size and weight should be minimized
- Tags should be tested for effects before deployment

### Data quality

- GPS error, missing data, and irregular sampling intervals
- State-space models can account for observation error
- Data should be screened for outliers and errors

### Analytical complexity

- Movement data are complex and require sophisticated statistical methods
- Choice of method depends on research question and data type
- Results should be interpreted cautiously

## Future directions

### New technologies

- **Accelerometers and gyroscopes**: Provide high-resolution movement and behaviour data
- **Environmental sensors**: Measure temperature, light, pressure, and other environmental variables
- **Bio-loggers**: Combine GPS, accelerometers, and environmental sensors in one device
- **Unmanned aerial vehicles (UAVs)**: Track animals from the air; useful for large animals and aggregations

### Big data analytics

- Movement data are becoming increasingly large and complex
- Machine learning and AI are being used to analyze movement data
- Real-time tracking and alerting systems are being developed

## References

- Nathan, R., et al. (2008). A movement ecology paradigm for unifying organismal movement research. *PNAS*, 105(49), 19052–19059.
- Kays, R., Crofoot, M. C., Jetz, W., & Wikelski, M. (2015). Terrestrial animal tracking as an eye on life and planet. *Science*, 348(6240), aaa2478.
- Hebblewhite, M., & Haydon, D. T. (2010). GIS methods for wildlife tracking and behavioural analysis. In *Spatial Ecology and Geographical Inference*. Princeton University Press.
-.movebank.org — animal tracking database.
- IUCN SSC Motion Ecology Conservation Group. <https://iucn.org>.
