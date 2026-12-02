---
id: "14-07"
title: "FPGA Architecture and Design: Programmable Logic Devices"
domain: "Digital Logic"
subdomain: "FPGA"
abstract: "A detailed treatment of FPGA (Field-Programmable Gate Array) architecture: configurable logic blocks (CLBs), programmable interconnect, block RAM, DSP slices, I/O resources, configuration memory, and the FPGA design flow. Covers major FPGA families (Xilinx/AMD, Intel/Altera, Lattice, Microchip) and FPGA vs. ASIC trade-offs."
keywords: ["FPGA", "CLB", "LUT", "programmable logic", "Xilinx", "Intel", "block RAM", "DSP", "configuration"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.9"
sources:
  - "Xilinx/AMD FPGA documentation"
  - "Intel/Altera FPGA documentation"
  - "Trimberger, 'Field-Programmable Gate Arrays'"
evidence_class: "officially_specified"
related: ["14-08", "14-11", "15-01"]
status: "IN PROGRESS"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/07_fpga_architecture_and_design.md
document_type: document
last_reviewed: 2026-12-01
---

# FPGA Architecture and Design



## 1. What is an FPGA?

A **Field-Programmable Gate Array (FPGA)** is a semiconductor device that
can be programmed to implement arbitrary digital logic after manufacturing.
Unlike ASICs (fixed at fabrication), FPGAs are reconfigurable — the same
device can implement different circuits by loading different configuration
data.

FPGAs bridge the gap between:
- **ASICs**: fastest, lowest power, but expensive NRE and long design cycle.
- **Processors**: flexible software but fixed hardware.
- **FPGAs**: reconfigurable hardware, moderate performance, lower NRE.

## 2. FPGA Architecture

### Configurable Logic Blocks (CLBs)

The basic logic unit. Contains:

- **LUTs (Look-Up Tables)**: implement arbitrary Boolean functions. A 6-input
  LUT can implement any 6-variable function (64-bit truth table).
- **Flip-flops**: registers for sequential logic.
- **Multiplexers**: select LUT output or register output.
- **Carry logic**: dedicated adders for arithmetic.

Modern CLBs (e.g., Xilinx UltraScale) contain 8 LUTs + 8 flip-flops per slice.

### Programmable Interconnect

Wires and switches connecting CLBs, block RAM, DSP slices, I/O. Implemented
as:

- **Switch matrices**: configurable connections at intersections.
- **Routing channels**: horizontal and vertical wires.
- **Buffers**: amplify signals for long distances.

### Block RAM (BRAM)

Dedicated on-chip memory blocks:

- **Sizes**: 18Kb to 36Kb per block (varies by family).
- **Configurations**: true dual-port, simple dual-port, FIFO.
- **Speed**: faster than external memory, slower than LUTs/registers.

### DSP Slices

Dedicated arithmetic units for DSP/ML:

- **Multipliers**: 18x18 or 27x18 bit multipliers.
- **Accumulators**: add/subtract results.
- **ALUs**: additional arithmetic.

Used for FIR filters, FFTs, matrix operations.

### I/O Resources

- **I/O pins**: connect to external devices.
- **I/O standards**: LVCMOS, LVDS, HSTL, etc.
- **SerDes**: high-speed serial transceivers (PCIe, Ethernet, etc.).
- **Clock management**: PLLs, MMCMs for clock generation.

### Configuration Memory

Stores the FPGA configuration (which LUTs, interconnect, etc.). Types:

- **SRAM-based**: volatile, needs external config memory or JTAG.
- **Flash-based**: non-volatile, instant-on.
- **Antifuse**: one-time programmable (OTP).

## 3. FPGA Families

### Xilinx/AMD

- **7 Series** (Artix-7, Kintex-7, Virtex-7): mature, widely used.
- **UltraScale/UltraScale+**: 20nm/16nm, high performance.
- **Versal**: heterogeneous (FPGA + ARM cores + AI engines).

### Intel/Altera

- **Cyclone**: low-cost, low-power.
- **Arria**: mid-range.
- **Stratix**: high-performance.
- **Agilex**: latest generation.

### Lattice Semiconductor

- **iCE40**: low-cost, low-power (open-source tools).
- **ECP5**: mid-range.
- **Certus**: high-performance.

### Microchip (Microsemi)

- **IGLOO/SmartFusion**: flash-based, secure.
- **PolarFire**: low-power, mid-range.
- **RTG4**: radiation-tolerant.

## 4. FPGA Design Flow

1. **Specification**: define functionality.
2. **RTL design**: write Verilog/SystemVerilog/VHDL.
3. **Simulation**: verify correctness.
4. **Synthesis**: convert RTL to gates (Vivado, Quartus).
5. **Place & Route**: map to FPGA resources.
6. **Timing analysis**: verify timing constraints.
7. **Programming**: load bitstream to FPGA.
8. **Verification**: test on hardware.

Tools:
- **Xilinx Vivado**: industry standard for Xilinx.
- **Intel Quartus**: for Intel/Altera.
- **Lattice Diamond/Radiant**: for Lattice.
- **Open-source**: Yosys (synthesis), nextpnr (place & route), Icarus
  Verilog (simulation).

## 5. FPGA vs. ASIC

| Aspect | FPGA | ASIC |
|---|---|---|
| NRE cost | Low | High ($1M+) |
| Design cycle | Weeks-months | Months-years |
| Performance | Moderate | Highest |
| Power | Higher | Lowest |
| Flexibility | Reconfigurable | Fixed |
| Unit cost | Higher | Lower (volume) |
| Time to market | Fast | Slow |

FPGAs are ideal for prototyping, low-volume products, and applications
requiring reconfigurability. ASICs are better for high-volume, power-
critical, or performance-critical applications.

## 6. Applications

- **Prototyping**: validate designs before ASIC tape-out.
- **Aerospace/Defense**: radiation-tolerant FPGAs for space/military.
- **Data centers**: FPGA acceleration for networking, storage, ML.
- **Embedded**: soft processors, custom peripherals.
- **Industrial**: motor control, PLCs, real-time systems.
- **Research**: architecture exploration, custom accelerators.

## 8. Worked Example: FPGA CLB Architecture

A Configurable Logic Block (CLB) contains:

```
CLB
├── Slice 0
│   ├── LUT4 (16-bit truth table -> 1 bit out)
│   ├── 4 FFs (or latches)
│   └── carry chain logic (for arithmetic)
├── Slice 1 (same)
├── ... (8 slices typical)
└── Routing channels connecting to neighbors
```

**LUT4:** a 4-input lookup table storing a 16-bit truth table in SRAM.
Any 4-input Boolean function fits in one LUT — this is the FPGA's
"universal gate."

**Example:** implement `Y = A·B + C·D` in a LUT4:

```
Truth table: A B C D -> Y
0000 -> 0, 0001 -> 0, ..., 1100 -> 1, 1101 -> 0, 1110 -> 0, 1111 -> 1
16-bit pattern: 0x8003 (bits for minterms 3,12,15)
```

The LUT's SRAM stores this pattern; inputs A,B,C,D address the memory;
output is the stored bit.

## 9. FPGA Routing: The Interconnect Bottleneck

FPGA performance depends heavily on routing:

- **Local routing:** within a CLB — fast, dedicated.
- **General-purpose routing:** between CLBs via switch boxes — slower,
  ~50–70% of total delay.
- **Global routing:** long-distance via dedicated lines — fastest for
  long paths.

**Routing congestion:** if too many signals need the same channel,
the router can't fit the design → placement must spread logic out.
This is why FPGA place-and-route is NP-hard and takes minutes to hours.

## 10. FPGA vs. ASIC: The Fundamental Trade-off

| Aspect | FPGA | ASIC |
|---|---|---|
| NRE cost | ~$0 (dev board $100-1000) | $1M–$100M (mask, fab) |
| Unit cost | $10–$1000 | $0.10–$10 (high volume) |
| Performance | ~50–70% of ASIC | Best possible |
| Power | Higher (reconfigurable overhead) | Lowest |
| Time to market | Days–weeks | Months–years |
| Flexibility | Reprogrammable | Fixed |
| Capacity | ~1M LUTs max | Billions of transistors |

**When to use FPGA:**
- Prototyping before ASIC commitment.
- Low-volume (<10K units) products.
- Rapidly evolving standards (new protocols).
- Real-time systems needing deterministic latency.

**When to use ASIC:**
- High volume (>100K units) where unit cost dominates.
- Ultimate performance/power requirements.
- Custom instructions impossible in FPGA fabric.

## 11. FPGA Design Flow

```
RTL (Verilog/VHDL)
  ↓ synthesis (Vivado, Quartus, Yosys)
Gate-level netlist
  ↓ place & route (P&R)
Routed design (FPGA bitstream)
  ↓ program FPGA
Hardware running design
```

**Timing closure:** iterate P&R until all paths meet clock constraints.
FPGAs typically run at 100–500 MHz (vs. 3+ GHz ASIC) due to routing
delays and LUT overhead.

## 12. Modern FPGAs: SoC and Hard IPs

Modern FPGAs (Xilinx Versal, Intel Agilex, Lattice CrossLink — real
families) integrate:

- **Hard ARM cores:** Cortex-A53/A72 for control plane.
- **Hard DSP blocks:** dedicated multipliers (18×18, 27×18) — faster
  than LUT-based arithmetic.
- **High-speed transceivers:** 28–112 Gbps serial links (PCIe, Ethernet,
  JESD204B for data converters).
- **HBM stacks:** some FPGAs (Alveo U280/U55C) include HBM2e for
  bandwidth-hungry workloads.

This blurs the line between FPGA and SoC — modern FPGAs are heterogeneous
computing platforms, not just glue logic.

## 13. Exercises

1. Implement `Y = (A & B) | (C & ~D)` in a LUT4. Write the 16-bit truth
   table and verify for all 16 input combinations.
2. A design uses 50K LUTs on a 100K-LUT FPGA. If routing congestion
   forces 30% logic duplication, how many effective LUTs are needed?
3. Compare FPGA and ASIC for a 10K-unit product: FPGA dev board $500 +
   $200/unit = $2.5M total; ASIC NRE $5M + $5/unit = $5.05M. Which wins?
4. A DSP block does 18×18 multiply in 1 cycle at 500 MHz. A LUT-based
   multiplier takes 10 LUTs and 3 cycles. For a design needing 100
   multiplies/cycle, which is better?

## 14. FPGA Configuration and Bitstream

FPGA configuration loads the bitstream into SRAM cells:

```
Bitstream → configuration controller → SRAM cells → LUTs, FFs, routing
```

**Configuration modes:**
- **Master:** FPGA reads from external flash (SPI, BPI, NAND).
- **Slave:** external host writes bitstream via JTAG, SelectMAP.
- **Partial:** reconfigure part of FPGA while rest runs — dynamic
  partial reconfiguration (DPR).

**Bitstream size:** ~10–100 Mbit for mid-size FPGAs → ~1–10 MB file.
Load time ~10–100 ms depending on interface speed.

## 15. FPGA Timing Closure

FPGAs run at 100–500 MHz (vs. 3+ GHz ASIC) due to:

- **LUT delay:** ~0.5–1 ns per LUT level.
- **Routing delay:** ~0.5–2 ns per hop — dominates critical path.
- **Clock skew:** routing imbalance → skew.

**Timing closure techniques:**
- **Pipeline:** insert registers to break long paths.
- **Retiming:** move registers across logic.
- **Floorplanning:** constrain placement for critical paths.
- **Replication:** duplicate logic to reduce fanout.

## 16. FPGA vs. GPU for Acceleration

| Aspect | FPGA | GPU |
|---|---|---|
| Latency | ~µs (reconfigurable) | ~5-10µs (launch) |
| Throughput | Medium (100s GFLOP/s) | High (10s TFLOP/s) |
| Power | Low-medium (10-100W) | High (300-1000W) |
| Flexibility | Reprogrammable | Fixed ISA (CUDA) |
| Development | HDL (hard) | CUDA (easier) |

**When FPGA wins:**
- Deterministic latency (real-time control).
- Custom protocols (proprietary interfaces).
- Power-constrained edge devices.
- Rapidly evolving standards.

**When GPU wins:**
- Massively parallel workloads (ML, graphics).
- High throughput requirements.
- Existing CUDA ecosystem.

## 17. Exercises (continued)

5. A design needs 200MHz on FPGA. Critical path is 8 LUT levels +
   10 routing hops. Estimate delay. What optimizations help?
6. Compare FPGA vs. GPU for a 100W power budget: which gives more
   throughput for a matrix multiply?
7. Partial reconfiguration: what applications benefit? What's the
   reconfiguration time?
8. Design a FIFO using FPGA block RAM vs. distributed LUT RAM —
   trade-offs?

## 18. FPGA Configuration and Bitstream

FPGA configuration loads the bitstream into SRAM cells:

```
Bitstream → configuration controller → SRAM cells → LUTs, FFs, routing
```

**Configuration modes:**
- **Master:** FPGA reads from external flash (SPI, BPI, NAND).
- **Slave:** external host writes bitstream via JTAG, SelectMAP.
- **Partial:** reconfigure part of FPGA while rest runs — dynamic
  partial reconfiguration (DPR).

**Bitstream size:** ~10–100 Mbit for mid-size FPGAs → ~1–10 MB file.
Load time ~10–100 ms depending on interface speed.

## 19. FPGA Timing Closure

FPGAs run at 100–500 MHz (vs. 3+ GHz ASIC) due to:

- **LUT delay:** ~0.5–1 ns per LUT level.
- **Routing delay:** ~0.5–2 ns per hop — dominates critical path.
- **Clock skew:** routing imbalance → skew.

**Timing closure techniques:**
- **Pipeline:** insert registers to break long paths.
- **Retiming:** move registers across logic.
- **Floorplanning:** constrain placement for critical paths.
- **Replication:** duplicate logic to reduce fanout.

## 20. FPGA vs. GPU for Acceleration

| Aspect | FPGA | GPU |
|---|---|---|
| Latency | ~µs (reconfigurable) | ~5-10µs (launch) |
| Throughput | Medium (100s GFLOP/s) | High (10s TFLOP/s) |
| Power | Low-medium (10-100W) | High (300-1000W) |
| Flexibility | Reprogrammable | Fixed ISA (CUDA) |
| Development | HDL (hard) | CUDA (easier) |

**When FPGA wins:**
- Deterministic latency (real-time control).
- Custom protocols (proprietary interfaces).
- Power-constrained edge devices.
- Rapidly evolving standards.

**When GPU wins:**
- Massively parallel workloads (ML, graphics).
- High throughput requirements.
- Existing CUDA ecosystem.

## 21. Exercises (continued)

17. A design needs 200MHz on FPGA. Critical path is 8 LUT levels +
    10 routing hops. Estimate delay. What optimizations help?
18. Compare FPGA vs. GPU for a 100W power budget: which gives more
    throughput for a matrix multiply?
19. Partial reconfiguration: what applications benefit? What's the
    reconfiguration time?
20. Design a FIFO using FPGA block RAM vs. distributed LUT RAM —
    trade-offs?

## 22. Modern FPGAs: SoC and Hard IPs

Modern FPGAs (Xilinx Versal, Intel Agilex, Lattice CrossLink — real
families) integrate:

- **Hard ARM cores:** Cortex-A53/A72 for control plane.
- **Hard DSP blocks:** dedicated multipliers (18×18, 27×18) — faster
  than LUT-based arithmetic.
- **High-speed transceivers:** 28–112 Gbps serial links (PCIe, Ethernet,
  JESD204B for data converters).
- **HBM stacks:** some FPGAs (Alveo U280/U55C) include HBM2e for
  bandwidth-hungry workloads.

This blurs the line between FPGA and SoC — modern FPGAs are heterogeneous
computing platforms, not just glue logic.

## 23. FPGA Design Flow

```
RTL (Verilog/VHDL)
  ↓ synthesis (Vivado, Quartus, Yosys)
Gate-level netlist
  ↓ place & route (P&R)
Routed design (FPGA bitstream)
  ↓ program FPGA
Hardware running design
```

**Timing closure:** iterate P&R until all paths meet clock constraints.
FPGAs typically run at 100–500 MHz (vs. 3+ GHz ASIC) due to routing
delays and LUT overhead.

## 24. Exercises (continued)

21. Compare FPGA and ASIC for a 10K-unit product: FPGA dev board $500 +
    $200/unit = $2.5M total; ASIC NRE $5M + $5/unit = $5.05M. Which wins?
22. A DSP block does 18×18 multiply in 1 cycle at 500 MHz. A LUT-based
    multiplier takes 10 LUTs and 3 cycles. For a design needing 100
    multiplies/cycle, which is better?
23. A design uses 50K LUTs on a 100K-LUT FPGA. If routing congestion
    forces 30% logic duplication, how many effective LUTs are needed?
24. Implement `Y = (A & B) | (C & ~D)` in a LUT4. Write the 16-bit truth
    table and verify for all 16 input combinations.

## 24. FPGA vs. ASIC: The Fundamental Trade-off

| Aspect | FPGA | ASIC |
|---|---|---|
| NRE cost | ~$0 (dev board $100-1000) | $1M–$100M (mask, fab) |
| Unit cost | $10–$1000 | $0.10–$10 (high volume) |
| Performance | ~50–70% of ASIC | Best possible |
| Power | Higher (reconfigurable overhead) | Lowest |
| Time to market | Days–weeks | Months–years |
| Flexibility | Reprogrammable | Fixed |
| Capacity | ~1M LUTs max | Billions of transistors |

**When to use FPGA:**
- Prototyping before ASIC commitment.
- Low-volume (<10K units) products.
- Rapidly evolving standards (new protocols).
- Real-time systems needing deterministic latency.

**When to use ASIC:**
- High volume (>100K units) where unit cost dominates.
- Ultimate performance/power requirements.
- Custom instructions impossible in FPGA fabric.

## 25. Exercises (continued)

25. Compare FPGA and ASIC for a 10K-unit product: FPGA dev board $500 +
    $200/unit = $2.5M total; ASIC NRE $5M + $5/unit = $5.05M. Which wins?
26. A DSP block does 18×18 multiply in 1 cycle at 500 MHz. A LUT-based
    multiplier takes 10 LUTs and 3 cycles. For a design needing 100
    multiplies/cycle, which is better?
27. A design uses 50K LUTs on a 100K-LUT FPGA. If routing congestion
    forces 30% logic duplication, how many effective LUTs are needed?
28. Implement `Y = (A & B) | (C & ~D)` in a LUT4. Write the 16-bit truth
    table and verify for all 16 input combinations.

## 26. FPGA Timing Closure Techniques

**Pipeline:** insert registers to break long paths — trades latency for
frequency.

**Retiming:** move registers across logic to balance pipeline stages.

**Floorplanning:** constrain placement for critical paths — keep
critical logic close together.

**Replication:** duplicate logic to reduce fanout — more area but
faster.

**Physical optimization:** post-route optimization — buffer insertion,
gate resizing, routing optimization.

## 27. FPGA vs. GPU for Acceleration

| Aspect | FPGA | GPU |
|---|---|---|
| Latency | ~µs (reconfigurable) | ~5-10µs (launch) |
| Throughput | Medium (100s GFLOP/s) | High (10s TFLOP/s) |
| Power | Low-medium (10-100W) | High (300-1000W) |
| Flexibility | Reprogrammable | Fixed ISA (CUDA) |
| Development | HDL (hard) | CUDA (easier) |

**When FPGA wins:**
- Deterministic latency (real-time control).
- Custom protocols (proprietary interfaces).
- Power-constrained edge devices.
- Rapidly evolving standards.

**When GPU wins:**
- Massively parallel workloads (ML, graphics).
- High throughput requirements.
- Existing CUDA ecosystem.

## 28. Exercises (continued)

29. A design needs 200MHz on FPGA. Critical path is 8 LUT levels +
    10 routing hops. Estimate delay. What optimizations help?
30. Compare FPGA vs. GPU for a 100W power budget: which gives more
    throughput for a matrix multiply?
31. Partial reconfiguration: what applications benefit? What's the
    reconfiguration time?
32. Design a FIFO using FPGA block RAM vs. distributed LUT RAM —
    trade-offs?

## 31. FPGA Timing Closure Techniques

**Pipeline:** insert registers to break long paths — trades latency for
frequency.

**Retiming:** move registers across logic to balance pipeline stages.

**Floorplanning:** constrain placement for critical paths — keep
critical logic close together.

**Replication:** duplicate logic to reduce fanout — more area but
faster.

**Physical optimization:** post-route optimization — buffer insertion,
gate resizing, routing optimization.

## 32. FPGA vs. GPU for Acceleration

| Aspect | FPGA | GPU |
|---|---|---|
| Latency | ~µs (reconfigurable) | ~5-10µs (launch) |
| Throughput | Medium (100s GFLOP/s) | High (10s TFLOP/s) |
| Power | Low-medium (10-100W) | High (300-1000W) |
| Flexibility | Reprogrammable | Fixed ISA (CUDA) |
| Development | HDL (hard) | CUDA (easier) |

**When FPGA wins:**
- Deterministic latency (real-time control).
- Custom protocols (proprietary interfaces).
- Power-constrained edge devices.
- Rapidly evolving standards.

**When GPU wins:**
- Massively parallel workloads (ML, graphics).
- High throughput requirements.
- Existing CUDA ecosystem.

## 33. Exercises (continued)

37. A design needs 200MHz on FPGA. Critical path is 8 LUT levels +
    10 routing hops. Estimate delay. What optimizations help?
38. Compare FPGA vs. GPU for a 100W power budget: which gives more
    throughput for a matrix multiply?
39. Partial reconfiguration: what applications benefit? What's the
    reconfiguration time?
40. Design a FIFO using FPGA block RAM vs. distributed LUT RAM —
    trade-offs?

## 7. Summary

- FPGA: reconfigurable logic, LUTs + flip-flops + interconnect.
- Architecture: CLBs, BRAM, DSP slices, I/O, configuration memory.
- Families: Xilinx/AMD, Intel/Altera, Lattice, Microchip.
- Design flow: RTL → simulation → synthesis → P&R → programming.
- FPGA vs. ASIC: flexibility vs. performance/power/cost.
- Applications: prototyping, aerospace, data centers, embedded, research.
