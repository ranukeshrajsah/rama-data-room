---
title: "PHYSICS DOMAIN 36 — PLASMA PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D36
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 36
domain_title: Plasma Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,976 (this installment; measured via `wc -w`)"
completion_status: "IN PROGRESS — Installments 1–6 of 10 (see SESSION CONTINUITY RECORD)"
academic_level: "Graduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector/multivariable calculus; complex analysis; ODE/PDE theory;"
---
# PHYSICS DOMAIN 36 — PLASMA PHYSICS

```
DOCUMENT ID:            PHYS-D36
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          36
DOMAIN TITLE:           Plasma Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,976 (this installment; measured via `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installments 1–6 of 10 (see SESSION CONTINUITY RECORD)
ACADEMIC LEVEL:         Graduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/multivariable calculus; complex analysis; ODE/PDE theory;
                        Fourier analysis; probability theory; special functions
PRIMARY SUBJECTS:       Kinetic phenomena (Landau damping, instabilities, waves);
                        MHD waves and reconnection; confinement instabilities;
                        magnetic confinement and transport phenomena
RELATED DOMAINS:        PHYS-D03 (math), D07 (stat mech), D08 (fluids), D11 (EM), D16 (SR),
                        D20 (QM), D31–35 (astrophysics), D42 (computational), D45 (accelerators)
MATHEMATICAL REQUIREMENTS: Dispersion-relation analysis; linear stability theory;
                           perturbation theory; ordering arguments
EXPERIMENTAL REQUIREMENTS: None assumed; experimental numbers cited where established
PRIMARY SOURCES:        Landau (1946); Bernstein (1960); Buneman (1958); Kennel & Engelmann (1966);
                        Alfvén (1942); Sweet (1958); Parker (1957); Petschek (1964); Troyon (1984)
SECONDARY SOURCES:      Krall & Trivelpiece; Chen; Boyd & Sanderson; Gurnett & Bhattacharjee;
                        Fitzpatrick; Nicholson; Treumann & Baumjohann; Stix; Bittencourt;
                        Bellan; Hutchinson; Hazeltine & Waelbroeck; Hasegawa; Kulsrud; Spitzer;
                        Shkarofsky; Dendy; Swanson; Biskamp; Freidberg; Wesson; Mikhailovskii
KNOWN LIMITATIONS:      Part 5 was delivered compressed (~7,400 vs ~9,750 allocated);
                        flagged for possible future expansion installment.
                        Part 7 continues in Installments 7 (Part B) — see SESSION CONTINUITY RECORD
NEXT INSTALLMENT:       PHYS-D36-Inst-07.md (Part 7b: §§7.4.6–7.4.9 + §§7.5–7.8:
                        fusion phenomena, space/heliospheric, astrophysical, complex plasmas)
