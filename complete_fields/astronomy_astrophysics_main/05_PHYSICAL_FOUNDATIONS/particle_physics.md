---
domain_id: AA-05-059
title: Particle Physics
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-physical-foundations
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/05_PHYSICAL_FOUNDATIONS/particle_physics.md
document_type: document
last_reviewed: 2026-11-24
---

# Particle Physics

## Abstract

Particle physics is the branch of physics that studies the elementary
constituents of matter and the forces that act between them. The
Standard Model of particle physics organizes the known fermions into
three generations of quarks and leptons, mediates the electromagnetic,
weak, and strong interactions through gauge bosons, and incorporates
the Higgs mechanism of electroweak symmetry breaking. This treatise
develops the Standard Model's structure, the quantum field-theoretic
machinery needed to compute physical quantities, the role of
symmetries and conservation laws, and — most importantly for this
corpus — the direct and indirect contact that particle physics has with
astronomy and astrophysics: cosmic rays, solar and stellar neutrinos,
nucleosynthesis, high-energy astrophysical sources, and the search for
physics beyond the Standard Model. Standard physical constants are
taken from CODATA 2018/2022 and the companion file
`31_ASTRONOMICAL_CONSTANTS/CONSTANTS.md`.

**Keywords:** Standard Model, gauge theory, quarks, leptons, neutrino,
cosmic rays, nucleosynthesis, QCD, electroweak, Higgs boson,
renormalization, cosmic neutrino background.

## 1. Definition and scope

Particle physics concerns matter at length scales below roughly
10⁻¹⁵ m and energies above ~GeV. It is inseparable from quantum field
theory (QFT): particles are excitations of relativistic fields, and
interactions are described by local gauge symmetries. Its scope includes
the classification of elementary particles, the calculation of
scattering amplitudes, the study of discrete symmetries (C, P, T), and
the interface with cosmology — early-universe particle physics,
lepton/baryon asymmetry, dark matter candidates.

The Standard Model (SM) does not explain everything: gravity, dark
matter, dark energy, neutrino masses' origin, the matter–antimatter
asymmetry, and the hierarchy of fermion masses remain open. Claims
about new physics (e.g., sterile neutrinos, axions, WIMPs) are labeled
accordingly.

## 2. Historical origins and development

The atomic hypothesis descends from Democritus through Dalton and
Avogadro to the late-19th-century electron discoveries of Thomson,
Zeeman, and Millikan. The early 20th century produced the quantum
revolution: Planck's radiation law (1900), Einstein's photoelectric
effect and relativity (1905), Bohr's atom (1913), de Broglie's waves
(1924), Heisenberg and Schrödinger's quantum mechanics (1925–26), and
Dirac's relativistic electron equation (1928), which predicted
antimatter — confirmed by Anderson's positron in 1932.

The particle era proper began in the 1930s–50s with the discovery of
the neutron (Chadwick, 1932), the muon (Anderson & Neddermeyer, 1936 —
"who ordered that?"), pions (1947, Powell's photographic emulsion
plates), kaons, and the proliferation of "elementary" particles
catalogued in the Review of Particle Physics. The quark model
(Gell-Mann and Zweig, 1964) organized hadrons into SU(3) multiplets;
deep inelastic scattering at SLAC (1968–69) revealed point-like
constituents. The electroweak unification (Glashow, Salam, Weinberg,
1960s) predicted neutral currents, confirmed at CERN's Gargamelle (1973)
and the W and Z bosons (UA1/UA2, 1983). QCD was established by the
observation of asymptotic freedom and jet structure at PETRA (1979)
and later confirmed at LEP and the LHC. The Higgs boson was discovered
at the LHC in 2012 (ATLAS and CMS), completing the SM spectrum.

The neutrino itself has an astronomical history: Pauli postulated it
in 1930 to save energy conservation in beta decay; Reines and Cowan
detected reactor antineutrinos in 1956; Davis's Homestake experiment
first detected solar neutrinos (1968) and found a deficit — the "solar
neutrino problem" — resolved by neutrino oscillation (Super-Kamiokande
1998, SNO 2001–02), proving neutrinos have mass.

## 3. Fundamental physical principles

### 3.1 Quantum field theory and symmetries

Particles are relativistic quantum fields; interactions arise from
requiring invariance under local (gauge) symmetries. The SM gauge
group is

$$G_{\rm SM} = SU(3)_C \times SU(2)_L \times U(1)_Y,$$

where $C$ denotes color (strong force), $L$ left-handed weak isospin,
and $Y$ hypercharge. Localizing these symmetries *requires* the
introduction of gauge bosons: eight gluons ($g$), three weak bosons
($W^+, W^-, Z^0$), and the photon ($\gamma$). The photon is the gauge
boson of the unbroken electromagnetic subgroup
$U(1)_{\rm em} \subset SU(2)_L \times U(1)_Y$.

Matter fields are fermions in the spin-½ representation. Each
generation contains:

- **Quarks** (color triplets, confined): generation 1 — up ($u$,
  charge +2e/3), down ($d$, −e/3); generation 2 — charm ($c$), strange
  ($s$); generation 3 — top ($t$), bottom ($b$).
