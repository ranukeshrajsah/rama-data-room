---
title: "D087 — Nuclear Magnetic Resonance Spectroscopy"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D087_nmr_magnetic_resonance.md
document_type: document
last_reviewed: 2026-11-25
---
# D087 — Nuclear Magnetic Resonance Spectroscopy
- Domain ID: D087
- Department: XVIII — Analytical, Instrumental and Research Technologies
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: additional quantitative worked examples and case studies)
- Authoring agent: R
- Status: draft
- Cross-references: D006, D008, D010, D022, D046, D083

## 1. Definition and scope

Nuclear magnetic resonance (NMR) spectroscopy is the measurement of
the radiofrequency (RF) absorption of atomic nuclei possessing
nonzero spin angular momentum and magnetic moment, placed in a
strong static magnetic field. Because the resonance frequency of a
nucleus depends sensitively on its electronic environment, NMR
provides atomic-level structural information about molecules in
solution, and — through pulsed Fourier-transform methods — detailed
information about dynamics, interactions, and three-dimensional
structure.

NMR is among the most widely used analytical techniques in chemistry
and biochemistry: structure elucidation of organic and inorganic
compounds, protein structure determination by multidimensional NMR,
medical imaging by MRI, and materials characterization all derive
from the same physics. This treatise covers the quantum and
classical theory, the phenomena of shielding, chemical shift, scalar
and dipolar coupling, relaxation, two-dimensional experiments, and
the practical limits of the technique.

## 2. History

- **Pauli** (1924) postulated nuclear spin; **Uhlenbeck and
  Goudsmit** (1925) proposed electron spin; **Pauli** again
  formulated the nuclear-spin hypothesis for hyperfine structure.
- **Rabi, Millman, Kusch, and Zacharias** (Columbia, 1938–1940)
  developed the molecular-beam magnetic resonance method, measuring
  nuclear magnetic moments by their deflection in inhomogeneous
  fields and their resonance in oscillating fields. Rabi received
  the 1944 Nobel Prize.
- **Bloch** and **Purcell** (1946, independently, at Stanford and
  Harvard) observed NMR in bulk matter — the first observation of
  nuclear magnetic resonance in condensed phases. Bloch and
  Purcell shared the 1952 Nobel Prize with Purcell.
- **Ernst** (1966) introduced Fourier-transform NMR (FT-NMR),
  transforming pulsed RF excitation and Fourier-transformed
  time-domain signals into frequency spectra, increasing sensitivity
  by orders of magnitude over continuous-wave methods. Ernst
  received the 1991 Nobel Prize.
- **Jeener** (1971) proposed two-dimensional NMR; **Ernst, Bodenhausen,
  and Wüthrich** developed the practical implementations (COSY, NOESY,
  HSQC, HMBC, TOCSY) that made protein structure determination by NMR
  routine; Wüthrich received the 2002 Nobel Prize (with Fenn and
  Tanaka) for NMR structure determination of biological macromolecules.
- **Lauterbur** and **Mansfield** developed MRI (1973–1976); both
  received the 2003 Nobel Prize.

## 3. Quantum-mechanical basis

### 3.1 Nuclear spin and magnetic moment

A nucleus with spin quantum number $I$ has $2I+1$ Zeeman sublevels
$m_I = -I, -I+1, \ldots, I$. Only nuclei with $I \neq 0$ are NMR-active.
The magnetic moment operator is

$$\boldsymbol\mu = \gamma\hbar\,\mathbf I$$

where $\gamma$ is the gyromagnetic ratio (rad s⁻¹ T⁻¹; often quoted as
$\gamma/2\pi$ in MHz T⁻¹). The Zeeman Hamiltonian in a static field
$B_0$ (taken along $z$) is

$$\hat H_Z = -\boldsymbol\mu\cdot\mathbf B_0 = -\gamma\hbar B_0\,\hat I_z,$$

with eigenvalues $E_{m_I} = -\gamma\hbar B_0 m_I$. Adjacent levels are
separated by $\Delta E = \gamma\hbar B_0$.

The Larmor (resonance) frequency for a transition $m_I \leftrightarrow
m_I - 1$ is

$$\omega_0 = \gamma B_0, \qquad \nu_0 = \frac{\gamma}{2\pi} B_0.$$

For $^{1}$H, $\gamma/2\pi = 42.57747892\,\mathrm{MHz\,T^{-1}}$
(CODATA value; unverified to full precision in this text). For
$^{13}$C, $\gamma/2\pi = 10.705\,\mathrm{MHz\,T^{-1}}$. These
gyromagnetic ratios determine sensitivity (signal ∝ $\gamma^3$ for
fixed field) and the required RF frequency (e.g., 400 MHz for
$^{1}$H at $B_0 = 9.39\,\mathrm{T}$).

### 3.2 Selection rules and transition probability

The interaction with the RF field $B_1$ (perpendicular to $B_0$) is

$$\hat H_1(t) = -\gamma\hbar B_1 \hat I_x \cos\omega t.$$

Transitions obey $\Delta m_I = \pm 1$; quadrupolar nuclei
($I > 1/2$) have $\Delta m_I = \pm 1, \pm 2, \ldots$ allowed but
with decreasing probability. The transition probability is
proportional to $|\langle f|\hat I_x|i\rangle|^2$.

For $I = 1/2$ nuclei (the most common case: $^{1}$H, $^{13}$C,
$^{15}$N, $^{19}$F, $^{31}$P), the transition is between two levels
with equal population difference given by the Boltzmann distribution:

$$\frac{N_\alpha}{N_\beta} = e^{\gamma\hbar B_0 / k_BT}.$$

The population difference $N_\beta - N_\alpha \approx
N\gamma\hbar B_0/(2k_BT)$ is the source of the net magnetization
$M_0 = N\gamma^2\hbar^2 B_0/(4k_BT)$ for $I=1/2$ — this is why NMR
is intrinsically insensitive and why high fields are essential.

### 3.3 Polarization, signal, and worked Larmor calculations

**Larmor frequencies.** With $\nu_0 = (\gamma/2\pi)B_0$, a 400 MHz
$^{1}$H spectrometer operates at $B_0 = 400/42.5775 = 9.394\,$T.
The same field gives $^{13}$C at $10.705\times9.394 = 100.6\,$MHz,
$^{15}$N at $-30.41\times9.394 = -285.7\,$MHz (negative $\gamma$
gives negative resonance frequency — conventionally reported as a
positive shift via sign conventions in the rotating frame), and
$^{31}$P at $17.235\times9.394 = 161.9\,$MHz. Note that a "600 MHz"
instrument is defined by the $^{1}$H frequency: $B_0 = 14.09\,$T.

**Boltzmann polarization.** The fractional population difference
for spin-½ nuclei is

$$\frac{\Delta N}{N} \approx \frac{\gamma\hbar B_0}{2k_BT}.$$

For $^{1}$H at $B_0 = 9.39\,$T and $T = 298\,$K:
$\gamma\hbar B_0 = (2.675\times10^{8})(1.0546\times10^{-34})(9.39)
\approx 2.65\times10^{-25}\,$J, so
$\Delta N/N \approx 2.65\times10^{-25}/(2\times1.381\times10^{-23}
\times298) \approx 3.2\times10^{-5}$ — about 32 parts per million
of spins contributing net magnetization. This tiny polarization is
the fundamental reason NMR sensitivity is low and why sensitivity
gains (higher $B_0$, hyperpolarization, cryoprobes) matter so much.
At 21.1 T the polarization roughly doubles to ~$7\times10^{-5}$.

**Net magnetization estimate.** For a 1 mM solution of a small
molecule in a 5 mm NMR tube at 298 K: proton density
$N \approx (10^{-3}\,\mathrm{mol\,L^{-1}})(6.022\times10^{23})
\times 10^{-3}\,\mathrm{L}$ per molecule count — taking ~2×10²⁰
$^{1}$H spins in the coil volume gives
$M_0 = N\gamma^2\hbar^2B_0/(4k_BT)$. With
$\gamma^2\hbar^2 = (2.675\times10^8)^2(1.0546\times10^{-34})^2
\approx 7.96\times10^{-52}$ (SI, J²/T² per spin... in practical
units $\mu_0$ factors apply in the coil flux linkage), the induced
EMF in a typical receiver coil is of order microvolts — which is
why low-noise preamplifiers cooled to ~20 K are standard. These
numbers are order-of-magnitude guides; absolute sensitivity is
coil- and geometry-dependent (unverified for any specific probe).

### 3.4 Bloch equations

The macroscopic magnetization $\mathbf M$ obeys

$$\frac{d\mathbf M}{dt} = \gamma\,\mathbf M\times\mathbf B
  - \frac{M_x\hat x + M_y\hat y}{T_2}
  - \frac{(M_z - M_0)\hat z}{T_1},$$

where $T_1$ is the spin-lattice (longitudinal) relaxation time and
$T_2$ is the spin-spin (transverse) dephasing time. These equations
govern free induction decay (FID), spin echoes, and all pulsed
experiments. $T_1$ describes recovery of equilibrium
magnetization; $T_2$ describes loss of phase coherence and is always
$\le T_1$.

