---
id: ch-002
title: "Early Electronic Computers: Vacuum Tubes and the First Machines"
domain: computing_history
subdomain: early_electronic
abstract: "The first electronic computers used vacuum tubes to perform calculations at electronic speeds. This treatise covers the pioneering machines of the 1940s: ENIAC, EDVAC, Colossus, UNIVAC, the stored-program concept, and the transition from electromechanical to fully electronic computation."
keywords: [ENIAC, EDVAC, Colossus, UNIVAC, vacuum tubes, stored-program, early computers, 1940s computing]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Ceruzzi, 'A History of Modern Computing' (2003)", "McCartney, 'ENIAC' (1999)", "Hodges, 'Alan Turing: The Enigma' (1983)", "Goldstine, 'The Computer from Pascal to Von Neumann' (1972)"]
evidence_class: historically_documented
related: [ch-001, ch-003]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/46_COMPUTING_HISTORY/ch-002_early_electronic.md
document_type: document
last_reviewed: 2026-11-25
---

# Early Electronic Computers: Vacuum Tubes and the First Machines

The first electronic computers used vacuum tubes to perform calculations at electronic speeds—thousands of times faster than mechanical or electromechanical machines. The 1940s saw the birth of the modern computer: ENIAC, EDVAC, Colossus, and UNIVAC established the architectural and engineering foundations that persist today. This treatise covers these pioneering machines and the transition from electromechanical to fully electronic computation.


## The vacuum tube era

### Vacuum tubes as switches

Vacuum tubes (thermionic valves) could switch electrical signals on and off at electronic speeds—millions of times per second. This made them ideal for digital logic: a tube conducting current represents 1; a tube not conducting represents 0.

### Limitations

- **Heat**: tubes generated significant heat, requiring cooling and large power supplies.
- **Size**: each tube was fist-sized; computers had thousands of tubes.
- **Reliability**: tubes failed frequently (ENIAC had ~18,000 tubes and failed every few days).
- **Power consumption**: ENIAC consumed 150 kW.

Despite these limitations, tubes were the only technology fast enough for electronic computation in the 1940s.

## ENIAC (1945)

The **Electronic Numerical Integrator and Computer (ENIAC)** was the first general-purpose electronic computer. Built at the University of Pennsylvania by John Mauchly and J. Presper Eckert, it was completed in 1945 and announced in 1946.

### Specifications

- **18,000 vacuum tubes**, 30 tons, 1,800 square feet.
- **Speed**: 5,000 additions per second (vs. ~1 per second for mechanical calculators).
- **Memory**: 20 accumulators of 10 decimal digits each.
- **Programming**: plugboard wiring and switches—no stored program.

### Programming

ENIAC was programmed by physically rewiring the machine: plugging cables and setting switches. This was tedious and error-prone. The programmers were six women (Kay McNulty, Betty Jennings, Betty Snyder, Marlyn Wescoff, Fran Bilas, and Ruth Lichterman) who developed the techniques for programming ENIAC—effectively the first computer programmers.

### Applications

ENIAC was used for artillery firing tables, hydrogen bomb calculations, and weather prediction. It demonstrated that electronic computation was practical and vastly faster than mechanical methods.

## EDVAC and the stored-program concept

### The von Neumann architecture

John von Neumann's 1945 "First Draft of a Report on the EDVAC" described the stored-program computer: instructions and data stored in the same memory, fetched and executed sequentially. This architecture remains the foundation of modern computers.

### EDVAC (Electronic Discrete Variable Automatic Computer)

EDVAC was designed to implement the stored-program concept but wasn't completed until 1951. It used mercury delay lines for memory (a precursor to modern RAM) and was the first computer to use the von Neumann architecture in practice.

### The stored-program revolution

The stored-program concept was revolutionary: instead of rewiring the machine for each problem (ENIAC), programs could be stored in memory and executed automatically. This enabled software—programs that could be written, stored, and reused.

## Colossus (1943–1944)

Colossus was a British machine built at Bletchley Park to break German Lorenz cipher messages during WWII. It was the first programmable electronic computer, though it was designed for a specific cryptographic task rather than general-purpose computing.

- **2,400 vacuum tubes**, used for codebreaking.
- **Programmable** via switches and plugboards.
- **Secret**: Colossus remained classified until the 1970s, so its contribution to computing history was not recognized for decades.

## UNIVAC (1951)

The **Universal Automatic Computer (UNIVAC I)** was the first commercial computer in the United States. Built by Eckert and Mauchly's company (which became Remington Rand), it was delivered to the US Census Bureau in 1951.

- **5,200 vacuum tubes**, mercury delay line memory.
- **Stored-program**: used the von Neumann architecture.
- **Commercial success**: UNIVAC predicted the 1952 presidential election (Eisenhower vs. Stevenson) on live TV, demonstrating computer capability to the public.