- **Leptons** (color singlets): generation 1 — electron ($e^-$),
  electron neutrino ($\nu_e$); generation 2 — muon ($\mu$),
  $\nu_\mu$; generation 3 — tau ($\tau$), $\nu_\tau$.

### 3.2 The Higgs mechanism

Electroweak symmetry is spontaneously broken when a complex scalar
doublet acquires a vacuum expectation value
$v \simeq 246$ GeV. This gives masses to $W$, $Z$, and all fermions via
Yukawa couplings. The physical remnant is one neutral scalar, the Higgs
boson $h$, with mass $m_h = 125.10 \pm 0.14$ GeV (measured, CODATA/
PDG). The mechanism is experimentally supported: the discovered boson
has the predicted production and decay properties [MULTI-OBSERVATION
SUPPORTED].

### 3.3 Conservation laws and discrete symmetries

Exact (or nearly exact) conservation laws follow from symmetries via
Noether's theorem: energy-momentum (translation), angular momentum
(rotation), electric charge (global $U(1)_{\rm em}$), color, and — in
the strong sector — baryon number and lepton number (classically). The
SM violates C and P maximally in weak interactions, and CP slightly
(through the CKM phase). Baryon and lepton number are violated only by
non-perturbative electroweak processes (sphalerons), negligible at low
temperature — relevant for early-universe baryogenesis.

## 4. Mathematical foundations

### 4.1 Scattering and cross sections

The fundamental observable is the differential cross section
$d\sigma/d\Omega$, related to the quantum amplitude $\mathcal{M}$ by
(Fermi's golden-rule analog):

$$\frac{d\sigma}{d\Omega} = \frac{1}{64\pi^2 s} \frac{|\vec{p}_f|}{|\vec{p}_i|} |\mathcal{M}|^2,$$

for two-body → two-body scattering in the center-of-mass frame, where
$s$ is the Mandelstam invariant
$s = (p_1 + p_2)^2 = m_1^2 + m_2^2 + 2(E_1 E_2 - \vec{p}_1\cdot\vec{p}_2)$.
Amplitudes are computed from Feynman rules derived from the Lagrangian.

### 4.2 Decay widths and lifetimes

A particle of mass $m$ decaying to a two-body final state has partial
width

$$\Gamma = \frac{|\vec{p}|}{8\pi m^2} |\mathcal{M}|^2,$$

and lifetime $\tau = \hbar/\Gamma$. Example: the muon decays via
$\mu^- \to e^- \bar\nu_e \nu_\mu$ with $\tau_\mu = 2.1969811 \times
10^{-6}$ s, giving $\Gamma_\mu \simeq 3.0 \times 10^{-19}$ GeV —
the famous agreement between theory and experiment at the ppm level
that validates electroweak radiative corrections.

### 4.3 Renormalization

Loop corrections diverge; the renormalization procedure absorbs them
into measured parameters. The running of coupling constants with energy
scale $\mu$ is governed by beta functions. For QCD, the one-loop running
is

$$\alpha_s(\mu) = \frac{4\pi}{\beta_0 \ln(\mu^2/\Lambda_{\rm QCD}^2)},
\quad \beta_0 = 11 - \frac{2}{3}n_f,$$

with $\Lambda_{\rm QCD} \sim 200$–$300$ MeV and $n_f$ the number of
active quark flavors. The positive sign of the first term (from gluon
self-interactions) drives asymptotic freedom: $\alpha_s \to 0$ at high
energy, $\alpha_s \to \infty$ at low energy — the mechanism of
confinement. This equation is a leading-order approximation; precision
work uses four-loop results.

## 5. Physical mechanisms

- **Confinement:** quarks and gluons are never observed free; they form
  color-singlet hadrons (mesons $q\bar q$, baryons $qqq$). The potential
  between static quarks grows roughly linearly,
  $V(r) \sim \sigma r$ with string tension
  $\sigma \simeq (440\ {\rm MeV})^2$ — an empirical/lattice-QCD result.
- **Asymptotic freedom:** at short distances quarks behave nearly
  freely; deep inelastic scattering and jet production confirm this.
- **Spontaneous symmetry breaking:** the Higgs field's nonzero vacuum
  expectation value; also occurs in condensed-matter analogs.
- **Oscillation:** neutrino flavor eigenstates are superpositions of
  mass eigenstates; propagation through vacuum mixes them. The two-flavor
  survival probability in vacuum is

$$P_{\nu_\alpha \to \nu_\alpha} = 1 - \sin^2 2\theta \,
\sin^2\!\left(\frac{\Delta m^2 L}{4E_\nu}\right),$$

where $\theta$ is the mixing angle, $\Delta m^2$ the mass-squared
difference (eV²), $L$ the baseline (m), and $E_\nu$ the neutrino energy
(eV, natural units). Solar neutrino data give
$\Delta m^2_{21} \simeq 7.4 \times 10^{-5}$ eV² and
$\theta_{12} \simeq 33.4°$; atmospheric data give
$|\Delta m^2_{32}| \simeq 2.5 \times 10^{-3}$ eV² and
$\theta_{23} \approx 45°$ (values per PDG 2024; evidence
[MULTI-OBSERVATION SUPPORTED]).

## 6. Classification systems

- **By statistics:** fermions (half-integer spin, obey Pauli exclusion)
  vs bosons (integer spin).
- **By interaction:** leptons (no color) vs quarks (color); charged vs
  neutral.
- **By mass generation:** the three fermion generations are hierarchical
  in mass; whether this pattern has deep meaning is unknown.
- **By production mechanism (astrophysical):** cosmic-ray primaries
  (protons ~90%, He ~9%, electrons/positrons, heavier nuclei at the
  %–‰ level per decade in charge), solar neutrinos (pp-chain and
  $^8$B/CNO branches), supernova neutrinos (all flavors, ~10 MeV),
  atmospheric neutrinos, astrophysical neutrinos (TeV–PeV, IceCube).

## 7. Observational and experimental evidence

- Accelerator experiments: LEP precision electroweak tests, LHC
  discovery of the Higgs (2012), top-quark mass $m_t = 172.57 \pm 0.29$
  GeV.
- Neutrino experiments: Super-Kamiokande atmospheric oscillation
  (1998), SNO solar (2001–02), KamLAND reactor (2002), IceCube
  astrophysical neutrinos (2013+), DUNE/T2K/HK ongoing.
- Cosmic-ray experiments: AMS-02 on the ISS (precision spectra of
  $e^\pm$, p, He, and nuclei to multi-TeV), PAMELA, CALET, Fermi-LAT
  (gamma-ray constraints on annihilating dark matter), VERITAS/MAGIC/
  H.E.S.S./CTA (very-high-energy gamma rays).

## 8. Important discoveries and contributors

Key figures: Pauli (neutrino hypothesis), Anderson (positron), Powell
(pion, emulsion technique), Gell-Mann & Zweig (quarks), Glashow–Salam–
Weinberg (electroweak), 't Hooft & Veltman (renormalizability of
weak interactions), Politzer/Gross/Wilczek (asymptotic freedom,
Nobel 2004), Kobayashi & Maskawa (CP violation), Higgs/Englert/
Brout/others (Higgs mechanism, Nobel 2013), Reines & Cowan
(neutrino detection), Davis & Koshiba (solar/atmospheric neutrinos),
Kajita & McDonald (oscillation Nobel 2015). Institutions: CERN, SLAC,
Fermilab, DESY, KEK, BNL, IHEP, J-PARC, IceCube/DUNE collaborations.

