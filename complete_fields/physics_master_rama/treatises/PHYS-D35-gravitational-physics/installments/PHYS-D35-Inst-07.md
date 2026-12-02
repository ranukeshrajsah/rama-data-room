---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE            Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      3,640 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–3 §§1.1–3.5.1; special relativity and
                        linearized field theory at working level; index
                        notation introduced informally (formal treatment
                        deferred to Part 4 §4.1)
PRIMARY SUBJECTS:       Post-Newtonian bookkeeping orders; linearized GR and
                        the metric perturbation h_μν; harmonic and
                        transverse-traceless gauges; gravitational-wave
                        polarizations h_+, h_× and beyond-GR modes; strain
                        h = ΔL/L; detector frequency bands; inspiral–merger–
                        ringdown phases; characteristic strain and chirp;
                        linear and nonlinear memory effects
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D42, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Tensor index notation (informal); Fourier
                        transforms; dimensional analysis; order-of-magnitude
                        scaling arguments
EXPERIMENTAL REQUIREMENTS: Conceptual descriptions of interferometric,
                        resonant-mass, pulsar-timing, and atom-interferometric
                        detectors; no operational details required
PRIMARY SOURCES:        Maggiore Vol. 1 (B56); Poisson & Will (B59); Will
                        (B60); Weinberg (B61); Landau & Lifshitz (B62);
                        Thorne review (B64); Blanchet review (B66)
SECONDARY SOURCES:      MTW (B58); Damour review (B67); Cutler & Flanagan
                        (B80); Finn (B81); LIGO papers (B40–B43)
KNOWN LIMITATIONS:      Installments 8–40 pending; Parts 3–15 incomplete;
                        PN/PV bookkeeping here is statement-level — detailed
                        coefficient catalogs deferred to Part 5; memory-effect
                        detection status as of 2026-11-24 stated at Level C
NEXT INSTALLMENT:       PHYS-D35-Inst-08.md (Part 3 §3.9–3.13 as word budget
                        permits: PN and PPN as concepts; detector-type
                        taxonomy; standard siren; terminology distinctions;
                        misconceptions catalog — per continuity record)
