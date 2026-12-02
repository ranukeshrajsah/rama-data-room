---
title: The Taxonomic Hierarchy
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: classification
topic: taxonomic_hierarchy
document_type: taxonomy
biological_scale: multi
geographic_scope: global — universal organizing framework
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/classification/taxonomic_hierarchy.md
---

The **taxonomic hierarchy** is the nested system of named groups used to organize biological diversity, running from broad groupings such as kingdoms down through phyla, classes, orders, families, genera, and species. In plant systematics, the hierarchy is the primary scaffold on which both names and scientific understanding are organized: every plant known to science occupies a position in the hierarchy, and phylogenetic research continually reshapes the hierarchy to better reflect evolutionary relationships. This document describes the standard ranks, the rank of species, the auxiliary ranks used below species, how the hierarchy relates to phylogeny, and its well-known limitations.

## The Standard Ranks

The hierarchy is conventionally written as a descending series of **ranks**, each nested within the rank above. The ranks most commonly used in seed-plant and bryophyte taxonomy are:

- **Domain** — the highest rank, used for the three domains of cellular life (Bacteria, Archaea, Eukarya). Viridiplantae sits within **Eukarya** and, more specifically, within the supergroup **Archaeplastida**.
- **Kingdom** — Viridiplantae (the green plants) is sometimes treated as a kingdom, though its rank has been debated.
- **Phylum** — major divisions of Viridiplantae, including **Chlorophyta** (green algae), the streptophyte algae (often treated as a paraphyletic assemblage including the classes Charophyceae, Coleochaetophyceae, Zygnematophyceae, and related groups), and **Streptophyta** or **Embryophyta** (land plants). Within land plants, phyla such as **Bryophyta** (if restricted to mosses), **Marchantiophyta**, **Anthocerotophyta**, **Lycopodiophyta**, **Monilophyta** (ferns and allies), **Cycadophyta**, **Ginkgophyta**, **Coniferophyta**, and **Magnoliophyta** (angiosperms) are recognized in various systems.
- **Class** — examples include Zygnematophyceae, Charophyceae, Liliopsida/Monocotyledonae, Magnoliopsida/Eudicotyledonae.
- **Order** — formal ranks such as Poales, Lamiales, Fagales, as circumscribed by APG IV.
- **Family** — stable, widely used ranks such as Poaceae, Fabaceae, Asteraceae, Orchidaceae. Family names end in `-aceae`.
- **Genus** — capitalized Latin names such as *Quercus*, *Oryza*, *Arabidopsis*.
- **Species** — the basic unit of formal nomenclature: a binomial combining genus and epithet, e.g. *Arabidopsis thaliana*.

Above species, ranks are mostly historical conventions; below species, additional ranks (subspecies, variety, form, and intermediate ranks such as section, series, tribe, subfamily, and superorder) are used heavily in floras and systematic publications.

## The Species Rank

The **species** is the lowest obligatory rank of the formal hierarchy. Its biological meaning is contested — see `ranks_and_their_limitations.md` — but operationally a species is a hypothesis: a population or set of populations that a taxonomist has judged to be diagnosable and of general interest as a unit of biodiversity. Plant species are defined by combinations of morphology, geography, ploidy level, reproductive mode, and increasingly molecular data; no single universal criterion exists. The **binomial** (*genus + specific epithet*) is governed by the International Code of Nomenclature for algae, fungi, and plants (ICNafp; see `international_code_of_nomenclature.md`).

## Infraspecific Ranks

Below species, the Code provides **infraspecific taxa**: the **subspecies** (subsp.), **variety** (var.), and **form** (f.), with intermediate ranks available as needed. Rank choice signals the taxonomist's judgment about the magnitude and pattern of variation. For example, *Arabidopsis thaliana* var. *francisca* denotes a minor morphological variant. Cultivated-plant nomenclature uses additional categories (cultivar, Group, grex) governed by the International Code of Nomenclature for Cultivated Plants (see `cultivated_plant_classification.md`).

## How the Hierarchy Relates to Phylogeny

A central tenet of modern systematics is that **classifications should be phylogenetic**: higher ranks should ideally correspond to monophyletic groups (clades). Modern major-rank classifications of land plants — such as the APG IV system for angiosperms (`classification_frameworks_apg_ppg.md`) and the PPG I classification for ferns — are explicitly phylogenetic. However, strict equivalence between ranks and clades is impossible because clades nest continuously while rank labels are discrete; a lineage may contain dozens of nested clades that all share a rank label. Consequently, rank size varies enormously: some families contain thousands of species (e.g., Orchidaceae, Fabaceae) while others contain a handful.

## Limitations and Debates

The hierarchy's limitations are substantial and well documented:

- **Ranks are not natural units.** Unlike species, ranks above species have no objective boundaries; "family" or "order" reflect historical consensus rather than measurable evolutionary properties.
- **Monophyly conflicts.** Forcing a fully hierarchical classification onto a branching phylogeny sometimes requires keeping paraphyletic groups (see `monophyly_paraphyly_polyphyly.md`) or abandoning useful ranks entirely.
- **Paraphyletic lineages.** Several familiar groups are paraphyletic: green algae relative to land plants, "gymnosperms" relative to angiosperms, lycophytes relative to euphyllophytes. Modern classifications handle these either by restricting definitions to monophyletic clades or by accepting paraphyly as a practical compromise.
- **Linnaean inertia.** The hierarchy originated in the 18th century for a much smaller known flora and continues to accommodate discoveries in ways its authors never anticipated.

