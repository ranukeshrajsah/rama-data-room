---
title: Binomial Nomenclature for Plants
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: nomenclature
topic: binomial_nomenclature
document_type: taxonomy
biological_scale: organismal
geographic_scope: global — universal code-governed system
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/nomenclature/binomial_nomenclature.md
---

**Binomial nomenclature** is the system of naming species with a two-part Latin binomial — a genus name followed by an epithet — such as *Quercus robur* or *Arabidopsis thaliana*. Introduced by Linnaeus in the *Species Plantarum* of 1753 and formalized for plants in the first botanical Codes, it remains the foundation of plant naming because it gives every species a short, stable, internationally unambiguous name. This document covers the structure, grammar, formation, and limits of the binomial system; see also `botanical_latin.md`, `author_citations.md`, and `international_code_of_nomenclature.md`.

## Historical Origin

Before Linnaeus, plants carried polynomial names describing them — sometimes dozens of words long, e.g. *Scandix flore minimo barbato*, a name that described rather than identified. Linnaeus's *Systema Naturae* (1st ed. 1735, through 12th ed. 1766–1768) and *Species Plantarum* (1753) introduced the genus–species binomial for all organisms, while *Genera Plantarum* (1st ed. 1737, 5th ed. 1754) supplied the generic names. For plants, 1 May 1753 (*Species Plantarum*) is the nomenclatural starting point: names published before that date are not validly published names under the botanical Code (they are "nomen aetatium obsolotorum"). Linnaeus's innovation was not the two words themselves but the **principle of priority**: the earliest validly published name for a taxon stands, and later names become synonyms. The binomial replaced, but did not abolish, the polynomial tradition: Linnaeus himself still appended a short *diagnosis* and *phrase specifica* after each binomial, and diagnoses remained part of valid publication for plants until the 1935 Code made them optional in practice.

## Structure of the Binomial

A binomial has two elements, both written in Latin form and printed in italics (or underlined in manuscript):

1. **The genus name** (nomen genericum), capitalized: *Quercus*, *Eucalyptus*, *Marchantia*.
2. **The specific epithet** (epitheton specificum), lower case, agreeing in grammatical gender with the genus name: *robur*, *camaldulensis*, *polyphylla*.

A third optional element may follow: an **infraspecific epithet** for a subspecies, variety, forma, or subvariety — e.g. *Oenothera biennis* L. var. *stricta* — and a **rank-denoting term** or abbreviation. Author citations and year occasionally follow (*Arabidopsis thaliana* (L.) Heynh.), as described in `author_citations.md`.

The two words together are the **binomen**; names of higher ranks (families, orders, classes) are uninominals — one word — such as Fagaceae, Fagales, Magnoliopsida.

## Rules of Form
A binomial must satisfy a set of formal constraints from the *International Code of Nomenclature for algae, fungi, and plants* (ICN, formerly ICBN):

- The genus name is a noun (usually), and the epithet is often an adjective, noun in apposition, or a genitive construction. Adjective epithets must agree with the gender of the generic name: *candidus* with a masculine genus (*Lichen coccifolius*), *candida* with a feminine one, *candidum* with a neuter one.
- Greek and Latin numerical epithets inflect accordingly (*bicolor* masc., *bicolor* is unchanged for three genders; *trifolius*, *trifolia*, *trifolium* for 3). Ordinal numbers also inflect (*primus*, *secundus*, *tertius*).
- Names must be pronounceable in classical Latin; letters, hyphens, and diacritics are restricted; apostrophes are allowed (e.g. *Muellera*, honoring Mueller); epithets formed from personal names take standard suffixes (*linnæi* for Linnaeus, *wallichii*, *hookeri*).
- A new combination (*combinatio nova*) must indicate, at publication, the earlier basionym and its authority — see `synonyms_and_basionyms.md`.
- Epithets must not be identical to the generic name (except e.g. for subgeneric names) — a rule guarding against tautonyms.

## Why Two Words?

The binomial system balances **uniqueness** with **communication**. A uninominal name would require thousands of new names and lose information about relationships; polynomial names are unmanageable. The genus–species split encodes a hypothesis: it asserts the species belongs to a genus whose members share a more recent common ancestor with it than with members of other genera. Consequently, a binomial is not just a label but a taxonomic statement. When molecular phylogenies show that a genus is paraphyletic (see `monophyly_paraphyly_polyphyly.md`), the genus must either be split or species moved to a new genus — changing the first word of their names. This is why binomials change over time: the ICN's priority rule preserves stability of the earliest name, but phylogenetic reclassification forces frequent transfers of specific epithets to new genera.

## Limits and Failures

Binomials fail in predictable ways:

