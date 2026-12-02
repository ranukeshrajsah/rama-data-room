---
title: The Nucleus and Nucleolus in Plant Cells
corpus_id: plants
domain: 05_plant_cell_biology
subdomain: cellular_architecture
topic: nucleus_and_nucleolus
document_type: foundations
biological_scale: cellular
geographic_scope: global — all eukaryotic plants
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/05_plant_cell_biology/cellular_architecture/nucleus_and_nucleolus.md
---

The nucleus is the membrane-bound compartment that houses the plant genome, organizes its transcription, and exports the RNA and ribosomal subunits that sustain cytoplasmic protein synthesis. The **nucleolus** is a subcompartment within the nucleus where ribosomal RNA is transcribed and ribosomal subunits are assembled. In most differentiated plant cells the nucleus is large and centrally located, but its size, shape, number, and ploidy vary dramatically during development and in specialized cells.

## Nuclear architecture

The nucleus is bounded by a **nuclear envelope** consisting of an inner and an outer membrane continuous with the endoplasmic reticulum, perforated by **nuclear pore complexes** (NPCs) — large protein assemblies that regulate all exchange between nucleus and cytoplasm. Transport through NPCs is mediated by **karyopherins**: importins move proteins bearing **nuclear localization signals** (NLS) into the nucleus, while exportins carry proteins and RNAs bearing **nuclear export signals** (NES) out, typically in complex with Ran-family GTPases. Because the genome encodes hundreds of transcription factors and most plant hormones act in the nucleus, regulated nucleocytoplasmic transport is a central control point in plant signaling; see `cell_signaling/hormonal_signaling_overview.md`.

Inside the envelope, chromatin alternates between dense, transcriptionally silenced **heterochromatin** and dispersed, transcriptionally permissive **euchromatin**. In many plant nuclei, heterochromatin concentrates around the nuclear periphery and adjacent to the nucleolus, while euchromatin occupies the interior — an organization broadly similar to the "open/closed" chromatin compartmentalization described in animal nuclei, though the details remain less well characterized. Unlike animal nuclei, plant nuclei often retain large amounts of repetitive DNA and form **chromocenters** — heterochromatic knobs containing centromeric and pericentromeric repeats — whose number and organization differ between species and ploidy levels. The spatial arrangement of chromosomes within the interphase nucleus (the "chromosome territory" hypothesis) is an active area of research in plants.

## The plant genome inside the nucleus

Land plants have comparatively large genomes — ranging from ~70 Mb in *Arabidopsis thaliana* to over 100 Gb in some lilies and *Paris japonica* — and their nuclei typically contain thousands of genes organized on chromosomes whose number varies widely across species (*Arabidopsis* has five pairs; wheat has 21 pairs). Plant genomes are rich in repetitive elements, transposable elements, and polyploid-derived gene redundancy, features that shape both genome evolution and nuclear organization.

A distinctive feature of many plant cells is the **endoreduplication** cycle: the genome is replicated without mitosis, producing nuclei with 4C, 8C, 16C, or even higher DNA content relative to the haploid (1C) value. Endoreplication is especially common in differentiated tissues — leaf mesophyll, endosperm, trichome cells, and some epidermal cells — and is thought to support high transcriptional output and large cell size without the cost of repeated mitosis. The decision to endoreplicate rather than divide is controlled by the cell-cycle machinery, particularly the **E2F/DP** transcription factors and **SIAMESE**-family CDK inhibitors that block mitotic exit; see `cell_types/meristematic_cells.md`.

Nuclear number is also variable: most cells are uninucleate, but some — such as certain trichomes, endosperm cells, and charophyte algae — are multinucleate, and the syncytial endosperm of many angiosperms results from nuclear division without cytokinesis. Nuclear migration within the cell, driven by actin-myosin motors and tethered to the ER and cytoskeleton, positions the nucleus in response to light, gravity, and developmental cues; in root hairs and guard cells nuclear position is tightly linked to cell polarity.

## The nucleolus

The nucleolus forms around clusters of **nucleolar organizer regions** (NORs) containing tandem repeats of ribosomal RNA genes — the 45S rDNA array in angiosperms, transcribed by RNA polymerase I. Within it, the ribosome biogenesis pathway proceeds in stages: pre-rRNA transcription, processing and modification by small nucleolar RNAs (snoRNAs) and ribonucleases, assembly with ribosomal proteins imported from the cytoplasm, and export of mature 40S and 60S subunits through nuclear pore complexes. The mature ribosomal subunits then reassociate in the cytoplasm into 80S cytoplasmic ribosomes — architecturally related to but distinct from the 70S ribosomes retained in plastids and mitochondria.

Nucleolar size correlates with ribosome demand: rapidly growing cells and cells with high protein-synthesis rates (secretory cells, endosperm, pollen tubes) have enlarged nucleoli, while quiescent cells have small ones. Environmental stresses — heat, drought, pathogen attack, ribosome biogenesis inhibitors such as actinomycin D — can reorganize or fragment the nucleolus, a phenomenon termed the **nucleolar stress response**. In plants this response is linked to cell-cycle arrest, activation of p53-independent stress pathways, and defense gene expression, though the mechanistic parallels with the animal p53 pathway are incomplete.

## Nucleus dynamics in plant cells

Plant nuclei are unusual in being able to move within the cell. In elongating root hairs, guard cells, developing trichomes, and pollen tubes, the nucleus migrates to positions dictated by the cytoskeleton — myosin motors walking along actin filaments and connections to the ER — and nuclear positioning influences cell polarity, auxin transport, and the direction of growth. Nuclear shape can also change: in some guard cells and epidermal cells the nucleus is lobed or flattened against the wall, while in suspension-cultured cells it rounds up.

## Nuclear envelope behavior during division

Unlike most animal cells, which undergo open mitosis with complete nuclear envelope breakdown, most plant cells divide within a largely intact nuclear envelope (**closed or semi-open mitosis**). The envelope remains associated with the spindle poles, the nucleolus disassembles, chromosomes condense, and the mitotic spindle forms within the nuclear space; partial envelope fenestration occurs to allow spindle microtubules access to chromosomes. After cytokinesis the daughter nuclei reform within their envelopes. Some plant species, particularly those with large genomes, exhibit more extensive envelope breakdown. See `cell_types/meristematic_cells.md` for mitotic mechanics and the phragmoplast.

## Nuclear–cytoplasmic communication

Because plants cannot move transcription factors between cells by diffusion through walls (they must traverse plasmodesmata), most nuclear-cytoplasmic communication is local. However, the nucleus is the integration point for signals arriving from the cytoplasm — Ca²⁺ transients, ROS bursts, hormone-receptor complexes, and kinase cascades — which are transduced into changes in transcription factor activity, chromatin state, and RNA processing. Retrograde signals from chloroplasts and mitochondria (ROS, metabolite levels, tetrapyrrole precursors) further modulate nuclear gene expression, linking organelle status to genome activity. These themes are developed in `cell_signaling/`.

## References

- Taiz, L., Zeiger, E., Møller, I. M., & Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Buchanan, B. B., Gruissem, W., & Jones, R. L. (Eds.). (2015). *Biochemistry and Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Crameri, A., et al. (2020). Nucleolar stress in plants. *Trends in Plant Science*, 25(5), 460–471.
- Franklin, F. C. H., & Roberts, M. C. (2021). The molecular genetics of plant nuclear organization. *Annual Review of Plant Biology*, 72, 199–227.
