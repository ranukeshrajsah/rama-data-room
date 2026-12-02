---
title: "Microbiology Master Corpus (MMC) — Design Specification"
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/00_CORPUS_CHARTER/SPECIFICATION.md
document_type: document
last_reviewed: 2026-11-29
part_i_foundations_01_div_1_3: "d1 Foundations of microbiology (scope, diversity, habitats, branches, microbe–macrobe relations); d2 History (Leeuwenhoek→spontaneous generation→germ theory→pure culture→virology→antibiotics→molecular→genomics); d3 Fundamental concepts (cell theory, growth, inheritance, metabolism, adaptation, evolution, host relations, communities, biotech)."
part_iii_bacteriology_03_div_6_8: "d6 Bacterial diversity (domains, Gram+/-, Proteobacteria, Firmicutes/Bacillota, Actinomycetota, Cyanobacteria, Spirochaetes, Chlamydiae, Bacteroidota, Mycoplasmas, uncultured); d7 Bacterial structure/physiology (cell wall, membrane, nucleoid, ribosomes, capsule, flagella, pili, endospores, division, growth); d8 Bacterial genetics (chromosome, plasmids, operons, regulation, replication, mutation/repair, transformation/transduction/conjugation, MGEs, CRISPR)."
part_iv_archaea_04_div_9_10: "d9 Archaeal diversity (Euryarchaeota, Thermoproteota, Asgard, methanogens, halophiles, thermophiles); d10 Archaeal cell biology (ether lipids, S-layer, chromosomes, transcription/translation, methanogenesis, extremophile adaptations)."
part_v_virology_05_div_11_13: "d11 General virology (architecture, capsids/envelopes, genomes, classification, replication, entry/release, host interactions, evolution, ecology); d12 Viral diversity (DNA/RNA, retro, phages, plant/animal/human, giant viruses, satellites, viroids, prions); d13 Viral genetics/evolution/pathogenesis (quasispecies, reassortment, immune evasion, latency, oncoge"
---
# Microbiology Master Corpus (MMC) — Design Specification

Canonical name: `Microbiology_Master_Corpus`. Covers all microorganisms: bacteria, archaea, viruses, fungi, protozoa, microalgae, microbial eukaryotes, communities/microbiomes — molecular mechanisms to planetary ecology.

## Structure

30 parts mapped to folders `01_`–`26_` (content), `27_REFERENCE_ENCYCLOPEDIAS`, `28_CASE_STUDIES_RESEARCH_ARCHIVES`, `29_INTERDISCIPLINARY_FOUNDATIONS`, `30_KNOWLEDGE_GRAPH`, `31_DATASETS_BENCHMARKS`, `32_RESEARCH_PAPERS_REFERENCES`, `33_GLOSSARIES_DICTIONARIES`, `34_VISUAL_ATLAS`, `99_CORPUS_GOVERNANCE`. Charter docs in `00_CORPUS_CHARTER/`.

Chapter files: `CH###_TOPIC.md`, globally unique numbers, `domain_id: MMC-<PART>-<CH>` (PART = two-digit part/folder number, CH = chapter number).

Target: ~500,000 words, ~150 chapters (~3,000–4,200 words each).

## Chapter format (mandatory)

```markdown
---
domain_id: MMC-<PART>-<CH3>
title: <title>
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: <agent>
keywords: [kw1, kw2]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
---
# <Title>
## Abstract
## Keywords
## 1. ... numbered sections ...
## N. Conclusion / Synthesis
## Cross-References
- Chapter N (Title; MMC-XX-NNN)
## References / Further Reading
```

Evidence labels `[ESTABLISHED]`, `[EMERGING]`, `[HYPOTHESIS]`, `[CONTESTED]`, `[HISTORICAL]` inline on non-trivial claims. Distinguish established science from speculation; clinical claims need appropriate evidence framing; taxonomy must use accepted names + note revisions/synonyms. Include real mechanisms, math where apt (growth kinetics, epidemiology models, thermodynamics), methods/protocols, comparisons, limitations, open questions. Cite real verifiable sources (NCBI/ICTV/LPSN/GTDB, textbooks, primary papers) — never fabricate.

![Monod growth with substrate depletion μ=μmax·S/(Ks+S)](assets/monod.png) <!-- asset:microbiology_full-monod.png -->

![Bacterial growth curve: lag→log→stationary→death](assets/growth_curve.png) <!-- asset:microbiology_full-growth_curve.png -->