## Practical Use of the Hierarchy

Despite its artificiality, the hierarchy remains indispensable: it provides stable names and predictable file locations in databases, keys, and floras; it allows biologists to communicate at comparable levels of generality ("a member of the asterid clade" vs "a species of *Taraxacum*"); and it is embedded in every major biodiversity database (see `../taxonomic_databases/powo_wfo_ipni_overview.md`).

## Historical Development of the Hierarchy

The hierarchy did not arrive fully formed. Linnaeus's *Systema Naturae* organized nature into classes, orders, genera, and species, but the intermediate ranks we now take for granted — phylum/division, family, subfamily — were added gradually during the nineteenth century as descriptive taxonomy expanded. Augustin-Pyrame de Candolle introduced the family as a formal rank in his *Théorie élémentaire de la botanique* (1813), and the family rank soon became the workhorse of plant classification: floras and monographs are typically organized around families, and family circumscriptions remain the primary unit of taxonomic revision for most groups.

The hierarchy absorbed two major shocks in the twentieth century. First, the adoption of phylogenetic thinking after Hennig (1950, 1966) forced the realization that many traditional ranks grouped organisms by similarity or evolutionary grade rather than by common ancestry; ranks survived, but their contents were reorganized around clades. Second, molecular systematics in the 1990s onward triggered an acceleration of rank reorganization — families, orders, and even classes have been split, merged, or re-circumscribed as new phylogenies resolved relationships. The ranks themselves have proven remarkably resilient: despite the phylogenetic revolution, systematists still talk about families and orders, because the hierarchy provides an indispensable scaffold for communication even though its boundaries are now understood to be partly arbitrary.

## Reading a Full Classification Path

A complete classification path places a species at every level of the hierarchy, for example:

*Arabidopsis thaliana* (L.) Heynh. — Brassicaceae (family) → Brassicales (order) → Rosids (a clade, not a formal rank) → Eudicots (a clade) → Angiospermae (class) → Magnoliophyta/Tracheophyta (division/phyla depending on scheme) → Streptophyta (superphylum/kingdom depending on scheme) → Viridiplantae (kingdom) → Archaeplastida (supergroup) → Eukaryota (domain).

Note that different authors insert different formal ranks and informal clade names along this path — "rosids," "asterids," and "eudicots" are widely used clade names that are not formally ranked in the ICN. This is normal and reflects the hierarchy's flexibility: ranks provide named levels, while clade names provide phylogenetic information between them. Databases such as POWO and WFO adopt specific rank schemes; see `../taxonomic_databases/powo_wfo_ipni_overview.md`.

## How the Hierarchy Interacts with Nomenclature

The hierarchy and nomenclature are inseparable: every name is attached to a rank, and the rank determines the name's form. Family names end in *-aceae* (or conserved alternatives like *-aceae* variants), order names end in *-ales*, class names in *-opsida* or *-phyceae*, and genus and species names are binomials governed by the ICN. When a taxon is moved between ranks — e.g. a genus elevated to family rank, or a family demoted to subfamily — its name changes accordingly: a family name may become a subfamily name (e.g. *Papilionoideae* vs. *Fabaceae*), and a genus may be renamed if its type genus changes.

The hierarchy also constrains what can be named. The ICN regulates names at all ranks from kingdom down to forma, and the rank of a name affects its priority and typification requirements: species and infraspecific names require types; names above species rank are typified by the type of their included taxa. See `../nomenclature/international_code_of_nomenclature.md` and `../nomenclature/typification_and_type_specimens.md`.

## Infraspecific and Hybrid Ranks in Practice

The hierarchy extends below species with infraspecific ranks:

- **Subspecies** (*subsp.*): geographically or ecologically distinct populations.
- **Variety** (*var.*): morphologically distinct variants.
- **Forma** (*f.*): minor, often environmentally induced differences.
- **Subvariety** (*subvar.*) and **subforma** (*subf.*): rarely used intermediate ranks.

Hybrids are named with a multiplication sign (*×*) before the epithet — e.g. *×* *Cupressocyparis* for the hybrid between *Cupressus* and *Chamaecyparis*. Not-homogeneous hybrids (backcrosses, introgressants) may receive informal names or be treated as cultivars under the ICNCP.

These ranks allow taxonomists to name variation within species without elevating it to species rank — essential for groups with extensive intraspecific variation or apomixis (e.g. *Taraxacum*, *Rubus*).

## The Hierarchy in Modern Databases

The Linnaean hierarchy is embedded in every major biodiversity database:

- **IPNI**: organizes names by rank from family to species.
- **POWO/WFO**: provide accepted names and synonymies at all ranks.
- **GBIF**: uses a backbone taxonomy with ranks.
- **Tropicos**: organizes taxa by rank.
- **Catalogue of Life**: aggregates species lists with ranks.

The hierarchy provides the scaffold for database organization; without it, names would be unmanageable.

## References

- Simpson, M.G. *Plant Systematics*, 3rd ed., Academic Press, 2019.
- Judd, W.S., Campbell, C.S., Kellogg, E.A., Stevens, P.F., Donoghue, M.J. *Plant Systematics: A Phylogenetic Approach*, 4th ed., Sinauer Associates, 2016.
- Stevens, P.F. *Angiosperm Phylogeny Website*. https://www.mobot.org/MOBOT/research/APweb/ — maintained by Missouri Botanical Garden.
- ICNafp. *International Code of Nomenclature for algae, fungi, and plants* (Shenzhen Code, 2018, with subsequent updates).
