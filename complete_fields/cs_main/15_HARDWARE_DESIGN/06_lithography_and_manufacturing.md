---
id: "15-06"
title: "Lithography and Semiconductor Manufacturing: From Design to Silicon"
domain: "Hardware Design"
subdomain: "Manufacturing"
abstract: "A detailed treatment of lithography and semiconductor manufacturing: the process of turning designs into silicon. Covers photolithography (UV, EUV, immersion), process nodes, mask making, wafer fabrication, yield, and the economics of semiconductor manufacturing."
keywords: ["lithography", "EUV", "semiconductor manufacturing", "process node", "mask", "wafer", "yield", "fabrication"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.7"
sources:
  - "Plummer et al., 'Silicon VLSI Technology'"
  - "Sze & Ng, 'Physics of Semiconductor Devices'"
  - "ASML/TSMC/Samsung documentation"
evidence_class: "widely_accepted_practice"
related: ["14-10", "15-05"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/15_HARDWARE_DESIGN/06_lithography_and_manufacturing.md
document_type: document
last_reviewed: 2026-11-25
---

# Lithography and Semiconductor Manufacturing

## 1. The Manufacturing Challenge

Transforming a chip design into silicon requires:

- **Patterning**: create nanoscale features.
- **Doping**: control semiconductor properties.
- **Metallization**: create interconnects.
- **Yield**: manufacture billions of working chips.

Modern chips have features as small as **2-3 nanometers** — about 30 atoms
wide. Manufacturing at this scale is extraordinarily complex and expensive.

## 2. Process Nodes

**Process node** refers to the minimum feature size:

- **Historical**: 180nm, 130nm, 90nm, 65nm, 45nm, 32nm, 22nm, 14nm, 10nm,
  7nm, 5nm, 3nm.
- **Modern**: 7nm, 5nm, 3nm, 2nm (emerging).
- **Note**: node names are marketing; actual dimensions vary.

Each node shrinks transistors, improving performance/power but increasing
cost and complexity.

## 3. Photolithography

**Lithography** is the most critical manufacturing step — it patterns
features on silicon.

### Process

1. **Photoresist coating**: apply light-sensitive material.
2. **Exposure**: UV/EUV light through mask.
3. **Development**: remove exposed/unexposed resist.
4. **Etching**: transfer pattern to underlying layer.

### Wavelengths

- **G-line** (436nm), **I-line** (365nm): older nodes.
- **KrF** (248nm): 90nm-130nm nodes.
- **ArF** (193nm): 22nm-7nm nodes.
- **EUV** (13.5nm): 7nm and below.

### Immersion Lithography

- **Water between lens and wafer**: improves resolution.
- **Enables**: 193nm ArF to reach 7nm nodes.

### Multi-Patterning

- **Split features**: multiple masks for same layer.
- **SADP (Self-Aligned Double Patterning)**: creates finer features.
- **LELE (Litho-Etch-Litho-Etch)**: multiple exposure/etch cycles.

Multi-patterning increases cost and complexity but enables smaller features.

## 4. EUV Lithography

**EUV (Extreme Ultraviolet)** uses 13.5nm wavelength:

- **Smaller features**: enables 7nm, 5nm, 3nm nodes.
- **Complex**: requires vacuum, special optics, tin plasma source.
- **Expensive**: $150M+ per tool.
- **Only supplier**: ASML (Netherlands) has monopoly.

EUV is essential for leading-edge nodes; only a few companies can use it.

## 5. Wafer Fabrication

### Front-End (FEOL)

- **Transistor formation**: diffusion, gate oxide, source/drain.
- **Isolation**: shallow trench isolation (STI).

### Middle-End (MEOL/MOL)

- **Contacts**: connect transistors to metal.
- **Local interconnect**: first metal layers.

### Back-End (BEOL)

- **Interconnect**: multiple metal layers.
- **Dielectric**: low-k materials for speed.
- **Vias**: vertical connections.

Modern chips have **10-20+ metal layers**.

## 6. Mask Making

**Photomasks** are the templates for lithography:

- **Cost**: $1M-$10M+ per mask set.
- **Lead time**: weeks-months.
- **Complexity**: multi-patterning requires multiple masks.

Mask cost is a major NRE expense for ASIC design.

## 7. Yield and Defects

**Yield** is the percentage of working chips:

- **Defects**: particles, process variations.
- **Parametric yield**: chips meet timing/power specs.
- **Functional yield**: chips work correctly.

Yield improvement techniques:

- **Design for manufacturability (DFM)**: design rules, redundancy.
- **Error correction**: ECC, redundancy.
- **Binning**: grade chips by performance.

## 8. Advanced Packaging

Packaging is part of manufacturing:

- **Wafer-level packaging**: package before dicing.
- **2.5D/3D**: advanced integration (see 15-05).
- **Chiplets**: modular dies.

## 9. Economics

- **Fab cost**: $10B-$20B+ for leading-edge fab.
- **Process cost**: per-wafer cost increases with node.
- **Break-even**: advanced nodes need high volume.
- **Only few players**: TSMC, Samsung, Intel (limited).

## 11. Worked Example: EUV Lithography Process

Extreme Ultraviolet (EUV) lithography uses 13.5nm wavelength light:

```
Light source: CO2 laser → tin droplets → plasma → EUV photons
Optics: multilayer mirrors (Mo/Si, ~40 layers) — no lenses (EUV absorbed)
Mask: reflective (not transmissive) — multilayer + absorber pattern
Resist: chemically amplified, ~20nm thick
```

**Why EUV:**
- 13.5nm wavelength enables ~13nm half-pitch resolution.
- Multi-patterning (SADP, LELE) with 193nm immersion can reach ~7nm but
  requires 4–6 mask steps per layer — EUV does it in 1–2.
- Cost: EUV scanner ~$150M vs. ~$50M for immersion — but fewer masks
  reduce total cost for advanced nodes.

## 12. Process Node Comparison

| Node | Transistor pitch | Metal layers | Mask cost | Key features |
|---|---|---|---|---|
| 28nm | ~90nm | 9-10 | ~$500K | Mature, cheap, power-hungry |
| 16nm | ~50nm | 10-13 | ~$1M | FinFET introduction |
| 10nm | ~35nm | 13-15 | ~$2M | First EUV (Samsung) |
| 7nm | ~25nm | 13-15 | ~$3M | EUV mainstream (TSMC N7) |
| 5nm | ~20nm | 15-17 | ~$5M | GAA transistors (Samsung) |
| 3nm | ~15nm | 15-17 | ~$10M | High-NA EUV (TSMC N3) |

## 13. Yield and Cost Economics

**Yield:** percentage of functional dies per wafer.

- Large die (800mm²) at 3nm: yield ~30–50% → effective cost 2–3×.
- Small die (100mm²) at 28nm: yield ~90%+ → cost-effective.

**Wafer cost:**
- 300mm wafer at 3nm: ~$15,000–$20,000.
- At 50% yield, 800mm² die: ~60 dies/wafer → ~30 good dies → ~$500–700/die.

**Defect density:** smaller features are more sensitive to particles —
yield drops with node scaling unless defect density improves.

## 14. Advanced Packaging as Node Extension

As transistor scaling slows, packaging provides gains:

- **2.5D interposer:** more I/O density, heterogeneous integration.
- **3D stacking:** more transistors per area (HBM, 3D NAND).
- **Chiplets:** yield improvement, heterogeneous nodes.
- **Hybrid bonding:** <1µm pitch, direct Cu-Cu connection.

**Example:** AMD EPYC combines 5nm compute chiplets + 12nm I/O die —
mixes nodes for optimal cost/performance.

## 15. Exercises

1. EUV uses 13.5nm light but achieves ~13nm resolution. Why can't
   193nm immersion achieve the same? (Hint: numerical aperture, k1
   factor)
2. A 300mm wafer costs $15K. At 3nm, 800mm² die, 40% yield → how many
   good dies? Cost per die?
3. Compare 7nm vs. 5nm for a design that's not performance-critical:
   which is more cost-effective? Why?
4. Chiplets allow mixing 5nm compute + 28nm I/O. What are the
   advantages vs. monolithic 5nm?

## 16. EUV vs. Multi-Patterning Economics

**EUV advantages:**
- Single exposure per layer vs. 4–6 for multi-patterning.
- Better overlay (alignment) — critical for yield.
- Simpler design rules — less restrictive.

**EUV costs:**
- Scanner: ~$150M vs. ~$50M for immersion.
- Mask: ~$500K–$1M per mask set (vs. ~$100K for immersion).
- Source: complex tin plasma — high maintenance.

**Break-even:** EUV is cheaper for advanced nodes (5nm+) where
multi-patterning requires too many steps. For mature nodes (28nm),
immersion lithography is still cost-effective.

## 17. Yield Enhancement Techniques

**Design for yield:**
- Redundancy: spare cells/rows in memory arrays.
- Error correction: ECC for logic and memory.
- Guard rings: protect sensitive circuits.
- Dummy patterns: fill empty areas for CMP uniformity.

**Process control:**
- Advanced process control (APC): real-time parameter adjustment.
- Defect inspection: e-beam review of critical layers.
- Metrology: CD-SEM, OCD-SEM for feature measurement.

## 18. Exercises (continued)

5. EUV scanner costs $150M. If it improves yield by 20% on a $50M
   wafer run, what's the break-even point?
6. Multi-patterning requires 4 masks per layer. If each mask costs
   $100K, what's the total cost vs. EUV ($500K mask)?
7. Design for yield: what techniques would you use for a 5nm SRAM
   array?
8. Compare 7nm vs. 5nm for a cost-sensitive design: which is more
   economical?

## 21. EUV vs. Multi-Patterning Economics

**EUV advantages:**
- Single exposure per layer vs. 4–6 for multi-patterning.
- Better overlay (alignment) — critical for yield.
- Simpler design rules — less restrictive.

**EUV costs:**
- Scanner: ~$150M vs. ~$50M for immersion.
- Mask: ~$500K–$1M per mask set (vs. ~$100K for immersion).
- Source: complex tin plasma — high maintenance.

**Break-even:** EUV is cheaper for advanced nodes (5nm+) where
multi-patterning requires too many steps. For mature nodes (28nm),
immersion lithography is still cost-effective.

## 22. Yield Enhancement Techniques

**Design for yield:**
- Redundancy: spare cells/rows in memory arrays.
- Error correction: ECC for logic and memory.
- Guard rings: protect sensitive circuits.
- Dummy patterns: fill empty areas for CMP uniformity.

**Process control:**
- Advanced process control (APC): real-time parameter adjustment.
- Defect inspection: e-beam review of critical layers.
- Metrology: CD-SEM, OCD-SEM for feature measurement.

## 23. Exercises (continued)

17. EUV scanner costs $150M. If it improves yield by 20% on a $50M
    wafer run, what's the break-even point?
18. Multi-patterning requires 4 masks per layer. If each mask costs
    $100K, what's the total cost vs. EUV ($500K mask)?
19. Design for yield: what techniques would you use for a 5nm SRAM
    array?
20. Compare 7nm vs. 5nm for a cost-sensitive design: which is more
    economical?

## 24. Process Node Comparison

| Node | Transistor pitch | Metal layers | Mask cost | Key features |
|---|---|---|---|---|
| 28nm | ~90nm | 9-10 | ~$500K | Mature, cheap, power-hungry |
| 16nm | ~50nm | 10-13 | ~$1M | FinFET introduction |
| 10nm | ~35nm | 13-15 | ~$2M | First EUV (Samsung) |
| 7nm | ~25nm | 13-15 | ~$3M | EUV mainstream (TSMC N7) |
| 5nm | ~20nm | 15-17 | ~$5M | GAA transistors (Samsung) |
| 3nm | ~15nm | 15-17 | ~$10M | High-NA EUV (TSMC N3) |

## 25. Yield and Cost Economics

**Yield:** percentage of functional dies per wafer.

- Large die (800mm²) at 3nm: yield ~30–50% → effective cost 2–3×.
- Small die (100mm²) at 28nm: yield ~90%+ → cost-effective.

**Wafer cost:**
- 300mm wafer at 3nm: ~$15,000–$20,000.
- At 50% yield, 800mm² die: ~60 dies/wafer → ~30 good dies → ~$500–700/die.

**Defect density:** smaller features are more sensitive to particles —
yield drops with node scaling unless defect density improves.

## 26. Exercises (continued)

21. EUV uses 13.5nm light but achieves ~13nm resolution. Why can't
    193nm immersion achieve the same? (Hint: numerical aperture, k1
    factor)
22. A 300mm wafer costs $15K. At 3nm, 800mm² die, 40% yield → how many
    good dies? Cost per die?
23. Compare 7nm vs. 5nm for a design that's not performance-critical:
    which is more cost-effective? Why?
24. Chiplets allow mixing 5nm compute + 28nm I/O. What are the
    advantages vs. monolithic 5nm?

## 27. Advanced Packaging as Node Extension

As transistor scaling slows, packaging provides gains:

- **2.5D interposer:** more I/O density, heterogeneous integration.
- **3D stacking:** more transistors per area (HBM, 3D NAND).
- **Chiplets:** yield improvement, heterogeneous nodes.
- **Hybrid bonding:** <1µm pitch, direct Cu-Cu connection.

**Example:** AMD EPYC combines 5nm compute chiplets + 12nm I/O die —
mixes nodes for optimal cost/performance.

## 28. EUV Lithography Process

Extreme Ultraviolet (EUV) lithography uses 13.5nm wavelength light:

```
Light source: CO2 laser → tin droplets → plasma → EUV photons
Optics: multilayer mirrors (Mo/Si, ~40 layers) — no lenses (EUV absorbed)
Mask: reflective (not transmissive) — multilayer + absorber pattern
Resist: chemically amplified, ~20nm thick
```

**Why EUV:**
- 13.5nm wavelength enables ~13nm half-pitch resolution.
- Multi-patterning (SADP, LELE) with 193nm immersion can reach ~7nm but
  requires 4–6 mask steps per layer — EUV does it in 1–2.
- Cost: EUV scanner ~$150M vs. ~$50M for immersion — but fewer masks
  reduce total cost for advanced nodes.

## 29. Exercises (continued)

25. EUV scanner costs $150M. If it improves yield by 20% on a $50M
    wafer run, what's the break-even point?
26. Multi-patterning requires 4 masks per layer. If each mask costs
    $100K, what's the total cost vs. EUV ($500K mask)?
27. Design for yield: what techniques would you use for a 5nm SRAM
    array?
28. Compare 7nm vs. 5nm for a cost-sensitive design: which is more
    economical?

## 10. Summary

- Manufacturing transforms design to silicon at nanoscale.
- Process nodes: 7nm, 5nm, 3nm (marketing names).
- Lithography: UV (193nm), EUV (13.5nm), immersion, multi-patterning.
- EUV: essential for leading edge, ASML monopoly, expensive.
- Wafer fab: FEOL (transistors), MEOL (contacts), BEOL (interconnect).
- Masks: $1M-$10M+, weeks-months lead time.
- Yield: defects, DFM, ECC, binning.
- Economics: $10B+ fab, few players, high volume needed.
- Advanced packaging: wafer-level, 2.5D/3D, chiplets.

## 30. Lithography Resolution: The Rayleigh Criterion

The minimum resolvable half-pitch follows the Rayleigh-like relation:

```
CD = k1 × λ / NA
```

- **CD** = critical dimension (half-pitch of the smallest feature).
- **k1** = process factor (resist/illumination quality; ~0.25 is the
  practical floor for single-exposure EUV, historically ~0.3–0.4).
- **λ** = wavelength (193 nm ArF, 13.5 nm EUV).
- **NA** = numerical aperture of the projection lens (~1.35 for water
  immersion ArF; 0.55–0.33 for current/high-NA EUV).

**ArF immersion example:** 193 nm × 0.35 / 1.35 ≈ 50 nm half-pitch —
enough for ~7 nm-class logic only with multi-patterning (each mask
prints a subset of the features, effectively quartering the required
resolution per exposure).

**EUV example:** 13.5 nm × 0.25 / 0.55 ≈ 6 nm half-pitch — single
exposure reaches what immersion needs 3–4 masks for. High-NA EUV
(NA 0.55 vs. 0.33) improves resolution ~1.7× but shrinks the exposure
field, requiring more mask scans per wafer — the classic cost/throughput
trade-off fabs evaluate per node.

## 31. Etch, Deposition, and Planarization

Lithography only *patterns the resist* — the pattern reaches silicon via:

- **Dry etch (RIE/ICP):** plasma-driven, anisotropic — vertical sidewalls,
  used for gate and contact etches.
- **Wet etch:** isotropic chemical removal — used where directionality
  doesn't matter or for damage-free surfaces.
- **Atomic layer deposition (ALD):** self-limiting monolayer-per-cycle
  growth — essential for high-k gate dielectrics and spacer films at
  atomic thicknesses.
- **CVD/PVD:** blanket film deposition for metals and dielectrics.
- **CMP (chemical-mechanical planarization):** polishing with slurry to
  flatten each layer — mandatory because lithography has limited depth
  of focus; a non-planar surface blurs the projected image.

A leading-edge logic wafer passes through lithography ~80–100 times
(10–15 mask layers × multi-patterning), each cycle adding cost and
defect opportunities. This is why mask cost ($1–10M per mask set) and
cycle time (months) dominate NRE for ASICs.

## 32. Yield Modeling: A Simple Worked Example

A common first-order yield model assumes defects are randomly distributed
with density D (defects/cm²) and a die is good if it contains zero
critical-area defects:

```
Poisson yield: Y = e^(−D × A)
```

Example: a 800 mm² die (0.08 cm²... correction: 800 mm² = 8 cm²) on a
process with D = 0.1 defects/cm²:

```
Y = e^(−0.1 × 8) = e^(−0.8) ≈ 0.449 → ~45% yield
```

For a 100 mm² (1 cm²) die: Y = e^(−0.1) ≈ 0.905 → ~90%. This is why
die size matters so much at advanced nodes: doubling die area squares
the killer of yield, which is the mathematical engine behind chiplet
disaggregation — two 400 mm² chiplets each yield ~e^(−0.4) ≈ 67%, and
the package yield of two good dies (~45%) beats one 800 mm² monolith
(~45%) while also allowing heterogeneous nodes.

Real fabs use more sophisticated models (negative binomial clustering of
defects) and defect-density learning curves — D improves as the process
matures, which is why a node's cost-per-transistor drops over its
lifetime.

## 33. FEOL/BEOL Process Sequence (Simplified)

```
FEOL: wafer clean → pad oxide → STI etch+fill → well implants
      → gate oxide/high-k ALD → gate metal fill (HKMG/RMG)
      → spacer → source/drain implant + anneal → silicide
MEOL: contact etch → contact metal fill → local interconnect (M0)
BEOL: dual-damascene Cu for M1–M15+: dielectric deposit → via etch →
      barrier/seed → Cu electroplate → CMP → repeat
Finish: passivation, bond pad opening, wafer test, dicing, packaging
```

Each BEOL layer repeats lithography→etch→fill→CMP roughly a dozen
times; metal layers grow wider-pitched as you move up (M1 ~30–40 nm
pitch at 3 nm node, top layers µm-scale) because upper layers prioritize
low resistance over density.

## 34. Further Exercises

29. Compute the theoretical single-exposure half-pitch for ArF dry
    (NA 1.0, k1 0.35) and for EUV NA 0.33/k1 0.25. How many ArF
    exposures (LELE) would approximate one EUV exposure?
30. Using Y = e^(−DA): at D = 0.05/cm², compare yields for 100 mm²,
    400 mm², and 800 mm² dies. What DFM strategy follows?
31. Why does CMP exist? What happens to overlay accuracy if the wafer
    surface has 200 nm of topography at lithography time?
32. A fab runs 25 mask layers × 4 multi-patterning steps = 100 exposures
    per wafer at ~2 min each plus overhead. Estimate scanner time per
    wafer and per 100K-wafer month — why does scanner count drive fab
    cost?

## 35. Mask Economics and Mask Shops

A photomask is a quartz plate with a patterned absorber/phase layer,
written by an e-beam writer at ~1–10 nm address grid, then inspected and
repaired. Costs scale steeply with node:

- **28 nm-class mask:** ~$50K–150K per layer set amortized; full mask
  set for a complex SoC can reach $1–3M.
- **5/3 nm-class mask:** individual reticles for EUV run $300K–$1M+;
  a leading-edge SoC may need 80–100 reticles across all layers and
  multi-patterning — mask NRE alone can exceed $50M.
- **E-beam direct write** (skipping masks entirely) is used only for
  prototypes/low-volume: hours per wafer, economically absurd at scale
  but indispensable for first silicon.

Mask shops (Photronics, Toppan, Dai Nippon) are a separate industry;
mask data preparation (OPC — optical proximity correction, SRAF,
illegal-pattern fixing) is itself a major software discipline, since the
final silicon pattern is what the *physics* produces, not what the drawn
layout literally says.

## 36. Semiconductor Supply Chain Geography

Manufacturing concentration is itself a strategic fact:

- **TSMC:** ~60%+ of global foundry revenue; sole supplier of the most
  advanced nodes (N3/N2-class) for external customers.
- **Samsung Foundry:** second source at advanced nodes, historically
  behind TSMC on yield.
- **Intel Foundry (IFS):** re-entered merchant foundry business after
  IDM-only history; advanced packaging strength.
- **ASML:** sole supplier of EUV lithography — export controls on EUV
  tools to certain countries are a geopolitical lever.
- **Materials:** photoresist dominated by Japanese suppliers (JSR,
  TOK, Shin-Etsu); specialty gases and CMP slurries concentrated in a
  handful of vendors.

This concentration means a single fab disruption (earthquake, pandemic,
export restriction) can idle a meaningful fraction of global chip
output — the economics section is therefore also a geopolitical section.

## 37. From GDS to Silicon: The Handoff

The design is never "sent to the fab" as understood by humans. The
handoff is:

1. **RTL → GDSII/OASIS:** synthesis, place-and-route, signoff produce
   the final polygon database.
2. **Tapeout:** GDS submitted to foundry; DRC (design rule check)
   verifies manufacturability against the PDK.
3. **Mask data prep:** OPC, fragmentation, SRAF insertion, mask
   writing, inspection.
4. **Multi-project wafer (MPW) or dedicated lots:** prototyping runs
   share mask costs across many designs.
5. **Wafer fab → test → assembly → package test:** the final known-good-
   die (KGD) flow, especially for chiplet/HBM modules.

Cycle time from tapeout to packaged parts is typically 3–6 months at
advanced nodes — a key constraint on hardware iteration speed.