## Division map (78 divisions — write ONLY your assigned divisions)

**Part I Foundations (01_, div 1-3):** d1 Foundations of microbiology (scope, diversity, habitats, branches, microbe–macrobe relations); d2 History (Leeuwenhoek→spontaneous generation→germ theory→pure culture→virology→antibiotics→molecular→genomics); d3 Fundamental concepts (cell theory, growth, inheritance, metabolism, adaptation, evolution, host relations, communities, biotech).

**Part II Diversity/Taxonomy (02_, div 4-5):** d4 Taxonomy/systematics/nomenclature (species concepts, ID, phylogenetics, molecular+genomic+polyphasic taxonomy, databases); d5 Evolution/phylogeny (LUCA, HGT, endosymbiosis, molecular clocks, phylogenomics, speciation, ancient life).

**Part III Bacteriology (03_, div 6-8):** d6 Bacterial diversity (domains, Gram+/-, Proteobacteria, Firmicutes/Bacillota, Actinomycetota, Cyanobacteria, Spirochaetes, Chlamydiae, Bacteroidota, Mycoplasmas, uncultured); d7 Bacterial structure/physiology (cell wall, membrane, nucleoid, ribosomes, capsule, flagella, pili, endospores, division, growth); d8 Bacterial genetics (chromosome, plasmids, operons, regulation, replication, mutation/repair, transformation/transduction/conjugation, MGEs, CRISPR).

**Part IV Archaea (04_, div 9-10):** d9 Archaeal diversity (Euryarchaeota, Thermoproteota, Asgard, methanogens, halophiles, thermophiles); d10 Archaeal cell biology (ether lipids, S-layer, chromosomes, transcription/translation, methanogenesis, extremophile adaptations).

**Part V Virology (05_, div 11-13):** d11 General virology (architecture, capsids/envelopes, genomes, classification, replication, entry/release, host interactions, evolution, ecology); d12 Viral diversity (DNA/RNA, retro, phages, plant/animal/human, giant viruses, satellites, viroids, prions); d13 Viral genetics/evolution/pathogenesis (quasispecies, reassortment, immune evasion, latency, oncogenesis, emerging diseases, host switching).

**Part VI Mycology (06_, div 14-15):** d14 Fungal diversity (systematics, yeasts, molds, dimorphic, phylogeny, nomenclature); d15 Fungal cell biology/physiology/genetics (cell walls, hyphae/mycelia, reproduction, metabolism, regulation, development, stress).

**Part VII Protozoology (07_, div 16-17):** d16 Protozoan diversity (amoeboid, flagellates, ciliates, apicomplexans, parasites, ecology); d17 Protozoan biology (organization, locomotion, feeding, osmoregulation, reproduction, encystment, life cycles, pathogenesis).

**Part VIII Microalgae (08_, div 18):** d18 Microalgal diversity/biology (diatoms, dinoflagellates, greens, cryptophytes, euglenoids, haptophytes, cyanobacteria distinction, HABs).

**Part IX Cell Biology (09_, div 19-20):** d19 Microbial cell structure (prokaryotic/eukaryotic, compartments, envelopes, cytoskeleton, ribosomes, inclusions, comparative); d20 Cellular processes (growth/division, differentiation, sporulation, motility/chemotaxis, signaling, stress, secretion, transport, death).

**Part X Metabolism (10_, div 21-22):** d21 Nutrition/energy metabolism (classifications, C/N/S/P, O2 reqs, respiration, fermentation, photosynthesis, chemolithotrophy, energy conservation); d22 Biochemical pathways (glycolysis, PPP, ED, TCA, ETC, ATP synth, N-fixation, C-fixation, methanogenesis, S redox, lipid/amino-acid metabolism, biosynthesis/degradation).

**Part XI Genetics/Genomics (11_, div 23-25):** d23 Molecular genetics (replication/repair, transcription/translation, expression, regulation, epigenetics, mutation, recombination, HGT, MGEs, evolution); d24 Genomics/comparative (sequencing, annotation, pangenomes, core/accessory, metagenomics/transcriptomics/proteomics/metabolomics, functional genomics, evolution); d25 Systems biology (modeling, metabolic/regulatory/PPI networks, FBA, constraint-based, multi-omics, synthetic/predictive).