```

**Installment:** 07 · **Parts covered:** Part 3 §3.5.1–3.5.2 (PN parameter deepened; PN bookkeeping orders) + Part 3 §3.6 (metric perturbation h_μν, trace-reversed variables, harmonic gauge, TT gauge; physical meaning of h_+, h_×; detector-frame polarizations; extra polarizations in alternative theories) + Part 3 §3.7.1 (GW as propagating curvature; strain h = ΔL/L; frequency bands) + Part 3 §3.8 (IMR phases; characteristic strain and chirp; memory effects) · **Evidence classification:** as Installments 1–6 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative. Stage-2-flagged bibliography entries B54, B55, B77, B94, B96 remain deliberately uncited.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (continued)

## 3.5.1 The post-Newtonian parameter (deepened)

Installment 06 introduced the dimensionless ratio $\varepsilon \sim GM/(c^2 r) \sim v^2/c^2$ that controls all weak-field, slow-motion expansions of general relativity [Level B; B59, B61]. Two refinements matter before we build on it. First, the two forms of $\varepsilon$ are equal *only* for bound orbits through the virial theorem; for unbound encounters one should think of $v^2/c^2$ as the operative small parameter, since the motion is fast even if the field is weak [Level B]. Second, $\varepsilon$ is a *local* diagnostic: it can be small in the near zone (where the source dynamics are computed) while the radiation zone has $kr \gg 1$ — the separation of scales $r \ll \lambda_{GW}$ is what makes the multipole expansion of §3.3.2 and the radiation formulas of Part 4 self-consistent [Level B; B56].

The practical use of $\varepsilon$ is bookkeeping: one expands every quantity in powers of $v/c$ (equivalently $\sqrt{\varepsilon}$), and the *order* of a term tells you both its size and, crucially, whether it belongs to the conservative dynamics or to radiation reaction. The pattern is now standard enough to state at the level this treatise needs.

### 3.5.2 PN bookkeeping orders

The **post-Newtonian (PN) order** $n$ labels terms proportional to $(v/c)^{2n}$ relative to the Newtonian ($n=0$) result — with the famous exception that radiation-reaction terms appear at *half-integer* orders, because dissipation is odd in the velocity expansion [Level B; B56, B59, B66]. The canonical sequence for a compact binary is:

| PN order | Parametric size | Physical content |
|---|---|---|
| $\varepsilon^0$ (0PN) | Newtonian | Keplerian orbit; quadrupole formula leading order |
| $\varepsilon^1$ (1PN) | $(v/c)^2$ | First relativistic corrections to motion — e.g., Mercury's perihelion advance (§2.3.2) |
| $\varepsilon^{3/2}$ (1.5PN) | $(v/c)^3$ | Leading **radiation reaction** — the 2.5PN-order energy/angular-momentum loss feeds back into the orbit at 1.5PN in the equations of motion |
| $\varepsilon^2$ (2PN) | $(v/c)^4$ | Second-order conservative corrections; spin-orbit coupling enters here |
| $\varepsilon^{5/2}$ (2.5PN) | $(v/c)^5$ | Next radiation-reaction order |
| $\varepsilon^3$ (3PN) | $(v/c)^6$ | Higher conservative corrections; spin-spin terms |
| $\varepsilon^{7/2}$ (3.5PN) | $(v/c)^7$ | Radiation reaction to the order used in standard inspiral templates |

[Level B; B56, B59, B66, B67.] The half-integer orders are not an inconsistency but a signature: gravitational radiation carries energy away at order $(v/c)^5$ (the quadrupole luminosity), and since energy balance feeds back into the orbital phase at half that order, the dissipative terms first appear at 1.5PN [Level B; B64]. This is the bookkeeping that Part 5 formalizes into the full phase and amplitude expansions (TaylorF2 and its relatives, §5.7).

Two statements bound the formalism's reach. First, the series is *asymptotic*, not convergent: for a binary approaching merger, $\varepsilon$ grows toward unity (Worked Example 7.2), the higher-order terms stop decreasing, and the PN series must be resummed — by effective-one-body (EOB) methods [B36, B37] or abandoned in favor of numerical relativity [B38, B39] — before the last few orbits and the merger itself. Second, PN theory is an *approximation scheme about exact GR*, not a modification of it; the companion expansion in powers of $G$ at fixed velocity is the post-Minkowskian (PM) scheme, and the two are related by a double expansion — a point the PPN formalism (§3.9.2) exploits to organize tests of gravity itself [Level B; B59, B60].

## 3.6 Gravitational waves as metric perturbations

### 3.6.1 The metric perturbation, trace-reversed variables, and gauges

In vacuum far from the source, general relativity reduces to a wave equation for the metric itself. Write the spacetime metric as a Minkowski background plus a small perturbation,

$$g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}, \qquad |h_{\mu\nu}| \ll 1,$$

where $\eta_{\mu\nu} = \mathrm{diag}(-1,+1,+1,+1)$ and indices are raised/lowered with $\eta$ to linear order [Level B; B56, B59, B61]. Substituting into the Einstein equations and keeping only terms linear in $h_{\mu\nu}$ yields, in a suitable coordinate choice, the wave equation

$$\Box\, \bar h_{\mu\nu} = 0, \qquad \bar h_{\mu\nu} \equiv h_{\mu\nu} - \tfrac{1}{2}\eta_{\mu\nu} h, \quad h \equiv \eta^{\mu\nu}h_{\mu\nu},$$

where $\bar h_{\mu\nu}$ is the **trace-reversed** perturbation — the field variable in which the linearized equations take their cleanest form [Level B; B56, B62]. The source-side version, $\Box\bar h_{\mu\nu} = -16\pi G\, T_{\mu\nu}/c^4$ (in units $c=1$ it is $-16\pi G T_{\mu\nu}$), is the relativistic generalization of Poisson's equation: matter sources generate a metric perturbation that then *propagates* at the speed of light — the mathematical statement that gravitational radiation exists and travels on null cones [Level B; B59, B64].

Because $h_{\mu\nu}$ has ten components but diffeomorphism invariance removes four (coordinate/gauge degrees of freedom), only a subset is physical. The standard choice for radiation is the **harmonic (de Donder) gauge** $\partial^\nu \bar h_{\mu\nu} = 0$, which reduces the field equations to the manifestly hyperbolic wave equation above and is the natural setting for matching to source multipole moments [Level B; B59, B61]. For a plane wave propagating along $\hat z$, one may further impose the **transverse-traceless (TT) gauge**: $\bar h_{0\mu}=0$ and $\bar h_{ij}$ transverse ($\partial^i \bar h_{ij}=0$) and traceless ($\bar h^i{}_i = 0$). In TT gauge only two components survive — the physical degrees of freedom of a spin-2 massless field — and $\bar h_{\mu\nu}$ coincides with $h_{\mu\nu}$ to the accuracy needed [Level B; B56, B61]. The full tensor machinery — curvature tensors, gauge-invariant variables, and the connection to the Riemann tensor of §3.4.1 — is Part 4's subject; here the statement-level facts suffice.

### 3.6.2 Polarizations: physical meaning of $h_+$ and $h_\times$

A gravitational wave in GR has **two transverse-traceless polarizations**, conventionally $h_+$ ("plus") and $h_\times$ ("cross") [Level B; B56, B59]. Their physical meaning is best stated through geodesic deviation: the wave's tidal field alternately stretches and squeezes a ring of free test particles perpendicular to the propagation direction, rotating by 45° between the two polarizations [Level A as an operational definition; B56, B59]. In the detector frame — with $\hat z$ along the line of sight from source to detector and $\hat x,\hat y$ spanning the sky plane — a wave arriving at angle $(\theta,\phi)$ produces a measured strain

$$h(t) = F_+(\theta,\phi,\psi)\,h_+(t) + F_\times(\theta,\phi,\psi)\,h_\times(t),$$

where the antenna patterns $F_+,F_\times$ encode the detector's orientation and the polarization angle $\psi$; for an L-shaped interferometer with arms along $\hat x,\hat y$ and wave normal incidence, $F_+ = \tfrac{1}{2}(1+\cos^2\theta)\cos2\phi$-type factors reduce the response to order unity, while the pattern nulls and quadrupolar sky dependence govern sky localization (§8.x) [Level B; B59, B80, B81]. Two consequences are immediate: a single detector cannot separate $h_+$ from $h_\times$ without sky-position information (a network of spatially separated detectors can), and the measured quantity is always the *combination* weighted by antenna response — never a bare polarization amplitude.

Gravitational waves in GR have exactly two polarizations because the graviton is a massless spin-2 field; alternative theories generically predict additional modes. Scalar–tensor theories add a **breathing (scalar) polarization**; massive-graviton theories add up to **four extra modes** (two vectorial, one longitudinal scalar) [Level B for the classification; B63, B76]. The current observational status: LIGO–Virgo–KAGRA analyses place bounds on non-tensorial polarization content consistent with GR, though with limited sensitivity to subdominant modes [Level C; no dedicated bibliography key — detailed in Part 6 §6.6]. The clean statement for this treatise: the two-polarization structure is a *prediction of GR* that is tested, not assumed, by polarization-resolved analyses.

## 3.7 Gravitational waves as propagating curvature

### 3.7.1 Strain, propagation, and frequency bands

The quantity detectors measure is the **strain**

$$h \equiv \frac{\Delta L}{L},$$

the fractional change in proper distance between two freely falling test masses — precisely the tidal deformation of §3.4.1, now sourced by a propagating wave rather than a static mass [Level B; B56, B59, B64]. That GW detectors are tidal instruments was anticipated in §3.4.1: an interferometer compares the round-trip light-travel times along two arms, and a passing wave modulates the arm lengths differentially at the wave frequency. The strain is gauge-invariant in the TT sense — it is the physical, measurable content of $h_{\mu\nu}$ stripped of coordinate artifacts [Level B; B59].

Sources of gravitational radiation span an enormous frequency range, and so do detectors. The natural band boundaries are set by source physics and instrument technology:

| Band | Frequency range | Primary sources | Detector concepts |
|---|---|---|---|
| Nanohertz | $10^{-9}$–$10^{-7}$ Hz | Supermassive black-hole binaries ($10^8$–$10^{10}\,M_\odot$); early-universe backgrounds | Pulsar timing arrays (NANOGrav/EPTA/InPTA/IPTA) |
| Millihertz | $10^{-4}$–$1$ Hz | Massive black-hole binaries; extreme-mass-ratio inspirals; Galactic binaries | Space interferometers (LISA, Taiji) |
| Decihertz | $\sim 0.1$–$10$ Hz | Intermediate-mass binaries; early stellar-mass inspirals | DECIGO-class concepts [B90]; atom interferometers [B83–B85] |
| Audio/HF | $10$–$10^4$ Hz | Stellar-mass compact-binary mergers; core-collapse bursts; continuous waves | Ground interferometers (LIGO/Virgo/KAGRA), resonant-mass bars (Weber lineage [B95]) |

[Level A for detector existence; Level B for the band mapping; B50, B87, B88, B90, B91, B92, B93.] The characteristic strain amplitudes differ correspondingly: pulsar-timing analyses are sensitive to stochastic backgrounds at $h \sim 10^{-15}$ [Level A; B50], space interferometers to individual massive-binary sources at characteristic strains $h_c \sim 10^{-21}$–$10^{-19}$ [Level C; B87], and ground interferometers to $h \sim 10^{-21}$ for loud compact-binary events and to amplitude-spectral-density floors near $10^{-23}\ \mathrm{Hz}^{-1/2}$ [Level A for LIGO sensitivity figures; B91, B92]. The multi-band program — the same source seen in nHz, mHz, and audio bands at different evolutionary stages — is one of the field's defining features (§13.x catalog).

## 3.8 Sources, waveforms, and memory

### 3.8.1 The inspiral–merger–ringdown paradigm and characteristic strain

The canonical compact-binary waveform has three phases [Level B; B38, B39, B56, B66]. **Inspiral:** the bodies spiral together under radiation reaction; the waveform is a slowly chirping sinusoid whose frequency and amplitude increase as the orbit shrinks, computable by PN theory to high order (3.5PN phase, 2PN amplitude for standard templates). **Merger:** the strong-field, high-velocity final plunge and coalescence, requiring numerical relativity — the phase that produced the field's defining images (B38, B39) and that dominates the loudest part of events like GW150914 [Level A for the detections; B40–B43]. **Ringdown:** the remnant settles into a quasinormal-mode spectrum — damped sinusoids at frequencies and damping times fixed by the final mass and spin alone (the "no-hair" signature), again computable by perturbation theory of the Kerr background [Level B; B59, B64].

The frequency evolution in the inspiral is the source of the **chirp**: the quadrupole energy balance gives

$$\dot f_{GW} = \frac{96}{5}\pi^{8/3}\left(\frac{G\mathcal{M}_c}{c^3}\right)^{5/3} f_{GW}^{11/3},$$

where $\mathcal{M}_c = (m_1 m_2)^{3/5}/(m_1+m_2)^{1/5}$ is the **chirp mass** — the combination of the two masses that controls the leading frequency evolution, and therefore the best-measured mass parameter from the waveform phase [Level A for the formula's use in analyses; B31, B80, B81]. Because $\dot f \propto \mathcal{M}_c^{5/3}$, measuring the chirp rate yields $\mathcal{M}_c$ directly and precisely; the individual masses require the higher-order phase corrections (spin, mass ratio) that enter at later PN orders. The **characteristic strain** $h_c(f) \equiv f\,|\tilde h(f)|$ — the Fourier amplitude of the waveform multiplied by frequency — is the natural way to display a sweeping source against detector sensitivity curves: a binary appears as a rising curve $h_c(f) \propto f^{2/3}$ that crosses the detector's noise curve at some frequency, defining the observable bandwidth [Level B; B80, B81].

### 3.8.2 Memory effects: linear and nonlinear

A subtler prediction concerns the *permanent* displacement a wave leaves behind. When a burst of gravitational radiation carries away energy and momentum, the source's final state differs from its initial state — and because the radiation field at null infinity retains a memory of that change, the metric perturbation does not return fully to zero: test particles separated along the wave direction are left displaced [Level B for the theory; B56, B64]. Two varieties are distinguished. **Linear (or "ordinary") memory** arises from the net momentum flux carried by the radiation — the gravitational analog of the electromagnetic memory of a radiating charge distribution; for astrophysical sources it is typically small [Level B; B64]. **Nonlinear (Christodoulou) memory** accumulates because the energy radiated to null infinity itself sources additional curvature — the "memory of the memory" — and for compact-binary mergers it is the dominant, cumulative effect [Level B; B64, and standard reviews]. Detection status as of the research cutoff: memory has not been unambiguously detected in any event catalog; searches place constraints consistent with GR predictions, and the clearest prospects are loud nearby mergers for ground detectors and massive-black-hole mergers for LISA [Level C — statement-level; detailed treatments deferred to Parts 8–9]. Memory effects matter formally too: they contribute to the waveform's low-frequency content and to the DC offset of post-merger signals, and they are one of the few places where nonlinear radiation effects enter observables [Level B].

### Worked Example 7.1 — Arm displacement for GW150914

*Purpose:* convert the measured strain of the first detection into the physical displacement of LIGO's test masses, verifying orders of magnitude.

*Given:* GW150914 peak strain $h \sim 1.0\times10^{-21}$ [Level A; B40, B41]; Advanced LIGO arm length $L = 4\ \mathrm{km} = 4.0\times10^{3}\ \mathrm{m}$ [Level A; B91]; proton radius $r_p \approx 8.4\times10^{-16}\ \mathrm{m}$ (CODATA-scale value [B99]).

*Relationship:* $h = \Delta L/L$.

*Calculation:* $\Delta L = hL = (1.0\times10^{-21})(4.0\times10^{3}\ \mathrm{m}) = 4.0\times10^{-18}\ \mathrm{m}$.

*Unit check:* strain is dimensionless, so $\Delta L$ carries the units of $L$ — metres ✓. Ratio to proton radius: $4.0\times10^{-18}/8.4\times10^{-16} \approx 4.8\times10^{-3}$ — the displacement is about **1/200 of a proton radius** [Level A for the arithmetic; Level B for interpreting it as the required displacement sensitivity].

*Interpretation:* LIGO must resolve displacements smaller than a proton's radius — and it does so not by measuring position directly but by interferometric phase: a $4\times10^{-18}\ \mathrm{m}$ change corresponds to a fraction $\sim10^{-23}$ of the ~1-micron optical wavelength, accumulated over ~10⁴ round trips in the Fabry–Pérot arms and averaged over the ~0.2 s signal [Level B; B91]. This is why seismic, thermal, and quantum noise — not the signal — set the detector floor, and why the frequency band 35–250 Hz swept by GW150914 sits inside the audio band where the interferometer's noise is lowest [Level A; B40, B41].

### Worked Example 7.2 — The PN parameter at the top of the LIGO band

*Purpose:* verify that the PN expansion genuinely breaks down near merger, justifying the IMR paradigm of §3.8.1.

*Given:* a $1.4\,M_\odot + 1.4\,M_\odot$ neutron-star binary; GW frequency $f_{GW} = 500\ \mathrm{Hz}$ (near the end of the LIGO-band inspiral); $G = 6.674\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$, $c = 2.998\times10^{8}\ \mathrm{m\,s^{-1}}$, $M_\odot = 1.989\times10^{30}\ \mathrm{kg}$ [B99].

*Relationship:* Kepler's third law relates orbital angular frequency $\omega$ to separation $r$: $\omega^2 r^3 = GM$. Since $f_{GW} = 2f_{orb}$ (quadrupole radiation at twice the orbital frequency), $\omega_{orb} = \pi f_{GW}$. Then $\varepsilon = GM/(c^2 r)$.

*Calculation:* $M = 2.8\,M_\odot = 5.57\times10^{30}\ \mathrm{kg}$; $GM = 3.72\times10^{20}\ \mathrm{m^3\,s^{-2}}$; $\omega_{orb} = \pi(500) = 1571\ \mathrm{s^{-1}}$. Thus

$$r = \left(\frac{GM}{\omega^2}\right)^{1/3} = \left(\frac{3.72\times10^{20}}{(1571)^2}\right)^{1/3} = \left(1.51\times10^{14}\right)^{1/3} \approx 5.3\times10^{4}\ \mathrm{m},$$

$$\varepsilon = \frac{GM}{c^2 r} = \frac{3.72\times10^{20}}{(8.99\times10^{16})(5.3\times10^{4})} = \frac{3.72\times10^{20}}{4.76\times10^{21}} \approx 0.078.$$

*Unit check:* $GM/(c^2 r)$ has units $(\mathrm{m^3\,s^{-2}})/((\mathrm{m^2\,s^{-2}})(\mathrm{m})) = 1$ — dimensionless ✓.

*Interpretation:* at 500 Hz the binary is separated by only ~53 km — comparable to neutron-star diameters — and $\varepsilon \approx 0.08$ is already large enough that the higher PN orders contribute at the percent level; at contact the effective $\varepsilon$ approaches $0.2$–$0.3$ [Level C for the contact value; Level B for the trend]. A series in powers of $\varepsilon \sim 0.1$ is at the edge of its asymptotic usefulness: the merger must be computed by numerical relativity (B38, B39) or a resummed framework (EOB, B36, B37). This example makes concrete the abstract bookkeeping of §3.5.2.

## WORKED EXAMPLE status note

Two worked examples appear in this installment: **7.1** (GW150914 arm displacement, $\Delta L \approx 4\times10^{-18}\ \mathrm{m}$, with unit check and proton-radius comparison) and **7.2** (PN parameter of a $1.4+1.4\,M_\odot$ binary at 500 Hz, $\varepsilon \approx 0.078$, with unit check and the merger breakdown argument). GW parameters follow the published GW150914 analyses [B40, B41]; physical constants follow CODATA [B99]. The BNS $\varepsilon$ values are Level C order-of-magnitude estimates.

## FIGURE descriptions (to be rendered)

- **Figure 3.3 (to be rendered).** PN bookkeeping ladder: a vertical axis of $\varepsilon$ powers ($0, 1, \tfrac32, 2, \tfrac52, 3, \tfrac72$) with annotations marking conservative (integer) vs radiation-reaction (half-integer) orders, and a horizontal marker showing where a $1.4+1.4\,M_\odot$ binary crosses $\varepsilon \sim 0.1$ at the top of the LIGO band (Worked Example 7.2). Caption: "Each PN order adds terms of size $(v/c)^{2n}$ relative to Newtonian mechanics; half-integer orders carry radiation reaction because energy loss feeds back at half the naive order (§3.5.2). The series is asymptotic — it must be resummed (EOB) or replaced by numerical relativity near merger."
- **Figure 3.4 (to be rendered).** Detector-band map: log-frequency axis from nHz to kHz with the four detector regimes (PTA, space interferometer, decihertz/atom-interferometer gap, ground interferometer) aligned to representative source populations (SMBH binaries, EMRIs/Galactic binaries, IMBIs, stellar-mass compact binaries), plus schematic strain levels. Caption: "Gravitational-wave astronomy is inherently multi-band: different source populations and detector technologies occupy disjoint frequency windows (§3.7.1), and the same source can appear in several bands at different evolutionary stages."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 3 §3.5.1–3.5.2 (PN parameter deepened — local vs global validity, virial caveat, near-zone/far-zone separation; PN bookkeeping table: orders $0,1,\tfrac32,2,\tfrac52,3,\tfrac72$ with physical content; half-integer orders = radiation reaction; asymptotic-series caveat; PN vs PM distinction pointer to §3.9.2/Part 6), §3.6.1 (metric perturbation $g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$; trace-reversed $\bar h_{\mu\nu}$; linearized wave equation $\Box\bar h_{\mu\nu}=0$ and sourced version; harmonic/de Donder gauge $\partial^\nu\bar h_{\mu\nu}=0$; TT gauge; two physical degrees of freedom; gauge invariance of strain deferred to Part 4), §3.6.2 (polarizations $h_+,h_\times$ via geodesic deviation; antenna patterns $F_+,F_\times$; single-detector degeneracy; beyond-GR modes — scalar breathing, massive-graviton vector/longitudinal modes; current polarization bounds Level C), §3.7.1 (strain $h=\Delta L/L$ as tidal deformation; propagation at $c$; detector frequency-band table nHz–kHz with sources and detectors; strain-sensitivity figures Level A/C), §3.8.1 (IMR paradigm: inspiral/merger/ringdown with PN, NR, and quasinormal-mode tools respectively; chirp-mass formula $\dot f_{GW}=(96/5)\pi^{8/3}(G\mathcal{M}_c/c^3)^{5/3}f^{11/3}$; characteristic strain $h_c=f|\tilde h|$), §3.8.2 (linear vs nonlinear/Christodoulou memory; cumulative effect; no unambiguous detection as of cutoff, Level C; low-frequency/DC formal role). Two worked examples (7.1 arm displacement $4\times10^{-18}$ m for GW150914; 7.2 $\varepsilon\approx0.078$ at 500 Hz for BNS), two figure descriptions, one worked-example status note.

**Exact next scope:** Installment 08 = remainder of Part 3 §3.9–3.13 per TOC (3c allocation), all at concept/statement level:
- §3.9.1 post-Newtonian approximation as concept (slow-motion weak-field series, domains of validity — overlaps §3.5 bookkeeping already covered; keep brief); §3.9.2 PPN formalism as concept (parameterized metric beyond GR; $\gamma,\beta$ preview — full parameter catalog is Part 6 §6.6);
- §3.10.1 detector concepts taxonomy: interferometry, resonant mass, pulsar timing, atom interferometry (builds on §3.7.1 band table);
- §3.11.1 standard siren: absolute distance from GW amplitude; chirp mass from phase evolution (links to §3.8.1 — deepened statement level only);
- §3.12.1 terminology distinctions: strain vs amplitude; chirp mass vs total mass; redshift vs distance; WEP vs SEP; quadrupole vs monopole/dipole radiation;
- §3.13.1 common misconceptions catalog (~25 items) — Part 3 close-out.

**Open flags for next installment:** none new. Stage-2 flags still pending and avoided: B54 (IPTA DR2 pages), B55 (GWTC-4.0 citation details), B77 (Jacobson–Mattingly art. no.), B94 (Sesana title/pages), B96 (AURIGA authors). B89 (Cosmic Explorer) also carries a "verify page/DOI at Stage-2" note — avoided in this installment; revisit at Stage-2. Memory-effect detection status and polarization-bound details remain Level C pending Parts 8–9 treatment.

**Cumulative word count (this installment):** 3,640 words per `wc -w` · **Cumulative treatise:** 25,716 words of 100,000 target (Inst-01: 2,884 + Inst-02: 3,861 + Inst-03: 4,018 + Inst-04: 4,181 + Inst-05: 3,938 + Inst-06: 3,194 + Inst-07: 3,640).

---
*End of PHYS-D35-Inst-07.md*
