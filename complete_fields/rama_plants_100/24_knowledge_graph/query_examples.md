---
title: Knowledge Graph Query Examples — Worked Traversals
corpus_id: plants
domain: 24_knowledge_graph
subdomain: query_examples
topic: kg_queries
biological_scale: multi
geographic_scope: global
document_type: methodology
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see schema.md and relationship_records/
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/query_examples.md
---

# Query Examples

This document provides worked examples of the query patterns supported by the plants knowledge graph (see `schema.md` §7). Each example gives the question in plain English, the traversal pattern, the expected result set drawn from `relationship_records/`, and the supporting assertion IDs so a reader can verify the answer against source files. These examples are written as pseudo-queries that any triple-store implementation could express.

## 1. Taxonomic placement queries

### Q1.1 — "What family and order contain the genus *Drosera*?"

**Pattern:** forward `BELONGS_TO` chain from genus node.

- `taxon:Drosera` —BELONGS_TO→ `taxon:Droseraceae` (family)
- `taxon:Droseraceae` —BELONGS_TO→ `order:Caryophyllales`

**Answer:** *Drosera* → Droseraceae → Caryophyllales (APG IV). Evidence: `sundew_nutrient_capture.md` R-drosera-09 records the convergent-carnivory context in Caryophyllales; Droseraceae placement per POWO/APG IV.

### Q1.2 — "Which families are in order Ericales?"

**Pattern:** reverse `BELONGS_TO` — all taxa with an edge to `order:Ericales`.

**Answer (from records):** Sarraceniaceae (via `sarracenia_fluid_digest.md` R-sarracenia-02); Ericaceae (implied by ericoid mycorrhiza records in `mycorrhiza_nutrient_uptake.md` R-myc-04). A production query would join against the full family catalogue (`25_datasets_and_catalogues/major_plant_families_catalogue.md`) for the complete APG IV Ericales family list.

### Q1.3 — "Is *Cuscuta* a member of Convolvulaceae?"

**Pattern:** single-edge check.

**Answer:** Yes — `taxon:Cuscuta` BELONGS_TO `family:Convolvulaceae` (`parasitic_dodder.md` R-dodder-01), with the note that *Cuscuta* is nested within the bindweed family and lost leaves/roots.

## 2. Trait-join queries

### Q2.1 — "Which plants have cauliflorous flowers AND bat pollination?"

**Pattern:** intersect reverse `POLLINATED_BY` (object = bats) with forward `HAS_TRAIT` (trait = cauliflory).

From `coevolution_pollinator_syndrome.md` R-coev-06, bat-pollinated flowers are "often cauliflorous" with examples including banyan (*Ficus* spp.), cacao (*Theobroma cacao*), and some palms. The graph currently records the syndrome-level link; species-level cauliflory assertions would join via *Ficus* records (`fig_wasp_pollination.md`) and crop records.

**Answer:** *Ficus* species (banyan-type figs), *Theobroma cacao* (cacao — a Sterculiaceae/Malvaceae s.l. crop), and various palm species — all bat-pollinated with trunk/cauliflorous flowering. Confidence: medium — the graph encodes the syndrome, not an exhaustive species list.

### Q2.2 — "Which crops are both C4 and major global staples?"

**Pattern:** `HAS_TRAIT`(photosynthesis_type = C4) ∩ `USED_FOR`(use = food) ∩ `CULTIVATED_AS`(crop).

**Answer:** Maize (*Zea mays*), sorghum (*Sorghum bicolor*), sugarcane (*Saccharum officinarum*) — all recorded in `c4_photosynthesis_grasses.md` R-c4-08–10 with C4 traits and in `crop_species_catalogue.md`. Also millet crops (*Pennisetum glaucum*, *Eleusine coracana*) which are C4 but not individually recorded as files.

### Q2.3 — "Which carnivorous plants use passive pitfall traps vs. active snap traps?"

**Pattern:** filter `HAS_TRAIT`(trait:carnivory subtype) across records.

- **Passive pitfall:** *Sarracenia* (`sarracenia_fluid_digest.md`), *Nepenthes* (`nepenthes_digestion.md`), bromeliad tanks (`bromeliad_tank_nutrient.md` — facultative).
- **Active glue trap:** *Drosera* sundews (`sundew_nutrient_capture.md`) — mucilage + slow tentacle movement.
- **Active snap trap:** *Dionaea muscipula* (`venus_flytrap_action_potential.md`) — action-potential closure.

**Answer:** The graph distinguishes trap mechanics via `HAS_TRAIT` and `PERFORMS_PROCESS` edges on `structure:` nodes; a query on `trait:carnivory` subtypes returns this partition.

### Q2.4 — "Which plants fix nitrogen biologically?"

**Pattern:** reverse `PERFORMS_PROCESS` on `process:biological_nitrogen_fixation`, restricted to plant subjects.

**Answer:** Legumes (Fabaceae) via rhizobial symbiosis (`legume_rhizobium.md` R-legume-02, R-legume-05); actinorhizal plants (*Alnus*, *Casuarina*, *Myrica* — R-legume-17); cyanobacterial associations in cycads, *Gunnera*, *Azolla* (R-legume-17). Non-legume fixers are flagged as independent convergent lineages.

