---
title: Knowledge Graph Entity Types — Definitions, Attributes, and Examples
corpus_id: plants
domain: 24_knowledge_graph
subdomain: entities
topic: entity_types
biological_scale: multi
geographic_scope: global
document_type: methodology
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/entities.md
---

# Entity Types

This document defines the principal entity classes used in the plants knowledge graph, gives each class attributes, instantiation rules, and worked examples drawn from the relationship records. The authoritative machine-readable vocabulary is `schema.md`; this file explains the *semantics* — what each class is meant to capture and how to decide which class a concept belongs to. Where the graph records a node only implicitly (as the subject or object of an assertion), this file supplies its formal definition.

## 1. How entity classes were chosen

The classification balances three goals:

1. **Coverage of the corpus's own domains.** Every domain folder (`01`–`23`) contributes entities: taxonomy contributes TAXON/CLADE, physiology contributes PROCESS/TRAIT/GENE, ecology contributes HABITAT/FAUNA, applied domains contribute CROP/PRODUCT/USE.
2. **Stable identity.** Each class maps to a naming convention (see `schema.md` §3) so that "the node for *Arabidopsis thaliana*" is unambiguous across hundreds of record files.
3. **Separation of concerns.** A pollinator is a FAUNA node, never a trait value; a habitat is a HABITAT node, distinct from a BIOME. Mixed typing is the most common source of graph-query bugs, so the boundaries below are strict.

## 2. Taxonomic entities

### 2.1 TAXON

A **taxon** is any named unit in the taxonomic hierarchy — kingdom, phylum/division, class, order, family, genus, species, or infraspecific rank. Every biological assertion in the graph ultimately anchors to a TAXON (or to a non-plant MICROBE/FAUNA/VIRUS partner).

**Attributes:**

- `rank`: the nomenclatural rank (e.g., `family`, `genus`, `species`).
- `accepted_name`: the name used by the corpus backbone (POWO for vascular plants, AlgaeBase-adjacent authorities for algae where needed, PPG I for ferns).
- `authority`: author citation where standard.
- `common_names`: vernacular names where unambiguous.
- `circumscription`: optional note on known circumscription problems (e.g., *Salix* with ~450–500 species, counts vary).

**Examples:**

- `taxon:Helianthus_annuus` — *Helianthus annuus* L., family Asteraceae, order Asterales. Global oilseed and ornamental crop; domesticated in North America.
- `taxon:Asteraceae` — the daisy family, among the largest angiosperm families (estimates ~1,600–1,900 genera and ~32,000–36,000 species depending on authority — hedge required).
- `taxon:Poaceae` — grasses, order Poales; includes most cereal crops.
- `taxon:Sequoiadendron_giganteum` — giant sequoia; monotypic genus in Cupressaceae.

**Instantiation rules:**

- Species-level nodes are created only for taxa that carry at least one assertion in the graph. There is no attempt at exhaustiveness.
- Higher taxa (family, order) are created whenever a relationship is asserted at that level (e.g., "C4 photosynthesis occurs in Poaceae").
- Synonyms never create duplicate TAXON nodes; they are `SYNONYM_OF` edges or `HAS_SYNONYM` attributes.

### 2.2 CLADE

A **clade** is a monophyletic group named in the phylogenetic literature that does not correspond to a formal Linnaean rank — e.g., "core eudicots", "commelinids", "gymnosperms sensu lato". CLADE nodes exist because many important botanical statements are phylogenetic rather than taxonomic ("all commelinids have ..." is meaningful even though Commelinids is not a rank).

**Attributes:** `definition` (the node set), `monophyly_status` (usually `monophyletic`), `backbone_source` (e.g., APG IV, PPG I, oneKP/fossil-calibrated trees).

**Examples:** `clade:core_eudicots`, `clade:commelinids` (Poales + Zingiberales + Commelinales), `clade:rosids`, `clade:asterids`, `clade:monocots`, `clade:ferns_sensu_lato`.