## 9. Important objects, systems, and case studies

- **The Standard Model Lagrangian** as the theory of all known
  non-gravitational physics.
- **The Cosmic Microwave Background** as a particle-physics probe:
  $N_{\rm eff}$ constrains extra relativistic species; BBN fixes
  $\eta_B$ and tests $N_{\rm eff} \approx 3.046$.
- **Supernova 1987A:** ~20 neutrinos detected by Kamiokande II, IMB,
  and Baksan over ~13 s — the first neutrino burst from an external
  source; confirmed core-collapse energetics and neutrino physics.
- **IceCube PeV events** (2013): first high-confidence astrophysical
  neutrinos; opening multi-messenger astronomy.

## 10. Astronomical applications

This is the department's primary interface with astrophysics:

1. **Solar neutrinos:** the pp-chain and CNO cycle produce
   $\nu_e$ at MeV energies. SNO's neutral-current measurement showed
   the total flux matches the Standard Solar Model prediction
   [MULTI-OBSERVATION SUPPORTED], while oscillations convert flavors
   en route. Borexino measured pp, $^7$Be, pep, and $^8$B spectra,
   confirming solar metallicity models.
2. **Nucleosynthesis:** BBN (first ~3 min) produces H, $^4$He,
   D, $^3$He, $^7$Li in ratios set by nuclear cross sections and
   $\eta_B = 6.1 \times 10^{-10}$; stellar burning (pp, CNO, triple-α)
   and explosive burning (s-process, r-process) build heavier elements —
   requiring particle-physics cross sections at keV–MeV energies.
3. **Cosmic rays:** primary protons and nuclei accelerated in
   supernova remnants, AGN, and possibly GRBs produce secondaries
   (pions → muons → neutrinos; $e^\pm$ pairs). The knee (~3–4 PeV),
   ankle (~5 EeV), and the positron fraction rise measured by AMS-02
   (2009+) constrain propagation models and possible nearby pulsar or
   dark-matter contributions [CONTESTED origin].
4. **High-energy emission:** hadronic interactions ($pp$, $p\gamma$)
   produce neutral and charged pions; $\pi^0 \to 2\gamma$ gives the
   characteristic gamma-ray signature of cosmic-ray acceleration;
   charged pions decay to neutrinos — the multimessenger link between
   gamma rays and neutrinos.
5. **Astrophysical neutrinos:** IceCube's diffuse flux implies sources
   such as AGN jets, GRBs, starburst galaxies, or tidal disruption
   events; TXS 0506+056 (2017) provided the first multimessenger
   association of a high-energy neutrino with a blazar flare.
6. **Dark matter searches:** particle candidates (WIMPs, axions,
   sterile neutrinos) are constrained by direct-detection experiments
   (XENONnT, LZ, PandaX), indirect searches (Fermi-LAT dwarf
   galaxies, AMS-02 antiprotons/positrons), and collider searches.
   No confirmed detection [CONTESTED/UNKNOWN].