## 3. Multi-scale path queries

### Q3.1 — "Trace photosynthesis from gene to ecosystem"

**Pattern:** `ENCODES`/`REGULATES` chain upward + `PART_OF_PROCESS`/`PERFORMS_PROCESS` links.

Example path through the records:

1. `gene:rbcL` (RuBisCO large subunit, plastid genome) — `chloroplast_endosymbiosis.md` R-endo-05
2. `protein:RuBisCO` — `PERFORMS_PROCESS` → `process:Calvin_cycle` — `c4_photosynthesis_grasses.md` R-c4-04 context
3. `structure:chloroplast` — `PERFORMS_PROCESS` → `process:photosynthesis` — `chloroplast_endosymbiosis.md` R-endo-07
4. `taxon:plants` — `PERFORMS_PROCESS` → `process:primary_production` (ecosystem level, implied by `oak_forest_ecosystem.md` R-oak-06 carbon sequestration and `seagrass_meadow.md` R-seagrass-09)

**Answer:** Gene (*rbcL*) → protein (RuBisCO) → organelle (chloroplast) → cell/organ → organism → ecosystem process (primary production, carbon storage). The graph links molecular and ecosystem scales through shared PROCESS nodes.

### Q3.2 — "Trace flowering time from environment to gene to protein"

**Pattern:** environmental `REGULATES` → gene network → mobile signal → apex identity.

Path through `photoperiod_flowering_gene.md` and `arabidopsis_flowering_time.md`:

1. `process:photoperiodism` —REGULATES→ `process:flowering_time` (R-araft-01)
2. `gene:GI` —REGULATES→ `gene:CO` (R-araft-12)
3. `gene:CO` —REGULATES→ `gene:FT` (R-araft-05)
4. `gene:FT` —ENCODES→ `protein:FT_protein` (R-araft-06)
5. `protein:FT_protein` —PERFORMS_PROCESS→ `process:long_distance_flowering_signal` (R-araft-07)
6. `protein:FT_protein` at apex —REGULATES→ `gene:FD` → floral transition (R-photo-10, R-araft-13)

**Answer:** Day length → circadian clock (GI) → CO → FT transcription → FT protein (florigen) → phloem transport → shoot apex → FD complex → floral meristem identity. Vernalization path parallels via `vernalization_epigenetics.md`: cold → VIN3 → Polycomb silencing of FLC → de-repression of FT.

### Q3.3 — "How does a nutrient-poor habitat select for carnivory?"

**Pattern:** habitat constraint → nutrient limitation → trait benefit → convergent evolution.

- `habitat:nutrient_poor_soils` — context for `trait:carnivory` (`sundew_nutrient_capture.md` R-drosera-04, `venus_flytrap_action_potential.md` R-venus-11, `sarracenia_fluid_digest.md` R-sarracenia-06)
- `process:nutrient_absorption` from prey —REGULATES→ `trait:leaf_N_P_content` (R-drosera-06)
- `trait:carnivory` —HAS_TRAIT→ convergent evolution across Droseraceae, Sarraceniaceae, Nepenthaceae, Dionaea (R-drosera-09, R-sarracenia-16)

**Answer:** Nutrient-poor soils → photosynthesis alone insufficient for N/P → carnivory provides organic nutrients → convergent evolution of diverse trap types. Bromeliad tanks show a partial analog (detrital phytotelmata, `bromeliad_tank_nutrient.md`).

### Q3.4 — "Trace artemisinin from gene to drug"

**Pattern:** gene → enzyme → pathway → product → clinical use.

1. `gene:ADS` —ENCODES→ `protein:amorphadiene_synthase` (`artemisinin_sweetwormwood.md` R-art-04)
2. `protein:CYP71AV1` —PART_OF_PROCESS→ `process:artemisinin_biosynthesis` (R-art-05)
3. `taxon:Artemisia_annua` —PRODUCES→ `product:artemisinin` (R-art-02)
4. `product:artemisinin` —USED_FOR→ `use:antimalarial_therapy` with `evidence_level=clinical` (R-art-09)
5. Parallel path: `process:semisynthetic_artemisinin_production` via engineered yeast (R-art-12)

**Answer:** Gene → enzyme → pathway → plant product → purified drug → WHO-recommended ACT. The graph preserves the evidence-level qualifier distinguishing traditional use (R-art-08) from clinical efficacy (R-art-09).

## 4. Ecological network queries

### Q4.1 — "Which plants are pollinated by bats?"

**Pattern:** reverse `POLLINATED_BY` where object contains "bats".

**Answer:** Bat-pollinated (chiropterophilous) flowers per `coevolution_pollinator_syndrome.md` R-coev-06: *Ficus* (banyan), *Theobroma cacao*, various palms; traits = large dull flowers, night blooming, musky scent, copious nectar, often cauliflorous. Species-level records would extend this.

### Q4.2 — "Which organisms does *Ficus* interact with?"

