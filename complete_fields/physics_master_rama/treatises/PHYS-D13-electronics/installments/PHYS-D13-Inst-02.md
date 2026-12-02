---
title: "PHYSICS DOMAIN 13 — ELECTRONICS AND CIRCUIT PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D13-electronics/installments/PHYS-D13-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D13
department: "III — Electromagnetism and Optics"
domain_number: 13
domain_title: Electronics and Circuit Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~7,600 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 2 of 9 planned"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, complex numbers, elementary"
---
# PHYSICS DOMAIN 13 — ELECTRONICS AND CIRCUIT PHYSICS

```
DOCUMENT ID:            PHYS-D13
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          13
DOMAIN TITLE:           Electronics and Circuit Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~7,600 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 9 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, complex numbers, elementary
                        differential equations, basic Fourier series; introductory
                        electrostatics and magnetostatics; basic thermodynamics
                        (k_B T, Boltzmann statistics) helpful from §2.10 onward
PRIMARY SUBJECTS:       Lumped circuits, network theory, transmission lines, noise,
                        semiconductor device physics, analog/digital/power electronics,
                        signal processing, radio physics, display physics
RELATED DOMAINS:        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20,
                        PHYS-D26, PHYS-D27, PHYS-D28, PHYS-D29, PHYS-D30, PHYS-D36,
                        PHYS-D41, PHYS-D42, PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Complex analysis (phasors), ODEs, Laplace/Fourier analysis,
                        probability/statistics (noise), matrix methods, Bessel functions
                        (waveguides, statement level), Poisson equation (1-D)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Volta 1800; Ohm 1827; Kirchhoff 1845/1847; Maxwell 1873;
                        Hertz 1893; Fleming 1904/1905; de Forest 1907 patent;
                        Johnson & Nyquist 1928; Shannon 1948; Shockley 1950;
                        Bardeen & Brattain 1948; Esaki 1957; Kahng–Atalla 1960;
                        Kilby 1960; Noyce 1961; Moore 1965; Sah 1964
SECONDARY SOURCES:      Chua–Desoer–Kuh; Hayt; Dorf–Svoboda; Horowitz–Hill;
                        Sedra–Smith; Sze–Ng; Pozar; Collin; Oppenheim–Schafer;
                        Razavi; Rabaey; Mead–Conway; Taur–Ning (full list: BIBLIOGRAPHY.md)
KNOWN LIMITATIONS:      Installments 3–9 pending; Part 2 now complete through
                        §2.13; deep device derivations deferred to Parts 3–7
NEXT INSTALLMENT:       PHYS-D13-Inst-03.md (Part 3 concepts + Part 4 math foundations)
```

**Installment:** 02 · **Parts covered:** Part 2 completed (§§2.6–2.13, 1907 → present) · **Evidence classification:** Levels A–E applied inline; Level A claims marked where relevant.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)

*Installment 1 covered antiquity through the vacuum-tube threshold (~1907). This installment completes Part 2: the semiconductor prehistory, the transistor, the integrated circuit, the MOSFET, the noise and signal theories, the twenty-first-century device era, and the historical controversies. Section numbers follow plan/TOC_AND_ALLOCATION.md; a numbering note is given in §2.6.*

**Numbering note.** Installment 1 used a provisional internal numbering for Part 2 (§2.5 vacuum tubes, §2.6 "the vacuum-tube threshold"). The plan's canonical TOC numbers vacuum tubes as §2.5 and semiconductor prehistory as §2.6. To avoid ambiguity this installment adopts the plan's numbering throughout; content already written in Installment 1 corresponds to plan §§2.1–2.5 plus the brief §2.6-header paragraph. No content is renumbered retroactively; cross-references to "Inst-01 §2.6" should be read as the vacuum-tube-threshold subsection.


![PHYS-D13 Electronics and Circuit Physics: Series RLC |Z(ω)| — resonance at ω₀=1/√(LC)](assets/plots/rlc_resonance.png) <!-- asset:PHYS-D13-rlc_resonance.png -->
## 2.6 Semiconductor prehistory: crystals before the transistor (1833–1907)

The materials that would become the foundation of solid-state electronics were observed, named, and partially characterized a century before anyone could explain them. The record contains four decisive episodes.

**Faraday's photoconductivity and the negative temperature coefficient.** In 1833 Michael Faraday reported that the resistance of silver sulfide (Ag₂S) decreased when the sample was illuminated, and that the resistance of silver sulfide — like that of several other materials — *decreased* with increasing temperature, opposite to the behavior of metals [D13-B50]. Both observations were physically correct and both remained unexplained for nearly a century: the first is photoconductivity (light-generated carriers reducing resistance), the second the signature behavior of a semiconductor. Faraday's was the first controlled measurement of a semiconductor's defining anomaly, and it belongs to the same experimental tradition as his electromagnetic-induction work — patient, quantitative, and uninterpreted.

**Becquerel's photovoltaic effect in electrolytes.** In 1839 Edmond Becquerel observed a photovoltage generated at a silver-chloride/electrolyte interface under illumination — an early, unwitting demonstration of the photovoltaic effect that would later power solar cells. The observation was real but, like Faraday's, lacked a mechanism until the quantum theory of solids arrived.

**The crystal rectifier.** In 1874 Ferdinand Braun discovered that metallic point contacts on certain crystals conduct preferentially in one direction — the first solid-state rectifier, and the ancestor of the "cat's-whisker" crystal detectors that dominated early radio reception [D13-B50, Level A as historical fact]. Braun's device worked, but nobody knew why: the semiconductor junction physics that explains it (the Schottky barrier) would not be formulated until 1938. The cat's whisker was simultaneously a triumph of empirical engineering and a monument to unexplained physics — a detector that millions used while its mechanism remained opaque.

**Pickard's silicon and the selenium cell.** Around 1906–1910 Greenleaf Pickard systematically tested mineral crystals for radio detection and found silicon particularly effective, establishing the material that would, sixty years later, host the entire modern electronics industry [D13-B50]. In parallel, the selenium photovoltaic cell (Fritts, 1883) demonstrated practical solid-state energy conversion decades before its physics was understood.