7. **Fundamental tests:** photon time-of-flight constraints on Lorentz
   invariance violation from GRB 090510 and TeV blazars; equivalence
   principle tests via pulsar timing; variation of fundamental
   constants (see `fundamental_physical_constants_and_laws.md`, AA-05-068).

## 11. Current research, uncertainties, unsolved problems

Open problems: the origin of neutrino masses and whether they are
Majorana (neutrinoless double-beta decay experiments — KamLAND-Zen,
LEGEND, nEXO — have not yet observed it; status: STRONGLY SUPPORTED
INCOMPLETE); the baryon asymmetry of the universe; the hierarchy
problem; dark matter's particle identity; the strong CP problem
(axion solution testable via ADMX and helioscopes); flavor puzzles;
whether lepton flavor universality is violated (persistent anomalies in
$B$-meson decays at LHCb — CONTESTED).

## 12. Interdisciplinary relationships and future directions
n
- Links: quantum field theory, nuclear physics, astrophysics
  (departments 13–24), cosmology (20), instrumentation (08).
- Future: DUNE (long-baseline neutrino oscillations), Hyper-Kamiokande,
  JUNO, IceCube-Gen2, CTA, AMS-02 continued, muon $g-2$ (FNAL/E989),
  FCC/CEPC proposals, gravitational-wave multimessenger follow-ups.

## 13. Extended development: the three forces in detail

### 13.1 Quantum electrodynamics

QED is the quantum theory of electromagnetism — the most precisely
tested theory in physics. Its coupling constant is the fine-structure
constant $\alpha \approx 1/137.036$. The electron's anomalous magnetic
moment $a_e = (g-2)/2$ is predicted and measured to ~0.1 parts per
billion; the muon's $a_\mu$ shows a persistent ~3–4σ tension between
measurement and SM prediction [CONTESTED — could indicate new
physics or underestimated hadronic corrections]. Precision QED tests
matter astronomically because atomic transition frequencies set the
spectroscopic yardstick for radial velocities and fundamental-constant
tests.

### 13.2 The weak interaction

The weak force acts only on left-handed fermions and right-handed
antifermions (maximal parity violation, demonstrated by Wu's 1957
cobalt-60 experiment). It is mediated by $W^\pm$ (charge-changing:
beta decay, neutrino interactions) and $Z^0$ (neutral current). Its
strength at low energy is suppressed by the large boson masses
($M_W = 80.377$ GeV, $M_Z = 91.1876$ GeV). At high energies it
unifies with electromagnetism (electroweak theory); at energies above
~100 GeV, $\alpha_{\rm weak} \approx \alpha_{\rm em}$.

### 13.3 Quantum chromodynamics

QCD describes quarks and gluons. Its distinctive features:
- **Color charge:** quarks carry one of three colors; gluons carry
  color–anticolor combinations (8 gluons).
- **Confinement:** the potential between static quarks grows
  linearly, $V(r) \approx \sigma r$ with string tension
  $\sigma \approx (440$ MeV$)^2$, so free quarks cost infinite energy.
- **Asymptotic freedom:** $\alpha_s \to 0$ at high $Q^2$ (short
  distances); at the Z pole $\alpha_s(M_Z) = 0.1180 \pm 0.0009$.
- **Glueballs and hybrids:** predicted bound states of gluons alone
  or quark–gluon mixtures — experimentally elusive.

### 13.4 Hadron physics

Quarks bind into hadrons: mesons ($q\bar q$, integer spin) and
baryons ($qqq$, half-integer spin). The lightest baryons — proton
($uud$, $m_p c^2 = 938.272$ MeV) and neutron ($udd$, $939.565$ MeV) —
dominate visible matter. Strange, charm, bottom, and top quarks form
heavier hadrons; most are unstable. The proton's mass is ~99%
dynamical — generated by QCD confinement and gluon fields, not by the
Higgs mechanism (which gives only ~1% via quark masses). This is a
remarkable result: most of the mass of ordinary matter is QCD
dynamics [MULTI-OBSERVATION SUPPORTED via lattice QCD].

## 14. Extended development: worked examples

**Example 1 — Threshold energy for pion production.** A cosmic-ray
proton of energy $E_p$ collides with a stationary interstellar
(proton) target. The threshold for $p + p \to p + p + \pi^0$ is set by
the invariant mass: in the center-of-mass frame we need
$\sqrt{s} \geq 2m_p + m_\pi$, i.e. $s \geq (2m_p + m_\pi)^2$. For a
projectile hitting a stationary target,

$$s = 2m_p^2 + 2m_p E_p \quad\Rightarrow\quad
E_{p,\rm th} = \frac{(2m_p + m_\pi)^2 - 2m_p^2}{2m_p}c^2.$$

With $m_p c^2 = 938.3$ MeV and $m_\pi c^2 = 134.98$ MeV:

$$E_{p,\rm th} = \frac{(2\times938.3 + 135.0)^2 - 2\times938.3^2}
{2\times938.3}\ {\rm MeV} = \frac{2011.6^2 - 2\times880,405}{1876.6}
\approx \frac{4,046,535 - 1,760,810}{1876.6} \approx 1218\ {\rm MeV}.$$

