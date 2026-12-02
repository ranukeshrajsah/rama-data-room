---
id: "14-13"
title: "ASIC and Full-Custom Design: When FPGAs Aren't Enough"
domain: "Digital Logic"
subdomain: "ASIC Design"
abstract: "A detailed treatment of ASIC (Application-Specific Integrated Circuit) and full-custom design: the design methodologies for fixed-function chips, standard-cell vs. full-custom approaches, structured ASICs, the economics of ASIC design, and when ASIC is the right choice over FPGA or processor."
keywords: ["ASIC", "full-custom", "standard cell", "structured ASIC", "tape-out", "NRE", "semiconductor", "chip design"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.10"
sources:
  - "Weste & Harris, 'CMOS VLSI Design'"
  - "Rabaey et al., 'Digital Integrated Circuits'"
  - "Kahng et al., 'VLSI Physical Design'"
evidence_class: "widely_accepted_practice"
related: ["14-08", "14-09", "14-11", "15-06"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/13_asic_and_full_custom_design.md
document_type: document
last_reviewed: 2026-11-25
---

# ASIC and Full-Custom Design


## 1. What is an ASIC?

An **ASIC (Application-Specific Integrated Circuit)** is a custom-designed
chip for a specific application. Unlike FPGAs (reconfigurable) or
processors (general-purpose), ASICs implement a fixed function optimized for
performance, power, and area.

ASICs range from simple glue logic to complex SoCs (System-on-Chip) with
billions of transistors.

## 2. ASIC Design Methodologies

### Standard-Cell Design

- **Pre-designed cells**: logic gates, flip-flops, memory from foundry.
- **Automated P&R**: place and route standard cells.
- **RTL-driven**: design in HDL, synthesize, place, route.
- **Most common**: used for most digital ASICs.

Advantages: fast design, automated tools, good QoR.
Disadvantages: less optimization than full-custom.

### Full-Custom Design

- **Hand-crafted layout**: every transistor placed manually.
- **Custom cells**: optimized for specific function.
- **Critical blocks**: used for high-performance blocks (ALUs, caches,
  I/O).
- **Time-consuming**: weeks-months per block.

Advantages: highest performance, lowest power, smallest area.
Disadvantages: slow, expensive, requires expert designers.

### Structured ASIC / eASIC

- **Pre-defined layers**: metal layers pre-fabricated.
- **Customizable**: only lower layers customized.
- **Faster than ASIC**: less NRE, faster time-to-market.
- **Lower performance than ASIC**: pre-defined constraints.

Examples: eASIC Nextreme, Intel eASIC.

### Gate Array / Sea-of-Gates

- **Pre-fabricated transistors**: only interconnect customized.
- **Fast turnaround**: weeks not months.
- **Lower performance**: fixed transistor array.

Largely obsolete; FPGAs have replaced gate arrays for most applications.

## 3. Economics of ASIC Design

### Non-Recurring Engineering (NRE) Costs

- **Mask costs**: $1M-$10M+ for advanced nodes (7nm, 5nm).
- **EDA tools**: $100K-$1M+ per year.
- **Design team**: $1M-$10M+ per project.
- **Fabrication**: wafer costs, packaging.

### Unit Costs

- **High volume**: ASIC unit cost lower than FPGA (no programmable
  overhead).
- **Low volume**: FPGA cheaper (no NRE).

### Break-Even Analysis

ASIC is cost-effective when:

```
ASIC NRE < (FPGA unit cost - ASIC unit cost) × volume
```

For high-volume products (smartphones, servers), ASIC wins. For low-volume
or rapidly-changing products, FPGA wins.

## 4. When to Choose ASIC

### ASIC is appropriate when:

- **High volume**: millions of units.
- **Performance-critical**: need maximum speed/power efficiency.
- **Power-critical**: battery-powered, thermal constraints.
- **Cost-sensitive**: high volume amortizes NRE.
- **Stable requirements**: function won't change.

### FPGA is better when:

- **Low volume**: NRE not justified.
- **Rapid prototyping**: need fast iteration.
- **Changing requirements**: function may evolve.
- **Moderate performance**: FPGA sufficient.

### Processor is better when:

- **General-purpose**: need flexibility.
- **Software-dominated**: functionality in software.
- **Ecosystem**: need existing software/tools.

## 5. ASIC Design Flow

```
Specification → Architecture → RTL → Verification → Synthesis →
Physical Design → DFT → Tape-out → Fabrication → Testing → Packaging
```

Similar to FPGA flow but with:

- **More verification**: bugs are expensive.
- **More optimization**: timing, power, area critical.
- **Longer cycle**: months-years vs. weeks for FPGA.

## 6. Examples of ASICs

- **CPUs**: Intel/AMD processors (though these are sometimes called
  ASICs, they're really complex SoCs).
- **GPUs**: NVIDIA/AMD graphics processors.
- **TPUs**: Google Tensor Processing Units.
- **Network chips**: Broadcom, Marvell switches.
- **Storage controllers**: SSD controllers.
- **IoT chips**: sensor interfaces, low-power MCUs.

## 7. Advanced Topics

### Chiplets and 3D Integration

- **Chiplets**: smaller dies integrated in package.
- **2.5D/3D**: stacked dies with interconnects.
- **Heterogeneous integration**: different process nodes in one package.

### Security

- **Hardware Trojans**: malicious modifications.
- **Side channels**: power, timing, EM leakage.
- **Secure design**: tamper detection, PUFs, secure boot.

## 9. Worked Example: Standard Cell Library

A typical standard cell library (e.g., TSMC 7nm) contains:

```
Logic cells:
  INV, BUF, NAND2, NOR2, AND2, OR2, XOR2, XNOR2
  NAND3, NOR3, AND3, OR3, XOR3, ...
  AOI21, OAI21, AOI22, OAI22, ... (compound gates)
  MUX2, DFF, DFFS (scan), DFFR (reset)

Special cells:
  CLKBUF, CLKGATE, ICG (integrated clock gate)
  TIEHI, TIELO (constant drivers)
  ANTENNA, FILLER, DECAP (physical)
  Level shifters, isolation cells (multi-Vt domains)
```

Each cell has characterized timing (liberty file) for different
process/voltage/temperature (PVT) corners.

## 10. Custom vs. Standard Cell Design

**Standard cell:** pre-designed, characterized cells placed and routed —
faster, cheaper, less optimized.

**Full-custom:** hand-drawn transistors for critical paths — slower,
expensive, ultimate performance/power.

**Semi-custom:** mostly standard cells + custom blocks (RAM, PLL, ADC)
for critical functions — the common compromise.

**When full-custom:**
- Critical arithmetic (adders, multipliers) in high-performance CPUs.
- I/O circuits (high-speed SerDes).
- Memory arrays (SRAM, DRAM).
- Analog/mixed-signal blocks.

## 11. Memory Compilation

SRAM macros are generated, not hand-drawn:

```
Memory compiler inputs: size (256x32), ports (1R1W), speed
Memory compiler outputs: layout, liberty timing, LEF abstract
```

**SRAM types:**
- **Single-port:** one read OR write at a time — smallest, slowest.
- **Dual-port:** one read + one write simultaneously — common.
- **Register-file:** many read/write ports — used in CPUs.

**SRAM vs. flip-flop array:**
- SRAM: denser (6T cell vs. ~20T for FF), lower power, but fixed
  aspect ratio and limited ports.
- FF array: flexible aspect ratio, many ports, but larger and slower.

## 12. Power Management in ASICs

**Power domains:** group logic by power state — always-on, switchable,
always-off.

**Techniques:**
- **Power gating:** disconnect power (VDD) from idle blocks — saves
  leakage. Requires isolation cells and retention FFs for state.
- **Clock gating:** stop clock to idle logic — saves dynamic power.
- **DVFS:** adjust voltage/frequency based on workload — saves both.
- **Adaptive voltage scaling:** fine-grained voltage control per region.

**UPF (Unified Power Format):** describes power intent — which blocks
can be powered off, what state must be retained.

## 13. Exercises

1. A design needs a 64-bit adder. Should you use standard cells or
   full-custom? What's the trade-off?
2. SRAM is 6× denser than FF array but only supports 2 ports. For a
   register file needing 8 read ports, which is better?
3. A block can be powered off but must retain 1KB of state. What
   retention strategy would you use?
4. Compare power gating vs. clock gating: which saves more power?
   Which is more complex to implement?

## 14. Full-Custom Design: When and How

**When to go full-custom:**
- Critical arithmetic (adders, multipliers) in high-performance CPUs.
- I/O circuits (high-speed SerDes, PLLs).
- Memory arrays (SRAM, register files).
- Analog/mixed-signal blocks.

**Full-custom flow:**
1. Transistor-level schematic (analog/mixed-signal).
2. SPICE simulation and characterization.
3. Layout (hand-drawn or assisted).
4. DRC/LVS verification.
5. Parasitic extraction and post-layout simulation.

**Tools:** Cadence Virtuoso, Synopsys Custom Compiler — expensive,
specialized.

## 15. SRAM Design: The Workhorse Memory

**6T SRAM cell:**

```
Bitline ──┬── Access transistor ──┬── Wordline
          │                       │
    Cross-coupled inverters (4T) ─┘
```

**Cell types:**
- **6T:** standard, robust.
- **8T:** with read/write assist — better stability.
- **10T:** with read port — for register files.

**Array organization:**
- Rows × columns, wordline selects row, bitline reads/writes.
- Sense amplifiers detect small voltage differences.
- Peripheral circuits: decoders, drivers, sense amps.

## 16. I/O Circuit Design

**High-speed SerDes:**
- Serializer/deserializer for multi-Gbps links.
- Clock recovery (CDR), equalization (TX/RX).
- Used in PCIe, Ethernet, DDR, USB.

**PLL/DLL:**
- Phase-locked loop generates clean clocks.
- Delay-locked loop aligns clock/data.
- Critical for high-speed interfaces.

## 17. Exercises (continued)

5. A 64-bit adder is on the critical path. Should you use standard
   cells or full-custom? What's the performance difference?
6. SRAM cell: why 6T? What do the extra transistors do in 8T/10T?
7. SerDes at 56Gbps: what challenges does the designer face? (Channel
   loss, jitter, equalization)
8. PLL vs. DLL: what's the difference? When would you use each?

## 17. Full-Custom Design: When and How

**When to go full-custom:**
- Critical arithmetic (adders, multipliers) in high-performance CPUs.
- I/O circuits (high-speed SerDes, PLLs).
- Memory arrays (SRAM, register files).
- Analog/mixed-signal blocks.

**Full-custom flow:**
1. Transistor-level schematic (analog/mixed-signal).
2. SPICE simulation and characterization.
3. Layout (hand-drawn or assisted).
4. DRC/LVS verification.
5. Parasitic extraction and post-layout simulation.

**Tools:** Cadence Virtuoso, Synopsys Custom Compiler — expensive,
specialized.

## 18. SRAM Design: The Workhorse Memory

**6T SRAM cell:**

```
Bitline ──┬── Access transistor ──┬── Wordline
          │                       │
    Cross-coupled inverters (4T) ─┘
```

**Cell types:**
- **6T:** standard, robust.
- **8T:** with read/write assist — better stability.
- **10T:** with read port — for register files.

**Array organization:**
- Rows × columns, wordline selects row, bitline reads/writes.
- Sense amplifiers detect small voltage differences.
- Peripheral circuits: decoders, drivers, sense amps.

## 19. I/O Circuit Design

**High-speed SerDes:**
- Serializer/deserializer for multi-Gbps links.
- Clock recovery (CDR), equalization (TX/RX).
- Used in PCIe, Ethernet, DDR, USB.

**PLL/DLL:**
- Phase-locked loop generates clean clocks.
- Delay-locked loop aligns clock/data.
- Critical for high-speed interfaces.

## 20. Exercises (continued)

17. A 64-bit adder is on the critical path. Should you use standard
    cells or full-custom? What's the performance difference?
18. SRAM cell: why 6T? What do the extra transistors do in 8T/10T?
19. SerDes at 56Gbps: what challenges does the designer face? (Channel
    loss, jitter, equalization)
20. PLL vs. DLL: what's the difference? When would you use each?

## 20. Standard Cell Library Design

A typical standard cell library (e.g., TSMC 7nm) contains:

```
Logic cells:
  INV, BUF, NAND2, NOR2, AND2, OR2, XOR2, XNOR2
  NAND3, NOR3, AND3, OR3, XOR3, ...
  AOI21, OAI21, AOI22, OAI22, ... (compound gates)
  MUX2, DFF, DFFS (scan), DFFR (reset)

Special cells:
  CLKBUF, CLKGATE, ICG (integrated clock gate)
  TIEHI, TIELO (constant drivers)
  ANTENNA, FILLER, DECAP (physical)
  Level shifters, isolation cells (multi-Vt domains)
```

Each cell has characterized timing (liberty file) for different
process/voltage/temperature (PVT) corners.

## 21. Memory Compilation

SRAM macros are generated, not hand-drawn:

```
Memory compiler inputs: size (256x32), ports (1R1W), speed
Memory compiler outputs: layout, liberty timing, LEF abstract
```

**SRAM types:**
- **Single-port:** one read OR write at a time — smallest, slowest.
- **Dual-port:** one read + one write simultaneously — common.
- **Register-file:** many read/write ports — used in CPUs.

**SRAM vs. flip-flop array:**
- SRAM: denser (6T cell vs. ~20T for FF), lower power, but fixed
  aspect ratio and limited ports.
- FF array: flexible aspect ratio, many ports, but larger and slower.

## 22. Exercises (continued)

17. A design needs a 64-bit adder. Should you use standard cells or
    full-custom? What's the trade-off?
18. SRAM is 6× denser than FF array but only supports 2 ports. For a
    register file needing 8 read ports, which is better?
19. A block can be powered off but must retain 1KB of state. What
    retention strategy would you use?
20. Compare power gating vs. clock gating: which saves more power?
    Which is more complex to implement?

## 23. Power Management in ASICs

**Power domains:** group logic by power state — always-on, switchable,
always-off.

**Techniques:**
- **Power gating:** disconnect power (VDD) from idle blocks — saves
  leakage. Requires isolation cells and retention FFs for state.
- **Clock gating:** stop clock to idle logic — saves dynamic power.
- **DVFS:** adjust voltage/frequency based on workload — saves both.
- **Adaptive voltage scaling:** fine-grained voltage control per region.

**UPF (Unified Power Format):** describes power intent — which blocks
can be powered off, what state must be retained.

## 24. Advanced Packaging for ASICs

**2.5D (interposer):** multiple dies on silicon interposer — chiplets,
HBM, I/O die.

**3D (TSV):** dies stacked vertically — HBM, 3D NAND, compute-on-memory.

**Hybrid bonding:** direct Cu-Cu bonding, <1µm pitch — future of 3D
integration.

## 25. Exercises (continued)

21. A design needs a 64-bit adder. Should you use standard cells or
    full-custom? What's the trade-off?
22. SRAM is 6× denser than FF array but only supports 2 ports. For a
    register file needing 8 read ports, which is better?
23. A block can be powered off but must retain 1KB of state. What
    retention strategy would you use?
24. Compare power gating vs. clock gating: which saves more power?
    Which is more complex to implement?

## 26. Power Management in ASICs

**Power domains:** group logic by power state — always-on, switchable,
always-off.

**Techniques:**
- **Power gating:** disconnect power (VDD) from idle blocks — saves
  leakage. Requires isolation cells and retention FFs for state.
- **Clock gating:** stop clock to idle logic — saves dynamic power.
- **DVFS:** adjust voltage/frequency based on workload — saves both.
- **Adaptive voltage scaling:** fine-grained voltage control per region.

**UPF (Unified Power Format):** describes power intent — which blocks
can be powered off, what state must be retained.

## 27. Advanced Packaging for ASICs

**2.5D (interposer):** multiple dies on silicon interposer — chiplets,
HBM, I/O die.

**3D (TSV):** dies stacked vertically — HBM, 3D NAND, compute-on-memory.

**Hybrid bonding:** direct Cu-Cu bonding, <1µm pitch — future of 3D
integration.

## 28. Exercises (continued)

25. A design needs a 64-bit adder. Should you use standard cells or
    full-custom? What's the trade-off?
26. SRAM is 6× denser than FF array but only supports 2 ports. For a
    register file needing 8 read ports, which is better?
27. A block can be powered off but must retain 1KB of state. What
    retention strategy would you use?
28. Compare power gating vs. clock gating: which saves more power?
    Which is more complex to implement?

## 29. Advanced Packaging for ASICs

**2.5D (interposer):** multiple dies on silicon interposer — chiplets,
HBM, I/O die.

**3D (TSV):** dies stacked vertically — HBM, 3D NAND, compute-on-memory.

**Hybrid bonding:** direct Cu-Cu bonding, <1µm pitch — future of 3D
integration.

## 30. Power Management in ASICs

**Power domains:** group logic by power state — always-on, switchable,
always-off.

**Techniques:**
- **Power gating:** disconnect power (VDD) from idle blocks — saves
  leakage. Requires isolation cells and retention FFs for state.
- **Clock gating:** stop clock to idle logic — saves dynamic power.
- **DVFS:** adjust voltage/frequency based on workload — saves both.
- **Adaptive voltage scaling:** fine-grained voltage control per region.

**UPF (Unified Power Format):** describes power intent — which blocks
can be powered off, what state must be retained.

## 31. Exercises (continued)

29. A design needs a 64-bit adder. Should you use standard cells or
    full-custom? What's the trade-off?
30. SRAM is 6× denser than FF array but only supports 2 ports. For a
    register file needing 8 read ports, which is better?
31. A block can be powered off but must retain 1KB of state. What
    retention strategy would you use?
32. Compare power gating vs. clock gating: which saves more power?
    Which is more complex to implement?

## 35. Advanced Packaging for ASICs

**2.5D (interposer):** multiple dies on silicon interposer — chiplets,
HBM, I/O die.

**3D (TSV):** dies stacked vertically — HBM, 3D NAND, compute-on-memory.

**Hybrid bonding:** direct Cu-Cu bonding, <1µm pitch — future of 3D
integration.

## 36. Power Management in ASICs

**Power domains:** group logic by power state — always-on, switchable,
always-off.

**Techniques:**
- **Power gating:** disconnect power (VDD) from idle blocks — saves
  leakage. Requires isolation cells and retention FFs for state.
- **Clock gating:** stop clock to idle logic — saves dynamic power.
- **DVFS:** adjust voltage/frequency based on workload — saves both.
- **Adaptive voltage scaling:** fine-grained voltage control per region.

**UPF (Unified Power Format):** describes power intent — which blocks
can be powered off, what state must be retained.

## 37. Exercises (continued)

37. A design needs a 64-bit adder. Should you use standard cells or
    full-custom? What's the trade-off?
38. SRAM is 6× denser than FF array but only supports 2 ports. For a
    register file needing 8 read ports, which is better?
39. A block can be powered off but must retain 1KB of state. What
    retention strategy would you use?
40. Compare power gating vs. clock gating: which saves more power?
    Which is more complex to implement?

## 8. Summary

- ASIC: custom chip for specific application, fixed function.
- Methodologies: standard-cell, full-custom, structured ASIC, gate array.
- Economics: high NRE, low unit cost at volume.
- When to choose: high volume, performance/power critical, stable
  requirements.
- Design flow: similar to FPGA but more verification/optimization.
- Examples: CPUs, GPUs, TPUs, network/storage chips, IoT.
- Advanced: chiplets, 3D integration, security.

## 8. ASIC Economics: A Worked Cost Model

Suppose a design team considers a custom ASIC:

- **NRE (non-recurring engineering)**: mask set at a leading node can run
  $1M–$10M+ depending on process and metal layers; plus design effort,
  verification, EDA tools, and prototype spins (each re-spin adds mask
  cost).
- **Unit cost**: dominated by die area × wafer cost / yield. A 100mm² die
  on a $15k wafer might cost ~$30–80 per die at moderate volume; a larger
  300mm² die can cost several times more and may not even fit efficiently.
- **Break-even**: ASIC wins when `volume × (unit_FPGA_cost − unit_ASIC_cost)
  > NRE + recurring_engineering`. For example, if an FPGA solution costs
  $120/unit and the ASIC costs $25/unit with $5M NRE, break-even is
  `5M / (120 − 25) ≈ 52,600 units`. Below that volume, FPGA or structured
  ASIC is almost always cheaper.

This is why AI accelerators, network switches, and high-volume consumer
silicon go custom, while low-volume industrial or prototype products stay on
FPGA/structured ASIC.

## 9. Standard-Cell vs. Full-Custom vs. Structured ASIC

| Approach | Design effort | Unit cost | NRE | Performance/power | Flexibility |
|----------|---------------|-----------|-----|-------------------|-------------|
| FPGA | lowest | highest | lowest | moderate | reprogrammable |
| Structured ASIC (e.g., eASIC, VIA) | low–medium | low | medium | near-ASIC | limited metal-only customization |
| Standard-cell ASIC | high | low | high | high | none (fixed function) |
| Full-custom ASIC | highest | lowest at volume | highest | highest | none |

- **Standard-cell**: synthesized RTL mapped to pre-characterized cells;
  place-and-route produces the final mask. Used for CPUs, SoCs, most ASICs.
- **Full-custom**: hand-drawn transistors for critical paths (e.g., a CPU's
  execution units, PLLs, I/O). Reserved for the highest-performance blocks;
  used in leading-edge processors and some analog/mixed-signal chips.
- **Structured/gate-array**: pre-fabricated transistor layers; only
  metal interconnect masks are custom. Cuts NRE and mask cost dramatically;
  ideal for mid-volume designs.
- **Chiplet/2.5D/3D**: disaggregates a large die into smaller chiplets
  (e.g., compute + I/O + HBM stacks) connected by interposer or hybrid
  bonding; improves yield and allows mixing process nodes, at the cost of
  interconnect complexity.

## 10. Tape-out Checklist

Before committing masks:

1. **Timing closure** — all paths meet constraints at worst-case corners
   (SS/125°C for setup, FF/0°C... typical multi-corner multi-mode).
2. **DRC/LVS clean** — design-rule check and layout-vs-schematic sign-off.
3. **DFT** — scan chains inserted, pattern coverage ≥ target (often
   99%+ stuck-at).
4. **Verification sign-off** — simulation + formal coverage closure;
   emulation on real workloads where feasible.
5. **Reliability** — EM/IR-drop analysis, antenna checks, ESD structures.
6. **Mask/PO** — tape-out review, mask order, wafer bank, package assembly,
   final test program.

Each re-spin costs another mask set; the goal is first-pass silicon success.

## 11. When ASIC Is the Wrong Choice

- **Low volume** (< tens of thousands units): NRE never amortizes.
- **Rapidly evolving spec**: an FPGA can be re-synthesized in hours; an ASIC
  respin takes months.
- **Prototyping/bring-up**: use FPGA or structured ASIC first; convert to
  standard-cell once the design is stable.
- **Mixed-signal uncertainty**: analog blocks are hard to verify pre-silicon;
  consider separate analog ASIC or FPGA + external analog.

## 12. Exercises

1. Compute break-even volume for an ASIC with $3M NRE, $30 unit cost vs.
   $100 FPGA unit cost. At what volume does the ASIC save money?
2. Explain why structured ASICs have lower NRE than standard-cell ASICs and
   what performance penalty they typically pay.
3. A design team has a stable, high-volume product (>1M units/year) needing
   10× FPGA performance. Which ASIC approach minimizes risk?
4. List three reasons a first-tape-out might fail despite clean DRC/LVS, and
   the verification technique that would have caught each.
5. Research: what is a "shuttle run" and when is it a sensible ASIC strategy?

## 13. Further Reading

- **Weste & Harris**, *CMOS VLSI Design* — standard-cell methodology.
- **Rabaey et al.**, *Digital Integrated Circuits* — VLSI design principles.
- **Kahng et al.**, *VLSI Physical Design* — place-and-route and timing.
- **Industry reports** on advanced packaging (chiplets, 2.5D/3D) for
  modern heterogeneous integration.