## 4. Chemical shift — shielding and deshielding

### 4.1 The shielding constant

The nucleus does not experience $B_0$ directly; electrons circulate
(Larmor precession) and produce an induced field opposing $B_0$ at
the nucleus. The effective field is

$$B_{eff} = B_0(1 - \sigma)$$

where $\sigma$ is the shielding constant (dimensionless, ppm scale).
The resonance frequency becomes

$$\nu = \frac{\gamma}{2\pi}B_0(1 - \sigma) = \nu_0(1 - \sigma).$$

More shielded nuclei (larger $\sigma$) resonate at lower frequency;
deshielded nuclei resonate at higher frequency. Electron
circulation is described by Ramsey's theory: the shielding tensor
has diamagnetic and paramagnetic contributions, the latter involving
matrix elements of the angular momentum operator between ground and
excited states.

### 4.2 Chemical shift scale

Chemical shifts are reported relative to a reference compound
(TMS = tetramethylsilane for $^{1}$H and $^{13}$C in organic
solvents; specific references for other nuclei and solvents):

$$\delta = \frac{\nu_{sample} - \nu_{ref}}{\nu_{spectrometer}}
           \times 10^6 \quad (\text{ppm}).$$

Because $\nu_{spectrometer} = (\gamma/2\pi)B_0$, the ppm scale is
field-independent — a $1\,\mathrm{ppm}$ shift corresponds to
$400\,\mathrm{Hz}$ at 400 MHz and $800\,\mathrm{Hz}$ at 800 MHz.
The $^{1}$H chemical-shift range spans roughly $0$–$15\,\mathrm{ppm}$
for typical organic molecules (extended to ~$\sim 20\,\mathrm{ppm}$
for special cases); $^{13}$C spans $0$–$220\,\mathrm{ppm}$.

Chemical shifts are determined by local electron density (inductive
effects, electronegativity), anisotropic effects (aromatic ring
currents, carbonyl anisotropy), hydrogen bonding, and solvent
effects. The aromatic ring current produces a deshielding cone
above/below the ring and a shielding region inside — this is why
benzene protons appear at $\delta \approx 7.3\,\mathrm{ppm}$ while
cyclohexane protons appear at $\delta \approx 1.4\,\mathrm{ppm}$.

### 4.3 Temperature and concentration dependence

Chemical shifts depend on temperature (through Boltzmann averaging
over conformations and exchange processes), concentration
(intermolecular association), solvent (specific solvation), and pH
(protonation states). These dependencies are often diagnostic:
amide NH shifts move downfield with hydrogen bonding; OH shifts are
highly concentration- and temperature-dependent due to exchange.

## 5. Scalar (J) coupling

### 5.1 Spin–spin coupling

Nuclear spins couple through bonding electrons (Fermi contact
interaction) and, for nearby nuclei, through space (dipolar coupling).
The scalar coupling Hamiltonian is

$$\hat H_J = \sum_{i<j} J_{ij}\,\mathbf I_i\cdot\mathbf I_j$$

where $J_{ij}$ is the coupling constant in Hz. Unlike chemical
shifts, $J$ couplings are field-independent (in Hz) and reveal
connectivity and dihedral angles.

For a proton coupled to $n$ equivalent protons with coupling $J$,
the resonance splits into $n+1$ lines following Pascal's triangle
binomial coefficients, with separation $J$ Hz. For example, the
$CH_3$ triplet in ethyl groups ($J \approx 7\,\mathrm{Hz}$) and
the $CH_2$ quartet are the classic signatures.

### 5.2 Coupling constants and Karplus relation

Vicinal ($^3J$) proton–proton couplings depend on the dihedral angle
$\theta$ through the Karplus equation:

$$^3J = A\cos^2\theta + B\cos\theta + C$$

with $A$, $B$, $C$ empirically determined (typical values
$A \approx 6$–$10\,\mathrm{Hz}$, $B \approx -1$–$2\,\mathrm{Hz}$,
$C \approx 0$–$1\,\mathrm{Hz}$, parameterization-dependent).
For $\theta = 60^\circ$ (gauche), $^3J \approx 2$–$4\,\mathrm{Hz}$;
for $\theta = 180^\circ$ (anti), $^3J \approx 10$–$13\,\mathrm{Hz}$.
This relation is the basis of stereochemical assignment and of
protein secondary-structure determination from coupling constants.

Geminal ($^2J$, typically $\sim -12$ to $-14\,\mathrm{Hz}$ for
$sp^3$ CH₂) and long-range ($^4J$, $^5J$) couplings are smaller but
diagnostic. $^{13}$C–$^{1}$H one-bond couplings ($^1J_{CH}$,
$125$–$250\,\mathrm{Hz}$) are large and directly proportional to
$s$-character of the C–H bond.

### 5.3 Second-order effects and strong coupling

When the coupling $J$ is comparable to the chemical-shift difference
$\Delta\nu$ (in Hz) between coupled nuclei, the simple first-order
(n+1) rule fails and spectra become second-order ("strongly coupled"),
with lines tilted toward each other (roofing effect). The criterion
for first-order analysis is $\Delta\nu/J \gtrsim 10$. At higher
fields this ratio improves, which is why modern high-field spectra
are simpler to interpret.

### 5.4 Second-order spectra — worked example

Consider an AB spin system: two coupled protons with $J = 7\,$Hz
and a chemical-shift difference $\Delta\delta = 0.20\,$ppm between
them (a typical value for diastereotopic or closely spaced aromatic
protons).

- On a **100 MHz** spectrometer ($B_0 \approx 2.35\,$T):
  $\Delta\nu = 0.20\times100 = 20\,$Hz, so $\Delta\nu/J = 20/7
  \approx 2.9 \ll 10$. The spectrum is strongly coupled: each "doublet"
  is tilted toward the other (roofing effect), line intensities are
  no longer binomial, and naive integration can mislead.
- On a **400 MHz** spectrometer: $\Delta\nu = 80\,$Hz,
  $\Delta\nu/J \approx 11.4 > 10$ — first-order analysis is
  justified and the two clean doublets can be assigned directly.
- On a **600 MHz** spectrometer: $\Delta\nu/J \approx 17$ —
  comfortably first-order.

This field dependence is why structure elucidation is nearly
impossible to do reliably on spectra below ~300 MHz for crowded
molecules, and why reports should always state the field strength
(e.g., "400 MHz") alongside the solvent.

### 5.5 Worked example — extracting a dihedral angle from a Karplus coupling

The Karplus relation $^3J = A\cos^2\theta + B\cos\theta + C$ is a
quadratic in $\theta$, so a single coupling constant almost always
gives *two* mathematical solutions — resolving the ambiguity is part
of the craft of spectral interpretation.

**Setup.** For a vicinal H–C–C–H pair in a cyclohexane derivative,
the measured $^3J_{HH} = 8.5\,$Hz. Using a common parameterization
$A = 9.5$, $B = -1.3$, $C = 0.5$ Hz (Haasnoot-type parameters are
molecule-dependent; values below are illustrative — always check
which parameterization applies to the ring system in question):

$$8.5 = 9.5\cos^2\theta - 1.3\cos\theta + 0.5.$$

Setting $x = \cos\theta$: $9.5x^2 - 1.3x - 8.0 = 0$, so

$$x = \frac{1.3 \pm \sqrt{1.69 + 4(9.5)(8.0)}}{19}
  = \frac{1.3 \pm 17.49}{19},$$

giving $x = 0.989$ or $x = -0.851$, i.e., **$\theta \approx 8°$ or
$\theta \approx 148°$**.

**Physical interpretation.** In a chair cyclohexane, vicinal
axial–equatorial protons have $\theta \approx 60°$ (gauche,
$^3J \approx 2$–$4\,$Hz), diaxial protons $\theta \approx 180°$
(anti, $^3J \approx 10$–$13\,$Hz), and diequatorial protons
$\theta \approx 60°$–$70°$ (also small). The measured 8.5 Hz is too
large for gauche and slightly below the ideal anti value — the two
roots bracket the answer: the true dihedral is most likely the
anti-like $\sim$150°–180° geometry (diaxial), while the 8° root is
physically implausible for a six-membered ring (it would require an
impossible eclipsed vicinal arrangement). In acyclic systems both
roots can be real, and the ambiguity is resolved by NOE data
(through-space proximity), by additional couplings in the same
spin system, or by comparing with computed spectra (DFT-GIAO
calculations, cf. D046).

**Practical caveat.** Karplus curves are parameterized for specific
bond types (H–C–C–H vs H–C–C–F etc.) and electron-withdrawing
substituents shift the curve; treating the equation as exact is a
common error. Reported dihedral angles should carry an uncertainty
of ±10–20° unless the system is well-calibrated.

### 5.6 Worked example — ¹³C satellite peaks and their quantitative use

A proton coupled to a rare spin shows small "satellite" peaks
symmetrically disposed about the main resonance. For a C–H pair,
the proton couples to $^{13}$C (natural abundance 1.07%) with
$^1J_{CH} \approx 125$–$250\ \mathrm{Hz}$ (see §5.2).

