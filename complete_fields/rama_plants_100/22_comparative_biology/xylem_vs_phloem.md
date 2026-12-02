---
title: Xylem vs. Phloem
corpus_id: plants
domain: 22_comparative_biology
subdomain: anatomy
subdomain_note: comparative
topic: xylem_vs_phloem
document_type: comparative
biological_scale: cellular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/22_comparative_biology/xylem_vs_phloem.md
---

**Xylem** and **phloem** are the two conducting tissues of vascular plants, specialized for opposite transport tasks: xylem moves water and dissolved minerals **upward** from roots to shoots driven by transpiration pull; phloem moves photosynthates and other solutes **bidirectionally** from sources to sinks driven by osmotic pressure gradients. They are functionally complementary but anatomically and physiologically distinct, and their coordination is essential to plant function.

## Transport direction and driving force

| Feature | Xylem | Phloem |
|---|---|---|
| Primary cargo | Water + dissolved minerals (nitrate, phosphate, K⁺, Ca²⁺) | Sucrose, amino acids, hormones, signaling molecules |
| Direction | Unidirectional: roots → shoots (occasionally reversed under stress) | Bidirectional: sources (leaves, storage organs) → sinks (roots, fruits, meristems) |
| Driving force | Transpiration pull (negative pressure, cohesion-tension) | Osmotic pressure gradient (pressure flow / Münch hypothesis) |
| Flow velocity | Fast: meters per hour to meters per day | Moderate: centimeters per hour |
| Energy requirement | Passive (no metabolic energy for bulk flow; repair costs energy) | Active loading at source (ATP or proton motive force); unloading varies |
| Cell type | Dead, lignified cells at maturity (tracheids, vessel elements) | Living cells (sieve tube elements + companion cells) |
| Wall structure | Lignified secondary walls; pits for lateral movement | Thin primary walls; sieve plates with pores; no lignin |

## Cellular structure

### Xylem

Xylem conducting cells are **dead at maturity** — their protoplasts degenerate, leaving hollow tubes strengthened by lignified secondary walls. Two cell types:

- **Tracheids**: long, tapered cells with bordered pits; found in all vascular plants. Water moves through pits laterally and through cell lumens longitudinally. Less efficient than vessels but mechanically stronger — important in conifers and for support.
- **Vessel elements**: short, wide cells with perforation plates; end walls dissolve or become perforated, forming continuous tubes. Found in most angiosperms and some ferns and gymnosperms (gnetophytes). More efficient water conduction but more vulnerable to embolism (air blockage).

Both are supported by **xylem parenchyma** (storage, lateral transport) and **xylem fibers** (support, in some taxa). See `pit_pair`, `tyloses`, `vessel_element`, `tracheary_element` in the glossary.

### Phloem

Phloem conducting cells are **living at maturity** but stripped of most organelles:

- **Sieve tube elements**: elongated cells connected end-to-end by **sieve plates** perforated with pores that allow cytoplasmic streaming between cells. The sieve element retains a thin layer of cytoplasm, mitochondria, and plastids but lacks a nucleus.
- **Companion cells**: nucleated cells adjacent to sieve elements, connected by plasmodesmata; they provide metabolic support, load/unload sugars, and maintain sieve tube function. In gymnosperms, the role is played by **albuminous cells** (Strasburger cells) and **proteinoplasts** — a convergent but non-homologous system.
- **Phloem parenchyma** and **phloem fibers** provide storage and support.

## Functional physiology

### Xylem transport: cohesion-tension

Water evaporates from leaf mesophyll (transpiration), creating negative pressure (tension) in the xylem. The water column is held together by **cohesion** (hydrogen bonding between water molecules) and adheres to xylem walls (**adhesion**), allowing the column to be pulled upward from roots to canopy. This mechanism requires no metabolic energy for bulk flow but is vulnerable to **cavitation** — air bubbles that break the water column — especially under drought or freeze-thaw cycles. See `cavitation`, `embolism`, `hydraulic_conductance` in the glossary.

### Phloem transport: pressure flow (Münch hypothesis)

Sugars (mostly sucrose) are actively loaded into sieve tubes at sources (leaves, storage organs) via proton-coupled symporters powered by ATP or proton gradients. This raises the osmotic pressure inside the sieve tube, drawing in water from the xylem and creating **turgor pressure**. At sinks (roots, fruits, meristems), sugars are unloaded, water follows by osmosis back to the xylem, and the pressure gradient drives bulk flow from source to sink. The hypothesis is well-supported but details of loading/unloading mechanisms (symplastic vs. apoplastic vs. mixed) vary among species.

