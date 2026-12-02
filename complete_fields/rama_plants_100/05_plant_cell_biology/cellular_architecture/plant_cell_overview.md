---
title: Plant Cell Overview
corpus_id: plants
domain: 05_plant_cell_biology
subdomain: cellular_architecture
topic: plant_cell_overview
document_type: foundations
biological_scale: cellular
geographic_scope: global — all seed plants and related streptophytes
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/05_plant_cell_biology/cellular_architecture/plant_cell_overview.md
---

A plant cell is a eukaryotic cell that, unlike an animal cell, is enclosed in a rigid extracellular matrix of polysaccharides, contains membrane-bound organelles dedicated to photosynthesis, starch storage, and hormone biosynthesis, and is interconnected to its neighbors through channels called plasmodesmata. This document introduces the architecture and defining features of the plant cell and situates the organelle-level topics covered elsewhere in this subfolder.

## The defining features of a plant cell

Three features distinguish a typical land-plant cell from other eukaryotic cells:

- **A cell wall.** Outside the plasma membrane lies a wall of cellulose, hemicellulose, pectin, and often lignin. The wall gives the cell its shape, resists the outward pressure of the turgid protoplast (turgor), and allows tissues to behave as structural hydrostats — columns of cells that support the plant without an internal skeleton. The composition and dynamics of the wall are treated in `cell_walls/`.
- **Plasmodesmata.** Cytoplasmic channels traverse walls between adjacent cells, linking the protoplasts into a symplastic continuum. See `cytoskeleton_and_plasmodesmata.md` and `cell_signaling/plasmodesmatal_transport.md`.
- **A large central vacuole.** Most mature cells possess a tonoplast-bounded vacuole that occupies the majority of the cell volume, stores ions, metabolites, pigments, and defense compounds, and maintains turgor. See `vacuoles_and_turgor.md`.

Photosynthesis additionally requires the **chloroplast**, described in `chloroplasts.md`. Two further features follow from the absence of animal-type centrosomes and of cell migration: plant cells do not crawl, so most differentiation and morphogenesis are accomplished by oriented cell division and anisotropic expansion rather than movement; and the endomembrane system carries an unusually heavy load of wall-polysaccharide secretion through the Golgi apparatus. Because cells cannot move, cell fate is largely determined by position within the tissue and by diffusible and symplastic signals rather than by cell sorting.

## Compartments of the plant cell

The plant cell is organized into membrane-enclosed compartments, each with a distinct biochemical role:

| Compartment | Key contents | Function |
|---|---|---|
| Cytosol | Enzymes, metabolites, cytoskeleton | General metabolism, signaling, protein synthesis |
| Nucleus | DNA, nucleolus, nuclear pores | Genome storage and regulated expression |
| Chloroplasts | Thylakoids, stroma, starch | Photosynthesis, amino acid and fatty acid synthesis, starch storage |
| Mitochondria | Cristae, matrix, alternative oxidase | Respiration, energy, amino acid and photorespiratory metabolism |
| Vacuole | Cell sap, tonoplast pumps | Turgor, storage, sequestration, detoxification |
| Endoplasmic reticulum | Ribosomes, calcium stores, P450 enzymes | Secretory protein synthesis, lipid synthesis, Ca²⁺ release |
| Golgi apparatus | Cisternae, glycosyltransferases | Polysaccharide and protein processing, sorting, secretion |
| Peroxisomes | Catalase, glycolate oxidase, PTS enzymes | Photorespiration, fatty acid β-oxidation, ROS detoxification |
| Plasma membrane | Transporters, channels, cellulose synthase rosettes | Boundary, transport, wall growth |
| Cell wall (extracellular) | Cellulose, hemicellulose, pectin, lignin | Structure, adhesion, defense |

Several organelles are unique to plants or occur in modified form. **Peroxisomes** host the photorespiratory cycle and glyoxylate cycle (gluconeogenesis from stored lipids in germinating seeds). **Glyoxysomes**, a peroxisome variant in oil-rich seeds, convert stored fatty acids to sugars. **Oil bodies** (oleosomes) are lipid droplets bounded by a single membrane derived from the ER.

## The protoplast and the two transport continua

The living contents of a plant cell — plasma membrane and everything inside it — are called the **protoplast**. The protoplasts of adjacent cells communicate through plasmodesmata, forming the **symplast**, in contrast to the apoplast: the continuum of cell walls and intercellular spaces through which water and solutes move freely without crossing a membrane. The apoplast–symplast distinction governs how plants distribute water, nutrients, and signals. In roots, the Casparian strip in the endodermis forces all water and nutrient uptake into the symplast at the root-shoot boundary — a selective checkpoint essential for nutrient homeostasis and exclusion of soil-borne toxins. Long-distance transport of sugars in the phloem, however, occurs in the apoplast of sieve elements rather than the symplast, because sieve plates block bulk cytoplasmic flow. The interplay of the two continua is a recurring theme in `cell_signaling/` and in the physiology of transport.

## Cell size, shape, and growth

Plant cells are typically 10–100 µm in their shorter dimension, with outliers such as cotton fibers (single cells reaching centimeters in length) and the giant cells of some aquatic plants and charophyte algae. Because cell walls constrain volume changes, growth occurs by **wall extension**: turgor pressure drives expansion while wall-loosening enzymes and orienting cytoskeletal arrays control the rate and direction. See `cell_walls/cell_wall_remodeling_and_expansion.md`.

Cell shape emerges from three coupled processes: the pattern of cell division in meristems, the orientation of cellulose microfibrils deposited at the plasma membrane (guided by cortical microtubules), and localized wall loosening. Guard cells, trichomes, vessel elements, and pollen tubes each illustrate how wall architecture alone can generate complex shapes without any cell migration.

## Developmental context

Most plant cells originate as small, densely cytoplasmic **meristematic cells** — actively dividing cells with large nuclei, small vacuoles, and few differentiated organelles. They differentiate into specialized types — epidermal, parenchyma, collenchyma, sclerenchyma, xylem, phloem, and secretory cells — described in `cell_types/`. Differentiation involves wholesale remodeling of organelles: chloroplasts differentiate into chromoplasts during fruit ripening (`chromoplasts_and_leucoplasts.md`), proplastids become amyloplasts in storage tissues, and sieve elements lose their nuclei and most organelles during phloem maturation. Many differentiated cells also undergo **endoreduplication** — repeated DNA replication without mitosis — producing polyploid nuclei that support high transcriptional output and large cell size.

## Relationship to the rest of the corpus

Cell biology in this corpus links upward to anatomy (`06_plant_anatomy_and_morphology/`), physiology (`07_plant_physiology/`), and development (`09_plant_development_and_reproduction/`), and downward to biochemistry (`12_plant_biochemistry/`) and genetics (`08_plant_genetics_and_genomics/`). The signaling documents in `cell_signaling/` bridge cell biology with whole-plant responses to light, hormones, pathogens, and wounding.

## References

- Taiz, L., Zeiger, E., Møller, I. M., & Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Buchanan, B. B., Gruissem, W., & Jones, R. L. (Eds.). (2015). *Biochemistry and Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Lodish, H., et al. (2021). *Molecular Cell Biology*, 8th ed. W. H. Freeman.
- Cosgrove, D. J. (2005). Growth of the plant cell wall. *Nature Reviews Molecular Cell Biology*, 6(11), 850–861.
