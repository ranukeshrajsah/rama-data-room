---
title: Botanical Description and Nomenclature Basics
corpus_id: plants
domain: 01_foundations_of_botany
subdomain: botanical_science
topic: botanical_description_and_nomenclature_basics
document_type: methodology
biological_scale: organismal
geographic_scope: global — the ICN applies worldwide
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/01_foundations_of_botany/botanical_science/botanical_description_and_nomenclature_basics.md
---

Botanical description and nomenclature is the formal system by which plant taxa are named, described, and stabilized. It rests on two pillars: the **International Code of Nomenclature for algae, fungi, and plants** (ICN — the "botanical Code," most recently the Shenzhen Code of 2018 with subsequent proposals) and the **International Code of Nomenclature for Cultivated Plants** (ICNCP) for garden cultivars. Understanding nomenclature is essential for reading the literature and for writing the species and family profiles that make up the bulk of this corpus. For the scientific discipline of classifying plants, see `plant_taxonomy.md`; for the phylogenetic framework behind modern names, see `plant_systematics.md`.

## Linnaean Binomial Nomenclature

Carl Linnaeus (Carl von Linné, 1707–1778) introduced the binomial system in *Species Plantarum* (1753): every species is named by a genus name plus a specific epithet, both Latinized, e.g., *Quercus robur* L. The authority abbreviation "L." records Linnaeus as the original describer. Key properties:

- **Binomials are labels, not descriptions.** *Rosa canina* does not mean "dog rose is doggy"; the epithet is a Latinized word chosen by the author, often (but not always) descriptive.
- **The genus name is a proper noun in effect** — capitalized, italicized — and the specific epithet follows lowercase, italicized: *Acer saccharum*.
- **Trinomials** (e.g., *Helleborus niger* var. *macranthus*) denote infraspecific taxa below species rank when recognized.
- **Cultivar names** are not Latinized and are placed in single quotes after the binomial: *Lavandula angustifolia* 'Hidcote'.

## The Rules That Stabilize Names

The ICN functions like a legal code for names. Its core principles:

### Principle of Priority

When two names have been applied to the same taxon, the earliest **validly published** name has priority and must be used. This is why many familiar plants carry names different from those in older literature — priority forces changes. Exceptions exist: the ICN allows **conservation** of widely used names against strict priority to avoid destabilizing nomenclature (e.g., *Lycopersicon esculentum* retained over the earlier *Solanum lycopersicum* for a time — though current usage favors *Solanum lycopersicum* L. following molecular reclassification, illustrating how taxonomy and nomenclature interact).

### Valid Publication

A name is validly published only if it appears in a work meeting the Code's requirements: published after 1753 (for plants), with a description or diagnosis (since 1908 effectively), a designated type, and distribution to the public. Names in ephemeral publications, theses, or purely electronic works without registration may not count. The **IPNI** (International Plant Names Index) tracks publication details.

### Typification

Every name is permanently attached to a **type specimen** — the physical specimen (or illustration, historically) that serves as the name's standard of reference. When a species is split, the type stays with the original name; the new species get new names and new types. This is why herbarium curation is legally significant: types are the anchors of all nomenclature (see `herbarium_based_botany.md`).

### Synonyms, Homonyms, and Misapplied Names

- **Synonym** — an older or alternative name for the same taxon; recorded in synonymies so literature can be traced across name changes.
- **Homonym** — two taxa sharing an identical name (illegal after 1753 for plants); the later homonym must be replaced.
- **Misapplied name** — a name used for a taxon to which it does not properly apply; common in older literature where species boundaries differed.

## How to Write a Formal Description

A species description is a structured diagnosis, not prose. It follows a conventional order, roughly:

1. **Name and authority:** *Genus species* Author, year of publication.
2. **Type:** designation of the type specimen and its repository.
3. **Diagnosis:** the characters that distinguish the species from its closest relatives — the shortest set that suffices for identification.
4. **Description:** full morphological account — habit, roots, stems, leaves (arrangement, shape, margin, venation, pubescence), inflorescence, flowers (perianth, androecium, gynoecium, placentation), fruits, seeds.
5. **Phenology, habitat, distribution:** when it flowers, where it grows, its range.
6. **Etymology and notes:** name origin, distinguishing remarks, relationships.

Measurements should be precise (ranges, not single values where variable); characters should be described in consistent anatomical terms (use glossaries such as Hickey's *Flora's Leaf Glossary* or the *Flora Malesiana* glossary). Latin is still used for diagnosis and description in formal taxonomic works, though English-language descriptions are now common; many floras (e.g., *Flora of North America*) publish descriptions in English.

