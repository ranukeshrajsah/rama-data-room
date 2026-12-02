---
title: Source Registry — Taxonomy, Databases, and Evidence Authorities
corpus_id: plants
domain: 28_sources_and_references
subdomain: sources
biological_scale: multi
document_type: dataset
evidence_type: taxonomy
confidence: high
last_reviewed: 2026-11-30
sources: this registry itself catalogs sources; see each entry
corpus_path: complete_fields/rama_plants_100/28_sources_and_references/source_registry.md
---

# Source Registry

This registry catalogs the source *types* used across the Rama plants corpus, their roles, identifiers, and reliability tiers. It implements the corpus's source strategy: taxonomic backbones come from maintained databases and classification systems; scientific claims come from peer-reviewed literature and standard textbooks; applied claims are tagged by evidence level. Individual documents cite specific works in their References sections; this file catalogs the *classes* of sources and when to prefer each.

## Reliability tiers (A–E)

Per the corpus charter's source strategy, sources are assigned tiers:

- **Tier A — Maintained taxonomic/nomenclatural authorities.** Databases and classification systems that are continuously updated by expert communities (POWO, WFO, IPNI, APG IV, PPG I). Authoritative for names, placements, and circumscription.
- **Tier B — Peer-reviewed literature.** Journal articles, monographs, and reviews in botanical/systematic/physiological/ecological journals. Authoritative for mechanisms and findings, subject to normal scientific scrutiny.
- **Tier C — Standard textbooks and synthetic works.** Graduate-level textbooks, flora/family treatments, handbooks. Authoritative for consensus knowledge and synthesis; may lag primary literature.
- **Tier D — Grey literature and databases with variable curation.** GBIF, iNaturalist, regional databases, government reports, NGO assessments. Useful for distribution and occurrence data; verify taxonomy and methodology.
- **Tier E — Traditional knowledge and non-peer-reviewed sources.** Ethnobotanical reports, traditional medicine texts, popular accounts. Used only with `traditional-knowledge` or `unverified-report` evidence tags; never conflated with clinical evidence.

## Taxonomic and nomenclatural sources

| Source | Role | Identifier / URL | Tier |
|---|---|---|---|
| Plants of the World Online (POWO) | Accepted names, family/order placement, distribution for vascular plants | https://powo.science.kew.org — Kew | A |
| World Flora Online (WFO) | Global flora backbone; taxonomic consensus | https://www.worldfloraonline.org | A |
| International Plant Names Index (IPNI) | Nomenclatural authority; publication details for plant names | https://www.ipni.org | A |
| Angiosperm Phylogeny Group IV (APG IV, 2016) | Angiosperm ordinal/family classification | *Botanical Journal of the Linnean Society* 181:1–20 | A |
| PPG I (2016) | Fern and lycophyte family classification | *Journal of Systematics and Evolution* 54:563–603 | A |
| Chase & Reveal (2009, updated) | Gymnosperm classification | *Botanical Journal of the Linnean Society* 161:122–127 | A |
| Linear sequence of ferns (PPG I) | Ordered family/genus sequence for ferns | Christenhusz et al. 2011/2018, *Phytotaxa* | A |
| AlgaeBase | Algal nomenclature and taxonomy | https://www.algaebase.org | A |
| Bryophyte databases (e.g., Tropicos, GBIF bryophytes) | Bryophyte names and distribution | https://www.tropicos.org; https://www.gbif.org | A/D |
| Grass Phylogeny Working Group (GPWG II, 2012) | Grass subfamily/tribe classification | *Cladistics* 28:373–457 | A |
| Legume Phylogeny Working Group (LPWG, 2017) | Fabaceae generic/subgeneric classification | *Phytotaxa* 229(1):6–30 | A |
| Angiosperm Phylogeny Website (Stevens) | APG topology visualization and synapomorphies | http://www.mobot.org/MOBOT/research/APweb/ | B (synthesis of A) |

## Biodiversity and occurrence databases

| Source | Role | Identifier / URL | Tier |
|---|---|---|---|
| GBIF (Global Biodiversity Information Facility) | Occurrence records, species distribution models | https://www.gbif.org | D |
| iNaturalist | Community science observations, images | https://www.inaturalist.org | D |
| Encyclopedia of Life (EoL) | Species pages aggregating multiple sources | https://eol.org | D |
| TRY Plant Trait Database | Global plant functional trait measurements | https://www.try-db.net | B/D (peer-reviewed compilations) |
| LEDA Traitbase | European plant trait database | https://uol.de/lda | D |
| GPI (Global Pollen Project) | Palynology reference | https://palynology.uconn.edu | B |
| Neotoma Paleoecology Database | Pollen and paleoecological records | https://www.neotomadb.org | B |
| MORPHBANK / MorphoSource | 3D morphological data | https://www.morphosource.org | D |

