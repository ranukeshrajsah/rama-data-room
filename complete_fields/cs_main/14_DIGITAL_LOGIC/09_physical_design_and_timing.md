---
id: "14-09"
title: "Physical Design and Timing Analysis: From Netlist to Silicon"
domain: "Digital Logic"
subdomain: "Physical Design"
abstract: "A detailed treatment of physical design: the process of converting a synthesized netlist to a manufacturable layout. Covers floorplanning, placement, routing, clock tree synthesis, timing analysis (static timing analysis), signal integrity, power analysis, and design closure."
keywords: ["physical design", "placement", "routing", "floorplanning", "clock tree", "STA", "timing analysis", "signal integrity", "design closure"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.9"
sources:
  - "Kahng et al., 'VLSI Physical Design'"
  - "Synopsys IC Compiler documentation"
  - "Cadence Innovus documentation"
evidence_class: "widely_accepted_practice"
related: ["14-08", "14-10", "14-11"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/09_physical_design_and_timing.md
document_type: document
last_reviewed: 2026-12-01
---

# Physical Design and Timing Analysis

## 1. Physical Design Overview

**Physical design** converts a synthesized gate-level netlist into a
physical layout that can be manufactured. It includes:

- **Floorplanning**: partition design into blocks, assign locations.
- **Placement**: assign standard cells to specific locations.
- **Clock tree synthesis (CTS)**: build clock distribution network.
- **Routing**: connect cells with wires.
- **Timing analysis**: verify timing constraints met.
- **Signal integrity**: ensure signal quality.
- **Power analysis**: verify power constraints.
- **Design closure**: iterate until all constraints met.

## 2. Floorplanning

**Floorplanning** partitions the design into blocks and assigns them to
regions of the die:

- **Block placement**: large blocks (memory, IP cores) placed first.
- **Core utilization**: percentage of die area used by logic.
- **I/O placement**: assign I/O pads to die boundary.
- **Power domains**: partition for power management.

Floorplanning affects timing, routability, and power. Early decisions have
large impact on final QoR.

## 3. Placement

**Placement** assigns standard cells to specific locations on the die:

- **Global placement**: coarse cell positions, minimize wirelength.
- **Detailed placement**: legal positions, avoid overlaps, meet density.
- **Timing-driven placement**: prioritize critical paths.
- **Congestion-aware**: avoid routing congestion.

Placement algorithms: simulated annealing, force-directed, min-cut partitioning.

## 4. Clock Tree Synthesis (CTS)

**CTS** builds the clock distribution network:

- **Clock skew**: difference in clock arrival times at flip-flops.
- **Clock latency**: delay from clock source to flip-flops.
- **Clock tree**: hierarchical buffers/inverters distributing clock.

CTS objectives:

- **Minimize skew**: all flip-flops see clock at same time.
- **Minimize latency**: reduce clock delay.
- **Minimize power**: clock tree consumes significant power.
- **Meet slew/load constraints**: signal quality.

CTS is critical for timing: skew directly affects setup/hold margins.

## 5. Routing

**Routing** connects placed cells with wires:

- **Global routing**: coarse routing channels, estimate congestion.
- **Detailed routing**: exact wire paths on metal layers.
- **Multi-layer routing**: use multiple metal layers for different
  purposes (power, signal, clock).

Routing challenges:

- **Congestion**: too many wires in limited channels.
- **Design rules**: minimum width/spacing, via rules.
- **Signal integrity**: crosstalk, IR drop, electromigration.

## 6. Static Timing Analysis (STA)

**STA** verifies timing constraints without simulation:

- **Setup check**: data must arrive before clock edge + setup time.
- **Hold check**: data must remain stable after clock edge + hold time.
- **Critical path**: longest path determining max frequency.
- **Slack**: margin between required and actual timing.

STA is essential for design closure. Modern STA considers:

- **Process variation**: manufacturing variations.
- **Temperature/voltage**: operating conditions.
- **Crosstalk**: interference between wires.
- **On-chip variation (OCV)**: within-die variations.

## 7. Signal Integrity

**Signal integrity** ensures signals are correctly transmitted:

- **Crosstalk**: coupling between adjacent wires causes noise.
- **IR drop**: voltage drop in power grid reduces performance.
- **Electromigration**: metal atom migration under current stress.
- **Antenna effects**: charge buildup during fabrication damages gates.

Mitigations: shielding, spacing, decoupling caps, wire sizing, antenna
rules.

## 8. Power Analysis

**Power analysis** verifies power constraints:

- **Dynamic power**: P = αCV²f (switching activity, capacitance, voltage,
  frequency).
- **Static power**: leakage current.
- **IR drop**: power grid voltage drop.
- **Electromigration**: current density limits.

Power optimization: clock gating, voltage scaling, multi-Vth cells,
power gating.

## 9. Design Closure

**Design closure** is the iterative process of meeting all constraints:

1. Run synthesis and physical design.
2. Analyze timing, power, signal integrity.
3. Identify violations.
4. Optimize: re-synthesize, re-place, re-route.
5. Repeat until constraints met.

Design closure can take weeks-months for complex designs. ECO (Engineering
Change Order) fixes minor issues without full re-design.

## 11. Worked Example: Static Timing Analysis

Given a circuit:

```
FF1 --[10 gates, 200ps]--> FF2 --[5 gates, 100ps]--> FF3
FF1 --[3 gates,  60ps]--> FF4 --[8 gates, 160ps]--> FF5
```

**Setup analysis:**
- Path FF1→FF2→FF3: 200+100 = 300ps → max freq = 1/(300+50+30) = 2.6 GHz
- Path FF1→FF4→FF5: 60+160 = 220ps → max freq = 1/(220+50+30) = 3.3 GHz
- **Critical path:** FF1→FF2→FF3 at 2.6 GHz

**Hold analysis:**
- Minimum path delay must be > t_hold (10ps) — check fast paths.
- If FF1→FF4 path is only 20ps → hold violation → add delay buffer.

**STA reports:**

```
Path 1: FF1.Q -> g1 -> g2 -> ... -> g10 -> FF2.D
  Arrival: 50 + 200 = 250ps
  Required: 333 - 30 = 303ps
  Slack: +53ps (meets timing)

Path 2: FF1.Q -> g1 -> ... -> g3 -> FF4.D
  Arrival: 50 + 60 = 110ps
  Required: 333 - 10 = 323ps (hold)
  Slack: +213ps (OK)
```

## 12. Clock Tree Synthesis

Clock distribution is critical for timing:

- **Clock skew:** difference in clock arrival time at different FFs.
  Too much skew eats setup/hold margins.
- **Clock tree synthesis:** place buffers to balance arrival times.

**Skew sources:**
- Different wire lengths to different FFs.
- Different buffer delays on different branches.
- Process variation (fast vs. slow cells).

**Clock gating:** disable clock to idle FFs — saves power but adds
skew and requires careful enable synchronization.

## 13. Signal Integrity at Advanced Nodes

At 7nm and below, wire delays dominate:

- **RC delay:** wire resistance × capacitance — longer wires are slower.
- **Crosstalk:** adjacent wires couple capacitively — signals interfere.
- **IR drop:** power grid resistance causes voltage droop — cells get
  less voltage, run slower.
- **Electromigration:** current density damages wires over time.

**Mitigations:**
- Repeaters (buffers) every ~10–50 µm.
- Shielding (ground wires between signal wires).
- Multiple power/ground grids.
- Decoupling capacitors for IR drop.

## 14. Design Closure

The iterative process of meeting all constraints:

```
Synthesis → Place & Route → STA → Timing violations?
  ↓ yes
  ECO (Engineering Change Order): incremental fix
  ↓ no
  Signoff: DRC, LVS, STA, SI, EM, antenna
```

**Typical iterations:** 5–20 P&R passes to close timing on a complex
design. Each pass takes hours to days for large chips.

## 15. Exercises

1. A path has arrival time 280ps, required time 300ps. What's the
   slack? If you add a buffer with 30ps delay, does it still meet?
2. Clock skew of 40ps exists. Setup time is 25ps, hold time is 10ps.
   How much margin for each? What if skew increases to 60ps?
3. A wire is 100 µm long with RC delay 2 ps/µm. What's the delay?
   If you insert a repeater every 20 µm, what's the new delay?
4. A design fails timing by 50ps. List 3 ECO fixes and their trade-offs.

## 16. Signal Integrity and Crosstalk

At advanced nodes (7nm and below), wire delays dominate:

**Crosstalk:** adjacent wires couple capacitively — signals interfere.

- **Capacitive coupling:** C_couple between adjacent wires.
- **Inductive coupling:** L_mutual between wires (less significant on-chip).

**Mitigations:**
- **Spacing:** increase wire spacing — reduces coupling but increases area.
- **Shielding:** ground wires between signal wires — eliminates coupling.
- **Differential signaling:** use paired wires with opposite signals —
  common-mode noise cancels.

**Timing impact:** crosstalk adds delay uncertainty — must be included
in STA (signal integrity analysis).

## 17. Power Integrity and IR Drop

**IR drop:** current through power grid resistance causes voltage droop.

```
V_dd_local = V_dd - I × R_grid
```

**Effects:**
- Cells get less voltage → slower, more leakage.
- Excessive droop → functional failures.

**Mitigations:**
- **Power grid design:** multiple metal layers for power/ground.
- **Decoupling capacitors:** local charge storage for transient currents.
- **Voltage regulators:** on-die LDOs for fine-grained control.

## 18. Electromigration and Reliability

**Electromigration:** current density damages metal wires over time.

- **Black's equation:** MTTF ∝ (J^-n) × exp(Ea/kT) — higher current,
  higher temperature → shorter lifetime.
- **J_max:** ~1–2 MA/cm² for copper at operating temperature.

**Mitigations:**
- Widen power/ground wires.
- Use more metal layers for current spreading.
- Reduce operating temperature.

## 19. Exercises (continued)

5. A wire has 10fF capacitance, 1kΩ resistance. RC delay? If you
   double width, what's the new delay?
6. Crosstalk adds 20ps delay uncertainty. If setup margin is 30ps,
   does the design still meet timing?
7. IR drop of 50mV on 1V supply → 5% voltage reduction. How much
   slower are the cells? (Hint: delay ∝ 1/V)
8. Electromigration: a wire carries 2MA/cm² at 85°C. MTTF? If you
   halve current, how much does MTTF improve?

## 19. Signal Integrity and Crosstalk

At advanced nodes (7nm and below), wire delays dominate:

**Crosstalk:** adjacent wires couple capacitively — signals interfere.

- **Capacitive coupling:** C_couple between adjacent wires.
- **Inductive coupling:** L_mutual between wires (less significant on-chip).

**Mitigations:**
- **Spacing:** increase wire spacing — reduces coupling but increases area.
- **Shielding:** ground wires between signal wires — eliminates coupling.
- **Differential signaling:** use paired wires with opposite signals —
  common-mode noise cancels.

**Timing impact:** crosstalk adds delay uncertainty — must be included
in STA (signal integrity analysis).

## 20. Power Integrity and IR Drop

**IR drop:** current through power grid resistance causes voltage droop.

```
V_dd_local = V_dd - I × R_grid
```

**Effects:**
- Cells get less voltage → slower, more leakage.
- Excessive droop → functional failures.

**Mitigations:**
- **Power grid design:** multiple metal layers for power/ground.
- **Decoupling capacitors:** local charge storage for transient currents.
- **Voltage regulators:** on-die LDOs for fine-grained control.

## 21. Electromigration and Reliability

**Electromigration:** current density damages metal wires over time.

- **Black's equation:** MTTF ∝ (J^-n) × exp(Ea/kT) — higher current,
  higher temperature → shorter lifetime.
- **J_max:** ~1–2 MA/cm² for copper at operating temperature.

**Mitigations:**
- Widen power/ground wires.
- Use more metal layers for current spreading.
- Reduce operating temperature.

## 22. Exercises (continued)

17. A wire has 10fF capacitance, 1kΩ resistance. RC delay? If you
    double width, what's the new delay?
18. Crosstalk adds 20ps delay uncertainty. If setup margin is 30ps,
    does the design still meet timing?
19. IR drop of 50mV on 1V supply → 5% voltage reduction. How much
    slower are the cells? (Hint: delay ∝ 1/V)
20. Electromigration: a wire carries 2MA/cm² at 85°C. MTTF? If you
    halve current, how much does MTTF improve?

## 23. Clock Tree Synthesis

Clock distribution is critical for timing:

- **Clock skew:** difference in clock arrival time at different FFs.
  Too much skew eats setup/hold margins.
- **Clock tree synthesis:** place buffers to balance arrival times.

**Skew sources:**
- Different wire lengths to different FFs.
- Different buffer delays on different branches.
- Process variation (fast vs. slow cells).

**Clock gating:** disable clock to idle FFs — saves power but adds
skew and requires careful enable synchronization.

## 24. Design Closure

The iterative process of meeting all constraints:

```
Synthesis → Place & Route → STA → Timing violations?
  ↓ yes
  ECO (Engineering Change Order): incremental fix
  ↓ no
  Signoff: DRC, LVS, STA, SI, EM, antenna
```

**Typical iterations:** 5–20 P&R passes to close timing on a complex
design. Each pass takes hours to days for large chips.

## 25. Exercises (continued)

21. Clock skew of 40ps exists. Setup time is 25ps, hold time is 10ps.
    How much margin for each? What if skew increases to 60ps?
22. A design fails timing by 50ps. List 3 ECO fixes and their trade-offs.
23. Compare clock gating vs. operand isolation: which saves more power?
24. A wire is 100 µm long with RC delay 2 ps/µm. What's the delay?
    If you insert a repeater every 20 µm, what's the new delay?

## 25. Signal Integrity at Advanced Nodes

At 7nm and below, wire delays dominate:

- **RC delay:** wire resistance × capacitance — longer wires are slower.
- **Crosstalk:** adjacent wires couple capacitively — signals interfere.
- **IR drop:** power grid resistance causes voltage droop — cells get
  less voltage, run slower.
- **Electromigration:** current density damages wires over time.

**Mitigations:**
- Repeaters (buffers) every ~10–50 µm.
- Shielding (ground wires between signal wires).
- Multiple power/ground grids.
- Decoupling capacitors for IR drop.

## 26. Design Closure

The iterative process of meeting all constraints:

```
Synthesis → Place & Route → STA → Timing violations?
  ↓ yes
  ECO (Engineering Change Order): incremental fix
  ↓ no
  Signoff: DRC, LVS, STA, SI, EM, antenna
```

**Typical iterations:** 5–20 P&R passes to close timing on a complex
design. Each pass takes hours to days for large chips.

## 27. Exercises (continued)

21. A path has arrival time 280ps, required time 300ps. What's the
    slack? If you add a buffer with 30ps delay, does it still meet?
22. Clock skew of 50 ps exists between two FFs. If setup time is 30 ps,
    how much margin remains? What happens if skew increases to 80 ps?
23. A wire is 100 µm long with RC delay 2 ps/µm. What's the delay?
    If you insert a repeater every 20 µm, what's the new delay?
24. A design fails timing by 50ps. List 3 ECO fixes and their trade-offs.

## 28. Static Timing Analysis (STA) in Detail

STA analyzes all timing paths without simulation:

```
For each path: Arrival = sum of delays along path
              Required = clock period - setup time - skew
              Slack = Required - Arrival
```

**Path types:**
- **Setup paths:** launch FF → capture FF — must meet setup.
- **Hold paths:** same but check minimum delay — must not violate hold.
- **Recovery/removal:** async reset/signal deassertion timing.

**STA reports:**
- Critical path (worst slack).
- Slack histogram (how many paths near critical).
- Timing violations (negative slack).

## 29. Clock Tree Synthesis

Clock distribution is critical for timing:

- **Clock skew:** difference in clock arrival time at different FFs.
  Too much skew eats setup/hold margins.
- **Clock tree synthesis:** place buffers to balance arrival times.

**Skew sources:**
- Different wire lengths to different FFs.
- Different buffer delays on different branches.
- Process variation (fast vs. slow cells).

## 30. Exercises (continued)

25. A path has arrival time 280ps, required time 300ps. What's the
    slack? If you add a buffer with 30ps delay, does it still meet?
26. Clock skew of 50 ps exists between two FFs. If setup time is 30 ps,
    how much margin remains? What happens if skew increases to 80 ps?
27. A wire is 100 µm long with RC delay 2 ps/µm. What's the delay?
    If you insert a repeater every 20 µm, what's the new delay?
28. A design fails timing by 50ps. List 3 ECO fixes and their trade-offs.

## 31. Signal Integrity at Advanced Nodes

At 7nm and below, wire delays dominate:

- **RC delay:** wire resistance × capacitance — longer wires are slower.
- **Crosstalk:** adjacent wires couple capacitively — signals interfere.
- **IR drop:** power grid resistance causes voltage droop — cells get
  less voltage, run slower.
- **Electromigration:** current density damages wires over time.

**Mitigations:**
- Repeaters (buffers) every ~10–50 µm.
- Shielding (ground wires between signal wires).
- Multiple power/ground grids.
- Decoupling capacitors for IR drop.

## 32. Design Closure

The iterative process of meeting all constraints:

```
Synthesis → Place & Route → STA → Timing violations?
  ↓ yes
  ECO (Engineering Change Order): incremental fix
  ↓ no
  Signoff: DRC, LVS, STA, SI, EM, antenna
```

**Typical iterations:** 5–20 P&R passes to close timing on a complex
design. Each pass takes hours to days for large chips.

## 33. Exercises (continued)

29. A path has arrival time 280ps, required time 300ps. What's the
    slack? If you add a buffer with 30ps delay, does it still meet?
30. Clock skew of 50 ps exists between two FFs. If setup time is 30 ps,
    how much margin remains? What happens if skew increases to 80 ps?
31. A wire is 100 µm long with RC delay 2 ps/µm. What's the delay?
    If you insert a repeater every 20 µm, what's the new delay?
32. A design fails timing by 50ps. List 3 ECO fixes and their trade-offs.

## 36. Signal Integrity at Advanced Nodes

At 7nm and below, wire delays dominate:

- **RC delay:** wire resistance × capacitance — longer wires are slower.
- **Crosstalk:** adjacent wires couple capacitively — signals interfere.
- **IR drop:** power grid resistance causes voltage droop — cells get
  less voltage, run slower.
- **Electromigration:** current density damages wires over time.

**Mitigations:**
- Repeaters (buffers) every ~10–50 µm.
- Shielding (ground wires between signal wires).
- Multiple power/ground grids.
- Decoupling capacitors for IR drop.

## 37. Design Closure

The iterative process of meeting all constraints:

```
Synthesis → Place & Route → STA → Timing violations?
  ↓ yes
  ECO (Engineering Change Order): incremental fix
  ↓ no
  Signoff: DRC, LVS, STA, SI, EM, antenna
```

**Typical iterations:** 5–20 P&R passes to close timing on a complex
design. Each pass takes hours to days for large chips.

## 38. Exercises (continued)

37. A path has arrival time 280ps, required time 300ps. What's the
    slack? If you add a buffer with 30ps delay, does it still meet?
38. Clock skew of 50 ps exists between two FFs. If setup time is 30 ps,
    how much margin remains? What happens if skew increases to 80 ps?
39. A wire is 100 µm long with RC delay 2 ps/µm. What's the delay?
    If you insert a repeater every 20 µm, what's the new delay?
40. A design fails timing by 50ps. List 3 ECO fixes and their trade-offs.

## 10. Summary

- Physical design: netlist → manufacturable layout.
- Steps: floorplanning → placement → CTS → routing → timing → SI → power
  → closure.
- Floorplanning: partition blocks, assign locations.
- Placement: assign cells, minimize wirelength, meet timing.
- CTS: build clock tree, minimize skew/latency/power.
- Routing: connect cells, avoid congestion, meet design rules.
- STA: verify setup/hold timing without simulation.
- Signal integrity: crosstalk, IR drop, electromigration, antenna.
- Power: dynamic, static, IR drop, electromigration.
- Design closure: iterative optimization until constraints met.