**Expected pattern.** For a proton singlet with $^1J_{CH} =
140$ Hz: the main line (proton coupled to $^{12}$C, 98.93% of
molecules) sits at δ_H; two satellites appear at
$\delta_H \pm J/2 = \delta_H \pm 70$ Hz, each integrating to
0.55% of the main peak (half the 1.07% abundance — one satellite
corresponds to each $m_I = \pm 1/2$ state of $^{13}$C).

**Worked numbers.** On a 400 MHz spectrometer, 70 Hz = 0.175 ppm —
the satellites flank the main peak at ±0.175 ppm. For an aromatic
CH with $^1J_{CH} \approx 160$ Hz they sit at ±0.20 ppm, which is
why they are often mistaken for impurities or satellites of a
different spin system; the tell-tale tests are that the spacing in
Hz is field-*independent* (unlike ppm shifts) and the intensity
ratio is fixed at ~0.55% per satellite.

**Quantitative use.** Because satellite intensity is proportional
to $^{13}$C abundance, integrating satellites measures isotopic
enrichment without a $^{13}$C detector — the basis of *in vivo*
$^{13}$C NMR metabolic flux analysis (§10): infusing
[1-¹³C]glucose gives alanine C2 satellites whose intensity relative
to the natural-abundance background quantifies the fraction of
pyruvate derived from the labeled substrate. The same arithmetic
underlies $^{15}$N and $^{19}$F satellite studies — abundances
0.37% and 100% respectively, which is why $^{19}$F satellites are
ubiquitous and large, and why fluorinated impurities are so
conspicuous in proton spectra.

## 6. Relaxation

### 6.1 Spin–lattice relaxation ($T_1$)

$T_1$ describes the return of longitudinal magnetization to
equilibrium. Mechanisms include:

- **Dipole–dipole relaxation**: fluctuating local fields from
  neighboring magnetic moments; dominant for protons in large
  molecules; rate $1/T_1^{DD} \propto \gamma_i^2\gamma_j^2
  \langle r^{-6}\rangle \tau_c$ where $\tau_c$ is the correlation
  time.
- **Chemical shift anisotropy (CSA)**: modulation of the chemical
  shift tensor by molecular tumbling; dominant for $^{13}$C, $^{15}$N
  at high fields.
- **Quadrupolar relaxation**: for $I > 1/2$ nuclei; very efficient,
  often giving broad lines.
- **Scalar relaxation**: coupling to a nucleus undergoing fast
  chemical exchange.

The spectral density function $J(\omega)$ determines which
mechanism dominates at a given field and correlation time; the
extreme-narrowing limit ($\omega_0\tau_c \ll 1$) gives
$T_1 \approx T_2$, while slow tumbling ($\omega_0\tau_c \gg 1$)
gives $T_2 \ll T_1$.

### 6.2 Spin–spin relaxation ($T_2$)

$T_2$ includes all $T_1$ mechanisms plus dephasing from static field
inhomogeneities and unresolved couplings. In liquids, $T_2$ is
limited by molecular tumbling and exchange; in solids, dipolar
couplings give very short $T_2$ ($\sim \mu\mathrm{s}$), requiring
magic-angle spinning (MAS) to average them.

$T_2$ determines the natural linewidth: the Lorentzian line has
FWHM $\Delta\nu_{1/2} = 1/(\pi T_2)$ Hz.

### 6.3 Linewidth and relaxation — worked example

**Homogeneous linewidth.** A small molecule in solution with
$T_2 = 1.0\,$s gives a Lorentzian FWHM
$\Delta\nu_{1/2} = 1/(\pi\times1.0) = 0.32\,$Hz. At 400 MHz this
corresponds to $0.32/400 = 0.8\times10^{-3}\,$ppm — far narrower
than typical digitized resolution, so most solution spectra are
*inhomogeneity-limited*, not $T_2$-limited.

**Observed decay ($T_2^*$).** The measured FID decay time combines
intrinsic relaxation with static field inhomogeneity:

$$\frac{1}{T_2^*} \approx \frac{1}{T_2} + \frac{\gamma\,\Delta B_{rms}}{2}$$

(order-of-magnitude; the exact coefficient depends on the lineshape
of the field distribution). If shimming leaves a residual field spread
$\Delta B_{rms} = 1\,\mu\mathrm{T}$ over the sample, then for $^{1}$H
($\gamma/2\pi = 42.58\,$MHz/T) the inhomogeneous contribution is
$\gamma\Delta B/(2\pi) = 42.58\times10^6\times10^{-6}/2 \approx 21\,$Hz
FWHM — vastly larger than the 0.3 Hz homogeneous width. This is why
even "routine" spectra show ~1 Hz lines: they are dominated by
$B_0$ homogeneity, not molecular relaxation. Excellent shimming
reduces $\Delta B_{rms}$ to ~$10^{-8}$ T, recovering sub-Hz lines.

**$T_1$ and quantitative integrals.** Because integrals depend on
total magnetization, quantitative $^{13}$C or $^{15}$N spectra
require relaxation delays $\ge 5T_1$ between scans; protons typically
have $T_1 \approx 1$–$5\,$s in small molecules (longer for dilute or
low-$\gamma$ nuclei, up to tens of seconds for quaternary carbons),
which sets the minimum acquisition time for quantitative work.

### 6.4 Worked example — relaxation delays, Ernst angle, and recovery curves

**Recovery curve.** After a 90° pulse, longitudinal magnetization
recovers as

$$M_z(t) = M_0\bigl(1 - e^{-t/T_1}\bigr).$$

For a quaternary $^{13}$C with $T_1 = 3.0\,$s: after a recycle delay
of 5 s the recovered fraction is $1 - e^{-5/3} = 1 - 0.189 = 0.81$
— only 81% of equilibrium magnetization, so the signal would be
systematically ~19% low. The $\ge 5T_1$ rule (§6.3) demands
$\ge 15\,$s delay for full recovery — which is why routine
quantitative $^{13}$C spectra of small molecules take 30–60 min.

**Ernst angle for fast recycling.** When $T_1$ is long and time is
short, the optimum is a *smaller* flip angle with shorter delay.
With $TR = 3\,$s and $T_1 = 3\,$s:

$$\cos\theta_{opt} = e^{-TR/T_1} = e^{-1} = 0.368
  \;\Rightarrow\; \theta_{opt} \approx 68°.$$

A 68° pulse gives more signal per unit time than a 90° pulse at
this TR, because the magnetization is not fully saturated between
scans. This is the quantitative basis of "fast-recycling" $^{13}$C
and $^{15}$N experiments (e.g., in protein NMR where $T_1$ values
of 1–2 s would otherwise dominate experiment time).

**$T_2$ vs $T_1$ diagnostic.** For a small molecule in solution,
$T_2 \approx T_1$ (extreme narrowing); for a protein or viscous
sample $T_2 \ll T_1$ because slow tumbling makes $\omega_0\tau_c$
non-negligible and the dipolar/CSA spectral densities become
frequency-dependent. A measured $T_2/T_1$ ratio far below unity is
the spectroscopic signature of a macromolecule or a slow-exchange
system — and it directly determines whether the spectrum can be
acquired quickly (short $T_2$ needs short acquisition windows and
gives broad lines).

### 6.5 Worked example — two-site chemical exchange and the coalescence criterion

When a nucleus hops between two environments A and B with
frequency separation $\Delta\nu$ (in Hz) and exchange rate
$k_{ex}$ (the sum of the forward and reverse rates), the lineshape
evolves through three regimes:

- **Slow exchange** ($k_{ex} \ll \pi\Delta\nu$): two separate
  resonances; each is lifetime-broadened by roughly $k_{ex}/\pi$
  in Hz (order-of-magnitude; the exact prefactor depends on site
  populations).
- **Intermediate exchange** ($k_{ex} \approx \pi\Delta\nu$): the
  two peaks merge and broaden maximally.
- **Fast exchange** ($k_{ex} \gg \pi\Delta\nu$): a single
  resonance at the population-weighted mean shift.

The coalescence point — the classic textbook criterion — occurs
at

$$k_{ex} = \frac{\pi\,\Delta\nu}{\sqrt{2}}$$

for two equally populated sites. Worked example: a proton
resonance pair separated by $\Delta\delta = 0.50\ \mathrm{ppm}$ on
a 400 MHz spectrometer has $\Delta\nu = 0.50\times400 = 200\ $
Hz (the ppm scale makes $\Delta\nu$ field-dependent, which is why
the same exchange process looks slow at 400 MHz and fast at
900 MHz — a 2.25× change in apparent regime). The coalescence
rate is then

$$k_{coalescence} = \frac{\pi(200)}{\sqrt{2}} \approx 444\
  \mathrm{s^{-1}}.$$

A process exchanging at $k_{ex} = 10^4\ \mathrm{s^{-1}}$ is deep
in the fast regime and gives one sharp averaged peak; at
$k_{ex} = 50\ \mathrm{s^{-1}}$ it is slow and gives two peaks each
broadened by ~$k_{ex}/\pi \approx 16$ Hz — easily distinguished
from the intrinsic linewidth. Between them ($k_{ex} \sim 10^2$–
$10^3$ s⁻¹) the spectrum becomes broad and nearly featureless,
the classic signature of intermediate exchange that analysts
mistake for a "missing" peak.

