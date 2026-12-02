---
id: "14-11"
title: "IC Design Flow and EDA Tools: From Specification to Silicon"
domain: "Digital Logic"
subdomain: "IC Design"
abstract: "A detailed treatment of the IC design flow and EDA (Electronic Design Automation) tools: the complete design process from specification to tape-out, major EDA tool categories (simulation, synthesis, place & route, verification, DFT), and the role of EDA in modern chip design."
keywords: ["IC design", "EDA", "simulation", "synthesis", "place and route", "verification", "DFT", "tape-out", "design flow"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.9"
sources:
  - "Kahng et al., 'VLSI Physical Design'"
  - "Synopsys/Cadence/Siemens EDA documentation"
  - "Weste & Harris, 'CMOS VLSI Design'"
evidence_class: "widely_accepted_practice"
related: ["14-08", "14-09", "14-12"]
status: "IN PROGRESS"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/11_ic_design_flow_and_eda.md
document_type: document
last_reviewed: 2026-12-01
---

# IC Design Flow and EDA Tools




## 1. IC Design Flow Overview

The **IC design flow** converts a specification into a manufacturable chip:

```
Specification → Architecture → RTL → Functional Verification →
Synthesis → Physical Design → DFT → Timing/Power/SI Closure →
Tape-out → Fabrication → Testing → Packaging
```

Each stage uses specialized **EDA (Electronic Design Automation)** tools.

## 2. Design Stages

### Specification

- Define functionality, interfaces, performance, power.
- Often in natural language or block diagrams.

### Architecture

- High-level design: algorithms, partitioning, interfaces.
- May include system-level modeling (SystemC, MATLAB).

### RTL Design

- Write Verilog/SystemVerilog/VHDL.
- Hierarchical design: modules, IP cores.

### Functional Verification

- **Simulation**: testbench-driven verification.
- **Formal verification**: prove correctness.
- **Assertion-based verification**: SystemVerilog assertions.
- **Coverage**: measure test coverage.

Verification consumes 50-70% of design effort for complex chips.

### Synthesis

- RTL → gate-level netlist.
- Logic optimization, technology mapping.
- Constraint-driven (timing, area, power).

### Physical Design

- Floorplanning, placement, CTS, routing.
- Timing analysis, signal integrity, power analysis.
- Design closure.

### DFT (Design for Test)

- **Scan chains**: testability structures.
- **BIST (Built-In Self-Test)**: on-chip test patterns.
- **ATPG (Automatic Test Pattern Generation)**: test vectors.
- **Boundary scan (JTAG)**: external test access.

### Tape-out

- Final layout sent to foundry.
- Mask generation, wafer fabrication.
- Cost: $1M-$10M+ for advanced nodes.

## 3. EDA Tool Categories

### Simulation

- **ModelSim** (Siemens): RTL simulation.
- **VCS** (Synopsys): high-performance simulation.
- **Xcelium** (Cadence): simulation + formal.
- **Icarus Verilog**: open-source.

### Synthesis

- **Design Compiler** (Synopsys): ASIC synthesis.
- **Genus** (Cadence): ASIC synthesis.
- **Vivado Synthesis** (AMD/Xilinx): FPGA synthesis.
- **Quartus** (Intel): FPGA synthesis.
- **Yosys**: open-source synthesis.

### Place & Route

- **IC Compiler II** (Synopsys): physical design.
- **Innovus** (Cadence): physical design.
- **Vivado** (AMD/Xilinx): FPGA P&R.
- **Quartus** (Intel): FPGA P&R.
- **nextpnr**: open-source P&R.

### Verification

- **VCS** (Synopsys): simulation + formal.
- **Xcelium** (Cadence): simulation + formal.
- **JasperGold** (Cadence): formal verification.
- **VC Formal** (Synopsys): formal verification.
- **UVM**: verification methodology.

### DFT

- **TestMAX** (Synopsys): DFT.
- **Modus** (Cadence): DFT.
- **Tessent** (Siemens): DFT.

### Timing/Power/SI

- **PrimeTime** (Synopsys): STA.
- **Tempus** (Cadence): STA.
- **Voltus** (Cadence): power integrity.
- **StarRC** (Synopsys): extraction.

## 4. Major EDA Vendors

- **Synopsys**: largest EDA vendor, comprehensive tool suite.
- **Cadence**: second largest, strong in physical design and custom IC.
- **Siemens EDA** (formerly Mentor): simulation, DFT, PCB.
- **Ansys**: simulation, thermal, EM.
- **Open-source**: Yosys, nextpnr, Icarus Verilog, OpenROAD.

## 5. Design Methodologies

### ASIC Design

- **Standard-cell**: pre-designed cells, automated P&R.
- **Full-custom**: hand-crafted for critical blocks.
- **Structured ASIC**: pre-defined layers, customizable.

### FPGA Design

- **RTL → synthesis → P&R → bitstream**.
- **HLS (High-Level Synthesis)**: C/C++ → RTL.
- **Soft processors**: implement CPUs in FPGA fabric.

### Analog/Mixed-Signal

- **SPICE simulation**: circuit-level simulation.
- **Custom layout**: hand-crafted analog circuits.
- **Mixed-signal verification**: digital + analog co-simulation.

## 6. Challenges

- **Complexity**: billions of transistors, verification is hard.
- **Time-to-market**: design cycles are long.
- **Cost**: EDA tools and fabrication are expensive.
- **Power**: power density limits performance.
- **Yield**: manufacturing defects reduce yield.
- **Security**: hardware Trojans, side channels.

## 7. Open-Source EDA

- **Yosys**: synthesis.
- **nextpnr**: place & route.
- **Icarus Verilog**: simulation.
- **OpenROAD**: full RTL-to-GDS flow.
- **SkyWater PDK**: open-source 130nm process.

Open-source EDA is growing but less mature than commercial tools.

## 9. Worked Example: The ASIC Design Flow

```
1. Specification → architectural model (SystemC, C++)
2. RTL design → Verilog/VHDL
3. Functional verification → UVM testbenches, assertions
4. Logic synthesis → gate-level netlist (Design Compiler, Genus)
5. Floorplanning → die area, block placement, pad ring
6. Placement → standard cells to sites
7. Clock tree synthesis → balanced clock distribution
8. Routing → connect all nets
9. Physical verification → DRC, LVS, STA, SI, EM, antenna
10. Signoff → GDSII layout → foundry
11. Fabrication → masks, wafer, test, package
12. Post-silicon validation → bring-up, characterization
```

Each step has multiple iterations — a complex SoC takes 12–24 months
and $50M+ (advanced node, high volume).

## 10. Verification: The Dominant Cost

**Verification vs. design effort:** typically 60–70% of project effort
is verification — finding bugs before tapeout.

**Verification methods:**
- **Simulation:** UVM testbenches, constrained random, coverage-driven.
- **Formal verification:** model checking, theorem proving — exhaustive.
- **Emulation:** FPGA-based, ~1 MHz — fast enough for software bring-up.
- **FPGA prototyping:** ~50–100 MHz — software validation.
- **Post-silicon:** real silicon, software debug.

**Bug escapes:** bugs found after tapeout cost 100–1000× more to fix
(mask respin $1M–$10M+). This is why verification is so heavily
resourced.

## 11. EDA Tools Landscape

**Major vendors:**
- **Synopsys:** Design Compiler, PrimeTime, VCS, Fusion Compiler —
  ~30% market share.
- **Cadence:** Genus, Innovus, Virtuoso, JasperGold — ~30%.
- **Siemens EDA (Mentor):** Calibre, Tessent, Questa — ~15%.
- **Ansys:** RedHawk, Totem — power/thermal analysis.

**Open-source:**
- **Yosys:** synthesis (limited vs. commercial).
- **OpenROAD:** place & route (Google-sponsored).
- **Verilator/Icarus:** simulation.
- **SymbiYosys:** formal verification.

Open-source EDA is improving but still ~2–3 nodes behind commercial
tools — sufficient for research/education, not production tapeout.

## 12. Advanced Nodes: The Cost Explosion

| Node | Mask cost | NRE total | Unit cost (high vol) |
|---|---|---|---|
| 28nm | ~$500K | ~$5M | ~$5–20 |
| 16nm | ~$1M | ~$10M | ~$10–50 |
| 7nm | ~$3M | ~$30M | ~$50–200 |
| 5nm | ~$5M | ~$50M+ | ~$100–500 |
| 3nm | ~$10M+ | ~$100M+ | ~$200–1000 |

**Consequences:**
- Only large companies can afford leading-edge ASICs.
- Chiplets and advanced packaging extend node lifetime.
- More designs stay at mature nodes (28nm, 16nm) for cost.

## 13. Exercises

1. List the ASIC design flow steps in order. Which are most time-
   consuming? Which have the highest bug-escape cost?
2. A project has 100 engineers: 30 design, 50 verification, 20 physical.
   Is this ratio typical? Why is verification so heavily staffed?
3. Compare commercial vs. open-source EDA for a 28nm design: what can
   open-source tools do? What can't they?
4. A 5nm ASIC has $50M NRE. At $100/unit, how many units to break even?
   At $500/unit?

## 14. Mask Costs and Node Economics

| Node | Mask cost | NRE total | Break-even volume |
|---|---|---|---|
| 28nm | ~$500K | ~$5M | ~10K units @ $500 |
| 16nm | ~$1M | ~$10M | ~20K units @ $500 |
| 7nm | ~$3M | ~$30M | ~60K units @ $500 |
| 5nm | ~$5M | ~$50M | ~100K units @ $500 |
| 3nm | ~$10M | ~$100M | ~200K units @ $500 |

**Implication:** only high-volume products justify leading-edge nodes.
Low-volume designs stay at mature nodes (28nm, 16nm) or use FPGA.

## 15. Post-Silicon Validation

After tapeout and fabrication:

**Bring-up:**
- Power-on, clock, reset verification.
- Basic functionality tests (hello world, memory test).
- Interface testing (PCIe, DDR, USB).

**Characterization:**
- Timing margin measurement (actual vs. spec).
- Power measurement (actual vs. estimate).
- Temperature testing (thermal characterization).

**Bug escapes:**
- ~0.1–1 bugs per million gates escape to silicon.
- Found in post-silicon validation — require workarounds or respin.
- Respins cost $1M–$10M+ (mask + fab + time).

## 16. Design for Test (DFT)

**Scan chains:** shift test patterns through FFs.

```
Test mode: FFs connected as shift register
Scan in: load test pattern
Scan out: read results
```

**Coverage:** stuck-at, transition, path delay faults.

**Compression:** reduce test data volume — essential for large chips.

**JTAG:** boundary scan for board-level test.

## 17. Exercises (continued)

5. A 3nm ASIC has $100M NRE. At $1000/unit, break-even volume? At
   $5000/unit?
6. Post-silicon finds a timing bug. What are the options? (Respin,
   frequency reduction, or workaround?)
7. Design a scan chain for a 1000-FF design. How many scan chains
   needed for reasonable test time?
8. Compare FPGA prototyping vs. emulation: which is faster? Which is
   cheaper?

## 15. Mask Costs and Node Economics

| Node | Mask cost | NRE total | Break-even volume |
|---|---|---|---|
| 28nm | ~$500K | ~$5M | ~10K units @ $500 |
| 16nm | ~$1M | ~$10M | ~20K units @ $500 |
| 7nm | ~$3M | ~$30M | ~60K units @ $500 |
| 5nm | ~$5M | ~$50M | ~100K units @ $500 |
| 3nm | ~$10M | ~$100M | ~200K units @ $500 |

**Implication:** only high-volume products justify leading-edge nodes.
Low-volume designs stay at mature nodes (28nm, 16nm) or use FPGA.

## 16. Post-Silicon Validation

After tapeout and fabrication:

**Bring-up:**
- Power-on, clock, reset verification.
- Basic functionality tests (hello world, memory test).
- Interface testing (PCIe, DDR, USB).

**Characterization:**
- Timing margin measurement (actual vs. spec).
- Power measurement (actual vs. estimate).
- Temperature testing (thermal characterization).

**Bug escapes:**
- ~0.1–1 bugs per million gates escape to silicon.
- Found in post-silicon validation — require workarounds or respin.
- Respins cost $1M–$10M+ (mask + fab + time).

## 17. Design for Test (DFT)

**Scan chains:** shift test patterns through FFs.

```
Test mode: FFs connected as shift register
Scan in: load test pattern
Scan out: read results
```

**Coverage:** stuck-at, transition, path delay faults.

**Compression:** reduce test data volume — essential for large chips.

**JTAG:** boundary scan for board-level test.

## 18. Exercises (continued)

17. A 3nm ASIC has $100M NRE. At $1000/unit, break-even volume? At
    $5000/unit?
18. Post-silicon finds a timing bug. What are the options? (Respin,
    frequency reduction, or workaround?)
19. Design a scan chain for a 1000-FF design. How many scan chains
    needed for reasonable test time?
20. Compare FPGA prototyping vs. emulation: which is faster? Which is
    cheaper?

## 19. EDA Tool Landscape

**Major vendors:**
- **Synopsys:** Design Compiler, PrimeTime, VCS, Fusion Compiler —
  ~30% market share.
- **Cadence:** Genus, Innovus, Virtuoso, JasperGold — ~30%.
- **Siemens EDA (Mentor):** Calibre, Tessent, Questa — ~15%.
- **Ansys:** RedHawk, Totem — power/thermal analysis.

**Open-source:**
- **Yosys:** synthesis (limited vs. commercial).
- **OpenROAD:** place & route (Google-sponsored).
- **Verilator/Icarus:** simulation.
- **SymbiYosys:** formal verification.

Open-source EDA is improving but still ~2–3 nodes behind commercial
tools — sufficient for research/education, not production tapeout.

## 20. Advanced Nodes: The Cost Explosion

| Node | Mask cost | NRE total | Unit cost (high vol) |
|---|---|---|---|
| 28nm | ~$500K | ~$5M | ~$5–20 |
| 16nm | ~$1M | ~$10M | ~$10–50 |
| 7nm | ~$3M | ~$30M | ~$50–200 |
| 5nm | ~$5M | ~$50M+ | ~$100–500 |
| 3nm | ~$10M+ | ~$100M+ | ~$200–1000 |

**Consequences:**
- Only large companies can afford leading-edge ASICs.
- Chiplets and advanced packaging extend node lifetime.
- More designs stay at mature nodes (28nm, 16nm) for cost.

## 21. Exercises (continued)

17. List the ASIC design flow steps in order. Which are most time-
    consuming? Which have the highest bug-escape cost?
18. A project has 100 engineers: 30 design, 50 verification, 20 physical.
    Is this ratio typical? Why is verification so heavily staffed?
19. Compare commercial vs. open-source EDA for a 28nm design: what can
    open-source tools do? What can't they?
20. A 5nm ASIC has $50M NRE. At $100/unit, how many units to break even?
    At $500/unit?

## 22. Verification Methodology: The 70/30 Rule

Industry rule of thumb: ~70% of project effort is verification, ~30%
is design. For a 100-engineer project, that's ~70 verification
engineers — the largest team.

**Why so much verification:**
- Bug escapes cost 100–1000× more post-tapeout.
- Modern SoCs have billions of transistors — manual verification
  impossible.
- Software/hardware interaction bugs only appear in system context.

**Verification pyramid:**
- Unit tests (module-level): fast, many.
- Integration tests (block-level): medium, fewer.
- System tests (full-chip): slow, fewest but most comprehensive.

## 23. Bug Escape Analysis

**Bug types by severity:**
- **Critical:** functional failure, data corruption — must fix.
- **Major:** performance degradation, rare failure — should fix.
- **Minor:** cosmetic, rare corner case — may defer.

**Root causes:**
- Incomplete specification — requirements unclear.
- Complex interactions — multiple blocks, timing, protocol violations.
- Rare corner cases — specific input sequences, timing windows.
- Human error — typos, misunderstandings.

**Prevention:**
- Better specifications (formal, executable).
- More comprehensive testbenches.
- Formal verification for critical blocks.
- Post-silicon debug infrastructure.

## 24. Exercises (continued)

21. List the ASIC design flow steps in order. Which are most time-
    consuming? Which have the highest bug-escape cost?
22. A project has 100 engineers: 30 design, 50 verification, 20 physical.
    Is this ratio typical? Why is verification so heavily staffed?
23. Compare commercial vs. open-source EDA for a 28nm design: what can
    open-source tools do? What can't they?
24. A 5nm ASIC has $50M NRE. At $100/unit, how many units to break even?
    At $500/unit?

## 24. Verification Methodology: The 70/30 Rule

Industry rule of thumb: ~70% of project effort is verification, ~30%
is design. For a 100-engineer project, that's ~70 verification
engineers — the largest team.

**Why so much verification:**
- Bug escapes cost 100–1000× more post-tapeout.
- Modern SoCs have billions of transistors — manual verification
  impossible.
- Software/hardware interaction bugs only appear in system context.

**Verification pyramid:**
- Unit tests (module-level): fast, many.
- Integration tests (block-level): medium, fewer.
- System tests (full-chip): slow, fewest but most comprehensive.

## 25. Bug Escape Analysis

**Bug types by severity:**
- **Critical:** functional failure, data corruption — must fix.
- **Major:** performance degradation, rare failure — should fix.
- **Minor:** cosmetic, rare corner case — may defer.

**Root causes:**
- Incomplete specification — requirements unclear.
- Complex interactions — multiple blocks, timing, protocol violations.
- Rare corner cases — specific input sequences, timing windows.
- Human error — typos, misunderstandings.

## 26. Exercises (continued)

25. List the ASIC design flow steps in order. Which are most time-
    consuming? Which have the highest bug-escape cost?
26. A project has 100 engineers: 30 design, 50 verification, 20 physical.
    Is this ratio typical? Why is verification so heavily staffed?
27. Compare commercial vs. open-source EDA for a 28nm design: what can
    open-source tools do? What can't they?
28. A 5nm ASIC has $50M NRE. At $100/unit, how many units to break even?
    At $500/unit?

## 27. Bug Escape Analysis

**Bug types by severity:**
- **Critical:** functional failure, data corruption — must fix.
- **Major:** performance degradation, rare failure — should fix.
- **Minor:** cosmetic, rare corner case — may defer.

**Root causes:**
- Incomplete specification — requirements unclear.
- Complex interactions — multiple blocks, timing, protocol violations.
- Rare corner cases — specific input sequences, timing windows.
- Human error — typos, misunderstandings.

**Prevention:**
- Better specifications (formal, executable).
- More comprehensive testbenches.
- Formal verification for critical blocks.
- Post-silicon debug infrastructure.

## 28. Verification Methodology: The 70/30 Rule

Industry rule of thumb: ~70% of project effort is verification, ~30%
is design. For a 100-engineer project, that's ~70 verification
engineers — the largest team.

**Why so much verification:**
- Bug escapes cost 100–1000× more post-tapeout.
- Modern SoCs have billions of transistors — manual verification
  impossible.
- Software/hardware interaction bugs only appear in system context.

## 29. Exercises (continued)

29. List the ASIC design flow steps in order. Which are most time-
    consuming? Which have the highest bug-escape cost?
30. A project has 100 engineers: 30 design, 50 verification, 20 physical.
    Is this ratio typical? Why is verification so heavily staffed?
31. Compare commercial vs. open-source EDA for a 28nm design: what can
    open-source tools do? What can't they?
32. A 5nm ASIC has $50M NRE. At $100/unit, how many units to break even?
    At $500/unit?

## 33. Bug Escape Analysis

**Bug types by severity:**
- **Critical:** functional failure, data corruption — must fix.
- **Major:** performance degradation, rare failure — should fix.
- **Minor:** cosmetic, rare corner case — may defer.

**Root causes:**
- Incomplete specification — requirements unclear.
- Complex interactions — multiple blocks, timing, protocol violations.
- Rare corner cases — specific input sequences, timing windows.
- Human error — typos, misunderstandings.

**Prevention:**
- Better specifications (formal, executable).
- More comprehensive testbenches.
- Formal verification for critical blocks.
- Post-silicon debug infrastructure.

## 34. Verification Methodology: The 70/30 Rule

Industry rule of thumb: ~70% of project effort is verification, ~30%
is design. For a 100-engineer project, that's ~70 verification
engineers — the largest team.

**Why so much verification:**
- Bug escapes cost 100–1000× more post-tapeout.
- Modern SoCs have billions of transistors — manual verification
  impossible.
- Software/hardware interaction bugs only appear in system context.

## 35. Exercises (continued)

37. List the ASIC design flow steps in order. Which are most time-
    consuming? Which have the highest bug-escape cost?
38. A project has 100 engineers: 30 design, 50 verification, 20 physical.
    Is this ratio typical? Why is verification so heavily staffed?
39. Compare commercial vs. open-source EDA for a 28nm design: what can
    open-source tools do? What can't they?
40. A 5nm ASIC has $50M NRE. At $100/unit, how many units to break even?
    At $500/unit?

## 8. Summary

- IC design flow: spec → architecture → RTL → verification → synthesis →
  physical design → DFT → tape-out → fabrication → testing.
- EDA tools: simulation, synthesis, P&R, verification, DFT, timing/power.
- Major vendors: Synopsys, Cadence, Siemens, Ansys.
- Methodologies: ASIC (standard-cell, full-custom), FPGA, analog.
- Challenges: complexity, time, cost, power, yield, security.
- Open-source: Yosys, nextpnr, OpenROAD growing.
