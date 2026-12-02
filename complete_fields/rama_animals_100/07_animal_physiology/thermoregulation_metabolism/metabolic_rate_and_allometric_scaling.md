---
title: Metabolic Rate and Allometric Scaling in Animals
corpus_id: animals
domain: 07_animal_physiology
subdomain: thermoregulation_metabolism
subdomain_note: thermoregulation_metabolism
topic: metabolic_rate_and_allometric_scaling
anatomical_system: whole-body
document_type: foundations
biological_scale: organismal
geographic_scope: global — metabolic scaling across all animal taxa
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/07_animal_physiology/thermoregulation_metabolism/metabolic_rate_and_allometric_scaling.md
---

**Metabolic rate** — the rate at which an animal converts food into energy — is the single most important physiological variable linking biochemistry to ecology. It determines feeding requirements, activity capacity, growth rate, lifespan, and ecological niche. **Allometric scaling** — how metabolic rate changes with body size — is one of the most remarkable regularities in biology: across 27 orders of magnitude in body mass, from bacteria to whales, metabolic rate follows predictable power-law relationships. This document covers metabolic rate measurement, scaling laws, and their mechanistic and ecological implications.

## Measuring metabolic rate

Metabolic rate is measured as energy expenditure per unit time — typically in watts or kilocalories per day. Methods include:

### Direct calorimetry

- **Oxygen consumption** — indirect calorimetry measures O₂ consumption; energy = O₂ × caloric equivalent (~4.8 kcal/L O₂ for mixed substrate).
- **Heat production** — direct calorimetry measures heat output in a calorimeter; the gold standard but technically demanding.
- **Doubly labeled water (DLW)** — animals drink water labeled with deuterium and ¹⁸O; metabolic rate calculated from isotope turnover; used in free-living animals (field metabolic rate).

### Metabolic rate categories

- **Basal metabolic rate (BMR)** — minimum metabolic rate at rest, thermoneutral, post-absorptive; measured in endotherms.
- **Standard metabolic rate (SMR)** — metabolic rate at rest, thermoneutral, but without post-absorptive requirement; used for ectotherms (body temperature must be specified).
- **Field metabolic rate (FMR)** — metabolic rate in free-living animals under natural conditions; includes activity, thermoregulation, digestion.
- **Maximum metabolic rate (MMR)** — maximum sustainable metabolic rate during peak activity; measured during forced exercise.

## Allometric scaling: the power law

The relationship between metabolic rate (Y) and body mass (M) follows a power law: Y = aM^b, where b is the scaling exponent.

### Kleiber's law: the 3/4-power rule

The most famous scaling relationship is **Kleiber's law** (1932): metabolic rate scales as M^0.75 — larger animals use less energy per gram than smaller animals.

- **Implication** — a 70 kg human uses ~70^0.75 ≈ 24 units of power; a 0.03 kg mouse uses ~0.03^0.75 ≈ 0.07 units; per gram, the mouse uses ~7× more energy than the human.
- **Universality** — Kleiber's law applies across mammals, birds, and many other groups; the exponent is remarkably consistent (~0.67-0.80 depending on taxon and method).
- **Debate** — the exact exponent (0.67 vs 0.75 vs 0.8) and its mechanistic basis remain debated — see below.

### Other metabolic scaling relationships

- **Heart rate** — scales as M^-0.25; larger animals have slower heart rates.
- **Respiratory rate** — scales as M^-0.25; larger animals breathe slower.
- **Lifespan** — scales as M^~0.25-0.3; larger animals live longer.
- **Time to maturity** — scales as M^~0.25; larger animals mature slower.
- **Brain size** — scales as M^~0.67-0.75; larger animals have relatively smaller brains.
- **Gut size** — scales as M^~0.7-0.8; larger animals have relatively less gut surface.

These scaling relationships are interconnected — they form a coherent picture of how physiology scales with size.

## The scaling debate: mechanisms and controversies

Why does metabolic rate scale as M^0.75 rather than M^1 (isometric) or M^0.67 (surface)? Three main hypotheses:

### Surface law hypothesis (M^0.67)

