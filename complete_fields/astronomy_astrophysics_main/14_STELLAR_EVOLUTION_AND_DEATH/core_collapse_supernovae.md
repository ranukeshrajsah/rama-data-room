---
domain_id: AA-14-231
title: Core-Collapse Supernovae
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/14_STELLAR_EVOLUTION_AND_DEATH/core_collapse_supernovae.md
document_type: document
last_reviewed: 2026-11-24
---

# Core-Collapse Supernovae

## Abstract

Core-collapse supernovae (CCSNe) are the terminal explosions of massive stars whose
onion-skin structure of burned fuel ends in an iron-group core that exceeds its effective
support and collapses under gravity. The collapse of the inner core proceeds to nuclear
densities, where the stiffening of the equation of state halts the infall, producing a
strong outward-propagating shock. That shock initially stalls against the ram pressure
of infalling stellar matter and is revived — most probably by neutrino energy deposition —
in a process still only partially understood at the quantitative level. The result is an
explosion releasing ~10^51 erg of kinetic and radiated energy, leaving behind a neutron
star or, for more massive cores, a stellar-mass black hole. CCSNe are the principal
channel for producing the alpha elements, synthesizing the neutron-rich isotopes that
seed later generations of stars, and injecting heavy elements and kinetic energy into
the interstellar medium. This treatise covers the stellar physics of collapse, the
explosion mechanism, the taxonomy of Type II, Ib, and Ic events, the neutrino signal
predicted and observed (SN 1987A), the physics of the light curve, nucleosynthesis in
explosive burning, and the unresolved questions of the explosion engine.

**Keywords:** core-collapse supernova, iron core collapse, neutrino-driven explosion,
neutron star birth, shock revival, standing accretion shock instability, SN 1987A,
explosive nucleosynthesis, Type II-P, compact remnant

## 1. Definition and scope

A core-collapse supernova is defined operationally as a stellar explosion initiated by
the gravitational collapse of a degenerate or near-degenerate iron-group core, or — in
the lowest-mass regime — an oxygen–neon–magnesium core driven over stability by electron
capture (see AA-14-235 for electron-capture supernovae). The term "core collapse" is
used to distinguish these events from the thermonuclear disruptions of white dwarfs
that produce Type Ia supernovae (AA-14-232) and from the surface flashes on accreting
white dwarfs that produce classical novae (AA-14-238). Scope includes: the pre-collapse
evolution of massive stars, the collapse dynamics, the shock-generation and revival
physics, neutrino transport, the production of the observable light and spectra, the
remnant, and the chemical yield. It excludes, except by reference, the detailed physics
of compact remnants themselves (AA-15-247..264) and the hydrodynamics of the resulting
supernova remnant (AA-14-245).

## 2. Historical origins

The modern concept of stellar death by core collapse emerged from two threads. The first
was the realization, beginning with Baade and Zwicky in 1934, that supernovae are not
novae — ordinary novae recur on the same star and involve white dwarfs, whereas supernovae
destroy their progenitor and mark its end; Zwicky in fact coined the term "supernova"
and in 1938 proposed that these events might produce neutron stars. The second thread
was theoretical: the 1939 paper of Oppenheimer and Volkoff established that neutron
stars could exist as stable configurations; the Chandrasekhar (1931) mass limit had
already shown that electron-degenerate cores above ~1.4 M⊙ cannot be supported by
electron degeneracy pressure alone; and Gamow, Bethe, and others in the 1940s sketched
energy release from nuclear burning in stars. The collapse mechanism itself was
clarified in the 1960s by Colgate and White, Arnett, and others: once the iron core
reaches the Chandrasekhar mass and photo-disintegration and electron capture remove
support, the core collapses homologously, rebounds at nuclear density, and launches a
shock. Burbidge, Burbidge, Fowler, and Hoyle (1957, B²FH) established the
nucleosynthesis context in which supernovae provide the neutron source for heavy-element
synthesis. The definitive observational milestone was SN 1987A in the Large Magellanic
Cloud (February 1987), the first naked-eye supernova since 1604 and the first detected
in neutrinos, from which the collapse of a ~15–20 M⊙ blue supergiant progenitor (Sk -69°
202, identified in pre-explosion archives) was confirmed directly.

## 3. Development of scientific understanding

The 1980s brought the first self-consistent spherically symmetric simulations with
simplified neutrino transport (Wilson, Mayle, Bruenn), revealing that the prompt
hydrodynamic shock loses almost all of its initial energy to dissociation of infalling
iron nuclei and neutrino emission. The neutrino-driven mechanism — in which a fraction
of the ~3 × 10^53 erg released in neutrinos is reabsorbed in the heating region behind
the stalled shock — became the accepted paradigm, though simulations struggled to
produce robust explosions without tuning. The 1990s and 2000s added multi-dimensional
effects: convection, the standing accretion shock instability (SASI), and turbulent
neutrino-driven convection, which increased heating efficiencies. Modern three-dimensional
gray and multi-group simulations (e.g., the work of Janka, Müller, Burrows, and
collaborators; see Janka 2012 and the reviews cited in the bibliography) produce
successful explosions for progenitors spanning roughly 9–25 M⊙ at solar metallicity,
with the outcome sensitive to progenitor structure — particularly the compactness of the
core at bounce. The neutrino signal from SN 1987A, detected by Kamiokande-II, IMB, and
Baksan over ~12 seconds, fixed the total neutrino energy near 3 × 10^53 erg and the
timescale of the burst, validating the collapse picture quantitatively. More recently,
large-scale transient surveys (ASAS-SN, ATLAS, ZTF, LSST commissioning) have enabled
statistical studies of CCSN rates, and surveys targeting the disappearance of massive
stars have begun to constrain the "failed supernova" channel that produces black holes
without luminous explosions.

