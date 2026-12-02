---
title: Valid Publication, Legitimacy, and Nomenclatural Validity
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: nomenclature
topic: valid_publication_and_legitimacy
document_type: taxonomy
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/nomenclature/valid_publication_and_legitimacy.md
---

A botanical name is **validly published** (*effective publication* under older Codes) when it appears in a publication that meets the formal requirements of the *International Code of Nomenclature* (ICN) for algae, fungi, and plants: it must be published in a work distributed to the public, contain a description or diagnosis (for most taxa), be in Latin (or Latinized form), and satisfy requirements on type designation and priority. A name can be validly published but nonetheless **illegitimate** (*nomen illegitimum*) — for example a later homonym or a tautonym — in which case it must be replaced. This document defines validity, legitimacy, effective publication, priority, and the paths by which names are conserved or rejected; see `binomial_nomenclature.md`, `homonyms.md`, and `nomenclatural_change_management.md`.

## Effective Publication

The ICN requires that a name be published in a **publicly distributed** medium: printed works distributed to botanical institutions, electronic publications meeting specific criteria, or (since 2012) online databases that issue unique identifiers and meet archival standards. Names published only in theses, on ephemeral websites, or in works not publicly distributed are **not effectively published**. Before 2012, publication had to be in print; the Shenzhen Code relaxed this for electronic works with an ISSN/ISBN and permanent archival. Excluded media include: names in abstract indexes, names appearing only in lists or catalogues without diagnosis, names on labels without publication data, names in preprints not meeting the electronic-publication criteria, and names in works not distributed to the public (e.g. privately circulated manuscripts).

A *new name* or *new combination* must be accompanied by a **description or diagnosis** (a statement of distinguishing characters) for most taxa. Since 1935 the requirement has been relaxed: a reference to a previously published description suffices for new combinations, and diagnoses are now often minimal, but the formal requirement remains.

## Valid Publication Requirements

A name is validly published if:

1. It appears in an effectively published work.
2. It is published in Latin (after 2011 the requirement was relaxed to permit English for some purposes? — actually the ICN still requires Latin for names, but permits descriptions in English since the Melbourne Code? Careful: the ICN requires names to be Latinized but **descriptions may now be in English** since 2011 for new taxa? The correct statement: Since 2011, descriptions or diagnoses for new taxa may be in English, Latin, or another modern language — this was a major relaxation in the Melbourne Code). Earlier Codes required Latin descriptions.
3. It is assigned to a rank and, for species and infraspecific taxa, a type is designated or implied.
4. For a new combination, the basionym and its author are cited.
5. For a replacement name, the illegitimate name it replaces is cited.

Names failing these criteria are **nomina invalida** or **nomina non rite publicata** — effectively unpublished.

## Priority

Under Article 11 of the ICN, **priority of publication** determines which of two competing names for the same taxon stands: the earliest validly published name (from 1 May 1753 for plants, and for algae and fungi from their respective starting points) has priority. Exceptions:

- Names **conserved** by the Nomenclature Committee for Vascular Plants (or general assemblies) override priority.
- Names **rejected** are placed on lists of rejected names.
- For families, conservation decisions by the General Committee and family names in *Nomina Conservanda* lists.
- For species, strict priority can be disrupted by misidentification; the type system, not priority alone, fixes name application.

Priority is the source of the enormous synonymy in plant nomenclature: many species have dozens of names from different authors and eras; only the earliest survives.

## Legitimacy vs Validity

A name can be validly published but **illegitimate** (*nomen illegitimum*) if it violates the Code in ways other than publication form — the two main grounds are:

- **Homonymy**: a later name identical to an earlier published name at the same rank in the same genus must be rejected (see `homonyms.md`).
- **Tautonymy** (in algae/fungi) or **superfluous synonyms**: a name that includes its own type among its synonyms is illegitimate.
- **Names published for a single specimen** under certain circumstances, or names contrary to nomenclatural rules.

Illegitimate names are not available and must be replaced by a **replacement name** (*nomen novum*, nom. nov.) or by the next-available synonym.

## Typification

The name of a species or infraspecific taxon is fixed to a **type specimen** (see `typification_and_type_specimens.md`), not to the author's concept or the most common interpretation. Types are designated as holotype, lectotype, neotype, or epitype. Typification can reveal that a name was misapplied and that the "correct" usage requires a new combination or a replacement name.