## Ecological and evolutionary context

- **Vascular plants** are defined by these tissues; their evolution (in the Silurian–Devonian) enabled large size and complex body plans. The efficiency differences between tracheids (gymnosperms) and vessels (angiosperms) may have contributed to angiosperm dominance.
- **Secondary phloem** is produced by the vascular cambium alongside secondary xylem (wood); it is typically crushed and non-functional in older stems, while secondary xylem accumulates as wood.
- **Phloem** is a preferred food source for many insects and pathogens; its living sieve elements require protection — callose deposition seals wounded sieve plates, and some plants produce defensive proteins.
- **Xylem** is vulnerable to drought-induced embolism; plants have evolved refilling mechanisms, capacitance in wood, and anatomical traits (pit membrane structure, vessel grouping) to manage this risk.

## Exceptions and edge cases

- **Gymnosperms** lack vessels (except gnetophytes and some conifers) — they rely entirely on tracheids, trading hydraulic efficiency for mechanical safety.
- **Ferns and lycophytes** have both tissues but in simpler arrangement; fern xylem is often in discrete vascular bundles.
- **Some parasitic plants** have reduced or non-functional phloem/xylem (e.g., *Cuscuta*, *Orobanche*); others have highly modified vascular connections to hosts.
- **CAM and C4 plants** have specialized Kranz anatomy but use the same xylem/phloem transport.

## When each wins

Xylem's cohesion-tension system wins in tall plants and environments with reliable water supply; its vulnerability to embolism is the key constraint on height and drought tolerance. Phloem's pressure-flow system wins wherever long-distance distribution of photosynthates is needed — from leaves to roots, fruits, and storage organs — and is essential for all but the smallest plants. Neither works alone: the two are functionally integrated, with xylem supplying the water that drives phloem pressure gradients.

## The vascular cambium and tissue coordination

The vascular cambium produces both tissues in coordinated fashion — secondary xylem inward, secondary phloem outward. This coordination is essential: xylem must supply the water that drives phloem pressure flow, while phloem must supply the cambium and other sinks with photosynthates. Disruption of either tissue affects the other — phloem girdling (removal of a ring of bark) kills trees because photosynthates cannot reach roots, while xylem damage causes wilting because water cannot reach leaves.

The ratio of xylem to phloem varies among species and reflects hydraulic vs. transport priorities. Conifers have high xylem:phloem ratios (efficient water transport); angiosperms have lower ratios (more phloem for solute transport). Some plants show unusual arrangements — leaf traces, bicollateral bundles (cucurbits have phloem on both sides of xylem), and polymorphic bundles.

## Pathogen and pest interactions

Both tissues are targets for pathogens and pests. Xylem pathogens (e.g., *Xylella fastidiosa*, Dutch elm disease fungus *Ophiostoma*) block water transport causing wilting; phloem feeders (aphids, scale insects, leafhoppers) tap sieve tubes for sugars, transmitting viruses and phytoplasmas in the process. Plant defenses include tyloses (outgrowths that block xylem vessels), callose deposition at sieve plates, and production of defensive proteins in companion cells.

## Hydraulic architecture and vulnerability

Xylem vulnerability to **embolism** (air blockage) is a key constraint on plant function. When water stress causes cavitation, air bubbles form in xylem vessels and block water transport — this is the mechanism of drought-induced wilting and death. Plants have evolved multiple defenses: **pit membrane structure** (small pores that prevent air spread between cells), **vessel grouping** (vessels connected in groups so embolism is localized), **refilling mechanisms** (some plants can refill embolized vessels), and **capacitance** (wood parenchyma stores water that buffers transpiration demand).

Phloem has its own vulnerabilities: sieve tube blockage by callose (a polysaccharide that seals wounded sieve plates), protein plugging, and pathogen attack. The pressure-flow mechanism requires continuous source-sink gradients — disruption of either loading or unloading stops transport.

## References

- Esau, K. (1977) *Anatomy of Seed Plants*, 2nd ed. Wiley.
- Fahn, A. (1990) *Plant Anatomy*, 4th ed. Pergamon Press.
- Nobel, P.S. (2009) *Physicochemical and Environmental Plant Physiology*, 4th ed. Academic Press — transport mechanisms.
- Knoblauch, M. & Peters, W.S. (2018) Phloem transport: a review of the mechanics and physiology. *Plant Science* 275: 1–9.
- Tyree, M.T. & Zimmermann, M.H. (2002) *Xylem Structure and the Ascent of Sap*, 2nd ed. Springer — classic xylem reference.