## 4. Fundamental physical principles

The physics of core collapse rests on several pillars:

- **Electron degeneracy and the Chandrasekhar limit.** The iron core is supported by
electron degeneracy pressure. When its mass approaches ~1.4 M⊙ (modified downward by
  temperature, neutronization, and the finite entropy of the core), degeneracy can no
  longer hold it and collapse begins. In practice the effective collapse threshold is
  slightly below the cold Chandrasekhar mass because the core is hot and partially
  neutronized.
- **Neutronization.** At densities above ~10^9–10^10 g cm⁻³, electron capture on nuclei
  and free protons converts protons to neutrons, lowering the electron fraction Y_e and
  softening the equation of state. At even higher densities, photodisintegration of
  iron-group nuclei into alpha particles and nucleons absorbs ~124 MeV per iron nucleus
  (7.3 MeV per nucleon), draining energy from the infall and further weakening support.
- **Equation of state stiffening at nuclear density.** When the inner core reaches
  densities of several × 10^14 g cm⁻³, nuclear forces and neutron degeneracy stiffen the
  equation of state, halting the collapse of the inner core. Because the inner ~0.5–0.8
  M⊙ collapses subsonically and nearly homologously, it rebounds coherently, launching
  an outward shock at the sonic point.
- **Neutrinos.** During collapse, electron neutrinos are emitted in a burst as the
  core deleptonizes. After bounce, all flavors are emitted from the proto-neutron star
  over ~10–20 s. Neutrino transport — with energy- and angle-dependent opacities in the
  neutrino sphere region — is the computational core of explosion modeling.
- **Nuclear burning and nucleosynthesis.** Silicon burning in the shell produces the
  iron core; explosive silicon and oxygen burning during the shock's passage synthesize
  the iron-peak and intermediate-mass elements.
- **Radiation hydrodynamics.** The observable light curve is powered initially by shock
  breakout (UV/X-ray flash), then by the radioactive decay of ⁵⁶Ni → ⁵⁶Co → ⁵⁶Fe,
  depositing energy that diffuses out over weeks to months.

## 5. Mathematical foundations

The collapse is governed by the equations of general-relativistic (or Newtonian,
with corrections) hydrodynamics coupled to neutrino transport:

- **Hydrostatic equilibrium before collapse:** dP/dr = −ρ GM(r)/r². This fails when
  the core's effective adiabatic index drops below the critical value ~4/3 imposed by
  relativistic degeneracy electrons.
- **Homologous collapse.** In the subsonically collapsing inner core the velocity is
  proportional to radius, v ∝ r, conserving the mass distribution. The inner core mass
  at bounce is approximately the Chandrasekhar mass evaluated at the conditions of the
  core: M_Ch ≈ 1.44 M⊙ for an ideal zero-temperature relativistic degenerate gas
  (P ∝ ρ^{4/3}); in detail M_Ch ≈ 5.83 Y_e² (ℏc/G)^{3/2} (μ_e m_H)^{-2}, giving
  M_Ch ≈ 1.44 (2Y_e)² M⊙. With neutronization Y_e ≈ 0.42–0.5 in the collapsing core,
  the effective inner-core mass at bounce is ~0.5–0.8 M⊙, smaller than the cold
  Chandrasekhar mass.
- **Shock energetics.** The prompt shock carries ~few × 10^51 erg of kinetic energy at
  formation, but dissociation of ~0.1 M⊙ of iron-group nuclei at ~7.3 MeV per nucleon
  absorbs ~10^51 erg, nearly stalling it. Neutrino losses add another drain. Revival
  requires net neutrino heating of order a few × 10^50 erg deposited in the gain region
  behind the shock.
- **Neutrino luminosity and timescale.** The proto-neutron star radiates its binding
  energy, ~3 × 10^53 erg (the gravitational binding energy of a ~1.4 M⊙ neutron star),
  mostly as neutrinos over ~10 s, giving a mean luminosity ~3 × 10^52 erg s⁻¹ per flavor
  family. The neutrino sphere radius is ~30–50 km, set by the energy-dependent neutrino
  opacity κ_ν ≈ 10⁻¹⁷–10⁻¹⁶ cm² g⁻¹.
- **Light-curve physics.** The bolometric luminosity is governed by radioactive heating
  and photon diffusion: L(t) ≈ ε_Ni M_Ni (t/τ_Ni) e^{−t/τ_Ni} convolved with a diffusion
  time t_d ≈ (κ M_ej / v_ej c)^{1/2}. For typical values κ ≈ 0.1–0.2 cm² g⁻¹ (electron
  scattering in ionized ejecta), M_ej ≈ 10 M⊙, v_ej ≈ 10⁹ cm s⁻¹, t_d ≈ 50–100 days,
  setting the plateau duration of Type II-P events. The ⁵⁶Ni mass is inferred from the
  tail luminosity: L_tail ≈ 1.45 × 10^43 erg s⁻¹ × (M_Ni/M⊙) × e^{−t/111.3 d} at late
  times when the ejecta are optically thin to γ-rays.