**Part XII Ecology/Biogeochem (12_, div 26-27):** d26 Microbial ecology (habitats, population/community ecology, diversity, assembly, succession, niches, selection, biodiversity); d27 Biogeochemistry (C/N/S/P/Fe/CH4 cycles, mineral transforms, weathering, elemental transforms, global processes).

**Part XIII Interactions (13_, div 28-29):** d28 Interactions (mutualism, commensalism, parasitism, predation, competition, amensalism, syntrophy, cross-feeding, quorum sensing, chemical comms, warfare, phage-microbe); d29 Biofilms/communities (EPS, architecture, QS, attachment, development, physiology, resistance/tolerance, consortia, multispecies, control).

**Part XIV Microbiomes (14_, div 30-32):** d30 Human microbiome (gut, oral, skin, respiratory, urogenital, development, diversity, interactions, metabolites, dysbiosis); d31 Animal/plant microbiomes (rumen, aquatic animals, rhizosphere, phyllosphere, endophytes, mycorrhizae, engineering, adaptation); d32 Environmental/built microbiomes (soil, marine, freshwater, atmospheric, sediment, extreme, indoor, hospital, monitoring).

**Part XV Medical (15_, div 33-36):** d33 Medical bacteriology (pathogens, virulence, toxins, adhesion/invasion, intracellular, mechanisms, ID, treatment, prevention); d34 Medical virology (human viruses, transmission, pathogenesis, diagnosis, antivirals, vaccines, surveillance, emerging, persistent/latent); d35 Medical mycology/parasitology (fungal pathogens, opportunistic, superficial/systemic mycoses, protozoan diseases, life cycles, diagnosis); d36 Clinical microbiology/diagnostics (specimens, microscopy/staining, culture, biochem ID, molecular, immunoassays, AST, quality, interpretation).

**Part XVI Immunology (16_, div 37-38):** d37 Innate/adaptive defense (barriers, innate, PRRs, inflammation, phagocytosis, complement, antibodies, T/B cells, memory); d38 Host-pathogen immunology (evasion, modulation, persistence, immunopathology, susceptibility, immunity per pathogen type, vaccination).

**Part XVII Food (17_, div 39-40):** d39 Foodborne microbiology/safety (bacterial/viral/parasitic pathogens, spoilage, contamination, toxins, surveillance, testing, HACCP, preservation); d40 Fermentation/food biotech (lactic/alcoholic/acetic, dairy, bread, vegetables, meat/fish, beverages, starters, probiotics, process control).

**Part XVIII Agricultural/Plant (18_, div 41-42):** d41 Soil/agricultural (diversity, fertility, nutrient cycling, N-fixers, P-solubilizers, mycorrhizae, rhizosphere, biofertilizers, sustainable mgmt); d42 Plant pathology (bacterial/viral/fungal diseases, phytoplasmas, plant immunity, infection, epidemiology, biocontrol, PGPM, microbiome mgmt).

**Part XIX Veterinary (19_, div 43-44):** d43 Veterinary pathogens (bacterial/viral/fungal/protozoan animal diseases, zoonoses, livestock, companion, aquatic, wildlife, diagnostics); d44 Veterinary epidemiology/health (transmission, herd/flock epi, surveillance, antimicrobial use, vaccines, biosecurity, One Health, zoonotic risk, microbiome health, public health).

**Part XX Industrial/Pharma (20_, div 45-47):** d45 Industrial microbiology (strains, fermentation tech, bioreactors, enzymes, organic/amino acids, alcohol, biopolymers, biomass, optimization); d46 Pharmaceutical/biotech (antibiotic discovery/production, vaccines, recombinant proteins, expression systems, biologics, drug discovery, QC, platforms, testing); d47 Synthetic biology/microbial engineering (circuits, engineered systems, genome editing, metabolic engineering, synthetic chromosomes, chassis, directed evolution, consortia, biomanufacturing, design/control).

**Part XXI Environmental/Water (21_, div 48-50):** d48 Aquatic/marine (freshwater, marine, ecology, bacteria/archaea, viruses, hydrothermal vents, deep sea, food webs, blooms, health); d49 Wastewater/treatment (activated sludge, anaerobic digestion, BNR, nitrification/denitrification, pollutant degradation, drinking water, pathogens, biofiltration, monitoring); d50 Bioremediation/env biotech (hydrocarbon, heavy metals, organics, bioremediation, phytoremediation, biosorption, mine drainage, plastics, bioaugmentation, restoration).