So $E_{p,\rm th} \approx 1.22$ GeV — protons below ~1.2 GeV cannot
produce pions on stationary protons. This threshold shapes the
low-energy cosmic-ray spectrum and solar-modulation effects
[MULTI-OBSERVATION SUPPORTED].

**Example 2 — Neutrino oscillation baseline.** For solar $^8$B
neutrinos ($E_\nu \approx 10$ MeV) traveling $L = 1$ AU $=
1.496\times10^{11}$ m, with $\Delta m^2 = 7.5\times10^{-5}$ eV² and
$\sin^2 2\theta_{12} = 0.87$: converting to natural units
($\hbar c = 1.973\times10^{-7}$ eV·m),

$$\sin^2\left(\frac{\Delta m^2 L}{4E_\nu}\right) =
\sin^2\left(\frac{7.5\times10^{-5} \times 1.496\times10^{11}}
{4 \times 10^7 \times 1.973\times10^{-7}}\right).$$

Numerator: $1.12\times10^7$ eV·m; denominator:
$4\times10^7 \times 1.973\times10^{-7} = 7.89$ eV·m. Ratio:
$1.42\times10^6$ rad → modulo $\pi$: $1.42\times10^6 / \pi \approx
4.5\times10^5$ — the oscillation is fully averaged (many oscillation
cycles over 1 AU). Thus solar neutrino survival probability
$P_{ee} = 1 - \frac12\sin^2 2\theta_{12} = 1 - 0.435 = 0.565$ —
the famous ~57% survival probability measured by SNO/Super-K
[MULTI-OBSERVATION SUPPORTED].

**Example 3 — Muon lifetime dilation.** A muon produced at 10 km
altitude with $\gamma = 20$ ($\beta \approx 0.99875$) travels at
$v = \beta c \approx 2.995\times10^8$ m/s; time to ground:
$t = 10^4/2.995\times10^8 = 33.4$ μs. Lab-frame lifetime:
$\gamma\tau_\mu = 20 \times 2.197$ μs $= 43.9$ μs > 33.4 μs —
survives with probability $e^{-33.4/43.9} = 0.47$. Without time
dilation: $e^{-33.4/2.197} \approx 10^{-7}$ — essentially none reach
the ground. This is the classic cosmic-ray muon demonstration.

## 15. Extended development: particle accelerators and detectors

Modern particle physics depends on:
- **Accelerators:** synchrotrons (LHC, 6.8 TeV per proton),
  linear accelerators (SLAC, LCLS), storage rings. The LHC probes
  distances $\sim \hbar c/E \approx 1.97\times10^{-16}$ GeV·m /
  13,600 GeV $\approx 1.4\times10^{-20}$ m.
- **Detectors:** tracking chambers, calorimeters (electromagnetic
  and hadronic), muon systems, trigger and data acquisition.
- **Analysis:** cross sections measured via event rates
  $N = \sigma \mathcal{L}$ where $\mathcal{L}$ is integrated
  luminosity; statistical significance $\sim S/\sqrt{S+B}$.
- **Cosmic accelerators:** supernova remnants (protons to PeV),
  AGN jets (to EeV+), GRBs, pulsar wind nebulae, galaxy clusters
  (shock acceleration to ~10¹⁵–10¹⁷ eV).

## 16. Comprehensive synthesis

Particle physics supplies the microscopic rules of astrophysics:
elementary particles set the opacity, emissivity, and reaction rates
of stellar and interstellar matter; neutrinos carry away ~99% of
core-collapse supernova energy; cosmic rays probe the most extreme
accelerators; and the same Lagrangian that describes quarks in a
proton also describes the particle content of the early universe. The
Standard Model is complete and extraordinarily well-tested, yet the
questions astrophysics poses — dark matter, neutrino mass origin,
matter–antimatter asymmetry — point beyond it. In astronomy the
boundary between "particle physics" and "astrophysics" is porous:
the most energetic photons and particles come from the most extreme
astrophysical environments, and the laws discovered in accelerators
are needed to interpret them.

## 17. Extended development: neutrino oscillations

### 17.1 The PMNS mixing matrix

Neutrinos are produced and detected in flavor eigenstates
($\nu_e$, $\nu_\mu$, $\nu_\tau$), but propagate as mass eigenstates
($\nu_1$, $\nu_2$, $\nu_3$). The two bases are related by the
Pontecorvo–Maki–Nakagawa–Sakata (PMNS) mixing matrix $U$:

$$|\nu_\alpha\rangle = \sum_i U_{\alpha i}|\nu_i\rangle,$$

parametrized by three mixing angles ($\theta_{12} \approx 33°$,
$\theta_{23} \approx 45°$, $\theta_{13} \approx 8.5°$) and a CP-
violating phase $\delta_{CP}$. The smallness of $\theta_{13}$ was a
major experimental challenge — measured by Daya Bay, RENO, and
Double Chooz reactor experiments (2012) and confirmed by T2K and
NOvA.

### 17.2 Two-flavor oscillation formula