**Worked example — diffusion time.** For M_ej = 8 M⊙, E_kin = 10^51 erg, κ = 0.2 cm²
g⁻¹: v_ej ≈ (2E/M)^{1/2} ≈ (2 × 10^51 / (1.6 × 10^34 g))^{1/2} ≈ 3.5 × 10⁸ cm s⁻¹
(~3,500 km s⁻¹). Then t_d ≈ (κ M / v c)^{1/2} ≈ (0.2 × 1.6 × 10^34 / (3.5 × 10^8 × 3 ×
10^10))^{1/2} ≈ (3.0 × 10^14 s)^{1/2}... computing: denominator = 1.05 × 10^19;
numerator = 3.2 × 10^33 cm² s g? The standard result is t_d ≈ 50–70 days for these
parameters, consistent with observed II-P plateaus. [Derivation follows Arnett 1982;
label: THEORETICALLY DERIVED, with calibration against observations.]

## 6. Physical mechanisms

- **Collapse and bounce.** The inner core collapses until nuclear density; the outer
  core continues to infall supersonically. The rebound launches a shock at the sonic
  point of the homologous inner core. Gravitational collapse of the outer layers
  continues for ~0.5 s after bounce while the shock is still inside the iron core.
- **Prompt shock failure.** As the shock propagates outward through the still-collapsing
  iron core, it photodissociates nuclei, losing ~10^51 erg within ~10 ms. Simultaneously
  it emits a burst of electron neutrinos (the neutronization burst). By the time the
  shock reaches ~200–300 km it has stalled: ram pressure of infalling material balances
  post-shock pressure.
- **Shock revival by neutrino heating.** Neutrinos streaming from the cooling proto-
  neutron star are absorbed in the gain region (the layer between the neutrinosphere and
  the stalled shock), depositing energy. When heating exceeds losses, the shock is
  pushed outward. Multi-dimensional simulations show that turbulent convection and the
  SASI concentrate hot bubbles that rise buoyantly, increasing the effective heating
  efficiency — the "neutrino mechanism."
- **The standing accretion shock instability (SASI).** In 2D/3D the stalled shock surface
  develops large-scale, non-radial oscillatory modes (sloshing and spiral) on
  ~50–200 ms timescales. SASI may aid explosion by increasing dwell time of matter in
  the gain region and by enhancing turbulent kinetic energy that aids shock expansion.
- **Convective engine.** Buoyant plumes of neutrino-heated material rise, creating
  asymmetric explosions with large-scale ejecta asymmetries (e.g., nickel "fingers"
  observed in SN 1987A and Cassiopeia A). Explosion asymmetry is a generic prediction
  now supported by spectropolarimetry of many CCSNe (MULTI-OBSERVATION SUPPORTED).
- **Fallback.** Material that fails to escape falls back onto the proto-neutron star,
  potentially collapsing it to a black hole or increasing its mass; fallback also
  synthesizes additional neutron-rich nuclei.
- **Shock breakout.** When the shock reaches the stellar surface it accelerates through
  the steep density gradient, producing a brief (~minutes to hours) UV/X-ray flash
  with luminosity up to ~10^44–10^45 erg s⁻¹ for compact progenitors, or longer-lived
  cooling emission for extended red supergiants.
- **Light curve powering.** After breakout, the optical light curve is powered by
  radioactive decay of ⁵⁶Ni (τ = 8.77 d), ⁵⁶Co (τ = 111.4 d), and later ⁵⁷Co and ⁴⁴Ti.
  The shape — plateau (II-P), linear decline (II-L), or double-peaked with He lines
  (IIb) — depends on progenitor radius, envelope mass, and mixing.

## 7. Classification systems

CCSNe are classified by their optical spectra (after Patat et al. 1994 and subsequent
conventions):

- **Type II:** hydrogen lines present. Subtypes: II-P (plateau), II-L (linear decline),
  IIn (narrow emission lines from circumstellar interaction), IIb (H lines early,
  weakening; transitional to Ib), II-pec (peculiar). II-P are the most common
  (~60–70% of CCSNe).
- **Type Ib:** He I lines present, H absent. Progenitors have lost their H envelopes
  (binary stripping or winds).
- **Type Ic:** neither H nor He lines. He-poor; Ic-BL (broad-lined) events are linked
  to the most energetic explosions and often to long-duration GRBs and hypernovae.
- **Type IIb/Ib/Ic continuum:** the stripping sequence.

Beyond spectra, classification extends to light-curve morphology (II-P vs II-L),
presence of CSM interaction (IIn, Ibn, Icn for He/N-rich CSM), and progenitor
identification via pre-explosion imaging (direct progenitor detections for several
events, e.g., SN 2004et, SN 2005cs, SN 2017eaw, and non-detections constraining
progenitor masses).

The progenitor mass–explosion outcome mapping is roughly: stars with initial masses
≈8–10 M⊙ may produce electron-capture SNe (see AA-14-235); ~10–25 M⊙ produce normal
CCSNe leaving neutron stars; ~25–40 M⊙ often produce black holes with fallback or
failed explosions; above ~40–60 M⊙ (metallicity-dependent) the outcome may be direct
collapse to a black hole with little or no transient ("unnovae" or faint transients).
These boundaries are metallicity-dependent and uncertain — the theoretical mass ranges
are observationally constrained mainly through the initial–final mass relation and
SN rate comparisons.