**Pattern:** all edges where subject or object involves `taxon:Ficus` or its products.

**Answer:**
- POLLINATED_BY → agaonid wasps (mutualism, `fig_wasp_pollination.md` R-fig-04)
- PRODUCES → fig fruit → USED_FOR food (R-fig-09)
- PROVIDES → keystone resource for tropical frugivores (R-fig-10)
- DISPERSED_BY → birds and mammals (R-fig-13)
- SYMBIOTIC_WITH → AM fungi (R-fig-15)

### Q4.3 — "Which plants are threatened by fire regime change?"

**Pattern:** `THREATENED_BY` or `REGULATES` edges mentioning fire/climate.

**Answer:** Serotinous species (`serotinous_cones_fire.md` R-sero-16) — too-frequent fire exhausts seed banks, too-infrequent fire causes stagnation; giant sequoia (`sequoia_wood_density.md` R-sequoia-12) — fire suppression + megafires; alpine plants (`alpine_slow_growth.md` R-alpine-13) — treeline advancement; mangroves (`mangrove_aerial_roots.md` R-mangrove-13) — sea level rise.

### Q4.4 — "Which plants have both mycorrhizal symbiosis and carnivorous traits?"

**Pattern:** `SYMBIOTIC_WITH`(microbe:AM/ECM) ∩ `HAS_TRAIT`(carnivory).

**Answer:** *Sarracenia* shows AM/ericoid associations (R-sarracenia-13); *Nepenthes* has AM associations (R-nepenthes-14); bromeliads have variable mycorrhizal status (R-brom-09). This illustrates that carnivory does not preclude mycorrhizal symbiosis — they are complementary nutrient strategies.

## 5. Conservation and applied queries

### Q5.1 — "Which crops depend on insect pollination?"

**Pattern:** `CULTIVATED_AS`(crop) ∩ `POLLINATED_BY`(fauna).

From records: many crops are insect-pollinated (orchard fruits, oilseeds like sunflower, many vegetables); cereals like wheat/rice are wind-pollinated (`polyploidy_wheat.md` R-wheat-09 records wind pollination for wheat). The graph would join crop records with pollination syndrome records.

### Q5.2 — "What is the evidence level for using *Artemisia annua* as medicine?"

**Pattern:** inspect `USED_FOR` qualifiers.

**Answer:** Two distinct edges: `use:traditional_medicine` with `evidence_level=traditional_use` (R-art-08, historical Chinese use ~340 CE) and `use:antimalarial_therapy` with `evidence_level=clinical` (R-art-09, WHO-recommended ACTs). The graph preserves both without conflation — a core corpus rule.

### Q5.3 — "Which plants are both invasive and wind-dispersed?"

**Pattern:** `INVASIVE_IN` ∩ `DISPERSED_BY`(wind).

**Answer from records:** Wind dispersal documented for dandelion, thistles, maples (`wind_dispersal_dandelion.md`); invasive spread via wind noted in R-wind-10. Specific invasive species (e.g., *Conyza*, *Erigeron*) would join via `17_conservation/invasive_species` records — the graph flags the mechanism, species-level invasiveness requires additional edges.

## 6. Provenance and confidence queries

### Q6.1 — "Which assertions about IUCN status are hedged?"

**Pattern:** filter `CONSERVATION_STATUS` edges by confidence.

**Answer:** `sequoia_wood_density.md` R-sequoia-13 marks the *Sequoiadendron giganteum* assessment as confidence `medium` with note that IUCN categories change; `conservation_status_examples.md` in `25_datasets_and_catalogues/` hedges all categories similarly. Queries should surface the `last_reviewed` date and source.

### Q6.2 — "Which relationships are based on traditional knowledge only?"

**Pattern:** filter `USED_FOR` edges by `evidence_level=traditional_use`.

**Answer:** *Artemisia annua* traditional antimalarial use (R-art-08 — though later validated clinically), *Viscum album* traditional medicine (R-mistletoe-11 — mixed clinical evidence), fig latex traditional use (R-fig-17), *Arisaema* corms as food (R-cobra-11 — with toxicity caveat). The qualifier field is essential for these queries.

## 7. Limitations and honest gaps

- **Coverage is curated, not exhaustive.** The graph encodes high-value subgraphs; most of the ~400,000 plant species are not nodes.
- **Species-level granularity varies.** Some records are genus- or family-level (e.g., "most land plants" for AM symbiosis); queries must respect the subject's taxonomic rank.
- **Temporal dynamics are flattened.** IUCN statuses, invasion ranges, and yield statistics carry "as of" qualifiers rather than time series.
- **Evidence strength varies.** Confidence fields distinguish consensus (high) from hedged (medium/low); queries should filter by confidence for high-stakes uses.
- **Ortholog collapse.** Gene nodes like *FT* represent gene families across species; species-specific behavior requires qualifiers or additional edges.

## References

- See `schema.md` §7 for query semantics and `entities.md` §8 for documented limitations.
- All worked answers cite specific assertion IDs in `relationship_records/`.