**Classic examples.** (i) Amide cis/trans isomerization about
peptide bonds ($k_{ex} \sim 10^{-1}$–$10^1\ \mathrm{s^{-1}}$)
gives separate minor-rotamer peaks — the basis of detecting
proline isomers and strained peptide bonds. (ii) Hydroxyl and
amine protons exchanging with water ($k_{ex} \gg 10^3\
\mathrm{s^{-1}}$) give a single averaged resonance whose position
depends on pH and temperature — exactly the concentration-
dependent OH behavior noted in §4.3. (iii) Ligand exchange in
organometallic complexes is measured quantitatively by this
effect: measuring the coalescence temperature across several
fields extracts $\Delta H^\ddagger$ and $\Delta S^\ddagger$ for
the exchange (Eyring analysis, cf. D010/D046).

## 7. The NMR experiment — pulse-acquire FT-NMR

### 7.1 Pulse excitation

A short RF pulse of duration $\tau_p$ and amplitude $B_1$ rotates the
magnetization about the $x'$ axis (in the rotating frame) by the
flip angle

$$\theta = \gamma B_1 \tau_p.$$

A $90^\circ$ pulse ($\theta = \pi/2$) converts longitudinal
magnetization into transverse magnetization, which then precesses
in the transverse plane and induces a voltage in the receiver coil
(the FID). The Fourier transform of the FID gives the spectrum:

$$S(\omega) = \int_0^\infty s(t)e^{-i\omega t}dt.$$

### 7.2 Signal averaging and sensitivity

The signal-to-noise ratio improves as $\sqrt{N}$ for $N$ accumulated
scans; sensitivity also scales with $B_0^{3/2}$ for fixed linewidth
(because population difference ∝ $B_0$ and precession frequency ∝
$B_0$). This is why modern NMR spectrometers operate at 400–1000 MHz
for $^{1}$H (i.e., $B_0$ = 9.4–23.5 T).

### 7.3 Phase cycling and artifact suppression

Phase cycling (cycling the phase of excitation and receiver
reference) is used to cancel artifacts: DC offsets, quadrature
detection images, and unwanted coherence pathways. The simplest
example is the 4-step cycle that adds/subtracts FIDs to suppress
the image peak.

### 7.4 Sensitivity, SNR, and resolution — quantitative estimates

**Signal-to-noise scaling.** For a fixed sample and probe,

$$\mathrm{SNR} \propto \gamma^{3/2}\,B_0^{3/2}\,
  \sqrt{N_s\,t_{acq}}$$

where $N_s$ is the number of scans and $t_{acq}$ the acquisition
time per scan (the $\gamma^{3/2}$ factor combines the Boltzmann
polarization ∝ $\gamma$ with the detected frequency ∝ $\gamma$;
the $B_0^{3/2}$ combines polarization ∝ $B_0$ and frequency ∝
$B_0$). Two consequences: (i) doubling field from 9.4 T to 18.8 T
buys a factor $2^{3/2} \approx 2.8$ in SNR *per unit time*; (ii)
improving sensitivity by 4× is equivalent to 16× longer acquisition.
This is the quantitative basis for the "sensitivity per unit time"
figures quoted for cryoprobes and for why $^{13}$C (γ 4× smaller
than $^{1}$H) is intrinsically ~8–10× less sensitive per nucleus.

**Ernst angle.** For repeated scans with recycle delay $TR$ and
relaxation $T_1$, the optimum flip angle is
$\cos\theta_{opt} = e^{-TR/T_1}$; for $TR \ll T_1$ this approaches
small angles (many scans, partial excitation), for $TR \ge 5T_1$
the optimum is 90°. This underlies fast-recycling quantitative
$^{13}$C experiments using small flip angles.

**Frequency resolution.** The digital frequency resolution is set
by the acquisition time: $\Delta\nu_{dig} = 1/t_{acq}$ Hz
(e.g., $t_{acq} = 4\,$s → $\Delta\nu = 0.25\,$Hz, i.e.,
0.25/400×10⁶ ≈ 0.6 ppb at 400 MHz). Zero-filling interpolates the
spectrum
but does not add information; apodization (e.g., exponential
multiplication $e^{-t/T_a}$) trades resolution for SNR by broadening
lines. Matching $T_a \approx T_2^*$ maximizes SNR per unit time.

**Worked SNR check.** A 10 mM sample giving SNR = 100 in 1 scan at
400 MHz would give SNR = 100×$\sqrt{16}$ = 400 in 16 scans, or
equivalently detect a 40× more dilute sample (0.25 mM) in the same
total time — the basis of the $\sqrt{N}$ averaging rule.

### 7.5 Worked example — planning an acquisition for a target SNR

Suppose a 5 mM sample gives SNR = 50 per scan at 400 MHz with a
4 s acquisition window. The goal is SNR = 200 for a publication
spectrum. Since $\mathrm{SNR} \propto \sqrt{N_s}$ at fixed
$\Delta\nu_{dig}$:

$$N_s = \left(\frac{200}{50}\right)^2 = 16\ \text{scans},$$

giving 64 s total acquisition. Alternatively, keeping $N_s = 4$
scans but lengthening $t_{acq}$ by 4× to 16 s gives the same SNR
improvement *and* halves the digital linewidth
($\Delta\nu = 1/16 = 0.0625\,$Hz vs 0.25 Hz) — the better choice
when resolution matters, provided $T_2^*$ is long enough that the
FID actually persists for 16 s (i.e., $T_2^* \gtrsim 5$ s, typical
of sharp small-molecule lines but not of broad protein resonances).

This illustrates the two independent "knobs": $N_s$ buys SNR only
as $\sqrt{N_s}$ (16× more scans = 4× SNR = 16× time), while
$t_{acq}$ buys SNR *and* resolution linearly until the FID decays.
Experiment time is therefore budgeted by first choosing
$t_{acq} \approx 3$–$5\,T_2^*$, then adding scans for the remaining
SNR deficit — the standard acquisition-planning workflow.

## 8. Multidimensional NMR

### 8.1 General formalism

A 2D experiment correlates two frequency dimensions $\omega_1$ and
$\omega_2$. The pulse sequence is

$$90^\circ_x - t_1 - \text{mixing} - t_2 - \text{acquire}$$

where $t_1$ is incremented systematically and $t_2$ is the direct
acquisition time. For each $t_1$, an FID is acquired; the data matrix
$s(t_1, t_2)$ is Fourier-transformed in both dimensions to give
$S(\omega_1, \omega_2)$.

### 8.2 Key 2D experiments

- **COSY** (correlation spectroscopy): scalar $J$-couplings give
  cross-peaks between coupled spins; establishes $H$–$H$ connectivity.
- **TOCSY** (total correlation spectroscopy): magnetization is
  transferred along chains of coupled spins; identifies spin systems
  (e.g., entire side chains of amino acids).
- **NOESY** (nuclear Overhauser effect spectroscopy): cross-relaxation
  between spins close in space ($\lesssim 5\,\text{Å}$) gives
  distance constraints; the basis of protein structure determination.
  The NOE cross-peak intensity is proportional to $r^{-6}$.
- **HSQC/HMQC** (heteronuclear single-quantum correlation):
  one-bond $^{1}$H–$^{13}$C or $^{1}$H–$^{15}$N correlations;
  dramatically improves sensitivity by detecting the abundant
  nucleus while encoding the rare nucleus.
- **HMBC** (heteronuclear multiple-bond correlation): long-range
  $^{1}$H–$^{13}$C couplings ($^2$–$^4$ bonds) give connectivity
  across heteroatoms.
- **ROESY**: rotating-frame NOE, useful for small molecules where
  NOESY cross-peaks are near zero.

### 8.3 Three-dimensional and higher experiments

3D and 4D experiments (e.g., 3D NOESY-HSQC) spread resonances
across three or four dimensions, essential for proteins >10 kDa
where 2D spectra are overcrowded. The dimensionality $n$ of the
experiment determines the number of time increments required;
sensitivity decreases as $n$ increases because each increment is a
separate acquisition.

### 8.4 Quantitative NOE — derivation and distance calculation

The NOE arises from cross-relaxation between dipolar-coupled spins.
For two spins $i$ and $j$ separated by distance $r_{ij}$, the
cross-relaxation rate in the extreme-narrowing limit is

$$\sigma_{ij} \propto \frac{\gamma_i^2\gamma_j^2\hbar^2}{r_{ij}^6}
  \cdot J(\omega_{ij})$$

i.e., the interaction is dominated by the $r^{-6}$ dependence. The
NOESY cross-peak volume $V_{ij}$ is proportional to $\sigma_{ij}$,
so distances are extracted as

$$r_{ij} = r_{ref}\left(\frac{V_{ref}}{V_{ij}}\right)^{1/6},$$

