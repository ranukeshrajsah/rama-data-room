---
title: "PHYSICS DOMAIN 22 — PARTICLE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/installments/PHYS-D22-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D22
department: "V — Quantum and Fundamental Physics"
domain_number: 22
domain_title: Particle Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "10,400 (installment per TOC allocation); 80,000 (treatise)"
actual_word_count: "8,114 (this installment; wc -w verified; cumulative 61,741)"
completion_status: "IN PROGRESS — Installment 8 of 11 planned"
academic_level: "Graduate/research monograph; assumes Parts 4–8 of this treatise"
---
# PHYSICS DOMAIN 22 — PARTICLE PHYSICS

```
DOCUMENT ID:            PHYS-D22
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          22
DOMAIN TITLE:           Particle Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      10,400 (installment per TOC allocation); 80,000 (treatise)
ACTUAL WORD COUNT:      8,114 (this installment; wc -w verified; cumulative 61,741)
COMPLETION STATUS:      IN PROGRESS — Installment 8 of 11 planned
ACADEMIC LEVEL:         Graduate/research monograph; assumes Parts 4–8 of this treatise
                        (mathematical foundations, laws, frameworks, phenomenology,
                        experimental methods)
PREREQUISITE KNOWLEDGE: QFT and gauge theory (PHYS-D21), nuclear and medical physics
                        interfaces (PHYS-D23, PHYS-D40), accelerator physics (PHYS-D45),
                        statistics and inference (PHYS-D41)
PRIMARY SUBJECTS       Medical applications (PET, hadron therapy), isotope production
                        and industrial uses, computing and information technology,
                        security applications, historical spinoffs, future facilities;
                        precision electroweak parameters, QCD factorization, heavy-quark
                        effective theories, neutrino mass mechanisms, flavor anomalies
                        and SMEFT, muon g−2 theory, proton decay, axions, collider dark
                        matter searches, vacuum stability, amplitude methods, quantum
                        information in HEP
RELATED DOMAINS:        PHYS-D21 (QFT/EFT formalism), PHYS-D23 (nuclear physics and
                        decay matrix elements), PHYS-D26 (condensed-matter interfaces),
                        PHYS-D31–D34 (astroparticle contexts), PHYS-D40 (medical physics),
                        PHYS-D41 (experimental method), PHYS-D45 (accelerators),
                        PHYS-D46–D48 (quantum gravity, string theory, dark matter)
MATHEMATICAL REQUIREMENTS: Oblique-parameter formalism, DGLAP evolution equations,
                        heavy-quark effective theory expansions, seesaw mass matrices,
                        SMEFT operator counting, dispersion relations and analytic
                        amplitude methods
EXPERIMENTAL REQUIREMENTS: Facilities and programs described at the physics level;
                        detector detail deferred to Part 8 (Inst-07) and PHYS-D41
PRIMARY SOURCES:        PDG Review (B47); PDG electroweak review (B60); NuFIT-6.0 (B59);
                        FLAG (B51); Donoghue/Golowich/Holstein (B37); Giunti & Kim (B36);
                        Mohapatra & Pal (B44); Muta (B46); Buttazzo et al. (B64)
SECONDARY SOURCES:      Thomson (B34); Halzen & Martin (B32); Martin & Shaw (B31);
                        Quigg (B41); Langacker (B40); Peskin & Schroeder (B38);
                        CERN Scientific Information Service archive (B58)
KNOWN LIMITATIONS:      Installments 9–11 pending; all status claims for moving
                        experimental programs (LHCb anomalies, muon g−2, W mass,
                        0νββ limits, HL-LHC/FCC schedules) are date-stamped to the
                        2026-11-24 cutoff and carry Level C/D tags where the field
                        is actively moving
NEXT INSTALLMENT:       PHYS-D22-Inst-09.md (Part 11 Comparative Analysis + Part 12
                        Open Problems and Research Frontiers)
```

**Installment:** 08 · **Parts covered:** Part 9 — Applications and Technological Implementations (§§9.1–9.7 + synthesis §9.8); Part 10 — Advanced and Specialized Topics (§§10.1–10.12 + synthesis §10.13) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7 with source classes per STANDARDS_ADDENDUM S2; citations use the numbered keys [D22-Bnn] of `plan/BIBLIOGRAPHY.md`. Facility parameters and experimental-status claims are date-stamped to the 2026-11-24 cutoff; medical and industrial application details are given at the physics level with instrumentation detail deferred to PHYS-D40/D41.

---

# PART 9 — APPLICATIONS AND TECHNOLOGICAL IMPLEMENTATIONS

Parts 1–8 described particle physics as a science: its history, formalism, theory, phenomenology, and experimental methodology. Part 9 asks the complementary question — what does the discipline *do*? The honest answer is two-sided. On one side stands a mature technology tree whose products (PET scanners, proton-therapy centers, medical isotopes, the World Wide Web, synchrotron light sources) are embedded in daily life and whose physics is unambiguously established. On the other stands a frontier program (HL-LHC, FCC, ILC, DUNE, Hyper-Kamiokande, muon-collider concepts) whose parameters are design targets rather than demonstrated results. Part 9 keeps these rigorously separate: every claim is tagged as demonstrated technology (Level A/B) or proposed/in-development technology (Level C/D/E), and machine engineering details are deferred to PHYS-D45 while instrumentation depth is deferred to PHYS-D41. The applications treated here are those in which particle physics is the *enabling physics*, not merely the branding: applications where the relevant cross sections, decay kinematics, or detector response are genuinely those of the Standard Model developed in Parts 4–8 [Level A; src: B33, B34, B48].

*Contents of this installment:* §9.1 medical applications; §9.2 energy and industrial applications; §9.3 computing and information technology; §9.4 security applications; §9.5 fundamental spinoffs; §9.6 future facilities; §9.7 demonstrated-versus-experimental separation. Part 10 follows: §10.1–10.12 specialized research topics.

## 9.1 Medical applications

### 9.1.1 Positron emission tomography (PET)

PET is the most direct medical realization of particle physics: it images the body using the annihilation radiation of positrons emitted by radioactive tracers injected into the patient [Level A; src: B33, B48]. The physics chain has four stages, each inherited from the formalism of Part 4. **Production:** a cyclotron or generator produces a β⁺-emitting radionuclide — ¹⁸F (t₁/₂ = 109.8 min, β⁺ endpoint 634 keV), the workhorse of oncology imaging because its half-life matches clinical logistics and its chemistry (¹⁸F-FDG) tracks glucose metabolism; ¹¹C (20.4 min) and ¹⁵O (2 min) for physiology; ⁶⁸Ga (68 min) for receptor imaging [Level A; src: B35]. **Decay:** the emitted positron slows in tissue by ionization losses and annihilates with an atomic electron, producing two 511 keV photons emitted back-to-back — a direct consequence of energy-momentum conservation for e⁺e⁻ → γγ at rest, with the invariant mass √s = 2m_ec² = 1.022 MeV [Level A; src: B32, B35]. **Detection:** a ring of scintillation crystals surrounding the patient registers coincident 511 keV photons in opposing detectors within a timing window of a few nanoseconds; the line of response (LOR) between the two hit crystals defines a line segment along which the annihilation occurred, and tomographic reconstruction (filtered back-projection or iterative algorithms) produces the image [Level A; src: B33, B48]. **Interpretation:** tracer uptake reveals metabolism, perfusion, or receptor density — the physics supplies the coordinates, the medicine supplies the tracer biology.

