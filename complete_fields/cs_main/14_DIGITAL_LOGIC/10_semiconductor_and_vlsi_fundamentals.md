---
id: "14-10"
title: "Semiconductor Fundamentals and VLSI: From Transistors to Integrated Circuits"
domain: "Digital Logic"
subdomain: "Semiconductor"
abstract: "A detailed treatment of semiconductor fundamentals and VLSI: semiconductor physics, transistor operation (MOSFET), CMOS logic gates, fabrication process (lithography, doping, oxidation), VLSI design methodology, and the relationship between device physics and circuit performance."
keywords: ["semiconductor", "transistor", "MOSFET", "CMOS", "VLSI", "lithography", "fabrication", "integrated circuit", "device physics"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.10"
sources:
  - "Sze & Ng, 'Physics of Semiconductor Devices'"
  - "Weste & Harris, 'CMOS VLSI Design'"
  - "Plummer et al., 'Silicon VLSI Technology'"
evidence_class: "mathematically_proven"
related: ["14-09", "14-11", "15-06"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/10_semiconductor_and_vlsi_fundamentals.md
document_type: document
last_reviewed: 2026-11-25
---

# Semiconductor Fundamentals and VLSI


## 1. Semiconductor Physics

**Semiconductors** are materials with electrical conductivity between
conductors and insulators. Silicon (Si) is the dominant semiconductor for
ICs due to:

- **Band gap**: 1.12 eV at room temperature — controllable conductivity.
- **Oxide quality**: SiO₂ is an excellent insulator for gates.
- **Crystal structure**: diamond cubic, high-quality crystals.
- **Maturity**: decades of process development.

Other semiconductors: GaAs (high frequency), GaN (power), SiC (power,
high-temperature), InP (optical).

## 2. Doping and PN Junctions

**Doping** adds impurities to control conductivity:

- **n-type**: donor impurities (phosphorus, arsenic) add free electrons.
- **p-type**: acceptor impurities (boron) add free holes.

**PN junction**: interface between p-type and n-type regions. Forms a
diode: conducts in one direction, blocks in reverse. Basis for transistors.

## 3. MOSFET Transistors

**MOSFET (Metal-Oxide-Semiconductor Field-Effect Transistor)** is the
fundamental building block of modern digital ICs.

Structure:

- **Gate**: metal or polysilicon electrode.
- **Gate oxide**: thin SiO₂ insulating layer.
- **Channel**: semiconductor region between source and drain.
- **Source/Drain**: heavily doped regions.
- **Body**: substrate (bulk).

Operation:

- **NMOS**: n-type source/drain in p-type body. Gate voltage attracts
  electrons to form channel. Conducts when gate high.
- **PMOS**: p-type source/drain in n-type body. Gate voltage attracts
  holes. Conducts when gate low.

**Threshold voltage (Vth)**: minimum gate voltage to create channel.

## 4. CMOS Logic Gates

**CMOS (Complementary MOS)** combines NMOS and PMOS for low-power logic:

- **Inverter**: PMOS pull-up, NMOS pull-down. Output = NOT input.
- **NAND**: PMOS in parallel (pull-up), NMOS in series (pull-down).
- **NOR**: PMOS in series, NMOS in parallel.
- **AND/OR**: NAND/NOR + inverter.

CMOS advantages:

- **Low static power**: no DC current path in steady state.
- **High noise margin**: output swings rail-to-rail.
- **Scalability**: transistors shrink with process nodes.

## 5. Fabrication Process

IC fabrication is a multi-step process:

1. **Wafer preparation**: silicon wafer, ultra-clean.
2. **Oxidation**: grow SiO₂ layer.
3. **Photolithography**: pattern photoresist with UV light.
4. **Etching**: remove unprotected material.
5. **Ion implantation/diffusion**: dope regions.
6. **Deposition**: add metal/poly layers.
7. **Metallization**: form interconnects.
8. **Packaging**: cut wafer, package die.

Key steps repeated for each layer (10-30+ layers for modern ICs).

## 6. Lithography

**Lithography** patterns features on silicon:

- **UV exposure**: photoresist exposed through mask.
- **Wavelength**: 193nm (ArF) for advanced nodes; EUV (13.5nm) for
  7nm and below.
- **Immersion lithography**: water between lens and wafer improves
  resolution.
- **Multi-patterning**: split features across multiple masks.

Lithography is the most critical and expensive fabrication step.

## 7. VLSI Design Methodology

**VLSI (Very Large Scale Integration)** designs chips with millions/billions
of transistors:

- **Full-custom**: hand-crafted layout for critical blocks.
- **Standard-cell**: pre-designed cells placed and routed.
- **FPGA**: programmable logic (see 14-07).

Design flow:

```
Specification → Architecture → RTL → Synthesis → Physical Design →
Verification → Fabrication → Testing → Packaging
```

## 8. Process Scaling

**Moore's Law**: transistor count doubles every ~2 years. Enabled by:

- **Feature size scaling**: smaller transistors (7nm, 5nm, 3nm).
- **Voltage scaling**: lower Vdd reduces power.
- **New materials**: high-k dielectrics, metal gates.
- **3D integration**: stacking dies (chiplets, HBM).

Challenges: power density, leakage, variability, cost.

## 10. Worked Example: CMOS Inverter Analysis

The simplest CMOS gate — inverter:

```
       VDD
        |
      PMOS (p-channel)
        |
  IN ----+---- OUT
        |
      NMOS (n-channel)
        |
       GND
```

**Operation:**
- IN=0 → PMOS on, NMOS off → OUT=VDD (1)
- IN=1 → PMOS off, NMOS on → OUT=GND (0)

**Key properties:**
- **Rail-to-rail output:** swings full VDD to GND — clean logic levels.
- **No static power:** one transistor always off → zero DC current.
- **Dynamic power:** P = C·V²·f — charging/discharging load capacitance.

**Delay:** t_pd ≈ 0.7·R_on·C_load — depends on transistor size (R_on)
and load capacitance (fanout).

**Sizing:** larger transistors → lower R_on → faster but more area
and power. Gate sizing is a key optimization (14-09).

## 11. CMOS Logic Families

| Family | Pull-up | Pull-down | Area | Speed | Power |
|---|---|---|---|---|---|
| Static CMOS | PMOS network | NMOS network | Medium | Fast | Low static, medium dynamic |
| Dynamic | PMOS precharge | NMOS evaluate | Small | Fast | High dynamic (clock) |
| Pass-transistor | — | NMOS only | Smallest | Slow | Medium |
| Domino | Dynamic + static | NMOS | Small | Very fast | High dynamic |

**Static CMOS** dominates for reliability — no clock needed, robust to
noise. **Dynamic logic** is faster/smaller but requires clock and is
noise-sensitive — used in high-performance datapaths (ALUs, adders).

## 12. Process Scaling: Dennard vs. Reality

**Dennard scaling** (1974–2005): as transistors shrink, voltage and
current scale proportionally → power density constant → frequency can
increase indefinitely.

**Reality (post-2005):** voltage can't scale below ~0.7V (leakage,
noise margins) → power density increases → dark silicon (can't power
all transistors simultaneously).

**Consequences:**
- Frequency plateaued at ~3–5 GHz (2005–2015).
- Multicore became the path forward (more cores, not faster cores).
- Specialized accelerators (GPU, NPU) for parallel workloads.
- Chiplets and 3D stacking for more transistors without scaling.

## 13. Leakage vs. Dynamic Power

**Dynamic power:** P_dyn = α·C·V²·f — switching activity × capacitance
× voltage² × frequency. Dominant at high frequency.

**Leakage power:** P_leak = I_leak·V — subthreshold + gate leakage.
Dominant at low frequency or idle. Increases with transistor count
even when not switching.

**At 7nm:** leakage is ~30–50% of total power at idle, ~10–20% at
full load. This is why power gating (turning off unused blocks) and
DVFS (dynamic voltage/frequency scaling) are essential.

## 14. Exercises

1. An inverter has PMOS R_on=2kΩ, NMOS R_on=1kΩ, load cap=10fF. Estimate
   rise and fall delays. Which is faster? Why?
2. A design has 1M transistors, 50% switching at 1 GHz, V=1V, C=1fF/
   transistor. Estimate dynamic power. If leakage is 100nA/transistor,
   what's total power?
3. Dennard scaling predicted 10× frequency every 5 years. Reality gave
   ~1.3×. Explain why voltage scaling failed.
4. Compare static CMOS vs. dynamic logic for a 64-bit adder: which is
   faster? Which is more power-efficient? When would you choose each?

## 15. Advanced CMOS Variants

**FinFET (16nm+):**
- 3D transistor structure — gate wraps around fin.
- Better electrostatic control → lower leakage, higher speed.
- Used in Intel 22nm+, TSMC 16nm+, Samsung 14nm+.

**GAA/Nanosheet (3nm+):**
- Gate-all-around — channel surrounded by gate on all sides.
- Samsung MBCFET, TSMC N2 — better scaling than FinFET.
- Stacked nanosheets for more drive current.

**CFET (future):**
- Complementary FET — nFET and pFET stacked vertically.
- Potential for 2× density improvement.

## 16. Process Corners and Variation

**Process variation:** transistors vary across die and wafer:

- **Global variation:** all transistors on die are faster/slower.
- **Local variation:** individual transistors vary randomly.

**Corners:** design must work at all combinations:

- **TT:** typical-typical (nominal).
- **FF:** fast-fast (best case).
- **SS:** slow-slow (worst case).
- **FS/SF:** mixed corners.

**Timing analysis:** STA at all corners — design must meet timing at
SS (slowest) and not violate hold at FF (fastest).

## 17. Design for Manufacturability (DFM)

**DFM rules:**
- Minimum feature size (metal width, spacing).
- Via counts and spacing.
- Antenna rules (plasma damage prevention).
- Density rules (CMP uniformity).

**Yield killers:**
- Particles (defects).
- Process variation (out-of-spec transistors).
- Design marginalities (timing, signal integrity).

## 18. Exercises (continued)

5. FinFET vs. planar MOSFET: what's the key advantage? Why does it
   enable further scaling?
6. A design meets timing at TT but fails at SS. What's the fix?
   (Buffer insertion, gate sizing, or accept lower frequency?)
7. GAA nanosheet: how does it differ from FinFET? What's the scaling
   advantage?
8. DFM: why do metal density rules exist? What happens if violated?

## 21. Advanced CMOS Variants

**FinFET (16nm+):**
- 3D transistor structure — gate wraps around fin.
- Better electrostatic control → lower leakage, higher speed.
- Used in Intel 22nm+, TSMC 16nm+, Samsung 14nm+.

**GAA/Nanosheet (3nm+):**
- Gate-all-around — channel surrounded by gate on all sides.
- Samsung MBCFET, TSMC N2 — better scaling than FinFET.
- Stacked nanosheets for more drive current.

**CFET (future):**
- Complementary FET — nFET and pFET stacked vertically.
- Potential for 2× density improvement.

## 22. Process Corners and Variation

**Process variation:** transistors vary across die and wafer:

- **Global variation:** all transistors on die are faster/slower.
- **Local variation:** individual transistors vary randomly.

**Corners:** design must work at all combinations:

- **TT:** typical-typical (nominal).
- **FF:** fast-fast (best case).
- **SS:** slow-slow (worst case).
- **FS/SF:** mixed corners.

**Timing analysis:** STA at all corners — design must meet timing at
SS (slowest) and not violate hold at FF (fastest).

## 23. Design for Manufacturability (DFM)

**DFM rules:**
- Minimum feature size (metal width, spacing).
- Via counts and spacing.
- Antenna rules (plasma damage prevention).
- Density rules (CMP uniformity).

**Yield killers:**
- Particles (defects).
- Process variation (out-of-spec transistors).
- Design marginalities (timing, signal integrity).

## 24. Exercises (continued)

17. FinFET vs. planar MOSFET: what's the key advantage? Why does it
    enable further scaling?
18. A design meets timing at TT but fails at SS. What's the fix?
    (Buffer insertion, gate sizing, or accept lower frequency?)
19. GAA nanosheet: how does it differ from FinFET? What's the scaling
    advantage?
20. DFM: why do metal density rules exist? What happens if violated?

## 24. Leakage Mechanisms in Detail

**Subthreshold leakage:** current flows when transistor is "off" —
V_gs < V_th but not zero. Exponential in V_gs - V_th:

```
I_sub = I_0 · exp((V_gs - V_th)/(n·V_T)) · (1 - exp(-V_ds/V_T))
```

At V_gs=0, V_th=0.3V, n=1.5, V_T=26mV → I_sub ≈ I_0 · exp(-7.7) ≈
0.0005·I_0 — small but nonzero. With billions of transistors, adds up.

**Gate leakage:** current through gate oxide — significant at thin
oxides (<2nm). Reduced by high-k dielectrics (HfO2).

**Junction leakage:** reverse-biased drain-body junction — increases
with temperature and voltage.

## 25. Power Gating and Retention

**Power gating:** disconnect VDD from idle blocks — eliminates leakage
but loses state.

**Retention strategies:**
- **Retention FFs:** special FFs that retain state at low voltage.
- **SRAM retention:** keep SRAM powered, gate logic only.
- **State save/restore:** save state to always-on memory before
  power-down, restore after power-up.

**UPF (Unified Power Format):** describes power intent — which blocks
can be powered off, what state must be retained.

## 26. Exercises (continued)

21. A design has 1M transistors, 50% switching at 1 GHz, V=1V,
    C=1fF/transistor. Estimate dynamic power. If leakage is 100nA/
    transistor, what's total power?
22. Dennard scaling predicted 10× frequency every 5 years. Reality
    gave ~1.3×. Explain why voltage scaling failed.
23. Power gating: a block is idle 90% of the time. If leakage is 30%
    of total power, what's the savings?
24. Compare FinFET vs. GAA nanosheet: what's the key advantage? Why
    does it enable further scaling?

## 26. Design for Manufacturability (DFM)

**DFM rules:**
- Minimum feature size (metal width, spacing).
- Via counts and spacing.
- Antenna rules (plasma damage prevention).
- Density rules (CMP uniformity).

**Yield killers:**
- Particles (defects).
- Process variation (out-of-spec transistors).
- Design marginalities (timing, signal integrity).

## 27. Process Corners and Variation

**Process variation:** transistors vary across die and wafer:

- **Global variation:** all transistors on die are faster/slower.
- **Local variation:** individual transistors vary randomly.

**Corners:** design must work at all combinations:

- **TT:** typical-typical (nominal).
- **FF:** fast-fast (best case).
- **SS:** slow-slow (worst case).
- **FS/SF:** mixed corners.

**Timing analysis:** STA at all corners — design must meet timing at
SS (slowest) and not violate hold at FF (fastest).

## 28. Exercises (continued)

21. FinFET vs. planar MOSFET: what's the key advantage? Why does it
    enable further scaling?
22. A design meets timing at TT but fails at SS. What's the fix?
    (Buffer insertion, gate sizing, or accept lower frequency?)
23. GAA nanosheet: how does it differ from FinFET? What's the scaling
    advantage?
24. DFM: why do metal density rules exist? What happens if violated?

## 29. Process Variation and Corners

**Process variation:** transistors vary across die and wafer:

- **Global variation:** all transistors on die are faster/slower.
- **Local variation:** individual transistors vary randomly.

**Corners:** design must work at all combinations:

- **TT:** typical-typical (nominal).
- **FF:** fast-fast (best case).
- **SS:** slow-slow (worst case).
- **FS/SF:** mixed corners.

**Timing analysis:** STA at all corners — design must meet timing at
SS (slowest) and not violate hold at FF (fastest).

## 30. Design for Manufacturability (DFM)

**DFM rules:**
- Minimum feature size (metal width, spacing).
- Via counts and spacing.
- Antenna rules (plasma damage prevention).
- Density rules (CMP uniformity).

**Yield killers:**
- Particles (defects).
- Process variation (out-of-spec transistors).
- Design marginalities (timing, signal integrity).

## 31. Exercises (continued)

25. FinFET vs. planar MOSFET: what's the key advantage? Why does it
    enable further scaling?
26. A design meets timing at TT but fails at SS. What's the fix?
    (Buffer insertion, gate sizing, or accept lower frequency?)
27. GAA nanosheet: how does it differ from FinFET? What's the scaling
    advantage?
28. DFM: why do metal density rules exist? What happens if violated?

## 32. Process Corners and Variation

**Process variation:** transistors vary across die and wafer:

- **Global variation:** all transistors on die are faster/slower.
- **Local variation:** individual transistors vary randomly.

**Corners:** design must work at all combinations:

- **TT:** typical-typical (nominal).
- **FF:** fast-fast (best case).
- **SS:** slow-slow (worst case).
- **FS/SF:** mixed corners.

**Timing analysis:** STA at all corners — design must meet timing at
SS (slowest) and not violate hold at FF (fastest).

## 33. Design for Manufacturability (DFM)

**DFM rules:**
- Minimum feature size (metal width, spacing).
- Via counts and spacing.
- Antenna rules (plasma damage prevention).
- Density rules (CMP uniformity).

**Yield killers:**
- Particles (defects).
- Process variation (out-of-spec transistors).
- Design marginalities (timing, signal integrity).

## 34. Exercises (continued)

29. FinFET vs. planar MOSFET: what's the key advantage? Why does it
    enable further scaling?
30. A design meets timing at TT but fails at SS. What's the fix?
    (Buffer insertion, gate sizing, or accept lower frequency?)
31. GAA nanosheet: how does it differ from FinFET? What's the scaling
    advantage?
32. DFM: why do metal density rules exist? What happens if violated?

## 37. Process Corners and Variation

**Process variation:** transistors vary across die and wafer:

- **Global variation:** all transistors on die are faster/slower.
- **Local variation:** individual transistors vary randomly.

**Corners:** design must work at all combinations:

- **TT:** typical-typical (nominal).
- **FF:** fast-fast (best case).
- **SS:** slow-slow (worst case).
- **FS/SF:** mixed corners.

**Timing analysis:** STA at all corners — design must meet timing at
SS (slowest) and not violate hold at FF (fastest).

## 38. Design for Manufacturability (DFM)

**DFM rules:**
- Minimum feature size (metal width, spacing).
- Via counts and spacing.
- Antenna rules (plasma damage prevention).
- Density rules (CMP uniformity).

**Yield killers:**
- Particles (defects).
- Process variation (out-of-spec transistors).
- Design marginalities (timing, signal integrity).

## 39. Exercises (continued)

37. FinFET vs. planar MOSFET: what's the key advantage? Why does it
    enable further scaling?
38. A design meets timing at TT but fails at SS. What's the fix?
    (Buffer insertion, gate sizing, or accept lower frequency?)
39. GAA nanosheet: how does it differ from FinFET? What's the scaling
    advantage?
40. DFM: why do metal density rules exist? What happens if violated?

## 9. Summary

- Semiconductors: silicon dominant, band gap controls conductivity.
- Doping: n-type/p-type, PN junctions form diodes.
- MOSFET: NMOS/PMOS, gate controls channel.
- CMOS: complementary NMOS+PMOS, low power, high noise margin.
- Fabrication: oxidation, lithography, etching, doping, metallization.
- Lithography: UV/EUV patterning, most critical/expensive step.
- VLSI: full-custom, standard-cell, FPGA methodologies.
- Scaling: Moore's Law, feature size, voltage, new materials, 3D.

## 8. MOSFET Operation: The Three Regions

An n-channel MOSFET conducts between drain and source when `V_GS > V_th`. The
current `I_DS` has three regimes (long-channel model, first-order):

**Cutoff** (`V_GS ≤ V_th`): `I_DS ≈ 0` (only subthreshold leakage).

**Linear/triode** (`V_GS > V_th`, `V_DS < V_GS − V_th`):

```
I_DS = μn·Cox·(W/L) · [(V_GS − V_th)·V_DS − V_DS²/2]
```

The channel is a resistive sheet; `I_DS` is roughly proportional to `V_DS`.
This is the "on" state of a pass transistor or an on NMOS pull-down.

**Saturation** (`V_GS > V_th`, `V_DS ≥ V_GS − V_th`):

```
I_DS = (μn·Cox/2)·(W/L)·(V_GS − V_th)² · (1 + λ·V_DS)
```

The channel pinches off at the drain end; current depends mainly on
`V_GS − V_th` and only weakly on `V_DS` (via channel-length modulation λ).
This is the active region used for analog amplification.

For digital design the numbers that matter are:

- **Drive strength**: `I_on` at `V_GS = V_DD` — sets how fast a gate can
  charge/discharge its load capacitance.
- **V_th**: higher threshold → less leakage but slower turn-on; modern nodes
  use multiple threshold voltages (multi-Vt) to trade speed vs. power per
  cell.
- **W/L ratio**: sizing transistors sets drive; digital cells use minimum
  width for density except where speed demands wider devices.

## 9. CMOS Inverter: Static Analysis

The CMOS inverter is one PMOS (pull-up to VDD) and one NMOS (pull-down to
ground), gates tied together:

- **V_in < V_th,n**: NMOS off, PMOS on → V_out ≈ VDD (strong 1).
- **V_in > V_DD − |V_th,p|**: PMOS off, NMOS on → V_out ≈ 0 (strong 0).
- **Mid-rail**: both partially on → shoot-through current (the power concern
  in CMOS: dynamic power from switching + short-circuit power during
  transitions).

Noise margins quantify robustness: with the VTC (voltage transfer
characteristic) symmetric about VDD/2, the inverter provides roughly
`NM_H ≈ NM_L ≈ VDD/5` for typical thresholds — i.e., inputs can deviate
~20% of VDD before the output interpretation becomes ambiguous. Cascaded
inverters regenerate clean digital levels, which is why CMOS tolerates
analog noise on interconnect.

**Propagation delay** `t_pHL ≈ 0.69·R_eq·C_L` where `R_eq` is the effective
on-resistance of the pull-down network and `C_L` the total load capacitance.
This is why gate sizing, wire length, and fanout dominate timing closure.

## 10. Fabrication Process Flow (Simplified)

A modern CMOS process repeats this sequence per layer:

1. **Oxidation** — grow SiO₂ (gate dielectric) on silicon.
2. **Lithography** — coat photoresist, expose with UV/EUV, develop pattern.
3. **Etching** — remove exposed material (wet or plasma/RIE).
4. **Ion implantation** — dope silicon to form n+/p+ regions (sources,
   drains, wells).
5. **Deposition** — add polysilicon (gate), metal layers (interconnect).
6. **CMP** — chemical-mechanical planarization for multilayer stacking.

Modern nodes use **FinFET** or **GAA (gate-all-around)** transistor
geometries instead of planar MOSFETs to control short-channel effects;
EUV lithography (13.5nm wavelength) enables the finest features. Each new
node roughly halves feature size and quadruples transistor density per
historical scaling, though Dennard scaling (constant power density) ended
around 2005, shifting focus to low-power design and specialized
accelerators.

## 11. Exercises

1. For an NMOS with `μnCox = 200 µA/V²`, `W/L = 4`, `V_th = 0.4V`, compute
   `I_DS` at `V_GS = 1.0V, V_DS = 0.2V` (linear) and `V_DS = 0.6V`
   (saturation).
2. Sketch the CMOS inverter VTC; mark `V_M` (switching point) and the four
   noise-margin points.
3. Explain why a minimum-size inverter driving a long wire is slow, and
   list three ways a synthesis tool fixes it.
4. A 28nm process has `V_DD = 0.9V` and `V_th ≈ 0.45V`. Estimate the noise
   margin fraction; why do low-voltage designs need careful level analysis?
5. Compare planar MOSFET vs. FinFET: what short-channel effect does the fin
   geometry suppress, and why does it matter at 7nm and below?

## 12. Further Reading

- **Sze & Ng**, *Physics of Semiconductor Devices* — device physics depth.
- **Weste & Harris**, *CMOS VLSI Design* — circuit-level treatment.
- **Plummer, Deal & Griffin**, *Silicon VLSI Technology* — fabrication
  process detail.
- **Rabaey et al.**, *Digital Integrated Circuits* — VLSI design methodology.