where $r_{ref}$ and $V_{ref}$ come from a calibration (a known
NOE in the same molecule, or a reference protein). The sixth-root
dependence makes NOE a *short-range* constraint: it is sensitive
to $r \lesssim 5\,$Å and essentially blind beyond ~8 Å.

**Worked distance example.** Suppose two methyl/methine protons
show a cross-peak volume twice that of a calibration pair at
$r_{ref} = 2.5\,$Å. Then
$r = 2.5\times(1/2)^{1/6} = 2.5\times0.891 = 2.23\,$Å — a modest
change in volume corresponds to a modest distance change. Conversely
a peak 16× weaker implies $r = 2.5\times16^{1/6} = 2.5\times1.59 =
4.0\,$Å. This steep scaling is why NOESY is excellent for
through-space contacts in folded proteins but provides only upper
bounds (~5 Å) rather than precise distances for flexible loops.

**Sign of the NOE.** For small molecules ($\omega_0\tau_c \ll 1$,
fast tumbling), the homonuclear NOE is positive but small
($\eta \sim +0.5\%$ per contact for 400 MHz); for large proteins
(slow tumbling), $\sigma_{ij}$ changes sign and NOEs become large
and negative (~−10 to −20%), which is why NOESY works so well for
proteins and ROESY is preferred for small molecules where the
homonuclear NOE nearly vanishes (the rotating-frame variant keeps
the cross-relaxation positive).

### 8.5 Structure elucidation — worked example from 1D/2D data

**Unknown:** C₄H₈O₂ (MW 88), candidate ethyl acetate vs
1,4-dioxane vs hydroxyethyl methyl ether etc.

*Step 1 — formula and unsaturation.* DBE = (2·4+2−8)/2 = 0:
no unsaturation; consistent with an ester (C=O counts one DBE!):
C₄H₈O₂ has DBE = (8+2−8)/2 = 1 — recompute: DBE = (2C+2+N−H−X)/2
= (8+2−8)/2 = 1. One degree of unsaturation → a carbonyl (ester or
acid), not a cyclic ether.

*Step 2 — ¹H NMR (CDCl₃, 400 MHz).*
- δ 4.12 (q, 2H, J = 7.1 Hz) — O–CH₂ coupled to a CH₃.
- δ 2.05 (s, 3H) — isolated acetyl CH₃ (no coupling → not adjacent
to CH₂).
- δ 1.26 (t, 3H, J = 7.1 Hz) — terminal CH₃ coupled to the quartet.
Integration 3:2:3 = ethyl ester pattern CH₃–C(=O)–O–CH₂–CH₃.

*Step 3 — ¹³C NMR.* Four signals (as expected for C₄):
δ 170.8 (C=O), δ 60.3 (O–CH₂), δ 20.9 (CO–CH₃), δ 14.2 (CH₃) —
matches ethyl acetate exactly.

*Step 4 — confirmation.* IR: strong C=O at ~1740 cm⁻¹ (ester, not
acid which would show broad O–H 2500–3300 cm⁻¹). MS: M⁺· at $m/z =
88$ (weak), base peak $m/z = 43$ (CH₃CO⁺) and $m/z = 61$
(CH₃COOH₂⁺, the diagnostic [M−27]⁺ rearrangement of ethyl esters).

*Conclusion:* ethyl acetate, CH₃COOCH₂CH₃. The case shows how
chemical shift (δ ~4.1 for OCH₂ vs ~3.5 for NCH₂), multiplicity
(q/t pair, J = 7 Hz), integration, ¹³C count, and the MS base peak
converge on a unique structure — no 2D experiment was needed for
this molecule, but for >C₆ frameworks COSY/HSQC/HMBC would be
essential.

### 8.6 Case study — elucidating an unknown ester from 1D/2D data (C₅H₁₀O₂)

A more demanding exercise than §8.5: the formula C₅H₁₀O₂ has DBE =
(2·5+2−10)/2 = 1, so one carbonyl. Candidates include methyl
butanoate, ethyl propanoate, isopropyl acetate, and
tert-butyl acetate — all esters, all with the same formula.

*Simulated ¹H NMR (CDCl₃, 400 MHz):*

- δ 3.66 (s, 3H) — isolated OCH₃, no vicinal H → a methyl ester
  (COOCH₃), not an ethyl or isopropyl ester.
- δ 2.30 (t, 2H, J = 7.3 Hz) — α-CH₂ adjacent to the carbonyl.
- δ 1.62 (m, 2H) — β-CH₂.
- δ 0.95 (t, 3H, J = 7.4 Hz) — terminal CH₃ coupled to the 1.62
  multiplet.
- Integration 3:2:2:3 = OCH₃ : α-CH₂ : β-CH₂ : γ-CH₃.

*COSY:* cross-peaks 2.30↔1.62↔0.95 chain the three aliphatic
protons; the OMe singlet is isolated. This is an *unbranched*
butyl chain attached to the carbonyl: CH₃–CH₂–CH₂–C(=O)–.

*HSQC (¹H→¹³C, one-bond):*

| ¹H δ | ¹³C δ | assignment |
|------|-------|------------|
| 3.66 | 51.4 | O–CH₃ |
| 2.30 | 33.8 | α-CH₂ |
| 1.62 | 18.4 | β-CH₂ |
| 0.95 | 13.7 | γ-CH₃ |

*¹³C/DEPT:* five signals total; the fifth is δ 173.5 (C=O,
quaternary — DEPT shows it absent in CH/CH₂/CH₃ subspectra).

*HMBC (²–⁴ bond ¹H–¹³C correlations):*

- OMe (3.66) → C=O (173.5): 2-bond correlation across
  CH₃–O–C(=O), confirming the methyl-ester connectivity.
- α-CH₂ (2.30) → C=O (173.5): 2-bond correlation on the
  acyl side.
- α-CH₂ (2.30) → β-CH₂ (18.4) and β-CH₂ (1.62) → α-CH₂ (33.8):
  2-bond chain connectivity.
- β-CH₂ (1.62) → γ-CH₃ (13.7): 2-bond.

*Conclusion:* methyl butanoate, CH₃CH₂CH₂C(=O)OCH₃. Each candidate
isomer is excluded by specific evidence: ethyl propanoate would
show a quartet/triplet ethoxy pattern instead of the OMe singlet;
isopropyl acetate would show a septet + doublet (CH(CH₃)₂); and
tert-butyl acetate would show a 9H singlet near δ 1.45 with no
coupling chain. The HMBC correlation OMe→C=O is the decisive
piece — it fixes the ester connectivity that ¹H data alone leave
ambiguous (an acyl side chain vs an ether could both give a 3H
singlet near 3.6).

This is the standard workflow for any molecule in the C₅–C₁₅
range: ¹H gives the proton skeleton and coupling network, HSQC
anchors each proton to its carbon, HMBC stitches the carbon
skeleton across heteroatoms, and DEPT counts the carbons by
hybridization. When all four agree, the structure is essentially
proven without crystallography.

### 8.7 Case study — NOESY cross-peaks decide relative configuration

**Problem:** a 3-substituted cyclohexanol, C₇H₁₄O, has two
diastereomers — the substituent and OH cis or trans on adjacent
stereocenters. J-couplings alone cannot distinguish them because
the Karplus relation gives similar values for axial/equatorial
arrangements in both diastereomers; through-space proximity is
needed.

*Setup.* In the trans isomer (diequatorial or diaxial OH/R
arrangement depending on conformation), the methine proton at C3
and the carbinol proton at C2 are on *opposite faces* of the ring
(anti relationship, ~2.5 Å through space only if diaxial). In the
cis isomer, both substituents can occupy adjacent axial/equatorial
positions on the *same face*, placing the two methine protons
within ~2.5–3.0 Å — inside the NOE range.

*Experiment.* A NOESY/ROESY experiment (ROESY preferred for a
small molecule in the fast-tumbling regime, §8.4) is acquired with
a mixing time of ~300 ms.

*Result:* a clear cross-peak between the C2-H resonance (δ ~3.9,
attached to carbon bearing OH) and the C3-H resonance (δ ~2.2,
attached to the substituent-bearing carbon). Cross-peak volume
corresponds, via the $r^{-6}$ calibration of §8.4, to
$r \approx 2.5$–$3.0\,$Å — too close for trans-diaxial (which would
be ~3.8–4.0 Å, giving a peak near the noise floor) and perfectly
consistent with the cis-1,2 arrangement where both protons are on
the same face.

*Conclusion:* the cis diastereomer is assigned. The complementary
check is the *absence* of a strong cross-peak between either
methine proton and the axial protons on the opposite ring face —
which would appear if the substituents were trans and both axial.

This is the general logic of NOE-based stereochemistry: J-couplings
report *dihedral angles* (through bonds), NOEs report *distances*
(through space), and the two together — often with a computed
conformational ensemble — assign relative (and, with chiral
auxiliaries or anomalous methods, absolute) configuration far more
reliably than either alone. For flexible molecules the NOE is
Boltzmann-averaged over conformers, so quantitative interpretation
requires a conformational search (cf. D046, D048).

## 9. Solid-state NMR