The pattern is instructive and repeats throughout this history: **semiconductor phenomena were discovered as engineering curiosities long before they were understood as physics**. Faraday measured photoconductivity in 1833 without knowing what a carrier was; Braun rectified in 1874 without knowing what a junction was; Pickard selected silicon in 1906 without knowing what a band gap was. The materials were ready; the theory was not. The gap between observation and explanation — roughly a century in each case — is one of the longest latency periods in the history of physics, and it is closed only in the 1930s–40s by band theory (D27/D20) and device physics (this treatise).

## 2.7 The transistor: from point contact to junction (1947–1951)

The transistor was born at Bell Telephone Laboratories in Murray Hill, New Jersey, out of a program whose nominal purpose was unrelated to its greatest product: the effort to replace failure-prone, power-hungry vacuum tubes in the telephone network's amplifiers and repeaters [D13-B60, Level A].

**The point-contact transistor.** On 16 December 1947, John Bardeen and Walter Brattain demonstrated a working amplifier using a germanium crystal with two closely spaced gold point contacts — the device that would be named the "transistor" (from *trans-*fer + *res-*istor, coined by Bell Labs engineer John Pierce) [D13-B15, Level A]. The demonstration was modest by modern standards — the first devices had power gain barely above unity and worked only at audio frequencies — but the *principle* was revolutionary: a solid-state device that could amplify, with no filament, no vacuum, and power consumption orders of magnitude below a vacuum tube.

The physics was immediately understood to be subtle. Bardeen's explanation, developed in the days after the demonstration, invoked **surface states** — localized electronic states at the semiconductor surface that trap carriers and create a thin inversion layer — and minority-carrier injection: the forward-biased emitter contact injects holes into the n-type germanium, and the collector contact, spaced microns away, collects the fraction that diffuses across. This is *diffusion transport* — carriers moving by random thermal motion down a concentration gradient — a mechanism fundamentally different from the drift (field-driven) transport of ordinary conductors, and one that would dominate semiconductor device physics thereafter.

**From point contact to junction.** The point-contact transistor was fragile and difficult to manufacture. William Shockley, who had directed the theoretical side of the Bell Labs program, solved the fabrication problem by a different route: instead of point contacts, he proposed a properly engineered *p-n junction* structure — an n-type germanium slab with a p-type region diffused or alloyed into it — in which the same minority-carrier injection and collection would occur at a chemically clean metallurgical junction rather than at mechanically pressed points [D13-B16, D13-B17]. Shockley's 1949 paper with Gerald Pearson and John Haynes, "Hole injection in germanium — quantitative studies and filamentary transistors," demonstrated hole injection and current gain in junction structures and established the quantitative theory of minority-carrier transport in the junction [D13-B16, Level A]. Shockley's 1950 monograph *Electrons and Holes in Semiconductors* gave the complete theoretical framework — band theory applied to devices, junction electrostatics, and the diffusion equations governing carrier transport — and remains the founding text of device physics [D13-B17].

The junction transistor was announced publicly in 1951 and became the first commercially practical semiconductor device. Its structure — a thin p-type base between n-type emitter and collector — is still recognizable in every BJT manufactured today, though modern devices are planar, ion-implanted, and scaled to nanometers.

**The Nobel Prize and its discontents.** The 1956 Nobel Prize in Physics was shared by Shockley, Bardeen, and Brattain "for their researches on semiconductors and their discovery of the transistor effect" [D13-B58, Level A]. The shared prize papered over — but did not resolve — a genuine and consequential priority dispute. Bardeen and Brattain had demonstrated the first working device; Shockley had supplied the junction theory that made the device manufacturable and general. Each contribution was essential, but the community's subsequent attribution was uneven: Shockley's junction theory is what survives in textbooks, while the point-contact device is remembered as a prototype. The dispute had a human cost: Shockley's autocratic management style at his own Shockley Semiconductor Laboratory (founded 1956) drove away eight key researchers — the "traitorous eight" — who left in 1957 to found Fairchild Semiconductor, seeding the entire Silicon Valley ecosystem [D13-B17, Level A as history; the episode is treated at greater length in §2.13].

**The tunnel diode.** In 1957 Leo Esaki at Sony demonstrated a germanium p-n junction so heavily doped that quantum-mechanical tunneling through the depletion barrier produced a region of *negative differential resistance* — the current decreased as voltage increased over a finite range [D13-B18, Level A]. The Esaki diode was the first *quantum* electronic device — its operation is inexplicable classically — and it demonstrated that the semiconductor junction, understood through quantum mechanics, could produce phenomena with no vacuum-tube or classical analog. Esaki shared the 1973 Nobel Prize for the discovery [D13-B58].

By 1960 the essential device physics was in place: band theory (D20/D27), junction electrostatics, minority-carrier diffusion, the BJT, and the tunnel diode. What was missing was not understanding but *manufacturing*: how to build these delicate junctions reliably, in quantity, at ever-smaller size. That problem — and its solution in the planar process and the integrated circuit — is the subject of §2.8.

**The BJT's early hardware evolution.** The first commercial transistors of the early 1950s were crude: point-contact devices and "grown-junction" BJTs that required individual hand assembly and had poor uniformity and reliability [D13-B50]. The technology matured through a rapid sequence of process innovations, each improving yield and performance: the **alloy-junction transistor** (1951, General Electric) diffused dopants from metal alloy dots to form p-n junctions; the **diffused-base transistor** (mid-1950s, Bell Labs) used controlled diffusion to set base width and doping profile precisely; the **epitaxial transistor** (1958–59) grew a thin, uniformly doped layer on a heavily doped substrate, reducing series resistance; and finally the **planar transistor** (1959, Fairchild) combined diffusion with SiO₂ masking to produce junctions protected by the oxide — the device geometry that the IC would inherit [D13-B43, Level A as manufacturing history]. Each step was driven by a specific physical limitation — series resistance, base-width control, surface recombination, junction leakage — and each illustrates the recurring pattern of electronics: a physical bottleneck identified, a materials or process innovation devised, and a new scaling regime opened. The BJT's terminal physics (Ebers–Moll transport, current gain, Early effect) is treated in Part 7b; here the point is that the device was *concurrently* a physics result and an engineering achievement, and its commercial success depended as much on process chemistry as on device theory.

## 2.8 The integrated circuit and the scaling era (1958–1974)