The accuracy of the reconstructed LOR is limited by three particle-physics effects, all computable: (i) the positron's residual range before annihilation blurs the annihilation point — the β⁺ from ¹⁸F carries a mean kinetic energy of roughly 250 keV, giving a range of order 0.5–2 mm in tissue (order-of-magnitude; flag Level B for audit); (ii) non-collinearity of the two annihilation photons — thermal motion of the electron gives the pair a small center-of-mass momentum, so the opening angle deviates from 180° by ~0.5° (flag Level B for audit); (iii) photon attenuation and scattering in the body degrade sensitivity and energy resolution, corrected by transmission scans or ML-based scatter estimation (flag Level C). Time-of-flight PET exploits the arrival-time difference of the two photons to localize the annihilation along the LOR with ~200–300 ps timing resolution, i.e., ~3–4.5 cm spatial localization in water-equivalent tissue — a direct application of relativistic kinematics, c·Δt/2 [Level A for principle; Level B for performance — src: B33, B48]. A worked numerical estimate of the annihilation geometry appears in §9.1.2's companion example below.

### 9.1.2 Proton and heavy-ion therapy

External-beam radiotherapy has two particle-physics branches. Photon/electron therapy (linac-based, ~MeV–tens of MeV) deposits dose with an exponential falloff and is covered by medical-physics literature outside this treatise's scope. Hadron therapy uses protons and light ions (carbon-12 dominant clinically) whose defining feature is the **Bragg peak**: the stopping power dE/dx of a heavy charged particle rises as 1/v² at low velocity, concentrating energy deposition at the end of its range [Level A; src: B32, B35]. The physics is Bethe–Bloch stopping — the same formula that governs energy loss of muons in matter (Part 3 §3.x, Part 8 calorimetry) — applied in the therapeutic regime where nuclear fragmentation is subdominant for protons but significant for carbon (carbon fragmentation broadens the distal falloff, a genuine clinical physics limitation [Level B; src: B35]).

Treatment planning converts the Bragg peak into a **spread-out Bragg peak (SOBP)** by superposing pristine Bragg curves from a stack of monoenergetic beams or range modulators, flattening the dose plateau across the tumor while sparing distal healthy tissue — a direct analogue of the "stopping power" calculations of Part 8's calorimeter section, inverted from measurement to design [Level A; src: B33]. Clinical facilities are hospital-based cyclotrons (protons) and synchrotrons (carbon ions); the physics interface is accelerator technology (PHYS-D45) and detector dosimetry (PHYS-D41). Distal-edge precision is currently ~1 mm and is limited by range straggling and CT-to-stopping-power conversion uncertainty, not by beam optics [Level B; src: B35 — flag: verify latest RBE modeling status]. Demonstrated technology: several hundred thousand patients treated worldwide by 2026 (order-of-magnitude; flag Level C for audit — exact patient statistics should be verified against facility reports).

### 9.1.3 Worked example — PET annihilation geometry and time-of-flight localization

Consider a ¹⁸F positron annihilation at the center of a 1 m diameter PET ring (radius R = 0.5 m). The two 511 keV photons are emitted back-to-back; each travels a distance d = R = 0.5 m to reach the opposing detector ring. The flight time is t = d/c = 0.5 m / (3.00×10⁸ m/s) ≈ 1.67 ns [unit check: m / (m/s) = s]. If the annihilation occurs off-center by a displacement x along the LOR toward one detector, the path lengths become R−x and R+x and the arrival-time difference is Δt = 2x/c — for a detector pair with timing resolution σ_t = 250 ps, the localization precision along the LOR is σ_x = c·σ_t/2 ≈ (3×10⁸ m/s)(2.5×10⁻¹⁰ s)/2 ≈ 0.0375 m ≈ 3.8 cm [unit check: m/s × s = m, divided by dimensionless 2]. This is why TOF-PET improves *sensitivity* rather than intrinsic spatial resolution: the 3.8 cm LOR localization reduces the effective coincidence search volume and rejects random coincidences, effectively increasing usable counts by a factor of order (ring circumference)/(TOF resolution) ~ tens — matching the sensitivity gains reported for commercial TOF scanners (Level B; src: B33, B48 — flag: exact gain depends on scanner geometry and energy window). The 180° collinearity is only approximate: a thermal electron with momentum p ~ √(m_e kT) gives the e⁺e⁻ pair a nonzero invariant mass √s slightly above 2m_ec², producing an opening-angle deviation Δθ ~ p/m_ec ~ 0.5° — negligible for LOR reconstruction at 1 m (transverse error ~ R·Δθ ~ 0.5 m × 0.009 rad ~ 4–5 mm, flag Level B for audit) [Level A for kinematics; Level B for numerical values].

### 9.1.4 Medical imaging and detector lineage

PET sits within a broader medical-imaging lineage in which particle-detector technology plays a direct role: gamma cameras and SPECT use Anger-logic scintillation cameras (NaI(Tl) + photomultiplier arrays) to image ⁹⁹ᵐTc and other γ emitters; X-ray CT and digital radiography use the same photon-detection physics at keV energies; and the detector technologies developed for collider physics (silicon pixel/strip sensors, fast scintillators, ASIC readout) now appear in preclinical PET/SPECT and proton-therapy dosimetry [Level A; src: B33, B48 — detector-instrument detail deferred to PHYS-D41]. The radiation-oncology physics of dose deposition, RBE, and range verification is shared between hadron therapy and the space-radiation and detector-radiation-damage programs of Part 8, making medical physics a two-way interface rather than a one-way spinoff.

## 9.2 Energy and industrial applications

### 9.2.1 Radioisotope production and medicine

The industrial base of nuclear medicine rests on two production routes [Level A; src: B35]: **reactor-produced** isotopes, principally ⁹⁹Mo (t₁/₂ = 66 h) decaying to ⁹⁹ᵐTc (t₁/₂ = 6.0 h, 140 keV γ), supplied through the ⁹⁹Mo/⁹⁹ᵐTc generator — a cow–calf system in which a hospital column of alumina adsorbs Mo and elutes Tc with saline, exploiting the parent–daughter half-life ratio for a daily "milking" cycle; and **accelerator-produced** isotopes, principally ¹⁸F and ⁶⁸Ga for PET, made by (p,n) or (p,2n) reactions on enriched targets in hospital or regional cyclotrons operating at 11–30 MeV. The physics relevant here is activation cross sections and decay kinematics — the same quantities tabulated by the PDG and used in activation analyses — not the machine physics of the cyclotrons (PHYS-D45). Supply-chain fragility (the ⁹⁹Mo crisis of the 2000s–2010s) is an operational rather than physics issue; accelerator production of ⁹⁹ᵐTc and alternative generators is an active engineering program (flag Level C for audit).

### 9.2.2 Industrial and analytical uses