In solids, dipolar couplings and chemical-shift anisotropy are not
averaged by rapid tumbling, giving broad, featureless spectra.
Techniques to recover resolution include:

- **Magic-angle spinning (MAS)**: rapid mechanical rotation of the
  sample at the magic angle $\theta_m = 54.74^\circ$ (where
  $3\cos^2\theta_m - 1 = 0$) averages dipolar and CSA interactions
  to first order. Spinning speeds of 10–100 kHz are routine;
  sidebands appear at multiples of the spinning frequency.
- **Cross-polarization (CP)**: transfers magnetization from abundant
  $^{1}$H to rare $^{13}$C or $^{15}$N, enhancing sensitivity.
- **High-power decoupling**: removes $^{1}$H–$^{13}$C dipolar
  couplings during $^{13}$C acquisition.

Solid-state NMR is used for pharmaceuticals (polymorphs, amorphous
forms), materials (zeolites, MOFs, battery electrodes), and membrane
proteins.

### 9.1 Worked example — required MAS spinning speed

In a rigid solid, dipolar couplings to protons broaden $^{13}$C
lines by tens of kHz. The anisotropic part of the chemical-shift
tensor is characterized by its span $\Delta\sigma = \sigma_{zz} -
\frac12(\sigma_{xx}+\sigma_{yy})$, typically $\sim$100–200 ppm for
carbonyl and aromatic carbons. At $B_0 = 9.4\,$T ($^{13}$C
frequency 100.6 MHz), a CSA span of 120 ppm corresponds to a
frequency width

$$\Delta\nu_{CSA} \approx \Delta\sigma \times \nu_0
  = 120\times10^{-6}\times100.6\times10^6 \approx 12\,\mathrm{kHz}.$$

Magic-angle spinning must exceed this interaction frequency for
first-order averaging; in practice spinning at 15–25 kHz is
routine, with the residual anisotropy appearing as spinning
sidebands spaced at the spinning frequency $\nu_{rot}$ (e.g.,
peaks at $\nu_0 \pm n\nu_{rot}$). At 600 MHz $^{1}$H (14.1 T),
$^{13}$C frequency is 150.9 MHz and the same CSA span gives
~18 kHz — illustrating why higher fields demand faster MAS
(100+ kHz probes exist for this reason). For comparison, $^{1}$H
dipolar broadening in rigid organic solids is ~50–100 kHz,
requiring either very fast MAS (>60 kHz) or heteronuclear
decoupling schemes.

### 9.2 Case study — ¹³C CPMAS of a polymer blend

**Problem:** a polymer blend of polystyrene (PS) and
poly(methyl methacrylate) (PMMA) is suspected of phase separation;
the question is whether the two components are mixed at the
molecular level or segregated into domains.

*Sample:* ~50 mg of blend, packed into a 4 mm ZrO₂ rotor, spun at
12.5 kHz, ¹³C CPMAS experiment at 9.4 T (100.6 MHz ¹³C).

*Observed spectrum:* sharp CPMAS peaks at (representative values,
verify against literature for the specific tacticity):

- δ ~145.5 (quaternary aromatic C–C of PS)
- δ ~128.2, ~125.6 (aromatic CH of PS)
- δ ~40.5 (aliphatic backbone CH₂ of PS)
- δ ~54.5 (OCH₃ of PMMA)
- δ ~176–178 (ester C=O of PMMA)
- δ ~54.0 (quaternary backbone C of PMMA)
- δ ~44–46 (backbone CH₂ of PMMA)

*Interpretation:* every expected resonance from *both* polymers is
present, and — critically — the PS aromatic peaks are at their
*solution-like* isotropic shifts rather than showing the
broad CSA-broadened powder patterns that would appear if PS formed
a separate glassy phase. In a phase-separated blend the minority
domain's peaks typically broaden or split because of restricted
chain mobility and different local packing; the observed sharp,
well-resolved lines indicate both components retain high local
mobility → molecular-level mixing on the ~nm scale probed by the
local shift tensor.

*Quantitation:* integrating the quaternary peaks (PS aromatic
C–C vs PMMA quaternary C vs PMMA C=O) against a calibration of the
pure homopolymers gives the blend ratio (~50/50 within a few %);
¹³C CP-MAS integrals are only semi-quantitative without long
contact-time/recycle-delay optimization (same $T_1$ issues as §6),
so the result is reported as approximate unless a quantitative
protocol was used.

This example shows why SS-NMR is the method of choice for
*amorphous* materials — XRD (D089) would show only a halo for both
pure polymers and the blend, giving no compositional information;
SS-NMR distinguishes them chemically.

### 9.3 Worked example — CPMAS contact time and T₁ρ as a mobility probe

Cross-polarization does not transfer ¹H magnetization to ¹³C
instantaneously; the buildup follows the matched-spin dynamics
$M_{CP}(t) \approx M_0\bigl(1 - e^{-t/T_{CH}}\bigr)e^{-t/T_{1\rho}}$
to leading order, where $T_{CH}$ is the ¹H–¹³C polarization-
transfer time (set by the dipolar coupling, ~0.1–5 ms for directly
bonded pairs) and $T_{1\rho}$ is the ¹³C spin–lattice relaxation
in the spin-lock frame.

**Choosing the contact time.** Rigid carbons (aromatic rings,
carbonyls) have long $T_{CH}$ and long $T_{1\rho}$; mobile
side chains have short $T_{CH}$ and short $T_{1\rho}$. A contact
time that is too short under-polarizes rigid carbons; too long
lets mobile components decay away. For a polymer with typical
values $T_{CH} = 1$ ms and a distribution of $T_{1\rho}$ from
~1 ms (mobile CH₂) to ~20 ms (rigid backbone):

- At $t_{cp} = 0.5$ ms: the mobile component retains
  ~$e^{-0.5/1} \approx 0.61$ of its maximum while the rigid
  component is only ~40% polarized — mobile groups dominate.
- At $t_{cp} = 2$ ms: rigid components approach full
  polarization while mobile ones have decayed to ~$e^{-2}$ ≈ 13%
  of their peak — the spectrum becomes rigid-dominated.

Comparing spectra at 0.5, 1, 2, and 4 ms contact times therefore
separates components by *mobility*, not just chemistry — a
standard trick in polymer and materials SS-NMR.

**T₁ρ decay measurement.** After CP, a spin-lock field
$\omega_1/2\pi \approx 50$–$100$ kHz is applied on resonance and
the signal is recorded versus lock time $t_{lock}$:

$$M(t_{lock}) = M_0\,e^{-t_{lock}/T_{1\rho}}.$$

A single-exponential fit gives $T_{1\rho}$ per resolved carbon.
Because $T_{1\rho}$ is sensitive to motions near the spin-lock
frequency (~10⁴–10⁵ Hz — exactly the regime MAS cannot average),
it maps domain-scale dynamics: in a phase-separated polymer
blend, the rubbery domains show $T_{1\rho} \sim 1$–$5$ ms while
glassy domains show $T_{1\rho} > 10$ ms; in membrane proteins,
mobile loops give markedly shorter $T_{1\rho}$ than transmembrane
helices. A component showing non-exponential decay indicates a
distribution of correlation times — the signature of a dynamically
heterogeneous (e.g., partially disordered) region rather than a
single well-defined environment.

**Quantitative caveat.** CP-MAS integrals are only semi-
quantitative (as noted in §9.2) precisely because of these
contact-time and $T_{1\rho}$ effects; quantitative work requires
carefully matched contact times, recycle delays ≥5$T_1$, and
calibration against known mixtures — the same relaxation issues
as in solution (§6.3).

## 10. Other nuclei and specialized techniques

- **$^{13}$C NMR**: natural abundance 1.1%; requires long
  acquisition times or isotopic enrichment; chemical-shift range
  $0$–$220\,\mathrm{ppm}$; directly observes carbon skeleton.
- **$^{15}$N NMR**: natural abundance 0.37%; essential for protein
  backbone assignment; often requires isotopic labeling.
- **$^{19}$F NMR**: 100% abundance, high sensitivity; used for
  organofluorine chemistry and as a reporter in drug discovery.
- **$^{31}$P NMR**: 100% abundance; used for nucleic acids,
  phospholipids, and organophosphorus compounds.
- **$^{2}$H (deuterium) NMR**: quadrupolar nucleus ($I=1$); used for
  dynamics and isotope labeling studies.
- **$^{17}$O NMR**: quadrupolar ($I=5/2$); low natural abundance;
  used for mechanism studies via isotope effects.
- **Para-hydrogen induced polarization (PHIP)**: hyperpolarization
  technique that can enhance NMR signals by 10⁴–10⁵; used for
  mechanistic studies and metabolic imaging.
- **Dynamic nuclear polarization (DNP)**: transfers electron
  polarization to nuclei, enhancing sensitivity by 10–100×; enables
  SS-NMR of surfaces and materials at low temperatures.

### 10.1 Worked example — ³¹P NMR speciation of phosphate in a biological extract