**Rule:** A CLADE must be demonstrably monophyletic under the corpus backbone; paraphyletic convenience groupings (e.g., "gymnosperms" if rendered paraphyletic relative to angiosperms) are recorded with `monophyly_status: paraphyletic` and used only where the literature does so.

### 2.3 SPECIMEN

A **specimen** is a physical or digitized individual used as evidence anchor — a herbarium sheet, living accession, or genomic isolate. SPECIMEN nodes are optional and used primarily to make conservation and provenance claims checkable ("IUCN assessment based on population counts from specimens at ..."). Most records will never need them.

## 3. Biological entities

### 3.1 GENE and PROTEIN

**GENE** nodes are genetic loci identified by symbol or standard name: *FT* (FLOWERING LOCUS T), *CO* (CONSTANS), *PHYB* (phytochrome B), *rbcL* (RuBisCO large subunit), *Actin* family members, miRNAs (e.g., miR156). **PROTEIN** nodes are gene products or functional complexes (RuBisCO holoenzyme, photosystem II, nitrate reductase) and may carry `PERFORMS_PROCESS` edges even when no single GENE is asserted.

**Attributes:** `symbol`, `full_name`, `genome` (nuclear/chloroplast/mitochondrial where known), `model_organism_context` (orthologs across species are the same node with `ortholog_in` qualifiers, not separate nodes — a deliberate simplification noted in schema §8).

**Examples:** `gene:FT` — the mobile florigen whose protein product moves through phloem to the shoot apex; `protein:RuBisCO`; `gene:PIF4` — phytochrome-interacting factor central to thermomorphogenesis.

### 3.2 HORMONE and SIGNAL

**HORMONE/SIGNAL** nodes cover phytohormones (auxin/IAA, gibberellins, cytokinins, abscisic acid/ABA, ethylene, jasmonates, salicylic acid, strigolactones, brassinosteroids) and key secondary signals (florigen is FT protein; systemin; glutathione as redox signal). These are distinct from TRAIT because they are mobile causal agents, not character states.

**Examples:** `signal:auxin` — polar transport via PIN efflux carriers pattern organs; `hormone:gibberellin`; `signal:strigolactone` — both endogenous hormone and rhizosphere signal to AM fungi and *Striga* parasitic weeds.

### 3.3 ORGAN / STRUCTURE

**STRUCTURE** nodes are anatomical or developmental units, including inducible ones: stomata, trichomes, root hairs, haustoria, arbuscules, tendrils, leaf sheaths, flowers (as organs), fruits, seeds, tubers. Structures are the natural object of `HAS_TRAIT` (stomatal density) and `PART_OF_PROCESS` (arbuscule in nutrient exchange).

**Examples:** `structure:stomata`, `structure:haustorium` (parasite attachment organ), `structure:trichome`, `structure:mucilage_cells` (carnivorous trap mucilage).

### 3.4 MICROBE, FAUNA, VIRUS

These classes hold **non-plant partners**. They are first-class nodes because ecological relationships (pollination, symbiosis, herbivory, disease) require them, but their attributes are deliberately thin — the corpus is about plants; microbes/fauna matter only as interaction partners.

- **MICROBE:** fungi (mycorrhizal *Glomus*, orchid mycorrhizae, pathogens), bacteria (*Rhizobium*, *Agrobacterium*), oomycetes (*Phytophthora* — flagged as stramenopile, NOT fungus, per charter terminology policy), actinobacteria (Frankia).
- **FAUNA:** pollinators (bees, bats, moths, birds), seed dispersers (birds, mammals, ants), herbivores (insects, mammals, molluscs).
- **VIRUS:** plant viruses (TMV, geminiviruses, potyviruses).

**Attributes:** `kingdom` (for microbes: Fungi/Bacteria/Stramenopiles; for fauna: Animalia phylum where relevant), `interaction_roles` (list of roles this partner plays).