## Conservation and assessment sources

| Source | Role | Identifier / URL | Tier |
|---|---|---|---|
| IUCN Red List of Threatened Species | Global conservation status assessments | https://www.iucnredlist.org | A (for categories; methodology peer-reviewed) |
| CITES Appendices | International trade regulations for endangered species | https://cites.org | A (regulatory) |
| National Red Lists (e.g., USFWS, NatureServe, national botanical societies) | Regional conservation assessments | Various | B/A (varies by country) |
| BirdLife/plant specialist groups | Taxon-specific conservation assessments | Various | B |
| WWF Ecoregions | Terrestrial ecoregion classification | https://www.worldwildlife.org/ecoregions | B |
| UNEP-WCMC | Global biodiversity assessments, protected areas | https://www.unep-wcmc.org | B |

## Sequence and genomic databases

| Source | Role | Identifier / URL | Tier |
|---|---|---|---|
| GenBank/NCBI | Nucleotide and protein sequences | https://www.ncbi.nlm.nih.gov/genbank | A (for sequences; submissions vary) |
| Ensembl Plants | Annotated plant genomes | https://plants.ensembl.org | A/B |
| Phytozome | Annotated plant genomes (JGI) | https://phytozome.jgi.doe.gov | A/B |
| PLAZA | Comparative genomics platform | https://plaza.psb.ugent.be | B |
| OneKP / 1KP | Transcriptome data for ~1,000 plant species | https://www.onekp.com | B |
| 1001 Genomes (Arabidopsis) | Natural variation panel | https://1001genomes.org | B |
| Gramene | Grass comparative genomics | https://www.gramene.org | B |

## Literature and scholarly sources

| Source | Role | Identifier / URL | Tier |
|---|---|---|---|
| Web of Science / Scopus | Citation databases for literature search | https://www.webofscience.com; https://www.scopus.com | A (indexing) |
| Google Scholar | Broad literature search | https://scholar.google.com | B (indexing; verify sources) |
| JSTOR / Project MUSE | Historical and humanities literature | https://www.jstor.org | B |
| PubMed / PubMed Central | Biomedical literature (includes plant-medicine) | https://pubmed.ncbi.nlm.nih.gov | A/B |
| BioOne / JSTOR Plant Science | Botanical journal aggregators | https://www.bioone.org | A/B |
| Directory of Open Access Journals (DOAJ) | Open-access journal directory | https://doaj.org | B |
| Preprint servers (bioRxiv, SSRN) | Recent research before peer review | https://www.biorxiv.org | B (unreviewed) |

## Textbooks and synthetic works (Tier C examples)

| Work | Role | Tier |
|---|---|---|
| Raven, Evert & Eichhorn, *Biology of Plants*, 8th ed. | Standard plant biology textbook | C |
| Graham, Graham & Wilcox, *Plant Biology*, 5th ed. | Standard plant biology textbook | C |
| Mauseth, *Botany: An Introduction to Plant Biology*, 6th ed. | Introductory botany textbook | C |
| Niklas, *Plant Biomechanics*, 2nd ed. | Plant biomechanics synthesis | C |
| Larcher, *Physiological Plant Ecology*, 4th ed. | Plant-environment interactions | C |
| Smith & Read, *Mycorrhizal Symbiosis*, 3rd ed. | Mycorrhizal biology synthesis | C |
| Grant, *The Evolution of Annual Plants* | Plant life-history evolution | C |
| Briggs & Walters, *Plant Variation and Evolution*, 5th ed. | Plant evolution textbook | C |
| Judd et al., *Plant Systematics: A Phylogenetic Approach*, 4th ed. | Plant classification textbook | C |
| Heywood et al. (eds), *Flowering Plant Families of the World* | Family treatments | C |
| Kubitzki (ed.), *The Families and Genera of Vascular Plants* | Monographic family treatments | C |
| Flora treatments (Flora of North America, Flora of China, Flora Europaea) | Regional taxonomic floras | A/C (for taxonomy; regional scope) |
| Stevens, *Angiosperm Phylogeny* (APweb) | Phylogenetic synthesis | B/C |

## Monographs and specialist works (Tier B/C)