UNIVAC established the commercial computer market and proved that computers could be profitable businesses.

## The transition from electromechanical to electronic

### Electromechanical computers

Before fully electronic computers, electromechanical machines used relays and gears:

- **Zuse Z3** (Konrad Zuse, 1941): first working programmable computer, used electromechanical relays.
- **Harvard Mark I** (Howard Aiken, 1944): electromechanical calculator for the US Navy.
- **ABC (Atanasoff-Berry Computer)** (1942): electronic but not programmable.

### The stored-program breakthrough

The stored-program concept was the key innovation that made computers general-purpose. ENIAC was fast but not programmable in the modern sense; EDVAC and UNIVAC were programmable and became the template for all subsequent computers.

## Legacy

The vacuum tube era established:

- **Electronic speed**: thousands of times faster than mechanical.
- **Stored-program architecture**: the von Neumann model.
- **Software**: programs stored in memory, enabling software development.
- **Commercial computing**: computers as businesses, not just research tools.

The limitations of vacuum tubes—heat, size, reliability, power—drove the search for better switching technologies, leading to the transistor revolution.

## Assessment

The first electronic computers were remarkable achievements: they demonstrated that electronic computation was possible and practical. ENIAC proved the speed; EDVAC and UNIVAC proved the architecture; Colossus proved the utility. The vacuum tube era was brief (1940s–1950s) but foundational: it established the concepts and architectures that persist today. The transition to transistors would make computers smaller, faster, more reliable, and cheaper—enabling the computing revolution.

---

## Deep dive: vacuum tube electronics

### How a vacuum tube switches

A thermionic valve contains a heated cathode that emits electrons into a vacuum. An anode (plate) at positive potential collects the electrons, producing current. A control grid between them modulates the current: a small voltage on the grid can switch the plate current on or off. This is exactly the behavior of a transistor, but at macroscopic scale and high power.

For digital logic, engineers used tubes as **binary switches**: conducting = 1, cut off = 0. Because tube switching took microseconds (vs. milliseconds for relays), electronic computers could run thousands to millions of times faster than electromechanical machines. ENIAC's clock ran at ~100 kHz—slow by modern standards, but 1,000× faster than relay machines.

### The reliability problem

Tube reliability was the defining engineering challenge:

- **Cathode degradation**: the heated filament wore out, typically after thousands of hours.
- **Thermal stress**: thermal cycling caused micro-cracks in glass envelopes and solder joints.
- **Vacuum leaks**: any leak admitted air and destroyed the vacuum.
- **Manufacturing variance**: hand-built tubes varied widely in characteristics.

ENIAC had ~18,000 tubes and lost about one tube per day on average. Because the machine was programmed by physical wiring, **diagnosing a failed tube** was itself a major operation—technicians had to isolate subsystems. The lesson—**reliability is a first-class design requirement**—directly motivated transistor research.

## Deep dive: ENIAC architecture and programming

### Block diagram structure

ENIAC was not a stored-program machine. It consisted of:

- **20 accumulators**: each a 10-digit decimal adder with its own multiplier/divider.
- **Master Programmer**: sequenced operations across accumulators.
- **Initiating Unit**: started and stopped programs.
- **Cycling Unit**: provided timing pulses.
- **Function Table**: stored constants and lookup tables.
- **Card reader/punch**: I/O via punched cards.

The machine computed in **decimal**, not binary—each accumulator held ten decimal digits implemented as ten decade rings (each ring a decimal digit position). Multiplication used the "Russian peasant" style repeated addition with shifting, implemented by repeated addition of the multiplicand into accumulators while cycling through digits.

### Worked example: ENIAC-style programming

To compute z = x·y + w on ENIAC:

1. Set accumulators: A ← x, B ← y, C ← w.
2. Program the Master Programmer to route: multiply A×B → D; add C → E; output E.
3. Physically wire the appropriate patch cables connecting accumulator inputs/outputs, and set switches on the Function Table for constants.
4. Press "Start"; the Cycling Unit pulses through the sequence; results punch out on cards.

Each new problem required **hours or days of rewiring**. This was the key motivation for stored programs: program-as-data eliminated physical reconfiguration.

### The ENIAC programmers

The six women who programmed ENIAC—Kay McNulty (later Antheil), Betty Jennings (Bartik), Betty Snyder (Holberton), Marlyn Wescoff (Meltzer), Fran Bilas (Spence), and Ruth Lichterman (Teitelbaum)—were recruited from the University of Pennsylvania's mathematics program. They reverse-engineered ENIAC's logic from blueprints and developed techniques including:

- **Flowcharting** programs before wiring them.
- **Subroutine-like sequences** reused across problems.
- **Debugging by inspection** of patch wiring.

Betty Holberton later co-designed COBOL and became a pioneer of software standards. Their story was largely erased from public history until the 1990s—McCartney's *ENIAC* (1999) and later research recovered it.

