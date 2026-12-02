---
id: "14-01"
title: "Boolean Algebra and Logic Gates: Foundations of Digital Design"
domain: "Digital Logic"
subdomain: "Boolean Algebra"
abstract: "A systematic treatment of Boolean algebra and logic gates: Boolean axioms and theorems, canonical forms (SOP/POS), logic gate types (AND, OR, NOT, XOR, NAND, NOR), universal gates, propagation delay, and the transition from Boolean algebra to physical circuit implementation."
keywords: ["Boolean algebra", "logic gates", "AND", "OR", "NOT", "XOR", "NAND", "NOR", "canonical form", "SOP", "POS"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.7"
sources:
  - "Mano & Kime, Logic and Computer Design Fundamentals"
  - "Katz, Contemporary Logic Design"
  - "Shannon, 'A Symbolic Analysis of Relay and Switching Circuits' (1937)"
evidence_class: "mathematically_proven"
related: ["14-02", "14-05"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/01_boolean_algebra_and_gates.md
document_type: document
last_reviewed: 2026-12-01
---

# Boolean Algebra and Logic Gates

## 1. Boolean Algebra

**Boolean algebra** is the mathematical foundation of digital logic. It
operates on binary variables (0/1, false/true) with operations:

- **AND (·)**: output 1 only if all inputs 1.
- **OR (+)**: output 1 if any input 1.
- **NOT (′)**: output complement of input.
- **XOR (⊕)**: output 1 if inputs differ.
- **XNOR**: output 1 if inputs equal.

Claude Shannon's 1937 master's thesis *A Symbolic Analysis of Relay and
Switching Circuits* established that Boolean algebra could describe relay
and switching circuits — the foundation of all digital design.

## 2. Boolean Axioms and Theorems

Key axioms (for variables A, B, C):

**Identity**: A + 0 = A; A · 1 = A; A · 0 = 0; A + 1 = 1

**Idempotent**: A + A = A; A · A = A

**Complement**: A + A′ = 1; A · A′ = 0

**Commutative**: A + B = B + A; A · B = B · A

**Associative**: (A + B) + C = A + (B + C); (A · B) · C = A · (B · C)

**Distributive**: A · (B + C) = A·B + A·C; A + (B · C) = (A + B) · (A + C)

**De Morgan's Theorems**:
- (A + B)′ = A′ · B′
- (A · B)′ = A′ + B′

These theorems enable logic simplification and circuit optimization.

## 3. Canonical Forms

Any Boolean function can be expressed in canonical forms:

### Sum of Products (SOP)

OR of AND terms (minterms). Each minterm is 1 for exactly one input
combination.

Example: f(A,B,C) = A·B·C + A′·B·C′ + A·B′·C

### Product of Sums (POS)

AND of OR terms (maxterms). Each maxterm is 0 for exactly one input
combination.

Example: f(A,B,C) = (A + B + C) · (A + B + C′) · (A′ + B + C)

Canonical forms are useful for:
- **Two-level logic**: SOP → AND-OR implementation; POS → OR-AND.
- **Logic minimization**: Karnaugh maps, Quine-McCluskey algorithm.

## 4. Logic Gates

Logic gates are physical implementations of Boolean operations:

| Gate | Symbol | Function |
|---|---|---|
| AND | D-shape | Output 1 if all inputs 1 |
| OR | Curved | Output 1 if any input 1 |
| NOT | Triangle+bubble | Output complement |
| XOR | Curved+bubble | Output 1 if inputs differ |
| NAND | AND+bubble | NOT(AND) — universal gate |
| NOR | OR+bubble | NOT(OR) — universal gate |
| XNOR | XOR+bubble | NOT(XOR) — equality |
| Buffer | Triangle | Output = input (amplification) |

### Universal Gates

**NAND** and **NOR** are **universal gates**: any Boolean function can be
implemented using only NAND or only NOR gates. This is important because
NAND/NOR are the simplest to fabricate in CMOS technology.

Example: NOT using NAND: NAND(A, A) = A′
AND using NAND: NAND(NAND(A,B), NAND(A,B)) = A·B

## 5. Propagation Delay and Timing

Logic gates have **propagation delay**: time from input change to output
change. Delay depends on:

- **Technology**: CMOS, TTL, ECL have different speeds.
- **Fan-out**: number of gates driven by output.
- **Load capacitance**: wiring and input capacitance.
- **Temperature and voltage**: higher Vdd → faster but more power.

Critical path: the longest path through a circuit determines maximum clock
frequency. For combinational logic, total delay must be less than clock
period.

## 6. From Boolean Algebra to Circuits

The design flow:

1. **Specification**: Boolean function or truth table.
2. **Simplification**: Karnaugh maps, algebraic methods, or logic
   minimization tools.
3. **Implementation**: gates, multiplexers, or standard cells.
4. **Technology mapping**: map to specific gate library.
5. **Physical design**: place and route on silicon.

Modern digital design uses **HDL (Hardware Description Language)** and
**logic synthesis** to automate steps 2-4 (see 14-06, 14-08).

## 8. Worked Example: Deriving a 4-bit Adder with Boolean Algebra

Build a full adder from first principles. Inputs: A, B, Cin. Outputs:
Sum, Cout.

**Truth table:**

| A | B | Cin | Sum | Cout |
|---|---|-----|-----|------|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

**Sum = odd parity of (A,B,Cin)** — 1 when an odd number of inputs are 1:

```
Sum = A⊕B⊕Cin
    = (A⊕B)⊕Cin          -- XOR is associative
    = (AB' + A'B) ⊕ Cin   -- XOR as OR of ANDs
```

In SOP form: Sum = Σm(1,2,4,7) = A'B'Cin + A'BCin' + AB'Cin' + ABCin.

**Cout = majority(A,B,Cin)** — 1 when ≥2 inputs are 1:

```
Cout = AB + ACin + BCin
     = AB + Cin(A⊕B)        -- factored form, fewer gates
```

**Gate-level implementation (text diagram):**

```
        A ----+----[XOR]----+----[XOR]----> Sum
              |            |
        B ----+            +---- Cin
              |
        A ----+----[AND]----+
              |            |
        B ----+----[OR]-----+----> Cout (with Cin terms)
```

The factored form `Cout = AB + Cin(A⊕B)` reuses the A⊕B signal already
computed for Sum — a classic example of **multi-level logic sharing**
reducing gate count vs. two-level SOP.

## 9. Timing: From Gates to Clock Period

Each gate has propagation delay t_pd. For the full adder:

```
Path to Sum:   A -> XOR -> XOR -> Sum     = 2 × t_xor ≈ 2 × 30ps = 60ps
Path to Cout:  A -> AND -> OR -> Cout    = t_and + t_or ≈ 45ps
```

For a 32-bit ripple-carry adder, carry chains 32 stages:

```
Carry delay = 32 × t_carry_gate ≈ 32 × 30ps = 960ps ≈ 1ns
```

This fits in a 3 GHz cycle (333ps)? No — 1ns > 333ps. Hence carry-
lookahead or pipelined adders are required for wide words at high
frequency (see 13-08 §11 for the ALU-level treatment).

**Timing diagram (conceptual):**

```
clk:    |‾‾‾|___|‾‾‾|___|‾‾‾|___|
A,B:    setup -> stable -> hold
cout:   changes only after carry propagates through all stages
         worst-case: cin=0...01 pattern (carry ripples all 32 bits)
```

## 10. Karnaugh Maps and Minimization

A 4-variable K-map for Cout (A,B,Cin plus a don't-care D for a 4-bit
function):

```
      Cin=0        Cin=1
   B=0  B=1    B=0  B=1
A=0  0   0     0   1     <- minterms where Cout=1: m3,m5,m6,m7
A=1  0   1     1   1
```

Group adjacent 1s: `AB` (m6,m7), `ACin` (m5,m7), `BCin` (m3,m7) →
Cout = AB + ACin + BCin — 3 product terms, each 2 literals → minimal
SOP.

**Quine-McCluskey** automates this for larger functions; **Espresso**
is the industrial heuristic minimizer used in logic synthesis (14-08).

## 11. Don't-Cares and Their Power

Don't-care (X) outputs arise when:
- A combination is unreachable (e.g., BCD digits 10–15).
- A function's output doesn't matter for that input (e.g., ALU
  control signals for unused operations).

Treating X as "can be 0 or 1" lets the minimizer choose values that
reduce literal count — often 30–50% smaller logic. This is why
specifying don't-cares correctly is a key digital-design skill.

## 12. Exercises

1. Derive a full subtractor (Diff, Bout) with truth table and minimized
   equations. Show how it reuses full-adder logic with inverted B and
   Cin=1.
2. A 3-input majority function feeds a carry chain. Draw the K-map,
   minimize, and estimate gate delay vs. a 3-XOR parity function.
3. Given `F(A,B,C) = Σm(0,2,4,6)` with don't-cares at m3,m5, find the
   minimal SOP and POS forms. Which is smaller?
4. Implement the factored full adder `Sum = A⊕B⊕Cin`, `Cout = AB +
   Cin(A⊕B)` in gates. Count total gates vs. the un-factored SOP form.

## 13. Canonical Forms: SOP and POS Deep Dive

**Sum-of-Products (SOP):** OR of AND terms. `F = AB + A'C + BC'`.
Implement with AND gates feeding an OR — natural for active-high logic.

**Product-of-Sums (POS):** AND of OR terms. `F = (A+B)(A'+C)(B'+C')`.
Implement with OR gates feeding an AND — natural for active-low logic
(NAND-NAND or NOR-NOR implementations).

**Which is better?** Depends on the function's structure:
- If the truth table has few 1s → SOP is compact.
- If few 0s → POS is compact.
- For canonical forms, count minterms vs. maxterms.

**NAND-NAND implementation:** any SOP can be built with only NAND gates
(two-level): AND terms → NAND with inverted inputs, OR → NAND with
inverted inputs. This is why NAND is the universal gate in CMOS —
NAND-NAND is the standard cell library building block.

## 14. Multi-Level Logic Minimization

Two-level SOP/POS isn't always optimal — multi-level factoring reduces
gate count and delay:

**Example:** `F = ABC + ABD + ABE + ABF + G`

- SOP: 4 product terms × 3 literals + 1 = ~17 gates.
- Factored: `F = AB(C+D+E+F) + G` → ~7 gates.

**Factoring techniques:**
- **Kernel extraction:** find common cubes across product terms.
- **Division:** algebraic division of functions.
- **SIS (Berkeley SIS):** classical multi-level synthesis tool.

Modern synthesis tools (Synopsys Design Compiler, Cadence Genus)
perform sophisticated multi-level optimization automatically — rarely
done by hand anymore.

## 15. Hazards in Combinational Logic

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

## 16. Don't-Cares in Timing-Critical Design

Don't-cares aren't just for logic minimization — they affect timing:

- **Output don't-cares:** if output value doesn't matter for some
  inputs, choose values that reduce logic depth.
- **Input don't-cares:** if certain input combinations never occur,
  don't optimize for them — saves area/power.

**Example:** a 7-segment decoder has don't-cares for inputs 10–15
(valid BCD is 0–9). Using these don't-cares reduces logic by ~30%.

## 17. Exercises (continued)

5. Implement `F = Σm(0,2,4,6,9,11,13,15)` using NAND-NAND. Count gates
   vs. AND-OR implementation.
6. A function has a static-1 hazard. Draw the timing diagram showing
   the glitch. How wide is the glitch pulse?
7. Factor `F = ABC + ABD + ABE + ABF + GHI + GHJ` — what's the minimal
   factored form?
8. A 4-bit comparator `A > B` has don't-cares for A=B. How does this
   affect the minimized logic?

## 17. De Morgan's Theorems and Gate Conversion

De Morgan's laws provide systematic ways to convert between AND/OR and
NAND/NOR forms:

```
~(A·B) = ~A + ~B          (NAND = NOT-AND)
~(A+B) = ~A · ~B          (NOR = NOT-OR)
~(A·B·C) = ~A + ~B + ~C   (multi-input NAND)
```

**Applications:**
- **NAND-NAND implementation:** any SOP can be built with only NAND
  gates — the universal gate in CMOS.
- **NOR-NOR implementation:** any POS can be built with only NOR gates.
- **Bubble pushing:** move inversions through gates to find the
  simplest implementation.

**Example:** `F = ~(AB + CD)` — apply De Morgan:

```
F = ~(AB) · ~(CD) = (~A + ~B) · (~C + ~D)
```

This is a NOR-NOR or NAND-NAND implementation depending on input
inversions available.

## 18. Consensus Theorem and Hazard Elimination

The consensus theorem: `AB + A'C = AB + A'C + BC` — the term `BC` is
the "consensus" of `AB` and `A'C`.

**Uses:**
- **Logic minimization:** adding consensus can enable further
  factoring — sometimes reduces total terms.
- **Hazard elimination:** the consensus term holds the output during
  transitions — prevents static hazards (glitches).

**Example:** `F = AB + A'C` has a static-1 hazard when A changes.
Adding `BC`: `F = AB + A'C + BC` — during A's transition, `BC` holds
F=1, eliminating the glitch.

## 19. Boolean Algebra vs. Switching Algebra

Boolean algebra treats signals as abstract 0/1 values; switching
algebra considers physical voltage levels:

- **Noise margins:** a gate's output must be clearly 0 or 1 — voltage
  thresholds define the boundary.
- **Rise/fall times:** signals aren't instantaneous — transitions take
  time, creating intermediate voltages.
- **Capacitive loading:** output drives load capacitance — affects
  delay and power.

**Practical implications:**
- Glitches (hazards) are physical phenomena — timing analysis needed.
- Drive strength matters — weak drivers can't drive large loads.
- Process variation affects thresholds — design must work across
  corners (TT, FF, SS, FS, SF).

## 20. Exercises (continued)

9. Implement `F = AB + A'C` with and without consensus term `BC`.
   Show the timing diagram for A's transition — where's the glitch?
10. De Morgan: convert `F = ~(A + B)(C + D)` to SOP form. Count gates.
11. A gate has noise margin 0.3V. If VDD=1V, what's the valid input
    range for logic 0 and 1?
12. Research: pick a real standard cell library (e.g., TSMC 7nm).
    What cells are available? What's the typical delay/power?

## 21. Karnaugh Maps: Systematic Minimization

A Karnaugh map (K-map) is a graphical method for Boolean minimization:

**4-variable K-map layout:**

```
      CD=00  CD=01  CD=11  CD=10
AB=00   m0    m1    m3    m2
AB=01   m4    m5    m7    m6
AB=11   m12   m13   m15   m14
AB=10   m8    m9    m11   m10
```

Adjacent cells differ by one variable — group them to find implicants.

**Example:** minimize `F = Σm(0,1,2,4,5,6,8,9,10,12,13,14)`:

```
      CD=00  CD=01  CD=11  CD=10
AB=00   1     1     0     1
AB=01   1     1     0     1
AB=11   1     1     1     1
AB=10   1     1     1     1
```

Groups: `~B~D` (m0,m1,m4,m5,m8,m9,m12,m13), `~A~D` (m0,m1,m8,m9),
`~C~D` (m0,m2,m8,m10), `A~D` (m8,m9,m10,m12)... → F = ~B~D + ~A~D +
~C~D (minimal SOP).

**Quine-McCluskey algorithm:** systematic tabular method for larger
functions — finds all prime implicants, then selects minimal cover.

## 22. Multi-Level Logic Optimization

Two-level SOP/POS isn't always optimal — multi-level factoring reduces
gate count and delay:

**Example:** `F = ABC + ABD + ABE + ABF + G`

- SOP: 4 product terms × 3 literals + 1 = ~17 gates.
- Factored: `F = AB(C+D+E+F) + G` → ~7 gates.

**Factoring techniques:**
- **Kernel extraction:** find common cubes across product terms.
- **Division:** algebraic division of functions.
- **SIS (Berkeley SIS):** classical multi-level synthesis tool.

Modern synthesis tools (Synopsys Design Compiler, Cadence Genus)
perform sophisticated multi-level optimization automatically — rarely
done by hand anymore.

## 23. Exercises (continued)

13. Minimize `F = Σm(0,1,3,4,5,6,7,12,13,14,15)` using K-map. Show
    all prime implicants and essential primes.
14. Factor `F = ABC + ABD + ABE + ABF + GHI + GHJ` — what's the minimal
    factored form?
15. A function has a static-1 hazard. Draw the timing diagram showing
    the glitch. How wide is the glitch pulse?
16. Research: pick a real standard cell library (e.g., TSMC 7nm).
    What cells are available? What's the typical delay/power?

## 25. Practical Gate-Level Design Examples

**Example 1: 2:1 MUX**

```
Y = S·A + S'·B
```

Gates: 2 AND + 1 OR + 1 NOT = 4 gates. Critical path: NOT + AND + OR ≈
3 gate delays. In CMOS, implemented as 3 NAND gates or pass-
transistor mux (2–4 transistors).

**Example 2: Full adder (sum only)**

```
Sum = A ⊕ B ⊕ Cin = (A⊕B) ⊕ Cin
```

Two XOR gates in series — 2 gate delays. The carry path `Cout = AB +
Cin(A⊕B)` reuses the A⊕B signal — 3 gate delays total.

**Example 3: Priority encoder (4 inputs)**

```
Y2 = I3
Y1 = I2 + I3
Y0 = I1 + I3
```

Wait — for priority (I3 highest): Y = I3 ? 3 : I2 ? 2 : I1 ? 1 : I0 ? 0.
Implemented as: Y2 = I3, Y1 = I2·I3' + I3, Y0 = I1·I3'·I2' + ... —
more complex than simple encoder due to priority logic.

## 26. Timing Analysis: Gate Delays in Practice

Real gates have process-dependent delays:

- **Typical gate delay:** 20–50ps for simple gates (INV, NAND2) at
  7nm, 1V, 25°C.
- **Process variation:** ±20% across corners (SS vs. FF).
- **Voltage/temperature:** delay increases ~2× at 0.7V vs. 1.0V, and
  ~1.5× at 125°C vs. 25°C.

**Worst-case timing:** design must meet timing at SS corner (slowest),
highest temperature, lowest voltage — STA checks all corners.

**Clock uncertainty:** includes jitter, skew, and phase noise — adds
~5–10% margin to timing requirements.

## 27. Exercises (continued)

17. Implement a 4:1 MUX using only NAND gates. Count gates vs. AND-OR
    implementation.
18. A full adder has Sum delay = 2 XOR = 60ps, Cout delay = 3 gates =
    90ps. For a 32-bit ripple-carry adder, what's the critical path?
19. Design a priority encoder with 8 inputs. Which input has highest
    priority? Write the logic equations.
20. A gate has 30ps typical delay, ±20% variation. At SS corner, what's
    the max delay? How does this affect max clock frequency?

## 7. Summary

- Boolean algebra provides mathematical foundation for digital logic.
- Key operations: AND, OR, NOT, XOR, XNOR.
- Canonical forms: SOP (minterms), POS (maxterms).
- Gates: AND, OR, NOT, XOR, NAND, NOR, XNOR, buffer.
- NAND/NOR are universal gates (can implement any function).
- Propagation delay and critical path determine clock frequency.
- Design flow: specification → simplification → implementation → synthesis
  → physical design.