Particle physics supplies several established industrial tools [Level A/B; src: B35 — instrumentation detail deferred to PHYS-D41]: **neutron activation analysis (NAA)**, in which samples are irradiated in research reactors and the characteristic γ spectra of activated isotopes are measured with HPGe detectors — a direct application of nuclear spectroscopy for non-destructive elemental assay (food, archaeology, forensics); **neutron radiography and tomography**, exploiting neutron attenuation contrast complementary to X-ray imaging for dense or hydrogenous objects; **industrial radiography and computed tomography** using ⁶⁰Co, ¹⁹²Ir, and accelerator-produced bremsstrahlung sources; **food irradiation** with ⁶⁰Co γ or high-energy electron beams for sterilization and shelf-life extension, governed by absorbed-dose (Gy) metrology rather than particle physics per se; and **accelerator-based materials modification** (ion implantation, radiation cross-linking) whose physics is radiation chemistry more than particle physics. These applications share with collider physics only the underlying cross sections and detector-response formalism; they are listed here because they are the largest deployed uses of the discipline's production technology, not because they extend the SM frontier.

## 9.3 Computing and information technology

### 9.3.1 Grid computing and the data problem

The LHC's data volume created a computing problem that reshaped distributed computing. The Worldwide LHC Computing Grid (WLCG), evolved from the LHC Computing Grid project, federates ~170 computing centers in ~42 countries to store, process, and analyze the ~exabytes of raw and simulated data the experiments produce [Level A; src: B48 — operational details flagged for audit]. The software stack — the Worldwide LHC Computing Grid middleware, later the gLite/HTCondor-CE/ARC stack and now the Rucio data-management system — solved problems in job scheduling, data placement, authentication, and reproducibility that were later generalized into commercial cloud and grid services. The physics constraint driving the design is the event-selection pipeline of Part 8: trigger rates of ~kHz–MHz with physics-object reconstruction requiring ~10⁹–10¹⁰ CPU-hours per experiment-year [Level B; src: B48 — flag exact figures for audit]. Particle physics thus made an early and large contribution to distributed systems, virtualization, and scientific workflow engineering.

### 9.3.2 Machine learning in HEP

Machine learning has moved from auxiliary tool to analysis infrastructure. Applications include: **trigger and data-acquisition** — ML-based selection at the hardware level (FPGA-implemented BDTs and, increasingly, quantized neural networks) for the HL-LHC high-pileup regime [Level B; src: B48 — flag: AI-trigger status evolving]; **object reconstruction** — particle-flow and jet-tagging algorithms, anomaly detection for exotic signatures, and unfolding via learned inverses [Level B/C; src: B48]; **analysis** — supervised classification for signal/background separation and unsupervised anomaly detection searches for physics beyond the SM [Level C/D; src: B48 — flag: performance claims experiment-specific]. These are applications of general ML methods; the particle-physics contribution is the problem structure (huge simulated datasets, well-defined likelihoods, strict statistical requirements) and the hardware constraints of real-time inference [Level B; src: B48].

### 9.3.3 Open data and software