For simplicity, consider two neutrino flavors with mass-squared
difference $\Delta m^2$. The survival probability for a neutrino
produced as flavor $\alpha$ to remain flavor $\alpha$ after traveling
distance $L$ is

$$P_{\alpha\alpha} = 1 - \sin^2(2\theta)\sin^2\left(\frac{\Delta
m^2 L}{4E}\right),$$

where $E$ is the neutrino energy and $\theta$ the mixing angle. The
oscillation length is

$$L_{\rm osc} = \frac{4\pi E}{\Delta m^2} \approx 2.48\ \mathrm{km}\times
\frac{E[\mathrm{GeV}]}{\Delta m^2[\mathrm{eV^2}]}.$$

### 17.3 Solar and atmospheric neutrinos

- **Solar neutrinos**: produced in the pp chain and CNO cycle at
  energies $\sim0.1$–$10\ \mathrm{MeV}$. The dominant oscillation is
  driven by $\Delta m^2_{21} \approx 7.5\times10^{-5}\ \mathrm{eV^2}$
  (the "solar" mass splitting). Matter effects (MSW effect) enhance
  oscillations in the solar interior — electron neutrinos produced
  in the core oscillate to muon/tau flavors before reaching Earth,
  explaining the deficit observed by Homestake, GALLEX, SAGE, and
  confirmed by SNO's neutral-current measurement (2001) **[DIRECTLY
  OBSERVED]**.

- **Atmospheric neutrinos**: produced by cosmic-ray interactions in
  the atmosphere. The dominant oscillation is driven by
  $\Delta m^2_{31} \approx 2.5\times10^{-3}\ \mathrm{eV^2}$ (the
  "atmospheric" splitting). Super-Kamiokande observed zenith-angle-
  dependent muon-neutrino deficit (1998) — neutrinos traveling
  longer distances through Earth oscillate more, proving neutrino
  mass **[DIRECTLY OBSERVED]**.

- **Reactor neutrinos**: $\bar\nu_e$ from nuclear reactors at
  $E \sim 4\ \mathrm{MeV}$. Daya Bay measured $\theta_{13}$ via
  disappearance at baselines $\sim2\ \mathrm{km}$.

- **Accelerator neutrinos**: T2K and NOvA send $\nu_\mu$ beams over
  hundreds of km, measuring $\nu_\mu \to \nu_e$ appearance to probe
  $\delta_{CP}$.

### 17.4 Worked example: oscillation length for atmospheric neutrinos

For $E = 1\ \mathrm{GeV}$ and $\Delta m^2 = 2.5\times10^{-3}\
\mathrm{eV^2}$:

$$L_{\rm osc} = 2.48\times10^3\ \mathrm{m}\times\frac{1\ \mathrm{GeV}}
{2.5\times10^{-3}\ \mathrm{eV^2}} \approx 990\ \mathrm{km}.$$

This is comparable to the diameter of the Earth — explaining why
atmospheric neutrinos show strong zenith-angle dependence: vertical
neutrinos travel $\sim10\ \mathrm{km}$ (little oscillation), while
horizontal/ upward-going neutrinos travel $\sim10^4\ \mathrm{km}$
(near-maximal oscillation) **[DIRECTLY OBSERVED]**.

### 17.5 Neutrino mass and cosmology

Oscillation experiments measure mass-squared differences, not absolute
masses. The sum of neutrino masses is constrained by cosmology:
$\sum m_\nu < 0.12\ \mathrm{eV}$ (Planck 2018 + BAO, 95% CL) — implying
each neutrino mass $< 0.04\ \mathrm{eV}$ if masses are hierarchical.
Direct mass measurements (KATRIN tritium beta decay) give
$m_\nu < 0.8\ \mathrm{eV}$ — much weaker but approaching the
cosmological bound. Neutrinoless double-beta decay searches (GERDA,
MAJORANA, LEGEND) would prove neutrinos are Majorana particles
(identical to antiparticles) and measure the absolute mass scale.

## 18. Extended development: weak interactions and particle physics
in astrophysical environments

### 18.1 Weak interaction cross sections

The weak interaction cross section for neutrino scattering off
nucleons is

$$\sigma \approx \frac{G_F^2 E_\nu^2}{\pi} \approx 10^{-44}\ \mathrm{cm^2}
\times\left(\frac{E_\nu}{1\ \mathrm{MeV}}\right)^2,$$

where $G_F = 1.166\times10^{-5}\ \mathrm{GeV^{-2}}$ is the Fermi
constant. For solar neutrinos ($E \sim 1\ \mathrm{MeV}$):
$\sigma \sim 10^{-44}\ \mathrm{cm^2}$ — so tiny that a neutrino can
pass through $10^{10}$ light-years of lead without interacting. This
is why neutrinos escape freely from stellar interiors and supernova
cores, carrying direct information about the deepest regions.

### 18.2 The weak force in supernovae

In core-collapse supernovae, the weak interaction mediates:

- **Electron capture**: $e^- + p \to n + \nu_e$ — converts protons to
  neutrons during collapse, producing the neutron-rich matter of the
  proto-neutron star.