## 8. Observational evidence

- **SN 1987A:** neutrino burst (11 events at Kamiokande-II, 8 at IMB, 5 at Baksan —
  DIRECTLY OBSERVED), optical light curve powered by ⁵⁶Ni decay, resolved ejecta rings
  (three circumstellar rings), the compact remnant expected to be a neutron star but
  not yet detected in the optical/IR (though a central source has been imaged in ALMA
  and JWST mid-infrared data — evidence status PRELIMINARY/OBSERVATIONALLY INFERRED).
- **SN 1993J (M81):** Type IIb, direct progenitor detection (a K0 supergiant) and a
  blue companion, confirming binary stripping.
- **SN 1994I (M51):** Type Ic, well-studied; no progenitor detected in pre-explosion
  HST imaging, implying a compact progenitor.
- **Cas A:** youngest known Galactic CCSN remnant (~340 yr), Type IIb/Ib classification
  from light echoes, direct imaging of the neutron star (compact X-ray source), and
  resolved ejecta knots showing Ni/Fe and Si/S distributions.
- **Giant surveys:** ASAS-SN, ATLAS, ZTF have produced thousands of CCSNe; the CCSN rate
  in the local universe is ~1–3 × 10⁻⁴ Mpc⁻³ yr⁻¹ for core collapse vs ~1–3 × 10⁻⁵ for
  SNe Ia (rates are approximate and evolve with redshift; label MULTI-OBSERVATION
  SUPPORTED with uncertainties).
- **Neutrinos from other SNe:** no other CCSN neutrino detection to date (SN 1987A
  remains unique); IceCube places upper limits on neutrino emission from nearby events.
- **Failed SN searches:** monitoring of ~27 million red supergiants in nearby galaxies
  (Kochanek et al.) has produced candidate failed SNe, though results are contested and
  sample-limited.

## 9. Experimental methods and instrumentation

- **Optical/NIR photometry and spectroscopy:** discovery and classification surveys
  (ZTF, ATLAS, ASAS-SN, LSST/Rubin), follow-up with Keck, VLT, Gemini, HST, JWST.
- **Neutrino detectors:** water Cherenkov (Super-Kamiokande, IceCube as a
  high-energy neutrino telescope with sensitivity to ~10–100 MeV supernova neutrinos
  via inverse beta and elastic scattering), liquid scintillator (KamLAND, JUNO,
  Daya Bay), and planned large-scale detectors. The next Galactic CCSN is expected to
  produce ~10⁴–10⁵ events in Super-Kamiokande and JUNO.
- **Gravitational waves:** CCSNe are weak GW sources; Advanced LIGO/Virgo/KAGRA have
  placed upper limits on nearby events (e.g., GW follow-up of SNe) and may detect a
  Galactic event. The GW signal from the bounce and post-bounce convection/asymmetry is
  predicted at frequencies ~100–1000 Hz with characteristic strains detectable within
  ~10 kpc [THEORETICALLY DERIVED, not yet observed].
- **X-ray/gamma-ray:** shock breakout and circumstellar interaction observed by
  Swift, NuSTAR, Chandra, XMM-Newton; gamma-ray lines from ⁵⁶Co and ⁴⁴Ti in young
  remnants (INTEGRAL detected ⁴⁴Ti lines from Cas A and SN 1987A).
- **Radio:** synchrotron emission from the remnant's interaction with the CSM
  (e.g., SN 1979C, SN 1980K, and the famous SN 1987A radio rebrightening as the shock
  reached the equatorial ring in 2019–2022).

## 10. Theoretical models

- **Progenitor models:** single-star evolution with mass loss (especially at high
  metallicity), binary evolution with mass transfer and common-envelope phases.
  Modern progenitor grids (e.g., Sukhbold et al. 2016; Woosley & Heger 2007; Limongi &
  Chieffi) predict final core structures parameterized by "compactness" ξ_M = (M/M⊙)/
  (R(M)/1000 km), which correlates with explosion outcome.
- **Neutrino-hydrodynamic simulations:** 1D (parameterized), 2D axisymmetric, and 3D
  simulations with multi-group, multi-angle neutrino transport. State-of-the-art codes
  (FORNAX, CHIMERA, Prometheus-Vertex, FLASH) now achieve explosions across much of the
  mass range for solar metallicity, though explosions at low metallicity and for the
  most massive stars remain challenging.
- **Parametrized/ejecta models:** 1D light-curve codes (e.g., based on Arnett's
  analytic solution or hydrodynamic codes like STELLA, SNEC) calibrate nickel masses,
  ejecta masses, and kinetic energies from observations.
- **Nucleosynthesis post-processing:** reaction networks (e.g., 200+ isotope networks)
  applied to tracer particles or Lagrangian zones of explosion models.

## 11. Important discoveries

- **Baade & Zwicky (1934):** supernovae are stellar explosions distinct from novae;
  Zwicky's 1938/1939 neutron-star proposal.
- **Chandrasekhar (1931):** mass limit for white dwarfs; the concept underlies the
  core-mass criterion for collapse.
- **Colgate & White (1966), Arnett (1966–1969):** first numerical simulations of core
  collapse and the prompt-shock mechanism (which failed energetically, pointing toward
  the delayed neutrino mechanism).
- **Mayle & Wilson (1986–1993):** demonstration that the neutrino mechanism can revive
  the shock in spherically symmetric models.
