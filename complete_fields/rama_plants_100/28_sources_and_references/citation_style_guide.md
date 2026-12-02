---
title: Citation Style Guide for the Plants Corpus
corpus_id: plants
domain: 28_sources_and_references
subdomain: citations
biological_scale: multi
document_type: methodology
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see STYLE_GUIDE.md; this guide operationalizes it
corpus_path: complete_fields/rama_plants_100/28_sources_and_references/citation_style_guide.md
---

# Citation Style Guide

This guide defines how sources are cited within corpus documents, complementing `STYLE_GUIDE.md` §3 (References section requirement) and `source_registry.md` (source tiers). The goal is consistency, verifiability, and honest representation of evidence strength.

## 1. General principles

1. **Every substantive document ends with a `## References` section.** References are listed at the end, not inline (unlike some scientific styles). Inline citations use author-year or short-form references that match the final list.
2. **Real sources only.** Never fabricate citations, DOIs, page numbers, or publication details. If a specific source cannot be recalled reliably, cite the standard textbook or review instead.
3. **Match citation style to source type.** Journal articles, books, databases, web resources, and grey literature each have standard formats (below).
4. **Hedge appropriately.** If a claim depends on a single study or contested finding, say so in the text ("evidence is limited", "one study suggests") and cite accordingly.
5. **Taxonomic claims cite backbone authorities.** POWO/WFO/APG IV/PPG I are cited with access dates for names and placements.
6. **Conservation claims cite IUCN with assessment dates.** Categories change; always note when assessed.
7. **Traditional knowledge is labeled as such.** Ethnobotanical and traditional medicine sources are cited as `traditional-use` evidence, never as clinical evidence.

## 2. Reference list format

References are listed alphabetically by first author (or by title for anonymous works) at the end of each document under `## References`. Use hanging indent or bullet format consistently.

### Journal articles

```
Author AA, Author BB. Year. Article title. *Journal Name* Volume(Issue):pages. DOI (if known).
```

Example:
```
Putterill J, Laurenson B, Macknight R, Snead N, Simpson G. 1995. The CONSTANS gene of Arabidopsis promotes flowering and encodes a protein showing similarity to zinc finger transcription factors. *Cell* 80(6):847–857.
```

### Books

```
Author AA. *Title: Subtitle*, Edition. Publisher, Year.
```

Example:
```
Raven PH, Evert RF, Eichhorn SE. *Biology of Plants*, 8th ed. W.H. Freeman, 2005.
```

### Book chapters

```
Author AA. Year. Chapter title. In: Editor AA (ed). *Book Title*, Edition, pp. X–Y. Publisher.
```

### Edited volumes

```
Editor AA (ed). *Book Title*, Edition. Publisher, Year.
```

### Databases and web resources

```
Database Name. Version or access date. URL or stable identifier.
```

Examples:
```
Kew Science. Plants of the World Online (POWO). Accessed 2026-11. https://powo.science.kew.org
Angiosperm Phylogeny Group. 2016. An update of the Angiosperm Phylogeny Group classification for the orders and families of flowering plants: APG IV. *Botanical Journal of the Linnean Society* 181:1–20.
IUCN. 2023. The IUCN Red List of Threatened Species. Version 2023-1. https://www.iucnredlist.org
```

### Conference proceedings and grey literature

```
Author AA. Year. Title. In: *Proceedings of Conference Name*, pp. X–Y. Publisher/Organization, Location.
```

Or for reports:
```
Organization. Year. *Report Title*. Organization, Location. URL (if available).
```

### Preprints

```
Author AA. Year. Title. *bioRxiv* (or other server). DOI or URL. Preprint (not peer-reviewed).
```

## 3. In-text citation conventions

### Author-year (preferred for narrative text)

Use author-year for most citations in prose:

```
The CONSTANS gene promotes flowering under long-day conditions (Putterill et al. 1995).
```

For multiple authors:
```
Smith & Read (2008) describe the mycorrhizal symbiosis in detail.
```

For three or more authors:
```
Multiple studies have shown... (Cornelissen et al. 2003; Kattge et al. 2011).
```

### Numeric (for datasets and tables)

For datasets and tables, numeric citations may be used:

```
Source [1] provides the family counts; see also [2,3].
```

With the reference list numbered accordingly.

### Database citations

For databases, cite the database name and access date:

```
According to POWO (accessed 2026-11), *Arabidopsis thaliana* belongs to family Brassicaceae.
```

Or in references:
```
Kew Science. Plants of the World Online (POWO). Accessed 2026-11. https://powo.science.kew.org
```

### Taxonomic citations

For taxonomic placements:

```
APG IV (2016) places Asteraceae in order Asterales.
```

Or:
```
*Drosera* is placed in family Droseraceae, order Caryophyllales, following APG IV (2016) and POWO (accessed 2026-11).
```

