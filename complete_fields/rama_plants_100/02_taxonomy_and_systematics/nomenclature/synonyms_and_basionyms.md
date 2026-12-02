---
title: Synonyms, Basionyms, and Replacement Names
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: nomenclature
topic: synonyms_and_basionyms
document_type: taxonomy
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/nomenclature/synonyms_and_basionyms.md
---

**Synonymy** is the accumulation of alternative names for the same biological taxon; a **basionym** is the original name on which a new combination is based; a **replacement name** (*nomen novum*) substitutes for an illegitimate name. Plant nomenclature is remarkably rich in synonyms — some species have dozens — because of the priority rule, widespread misidentification, and repeated taxonomic revision. This document defines the types of synonyms, explains how basionyms and combinations work, and describes how synonymy is managed in practice; see `valid_publication_and_legitimacy.md`, `author_citations.md`, `homonyms.md`, and `nomenclatural_change_management.md`.

## What Counts as a Synonym

A synonym is a name that has been applied to the same taxon as another, validly published name. Synonyms are classified by their status:

- **Nomenclatural synonym**: an alternative name for the same taxon resulting from a change in generic placement or spelling — e.g. *Arabidopsis thaliana* (L.) Heynh. has the nomenclatural synonym *Sisymbrium thalianum* (L.) J. & C. Presl (the original combination) — these are the same epithet moved between genera.
- **Taxonomic synonym**: a different name for the same taxon resulting from independent descriptions or later revisions — e.g. *Bellis perennis* L. and *Bellis arvensis* With. non L.? — more accurately, many species described separately from different regions turn out to be conspecific.
- **Heterotypic synonym**: based on a different type specimen — the two names refer to the same taxon but were typified differently.
- **Homotypic synonym**: based on the same type — the names are nomenclatural variants.
- **Misapplied name**: a name correctly published but used for the wrong taxon in a particular publication — databases must flag misapplications separately from true synonyms.

Databases such as IPNI, POWO, and Tropicos distinguish these categories because they have different consequences.

## Basionyms and New Combinations

When a species is transferred to a different genus, its epithet must be preserved (priority applies to the epithet, not the binomial). The original name under which the epithet was first published is the **basionym** (*basionymum*), and the new name is a **combination** (*comb. nov.*). A correct citation preserves both:

- *Sedum maximum* L. — original name.
- *Rhodiola rosea* (L.) Rad. — Radde's combination of Linnaeus's epithet *rosea*? More precisely, *Sedum roseum* L. → *Rhodiola rosea* (L.) Rad. — the parenthetical *L.* indicates the basionym author.

For the combination to be valid, the publisher must cite the basionym and its author, and the epithet must not create a homonym in the new genus (see `homonyms.md`). If the epithet is already occupied in the new genus by a different species, the transferring author must coin a **new epithet** — the combination becomes a **replacement combination** (*nom. nov.* at combination level) rather than a true new combination.

## Priority and the Selection of the Correct Name

Priority determines which synonym is the **accepted name** — the one that must be used for the taxon. The earliest validly published name has priority, but several complications intervene:

- **Conservation**: Names conserved under the ICN override strict priority (see `valid_publication_and_legitimacy.md`).
- **Typification**: The name's application is fixed to its type; if the type belongs to a different species than commonly understood, the name may need to be replaced (e.g. *Lycopersicon esculentum* Mill. → *Solanum lycopersicum* (L.) Karsten? — the accepted modern name is *Solanum lycopersicum* (L.) Karsten, with *Lycopersicon esculentum* Mill. as a conserved synonym for cultivated tomato).
- **Misidentification**: If an earlier name was misapplied to a different species, it cannot take priority over the correct name for the taxon actually being named.

## Replacement Names (nom. nov.)

When a validly published name proves to be **illegitimate** — almost always because it is a later homonym of an earlier name (see `homonyms.md`) — it cannot be used. The author of a replacement name (*nomen novum*) must:

1. State explicitly that the name is a replacement name.
2. Cite the illegitimate name it replaces.
3. Provide a new epithet (or new generic combination) that is not itself a homonym.
4. Assign a type.

Example: when *Dactylorhiza majalis* (L.) R. M. Bateman & A. J. Richards became the accepted name for the marsh orchid, the name *Orchis majalis* L. (1753) is the basionym; if a name were found illegitimate, a replacement name would be coined with citation to the illegitimate original.

## Managing Synonymy in Practice

Plant synonymy is enormous: POWO lists millions of names for roughly 380,000 accepted species; IPNI indexes over a million names. Effective management requires:

- **Maintained databases**: POWO, WFO, and IPNI provide accepted names and synonym lists; regional floras provide authoritative regional synonymies.
- **Specimen-level data**: herbarium specimens must be annotated with the accepted name and, where relevant, the synonym under which they were originally filed.
- **Misapplication flags**: databases must distinguish a true synonym from a name that was used incorrectly in a particular publication.
- **Conservation status**: a taxon may be threatened under one synonym and common under another; databases must reconcile these.

## Types of Synonymy in Practice

Synonymy is not merely a list of alternative names — it is a structured record of nomenclatural history:

- **Objective synonyms**: names based on the same type — they are objectively the same taxon.
- **Subjective synonyms**: names that a taxonomist judges to refer to the same taxon — they may be based on different types but are considered conspecific.
- **Partial synonyms**: names that refer to overlapping but not identical taxa — e.g. a species name that includes what is now recognized as two species.
- **Misapplied names**: names correctly published but used for the wrong taxon in a particular publication — databases must flag these separately.

Databases such as IPNI record all synonyms; POWO and WFO select the accepted name and list its synonyms. When citing a specimen or publication, the accepted name should be used, with the synonym noted if the original publication used a different name.

## Synonymy in Different Groups

Synonymy varies across plant groups:

- **Well-studied groups**: temperate trees, crops, and ornamental plants have extensive synonymies from centuries of study.
- **Poorly studied groups**: tropical trees, non-vascular plants, and many algae have incomplete synonymies.
- **Cultivated plants**: cultivars have their own synonymies under the ICNCP.
- **Fossil plants**: fossil plant names have their own synonymies and starting points.

Synonymy is never complete; new synonyms are discovered as taxonomy is revised and as old literature is digitized.

## Synonymy and Priority in Practice

Synonymy is resolved by priority:

- **Earliest validly published name**: has priority.
- **Later names**: become synonyms.
- **Conserved names**: may override strict priority.
- **Replacement names**: substitute for illegitimate names.

Synonymy is the accumulation of alternative names for the same taxon; it is resolved by priority and typification.

## Managing Synonymy Across Databases

Synonymy management is a major challenge:

- **IPNI**: records all names; provides basionym links.
- **POWO/WFO**: provide accepted names and synonym lists.
- **Tropicos**: provides synonymies for many groups.
- **Regional databases**: may have different synonymies.

Users must check multiple databases for comprehensive synonymy; POWO/WFO are authoritative for accepted names, IPNI for publication details.

## References

- Brummitt, R. K., and Powell, E. *Authors of Plant Names*. Royal Botanic Gardens, Kew, 1992.
- Greuter, W., et al. (eds.). *International Code of Nomenclature for algae, fungi, and plants* (Shenzhen Code). Koeltz Botanical Books, 2018.
- Simpson, M. G. *Plant Systematics*. 3rd ed. Elsevier, 2019.
- World Flora Online. worldfloraonline.org.
- Plants of the World Online. powo.science.kew.org.