## Conservation and Rejection

Because strict priority sometimes produces destabilizing name changes — the classic example being the family name *Poaceae* over *Gramineae* (both conserved, but *Poaceae* now preferred), or generic names like *Lycopersicon* for tomato (now *Solanum*), — the ICN provides mechanisms:

- **Nomina conservanda**: names conserved against strict priority (e.g. *Fagaceae*, *Pinaceae*).
- **Nomina rejicienda**: rejected names (e.g. some orthographic variants).
- **Conservation of family names** under Art. 18–19.
- **Special committees**: the Nomenclature Committee for Vascular Plants and the General Committee handle proposals; the International Botanical Congress votes on Code changes.

The lists are published in appendices to the ICN and maintained by the relevant committees.

## Practical Consequences for Identification and Databases

Understanding validity and legitimacy is essential for:

- **Database integration**: IPNI, POWO, and Tropicos distinguish validly published names, illegitimate names, and synonyms; a record flagged as "illegitimate" or "orthographic variant" must not be treated as a usable name.
- **Herbarium annotation**: a specimen's name must be a validly published name with a correct author citation and a type.
- **Misidentification**: if the type of a name is a different species than the usage, the usage is a misidentification, not a synonym — databases must track this separately (see `herbarium_comparison_methods.md`).

## The Starting-Point Dates

The ICN establishes different starting dates for different groups, and these dates matter for priority:

- **Vascular plants and bryophytes**: 1 May 1753 — *Species Plantarum*, Linnaeus's starting point. Names published before this date are generally not validly published, though some pre-1753 names are conserved.
- **Algae**: 1 January 1886 — names published before this date for algae are generally not validly published, though some are conserved.
- **Fungi**: 1 January 1801 — names published before this date for fungi are generally not validly published, though some are conserved.
- **Fossil plants**: 1 January 1820 — names for fossil plants have a separate starting point.

These starting dates create exceptions: a name published in 1750 for a vascular plant is not validly published under strict rules, but may be conserved if it would otherwise be displaced; a name published in 1850 for an alga is not validly published but may be conserved. Understanding the starting-point dates is essential for interpreting priority in historical literature.

## Effective Publication in the Digital Age

The Melbourne Code (2011) and Shenzhen Code (2018) relaxed electronic publication requirements:

- **Electronic publications**: names may be published online if the work has an ISSN/ISBN, is archived permanently, and meets specific criteria.
- **Online databases**: names published in databases that issue unique identifiers and meet archival standards are effectively published.
- **Preprints**: preprints not meeting the criteria are not effectively published.
- **Websites**: names on websites without proper archival are not effectively published.

These provisions accommodate modern publishing while maintaining the requirement that names be permanently accessible.

## Valid Publication and Conservation

Valid publication is the foundation of botanical nomenclature:

- **Effective publication**: names must be published in a publicly distributed medium.
- **Description or diagnosis**: new names must include a description or diagnosis.
- **Type designation**: species and infraspecific names require types.
- **Priority**: the earliest validly published name has priority.
- **Conservation**: names may be conserved against strict priority.

These provisions ensure that names are stable, traceable, and unambiguous.

## Validity and Legitimacy in Practice

Validity and legitimacy are assessed in practice:

- **IPNI**: records all published names with validity status.
- **POWO/WFO**: select accepted names from validly published names.
- **Herbaria**: specimens must be identified with validly published names.
- **Databases**: invalid and illegitimate names must be flagged.

Validity and legitimacy are the foundation of botanical nomenclature; they ensure that names are stable and traceable.

## References

- Greuter, W., et al. (eds.). *International Code of Nomenclature for algae, fungi, and plants* (Shenzhen Code). Koeltz Botanical Books, 2018.
- McNeill, J., et al. (eds.). *International Code of Botanical Nomenclature* (Tokyo Code, 1993).
- Simpson, M. G. *Plant Systematics*. 3rd ed. Elsevier, 2019.
- Turland, N. J., et al. (eds.). *International Code of Nomenclature for algae, fungi, and plants* (Melbourne Code, 2011).
- International Plant Names Index (IPNI). ipni.org.