**Examples:** `microbe:Rhizobium_leguminosarum` — rhizobial symbiont of many legumes; `fauna:Xylocopa` — carpenter bees, buzz-pollinators; `microbe:Phytophthora_infestans` — oomycete causing potato late blight; `virus:TMV` — tobacco mosaic virus.

## 4. Ecological entities

### 4.1 HABITAT and BIOME

**HABITAT** is a fine-grained environmental setting — "tropical rainforest understory", "serpentine seeps", "alpine fell-field", "intertidal mudflat". **BIOME/VEGETATION** is a named, mapped vegetation–climate unit — "tropical rainforest", "Mediterranean scrubland", "temperate grassland", "taiga". The distinction matters for queries: a species `GROWS_IN` a HABITAT that `PART_OF` a BIOME.

**Attributes:** `climate` (for biomes: temperature/precipitation envelope), `latitude_band`, `soil` (for habitats: edaphic constraints like serpentine, laterite, peat), `cross_reference` (to `biome_vegetation_catalogue.md` entries).

**Examples:** `habitat:serpentine_soils` — edaphically extreme, high-Mg/low-Ca, drives endemic radiations (e.g., California *Streptanthus*); `biome:mediterranean_scrubland`; `habitat:cloud_forest` — tropical montane forest with persistent cloud immersion driving epiphyte abundance.

### 4.2 PROCESS

**PROCESS** nodes are the verbs of plant biology at every scale: photosynthesis, respiration, transpiration, vernalization, photoperiodism, nitrogen fixation, pollination, seed dispersal, germination, senescence, and ecosystem processes (primary production, nutrient cycling, succession, fire regimes).

**Attributes:** `scale` (molecular→ecosystem), `definition`, `corpus_reference` (doc that defines it, e.g., `07_plant_physiology/photosynthesis_overview.md`).

**Examples:** `process:C3_photosynthesis`, `process:nitrogen_fixation`, `process:vernalization`, `process:cauliflory` (the developmental pattern enabling trunk flowering).

### 4.3 TRAIT

**TRAIT** nodes are characters that vary across taxa or structures: photosynthetic pathway (C3/C4/CAM), ploidy level, leaf habit (evergreen/deciduous), growth form (tree/shrub/herb/liana), flower color, mating system (self-compatibility), seed dormancy type, wood density, specific leaf area. Quantitative traits link to `trait_glossary_dataset.md` for units.

**Attributes:** `type` (categorical/quantitative), `unit` (where quantitative), `definition_source`.

**Examples:** `trait:photosynthesis_type`, `trait:ploidy_level`, `trait:wood_density`, `trait:seed_dormancy`, `trait:mating_system`.

## 5. Scientific entities

### 5.1 STUDY and METHOD

**STUDY** nodes anchor evidence: named papers, experiments, monographs, or database snapshots (POWO extraction dated 2026-11). They exist so that an assertion's `Source:` field can resolve to a first-class node when needed, and so `EVIDENCES` edges can aggregate support.

**METHOD** nodes name analytical techniques: RNA-seq, comparative transcriptomics, phylogenomics, herbarium specimen digitization, eddy covariance, controlled-environment phenotyping. Used sparingly — mostly inside study records rather than as standalone assertions.

**Examples:** `study:APG_IV_2016`, `study:PPG_I_2016`, `study:Arabidopsis_1001_genomes` (the 1001 Genomes panel for *A. thaliana*), `method:RNA_seq`, `method:herbarium_digitization`.

## 6. Applied entities

### 6.1 CROP, PRODUCT, USE, PLACE