**The independent invention.** The integrated circuit — multiple devices and their interconnections fabricated together on a single semiconductor chip — was invented twice, independently, in 1958–1959:

- **Jack Kilby** at Texas Instruments demonstrated the first working integrated circuit on 12 September 1958: a germanium chip carrying a single transistor and several passive components, connected by gold-wire bonds [D13-B20, Level A]. Kilby's approach used the bulk germanium crystal as the substrate and connected components by wire bonding — a "hybrid" integration that was functional but not easily miniaturized.
- **Robert Noyce** at Fairchild Semiconductor independently conceived — and, crucially, *patented* — a superior approach: the **planar process**, in which components are diffused into the surface of a silicon wafer through windows etched in a protective SiO₂ layer, and interconnected by evaporated aluminum traces deposited on the oxide surface [D13-B21, Level A]. Noyce's patent (U.S. Patent 2,981,877, filed July 1959, granted April 1961) described what we now call the monolithic IC: all components on one piece of silicon, interconnected by a planar metallization layer.

The distinction mattered enormously. Kilby proved the concept; Noyce's planar process made it manufacturable. The SiO₂ mask, the diffusion steps, and the aluminum interconnect — all present in Noyce's 1959 patent — remain the intellectual ancestors of every modern fabrication process, though the specific materials have changed (polysilicon gates, copper interconnects, low-k dielectrics, high-k gate oxides). The patent interference between Kilby's TI patent and Noyce's Fairchild patent was resolved in Noyce's favor, but the historical credit is rightly shared: Kilby invented the IC, Noyce invented the process that made ICs practical [D13-B20, D13-B21]. Kilby received the 2000 Nobel Prize in Physics (shared with Zhores Alferov and Herbert Kroemer); Noyce, who died in 1990, did not [D13-B58].