## Deep dive: Colossus and early cryptanalysis machines

### What Colossus did

Colossus was built at Bletchley Park in 1943–44 to break the German **Lorenz cipher** ("Tunny"), used for high-level strategic messages. Lorenz used a complex rotor machine with 12 wheels; Colossus's job was to find the wheel settings ("keys") by testing hypotheses against known plaintext fragments (cribs) like "OBERKOMMANDODERWEHRMACHT" ("High Command of the Wehrmacht").

### Technical design

- **2,400 vacuum tubes** in the first Colossus; later versions up to ~5,000.
- **Electronic**: Colossus could test thousands of wheel combinations per second, vs. hours by hand or electromechanical methods.
- **Paper tape input**: encrypted messages on 5-hole teleprinter tape; Colossus counted coincidences (matches) between tape positions.
- **Programmable**: switches and patch cables set the logic for each cryptanalytic task—intermediate between ENIAC's wiring and a stored program.

Colossus was not general-purpose, but it established that **electronic machines could solve real problems at scale**. Ten Colossi were eventually built. All were dismantled or destroyed after the war, and the project remained classified until the 1970s—so Colossus's role in computing history was invisible for decades.

### Comparison: Colossus vs. ENIAC

| Aspect | Colossus (1943) | ENIAC (1945) |
|---|---|---|
| Purpose | cryptanalysis (fixed task) | general-purpose calculation |
| Tubes | ~2,400 | ~18,000 |
| Programming | switches + patching | plugboards + switches |
| Public knowledge | classified until 1970s | public 1946 |
| Architecture | electronic, task-specific | electronic, reconfigurable |

## Deep dive: EDVAC and the stored-program concept

### Von Neumann's "First Draft" (1945)

Von Neumann's report on EDVAC described the architecture now bearing his name:

- **Single memory** for instructions and data ("stored program").
- **Arithmetic-logic unit** performing operations.
- **Control unit** fetching and decoding instructions.
- **Input/output** devices.
- **Sequential execution** with conditional branching.

The genius was **unification**: instead of separate memory for program and data (as in some earlier designs), instructions and data shared one address space. This enabled **self-modifying code** and simplified hardware—but created the "von Neumann bottleneck" where CPU and memory contend for bandwidth.

### EDSAC: the first working stored-program machine

While EDVAC was delayed, Cambridge's **EDSAC** (Electronic Delay Storage Automatic Calculator, 1949) became the first practical stored-program computer. It used mercury delay-line memory: acoustic pulses circulated in mercury columns, read at one end and recirculated to the other. EDSAC ran real programs and is often credited as the first machine where the stored-program concept worked in practice.

### UNIVAC I and the commercial breakthrough

UNIVAC I (1951), delivered to the US Census Bureau:

- **5,200 tubes**, ~1,000 words of mercury delay-line memory (later magnetic core).
- **UNIVAC I System**: processor + tape drives + card reader/punch.
- **1952 election prediction**: on election night, UNIVAC predicted Eisenhower would defeat Stevenson with ~100:1 odds against the incumbent Truman's expectation of a Stevenson win. The prediction was initially suppressed as "too good to be true"—but it was correct, and the TV broadcast made UNIVAC famous.

UNIVAC proved that computers could be **commercial products**: sold, serviced, and profitable. Remington Rand's success triggered the commercial computer industry.

## The electromechanical era in detail

### Konrad Zuse's Z machines

Konrad Zuse, working in isolation in Germany, built:

- **Z1** (1938): mechanical, binary floating-point.
- **Z3** (1941): electromechanical relays, **first working programmable computer**—fully automatic, binary, floating-point, with program on punched film tape.
- **Z4** (1945): improved version, used for engineering calculations.

Zuse's machines were isolated from Allied efforts and used binary (not decimal) arithmetic—prescient, since binary became the standard. Zuse later designed the Plankalkül (1945), arguably the first high-level programming language, though it was never implemented in his lifetime.

### Harvard Mark I

Howard Aiken's Harvard Mark I (1944) was an electromechanical calculator for the US Navy:

- **5 tons**, ~500 miles of wire, 3,000 relays, 1,500 switches.
- **Decimal arithmetic**, punched paper tape for programs and data.
- **Grace Hopper** programmed it—later a pioneer of compilers.

The Mark I demonstrated that electromechanical machines could perform complex calculations reliably, but they were being overtaken by electronic machines.

### The ABC (Atanasoff-Berry Computer)

John Atanasoff and Clifford Berry built the ABC at Iowa State (1942): an **electronic** machine using vacuum tubes for arithmetic, but **not programmable**—it solved systems of linear equations only. The 1973 *Honeywell v. Sperry Rand* case ruled that ENIAC's patent was invalid because the ABC (and others) had priority—an important legal acknowledgment that computing was a collaborative invention.

