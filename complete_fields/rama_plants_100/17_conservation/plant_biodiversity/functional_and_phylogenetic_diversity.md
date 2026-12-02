---
title: Functional and Phylogenetic Diversity in Plants
corpus_id: plants
domain: 17_conservation
subdomain: plant_biodiversity
topic: functional_phylogenetic_diversity
document_type: methodology
biological_scale: community
geographic_scope: global — methods applied across ecosystems
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/17_conservation/plant_biodiversity/functional_and_phylogenetic_diversity.md
---

**Functional diversity** measures the range of traits — growth form, leaf economics, phenology, nutrient-use strategy — represented in a community. **Phylogenetic diversity** measures the sum of evolutionary branch lengths in a community's phylogeny. Both complement species richness by capturing *what plants do* and *how much evolutionary history is at stake*, rather than counting species as interchangeable units.

## Functional diversity

### Traits and trait databases

A **trait** is any measurable characteristic of an organism — leaf area, specific leaf area (SLA), wood density, seed mass, maximum height, flowering phenology, nitrogen-fixing ability. Plant traits are now compiled in global databases such as **TRY** (Kattge et al.) and **BIEN** (Botanical Information and Ecology Network), enabling trait-based analyses at unprecedented scale.

### Key trait axes

- **Leaf economics spectrum** — fast (thin, cheap leaves, high photosynthetic rate, short lifespan) to slow (thick, costly leaves, long lifespan). Leaves embody the trade-off between rapid growth and persistence.
- **Wood economics spectrum** — density, vessel diameter, and hydraulic safety vs. efficiency trade-offs in stems.
- **Seed size–number trade-off** — large seeds produce fewer offspring but higher establishment; small seeds produce many but lower per-seed success.
- **Phenology** — timing of leaf-out, flowering, and senescence relative to season; critical for matching pollinators and resources.

### Measuring functional diversity

Metrics include:

- **Functional richness** — the volume of trait space occupied.
- **Functional evenness** — how evenly species are distributed in trait space.
- **Functional dispersion** — mean distance of species from the community centroid.
- **Rao's quadratic entropy** — combines trait differences with abundance.

These metrics are computable from species lists plus trait data, allowing comparison across communities without extensive field sampling.

## Phylogenetic diversity

### Why phylogeny matters

Species counts treat all species as equal. But two communities with the same richness can differ enormously in evolutionary history — one may contain a dozen closely related grasses, another a dozen species spanning deep evolutionary branches. **Phylogenetic diversity (PD)** — the total branch length of the minimum spanning path connecting all species in a community — captures this difference.

### Measuring phylogenetic diversity