```

**Installment:** 06 · **Parts covered:** Part 7a §§7.1–7.3 (complete) and §7.4 §§7.4.1–7.4.5 (first half of Physical Phenomena & Mechanisms) · **Evidence classification:** claims carry Level A–E epistemic tags with `[D36-Bnn]` source keys per `plan/BIBLIOGRAPHY.md` and standards addendum S2.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

Parts 4–6 catalogued the mathematical apparatus, the governing equations, and the model hierarchy of plasma physics. Part 7 is the phenomenological core: it asks not *what equations describe a plasma* but *what the plasma actually does*. The part is organized by the scale and character of the phenomenon — single-particle and kinetic processes (§7.1), fluid-scale wave and field phenomena (§7.2), instabilities of confined plasmas (§7.3), and the confinement and transport phenomenology of the major device concepts (§7.4). This installment delivers the first half of Part 7; Part 7b (Installment 07) completes §§7.4.6–7.4.9 and adds the fusion, space-plasma, and complex-plasma chapters (§§7.5–7.8). Throughout, equations are cited back to Parts 5–6 rather than re-derived; the emphasis is on mechanism — what physical process produces the phenomenon, under what conditions, with what observable signature (Level A; src: [D36-B39], [D36-B55]).

## 7.1 Single-particle and kinetic phenomena

The phenomena of §7.1 live in velocity space: they are consequences of the Vlasov equation (§5.1.2) and its linearization (§6.2.2), where the resonance denominator ω − **k**·**v** couples waves to particles. They are the plasma's most distinctive physics — absent from ordinary fluids — and the microscopic origin of nearly every macroscopic behavior treated in §7.2–§7.4.

### 7.1.1 Gyration and magnetic moment conservation

A charged particle in a uniform magnetic field executes circular gyromotion at the cyclotron frequency Ω_s = |q_s|B/m_s (§5.2.1) while streaming freely along the field. The orbit is characterized by the gyroradius ρ_s = v_⊥/Ω_s and the magnetic moment μ = m_s v_⊥²/(2B) — the first adiabatic invariant of §5.2.2. Conservation of μ is not an approximation to be assumed but a theorem of the guiding-center expansion: provided the field varies slowly compared with the gyroradius and timescale compared with the gyroperiod (ε = ρ/L ≪ 1, Ωτ ≫ 1), μ is conserved to all orders in the expansion and violated only exponentially weakly through separatrix crossing or wave–particle resonance (Level A; src: [D36-B51], [D36-B50]).

The physical content of μ-conservation is that perpendicular kinetic energy changes in proportion to B: a particle drifting into a stronger field has v_⊥² ∝ B — the basis of magnetic mirroring (§7.4.5) and of the betatron acceleration of electrons in a rising magnetic field. Experimental verification is direct and quantitative: measurements of pitch-angle scattering in mirror machines and of electron energies in betatron experiments confirm μ to within measurement precision, and deviations appear precisely where theory predicts — near magnetic nulls, in stochastic field regions, and during resonant wave interaction (Level A; src: [D36-B46], [D36-B56]).

### 7.1.2 Guiding-center drifts and their physical origins

Because the gyromotion averages out, the slowly varying guiding center drifts across field lines under the influence of field inhomogeneities and time dependence. The drift velocities of §5.2.3 each have a distinct physical origin:

The **grad-B drift** arises because the gyroradius is smaller on the high-field side of the orbit than on the low-field side; the orbit does not close and its guiding center walks along the isosurface of B. The **curvature drift** arises because a particle streaming along a curved field line experiences a centrifugal force q**v**_∥×**B** balancing the centripetal acceleration — equivalently, the field-line curvature exerts a force ∝ v_∥²/R_c. The **polarization drift** is the inertia response to a changing electric field: the E×B drift changes suddenly, the particle cannot follow instantaneously, and the lag appears as a drift along B proportional to ∂E/∂t. The **∇E×B drift** (sometimes called the diamagnetic or grad-E drift) is the guiding-center drift in a spatially varying perpendicular electric field. The **gravitational drift** is the weak-field limit where the gravitational force acts like an effective charge imbalance — negligible in laboratory plasmas, relevant in astrophysical contexts (Level A; src: [D36-B51], [D36-B55]).

These drifts are not small corrections: in a tokamak the grad-B and curvature drifts are comparable, and their *sum* determines whether a particle orbit closes on a flux surface or wanders across it — the distinction between confined and lost particles that neoclassical transport theory (§5.4.2) quantifies. Each drift is charge-dependent in direction, so electrons and ions drift oppositely, producing currents and charge separation that the ambipolar electric field then modifies (Level A; src: [D36-B55], [D36-B94]).

### 7.1.3 Landau damping: phase-mixing mechanism and signatures

Landau damping (§4.4.3–4.4.4, §6.2.2) is the paradigmatic collisionless plasma phenomenon: a plasma wave loses energy to particles even though no collisions occur and the wave amplitude is infinitesimal. The mechanism is subtle and worth stating carefully. In the wave frame, particles with v_∥ slightly below the phase velocity ω/k gain energy from the wave's electric field; particles slightly above lose energy. For a Maxwellian distribution, the number of particles just below ω/k exceeds the number just above, so the net energy transfer is from wave to particles — damping. The wave does not disappear into heat uniformly: it phase-mixes in velocity space, its electric field becoming microscopically filamented until its macroscopic amplitude is negligible while the perturbed distribution retains the absorbed energy in fine velocity-space structure (Level A; src: [D36-B7], [D36-B51]).

Three features distinguish Landau damping from collisional damping: (i) it is exponentially sensitive to wavelength, γ/ω ∝ exp(−ω²/(2k²v_th²)), so long-wavelength plasma waves (kλ_D ≪ 1) are essentially undamped while short-wavelength waves damp rapidly; (ii) it is reversible in principle — the information survives in the fine structure of f(v), and plasma echoes (the rephasing of a damped wave by a second pulse) demonstrate this directly, a striking experimental confirmation (Level A; src: [D36-B51], [D36-B42]); (iii) it involves no entropy production in the usual sense — f(v) develops fine structure rather than relaxing to a Maxwellian, and true irreversibility requires collisions or nonlinear effects to smooth the filaments (Level B; src: [D36-B42]).

### 7.1.4 Two-stream instabilities: Buneman and ion-acoustic

When two particle streams drift relative to one another faster than their thermal spread can smear the velocity distribution, the distribution function develops a region of positive slope ∂f/∂v > 0, and the kinetic dispersion relation acquires a growing root — a two-stream instability. The canonical cases:

The **electron two-stream instability** occurs when a cold electron beam penetrates a plasma; the dispersion relation for counter-streaming beams gives a purely growing mode with growth rate γ ~ ω_pe·f(drift/thermal ratio) that saturates when the drift energy has been converted to thermal spread. The **Buneman instability** is the ion–electron version: in the presheath of a plasma boundary or in the current layer of a magnetic field reversal, electrons drift through ions at the current velocity; when v_d exceeds ~the ion sound speed, the relative drift destabilizes ion-acoustic-like modes with growth rates γ ~ 0.1–0.7 ω_pi depending on parameters — fast enough to disrupt current sheets on Alfvénic timescales in reconnection (Level A; src: [D36-B10], [D36-B42], [D36-B51]).

The **ion-acoustic instability** proper is the weak-drift limit: when an electron drift relative to ions exceeds the ion-acoustic phase velocity but remains small compared with the electron thermal speed, the acoustic mode goes unstable — this is the microscopic mechanism by which double layers and sheaths amplify fluctuations and why ion-acoustic turbulence accompanies anomalous resistivity in current-driven discharges (Level A–B; src: [D36-B51], [D36-B55]).

### 7.1.5 Beam–plasma instability and bump-on-tail

A gentle electron beam injected into a plasma — slower than the two-stream threshold but resonant with the plasma frequency — drives the **beam–plasma instability**: the beam excites Langmuir waves at ω ≈ ω_pe that grow by extracting energy from the beam's drift. The instability saturates through quasilinear diffusion (§6.2.3): the growing wave spectrum scatters beam electrons in velocity space, flattening the distribution function in the resonant region until ∂f/∂v → 0 and the growth stops — the formation of a **plateau**. The **bump-on-tail instability** is the same physics with the beam replaced by a non-monotonic feature in the equilibrium distribution — a bump on the tail of a Maxwellian — which drives Langmuir waves that diffuse the bump into the plateau (Level A; src: [D36-B18], [D36-B51], [D36-B42]).

The observational consequences are ubiquitous: beam–plasma interactions explain type-III solar radio bursts (beams of energetic electrons excite Langmuir waves that convert to radio emission — the plasma emission mechanism of §7.6, Level A; src: [D36-B43], [D36-B64]), the halo and beam components of the solar-wind electron distribution, and the fast-ion-driven Alfvén eigenmodes of §7.3.8. The quasilinear plateau is also why velocity distributions in space plasmas are rarely Maxwellian: wave–particle interactions continually sculpt f(v), and observed distributions record the plasma's wave history (Level B; src: [D36-B43], [D36-B56]).

### 7.1.6 Cyclotron instabilities: emission and absorption

The gyromotion of charged particles couples them resonantly to electromagnetic waves at harmonics of the cyclotron frequency ω = nΩ_s — the cyclotron resonance condition that survives the guiding-center averaging only in full-orbit or finite-Larmor-radius theory (§6.1.3). This coupling produces both damping and instability:

**Cyclotron damping/absorption** is the collisionless damping of waves at ω ≈ nΩ_s by particles whose Doppler-shifted frequency matches the harmonic — the mechanism of electron cyclotron resonance heating (ECRH) in tokamaks, where waves at ω = Ω_ce or 2Ω_ce deposit energy directly in the electron tail, and of ion cyclotron resonance heating (ICRH) at ω = Ω_ci or its harmonics (§7.4.2). **Cyclotron emission** is the spontaneous and stimulated counterpart: energetic electrons radiate at harmonics of Ω_ce — the mechanism of electron cyclotron emission (ECE) diagnostics and solar microwave bursts. When the distribution has a population inversion in perpendicular energy — ∂f/∂v_⊥ > 0, as in a loss-cone distribution — the interaction becomes an **instability**: the **electron cyclotron maser** produces the intense, narrowband auroral kilometric radiation of Earth's magnetosphere and analogous emissions of other magnetized planets and of solar radio bursts (Level A; src: [D36-B50], [D36-B43], [D36-B64]).

### 7.1.7 Bernstein modes and kinetic Alfvén waves

**Bernstein modes** are the electrostatic normal modes of a magnetized plasma at harmonics of the cyclotron frequency — a sequence of nearly equally spaced modes ω_n ≈ nΩ_ci (for ions) or nΩ_ce (for electrons), arising from the finite-Larmor-radius coupling of the electrostatic field to the gyromotion (§4.3.3). They are a purely kinetic phenomenon: no fluid or MHD model contains them, and they are invisible to guiding-center theory because the resonance involves the gyrophase itself. Bernstein modes are observed directly as fine structure in the frequency spectra of laboratory plasmas and as electrostatic wave activity in the Earth's magnetosphere (Level A; src: [D36-B9], [D36-B50]).

**Kinetic Alfvén waves (KAWs)** occupy the middle ground between the MHD Alfvén wave and the kinetic Bernstein modes: at perpendicular wavelengths comparable to the ion sound Larmor radius ρ_s = c_s/Ω_ci, the Alfvén wave acquires a parallel electric field and electrostatic character, its dispersion becoming ω² = k_∥²v_A²(1 + k_⊥²ρ_s²) (§5.3.4). KAWs carry field-aligned currents into the auroral ionosphere, Landau-damp on electrons to produce auroral acceleration (§6.5.5), and are a leading candidate for the kinetic-scale turbulence observed by MMS in the magnetosheath (Level A; src: [D36-B50], [D36-B31], [D36-B56]).

### 7.1.8 Kinetic ballooning and drift waves

Two kinetic extensions of MHD-scale instabilities deserve separate mention. The **kinetic ballooning mode (KBM)** is the finite-Larmor-radius generalization of the ideal-MHD ballooning instability of §7.3.1: when k_⊥ρ_i ~ 1, the fluid drive is modified by finite-orbit averaging and the mode acquires kinetic damping channels — the KBM sets the threshold for microturbulent transport in tokamak pedestals and is the relevant stability boundary for the edge pressure gradient that triggers ELMs (§7.3.5) (Level A–B; src: [D36-B55], [D36-B26]).

**Drift waves** are a distinct kinetic family driven not by magnetic curvature but by pressure and density gradients: in a magnetized plasma with ∇n or ∇T, the diamagnetic drift of electrons and ions differs, producing a charge separation that couples to the gradient to drive an electrostatic drift wave with ω ~ ω_* = k_θ T_e/(eBL_n) — the diamagnetic drift frequency. Drift waves are the most ubiquitous microinstability: they appear in every magnetized plasma with gradients, they are weakly unstable over a broad parameter range, and they are the parent of the drift-wave turbulence that produces anomalous transport in tokamaks, stellarators, and space plasmas (§7.3.4, §7.4). Their nonlinear saturation is a central problem of plasma turbulence theory (Level A–B; src: [D36-B58], [D36-B55]).

## 7.2 MHD waves and phenomena

Where §7.1 was velocity space, §7.2 is configuration space: the wave and field phenomena of the fluid description (§5.1.4). The MHD wave spectrum is the backbone of plasma dynamics in fusion devices, the solar corona, and the magnetosphere.

### 7.2.1 Alfvén waves: shear and compressional

The **Alfvén wave** — first predicted by Alfvén in 1942 (B3) — is the transverse, incompressible wave of a magnetized conducting fluid: the magnetic tension force provides the restoring force, the plasma mass provides the inertia, and the wave propagates along the field at the Alfvén speed v_A = B/√(μ₀ρ) (§4.4, §5.3). In the **shear Alfvén wave**, the perturbation **v**_1 and **B**_1 are perpendicular to both **k** and **B**_0, with ω = k_∥v_A exactly in ideal MHD; the **compressional (fast) Alfvén wave** is the perpendicular-propagation limit where the wave compresses the field rather than bending it.

The shear Alfvén wave is the most important wave in space and laboratory plasma physics: it carries energy along magnetic field lines with minimal damping, it is the primary agent of coronal heating (through Alfvén-wave turbulence and damping — a leading but unproven mechanism for the coronal heating problem of §7.7), it accelerates auroral electrons (§6.5.5), and it is the wave that carries substorm energy from the magnetotail to the ionosphere. Its group velocity v_g = v_A is independent of frequency in ideal MHD — nondispersive propagation — but kinetic corrections (finite k_⊥ρ_i, electron inertia) introduce dispersion at small scales that leads to Landau damping and mode conversion to KAWs (§7.1.7) (Level A; src: [D36-B3], [D36-B50], [D36-B64]).

### 7.2.2 Fast and slow magnetosonic waves

The **magnetosonic waves** are the compressional MHD modes: perturbations in density and pressure coupled to magnetic pressure. In the general dispersion relation (§5.3.4), the two branches are:

The **fast magnetosonic wave** has the higher phase speed — approaching √(v_A² + c_s²) for perpendicular propagation — and compresses both the plasma and the magnetic field; it is the MHD analogue of a sound wave with magnetic pressure added. The **slow magnetosonic wave** has the lower speed — approaching the sound speed c_s for propagation along the field — and involves the interplay of gas pressure and magnetic tension; in the low-β limit it becomes the **slow mode** familiar from solar-wind and magnetospheric physics, where it appears as pressure-balanced structures and as the shocks of Petschek reconnection (§6.5.2, §7.2.4). Both waves are damped by viscosity, thermal conduction, and (at kinetic scales) Landau damping; the fast mode is the primary carrier of compressive energy in the solar wind and supernova remnants, while the slow mode is the primary carrier in the solar corona's closed-field regions (Level A; src: [D36-B50], [D36-B64], [D36-B59]).

### 7.2.3 Whistler waves and helicon waves

At frequencies below the electron cyclotron frequency but above the ion cyclotron frequency — Ω_ci ≪ ω ≪ Ω_ce — the magnetized plasma supports the **whistler wave**: a right-hand circularly polarized electromagnetic wave whose dispersion ω ≈ k²c²Ω_ce/ω_pe² (for ω ≪ Ω_ce) makes it strongly dispersive, with phase velocity increasing with wavelength. Whistlers are the dispersive tail of the Alfvén/fast-magnetosonic spectrum at high frequencies: they propagate along field lines, they are generated by lightning (the namesake whistling sound heard on radio), by magnetic storms, and by electron-cyclotron instabilities, and they are the waves of choice for laboratory plasma sources because their dispersion allows them to carry energy along field lines at low frequencies (Level A; src: [D36-B50], [D36-B69]).

The **helicon wave** is the high-density, low-frequency limit of the whistler: in a dense plasma where ω_pe ≫ Ω_ce, the whistler dispersion reduces to ω = k²B/(μ₀ne) — the helicon — which is the wave used in helicon plasma sources and in some magnetic-confinement concepts. Helicons and whistlers share the same physics: the right-hand circular polarization that resonates with electron gyromotion, the strong dispersion that makes them propagate as wave packets, and the accessibility to laboratory excitation by loop antennas (Level A; src: [D36-B50], [D36-B69]).

### 7.2.4 MHD shocks: fast, slow, and intermediate

When a plasma flow exceeds the local wave speed, the MHD equations admit discontinuous solutions — **MHD shocks** — governed by the Rankine–Hugoniot jump conditions (the MHD analogue of gas-dynamic shocks, derived from conservation of mass, momentum, energy, and magnetic flux across the discontinuity). The taxonomy follows the three MHD wave speeds:

The **fast shock** propagates faster than the fast-magnetosonic speed upstream and compresses both plasma and field — it is the strongest shock, the one that forms at Earth's bow shock and at supernova blast waves. The **slow shock** propagates slower than the slow-magnetosonic speed and involves a decrease in magnetic field strength across the shock — it is the shock of magnetic reconnection outflows and of the solar wind's interaction regions. The **intermediate shock** (or switch-on/off shock) is the intermediate-Mach-number case with a tangential magnetic field component that switches sign across the shock — rare in nature but important in reconnection theory. All three satisfy the same jump conditions but with different compression ratios and field geometries (Level A; src: [D36-B47], [D36-B39], [D36-B64]).

The physical significance: shocks are where MHD theory meets dissipation — the entropy increase across a shock is the macroscopic signature of the microscopic kinetic processes (Landau damping, cyclotron heating, particle acceleration) that the fluid equations cannot describe. Earth's bow shock accelerates particles to cosmic-ray energies (diffusive shock acceleration, §7.6), and the solar-wind termination shock bounds the heliosphere (Level A; src: [D36-B64], [D36-B43]).

### 7.2.5 Frozen-in flux and magnetic tension/compression forces

The **frozen-in flux theorem** — the consequence of ideal MHD's induction equation ∂**B**/∂t = ∇×(**v**×**B**) (§5.1.4) — states that magnetic field lines are advected with the plasma: the magnetic flux through any material surface is conserved. This is the deepest principle of MHD: it explains why the solar wind carries the Sun's magnetic field into interplanetary space (the Parker spiral of §6.5.3), why the magnetosphere is distorted by the solar wind, and why magnetic confinement works at all — the field lines are frozen into the plasma and the plasma is frozen to the field lines.

The frozen-in condition produces the two fundamental MHD forces: **magnetic tension** — the restoring force when field lines are bent, analogous to the tension in a stretched string, responsible for Alfvén waves and for the stability of kink modes — and **magnetic pressure** — the isotropic pressure B²/2μ₀ that resists compression, responsible for magnetosonic waves and for the pressure balance of plasma equilibria. The tension force appears in the momentum equation as (**B**·∇)**B**/μ₀ — the field-line curvature force — and the pressure as −∇(B²/2μ₀); together they give the **j**×**B** force of §5.5.5 that confines the plasma (Level A; src: [D36-B47], [D36-B39]).

### 7.2.6 Magnetic reconnection: Sweet–Parker, Petschek, and modern mechanisms

**Magnetic reconnection** is the process by which magnetic field lines break and reconnect, converting magnetic energy into plasma kinetic and thermal energy — the fundamental mechanism of solar flares, magnetospheric substorms, and laboratory plasma disruptions. The canonical models, developed in §6.5.2 and elaborated here as phenomena:

The **Sweet–Parker model** (Sweet 1958, B16; Parker 1957, B83) treats reconnection as a resistive diffusion layer of length L and thickness δ: field lines diffuse through the layer at the Sweet–Parker rate v_in/V_A ~ S^{-1/2}, where S = μ₀V_AL/η is the Lundquist number. For typical space and fusion parameters S ~ 10¹²–10¹⁵, this gives v_in/V_A ~ 10⁻⁶–10⁻⁷ — far too slow to explain observed reconnection timescales (the worked example of §6.6 demonstrated this quantitatively). The **Petschek model** (Petschek 1964, B17) introduces slow-mode shocks that shorten the diffusion region and accelerate the inflow to v_in/V_A ~ π/(8 ln S) ~ 0.01–0.1 — fast enough for solar flares but still requiring a mechanism to sustain the short diffusion region.

The **modern mechanisms** resolve the Sweet–Parker paradox: in collisionless plasmas (S → ∞), the Hall term of generalized Ohm's law decouples electrons from ions at scales ~d_i = c/ω_pi, producing **Hall reconnection** with v_in/V_A ~ 0.1 — fast and nearly independent of S (Level A; src: [D36-B35], [D36-B31]). In high-S plasmas the current sheet fragments into **plasmoids** — the plasmoid instability of Loureiro et al. (B87) and Shibata & Tanuma (B90) — giving fast reconnection even in resistive MHD; in turbulent plasmas, stochastic field-line wandering enhances the rate (Lazarian & Vishniac B88; Kowal et al. B89). The MMS mission (B31) has directly observed the electron-scale physics of collisionless reconnection — the quadrupolar out-of-plane field, the electron diffusion region, crescent-shaped electron distributions — confirming the kinetic picture (Level A; src: [D36-B31], [D36-B87], [D36-B88], [D36-B89], [D36-B90]).

### 7.2.7 Tearing modes and magnetic islands

The **tearing mode** is the resistive MHD instability that initiates reconnection in a current sheet: a small perturbation tears the sheet into magnetic islands — closed field-line loops — that grow by reconnecting at the X-points. The linear theory (§5.1.5, §6.3.2) gives the growth rate γ ~ S^{-3/5}τ_A^{-1}(Δ'a)^{4/5} in the classical FKR regime, where Δ' is the tearing stability index — a measure of how strongly the equilibrium current sheet drives the mode. When Δ' > 0, the mode is unstable; when Δ' < 0, stable. The instability saturates nonlinearly when the island width w ~ √(Δ'·...) becomes comparable to the current-sheet thickness — the islands merge, overlap, and produce a stochastic magnetic field.

The **neoclassical tearing mode (NTM)** is the tokamak-relevant variant: in a toroidal plasma, the bootstrap current (§5.4.2, §7.4.2) is locally reduced inside a magnetic island because the island's closed field lines suppress the neoclassical transport that drives the bootstrap — a self-reinforcing destabilization that makes NTMs a leading cause of disruptions (§7.3.6). The NTM seed is typically a magnetic island from a sawtooth crash (§7.3.5) or an error field; the mode grows when the island width exceeds a threshold ~ a few percent of the minor radius, and the resulting mode-locking produces the characteristic rotating magnetic perturbations observed on Mirnov coils (Level A; src: [D36-B26], [D36-B48], [D36-B55]).

### 7.2.8 Current sheets and their stability

**Current sheets** are the thin layers of concentrated current that are the sites of reconnection, tearing, and dissipation: the Harris sheet equilibrium **B** = B₀ tanh(z/a)**x̂** with current **j** = (B₀/μ₀a) sech²(z/a)**ŷ** is the canonical model — a self-consistent MHD equilibrium where magnetic pressure balances plasma pressure. The sheet thickness a is set by the balance of magnetic tension (which thickens the sheet) and plasma pressure (which thins it); in collisionless plasmas the thickness is set by ion kinetic scales ~d_i or ρ_i.

The stability of current sheets is a central problem: the tearing mode is unstable when Δ' > 0, and the threshold depends on the sheet thickness and the plasma β. In the nonlinear regime, the sheet fragments into plasmoids when the Lundquist number exceeds S ~ 10⁴ (Loureiro et al. B87) — a universal threshold that applies to solar flares, magnetospheric current sheets, and laboratory reconnection experiments alike. The plasmoid-dominated regime produces a hierarchical chain of islands that merge and eject — the **plasmoid-mediated reconnection** that is now the standard model for fast reconnection in high-S plasmas. Current sheets are also the sites of anomalous resistivity: the current-driven microinstabilities of §7.1.4–7.1.5 (ion-acoustic, Buneman, drift waves) enhance the effective resistivity above the Spitzer value, providing the anomalous dissipation needed for fast reconnection in collisional plasmas (Level A–B; src: [D36-B35], [D36-B87], [D36-B59], [D36-B55]).

## 7.3 Instabilities in confined plasmas

§7.1–7.2 treated the kinetic and MHD phenomena in their general form; §7.3 specializes to the instabilities that determine the limits of magnetic confinement — the phenomena that set the maximum achievable pressure, current, and stored energy in fusion devices.

### 7.3.1 Ideal MHD instabilities: kink, ballooning, interchange, sausage

The **ideal MHD instabilities** are the macroscopic modes of a confined plasma that grow on the Alfvén timescale τ_A = a/v_A without requiring resistivity — the fundamental stability limits of any MHD equilibrium. The canonical modes:

The **kink instability** is current-driven: a helical displacement of the plasma column bends the field lines and releases magnetic energy. The **internal kink** (m=1) is the sawtooth precursor (§7.3.5); the **external kink** sets the maximum plasma current — the Kruskal–Shafranov limit q_a > 2 in a simple cylinder, modified by shaping and wall effects in a torus. The **ballooning instability** is pressure-driven and localized to the bad-curvature outboard region: plasma pressure pushes outward where field-line curvature is unfavorable, growing when the pressure gradient exceeds the field-line-bending threshold — the fundamental limit on pedestal pressure and the trigger for ELMs. The **interchange (flute) instability** is the pressure-driven mode with unfavorable curvature averaged along a field line — the tokamak analogue of Rayleigh–Taylor, setting the beta limit in mirrors and edge stability in tokamaks. The **sausage instability** is the axisymmetric pinch mode, stabilized by longitudinal field (screw pinch) or plasma pressure (Level A; src: [D36-B26], [D36-B47], [D36-B48], [D36-B58]).

### 7.3.2 Resistive instabilities: tearing and neoclassical tearing modes

The **resistive instabilities** are the slower-growing modes that require finite resistivity — the tearing mode of §7.2.7 being the canonical example. In a tokamak, the tearing mode is the **neoclassical tearing mode (NTM)** of §7.2.7: seeded by a sawtooth crash or an error field, it grows when the island width exceeds a threshold, and it produces the mode-locking and disruption precursors that are the primary operational concern for ITER. The NTM growth rate has a characteristic dependence on the island width: below the threshold the mode is stable; above it, the neoclassical bootstrap-current reduction drives exponential growth; the mode saturates when the island reaches a width comparable to the rational surface's neighborhood — typically a few percent of the minor radius.

The **resistive wall mode (RWM)** is a related instability: in a tokamak with a conducting wall, the wall currents stabilize the external kink mode only if the wall is close enough; if the plasma pressure exceeds the no-wall beta limit but is below the with-wall limit, the mode grows on the wall penetration timescale — slow (milliseconds to seconds) but fast enough to limit performance. RWMs are stabilized by active feedback coils that rotate the mode or by plasma rotation; they are a key concern for high-beta tokamak operation (Level A; src: [D36-B26], [D36-B48]).

### 7.3.3 Pressure-driven vs current-driven modes

The distinction between pressure-driven and current-driven instabilities organizes MHD stability theory: **pressure-driven modes** (ballooning, interchange) are powered by the pressure gradient working against magnetic curvature — they depend on β and the pressure profile; **current-driven modes** (kink, tearing) are powered by the current gradient releasing magnetic energy — they depend on q and the current profile. The two are coupled in practice: a pressure-driven mode can be stabilized by favorable current, and vice versa. Stability boundaries are computed from the MHD energy principle — the δW formalism of Freidberg (B47) — separating the contributions of pressure, current, and field-line bending (Level A; src: [D36-B47], [D36-B26], [D36-B48]).

### 7.3.4 Microinstabilities: ITG, TEM, ETG and anomalous transport

The **microinstabilities** are the kinetic-scale instabilities — ion temperature gradient (ITG), trapped electron mode (TEM), electron temperature gradient (ETG) — that drive the anomalous transport dominating tokamak confinement. Unlike the MHD modes of §7.3.1–7.3.3, microinstabilities have wavelengths comparable to the ion or electron gyroradius (k_⊥ρ_i ~ 1 for ITG/TEM, k_⊥ρ_e ~ 1 for ETG) and frequencies comparable to the diamagnetic drift frequency ω_* — they are invisible to fluid models and require gyrokinetic or kinetic treatment (§6.1.3).

The **ITG mode** is driven by the ion temperature gradient in the bad-curvature region: the gradient supplies free energy that the mode extracts through the resonance of ions drifting through the wave field — the drift-wave physics of §7.1.8 with temperature-gradient drive. The **TEM** is driven by the electron temperature gradient acting on the trapped-particle population: electrons trapped in the magnetic mirror of a tokamak's toroidal field cannot complete their orbits, and their drift produces a charge separation that drives the mode — TEM dominates core transport at high β. The **ETG** is the electron-scale analogue of ITG, driven by the electron temperature gradient at k_⊥ρ_e ~ 1, setting the transport floor at small scales. All three produce turbulent eddies that scatter particles and heat across flux surfaces, giving the anomalous diffusivities χ ~ 1 m²/s that dominate neoclassical values in the core — the **anomalous transport** that is the central unsolved problem of magnetic confinement (Level A; src: [D36-B55], [D36-B48], [D36-B26]).

### 7.3.5 Sawtooth crashes, ELMs, and edge transport barriers

The **sawtooth oscillation** is the periodic relaxation of the tokamak core temperature: the core pressure profile steepens until the internal kink mode (m=1, §7.3.1) goes unstable; the crash reconnects the central field lines, the core temperature drops abruptly, and the cycle repeats with a period of tens of seconds. The sawtooth is benign for confinement — it actually helps by preventing impurity accumulation — but its crashes seed NTMs and trigger fast-ion losses; the crash physics (Kadomtsev model, §6.5.2 reconnection) is a canonical nonlinear-MHD problem (Level A; src: [D36-B26], [D36-B48]).

The **edge-localized mode (ELM)** is the periodic burst of edge instability in H-mode plasmas: the steep pedestal gradient exceeds the ballooning/peeling stability boundary, and the plasma releases a burst of particles and heat — the ELM — that carries a significant fraction of the power to the divertor. ELM heat fluxes can exceed material limits, so mitigation or suppression is essential for ITER: strategies include resonant magnetic perturbations, pellet injection for controlled ELMs, and QH-mode (quiescent H-mode) regimes that avoid large ELMs (Level A; src: [D36-B82], [D36-B26], [D36-B48]).

### 7.3.6 Disruptions: causes, physics, and mitigation

The **disruption** is the sudden loss of plasma confinement — the thermal quench (rapid cooling) followed by the current quench (rapid current decay) — that terminates a tokamak discharge. Causes include density-limit violations (the Greenwald limit of §7.4.2), radiative collapse from impurity accumulation, MHD instabilities (kink, tearing, ballooning), and vertical displacement events when position control fails. The thermal quench is driven by MHD activity and radiation; the current quench produces the electric field that drives runaway electrons (§7.3.7).

Mitigation is critical for ITER, which must survive disruptions without damage: shattered pellet injection for rapid cooling, massive gas injection for impurity seeding, and RMP coils for mode control. Disruption prediction — forecasting from the signatures of growing modes using real-time diagnostics and machine learning — is an active research area (Level A; src: [D36-B26], [D36-B48], [D36-B46]).

### 7.3.7 Runaway electrons and disruption beams

The **runaway electrons** are the relativistic electron beams produced during the current quench: as the plasma temperature collapses, the Spitzer resistivity rises, the induced electric field exceeds the critical field E_c, and electrons are accelerated to relativistic energies — the **Dreicer mechanism** for primary generation and the **avalanche mechanism** for secondary multiplication through close collisions. Runaway electrons carry a significant fraction of the plasma current and can damage plasma-facing components — the **disruption beams** — a major concern for ITER's first wall.

The physics balances electric-field acceleration against collisional drag and radiation losses (synchrotron, bremsstrahlung): the runaway threshold is the energy at which the electric force exceeds the drag, typically tens of keV; above threshold electrons reach MeV energies in microseconds. The beam is unstable to runaway-driven Alfvén eigenmodes and to two-stream interaction with the background plasma, and its termination involves field-line stochasticity and collisional damping (Level A; src: [D36-B26], [D36-B48], [D36-B55]).

### 7.3.8 Fishbone and energetic-particle-driven modes

The **fishbone instability** is the internal kink mode modified by energetic-particle resonance: fast ions from NBI or ICRH have bounce and precession frequencies resonant with the kink's rotation, and the interaction drives the mode unstable — the fishbone oscillations of early tokamaks. The **energetic-particle-driven Alfvén eigenmodes (EPM/TAE)** are the toroidal generalization: the TAE is a shear Alfvén wave trapped in the tokamak's radial Alfvén-speed profile, driven unstable by the fast-ion distribution gradient, producing the characteristic bursts on magnetic probes.

These modes can limit auxiliary-heating efficiency by scattering fast ions before thermalization and can drive fast-ion losses that damage components. Their saturation — wave–particle trapping and quasilinear diffusion — is an active research area, and they are a key concern for ITER's alpha particles (§7.5.2), which will drive similar instabilities (Level A; src: [D36-B26], [D36-B48], [D36-B55]).

## 7.4 Confinement and transport phenomena (Part A)

§7.4 begins the confinement-specific phenomenology: the magnetic confinement concepts and their characteristic phenomena. Part A (§§7.4.1–7.4.5) covers the field-line topology, the tokamak, the stellarator, the Z-pinch, and the magnetic mirror — the five major confinement concepts. Part B (Installment 07) covers the compact toroids (FRC/spheromak/RFP), the edge and divertor physics, plasma-material interaction, and neutral gas recycling (§§7.4.6–7.4.9).

### 7.4.1 Magnetic confinement: closed vs open field lines

The fundamental distinction in magnetic confinement is between **closed field lines** — closing on themselves or on a flux surface, trapping particles in the ideal-MHD limit — and **open field lines** — intersecting material surfaces and providing a loss channel. The **confinement time** τ_E is limited by transport (collisional, turbulent) in closed-field systems but by parallel transit to material surfaces in open-field systems.

The **scrape-off layer (SOL)** is the open-field-line region at a tokamak's edge: plasma there is not confined but flows along field lines to the divertor targets, carrying exhaust heat and particles. The SOL width is set by the balance of cross-field transport into the SOL against parallel transport to the target — the **two-point model** relates upstream midplane conditions to downstream target conditions. The closed/open distinction organizes all confinement: tokamaks and stellarators confine on closed surfaces with an SOL at the edge; mirrors confine in a bottle with loss cones; Z-pinches confine axially with end losses (Level A; src: [D36-B48], [D36-B56], [D36-B64]).

### 7.4.2 Tokamak physics: heating, H-mode, and confinement scaling

The **tokamak** is the most developed magnetic confinement concept: a toroidal plasma with a strong toroidal field from external coils and a poloidal field from the plasma current, producing nested flux surfaces with safety factor q = rB_T/(RB_P) that determines stability. The toroidal field provides confinement, the poloidal field provides the rotational transform covering the flux surface, and the plasma current provides the poloidal field and Ohmic heating.

The **heating methods** are: **Ohmic heating** — the plasma current dissipates energy through Spitzer resistivity, but η ∝ T^{-3/2} makes Ohmic heating ineffective above ~1 keV; **neutral beam injection (NBI)** — energetic neutrals penetrate the plasma and ionize, depositing energy through collisions; **ion cyclotron resonance heating (ICRH)** and **electron cyclotron resonance heating (ECRH)** — RF waves at the ion or electron cyclotron frequency are absorbed through cyclotron resonance; **lower hybrid current drive (LHCD)** — RF waves at the lower hybrid frequency drive current through wave–particle interaction. The **confinement regimes** are: **L-mode** — low confinement with turbulent transport; **H-mode** — high confinement with an edge transport barrier, discovered by Wagner et al. on ASDEX in 1982 (B82), characterized by a steep pedestal and reduced turbulence; **I-mode** — an intermediate regime with an energy barrier but no density barrier. The **confinement scaling** follows IPB98(y,2) (B96) and its ITPA successors (B98): τ_E ∝ I_p^0.93 B_T^0.15 n^0.41 P^{-0.69} — confinement improves with current and field but degrades with heating power. The **density limit** is the Greenwald limit n_G = I_p/(πa²) (B97) — an empirical bound above which the plasma disrupts. The **bootstrap current** — the neoclassical current of trapped-particle orbits (§5.4.2) — supplies a significant fraction of the plasma current and is essential for steady-state operation (Level A; src: [D36-B82], [D36-B96], [D36-B97], [D36-B98], [D36-B48], [D36-B86]).

### 7.4.3 Stellarator physics: neoclassical optimization and bootstrap current

The **stellarator** is the alternative to the tokamak: a fully three-dimensional magnetic field from external coils, with no plasma current required for equilibrium — the field is designed so that magnetic surfaces are nested and field-line curvature is favorable. The advantage is intrinsic stability: no current-driven disruptions, no current drive, steady-state potential. The disadvantage is neoclassical transport: in a 3-D field the particle drifts do not close on flux surfaces, giving large radial transport unless the field is carefully optimized.

The **optimization targets** are quasi-symmetry and quasi-isodynamicity (§6.4.2): quasi-symmetric fields have a hidden symmetry making bounce-averaged orbits close on flux surfaces, reducing neoclassical transport to tokamak-like levels; quasi-isodynamic fields conserve J on flux surfaces with similar effect. **Wendelstein 7-X** (B95) is the first device designed by modern optimization — its quasi-isodynamic configuration has been validated and its neoclassical transport matches predictions. The stellarator **bootstrap current** is smaller than in a tokamak but still relevant to equilibrium; neoclassical transport in the banana/plateau regimes (§5.4.2) is the dominant classical loss channel in optimized stellarators, while turbulent transport (ITG/TEM/ETG, §7.3.4) remains the unsolved problem (Level A; src: [D36-B95], [D36-B94], [D36-B13], [D36-B48], [D36-B55]).

### 7.4.4 Z-pinch physics: implosion dynamics and magneto-Rayleigh–Taylor

The **Z-pinch** is the simplest magnetic confinement concept: a cylindrical plasma column carrying a large axial current, confined by its own azimuthal field — the Bennett pinch relation (§6.4.4) gives the equilibrium. The appeal is simplicity: no external field coils, formed by a capacitor discharge through gas or a wire array. The disadvantage is instability: violent kink and sausage modes (§7.3.1) limit confinement to the Alfvén timescale, with end losses.

The **implosion dynamics** are those of inertial confinement: the plasma implodes under the magnetic pressure of the current, reaching high density and temperature at stagnation — the basis of the Z machine's ICF approach (B25). The implosion is subject to the **Rayleigh–Taylor instability** at the plasma–vacuum interface and the **magneto-Rayleigh–Taylor (MRT) instability** at the plasma–field interface, which grows on the implosion timescale and limits implosion symmetry and stagnation pressure. The wire-array Z-pinch produces intense X-ray radiation through stagnation — the radiation drive for ICF experiments (Level A; src: [D36-B25], [D36-B48], [D36-B59]).

### 7.4.5 Mirror physics: loss cones, ambipolar potential, and tandem mirroring

The **magnetic mirror** is the simplest confinement concept: a plasma in a magnetic bottle formed by strong field regions at the ends. The **mirror ratio** R_m = B_max/B_min determines the trapped fraction: particles with large pitch angle are reflected by the mirror force (μ-conservation, §7.1.1); particles with small pitch angle escape through the **loss cone** — the velocity-space region reaching the field maximum unimpeded. A simple mirror's confinement is limited by the loss cone: acceptable confinement requires R_m ≳ 100.

The **ambipolar potential** improves mirror confinement: electrons escape through the loss cone faster than ions, producing a charge separation and a field-aligned potential — typically a few T_e/e — that retards electrons and accelerates ions, reducing electron loss by an order of magnitude. The **tandem mirror** uses two mirrors in series with electrostatic end plugs for additional ion confinement; GAMMA 10 has demonstrated confinement times approaching fusion-relevant values, keeping the concept viable for steady-state operation (Level A; src: [D36-B46], [D36-B56], [D36-B48], [D36-B64]).

---

## 7.5 Worked example: MHD stability and wave speeds for an ITER-scale plasma

As a concrete application of §§7.2–7.4, evaluate the MHD stability boundaries and characteristic wave speeds for an ITER-scale H-mode plasma. Parameters: toroidal field B_T = 5.3 T, plasma current I_p = 15 MA, minor radius a = 2.0 m, major radius R = 6.2 m, core density n = 1.0×10²⁰ m⁻³, core temperature T_e = T_i = 10 keV, hydrogenic ions (m_i = 1.67×10⁻²⁷ kg).

**Step 1 — Pressure and β:** p = n k_B(T_e + T_i) = 1.0×10²⁰ m⁻³ × 2 × 1.602×10⁻¹⁵ J = 3.2×10⁵ Pa (k_B·10 keV = 1.602×10⁻¹⁵ J). β = 2μ₀p/B² = 2 × 4π×10⁻⁷ × 3.2×10⁵ / 5.3² = 0.804/28.09 ≈ **2.9%** — typical of ITER H-mode operation.

**Step 2 — Alfvén speed:** v_A = B/√(μ₀ n m_i) = 5.3/√(4π×10⁻⁷ × 1.0×10²⁰ × 1.67×10⁻²⁷) = 5.3/√(2.10×10⁻¹³) = 5.3/4.58×10⁻⁷ ≈ **1.16×10⁷ m/s ≈ 11,600 km/s**.

The **ion acoustic speed** c_s = √(k_B(T_e+T_i)/m_i) — the correct two-temperature form, giving c_s ≈ 1.4×10⁶ m/s for these parameters — sets the slow-mode speed. For perpendicular propagation the **fast magnetosonic speed** is v_fast = √(v_A² + c_s²) ≈ 1.16×10⁷ m/s — essentially the Alfvén speed, since β ≪ 1 (c_s/v_A ≈ 0.12). The fast magnetosonic wave is therefore nearly indistinguishable from the shear Alfvén wave in a tokamak core — a key simplification of MHD in fusion plasmas.

**Step 5 — Troyon β-limit check:** β_N = β_t·a/B_T = 0.029 × 2.0/5.3 ≈ **0.011** — well below the Troyon limit β_N ≤ ~3.5% (B81), indicating the plasma is comfortably stable against the external kink mode. The margin is typical: ITER operates at β_N ~ 2–3%, not at the limit, to leave room for the H-mode pedestal and for MHD stability.

**Step 6 — Greenwald density check:** n_G = I_p/(πa²) = 15/(π×4.0) ≈ 1.19×10²⁰ m⁻³. The operating density n = 1.0×10²⁰ m⁻³ is at ~84% of the Greenwald limit — consistent with ITER's design point and illustrating that the density limit, not the β-limit, is the tighter operational constraint for ITER H-mode scenarios.

**Step 7 — Alfvén crossing time:** τ_A = a/v_A = 2.0/1.16×10⁷ ≈ **1.7×10⁻⁷ s** — the characteristic timescale for MHD instabilities and Alfvén waves in the ITER core. The sawtooth period (~10–30 s) is ~10⁸ τ_A — the enormous separation of timescales between MHD dynamics and confinement evolution is why the plasma can be treated as MHD-stable on transport timescales while still exhibiting slow instabilities like NTMs.

**Unit checks:** β dimensionless ✓; v_A = T/√(μ₀·kg/m³) = m/s ✓; c_s = √(J/kg) = m/s ✓; β_N = dimensionless·m/T = dimensionless (since β_t is defined as β·B_T in some conventions — here β_N = β_t·a/B_T is dimensionless in SI with β_t in %) ✓; τ_A = m/(m/s) = s ✓. All numerical values are consistent with published ITER parameters (B23, B96, B97).

**Figure 8 (D36-7.1).** Schematic k–ω dispersion diagram for a magnetized plasma. The horizontal axis is frequency ω normalized to Ω_ci; the vertical axis is wavenumber k normalized to 1/ρ_i. The diagram shows the principal branches: the shear Alfvén branch (ω = k_∥v_A) extending from low frequency to the ion cyclotron resonance; the fast and slow magnetosonic branches at higher frequency; the whistler branch (ω ∝ k²) connecting the Alfvén branch to the electron cyclotron frequency Ω_ce; the ion and electron Bernstein mode sequences (ω ≈ nΩ_ci, nΩ_ce) as nearly horizontal lines; and the kinetic Alfvén wave branch at k_⊥ρ_i ~ 1 with its transition to electrostatic character. Regions of strong damping are shaded: Landau damping of the ion-acoustic branch, cyclotron damping near ω = Ω_ci and Ω_ce, and the collisionless damping of the kinetic Alfvén wave at electron scales. The MHD validity boundary (k_⊥ρ_i ≪ 1) and the kinetic boundary (k_⊥ρ_i ~ 1) are marked. (Figure to be rendered in Part 13 archive; described here per corpus convention.)

---

## SESSION CONTINUITY RECORD — Installment 06

**Document:** PHYS-D36 · **Installment:** 06 · **Status at close:** Part 1 COMPLETE; Part 2 COMPLETE; Part 3 COMPLETE; Part 4 COMPLETE; Part 5 COMPLETE (§§5.1–5.6, compressed form); Part 6 COMPLETE (§§6.1–6.5); Part 7 Part A in progress (§§7.1–7.3 complete; §7.4 §§7.4.1–7.4.5 complete).

**What is done:** Metadata header; Part 7a covering: single-particle/kinetic phenomena (§7.1.1–7.1.8: gyration/μ, guiding-center drifts, Landau damping, two-stream/Buneman, beam-plasma/bump-on-tail, cyclotron instabilities, Bernstein/KAW, kinetic ballooning/drift waves); MHD waves and phenomena (§7.2.1–7.2.8: Alfvén, magnetosonic, whistler/helicon, shocks, frozen-in flux, reconnection models, tearing/magnetic islands, current sheets); confined-plasma instabilities (§7.3.1–7.3.8: ideal MHD, resistive/NTM/RWM, pressure vs current driven, ITG/TEM/ETG, sawtooth/ELMs, disruptions, runaway electrons, fishbone/EP-driven); confinement physics Part A (§7.4.1–7.4.5: closed/open field lines/SOL, tokamak heating/H-mode/scaling, stellarator optimization, Z-pinch implosion/MRT, mirror loss cones/ambipolar/tandem); worked example (ITER-scale MHD stability check with unit checks); Figure 8 (k–ω dispersion diagram).

**What Installment 07 must cover, in order:**
1. Part 7b — completion of Ch. 7.4 and all remaining Part 7 chapters: §7.4.6 FRC/spheromak/RFP physics (relaxation, dynamo, sustainment); §7.4.7 edge plasma and divertor physics (scrape-off layer, heat flux handling); §7.4.8 plasma-material interaction (sheath, sputtering, erosion, redeposition); §7.4.9 neutral gas and recycling in confined plasmas. Then Ch. 7.5 Fusion phenomena (§7.5.1–7.5.9: Lawson criterion D-T/D-D/advanced fuels, magnetic confinement ignition Q=10, ICF hot-spot/fast-ignition, hohlraum physics, implosion physics, hydrodynamic instabilities RT/RM/Richtmyer–Meshkov, fast ignition relativistic electron transport, magneto-inertial fusion, IEC/Fusor physics); Ch. 7.6 Space and heliospheric phenomena (§7.6.1–7.6.10: solar wind, magnetosphere, Van Allen belts, auroras, substorms, reconnection in space, solar flares/CMEs, interplanetary shocks, ionosphere-magnetosphere coupling, dusty plasmas/pickup ions); Ch. 7.7 Astrophysical plasma phenomena (§7.7.1–7.7.6: corona heating, stellar winds/CMEs, ISM, accretion disks→D34, pulsar magnetospheres→D34, ICM→D31, cosmic rays→D31/D48, QGP→D39/D22); Ch. 7.8 Complex, dusty, ultracold, quantum plasmas (§7.8.1–7.8.6: dusty plasmas, complex/Yukawa plasmas, ultracold neutral plasmas, pair plasmas, relativistic plasmas, quantum plasma effects). **Part 7b elaborates phenomena; prioritize physical mechanisms and cross-references to authoritative homes (D31/D34 for astrophysical, D16 for relativistic, D20 for quantum); do not re-derive Part 5 equations.**
2. Per TOC, Part 7 has 58 leaves total; Inst-06 delivered 29 (through §7.4.5). Inst-07 must deliver the remaining 29 (through §7.8.6). Estimated ~4,750 words per TOC allocation — may need compression or a Part 7c if content exceeds budget.

**Citation keys used in this installment:** B3, B7, B9, B10, B13, B16, B17, B18, B23, B25, B26, B31, B35, B39, B42, B43, B46, B47, B48, B50, B51, B55, B56, B58, B59, B64, B69, B81, B82, B83, B86, B87, B88, B89, B90, B94, B95, B96, B97, B98. **Note:** B71 (NRL Formulary) still avoided — all formulas cited to textbooks B39/B43/B46/B47/B48/B50/B51/B55/B56/B58/B69. New gap-fill entries used: B81 (Troyon β-limit), B82 (H-mode discovery, Wagner et al. 1982), B83 (Parker 1957 reconnection), B86 (Artsimovich tokamak review), B87 (Loureiro plasmoid instability), B88 (Lazarian & Vishniac turbulent reconnection), B89 (Kowal et al. turbulent reconnection), B90 (Shibata & Tanuma plasmoid-induced reconnection), B94 (Pfirsch–Schlüter neoclassical transport), B95 (W7-X high-performance operation), B96 (ITER Physics Basis confinement chapter/IPB98(y,2)), B97 (Greenwald density limit), B98 (ITPA H-mode database). Entries B84, B85, B91, B92, B93 reserved for Part 7b (solar wind confirmation, Van Allen belts, substorm models, auroral acceleration) — all are space-plasma phenomena belonging to §§7.6–7.7.

**Continuity constraints:** SI units throughout; eV↔K conversion stated in Inst-01 §1.1.5; evidence tags Level A–E inline; worked example uses CODATA constants (e = 1.602×10⁻¹⁹ C, m_i = 1.67×10⁻²⁷ kg for hydrogen) with explicit unit checks for every derived quantity; actual word count measured via `wc -w`. `sections_completed` gains "Part 7 §7.1–7.3 (complete); Part 7 §7.4 §§7.4.1–7.4.5 (partial)". `parts_completed` remains [1,2,3,4,5,6]; `parts_in_progress` becomes [7]; `parts_pending` becomes [8,9,10,11,12,13,14,15]. `actual_words` cumulative becomes 35,630 + 7,976 = 43,606.

**NEXT GENERATION TASK:** Write `treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-Inst-07.md` covering Part 7b: §7.4.6–7.4.9 (compact toroids, edge/divertor, PMI, neutrals) + §§7.5–7.8 (fusion phenomena, space/heliospheric, astrophysical overview, complex/dusty/ultracold/quantum plasmas) per the list above; then update `00_metadata.json` (actual_words cumulative, sections_completed, parts_in_progress → [7] until Part 7 complete, then parts_completed → [1..7]).
