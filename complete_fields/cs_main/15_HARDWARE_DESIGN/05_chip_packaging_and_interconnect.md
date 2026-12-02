---
id: "15-05"
title: "Chip Packaging and Interconnect: From Wire Bonds to 2.5D/3D Integration"
domain: "Hardware Design"
subdomain: "Packaging"
abstract: "A detailed treatment of chip packaging and interconnect: traditional packaging (wire bonds, flip-chip), advanced packaging (2.5D interposer, 3D stacking, chiplets), interconnect technologies (TSVs, micro-bumps, hybrid bonding), and the role of packaging in modern semiconductor systems."
keywords: ["packaging", "wire bond", "flip-chip", "2.5D", "3D", "chiplet", "TSV", "micro-bump", "hybrid bonding", "interposer"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.7"
sources:
  - "Lau, 'Chip Packaging — A Tutorial (2nd ed.)', Springer"
  - "Anderson, 'Embedded Chip Interconnect Technology', Wiley-IEEE"
  - "ASEMI/Amkor/Tessera packaging documentation"
  - "Wikipedia: 'Integrated circuit packaging' for overview"
evidence_class: "widely_accepted_practice"
related: ["14-10", "15-04", "15-06"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/15_HARDWARE_DESIGN/05_chip_packaging_and_interconnect.md
document_type: document
last_reviewed: 2026-11-25
---

# Chip Packaging and Interconnect






## 1. Why Packaging Matters

**Chip packaging** connects the silicon die to the outside world:

- **Electrical connection**: power, ground, signals.
- **Mechanical protection**: die is fragile.
- **Thermal management**: heat dissipation.
- **I/O**: external pins/balls.
- **Interconnect**: die-to-die, die-to-package.

Packaging is critical: poor packaging limits performance, reliability, and
cost. Modern packaging is as important as the chip itself.

## 2. Traditional Packaging

### Wire Bond

- **Thin wires**: gold/aluminum wires connect die pads to package pins.
- **Low cost**: simple, mature.
- **Limited I/O**: ~100-200 pins max.
- **Parasitics**: wire inductance/capacitance limits speed.

### Flip-Chip (C4)

- **Solder bumps**: array of solder balls on die.
- **Flip and attach**: die face-down on substrate.
- **Higher I/O**: thousands of bumps.
- **Better electrical**: shorter connections, lower inductance.
- **Standard**: used for most modern chips.

## 3. Advanced Packaging

### 2.5D Interposer

- **Silicon interposer**: passive silicon substrate with interconnect.
- **Multiple dies**: CPU + GPU + memory on same interposer.
- **High-density interconnect**: finer pitch than package substrate.
- **Examples**: AMD EPYC (chiplets), Intel Foveros, NVIDIA H100.

### 3D Stacking

- **Vertical stacking**: dies stacked on top of each other.
- **TSVs (Through-Silicon Vias)**: vertical connections through die.
- **High bandwidth**: very short interconnect.
- **Examples**: HBM (stacked DRAM), some CPUs.

### Chiplets

- **Modular dies**: smaller dies combined in package.
- **Heterogeneous**: different process nodes, different functions.
- **Yield improvement**: smaller dies have better yield.
- **Examples**: AMD EPYC (Zen cores + I/O die), Intel Meteor Lake.

## 4. Interconnect Technologies

### Through-Silicon Via (TSV)

- **Vertical via**: through silicon die.
- **Copper fill**: conductive connection.
- **Used in**: 3D stacking, HBM, interposers.
- **Challenges**: thermal, reliability, cost.

### Micro-Bumps / Cu Pillars

- **Fine-pitch bumps**: ~10-50μm pitch.
- **Cu pillars**: copper bumps for power/signal.
- **Used in**: 2.5D, 3D, high-density interconnect.

### Hybrid Bonding

- **Direct Cu-Cu bonding**: no solder, direct metal contact.
- **Ultra-fine pitch**: <1μm pitch.
- **Used in**: advanced 3D, HBM4.
- **Challenges**: alignment, planarization.

## 5. Package Types

- **BGA (Ball Grid Array)**: array of solder balls.
- **LGA (Land Grid Array)**: pads instead of balls.
- **CSP (Chip Scale Package)**: package ≈ die size.
- **WLCSP (Wafer-Level CSP)**: package at wafer level.
- **SiP (System-in-Package)**: multiple dies in one package.

## 6. Thermal Management

Packaging affects thermal performance:

- **Heat spreader**: metal lid spreads heat.
- **Thermal interface material (TIM)**: between die and heat spreader.
- **Heat sink**: external cooling.
- **Liquid cooling**: for high-power chips.

Advanced packaging (2.5D/3D) improves thermal by:

- **Shorter interconnect**: less I²R loss.
- **Better heat spreading**: larger area.
- **Stacked dies**: heat can be extracted vertically.

## 7. Signal Integrity

Packaging affects signal quality:

- **Parasitics**: inductance, capacitance, resistance.
- **Crosstalk**: coupling between signals.
- **Impedance**: controlled impedance for high-speed signals.
- **Decoupling**: power integrity.

Advanced packaging reduces parasitics via shorter interconnect.

## 8. Emerging Technologies

- **Fan-out wafer-level packaging (FOWLP)**: re-distribution layer.
- **Glass substrates**: lower loss than organic.
- **Optical interconnect**: photonics for chip-to-chip.
- **Quantum packaging**: for quantum computers.

## 10. Worked Example: Bump Pitch and I/O Density

Flip-chip BGA (ball grid array) connects die to package substrate:

```
Die (top) → Bump bonds (Cu pillars, ~50µm pitch) → Package substrate → BGA balls → Motherboard
```

**I/O count calculation:**
- Die size: 20mm × 20mm = 400 mm²
- Bump pitch: 50µm = 0.05mm
- Bumps per side: 20/0.05 = 400
- Total bumps: 400×400 = 160,000 I/Os possible

Real designs use ~10,000–50,000 bumps for power/ground/signals — the
rest are for mechanical stability and thermal conduction.

## 11. Package Types Comparison

| Package | I/O density | Thermal | Cost | Use case |
|---|---|---|---|---|
| QFP (quad flat pack) | Low (~100 pins) | Poor | Low | Legacy, low-pin-count |
| QFN (quad flat no-lead) | Medium (~300 pins) | Good (exposed pad) | Low | Mobile, IoT |
| BGA (ball grid array) | High (~1000+ balls) | Good | Medium | Most modern ICs |
| Flip-chip BGA | Very high (~10K+ bumps) | Excellent | High | High-performance CPUs/GPUs |
| CSP (chip-scale package) | Very high | Good | High | Mobile SoCs |
| SiP (system-in-package) | Variable | Variable | Variable | RF, MEMS, sensors |

## 12. Advanced Packaging: 2.5D and 3D

**2.5D (interposer):**
- Multiple dies on a silicon interposer with fine-pitch interconnect.
- Example: AMD EPYC chiplets + I/O die on interposer.
- Interposer provides dense wiring (µm pitch) between dies.

**3D (TSV stacking):**
- Dies stacked vertically, connected by through-silicon vias (TSVs).
- Example: HBM (8-16 DRAM dies stacked), 3D NAND (128-232 layers).
- TSV pitch ~10µm, density ~10× better than wire bonding.

**Hybrid bonding:**
- Direct Cu-Cu bonding without solder — <1µm pitch.
- Enables >1000 connections/mm² — future of 3D integration.

## 13. Signal Integrity in Packages

Package interconnects are transmission lines:

- **Impedance matching:** package traces must match die/board impedance
  (~50Ω) to prevent reflections.
- **Crosstalk:** adjacent traces couple — spacing and shielding needed.
- **Power integrity:** package power/ground planes must have low
  impedance for transient currents (di/dt).
- **Thermal:** package must conduct heat from die to heatsink — thermal
  vias, TIM (thermal interface material), heat spreaders.

## 14. Exercises

1. A die has 10,000 I/Os. With 50µm bump pitch, what die area is needed?
   If you shrink pitch to 25µm, what's the new area?
2. Compare BGA vs. flip-chip for a 100W CPU: which has better thermal
   performance? Why?
3. HBM stacks 8 DRAM dies with TSVs. If each TSV is 5µm diameter and
   pitch is 10µm, how many TSVs per mm²? Is this enough for 1024 data
   bits + power/ground?
4. A package has 20% I/O overhead (bumps for power/ground/mechanical).
   If you need 5000 signal I/Os, how many total bumps?

## 15. Thermal Interface Materials (TIM)

TIM fills microscopic gaps between die and heat spreader:

**Types:**
- **Thermal paste:** silicone-based, ~5–10 W/m·K conductivity.
- **Thermal pads:** silicone pads, ~3–6 W/m·K — easier application.
- **Liquid metal:** gallium-based, ~40–80 W/m·K — best performance,
  but electrically conductive (careful application).
- **Phase-change materials:** solid at room temp, liquid at operating
  temp — ~5–8 W/m·K.

**Application:** TIM thickness ~50–100µm — thinner is better but harder
to apply evenly.

## 16. Package-on-Package (PoP) and System-in-Package (SiP)

**PoP:** memory stacked directly on processor — used in mobile SoCs.

- Processor die on bottom, DRAM die on top.
- TSVs connect them — very short interconnect.
- Saves board space, reduces power.

**SiP:** multiple dies in one package — heterogeneous integration.

- Application processor + modem + RF + PMIC in one package.
- Used in smartphones, IoT devices.
- Reduces board complexity, improves signal integrity.

## 17. Exercises (continued)

5. Compare thermal paste vs. liquid metal: which is better for a
   200W CPU? What are the risks?
6. PoP vs. SiP: what's the difference? When would you use each?
7. A package has 0.1°C/W thermal resistance. At 300W, what's the
   temperature rise? Is liquid metal needed?
8. Advanced packaging (2.5D/3D) vs. traditional: what's the cost
   difference? When is it worth it?

## 19. Thermal Interface Materials (TIM)

TIM fills microscopic gaps between die and heat spreader:

**Types:**
- **Thermal paste:** silicone-based, ~5–10 W/m·K conductivity.
- **Thermal pads:** silicone pads, ~3–6 W/m·K — easier application.
- **Liquid metal:** gallium-based, ~40–80 W/m·K — best performance,
  but electrically conductive (careful application).
- **Phase-change materials:** solid at room temp, liquid at operating
  temp — ~5–8 W/m·K.

**Application:** TIM thickness ~50–100µm — thinner is better but harder
to apply evenly.

## 20. Package-on-Package (PoP) and System-in-Package (SiP)

**PoP:** memory stacked directly on processor — used in mobile SoCs.

- Processor die on bottom, DRAM die on top.
- TSVs connect them — very short interconnect.
- Saves board space, reduces power.

**SiP:** multiple dies in one package — heterogeneous integration.

- Application processor + modem + RF + PMIC in one package.
- Used in smartphones, IoT devices.
- Reduces board complexity, improves signal integrity.

## 21. Exercises (continued)

17. Compare thermal paste vs. liquid metal: which is better for a
    200W CPU? What are the risks?
18. PoP vs. SiP: what's the difference? When would you use each?
19. A package has 0.1°C/W thermal resistance. At 300W, what's the
    temperature rise? Is liquid metal needed?
20. Advanced packaging (2.5D/3D) vs. traditional: what's the cost
    difference? When is it worth it?

## 22. Advanced Packaging: 2.5D and 3D

**2.5D (interposer):**
- Multiple dies on a silicon interposer with fine-pitch interconnect.
- Example: AMD EPYC chiplets + I/O die on interposer.
- Interposer provides dense wiring (µm pitch) between dies.

**3D (TSV stacking):**
- Dies stacked vertically, connected by through-silicon vias (TSVs).
- Example: HBM (8-16 DRAM dies stacked), 3D NAND (128-232 layers).
- TSV pitch ~10µm, density ~10× better than wire bonding.

**Hybrid bonding:**
- Direct Cu-Cu bonding without solder — <1µm pitch.
- Enables >1000 connections/mm² — future of 3D integration.

## 23. Signal Integrity in Packages

Package interconnects are transmission lines:

- **Impedance matching:** package traces must match die/board impedance
  (~50Ω) to prevent reflections.
- **Crosstalk:** adjacent traces couple — spacing and shielding needed.
- **Power integrity:** package power/ground planes must have low
  impedance for transient currents (di/dt).
- **Thermal:** package must conduct heat from die to heatsink — thermal
  vias, TIM (thermal interface material), heat spreaders.

## 24. Exercises (continued)

21. A die has 10,000 I/Os. With 50µm bump pitch, what die area is needed?
    If you shrink pitch to 25µm, what's the new area?
22. Compare BGA vs. flip-chip for a 100W CPU: which has better thermal
    performance? Why?
23. HBM stacks 8 DRAM dies with TSVs. If each TSV is 5µm diameter and
    pitch is 10µm, how many TSVs per mm²? Is this enough for 1024 data
    bits + power/ground?
24. A package has 20% I/O overhead (bumps for power/ground/mechanical).
    If you need 5000 signal I/Os, how many total bumps?

## 25. Package Types Comparison

| Package | I/O density | Thermal | Cost | Use case |
|---|---|---|---|---|
| QFP (quad flat pack) | Low (~100 pins) | Poor | Low | Legacy, low-pin-count |
| QFN (quad flat no-lead) | Medium (~300 pins) | Good (exposed pad) | Low | Mobile, IoT |
| BGA (ball grid array) | High (~1000+ balls) | Good | Medium | Most modern ICs |
| Flip-chip BGA | Very high (~10K+ bumps) | Excellent | High | High-performance CPUs/GPUs |
| CSP (chip-scale package) | Very high | Good | High | Mobile SoCs |
| SiP (system-in-package) | Variable | Variable | Variable | RF, MEMS, sensors |

## 26. I/O Density Calculation

Flip-chip BGA connects die to package substrate:

```
Die (top) → Bump bonds (Cu pillars, ~50µm pitch) → Package substrate → BGA balls → Motherboard
```

**I/O count calculation:**
- Die size: 20mm × 20mm = 400 mm²
- Bump pitch: 50µm = 0.05mm
- Bumps per side: 20/0.05 = 400
- Total bumps: 400×400 = 160,000 I/Os possible

Real designs use ~10,000–50,000 bumps for power/ground/signals — the
rest are for mechanical stability and thermal conduction.

## 27. Exercises (continued)

25. Compare thermal paste vs. liquid metal: which is better for a
    200W CPU? What are the risks?
26. PoP vs. SiP: what's the difference? When would you use each?
27. A package has 0.1°C/W thermal resistance. At 300W, what's the
    temperature rise? Is liquid metal needed?
28. Advanced packaging (2.5D/3D) vs. traditional: what's the cost
    difference? When is it worth it?

## 9. Summary

- Packaging connects die to outside; critical for performance/reliability.
- Traditional: wire bond (low I/O), flip-chip (high I/O).
- Advanced: 2.5D interposer, 3D stacking, chiplets.
- Interconnect: TSVs, micro-bumps, hybrid bonding.
- Package types: BGA, LGA, CSP, SiP.
- Thermal: heat spreader, TIM, heat sink, liquid cooling.
- Signal integrity: parasitics, crosstalk, impedance, decoupling.
- Emerging: FOWLP, glass, optical, quantum.

## 28. Packaging Process Flows: Wire Bond vs. Flip-Chip

**Wire-bond flow (still used for low-I/O parts):**

1. Die attach: epoxy or solder attaches the die backside to the lead
   frame or substrate.
2. Wire bond: a capillary picks up a ~25 µm gold or aluminum wire,
   ball-bonds it to a die pad, then stitch-bonds the other end to a
   package lead. Repeat hundreds of times, sequentially.
3. Mold compound: epoxy over the wires for protection.
4. Trim and form leads; singulate.

Limitation: wires are ~1 mm long with ~1 nH/mm inductance; at >100 MHz
signal rates the inductance dominates and limits I/O count to a few
hundred. Fine for MCUs, sensors, legacy logic.

**Flip-chip (C4) flow:**

1. Wafer bumping: under-bump metallization (UBM) + solder bumps
   (Pb-free SAC or Cu pillars) are placed on all die pads while still on
   the wafer — thousands per die in one lithography-defined step.
2. Flip and align: die is inverted and aligned to the substrate pads
   with ~1–2 µm accuracy (flip-chip bonders do sub-micron placement).
3. Reflow: the whole assembly goes through a reflow oven; surface-tension
   self-alignment corrects residual misalignment as solder melts.
4. Underfill: capillary-flowed epoxy fills the gap between die and
   substrate — mechanically locks the assembly and reduces thermal
   cycling fatigue on the bumps.

Self-alignment during reflow is the key trick: molten solder balls
minimize their surface energy, pulling the die into correct registration
even with initial misalignment of a few micrometers.

## 29. 2.5D Interposer vs. Organic Substrate

The interposer decision is a cost/benefit analysis:

| Property | Organic substrate (ABF/BT) | Silicon interposer |
|---|---|---|
| Line width/space | ~10–15 µm | ~1–2 µm (or finer) |
| Die-to-die bandwidth | limited by escape routing | very high, dense wiring |
| Cost per mm² | low | ~10× higher |
| Size limit | large panels possible | reticle-limited (~800 mm²) |
| Power/ground planes | decent | excellent (silicon) |
| Yield risk | low | interposer defects kill whole assembly |

Silicon interposers are used when die-to-die traffic is massive and
latency-critical: GPU + HBM stacks, CPU chiplets, FPGA + SerDes. For
lower-bandwidth multi-chip modules, organic substrates with embedded
silicon bridges (e.g., Intel's EMIB) offer a middle ground.

## 30. TSV Fabrication and Its Challenges

A through-silicon via is formed by deep reactive-ion etching (DRIE) a
~5–10 µm hole through the wafer, lining it with barrier/seed layers,
copper-filling it (electroplating), and CMP-planarizing both faces.
Challenges:

- **Aspect ratio:** vias are ~30:1 depth:diameter; void-free copper fill
  is difficult at extreme aspect ratios — voids cause reliability failures.
- **Thermal stress:** copper and silicon have very different CTEs
  (17 vs. 2.6 ppm/K); stacked dies warp during reflow and thermal cycles.
- **Keep-out zones:** TSVs consume silicon area and block routing on
  adjacent metal layers, reducing usable die area by ~5–15%.
- **Cost:** TSV processing adds several mask layers and long etch/fill
  times — HBM stacks are among the most expensive semiconductor products
  per GB.

## 31. Thermal Path in a Flip-Chip Package

Heat flows die → bumps → substrate → board/sink, but also laterally
through the silicon. For a 300 W CPU in flip-chip:

```
Die junction (TJ) → ~0.05–0.1°C/W through silicon to bump field
Bumps+substrate  → ~0.1°C/W to IHS bottom
IHS (copper slug) → ~0.05°C/W spread to top surface
TIM               → ~0.05–0.15°C/W to heatsink base
Heatsink+fan      → ~0.15–0.3°C/W to ambient
```

Total junction-to-ambient ≈ 0.4–0.7 °C/W. At 300 W this gives
ΔT ≈ 120–210 °C — impossible without active cooling — which is why the
IHS exists: it spreads heat so the sink sees a large, uniform contact
area rather than the small die footprint.

## 32. Further Exercises

33. A wire-bond package supports 200 I/Os at ~100 MHz. Estimate the
    maximum I/O count and frequency for a flip-chip package with 30K
    bumps at 8 Gbps per bump (conservative SI limit). What changed?
34. For a 4-die 2.5D module, estimate the interposer wiring capacity:
    1 µm pitch, 2 routing layers, 800 mm² usable area — how many
    die-to-die signals can be routed? Compare to organic substrate at
    12 µm pitch.
35. TSV aspect ratio 30:1, diameter 5 µm → depth 150 µm. If wafer
    thickness must drop to 50 µm for stacking, what's the new max
    diameter at the same aspect ratio? What breaks?
36. Why does underfill matter mechanically? What failure mode does it
    prevent during thermal cycling (CTE mismatch between Si die ~2.6 ppm/K
    and organic substrate ~15 ppm/K)?

## 33. Interconnect Pitch Roadmap

Bump/interconnect pitch drives how much I/O a die can expose:

- **C4 solder bumps:** ~150–200 µm pitch (classic flip-chip).
- **Cu pillars / micro-bumps:** ~40–55 µm pitch (modern high-I/O).
- **Fine-pitch Cu pillars:** ~25–35 µm (HBM base-die to DRAM).
- **Hybrid-bonded pads:** ~10 µm and below; sub-µm demonstrated in R&D
  for future HBM generations.
- **Silicon interposer routing:** ~1–2 µm line/space between bumps.

Each halving of pitch roughly quadruples I/O density per unit area —
but also multiplies alignment, planarity, and contamination sensitivity.
This is why hybrid bonding (direct Cu-Cu, no solder) matters: it removes
the solder volume that limits how small and dense connections can be.

## 34. Chiplet Interconnect: UCIe and Beyond

Die-to-die links inside a package (or across a board) need their own
protocols:

- **UCIe (Universal Chiplet Interconnect Express):** an open standard
  for chiplet-to-chiplet connections, offering both ultra-short-reach
  (package) and standard-reach (board) link types with die-to-die
  latency targets far below PCIe.
- **Proprietary links:** NVIDIA NVLink-C2C, AMD Infinity Fabric,
  Intel EMIB channels — tighter integration, vendor lock-in.
- **AIB/BoW:** earlier industry efforts at chiplet interconnect
  standardization.

The packaging choice and interconnect choice are inseparable: a chiplet
architecture only pays off if the die-to-die link is fast enough that
the disaggregation penalty is smaller than the yield/cost benefit.
