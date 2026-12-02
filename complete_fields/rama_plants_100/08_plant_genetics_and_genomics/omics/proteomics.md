---
title: Proteomics in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: omics
topic: proteomics
document_type: method
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/omics/proteomics.md
---

Plant proteomics is the large-scale study of the proteome — all proteins present in a cell, tissue, or organism at a given time — using mass spectrometry (MS), protein separation, and bioinformatics. It complements genomics and transcriptomics by measuring the functional molecules themselves: protein abundance, post-translational modifications (PTMs), protein–protein interactions, and subcellular localization (Buchanan et al.; see `transcriptomics.md`, `multi_omics_integration.md`).

## Why proteomics matters

- **mRNA ≠ protein**: protein abundance correlates imperfectly with mRNA levels due to translational regulation, protein stability, and PTMs — proteomics captures the actual functional state.
- **PTMs**: phosphorylation, ubiquitination, glycosylation, acetylation, and others regulate protein activity — invisible to genomics/transcriptomics.
- **Protein complexes**: interactome mapping reveals signaling networks and metabolic pathways.
- **Stress and development**: proteomic changes reveal mechanisms of stress tolerance, development, and disease response.

## Mass spectrometry technology

- **LC-MS/MS**: proteins are digested to peptides (trypsin), separated by liquid chromatography, and analyzed by tandem mass spectrometry — the dominant plant proteomics platform.
- **MALDI-TOF**: matrix-assisted laser desorption/ionization — used for imaging mass spectrometry and simpler analyses.
- **Label-free quantification**: compares peptide intensities across samples — no labels needed.
- **Isobaric tagging**: TMT (tandem mass tags), iTRAQ — multiplex samples for relative quantification.
- **SILAC**: stable isotope labeling — limited in plants due to autotrophy but used in some systems.

## Proteomic workflows

- **Shotgun proteomics**: digest all proteins, sequence peptides by MS/MS, identify by database search — comprehensive but loses protein-protein context.
- **Targeted proteomics**: selected reaction monitoring (SRM/MRM) quantifies specific proteins/peptides — high sensitivity for known targets.
- **Top-down proteomics**: analyzes intact proteins — preserves PTM information but technically challenging.
- **Phosphoproteomics**: enriches phosphopeptides (TiO2, IMAC) to map phosphorylation sites — key for signaling studies.
- **Immunoprecipitation-MS**: pull down protein complexes to map interactomes.

## Plant-specific challenges

- **Dynamic range**: protein abundances span ~6 orders of magnitude — abundant photosynthetic proteins (RuBisCO) dominate; low-abundance regulatory proteins are hard to detect.
- **RuBisCO depletion**: RuBisCO constitutes ~50% of leaf soluble protein — depletion improves detection of minor proteins.
- **PTM complexity**: plants have diverse PTMs; comprehensive PTM mapping requires enrichment strategies.
- **Tissue heterogeneity**: organs contain many cell types — bulk proteomics averages them; single-cell proteomics is emerging.
- **Database dependence**: protein identification requires good genome annotation — non-model species need de novo transcriptome or genome sequences.

## Applications

- **Stress responses**: profiling proteome changes under drought, salt, heat, pathogen attack — identifies stress-responsive proteins and pathways.
- **Development**: tracking protein changes during seed germination, flowering, senescence.
- **Disease**: host–pathogen proteomics reveals infection mechanisms and resistance responses.
- **Metabolic engineering**: identifying bottlenecks and regulatory proteins in pathways.
- **Biotechnology**: characterizing transgene expression, protein quality, and unintended effects.
- **Phosphoproteomics**: mapping kinase signaling networks — e.g., MAPK cascades in defense, SnRK2 in ABA signaling.

## Data analysis

- **Database search**: Mascot, SEQUEST, MaxQuant against protein databases derived from genome annotation.
- **De novo sequencing**: for non-model species — peptide sequencing without database.
- **Quantification**: label-free (MaxLFQ), isobaric tags, spectral counting.
- **PTM analysis**: phosphosite localization, motif analysis, kinase-substrate prediction.
- **Pathway analysis**: GO enrichment, KEGG pathways, protein interaction networks.

## Model systems and resources

- ***Arabidopsis thaliana***: most studied; AtProteome database, PRIDE repository.
- **Rice, maize, wheat**: major crops with growing proteomic resources.
- **PRIDE/ProteomeXchange**: public data repositories.
- **Plant-specific databases**: PlantTFDB (transcription factors), PPDB (protein phosphorylation).

## Sample preparation: the decisive step

Proteomics success is determined before the mass spectrometer runs:

- **Protein extraction**: plant tissues are tough — cell walls require grinding in liquid nitrogen; phenolics and proteases must be inactivated (PVPP, protease inhibitors) or they degrade the proteome during extraction.
- **RuBisCO problem**: RuBisCO can constitute half of soluble leaf protein, drowning out low-abundance regulatory proteins. Depletion via polyethylene glycol precipitation or immunoaffinity removal is standard for leaf proteomics.
- **Fractionation**: separating organelles (chloroplast, mitochondria, nucleus) or protein classes (membrane vs. soluble) increases depth — organellar proteomics reveals compartment-specific responses.
- **Digestion**: trypsin is standard; missed cleavages and semi-tryptic peptides complicate database searches.

## Quantification strategies

- **Label-free**: compares peptide ion intensities across runs — cheapest, but requires careful run-order randomization and normalization; best for large studies.
- **Isobaric tags (TMT/iTRAQ)**: multiplex up to 18 samples per run with internal standards — higher throughput, but suffers from ratio compression (co-isolated interfering peptides underestimate fold changes).
- **DIA (data-independent acquisition)**: systematically fragments all peptides in windows — more reproducible than DDA for large cohorts; increasingly the default for plant proteomics.
- **Targeted (PRM/SRM)**: absolute quantification of specific proteins with spiked standards — gold standard for validating candidate proteins.

## Phosphoproteomics and signaling

Protein phosphorylation is the dominant regulatory mechanism in plant signaling, and phosphoproteomics maps it:

- **Enrichment**: phosphopeptides are rare (~1% of peptides) — titanium dioxide or immobilized metal affinity chromatography (IMAC) enrichment is required.
- **Site localization**: localization probability scores indicate confidence in phosphorylation site assignment — ambiguous sites should be filtered.
- **Kinase inference**: motif analysis and tools like KinasePhaser link phosphosites to candidate kinases — connecting phosphoproteomics to signaling pathways (MAPK cascades, SnRK2 in ABA signaling, CDPKs in calcium signaling).

## References

- Thelen, J.J. & McKersie, B.S. (2007). "Proteomic and genomic analyses of crop plants: soybean as a case study." In *Plant Genomics*.
- Catusia, J. & Conlon, M.A. (2013). "Plant protein phosphorylation: an update on current knowledge." *Journal of Proteomics* 88: 258–271.
- Phinney, B.S. et al. (2010). "Improving mass spectrometry based plant proteomics." *Phytochemistry* 71: 2068–2077.
- Armengaud, J. et al. (2014). "Plant proteomics: a technical guide." *Trends in Plant Science* 19: 248–256.
- Agrawal, G.K. et al. (2010). "Plant proteomics in the era of genomics." *Plant Physiology and Biochemistry* 48: 323–338.