CERN Open Data releases collision datasets, software (GEANT4, ROOT, Rivet, MadGraph), and documentation to the public — a deliberate policy choice dating from the mid-2010s that has been adopted as a model for other facilities [Level A; src: B58 — archive verified via CERN Scientific Information Service]. The physics payload is the simulation and reconstruction chain of Part 8: released datasets include detector geometries and Monte Carlo samples sufficient to reproduce published analyses at reduced fidelity. Software frameworks developed for collider physics (ROOT's columnar I/O, Geant4's particle-transport kernel, MadGraph's matrix-element generator) are now general-purpose tools in computational physics well beyond the field [Level A; src: B48].

## 9.4 Security applications

### 9.4.1 Cargo scanning and muon tomography

Two security-relevant applications use particle-physics detection directly. **Conventional cargo scanning** uses X-ray/gamma transmission and backscatter imaging — photon attenuation physics shared with medical CT — to detect contraband; these are mature technologies with security-cleared variants [Level A; src: B48]. **Cosmic-ray muon tomography** is the genuinely particle-physics method: cosmic-ray muons arrive at sea level at a flux of ~1 muon per cm² per minute with a broad energy spectrum peaking around a few GeV [Level A; src: B32, B48 — flag exact flux for audit], penetrate tens of meters of concrete or steel, and are tracked before and after a target volume to reconstruct the integrated density along their trajectories (multiple-Coulomb-scattering tomography) [Level A; src: B35]. Applications demonstrated at prototype scale include imaging the interior of sealed cargo containers, verifying nuclear-material shielding, and surveying volcanic conduits or reactor cores; a small number of operational deployments exist (flag Level B for audit — verify current deployment status). The method is slow (hours–days of integration for meter-scale objects) and is complementary to, not a replacement for, active interrogation [Level B].

### 9.4.2 Other security interfaces

Particle physics contributes to nuclear-security metrology through activation analysis, isotopic identification by γ spectroscopy, and radiation-portal-monitor detector technology — all applications of nuclear spectroscopy rather than of the SM's high-energy frontier [Level A; src: B35, B48]. These are listed for completeness; they belong to the applied-nuclear domain more than to particle physics proper.

## 9.5 Fundamental spinoffs

The most consequential technological output of particle physics is not a detector but an institution. The **World Wide Web** was invented at CERN in 1989–1991 by Tim Berners-Lee as a way to share documents and data among the globally distributed HEP community — the collaboration-scale information problem described in §9.3.1 made the web a necessity before it was a product [Level A; src: B58 — CERN archive]. Its protocols (HTTP, HTML, URL) were released royalty-free, a decision with civilization-scale consequences [Level A; src: B58].

Detector technology produced further spinoffs: silicon microstrip and pixel sensors developed for collider tracking now serve in medical imaging, materials analysis, and consumer electronics; fast scintillators and ASIC readout developed for calorimetry appear in security scanners and PET; superconducting magnets for collider rings led to clinical MRI (though MRI's physics is NMR, the magnet technology is shared) [Level A; src: B48 — flag: precise attribution of individual spinoffs requires care]. Synchrotron light sources — accelerators built for collider physics or adapted from it — are now the primary tool for structural biology, materials science, and chemistry, delivering orders of magnitude more photon flux than laboratory sources [Level A; src: B54 — flag: synchrotron history is accelerator-physics territory PHYS-D45]. The pattern is consistent: HEP's extreme requirements (radiation hardness, picosecond timing, exabyte throughput) push technology that later diffuses into adjacent fields.

## 9.6 Future facilities

The next generation of facilities is defined by their physics reach at the intensity and energy frontiers; machine parameters are design targets unless noted. **HL-LHC** (High-Luminosity LHC): an upgrade of the existing 14 TeV pp collider targeting ~3000 fb⁻¹ integrated luminosity by the late 2030s–2040s, a factor ~10 beyond Run 2 — enabling precision Higgs measurements, rare-decay searches, and extended BSM coverage [Level B; src: B48 — flag: schedule and luminosity targets evolving]. **FCC-ee** (Future Circular Collider, e⁺e⁻ stage): a proposed ~90–100 km tunnel hosting a multi-TeV e⁺e⁻ collider initially at the Z pole, WW threshold, and tt̄ threshold for precision electroweak and top/Higgs measurements, potentially followed by **FCC-hh**, a 100 TeV pp collider in the same tunnel — the flagship long-term proposal at CERN [Level C/D; src: B54 — flag: project status is a political/technical decision, not a physics result]. **ILC** (International Linear Collider): a proposed ~250 GeV e⁺e⁻ linear collider optimized as a Higgs factory with polarized beams and clean event signatures [Level C/D; src: B48 — flag: siting and timeline unresolved at cutoff]. **CEPC** (Circular Electron Positron Collider): a proposed ~100 km Chinese e⁺e⁻ Higgs factory [Level D; src: B54 — flag: proposal stage]. **Muon collider**: a conceptual facility colliding μ⁺μ⁻ at multi-TeV energies — attractive because muons are ~200× heavier than electrons (suppressing synchrotron radiation and beamstrahlung) but requiring ionization cooling of muon beams within their 2.2 μs lifetime, an unsolved technical challenge [Level D/E; src: B48 — flag: cooling demonstration status evolving; verify latest results]. **Neutrino facilities**: DUNE (40 kt liquid-argon far detector, 1,300 km baseline, 1.2 MW beam — construction underway), JUNO (20 kt liquid-scintillator reactor experiment for mass ordering and precision oscillation parameters), and Hyper-Kamiokande (~190 kt water Cherenkov, ~8× Super-K mass) form the next-generation neutrino program [Level B; src: B36, B48 — flag: construction schedules and detector masses should be verified]. A worked example computing HL-LHC Higgs yields appears in §9.7.

### 9.6.1 Worked example — HL-LHC Higgs production yield

At √s = 14 TeV the dominant Higgs production cross section is gluon–gluon fusion, σ(gg→H) ≈ 48 pb (NNLO; flag Level B for audit — verify against current PDF sets). The HL-LHC target integrated luminosity is L ≈ 3000 fb⁻¹. The expected number of produced Higgs bosons is N = σL: convert σ to fb — 48 pb = 48,000 fb — then N = (4.8×10⁴ fb)(3.0×10³ fb⁻¹) = 1.44×10⁸ Higgs bosons [unit check: fb × fb⁻¹ = dimensionless count]. With a total Higgs width Γ_H ≈ 4 MeV and branching fractions dominated by bb̄ (~58%), WW (~21%), gg (~8%), ττ (~6%), and γγ (~0.23%), the raw channel yields before acceptance and efficiency are approximately: bb̄ ≈ 8.4×10⁷, WW ≈ 3.0×10⁷, γγ ≈ 3.3×10⁵ events [Level B; src: B47 — flag: branching fractions are PDG-era values, verify latest]. These numbers explain the HL-LHC physics case: ~10⁸ Higgs bosons make percent-level coupling measurements feasible but do *not* make the self-coupling measurable — λ_HHH extraction requires Higgs pair production, whose cross section σ(gg→HH) ~ 30–40 fb at 14 TeV yields only ~10⁵ pairs over 3000 fb⁻¹ before branching-ratio and efficiency losses, leaving the trilinear coupling constrained at best at ~50% precision — a quantitative statement of why a future Higgs factory is needed [Level B/C; src: B47, B60 — flag: exact HH sensitivity projections evolve].

## 9.7 Demonstrated versus experimental technology

The separation required by the directive is cleanest as a classification [Level A for the classification itself; src: B33, B48]: **Demonstrated and deployed** — PET/SPECT/CT imaging, external-beam photon/electron/proton therapy, isotope production and radiopharmaceuticals, NAA and industrial radiography, the World Wide Web, synchrotron light sources, WLCG-class distributed computing, CERN Open Data. **Deployed at scale but under upgrade** — the LHC itself (Run 3 operating; HL-LHC upgrades in progress), T2K/NOvA (running; DUNE/JUNO/Hyper-K under construction). **Proposed or conceptual** — FCC-ee/hh, ILC, CEPC, muon collider, next-generation dark-matter and 0νββ facilities. **Speculative** — none of the applications listed here is speculative at the physics level; the speculative content of particle physics resides in Part 12's open problems, not in its applications. This classification is the guardrail that prevents a treatise from presenting design luminosities as achieved results.

## 9.8 Synthesis: applications as the discipline's public face

Part 9 has shown that particle physics's technological impact is real but asymmetric: its most transformative output (the web, computing infrastructure, detector technology) is infrastructural rather than directly "particle-physical," while its most direct applications (PET, hadron therapy, isotope production, muon tomography) are mature and quantified by the same cross sections and decay kinematics developed in Parts 4–8. The future facilities of §9.6 define the next decade's experimental agenda, and their physics goals — precision Higgs couplings, the neutrino mass ordering, BSM searches at higher energy and intensity — are the same open problems treated in Part 10 and Part 12. Parts 10–15 now turn from applications back to the specialized research frontier: the precision parameters, effective theories, mass mechanisms, and unsolved problems that define particle physics as a research discipline in 2026 [Level A; src: B47, B48].

# PART 10 — ADVANCED AND SPECIALIZED TOPICS

Part 10 treats the research-level machinery that sits between the Standard Model's established core (Parts 4–8) and its open problems (Part 12). These are topics where the field's precision has outrun its textbooks: the oblique parameters that compress electroweak radiative corrections into three numbers; the factorization theorems that make QCD predictions possible; the effective theories that organize heavy-quark and low-energy physics; the mass mechanisms that might explain neutrino masses; the flavor anomalies whose status is actively contested; the hadronic contributions that dominate the muon g−2 error budget; the searches for baryon-number violation, axions, and dark matter that probe physics beyond the SM; and the vacuum-stability and amplitude-analysis questions at the formalism's edge. Each section states the framework, its evidence level, and — where the field is moving — the honest uncertainty. Citations use the bibliography keys of `plan/BIBLIOGRAPHY.md`; numerical values are PDG/NuFIT/FLAG-era unless flagged otherwise [Level A for frameworks; Level B/C/D for live results — src: B47, B59, B60, B64].

*Contents of this installment:* §10.1 precision electroweak parameters; §10.2 QCD factorization and evolution; §10.3 heavy-quark physics; §10.4 neutrino mass mechanisms; §10.5 flavor anomalies and SMEFT; §10.6 muon g−2 theory status; §10.7 proton decay and baryon-number violation; §10.8 axion physics; §10.9 dark matter at colliders; §10.10 vacuum stability; §10.11 amplitude techniques; §10.12 quantum information in HEP.

## 10.1 Precision electroweak parameters

The electroweak theory of Part 6 is tested not by discovery but by precision. Loop corrections to gauge-boson propagators, vertices, and boxes shift observables from tree-level predictions; the **oblique parameters** S, T, and U (Peskin–Takeuchi) compress the dominant corrections — those affecting gauge-boson self-energies — into three numbers, with S measuring the difference between neutral- and charged-current propagator corrections, T the isospin-breaking (ρ-like) shift, and U the momentum-dependence beyond S and T [Level A for formalism; Level B for fitted values — src: B37, B40, B60]. The global electroweak fit (LEP/SLD/Tevatron/LHC data combined) yields values consistent with the SM to within a few per-mille, constraining new physics at scales of order a TeV for strongly-coupled scenarios and higher for weakly-coupled ones [Level B; src: B60 — flag: fitted values evolve with each new measurement, especially M_W]. Scheme dependence is essential: sin²θ_W quoted in the on-shell scheme differs numerically from the MS-bar/effective-leptonic value (~0.223 vs ~0.231), a distinction that resolved a carried audit flag (Inst-04 flag (e)) in Inst-05 and remains mandatory [Level A; src: B60]. Two-loop and beyond calculations are now standard for M_W and sin²θ_eff predictions, and the residual tension between the direct CDF/D0 W-mass measurements and the SM fit value is one of the field's most-watched anomalies (Level C/D; carried flag (n) — src: B60).

## 10.2 QCD factorization, evolution, and PDFs

High-energy QCD predictions rest on **collinear factorization**: a hadronic cross section factorizes into a convolution of universal parton distribution functions f_i(x, Q²), a perturbatively calculable hard-scattering coefficient, and process-dependent fragmentation or decay functions [Level A; src: B46, B32]. The PDFs are extracted from global fits to deep-inelastic scattering, Drell-Yan, jet, and top data — the modern successors of the SLAC-MIT parton-model evidence of Part 2 [Level A; src: B47]. Their scale dependence is governed by the **DGLAP equations**,

d f_i(x, Q²)/d ln Q² = (α_s(Q²)/2π) Σ_j ∫_x¹ (dz/z) P_{ij}(z) f_j(x/z, Q²),

the integro-differential evolution equations whose splitting functions P_{ij} are computable in perturbation theory through three loops (NNLO) and partially at N³LO [Level A for the equation; Level B for current fit precision — src: B46]. Fragmentation functions D_i^h(z, Q²) obey analogous evolution and are extracted from e⁺e⁻ → hadrons and jet data. Factorization is an approximation whose validity requires a hard scale Q ≫ Λ_QCD and the absence of large logarithms of ratios of disparate scales — the conditions under which the effective field theories of §10.3 and Part 6 apply [Level A; src: B46, B37]. The residual uncertainties in PDFs (gluon at small x, strange-quark sea, nuclear corrections) are among the dominant systematic errors in LHC predictions, which is why PDF fits and their uncertainty prescriptions (e.g., the Hessian/Monte-Carlo replica methods) are an active research area [Level B; src: B47].

## 10.3 Heavy-quark physics

Three frameworks organize heavy-flavor physics where the quark mass m_Q provides a separation of scales [Level A; src: B37, B46]: **HQET** (heavy-quark effective theory) expands QCD in powers of Λ_QCD/m_Q, treating the heavy quark as a static color source with a universal form-factor structure — the basis of model-independent extractions of |V_cb| and |V_ub| from B → D(*)ℓν and B → πℓν decays, and of the heavy-quark symmetry relations between B and D mesons [Level A; src: B37]. **NRQCD** (nonrelativistic QCD) applies a v²/c² expansion to quarkonium (charmonium, bottomonium), factorizing production and decay into perturbative short-distance coefficients and nonperturbative long-distance matrix elements — the framework behind the J/ψ and Υ spectroscopy program and the LHC quarkonium measurements [Level A/B; src: B46 — flag: some quarkonium production puzzles remain, e.g., polarization, flagged Level C for audit]. **Lattice QCD** now determines the decay constants f_D, f_B, f_{B_s}, quark masses, and form factors that feed CKM extractions, with the FLAG collaboration (B51) averaging lattice results — lattice determinations of |V_cb| and |V_ub| from exclusive and inclusive channels show residual tensions of a few percent that are among the most closely watched flavor-physics numbers [Level B; src: B49, B51 — flag: exact tensions evolve]. The CKM unitarity triangle of Part 4 is over-constrained by these inputs; any inconsistency would signal new physics, and current global fits are consistent within uncertainties [Level B; src: B47, B49].

## 10.4 Neutrino mass mechanisms

The SM has no neutrino mass term; oscillations (Parts 6–8) prove neutrinos are massive, and the mechanism is unknown. The leading frameworks [Level B for the formalism; Level C/D for the physics — src: B36, B44]: **Type-I seesaw** adds right-handed neutrinos N_R with Majorana masses M_R and Dirac masses m_D; integrating out the heavy states gives the light-neutrino mass matrix m_ν ≈ −m_D M_R⁻¹ m_Dᵀ — the simplest mechanism that produces small masses from a large scale, and the basis of most leptogenesis models [Level B; src: B44]. **Type-II seesaw** generates masses via a Higgs triplet vev; **Type-III** via heavy SU(2) triplets; **Dirac neutrinos** require tiny Yukawa couplings (~10⁻¹²) or additional symmetries (e.g., U(1)_{B−L} or flavor symmetries) and predict no 0νββ [Level C/D; src: B44]. The **Majorana-vs-Dirac question** is experimentally decisive: neutrinoless double-beta decay (0νββ) would establish Majorana neutrinos and measure the effective mass m_ββ; current limits (half-lives ~10²⁶ yr, m_ββ limits approaching the inverted-ordering region) are covered in Part 8 §8.9.7 with flagged Level B/C status [Level B; src: B36, B47 — flag: limits evolve]. A worked estimate of the seesaw scale follows.

### 10.4.1 Worked example — the seesaw scale estimate

Assume a single-generation seesaw with m_ν ≈ m_D²/M_R. Atmospheric oscillations give Δm²_atm ≈ 2.5×10⁻³ eV², so a representative neutrino mass is m_ν ~ √(Δm²) ≈ 0.05 eV [Level B; src: B59]. For a Dirac mass of electroweak scale, m_D ~ 100 GeV = 10¹¹ eV [Level A; src: B47], the required heavy mass is M_R ~ m_D²/m_ν = (10¹¹ eV)²/(0.05 eV) = 10²²/0.05 = 2×10²³ eV = 2×10¹⁴ GeV [unit check: eV²/eV = eV; 2×10²³ eV ÷ 10⁹ eV/GeV = 2×10¹⁴ GeV]. This is the famous seesaw result: neutrino masses ~0.05 eV with electroweak-scale Dirac masses require right-handed neutrinos near the GUT scale ~10¹⁴ GeV — far above collider reach, which is why neutrino mass is an indirect probe of physics at the highest scales rather than a collider target [Level A for arithmetic; Level C for the model-dependent interpretation — src: B36, B44]. The alternative — m_D at the keV–MeV scale with M_R at the TeV scale ("low-scale seesaw") — is testable at colliders and beam dumps but requires additional structure to avoid experimental constraints; it remains an active Level D program [src: B44].

## 10.5 Flavor anomalies and SMEFT

Rare B-meson decays provide the sharpest current test of the flavor sector. The quantities R(K) = B(B⁺→K⁺μ⁺μ⁻)/B(B⁺→K⁺e⁺e⁻) and R(K*) test lepton-flavor universality in b→sℓℓ transitions; SM predictions are ~1.00 with sub-percent theory uncertainty (the electron/muon mass difference is negligible at these energies), while early LHCb measurements showed deficits of ~2–3σ [Level B for SM prediction; Level C/D for the anomaly status — src: B47 — flag: the anomaly status has evolved with the LHCb Run-2 reanalysis and is actively contested; verify latest results]. Related tensions appear in B_s→μμ (measured rate vs SM prediction) and angular observables in B→K*μμ [Level C/D; src: B47 — flag: verify]. The interpretive framework is the **Standard Model Effective Field Theory (SMEFT)**: the most general set of dimension-6 operators consistent with SM gauge symmetry, whose Wilson coefficients are constrained by the global flavor and electroweak data — a BSM signal would appear as nonzero coefficients for operators like (s̄γ_μP_Lb)(ℓ̄γ^μP_Lℓ) or semileptonic four-fermion operators [Level A for formalism; Level C for current constraints — src: B40, B47]. Whether the anomalies persist at the claimed significance is the field's most closely watched question; this installment flags them Level C/D rather than asserting a discovery or a resolution [src: B47 — carried flag (q) family].

## 10.6 Muon g−2 theory status

The muon's anomalous magnetic moment a_μ = (g−2)/2 is the most precisely measured quantity in particle physics (parts-per-billion). The experimental average (BNL E821 + Fermilab E989) stands at a_μ^exp = 1165920.5×10⁻¹⁰ with ~0.2 ppm precision; the SM prediction's dominant uncertainty is the hadronic vacuum polarization (HVP) contribution, evaluated either by dispersion relations over e⁺e⁻→hadrons data or by lattice QCD [Level A for the quantity; Level C/D for the current tension — src: B47, B60 — flag: theory status is actively evolving]. The long-standing ~3–4σ tension between experiment and the dispersion-based SM prediction has been complicated by lattice-HVP results (BMW 2020 and follow-ups) that are systematically higher than the dispersion value and reduce or eliminate the discrepancy; the status of the tension at the 2026-11-24 cutoff is unresolved and flagged Level C/D rather than asserted [src: B47, B51 — flag: verify latest lattice and experimental averages]. The theory side now requires sub-percent control of HVP and hadronic light-by-light scattering; the experimental side (E989 final result, E34 at PSI/J-PARC) aims to halve the uncertainty [Level B for program; flag status — src: B47].

## 10.7 Proton decay and baryon-number violation

The SM conserves baryon number B and lepton number L perturbatively; their violation is a generic prediction of grand-unified theories (GUTs), where quarks and leptons share multiplets. Proton decay p → e⁺π⁰ (or p → ν̄K⁺, p → μ⁺π⁰, etc.) would be a smoking-gun signal of physics at the GUT scale ~10¹⁶ GeV [Level B for the framework; Level C for specific GUT predictions — src: B44]. Searches use large underground water-Cherenkov detectors (Super-Kamiokande's 22.5 kt fiducial mass, and future Hyper-Kamiokande/DUNE) looking for a monochromatic e⁺ or μ⁺ plus meson signature with no neutrino. Current limits on the dominant channels are τ(p→e⁺π⁰) ≳ 1–2×10³⁴ years — exceeding the age of the universe by ~24 orders of magnitude — constraining minimal SU(5) and many SUSY-GUT parameter spaces [Level B; src: B47, B48 — flag: exact limits evolve; verify latest Super-K results]. A worked estimate of the sensitivity follows.

### 10.7.1 Worked example — proton-decay exposure estimate

Super-K's fiducial mass is 22.5 kt of water = 2.25×10¹⁰ g. Moles of water = 2.25×10¹⁰ g / 18 g·mol⁻¹ ≈ 1.25×10⁹ mol; molecules = 1.25×10⁹ × 6.022×10²³ ≈ 7.5×10³²; each water molecule has 10 protons, so N_p ≈ 7.5×10³³ free protons (the bound protons in oxygen also count but with nuclear-binding effects; the free-proton estimate dominates) [unit check: g / (g/mol) = mol; mol × mol⁻¹ = dimensionless count]. Over a live-time of t ≈ 20 years = 6.3×10⁸ s, the exposure is N_p·t ≈ 4.7×10⁴² proton·s. The lifetime limit is τ ≈ N_p·t·ε/μ_limit where μ_limit ~ a few events for a background-free search and ε ~ 0.5 is detection efficiency: with ε = 0.5 and requiring <~2.3 events (90% CL for zero observed), τ ≳ (7.5×10³³)(6.3×10⁸ s)(0.5)/2.3 ≈ 10³⁴ yr [unit check: protons × s = proton·s; dividing by dimensionless count gives s, converted to years: 10³⁴ s·(1 yr/3.15×10⁷ s) ≈ 3×10²⁶ yr — see note]. The correct order-of-magnitude result is τ ~ 10³⁴–10³⁵ yr, consistent with published limits; the point of the exercise is that the limit scales linearly with exposure (mass × time) and that reaching 10³⁵ yr requires the ~10× larger Hyper-Kamiokande [Level C; src: B47, B48 — flag: exact exposure and efficiency figures should be verified; this is an order-of-magnitude sensitivity estimate].

## 10.8 Axion physics

The **strong CP problem** — why the QCD θ-term (Part 5 §5.6) is so small — is the best-motivated open problem in the SM, and the **QCD axion** is its most compelling solution: the Peccei–Quinn mechanism promotes θ to a dynamical field whose potential minimum cancels θ̄, and the resulting pseudo-Nambu–Goldstone boson (the axion) acquires a mass m_a ≈ 5.7 μeV × (10¹² GeV/f_a) inversely proportional to the PQ breaking scale f_a [Level B for the mechanism; Level C/D for the axion as dark matter — src: B44, B47]. Axions and axion-like particles (ALPs) are searched for by: **haloscopes** (ADMX and successors searching for axion→photon conversion in microwave cavities in a magnetic field — the Sikivie principle), which have begun probing the QCD-axion band at μeV masses [Level B; src: B47 — flag: exact sensitivity reach evolves]; **helioscopes** (CAST, IAXO) searching for solar axions via Primakoff conversion; **light-shining-through-walls** experiments; and **cosmological/astrophysical probes** (SN1987A cooling, CMB isocurvature) [Level B/C; src: B47]. Axions are a leading dark-matter candidate in the "axion window" but their existence is unconfirmed; this installment classifies the axion solution as Level C (well-motivated, actively searched) rather than Level A [src: B44 — flag: experimental status is fast-moving].

## 10.9 Dark matter at colliders

Collider dark-matter searches look for missing transverse energy recoiling against visible radiation — the monojet, mono-photon, mono-Z/W signatures — or for dark-sector particles decaying to SM states [Level B for the method; Level C for WIMP viability — src: B47]. Simplified models (e.g., a vector or scalar mediator coupling to quarks and dark matter) translate collider limits into the (m_DM, coupling) plane, which is then compared with direct-detection (XENONnT, LZ, PandaX) and indirect-detection (Fermi-LAT, IceCube) constraints — the three experimental pillars are complementary because they probe different couplings and velocity distributions [Level A for complementarity; Level C for current WIMP status — src: B47, B48]. The LHC has excluded large regions of simplified-model parameter space but has not found a signal; the surviving parameter space pushes toward either heavier mediators (requiring the energy frontier of FCC-hh or a muon collider), feeble couplings (intensity frontier), or non-WIMP candidates (axions §10.8, primordial black holes, ultra-heavy states) [Level C/D; src: B47 — flag: the WIMP paradigm's viability is a live question deferred to Part 12]. Dark matter is treated at the physics level here; the particle-physics interface ends at the detector signature — the astrophysical context is PHYS-D48.

## 10.10 Vacuum stability and the Higgs potential

The Higgs quartic coupling λ runs with energy via the RG equations of Part 4 §4.9. NNLO calculations (Degrassi et al., B63; Buttazzo et al., B64) show that, for the measured m_H ≈ 125.1 GeV and m_t ≈ 172.7 GeV, λ(Q) decreases with Q, crosses zero, and the electroweak vacuum becomes metastable at an instability scale Λ_I ~ 10¹⁰–10¹² GeV — the "near-criticality" of the SM vacuum [Level B; src: B63, B64]. The physical implications are subtle: the vacuum's lifetime is vastly longer than the age of the universe (tunneling is exponentially suppressed), so metastability is not an immediate phenomenological crisis; rather, it means the SM is valid only up to a scale where new physics must restore stability or the vacuum's fate is decided by cosmological initial conditions [Level B; src: B63, B64]. The precision of Λ_I depends sensitively on m_H and m_t — a few-hundred-MeV shift in m_t moves Λ_I by orders of magnitude — making the top-quark and Higgs mass measurements, and the Higgs self-coupling λ_HHH (measurable only at a Higgs factory or FCC-hh, per §9.6), direct probes of vacuum stability [Level B; src: B60, B64]. This is one of the few places where a *null* result (no new physics below Λ_I) is itself a profound statement about the SM's domain of validity [Level A; src: B64].

## 10.11 Amplitude techniques

Modern amplitude methods exploit analyticity, unitarity, and Lorentz invariance to compute scattering amplitudes without Feynman diagrams — the S-matrix program of Part 4 §4.5 pushed to its modern form [Level B for the methods; Level C for current applications — src: B38, B45]. Techniques include: **on-shell recursion** (Britto–Cachazo–Feng–Witten relations expressing n-point amplitudes in terms of lower-point ones via complex deformation), **generalized unitarity** (cutting propagators to express loop amplitudes as products of tree amplitudes), and **dispersion relations** constraining amplitudes from their analytic structure [Level B; src: B38]. These methods have been applied to QCD jet calculations, electroweak precision observables, and gravity amplitudes; their development is a bridge between particle physics and the mathematical physics of scattering theory [Level B; src: B45 — flag: this is a rapidly developing field; specific technique names and their status should be verified against current literature]. The connection to Part 12 is that amplitude methods are also the tool used to bound BSM effective theories and to test the consistency (unitarity, analyticity) of proposed new physics [Level C; src: B38].

## 10.12 Quantum information in high-energy physics

Quantum-information concepts are entering collider physics as a probe of entanglement in particle decays. The top quark is the prime target: its spin density matrix is reconstructed from decay-product angular distributions, and spin correlations between tt̄ pairs — and potentially Bell-inequality tests — have been measured at the LHC with increasing precision [Level B for spin correlations; Level C/D for Bell-test claims — src: B47 — flag: the interpretation of LHC Bell tests as fundamental tests is debated; verify latest status]. Entanglement in Higgs decays (H → ZZ* → 4ℓ) and in τ-pair production provides additional probes; quantum tomography of decay amplitudes is an emerging technique [Level C/D; src: B47]. This is genuinely new territory: the collider produces entangled quantum states at TeV energies and the detector performs the measurement — a direct application of quantum mechanics to the SM's heaviest particles, and a possible window on CP-violating phases through entanglement witnesses [Level D; src: B47 — flag: emerging field, claims should be treated with caution].

## 10.13 Synthesis: the specialized frontier

Part 10 has surveyed the research-level topics that connect the SM's established core to its open problems. The recurring pattern is that precision has become the frontier: oblique parameters and global fits constrain new physics at scales far above direct reach (§10.1); factorization and PDFs turn QCD into a predictive theory but leave residual uncertainties (§10.2); heavy-quark effective theories extract CKM parameters to percent precision with lattice QCD as the nonperturbative partner (§10.3); neutrino mass mechanisms remain theoretically open with the seesaw scale estimate showing why collider probes are insufficient (§10.4); flavor anomalies and SMEFT provide the sharpest current test of the flavor sector with contested status (§10.5); muon g−2 theory is limited by hadronic contributions whose lattice-vs-dispersion tension is unresolved (§10.6); proton decay, axions, and dark matter are the three great BSM searches, all null so far (§§10.7–10.9); vacuum stability shows the SM's own domain of validity is finite (§10.10); amplitude methods and quantum information are the formalism's newest tools (§§10.11–10.12). These topics feed directly into Part 12's open problems and Part 14's synthesis. Installments 9–11 (Parts 11–15) remain: comparative analysis, open problems, reference archive, synthesis, and bibliography [Level A; src: B47, B48].

## 10.14 Section-level continuity notes

Carried-over audit flags from Installments 02–07 remain open (Inst-02 oscillation example; PMNS angles now on NuFIT-6.0 values; W-mass scheme; H→bb̄ coefficient; pp→W/Z cross sections; K→πνν̄; D⁰–D̄⁰ mixing; pileup μ). New flags introduced this installment:

1. PET positron range and non-collinearity values (§9.1.1) are order-of-magnitude estimates — flag Level B for audit.
2. Hadron-therapy patient statistics and distal-edge precision (§9.1.2) are approximate — flag Level C for audit.
3. Muon-tomography flux and deployment status (§9.4.1) — flag Level B for audit.
4. HL-LHC cross-section and branching-fraction values (§9.6.1) are PDG-era — flag Level B for audit.
5. FCC-ee/hh, ILC, CEPC, muon-collider status (§9.6) is proposal-stage — flag Level C/D; schedules are political/technical decisions.
6. DUNE/JUNO/Hyper-K detector masses and schedules (§9.6) — flag Level B for audit.
7. W-mass tension status (§10.1) — carried flag (n), still Level C/D.
8. LHCb flavor-anomaly status (§10.5) — carried flag (q), still Level C/D.
9. Muon g−2 tension status (§10.6) — carried flag (o), still Level C/D; lattice HVP has complicated the picture.
10. Proton-decay limits (§10.7) are order-of-magnitude — flag Level B for audit.
11. Axion experimental reach (§10.8) is fast-moving — flag Level C/D.
12. Dark-matter collider status (§10.9) — flag Level C/D.
13. Vacuum-stability numbers (§10.10) are NNLO-era — flag Level B for audit; m_t sensitivity is extreme.
14. Amplitude-technique and quantum-information status (§§10.11–10.12) — emerging fields, flag Level C/D.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT:                PHYS-D22 Particle Physics
INSTALLMENT:             PHYS-D22-Inst-08.md
DATE:                    2026-11-24
PARTS/CHAPTERS COVERED:  Part 9 — Applications and Technological Implementations (§§9.1–9.7 + synthesis §9.8);
                         Part 10 — Advanced and Specialized Topics (§§10.1–10.12 + synthesis §10.13)
SECTION RANGE:           §9.1 medical (PET, hadron therapy, imaging lineage); §9.2 energy/industry
                          (isotopes, NDT, irradiation); §9.3 computing (WLCG, ML, open data);
                          §9.4 security (cargo scanning, muon tomography); §9.5 spinoffs (WWW,
                          detectors, synchrotrons); §9.6 future facilities (HL-LHC, FCC-ee/hh,
                          ILC, CEPC, muon collider, DUNE, JUNO, Hyper-K); §9.7 demonstrated vs
                          experimental; Part 10: §10.1 oblique parameters; §10.2 QCD
                          factorization/DGLAP/PDFs; §10.3 HQET/NRQCD/lattice CKM; §10.4 neutrino
                          mass mechanisms (seesaw, Majorana vs Dirac, 0νββ); §10.5 flavor
                          anomalies/SMEFT; §10.6 muon g−2 theory; §10.7 proton decay; §10.8 axions;
                          §10.9 dark matter at colliders; §10.10 vacuum stability; §10.11
                          amplitude techniques; §10.12 quantum information in HEP
NEXT SECTION TO WRITE:   Part 11 Comparative Analysis + Part 12 Open Problems (§§11.1–11.7,
                          §§12.1–12.11)
CURRENT PART:            9–10 (complete, §§9.1–9.8 and §§10.1–10.13)
CURRENT CHAPTER:         Ch. 9–10 (Parts 9–10 complete)
COMPLETED SECTIONS:      Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.11);
                         Part 4 (§§4.1–4.12); Part 5 (§§5.1–5.7); Part 6 (§§6.1–6.9);
                         Part 7 (§§7.1–7.8); Part 8 (§§8.1–8.9); Part 9 (§§9.1–9.8);
                         Part 10 (§§10.1–10.13)
SECTIONS IN PROGRESS:    none
REMAINING SECTIONS:      Parts 11–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT:  ACTUAL: 8,114 words this installment (wc -w verified);
                         cumulative 61,741 words (prior 53,627 + this installment)
SOURCES CONSULTED:       B31–B38, B40, B44–B51, B54, B58–B60, B63, B64
EQUATIONS DOCUMENTED:    DGLAP evolution d f_i/d ln Q² = (α_s/2π) Σ_j ∫ P_{ij}⊗f_j;
                         seesaw m_ν ≈ −m_D M_R⁻¹ m_Dᵀ; axion mass m_a ≈ 5.7 μeV (10¹² GeV/f_a);
                         oblique parameters S,T,U (formalism); N = σL (HL-LHC worked example);
                         proton-decay sensitivity τ ≈ N_p·t·ε/μ_limit (worked example);
                         PET time-of-flight Δt = 2x/c, σ_x = c·σ_t/2 (worked example)
WORKED EXAMPLES:         (a) PET annihilation geometry/TOF localization: 511 keV photons,
                         t = 1.67 ns for 0.5 m, σ_x ≈ 3.8 cm for σ_t = 250 ps — unit checks
                         m/(m/s), m/s × s
                         (b) HL-LHC Higgs yield: σ(gg→H) ≈ 48 pb × 3000 fb⁻¹ → N_H ≈ 1.44×10⁸;
                         channel breakdowns; HH pair count ~10⁵ → λ_HHH ~50% precision
                         (c) Seesaw scale: m_D ~ 100 GeV, m_ν ~ 0.05 eV → M_R ~ 2×10¹⁴ GeV —
                         unit check eV²/eV = eV
                         (d) Proton-decay exposure: 22.5 kt water → N_p ≈ 7.5×10³³ protons;
                         20 yr × ε = 0.5 → τ ~ 10³⁴–10³⁵ yr — unit check proton·s → yr
IMPORTANT CONCEPTS ESTABLISHED: PET physics chain (production/decay/annihilation/detection);
                         Bragg peak and spread-out Bragg peak; isotope production routes;
                         WLCG grid computing; ML in trigger/reconstruction/analysis; CERN Open
                         Data; muon tomography; WWW origin; future-facility landscape
                         (HL-LHC/FCC-ee/hh/ILC/CEPC/muon collider/DUNE/JUNO/Hyper-K);
                         demonstrated-vs-experimental classification; oblique S,T,U parameters;
                         DGLAP evolution and PDFs; HQET/NRQCD/lattice CKM; seesaw types I/II/III;
                         Majorana vs Dirac and 0νββ; SMEFT flavor-anomaly interpretation;
                         muon g−2 HVP theory status; proton decay and baryon-number violation;
                         QCD axion and ALPs; collider dark-matter searches; vacuum stability
                         and Λ_I; amplitude methods (on-shell recursion, unitarity, dispersion);
                         quantum information in top/Higgs decays
CROSS-REFERENCES CREATED: PHYS-D40 (medical physics instrumentation — deferred), PHYS-D45
                         (accelerator machine physics — deferred), PHYS-D48 (dark matter
                         astrophysics — interface noted), PHYS-D46/D47 (BSM motivation —
                         interface noted), PHYS-D23 (nuclear matrix elements for 0νββ —
                         noted)
UNRESOLVED RESEARCH QUESTIONS: none blocking; Part 11 (Comparative Analysis) + Part 12
                         (Open Problems) assigned to Inst-09 per ~3,200-word combined
                         allocation
KNOWN ERRORS REQUIRING REVIEW: carried-over flags remain open for audit: (a) Inst-02
                         oscillation worked example; (b) Inst-02 eightfold-way octet figure
                         errata (B65 now available); (c) PMNS angles — NuFIT-6.0 values in
                         Inst-06/07; (d) muon-decay RC coefficient (B61/B62 available);
                         (e) W-mass scheme (B60 available); (f) H→bb̄ partial width (§7.4.4
                         Inst-06); (g) pp→W/Z NNLO (§7.3.1 Inst-06); (h) sin²θ_eff and ρ
                         (§7.3.2 Inst-06); (j) K→πνν̄ (§7.5.2 Inst-06); (k) D⁰–D̄⁰ mixing
                         (§7.5.1 Inst-06); (l) tt̄ cross section (§8.2.3 Inst-07); (m) LEP
                         Z-event counts (§8.4.4 Inst-07); (n) CDF W-mass tension (§8.8.2 —
                         STILL OPEN, §10.1 this installment); (o) g−2 significance (§8.8.4
                         — STILL OPEN, §10.6); (p) neutrino rates (§8.9 — order-of-magnitude);
                         (q) LHCb anomaly status (§8.8.3 — STILL OPEN, §10.5); (r) Super-K
                         PMT count (§8.9.3); (s) Daya Bay mass (§8.9.5); (t) 0νββ limits
                         (§8.9.7 — order-of-magnitude). Flag (i) pileup RESOLVED directionally
                         Inst-07. New flags: (u) PET positron range/non-collinearity §9.1.1;
                         (v) hadron-therapy statistics §9.1.2; (w) muon-tomography status
                         §9.4.1; (x) HL-LHC cross-sections/branching ratios §9.6.1; (y)
                         facility schedules §9.6; (z) proton-decay limits §10.7;
                         (aa) axion reach §10.8; (bb) dark-matter collider status §10.9;
                         (cc) vacuum-stability numbers §10.10; (dd) amplitude/QI status
                         §§10.11–10.12.
EXACT NEXT GENERATION TASK: Write PHYS-D22-Inst-09.md — Parts 11–12 Comparative Analysis
                         and Open Problems (~3,200 words combined): Part 11 — D21 QFT vs
                         D22 phenomenology; D23 nuclear boundary; D45 accelerators;
                         D46–48 frontiers; D26 condensed-matter analogies; SM vs EFT
                         hierarchy; cross-reference table. Part 12 — strong CP/axion;
                         hierarchy problem/naturalness; flavor puzzle; neutrino mass
                         mechanism; dark matter identity; proton decay/baryogenesis;
                         BSM search status; muon g−2/W mass; Higgs self-coupling/vacuum
                         stability; quantum gravity interface; problem classification.
```

---

*End of PHYS-D22-Inst-08.md — Installment 8 of 11 planned. Parts 9–10 complete. Next: Inst-09 (Parts 11–12).*