## Ranks and Their Instability

The hierarchical ranks — kingdom, division/phylum, class, order, family, genus, species, with optional intermediate ranks — are a filing system, not natural units. Their boundaries are conventional: the rank "family" means different spans in different groups, and taxonomists routinely move taxa between ranks as evidence accumulates. This is why modern classifications (APG IV, PPG I) emphasize phylogenetic relationships over rank labels — the clade is real, the rank is bookkeeping. For genus-level circumscriptions in this corpus, see family and genus profiles under `taxonomic_profiles/`.

## Names in Practice: Reading and Writing Botanical Literature

Understanding nomenclature is essential for navigating the botanical literature:

- **Citation format** — species are cited as *Genus species* Author, Year (e.g., *Quercus robur* L., 1753). When a species has been moved to a different genus, the original authority is retained in parentheses: *Bellis perennis* (L.) K. Koch, 1837 means Linnaeus originally described it, and K. Koch later transferred it.
- **Basionym** — the original name under which a species was first described; retained in synonymies.
- **Replacement names** — when a name is unavailable (homonym, invalid), a new name is proposed; the relationship to the old name is recorded.
- **Orthographic variants** — spelling differences, hyphenation, and Latinization choices can create apparent name variants; the Code has rules for correcting spelling.

For those writing descriptions (the audience for the full ICN), the practical workflow is:

1. **Survey the literature** — check IPNI, POWO, and regional floras for existing names and synonymies.
2. **Compare with types** — examine type specimens of putative relatives; your specimen must differ diagnostically.
3. **Draft the description** — follow the conventional order (name, type, diagnosis, description, phenology, habitat, distribution, etymology).
4. **Choose the name** — if the plant is new, propose a new epithet; if known, use the correct existing name with proper authority.
5. **Publish** — in a recognized journal or flora, with a type specimen deposited in a public herbarium.

## Infraspecific Nomenclature

Below species rank, the ICN provides for:

- **Subspecies (subsp.)** — geographically or ecologically distinct populations with some reproductive isolation.
- **Variety (var.)** — morphologically distinct but interbreeding populations.
- **Form (f.)** — minor variants, often environmental; rarely used in modern taxonomy.

Infraspecific names follow the same rules as species names but are ranked below species; a variety of *Quercus robur* would be *Quercus robur* var. *something*.

## Common Pitfalls

- **Autonyms and later combinations:** when a species is moved to a new genus, the epithet is retained but the authority changes: *Bellis perennis* L. moved to *Bellis* stays; moved to another genus it becomes *Newgenus perennis* (L.) Author.
- **Later homonyms:** reusing a name already taken creates an illegitimate later homonym needing replacement.
- **Invalidly published names** appearing in old literature or databases: check IPNI for status.
- **Aggressive lumping vs. splitting:** taxonomists disagree about species limits; the same plant may be one species in one flora and three in another. Always cite which classification the name follows.

## Nomenclature in the Digital Age

Digital infrastructure has transformed nomenclature:

- **IPNI** — the International Plant Names Index tracks all published plant names; searchable by genus, species, author, and publication.
- **POWO** — Plants of the World Online provides current accepted names with synonyms and distributions.
- **WFO** — World Flora Online aims to produce a global flora with standardized nomenclature.
- **Registration** — electronic publication and registration requirements ensure nomenclatural stability.
- **Automated tools** — software validates names, checks for homonyms, and generates citations.

The digital era has made nomenclature more accessible but also more complex — names are now tracked across multiple databases with varying coverage and update frequencies.

## References

- Turland, N. J., et al. (eds.). *International Code of Nomenclature for algae, fungi, and plants* (Shenzhen Code), 2018, with subsequent proposals. Koeltz Botanical Books.
- McNeill, J., et al. *International Code of Nomenclature for Cultivated Plants*, 9th ed. International Society for Horticultural Science, 2016.
- Brickell, C. D., et al. *International Code of Nomenclature for Cultivated Plants* (earlier editions).
- Brako, B. R., et al. *Floras: A Handbook for Writers, Editors, and Reviewers*. Kew Publishing, 2013.
- Judd, W. S., et al. *Plant Systematics: A Phylogenetic Approach*, 4th ed. Sinauer Associates, 2016.
- International Plant Names Index (IPNI). Royal Botanic Gardens, Kew; Harvard University Herbaria; Australian National Herbarium.
- Hickey, L. J. *Flora's Leaf Glossary*. Science Press, 1973.