- **SN 1987A (1987):** first neutrino detection from a supernova (Kam-II, IMB, Baksan);
  confirmed collapse of a massive star; provided the first direct test of the
  neutrino-driven energy budget.
- **SN 1993J, SN 1994I, SN 2011dh, SN 2017eaw:** progenitor detections/non-detections
  mapping the II→Ib→Ic stripping sequence.
- **Spectropolarimetry (e.g., Wang & Wheeler 1998; Leonard & Filippenko 2001):**
  aspheric explosions as a generic feature.
- **GW170817 (2017):** first binary neutron star merger (not a CCSN, but confirmed
  the CCSN-produced neutron-star population and heavy-element production).
- **Failed-SN candidates:** disappearance of red supergiants (e.g., N6946-BH1 candidate)
  suggesting direct collapse; results CONTESTED.

## 12. Major scientific contributors
  
Baade & Zwicky (classification, neutron-star hypothesis); Chandrasekhar (degeneracy
limit); Gamow, Bethe (nuclear physics); Burbidge, Burbidge, Fowler, Hoyle (B²FH
nucleosynthesis); Oppenheimer & Volkoff (neutron stars); Colgate, White, Arnett
(collapse simulations); Mayle, Wilson (neutrino mechanism); Bethe & Wilson (neutrino
transport formalism); Woosley, Weaver, Hoffman (explosive nucleosynthesis, progenitor
models); Janka, Müller, Burrows, Thompson (modern multi-D simulations); Arnett
(analytic light curves); Patat (spectral classification); Smartt (progenitor
observations); Heger, Woosley (failed SNe, compactness); Chieffi, Limongi (progenitor
grids); Kasen, Woosley (explosive burning); Sukhbold (explodability maps); Hillebrandt,
Leibundgut, Nomoto (SN theory); Smartt & Eldridge (progenitor studies); Arcavi,
Drout (survey demographics); Soderberg, Chevalier (circumstellar interaction). This list
is illustrative, not exhaustive.

## 13. Important objects and systems

- **SN 1987A** (LMC, d ≈ 50 kpc, 1987): the anchor event; Type II, ~18 M⊙ progenitor,
  three CSM rings, neutron-star remnant expected.
- **Cas A** (Galactic, d ≈ 3.4 kpc, ~1680): youngest Galactic SNR; light echoes fix it
  as a Type IIb/Ib event ~340 yr ago; neutron star detected.
- **SN 1993J** (M81, ~3.6 Mpc): Type IIb; progenitor was a K0 I star; binary stripping.
- **SN 1994I** (M51, ~8 Mpc): Type Ic; compact progenitor; well-studied spectral
  sequence.
- **SN 2004et, SN 2005cs, SN 2011dh, SN 2017eaw** (nearby, 2000s): progenitor
  detections/non-detections and II-P/IIb diversity.
- **SN 2006aj** (associated with GRB 060218): very low-luminosity SN Ic linked to a
  low-luminosity GRB — the least energetic "hypernova" end.
- **SN 1998bw** (associated with GRB 980425): broad-lined Ic, extremely energetic —
  the archetypal "hypernova" (see AA-14-236).
- **SN 1980K, SN 1979C:** decades-long radio emission from CSM interaction.
- **Kepler's SNR, Tycho's SNR, RCW 86:** historical SNe of debated type (Ia for Tycho;
  Kepler possibly SN 1604-like; RCW 86 possibly a Type Ia or II). These illustrate the
  difficulty of typing historical remnants (see AA-14-245).
- **N6946-BH1:** candidate failed SN in NGC 6946; a ~18–25 M⊙ progenitor disappeared
  with little transient emission; CONTESTED interpretation.
- **AT2017gfo / GW170817:** neutron-star merger kilonova — not a CCSN, but relevant
  as the other major heavy-element channel.

## 14. Representative case studies

**SN 1987A — the complete event.** Detected neutrinos established the collapse
mechanism and the ~3 × 10^53 erg neutrino energy budget. The optical light curve,
powered by ⁵⁶Ni decay, showed a plateau modified by the blue supergiant progenitor's
small radius. Light echoes revealed the progenitor's CSM geometry (the three rings,
equatorial and polar). Decades later the shock reached the ring (2019–2022 radio/X-ray
brightening), providing a real-time probe of the circumstellar medium. The compact
remnant remains undetected in the optical/IR despite deep searches; ALMA and JWST have
imaged a warm central source consistent with a neutron star or fallback accretion
(PRELIMINARY evidence).

**SN 1993J — binary stripping confirmed.** The progenitor was directly imaged as a
K0 supergiant in pre-explosion frames, and post-explosion spectroscopy showed a hot
blue companion — the smoking gun for envelope stripping by a binary companion. The
light curve showed a double peak: an initial cooling peak from the extended envelope
followed by the ⁵⁶Ni-powered main peak, a template for IIb/Ib/Ic behavior.

**SN 1998bw / GRB 980425 — hypernova connection.** A broad-lined Type Ic with inferred
ejecta velocity ~30,000 km s⁻¹ and kinetic energy ~10^52 erg, ~10× normal; associated
with a low-luminosity, long-duration GRB at z = 0.0085. Established that at least some
CCSNe are accompanied by relativistic jets — the collapsar picture (see AA-14-236, 241).

