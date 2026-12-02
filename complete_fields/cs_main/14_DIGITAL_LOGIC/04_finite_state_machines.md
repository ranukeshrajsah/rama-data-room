---
id: "14-04"
title: "Finite State Machines: Design, Implementation, and Applications"
domain: "Digital Logic"
subdomain: "Sequential Logic"
abstract: "A detailed treatment of finite state machines (FSMs): the model for sequential circuits with finite states. Covers Moore and Mealy machines, state diagrams, state tables, state minimization, FSM design flow, and applications in control logic, protocol handling, and processor design."
keywords: ["FSM", "finite state machine", "Moore", "Mealy", "state diagram", "state table", "sequential", "control logic"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.10"
sources:
  - "Mano & Kime, Logic and Computer Design Fundamentals"
  - "Katz, Contemporary Logic Design"
  - "Hopcroft, Motwani, Ullman, 'Introduction to Automata Theory'"
evidence_class: "mathematically_proven"
related: ["14-03", "14-05"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/14_DIGITAL_LOGIC/04_finite_state_machines.md
document_type: document
last_reviewed: 2026-11-25
---

# Finite State Machines

## 1. FSM Concept

A **Finite State Machine (FSM)** is a sequential circuit with a finite
number of states. It transitions between states based on inputs and produces
outputs. FSMs model control logic, protocols, and sequential behavior.

FSM = (States, Inputs, Outputs, Transition Function, Output Function,
Initial State)

## 2. Moore vs. Mealy Machines

### Moore Machine

Outputs depend only on current state (not inputs). Output changes only on
state transition.

```
Output = f(State)
Next State = g(State, Inputs)
```

Advantages: simpler output logic, synchronous outputs. Disadvantage: may
need more states (output delayed by one cycle).

### Mealy Machine

Outputs depend on current state AND current inputs. Output can change
immediately when input changes.

```
Output = f(State, Inputs)
Next State = g(State, Inputs)
```

Advantages: fewer states needed, faster response. Disadvantage: output
logic more complex, asynchronous outputs may glitch.

## 3. FSM Representation

### State Diagram

Graphical: circles = states, arrows = transitions, labels = inputs/outputs.

```
      input A          input B
  ┌───────┐      ┌───────┐
  │State1 │─────→│State2 │
  │ out=0 │      │ out=1 │
  └───┬───┘      └───┬───┘
      │              │
      │ input C      │ input C
      ↓              ↓
  ┌───────┐      ┌───────┐
  │State3 │←─────│State4 │
  │ out=0 │      │ out=1 │
  └───────┘      └───────┘
```

### State Table

Tabular: rows = current state, columns = inputs, entries = next state +
output.

| Current State | Input A | Input B | Input C |
|---|---|---|---|
| State1 | State2/0 | State1/0 | State3/0 |
| State2 | State1/1 | State2/1 | State4/1 |
| ... | ... | ... | ... |

## 4. FSM Design Flow

1. **Specification**: describe behavior (word problem, timing diagram).
2. **State diagram**: identify states and transitions.
3. **State table**: convert to tabular form.
4. **State minimization**: merge equivalent states (optional but reduces
   hardware).
5. **State encoding**: assign binary codes to states (one-hot, binary,
   Gray code).
6. **Logic equations**: derive next-state and output equations.
7. **Implementation**: flip-flops + combinational logic.

## 5. State Encoding

- **Binary encoding**: n bits for 2^n states. Compact but may have
  don't-care transitions (unused codes).
- **One-hot encoding**: one bit per state. Simple logic but many flip-flops.
- **Gray code**: adjacent states differ by one bit. Minimizes switching
  but may not align with transitions.

## 6. State Minimization

Equivalent states (same outputs for all inputs, same transitions) can be
merged. Algorithms:

- **Partitioning**: iteratively refine state groups.
- **Implication table**: find state pairs that are equivalent.

Minimization reduces flip-flop count and logic complexity.

## 7. Applications

- **Control logic**: sequence controllers, traffic lights, vending machines.
- **Protocol handlers**: UART, SPI, I2C, USB state machines.
- **Processor control**: instruction decode, pipeline control, exception
  handling.
- **Test patterns**: BIST (built-in self-test) FSMs.

## 8. FSM in Hardware Description Languages

Modern FSMs are designed in HDLs (Verilog, VHDL, SystemVerilog):

```verilog
always @(posedge clk) begin
    case (state)
        IDLE: if (start) state <= RUN;
        RUN:  if (done) state <= IDLE;
        // ...
    endcase
end
```

Synthesis tools convert HDL FSM descriptions to optimized gate-level
implementations.

## 10. Worked Example: A Traffic Light Controller FSM

States: RED → GREEN → YELLOW → RED. Inputs: timer_done, emergency.
Outputs: light signals.

```
       +-------+  timer  +--------+  timer  +---------+  timer
       |  RED  | ------> | GREEN  | ------> | YELLOW  | ------> |
       +-------+         +--------+         +---------+         |
            ^                                                    |
            |              emergency                           |
            +----------------------------------------------------+
```

**State table:**

| State | timer_done | emergency | Next | Outputs |
|---|---|---|---|---|
| RED | 0 | 0 | RED | R=1,Y=0,G=0 |
| RED | 1 | 0 | GREEN | R=0,Y=0,G=1 |
| RED | x | 1 | YELLOW | R=0,Y=1,G=0 |
| GREEN | 0 | 0 | GREEN | R=0,Y=0,G=1 |
| GREEN | 1 | 0 | YELLOW | R=0,Y=1,G=0 |
| YELLOW | 0 | 0 | YELLOW | R=0,Y=1,G=0 |
| YELLOW | 1 | 0 | RED | R=1,Y=0,G=0 |

**Implementation:** 2-bit state register (4 states used of 8 possible),
next-state logic as combinational circuit, output logic as another
combinational block.

## 11. Moore vs. Mealy Machines

- **Moore:** outputs depend only on state. Outputs change one cycle
  after state transition. Simpler to design, more states needed.
- **Mealy:** outputs depend on state + inputs. Outputs change
  immediately on input change. Fewer states, faster response, but
  outputs may glitch during transitions.

**Example:** the traffic light above is Moore (outputs depend on state
only). A Mealy version could turn the light yellow *during* the last
green cycle when timer is about to expire — saving one cycle.

## 12. State Encoding

How to assign binary codes to states affects area and timing:

- **Binary:** n states → log2(n) bits. Minimal area, but adjacent states
  may differ in many bits → glitches on transitions.
- **One-hot:** n states → n bits, exactly one hot. Simple decode, no
  glitches, but more FFs and wider next-state logic.
- **Gray code:** adjacent states differ by 1 bit. Minimal transitions,
  good for counters and shift registers.

**Trade-off:** one-hot is common in FPGA designs (abundant FFs, simple
routing); binary/Gray is common in ASIC (area-constrained).

## 13. FSM in Hardware Description Languages

Verilog example (Moore machine):

```verilog
module fsm(clk, rst, in, out);
  input clk, rst, in;
  output reg [1:0] out;
  reg [1:0] state, next_state;
  localparam S0=2'b00, S1=2'b01, S2=2'b10;

  always @(posedge clk or posedge rst)
    if (rst) state <= S0; else state <= next_state;

  always @(*) begin
    case (state)
      S0: next_state = in ? S1 : S0;
      S1: next_state = in ? S2 : S1;
      S2: next_state = S0;
      default: next_state = S0;
    endcase
  end

  always @(*) begin
    case (state)
      S0: out = 2'b01;
      S1: out = 2'b10;
      S2: out = 2'b00;
      default: out = 2'b00;
    endcase
  end
endmodule
```

Synthesis tools convert this to gates — the `always @(*)` blocks become
combinational logic, the clocked block becomes FFs.

## 14. Exercises

1. Design a Moore FSM for a sequence detector that outputs 1 when it
   sees "101" in the input stream. Draw the state diagram and table.
2. Convert the traffic light FSM to Mealy — how many states are saved?
   What's the timing benefit?
3. A 4-state FSM uses one-hot encoding (4 FFs) vs. binary (2 FFs). If
   each FF is 10 µm² and next-state logic is 50 µm², which is smaller?
4. Write Verilog for a modulo-5 counter using a case statement. Synthesize
   mentally — what does the next-state logic look like?

## 15. FSM Optimization Techniques

**State minimization:** merge equivalent states — states with same
outputs and same next-state behavior for all inputs.

**Example:**

```
State A: on 0→B, on 1→C, out=0
State B: on 0→B, on 1→C, out=0
If B and C have same behavior → merge into one state
```

**State assignment optimization:** choose encoding to minimize logic:

- **Adjacent states** should differ in few bits for Gray-code-like
  transitions.
- **Hot states** (frequently visited) should have simple decode.

**Don't-care exploitation:** unused state combinations can be assigned
to simplify next-state logic.

## 16. ASM Charts and Algorithmic State Machines

**ASM chart:** flowchart-like representation of FSM with decision
boxes and state boxes.

```
+-------+     +--------+     +-------+
| State | --> | Decision| --> | State |
+-------+     +--------+     +-------+
     |              |              |
     +--------------+--------------+
```

**Algorithmic State Machine (ASM):** register-transfer level description
of FSM behavior — bridges gap between high-level algorithm and gate-level
implementation.

## 17. FSM Verification

**Formal verification:** model checking proves FSM satisfies properties:

- **Safety:** bad states never reached (e.g., invalid opcode).
- **Liveness:** good states eventually reached (e.g., always returns
  to idle).
- **Equivalence:** two FSMs are functionally identical.

**Coverage:** ensure all states and transitions are tested — state
coverage, transition coverage, path coverage.

## 18. Exercises (continued)

5. Minimize a 6-state FSM to 4 states. Show the state table before/after.
6. A Moore FSM has 8 states. Using one-hot encoding, how many FFs?
   Using binary, how many? Which has simpler next-state logic?
7. Verify an FSM formally: what properties would you check? How do you
   express them?
8. Design an ASM chart for a vending machine: accepts coins, dispenses
   product when price reached, returns change.

## 19. FSM Design Methodology

**Step 1: Specification** — define states, inputs, outputs, transitions.

**Step 2: State diagram** — graphical representation of states and
transitions.

**Step 3: State table** — tabular form for implementation.

**Step 4: State minimization** — merge equivalent states.

**Step 5: State assignment** — choose binary/one-hot/Gray encoding.

**Step 6: Implementation** — next-state logic + output logic.

**Step 7: Verification** — test all state transitions.

## 20. FSM Optimization Techniques

**State minimization:** merge equivalent states — states with same
outputs and same next-state behavior for all inputs.

**State assignment optimization:** choose encoding to minimize logic:

- **Adjacent states** should differ in few bits for Gray-code-like
  transitions.
- **Hot states** (frequently visited) should have simple decode.

**Don't-care exploitation:** unused state combinations can be assigned
to simplify next-state logic.

**One-hot vs. binary:**
- One-hot: n FFs, simple decode, more area.
- Binary: log2(n) FFs, complex decode, less area.

## 21. Exercises (continued)

17. Design a Moore FSM for a sequence detector that outputs 1 when it
    sees "101" in the input stream. Draw the state diagram and table.
18. Convert the traffic light FSM to Mealy — how many states are saved?
    What's the timing benefit?
19. A 4-state FSM uses one-hot encoding (4 FFs) vs. binary (2 FFs). If
    each FF is 10 µm² and next-state logic is 50 µm², which is smaller?
20. Write Verilog for a modulo-5 counter using a case statement.
    Synthesize mentally — what does the next-state logic look like?

## 22. FSM Implementation: Verilog Examples

**Moore machine (outputs depend on state only):**

```verilog
module fsm_moore(clk, rst, in, out);
  input clk, rst, in;
  output reg [1:0] out;
  reg [1:0] state, next_state;
  localparam S0=2'b00, S1=2'b01, S2=2'b10;

  always @(posedge clk or posedge rst)
    if (rst) state <= S0; else state <= next_state;

  always @(*) begin
    case (state)
      S0: next_state = in ? S1 : S0;
      S1: next_state = in ? S2 : S1;
      S2: next_state = S0;
      default: next_state = S0;
    endcase
  end

  always @(*) begin
    case (state)
      S0: out = 2'b01;
      S1: out = 2'b10;
      S2: out = 2'b00;
      default: out = 2'b00;
    endcase
  end
endmodule
```

**Mealy machine (outputs depend on state + inputs):**

```verilog
always @(*) begin
  case ({state, in})
    {S0, 1'b0}: out = 2'b00;
    {S0, 1'b1}: out = 2'b01;
    // ... more cases
  endcase
end
```

## 23. FSM Verification and Coverage

**Formal verification:** model checking proves FSM satisfies properties:

- **Safety:** bad states never reached (e.g., invalid opcode).
- **Liveness:** good states eventually reached (e.g., always returns
  to idle).
- **Equivalence:** two FSMs are functionally identical.

**Coverage:** ensure all states and transitions are tested — state
coverage, transition coverage, path coverage.

## 24. Exercises (continued)

21. Design a Mealy FSM for a sequence detector — how many states vs.
    Moore? What's the timing benefit?
22. Verify an FSM formally: what properties would you check? How do you
    express them?
23. A 6-state FSM uses one-hot encoding (6 FFs) vs. binary (3 FFs).
    Which has simpler next-state logic? Which is faster?
24. Write Verilog for a vending machine FSM: accepts coins, dispenses
    product when price reached, returns change.

## 25. FSM State Minimization

**Algorithm:** partition states by output behavior, then refine by
next-state equivalence.

**Example:**

```
State A: on 0→B, on 1→C, out=0
State B: on 0→B, on 1→C, out=0
State C: on 0→D, on 1→D, out=0
State D: on 0→D, on 1→D, out=0
```

A and B are equivalent (same outputs, same next-state behavior for all
inputs) → merge into one state. Result: 3 states instead of 4.

**Don't-care states:** unused state combinations can be assigned to
simplify next-state logic — often reduces gate count by 20–30%.

## 26. FSM Encoding Trade-offs

| Encoding | FFs | Decode complexity | Glitch risk | Best for |
|---|---|---|---|---|
| Binary | log2(n) | High | Medium | Area-constrained ASIC |
| One-hot | n | Low | Low | FPGA, high-speed |
| Gray | log2(n) | Medium | Low | Counters, shift regs |
| Johnson | n | Low | Low | Ring counters |

**One-hot advantages:** simple decode, no glitches, easy to debug.
**One-hot disadvantages:** more FFs, wider next-state logic.

## 27. Exercises (continued)

25. Minimize a 6-state FSM to 4 states. Show the state table before/after.
26. A Moore FSM has 8 states. Using one-hot encoding, how many FFs?
    Using binary, how many? Which has simpler next-state logic?
27. Verify an FSM formally: what properties would you check? How do you
    express them?
28. Design an ASM chart for a vending machine: accepts coins, dispenses
    product when price reached, returns change.

## 28. FSM State Encoding: Deep Dive

**Binary encoding:** n states → log2(n) bits. Minimal FFs, but adjacent
states may differ in many bits → glitches on transitions.

**One-hot encoding:** n states → n bits, exactly one hot. Simple decode,
no glitches, but more FFs and wider next-state logic.

**Gray code:** adjacent states differ by 1 bit. Minimal transitions,
good for counters and shift registers.

**Johnson (twisted ring):** n states → n bits, each state differs by
1 bit from previous and next — good for counters.

**Trade-offs:**
- One-hot: more area, simpler logic, no glitches — good for FPGA.
- Binary/Gray: less area, complex logic, possible glitches — good for
  ASIC.

## 29. FSM Verification Techniques

**Formal verification:** model checking proves FSM satisfies properties:

- **Safety:** bad states never reached (e.g., invalid opcode).
- **Liveness:** good states eventually reached (e.g., always returns
  to idle).
- **Equivalence:** two FSMs are functionally identical.

**Coverage:** ensure all states and transitions are tested — state
coverage, transition coverage, path coverage.

## 30. Exercises (continued)

29. A 4-state FSM uses one-hot encoding (4 FFs) vs. binary (2 FFs). If
    each FF is 10 µm² and next-state logic is 50 µm², which is smaller?
30. Write Verilog for a modulo-5 counter using a case statement.
    Synthesize mentally — what does the next-state logic look like?
31. Design an ASM chart for a vending machine: accepts coins, dispenses
    product when price reached, returns change.
32. FSM state minimization: given 6 states with equivalent behavior,
    how many states remain? Show the minimization steps.

## 35. FSM State Minimization

**Algorithm:** partition states by output behavior, then refine by
next-state equivalence.

**Example:**

```
State A: on 0→B, on 1→C, out=0
State B: on 0→B, on 1→C, out=0
State C: on 0→D, on 1→D, out=0
State D: on 0→D, on 1→D, out=0
```

A and B are equivalent (same outputs, same next-state behavior for all
inputs) → merge into one state. Result: 3 states instead of 4.

**Don't-care states:** unused state combinations can be assigned to
simplify next-state logic — often reduces gate count by 20–30%.

## 36. FSM Encoding Trade-offs

| Encoding | FFs | Decode complexity | Glitch risk | Best for |
|---|---|---|---|---|
| Binary | log2(n) | High | Medium | Area-constrained ASIC |
| One-hot | n | Low | Low | FPGA, high-speed |
| Gray | log2(n) | Medium | Low | Counters, shift regs |
| Johnson | n | Low | Low | Ring counters |

**One-hot advantages:** simple decode, no glitches, easy to debug.
**One-hot disadvantages:** more FFs, wider next-state logic.

## 37. Exercises (continued)

37. Minimize a 6-state FSM to 4 states. Show the state table before/after.
38. A Moore FSM has 8 states. Using one-hot encoding, how many FFs?
    Using binary, how many? Which has simpler next-state logic?
39. Verify an FSM formally: what properties would you check? How do you
    express them?
40. Design an ASM chart for a vending machine: accepts coins, dispenses
    product when price reached, returns change.

## 9. Summary

- FSM: finite states, transitions based on inputs, produces outputs.
- Moore: outputs depend on state only; Mealy: outputs depend on state +
  inputs.
- Representations: state diagrams, state tables.
- Design flow: spec → diagram → table → minimize → encode → equations →
  implement.
- Encoding: binary, one-hot, Gray code.
- Minimization: merge equivalent states.
- Applications: control logic, protocols, processor control, BIST.
- HDLs enable automated FSM design and synthesis.

## 8. Worked Example: Sequence Detector

Design an FSM that detects the overlapping sequence `1011` on a serial input
`din`, asserting `detected` for exactly one cycle when the last four bits
received equal `1011`. Because sequences may overlap (e.g., `11011` contains
`1011` ending at bit 5 only if the tail is `1011` — here `1011` appears at
positions 2–5), we track how much of the suffix of the input history matches a
prefix of `1011`.

States represent the length of the current matched prefix:

| State | Meaning (suffix matched) |
|-------|--------------------------|
| S0    | no match (suffix = ε)    |
| S1    | matched `1`              |
| S2    | matched `10`             |
| S3    | matched `101`            |
| S4    | matched `1011` — accept  |

Transitions (Mealy-style; input `din`):

- S0: din=1 → S1, else S0
- S1: din=0 → S2; din=1 → S1 (suffix `11` still ends in a `1` prefix)
- S2: din=1 → S3; din=0 → S0
- S3: din=1 → S4; din=0 → S2 (suffix `10` again — overlapping match)
- S4: this is an accepting sink only if we want continuous detection; for
  a one-shot pulse, S4 outputs `detected=1` and returns: din=1 → S1,
  din=0 → S0 (or to S3 if we also detect `1011` starting mid-sequence).

This is exactly the construction used by KMP-style string matching: states =
failure-function states, transitions = automaton. The same pattern appears in
protocol receivers (UART start-bit detection, I2C arbitration) and in CPU
control units.

### Moore vs. Mealy for this example

A Moore version needs a distinct accept state that waits one extra clock edge
before asserting output — outputs are delayed by one cycle but depend only on
state, making timing closure easier and avoiding glitches on the output logic.
A Mealy version can assert `detected` combinationally in the transition into
S4, saving a cycle of latency at the cost of output depending on both state
and input.

## 9. State Minimization: Formal Definition and Example

**Definition.** Two states p and q of an FSM are *equivalent* (p ≡ q) if for
every input string w, the FSM started in p and the FSM started in q produce
identical output sequences (and both accept/reject identically, for acceptors).

Partition refinement (table-filling or Hopcroft's algorithm) computes the
coarsest stable partition:

1. Initial partition: accept vs. non-accept states (for Moore machines, by
   output signature).
2. Split blocks: states in the same block must transition to the same block
   for every input symbol.
3. Repeat until stable; each block becomes one minimized state.

**Example.** A parity checker has states EVEN and ODD. Any third state whose
transitions on 0/1 reproduce EVEN's behavior is equivalent to EVEN and can be
merged. In practice minimization rarely collapses real designs dramatically —
the gain is in cleaner state encodings and slightly smaller next-state logic —
but it is required before manual encoding because unreachable and equivalent
states inflate the state register count.

## 10. State Encoding Trade-offs

| Encoding | Flip-flops | Next-state logic | Typical use |
|----------|-----------|------------------|-------------|
| Binary (sequential) | ⌈log₂ n⌉ | complex | general purpose, small area |
| One-hot | n | simple (each state = one FF) | large FSMs, easy debug, high area |
| Gray code | ⌈log₂ n⌉ | moderate | reduces switching power between adjacent states |
| Johnson | n | moderate | moderate area/power balance |

One-hot is popular for FPGA FSMs because next-state logic becomes nearly
trivial (a mux per state) and state values are directly observable in a
logic analyzer. For ASICs with n in the hundreds, binary or "don't-care-aware"
encoding (synthesis tools like `compile_ultra -retime`/`fsm_encoding`) usually
wins on area.

## 11. Pseudocode: FSM Execution Model

```
on each clock edge:
    present <= next
    next     <= transition_table[present][inputs]
    outputs  <= output_table[present]        // Moore
    // or outputs <= output_table[present][inputs]  // Mealy (combinational)
```

Synthesis tools infer this structure from `always @(posedge clk)` blocks;
the state register is the only sequential element added automatically.

## 12. Exercises

1. Design a Moore FSM detecting `110` without overlap requirements; give the
   state diagram, transition table, and a binary encoding with minimized
   next-state equations.
2. Convert the sequence detector above to a Mealy machine. How many states
   are needed? Compare output timing with the Moore version.
3. A traffic-light controller cycles RED → GREEN → YELLOW with timed
   transitions. Model it as an FSM with a counter input; discuss where the
   "state" vs. "data" boundary lies (hint: the counter is a datapath register,
   not FSM state).
4. Prove that two states in a given machine are equivalent using the
   partition-refinement algorithm; show one refinement step explicitly.
5. Research question: why do synthesis tools sometimes *reject* a one-hot
   encoding for FSMs with >64 states? Consider routing congestion and
   FF count.

## 13. Further Reading

- **Hopcroft, Motwani & Ullman**, *Introduction to Automata Theory* — the
  formal foundation (regular languages, minimization).
- **Mano & Kime**, *Logic and Computer Design Fundamentals* — FSM design
  flow in digital logic context.
- **Ciletti**, *Advanced Digital Design with the Verilog HDL* — practical
  FSM coding styles (one-hot vs. binary templates).