- **Neutrino emission**: $e^+ + e^- \to \nu + \bar\nu$ and inverse
  beta decay $\bar\nu_e + p \to n + e^+$ — carry away $\sim99\%$ of
  the gravitational binding energy ($\sim3\times10^{53}\
  \mathrm{erg}$) released in the explosion.
- **Neutrino heating**: a fraction ($\sim1\%$) of the emitted
  neutrinos are absorbed behind the shock, reviving the stalled shock
  and driving the explosion — the leading mechanism for successful
  core-collapse supernovae.

SN 1987A provided the first detection of supernova neutrinos
(24 events in Kamiokande, IMB, Baksan) — confirming the basic
neutrino-driven explosion mechanism and constraining neutrino
properties (mass, magnetic moment) **[DIRECTLY OBSERVED]**.

### 18.3 Baryogenesis and CP violation

The observed matter–antimatter asymmetry ($\eta_B = n_B/n_\gamma
\approx 6\times10^{-10}$) requires CP violation — different rates for
matter and antimatter processes. The Standard Model contains CP
violation in the quark sector (Kobayashi–Maskawa mechanism) and
possibly in the neutrino sector ($\delta_{CP}$), but the SM CP
violation is insufficient to explain the observed asymmetry. Extensions
(leptogenesis, electroweak baryogenesis, Affleck–Dine mechanism)
require new physics — supersymmetry, extra dimensions, or heavy
Majorana neutrinos. Neutrino oscillation experiments (T2K, NOvA,
DUNE) will measure $\delta_{CP}$ and test whether neutrino CP
violation could contribute to leptogenesis **[STRONGLY SUPPORTED
INCOMPLETE; mechanism UNKNOWN]**.

### 18.4 Dark matter candidates from particle physics

Particle physics provides the leading dark-matter candidates:

- **WIMPs** (Weakly Interacting Massive Particles): particles with
  masses $\sim10$–$1000\ \mathrm{GeV}$ and weak-scale cross sections
  $\sim10^{-38}\ \mathrm{cm^2}$. Thermally produced in the early
  universe with the correct relic abundance — the "WIMP miracle."
  Direct detection experiments (XENONnT, LZ, PandaX) have reached
  cross-section sensitivities $\sim10^{-47}\ \mathrm{cm^2}$ without
  detection, strongly constraining the WIMP parameter space
  **[EXPERIMENTALLY ESTABLISHED upper limits; existence UNKNOWN]**.
- **Axions**: ultra-light pseudoscalar particles ($m_a \sim
  10^{-6}$–$10^{-3}\ \mathrm{eV}$) proposed to solve the strong CP
  problem. Produced non-thermally in the early universe; detectable
  via their coupling to photons (ADMX, CAST experiments) and their
  effect on stellar cooling. Current bounds exclude much of the
  classic axion window but leave viable parameter space
  **[EXPERIMENTALLY ESTABLISHED bounds; existence UNKNOWN]**.
- **Sterile neutrinos**: right-handed neutrinos with masses $\sim$keV
  could be warm dark matter; their decay could produce X-ray lines.
  The 3.5 keV line claimed in galaxy clusters is **CONTESTED**.

### 18.5 The hierarchy problem

The electroweak scale ($\sim100\ \mathrm{GeV}$) is 16 orders of
magnitude below the Planck scale ($\sim10^{19}\ \mathrm{GeV}$). Why
is gravity so weak? Proposed solutions include supersymmetry (SUSY),
extra dimensions (ADD, Randall–Sundrum), compositeness (technicolor),
and anthropic selection. SUSY predicts partner particles at the TeV
scale; the LHC has not found them, pushing SUSY breaking scales
higher and making the hierarchy problem more acute. The lack of new
physics at the LHC has led to renewed interest in anthropic and
multiverse explanations — though these remain **SPECULATIVE**.

## Bibliography

Books:
- Griffiths, *Introduction to Elementary Particles*, 2nd ed., Wiley,
  2008.
- Peskin & Schroeder, *An Introduction to Quantum Field Theory*,
  Westview, 1995.
- Thomson, *Modern Particle Physics*, Cambridge, 2013.

Review articles:
- Tanabashi et al. (Particle Data Group), *Review of Particle Physics*,
  Phys. Rev. D 110, 030001 (2024) — authoritative parameter source.
- Beringer & Tetard (eds.), PDG reviews on neutrino physics, cosmic
  rays, and dark matter (same volume).

Original papers:
- Davis, Harmer & Hoffman, *Search for neutrinos from the sun*,
  Phys. Rev. Lett. 20, 1205 (1968).
- Fukuda et al. (Super-Kamiokande), *Evidence for oscillation of
  atmospheric neutrinos*, Phys. Rev. Lett. 81, 1562 (1998).
n- Ahmad et al. (SNO), *Direct evidence for neutrino flavor
  transformation*, Phys. Rev. Lett. 89, 011301 (2002).
- Aartsen et al. (IceCube), *Evidence for High-Energy Extraterrestrial
  Neutrinos at the IceCube Detector*, Science 342, 1242856 (2013).
- Aaboud et al. (ATLAS) and Sirunyan et al. (CMS), Higgs discovery
  papers, Phys. Lett. B 716, 1 (2012) and JHEP 06, 081 (2012).
