---
id: "13-08"
title: "Arithmetic Logic Units and Register Files: Datapath Fundamentals"
domain: "Computer Architecture"
subdomain: "Microarchitecture"
abstract: "A detailed treatment of the ALU (Arithmetic Logic Unit) and register file — the core datapath components. Covers ALU operations (arithmetic, logic, shifts, comparisons), flag generation, carry-lookahead adders, multiplier/divider design, barrel shifters, register file organization (multi-port, banking), bypass networks, and the timing constraints that shape these units."
keywords: ["ALU", "register file", "adder", "carry-lookahead", "multiplier", "barrel shifter", "flags", "datapath"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.7"
sources:
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "Patterson & Hennessy, Computer Organization and Design"
  - "Ciletti, Advanced Digital Design"
evidence_class: "widely_accepted_practice"
related: ["13-05", "13-11"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/08_alu_and_register_files.md
document_type: document
last_reviewed: 2026-12-01
---

# Arithmetic Logic Units and Register Files

## 1. The ALU: Core Datapath Unit

The **Arithmetic Logic Unit (ALU)** performs the data manipulation operations
specified by instructions: arithmetic (add, subtract, multiply, divide),
logic (AND, OR, XOR, NOT), shifts/rotates, and comparisons. The ALU is the
workhorse of the datapath — most instructions either use it directly or use
its result for address computation, branching, or flag generation.

ALUs are typically **combinational** (no internal state, output depends only
on current inputs) or **sequential** (multi-cycle for complex operations like
division). Modern ALUs handle multiple operations in a single cycle for
simple operations; complex operations (multiply, divide) may take multiple
cycles or use dedicated units.

## 2. ALU Operations

### Arithmetic

- **Addition**: the most fundamental ALU operation. Implemented as a
  **ripple-carry adder** (simple, O(n) delay) or **carry-lookahead adder**
  (CLA, O(log n) delay, more complex). Modern ALUs use prefix adders
  (Kogge-Stone, Brent-Kung) for fast carry computation.
- **Subtraction**: implemented as addition with inverted operand and carry-in
  (two's complement negation). The same adder hardware handles both.
- **Multiplication**: more complex. Options: shift-and-add (slow, O(n) cycles),
  array multiplier (parallel, O(1) cycle but large), Booth's algorithm
  (reduces partial products), Wallace tree (fast parallel reduction). Modern
  ALUs have dedicated multiplier units separate from the main ALU.
- **Division**: the most complex ALU operation. Options: restoring division,
  non-restoring division, SRT division (redundant digit set, fast), or
  lookup-table-assisted methods. Division is typically multi-cycle and often
  not pipelined (or deeply pipelined with long latency).

### Logic Operations

- **AND, OR, XOR, NOT**: bitwise operations, trivially implemented as
  combinational gates. Also used for masking, bit testing, and Boolean
  logic.
- **Comparisons**: equality (XNOR + reduction), less-than (subtract and
  check sign/borrow), unsigned vs. signed variants.

### Shifts and Rotates

- **Logical shift**: shift in zeros (left) or zeros (right).
- **Arithmetic shift**: shift right preserving sign bit (for signed division
  by powers of 2).
- **Rotate**: circular shift, bits wrap around.
- **Barrel shifter**: shifts by arbitrary amount in one cycle using a
  log(n)-stage network of multiplexers. Essential for variable shifts.

## 3. Flag Generation

ALUs typically generate **condition codes** (flags) that record operation
results:

- **Zero flag (ZF)**: result is zero.
- **Sign flag (SF)**: result is negative (MSB set).
- **Carry flag (CF)**: unsigned overflow (carry out of MSB).
- **Overflow flag (OF)**: signed overflow (result doesn't fit in n bits).
- **Auxiliary carry** (x86): carry from bit 3 to bit 4 (for BCD).

Flags are set by ALU operations and consumed by conditional branches,
conditional moves, and multi-precision arithmetic. Flag generation adds
complexity: overflow detection requires comparing sign bits of operands and
result; carry requires propagating carry through the adder.

## 4. Carry-Lookahead Adders

The **ripple-carry adder** is simple but slow: carry propagates bit-by-bit,
O(n) delay for n-bit addition. **Carry-lookahead adders (CLA)** compute carry
for all bits in parallel using generate/propagate logic, achieving O(log n)
delay.

For a 64-bit adder:
- Ripple-carry: ~64 gate delays.
- Kogge-Stone CLA: ~6-8 gate delays (log2(64) = 6 levels).
- Brent-Kung CLA: ~12 gate delays (more area-efficient than Kogge-Stone).

Modern ALUs use prefix adders (Kogge-Stone, Brent-Kung, or hybrids) for fast
carry computation. The choice balances speed, area, and power.

## 5. Multiplier Design

Multipliers are more complex than adders. Options:

- **Shift-and-add**: iteratively shift and add partial products. Simple but
  O(n) cycles for n-bit operands.
- **Array multiplier**: parallel computation of all partial products, then
  reduce via carry-save adders. O(1) cycle latency but O(n²) area.
- **Booth's algorithm**: recodes multiplier to reduce partial products by
  half. Common in hardware multipliers.
- **Wallace tree**: fast parallel reduction of partial products using
  carry-save adders. Used in high-performance multipliers.
- **Karatsuba/Toom-Cook**: sub-quadratic algorithms for very large
  multiplications (used in bignum libraries, not typical CPU multipliers).

Modern CPU multipliers are typically 3-5 cycle latency, fully pipelined,
supporting 32×32→64 or 64×64→128 multiplication.

## 6. Divider Design

Dividers are the most complex and slowest ALU operations:

- **Restoring division**: simple, O(n) cycles, one quotient bit per cycle.
- **Non-restoring division**: similar, slightly faster, no restore step.
- **SRT division**: redundant quotient digit set allows 2+ bits per cycle;
  requires quotient digit selection logic. Used in high-performance FPUs.
- **Lookup-table-assisted**: precomputed reciprocals for initial guess,
  Newton-Raphson iteration for refinement. Used in floating-point division.

Division is typically not pipelined or deeply pipelined due to complexity;
modern CPUs have dedicated divider units separate from the main ALU, with
long latency (20-40+ cycles for integer division, more for floating-point).

## 7. Barrel Shifters

Variable shifts require barrel shifters — log(n)-stage networks of
multiplexers that shift by arbitrary amounts in one cycle. For a 64-bit
shifter, 6 stages (log2(64)) each handle one bit of shift amount. Barrel
shifters are area-intensive but essential for variable shifts, rotates, and
bit-field extraction.

## 8. Register Files

The **register file** stores architectural registers and provides fast access
for the pipeline:

- **Multi-port**: needs multiple read ports (for ID stage to read 2-3 source
  registers) and write ports (for WB stage). Typical: 2R+1W or 3R+1W.
- **Banked**: large register files (physical registers for OOO) are divided
  into banks to reduce access time and power. Banks are accessed in parallel
  if ports allow, serialized if not.
- **Physical vs. architectural**: OOO processors have large physical register
  files (100-200+ registers) with renaming; architectural registers are a
  subset viewed through the rename table.
- **Bypass networks**: forwarding paths connect ALU outputs directly to ALU
  inputs, bypassing the register file for dependent instructions. Reduces
  load-use penalty from 2 cycles to 1.

## 9. Timing Constraints

ALU and register file design is constrained by clock frequency:

- **Critical path**: the longest combinational path determines max clock
  frequency. For ALUs, this is typically the carry-propagation path (adder)
  or the shift amount decoding (barrel shifter).
- **Register file access**: must complete within one cycle; large register
  files may need multiple cycles or banking.
- **Bypass delay**: forwarding paths add delay; must meet timing for the next
  cycle's EX stage.

## 11. Worked Example: ALU Timing for a 64-bit Add

A 64-bit ripple-carry adder has carry-propagation delay ≈ 64 × t_carry.
At t_carry ≈ 30 ps (illustrative 5nm-class), that's ~1.9 ns — too slow
for a 3 GHz (0.33 ns) cycle. Solutions:

**Carry-lookahead (CLA):** compute group carries in parallel.

```
64 bits = 4 groups of 16
Each 16-bit group: internal CLA (4-bit blocks + second level)
Group generate/propagate -> 2-bit group CLA -> final carries
Delay ≈ 3 levels of lookahead ≈ 5-6 gate delays ≈ 0.2 ns
```

**Kogge-Stone (parallel prefix):** log2(64)=6 stages of generate/
propagate — fastest but most wiring (O(n log n) area). Used in the
critical ALU path of high-frequency cores.

**Han-Carlson / Brent-Kung:** fewer levels, less wiring — the practical
middle ground. Most commercial 64-bit adders use a Brent-Kung or
hybrid prefix network; the choice is an area/speed/power trade-off.

**Timing diagram (conceptual):**

```
Cycle:    |----0.33ns----|
clk __|‾‾‾|___|‾‾‾|___|‾‾‾|
A,B setup -> [CLA tree: G/P gen -> prefix -> sum xor] -> result valid
                    ~0.15-0.25ns   -> slack for register overhead
```

A modern core runs multiple ALUs (2–4 integer pipes) plus dedicated
shifters, multipliers, and a divider — each with its own timing budget.

## 12. The Register File: Ports, Banking, and Bypass

A 32-entry × 64-bit architectural register file is built from flip-flops
or SRAM cells with multiple ports:

- **Ports:** each read port is a decoder + mux tree; each write port a
decoded write-enable. A typical OOO core's *physical* register file has
~8–12 read ports and ~6–8 write ports to feed wide issue.
- **Banking/conflicts:** if two instructions need the same port
  simultaneously, one stalls — register-file port pressure is a real
  bottleneck on 6–8-wide cores.
- **Bypass networks:** ALU results forward to dependent instructions
  without waiting for WB (13-05 §10). The forwarding mux adds delay to
  the ALU input path — a timing trade-off between forwarding levels
  (EX/MEM vs. MEM/WB) and cycle time.

**Area estimate (illustrative):** 400 physical regs × 64 bits = 25,600
FF bits ≈ 25k flip-flops ≈ ~0.1–0.2 mm² in a modern process — small
compared to the ROB/scheduler, which is why wide cores can afford big
RFs.

## 13. Shift, Multiply, Divide — The Long Poles

Not all ALU ops are equal:

- **Shift/rotate:** barrel shifter = log2(64)=6 levels of 2:1 muxes ≈
  ~6 gate delays — fast, parallel with add.
- **Multiply:** 64×64→128 multiplier is ~O(n²) partial products reduced
  by a carry-save adder tree (Dadda/Wallace). ~3–4 ns for a single-cycle
  64-bit multiply — often split into 2–3 pipeline stages on wide cores.
- **Divide:** iterative (non-restoring or SRT radix-16) — 20–90 cycles
  for 64-bit. Dedicated divider hardware sits off the critical path;
  OOO cores let other work proceed, in-order cores stall. Division is
  the classic example of why OOO execution matters.
- **Floating-point:** separate FPU pipes (13-11); FMA is the workhorse
  of scientific/HPC and increasingly of general code via auto-vector-
  ization.

## 14. Flags and Condition Codes

x86's EFLAGS (CF, ZF, SF, OF, PF, AF) and ARM's NZCV are status registers
written by ALU ops and read by branches. Microarchitecturally:

- They create a **serialization point** — a flag-writing instruction
  must complete before a flag-reading branch can resolve, extending
  the effective dependency chain.
- Modern cores **renamed flags** like registers (each flag write gets
  a physical tag) to avoid false dependencies — but the branch still
  waits for the flag value, so the dependency is real, not false.
- RISC-V dropped flags entirely: branches compare registers directly
  (`beq rs1, rs2, offset`), eliminating the flags register and its
  timing path — a small but real simplification.

## 15. Exercises

1. Design a 32-bit carry-lookahead adder: draw the generate/propagate
   logic for a 4-bit group and the group-CLA. Estimate gate delays.
2. A 6-wide core needs 3 ALU ops/cycle average but has 4 ALU pipes.
   If each ALU is 0.15 ns and the RF read+write adds 0.1 ns, what's
   the minimum cycle time? What happens if a `div` occupies one pipe
   for 40 cycles?
3. Compare flags-based vs. direct-compare branching for `a < b`:
   x86 needs `cmp` (writes flags) + `jl` (reads flags) = 2 uops, 1
   false-dependency-free but flag-serialized; RISC-V `blt` = 1 uop.
   Quantify the uop-bandwidth saving at 6-wide issue.
4. A barrel shifter for 64-bit rotate needs 6 mux levels. If each mux
   is 20 ps, total ~120 ps — fits in a 0.33 ns cycle with room for the
   ALU. Now add a 64-bit barrel *shifter with byte-reverse* (for
   bswap+shift patterns). Does it still fit? Where would you pipeline it?

## 25. Flags and Condition Codes in Detail

x86's EFLAGS register has 6 status flags: CF (carry), PF (parity), AF
(auxiliary carry), ZF (zero), SF (sign), OF (overflow). ARM's NZCV has
4: N (negative), Z (zero), C (carry), V (overflow). RISC-V dropped
flags entirely — branches compare registers directly.

**Microarchitectural impact:**

- **Dependency chain:** a flag-writing ALU op must complete before a
  flag-reading branch can resolve — extends the critical path.
- **Renaming:** modern cores rename flags like registers — each flag
  write gets a physical tag, avoiding false dependencies between
  unrelated flag writers.
- **Partial flag updates:** x86 instructions may update only some flags
  — the core must track which flags are valid ("flag merge" logic).
- **Serialization:** flag-writing ops create ordering points — the
  front end can't freely reorder across them without care.

**Why RISC-V dropped flags:** simpler decode, no hidden state, no flag
merge logic, branches are self-contained (`beq rs1, rs2, offset`).
The cost: `slt`/`sltu` instructions needed for comparisons — one extra
instruction per conditional, but no flag register overhead.

## 26. Multiply, Divide, and Special Function Units

Not all ALU ops are equal:

- **Shift/rotate:** barrel shifter = log2(64)=6 mux levels ≈ 6 gate
  delays — fast, parallel with add.
- **Multiply:** 64×64→128 multiplier is ~O(n²) partial products reduced
  by carry-save adder tree — ~3–4 ns for single-cycle, pipelined 2–3
  stages on wide cores.
- **Divide:** iterative (non-restoring or SRT radix-16) — 20–90 cycles
  for 64-bit. Dedicated divider sits off critical path; OOO cores let
  other work proceed.
- **FPU:** separate pipes for FP add/mul/div/sqrt — FMA is workhorse.
- **SFU (special function unit):** transcendental functions (sin, exp,
  rcp, rsqrt) — used in graphics, scientific computing. GPUs have
  dedicated SFUs; CPUs use software libraries or approximations.

## 27. Exercises (continued)

25. x86 `cmp`+`jl` = 2 uops, flag-serialized. RISC-V `blt` = 1 uop.
    At 6-wide issue, what's the uop-bandwidth saving?
26. A barrel shifter for 64-bit rotate needs 6 mux levels. If each mux
    is 20ps, total ~120ps — fits in 0.33ns cycle? What if you add
    byte-reverse?
27. Flags renaming: why does it help? What problems remain (partial
    updates, serialization)?
28. Divide is 40 cycles on a dedicated unit. On a 4-wide OOO core,
    can other work proceed during division? What's the bottleneck?

## 28. Timing Analysis: From Gates to Clock Period

The critical path determines maximum clock frequency:

```
T_clk ≥ t_clk-to-q + t_comb + t_setup + t_skew + t_uncertainty
```

**Components:**
- `t_clk-to-q`: FF clock-to-output delay (~30–80ps).
- `t_comb`: combinational logic delay (varies by path).
- `t_setup`: FF setup time (~20–50ps).
- `t_skew`: clock skew between FFs (~10–50ps).
- `t_uncertainty`: process/voltage/temperature variation (~10–20%).

**Example:** a path with t_comb=150ps, t_clk-to-q=50ps, t_setup=30ps,
t_skew=20ps, uncertainty=20ps → T_clk ≥ 270ps → max ~3.7 GHz.

## 29. Register File Design: Ports and Banking

A register file with R read ports and W write ports:

- **Decoder:** each write port has a decoder (log2(n) → n one-hot).
- **Bit cells:** flip-flops or SRAM cells, one per bit.
- **Read ports:** each read port is a mux tree selecting the addressed
  register's bits.
- **Write ports:** each write port has write-enable per register.

**Port count trade-off:**
- 2R1W: standard for `add rd, rs1, rs2` (2 reads, 1 write).
- 3R1W: needed for `add rd, rs1, rs2` + immediate or memory operand.
- 4R2W: needed for dual-issue or complex instructions.

More ports = more area, more power, more read/write delay — but enables
wider issue.

## 30. Exercises (continued)

29. A register file has 32 registers, 4R2W ports. Each read port is a
    5:1 mux tree (~3 gate delays). Write port has decoder + FF enable.
    Estimate area vs. 2R1W.
30. Critical path: t_clk-to-q=50ps, t_comb=180ps, t_setup=25ps,
    t_skew=15ps, uncertainty=20ps. Max frequency?
31. A barrel shifter for 64-bit rotate needs 6 mux levels. If each mux
    is 20ps, total ~120ps. Fits in 0.33ns cycle? What if you add
    byte-reverse?
32. Flags renaming: why does it help? What problems remain?

## 28. Timing Analysis: From Gates to Clock Period

The critical path determines maximum clock frequency:

```
T_clk ≥ t_clk-to-q + t_comb + t_setup + t_skew + t_uncertainty
```

**Components:**
- `t_clk-to-q`: FF clock-to-output delay (~30–80ps).
- `t_comb`: combinational logic delay (varies by path).
- `t_setup`: FF setup time (~20–50ps).
- `t_skew`: clock skew between FFs (~10–50ps).
- `t_uncertainty`: process/voltage/temperature variation (~10–20%).

**Example:** a path with t_comb=150ps, t_clk-to-q=50ps, t_setup=30ps,
t_skew=20ps, uncertainty=20ps → T_clk ≥ 270ps → max ~3.7 GHz.

## 29. Register File Design: Ports and Banking

A register file with R read ports and W write ports:

- **Decoder:** each write port has a decoder (log2(n) → n one-hot).
- **Bit cells:** flip-flops or SRAM cells, one per bit.
- **Read ports:** each read port is a mux tree selecting the addressed
  register's bits.
- **Write ports:** each write port has write-enable per register.

**Port count trade-off:**
- 2R1W: standard for `add rd, rs1, rs2` (2 reads, 1 write).
- 3R1W: needed for `add rd, rs1, rs2` + immediate or memory operand.
- 4R2W: needed for dual-issue or complex instructions.

More ports = more area, more power, more read/write delay — but enables
wider issue.

## 30. Exercises (continued)

29. A register file has 32 registers, 4R2W ports. Each read port is a
    5:1 mux tree (~3 gate delays). Write port has decoder + FF enable.
    Estimate area vs. 2R1W.
30. Critical path: t_clk-to-q=50ps, t_comb=180ps, t_setup=25ps,
    t_skew=15ps, uncertainty=20ps. Max frequency?
31. A barrel shifter for 64-bit rotate needs 6 mux levels. If each mux
    is 20ps, total ~120ps. Fits in 0.33ns cycle? What if you add
    byte-reverse?
32. Flags renaming: why does it help? What problems remain?

## 32. ALU Variants: Beyond Basic Arithmetic

**Saturation arithmetic:** clamp result to max/min instead of wrapping —
used in DSPs and graphics (e.g., `paddusb` in MMX/SSE).

**Carry-less multiply:** GF(2) polynomial multiplication — used in CRC,
cryptography (AES, GHASH). x86 `pclmulqdq`, ARM `vmull.p64`.

**Population count / leading zeros:** `popcnt`, `lzcnt`, `tzcnt` —
used in bit manipulation, compression, cryptography. Hardware
accelerated on modern ISAs.

**Bitfield operations:** extract/insert bit fields — used in packed
structs, flags registers. ARM `ubfx`/`bfi`, x86 `shld`/`shrd`.

## 33. Exercises (continued)

33. Compare saturation vs. wrapping arithmetic for `a + b` where
    a=250, b=10 (8-bit). Which is more useful for image processing?
34. Carry-less multiply: compute `0x57 * 0x83` in GF(2^8). What's the
    polynomial reduction?
35. Population count: how many hardware gates does a 64-bit popcnt
    need? Why is it faster than software loop?
36. Bitfield extract: `ubfx w0, w1, #8, #4` — what's the operation?
    Compare to x86 equivalent.

## 10. Summary

- ALU performs arithmetic, logic, shifts, comparisons; generates flags.
- Adders: ripple-carry (simple, slow) vs. carry-lookahead (fast, complex).
- Multipliers: shift-and-add to Wallace tree; 3-5 cycle latency typical.
- Dividers: most complex, longest latency, often separate unit.
- Barrel shifters enable variable shifts in one cycle.
- Register files: multi-port, banked, physical vs. architectural, bypass
  networks for forwarding.
- Timing constraints shape design: carry propagation, register access, bypass
  delay.