- **CROP** — a plant taxon (or infraspecific group) under deliberate cultivation. A CROP node may be the same TAXON as its wild relative or a distinct cultivar-level node. Links: `CULTIVATED_AS`, `DOMESTICATED_FROM`, `PRODUCES`.
- **PRODUCT** — the harvested or derived material: grain, biomass, essential oil, latex, timber, fiber, pharmaceutical precursor. `PRODUCES` edges run taxon→product.
- **USE** — the purpose category: food, forage, fiber, medicine, biofuel, ornamental, industrial. `USED_FOR` edges run taxon/product→use and MUST carry an `evidence_level` qualifier distinguishing `traditional_use`, `preclinical`, `clinical`, and `established_agronomic` — the corpus rule that these are never conflated.
- **PLACE** — geographic locations used by `DISTRIBUTED_IN`/`INVASIVE_IN`/`ORIGIN_OF`: regions, countries, named biodiversity hotspots.

**Examples:** `crop:Zea_mays` (maize), `product:grain`, `use:food`, `use:medicine` with qualifier `evidence_level=traditional_use` for e.g. *Artemisia annua*→antimalarial until clinical trials elevated it; `place:Fertile_Crescent` (wheat/barley domestication region); `place:Cape_Floristic_Region`.

## 7. Meta entities

**CORPUS_DOC** nodes represent corpus documents themselves, enabling "which doc defines X?" traversal. **CONCEPT** nodes are residual terms without a dedicated class (e.g., "polyploidy" as a phenomenon vs. `trait:ploidy_level` as a measurable trait). The guidance is: if a term can carry attributes and participate in typed relationships, make it a real entity; if it is only a label, make it a CONCEPT.

## 8. Deliberate simplifications and limitations

Documenting these keeps the graph honest:

1. **Ortholog collapse.** A GENE node for *FT* represents the *FT*-like gene family across species; species-specific behavior is recorded in qualifiers and `EXPRESSED_IN`/`REGULATES` edges, not by duplicating nodes per species. A future version may introduce ortholog subnodes.
2. **Interaction flattening.** Pollination, herbivory, and disease are binary edges with qualifiers, not n-ary interaction events. Complex interaction webs are reconstructed by query, not stored as events.
3. **Temporal stasis.** Assertions have no built-in time axis; historical vs. current range is expressed via qualifiers and `last_reviewed` dates. Rapidly changing facts (cultivated area, IUCN status) carry explicit "as of" qualifiers.
4. **No exhaustive species coverage.** The graph is a curated knowledge spine, not a species database — POWO/GBIF remain the exhaustive layers.

## 9. Worked instantiation example

The cluster "sunflower domestication and use" instantiates as:

- TAXON `taxon:Helianthus_annuus` (accepted name per POWO)
- CROP `crop:Helianthus_annuus_oilseed` → `CULTIVATED_AS` link, `DOMESTICATED_FROM` → wild *H. annuus* populations of central North America
- PRODUCT `product:sunflower_oil` → `PRODUCES` from seeds; `USED_FOR` → `use:food` (oil, confection), `use:industrial` (biodiesel feedstock) with `evidence_level=established_agronomic`
- PLACE `place:North_American_Plains` for wild range and domestication origin
- TRAIT `trait:oil_content` (quantitative, % seed mass, reference `trait_glossary_dataset.md`)

The full assertion set for this cluster lives in `relationship_records/sunflower_asteraceae.md`.

## References

- Angiosperm Phylogeny Group. 2016. APG IV. *Botanical Journal of the Linnean Society* 181:1–20.
- Christenhusz et al. (PPG I). 2011/2016. *A Linear Sequence of Extant Families and Genera of Ferns and Lycophytes*. *Phytotaxa* 19; *Journal of Systematics and Evolution* 54:563–603.
- Kew Science. *Plants of the World Online*. https://powo.science.kew.org
- The Characteristic Function Group. 2020. The Open Biological and Biomedical Ontologies. *Database* 2020:baaa057.
- Stevens, P.F. Angiosperm Phylogeny Website. http://www.mobot.org/MOBOT/research/APweb/ (topology of APG IV).