- Reines & Cowan, *Detection of the free neutrino*, Phys. Rev. 92, 830
  (1956).
- Astbury et al. (UA1), *Experimental observation of isolated large
  transverse energy electrons with associated missing energy at √s =
  540 GeV*, Phys. Lett. B 122, 103 (1983) [W boson].

Catalogues/data: AMS-02 data releases via CERN; IceCube public data
releases; SNO/Super-K data policies.

Web: Particle Data Group (pdg.lbl.gov); NASA ADS.

## Glossary

- **Gauge boson:** force carrier required by local symmetry.
- **Quark / lepton:** fundamental fermions; quarks carry color.
- **Higgs mechanism:** spontaneous symmetry breaking giving particle
  masses.
- **Confinement:** impossibility of isolating colored particles.
- **Asymptotic freedom:** weakening of QCD coupling at high energy.
- **Neutrino oscillation:** flavor–mass eigenstate mismatch producing
  flavor conversion.
- **Cross section σ:** effective area characterizing interaction
  probability.
- **Renormalization:** procedure removing ultraviolet divergences.

## Equation and symbol index

| Symbol | Meaning | Units |
|---|---|---|
| $\mathcal{M}$ | invariant scattering amplitude | GeV^(4−n) |
| $s,t,u$ | Mandelstam invariants | GeV² |
| $\sigma$ | cross section | m² or barn |
| $\Gamma$ | decay width | GeV or s⁻¹ |
| $\tau$ | lifetime | s |
| $\alpha_s$ | strong coupling | dimensionless |
| $\Lambda_{\rm QCD}$ | QCD scale | GeV |
| $\theta_{ij}$ | neutrino mixing angles | rad (or °) |
| $\Delta m^2$ | mass-squared difference | eV² |
| $N_{\rm eff}$ | effective relativistic species | dimensionless |
| $\eta_B$ | baryon-to-photon ratio | dimensionless |

## Suggested further study

- Quantum field theory texts (Peskin & Schroeder); neutrino physics
  reviews (Giunti & Kim); cosmic-ray physics (Gaisser, *Cosmic Rays
  and Particle Physics*); the RPP online.

## Extended Application — Particle Physics in Cosmic Rays and Neutrinos

Particle physics is essential for understanding the highest-
energy processes in the universe: cosmic rays, neutrinos,
gamma rays, and the dark matter problem.

**Cosmic rays** are relativistic nuclei (protons, helium, and
heavier) that pervade the galaxy. Their energy spectrum spans
15 orders of magnitude, from ~10^9 eV to ~10^20 eV. The
spectrum has a knee at ~3×10^15 eV (where the spectral index
steepens) and an ankle at ~5×10^18 eV (where it flattens),
both likely reflecting changes in acceleration mechanism or
propagation. The GZK cutoff above ~5×10^19 eV is a particle-
physics effect: protons lose energy by photopion production
on CMB photons, limiting their range to ~50 Mpc.

**Neutrinos** are the second-most-abundant particles in the
universe (after photons) and interact only via the weak
force, making them unique probes of dense environments. Solar
neutrinos confirmed stellar fusion; SN1987A neutrinos
confirmed core-collapse physics; IceCube detects TeV–PeV
neutrinos from astrophysical sources; and the diffuse
neutrino background may encode dark matter annihilation.

**Gamma rays** are the highest-energy photons, produced by
pion decay, inverse Compton scattering, and bremsstrahlung.
They trace the most energetic processes — supernova remnants,
active galactic nuclei, gamma-ray bursts — and their
attenuation by pair production on background light limits
their range to the local universe.

**Dark matter** remains the central particle-physics problem:
candidates include WIMPs, axions, sterile neutrinos, and
primordial black holes. Direct-detection experiments,
indirect-detection (gamma rays, neutrinos, positrons), and
collider searches all constrain the parameter space, but no
confirmed detection exists.

Particle physics thus connects the smallest scales to the
largest, and its unresolved questions — dark matter, neutrino
mass, matter–antimatter asymmetry — are among the deepest
in astrophysics.

## Extended Application — The Standard Model and Beyond

The Standard Model of particle physics describes all known
fundamental particles and their interactions via the strong,
weak, and electromagnetic forces. It has been tested to
extraordinary precision — the electron's magnetic moment is
known to 12 significant figures — but it is incomplete:
it does not include gravity, does not explain dark matter or
the matter–antimatter asymmetry, and requires ~19 free
parameters.

Extensions beyond the Standard Model (BSM) are motivated by
astrophysical observations:

- **Supersymmetry** provides dark-matter candidates (neutralinos)
  and unifies coupling constants at high energy.
- **Extra dimensions** (string theory, large extra dimensions)
  modify gravity at short distances and may explain the
  hierarchy problem.
- **Axions** solve the strong-CP problem and are dark-matter
  candidates detectable via their coupling to photons.
- **Sterile neutrinos** explain neutrino masses and may be
  warm dark matter.

Astrophysics thus provides both the motivation for BSM physics
(dark matter, dark energy, baryogenesis) and the observational
constraints (cosmic-ray spectra, gamma-ray backgrounds,
neutrino fluxes) that test BSM predictions.