- **Claim** — metabolic rate is limited by heat exchange across body surface; surface area scales as M^0.67.
- **Evidence** — early studies supported this; works for small animals where heat loss dominates.
- **Problem** — fails for large animals and for ectotherms (which don't maintain temperature); doesn't explain why exponent is ~0.75 not 0.67.

### Resource distribution network hypothesis (M^0.75)

- **Claim** — metabolic rate is limited by the efficiency of resource distribution networks (circulatory, respiratory); networks have fractal-like properties that optimize transport.
- **Evidence** — West, Brown & Enquist (1997) proposed this model; explains why exponent is ~0.75 (optimized network geometry).
- **Problem** — assumes networks are optimized for minimal energy; actual networks may not be perfectly optimized; doesn't explain all scaling relationships.

### Cell size and number hypothesis

- **Claim** — metabolic rate depends on cell size and number; larger animals have larger cells (not just more cells); cell size affects metabolic rate per cell.
- **Evidence** — some studies support this; explains variation in scaling across taxa.
- **Problem** — cell size doesn't always scale predictably; doesn't fully explain exponent.

The debate remains unresolved — likely the truth involves multiple mechanisms. The scaling exponent may not be a universal constant but varies by taxon, trait, and measurement method.

## Scaling and ecology

Metabolic scaling has profound ecological implications:

### Feeding ecology

- **Feeding rate** — scales with metabolic rate; larger animals eat more but less per gram.
- **Diet breadth** — larger animals tend to have broader diets (more food options per unit energy).
- **Trophic level** — metabolic scaling affects energy transfer efficiency between trophic levels.

### Life history

- **Lifespan** — larger animals live longer (M^~0.25); explained by lower metabolic rate per gram → slower aging.
- **Growth rate** — larger animals grow slower (M^~0.25); take longer to mature.
- **Reproductive rate** — larger animals have lower reproductive rates; trade-off between growth and reproduction.
- **Age at maturity** — larger animals mature later; explained by slower development.

### Population ecology

- **Population density** — inversely related to body size (larger animals have lower densities).
- **Carrying capacity** — larger animals have lower carrying capacities; resource limitation.
- **Extinction risk** — larger animals have higher extinction risk (slower reproduction, lower populations).

### Metabolic theory of ecology (MTE)

The **metabolic theory of ecology** uses metabolic scaling to predict ecological patterns:

- **Temperature dependence** — metabolic rate increases with temperature (Q10 effect); explains latitudinal gradients in biodiversity.
- **Body size** — metabolic scaling explains size-structured food webs and community organization.
- **Energy flow** — metabolic rate determines energy available for growth, reproduction, activity.

MTE has been successful in predicting some patterns but criticized for oversimplification — see uncertainties.

## Ectothermy vs endothermy: metabolic differences

Ectotherms and endotherms have fundamentally different metabolic strategies:

### Ectotherms

- **Lower metabolic rate** — at same body temperature, ectotherms have ~10× lower metabolic rate than endotherms.
- **Temperature-dependent** — metabolic rate increases with temperature (Q10 ~2-3); activity limited by temperature.
- **Lower food requirements** — can survive on less food; energy allocated to growth/reproduction rather than thermoregulation.
- **Higher conversion efficiency** — more energy goes to growth; ectotherms grow faster and reproduce earlier.

### Endotherms

- **Higher metabolic rate** — maintain high body temperature regardless of environment.
- **Temperature-independent** — metabolic rate relatively constant across environmental temperatures.
- **Higher food requirements** — require 5-10× more food than ectotherms at same size.
- **Lower conversion efficiency** — more energy goes to thermoregulation; slower growth, later maturity.

The trade-off: endothermy enables sustained high activity and expanded niche but costs energy; ectothermy is energetically efficient but limits activity.

## Comparative metabolic diversity

Metabolic strategies vary across animal groups:

- **Mammals** — endothermic; high metabolic rate; diverse strategies (hibernation, torpor, migration).
- **Birds** — endothermic; very high metabolic rate (especially during flight); efficient respiratory system.
- **Reptiles** — ectothermic; low metabolic rate; behavioral thermoregulation.
- **Amphibians** — ectothermic; cutaneous respiration supplements metabolism.
- **Fish** — ectothermic; diverse strategies (tuna regional endothermy, Antarctic fish antifreeze).
- **Insects** — ectothermic; tracheal respiration limits size; some regional endothermy in flight muscles.
- **Marine invertebrates** — diverse; many have low metabolic rates; some (squid, octopus) have high rates.

## Uncertainties and active research

- The exact scaling exponent and its mechanistic basis remain debated — the quarter-power law is famous but not universal.
- How metabolic scaling varies across life stages (ontogenetic scaling) is incompletely understood.
- The role of temperature in scaling — how ectotherms vs endotherms scale differently — is being investigated.
- The relationship between metabolic rate and disease susceptibility is an emerging area.
- The evolutionary origins of metabolic scaling — whether it evolved for efficiency, constraint, or other reasons — is debated.
- The applicability of MTE to real ecosystems is debated — critics argue it's oversimplified.

## References

- Kleiber, M. (1932). Body size and metabolism. *Hilgardia* 6: 315–351.
- West, G. B., Brown, J. H. & Enquist, B. J. (1997). A general model for the origin of allometric scaling laws in biology. *Science* 276: 122–126.
- Schmidt-Nielsen, K. (1984). *Scaling: Why is Animal Size So Important?* Cambridge University Press.
- Peters, R. H. (1983). *The Ecological Implications of Body Size*. Cambridge University Press.
- Brown, J. H. et al. (2004). Toward a metabolic theory of ecology. *Ecology* 85: 1771–1789.
