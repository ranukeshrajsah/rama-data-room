---
title: Digitization of Flora Data
corpus_id: plants
domain: 18_plant_geography
subdomain: regional_floras
topic: digitization_of_flora_data
document_type: methodology
biological_scale: organismal
geographic_scope: global — digital infrastructure for plant distribution data
evidence_type: review
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/18_plant_geography/regional_floras/digitization_of_flora_data.md
---

**Digitization of flora data** is the conversion of botanical information — herbarium specimens, published floras, field notes, and distribution maps — into digital formats that can be searched, analyzed, and shared. This transformation has revolutionized plant geography, enabling large-scale analyses impossible with paper records.

## What is being digitized

### Herbarium specimens

Herbaria hold hundreds of millions of plant specimens worldwide. Digitization includes:

- **Imaging**: high-resolution scans or photographs of specimens (herbarium sheets).
- **Transcription**: extracting label data (species name, locality, date, collector) into databases.
- **Georeferencing**: converting locality descriptions to GPS coordinates.
- **Identification verification**: confirming species identifications against current taxonomy.

Major digitization efforts:
- **iDigBio** (US): aggregates data from US herbaria.
- **GBIF**: global aggregator of biodiversity data.
- **JSTOR Global Plants**: digitized type specimens and historical floras.
- **Biodiversity Heritage Library**: historical botanical literature.

### Published floras

- **OCR and text mining**: extracting species names, descriptions, and distribution data from scanned flora volumes.
- **Structured data**: converting flora treatments into databases (e.g. DELTA format, Darwin Core).
- **Online floras**: web-based checklists and keys (e.g. Flora of China portal, POWO).

### Field data

- **Citizen science**: iNaturalist, eBird (for plants), local naturalist apps.
- **Sensor networks**: camera traps, acoustic monitoring (for pollinators), phenology cameras.
- **Remote sensing**: satellite imagery for vegetation mapping and species distribution modeling.

## Standards and formats

### Darwin Core

The **Darwin Core** standard defines terms for sharing biodiversity data (species names, occurrences, events, locations). It's the backbone of GBIF and most biodiversity databases.

### Taxonomic databases

- **IPNI**: nomenclatural database of all published plant names.
- **POWO**: Kew's authoritative checklist with distributions.
- **WFO**: global collaborative checklist.
- **The Plant List** (superseded by POWO/WFO): historical attempt at global checklist.

### Image standards

- **JPEG2000**: high-quality compressed format for specimen images.
- **IIIF (International Image Interoperability Framework)**: enables zoomable, annotatable images across institutions.
- **Darwin Core Archive**: standard for packaging and sharing occurrence data.

## Georeferencing

Converting locality descriptions to coordinates is a major challenge:

- **Text parsing**: extracting place names, distances, and directions from labels.
- **Gazetteer lookup**: matching place names to coordinates using geographic databases.
- **Uncertainty estimation**: assigning error radii to georeferenced points.
- **Verification**: checking coordinates against maps and satellite imagery.

Tools: **BioGeomancer**, **GEOLocate**, **QGIS** with gazetteer plugins.

## Species distribution modeling (SDM)

Digitized occurrence data enables **species distribution modeling** — predicting where species can live based on environmental variables:

- **MaxEnt**: maximum entropy modeling, widely used for presence-only data.
- **Biomod2**: ensemble modeling in R.
- **Random Forest**: machine learning approach.

SDM applications:
- Predicting range shifts under climate change.
- Identifying conservation priorities.
- Invasive species risk assessment.
- Filling gaps in occurrence data.

## Challenges and limitations

### Data quality

- **Misidentifications**: specimens or observations may be misidentified.
- **Georeferencing errors**: coordinates may be inaccurate or imprecise.
- **Sampling bias**: data is concentrated near roads, cities, and research stations.
- **Temporal bias**: historical specimens may reflect past distributions, not current.

### Taxonomic instability

- **Name changes**: species names change as taxonomy is revised.
- **Synonymy**: multiple names for the same species create confusion.
- **Cryptic species**: morphologically similar species may be lumped or overlooked.

### Access and equity

- **Digital divide**: many herbaria in developing countries lack digitization resources.
- **Data ownership**: who owns and controls biodiversity data?
- **Capacity building**: need for training in data management and analysis.

## Major digitization projects

### Global

- **GBIF**: global aggregator, >2 billion occurrence records.
- **iDigBio**: US herbarium aggregator.
- **JSTOR Global Plants**: digitized type specimens and historical literature.
- **Biodiversity Heritage Library**: historical botanical texts.

### Regional/national

- **BRAHMS** (South Africa): biodiversity database for southern Africa.
- **AVH (Atlas of Living Australia)**: Australian biodiversity data.
- **Chinese Virtual Herbarium**: Chinese plant specimens.
- **Tropicos** (Missouri Botanical Garden): tropical plant database.

### Citizen science

- **iNaturalist**: community observations with identifications.
- **eBird**: bird observations (some plant data).
- **Pl@ntNet**: plant identification app with image recognition.

## Future directions

- **AI and machine learning**: automated species identification from images.
- **Real-time monitoring**: sensor networks and camera traps for continuous observation.
- **Integration with genomics**: linking occurrence data with DNA barcode data.
- **Open data**: pushing for open access to biodiversity data.
- **Capacity building**: training botanists in data science and informatics.

## References

- GBIF. https://www.gbif.org.
- iDigBio. https://www.idigbio.org.
- JSTOR Global Plants. https://plants.jstor.org.
- Biodiversity Heritage Library. https://www.biodiversitylibrary.org.
- Darwin Core. https://dwc.tdwg.org.
- Peterson, A. T. et al. *Ecological Niches and Geographic Distributions*. Princeton University Press, 2011.
- Elith, J. & Leathwick, J. R. "Species distribution models: ecological explanation and prediction across space and time." *Annual Review of Ecology, Evolution, and Systematics* 40:677–697, 2009.
- Robertson, M. P. et al. "Effects of range size and seasonality on assessment of conservation status." *Conservation Biology* 16:674–685, 2002.
