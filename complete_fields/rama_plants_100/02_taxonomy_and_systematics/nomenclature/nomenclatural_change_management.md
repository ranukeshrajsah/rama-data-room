---
title: Nomenclatural Change Management — Transfers, Conservation, and Database Governance
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: nomenclature
topic: nomenclatural_change_management
document_type: method
iological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/nomenclature/nomenclatural_change_management.md
---

**Nomenclatural change management** is the set of procedures by which taxonomists, herbaria, and databases track, apply, and govern changes in botanical names — from new combinations and replacement names to conservation proposals and database updates. Because plant names change constantly as phylogenetic research reshapes classifications, managing these changes is a major practical challenge for identification, curation, and data integration. This document describes the formal mechanisms of the ICN and the practical workflows used by databases and collections; see `synonyms_and_basionyms.md`, `valid_publication_and_legitimacy.md`, `international_code_of_nomenclature.md`, and `taxonomic_database_integration.md`.

## Types of Nomenclatural Change

Nomenclatural changes fall into several categories:

- **New combinations** (*comb. nov.*): transfer of an epithet to a new genus or rank — the most common change, driven by phylogenetic reclassification.
- **Replacement names** (*nom. nov.*): new names replacing illegitimate ones (homonyms, superfluous synonyms).
- **Legitimate changes in circumscription**: splitting or lumping taxa, which changes which names are accepted without necessarily changing the names themselves.
- **Conservation**: names preserved against strict priority because the technically correct name would cause confusion or instability.
- **Rejection**: names placed on lists of rejected names because they are ambiguous or disruptive.
- **Typification**: designation of lectotypes, neotypes, or epitypes that changes how a name is applied.
- **Orthographic corrections**: fixing spelling errors in names.

## Formal Procedures Under the ICN

The ICN provides formal mechanisms for the most consequential changes:

### Conservation (Nomina Conservanda)

A proposal to conserve a name — usually a family, genus, or species name that would otherwise be displaced by priority — is submitted to the relevant nomenclature committee, published in *Taxon*, and decided by committee vote. If the committee recommends conservation, the name is placed on the list of *Nomina Conservanda* and the proposal goes to the next International Botanical Congress for ratification. Conserved names override strict priority; the displaced name becomes a *nomen conservandum*? — the displaced name is typically listed as a *nomen rejiciendum* or remains as a synonym.

Famous conserved names include *Fagaceae* (beech family) over *Cupuliferae*, *Pinaceae* over *Abietaceae*? — better examples: *Asteraceae* vs. *Compositae* (both conserved), *Poaceae* vs. *Gramineae* (both conserved), *Fabaceae* vs. *Leguminosae* (both conserved). The choice of which conserved name is preferred is governed by subsequent proposals and usage.

### Rejection (Nomina Rejicienda)

Names that are ambiguous, disruptive, or otherwise undesirable can be rejected and placed on lists of *Nomina Rejicienda*. Rejected names cannot be used; the next-available synonym or a new name must be used instead.

### Conservation of Types

When a name's type is inadequate or the name is conserved, a conserved type can be designated to fix the name's application.

### Committee Workflow

- Proposals are published in *Taxon* (the journal of IAPT) with a deadline for comments.
- The relevant committee (NCVP for vascular plants, NCAB for bryophytes, NCAlgae for algae) votes.
- Recommendations go to the General Committee and then to the International Botanical Congress for ratification.
- Lists of conserved and rejected names are published as appendices to each new edition of the ICN.

## Practical Workflows in Herbaria and Databases

Beyond the formal ICN procedures, day-to-day name changes are managed through:

- **Annotation**: herbarium specimens are annotated when a name changes — the original label is preserved, and the accepted name is added with the authority and date of the change.
- **Database updates**: IPNI records new names and combinations as they are published; POWO and WFO integrate these into accepted-name lists; Tropicos and The Plant List (now absorbed into POWO) provide synonymies.
- **Misidentification tracking**: databases must distinguish a true synonym from a misapplication — a name used for the wrong taxon is not a synonym of that taxon.
- **Regional treatments**: floras and checklists may adopt different circumscriptions; databases must track which treatment a record follows.
- **Version control**: database updates are versioned so that a name's status at a given date can be reconstructed.