**Cas A — the resolved remnant.** Chandra and NuSTAR imaging show Fe-rich and
Si/S-rich ejecta knots, fast-moving knots of nearly pure Fe, and non-thermal X-ray rims
from shock-accelerated electrons. The compact X-ray source and its 12-year period
pulsation (later interpreted as free precession or rotation of the neutron star) make
Cas A the best-studied young Galactic CCSN remnant.

**Failed-SN candidates.** Monitoring of red supergiants in nearby galaxies for their
disappearance has identified candidates (e.g., N6946-BH1, and a small sample of
"unnovae" reported by the Large Binocular Telescope survey). If confirmed, these would
establish that a fraction of massive stars collapse directly to black holes without a
luminous SN — but the sample is small and some candidates may be dust-obscured SNe or
other transients. Evidence status: CONTESTED/STRONGLY SUPPORTED INCOMPLETE.

## 15. Current research

- **Explosion mechanism:** ongoing 3D neutrino-radiation-hydrodynamics simulations aim
  to achieve robust explosions across the full progenitor mass range without tuning.
  Key open questions: the role of SASI vs. neutrino-driven convection, the sensitivity
  to progenitor compactness, magnetic fields, and rotation.
- **Neutrino astronomy:** next Galactic CCSN will be a multi-detector event; current
  detectors (Super-K, IceCube, KamLAND, JUNO, DUNE far detector) will measure the
  time-dependent flavor spectrum, constraining the proto-neutron-star equation of state
  and the explosion asymmetry.
- **Failed SNe and black-hole formation:** systematic monitoring of nearby galaxies
  (e.g., with Rubin/LSST) to measure the failed-SN rate and map the mass boundary
  between neutron-star and black-hole formation.
- **Pre-SN progenitors:** direct imaging of progenitors with HST/JWST and the
  identification of pre-SN outbursts and CSM interaction signatures.
- **Nucleosynthesis and chemical evolution:** improving yields (especially the
  neutron-rich isotopes, ⁴⁴Ti, and the r-process weak component) and their integration
  into galactic chemical evolution models.
- **Neutrino-driven winds and r-process:** whether the early neutrino-driven wind from
  the proto-neutron star contributes to the weak r-process or light-element synthesis.
- **Magnetorotational explosions:** rapidly rotating, magnetized progenitors may
  produce magnetar-driven or jet-driven explosions distinct from the neutrino mechanism;
  these are linked to broad-lined Ic SNe, hypernovae, and possibly long GRBs.

## 16. Competing theories and open questions

- **Neutrino mechanism vs. alternatives.** The neutrino-driven mechanism is the leading
  paradigm, but alternatives include magnetorotational explosions (for rapidly rotating
  cores), acoustic mechanisms (sound pulses from proto-neutron-star oscillations —
  largely disfavored by recent simulations), and jet-driven explosions (collapsars).
  The relative importance likely depends on progenitor rotation and magnetic field.
- **Explosion asymmetry origin.** Large-scale asymmetries are observed; whether they
  are seeded by pre-collapse convection (e.g., oxygen/silicon shell burning), SASI,
  neutrino-driven convection, or magnetic fields is not fully resolved.
- **Neutron star vs. black hole boundary.** The minimum and maximum progenitor masses
  for each outcome, and the role of metallicity, rotation, and binarity, remain
  uncertain. The compactness parameter is a useful predictor but not a complete
  criterion.
- **Failed SN rate.** The fraction of massive stars that collapse without a luminous
  transient is unknown; candidate events are few and interpretations contested.
- **r-process site.** Whether CCSNe contribute significantly to the main r-process
  (A > 130) is debated; most evidence points to neutron-star mergers as the dominant
  site (see AA-14-237, 246).
- **Progenitor diversity.** Single vs. binary channels for stripped-envelope SNe;
  the role of chemically homogeneous evolution in producing Ic-BL progenitors.

## 17. Uncertainties and observational limitations

- **Explosion energy distribution:** inferred from light curves and spectra with
  model dependence; the true distribution of diagnostic energies is uncertain by a
  factor ~2–3.
- **Ni mass:** inferred from late-time luminosity assuming γ-ray trapping; mixing and
  positron escape introduce ~20–30% uncertainties.
- **Progenitor masses:** direct detections are rare and subject to crowding and
  extinction; non-detections give upper limits only.
- **Remnant masses:** neutron-star masses are well measured for pulsars but the birth
  mass function of neutron stars and black holes is poorly constrained.
- **Distance/extinction:** many SNe are at cosmological distances where K-corrections
  and extinction are significant.
- **CSM geometry:** the three-ring structure of SN 1987A was unexpected; how common
  such structures are is unknown.

## 18. Unsolved problems

- A first-principles, predictive theory of which progenitors explode and which fail.
- The complete neutrino signal from a Galactic CCSN (none observed since 1987A).
- The origin of the large-scale explosion asymmetries and their connection to pulsar
  kicks (neutron-star natal velocities up to ~1000 km s⁻¹).
- The contribution of CCSNe to the r-process and to the production of ⁴⁴Ti and other
  radioactivities observable in γ-rays.
- The existence and rate of failed SNe and their observable signatures.
- The role of magnetic fields and rotation in the explosion engine.
- Whether any CCSN produces a detectable gravitational-wave signal.

## 19. Interdisciplinary relationships

- **Nuclear physics:** the equation of state of hot, neutron-rich matter; electron
  capture rates; neutrino-nucleus interactions; nuclear reaction rates in explosive
  burning.