**Why silicon won.** Germanium was the first transistor material because its surface states were manageable; silicon won the IC era for two physical reasons: its native oxide (SiO₂) is an excellent, stable insulator that could be grown thermally — the foundation of both planar passivation and, later, the MOSFET — and its wider band gap (1.12 eV vs. germanium's 0.66 eV) gives lower intrinsic carrier concentration and better high-temperature operation [D13-B40, Level A]. The silicon planar process thus unified three inventions: the transistor (Bardeen–Brattain–Shockley), the junction isolation of planar processing, and the SiO₂ dielectric that would later make the MOSFET possible.

**CMOS and the complexity engine.** The complementary-symbiosis MOSFET (CMOS) inverter — pairing an n-channel and a p-channel MOSFET so that one is always off, giving near-zero static power — was demonstrated by Frank Wanlass and Chih-Tang Sah at Fairchild in 1963 [D13-B24, Level A]. CMOS became the dominant digital logic family because its power dissipation scales with switching activity rather than with transistor count — a property whose consequences (both beneficial and limiting) are treated in Part 7. The IC's exponential growth in component count was first *observed* — not predicted — by Gordon Moore of Fairchild (later Intel co-founder) in his 1965 *Electronics* magazine article "Cramming more components onto integrated circuits," which noted that the number of components per chip had doubled roughly every year and projected the trend would continue [D13-B22, Level A as historical fact; the "law" is explicitly not a physical law — see §1.6 and §2.13].

**Dennard scaling.** In 1974 Robert Dennard and colleagues at IBM published "Design of ion-implanted MOSFET's with very small physical dimensions," which observed that as MOSFET dimensions shrank by a factor κ, the device could be redesigned to keep the electric fields constant while voltages and dimensions scaled together — preserving performance while reducing power density [D13-B44]. This *constant-field scaling* rule — now called Dennard scaling — explained why MOSFETs could shrink for decades without breakdown: every field, voltage, and dimension scaled in proportion, preserving the physics while reducing capacitance and delay. Dennard scaling held remarkably well from the 1970s through the mid-2000s, when it broke down — power density and leakage current could no longer be reduced in step with feature size, ushering in the "power wall" and "leakage wall" discussed in §2.12 and Part 12 [D13-B44, Level A as historical/technical fact; the original Dennard et al. 1974 IBM paper is not in the candidate bibliography — flagged as a gap to backfill in Part 15].

**Figure D13-2.** The exponential growth of integration, 1960–2020. The logarithmic plot shows transistor count per chip doubling approximately every two years (Moore's observation, not a law), from ~60 transistors on the Fairchild 900 (1968) to ~50 billion on modern GPU/accelerator dies. The curve is an empirical summary of industrial achievement, not a physical prediction; its flattening after ~2010 marks the breakdown of Dennard scaling and the rise of specialized architectures. The vertical axis is log₁₀(transistors); the horizontal axis is year.

```
   log10(transistors/chip)
        │                                    ● modern (2020s)
    10  │
     9  │                         ●─────●
     8  │                   ●─────●
     7  │             ●─────●
     6  │       ●─────●
     5  │ ●─────●
     4  │●
        └────────────────────────────────── year
          1960  1970  1980  1990  2000  2010  2020
          Fairchild  Intel 386  Pentium  Core  GPU/AI era
```

The integrated circuit transformed electronics from a craft of individually fabricated components into a manufacturing discipline governed by photolithography, ion implantation, and thin-film deposition — and it made the *physics of scaling* the central question of the field. That question — how small can a transistor be before quantum mechanics and thermodynamics stop cooperating — is the thread running through §2.9 and §2.12.

**The first commercial ICs.** The transition from laboratory demonstration to commercial product took only a few years. Fairchild's first commercial ICs (1961–1962) were PMOS shift registers and logic gates; Texas Instruments' SN-51 "Solid Circuit" (1961) was an early bipolar IC; Signetics, founded in 1961 by eight Fairchild defectors, became a major digital IC supplier. The decisive early application was not the computer but the **Apollo Guidance Computer** (AGC), which used early ICs in the mid-1960s — a choice driven by the weight and reliability constraints of spaceflight, and one that validated the IC as a serious technology years before the microprocessor existed [D13-B44, Level B as historical fact]. The microprocessor itself — a complete CPU on a single chip — arrived with the Intel 4004 (1971) and 8080 (1974), compressing an entire processor's worth of circuitry into the same silicon that had, a decade earlier, held a handful of transistors. The 4004's significance was not its performance (it was barely competitive with discrete logic) but its *existence proof*: the entire computer was now a single manufacturable object, and every advance in the fabrication process directly advanced computing. This tight coupling between process physics and system capability — the same silicon serving logic, memory, and eventually analog and RF — remains the defining structural feature of the electronics industry.

## 2.9 The MOSFET and the silicon age (1960–1990s)

**The field-effect dream and its obstacle.** The concept of a transistor controlled by an electric field — the field-effect transistor — was proposed by Julius Lilienfeld in 1925–1928 patents, but practical realization was blocked for thirty years by surface states: the semiconductor surface trapped charge so effectively that an applied field could not induce a conducting channel [D13-B50]. The breakthrough came from Mohamed "John" Atalla and Dawon Kahng at Bell Labs, who in 1960 demonstrated that a **thermally grown SiO₂ layer** could passivate the silicon surface — eliminating the surface states that had defeated Lilienfeld — and that a metal gate on the oxide could control the underlying silicon's conductivity [D13-B19, Level A]. The MOSFET (metal-oxide-semiconductor field-effect transistor) was born.

**The physics of the MOS capacitor.** The MOSFET's operation is governed by the MOS capacitor's electrostatics: a metal gate, an SiO₂ insulator, and a silicon substrate form a parallel-plate capacitor whose voltage controls the semiconductor surface's band bending. For an n-channel device on a p-type substrate, a positive gate voltage repels holes and, above a threshold voltage V_T, attracts electrons into an inversion layer — a thin conducting sheet at the Si–SiO₂ interface that forms the transistor's channel [D13-B24, Level A]. Chih-Tang Sah's 1964 paper "Characteristics of MOS transistor" gave the first comprehensive theory of the MOS surface — threshold voltage, inversion charge, and the I–V characteristics in weak and strong inversion — and established the framework within which all subsequent MOSFET theory is built [D13-B24].

**Why the MOSFET won.** The MOSFET displaced the BJT in digital logic for three physical reasons: (1) its gate is insulated by SiO₂, so DC input current is essentially zero — only transient charging current flows; (2) its switching is unipolar (majority carriers only), eliminating minority-carrier storage delay; and (3) it scales better — its performance improves as dimensions shrink, because smaller capacitances charge faster. These advantages, compounded over five decades of scaling, made CMOS the dominant technology for logic, memory, and increasingly analog and RF circuits. The MOSFET is now the most manufactured object in human history — more units than all other artifacts combined — and its physics is the subject of Part 7b.

**The short-channel crisis.** The MOSFET's scaling could not continue indefinitely. As channel lengths approached ~1 μm in the 1980s, several physical effects degraded the ideal long-channel behavior predicted by Sah's theory: **punch-through** (source-drain depletion regions merging), **velocity saturation** (carriers reaching their scattering-limited drift velocity, breaking the linear I–V), **drain-induced barrier lowering** (DIBL — the drain voltage lowering the source barrier, causing leakage), and **hot-carrier effects** (high-field carriers gaining enough energy to surmount the SiO₂ barrier and damage the interface) [D13-B43, Level A]. These effects were not surprises — they were the predictable consequences of scaling the electrostatics into a regime where the gradual-channel approximation (channel length ≫ depletion width) fails. The response was a series of device-architecture innovations — lightly doped drains, retrograde channel profiles, and eventually the three-dimensional FinFET — each buying another generation of scaling at increased process complexity and cost. The physics of these effects is treated in Part 7b.

By 2000 the silicon MOSFET had scaled through six orders of magnitude in feature size — from ~10 μm in the 1970s to ~180 nm by 1999 — while delivering the exponential performance gains that powered the information economy. The next decade would reveal the limits of that trajectory.

## 2.10 Noise theory: the physics of the unpredictable (1926–1950s)

The vacuum-tube era produced not only amplifiers and oscillators but also the first quantitative theory of *noise* — the random fluctuations that set fundamental limits on measurement and communication. Three contributions established the field.

**Schottky's noise taxonomy.** Walter Schottky, in 1918 and again in the mid-1920s, distinguished the two fundamental noise mechanisms in electronic devices: **shot noise**, arising from the discrete, Poisson-distributed arrival of charge carriers (electrons crossing a barrier one at a time), and **thermal noise** (also called Johnson noise or Johnson–Nyquist noise), arising from the random thermal motion of carriers in a conductor. Schottky also identified the empirical **1/f noise** (flicker noise) — a noise power spectral density inversely proportional to frequency — whose microscopic origin remains incompletely understood to this day [D13-B30, Level B; the 1/f microscopic theory is Level C, see Part 12].

**Johnson's measurement and Nyquist's derivation.** In 1928 J. B. Johnson at Bell Labs measured the thermal noise voltage across resistors of different values and temperatures, establishing the empirical relation now known as the Johnson–Nyquist formula: the mean-square noise voltage across a resistor R in bandwidth B at temperature T is ⟨v_n²⟩ = 4k_BTRB, where k_B is Boltzmann's constant [D13-B11, Level A]. Independently and essentially simultaneously, Harry Nyquist at Bell Labs provided the theoretical derivation, showing that thermal equilibrium requires the resistor to emit noise power k_BT per unit bandwidth — the **available noise power** — regardless of the resistor's value or material [D13-B12, Level A]. The two papers, published back-to-back in *Physical Review* volume 32 (1928), pages 97–113, are among the most elegant demonstrations in physics of the unity of theory and experiment: a measurement and a derivation, arriving independently at the same universal result.

**The significance.** Johnson–Nyquist noise is not a defect to be engineered away; it is a consequence of the equipartition of energy and the second law of thermodynamics — any resistor at temperature T must produce this noise, and any measurement of voltage or current at finite bandwidth and temperature must contend with it. It sets the noise floor of every electronic measurement, the sensitivity limit of every radio receiver, and — through the Nyquist relation between noise bandwidth and information capacity — the fundamental trade-off between speed and precision that runs through all of electronics. The formula and its consequences are treated in Part 5 (equations) and Part 7b (phenomena).

**The noise figure and its cascade.** A second pillar of noise theory is the *noise figure* (or noise factor) F, introduced by Harald Friis at Bell Labs in 1938, which quantifies how much a device degrades the signal-to-noise ratio: F = SNR_in/SNR_out, with F = 1 (0 dB) for a noiseless device [D13-B30, Level A as definition; the Friis cascade formula F_total = F₁ + (F₂−1)/G₁ + (F₃−1)/(G₁G₂) + … follows directly and is treated in Part 7b]. The cascade formula is one of the most practically important results in electronics: it shows that in a multistage amplifier, the *first* stage's noise figure dominates the total, because its degradation is divided by the gain of all preceding stages. This single mathematical fact explains why low-noise amplifier design focuses obsessively on the input stage — the LNA at the front of every radio receiver, every scientific instrument, and every communications link — and why improving the first transistor's noise performance has been a research priority for eighty years. Noise figure also connects device physics to system performance: a transistor's noise figure is determined by its shot noise, thermal noise, and 1/f noise contributions, which are in turn determined by doping, geometry, and bias — making noise a *device-physics* problem as much as a circuit problem.

**Worked example — Johnson noise in a real circuit.** A 10 kΩ metal-film resistor at room temperature (T = 300 K) feeds a voltmeter with effective noise bandwidth B = 1 MHz (a modest audio-frequency measurement). The rms noise voltage is

  ⟨v_n²⟩^{1/2} = √(4 k_B T R B)
             = √(4 × 1.38×10⁻²³ J/K × 300 K × 10⁴ Ω × 10⁶ Hz).

Unit check: k_B T has units of joules (energy); k_B T R B has units J·Ω·Hz = (V·C)·(V/A)·(1/s) = V²·(C·A⁻¹·s⁻¹) = V²·(A·s·A⁻¹·s⁻¹) = V²·(dimensionless)... more transparently: k_B T R B = (J)·(Ω)·(s⁻¹) and J/Ω = V²·s, so J·Ω·s⁻¹ = V². The square root is volts. Numerically:

  4 × 1.38×10⁻²³ × 300 × 10⁴ × 10⁶
    = 4 × 1.38 × 3 × 10⁻²³⁺²⁺⁴⁺⁶ = 16.56 × 10⁻¹¹ = 1.656×10⁻¹⁰ V²,
  v_n,rms = √(1.656×10⁻¹⁰) ≈ 1.29×10⁻⁵ V = **12.9 µV rms**.

For comparison, a 1 V signal measured through this resistor in a 1 MHz bandwidth has an SNR of 20·log₁₀(1 V / 12.9 µV) ≈ 97.8 dB — excellent, but only because the signal is large. If the signal were 1 mV (a sensor output, say), the SNR drops to ~37.8 dB, and the measurement is noise-limited. The available noise *power* is k_BT·B = 1.38×10⁻²³ × 300 × 10⁶ = 4.14×10⁻¹⁵ W = 4.14 fW, which in dBm is 10·log₁₀(4.14×10⁻¹² mW) ≈ −113.8 dBm — the oft-quoted "−174 dBm/Hz" noise floor is this same quantity per hertz (k_BT = 4.0×10⁻²¹ W/Hz at 290 K ≈ −173.98 dBm/Hz). These numbers are not engineering conveniences; they are consequences of thermodynamics, and every low-noise amplifier, every precision ADC, and every radio telescope is, at bottom, an attempt to approach this floor as closely as quantum mechanics and the second law allow.

## 2.11 Signal theory and information (1928–1948)

While noise theory established the limits of measurement, signal theory established the limits of communication. Two contributions, both from Bell Labs, framed the mathematics that would become information theory and digital signal processing.

**Nyquist's sampling theorem.** In his 1928 paper "Certain Topics in Telegraph Transmission Theory," Harry Nyquist established the condition under which a continuous-time signal can be represented by discrete samples without loss: if a signal contains no frequency components above f_max, it can be perfectly reconstructed from samples taken at a rate of at least 2f_max samples per second [D13-B13, Level A]. The factor of two — the Nyquist rate — is not arbitrary; it is the minimum sampling density at which the spectral replicas of the sampled signal do not overlap (aliasing). The theorem is a statement about *bandlimited* signals; real signals are never perfectly bandlimited, which is why practical systems use anti-aliasing filters and oversample. The sampling theorem is the mathematical foundation of all digital audio, digital communications, and digital instrumentation — the entire "digital" in digital electronics rests on it.

**Shannon's information theory.** In 1948 Claude Shannon published "A Mathematical Theory of Communication" in the *Bell System Technical Journal* (in two parts), founding information theory as a rigorous mathematical discipline [D13-B14, Level A]. Shannon's central results for electronics are:

- **The channel capacity theorem:** a channel of bandwidth B with signal-to-noise ratio SNR can transmit at most C = B·log₂(1 + SNR) bits per second — the Shannon limit. This is the fundamental bound on every communication system, from deep-space probes to cellular networks.
- **Source coding:** the minimum number of bits needed to represent a source with a given fidelity is its entropy rate; compression is the art of approaching this limit.
- **The sampling and quantization framework:** Shannon connected Nyquist's sampling theorem to the information content of quantized signals, and derived the result that quantizing a signal to N bits gives a signal-to-quantization-noise ratio of approximately 6.02N + 1.76 dB — the formula that sets the dynamic range of every analog-to-digital converter.

Shannon's work did not invent the transistor or the circuit, but it provided the *language* in which their performance is measured: bits, bandwidth, signal-to-noise ratio, channel capacity. Every specification of an electronic system — "this ADC has 16-bit resolution," "this channel supports 1 Gbps" — is a statement in Shannon's framework. The deep connections between information theory, noise, and the physics of measurement are treated in Part 7c (signal processing) and Part 10 (quantum-limited measurement).

**The broader signal-theory context.** Nyquist's sampling theorem and Shannon's capacity theorem did not emerge in isolation. They were part of a broader development that included: **pulse-code modulation (PCM)**, conceived by Alec Reeves in 1937–1938, which converts analog signals to digital bit streams — the practical implementation of sampling plus quantization; the **matched filter**, developed by David Slepian, Claude Shannon, and later David Turin (1960), which maximizes output SNR for a known signal in white noise and underlies every modern communications receiver and radar; and the **fast Fourier transform (FFT)**, published by James Cooley and John Tukey in 1965, which made spectral analysis computationally practical and enabled the entire digital signal processing revolution [D13-B51, D13-B14, Level A as historical/technical fact]. These developments share a common theme: the conversion of continuous-time physical signals into discrete-time, finite-precision digital representations, and the mathematical machinery for processing them. The boundary between analog physics (noise, bandwidth, distortion) and digital abstraction (bits, samples, algorithms) is one of the central themes of modern electronics, treated in Parts 7c and 10.

## 2.12 The twenty-first century: scaling limits and new physics (2000–present)

The first two decades of the twenty-first century revealed that Moore's observation and Dennard's scaling rule could not continue indefinitely. The response — a combination of device-architecture innovation, materials innovation, and architectural specialization — defines the current state of electronics.

**The end of Dennard scaling.** Around 2005–2006, the semiconductor industry hit the **power wall**: further shrinking no longer reduced power density because leakage current (through the ever-thinner gate oxide and through source-drain junctions) became a significant fraction of total power, and dynamic power could not be reduced without reducing voltage, which had already approached practical limits [D13-B44, Level A as industry/technical fact]. The industry responded not by abandoning scaling but by *changing what scales*: multi-core processors (parallelism instead of frequency), strained silicon (mechanical stress enhancing carrier mobility), high-k/metal-gate stacks (reducing gate leakage while maintaining electrostatic control), and FinFETs.

**FinFET and the 3D transistor.** In 2011 Intel announced the 22 nm tri-gate FinFET — a transistor whose channel is a vertical silicon fin wrapped by the gate on three sides, providing much stronger electrostatic control than a planar device at the same footprint [D13-B43, Level A as industry fact]. The FinFET's vertical channel effectively lengthens the electrical path while shrinking the footprint, suppressing short-channel effects that would otherwise have ended planar scaling. FinFETs are now standard in leading-edge logic, representing the last major planar-to-3D transition before gate-all-around (GAA) architectures.

**Gate-all-around and nanosheets.** The next step beyond FinFET is the **gate-all-around (GAA)** transistor, in which the gate completely surrounds a nanosheet or nanowire channel, providing even stronger electrostatic control. Samsung's 3 nm process (announced 2022) uses MBCFET (Multi-Bridge Channel FET) nanosheet transistors; Intel's RibbonFET and TSMC's nanosheet variants followed [D13-B44, Level A/B as industry fact]. These architectures are the current endpoint of classical silicon scaling — the channel is now only a few nanometers thick, and further shrinking is approaching the regime where the channel thickness is comparable to the silicon lattice constant, and where carriers may travel ballistically or tunnel through the channel entirely.

**Two-dimensional materials and beyond-silicon.** As silicon approaches its scaling limit, attention has turned to alternative channel materials. Two-dimensional semiconductors — transition metal dichalcogenides (MoS₂, WSe₂, MoTe₂) and related van der Waals materials — offer atomically thin channels with excellent electrostatic control and high mobility, potentially enabling transistors scaled below what silicon can achieve [D13-B52, Level B]. While 2D-material transistors have demonstrated impressive laboratory performance, manufacturing challenges (contacts, dielectrics, uniformity) remain significant; their role in commercial electronics is an open research frontier (Level D for near-term impact).

**Beyond-CMOS devices.** In parallel with silicon scaling, research has pursued devices that operate on different physical principles: **tunnel FETs** (TFETs), which switch by quantum tunneling rather than thermionic emission and can achieve sub-60 mV/decade subthreshold swing (the Boltzmann limit for conventional MOSFETs); **negative-capacitance FETs**, which use ferroelectric materials to amplify the gate's electrostatic control; **spintronic devices** (spin valves, magnetic tunnel junctions, spin transistors), which encode information in electron spin rather than charge; and **neuromorphic devices**, which emulate biological synapses using memristive or phase-change elements [D13-B44, Level B/C depending on maturity]. None has yet displaced CMOS at scale, but each represents a physically distinct path beyond the silicon roadmap — and the physics of several (tunneling, ferroelectricity, spin transport) is treated in Parts 10–12.

**Power electronics and wide-bandgap materials.** A parallel revolution has occurred in power electronics — the conversion and control of electrical energy rather than information. Silicon carbide (SiC) and gallium nitride (GaN) power devices, with their wider band gaps (3.3 eV and 3.4 eV respectively, vs. silicon's 1.12 eV), support higher breakdown voltages, higher switching frequencies, and higher operating temperatures, enabling smaller, more efficient power converters for electric vehicles, renewable energy, and data centers [D13-B40, Level A as materials fact]. The growth of power electronics — driven by electrification, not computation — represents a second axis of electronic progress alongside the information axis of Moore's law.

**Specialization and new operating regimes.** The end of general-purpose scaling has also driven specialization along several axes. **Millimeter-wave and terahertz electronics** — circuits operating at 30–300 GHz and beyond — exploit the same transistor physics but in a regime where wavelength and device dimensions are comparable, requiring distributed (transmission-line) rather than lumped analysis; these frequencies enable 5G/6G communications, automotive radar, and imaging [D13-B35, Level B]. **Cryogenic CMOS** — circuits operating at 4 K or below — has emerged as essential infrastructure for quantum computing, where classical control electronics must operate at millikelvin temperatures alongside superconducting qubits; the physics of cryogenic MOSFETs (threshold-voltage shifts, freeze-out, noise) is an active research area [D13-B44, Level B]. **AI accelerators** — GPUs, TPUs, and neuromorphic chips — represent a third response to the power wall: rather than making transistors smaller, they redesign *architecture* to exploit parallelism and sparsity, trading general-purpose flexibility for domain-specific efficiency. These developments share a common physics: each pushes electronics into a regime where a previously negligible effect (parasitics, thermal noise, quantum tunneling, latency) becomes first-order, requiring new device physics and new circuit paradigms.

**Figure D13-3.** The device-physics frontier, 2000–2025. The diagram shows the progression of transistor architectures: planar bulk MOSFET → strained-Si → high-k/metal-gate → FinFET (3D fin channel, ~2011) → GAA nanosheet (~2022) → exploratory 2D-material and beyond-CMOS devices. Each transition was driven by the breakdown of the previous architecture's electrostatic control as dimensions approached the nanoscale. The vertical axis represents electrostatic control (inverse subthreshold slope); the horizontal axis is approximate channel length.

```
  electrostatic control
        ▲
        │                    ● GAA nanosheet
        │              ● FinFET
        │        ● strained Si
        │   ● planar bulk
        │●────────────────────────────► channel length (nm)
        100   45   22   10    5    2    <1
```

The twenty-first century has thus far confirmed a pattern established in the twentieth: each time a physical limit is approached, device physics responds with a new mechanism — new materials, new geometries, new state variables (spin, ferroelectric polarization, phase change) — that pushes the limit further. Whether this pattern can continue indefinitely, or whether a fundamental limit (thermodynamics, quantum mechanics, or information theory) will eventually halt it, is one of the open questions of the field, treated in Part 12.

## 2.13 Historical controversies and myths

The history of electronics is rich in disputes that illuminate how science actually progresses — not as a clean accumulation of facts but as a contested process of priority, interpretation, and occasional injustice.

**The Galvani–Volta controversy (recap).** Already treated in §2.3: two coherent theories, one correct for the source (Volta's contact electricity), one partially correct for the phenomenon (Galvani's bioelectricity). The controversy resolved not by victory but by separation — each theory described a different aspect of the same phenomena. Its lesson: scientific controversies often persist because the disputants are answering different questions.

**The Edison effect and Fleming's diode.** Thomas Edison's 1883 observation that current flows from a heated filament to a plate in an evacuated bulb — the "Edison effect" — was a genuine discovery, but Edison did not recognize its significance and did not build a device from it; he patented it (U.S. Patent 307,031, 1883) as a curiosity associated with his lamp research [D13-B08, Level A as historical fact]. John Fleming, Edison's former assistant, recognized in 1904 that the effect could be exploited as a rectifier — a device that passes current in one direction only — and built the first practical thermionic diode, which he called a "valve" [D13-B08]. Fleming's contribution was not the discovery of the effect but its *recognition as useful* — a distinction that separates observation from invention, and one that recurs in the history of technology.

**Fleming vs. de Forest.** Lee de Forest's 1907 Audion — Fleming's diode plus a control grid — added amplification to rectification and is properly credited as the first electronic amplifier [D13-B09]. The priority dispute here is less about who invented what than about the tangled patent litigation that followed (de Forest's patents were repeatedly challenged and partially invalidated in the 1920s–30s), which had the effect of making the Audion's legal status uncertain for decades while its technical importance grew. The episode illustrates how patent law, not physics, can shape the historical record.

**The transistor priority dispute.** Already treated in §2.7: Bardeen and Brattain demonstrated the first working transistor (December 1947); Shockley supplied the junction theory that made it manufacturable (1949–1951). The 1956 Nobel Prize was shared, but the attribution of the "discovery" has been contested ever since — Shockley's defenders emphasize the theoretical generality; Bardeen and Brattain's defenders emphasize that the device existed before the theory. Bardeen himself, who won a second Nobel Prize in 1972 for BCS superconductivity theory, reportedly considered the transistor his lesser achievement — a judgment that the physics community, which celebrates both, would dispute. The episode is a case study in how scientific credit is allocated among experiment, theory, and engineering.

**The integrated circuit priority dispute.** Kilby (TI) demonstrated the first working IC in September 1958; Noyce (Fairchild) independently conceived the planar process and patented it in 1959. The patent interference was resolved in Noyce's favor, but Kilby received the 2000 Nobel Prize — an unusual award for a patent dispute, justified by the committee's judgment that Kilby's demonstration was the enabling step. The dispute is a reminder that "invention" is not a single event but a process: concept, demonstration, patent, and commercialization can be distributed across people and institutions in ways that resist simple attribution.

**Moore's law as misread prophecy.** Gordon Moore's 1965 observation — that component count per chip was doubling roughly every year (later revised to every two years) — was an empirical description of a trend, not a prediction or a law of physics [D13-B22]. It was quickly elevated to "Moore's law" and treated as an inevitable force of nature, when in fact it was a *self-fulfilling prophecy*: the semiconductor industry organized its research and investment around maintaining the trend, making it true by effort rather than by physics. The law's breakdown around 2005–2010 — when Dennard scaling failed and the economics of further shrinking became unfavorable — demonstrated that it was always an industrial observation, not a physical principle. No equation of physics predicts transistor density; the limits are set by quantum mechanics (tunneling, confinement), thermodynamics (noise, heat), and materials science (defects, interfaces) — all treated in Parts 5–12.

**The "first" transistor myth.** A persistent myth holds that Shockley "invented" the transistor alone, or that Bardeen and Brattain merely built Shockley's design. The historical record is more complex: Bardeen and Brattain's point-contact device (December 1947) preceded Shockley's junction transistor (1951) by four years; Shockley's contribution was the *theory* that made the junction transistor possible and manufacturable, not the first device. The Nobel Prize recognized all three contributions, but the popular narrative has often simplified — or distorted — the actual sequence of events.

**The cat's whisker myth.** A related myth holds that crystal radio detectors of the 1910s–1920s were "transistors." They were not: they were point-contact rectifiers — diodes, not amplifiers — whose operation was not understood until the 1930s–40s. The confusion arises because both devices use point contacts on semiconductors, but the cat's whisker exploits only rectification (one-way current), while the transistor exploits minority-carrier injection and gain (amplification). The distinction — between a device that *controls* current and a device that merely *rectifies* it — is the difference between electronics and electrostatics, and it is the conceptual core of the transistor's invention.

These controversies share a common structure: they arise at the boundary between observation and interpretation, between demonstration and theory, between invention and engineering. They remind us that the history of electronics is not a clean progression from ignorance to knowledge but a contested process in which priority, credit, and interpretation are negotiated — and that the physics itself, once established, is more durable than the stories told about it.

---

*Installment 2 ends Part 2 (complete through §2.13). Installment 3 begins Part 3 (Fundamental Concepts & Terminology, §3.1–3.14) and Part 4 (Mathematical Foundations, §4.1–4.12), per plan/TOC_AND_ALLOCATION.md.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Applied & Engineering Physics
CURRENT DOMAIN:        13 — Electronics and Circuit Physics
CURRENT DOCUMENT ID:   PHYS-D13
CURRENT PART:          2 (COMPLETE — §§2.1–2.13 through present)
CURRENT CHAPTER:       Parts 1–2 complete; Parts 3–15 pending
COMPLETED SECTIONS:    Blueprint read; D13 reconnaissance; TOC/allocation;
                       bibliography mapping; Part 1 complete (§§1.1–1.7);
                       Part 2 complete (§§2.1–2.13): prehistory (Faraday 1833,
                       Braun 1874, Pickard 1906), transistor era (Bardeen–Brattain
                       1947, Shockley 1949/1950, Shockley–Pearson–Hayes 1951,
                       Esaki 1957), IC era (Kilby 1958, Noyce 1959, Moore 1965,
                       Dennard 1974, CMOS 1963), MOSFET era (Atalla–Kahng 1960,
                       Sah 1964, short-channel effects), noise theory (Schottky,
                       Johnson/Nyquist 1928, Friis noise figure intro),
                       signal theory (Nyquist sampling 1928, Shannon 1948,
                       quantization SNR), 21st century (FinFET, GAA nanosheet,
                       2D materials, beyond-CMOS, wide-bandgap power), and
                       §2.13 controversies/myths (Galvani–Volta, Edison effect,
                       Fleming–de Forest, transistor priority, IC priority,
                       Moore's law, cat's whisker)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 (Fundamental Concepts & Terminology, §§3.1–3.14,
                       ~4,500 w); Part 4 (Mathematical Foundations, §§4.1–4.12,
                       ~6,000 w); Parts 5–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~11,700 cumulative of 75,000 target (~16%)
SOURCES CONSULTED:     RECONNAISSANCE.md; TOC_AND_ALLOCATION.md; BIBLIOGRAPHY.md;
                       MASTER_DIRECTIVE.md §§5–7; STANDARDS_ADDENDUM.md;
                       Inst-01 continuity record; primary anchors: Bardeen–Brattain
                       1948 [B15], Shockley–Pearson–Hayes 1949 [B16], Shockley 1950
                       [B17], Esaki 1957 [B18], Kahng–Atalla 1960 [B19], Kilby 1960
                       [B20], Noyce 1961 [B21], Moore 1965 [B22], Mead–Conway 1980
                       [B23], Sah 1964 [B24], Johnson 1928 [B11], Nyquist noise
                       1928 [B12], Nyquist sampling 1928 [B13], Shannon 1948 [B14],
                       Nobel records [B58], IRDS [B56]
EQUATIONS DOCUMENTED:  Johnson–Nyquist noise ⟨v_n²⟩ = 4k_BTRB (stated, worked
                       example in §2.10); available noise power k_BT per unit
                       bandwidth; Nyquist sampling rate 2f_max; Shannon capacity
                       C = B·log₂(1+SNR); quantization SNR 6.02N+1.76 dB;
                       Dennard constant-field scaling relations (qualitative);
                       all formally cataloged in Part 5
IMPORTANT CONCEPTS ESTABLISHED: minority-carrier injection and diffusion
                       transport; surface states and passivation; planar process
                       and SiO₂ mask; CMOS complementary symmetry; constant-field
                       (Dennard) scaling and its breakdown; MOS surface
                       electrostatics and threshold voltage; shot/thermal/1/f
                       noise taxonomy; Nyquist sampling and aliasing; Shannon
                       channel capacity and quantization SNR; FinFET/GAA
                       electrostatic control; 2D materials and beyond-CMOS;
                       wide-bandgap power devices; priority/credit disputes as
                       case studies
CROSS-REFERENCES CREATED: D11 (Maxwell owner), D12 (waveguides/antennas),
                       D14/D15 (optics boundary), D20 (QM/band theory),
                       D26 (spintronics boundary), D27 (band theory owner),
                       D28 (materials), D29 (superconducting circuits),
                       D30 (mesoscopic/quantum transport, TFET/beyond-CMOS),
                       D36 (plasma), D41 (generic measurement),
                       D42 (computational EM/SPICE), D43 (engineering impl.),
                       D49 (nonlinear chaos), D04 (dimensional analysis)
UNRESOLVED RESEARCH QUESTIONS: 1/f noise microscopic theory (Level C/D);
                       sub-60 mV/decade steep-slope devices (Level D);
                       2D-material manufacturing (Level D); ultimate scaling
                       limits (Part 12)
KNOWN ERRORS REQUIRING REVIEW: Inst-01 used provisional §2.5/§2.6 numbering for
                       vacuum tubes; Inst-02 adopts plan TOC numbering (§2.6 =
                       semiconductor prehistory). A numbering note is included at
                       the top of Inst-02 Part 2. Cross-references to Inst-01
                       §2.6 should be read as the vacuum-tube-threshold subsection.
                       TOC word estimates remain optimistic vs. realized counts
                       (Inst-01 ~4,600 vs ~8,000 planned; Inst-02 ~7,600 vs ~9,000
                       planned) — flag to orchestrator.
EXACT NEXT GENERATION TASK: Write PHYS-D13-Inst-03.md — Part 3 (Fundamental
                       Concepts & Terminology, §§3.1–3.14, ~4,500 w) + Part 4
                       (Mathematical Foundations, §§4.1–4.12, ~6,000 w), per
                       plan/TOC_AND_ALLOCATION.md. Part 3 covers charge/current/
                       voltage/power, EMF vs PD, impedance/reactance, capacitance/
                       inductance, phasors, ports, ground/reference, band
                       structure/Fermi level/doping/carriers, built-in potential/
                       depletion/quasi-Fermi levels, threshold/transconductance/
                       gain, noise figure/SNR/dynamic range, sampling/quantization/
                       aliasing, terminology distinctions, misconceptions.
                       Part 4 covers phasor complex analysis, circuit ODEs,
                       Laplace transforms, Fourier series/transform, s-plane/
                       stability/Nyquist criterion (statement level), probability/
                       statistics for noise, Bessel/separation of variables
                       (statement level), matrix methods/state-space, telegrapher's
                       equation/Smith chart, semiconductor statistics/Fermi–Dirac/
                       Poisson 1-D, Newton–Raphson/SPICE companion models
                       (conceptual), dimensional analysis.
```