**Why ³¹P?** Phosphorus has 100% NMR-active $^{31}$P ($I = 1/2$), a
wide chemical-shift range (~0–30 ppm for phosphates, much wider for
phosphonates and P(V) species), and — crucially — *each phosphorus
environment gives a separate resonance*. A mixture of phosphate
species that would give a single overlapping peak in ¹H NMR
(phosphate protons exchange rapidly and are invisible anyway) is
fully resolved in ³¹P.

**Experiment.** Cell extract in D₂O, 162 MHz ³¹P (9.4 T), proton
decoupling on. Spectrum shows three resonances:

- δ ~3.0 ppm — inorganic phosphate (Pi, HPO₄²⁻/H₂PO₄⁻ equilibrium;
  the shift is pH-dependent, moving ~0.5 ppm per pH unit near
  neutrality).
- δ ~16.5 ppm — phosphocreatine (PCr).
- δ ~5.5 ppm — ATP γ-phosphate (the α and β phosphates overlap
  near δ ~10–11 ppm; γ is most downfield).

**Quantitation.** Integrating against an added phosphate standard
of known concentration gives concentrations directly — ³¹P NMR is
one of the few quantitative assays for high-energy phosphates
because the 100% abundance and short $T_1$ of ³¹P give clean,
quantitative spectra in minutes (no NOE needed, minimal
NOE enhancement for ³¹P–¹H at these fields). This is the basis of
*in vivo* and *ex vivo* ³¹P MRS of muscle energetics (PCr/ATP ratio
as a measure of cellular energy status) — the same nucleus, same
physics, different spatial encoding.

**Chemical-shift interpretation.** The ~13 ppm separation between
PCr and Pi reflects the different P–O bond environments: PCr's
phosphoramidate (N–P) bond deshields phosphorus relative to the
P–O– of free phosphate. The ATP triplet structure (three distinct
phosphate environments coupled through O–P–O–P pathways) is resolved
at high field — each phosphorus couples to its neighbors with
$^2J_{PP} \approx 4$–$8\,$Hz, giving doublets of doublets that
fingerprint the triphosphate chain unambiguously.

### 10.2 Worked example — amide protection factors and the EX1/EX2 regimes

The exchange rate of a backbone amide proton reports directly on
its structural environment. The *intrinsic* rate for an exposed
amide at pH 7, 298 K follows the acid/base-catalyzed law

$$k_{int} = k_H[H^+] + k_{OH}[OH^-] + k_{H_2O},$$

typically $k_{int} \approx 10$–$60\ \mathrm{s^{-1}}$ for surface
amides (strongly pH-dependent; near neutral pH the base-catalyzed
term dominates, which is why exchange is fastest at high pH).

**Protection factors.** In a folded protein the observed rate is

$$PF = \frac{k_{int}}{k_{obs}},$$

with $PF \approx 10^2$ for flexible surface loops, $10^3$–$10^4$
for secondary-structure elements, and $>10^5$–$10^6$ for buried
core amides whose H-bonds must break first. A peptide with
$k_{obs} = 0.02\ \mathrm{s^{-1}}$ versus $k_{int} = 20\
\mathrm{s^{-1}}$ has $PF = 10^3$ and exchange half-life
$\ln 2/k_{obs} \approx 35$ s — measurable on a minutes timescale.

**EX1 vs EX2.** Two kinetic schemes compete. In EX2 (opening/
closing fast relative to exchange), the observed rate reports the
*equilibrium* opening penalty and $PF$ is effectively
thermodynamic. In EX1 (slow opening), exchange outruns refolding,
so $k_{obs} \approx k_{open}$ and the measurement reports
*dynamics*, not stability. The distinction matters for HDX-MS
interpretation (cf. D086 §10.6): EX2 gives a cleaner structural
readout; EX1 reports the opening rate constant directly. A built-
in check is the isotope effect: the intrinsic exchange rate has
$k_H/k_D \approx 2$–$3$, so an observed isotope effect near unity
signals rate-limiting conformational opening rather than chemical
exchange.

## 11. Quantitative NMR (qNMR)

Because the NMR signal is directly proportional to the number of
nuclei (unlike many spectroscopies), NMR can be used for absolute
quantitation without calibration curves. An internal standard of
known purity and concentration is added; the ratio of integrals gives
the concentration:

$$c_{analyte} = c_{std}\,\frac{I_{analyte}}{I_{std}}
  \cdot\frac{N_{std}}{N_{analyte}}$$

where $I$ is the integrated signal and $N$ the number of equivalent
nuclei. qNMR is used for assay of pharmaceuticals, determination of
water content, and certification of reference materials.

### 11.1 Worked example — qNMR purity assay of caffeine

**Principle.** The NMR integral is proportional to the *number of
nuclei* contributing to that resonance, so comparing an analyte
peak to an internal standard of known mass gives an absolute mole
ratio — no calibration curve and no reference standard of the
analyte needed.

**Setup.** 10.00 mg of a caffeine sample (claimed ≥98% pure,
MW = 194.19 Da) is dissolved in DMSO-d₆ with 5.00 mg of maleic
acid (MW = 116.07 Da) as internal standard in a 10 mL volumetric
flask. Maleic acid has two equivalent vinylic protons at
δ ≈ 6.3 ppm; caffeine's H-8 proton appears as a singlet at
delta ≈ 7.9 ppm (representative shifts; verify against the
literature for the specific solvent).

**Measurement.** Baseline-corrected integrals (same relaxation
delay, same number of scans for both):
$I_{caffeine} = 0.452$, $I_{maleic} = 1.000$ (normalized).

**Calculation.** The mole ratio follows directly:

$$\frac{n_{caf}}{n_{maleic}} = \frac{I_{caf}}{I_{maleic}}
  \cdot\frac{N_{maleic}}{N_{caf}}
  = 0.452 \times \frac{2}{1} = 0.904.$$

Moles of maleic acid: $5.00\,\mathrm{mg}/116.07\,
\mathrm{g\,mol^{-1}} = 4.307\times10^{-5}\,$mol.
Moles of caffeine: $0.904 \times 4.307\times10^{-5}
= 3.893\times10^{-5}\,$mol → mass =
$3.893\times10^{-5} \times 194.19 = 7.560\,$mg.

**Purity:** $7.560/10.00 = 75.6\%$ — the sample fails its ≥98%
specification, and qNMR reports this *without* needing a caffeine
reference standard.

