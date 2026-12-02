---
title: Species Richness and Evenness — Measuring Plant Diversity
corpus_id: plants
domain: 10_plant_ecology
subdomain: community_ecology
topic: species_richness_and_evenness
document_type: methodology
biological_scale: community
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/10_plant_ecology/community_ecology/species_richness_and_evenness.md
---

**Species richness** is the number of species in a community; **species evenness** is the relative abundance of those species. Together they define community diversity and are measured by a suite of indices that capture different aspects of diversity. These metrics are fundamental tools in ecology, conservation, and biodiversity assessment (see `community_composition_and_diversity.md`, `community_assembly.md`).

## Species richness measures

### Alpha, beta, gamma diversity

- **Alpha diversity** — species richness within a single community or habitat.
- **Beta diversity** — turnover in species composition between communities; measures how different communities are.
- **Gamma diversity** — total species richness across a region or landscape.

### Richness indices

- **Species count** — simple number of species; requires complete enumeration.
- **Margalef's index** — d = (S-1)/ln(N), where S is species richness and N is total individuals.
- **Menhinick's index** — d = S/√N.
- **Simpson's index** — probability that two randomly selected individuals belong to the same species; 1-D = diversity.
- **Shannon-Wiener index** — H' = -Σ pi ln(pi), where pi is the proportion of species i; combines richness and evenness.

### Rarefaction

**Rarefaction** estimates richness from subsamples to compare communities of different sizes:

- **Individual-based rarefaction** — subsample individuals to estimate richness at equal sample sizes.
- **Sample-based rarefaction** — subsample quadrats to estimate richness at equal sampling effort.

Rarefaction is essential for comparing communities where sampling effort differs.

### Species accumulation curves

Species accumulation curves plot cumulative species richness against sampling effort. They reveal:

- **Sampling adequacy** — whether enough sampling has been done to capture most species.
- **Species richness estimates** — asymptotic richness can be estimated by extrapolation.
- **Community heterogeneity** — steep curves indicate high heterogeneity; flat curves indicate homogeneity.

## Species evenness measures

### Evenness indices

- **Pielou's evenness (J')** — J' = H'/ln(S), where H' is Shannon index and S is species richness; ranges from 0 (uneven) to 1 (even).
- **Simpson's evenness** — E = 1/D / S, where D is Simpson's diversity index.
- **Smith-Wilson evenness** — based on proportional abundance of species.

### Abundance distributions

Evenness reflects the shape of the species abundance distribution:

- **Geometric series** — few dominant species, many rare; low evenness.
- **Log-normal distribution** — intermediate evenness; most common in natural communities.
- **Uniform distribution** — all species equally abundant; high evenness (rare in nature).
- **Broken stick** — intermediate evenness; some species dominant, some rare.

## Diversity indices

### Shannon-Wiener index

**Shannon-Wiener index (H')** combines richness and evenness:

- H' = -Σ pi ln(pi)
- Higher H' = higher diversity.
- Sensitive to rare species.

### Simpson's index

**Simpson's index** measures the probability that two randomly selected individuals belong to different species:

- D = Σ pi² (Simpson's dominance index)
- 1-D = Simpson's diversity index
- Higher 1-D = higher diversity.
- Sensitive to dominant species.

### Hill numbers

**Hill numbers** provide a unified framework for diversity:

- **q = 0** — species richness (number of species).
- **q = 1** — exponential of Shannon index (effective number of species).
- **q = 2** — inverse of Simpson's index (effective number of species).

Higher q values give more weight to abundant species; lower q values give more weight to rare species.

## Beta diversity

**Beta diversity** measures turnover in species composition between communities:

- **Sorensen's index** — similarity based on shared species.
- **Jaccard's index** — similarity based on shared species relative to total species.
- **Bray-Curtis dissimilarity** — based on abundance differences.

Beta diversity is high in heterogeneous landscapes and low in homogeneous ones.

## Functional diversity

**Functional diversity** measures the range of traits in a community:

- **Functional richness** — number of distinct trait combinations (analogous to species richness).
- **Functional evenness** — distribution of trait values (analogous to species evenness).
- **Functional divergence** — how traits are distributed relative to abundance.

Functional diversity affects ecosystem function and may be more important than species diversity for ecosystem processes.

## Sampling considerations

### Sampling design

- **Plot size** — larger plots capture more species; plot size affects richness estimates.
- **Number of plots** — more plots provide better estimates.
- **Sampling effort** — adequate sampling is essential for accurate diversity estimates.
- **Seasonality** — sampling at different times captures different species (especially annuals).

### Taxonomic issues

- **Species definition** — cryptic species, hybrids, and taxonomic uncertainty affect richness estimates.
- **Functional groups** — sometimes functional groups are used instead of species for practical reasons.

## Conservation applications

Diversity metrics guide conservation:

- **Biodiversity hotspots** — regions with high richness and endemism are priorities.
- **Protected area design** — maximizing diversity coverage.
- **Monitoring** — tracking diversity changes over time.
- **Restoration** — assessing restoration success by diversity recovery.

## References

- Magurran, A.E. (2004) *Measuring Biological Diversity*, 2nd ed. Blackwell.
- Whittaker, R.H. (1972) Evolution and measurement of species diversity. *Taxon* 21: 213–251.
- Hill, M.O. (1973) Diversity and evenness: a unifying notation and its consequences. *Ecology* 54: 427–432.
- Chao, A., Chiu, C.H. & Jost, L. (2014) Unifying species diversity, phylogenetic diversity, functional diversity, and related similarity and differentiation measures through Hill numbers. *Annual Review of Ecology, Evolution, and Systematics* 45: 297–324.
- Gotelli, N.J. & Colwell, R.K. (2011) Estimating species richness. In *Biological Diversity: Frontiers in Measurement and Assessment*. Oxford University Press.