### Conservation citations

For IUCN categories:

```
*Sequoiadendron giganteum* is listed as Endangered (EN) on the IUCN Red List (assessed 2020; verify current status).
```

### Traditional use citations

For ethnobotanical sources:

```
Traditional use of *Artemisia annua* for malaria is documented in Chinese medical texts (Ge Hong, ~340 CE; see `16_ethnobotany/`).
```

Note: cite the historical source and modern ethnobotanical documentation separately if both are used.

## 4. Special cases

### Species names in citations

Italicize scientific names in citations:

```
*Arabidopsis thaliana* (L.) Heynh. is the model plant for flowering time studies.
```

For species with authorities:
```
*Sequoiadendron giganteum* (Lindl.) J.Buchholz
```

### Gene and protein names

Italicize gene symbols, romanize protein names:

```
The *FT* gene encodes the FT protein (florigen).
```

### Chemical names

Common names are fine; systematic names when precision needed:

```
Artemisinin (a sesquiterpene lactone) is produced by *Artemisia annua*.
```

### Abbreviations

Define on first use:

```
Arbuscular mycorrhizal (AM) fungi form symbioses with most land plants.
```

Then use abbreviation thereafter.

## 5. Evidence level labels

When citing sources for applied topics, use explicit evidence-level labels:

- **Traditional use:** "Traditional use is documented (Ge Hong, ~340 CE; see `16_ethnobotany/`)."
- **Preclinical evidence:** "In vitro studies suggest... (Smith et al. 2020)."
- **Clinical evidence:** "Randomized controlled trials show... (Jones et al. 2019)."
- **Established agronomic practice:** "Widely cultivated for... (FAO 2023)."

Never conflate these levels. A compound with traditional use is not the same as one with clinical evidence.

## 6. Common citation errors to avoid

1. **Fabricated citations.** Never invent authors, titles, journals, DOIs, or page numbers.
2. **Wrong publication years.** Verify years; classic papers may have different publication dates than commonly cited.
3. **Misattributed quotes.** Paraphrase rather than quote when unsure of exact wording.
4. **Outdated taxonomic names.** Use current accepted names per POWO/APG IV; note synonyms if relevant.
5. **Conflating evidence levels.** Traditional use ≠ clinical evidence; preclinical ≠ clinical.
6. **Missing access dates for databases.** Databases change; always note when accessed.
7. **Inconsistent formatting.** Use consistent citation style throughout a document.

## 7. Examples of good citations

### Example 1: Mechanism claim

```
The CONSTANS protein activates *FT* transcription under long-day conditions (Putterill et al. 1995; Kobayashi & Weigel 1998).
```

References:
```
Putterill J, Laurenson B, Macknight R, Snead N, Simpson G. 1995. The CONSTANS gene of Arabidopsis promotes flowering and encodes a protein showing similarity to zinc finger transcription factors. *Cell* 80(6):847–857.
Kobayashi Y, Weigel D. 1998. The *CO* gene encodes a light-regulated, nuclear-imported protein that represses flowering. *Nature* 393:680–683.
```

### Example 2: Taxonomic claim

```
*Asteraceae* is placed in order Asterales following APG IV (2016) and POWO (accessed 2026-11).
```

References:
```
Angiosperm Phylogeny Group. 2016. An update of the Angiosperm Phylogeny Group classification for the orders and families of flowering plants: APG IV. *Botanical Journal of the Linnean Society* 181:1–20.
Kew Science. Plants of the World Online (POWO). Accessed 2026-11. https://powo.science.kew.org
```

### Example 3: Conservation claim

```
*Sequoiadendron giganteum* is listed as Endangered (EN) on the IUCN Red List (assessed 2020; verify current status).
```

References:
```
IUCN. 2020. *Sequoiadendron giganteum*. The IUCN Red List of Threatened Species 2020. https://www.iucnredlist.org/species/... (accessed 2026-11).
```

### Example 4: Traditional use

```
*Artemisia annua* has been used in traditional Chinese medicine for fever and malaria since at least the 4th century CE (Ge Hong, *Emergency Formulas*, ~340 CE; see `16_ethnobotany/`).
```

References:
```
Ge Hong. ~340 CE. *Zhouhou Beiji Fang* (Emergency Formulas). (Historical text; cited via modern translations and ethnobotanical reviews.)
See `16_ethnobotany/` for modern documentation of Artemisia traditional uses.
```

## 8. References

- STYLE_GUIDE.md (this corpus) — overall authoring standards.
- CORPUS_CHARTER.md — evidence policy and citation requirements.
- source_registry.md — source types and reliability tiers.
- Publication Manual of the American Psychological Association (APA). Various editions. (Author-date style basis.)
- Chicago Manual of Style. Various editions. (Alternative citation style.)