| Work | Domain | Tier |
|---|---|---|
| Chase, *Families of Flowering Plants* | Family morphology | C |
| Gentry, *A Field Guide to the Families and Genera of Woody Plants of NW South America* | Neotropical taxonomy | C |
| Brummitt, *Vascular Plant Families and Genera* | Family/genera counts | C |
| Mabberley, *Mabberley's Plant-Book*, 4th ed. | General plant reference | C |
| Hickey & King, *The Cambridge Illustrated Glossary of Botanical Terms* | Botanical terminology | C |
| Beentje, *The Kew Plant Glossary* | Botanical terminology | C |
| Proctor et al., *The Natural History of Pollination* | Pollination biology | C |
| Faegri & van der Pijl, *Principles of Pollination Ecology* | Pollination biology | C |
| Janzen, various papers on coevolution | Coevolution and mutualism | B |
| Ehrlich & Raven, *Butterflies and Plants* | Coevolution classic | B |
| Tilman, *Resource Competition and Community Structure* | Plant ecology theory | B/C |
| Crawley, *Plant Ecology* | Plant ecology textbook | C |
| Begon, Harper & Townsend, *Ecology: From Individuals to Ecosystems* | General ecology | C |
| Silvertown, *Plant Life History and Population Biology* | Plant demography | C |
| Grime, *Plant Strategies, Vegetation Processes, and Ecosystem Properties* | Plant strategy theory | B/C |
| Westoby et al., leaf economics spectrum papers | Functional traits | B |
| Díaz et al., *The Global Spectrum of Plant Form and Function* | Global traits | B |
| Pellmyr & Bruce, yucca moth papers | Obligate mutualism | B |
| Kjellberg et al., fig wasp papers | Obligate mutualism | B |
| Selosse et al., mycoheterotrophy reviews | Parasitic plants | B |
| Westwood et al., parasitic plant reviews | Parasitism | B |
| Givnish et al., carnivorous plant phylogeny | Carnivory evolution | B |
| Ellison & Gotelli, carnivorous plant ecology | Carnivory ecology | B/C |
| Ward &Springsure, seagrass reviews | Marine angiosperms | B |
| Orth et al., seagrass ecosystem services | Seagrass ecology | B |
| Donato et al., mangrove carbon | Blue carbon | B |
| Alongi, mangrove ecology | Mangroves | C/B |
| Berkelmans et al., coral reef connectivity | Marine ecosystems | B |

## Ethnobotanical and traditional sources (Tier E)

| Source type | Role | Tier |
|---|---|---|
| Ethnobotanical surveys and databases | Traditional plant uses | E |
| Traditional medicine texts (e.g., Ayurveda, Traditional Chinese Medicine, Unani) | Traditional medicinal knowledge | E |
| Indigenous knowledge documentation | Cultural plant knowledge | E |
| Historical herbals and pharmacopeias | Historical plant uses | E/C |
| Popular ethnobotany literature | General public | E |

**Important:** Tier E sources are never used alone for medical claims; they document traditional use only. Clinical evidence requires Tier A/B sources (peer-reviewed clinical trials, systematic reviews).

## News, policy, and institutional sources

| Source | Role | Tier |
|---|---|---|
| FAO (Food and Agriculture Organization) | Crop statistics, food security | B (statistics); methodology varies |
| USDA (US Department of Agriculture) | Crop data, plant hardiness zones | B |
| CGIAR centers (IRRI, CIMMYT, ICRISAT) | Crop improvement research | B |
| Royal Botanic Gardens, Kew | Plant diversity, conservation | A/B |
| Missouri Botanical Garden | Plant data, horticulture | B |
| National botanical gardens and herbaria | Specimen data, regional floras | A/B |
| Government environmental agencies | Conservation policy, species listings | B |
| IPCC reports | Climate change impacts on plants | A/B (consensus synthesis) |

## Preprints and unreviewed sources

| Source | Role | Tier |
|---|---|---|
| bioRxiv | Biology preprints | B (unreviewed) |
| medRxiv | Medical preprints | B (unreviewed) |
| SSRN | Social science preprints | D/E (varies) |
| ResearchGate/Academia.edu | Author-uploaded papers | D (verify publication status) |
| Conference abstracts | Recent research | D (unreviewed) |

## Fabrication policy

Per the corpus charter, **fabricated citations are prohibited**. Every document must:

1. Cite real, verifiable sources with sufficient detail to locate them (author, title, journal/book, year, DOI where known).
2. Distinguish between peer-reviewed literature (Tier A/B), textbooks (Tier C), databases (Tier D), and traditional/unverified sources (Tier E).
3. For databases, cite the database name and version/access date.
4. For taxonomic claims, cite the backbone authority (POWO, APG IV, PPG I) and access date.
5. For conservation status, cite IUCN Red List and assessment date.
6. Never invent DOIs, page numbers, or publication details.
7. When uncertain of a specific source, cite the standard textbook or review instead.

## References

This registry synthesizes the corpus charter's evidence policy and standard bibliographic practice. For specific citation formats, see `citation_style_guide.md`.