**Part XXII Methods (22_, div 51-54):** d51 Microscopy/imaging (bright/dark-field, phase-contrast, fluorescence, confocal, EM, cryo-EM, AFM, live-cell, analysis); d52 Cultivation/isolation (media, pure culture, aerobic/anaerobic, selective/differential, enrichment, unculturable, continuous, chemostats, growth measurement); d53 Molecular/biochem methods (DNA/RNA extraction, PCR/qPCR/dPCR, sequencing, electrophoresis, hybridization, protein analysis, enzyme assays, MS, chromatography); d54 Experimental design/analytical (controls, replication, sampling, quantification, colony counting, viability, growth curves, AST, statistics, reproducibility).

**Part XXIII Bioinformatics (23_, div 55-56):** d55 Sequence/genome analysis (alignment, assembly, annotation, comparative, phylogenetics, functional annotation, metagenomic classification, strain ID, variants, quality); d56 Omics/computational systems (metagenomics, metatranscriptomics, metaproteomics, metabolomics, multi-omics, networks, metabolic modeling, comp ecology, pop genomics, AI in microbiology).

**Part XXIV Epidemiology (24_, div 57-58):** d57 Infectious disease epi (transmission, dynamics, R0/Re, outbreaks, contact tracing, surveillance, emergence, spatial, molecular epi, phylodynamics); d58 AMR/public health (resistance mechanisms, genes, HGT, MDR, stewardship, surveillance, HAIs, global patterns, interventions, One Health).

**Part XXV Biosafety (25_, div 59-60):** d59 Biosafety/risk (hazards, risk assessment/mitigation, containment, BSLs, safety cabinets, PPE, decontamination, waste, safety mgmt); d60 Biosecurity/ethics/governance (biosecurity, responsible research, dual-use, governance, oversight, stewardship, ethics, regulation, incidents, standards).

**Part XXVI Emerging (26_, div 61-62):** d61 Extremophiles/astrobiology (thermo/hyperthermo/psychro/acid/alkali/halo/baro/radiation-resistant, subsurface, astrobiology/habitability); d62 Advanced/emerging (dark matter, single-cell, spatial omics, evolution experiments, community engineering, phage therapy, microbiome therapeutics, nanotech, artificial ecosystems, climate).

**Part XXVII Reference encyclopedias (27_):** organism profiles, species/strain registry, structures, genes/molecular systems, metabolism/pathways, diseases/pathogens, methods, products/applications, habitats, terminology — structured records per entity types.

**Part XXVIII Archives (28_, div 63-67):** foundational discoveries, major experiments, disease/outbreak case studies, industrial/environmental case studies, researcher/institution archive.

**Part XXIX Interdisciplinary (29_, div 68-72):** microbial chemistry/biochem, physics/physical biology, math/statistical microbiology, links to other life sciences, links to technology.

**Part XXX Governance (99_, div 73-78):** unified taxonomy, microbial knowledge graph, evidence/source management, metadata/identifiers (NCBI TaxID, GenBank, RefSeq, UniProt, KEGG, LPSN, GTDB, ICTV, MycoBank, BacDive, SILVA accessions), QA, maintenance.

## Knowledge graph

Entities: Organism, Species, Strain, Taxon, Genome, Gene, Protein, RNA, Enzyme, Metabolite, Pathway, CellStructure, BiologicalProcess, Disease, Host, Habitat, Community, Microbiome, Method, Experiment, Dataset, Paper, Researcher, Institution, Product, Technology, EnvironmentalProcess.
Relations: is_a, part_of, belongs_to_taxon, has_strain, has_genome, encodes, expresses, regulates, catalyzes, participates_in, produces, consumes, infects, colonizes, interacts_with, competes_with, cooperates_with, transmits_to, inhabits, associated_with, causes, resists, evolves_from, identified_by, studied_in, supported_by, contradicted_by.

## Source policy

Tier1: primary papers, genome/sequence records, taxonomic descriptions, nomenclature publications, surveillance data, standards. Tier2: reviews, textbooks, monographs. Tier3: institute/society publications, database docs, agencies. Tier4: specialist commentary. Evidence type must match claim type (taxonomy vs clinical vs ecological). Use NCBI/ICTV/LPSN/GTDB/BacDive/SILVA/MycoBank/IndexFungorum identifiers where relevant; names change — record synonyms and taxonomic history.
