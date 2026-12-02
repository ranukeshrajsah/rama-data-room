---
id: "14-02"
title: "Combinational Circuits: Adders, Multiplexers, and Two-Level Logic"
domain: "Digital Logic"
subdomain: "Combinational Logic"
abstract: "A detailed treatment of combinational circuits: circuits whose outputs depend only on current inputs. Covers adders (half, full, ripple-carry, carry-lookahead), multiplexers, demultiplexers, encoders/decoders, comparators, and the design of two-level and multi-level combinational logic."
keywords: ["combinational", "adder", "half adder", "full adder", "ripple carry", "carry lookahead", "multiplexer", "decoder", "comparator"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.10"
sources:
  - "Mano & Kime, Logic and Computer Design Fundamentals"
  - "Katz, Contemporary Logic Design"
  - "Wakerly, Digital Design"
evidence_class: "mathematically_proven"
related: ["14-01", "14-05", "14-06"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/02_combinational_circuits.md
document_type: document
last_reviewed: 2026-11-25
---

# Combinational Circuits





## 1. Combinational vs. Sequential

**Combinational circuits**: outputs depend only on current inputs (no
memory). Examples: adders, multiplexers, decoders, comparators.

**Sequential circuits**: outputs depend on current inputs AND previous
state (memory). Examples: flip-flops, counters, FSMs (see 14-03, 14-04).

Combinational circuits are the building blocks; sequential circuits add
memory for state.

## 2. Adders

### Half Adder

Adds two bits, produces sum and carry:

```
Sum = A ⊕ B
Carry = A · B
```

### Full Adder

Adds three bits (A, B, Cin), produces sum and carry:

```
Sum = A ⊕ B ⊕ Cin
Carry = (A · B) + (A · Cin) + (B · Cin)
     = majority(A, B, Cin)
```

### Ripple-Carry Adder

Chains full adders: carry propagates from LSB to MSB. Simple but O(n)
delay for n-bit addition.

```
Bit 0: Full Adder(A0, B0, 0) → S0, C1
Bit 1: Full Adder(A1, B1, C1) → S1, C2
...
Bit n-1: Full Adder(An-1, Bn-1, Cn-1) → Sn-1, Cn
```

### Carry-Lookahead Adder (CLA)

Computes carries in parallel using generate/propagate logic:

- **Generate (G)**: A · B (carry generated regardless of Cin).
- **Propagate (P)**: A ⊕ B (carry propagates if Cin=1).

Carry for bit i: Ci+1 = Gi + Pi·Ci

CLA uses prefix computation to calculate all carries in O(log n) delay.
Hierarchical CLA (block CLA) balances speed and area.

## 3. Multiplexers and Demultiplexers

### Multiplexer (MUX)

Selects one of N inputs based on select lines:

```
2:1 MUX: Out = S ? B : A
4:1 MUX: Out = S1S0 selects A0, A1, A2, A3
```

MUXes implement arbitrary Boolean functions: for n inputs, use n-1 MUXes
in a tree or use a single (2^n)-to-1 MUX.

### Demultiplexer (DEMUX)

Routes one input to one of N outputs based on select lines. Inverse of MUX.

## 4. Encoders and Decoders

### Decoder

Converts binary input to one-hot output: for n-bit input, 2^n outputs, one
active per input combination. Used for address decoding, control signals.

### Encoder

Converts one-hot input to binary output. Inverse of decoder.

### Priority Encoder

Encoder that handles multiple active inputs, outputs highest-priority one.
Used for interrupt controllers.

## 5. Comparators

**Equality comparator**: outputs 1 if inputs equal. Implemented as XNOR
per bit + AND reduction.

**Magnitude comparator**: outputs which input is larger. Implemented via
subtraction (check sign) or dedicated logic.

## 6. Two-Level vs. Multi-Level Logic

- **Two-level**: SOP or POS implementation. AND-OR or OR-AND. Simple but
  can be large for complex functions.
- **Multi-level**: factored logic, shared subexpressions. Smaller area,
  more stages (more delay). Modern synthesis tools optimize this.

## 7. Design Considerations

- **Fan-out**: maximum number of inputs a gate can drive.
- **Loading**: capacitive load affects delay and power.
- **Glitch**: transient output changes during input transitions due to
  different path delays. Can cause problems in sequential circuits.
- **Hazards**: static (output should be constant but glitches) and dynamic
  (output should change but doesn't, or changes multiple times).

## 9. Worked Example: A 4-bit ALU Slice

Design a 4-bit ALU that performs AND, OR, XOR, ADD, and PASS-A, selected
by a 3-bit `ALUop`:

```
         A[3:0] ----+----> [AND] ----+
                    |                 |
         B[3:0] ----+----> [OR]  ----+--> [MUX sel=ALUop] --> Y[3:0]
                    |                 |         ^
                    +----> [XOR] ----+         |
                    |                 |    ALUop[2:0]
         A[3:0] ----+----> [ADD] ----+
                    |    (ripple carry)
         B[3:0] ----+
         0 ---------> Cin
```

**Timing:** all paths go through the MUX → critical path = slowest
operation (ADD carry chain) + MUX delay ≈ 4×t_carry + t_mux.

**Optimization:** precompute ADD and logic ops in parallel, select at
the end — this is the standard "compute-all, select-later" approach
used in real ALUs (13-08).

## 10. Multiplexers and Demultiplexers

A 2^n:1 MUX selects one of 2^n inputs using n select lines:

```
2:1 MUX:  Y = S·A + S'·B        (1 gate delay after inputs)
4:1 MUX:  two-level tree of 2:1 MUXes → 2 gate delays
8:1 MUX:  three levels → 3 gate delays
```

For wide buses, MUXes are the most common combinational building
block — bus selection, register-file read port output selection, and
ALU result selection all use them.

**Transmission-gate MUX:** CMOS pass-transistor MUX uses 2–4 transistors
vs. ~12 for gate-based — faster and smaller, but has voltage-drop
issues requiring level restoration. Used in modern standard cells.

## 11. Decoders and Encoders

A decoder converts n-bit binary to 2^n one-hot outputs:

```
2:4 decoder:  A,B -> Y0,Y1,Y2,Y3
Y0 = A'B', Y1 = A'B, Y2 = AB', Y3 = AB
```

Used for: memory address decoding, register-file write-port selection,
control-signal generation. An n:2^n decoder is just n-input AND gates
with inverted inputs — cheap but exponential in outputs.

**Priority encoder:** the inverse — finds the highest-priority active
input. Used in interrupt controllers (which IRQ has highest priority?)
and in arbitration logic.

## 12. Tri-State and Bus Drivers

Multiple devices share a bus via tri-state drivers (output can be
high-Z = disconnected):

```
Device 0 --[tri-state]--+
Device 1 --[tri-state]--+--> Bus --> Device 2
Device 2 --[tri-state]--+
```

Only one device drives at a time (bus arbitration). Problems:
- Bus contention if two drive simultaneously → short circuit.
- High-Z floating → needs pull-up/down resistors.
- Slow due to bus capacitance (all devices' inputs load the bus).

Modern systems use **point-to-point links** (PCIe, DDR) instead of
shared buses — each device has dedicated wires, no tri-state needed.

## 13. Timing Analysis: Combinational Depth

The critical path through a combinational circuit determines max
clock frequency:

```
Critical path = longest gate-delay chain from input to output
Max frequency = 1 / (t_pd + t_setup + t_clk-to-q)
```

**Example:** a 32-bit comparator `A == B` has critical path =
32-input NOR tree ≈ log2(32) = 5 gate delays ≈ 150 ps → can run at
~5 GHz in isolation. But in a real CPU, the comparator feeds a branch
predictor → the path continues through predictor logic → total path
may be 10+ gate delays → ~1.5 GHz for that path alone.

## 14. Exercises

1. Design a 2-bit ALU (AND, OR, XOR, ADD) with minimal gates. Draw
   the circuit and estimate critical path delay.
2. A 8:1 MUX has 3 select lines. If each 2:1 MUX stage has 30 ps delay,
   what's the total delay? How does this compare to a 4:1 followed by
   a 2:1?
3. Build a 3:8 decoder using only 2-input NAND gates. Count gates.
   Compare to a design using AND-OR-INVERT.
4. A bus has 8 tri-state drivers, each with 10 pF load. If the bus wire
   has 50 pF capacitance, what's the RC delay? Why do point-to-point
   links scale better?

## 15. Encoders, Priority Logic, and Arbitration

**Encoder:** converts one-hot to binary — inverse of decoder.

```
8:3 encoder: Y2Y1Y0 = binary value of the active input
Priority encoder: if multiple inputs active, highest priority wins
```

**Use cases:**
- Interrupt controllers: which IRQ has highest priority?
- Bus arbitration: which master gets the bus?
- Keyboard scanners: which key is pressed?

**Priority encoder logic:**

```
Y0 = I0 + I2 + I4 + I6  (odd inputs)
Y1 = I1 + I2 + I5 + I6  (middle pairs)
Y2 = I4 + I5 + I6 + I7  (high half)
```

With priority: `Y = highest set bit` — implemented with AND-OR logic
checking inputs from MSB to LSB.

## 16. Arithmetic Circuits: Half Adder, Full Adder, Ripple Carry

**Half adder:** adds 2 bits → sum + carry.

```
Sum = A ⊕ B
Cout = A · B
```

**Full adder:** adds 3 bits (A, B, Cin) → sum + carry.

```
Sum = A ⊕ B ⊕ Cin
Cout = AB + ACin + BCin = AB + Cin(A ⊕ B)
```

**Ripple-carry adder:** chain of full adders — carry propagates
serially. Simple but slow (n × t_carry for n bits).

**Carry-lookahead:** compute all carries in parallel using
generate/propagate — O(log n) delay but O(n log n) area.

## 17. Magnitude Comparators

Compare two n-bit numbers A and B:

```
A > B:  OR of (A_i > B_i AND all higher bits equal)
A == B: AND of (A_i XNOR B_i) for all i
A < B:  same as A > B with A,B swapped
```

**Implementation:** subtract B from A, check sign bit — but subtraction
is expensive. Better: dedicated comparator logic with early termination
(compare MSB first).

**Fast comparator:**

```
GT = OR_i( (A_i & ~B_i) & AND_{j>i}(A_j XNOR B_j) )
EQ = AND_i(A_i XNOR B_i)
```

## 18. Exercises (continued)

5. Design a 4-bit priority encoder with inputs I0-I7. Which input has
   highest priority? Write the logic equations.
6. A ripple-carry adder has 30ps carry delay per bit. For 32 bits,
   what's the total delay? Compare to carry-lookahead (~5 gate levels).
7. Implement a 4-bit magnitude comparator. What's the critical path?
8. A bus arbiter uses round-robin priority. How does it differ from
   fixed priority? What's the fairness trade-off?

## 18. Decoder Variants and Applications

**Binary decoder:** n inputs → 2^n one-hot outputs.

```
2:4 decoder: A,B → Y0,Y1,Y2,Y3
Y0 = A'B', Y1 = A'B, Y2 = AB', Y3 = AB
```

**Priority decoder:** if multiple inputs active, highest priority wins
— used in interrupt controllers.

**Address decoder:** n-bit address → 2^n memory chip selects — used
in memory systems to select which chip responds.

**7-segment decoder:** 4-bit BCD → 7-segment display pattern — classic
example with don't-cares for inputs 10–15.

## 19. Arithmetic Circuits: From Half Adder to ALU

**Half adder:** adds 2 bits → sum + carry.

```
Sum = A ⊕ B
Cout = A · B
```

**Full adder:** adds 3 bits (A, B, Cin) → sum + carry.

```
Sum = A ⊕ B ⊕ Cin
Cout = AB + ACin + BCin = AB + Cin(A ⊕ B)
```

**Ripple-carry adder:** chain of full adders — carry propagates
serially. Simple but slow (n × t_carry for n bits).

**Carry-lookahead:** compute all carries in parallel using
generate/propagate — O(log n) delay but O(n log n) area.

**ALU slice:** combines adder + logic ops (AND, OR, XOR) + shifter +
comparator, selected by ALUop — the building block of CPUs.

## 20. Exercises (continued)

13. Design a 4-bit ALU slice: AND, OR, XOR, ADD, PASS-A. Draw the
    circuit and estimate critical path delay.
14. A priority encoder has inputs I0-I7. Which has highest priority?
    Write the logic equations.
15. Ripple-carry adder: 30ps carry delay per bit. For 32 bits, total
    delay? Compare to carry-lookahead (~5 gate levels).
16. Implement a 4-bit magnitude comparator. What's the critical path?

## 21. Decoder Applications Beyond Memory

**Instruction decode:** CPU decodes opcode fields using decoder logic —
one-hot control signals for each instruction type.

**Bus arbitration:** priority encoder + decoder determines which master
gets the bus — round-robin or fixed priority.

**Keyboard scanners:** matrix keyboard → row/column decoder identifies
which key is pressed.

**Display drivers:** 4-bit BCD → 7-segment decoder for LED/LCD displays.

## 22. Arithmetic Circuit Variants

**Saturation arithmetic:** clamp result to max/min instead of wrapping —
used in DSPs and graphics (e.g., `paddusb` in MMX/SSE).

**Carry-less multiply:** GF(2) polynomial multiplication — used in CRC,
cryptography (AES, GHASH). x86 `pclmulqdq`, ARM `vmull.p64`.

**Population count / leading zeros:** `popcnt`, `lzcnt`, `cnt` —
used in bit manipulation, compression, cryptography. Hardware
accelerated on modern ISAs.

**Bitfield operations:** extract/insert bit fields — used in packed
structs, flags registers. ARM `ubfx`/`bfi`, x86 `shld`/`shrd`.

## 23. Exercises (continued)

17. Compare saturation vs. wrapping arithmetic for `a + b` where
    a=250, b=10 (8-bit). Which is more useful for image processing?
18. Carry-less multiply: compute `0x57 * 0x83` in GF(2^8). What's the
    polynomial reduction?
19. Population count: how many hardware gates does a 64-bit popcnt
    need? Why is it faster than software loop?
20. Bitfield extract: `ubfx w0, w1, #8, #4` — what's the operation?
    Compare to x86 equivalent.

## 24. Combinational Logic Depth and Timing

The critical path through a combinational circuit determines max
clock frequency:

```
Critical path = longest gate-delay chain from input to output
Max frequency = 1 / (t_pd + t_setup + t_clk-to-q)
```

**Example:** a 32-bit comparator `A == B` has critical path =
32-input NOR tree ≈ log2(32) = 5 gate delays ≈ 150 ps → can run at
~5 GHz in isolation. But in a real CPU, the comparator feeds a branch
predictor → the path continues through predictor logic → total path
may be 10+ gate delays → ~1.5 GHz for that path alone.

## 25. Hazard Analysis: Static and Dynamic

**Static hazards:** output glitch when inputs change, even though final
value is correct.

- **Static-1 hazard:** output momentarily 0 when should stay 1.
  Caused by unequal path delays to an OR gate.
- **Static-0 hazard:** output momentarily 1 when should stay 0.
  Caused by unequal path delays to an AND gate.

**Dynamic hazard:** output toggles multiple times before settling.

**Example:** `F = AB + A'C` — when A changes 0→1 while B=C=1:
- Path 1: AB goes 0→1 (delay t1)
- Path 2: A'C goes 1→0 (delay t2)
- If t1 ≠ t2, F glitches 1→0→1 or 0→1→0.

**Fix:** add consensus term `F = AB + A'C + BC` — the extra term holds
F=1 during the transition.

## 26. Exercises (continued)

21. A 4-bit ALU slice has critical path = 4×t_carry + t_mux ≈ 200ps.
    If you add a 5th operation (shift), does critical path change?
22. Priority encoder: 8 inputs, I7 highest priority. Write the logic
    for Y2Y1Y0. What's the gate count?
23. Ripple-carry adder: 30ps carry delay per bit. For 32 bits, total
    delay? Compare to carry-lookahead (~5 gate levels = 150ps).
24. Magnitude comparator: `A > B` for 8-bit numbers. Critical path?
    How does it compare to subtraction-based comparison?

## 27. Real-World Combinational Circuits

**CRC generator:** Linear Feedback Shift Register (LFSR) — XOR of
shifted bits, polynomial-determined taps. Used in Ethernet, USB, storage.

```
CRC-32: polynomial x^32 + x^26 + x^23 + x^22 + x^16 + x^12 + x^11 +
        x^10 + x^8 + x^7 + x^5 + x^4 + x^2 + x + 1
```

Implemented as 32-bit LFSR with XOR taps — ~100 gates, one cycle per
bit or parallel for byte-at-a-time.

**Priority arbiter:** multiple requesters, one grant — round-robin or
fixed priority. Used in bus arbitration, interrupt controllers.

**Thermometer-to-binary encoder:** ADC output conversion — one-hot to
binary, common in flash ADCs.

## 28. Timing Optimization Techniques

**Logic restructuring:** change implementation to reduce depth —
e.g., carry-lookahead vs. ripple-carry, parallel prefix vs. serial.

**Gate sizing:** use faster (larger) gates on critical paths, smaller
(slower) gates elsewhere — trades area/power for speed.

**Buffer insertion:** add buffers to drive large loads or fix hold
violations — but adds delay.

**Technology mapping:** choose cells that minimize delay for critical
paths, area for non-critical.

## 29. Exercises (continued)

25. CRC-8 with polynomial x^8+x^2+x+1: draw the LFSR circuit. How many
    XOR gates?
26. Priority arbiter: 4 requesters, round-robin. Design the logic —
    how does it ensure fairness?
27. A combinational circuit has critical path 500ps. You need 400MHz
    (2.5ns period). Is it feasible? What optimizations help?
28. Thermometer-to-binary encoder: 8 inputs (one-hot) → 3-bit binary.
    Write the logic equations.

## 31. Practical Combinational Design Examples

**Example: 4-bit ALU slice**

```
         A[3:0] ----+----> [AND] ----+
                    |                 |
         B[3:0] ----+----> [OR]  ----+--> [MUX sel=ALUop] --> Y[3:0]
                    |                 |         ^
                    +----> [XOR] ----+         |
                    |                 |    ALUop[2:0]
         A[3:0] ----+----> [ADD] ----+
                    |    (ripple carry)
         B[3:0] ----+
         0 ---------> Cin
```

**Timing:** all paths go through the MUX → critical path = slowest
operation (ADD carry chain) + MUX delay ≈ 4×t_carry + t_mux.

**Optimization:** precompute ADD and logic ops in parallel, select at
the end — this is the standard "compute-all, select-later" approach
used in real ALUs.

## 32. Decoder Applications Beyond Memory

**Instruction decode:** CPU decodes opcode fields using decoder logic —
one-hot control signals for each instruction type.

**Bus arbitration:** priority encoder + decoder determines which master
gets the bus — round-robin or fixed priority.

**Keyboard scanners:** matrix keyboard → row/column decoder identifies
which key is pressed.

**Display drivers:** 4-bit BCD → 7-segment decoder for LED/LCD displays.

## 33. Exercises (continued)

33. Design a 4-bit ALU slice: AND, OR, XOR, ADD, PASS-A. Draw the
    circuit and estimate critical path delay.
34. A priority encoder has inputs I0-I7. Which has highest priority?
    Write the logic equations.
35. Ripple-carry adder: 30ps carry delay per bit. For 32 bits, total
    delay? Compare to carry-lookahead (~5 gate levels).
36. Implement a 4-bit magnitude comparator. What's the critical path?

## 8. Summary

- Combinational: outputs depend only on current inputs.
- Adders: half, full, ripple-carry (O(n)), carry-lookahead (O(log n)).
- MUX/DEMUX: data selection/routing.
- Encoders/decoders: binary ↔ one-hot conversion.
- Comparators: equality and magnitude.
- Two-level vs. multi-level logic trade-offs.
- Design: fan-out, loading, glitches, hazards.

## 8. Worked Examples

### 8.1 Designing a 2-bit ripple-carry adder from a full-adder cell

A full adder has the truth table:

| A | B | Cin | S | Cout |
|---|---|-----|---|------|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 1 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

From the table, the two-level (SOP) expressions are:

- S = A'B'C + A'BC' + AB'C' + ABC   (parity of A, B, Cin)
- Cout = AB + Cin(A ⊕ B) = ABC + A'BC + AB'C + ABC'

The propagator/kill formulation used in carry-lookahead is cleaner: define
`p = A ⊕ B` (propagate) and `g = AB` (generate). Then `Cout = g + p·Cin`, which
is one AND-OR level after the XOR. For a 2-bit adder, cascade two full adders:

```
C1 = g0 + p0·C0        (C0 = 0 for the least significant bit)
C2 = g1 + p1·C1
S0 = A0 ⊕ B0 ⊕ 0
S1 = A1 ⊕ B1 ⊕ C1
```

Total delay from input change to `S1` is roughly four XOR-gate delays (two
half-XORs per bit plus the carry chain), which is why ripple-carry adders are
slow for wide words.

### 8.2 Implementing arbitrary logic with a multiplexer tree

A 4-to-1 MUX with inputs tied to constants can implement any 2-variable
function, and any n-variable function of k control signals can be built as a
tree. For f(x1,x2,x3):

- Level 1: four 2-to-1 MUXes, each a function of (x1,x2) with x3 selecting the
  data inputs of a 4-to-1 structure... equivalently, split f into two
  cofactors f0 = f|x3=0 and f1 = f|x3=1, each realized on (x1,x2) by a 4:1 MUX,
  then a final 2:1 MUX selects between them with x3.

This Shannon-decomposition view is the theoretical basis for BDDs (binary
decision diagrams): every function has a canonical tree/MUX realization, and
BDDs exploit shared subgraphs to compress it.

### 8.3 Hazard analysis example

Consider `f = AB + A'C`. Algebraically f = B + A'C... but consider a
transition on A from 0→1 with B=1, C=1 held constant. Input combination
(0,1,1): f = 0·1 + 1·1 = 1. Combination (1,1,1): f = 1·1 + 0·1 = 1. Static-1
hazard: when A changes, term AB'... the term `A'C` drops while `AB` rises; if
the inverter delay on A exceeds the AND gate delay, there is a moment where
both terms are 0 and f glitches to 0. Adding the consensus term `BC` (the
consensus of AB and A'C) makes f hazard-free because BC covers the
simultaneously-active region. This is the standard fix taught in two-level
logic courses.

## 9. Design Procedure Summary

A repeatable combinational design flow:

1. **Specification** — word problems, truth tables, or Boolean equations.
2. **Optimization** — Karnaugh maps, Quine–McCluskey, or espresso-style
   two-level minimization; choose SOP vs. POS by gate count/cost.
3. **Implementation choice** — discrete gates, PLD/FPGA LUTs, or MUX/decoder
   arrays. On FPGAs the synthesizer typically maps 4–6 input functions into a
   single LUT, so area minimization is often automatic.
4. **Verification** — simulation against a testbench; formal equivalence
   checking (SAT-based) for optimized netlists.
5. **Physical concerns** — fan-out limits, wire delay, glitch/hazard review
   on asynchronous paths, power via clock gating and operand isolation.

## 10. Exercises

1. Derive sum and carry equations for a full adder using the propagate/
   generate formulation and verify against the truth table.
2. Design a 4-bit carry-lookahead adder: compute group generate/propagate for
   2-bit groups, then combine groups. Write the critical-path equation.
3. Show that a 2-to-1 MUX with select s implements f = s·x + s'·y, and use
   this to build a 3-input parity circuit from MUXes only.
4. Find a static hazard in f = x'y + xy' + zw, state the consensus term(s),
   and draw the hazard-free cover.
5. An 8-to-1 MUX-based ALU must select among add, subtract, AND, OR for two
   4-bit operands plus an increment mode. Sketch the block diagram and count
   the number of MUX levels for operand selection versus function selection.

## 11. Further Reading

- **Mano & Kime**, *Logic and Computer Design Fundamentals* — the standard
  undergraduate treatment of the material in this chapter.
- **Brown & Vranesic**, *Fundamentals of Digital Logic with VHDL Design* —
  good worked problems linking Boolean algebra to circuits.
- **Katz**, *Contemporary Logic Design* — stronger emphasis on minimization
  algorithms and programmable logic.
- **Wakerly**, *Digital Design* — clear exposition of hazards and
  glitch-free design.