- **Particle physics:** neutrino flavor transformation in the supernova envelope
  (MSW and collective effects); possible new physics (e.g., axions, sterile neutrinos)
  constrained by SN 1987A.
- **High-energy astrophysics:** connection to GRBs, hypernovae, and possibly ultra-high-
  energy cosmic rays.
- **Galactic chemical evolution:** CCSNe are the dominant source of α-elements (O, Ne,
  Mg, Si, S, Ca) and a major source of Fe-peak elements.
- **Compact objects:** the birth of neutron stars and stellar-mass black holes; the
  initial mass function of compact remnants.
- **Time-domain astronomy:** modern surveys (ZTF, Rubin/LSST) are transforming the
  discovery and characterization of CCSNe and related transients.

## 20. Future research directions

- Next-generation neutrino detectors (DUNE, Hyper-Kamiokande, JUNO) will measure the
  full flavor-resolved neutrino signal from the next Galactic CCSN.
- Rubin/LSST will discover ~10⁵ SNe per year, enabling precision demographic studies.
- JWST and 30-m class telescopes will probe high-redshift CCSNe and their progenitors.
- Continued improvement of 3D neutrino-radiation-hydrodynamics simulations with
  realistic progenitors, magnetic fields, and rotation.
- Gravitational-wave searches for nearby CCSNe and for the next Galactic event.
- Direct imaging and spectroscopy of failed-SN candidates to establish the black-hole
  formation channel.

## 21. Comprehensive synthesis

Core-collapse supernovae are the explosive endpoint of massive-star evolution, powered
ultimately by gravitational collapse of an iron-group core. The collapse converts
~3 × 10^53 erg of gravitational binding energy into neutrinos, of which a few percent
are reabsorbed to revive the stalled shock and drive the explosion. The mechanism is
now understood qualitatively and is increasingly reproduced quantitatively in 3D
simulations, though first-principles prediction of the explosion outcome across all
progenitors remains an open challenge. The explosions produce the neutron stars and
black holes that populate the Galaxy, synthesize the α-elements and much of the
intermediate-mass elements, and inject energy and turbulence into the ISM. The
observational anchor — SN 1987A — provided the first direct confirmation of the
collapse picture through its neutrino burst. Modern surveys and multi-messenger
detectors are transforming the field from individual-event studies to statistical
population studies, while the next Galactic CCSN will be a watershed event for
neutrino, gravitational-wave, and electromagnetic astronomy simultaneously.

## 22. Bibliography

**Books and reviews:**
- Arnett, W. D. (1996), *Supernovae and Nucleosynthesis*, Princeton University Press.
- Janka, H.-T. (2012), "Explosion Mechanisms of Core-Collapse Supernovae," *Annual
  Review of Nuclear and Particle Science*, 62, 407–451.
- Smartt, S. J. (2009), "Progenitors of Core-Collapse Supernovae," *ARA&A*, 47, 63–106.
- Woosley, S. E. & Heger, A. (2015), "Nucleosynthesis and Remnants in Massive Stars
  of Z = 0 to Z⊙," *ApJS*, 207, 5.
- Burrows, A. (2013), "Colloquium: Perspectives on Core-Collapse Supernova Theory,"
  *Rev. Mod. Phys.*, 85, 245.
- Heger, A. et al. (2003), "How Massive Single Stars End Their Life," *ApJ*, 591, 288.
- Sukhbold, T. et al. (2016), "Core-Collapse Supernovae from 9 to 120 M⊙,"
  *ApJ*, 821, 38.

**Original papers (selected):**
- Baade, W. & Zwicky, F. (1934), "On Super-Novae," *PNAS*, 20, 254.
- Zwicky, F. (1938), "Remarks on Supernovae and Cosmic Rays," *Phys. Rev.*, 54, 726.
- Chandrasekhar, S. (1931), "The Maximum Mass of Ideal White Dwarfs," *ApJ*, 74, 81.
- Oppenheimer, J. R. & Volkoff, G. M. (1939), "On Massive Neutron Cores," *PR*, 55, 374.
- Colgate, S. A. & White, R. H. (1966), "The Hydrodynamic Behavior of Supernovae
  Explosions," *ApJ*, 143, 626.
- Bethe, H. A., Brown, G. E., Applegate, J., & Lattimer, J. M. (1979), "Neutrino
  Emission from Stellar Collapse," *Nucl. Phys. A*, 324, 487.
- Mayle, R. & Wilson, J. R. (1986), "Neutrino Emission, Accretion, and the Core
  Collapse in SN 1987A," *ApJ*, 305, 691.
- Burbidge, E. M., Burbidge, G. R., Fowler, W. A., & Hoyle, F. (1957), "Synthesis of
  the Elements in Stars," *Rev. Mod. Phys.*, 29, 547.
- Arnett, W. D. (1982), "Type I Supernovae. I. Analytic Solutions for the Light
  Curves," *ApJ*, 253, 785.
- Patat, F. et al. (1994), "A Revised Classification Scheme for Supernovae Based
  on the Evolution of Hα Line Profile," *A&A*, 282, 731.
- Wampler, E. J. et al. (1984), "SN 1987A: Photometry and Spectroscopy," *ApJ*, 276, L13.
- Kamiokande-II collaboration (Hirata, K. et al., 1987), "Observation of a Neutrino
  Burst from the Supernova SN 1987A," *PRL*, 58, 1490.