## Timeline: the electronic transition

| Year | Machine | Country | Key feature |
|---|---|---|---|
| 1936 | Turing machine (theory) | UK | theoretical model |
| 1939 | ABC | US | first electronic (non-programmable) |
| 1941 | Z3 | Germany | first working programmable computer |
| 1943 | Colossus | UK | first programmable electronic |
| 1944 | Harvard Mark I | US | electromechanical, first large-scale |
| 1945 | ENIAC | US | first general-purpose electronic |
| 1949 | EDSAC | UK | first stored-program in practice |
| 1951 | UNIVAC I | US | first commercial computer |

## Exercises and discussion questions

1. **Reliability engineering**: ENIAC lost ~1 tube/day. If each tube had MTBF of 2,000 hours, compute the expected failures/day for 18,000 tubes. What redundancy or diagnostic strategies would you add?
2. **Programmed vs. stored**: Explain in your own words why the stored-program concept was revolutionary. What capabilities did it enable that plugboard programming could not?
3. **Colossus classification**: Why did Colossus's secrecy delay recognition of electronic computing? What are the ethical trade-offs of classifying computing research?
4. **Zuse's priority**: The Z3 (1941) predates ENIAC but was unknown outside Germany. Should "first computer" credit go to Zuse, Colossus, or ENIAC? What criteria matter?
5. **UNIVAC prediction**: The 1952 election prediction was a publicity triumph but also a statistical fluke risk. How would you evaluate whether the prediction was "real" computation vs. luck?

## Case study: debugging ENIAC — a worked reliability scenario

Suppose ENIAC's cycling unit reports a wrong result in one accumulator. The technicians face a diagnostic problem with 18,000 tubes. The systematic approach they developed became the ancestor of modern debugging:

1. **Isolate the subsystem**: ENIAC was organized into functional units (accumulators, master programmer, function table). By disabling units one at a time, technicians could bisect the failure—an early application of **divide-and-conquer debugging**.
2. **Check the simple hypothesis first**: most failures were tube failures, not logic errors. Swapping suspect tubes with spares from a hot spare pool was faster than tracing logic.
3. **Record failures**: the machine logged which tube failed and when. Statistical analysis revealed that certain tube types or positions failed more often—early **reliability engineering**.
4. **Burn-in testing**: new tubes were operated at elevated voltage/temperature to force early failures before installation—still used today.

This process mirrors modern practices: hypothesis-driven debugging, fault isolation, spares, and failure logging. The difference is scale—modern systems have billions of transistors, but per-transistor reliability is so high that failures are rare events handled by redundancy (ECC memory, RAID, replicated services).

## Worked example: ENIAC arithmetic — how a multiplier worked

ENIAC's accumulators implemented multiplication by repeated addition. To compute 7 × 13:

- Load multiplicand 7 into accumulator A, multiplier 13 into accumulator B.
- The multiplier's digits control repeated addition: for each digit of B, add A shifted appropriately into the result accumulator, the number of times indicated by that digit.
- 13 = 10 + 3, so the machine computes 7×10 + 7×3 = 70 + 21 = 91.

This is exactly the **shift-and-add algorithm** taught in digital logic courses: multiplication reduces to conditional addition and shifting. ENIAC implemented it in hardware with relay-like switching; modern CPUs implement it in microcode or dedicated multiplier circuits. The algorithm's 2,000-year lineage (from Egyptian doubling methods through Leibniz's drum to silicon) shows how deeply arithmetic structure is embedded in computing.

## Discussion: why stored programs mattered so much

Before stored programs, changing what a computer did meant physically rewiring it. This imposed three costs:

- **Time**: hours to days of rewiring per problem.
- **Error**: physical connections could be wrong.
- **Expertise**: only specialists could program.

Stored programs converted programming into a **writing** activity: instructions became data, editable like text. This single change enabled:

- **Software as a product**: programs could be written once, sold, and reused.
- **Higher-level languages**: FORTRAN, COBOL, etc. compiled to machine code stored in memory.
- **Operating systems**: software that manages the computer itself.
- **The software industry**: an entire economic sector built on reusable programs.

Von Neumann's insight was not just architectural—it was economic. By making programs cheap to change, he made software a scalable industry.

## Further reading

- McCartney, S. *ENIAC* (1999) — definitive history including the six women programmers.
- Hodges, A. *Alan Turing: The Enigma* (1983) — Turing, Bletchley Park, and Colossus.
- Goldstine, H. *The Computer from Pascal to Von Neumann* (1972) — insider account of the stored-program era.
- Campbell-Kelly, M. *From Air Brakes to Zero Defects* (2003) — computing in industry and government.
- Ceruzzi, P. *A History of Modern Computing* (2003) — standard survey with detailed machine coverage.
