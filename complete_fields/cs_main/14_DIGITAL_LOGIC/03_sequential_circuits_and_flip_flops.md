---
id: "14-03"
title: "Sequential Circuits and Flip-Flops: Latches, Registers, and Counters"
domain: "Digital Logic"
subdomain: "Sequential Logic"
abstract: "A detailed treatment of sequential circuits: circuits with memory. Covers latches vs. flip-flops (SR, D, JK, T), master-slave design, edge-triggered vs. level-sensitive, setup/hold times, metastability, registers, counters, and shift registers."
keywords: ["sequential", "flip-flop", "latch", "SR", "D", "JK", "T", "edge-triggered", "setup", "hold", "metastability", "register", "counter"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.9"
sources:
  - "Mano & Kime, Logic and Computer Design Fundamentals"
  - "Katz, Contemporary Logic Design"
  - "Wakerly, Digital Design"
evidence_class: "mathematically_proven"
related: ["14-02", "14-04", "14-05"]
status: "IN PROGRESS"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/03_sequential_circuits_and_flip_flops.md
document_type: document
last_reviewed: 2026-12-01
---

# Sequential Circuits and Flip-Flops

## 1. Sequential Circuits

**Sequential circuits** have memory: outputs depend on current inputs AND
previous state. They are built from combinational logic + storage elements
(flip-flops/latches).

Sequential circuits enable:
- State machines (FSMs — see 14-04).
- Registers, counters, shift registers.
- Memory elements in processors and other systems.

## 2. Latches vs. Flip-Flops

### Latch (Level-Sensitive)

**Transparent latch**: output follows input while enable is active; holds
value when enable deasserted. Level-sensitive — dangerous for synchronous
design (can cause race conditions).

```
SR Latch: S=Set, R=Reset
Q = S when R=0
Q = 0 when S=0
Q holds when S=R=0
Q = invalid when S=R=1 (forbidden state)
```

### Flip-Flop (Edge-Triggered)

**Flip-flop**: output changes only on clock edge (rising or falling).
Samples input at clock edge, holds between edges. Essential for synchronous
design.

Master-slave design: two latches, master enabled on one phase, slave on
other. Output changes only on clock edge.

## 3. Flip-Flop Types

### SR Flip-Flop

Set-Reset: S=1 sets Q=1, R=1 resets Q=0, S=R=0 holds, S=R=1 invalid.

### D Flip-Flop (Delay)

Data flip-flop: output = input at clock edge. Simplest, most common.
Q(next) = D

### JK Flip-Flop

J and K inputs: J=1,K=0 sets; J=0,K=1 resets; J=K=0 holds; J=K=1 toggles.
No invalid state (unlike SR).

### T Flip-Flop (Toggle)

T=1 toggles, T=0 holds. Single-input version of JK (T=J=K).

## 4. Edge-Triggered vs. Level-Sensitive

- **Edge-triggered**: output changes on clock edge (rising/falling).
  Standard for synchronous design. Avoids race conditions.
- **Level-sensitive**: output follows input while enable active. Latches.
  Used in specific applications (e.g., transparent latches in some
  circuits) but problematic in synchronous systems.

## 5. Setup and Hold Times

**Setup time**: minimum time input must be stable before clock edge.
**Hold time**: minimum time input must be stable after clock edge.

Violating setup/hold → **metastability**: output settles to unpredictable
value after unbounded delay. Must be avoided in synchronous design.

## 6. Metastability

When setup/hold violated, flip-flop may enter metastable state: output
hovers between 0 and 1. Resolution time is probabilistic — may take
unbounded time to settle.

Metastability is unavoidable when crossing clock domains (asynchronous
interfaces). Mitigations:

- **Synchronizers**: two or more flip-flops in series; first may go
  metastable, subsequent stages resolve to valid 0 or 1.
- **MTBF (Mean Time Between Failures)**: probability of metastability
  causing failure decreases exponentially with synchronizer stages.
- **Avoid**: design to minimize asynchronous crossings.

## 7. Registers

**Register**: group of flip-flops storing multiple bits. Types:

- **Parallel load**: all bits load simultaneously.
- **Shift register**: bits shift left/right on clock; serial in/out.
- **Universal shift register**: can load, shift, or hold.

Registers are fundamental in processors: architectural registers, pipeline
registers, register files.

## 8. Counters

**Counter**: sequential circuit counting clock cycles or events.

- **Binary counter**: counts 0,1,2,...,2^n-1, wraps to 0.
- **BCD counter**: counts in BCD (0-9 for each digit).
- **Up/down counter**: counts up or down based on control.

Counters use T or JK flip-flops with feedback logic.

## 9. Timing Considerations

- **Clock skew**: clock arrives at different flip-flops at different times;
  must be minimized for reliable operation.
- **Clock jitter**: variation in clock period; affects timing margins.
- **Clock distribution**: clock tree buffers to deliver clock to all
  flip-flops with minimal skew.

## 11. Worked Example: D Flip-Flop Timing

A D flip-flop captures D on the clock edge:

```
        D ----> [mux] ----> [master FF] --+--> Q
                 ^                          |
        clk ---+---------------------------+
                 |                           |
        Q' ----+----> [slave FF] ----------+
```

**Timing parameters:**
- **t_clk-to-q:** time from clock edge to Q valid ≈ 30–80 ps.
- **t_setup:** D must be stable t_setup before clock edge ≈ 20–50 ps.
- **t_hold:** D must remain stable t_hold after clock edge ≈ 10–30 ps.
- **t_pd (clk-to-Q):** for clock-to-Q paths.

**Clock period constraint:**

```
T_clk ≥ t_clk-to-q + t_comb + t_setup
     = 50ps + t_comb + 30ps
```

If combinational logic between FFs has t_comb = 200 ps → T_clk ≥ 280 ps
→ max frequency ≈ 3.5 GHz.

## 12. Setup and Hold Violations

- **Setup violation:** D changes too close to clock edge → FF captures
  metastable (neither 0 nor 1) or wrong value. Fix: shorten logic path,
  increase clock period, or use faster FF.
- **Hold violation:** D changes too soon after clock edge → FF captures
  the *new* D instead of the intended old value. Fix: add delay buffers
  (hold-time fix), since increasing clock period doesn't help.

**Metastability:** when setup/hold is violated, the FF output may take
unpredictable time to resolve (exponential distribution, mean ~t_pd).
For a synchronizer (2-FF chain), metastability probability drops
exponentially with each stage — 2 stages reduce failure rate to ~10^-9,
3 stages to ~10^-15.

## 13. Flip-Flop Variants

| Type | Edge | Description | Use case |
|---|---|---|---|
| SR latch | level | Set/Reset, forbidden S=R=1 | basic storage |
| D latch | level | transparent when clk=1 | gated clocks (rare) |
| D FF | edge | captures on rising/falling edge | standard storage |
| JK FF | edge | toggles when J=K=1 | counters, dividers |
| T FF | edge | toggles when T=1 | frequency dividers |

Modern designs use **edge-triggered D FFs** exclusively — level-sensitive
latches require careful clock-phase management and are error-prone.

## 14. Clock Distribution: The Hidden Challenge

Clock signals must reach millions of FFs with minimal skew:

- **Clock tree:** hierarchical buffering — root buffer → regional →
  local buffers → FF clock pins. Balanced to minimize skew.
- **Clock skew:** difference in arrival time at different FFs. Too much
  skew eats into setup/hold margins.
- **Clock gating:** disable clock to idle FFs to save power — but adds
  skew and requires careful enable logic.

A modern CPU has ~1 billion FFs, all clocked at 3+ GHz. The clock
distribution network consumes ~30–40% of total power — a major design
constraint.

## 15. Exercises

1. A path has t_clk-to-q=50ps, t_comb=180ps, t_setup=25ps. What's the
   max clock frequency? If you add a pipeline stage splitting t_comb
   into 90ps+90ps, what's the new frequency?
2. Design a 2-FF synchronizer for a 100 MHz async signal to a 1 GHz
   clock domain. What's the metastability failure rate? Add a 3rd FF —
   how much better?
3. A counter uses T flip-flops chained: Q0 toggles every clock, Q1
   toggles when Q0=1, etc. Draw the circuit for a 4-bit counter. What's
   the max frequency (considering carry propagation)?
4. Clock skew of 50 ps exists between two FFs. If setup time is 30 ps,
   how much margin remains? What happens if skew increases to 80 ps?

## 15. Shift Registers and Counters

**Shift register:** chain of FFs, data shifts on each clock.

```
Parallel-in/serial-out: load n bits, shift out one per clock
Serial-in/parallel-out: shift in one bit, read all n bits
Bidirectional: shift left or right based on control
Circular: output feeds back to input — ring counter
```

**Use cases:**
- Serial communication (UART, SPI).
- Delay lines (FIFO, pipeline).
- Pattern generation (LFSR for testing).

**Linear Feedback Shift Register (LFSR):**

```
next_state = f(current_state) via XOR of tapped bits
Maximal-length LFSR: cycles through all 2^n - 1 non-zero states
Used for: pseudo-random pattern generation, built-in self-test (BIST)
```

## 16. Clock Domain Crossing (CDC)

When signals cross clock domains (e.g., 100MHz → 200MHz):

- **Synchronous:** same clock, different phases — safe.
- **Asynchronous:** different clocks — needs synchronization.

**Synchronizer:** 2-FF chain to reduce metastability:

```
async signal → FF1 → FF2 → sync signal
```

FF1 may go metastable, but by the time signal reaches FF2, it has
resolved (with high probability). Failure rate ~10^-9 per transition.

**FIFO for data:** when multiple bits cross domains, use async FIFO
with Gray-code pointers — pointer synchronization, data stays in FIFO.

## 17. Power-On Reset and Initialization

Sequential circuits need defined initial state:

- **Power-on reset (POR):** asserts reset until supply stable.
- **Synchronous reset:** reset sampled on clock edge — cleaner timing.
- **Asynchronous reset:** immediate reset — faster but can cause
  metastability if deasserted near clock edge.

**Best practice:** asynchronous assert, synchronous deassert —
avoids metastability on reset release.

## 18. Exercises (continued)

5. Design a 4-bit bidirectional shift register with parallel load.
   Write the Verilog.
6. An LFSR with taps at bits 3 and 4 (x^4 + x^3 + 1) — what's the
   maximal length? Verify it cycles through all 15 non-zero states.
7. A signal crosses from 100MHz to 250MHz domain. Design a 2-FF
   synchronizer. What's the metastability failure rate?
8. Synchronous vs. asynchronous reset: which is better for a high-
   speed design? Why?

## 19. Latches vs. Flip-Flops: When to Use Each

**Latch:** level-sensitive — transparent when clock is high (or low).
Output follows input while enabled, holds when disabled.

- **Pros:** smaller, faster, less power.
- **Cons:** timing hazards (glitches during transparency), harder to
  use in synchronous design.

**Flip-flop:** edge-triggered — captures input on clock edge, holds
otherwise.

- **Pros:** predictable timing, no transparency hazards, standard for
  synchronous design.
- **Cons:** larger, slower, more power.

**When latches are used:**
- I/O pads (input/output buffering).
- Clock gating (latch-based enable).
- Some FPGA architectures (LUT + latch vs. LUT + FF).
- Master-slave FFs internally use latches.

**Modern practice:** edge-triggered FFs dominate synchronous design —
latches are reserved for specific applications.

## 20. Clock Gating and Power Management

**Clock gating:** disable clock to idle FFs — saves dynamic power
(clock toggling is ~30% of total power).

```verilog
// Clock gate: output clock only when enable is high
assign clk_gated = clk & enable;
```

**Issues:**
- Adds skew (gated clock arrives later than ungated).
- Requires careful enable synchronization.
- Glitch on enable transition can create extra clock edges.

**Integrated clock gate (ICG):** dedicated cell with built-in glitch
suppression — used in ASIC standard cells.

## 21. Exercises (continued)

17. Compare latch vs. FF for a 1KB register file: which is smaller?
    Which is faster? Which is more power-efficient?
18. Clock gating: a block is idle 80% of the time. If clock power is
    30% of total, what's the power savings?
19. Design a clock gate with glitch suppression: how does it work?
20. When would you use a latch instead of a FF? Give 3 examples.

## 22. Sequential Circuit Timing: Setup and Hold

**Setup time (t_setup):** data must be stable t_setup before clock edge.
**Hold time (t_hold):** data must remain stable t_hold after clock edge.

**Clock period constraint:**

```
T_clk ≥ t_clk-to-q + t_comb + t_setup + t_skew + t_uncertainty
```

**Example:** t_clk-to-q=50ps, t_comb=180ps, t_setup=25ps, t_skew=15ps,
uncertainty=20ps → T_clk ≥ 290ps → max ~3.4 GHz.

**Violations:**
- **Setup violation:** data changes too close to clock edge → metastable.
- **Hold violation:** data changes too soon after clock edge → wrong
  value captured. Fix: add delay buffers (hold-time fix).

**Metastability:** when setup/hold violated, FF output may take
unpredictable time to resolve — synchronizer chains reduce failure
rate exponentially.

## 23. Clock Distribution: The Hidden Challenge

Clock signals must reach millions of FFs with minimal skew:

- **Clock tree:** hierarchical buffering — root buffer → regional →
  local buffers → FF clock pins. Balanced to minimize skew.
- **Clock skew:** difference in arrival time at different FFs. Too much
  skew eats into setup/hold margins.
- **Clock gating:** disable clock to idle FFs to save power — but adds
  skew and requires careful enable logic.

A modern CPU has ~1 billion FFs, all clocked at 3+ GHz. The clock
distribution network consumes ~30–40% of total power — a major design
constraint.

## 24. Exercises (continued)

21. A path has t_clk-to-q=50ps, t_comb=180ps, t_setup=25ps, t_skew=15ps,
    uncertainty=20ps. Max frequency? If you pipeline to t_comb=90ps+90ps,
    what's the new frequency?
22. An LFSR with taps at bits 3 and 4 (x^4 + x^3 + 1) — what's the
    maximal length? Verify it cycles through all 15 non-zero states.
23. A signal crosses from 100MHz to 250MHz domain. Design a 2-FF
    synchronizer. What's the metastability failure rate?
24. Synchronous vs. asynchronous reset: which is better for a high-
    speed design? Why?

## 25. Metastability in Detail

When a FF's setup/hold time is violated, the output may go
metastable — neither 0 nor 1 — for an unpredictable time:

```
Normal:   D ──setup──> ┌───┐    Q
         ────────────> │ FF ├───>
         ──hold────>   └───┘

Metastable: D changes during setup/hold window → Q oscillates or
settles late → unpredictable value for ~t_pd to ~ns
```

**Metastability resolution time:** exponentially distributed — mean
~t_pd, but tail can be microseconds. For a synchronizer (2-FF chain),
the second FF samples the (hopefully resolved) first FF output —
failure rate drops exponentially with each stage.

**2-FF synchronizer:** failure rate ~10^-9 per transition; 3-FF ~10^-15.
For most applications, 2 FFs suffice; safety-critical systems use 3+.

## 26. Clock Domain Crossing (CDC) Design

When signals cross clock domains:

- **Synchronous:** same clock, different phases — safe.
- **Asynchronous:** different clocks — needs synchronization.

**Techniques:**
- **2-FF synchronizer:** for single-bit signals.
- **Async FIFO:** for multi-bit data — Gray-code pointers, dual-port
  RAM.
- **Handshake protocol:** req/ack for reliable transfer.

**CDC bugs:** most common hardware bug — signals sampled at wrong time,
metastability propagation, data corruption. CDC verification tools
(SpyGlass, VC CDC) check for proper synchronization.

## 27. Exercises (continued)

25. A signal crosses from 100MHz to 250MHz domain. Design a 2-FF
    synchronizer. What's the metastability failure rate?
26. Async FIFO: 16-bit data, 100MHz→200MHz. How many FFs for pointer
    synchronization? What's the throughput?
27. Clock gating: a block is idle 80% of the time. If clock power is
    30% of total, what's the power savings?
28. LFSR with taps at bits 3 and 4 (x^4+x^3+1) — maximal length?
    Verify it cycles through all 15 non-zero states.

## 28. Shift Register Variants

**Parallel-in/serial-out (PISO):** load n bits, shift out one per clock.

**Serial-in/parallel-out (SIPO):** shift in one bit, read all n bits.

**Bidirectional:** shift left or right based on control — used in
barrel shifters, FIFOs.

**Circular:** output feeds back to input — ring counter, pattern
generator.

**LFSR (Linear Feedback Shift Register):**

```
next_state = f(current_state) via XOR of tapped bits
Maximal-length LFSR: cycles through all 2^n - 1 non-zero states
Used for: pseudo-random pattern generation, BIST, scrambling
```

## 29. Clock Domain Crossing (CDC) Design

When signals cross clock domains:

- **Synchronous:** same clock, different phases — safe.
- **Asynchronous:** different clocks — needs synchronization.

**Techniques:**
- **2-FF synchronizer:** for single-bit signals.
- **Async FIFO:** for multi-bit data — Gray-code pointers, dual-port
  RAM.
- **Handshake protocol:** req/ack for reliable transfer.

**CDC bugs:** most common hardware bug — signals sampled at wrong time,
metastability propagation, data corruption. CDC verification tools
(SpyGlass, VC CDC) check for proper synchronization.

## 30. Exercises (continued)

29. Design a 4-bit bidirectional shift register with parallel load.
    Write the Verilog.
30. An LFSR with taps at bits 3 and 4 (x^4 + x^3 + 1) — what's the
    maximal length? Verify it cycles through all 15 non-zero states.
31. A signal crosses from 100MHz to 250MHz domain. Design a 2-FF
    synchronizer. What's the metastability failure rate?
32. Synchronous vs. asynchronous reset: which is better for a high-
    speed design? Why?

## 34. Shift Register Variants

**Parallel-in/serial-out (PISO):** load n bits, shift out one per clock.

**Serial-in/parallel-out (SIPO):** shift in one bit, read all n bits.

**Bidirectional:** shift left or right based on control — used in
barrel shifters, FIFOs.

**Circular:** output feeds back to input — ring counter, pattern
generator.

**LFSR (Linear Feedback Shift Register):**

```
next_state = f(current_state) via XOR of tapped bits
Maximal-length LFSR: cycles through all 2^n - 1 non-zero states
Used for: pseudo-random pattern generation, BIST, scrambling
```

## 35. Clock Domain Crossing (CDC) Design

When signals cross clock domains:

- **Synchronous:** same clock, different phases — safe.
- **Asynchronous:** different clocks — needs synchronization.

**Techniques:**
- **2-FF synchronizer:** for single-bit signals.
- **Async FIFO:** for multi-bit data — Gray-code pointers, dual-port
  RAM.
- **Handshake protocol:** req/ack for reliable transfer.

**CDC bugs:** most common hardware bug — signals sampled at wrong time,
metastability propagation, data corruption. CDC verification tools
(SpyGlass, VC CDC) check for proper synchronization.

## 36. Exercises (continued)

37. Design a 4-bit bidirectional shift register with parallel load.
    Write the Verilog.
38. An LFSR with taps at bits 3 and 4 (x^4 + x^3 + 1) — what's the
    maximal length? Verify it cycles through all 15 non-zero states.
39. A signal crosses from 100MHz to 250MHz domain. Design a 2-FF
    synchronizer. What's the metastability failure rate?
40. Synchronous vs. asynchronous reset: which is better for a high-
    speed design? Why?

## 10. Summary

- Sequential circuits have memory; built from combinational logic +
  flip-flops.
- Latches: level-sensitive, transparent when enabled.
- Flip-flops: edge-triggered, sample input on clock edge.
- Types: SR, D, JK, T.
- Setup/hold times: input stability requirements; violation → metastability.
- Metastability: resolved by synchronizers (multiple FFs in series).
- Registers: multi-bit storage; shift registers for serial data.
- Counters: count events; binary, BCD, up/down.
- Timing: clock skew, jitter, distribution.
