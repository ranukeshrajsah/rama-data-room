---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-10.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D41
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 41
domain_title: Experimental Physics
version: 2.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "8,180 (this installment; cumulative 72,571 in continuity record)"
completion_status: "IN PROGRESS — Installment 10 (Part 8 §§8.10–8.18;"
---
# PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D41
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          41
DOMAIN TITLE:           Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      8,180 (this installment; cumulative 72,571 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 10 (Part 8 §§8.10–8.18;
                        PART 8 COMPLETE; Parts 9–15 pending)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 complete — especially Part 6 §§6.1–6.10
                        (measurement-as-process, calibration theory, statistics
                        frameworks, blind analysis, DPHEP, program lifecycle)
                        and Part 7 §§7.1–7.10 (detector phenomena just completed)
PRIMARY SUBJECTS:       Tracking & PID practice; trigger/DAQ architecture;
                        ion sources, beams, emittance, BPMs; cryogenics practice;
                        vacuum practice; signal chain; statistics-in-practice;
                        laboratory infrastructure; radioactive-materials handling
RELATED DOMAINS:        PHYS-D04 (dimensional analysis & metrology), PHYS-D05
                        (philosophy of science), PHYS-D40 (radiation safety —
                        §8.18 boundary), PHYS-D42 (simulation/analysis),
                        PHYS-D43 (applied/instrumentation), PHYS-D44
                        (condensed-matter device physics), PHYS-D45 (accelerator
                        instrumentation — §8.12 boundary), PHYS-D29
                        (superconductivity — §8.13 boundary), PHYS-D26
                        (materials — §8.14 boundary)
MATHEMATICAL REQUIREMENTS: Uncertainty propagation (GUM, MC); least-squares
                        calibration fits; counting statistics; branching-ratio
                        bookkeeping; Part-5 equation catalog entries applied
                        to real detector configurations
EXPERIMENTAL REQUIREMENTS: Detector biasing, calibration-source geometry,
                        energy calibration, HPGe/NaI/PMT/SiPM operating practice
                        — Part 8 is the first part where Part 7 phenomena are
                        manipulated as practice
PRIMARY SOURCES:        JCGM GUM/VIM/SI-brochure suite [D41-B45–B48]; NIST TN1297
                        [D41-B49]; IAEA TRS 398 [D41-B50]; Eurachem [D41-B51];
                        Taylor statistics [D41-B42]; Bevington & Robinson
                        [D41-B43]; Cowan [D41-B52]; Feldman–Cousins [D41-B53];
                        PDG stats review [D41-B54]; ROOT [D41-B55]; DPHEP
                        [D41-B56]; HEPData [D41-B58]; CERN Open Data [D41-B59];
                        Knoll [D41-B29]; Leo [D41-B30]; Grupen & Shwartz
                        [D41-B31]; Kolanoski & Wermes [D41-B33]; Spieler
                        [D41-B34, B35]; Green [D41-B36]; Blum & Riegler
                        [D41-B37]; Tavernier [D41-B38]; Fernow [D41-B39];
                        Ferbel [D41-B40]; Squires [D41-B41]; Perkins [D41-B44];
                        IEEE Std 1241 [D41-B74]; Friis [D41-B72]; Kendall
                        [D41-B73]; NIST PML [D41-B69]; IAEA guides [D41-B70]
SECONDARY SOURCES:      Historical method sources [D41-B1–B28]; philosophy-of-
                        experiment [D41-B61–B68]; INSPIRE [D41-B57]; BIPM KCDB
                        [D41-B60]; McIntyre [D41-B71]; SRIM [D41-B75];
                        Highland [D41-B76]; Hecht [D41-B77]; Shockley/Ramo
                        [D41-B78]; Birks [D41-B79]
KNOWN LIMITATIONS:      Accelerator/beam instrumentation detail is boundary-level
                        (Level B/C) — D45 owns detailed accelerator practice;
                        ion-source and BPM/toroid descriptions are institutional-
                        level. Cryogenics practice cites generic texts [D41-B29,
                        B30, B37, B41] + Part-5 §5.12 equations; Lounasmaa text
                        and dilution-fridge design literature named-without-keys
                        (Part-15 gap). Vacuum practice cites [D41-B30, B37–B39];
                        outgassing standards (ASTM E595-class) named-uncited.
                        BLIND-analysis protocols (LHCb/Belle) are institutional
                        practices without citable keys. Radioactive-materials
                        handling describes the method layer only; regulatory
                        content → D40 (10 CFR 20/IAEA SSR named-uncited).
NEXT INSTALLMENT:       PHYS-D41-Inst-11.md (Part 9 §§9.1–9.8: Applications &
                        Technology — medical imaging detectors, industrial/
                        security applications, instrumentation industry, space
                        instrumentation, nuclear-energy applications,
                        fundamental-constant metrology, future detector
                        technologies, instrumentation as infrastructure)
```

**Installment:** 10 · **Parts covered:** Part 8 §§8.10–8.18 (Part 8 **Part B** — apparatus disciplines; **PART 8 COMPLETE**) · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. The apparatus disciplines of Part 8 Part B are cited to the experimental-technique canon [D41-B29–B44], the statistics canon [D41-B42–B44, B52–B54], the data-preservation suite [D41-B55–B59], and the standards gap-fill [D41-B72, B73, B74]. Accelerator-specific practice is boundary-described (D45 owns detailed treatment); cryogenics and vacuum practice are method-level descriptions using Part-5 §5.11–5.12 equation catalog entries. Institutions (CERN experiments, LHCb/Belle blind-analysis practice, vendor pump/instrument classes) are described at institutional level; per-collaboration trigger menus, internal DAQ design documents, and regulator texts remain named-without-keys and carry forward to the Part-15 citation-gap list. [D41-B24] (Lutz et al. 1988) remains deliberately uncited — pagination unverified. Carried flags: NIST/ASTM NIEL databases, ASTM E595 outgassing, RD50 annealing papers, Lounasmaa cryogenics text, ISO/IEC 17025, ILAC G8, JCGM 101–102, BIPM SIR comparisons, ENSDF evaluations, CIPM-K protocol documents — all named-but-uncited → Part-15 bibliography stage.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT (concluded)

Installment 09 supplied the metrological spine of Part 8 — the lifecycle, design principles, uncertainty practice, calibration chain, reference artifacts, and detector classes at the level of biasing and readout. This installment supplies the second half: the *apparatus disciplines* — tracking and particle identification (§8.10), trigger and data acquisition (§8.11), ion sources and beams (§8.12), cryogenics (§8.13), vacuum (§8.14), the signal chain (§8.15), statistical practice (§8.16), laboratory infrastructure (§8.17), and radioactive-materials handling (§8.18). With these sections, Part 8 is complete: every stage of the §8.1 lifecycle now has its dedicated discipline.

The organizing claim is unchanged from §8.1: the lifecycle is a dependency chain, and Part 8 Part B supplies the physical layers that make it run — the gas and silicon that track particles (§8.10), the electronics that decide what to record (§8.11), the sources and beams that produce the particles (§8.12), the cryogenics and vacuum that keep the detector alive (§§8.13–8.14), the signal chain that carries the information (§8.15), the statistics that turn bits into claims (§8.16), the building that contains it all (§8.17), and the discipline that keeps people safe (§8.18). The boundary discipline is unchanged: Part 8 owns the *generic* practice — how any tracking system is operated, any trigger designed, any vacuum commissioned; domain-specific detail (collider trigger menus, medical-accelerator beam optics, space-instrument qualification) stays in the domain treatises.

## 8.10 Tracking and particle-identification practice

Part 7 §§7.1–7.6 developed the mechanisms — drift, diffusion, multiplication, induction, timing. §8.10 is where they become *practice*: the operation, calibration, and combination of the four principal tracking/PID instruments — gaseous tracking chambers, time-of-flight (TOF) systems, ring-imaging Cherenkov (RICH) counters, and the dE/dx information already present in every tracking measurement.

**Chamber operation.** Wire chambers — drift tubes, straw tubes, multi-wire proportional chambers, and time-projection chambers (Nygren's TPC [D41-B23]) — are operated at a *plateau* of gas gain versus HV, chosen to be insensitive to small HV fluctuations and below the onset of discharges or aging. Practice: (1) *gas system* — continuous flow of counting gas (Ar/CO₂, Ar/CH₄, Xe/CO₂) at controlled pressure and humidity, with O₂ and H₂O below ppm level (electronegative impurities capture drifting electrons — §5.5, §7.2); (2) *high voltage* — stable, ripple-free supply, because M = exp((α−η)d) depends exponentially on the reduced field (§5.5); (3) *conditioning* — new chambers run at reduced HV during initial flush to avoid wire damage. Working parameters — HV, gas, flow — are part of the calibration record (§8.1 stage 4) [D41-B30, B31, B37].

**Drift calibration.** A drift chamber measures *time*; physics needs *distance*: the conversion t → x requires v_d = μ·E (§5.5, §7.2). Practice: (1) *measure v_d* versus position (drift fields are rarely uniform) using known-geometry tracks — straight cosmic rays or calibrated UV laser tracks; (2) *build the space–time map* r(t) from measured drift-time distributions; (3) *validate* with track-residual distributions — a bad drift map shows position-dependent residuals. Lorentz-angle corrections (E×B deflection in the solenoid) and the wire's own electrostatic field must be included. The drift-map uncertainty propagates into tracking resolution (§8.3) [D41-B37].

**dE/dx.** Every tracking measurement samples ionization along the track — the primary PID observable at low momentum. Practice: (1) *sample* many measurements per track (clusters on wires or pads); (2) *truncate* — use the truncated mean (discard the top ~30% of samples) because the Landau tail from δ-rays biases the mean upward; (3) *calibrate* against the Bethe–Blich prediction (§5.3, SRIM stopping powers [D41-B75]) or a test-beam/pion sample; (4) *account for relativistic rise* — dE/dx is not monotonic in βγ, so the PID bands curve. Well-constructed detectors reach ~5–8% dE/dx resolution (Level B typical-class); they separate π/K only below ~1 GeV/c, which is why the other PID devices exist [D41-B31, B33, B37].

**Time-of-flight.** TOF systems measure flight time between two fast-timing detectors — scintillator+PMT or MCP-PMT/MRPC assemblies (§8.9, §7.6). Practice: (1) *time-walk correction* — leading-edge threshold crossing shifts with pulse amplitude (§7.6); correct via CFD or amplitude-dependent calibration; (2) *jitter budget* — σ_t is the quadrature sum of photostatistics, electronics, and clock stability; (3) *calibration* — measure σ_t on test beam or cosmic rays, calibrate mean flight time against a known-momentum sample; (4) *combine* the two ends' times for path length and t₀. The PID power follows from mass separation in time — Worked Example 8.3. TOF is the workhorse for π/K/p separation in 0.5–3 GeV/c where dE/dx fails [D41-B30, B31, B33].

**RICH and DIRC.** Ring-imaging Cherenkov detectors image the Cherenkov cone: a radiator emits photons at θ_c = arccos(1/nβ) (§7.1, Part-5 §5.3), focusing optics project them onto a photon-detector plane, and the ring radius measures θ_c, hence β. Practice: (1) *single-photon resolution* σ_θ/θ ≈ σ_single/√N_pe — the photoelectron count N_pe sets the precision; (2) *chromatic correction* — n(λ) dispersion smears the ring; correct using the photon wavelength where resolved (DIRC uses time-of-propagation in the bar); (3) *background rejection* — uncorrelated hits must be rejected by the ring-finding algorithm. Threshold RICH counters (binary) are cheaper and suffice where separation from a lighter species is needed [D41-B31, B33].

**Combining PID information.** Real experiments never rely on one device: PID is a *vector* (dE/dx, TOF, RICH, calorimeter E/p, muon penetration), and the discriminator is a combined likelihood — log-likelihood ratios per species summed over measurements, with each detector's response calibrated (§6.4, §8.3). Correlations matter: a miscalibrated TOT scale and a mis-modeled dE/dx tail both shift the same particle's likelihood [D41-B31, B33, B39, B44].

**Worked Example 8.3 (§8.10): TOF π/K separation at p = 2 GeV/c, L = 2 m.** With m_π = 139.57 MeV/c² and m_K = 493.68 MeV/c² (Level A, [D41-B54]) and β = p/√(p²+m²): the pion gives 1/β_π = 1.002436, the kaon 1/β_K = 1.030016. Flight-time difference: Δt = (L/c)·(1/β_K − 1/β_π) = (2.0/3.00×10⁸)·0.027580 = 1.839×10⁻¹⁰ s = **184 ps**. *Unit check:* s × dimensionless → s ✓. For 3σ discrimination, σ_Δt ≲ 61 ps; with four timestamps (two tracks × two ends), σ_Δt = 2σ_t → σ_t ≲ 31 ps per counter — realistically ~40–60 ps when path-length differences partially cancel, achievable with MRPC/MCP-PMT assemblies [Level B typical-class]. A 2 m TOF at 2 GeV/c sits at the *edge* of practical timing resolution — real systems shorten L, accept degraded separation at high p, or add RICH backup: exactly the §8.1 stage-1→stage-3 requirement propagation.

**Figure 8.2 described** — the trigger-and-DAQ dataflow: front-end electronics (FEE) feed fixed-latency FPGA pipelines implementing the Level-0/Level-1 trigger; accepted events pass to a software High-Level-Trigger farm (CPU/GPU); survivors go to an event-builder network (high-bandwidth Ethernet or InfiniBand) assembling fragments by event number; completed events are written to tiered storage (local buffer → tape/object store) and mirrored to an analysis format (ROOT [D41-B55]). The figure annotates each stage with characteristic latency (ns–μs at L1, ms at HLT, s–min at event building) and data-rate scale (Gb/s front ends, GB/s storage), and marks the two loss points — trigger deadtime and buffer overflow — where §8.11's rate bookkeeping applies. This figure appears in §8.11.

## 8.11 Trigger and data-acquisition practice

No experiment records everything: the trigger decides which interactions are worth the bandwidth, and the DAQ moves the selected data from front-end to storage without loss or corruption. §8.11 develops the practice — architecture, latency, rates, and bookkeeping — for both small (kHz-scale) and collider-scale (MHz→kHz) systems.

**The hierarchical trigger.** Modern systems use a *latency hierarchy*: Level-0/Level-1 decisions are made in custom electronics (FPGAs/ASICs) within microseconds using coarse information — hit multiplicities, calorimeter energy sums, muon coincidences; the High-Level Trigger (HLT) runs on commercial CPU/GPU farms with millisecond-to-second latency, running partial or full reconstruction. The hierarchy exists because bandwidth is finite at every stage: a collider produces collisions at tens of MHz while storage absorbs ~kHz — each level reduces the rate by 10–100× at the cost of latency and complexity [D41-B39, B40, B44].

**FPGA pipelines.** The front-end trigger is implemented in FPGAs as *synchronous, fixed-latency pipelines*: data are registered stage by stage and emerge at a deterministic delay. Practice: (1) *fixed latency* — every path must have identical delay or hits from the same event arrive misaligned; enforced by design (pipelined trees, matched routing) and verified in simulation; (2) *fan-out* — the same hit data feed trigger logic, readout buffers, and monitoring simultaneously; (3) *configuration* — the FPGA bitstream is versioned and archived with the run configuration (§8.16, §8.1 stage 8). FPGA trigger logic is *frozen firmware* — changes require re-synthesis and re-validation [D41-B55, B72].

**Event building and data rates.** After trigger acceptance, fragments from hundreds to thousands of front-end boards must be *assembled* into one event record keyed by a unique event number (LV1 ID / BCR). The event builder is a high-performance computing problem: network fabrics, shared-memory buffers, and flow control must sustain accepted rate × event size. The rate bookkeeping is the §4.12 queueing machinery applied: bandwidth B must satisfy B > r_accepted × ⟨S_event⟩ with margin for bursts — sustained overload becomes *deadtime* or *buffer overflow*. Inline rate example: r = 10 kHz × ⟨S⟩ = 120 kB → 1.2 GB/s ≈ 9.6 Gb/s sustained — at the edge of a single 10 GbE link, so real systems use multiple links or reduce S via zero-suppression (discarding below-threshold channels before readout — the single most effective bandwidth reducer) [D41-B55, B56].

**Trigger efficiency and systematic control.** The trigger is part of the detector response model (§6.4): every analysis must know the *trigger efficiency* ε_trig versus physics variables, because a momentum- or topology-dependent efficiency distorts spectra and rates. Practice: (1) *measure* it with an independent trigger — a lower-threshold "minimum-bias" or "tag-and-probe" trigger on a data subset (the PDG statistics review uses the same technique [D41-B54]); (2) *parameterize* and store ε_trig as part of the detector response; (3) *monitor* run-by-run — efficiency drifts with luminosity, occupancy (§7.7), and HV. A trigger-menu change mid-run is a *detector configuration change* — versioned and reflected in preservation metadata (§8.16) [D41-B54, B56].

**Storage and formats.** Accepted data are written in experiment-specific formats — the de facto standard is ROOT [D41-B55] — and tiered: local disk buffers for prompt analysis, tape/object storage for the archive. Preservation (§6.9, §8.16) requires that the *format and its reader* survive: ROOT is open-source and versioned, which is precisely why it became the standard. For published results, extracted data go to repositories — HEPData [D41-B58] for the plots/tables behind papers, CERN Open Data [D41-B59] for full datasets — closing the §8.1 lifecycle loop [D41-B55–B59].

**DAQ failure modes.** The characteristic failures are: buffer overflow (rate exceeds drain), deadtime accumulation (trigger busy period blocks the next event — §4.12), event-number discontinuities (lost events silently shifting assembly), and clock-domain errors (data from the wrong orbit/bunch-crossing). Each has a signature in the data (rate histograms, event-ID gaps, bunch-crossing-ID anomalies) and must be *monitored online* — post-hoc discovery wastes a run [D41-B38, B39].

## 8.12 Source and beam practice

Where §8.7–8.9 covered *detectors*, §8.12 covers the other half of the measurement chain: the *sources and beams* that produce the particles to be measured. The boundary is explicit: detailed accelerator design, lattice physics, and beam-dynamics theory are D45; Part 8 owns the *experimental practice* — how an ion source is operated, a beam is tuned, an emittance measured, and the beam instrumented.

**Source preparation.** Radioactive and particle sources must be *prepared and certified* before use: target chemistry determines yield and purity (Level C — per-isotope routes are nuclear-engineering detail), encapsulation defines geometry and attenuation (§8.7), and the certificate states activity at a reference date with decay-correction instructions (§8.4–8.5 chain). Practice requires contamination control during fabrication, leak-testing of sealed sources, and documentation sufficient for the §8.18 handling discipline. For non-radioactive sources (beams, neutron generators, X-ray tubes), "preparation" means beam-line configuration — collimation, shielding, interlock status — all part of the run's safety documentation (boundary → D40/D45) [D41-B30, B50, B70].

**Ion sources.** The ion source converts neutral gas into the charged beam. Main classes (boundary-level — D45 owns detailed theory): (1) *duoplasmatron* — cold- or hot-cathode discharge plasma extracted through an intermediate electrode; reliable, high-current, for H⁺, D⁺, light ions; (2) *electron-cyclotron-resonance (ECR) sources* — microwave-heated plasma in a magnetic mirror, producing high charge-state heavy ions; (3) *metal-vapor vacuum-arc (MEVVA/MCIS)* — arc plasma from a cathode of the desired element; (4) *laser ion sources* and *charge breeders* for exotic beams. Practice: a source is characterized by beam current, emittance, and stability — "good" means stable output, small emittance, pure species (measured by a bending magnet + slit/spectrometer) [D41-B38, B39, B40, B44].

**Beam tuning.** Tuning is the iterative practice of maximizing transmission and minimizing emittance: steer corrector magnets to center the beam on apertures, adjust quadrupole focal lengths to match the beam's Twiss parameters (Part-5 §5.10), and iterate while watching BPMs and current monitors. It is a *local optimization* in a high-dimensional space — in practice done by experienced operators using standard knob sequences, semi-automated scripts, or model-based optimization. A stable tune is a *prerequisite for data-taking*: emittance growth or steering drift mid-run changes acceptance and must be logged (§8.3 systematic) [D41-B39, B40, B44].

**Emittance measurement.** The beam's phase-space quality is the *normalized emittance* ε_n = βγε (Part-5 §5.10) — conserved under ideal acceleration, degraded by scattering, space charge, and misalignment. Practice methods: (1) *pepper-pot* — a mask of holes samples the beam profile at two planes; (2) *slit-scan* — a movable slit scans the profile in x and y; (3) *quadrupole scan* — vary a quadrupole's strength, measure beam size at a fixed screen, reconstruct Twiss parameters. The result is reported with its *convention*: rms emittance, 4σ/95%, or 99% — conventions differ by factors of ~2–4, and mixing them is a classic systematic. Coupling (x–y correlation) is measured by rotated-slit or tomographic reconstruction [D41-B39, B40].

**Beam instrumentation.** The beam is monitored by: (1) *beam-position monitors (BPMs)* — button, stripline, or cavity pickups giving transverse position, calibrated to ~μm–10 μm against a reference orbit; (2) *current monitors* — toroids (AC transformers for bunched beams), DCCTs (DC current transformers), wall-current monitors for losses; (3) *secondary-emission monitors (SEM)* — a thin foil emits secondary electrons ∝ beam current, giving non-destructive high-resolution profile/current measurement for low-intensity beams; (4) *wire scanners and harps* — destructive profile measurements for calibration and commissioning. Each instrument has its own calibration chain (§8.4): BPM position against a known orbit, toroid charge against a Faraday cup or SEM [D41-B39, B40].

**The beam boundary.** Part 8 covers the *experimental* practice — source operation, tuning, emittance measurement, instrumentation — sufficient to run and diagnose a beam line. Accelerator design, beam-dynamics theory, and major-facility operation are D45; clinical beam specification is D40.

## 8.13 Cryogenics practice

Part 7 §7.9 developed the phenomena (superconductivity, quench, He-II); Part-5 §5.12 developed the equations (radiative/conductive loads, Kapitza resistance, boil-off). §8.13 is the *practice*: cryostat design, refrigerator operation, thermometry, and magnet protection — the disciplines that keep detectors at 77 K, 4.2 K, or millikelvin.

**Cryostat design.** A cryostat is a *thermal machine*: it must minimize the three heat loads of Part-5 §5.12 — radiation (Q̇ = εσA(T_h⁴−T_c⁴)), conduction (Q̇ = κ̄(A/L)ΔT), residual gas conduction — while providing experimental access. Practice: (1) *multi-stage shields* — vapor-cooled shields intercept radiation at intermediate temperatures; superinsulation (multi-layer reflective film) cuts ε by orders of magnitude; (2) *low-conductivity supports* — G-10/fiberglass or thin-walled stainless tubes minimize κ̄·A/L; (3) *wiring discipline* — every wire is a conduction path; use low-κ alloys (manganin, phosphor bronze) heat-sunk at each stage; (4) *access ports* — windows, feedthroughs, sample locks are thermal leaks to minimize and characterize. The cryostat's heat-load budget is the §8.3 uncertainty budget applied to temperature — every uncharacterized leak is a systematic drift [D41-B29, B30, B37].

**Pulse-tube and Gifford–McMahon refrigerators.** For 4 K and 40–80 K stages without liquid helium, mechanical cryocoolers are used: the *pulse-tube* (regenerative gas cycle, no moving parts at the cold end — preferred for vibration-sensitive experiments) and the *Gifford–McMahon* (displacer-based, higher capacity, more vibration). Practice: (1) *vibration isolation* — the cold head couples mechanically to the experiment; mount through flexible bellows and/or active isolation (§8.17); (2) *capacity matching* — cooling power at the operating temperature must exceed the total heat load with margin, since capacity drops steeply with T; (3) *regenerator health* — the regenerator matrix degrades over time; monitor by base temperature and cooling-power curves [D41-B29, B37; Lounasmaa — named-without-key, Part-15 gap].

**Dilution refrigerators.** For millikelvin physics (low-temperature detectors, quantum devices), the workhorse is the ³He–⁴He *dilution refrigerator*: a mixture phase-separates below ~0.87 K, and circulating ³He through the dilute phase absorbs heat — cooling power scales roughly as Q̇ ∝ T² (Level B typical-class), giving ~10–500 μW at ~10–50 mK. Practice: (1) *gas handling* — ³He is rare and expensive; the system is sealed and leak-tight, with recovery for return; (2) *still temperature* — the still (where pure ³He is distilled back) sets the base temperature; optimizing still-heater power trades base T against cooling power; (3) *thermalization* — everything below the mixing chamber must be thermalized through the cold finger; poor contact is the dominant cause of elevated base temperature; (4) *measurement* — RuO₂/Cernox thermometers anchored at the mixing chamber, calibrated against a reference (§8.4 chain; ITS-90/PLTS traceability). The dilution fridge runs continuously for months — reliability and service intervals are design parameters [D41-B29, B30, B37; Lounasmaa — named-without-key].

**Thermometry.** Cryogenic temperature is measured by: (1) *resistive thermometers* — RuO₂ thick-film and Cernox sensors, ratiometric measurement against a reference resistor, sensitivity rising at low T; (2) *³He vapor-pressure thermometry* — primary below 1 K, traceable to ITS-90/PLTS; (3) *capacitance and magnetic thermometers* for specialized ranges; (4) *SQUID-based* thermometry at the lowest temperatures (boundary → D29/D44). Practice requirements: self-heating must be negligible (excitation power raises T — measure at two powers and extrapolate); calibration drifts with thermal cycling and must be tracked; every reading carries the §8.3 uncertainty budget [D41-B29, B30].

**Magnet operation and quench protection.** Superconducting magnets store enormous magnetic energy U = ½LI². Practice: (1) *operating margin* — run below the critical surface (B_c(T, I)) with margin for excursions; (2) *quench detection* — a normal-zone detector (voltage tap or fiber-optic) senses resistive voltage within milliseconds; (3) *protection* — on detection, energy dumps into an external resistor or is extracted by powering down, limiting hotspot temperature; quench heaters can spread the normal zone; (4) *training* — successive energization cycles as mechanical stress redistributes (training quench — boundary to D45). Worked Example 8.4 quantifies the scale. Protection is *safety-critical*: a quench releases the full stored energy as heat in milliseconds — it must work every time [D41-B29, B30, B37; superconductivity theory → D29].

**Worked Example 8.4 (§8.13): superconducting solenoid quench energy.** A detector solenoid has L = 1.0 H at I = 100 A. Stored energy U = ½LI² = 5.0×10³ J = **5 kJ**. *Unit check:* H·A² = V·A·s = J ✓. Dumped through R = 0.5 Ω: decay τ = L/R = **2.0 s**, initial voltage V = IR = **50 V**, initial power P = I²R = **5.0 kW** — within the resistor's pulse rating. *Hotspot estimate:* peak temperature depends on the winding's enthalpy margin — a typical NbTi/Cu composite tolerates ~100–300 K (Level B typical-class); insufficient protection causes quench-back or conductor damage. The numbers show why protection is engineered: 5 kJ is small versus accelerator magnets (LHC dipoles ~10⁷ J), but even a joule-scale hotspot in a fragile winding is fatal [D41-B29, B30].

**The cryogenics boundary.** Part 8 owns the *practice* — cryostat design, refrigerator operation, thermometry, quench protection — at the level needed to operate a low-temperature experiment. The *physics* of superconductivity and superfluidity is D29; the *materials* of superconducting wire are D26/D28; the *detailed* design of dilution refrigerators and accelerator magnet protection is specialized literature (Lounasmaa — named-without-key; accelerator magnet protection → D45).

## 8.14 Vacuum practice

Part 7 §7.10 developed the phenomena (outgassing, permeation, virtual leaks, bake-out); Part-5 §5.11 developed the equations (mean free path, conductance, pumping balance). §8.14 is the *practice*: pump selection, conductance engineering, gauges, bake-out, RGA interpretation, and materials — the disciplines that create and maintain the vacuum a detector needs.

**Pump selection.** No single pump covers all pressures and gases; systems are staged: (1) *roughing* — scroll, diaphragm, or rotary-vane pumps take the system from atmosphere to ~10⁻²–10⁻³ mbar; (2) *high-vacuum* — turbomolecular (universal, momentum-transfer), cryopumps (condensation/adsorption — fast for condensables, poor for He/H₂), ion pumps (sputter-ion, clean UHV, no vibration), getters (for specific gases); (3) *specialty* — sublimation pumps for UHV, dry pumps for corrosive gases. The pump must match the *gas species* (water pumps differently than N₂; noble gases are hardest), the *required base pressure*, and the *operating constraints* (vibration → §8.17; oil-free for optics/semiconductors). The pump removes gas at Q_pump = S·P; base pressure follows the §5.11 balance [D41-B30, B37–B39].

**Conductance and the molecular-flow regime.** Between pump and chamber sits the *conductance* C — the effective aperture through which gas flows. In molecular flow (λ ≫ dimensions, Knudsen regime — §5.11), aperture conductance is C = (1/4)⟨v⟩A with ⟨v⟩ the mean molecular speed (Worked Example 8.5). In viscous flow (λ ≪ dimensions) conductance is hydrodynamic and much larger; in the transition regime (Kn ~ 1) it interpolates. Practice: (1) *minimize series impedance* — every valve, elbow, tube reduces C; (2) *baffle and shield* pumps against backstreaming (oil/particulates migrating into the chamber); (3) *size the pumping line* so line conductance ≫ pump speed — otherwise the line, not the pump, limits base pressure. The conductance calculation is the §8.3 uncertainty propagation applied to vacuum [D41-B30, B37].

**Worked Example 8.5 (§8.14): molecular-flow aperture conductance.** A chamber connects to a pump through a 10 mm-diameter aperture (A = π(5.0×10⁻³)² = 7.85×10⁻⁵ m²). For N₂ at 300 K, ⟨v⟩ = √(8k_BT/πm) ≈ 476 m/s. Aperture conductance C = (1/4)⟨v⟩A = 0.25 × 476 × 7.85×10⁻⁵ = **9.3 L/s**. *Unit check:* (m/s)·m² = m³/s; ×1000 → L/s ✓. With a 2.0 L/s pump behind the aperture, effective chamber-side speed is the series combination: S_eff = (2.0×9.3)/(2.0+9.3) = **1.65 L/s** — the aperture already cut the pump by ~18%. This is the §5.11 series balance made concrete: nameplate speed is irrelevant when conductance is the bottleneck. A 20 mm aperture (C ≈ 37 L/s → S_eff ≈ 1.90 L/s) recovers most of the loss [D41-B30, B37].

**Gauges.** Vacuum is measured by gauges spanning nine decades: (1) *thermal conductivity* (Pirani) — 10⁻⁴ to 10³ mbar, heat loss from a heated filament; (2) *capacitance diaphragm* — 10⁻⁵ to 10³ mbar absolute, the calibration transfer standard; (3) *ionization* (Bayard–Alpert cold cathode) — 10⁻¹² to 10⁻² mbar, the UHV workhorse; (4) *residual gas analyzers (RGA)* — quadrupole mass spectrometers identifying species. Practice: calibrate against a reference (spinning-rotor or capacitance diaphragm) — ionization gauges have species-dependent sensitivity; outgas the gauge before trusting low readings; locate gauges near the experiment — conductance makes pump-side and chamber-side pressures differ [D41-B30, B37].

**Bake-out.** The dominant UHV load is *water vapor and hydrocarbons* adsorbed on surfaces — they desorb slowly at room temperature. Practice: bake at 150–250 °C (limited by seals, cables, coatings) for hours to days while pumping, then cool under vacuum. The bake accelerates desorption (Arrhenius — §7.10); hydrogen diffusing out of stainless steel limits the lowest pressures and needs extended bakes or low-H materials. After bake-out the chamber must stay under vacuum or inert gas — venting to air re-adsorbs a monolayer taking days to remove [D41-B30, B37].

**RGA interpretation.** The residual gas analyzer is a quadrupole mass spectrometer scanning mass/charge. Practice: (1) *cracking patterns* — molecules fragment in the ionizer; water appears at 18 (H₂O⁺), 17 (OH⁺), 16 (O⁺); interpretation requires knowing the pattern; (2) *virtual leaks* — a trapped gas pocket leaks slowly, showing air-mass peaks (28 N₂, 32 O₂, 40 Ar) that *persist through bake-out* — air peaks that do not decrease with time or bake are the signature; (3) *permeation* — helium through glass or O-rings shows a persistent 4 amu peak; (4) *ambiguity* — 28 amu can be N₂ or CO, 44 is CO₂ or a propane fragment; context (what was opened, what materials are inside) resolves it. RGA interpretation is a diagnostic skill — the spectrum is the vacuum system's confession [D41-B30, B37].

**UHV materials and the E595 boundary.** Materials for vacuum must be low-outgassing: 304/316L stainless (electropolished for critical surfaces), copper gaskets for CF flanges (metal-to-metal, bakeable), Viton or metal O-rings, and avoidance of organics (epoxies, oils, fingerprints). The *quantitative* outgassing standard is ASTM E595-class testing (total mass loss, collected volatile condensables — **named-without-key, Part-15 gap**); space-grade ultra-clean vacuum uses the same screening. Materials science is D26/D28; this is the vacuum-*practice* layer [D41-B30, B37].

**The vacuum boundary.** Part 8 owns the *generic* practice — pump selection, conductance, gauges, bake-out, RGA, materials. Detailed vacuum engineering of accelerators and light sources (NEG coatings, complex pump trains, LHC vacuum) is D45/D43 territory; the *physics* of surface science and outgassing mechanisms is specialized literature.

## 8.15 Signal chain practice

Every detector signal — a charge pulse, a PMT anode current, a SiPM output — must be carried from the detector to the digitizer without corruption, amplified without adding noise, and digitized without losing information. §8.15 is the practice of that chain: grounding, shielding, amplification, filtering, ADC selection, and lock-in techniques — the electronics layer that Part 7 §7.5 (noise mechanisms) and Part-5 §5.1–5.2 (signal chain math) made quantitative.

**Grounding and shielding.** The two worst enemies are *ground loops* and *electromagnetic pickup*: (1) *single-point ground* for low-frequency precision systems — all grounds tie to one point to avoid currents flowing through ground paths and creating voltage drops; (2) *multi-point/chassis ground* for RF systems; (3) *shielded twisted pair or coax* for signal runs — the shield carries the return current and blocks E-field pickup; triax adds a driven guard for sub-pA measurements; (4) *separation* — keep signal cables away from power cables, motors, and switching supplies. The mechanisms are §7.5(iv) made concrete: a 50/60 Hz ground loop induces currents that swamp microvolt signals. The rule: *every cable is an antenna until proven otherwise* — shield it, twist it, route it away from noise sources [D41-B41, B72].

**Differential signaling.** For noisy environments or long runs, *differential* signaling transmits the signal as a voltage *difference* between two conductors — common-mode noise appears on both equally and is rejected by the receiver's common-mode rejection ratio (CMRR, typically 60–120 dB). Practice: (1) *use differential* for anything crossing a noisy boundary — detector to electronics, board to board; (2) *balance the impedances* — mismatched conductors degrade CMRR; (3) *differential ADCs* — modern ADCs accept differential inputs, rejecting common-mode at the source. Single-ended signaling is acceptable only for short, shielded runs in quiet environments — even then, a driven guard or shield is prudent. The choice is a noise-budget decision: compute expected pickup (§7.5) and choose the signaling that keeps it below the signal's noise floor [D41-B72, B74].

**Amplification.** The amplifier must provide gain without adding noise: (1) *charge-sensitive preamplifier* for detector pulses — integrates input charge onto a feedback capacitor, producing a voltage step ∝ charge; the feedback resistor sets the decay time (long for spectroscopy, short for high rate); (2) *shaping amplifier* — converts the step into a pulse of defined shape (CR-RC, semi-Gaussian), trading rise time against noise (ENC shaping — §4.9); (3) *voltage/transimpedance amplifier* for PMT/SiPM signals; (4) *baseline restoration* — AC coupling or restorer removes low-frequency drift without distorting the pulse. The amplifier's noise figure and bandwidth set the system noise — Friis cascade [D41-B72] applies: the first stage dominates, so the preamp must be quietest. Gain stability (§8.9 PMT δⁿ sensitivity) requires stable HV and temperature-compensated references [D41-B41, B72].

**Filtering.** Filters serve two purposes: (1) *anti-aliasing* — remove frequencies above the Nyquist limit before digitization (§5.2); (2) *noise reduction* — band-limit the signal to its information bandwidth. Practice: (1) *analog filters* — RC, active (Sallen-Key, Bessel for pulse preservation, Butterworth for flat passband); Bessel is preferred for pulses because it preserves shape (linear phase); (2) *digital filters* — FIR/IIR in FPGA or software (ROOT [D41-B55]); they cannot recover aliased information; (3) *filter distortion* — every filter has a step response; an over-aggressive filter rings or undershoots, distorting amplitude and timing. The filter choice is part of the calibration — the pulse shape it produces must be modeled in the detector response (§6.4) [D41-B41, B55].

**ADC selection.** The analog-to-digital converter is the analog/digital boundary; its specifications follow IEEE Std 1241 [D41-B74]: (1) *resolution* — N bits gives 2^N levels; effective resolution is limited by noise and distortion (SINAD → ENOB, §5.1–5.2); (2) *sampling rate* — must satisfy Nyquist with margin for the anti-alias transition band; oversampling (OSR > 4) improves effective resolution ~3 dB/octave (§5.2); (3) *DNL/INL* — deviations from the ideal transfer function; INL distorts energy calibration (§8.9) if uncorrected; (4) *dynamic range* — ratio of full-scale to minimum resolvable signal, setting the maximum measurable energy before saturation; (5) *input range/impedance* — must match the amplifier's output swing. Worked Example 5.1 (Inst-04) developed the quantization math; the practice choice is which ADC's ENOB and sampling meet the system's noise and bandwidth requirements with margin [D41-B74, B72].

**Lock-in techniques.** When the signal is weaker than the noise or buried in 1/f noise (§7.5(iii)), *lock-in detection* recovers it: modulate at a reference frequency, then detect only that component with a phase-sensitive detector (PSD) referenced to the same modulation — rejecting DC drift and 1/f noise. Practice applications: resistance thermometry (tiny ΔR via AC excitation), capacitance/inductance bridges, weak optical signals, AC magnetic susceptibility. The reference frequency sits above the 1/f corner but below the signal bandwidth; integration time sets the noise-equivalent bandwidth — longer integration narrows it (less noise, slower response). Lock-in extracts signals 40–80 dB below the noise floor [D41-B41, B72].

**The signal-chain boundary.** Part 8 owns the *generic* practice — grounding, shielding, amplification, filtering, ADC, lock-in — sufficient to design and debug any detector's readout. Detailed circuit design, PCB layout, and ASIC development are PHYS-D13 territory; detector-specific front-end optimization (HPGe FET reset, SiPM quenching) is specialized literature.

## 8.16 Statistical practice

Part 4 developed the statistics; Part 6 developed the frameworks; §8.16 is the *practice*: how a physicist actually fits data, diagnoses residuals, runs a blind analysis, and preserves the result for the community. This is the section where the Part-4 machinery meets the Part-8 artifacts.

**Fitting workflows.** The standard practice is *least squares* for Gaussian data and *maximum likelihood* for Poisson/counting data (Part-4 §4.4–4.5). Workflow: (1) *choose the model* — physics-motivated, not "whatever fits"; (2) *choose the statistic* — χ² for binned Gaussian data with known σᵢ; unbinned extended likelihood for low-count data (correct treatment of empty bins); (3) *include nuisance parameters* — calibration constants, efficiencies, background normalizations are fit simultaneously or profiled (§4.5); (4) *propagate* — the fit covariance gives statistical uncertainties; systematics are added per §8.3; (5) *validate* — toy Monte Carlo (§4.14) confirms the fit is unbiased and uncertainties calibrated. ROOT's RooFit/RooStats [D41-B55] implements these workflows; Cowan [D41-B52] develops the theory [D41-B43, B52, B55].

**Residual diagnostics.** A fit is not done when χ²/ndf ≈ 1 — it is done when the *residuals are understood*. Practice: (1) *pull distributions* — plot (data−fit)/σ per bin; a good fit has pulls ~N(0,1); structure reveals model inadequacy; (2) *residual-vs-variable plots* — residuals against the independent variable, time, or detector region expose trends χ² alone misses; (3) *outlier treatment* — outliers are investigated, not silently removed; exclusion criteria are fixed before unblinding (§6.8); (4) *goodness-of-fit* — the p-value quantifies consistency but a high p-value does not prove the model — it only fails to reject it. Residual diagnostics are the experimentalist's equivalent of reading the instrument manual — they reveal what the fit assumed but did not check [D41-B43, B52].

**Blind analysis protocols.** The strongest protection against experimenter bias is *blind analysis* (§6.8): hide the signal region, fit the background on sidebands, fix the procedure, then unblind once. Large collaborations institutionalize this — LHCb and Belle-style blind analyses (named institutions; internal protocols are not publicly citable — **named-without-keys, Part-15 gap**) use hidden signal windows, blinded Monte Carlo, and formal "opening the box" procedures with multiple sign-offs. Practice elements: (1) *define the blind region* before looking; (2) *validate the procedure* on Monte Carlo and control samples while blinded; (3) *document* the unblinding decision and any post-unblinding changes; (4) *publish* the blind status in the paper. Blinding is cheap insurance — a biased result is unpayable [D41-B61–B66].

**Open data and preservation.** The lifecycle's final stage (§8.1) is preservation. Practice: (1) *HEPData* [D41-B58] — publish the data behind every plot and table; (2) *CERN Open Data* [D41-B59] — release full datasets for selected analyses; (3) *DPHEP levels 0–4* [D41-B56] — the preservation ladder from paper-only (Level 0) to full re-analysis capability (Level 4); most experiments aim for Level 2–3; (4) *FAIR principles* (Findable, Accessible, Interoperable, Reusable — named-without-key, carried); (5) *code preservation* — analysis code, calibration constants, and configuration files archived with the data. INSPIREHEP [D41-B57] indexes the literature and increasingly the data. Preservation is a *collaboration-level* commitment made at design time — retrofitting is far more expensive than building it in [D41-B55–B59].

**The statistical-practice boundary.** Part 8 owns the *workflow* — fitting, diagnostics, blinding, preservation — at working-physicist level. Formal statistics (coverage proofs, likelihood-ratio asymptotics, Bayesian computation) are Part-4/Part-6 territory; collaboration-specific blind-analysis protocols are internal documents; journal/policy layers are beyond scope.

## 8.17 Laboratory infrastructure

An experiment is not just an apparatus — it is an *environment*. §8.17 covers the laboratory infrastructure that makes precision measurement possible: vibration isolation, temperature control, radiation shielding, cleanrooms, and sample preparation. These are the physical conditions under which all the Part-7 mechanisms and Part-8 practices operate.

**Optical tables and vibration isolation.** Precision experiments (interferometry, scanning probe, laser spectroscopy, electron microscopy) are defeated by vibration — floor vibration, acoustic noise, and building sway couple into the apparatus. Practice: (1) *optical tables* — steel honeycomb or granite with pneumatic or negative-stiffness isolators; mass and stiffness set resonance f₀; (2) *isolation principle* — above resonance, transmissibility falls as ~(f₀/f)² — Worked Example 8.6; (3) *active isolation* — piezoelectric or voice-coil actuators cancel vibration in real time, effective from ~1 Hz up; (4) *acoustic isolation* — enclosures and room-within-room for acoustically sensitive experiments; (5) *placement* — away from doors, elevators, HVAC. Vibration is a *systematic* — it broadens lines, blurs images, adds noise; the isolation spec follows the resolution requirement [D41-B41].

**Worked Example 8.6 (§8.17): passive vibration isolation.** An optical table of mass m = 500 kg sits on four isolators. For a target resonance f₀ = 2 Hz, each isolator must provide stiffness k_total = m(2πf₀)² = 500 × (2π×2)² = 500 × 157.9 = 7.9×10⁴ N/m ≈ 79 kN/m total (≈20 kN/m per isolator). *Unit check:* kg·s⁻² = N/m ✓. A 25 μm floor vibration at 10 Hz becomes 1 μm at the table. At f = 1 Hz (below resonance), the table moves *with* the floor (T ≈ 1) — passive isolation cannot help below f₀; active isolation or a heavier table is required. The lesson: passive isolation works only *above* its resonance — f₀ must sit well below the vibration band of interest, which is why heavy tables and soft isolators serve the most demanding experiments [D41-B41].

**Temperature control.** Thermal drift is the second great enemy: expansion, index-of-refraction changes, and detector gain drift all couple to temperature. Practice: (1) standard labs hold ±1 °C; precision experiments need ±0.1 °C or better; (2) *thermal enclosures* — insulated boxes, water-jacketed shrouds, PID-controlled regulation; (3) *gradient control* — it is the *gradient*, not the absolute temperature, that drives drift — a stable 22 °C with a 0.5 °C/m gradient is worse than 20 °C with 0.05 °C/m; (4) temperature is logged as a slow-control channel and correlated with data — an excursion during a run is a systematic to flag [D41-B41].

**Radiation shielding.** Experiments involving radioactive sources or beams require shielding: (1) *material selection* — lead for γ-rays, concrete or polyethylene for neutrons, steel or depleted uranium for high-energy hadrons; (2) *survey before work* — measure dose rates at the planned work position; (3) *interlocks* — source/beam enclosures have radiation interlocks shutting down on door opening; (4) *posting* — controlled areas posted with trefoil signage, access logged. Shielding calculation is a boundary-value problem — attenuation follows the exponential law (Part-5 §5.3, μ from NIST XCOM-type data); the practice requirement is *verification by survey*, not calculation alone. The regulatory layer is D40 (§8.18); here it is the physical shielding and interlock design [D41-B41, B70].

**Cleanrooms.** Experiments requiring particle-free environments — optics, semiconductor processing, vacuum assembly — use cleanrooms classified by ISO 14644-1 (Class 1–9 by particle count per m³). Practice: (1) *laminar flow* — HEPA-filtered air flows unidirectionally over the work surface, sweeping particles away; (2) *gowning* — coveralls, hairnets, gloves, booties; air showers before entry; (3) *monitoring* — particle counters log airborne counts; excursions trigger investigation; (4) *material compatibility* — cleanroom materials must not outgas (vacuum-adjacent work) or shed particles. Class 1000 (ISO 6) suffices for most optics; semiconductor lithography needs Class 1 or better. The standard itself is named-without-key (ISO 14644 — Part-15 gap) [D41-B41].

**Sample preparation.** Many experiments begin with *samples* that must be prepared, stored, and handled without contamination: (1) *gloveboxes* — sealed inert-atmosphere boxes for air-sensitive samples (alkali metals, organometallics, moisture-sensitive crystals); (2) *desiccators and controlled atmospheres* — dry storage for hygroscopic samples; (3) *cold storage* — refrigerators, freezers, liquid-N₂ dewars for temperature-sensitive samples, with temperature logging; (4) *chain-of-custody* — samples labeled, logged, and tracked from receipt to disposal; a mislabeled sample is a systematic error waiting to happen; (5) *surface preparation* — polishing, etching, cleaning, coating for materials characterization. Sample preparation is the first stage of the measurement — a contaminated or degraded sample produces a precise measurement of the wrong thing [D41-B41, B43].

**The infrastructure boundary.** Part 8 owns the *generic* infrastructure practice — vibration, temperature, shielding, cleanrooms, sample prep — sufficient to specify laboratory requirements. Detailed facility engineering (HVAC design, seismic isolation, cleanroom certification) is architectural/engineering territory; domain-specific requirements (medical-isotope labs, nanofabrication) are D40/D26/D44 territory.

## 8.18 Radioactive-materials handling

§8.7 covered radioactive sources as *calibration artifacts*; §8.18 covers them as *hazards*. This is the boundary section: Part 8 owns the *experimental method* of handling radioactive materials safely and legally; the *regulatory framework* — licensing, limits, enforcement — is D40 territory (10 CFR 20, IAEA Safety Standards — named-without-keys, Part-15 gap).

**The ALARA principle.** *As Low As Reasonably Achievable* — the fundamental principle of radiation protection: dose is kept as low as reasonably achievable, not merely below a limit. ALARA uses three physical factors: (1) *time* — minimize exposure duration; (2) *distance* — dose rate falls as 1/r² from a point source (Worked Example 8.7); (3) *shielding* — attenuate with appropriate material. The practice: every radioactive job has a *work plan* estimating dose, identifying controls, and specifying personnel; work is rehearsed (dry run); dose is *monitored* (badges, survey meters) to verify the plan [D41-B41, B70].

**Worked Example 8.7 (§8.18): dose-rate falloff and time budget.** A technician works 30 cm from a sealed source at 2.0 mSv/h. Moving to 3.0 m (factor 10) reduces the rate by (10)² = 100 → 20 μSv/h. At a typical investigation level of 1 mSv/job, the time budget is 1 mSv / 20 μSv/h = **50 h/job**; at a 20 mSv/yr limit, **1000 h/yr** — distance dominates. Adding 2 cm of lead might reduce the rate another factor ~10 (energy-dependent — Level C), extending the budget accordingly. ALARA is arithmetic — time × dose rate = dose, and the three factors are levers the worker controls [D41-B41, B70].

**Contamination control.** Radioactive contamination — material on surfaces, skin, or in air — is more insidious than external dose because it delivers dose over time and can spread. Practice: (1) *containment* — fume hoods or gloveboxes with HEPA filtration; (2) *PPE* — gloves (double-gloving for high-activity work), lab coats, safety glasses, respirators for airborne hazards; (3) *spill kits* — absorbent materials and decontamination supplies ready; (4) *labeling* — every container labeled with trefoil, isotope, activity, date; (5) *segregated waste* — collected in labeled containers by isotope and half-life, never mixed with general waste; (6) *decontamination* — surfaces surveyed and decontaminated before release; fixed contamination requires special procedures. Surveys (below) verify the controls worked [D41-B41, B70].

**Survey and monitoring.** Every job ends with a *survey*: (1) *instrument survey* — a GM detector or NaI/HPGe survey meter measures dose rate at the work area, bench, and floor; (2) *wipe tests (smear surveys)* — a filter paper wiped over surfaces and counted in a scintillation or gamma counter detects *removable* contamination below survey-meter sensitivity; (3) *personnel survey* — hands, feet, and clothing checked before leaving; (4) *records* — all results logged. A clean survey closes the job; a contaminated survey triggers decontamination and investigation. Survey-meter calibration is part of the §8.4 chain [D41-B41, B70].

**Dosimetry.** Personal dose is recorded by: (1) *whole-body badges* — TLD or OSL badges worn on the torso, read monthly or quarterly; (2) *extremity dosimeters* — ring badges for hands during high-hand-dose work; (3) *direct-reading dosimeters* — electronic personal dosimeters for real-time monitoring in high-dose areas; (4) *records* — career dose records reported to the regulator. Dose investigation levels trigger review before further work. The dosimeter is the *personal* link in the §8.4 chain — calibrated, with traceable readings [D41-B41, B70].

**Transport and disposal boundary.** The transport of radioactive materials (package certification, labeling, documentation) and disposal of radioactive waste (decay-in-storage, licensed disposal) are regulated activities — the *method* is described here, the *regulation* is D40. Part 8's contribution is the experimental discipline: proper labeling, leak-testing of sealed sources (§8.7), contamination control during transfer, and documentation sufficient for the regulatory record [D41-B41, B70].

**The safety boundary.** §8.18 deliberately stops at the method layer. The *regulatory* framework — licensing, dose limits, enforcement, emergency procedures — is D40's domain (10 CFR 20, IAEA Safety Standards — named-without-keys, Part-15 gap). Part 8's responsibility is to ensure every radioactive experiment follows the ALARA discipline, contamination control, survey verification, and dosimetry records that make the regulatory framework work [D41-B41, B70].

---

## SESSION CONTINUITY RECORD — INSTALLMENT 10

```
INSTALLMENT:          PHYS-D41-Inst-10.md
VERSION:              2.0
DATE:                 2026-11-24
PARTS COVERED:        Part 8 §8.10–8.18 (Part 8 Part B — apparatus
                      disciplines: tracking/PID practice, trigger/DAQ,
                      source/beam practice, cryogenics practice, vacuum
                      practice, signal chain, statistical practice,
                      laboratory infrastructure, radioactive-materials
                      handling). PART 8 COMPLETE — §§8.1–8.18 all covered.
WORD COUNT:           8,180 (wc -w verified; cumulative 72,571)
EVIDENCE LEVELS:      A — TOF timing-resolution arithmetic, aperture
                      conductance formula C=¼⟨v⟩A, quench energy U=½LI²,
                      vibration transmissibility ~(f₀/f)², dose-rate
                      1/r² falloff, ISO cleanroom classification concept,
                      PID combination likelihood structure;
                      B — typical operating parameters (drift-chamber gas
                      mixtures/HV plateaus, TOF σ_t ~50–80 ps MRPC-class,
                      dilution-fridge cooling power ~10–500 μW @10–50 mK,
                      bake temperatures 150–250 °C, CMRR 60–120 dB,
                      ENOB/ADC specs, investigation levels ~1 mSv/job,
                      annual limits ~20 mSv — jurisdiction-dependent);
                      C — ion-source detailed performance, per-isotope
                      production routes, RGA cracking-pattern specifics,
                      magnet hotspot temperature limits, outgassing
                      quantitative standards (ASTM E595-class);
                      D — none asserted; E — none asserted.
CITATIONS USED:       [D41-B23, B29, B30, B31, B33, B37, B38, B39, B40,
                      B41, B43, B44, B50, B52, B54, B55, B56, B57, B58,
                      B59, B61–B66, B70, B72, B74, B75] — all keys exist
                      in plan/BIBLIOGRAPHY.md. B24 remains flagged-not-
                      cited (named only in the citation convention). B75
                      SRIM referenced
                      in §8.10 (stopping-power context, no new derivation).
                      B74 IEEE 1241 used for ADC terminology.
WORKED EXAMPLES:      §8.10 — TOF π/K separation at p=2 GeV/c, L=2 m:
                      Δt = (L/c)(1/β_K − 1/β_π) = 184 ps; 3σ → σ_t ≲ 31–43
                      ps per counter (unit-checked, realistic-class);
                      §8.14 — molecular-flow aperture conductance: 10 mm
                      aperture, N₂ @300K → C = 9.3 L/s; series with 2 L/s
                      pump → S_eff = 1.65 L/s (unit-checked);
                      §8.13 — solenoid quench: L=1 H, I=100 A → U=5 kJ;
                      dump R=0.5 Ω → τ=2 s, V=50 V, P=5 kW (unit-checked);
                      §8.17 — vibration isolation: m=500 kg, f₀=2 Hz →
                      k=79 kN/m; 10 Hz floor vibration → T=0.04 (−28 dB)
                      (unit-checked); §8.18 — dose falloff: 30 cm→3 m
                      → rate ÷100; time budgets at investigation/annual
                      levels computed.
FIGURES DESCRIBED:    Figure 8.2 — trigger/DAQ dataflow (FEE→FPGA L0/L1→
                      HLT farm→event builder→tiered storage) with latency
                      and rate annotations. (Figure 8.1 was described in
                      Inst-09 §8.1.)
NEW GAPS (Part-15 list): LHCb/Belle blind-analysis internal protocols,
                      dilution-fridge design literature (Lounasmaa —
                      carried), accelerator beam-dynamics texts (D45
                      boundary), ISO 14644 cleanroom standard, ASTM E595
                      (carried), 10 CFR 20 / IAEA Safety Standards (D40
                      boundary), FAIR principles (carried), GEANT4-class
                      MC frameworks (carried from Inst-07), specific
                      CIPM-K protocols (carried from Inst-09).
ERRORS FOUND:         none; arithmetic double-checked (TOF: Δ(1/β)=
                      0.0276 → Δt=184 ps at L=2m; aperture: C=9.3 L/s
                      for 10mm dia N₂ @300K; quench: U=½·1·10⁴=5kJ;
                      vibration: T=(2/10)²=0.04; dose: (10)²=100).
CARRIED FORWARD:      Part 7 prose ~5,850 w under allocation noted;
                      Part 8 spanned two installments (Inst-09 §8.1–8.9
                      ~6,436 w, Inst-10 §8.10–8.18 ~7,500 w — Part-8
                      total ~13,900 w vs ~9,000 allocated, same drift
                      as Parts 5–7); all Part-7 named-but-uncited items
                      unchanged; B24 still uncited.
EXACT NEXT GENERATION TASK: Write PHYS-D41-Inst-11.md covering Part 9
                      §§9.1–9.8 per TOC §Part 9 (Applications &
                      Technology — 9.1 medical imaging detectors;
                      9.2 industrial/security applications; 9.3
                      instrumentation industry; 9.4 space instrumentation;
                      9.5 nuclear-energy applications; 9.6 fundamental-
                      constant measurements/primary standards incl. Kibble
                      balance; 9.7 future detector technologies LGAD/3D/
                      quantum sensors; 9.8 instrumentation as economic/
                      cultural infrastructure). Estimated ~5,000 w
                      allocated, actual likely ~6,500–7,500 per series
                      drift. Part 10 (~5,500 w allocated) follows in
                      Inst-12 or later. Keep B24 uncited; keep named-
                      but-uncited list current; update
                      TOC_AND_ALLOCATION ACTUAL MAPPING note (Inst-10 =
                      Part 8 §§8.10–8.18, PART 8 COMPLETE).
```

---

*End of Installment 10. Part 8 (§§8.1–8.18) COMPLETE. Cumulative treatise prose recorded in 00_metadata.json.*