## Common Problems and Solutions

- **Name instability**: frequent transfers between genera (e.g. *Lycopersicon* → *Solanum*, *Coffea* rearrangements, *Allium* splits) create instability; conservation can stabilize widely used names.
- **Homonymy**: new combinations can create homonyms in the new genus; the ICN requires replacement names.
- **Misidentification**: a name may be correctly published but applied to the wrong specimen; typification reveals the correct application.
- **Database fragmentation**: different databases may have different accepted names; integration requires mapping synonyms and tracking the authority for each treatment.
- **Cultivar names**: ICNCP names are separate from ICN names; databases must not conflate them.

## Recommendations for Contributors

When documenting taxonomic changes in this corpus:

- Record the accepted name, all synonyms, and the authority for each.
- Note conservation status where relevant.
- Flag misidentifications separately from synonyms.
- Cite the source treatment (flora, monograph, database) for each name.
- Record the date of the treatment, since names change.

## The Role of Nomenclatural Committees

The ICN's governance structure is essential for managing nomenclatural change:

- **Nomenclature Committee for Vascular Plants (NCVP)**: handles proposals for vascular plant names — conservation, rejection, and Code amendments.
- **Nomenclature Committee for Bryophytes (NCB)**: handles moss, liverwort, and hornwort names.
- **Nomenclature Committee for Algae (NCA)**: handles algal names.
- **General Committee**: oversees the whole Code and coordinates the committees.
- **International Botanical Congress (IBC)**: meets every six years; adopts new editions of the ICN and votes on Code changes.

Proposals are published in *Taxon* (the journal of IAPT) with a deadline for comments; committees vote on recommendations; the IBC ratifies major changes. This process ensures that nomenclatural changes are transparent, democratic, and based on community consensus.

## Nomenclatural Change in Different Groups

Nomenclatural change varies across plant groups:

- **Well-studied groups**: temperate trees, crops, and ornamental plants have frequent name changes as taxonomy is revised.
- **Poorly studied groups**: tropical trees, non-vascular plants, and many algae have fewer name changes due to less study.
- **Cultivated plants**: cultivar names change less frequently than wild-taxon names.
- **Fossil plants**: fossil plant names have their own change dynamics.

Nomenclatural change is a normal part of taxonomy; databases must track changes to maintain accuracy.

## Nomenclatural Change and Stability

Nomenclatural change is a normal part of taxonomy:

- **New combinations**: transfer of epithets to new genera.
- **Replacement names**: substitute for illegitimate names.
- **Conservation**: preserve useful names against strict priority.
- **Rejection**: reject ambiguous or disruptive names.
- **Typification**: fix name application to types.

Nomenclatural change is managed through formal ICN procedures and practical database workflows.

## Nomenclatural Change and Databases

Databases must track nomenclatural change:

- **IPNI**: records all names and their publication details.
- **POWO/WFO**: update accepted names and synonymies.
- **GBIF**: updates backbone taxonomy.
- **Tropicos**: updates taxonomic treatments.

Nomenclatural change is constant; databases must be updated continuously to maintain accuracy.

## References

- Greuter, W., et al. (eds.). *International Code of Nomenclature for algae, fungi, and plants* (Shenzhen Code). Koeltz Botanical Books, 2018.
- McNeill, J., et al. (eds.). *International Code of Botanical Nomenclature* (Tokyo Code, 1993).
- Brummitt, R. K., and Powell, E. *Authors of Plant Names*. Royal Botanic Gardens, Kew, 1992.
- Simpson, M. G. *Plant Systematics*. 3rd ed. Elsevier, 2019.
- International Association for Plant Taxonomy (IAPT). iapt-taxon.org.
- Plants of the World Online. powo.science.kew.org.