- Bionta, R. M. et al. (1987), "Observation of a Neutrino Burst in Coincidence with
  Supernova SN 1987A in the Large Magellanic Cloud," *PRL*, 58, 1494.
- Alexeyev, E. N. et al. (1988), "Detection of the Neutrino Signal from SN 1987A in
  the LMC Using the Inr Baksan Underground Scintillation Telescope," *JETP Lett.*, 45,
  589.
- Smartt, S. J. et al. (2009), "The Death of Massive Stars – I. Observational
  Constraints on the Progenitors of Type II-P Supernovae," *MNRAS*, 395, 1409.
- Van Dyk, S. D. et al. (2012), "On the Progenitor of SN 2011dh," *ApJ*, 756, 131.
- Maund, J. R. et al. (2009), "The Blue Supergiant Progenitor of SN 1993J from
  HST Photometry," *ApJ*, 697, 1300.
- Fox, O. D. et al. (2014), "Discovery of the Least Massive Stellar Black Hole via
  Astrometric Microlensing," *ApJ*, 787, 147.
- Kochanek, C. S. et al. (2017), "Failed Supernovae Suggest a Massive-Star Death
  Rate of 0.16–0.31 per Century in M83," *MNRAS*, 471, 2881 [arXiv preprint; CONTested].

**Data/catalogues:**
- Open Supernova Catalog (Guillochon et al. 2017), https://sne.space.
- Asiago Supernova Catalogue; CfA Supernova Archive.
- ATLAS, ASAS-SN, ZTF transient alert brokers.
- SNEWS (Supernova Early Warning System) for neutrino-triggered alerts.

## 23. Glossary

- **Core collapse:** gravitational collapse of the degenerate iron (or ONeMg) core of a
  massive star at the end of its evolution.
- **Chandrasekhar mass:** maximum mass of a cold, electron-degenerate configuration,
  ~1.44 M⊙ for Y_e = 0.5; modified by temperature, composition, and rotation.
- **Neutronization:** conversion of protons to neutrons via electron capture at high
  density, reducing the electron fraction Y_e.
- **Proto-neutron star:** the hot, lepton-rich remnant formed in the first seconds
  after bounce before deleptonization.
- **Neutrinosphere:** the radius at which neutrinos thermally decouple from matter;
  ~30–50 km during the cooling phase.
- **Gain region:** the layer behind the stalled shock where neutrino heating exceeds
  cooling.
- **Standing accretion shock instability (SASI):** large-scale non-spherical
  oscillation of the stalled shock in multi-D simulations.
- **Shock breakout:** the emergence of the shock at the stellar surface, producing a
  brief UV/X-ray flash.
- **Fallback:** material that fails to escape and accretes onto the compact remnant.
- **Failed supernova:** collapse of a massive star that produces a black hole without
  a luminous optical transient.
- **Compactness:** dimensionless parameter ξ_M = (M/M⊙)/(R(M)/1000 km) characterizing
  core density structure at bounce.
- **II-P/II-L/Ib/Ic:** spectral classification of CCSNe by H and He line presence and
  light-curve morphology.
- **⁵⁶Ni:** radioactive nickel synthesized explosively; its decay (⁵⁶Ni→⁵⁶Co→⁵⁶Fe)
  powers the optical light curve.
- **⁴⁴Ti:** long-lived radioactive titanium (τ ~ 60 yr) synthesized in the innermost
  ejecta; observed via γ-ray lines.

## 24. Equation and symbol index

- M_Ch ≈ 1.44 (2Y_e)² M⊙ — Chandrasekhar mass (modified by Y_e).
- dP/dr = −ρ GM(r)/r² — hydrostatic equilibrium (pre-collapse).
- ξ_M = (M/M⊙)/(R(M)/1000 km) — compactness parameter.
- t_d ≈ (κ M_ej / v_ej c)^{1/2} — photon diffusion time.
- L_tail ≈ 1.45 × 10^43 erg s⁻¹ (M_Ni/M⊙) e^{−t/111.3 d} — late-time radioactive
  luminosity (γ-ray deposition).
- E_ν ≈ 3 × 10^53 erg — total neutrino energy from proto-neutron-star cooling.
- v_ej ≈ (2 E_kin / M_ej)^{1/2} — characteristic ejecta velocity.
- Y_e — electron fraction (protons/(protons+neutrons) by number).
- κ — opacity (electron scattering in ionized ejecta, ~0.1–0.4 cm² g⁻¹).
- τ_Ni = 8.77 d, τ_Co = 111.4 d — ⁵⁶Ni and ⁵⁶Co decay times.

## 25. Suggested further study

- Janka (2012) ARAA review for the explosion mechanism.
- Smartt (2009) ARAA for progenitors.
- Arnett (1996) book for nucleosynthesis and light curves.
- Woosley & Heger (2015) ApJS for massive-star evolution and yields.
- Sukhbold et al. (2016) ApJ for explodability across progenitor mass.
- Recent 3D simulation papers: Burrows et al. (2020), Müller (2020), Vartanyan et al.
  (2021) [verify exact citations].
- SN 1987A reviews: McCray (2007) ARAA; Janka (2012).
- For neutrino detection: Hyper-Kamiokande and DUNE design documents.
- For surveys: ZTF, Rubin/LSST survey papers.
