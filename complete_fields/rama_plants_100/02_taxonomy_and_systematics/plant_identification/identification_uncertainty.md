---
title: Identification Uncertainty — Confidence, Ambiguity, and Error Handling
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: plant_identification
topic: identification_uncertainty
document_type: method
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/plant_identification/identification_uncertainty.md
---

**Identification uncertainty** is the degree of confidence that a specimen's assigned name correctly identifies it — a fundamental issue in plant taxonomy because morphological characters vary, specimens may be incomplete, and taxonomic knowledge is incomplete. Uncertainty arises from specimen quality, character ambiguity, taxonomic instability, and genuine biological complexity (hybrids, cryptic species, ongoing speciation). This document describes the sources of uncertainty, methods for quantifying and communicating it, and protocols for handling uncertain identifications; see `morphological_identification.md`, `dna_barcoding_and_molecular_identification.md`, `herbarium_comparison_methods.md`, and `identification_keys.md`.

## Sources of Identification Uncertainty

### Specimen-Related Uncertainty

- **Incomplete material**: specimens lacking flowers or fruits cannot be identified to species in many groups — only vegetative characters are available.
- **Juvenile or damaged specimens**: seedlings, damaged material, or specimens with missing parts may lack diagnostic characters.
- **Atypical specimens**: unusual variants, stressed plants, or cultivated forms may not match typical descriptions.
- **Mixed collections**: herbarium sheets may contain multiple species or mixed fragments.

### Character-Related Uncertainty

- **Character variation**: characters that vary with environment, age, or sex can mislead — a specimen may fall outside the typical range.
- **Ambiguous characters**: some characters are difficult to observe or interpret (e.g. subtle hair differences, intermediate floral fusion).
- **Convergent evolution**: unrelated species may share similar characters, leading to misidentification.
- **Cryptic species**: morphologically identical species cannot be separated by morphology alone — see `dna_barcoding_and_molecular_identification.md`.

### Taxonomic Uncertainty

- **Species boundaries**: taxonomists disagree on species limits; a specimen may fall within a species under one treatment but not another.
- **Name instability**: frequent transfers between genera or changes in circumscription create uncertainty about which name applies.
- **Hybridization**: hybrids and introgressed populations may not match either parent species cleanly.
- **Incomplete taxonomy**: new species may be undescribed; known species may be poorly characterized.

### Database-Related Uncertainty

- **Synonymy and misapplication**: databases may contain synonyms, misapplications, or outdated names that complicate identification.
- **Geographic coverage**: databases may not cover all regions; a specimen from an under-sampled area may lack reference material.
- **Name changes**: names change over time; a database record may be outdated.

## Methods for Quantifying Uncertainty

Several approaches help quantify identification confidence:

- **Confidence scores**: assign a confidence level (high, medium, low) based on the number and quality of characters matching.
- **Character match percentage**: in multi-access keys, calculate the percentage of characters matching each candidate taxon.
- **Probabilistic ranking**: statistical models rank candidate taxa by the probability that observed characters match.
- **Expert review**: taxonomic experts can assess whether a specimen falls within expected variation.
- **Molecular confirmation**: DNA barcoding provides independent confirmation or reveals misidentification.

## Communicating Uncertainty

When reporting identifications, uncertainty should be communicated explicitly:

- **Confidence levels**: "identified as *Species A* with high confidence" vs. "tentatively identified as *Species A* or *Species B*."
- **Alternative identifications**: list possible alternatives when characters are ambiguous.
- **Character evidence**: note which characters support the identification and which are uncertain.
- **Caveats**: note limitations — incomplete specimen, atypical morphology, or unresolved taxonomy.
- **Provisional identifications**: flag identifications that require further study (e.g. molecular confirmation, expert review).

## Handling Uncertain Identifications

Protocols for uncertain identifications:

1. **Document the uncertainty**: record which characters are ambiguous and why.
2. **Seek additional evidence**: collect more material, examine additional specimens, or use molecular methods.
3. **Consult experts**: when possible, seek expert opinion on difficult identifications.
4. **Flag for review**: mark uncertain identifications in databases and collections for future review.
5. **Update when resolved**: when new evidence resolves the uncertainty, update the identification and document the change.

## Special Cases

- **Hybrids**: hybrid specimens may show intermediate characters; identification requires knowledge of parent species and hybrid zones.
- **Apomictic complexes**: asexual complexes (e.g. *Taraxacum*, *Rubus*, *Hieracium*) have enormous numbers of microspecies that are difficult to delimit.
- **Cultivated plants**: cultivated varieties may differ from wild type; identification requires cultivar databases.
- **Invasive species**: introduced species may be misidentified as native species; geographic context is essential.

## A Protocol for Uncertain Identifications

When identification is uncertain, a systematic protocol helps:

1. **Document the uncertainty**: record which characters are ambiguous and why — e.g. "leaf margin intermediate between serrate and crenate."
2. **Seek additional evidence**: collect more material, examine additional specimens, or use molecular methods.
3. **Consult experts**: when possible, seek expert opinion on difficult identifications.
4. **Flag for review**: mark uncertain identifications in databases and collections for future review.
5. **Update when resolved**: when new evidence resolves the uncertainty, update the identification and document the change.

## Uncertainty in Different Contexts

Identification uncertainty varies by context:

- **Field identification**: rapid identification may have higher uncertainty; verification with herbarium specimens reduces uncertainty.
- **Herbarium curation**: specimens may be misidentified; annotations track revisions.
- **Database records**: occurrence records may have identification errors; data quality flags help.
- **Forensic work**: high-stakes identification requires multiple lines of evidence.
- **Conservation**: accurate identification is critical for conservation status assessment.

Uncertainty should always be communicated explicitly; it is better to report uncertainty than to give a false sense of confidence.

## Uncertainty and Taxonomic Instability

Taxonomic instability contributes to identification uncertainty:

- **Name changes**: names change as taxonomy is revised; databases must be updated.
- **Species boundaries**: taxonomists disagree on species limits; a specimen may fall within a species under one treatment but not another.
- **Hybridization**: hybrids and introgressed populations may not match either parent species cleanly.
- **Incomplete taxonomy**: new species may be undescribed; known species may be poorly characterized.

Uncertainty is inherent in taxonomy; it should be communicated explicitly and managed through careful documentation.

## Uncertainty and Scientific Communication

Uncertainty should be communicated explicitly:

- **Confidence levels**: high, medium, low confidence.
- **Alternative identifications**: list possible alternatives.
- **Character evidence**: note which characters support the identification.
- **Caveats**: note limitations and uncertainties.
- **Provisional identifications**: flag identifications requiring further study.

Honest communication of uncertainty is essential for scientific integrity; it prevents false confidence and enables further study.

## References

- Simpson, M. G. *Plant Systematics*. 3rd ed. Elsevier, 2019.
- Stace, C. A. *Plant Taxonomy and Biosystematics*. 5th ed. Cambridge University Press, 2019.
- Judd, W. S., et al. *Plant Systematics: A Phylogenetic Approach*. 4th ed. Sinauer Associates, 2015.
- Watson, L., and Dallwitz, M. J. *The Grass Genera of the World*. CABI Publishing, 2000.
- CBOL Plant Working Group. "A DNA barcode for land plants." *PNAS* 106(31): 12794–12797, 2009.
