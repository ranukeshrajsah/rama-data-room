---
title: Flora Standards and Nomenclature in Floras
corpus_id: plants
domain: 18_plant_geography
subdomain: regional_floras
topic: flora_standards_and_nomenclature
document_type: methodology
biological_scale: organismal
geographic_scope: global — standards governing flora treatments
evidence_type: review
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/18_plant_geography/regional_floras/flora_standards_and_nomenclature.md
---

**Flora standards and nomenclature** govern how floras name, organize, and describe plant taxa. Because floras are the primary interface between taxonomy and application, consistency in nomenclature and format is essential — without it, the same species may appear under different names in different regions, undermining identification, conservation, and trade.

## Nomenclatural codes

### The governing codes

- **International Code of Nomenclature for algae, fungi, and plants (ICN)**: governs names of all plants including algae and fungi (formerly the ICBN). Published updates by the Nomenclature Section of the International Botanical Congress.
- **ICN for cultivated plants (ICNCP)**: supplementary rules for cultivated-plant names.
- **ICZN/ICNafp/ICVCN**: sibling codes govern animals, fungi, and viruses respectively — ensuring consistency across kingdoms.

### Key nomenclatural principles

- **Priority**: the earliest validly published name has priority (Art. 11).
- **Typification**: every name is permanently attached to a type specimen (Art. 7–10).
- **Effective publication**: names must be published in a recognized outlet with distribution (Art. 29–31).
- **Validity requirements**: descriptions or diagnoses, Latin names for species rank and below, indication of type (Art. 32–45).

## Standard author abbreviations

- **Authors of plant names** are abbreviated using the *International Plant Names Index* (IPNI) standard abbreviation system — e.g. *L.* (Linnaeus), *Mill.* (Miller), *DC.* (de Candolle).
- Conflicting abbreviations are avoided; the standard is maintained at ipni.org.

## Typical flora entry structure

A standard flora entry in a modern treatment contains:

1. **Accepted name** — binomial or trinomial with author citation: *Quercus robur* L.
2. **Synonymy** — all names previously applied to the taxon, each with full citation and type.
3. **Common names** — vernacular names in relevant languages.
4. **Description** — diagnostic morphological characters in technical language.
5. **Phenology** — flowering/fruiting periods.
6. **Ecology** — habitat, substrate, associated vegetation.
7. **Distribution** — within the flora area and beyond; often a dot map.
8. **Notes** — taxonomic, nomenclatural, economic, or conservation remarks.
9. **Specimens examined** — herbarium vouchers.
10. **Illustrations** — line drawings or photographs.

## Standard floras and authoritative sources

### Global

- **IPNI** — authoritative nomenclatural database.
- **POWO** (Plants of the World Online, Kew) — accepted names, distributions, images.
- **WFO** (World Flora Online) — collaborative global checklist.
- **The Plant List** (historical, superseded by POWO/WFO).

### Regional/national

- **Flora of North America** (FNA) — North America north of Mexico.
- **Flora of China** — 31,000+ species; 25 volumes.
- **Flora of Australia** — ~20,000 species including naturalized.
- **Flora of Brazil** — ~40,000+ species; ongoing.
- **Flora Europaea** + **Euro+Med PlantBase** — Europe and Mediterranean.
- **Flora of Japan**, **Flora of India**, **Flora of Thailand**, etc.

## Delimitation standards

### Geographic delimitation

- Floras define their area precisely — often with a map showing boundaries.
- Boundary species (taxa occurring on both sides) are included in both floras.
- Endemism counts are distorted by political boundaries — noted in conservation literature.

### Taxonomic delimitation

- Scope: all vascular plants (ferns, gymnosperms, angiosperms); some include bryophytes and algae.
- Inclusion: native and naturalized taxa; cultivated plants usually excluded unless escaped.
- Rank treatment: species and infraspecific taxa; some floras treat hybrids separately.

## Formatting conventions

### Indentation system

- Hierarchical indentation shows taxonomic relationships (family → genus → species).
- Synonyms are listed beneath the accepted name, often indented further.

### Description language

- Technical morphological vocabulary; consistent across floras.
- Measurements in metric units; ranges given (e.g. "leaves 5–15 cm").
- Abbreviations standardized (e.g. "ca." for approximately, "sp." for species).

### Distribution notation

- Regional abbreviations or dot maps.
- Country/state/province codes standardized.
- Cultivated vs. wild occurrences distinguished.

## Digital flora standards

### Darwin Core

- Occurrence data packaged in Darwin Core Archive format for sharing via GBIF.
- Required fields: scientificName, decimalLatitude, decimalLongitude, eventDate, basisOfRecord.

### Taxonomic databases

- **World Flora Online**: uses a taxonomic backbone agreed among contributors.
- **POWO**: Kew's taxonomy; nomenclatural changes documented.
- **IPNI**: nomenclatural history; authors, publication, types.

### Data standards for descriptions

- **Xper** (eXtensible plant element research): XML schema for taxonomic descriptions.
- **DELTA** (DEscription Language for TAxonomy): plain-text format for interactive keys and descriptions.
- **Lucid** and similar key software.

## Common problems

- **Homonyms**: same name for different taxa — resolved by priority or conservation proposals.
- **Synonymy**: multiple names for same taxon — floras must list all relevant synonyms.
- **Nomenclatural instability**: names change as taxonomy is revised; floras need regular updating.
- **Type designation**: historical names may lack proper types; neotypes often needed.
- **Hybrid names**: treatment varies; some floras include hybrid indices.

## Best practices for flora compilers

1. Follow the ICN strictly for nomenclature.
2. Use IPNI author abbreviations consistently.
3. Cite all synonyms with full bibliographic details.
4. Provide type citations for names where feasible.
5. Include distribution maps and voucher specimens.
6. Use standardized terminology for descriptions.
7. Deposit data in public databases (GBIF, POWO).
8. Update regularly — floras are living documents.

## References

- International Code of Nomenclature for algae, fungi, and plants (Shenzhen Code, 2018). Koeltz Scientific Books.
- Brummitt, N. A. et al. *Vascular Plant Families and Genera*. Royal Botanic Gardens, Kew, 2005.
- Stace, C. A. *Plant Taxonomy and Biosystematics*, 4th ed. Cambridge University Press, 2019.
- Frodin, D. G. *Guide to Standard Floras of the World*. Cambridge University Press, 1984.
- Judd, W. S. et al. *Plant Systematics: A Phylogenetic Approach*, 4th ed. Sinauer, 2016.
- IPNI. https://www.ipni.org.
- POWO. https://powo.science.kew.org.
- WFO. https://www.worldfloraonline.org.
