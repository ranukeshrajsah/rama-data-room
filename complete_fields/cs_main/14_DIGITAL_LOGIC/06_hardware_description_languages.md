---
id: "14-06"
title: "Hardware Description Languages: Verilog, SystemVerilog, and VHDL"
domain: "Digital Logic"
subdomain: "HDL"
abstract: "A detailed treatment of hardware description languages: Verilog, SystemVerilog, and VHDL. Covers HDL abstraction levels (behavioral, RTL, gate-level), syntax and semantics, design methodologies, simulation vs. synthesis, and the role of HDLs in modern digital design flow."
keywords: ["HDL", "Verilog", "SystemVerilog", "VHDL", "RTL", "behavioral", "synthesis", "simulation", "digital design"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.10"
sources:
  - "Thomas & Moorby, 'The Verilog Hardware Description Language'"
  - "IEEE 1800-2017 SystemVerilog standard"
  - "IEEE 1076-2008 VHDL standard"
  - "Ciletti, 'Advanced Digital Design with the Verilog HDL'"
evidence_class: "officially_specified"
related: ["14-04", "14-08", "14-11"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/06_hardware_description_languages.md
document_type: document
last_reviewed: 2026-11-25
---

# Hardware Description Languages

## 1. What is an HDL?

A **Hardware Description Language (HDL)** is a language for describing
digital hardware. Unlike software languages, HDLs describe hardware
structure and behavior — they can be simulated, synthesized to gates, and
mapped to silicon.

Major HDLs:

- **Verilog**: most widely used, C-like syntax, IEEE 1364 standard.
- **SystemVerilog**: Verilog + OOP, assertions, verification features.
  IEEE 1800 standard. Superset of Verilog.
- **VHDL**: IEEE 1076 standard, Ada-like syntax, strong typing, used in
  aerospace/defense.

## 2. Abstraction Levels

HDLs operate at multiple abstraction levels:

### Behavioral Level

Describes what the hardware does, not how. Algorithmic or high-level
description.

```verilog
// Behavioral: describes function
always @(posedge clk) begin
    if (reset) count <= 0;
    else count <= count + 1;
end
```

### RTL (Register Transfer Level)

Describes data flow between registers. Synthesis tools can implement RTL
directly.

```verilog
// RTL: explicit register transfers
always @(posedge clk) begin
    reg_a <= reg_b + reg_c;
    reg_d <= reg_e & reg_f;
end
```

### Gate Level

Describes specific gates and connections. Post-synthesis representation.

```verilog
// Gate level: explicit gates
and (out, a, b);
or  (out2, c, d);
```

### Switch Level

Describes transistor-level switches. Rarely used directly.

## 3. Verilog Syntax and Semantics

Key Verilog constructs:

```verilog
module counter (
    input clk,
    input reset,
    output reg [7:0] count
);
    always @(posedge clk) begin
        if (reset)
            count <= 0;
        else
            count <= count + 1;
    end
endmodule
```

Key concepts:

- **module**: hardware block with ports.
- **reg/wire**: register (sequential) vs. wire (combinational).
- **always @(posedge clk)**: sequential logic triggered by clock edge.
- **assign**: continuous assignment for combinational logic.
- **always @(*)**: combinational logic sensitive to all inputs.

## 4. SystemVerilog Extensions

SystemVerilog adds:

- **Object-oriented programming**: classes, interfaces, packages.
- **Assertions**: formal verification (assert, assume, cover).
- **Improved data types**: logic, enum, struct, union.
- **Always blocks**: always_comb, always_ff, always_latch.
- **Interfaces**: bundles of signals.

SystemVerilog is the modern standard for complex designs and verification.

## 5. VHDL

VHDL differs from Verilog:

- **Strong typing**: explicit type declarations.
- **Concurrent statements**: processes run in parallel.
- **Packages**: reusable libraries.
- **Generate statements**: parametric design.

VHDL is common in aerospace, defense, and European industries.

## 6. Simulation vs. Synthesis

### Simulation

HDL simulators (ModelSim, VCS, Xcelium, Icarus Verilog) execute HDL code
to verify correctness. Simulation is 4-state (0,1,X,Z) — X=unknown,
Z=high-impedance.

### Synthesis

Synthesis tools (Synopsys Design Compiler, Cadence Genus, Xilinx Vivado,
Intel Quartus) convert RTL to gate-level netlist optimized for area,
speed, power. Synthesis is 2-state (0,1) — assumes X/Z resolved.

## 7. Design Methodologies

- **RTL design**: write RTL, simulate, synthesize, verify.
- **High-level synthesis (HLS)**: C/C++/SystemC → RTL. Tools: Vivado HLS,
  Catapult, Stratus. Faster design but less control.
- **Assertion-based verification**: SystemVerilog assertions for formal
  verification.
- **UVM**: Universal Verification Methodology for complex verification.

## 9. Worked Example: Verilog Adder Module

```verilog
module add4(input [3:0] a, b, cin,
            output [3:0] sum, cout);
  wire c1, c2, c3;
  assign {cout, sum[0]} = a[0] + b[0] + cin;
  assign {c1, sum[1]} = a[1] + b[1] + c1;  // wait: c1 is carry out
  // Correct version uses explicit carry wires:
endmodule
```

Better with explicit full adders:

```verilog
module full_adder(input a, b, cin, output sum, cout);
  assign sum = a ^ b ^ cin;
  assign cout = (a & b) | (cin & (a ^ b));
endmodule

module add4(input [3:0] a, b, input cin,
            output [3:0] sum, output cout);
  wire c1, c2, c3;
  full_adder fa0(a[0], b[0], cin,  sum[0], c1);
  full_adder fa1(a[1], b[1], c1,   sum[1], c2);
  full_adder fa2(a[2], b[2], c2,   sum[2], c3);
  full_adder fa3(a[3], b[3], c3,   sum[3], cout);
endmodule
```

**Synthesis:** the `assign` statements become gates; `wire` becomes
nets; the module hierarchy may be flattened or preserved depending on
tooling.

## 10. Verilog vs. VHDL: The Great Divide

| Feature | Verilog | VHDL |
|---|---|---|
| Syntax | C-like | Ada-like, verbose |
| Typing | Loose (1-bit reg gotcha) | Strong typing |
| Generics | `parameter`, `localparam` | `generic` |
| Packages | `include` files | `library`, `use` |
| Industry use | ~80% (simulation/synthesis) | ~20% (aerospace/defense) |

**Verilog gotcha:** `reg` is 1-bit by default — `reg [7:0] data`
needed for vectors. `wire` vs. `reg` distinction confuses beginners.

**SystemVerilog** (2005+) adds: classes, interfaces, assertions,
packed structs, `always_ff`/`always_comb` — the modern standard for
new designs.

## 11. Simulation vs. Synthesis

**Simulation** (testbench):

```verilog
module tb;
  reg [3:0] a, b;
  wire [3:0] sum;
  wire cout;
  add4 dut(a, b, 1'b0, sum, cout);

  initial begin
    a = 4'd5; b = 4'd3; #10;
    $display("sum=%d cout=%d", sum, cout);
    a = 4'd15; b = 4'd1; #10;
    $display("sum=%d cout=%d", sum, cout);
    $finish;
  end
endmodule
```

**Synthesis:** converts RTL to gates:

```
iverilog -o sim.vvp add4.v tb.v && vvp sim.vvp
 yosys -p "read_verilog add4.v; synth_xilinx -top add4; write_verilog netlist.v"
```

Synthesis performs: technology mapping (gates→standard cells),
optimization (constant folding, dead code elim), and timing-driven
retiming.

## 12. Assertions and Formal Verification

SystemVerilog assertions (SVA) specify properties:

```systemverilog
assert property (@(posedge clk) req |-> ##[1:3] ack)
  else $error("ack not received");
```

Formal tools (SymbiYosys, JasperGold) prove these hold for all inputs —
exhaustive vs. simulation's sampled coverage.

## 13. Exercises

1. Write a Verilog module for a 4-bit comparator (a > b, a == b, a < b).
   Synthesize mentally — what gates result?
2. Create a testbench for the adder that tests all 256 input
   combinations automatically. How long does simulation take?
3. Convert the traffic light FSM to SystemVerilog with `always_ff` and
   `always_comb`. What's cleaner?
4. A design has a bug: `reg [7:0] data` vs. `reg data` — the latter is
   1-bit. Find and fix the bug in a module that processes bytes.

## 13. SystemVerilog Features for Verification

**Assertions:**

```systemverilog
// Immediate assertion
assert (a + b == c) else $error("add failed");

// Concurrent assertion
assert property (@(posedge clk) req |-> ##[1:3] ack);

// Cover property (for coverage)
cover property (@(posedge clk) state == ERROR);
```

**Interfaces:** bundle signals into reusable modules:

```systemverilog
interface bus_if;
  logic [7:0] data;
  logic valid, ready;
  modport master(output data, valid, input ready);
  modport slave(input data, valid, output ready);
endinterface
```

**Classes:** object-oriented testbench components:

```systemverilog
class transaction;
  rand bit [7:0] data;
  rand bit [3:0] addr;
  constraint valid_addr { addr inside {[0:15]}; }
endclass
```

## 14. UVM Methodology

Universal Verification Methodology — industry-standard testbench:

```
Testbench hierarchy:
  uvm_test → uvm_env → agents → drivers/monitors/sequencers → DUT
```

**Key components:**
- **Driver:** sends transactions to DUT.
- **Monitor:** observes DUT outputs, creates transactions.
- **Sequencer:** arbitrates between multiple drivers.
- **Scoreboard:** compares expected vs. actual.
- **Coverage:** tracks functional coverage.

**Constrained random:** generates random transactions satisfying
constraints — explores input space efficiently.

## 15. Synthesis vs. Simulation Gotchas

**Simulation-only constructs:**
- `initial`, `always @(*)` with delays — not synthesizable.
- `reg` vs. `wire` confusion — `reg` in always blocks, `wire` for
  continuous assign.
- Unsized literals — `4'b1010` not `1010` (which is 32-bit).

**Synthesis surprises:**
- `always @(a or b)` may not include all signals — use `always @(*)`.
- Latches inferred from incomplete if/else — add `else` or use
  `always_comb`.
- Multiple drivers on same signal — synthesis error or undefined.

## 16. Exercises (continued)

5. Write a SystemVerilog assertion for a handshake protocol: req must
   be followed by ack within 3 cycles.
6. Create a UVM agent for an I2C master: driver, monitor, sequencer,
   scoreboard.
7. A design has a latch inferred unexpectedly. Find and fix the bug.
8. Constrained random generates 1M transactions in 1 hour. How many
   would you need to hit 99% coverage?

## 19. HDL Simulation and Testbenches

**Testbench structure:**

```verilog
module tb;
  reg clk, rst;
  reg [7:0] din;
  wire [7:0] dout;

  // DUT instantiation
  my_module dut(.clk(clk), .rst(rst), .din(din), .dout(dout));

  // Clock generation
  initial clk = 0;
  always #5 clk = ~clk;  // 100 MHz

  // Stimulus
  initial begin
    rst = 1; din = 0;
    #20 rst = 0;
    din = 8'hFF; #10;
    din = 8'h00; #10;
    $finish;
  end

  // Monitoring
  always @(posedge clk) $display("t=%0t din=%h dout=%h", $time, din, dout);
endmodule
```

**Assertions:** check properties during simulation:

```verilog
assert property (@(posedge clk) req |-> ##[1:3] ack)
  else $error("ack not received");
```

## 20. Synthesis vs. Simulation Gotchas

**Simulation-only constructs:**
- `initial`, `always @(*)` with delays — not synthesizable.
- `reg` vs. `wire` confusion — `reg` in always blocks, `wire` for
  continuous assign.
- Unsized literals — `4'b1010` not `1010` (which is 32-bit).

**Synthesis surprises:**
- `always @(a or b)` may not include all signals — use `always @(*)`.
- Latches inferred from incomplete if/else — add `else` or use
  `always_comb`.
- Multiple drivers on same signal — synthesis error or undefined.

## 21. Exercises (continued)

17. Write a testbench for a 4-bit counter: verify count sequence,
    reset behavior, and terminal count.
18. A design has a latch inferred unexpectedly. Find and fix the bug.
19. Constrained random generates 1M transactions in 1 hour. How many
    would you need to hit 99% coverage?
20. Compare Verilog and VHDL for a FIFO design: which is more verbose?
    Which is more common in industry?

## 22. UVM Methodology for Complex Designs

**UVM hierarchy:**

```
uvm_test → uvm_env → agents → drivers/monitors/sequencers → DUT
```

**Key components:**
- **Driver:** sends transactions to DUT.
- **Monitor:** observes DUT outputs, creates transactions.
- **Sequencer:** arbitrates between multiple drivers.
- **Scoreboard:** compares expected vs. actual.
- **Coverage:** tracks functional coverage.

**Constrained random:** generates random transactions satisfying
constraints — explores input space efficiently.

## 23. SystemVerilog Assertions in Practice

```systemverilog
// Immediate assertion
assert (a + b == c) else $error("add failed");

// Concurrent assertion
assert property (@(posedge clk) req |-> ##[1:3] ack);

// Cover property (for coverage)
cover property (@(posedge clk) state == ERROR);
```

**Assertion types:**
- **Immediate:** checked once during simulation.
- **Concurrent:** checked every clock cycle.
- **Cover:** track coverage, not correctness.
- **Assume:** constrain inputs for formal verification.

## 24. Exercises (continued)

21. Write a SystemVerilog assertion for a handshake protocol: req must
    be followed by ack within 3 cycles.
22. Create a UVM agent for an I2C master: driver, monitor, sequencer,
    scoreboard.
23. A design has a latch inferred unexpectedly. Find and fix the bug.
24. Constrained random generates 1M transactions in 1 hour. How many
    would you need to hit 99% coverage?

## 25. SystemVerilog for Modern Design

**Interfaces:** bundle signals into reusable modules:

```systemverilog
interface bus_if;
  logic [7:0] data;
  logic valid, ready;
  modport master(output data, valid, input ready);
  modport slave(input data, valid, output ready);
endinterface
```

**Classes:** object-oriented testbench components:

```systemverilog
class transaction;
  rand bit [7:0] data;
  rand bit [3:0] addr;
  constraint valid_addr { addr inside {[0:15]}; }
endclass
```

**Assertions:** check properties during simulation:

```systemverilog
assert property (@(posedge clk) req |-> ##[1:3] ack)
  else $error("ack not received");
```

## 26. Synthesis vs. Simulation Gotchas

**Simulation-only constructs:**
- `initial`, `always @(*)` with delays — not synthesizable.
- `reg` vs. `wire` confusion — `reg` in always blocks, `wire` for
  continuous assign.
- Unsized literals — `4'b1010` not `1010` (which is 32-bit).

**Synthesis surprises:**
- `always @(a or b)` may not include all signals — use `always @(*)`.
- Latches inferred from incomplete if/else — add `else` or use
  `always_comb`.
- Multiple drivers on same signal — synthesis error or undefined.

## 27. Exercises (continued)

25. Write a SystemVerilog assertion for a handshake protocol: req must
    be followed by ack within 3 cycles.
26. Create a UVM agent for an I2C master: driver, monitor, sequencer,
    scoreboard.
27. A design has a latch inferred unexpectedly. Find and fix the bug.
28. Constrained random generates 1M transactions in 1 hour. How many
    would you need to hit 99% coverage?

## 28. Coverage-Driven Verification Methodology

**Coverage metrics:**
- **Line coverage:** every line executed.
- **Branch coverage:** every if/else path taken.
- **Toggle coverage:** every signal toggles 0→1 and 1→0.
- **FSM coverage:** every state visited, every transition taken.
- **Assertion coverage:** every assertion exercised.

**Coverage-driven flow:**
1. Run random tests, collect coverage.
2. Identify uncovered areas.
3. Bias random generation toward uncovered areas.
4. Repeat until coverage target met (e.g., 95%+).

## 29. Formal Verification Methods

**Model checking:** exhaustively explore all states — proves properties
hold for all inputs. Limited by state-space explosion.

**Theorem proving:** mathematical proof — most powerful, least
scalable.

**Symbolic simulation:** simulate with symbolic inputs — finds input
combinations that violate properties.

**Equivalence checking:** prove two designs are functionally identical
(e.g., RTL vs. gate-level netlist after synthesis).

## 30. Exercises (continued)

29. Write a SystemVerilog assertion for a handshake protocol: req must
    be followed by ack within 3 cycles.
30. Create a UVM agent for an I2C master: driver, monitor, sequencer,
    scoreboard.
31. A design has a latch inferred unexpectedly. Find and fix the bug.
32. Constrained random generates 1M transactions in 1 hour. How many
    would you need to hit 99% coverage?

## 32. UVM Methodology for Complex Designs

**UVM hierarchy:**

```
uvm_test → uvm_env → agents → drivers/monitors/sequencers → DUT
```

**Key components:**
- **Driver:** sends transactions to DUT.
- **Monitor:** observes DUT outputs, creates transactions.
- **Sequencer:** arbitrates between multiple drivers.
- **Scoreboard:** compares expected vs. actual.
- **Coverage:** tracks functional coverage.

**Constrained random:** generates random transactions satisfying
constraints — explores input space efficiently.

## 33. SystemVerilog Assertions in Practice

```systemverilog
// Immediate assertion
assert (a + b == c) else $error("add failed");

// Concurrent assertion
assert property (@(posedge clk) req |-> ##[1:3] ack);

// Cover property (for coverage)
cover property (@(posedge clk) state == ERROR);
```

**Assertion types:**
- **Immediate:** checked once during simulation.
- **Concurrent:** checked every clock cycle.
- **Cover:** track coverage, not correctness.
- **Assume:** constrain inputs for formal verification.

## 34. Exercises (continued)

37. Write a SystemVerilog assertion for a handshake protocol: req must
    be followed by ack within 3 cycles.
38. Create a UVM agent for an I2C master: driver, monitor, sequencer,
    scoreboard.
39. A design has a latch inferred unexpectedly. Find and fix the bug.
40. Constrained random generates 1M transactions in 1 hour. How many
    would you need to hit 99% coverage?

## 8. Summary

- HDLs describe hardware: Verilog, SystemVerilog, VHDL.
- Abstraction levels: behavioral, RTL, gate-level, switch-level.
- Verilog: C-like, most widely used; SystemVerilog adds OOP + assertions.
- VHDL: Ada-like, strong typing, aerospace/defense.
- Simulation: 4-state, verifies correctness; Synthesis: RTL → gates.
- Methodologies: RTL, HLS, assertion-based, UVM.

## 9. Same Design in Two HDLs: A 4-bit Counter

The canonical first example shows how HDL choice changes style but not the
underlying hardware.

**Verilog (RTL):**

```verilog
module counter4 (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       en,
    output reg  [3:0] count,
    output wire       overflow
);
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)        count <= 4'd0;
        else if (en)       count <= count + 4'd1;
    end
    assign overflow = (count == 4'hF) && en;
endmodule
```

**VHDL (RTL):**

```vhdl
entity counter4 is
    port (clk, rst_n, en : in  std_logic;
          count         : out std_logic_vector(3 downto 0);
          overflow      : out std_logic);
end entity;

architecture rtl of counter4 is
    signal cnt : unsigned(3 downto 0) := (others => '0');
begin
    process(clk, rst_n)
    begin
        if rst_n = '0' then cnt <= (others => '0');
        elsif rising_edge(clk) and en = '1' then
            cnt <= cnt + 1;
        end if;
    end process;
    count    <= std_logic_vector(cnt);
    overflow <= '1' when (cnt = 15) and en = '1' else '0';
end architecture;
```

Notes on the differences:

- Verilog uses `reg`/`wire` (or `logic` in SystemVerilog) and non-blocking
  `<=` for sequential assignment; VHDL uses `signal` and processes.
- VHDL is strongly typed (`unsigned`, `std_logic_vector`) and case-sensitive
  about libraries (`ieee.numeric_std`); Verilog is loosely typed but has
  stricter simulation semantics historically.
- Both synthesize to the same hardware: a 4-bit register plus enable and
  overflow decode. The choice is organizational (team skill, toolchain,
  industry domain) rather than technical for most designs.

## 10. Key Semantic Differences That Matter

| Feature | Verilog / SystemVerilog | VHDL |
|---------|------------------------|------|
| Typing | loose (1-bit reg gotchas) | strong, explicit types |
| Numeric ops | `+` works on vectors, quirks with signedness | requires `numeric_std` packages |
| Case sensitivity | case-insensitive keywords, case-sensitive identifiers | fully case-insensitive (IEEE standard) |
| Assertions | `assert property` / SVA | `assert` in PSL or VHDL-2008 |
| Typical domains | ASIC/FPGA commercial, most open source | aerospace, defense, European industry |

Two classic Verilog pitfalls worth memorizing:

1. **Unsized literals in comparisons**: `if (x == 4'bx)` — comparing a 4-bit
   vector to an unsized literal can silently truncate or mis-sign-extend.
   Always size literals or use constants.
2. **`always @(*)` vs `always_latch`**: an incomplete sensitivity list or
   incomplete if/else can infer unintended latches. SystemVerilog's
   `always_comb`/`always_ff`/`always_latch` keywords and
   `default_nettype none` eliminate entire classes of bugs.

## 11. Simulation vs. Synthesis: A Concrete Example

```verilog
always @(posedge clk)
    q <= d;          // synthesizes to a flip-flop
```

```verilog
initial begin
    clk = 0;
    forever #5 clk = ~clk;   // testbench clock — ignored by synthesis
end
```

Synthesis tools ignore `initial`/`#` delays and produce flip-flops only for
clocked assignments; simulation tools execute both. This dual semantics is why
verification engineers write self-checking testbenches with scoreboards and
why assertion languages (SVA, PSL) exist: they express *intent* in a form both
the simulator and formal tools can consume.

## 12. Exercises

1. Write a Verilog module implementing a Mealy sequence detector for `101`
   with overlapping matches; identify which lines are synthesizable and
   which would be testbench-only.
2. Translate the counter above into a 2-bit Gray-code counter in both
   Verilog and VHDL; discuss why Gray coding helps.
3. Explain why `always @(a or b)` is legal but dangerous Verilog, and how
   `always_comb` fixes it.
4. A design contains `reg [7:0] x; initial x = 8'hA5;`. What hardware does
   this produce? What if the assignment were `x <= 8'hA5` in a clocked block?
5. Compare the verification story: how would you write an assertion that a
   FIFO never overflows, in SVA? Sketch the `assert property` form.

## 13. Further Reading

- **Thomas & Moorby**, *The Verilog Hardware Description Language* —
  definitive Verilog reference.
- **SystemVerilog LRM (IEEE 1800)** and **VHDL LRM (IEEE 1076)** — standards
  documents; dense but authoritative.
- **Ciletti**, *Advanced Digital Design with the Verilog HDL* — design
  methodology and verification with SystemVerilog.
