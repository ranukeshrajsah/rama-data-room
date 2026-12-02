---
title: Author Citations and Taxonomic Authorities
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: nomenclature
topic: author_citations
document_type: taxonomy
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/nomenclature/author_citations.md
---

**Author citations** are the abbreviated names of the people responsible for validly publishing or otherwise establishing a botanical name, appended to the binomial or higher-rank name — e.g. *Quercus robur* L., *Acer platanoides* L., *Rosa canina* L., *Hedera helix* L. They form a historical audit trail: who first established the name, who made a required new combination, or who validated it. This document explains the grammar of citations, how authors are abbreviated, when citations change, and why citing authorities matters in practice; see `binomial_nomenclature.md`, `synonyms_and_basionyms.md`, and `nomenclatural_change_management.md`.

## What Author Citations Record

A citation after a binomial may record several different kinds of authorship, distinguished by the position and connecting particles of the names:

- **Original author**: *Olea europaea* L. — Linnaeus validly published the name.
- **Combination author**: *Viburnum tinus* L. originally *Tinus lucida*? — more typically *Sedum telephium* L. subsp. *maximum* (L.) West — the subepithet *maximum* was combined under *Sedum* by H. West, based on an earlier name.
- **Ex-author**: *Cistus × purpureus* Forbes ex Senn. — the combination was proposed by Forbes but validly published by Senn.
- **In-author**: *Saxifraga oppositifolia* L. subsp. *dwerica* (J. M. Black) R. W. Lange & Zeppi — the author after *in* described or approved material, while the earlier author is cited before.
- **U authorship and attribution to a manuscript**: names published in a jointly authored work list multiple authors.

The precise rules are in Article 26–27 and 46–50 of the ICN; the abbreviations follow the *Authors of Plant Names* list (Brummitt & Powell 1992), now maintained by IPNI.

## Abbreviation Conventions

Standard abbreviations are fixed by usage and by *Authors of Plant Names*:

- Single surname authors: *L.* (Linnaeus), *Mill.* (Miller), *DC.* (de Candolle), *Benth.* (Bentham), *Hook.f.* (Hooker filius — the son, distinguished from his father *Hook.*), *Ait.* (Aiton), *Poir.* (Poiret), *L'Hér.* (L'Héritier).
- Authors with identical surnames get qualifiers: *Hook.f.* vs. *Hook.*, *Benth.* vs. *Benth. ex G. Don*, *H. West* vs. *C. West*.
- Compound surnames are abbreviated by initials of each part (*Juss.* for Antoine Laurent de Jussieu; *Gaudich.* for Charles Gaudichaud-Béaupré; *Hornem.* for Jens Wilken Hornemann).
- Ex-, in-, and joint authorship are indicated by small connecting words (*ex*, *in*, *&*) placed after the relevant name.

IPNI publishes the standard abbreviation list; checking it is essential because wrong or outdated abbreviations create database ambiguity (e.g. *R. Br.* for Robert Brown vs. *Brongn.* for Adolphe Brongniart).

## When the Citation Changes

Author citations change whenever a name is modified, and correctly so — each change encodes a different taxonomic act:

1. **New combination** (*comb. nov.*): transfer of a specific epithet to another genus: *Glycyrrhiza glabra* L. was once *Liquiritia glabra* L.; citations become *Glycyrrhiza glabra* (L.) Boiss. if Boissier made the combination. The basionym citation — the original author in parentheses — is retained: *Arabidopsis thaliana* (L.) Heynh. — Heynhold combined the epithet under *Arabidopsis*; the parenthetical *L.* records the original author.
2. **Replacement name** (*nom. nov.*): required when a name is found to be a later homonym: e.g. when a name was preoccupied, a new name is published; the citation reflects the author of the replacement name, with a note citing the illegitimate original.
3. **Legitimate re-use of an epithet**: an epithet from a synonym may be reused in a new genus; the citation is the new combiner's, but the epithet itself originates elsewhere.
4. **Validation or conservation**: names that would be invalid (e.g. not accepted before 1753, or not effectively published) can be conserved by Nomenclature Committees (see `valid_publication_and_legitimacy.md` and `nomenclatural_change_management.md`).
5. **Redefinition by lectotypification**: when a lectotype is designated, the name's application may change, but the author citation usually does not — typification affects which specimen defines the name, not who published it (see `typification_and_type_specimens.md`).