**Why this works where other assays fail.** The result is
independent of: (i) recovery losses during sample prep (both
species are in the same solution); (ii) instrument response
calibration (same nucleus, same experiment); (iii) the analyte's
own purity (which is what's being measured). The main sources of
error are: incomplete relaxation between scans (use $\ge 5T_1$
delay — the maleic acid vinyl protons and caffeine protons have
different $T_1$ values, so verify with inversion-recovery if
accuracy <1% is required), integration baseline errors, and
impurities that overlap the chosen analytical peaks (choose
non-overlapping, well-separated resonances — here the 7.9 ppm
singlet and 6.3 ppm doublet are clean).

qNMR is now a compendial method for assay of drugs, essential-oil
components, and reference-standard certification precisely because
its accuracy (typically ±0.5–1%) rivals titrimetry while requiring
no analyte-specific standard.

### 11.2 Worked example — diffusion coefficients from a DOSY experiment

The pulsed-field-gradient (Stejskal–Tanner) experiment measures
molecular diffusion directly. Two gradient pulses of duration
$\delta$ separated by $\Delta$ encode position as phase; the
signal attenuation is

$$S(g) = S_0 \exp\!\left[-\gamma^2 g^2 \delta^2
  \left(\Delta - \frac{\delta}{3}\right) D\right],$$

where $g$ is the gradient amplitude, $\gamma$ the gyromagnetic
ratio, and $D$ the diffusion coefficient. Plotting $\ln(S/S_0)$
versus $\gamma^2 g^2 \delta^2 (\Delta - \delta/3)$ gives a straight
line of slope $-D$.

**Worked calculation.** For $^{1}$H at 298 K in D₂O, take
$\delta = 2$ ms, $\Delta = 100$ ms, $g = 0.20$ T m⁻¹ (20 G cm⁻¹;
1 G cm⁻¹ = 0.01 T m⁻¹), $\gamma = 2.675\times10^{8}$
rad s⁻¹ T⁻¹:

$$\gamma^2 g^2 \delta^2 \left(\Delta - \tfrac{\delta}{3}\right)
  = (2.675\times10^{8})^2 (0.20)^2 (0.002)^2 (0.0987)
  \approx 1.13\times10^{9}\ \mathrm{s\,m^{-2}}.$$

For a small molecule with $D = 1.0\times10^{-9}\ \mathrm{m^2\,s^{-1}}$
(the D₂O value at 298 K is ~2.3×10⁻⁹ for HDO but ~1×10⁻⁹ for
typical organics — order-of-magnitude): the exponent is ~1.13, so
$S/S_0 = e^{-1.13} \approx 0.32$ — strong attenuation.

For a 30 kDa protein with $D \approx 5\times10^{-11}\
\mathrm{m^2\,s^{-1}}$: the exponent is ~0.057, giving
$S/S_0 \approx 0.94$ — essentially unattenuated at the same
gradient. A DOSY spectrum therefore separates small molecules
from proteins by *diffusion*, not chemical shift — two species
with overlapping resonances give separate diffusion-decay curves
and appear as separate "DOSY peaks" in the pseudo-2D plot.

**Cross-check with Stokes–Einstein.** $D = k_BT/(6\pi\eta r)$:
for $D = 1\times10^{-9}$ m² s⁻¹ in water ($\eta = 8.9\times
10^{-4}$ Pa s at 298 K), $r = k_BT/(6\pi\eta D) \approx
2.4\times10^{-10}$ m ≈ 0.24 nm — reasonable for a small organic
solute plus hydration shell. For the protein, $r \approx 5$ nm —
the right order for a compact ~10–30 kDa globular protein
(deviations from spherical shape and hydration make the simple
estimate only order-of-magnitude).

**Practical limits.** Maximum gradient strength on modern
probes (~1000–3000 G cm⁻¹) sets the slowest measurable $D$;
eddy currents are suppressed by bipolar gradient pairs; convection
in low-viscosity solvents fakes fast diffusion and is controlled
by temperature regulation (±0.1 K) since $D \propto T/\eta$.

### 11.3 Worked example — residual water assay by qNMR

Water content is routinely measured by Karl Fischer titration,
but qNMR offers an orthogonal, non-destructive alternative that
needs no analyte-specific standard.

**Setup.** 100.0 mg of a hygroscopic solid is dissolved in 0.60 mL
of dry DMSO-d₆ containing 10.00 mg of maleic acid as internal
standard (maleic acid: MW 116.07, two equivalent vinylic H at
δ ≈ 6.3 ppm). The water resonance appears at δ ≈ 3.3 ppm in DMSO.

**Measurement.** Baseline-corrected integrals give
$I_{H_2O} = 0.70$ (2 H) and $I_{maleic} = 1.00$ (2 H), normalized
to the same number of nuclei per molecule.

**Calculation.** Since both resonances integrate 2 protons, the
mole ratio follows directly from the integral ratio:

$$\frac{n_{H_2O}}{n_{maleic}} = \frac{0.70}{1.00} = 0.70.$$

$n_{maleic} = 10.00\ \mathrm{mg}/116.07\ \mathrm{g\,mol^{-1}}
= 8.61\times10^{-5}\ \mathrm{mol}$, so
$n_{H_2O} = 6.03\times10^{-5}\ \mathrm{mol}$ → mass of water
$= 6.03\times10^{-5}\times18.015 = 1.09\times10^{-3}$ g = 1.09 mg.

**Result:** $1.09/100.0 = 1.09\%$ w/w residual water — a typical
specification limit for lyophilized products is ≤1–3%.

**Caveats.** (i) Exchangeable protons (OH, NH) contribute to the
water region — the assay works cleanly only for compounds whose
exchangeable protons are absent or accounted for; DMSO-d₆ itself
slowly exchanges with trace water, so the solvent must be
graded and the tube flame-dried. (ii) $T_1$ differences between
water and maleic acid require adequate recycle delays for
quantitative integrals (§6.3–6.4). (iii) Karl Fischer remains the
referee method for regulated release testing because it detects
water of crystallization and bound water that NMR may not fully
resolve; qNMR is best used as a rapid in-process check or for
materials where KF reagents interfere.

## 12. Applications

- **Structure elucidation**: 1D and 2D NMR solve the structures of
  most organic molecules up to ~1000 Da; the combination of chemical
  shift, coupling, and NOE data is often sufficient without
  crystallography.
- **Protein structure**: multidimensional NMR determines solution
  structures of proteins up to ~30–40 kDa routinely, larger with
  deuteration and TROSY techniques.
- **Drug discovery**: fragment screening by NMR (STD, WaterLOGSY),
  binding-epitope mapping, and quality control.
- **Metabolomics**: urine/plasma metabolite profiling by 1D and 2D
  NMR; highly reproducible but less sensitive than MS.
- **Materials**: SS-NMR of zeolites, catalysts, polymers, and
  battery materials; in situ NMR of electrocatalysis and battery
  cycling.
- **Medical imaging**: MRI uses the same physics with magnetic field
gradients for spatial encoding; clinical MRI at 1.5–7 T.

## 13. Safety

NMR spectrometers use superconducting magnets operating at several
tesla; the magnetic field can turn ferromagnetic objects into
projectiles and can interfere with pacemakers and implants. The
cryogens (liquid He, N₂) require handling precautions. High-power
RF amplifiers produce strong RF fields that can cause heating of
conductive materials; patients and operators must be screened for
metal implants. Standard lab practice: magnet exclusion zones,
cryogen handling training, and RF safety training for MRI.

## 14. Frontier research

- **Hyperpolarization**: PHIP, DNP, and optical pumping can enhance
  sensitivity by orders of magnitude; parahydrogen-based methods are
  being developed for real-time metabolic imaging.
- **Microcoil and microscale NMR**: microfluidic and lab-on-a-chip
  NMR for high-throughput screening and single-cell analysis.
- **Benchtop NMR**: permanent-magnet spectrometers (1–2 T) for
  teaching, process control, and point-of-care analysis.
- **In situ and operando NMR**: real-time monitoring of reactions,
  battery cycling, and catalysis inside the magnet.
- **AI-assisted structure elucidation**: deep-learning models predict
  NMR spectra from structure and vice versa (cf. D046, D099).
- **Quantum sensing**: nitrogen-vacancy (NV) centers in diamond and
  other quantum sensors can detect NMR signals from nanoscale
  samples, opening the possibility of NMR of single molecules.

## 15. Cross-disciplinary links

- **D006 Atomic Structure**: nuclear spin and magnetic moments are
  atomic properties.
- **D010 Spectroscopy**: NMR is a form of spectroscopy; the
  theoretical framework (transition probabilities, selection rules)
  is shared with optical spectroscopy.
- **D022 Instrumental Analytical Chemistry**: NMR is a core
  instrumental technique.
- **D083 Structural Biology**: NMR is one of the three major methods
  for protein structure determination (with X-ray crystallography
  and cryo-EM).
- **D046 Computational Chemistry**: NMR chemical shifts can be
  computed by quantum chemistry (GIAO, CSGT methods).
- **D050 Advanced Sciences**: quantum sensing and hyperpolarization
  are frontier topics.

## 16. Synthesis of the domain

NMR spectroscopy exploits the interaction of nuclear magnetic
moments with strong static and radiofrequency magnetic fields. Its
power derives from the exquisite sensitivity of the resonance
frequency to the electronic environment of the nucleus, giving both
chemical-shift and coupling-constant information that together
define molecular structure. The development from continuous-wave to
pulsed FT methods, and from 1D to multidimensional experiments,
transformed NMR from a specialized technique into the most widely
used structural tool in chemistry. The Bloch equations and the
quantum-mechanical treatment of spin systems are exact; chemical
shifts and coupling constants are well-documented empirical
parameters with strong theoretical foundations. Current frontiers
include hyperpolarization, microscale NMR, and quantum sensing.

## 17. Glossary

- **Larmor frequency**: resonance frequency $\nu_0 = (\gamma/2\pi)B_0$.
- **Chemical shift ($\delta$)**: resonance frequency relative to a
  reference, in ppm.
- **Shielding constant ($\sigma$)**: dimensionless measure of electron
  shielding; $B_{eff} = B_0(1-\sigma)$.
- **Coupling constant ($J$)**: spin–spin interaction in Hz.
- **$T_1$**: spin–lattice relaxation time.
- **$T_2$**: spin–spin (transverse) relaxation time.
- **FID**: free induction decay.
- **FT-NMR**: Fourier-transform NMR.
- **2D/3D/4D NMR**: multidimensional experiments correlating multiple
  frequency dimensions.
- **NOE**: nuclear Overhauser effect; through-space cross-relaxation.
- **MAS**: magic-angle spinning (solid-state NMR).
- **CP**: cross-polarization.
- **HSQC/HMBC/COSY/TOCSY/NOESY**: standard 2D pulse sequences.
- **qNMR**: quantitative NMR.
- **DNP**: dynamic nuclear polarization.
- **PHIP**: parahydrogen induced polarization.

## 18. Bibliography (selected, canonical)

- Levitt, M. H. *Spin Dynamics: Basics of Nuclear Magnetic
  Resonance* (Wiley, 2nd ed., 2008).
- Cavanagh, J.; Fairbrother, W. J.; Palmer, A. G.; Skelton, N. J.
  *Protein NMR Spectroscopy: Principles and Practice* (Academic
  Press, 1996).
- Claridge, T. D. W. *High-Resolution NMR Techniques in Organic
  Chemistry* (Elsevier, multiple editions).
- Slichter, C. P. *Principles of Magnetic Resonance* (Springer,
  3rd ed., 1990).
- Wüthrich, K. *NMR of Proteins and Nucleic Acids* (Wiley, 1986).
- Abragam, A. *The Principles of Nuclear Magnetism* (Oxford,
  1961).
- IUPAC recommendations on NMR nomenclature and referencing.

Chemical-shift values and coupling constants in this text are
representative; consult current spectral databases (SDBS,
HMDB, BMRB) for specific compounds.