- **Homonymy**: independent authors can publish the same epithet within the same genus, producing *homonyms* — only the earlier is legitimate (see `homonyms.md`).
- **Synonymy**: the same biological species may be described under many names — *Bellis perennis* L., *Bellis arvensis* With. non L., etc. — resolved by priority and typification.
- **Misidentification**: literature names that do not match the type specimen create confusion that databases such as IPNI and POWO must track.
- **Polyploid and hybrid names**: hybrids receive names with a multiplication sign (*×*), and apomictic and clonal taxa strain the concept that a binomial names a single evolving lineage.
- **Non-Latin scripts**: names must be Latinized; names originally in non-Latin scripts require correct transliteration and often typification of original material.

## Practical Usage in the Corpus

In this corpus, binomials are italicized (*Quercus robur* L.), authorities included for species profiles where standard, and synonyms noted for changed combinations. Full taxonomic detail for any binomial should be checked against maintained databases — *Plants of the World Online* (Kew), the *World Flora Online*, and *IPNI* — as summarized in `powo_wfo_ipni_overview.md`, because generic circumscriptions change and epithets move between genera.

## Formation of New Epithets

When a new species is described, the author must coin an epithet that is not already used in the genus. The process involves:

1. **Choosing a Latin or Latinized form**: epithets may be descriptive (*latifolius*, *alpinus*), eponymic (*wallichii*, *hookeri*), geographic (*japonicus*, *africanus*), or honorific.
2. **Ensuring uniqueness**: the epithet must not already exist in the genus; IPNI is checked before publication.
3. **Ensuring grammatical agreement**: adjective epithets must match the gender of the generic name.
4. **Providing a diagnosis or description**: the publication must include a description distinguishing the new species.
5. **Designating a type**: a holotype specimen must be designated.

When an epithet is transferred to a new genus, it keeps its form but must agree with the new genus's gender — e.g. *candidus* (masculine) becomes *candida* (feminine) or *candidum* (neuter).

## The "Ex" and "In" Conventions in Practice

The author citation can encode complex publication history:

- *ex*: indicates the author proposed the name but another author validly published it — *Centaurea jacea* L. was validly published by Linnaeus but the name may have been proposed earlier by another author.
- *in*: indicates the author approved or validated material described by another — *Trifolium repens* L. was described by Linnaeus in a work approved by another author.
- *&*: indicates joint authorship — *Carex hirta* L. was described by Linnaeus alone; *Aster novi-belgii* L. was described by Linnaeus with another author.

## Binomials in Different Groups

The binomial system applies to all organisms governed by the ICN, but the conventions differ:

- **Vascular plants**: genus + specific epithet, italicized, with author citation.
- **Bryophytes**: same as vascular plants.
- **Algae**: same binomial system; many algal genera and species are less familiar to the public.
- **Fungi**: same binomial system; fungal nomenclature has its own complexities (e.g. teleomorph/ anamorph names).

The binomial system is universal across the ICN's scope; the differences are in the organisms, not the naming system.

## Binomial Nomenclature in Practice

Binomial nomenclature is used in all botanical contexts:

- **Scientific communication**: binomials are the standard for scientific names.
- **Herbarium labels**: specimens are labeled with binomials and authorities.
- **Databases**: IPNI, POWO, and WFO use binomials as primary keys.
- **Literature**: scientific papers use binomials for species names.
- **Education**: binomials are taught as the foundation of plant nomenclature.

The binomial system is universal across the ICN's scope; it provides a stable, unambiguous naming system for all organisms.

## Common Errors in Binomial Usage

Common errors in using binomials include:

- **Wrong gender agreement**: adjective epithets must agree with the gender of the generic name.
- **Missing author citation**: scientific names should include the authority.
- **Incorrect capitalization**: genus names are capitalized; specific epithets are not.
- **Non-Latin epithets**: epithets must be Latinized.
- **Homonym confusion**: homonymous names must be distinguished by author and date.

Correct binomial usage is essential for unambiguous communication; see `botanical_latin.md` and `author_citations.md`.

## References

- Brummitt, R. K., and Powell, E. *Authors of Plant Names*. Royal Botanic Gardens, Kew, 1992.
- Greuter, W., et al. (eds.). *International Code of Nomenclature for algae, fungi, and plants* (Shenzhen Code, 2018). Koeltz Botanical Books, 2018.
- Linnaeus, C. *Species Plantarum*. Laurentius Salvius, Stockholm, 1753.
- McNeill, J., et al. (eds.). *International Code of Botanical Nomenclature*, various editions. (now superseded by the ICN).
- Simpson, M. G. *Plant Systematics*, 3rd ed. Elsevier, 2019.
- Stearn, W. T. *Botanical Latin*. 4th ed., Timber Press, 2004.