- **PD (Faith's PD)** — sum of branch lengths required to connect all species in a set.
- **Mean pairwise distance (MPD)** — average phylogenetic distance between all pairs.
- **Mean nearest taxon distance (MNTD)** — average distance from each species to its closest relative; captures local clustering vs. overdispersion.
- **Phylogenetic endemism** — combines range restriction with phylogenetic uniqueness (e.g., EDGE — Evolutionarily Distinct and Globally Endangered).

### Applications

Phylogenetic diversity is used to prioritize conservation when protecting every species is impossible. A site containing a lineage with no close relatives (e.g., *Amborella trichopoda*, the sole surviving member of an early-diverging angiosperm lineage) is more evolutionarily irreplaceable than a site of many congeneric species.

## Functional vs. phylogenetic diversity

The two are related but distinct:

| Aspect | Functional diversity | Phylogenetic diversity |
|---|---|---|
| Measures | Traits (what species do) | Evolutionary history (how lineages diverged) |
| Data needed | Trait measurements | Dated phylogeny |
| Captures | Ecosystem function potential | Unique evolutionary heritage |
| Limitation | Trait data incomplete | Phylogeny resolution varies |

A lineage can be phylogenetically unique but functionally redundant; a trait can be unique but evolutionarily recent. Both perspectives inform conservation triage.

## Diversity–function relationships

A central question in community ecology is whether diversity *causes* ecosystem function or merely correlates with it. Evidence supports both **selection effects** (the best-adapted species dominates) and **complementarity** (species use different resources). Experiments and meta-analyses (e.g., Tilman et al. 2001; Cardinale et al. 2012) generally show positive diversity–function relationships, though the magnitude varies with the function measured and the spatial scale.

## Key trait databases and methods

The rise of trait-based ecology depends on large databases:

- **TRY** (Kattge et al.) — the largest global plant trait database, with data on thousands of species from hundreds of studies; includes leaf economics traits, wood traits, and reproductive traits.
- **BIEN** (Botanical Information and Ecology Network) — integrates occurrence records, traits, and phylogenies for the Americas.
- **LEDA Traitbase** — European trait database.
- **BIEN / BIEN-related tools** — software for functional diversity calculation.

### Trait measurement methods

- **Leaf traits** — specific leaf area (SLA), leaf dry matter content (LDMC), leaf nitrogen and phosphorus, stomatal density.
- **Wood traits** — wood density, vessel diameter, hydraulic conductivity.
- **Reproductive traits** — seed mass, seed number, flowering phenology, pollination syndrome.
- **Whole-plant traits** — maximum height, growth form, clonal vs. non-clonal, nitrogen fixation.

## Phylogenetic trees for conservation

Phylogenetic diversity calculations require **dated phylogenies** — trees with branch lengths representing evolutionary time:

- **Angiosperm Phylogeny Group (APG IV)** — provides the backbone topology for flowering plants.
- **Open Tree of Life** — aggregates phylogenetic data across all life.
- **Dated trees** — molecular clock estimates provide branch lengths in millions of years.

For non-model groups, phylogenies may be incomplete or poorly resolved, limiting phylogenetic diversity applications.

## Functional redundancy and response diversity

Two concepts help interpret functional diversity:

- **Functional redundancy** — multiple species perform similar functions; loss of one may not affect ecosystem function.
- **Response diversity** — species differ in how they respond to environmental change; diverse responses buffer against change.

A community with high functional redundancy but low response diversity may be functionally stable in the short term but vulnerable to novel disturbances.

## Implications for conservation

- **Trait-based monitoring** — track functional diversity alongside species counts.
- **Phylogenetic prioritization** — protect evolutionarily distinct lineages.
- **Redundancy planning** — maintain functionally redundant species as insurance against disturbance.
- **Global databases** — TRY and BIEN make trait-based conservation possible at scale.

## Trait-based conservation

Functional diversity informs conservation in several ways:

- **Ecosystem function** — diverse traits support diverse functions.
- **Resilience** — diverse trait combinations buffer against disturbance.
- **Redundancy** — functionally redundant species provide insurance.
- **Response diversity** — diverse responses to change buffer against environmental change.
- **Novel ecosystems** — trait-based approaches can guide restoration of novel ecosystems.

### Trait-based monitoring

Tracking functional diversity over time can reveal:

- **Community shifts** — changes in trait composition.
- **Functional loss** — loss of unique traits.
- **Response to disturbance** — how communities respond to stress.
- **Restoration success** — whether restored communities have appropriate traits.

## Phylogenetic diversity and conservation

Phylogenetic diversity informs conservation:

- **Evolutionary history** — PD captures unique evolutionary heritage.
- **Irreplaceability** — some lineages are unique and cannot be replaced.
- **Functional potential** — phylogenetic diversity may correlate with functional diversity.
- **Redundancy** — phylogenetically redundant species provide backup.

### EDGE and other metrics

- **EDGE** — Evolutionarily Distinct and Globally Endangered; ranks species by evolutionary uniqueness times extinction risk.
- **Faith's PD** — total branch length connecting all species.
- **Phylogenetic endemism** — combining range restriction with phylogenetic uniqueness.

## References

- Kattge, J. et al. TRY — a global database of plant traits. *Global Change Biology* 17 (2011).
- Faith, D. P. et al. Phylogenetic diversity (PD) and biodiversity conservation. *Evolutionary Bioinformatics* 4 (2008).
- Tilman, D. et al. Diversity and productivity in a long-term grassland experiment. *Science* 294 (2001).
- Cardinale, B. J. et al. Biodiversity loss and its impact on humanity. *Nature* 486 (2012).
- Webb, C. O. et al. Phylogenies and community ecology. *Annual Review of Ecology and Systematics* 33 (2002).
- Givnish, T. J. et al. Leaf and seed traits. *Botanical Journal of the Linnean Society* 191 (2019).
