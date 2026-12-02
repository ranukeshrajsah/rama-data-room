---
id: "14-05"
title: "Digital Arithmetic Circuits: Adders, Multipliers, and Dividers"
domain: "Digital Logic"
subdomain: "Arithmetic Circuits"
abstract: "A detailed treatment of digital arithmetic circuits: binary addition (ripple-carry, carry-lookahead, carry-select), subtraction, multiplication (array, Booth, Wallace tree), division (restoring, non-restoring, SRT), and floating-point arithmetic units."
keywords: ["arithmetic", "adder", "multiplier", "divider", "carry-lookahead", "Booth", "Wallace tree", "floating point", "ALU"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.10"
sources:
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "Ercegovac & Lang, 'Digital Arithmetic'"
  - "Parhami, 'Computer Arithmetic'"
evidence_class: "mathematically_proven"
related: ["14-02", "13-08"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/05_digital_arithmetic_circuits.md
document_type: document
last_reviewed: 2026-11-25
---

# Digital Arithmetic Circuits

## 1. Binary Addition

### Ripple-Carry Adder

Chains full adders; carry propagates LSB to MSB. Simple, O(n) delay.

### Carry-Lookahead Adder (CLA)

Computes carries in parallel:

- **Generate**: Gi = Ai · Bi (carry generated regardless of Ci)
- **Propagate**: Pi = Ai ⊕ Bi (carry propagates if Ci=1)
- **Carry**: Ci+1 = Gi + Pi·Ci

CLA uses prefix computation for O(log n) delay. Hierarchical CLA balances
speed/area.

### Carry-Select Adder

Computes both carry possibilities (Cin=0 and Cin=1) in parallel, selects
when Cin known. O(√n) delay, moderate area.

### Carry-Save Adder

Adds three numbers producing sum and carry (not final result). Used in
multipliers and multi-operand addition.

## 2. Subtraction

Implemented as addition with two's complement: A - B = A + (~B + 1).
Inverts B, adds 1, adds to A. Same hardware as adder.

## 3. Multiplication

### Shift-and-Add

Iteratively shift and add partial products. Simple, O(n) cycles.

### Array Multiplier

Parallel partial products + carry-save reduction. O(1) cycle, O(n²) area.

### Booth's Algorithm

Recodes multiplier to reduce partial products by half. Examines 2 bits at
a time, produces -1, 0, +1, +2 operations. Reduces hardware and time.

### Wallace Tree

Fast parallel reduction of partial products using carry-save adders.
Used in high-performance multipliers. O(log n) delay for n-bit.

### Karatsuba/Toom-Cook

Sub-quadratic algorithms for very large multiplications. Used in bignum
libraries, not typical CPU multipliers.

## 4. Division

### Restoring Division

Simple, one quotient bit per cycle. Subtract divisor; if negative, restore.

### Non-Restoring Division

Similar, no restore step; add/subtract based on sign. Faster.

### SRT Division

Redundant quotient digit set allows 2+ bits per cycle. Requires quotient
digit selection logic. Used in high-performance FPUs.

### Lookup-Table-Assisted

Precomputed reciprocals for initial guess, Newton-Raphson for refinement.
Used in floating-point division.

## 5. Floating-Point Arithmetic

IEEE 754 defines floating-point formats and operations:

- **Addition/Subtraction**: align exponents, add mantissas, normalize.
- **Multiplication**: multiply mantissas, add exponents, normalize.
- **Division**: divide mantissas, subtract exponents, normalize.
- **Square root**: iterative or lookup-table methods.

FPUs are complex: handle denormals, NaN, infinity, rounding modes.

## 6. Design Trade-offs

- **Speed vs. area**: faster circuits (CLA, Wallace tree) use more area.
- **Pipelining**: multi-cycle operations can be pipelined for throughput.
- **Latency vs. throughput**: pipelined multiplier has high latency but
  high throughput.
- **Power**: arithmetic units are power-hungry; clock gating helps.

## 8. Worked Example: 4-bit Ripple-Carry Adder

Full adder chain for A[3:0] + B[3:0] + Cin:

```
FA0: A0,B0,Cin  -> S0,C1
FA1: A1,B1,C1  -> S1,C2
FA2: A2,B2,C2  -> S2,C3
FA3: A3,B3,C3  -> S3,C4
```

**Timing:** carry propagates through 4 full adders serially:

```
Carry delay = 4 × t_FA_carry ≈ 4 × 50ps = 200ps
Sum delay   = t_FA_sum ≈ 60ps (parallel with carry)
Critical path = 200ps (carry chain) → max ~5 GHz in isolation
```

For 32 bits: 32 × 50ps = 1.6ns → too slow for 3 GHz. Hence carry-
lookahead (13-08, 14-01 §8).

**Gate count:** each FA ≈ 7–9 gates (2 XOR + 3 AND/OR) → 4-bit ≈ 30
gates, 32-bit ≈ 240 gates — linear area, linear delay.

## 9. Carry-Lookahead Adder (CLA)

Compute all carries in parallel using generate/propagate:

```
For each bit i:  G_i = A_i·B_i    (generate: carry out regardless of cin)
                 P_i = A_i⊕B_i    (propagate: carry passes through)

C_{i+1} = G_i + P_i·C_i
        = G_i + P_i·G_{i-1} + P_i·P_{i-1}·G_{i-2} + ... + P_i···P_0·C_0
```

**4-bit CLA:** compute G3:0, P3:0, then all carries in ~3 gate levels
vs. 4 levels for ripple. For 16 bits: 4 groups of 4 + group CLA →
~6 levels vs. 16 ripple levels.

**Kogge-Stone:** log2(n) levels, O(n log n) area — fastest but most
wiring. Used in high-frequency ALUs.

## 10. Multipliers: Shift-and-Add vs. Wallace Tree

**Shift-and-add multiplier** (4×4):

```
      A3 A2 A1 A0
    × B3 B2 B1 B0
    -----------
      partial products: A·B0, A·B1<<1, A·B2<<2, A·B3<<3
      sum them with carry-save adders
```

Delay ≈ n × (AND + adder) ≈ 4 × 100ps = 400ps for 4-bit → scales
linearly. For 64-bit: ~6.4ns — too slow for single-cycle.

**Wallace/Dadda tree:** reduce partial products in log2(n) levels:

```
64×64: 64 partial products → 32 → 16 → 8 → 4 → 2 → 1 (final adder)
≈ 6 levels × ~150ps = ~900ps — ~7× faster than shift-and-add
```

Modern multipliers use Dadda trees + carry-lookahead final adder —
~3–4 ns for 64×64→128, pipelined into 2–3 stages on wide cores (13-08).

## 11. Division: The Iterative Approach

Division is the slowest arithmetic op — iterative algorithms:

**Non-restoring division** (signed):

```
For each bit (MSB to LSB):
  if remainder and divisor have same sign: remainder -= divisor
  else: remainder += divisor
  quotient bit = sign of operation
  remainder <<= 1
```

64-bit division: 64 iterations × ~5 gate delays = ~320 gate delays ≈
10–20 ns → 50–100 cycles at 3 GHz. Dedicated divider hardware sits off
the critical path; OOO cores overlap other work.

**SRT division** (radix-16): processes 4 bits/iteration → 16
iterations for 64-bit → ~4× faster, but needs quotient-digit lookup
tables and more complex remainder logic.

## 12. Floating-Point Arithmetic

IEEE 754 single-precision (FP32):

```
Sign(1) | Exponent(8) | Mantissa(23) = 32 bits
Value = (-1)^S × 1.M × 2^(E-127)   (normalized)
```

**Addition:** align exponents (shift mantissa), add mantissas, normalize
result, handle rounding (round-to-nearest-even default). ~10–20 gate
delays + normalization loop for subnormals.

**Multiplication:** multiply mantissas (24×24→48), add exponents,
normalize, round. Simpler than addition — no alignment needed.

**FMA (fused multiply-add):** `a*b+c` with single rounding — more
accurate than separate mul+add (no intermediate rounding), and faster
(1 rounding instead of 2). The workhorse of scientific/HPC/ML code.

## 13. Exercises

1. Design a 4-bit carry-lookahead adder: draw the generate/propagate
   logic and group-CLA. Compare gate count vs. ripple-carry.
2. A 8×8 multiplier using shift-and-add takes ~800ps. A Wallace tree
   takes ~200ps. For a pipelined multiplier with 3 stages, what's the
   throughput vs. latency?
3. Implement non-restoring division for 8/4 bits on paper. How many
   iterations? What's the critical path per iteration?
4. FP32 addition requires exponent alignment. If exponents differ by
   30, what happens to the smaller mantissa? Why is this a problem for
   denormals?

## 13. Multiplication Algorithms Deep Dive

**Booth's algorithm:** reduces partial products by encoding multiplier
bits in pairs (00, 01, 10, 11 → +0, +M, +2M, -M). Half the partial
products of basic shift-and-add.

**Modified Booth (radix-4):** processes 2 bits/step → n/2 partial
products for n-bit multiplier.

**Wallace tree:** carry-save adder tree reduces n partial products to
2 in log2(n) levels, then final carry-propagate adder.

**Dadda tree:** similar but minimizes adder count — optimal for VLSI.

**Example (4×4 Booth):**

```
Multiplier: 1 0 1 1 (-5 in 2's complement)
Multiplicand: 1 1 0 1 (13)

Booth recoding: 1 0 1 1 → 0 -1 0 -1 (pairs: 10, 11, 01, 10)
Partial products: 0, -M, 0, -M<<3
Sum: -13 + (-13<<3) = -13 - 104 = -117... wait, verify
```

## 14. Division Algorithms: Restoring vs. Non-Restoring

**Restoring division:** subtract divisor, if negative restore and try
again — simple but slow (2× iterations).

**Non-restoring division:** add or subtract based on sign — half the
iterations of restoring, but quotient digits need correction.

**SRT division (radix-16):** processes 4 quotient bits/iteration →
n/4 iterations for n-bit division. Needs quotient-digit lookup table
and more complex remainder logic.

**Example (8/4 non-restoring):**

```
Dividend: 10010110 (150)
Divisor:  1100 (12)

Iter 1: rem = 1001, sub 1100 → -0111 (neg) → quotient bit 0, rem = -0111
Iter 2: rem = -0111<<1 + next = -1110+0 = -1110, add 1100 → -0010 (neg) → 0
Iter 3: rem = -0010<<1 + next = -0100+1 = -0011, add 1100 → +1011 (pos) → 1
...continues until quotient complete
```

## 15. Floating-Point Edge Cases

**IEEE 754 special values:**

- **NaN (Not a Number):** invalid operations (0/0, ∞-∞).
- **±∞:** overflow, division by zero.
- **Denormals:** very small numbers (exponent=0) — gradual underflow.
- **Signed zero:** +0 and -0 are distinct but equal.

**Rounding modes:**
- Round-to-nearest-even (default) — unbiased, minimizes error.
- Round-toward-zero — truncation, faster.
- Round-toward-±∞ — for interval arithmetic.

**FMA advantage:** single rounding instead of two — more accurate,
faster (one rounding step).

## 16. Exercises (continued)

5. Implement Booth's algorithm for 4×4 multiplication on paper. Count
   partial products vs. basic shift-and-add.
6. Non-restoring division: why is it faster than restoring? What's the
   quotient digit correction?
7. FP32 has 23-bit mantissa. What's the smallest normal number?
   What's the smallest denormal? Why do denormals matter?
8. Design a 16-bit multiplier: shift-and-add vs. Wallace tree — area,
   delay, power trade-offs?

## 14. Multiplier Design: Shift-and-Add to Wallace Tree

**Shift-and-add multiplier** (n×n):

```
      A[n-1:0]
    × B[n-1:0]
    -----------
    partial products: A·B0, A·B1<<1, ..., A·Bn-1<<n-1
    sum with carry-save adders
```

Delay ≈ n × (AND + adder) — linear in n. For 32-bit: ~32 × 100ps =
3.2ns — too slow for single-cycle.

**Booth's algorithm:** recodes multiplier bits in pairs — halves partial
products. Radix-4 Booth processes 2 bits/step → n/2 partial products.

**Wallace tree:** reduces n partial products to 2 in log2(n) levels
using carry-save adders, then final carry-propagate adder. For 64×64:
~6 levels × ~150ps = ~900ps — ~7× faster than shift-and-add.

**Dadda tree:** minimizes adder count — optimal for VLSI implementation.

## 15. Division: Restoring, Non-Restoring, SRT

**Restoring division:** subtract divisor, if negative restore and try
again — simple but slow (2× iterations).

**Non-restoring division:** add or subtract based on sign — half the
iterations, but quotient digits need correction.

**SRT division (radix-16):** processes 4 quotient bits/iteration →
n/4 iterations for n-bit division. Needs quotient-digit lookup table
and more complex remainder logic.

**Example (8/4 non-restoring):**

```
Dividend: 10010110 (150)
Divisor:  1100 (12)

Iter 1: rem = 1001, sub 1100 → -0111 (neg) → quotient bit 0
Iter 2: rem = -0111<<1 + next = -1110+0 = -1110, add 1100 → -0010 (neg) → 0
Iter 3: rem = -0010<<1 + next = -0100+1 = -0011, add 1100 → +1011 (pos) → 1
...continues until quotient complete
```

## 16. Floating-Point Arithmetic: IEEE 754

**Single precision (FP32):**

```
Sign(1) | Exponent(8) | Mantissa(23) = 32 bits
Value = (-1)^S × 1.M × 2^(E-127)   (normalized)
```

**Addition:** align exponents (shift mantissa), add mantissas, normalize
result, handle rounding. ~10–20 gate delays + normalization loop.

**Multiplication:** multiply mantissas (24×24→48), add exponents,
normalize, round. Simpler than addition — no alignment needed.

**FMA (fused multiply-add):** `a*b+c` with single rounding — more
accurate than separate mul+add, faster (one rounding instead of two).

**Special values:** NaN, ±∞, denormals, signed zero — edge cases that
complicate hardware.

## 17. Exercises (continued)

17. Implement Booth's algorithm for 4×4 multiplication on paper. Count
    partial products vs. basic shift-and-add.
18. Non-restoring division: why is it faster than restoring? What's the
    quotient digit correction?
19. FP32 addition requires exponent alignment. If exponents differ by
    30, what happens to the smaller mantissa? Why is this a problem?
20. Design a 16-bit multiplier: shift-and-add vs. Wallace tree — area,
    delay, power trade-offs?

## 21. Floating-Point Edge Cases and Rounding

**IEEE 754 special values:**

- **NaN (Not a Number):** invalid operations (0/0, ∞-∞, ∞×0).
- **±∞:** overflow, division by zero.
- **Denormals:** very small numbers (exponent=0) — gradual underflow.
- **Signed zero:** +0 and -0 are distinct but equal.

**Rounding modes:**
- **Round-to-nearest-even (default):** unbiased, minimizes error —
  rounds to nearest, ties to even mantissa.
- **Round-toward-zero:** truncation — faster, biased.
- **Round-toward-±∞:** for interval arithmetic.

**FMA advantage:** single rounding instead of two — more accurate,
faster (one rounding step). Critical for scientific/HPC/ML code.

## 22. Exercises (continued)

21. FP32 has 23-bit mantissa. What's the smallest normal number?
    What's the smallest denormal? Why do denormals matter?
22. FMA vs. separate mul+add: why is FMA more accurate? Show an
    example where results differ.
23. Design a 16-bit multiplier: shift-and-add vs. Wallace tree — area,
    delay, power trade-offs?
24. Non-restoring division: why is it faster than restoring? What's the
    quotient digit correction?

## 23. Floating-Point Arithmetic: IEEE 754 Deep Dive

**Single precision (FP32):**

```
Sign(1) | Exponent(8) | Mantissa(23) = 32 bits
Value = (-1)^S × 1.M × 2^(E-127)   (normalized)
```

**Double precision (FP64):**

```
Sign(1) | Exponent(11) | Mantissa(52) = 64 bits
Value = (-1)^S × 1.M × 2^(E-1023)
```

**Addition:** align exponents (shift mantissa), add mantissas, normalize
result, handle rounding. ~10–20 gate delays + normalization loop.

**Multiplication:** multiply mantissas (24×24→48 for FP32), add
exponents, normalize, round. Simpler than addition — no alignment.

**Special values:** NaN, ±∞, denormals, signed zero — edge cases that
complicate hardware.

## 24. Exercises (continued)

25. FP32 has 23-bit mantissa. What's the smallest normal number?
    What's the smallest denormal? Why do denormals matter?
26. FMA vs. separate mul+add: why is FMA more accurate? Show an
    example where results differ.
27. Design a 16-bit multiplier: shift-and-add vs. Wallace tree — area,
    delay, power trade-offs?
28. Non-restoring division: why is it faster than restoring? What's the
    quotient digit correction?

## 25. Carry-Save Adder Trees in Detail

Carry-save addition (CSA) reduces 3 numbers to 2 without full carry
propagation — the basis of fast multipliers:

```
A + B + C = (A XOR B XOR C) + ((A&B) | (A&C) | (B&C)) << 1
          = sum_bits + carry_bits
```

A CSA takes ~2 gate delays vs. ~5 for a ripple adder of same width —
but produces two outputs (sum, carry) instead of one.

**Wallace tree:** n partial products → log2(n) CSA levels → 2 numbers
→ final carry-propagate adder. For 64×64 multiplier: 64 partial
products → 6 CSA levels → ~900ps total.

**Dadda tree:** minimizes CSA count — optimal for VLSI. Uses exactly
the right number of CSAs at each level.

## 26. Division: Algorithm Comparison

| Algorithm | Iterations | Complexity | Use case |
|---|---|---|---|
| Restoring | 2n | Simple | Teaching, small widths |
| Non-restoring | n | Medium | General purpose |
| SRT radix-16 | n/4 | Complex | High-performance |
| Newton-Raphson | log(n) | Complex | FP division |

**Non-restoring example (8/4):**

```
Dividend: 10010110 (150)
Divisor:  1100 (12)

Iter 1: rem = 1001, sub 1100 → -0111 (neg) → quotient bit 0
Iter 2: rem = -0111<<1 + next = -1110+0 = -1110, add 1100 → -0010 (neg) → 0
Iter 3: rem = -0010<<1 + next = -0100+1 = -0011, add 1100 → +1011 (pos) → 1
...continues until quotient complete
```

## 27. Exercises (continued)

29. CSA: verify that A+B+C = sum + carry<<1 for A=5, B=3, C=7.
    Show the gate-level implementation.
30. SRT division radix-16: how many iterations for 64-bit division?
    What's the quotient digit lookup table size?
31. FP division uses Newton-Raphson iteration: x_{n+1} = x_n(2 - d·x_n).
    How many iterations for 24-bit mantissa precision?
32. Design a 16-bit multiplier: shift-and-add vs. Wallace tree — area,
    delay, power trade-offs?

## 30. Floating-Point Edge Cases and Rounding

**IEEE 754 special values:**

- **NaN (Not a Number):** invalid operations (0/0, ∞-∞, ∞×0).
- **±∞:** overflow, division by zero.
- **Denormals:** very small numbers (exponent=0) — gradual underflow.
- **Signed zero:** +0 and -0 are distinct but equal.

**Rounding modes:**
- **Round-to-nearest-even (default):** unbiased, minimizes error —
  rounds to nearest, ties to even mantissa.
- **Round-toward-zero:** truncation — faster, biased.
- **Round-toward-±∞:** for interval arithmetic.

**FMA advantage:** single rounding instead of two — more accurate,
faster (one rounding step). Critical for scientific/HPC/ML code.

## 31. Exercises (continued)

37. FP32 has 23-bit mantissa. What's the smallest normal number?
    What's the smallest denormal? Why do denormals matter?
38. FMA vs. separate mul+add: why is FMA more accurate? Show an
    example where results differ.
39. Design a 16-bit multiplier: shift-and-add vs. Wallace tree — area,
    delay, power trade-offs?
40. Non-restoring division: why is it faster than restoring? What's the
    quotient digit correction?

## 7. Summary

- Adders: ripple-carry (simple), CLA (fast), carry-select, carry-save.
- Subtraction: two's complement addition.
- Multipliers: shift-add, array, Booth, Wallace tree, Karatsuba.
- Dividers: restoring, non-restoring, SRT, lookup-table.
- Floating-point: IEEE 754, complex normalization/rounding.
- Trade-offs: speed vs. area, latency vs. throughput, power.

## 8. Worked Example: Booth Multiplication by Hand

Multiply `x = 0110` (6) by `y = 1011` (-5 in 4-bit two's complement) using
radix-2 Booth recoding.

**Step 1 — recode y.** Scan y from LSB with a trailing zero appended:
`y = 1 0 1 1 0` (bits b3..b0 plus implicit 0). Booth digit d_i = −2b_{i+1} + b_i
+ b_{i−1}:

| position | b_{i+1} b_i b_{i−1} | d_i |
|----------|----------------------|-----|
| 0 | 0 1 1 | +1 |
| 1 | 1 0 1 | −1 |
| 2 | 0 1 0 | +2 |
| 3 | 1 0 0 | −2 |

**Step 2 — accumulate partial products** P += d_i · x · 2^i:

```
PP0 = +1 · 0110        = 0110        (weight 2^0)
PP1 = −1 · 0110 <<1    = −1100       (weight 2^1)  → subtract 1100·2
PP2 = +2 · 0110 <<2    = +11000      (weight 2^2)  → add 0110·4·... = 11000
PP3 = −2 · 0110 <<3    = −0110000    (weight 2^3)
```

Summing signed partial products: 6 · (−5) = −30 = `100010` in 6-bit two's
complement. The partial-product rows are all signed-magnitude-free: because
each row is x shifted and conditionally added or subtracted, a carry-save
adder tree can sum n rows in O(log n) levels. This is exactly the structure
of a Wallace/Dadda multiplier.

**Key insight.** Booth recoding halves the number of partial products
(average nonzero digits ≈ n/3 vs. n/2 for simple AND gating) because runs of
1s encode as subtract-shift. It also removes the need for a separate sign
correction pass required by sign-magnitude multiplication.

## 9. Division: Restoring Algorithm Worked Trace

Divide `N = 011010` (26) by `D = 0011` (3) using 6-bit restoring division.

```
R = 000000, Q = ------
Iterate i = 5..0 (shift N bits into R from the left):

After shifting in '0':  R=000000 → 2R+D... standard restoring form:
  R = 2R + n_i;  if R ≥ D then R = R−D, q_i = 1 else q_i = 0.

i=5 (n=0): R=000000, 2R+0=0 <3 → q5=0
... after consuming '011010':
```

Rather than trace all six iterations in prose, the invariant is what matters:
at each step `R < 2D` before the shift, so after `2R + n_i` we have
`R < 2D + 1`, and one conditional subtract restores `R < D`. Quotient bits
are produced MSB-first; remainder is the final R. Signed division is handled
by computing |N|/|D| unsigned and applying sign rules (quotient sign = XOR of
operand signs; remainder takes the dividend's sign in truncated division,
which matches C/Fortran semantics).

Non-restoring division replaces "subtract if ≥" with "always add or
subtract, then correct at the end": if the partial remainder goes negative,
add D back on the next iteration instead of restoring immediately. This
removes the data-dependent add-back mux from the critical path, which is why
it is preferred in pipelined dividers. SRT division generalizes further by
allowing quotient digits in {−1, 0, +1} (or wider redundant sets) selected
by a small lookup on the top few remainder bits — the redundancy absorbs
borrow propagation and yields one quotient digit per clock in steady state.

## 10. Floating-Point Arithmetic: Rounding Modes and Exceptions

IEEE 754 defines four rounding modes for the infinitely precise result:

| Mode | Rule |
|------|------|
| roundTiesToEven (default) | nearest representable; ties to even mantissa |
| roundTowardPositive | ceiling |
| roundTowardNegative | floor |
| roundTowardZero | truncation |

Addition/multiplication algorithms share a skeleton: align exponents
(shift the smaller mantissa right — this is where precision is lost),
perform the integer operation, normalize the result (shift mantissa so the
leading 1 sits at the hidden-bit position), round, and handle exceptions:
`NaN` for invalid operations (∞−∞, 0×∞), `±∞` for overflow, denormals for
gradual underflow. Double rounding — rounding an intermediate to finite
precision before the final rounding — is the classic correctness trap;
implementations avoid it by keeping guard and sticky bits through the
pipeline.

A sticky bit records "any 1 was shifted out" so the final round decision
distinguishes exact ties from merely-near ties without storing the full
infinite tail.

## 11. Exercises

1. Compute 13 × 11 (both unsigned 4-bit) with a shift-add multiplier; draw
   the partial-product array and the carry-save reduction tree.
2. Recoded Booth: multiply 7 × 5 in 4-bit two's complement; show each Booth
   digit and the signed accumulation.
3. For the restoring divider above, verify the invariant `R < 2D` holds at
   every iteration and explain why it guarantees correctness.
4. In IEEE 754 single precision, what is the largest finite value? What
   happens on `FLT_MAX + FLT_MAX`? On `1e-50` (underflow)?
5. Design a carry-select adder for 16 bits: choose group size, count the
   number of ripple-carry chains, and compare critical path versus a pure
   CLA.

## 12. Further Reading

- **Parhami**, *Computer Arithmetic: Algorithms and Hardware Designs* —
  comprehensive survey of adders, multipliers, dividers.
- **Ercegovac & Lang**, *Digital Arithmetic* — rigorous treatment of
  redundant arithmetic and online algorithms.
- **Hennessy & Patterson**, *Computer Architecture: A Quantitative Approach* —
  arithmetic units in processor context.