## Reading a Full Citation

A full citation should be parsed in order:

- *Genus* *species* (original author) new-combination author — the parenthetical author is the basionym author; the trailing author made the combination.
- Example: *Arabis alpina* L. — original name by Linnaeus; *Arabis arenosa* (L.) H. Gaudin — Gaudin combined Linnaeus's *A. arenosa* under a new genus? Actually *Arabis arenosa* L. stays; better: *Boechera stricta* (Graham) Al-Shehbaz — Al-Shehbaz's combination of Graham's epithet.
- Infraspecific names add rank and subspecific/ varietal author: *Silene latifolia* Poir. subsp. *alba* (Mill.) Greuter & Burdet — Greuter and Burdet combined Miller's *S. alba* under *S. latifolia*.

## Why Author Citations Matter

Citations are the only mechanism that lets a reader trace a name to its publication and to the literature supporting its current circumscription. They matter because:

- **Priority disputes** require knowing who published first.
- **Homonyms** require distinguishing authors (see `homonyms.md`).
- **Misidentifications** can be traced when the citation does not match the usage in a given publication.
- **Databases** (IPNI, POWO, Tropicos, The Plant List) key names to author abbreviations; inconsistent abbreviations fragment records.

For herbarium practice, always record the full citation as published, even when an authority is widely abbreviated — the full form preserves information needed to resolve later taxonomic changes.

## Special Cases in Author Citations

Several citation patterns require care:

- **"ex" authorship**: *Acanthosicyos horridus* Welw. ex Hook.f. — Hooker filius validly published a name proposed by Welwitsch. The citation records both.
- **"in" authorship**: names published in a work where the author approved material described by another.
- **"auct." non nullis**: "according to various authors" — used when multiple authors have misapplied a name; e.g. *Acacia dealbata* auct. non Link — indicates the name as used by authors other than Link.
- **"nom. cons." and "nom. rej."**: conserved and rejected names — annotations indicating nomenclatural status.
- **"orth. var."**: orthographic variant — an alternative spelling of the same name.
- **"comb. illeg." and "comb. superfl."**: illegitimate and superfluous combinations — names that must be replaced.

## Author Citations in Databases

Databases standardize author citations for consistency:

- **IPNI**: provides the authoritative list of author abbreviations; all names include standardized citations.
- **POWO/WFO**: use IPNI citations for all names.
- **Tropicos**: uses its own author database but cross-references IPNI.
- **GBIF**: uses GBIF's own backbone taxonomy with author citations.

Consistent author citations are essential for database integration; users should always use the standardized abbreviations from *Authors of Plant Names*.

## Author Citations and Priority

Author citations are essential for determining priority:

- **Earlier author**: the earlier validly published name has priority.
- **Later author**: later names are synonyms unless conserved.
- **Combination authors**: the author who made a new combination is cited after the basionym author.
- **Ex and in authors**: complex publication histories are encoded in the citation.

Author citations are the only mechanism that lets a reader trace a name to its publication and to the literature supporting its current circumscription.

## Author Abbreviations in Detail

Author abbreviations follow specific conventions:

- **Single surnames**: *L.* (Linnaeus), *Mill.* (Miller), *DC.* (de Candolle).
- **Compound surnames**: *Gaudich.* (Gaudichaud-Béaupré), *Juss.* (de Jussieu).
- **Generational qualifiers**: *Hook.f.* (Hooker filius) vs. *Hook.* (Hooker pater).
- **Multiple authors**: *Greuter & Burdet*, *R. M. Bateman & A. J. Richards*.

Author abbreviations are standardized by *Authors of Plant Names*; IPNI maintains the authoritative list.

## References

- Brummitt, R. K., and Powell, E. *Authors of Plant Names*. Royal Botanic Gardens, Kew, 1992.
- Greuter, W., et al. (eds.). *International Code of Nomenclature for algae, fungi, and plants* (Shenzhen Code). Koeltz Botanical Books, 2018.
- McNeill, J., et al. (eds.). *International Code of Botanical Nomenclature*, 1994 (Tokyo Code).
- Simpson, M. G. *Plant Systematics*. 3rd ed. Elsevier, 2019.
- International Plant Names Index (IPNI), Royal Botanic Gardens, Kew / Harvard University Herbaria / Australian National Herbarium. ipni.org.
