---
domain_id: AA-05-068
title: Fundamental Physical Constants and Laws
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-physical-foundations
evidence_labels: [EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/05_PHYSICAL_FOUNDATIONS/fundamental_physical_constants_and_laws.md
document_type: document
last_reviewed: 2026-11-24
---

# Fundamental Physical Constants and Laws

## Abstract

Fundamental physical constants are the invariant quantities that
connect the laws of physics to measurable reality: the speed of light
$c$, Planck's constant $h$, the gravitational constant $G$, the
elementary charges and masses, and the dimensionless coupling
constants. This treatise surveys the constants most relevant to
astronomy, distinguishes exact SI-defined values from measured
quantities with uncertainties, reviews the history of their
measurement, and examines the "constants and laws" question itself:
whether constants are truly constant, whether they are derived from
deeper principles, and how astronomical observations test their
stability. It is the conceptual capstone of Department 05 and the
bridge to `31_ASTRONOMICAL_CONSTANTS/` (the machine-readable constant
tables). Constants follow CODATA 2018/2022 and the companion constants
files.

**Keywords:** fundamental constants, CODATA, SI 2019, fine-structure
constant, gravitational constant, constants of nature, varying
constants, Dirac large numbers, anthropic principle, natural units.

## 1. Definition and scope

A fundamental constant is a quantity that (a) appears in the basic
laws of physics, (b) has a definite value independent of the specific
system being studied, and (c) cannot be derived from other constants
without a deeper theory. The classification is somewhat conventional:
the speed of light is now *defined* (exact), while the fine-structure
constant $\alpha$ is *measured*. Some "constants" are conventions
(unit-dependent quantities like $\hbar$ vs $h$) or derived quantities
(the Rydberg constant). Scope: the constants relevant to
astrophysics and cosmology; metrological details are covered in
`31_ASTRONOMICAL_CONSTANTS/CONSTANTS.md`.

## 2. The SI system and the 2019 redefinition

Since 20 May 2019, seven constants are fixed *exactly* by definition:

| Constant | Symbol | Exact value |
|---|---|---|
| Speed of light | $c$ | 299,792,458 m s⁻¹ |
| Planck constant | $h$ | 6.62607015×10⁻³⁴ J s |
| Elementary charge | $e$ | 1.602176634×10⁻¹⁹ C |
| Boltzmann constant | $k_B$ | 1.380649×10⁻²³ J K⁻¹ |
| Avogadro constant | $N_A$ | 6.02214076×10²³ mol⁻¹ |
| Planck constant / 2π | $\hbar$ | 1.054571817...×10⁻³⁴ J s |
| Luminous efficacy | $K_{cd}$ | 683 lm W⁻¹ |

These fix the SI units (meter, kilogram, second, ampere, kelvin, mole,
candela) in terms of physical constants. Everything else remains
measured with uncertainty.

## 3. Measured fundamental constants

### 3.1 The gravitational constant

$G = 6.67430(15) \times 10^{-11}$ m³ kg⁻¹ s⁻² (CODATA 2018, relative
uncertainty $2.2\times10^{-5}$). $G$ is the least precisely known
fundamental constant — laboratory measurements (torsion balances,
atom interferometry) disagree at the $10^{-5}$ level. It cannot be
measured by astronomical means alone because astronomical masses are
always $GM$ products. Laboratory determinations include the
BIPM torsion balance, the Wuhan/Gas pipeline... [measured values from
CODATA 2018 adjustment]. The uncertainty in $G$ is the dominant
uncertainty in many astrophysical mass determinations.

### 3.2 The fine-structure constant

$$\alpha = \frac{e^2}{4\pi\varepsilon_0 \hbar c} =
\frac{1}{137.035999084(21)}$$

(dimensionless, measured to ~1.5×10⁻¹⁰ relative uncertainty). It
controls the strength of electromagnetic interactions relative to the
quantum and relativistic scales. Its precise value is determined by
measurements of the electron g-factor (Harvard 2006, Gabrielse) and
atom interferometry. Variations in $\alpha$ would affect atomic
spectra, stellar structure, and nucleosynthesis — strongly constrained
by quasar absorption systems and the Oklo natural reactor [see §7].

### 3.3 Particle masses and other constants

Electron mass $m_e = 9.1093837015(28)\times10^{-31}$ kg; proton mass
$m_p = 1.67262192369(51)\times10^{-27}$ kg; neutron mass
$m_n = 1.67492749804(95)\times10^{-27}$ kg; muon mass, neutrino mass
squared differences, etc. These are measured by Penning traps and
collider experiments. The proton-to-electron mass ratio
$m_p/m_e = 1836.15267343(11)$ is one of the most precisely known
constants — used in molecular spectroscopy and tests of physics.

### 3.4 Cosmological constants

The Hubble constant $H_0 = 67.4 \pm 0.5$ km s⁻¹ Mpc⁻¹ (Planck 2018,
CMB) vs $73.04 \pm 1.04$ km s⁻¹ Mpc⁻¹ (SH0ES, Cepheid+SNe Ia) — the
Hubble tension, a ~5σ discrepancy whose resolution is unknown
[CONTESTED — may indicate new physics or unrecognized systematics].
The cosmological constant $\Lambda$ corresponds to dark-energy density
$\Omega_\Lambda = 0.6847 \pm 0.0073$; CMB temperature
$T_{\rm CMB} = 2.72548 \pm 0.00057$ K; baryon-to-photon ratio
$\eta_B = 6.1\times10^{-10}$.

## 4. Natural units and dimensionless combinations

Particle physicists use natural units $\hbar = c = 1$, expressing all
quantities in eV. In these units, the fine-structure constant is
$\alpha = e^2/(4\pi)$. Other dimensionless combinations: the
proton-to-electron mass ratio, the gravitational fine-structure
constant $\alpha_G = Gm_p^2/(\hbar c) \approx 5.9\times10^{-39}$ — the
smallness of which defines the hierarchy problem (gravity is
$\sim 10^{38}$ times weaker than electromagnetism at the nucleon
scale), the strong coupling $\alpha_s$, and Yukawa couplings.

## 5. The constants and laws: deeper questions

### 5.1 Are constants truly constant?

The Standard Model + GR treats them as fixed. However:
- **Cosmological variation:** Dirac (1937) noted that dimensionless
  ratios like $e^2/(Gm_pm_e)$ are huge numbers ~$10^{40}$ that might
  evolve; he speculated they change with cosmic time. Modern tests:
  - Oklo natural nuclear reactor (2 billion years ago): constrains
    $\alpha$ variation to $\Delta\alpha/\alpha \lesssim 10^{-8}$ over
    2 Gyr [EXPERIMENTALLY ESTABLISHED bound].
  - Quasar absorption systems (z~1-4): many claims of varying $\alpha$
    and $\mu = m_p/m_e$ — all controversial; the most robust analyses
  find $\Delta\alpha/\alpha \sim (few)\times10^{-6}$ at most, with
  systematic-dominated uncertainties [CONTESTED].
  - Atomic clocks and pulsar timing: constrain present-day variation
    rates to $\dot\alpha/\alpha \lesssim 10^{-17}$ yr⁻¹.
- **Spatial variation:** some theories predict domain-dependent
  constants; no confirmed detection.

### 5.2 Are constants derived?

The "constants problem" asks whether the values of $\alpha$, particle
masses, and coupling constants are determined by deeper principles —
e.g., string theory landscapes, anthropic selection, or as-yet-
unknown symmetries. No accepted derivation exists; the values appear
empirical [UNKNOWN].

### 5.3 Dirac's large numbers

Dirac observed that dimensionless ratios involving cosmic quantities
($10^{40}$) appear in multiple combinations — possibly indicating a
deep connection or coincidence. Modern view: likely coincidence or
selection effects, but the question remains open [SPECULATIVE].

### 5.4 Anthropic considerations

Some constants appear fine-tuned for complex structures: $\alpha$ near
1/137 allows stable atoms and chemistry; the strong coupling permits
carbon production in stars; the cosmological constant is small enough
for structure formation. Whether this is selection (multiverse) or
undiscovered physics is debated — SPECULATIVE at the philosophical
level, but the underlying empirical facts are established.

## 6. Fundamental laws

The "laws" are the equations that govern physical processes:

- **Quantum mechanics:** Schrödinger equation, Dirac equation,
  path integrals.
- **Quantum field theory:** Standard Model Lagrangian (see AA-05-059).
- **General relativity:** Einstein field equations (AA-05-061).
- **Statistical mechanics:** Boltzmann distribution, partition
  function.
- **Conservation laws:** energy, momentum, angular momentum, charge,
  baryon/lepton number (approximately), CPT.

The deepest laws are symmetries: Noether's theorem connects continuous
symmetries to conservation laws; gauge symmetries generate the forces.

## 7. Astronomical applications

1. **Every measurement** depends on constants: flux calibration uses
   $h$, $c$, $k_B$; distances use the astronomical unit and parsec;
   masses use $G$; nuclear physics uses $	au$ (neutron lifetime) and
   cross sections.
2. **Tests of physics with astronomy:** quasar absorption systems test
   $
u$ and $\alpha$ variation; pulsar timing tests GR; atomic clocks
   on satellites test SR/GR and $eta$-decay invariance; CMB tests
   $N_{\rm eff}$ and BBN consistency.
3. **Stellar structure** depends on $G$, $ar h$, $c$, $eta$-decay
   rates, and nuclear cross sections — stellar models are sensitive to
   constant variations at the percent level.
4. **Nucleosynthesis** depends on $	au_n$, nuclear masses, and decay
   rates — the light-element abundances test physics in the early
   universe.
5. **The Hubble tension** may signal new physics (early dark energy,
   modified gravity, new particles) or unrecognized systematics —
   currently unresolved [CONTESTED].
6. **Fundamental-constant metrology** uses astronomical objects as
   natural laboratories unreachable in terrestrial experiments
   (extreme gravity, magnetic fields, densities, temperatures).

## 8. Important contributors

Planck, Einstein, Bohr, Sommerfeld ($\alpha$ named "fine-structure
constant"), Dirac (large numbers, varying constants), Eddington
(fundamental theory attempts), Dicke (anthropic arguments), Webb &
 collaborators (quasar $ar h$/α variation claims), atomic-clock
metrologists (NIST, PTB), CODATA Task Group on Fundamental Constants.

## 9. Classification systems

- **Exact (defined) vs measured** constants.
- **Dimensionful vs dimensionless** — only dimensionless ratios are
  physically meaningful candidates for variation.
- **Cosmological vs particle-physics vs astrophysical** constants.
- **Universal vs emergent** (some "constants" like $H_0$ are
  cosmological parameters, not fundamental constants in the strict
  sense).

## 10. Current research, uncertainties, unsolved problems

- The Hubble tension — unresolved, may require new physics.
- The value of $G$ — 2×10⁻⁵ relative uncertainty, limiting precision
  in many areas.
- Whether any constant varies — no confirmed detection; best bounds
  are extremely tight.
- The origin of the values — no theory derives them.
- Dark energy's nature — $\Lambda$ vs dynamical field.
- The cosmological constant problem: why is $\Lambda$ so small?
  [UNKNOWN — arguably physics' worst fine-tuning problem].

## 11. Interdisciplinary relationships

This treatise capsulizes the constants used throughout the corpus —
see `31_ASTRONOMICAL_CONSTANTS/CONSTANTS.md` and `constants.csv` for
the machine-readable tables. It connects to metrology, quantum
mechanics, cosmology, and the philosophy of physics.

## 12. Comprehensive synthesis

Fundamental constants are the numerical backbone of physics — the
interface between abstract law and measurable reality. The 2019 SI
redefinition clarified which quantities are exact and which remain
experimental. The deepest questions — whether constants vary, whether
they are derived, why they have these values — remain open, with
astronomy providing the most extreme natural laboratories for testing
them. The Hubble tension and the cosmological constant problem remind
us that even our most "constant" quantities may hide new physics.

## 13. Extended development: how each constant is measured

### 13.1 The gravitational constant $G$

$G$ is the least precisely known fundamental constant: CODATA 2018 gives
$G = 6.67430(15)\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$, a relative
standard uncertainty of about $2.2\times10^{-5}$ — orders of magnitude
worse than any other constant. The difficulty is dimensional: gravity
is the weakest force, so any laboratory measurement must detect
accelerations of order $10^{-10}\ \mathrm{m\,s^{-2}}$ between kilogram-scale
masses.

The methods, in rough order of precision, are:

- **Torsion balance** (Cavendish 1798; modern versions by Luther &
  Towler, Quinn et al., and the BIPM watt-balance-era experiments).
  Two masses on a torsion fiber are attracted toward source masses;
  the deflection angle gives $G$. Modern fiber suspensions reach
  sensitivities near the thermal-noise limit.
- **Time-of-swing and beam-balance** variants measure the period shift
  of a torsion pendulum rather than a static deflection, giving a
  cleaner separation of signal from systematic drift.
- **Atom interferometry**: falling atoms serve as test masses and
  their phase shift measures $G$ directly (Fixler et al. 2007 reached
  ~3% precision; later experiments aim for $10^{-5}$ or better).
- **Lunar laser ranging**: fitting the Earth–Moon orbit determines the
  product $GM_\oplus$, which combined with independent mass
  determinations yields $G$ at the few-$10^{-4}$ level.
- **Pulsar timing**: binary pulsar orbits constrain combinations of
  $G$ and the component masses, but the mass–$G$ degeneracy means
  pulsars constrain $GM$, not $G$ alone.

A persistent anomaly exists: different high-precision torsion-balance
results disagree at the $10^{-4}$ level, beyond their stated
uncertainties. This "$G$ anomaly" is an **UNRESOLVED** experimental
issue — the stated CODATA uncertainty is inflated to encompass the
spread of results rather than reflecting a single measurement's
precision.

### 13.2 The fine-structure constant $\alpha$

$\alpha = e^2/(4\pi\varepsilon_0\hbar c) = 1/137.035999084(21)$
(CODATA 2018) is the best-measured dimensionless constant, with a
relative uncertainty of only $1.5\times10^{-10}$. Its precision comes
from the electron magnetic anomaly:

$$a_e \equiv \frac{g_e-2}{2} = \frac{\alpha}{2\pi} - 0.328478\ldots
\frac{\alpha^2}{\pi^2} + \ldots$$

The first term is Schwinger's 1948 QED correction; the measured
$a_e$ to 13 significant figures, combined with five-loop QED
calculations, determines $\alpha$ at the $10^{-10}$ level. The
competing route — measuring $h/m_e$ by cesium recoil and combining
with the Rydberg constant — gives a slightly less precise but
independent determination, and the agreement between the two routes
tests QED itself.

### 13.3 The elementary charge $e$, Planck constant $h$, and
Boltzmann constant $k_B$

- **Quantum Hall effect** (von Klitzing, 1980): the Hall resistance is
  quantized as $R_K = h/e^2 \equiv 25812.80745\ldots\ \Omega$.
  Measuring a plateau resistance in units of $R_K$ fixes the ratio
  $h/e^2$.
- **Josephson effect**: the Josephson constant
  $K_J = 2e/h \approx 483597.8484\ \mathrm{GHz/V}$ links voltage
  standards to frequency standards.
- **Kibble (watt) balance**: compares electrical and mechanical power
  to measure $h$ directly; this was the primary route before the 2019
  redefinition fixed $h$ exactly.
- **$k_B$** is measured by primary thermometry — acoustic gas
  thermometry (speed of sound gives $k_B/(m\,\text{atomic mass})$) and
  Johnson-noise thermometry ($\langle V^2\rangle = 4k_BTR\Delta f$).

Since 2019, $h$, $e$, $k_B$, $c$, and $N_A$ are exact by definition;
the remaining measured constants are $G$, $\alpha$ (via $m_e$),
particle masses, and the weak-mixing angle.

### 13.4 The speed of light $c$

$c = 299\,792\,458\ \mathrm{m\,s^{-1}}$ is exact because the metre is
defined through it. Historically it was measured by Rømer (1676,
from Io eclipse timing), Fizeau (1849, toothed wheel), Michelson
(1926–27, rotating mirrors), and modern cavity/laser-frequency
methods. Lunar laser ranging tests $c$ to parts in $10^{15}$.

## 14. Extended development: Planck units and natural-unit
conversions

Setting $\hbar = c = 1$ collapses the three constants $G$, $\hbar$,
$c$ into one mass scale. The **Planck units** are the unique
combinations with dimensions of length, time, and mass built from
these three constants alone:

$$
\ell_P = \sqrt{\frac{\hbar G}{c^3}} = 1.616\times10^{-35}\ \mathrm{m},
\qquad
t_P = \sqrt{\frac{\hbar G}{c^5}} = 5.391\times10^{-44}\ \mathrm{s},
$$

$$
M_P = \sqrt{\frac{\hbar c}{G}} = 2.176\times10^{-8}\ \mathrm{kg}
= 21.8\ \mu\mathrm{g}, \qquad
E_P = M_P c^2 = 1.221\times10^{19}\ \mathrm{GeV}.
$$

Dimensional check: $\hbar G/c^3$ has units
$(\mathrm{J\,s})(\mathrm{m^3\,kg^{-1}\,s^{-2}})/(\mathrm{m^3\,s^{-3}})
= \mathrm{m^2}$, so its square root is a length. The Planck mass
$\approx 22\ \mu\mathrm{g}$ is remarkably small — a grain of sand's
mass is $\sim10^{23}M_P$ — which is why quantum gravity is so hard
to reach experimentally.

In natural units Newton's constant becomes a coupling:

$$G = \frac{1}{M_P^2} \quad (\hbar=c=1),
\qquad\text{so the dimensionless gravitational strength between two
masses is}\quad
\alpha_G = \frac{G\,m_1 m_2}{\hbar c} = \frac{m_1 m_2}{M_P^2}.$$

For an electron pair, $\alpha_G \sim (m_e/M_P)^2 \approx
4\times10^{-45}$: gravity is 42 orders of magnitude weaker than
electromagnetism at the particle scale — the **hierarchy problem**.
Astronomically, gravity dominates only because masses are huge: for
protons, $(m_p/M_P)^2 \sim 10^{-38}$, still tiny, but $\sim10^{57}$
protons in a star make $N\alpha_G \sim 1$, so self-gravity balances
pressure — the condition for hydrostatic equilibrium.

Common conversion factors used throughout the corpus:
$1\ \mathrm{eV} = 1.602\times10^{-19}\ \mathrm{J}$,
$1\ \mathrm{GeV}^{-1} = 6.582\times10^{-25}\ \mathrm{s} =
1.973\times10^{-16}\ \mathrm{m}$ (in $\hbar=c=1$), and
$k_BT$ at $T=10^4\ \mathrm{K}$ is $\approx 0.86\ \mathrm{eV}$.

## 15. Extended development: worked examples

### Example 1 — Schwarzschild radius from constants alone

The Schwarzschild radius $R_s = 2GM/c^2$ requires only $G$ and $c$:
for the Sun ($M_\odot = 1.98847\times10^{30}\ \mathrm{kg}$):

$$R_s = \frac{2(6.67430\times10^{-11})(1.98847\times10^{30})}
{(2.99792\times10^8)^2} = 2.95\times10^3\ \mathrm{m} = 2.95\ \mathrm{km}.$$

For Earth ($5.972\times10^{24}\ \mathrm{kg}$): $R_s = 8.87\ \mathrm{mm}$.
A black hole of one solar mass would fit inside a city; the Sun would
have to be compressed to $R \lesssim 3\ \mathrm{km}$ — about $4\times10^{-6}$
of its actual radius.

### Example 2 — Planck mass

$$M_P = \sqrt{\frac{\hbar c}{G}}
= \sqrt{\frac{(1.0546\times10^{-34})(2.998\times10^8)}
{6.674\times10^{-11}}}
= 2.18\times10^{-8}\ \mathrm{kg}.$$

### Example 3 — the fine-structure constant dimensionless check

$$\alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c}
= \frac{(1.6022\times10^{-19})^2}
{4\pi(8.8542\times10^{-12})(1.0546\times10^{-34})(2.998\times10^8)}
= 7.297\times10^{-3} = \frac{1}{137.036}.$$

The combination $e^2/(\varepsilon_0\hbar c)$ is dimensionless in SI:
$[\mathrm{C^2}/(\mathrm{F\,m^{-1}}\cdot\mathrm{J\,s}\cdot\mathrm{m\,s^{-1}})]
= 1$ because $e^2/\varepsilon_0$ has units of energy×length.

### Example 4 — Eddington luminosity

$$L_{\rm Edd} = \frac{4\pi G M m_p c}{\sigma_T}
= 1.26\times10^{31}\ \mathrm{W}\ \left(\frac{M}{M_\odot}\right)
= 3.3\times10^4\ L_\odot\ \left(\frac{M}{M_\odot}\right),$$

using $\sigma_T = 6.6525\times10^{-29}\ \mathrm{m^2}$ and
$m_p = 1.673\times10^{-27}\ \mathrm{kg}$. The ratio $m_p c^2/\sigma_T
\approx 2.5\times10^{-12}\ \mathrm{W}$ per unit mass is the maximum
radiative efficiency per unit cross-section — a pure-constants
quantity that sets the Eddington limit everywhere in the universe.

### Example 5 — Hubble time from $H_0$

With $H_0 = 67.4\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$:
$1\ \mathrm{Mpc} = 3.0857\times10^{22}\ \mathrm{m}$, so
$H_0 = 2.184\times10^{-18}\ \mathrm{s^{-1}}$ and

$$t_H = \frac{1}{H_0} = 4.578\times10^{17}\ \mathrm{s}
= 14.5\ \mathrm{Gyr}.$$

The actual age is slightly less ($\sim13.8\ \mathrm{Gyr}$) because
$H_0 t_0 = \int dz/[(1+z)E(z)] < 1$ for a matter+dark-energy universe;
the naive inverse overestimates the age by ~5%.

### Example 6 — Chandrasekhar mass in natural units

The white-dwarf limiting mass is, up to a factor of order unity,

$$M_{\rm Ch} \approx 0.197\left(\frac{\hbar c}{G}\right)^{3/2}
\frac{1}{(\mu_e m_H)^2}
\approx 1.456\left(\frac{2}{\mu_e}\right)^2 M_\odot,$$

built entirely from $\hbar$, $c$, $G$, and the atomic mass unit —
an example of an astrophysical scale fixed purely by fundamental
constants. The numerical coefficient 0.197 comes from the
polytropic Lane–Emden solution for $n=3$.

## 16. Extended development: observational tests of constancy

### 16.1 Laboratory clock comparisons

Comparing different atomic clocks over years to decades constrains
$\dot\alpha/\alpha$ and $\dot\mu/\mu$ (with $\mu = m_p/m_e$). Optical
lattice clocks (Sr, Yb) and ion clocks (Yb⁺, Al⁺) now achieve fractional
frequencies stable to $10^{-18}$ or better. Because optical transition
frequencies scale as different powers of $\alpha$, comparisons yield
bounds of order $|\dot\alpha/\alpha| \lesssim 10^{-18}\ \mathrm{yr^{-1}}$
**[EXPERIMENTALLY ESTABLISHED as upper bounds]** — equivalently,
$\alpha$ has changed by less than one part in $10^{10}$ over the age
of the Solar System. These bounds are orders of magnitude tighter than
any astrophysical test.

### 16.2 Quasar absorption systems

The many-multiplet method compares fine-structure splittings in
absorption lines from gas clouds at redshifts $z \sim 1$–4 against
laboratory wavelengths. Claims of a spatial dipole in $\alpha$ at the
$\sim10^{-5}$ level (Webb et al. 2001 onward) remain **CONTESTED**:
subsequent analyses with different line selections, wavelength
calibrations, and telescopes (VLT/UVES vs Keck/HIRES) produce results
ranging from null to significant, and systematic errors in
wavelength calibration are comparable to the claimed signal.
Current consensus: **no robust detection**; bounds of order
$|\Delta\alpha/\alpha| \lesssim 10^{-5}$ at $z\sim1$–3, with the
spatial-variation claim unresolved.

### 16.3 Nuclear and cosmological probes

- **Oklo natural reactor** (Gabon, ~1.7–2.0 Gyr ago): neutron-capture
  resonance energies in $^{149}$Sm depend exponentially on $\alpha$;
  the surviving isotopic anomaly constrains
  $|\Delta\alpha/\alpha| \lesssim 10^{-7}$ at $z\sim0.1$ **[MULTI-
  OBSERVATION SUPPORTED]**.
- **Big Bang nucleosynthesis**: deuterium and helium abundances are
  sensitive to $\alpha$ through the $n\leftrightarrow p$ freeze-out
  and Coulomb barriers; BBN constrains variations at the $z\sim10^9$
  epoch to percent-to-sub-percent level, depending on the channel.
- **CMB**: the acoustic peak structure and polarization constrain
  combinations of constants at recombination; present bounds are
  weaker than laboratory tests but probe a distinct epoch.

### 16.4 Theoretical implications

Any confirmed variation would require new physics beyond the Standard
Model plus GR — e.g., a scalar field (chameleon/dilaton models,
**SPECULATIVE**) or extra-dimensional moduli. Grand-unified theories
predict running of couplings at high energy, but at laboratory
energies the running is negligible; only cosmological evolution of a
light scalar could produce observable drift. The null results so far
constrain such models but do not exclude them.

## 17. Extended development: dimensional analysis and scaling from
constants alone

Dimensional analysis — the requirement that both sides of an equation
carry the same units — lets us predict the form of physical laws
before solving them, and reveals which combinations of constants
control each phenomenon. The method: list the relevant quantities,
form dimensionless groups, and check that the result is invariant
under rescaling of units.

### 17.1 The Eddington luminosity from dimensional analysis

Suppose luminosity $L$ depends only on $G$, $M$, $m_p$, $c$, and the
Thomson cross-section $\sigma_T$. In cgs units
$[G]=\mathrm{cm^3\,g^{-1}\,s^{-2}}$, $[M]=[m_p]=\mathrm{g}$,
$[c]=\mathrm{cm\,s^{-1}}$, $[\sigma_T]=\mathrm{cm^2}$. Seek
$L = G^a M^b m_p^c c^d \sigma_T^e$. Matching units in
$\mathrm{g\,cm^2\,s^{-3}}$ gives five equations in five unknowns; the
unique solution is

$$L \sim \frac{G M m_p c}{\sigma_T},$$

which differs from the exact Eddington limit only by the factor
$4\pi$ coming from the geometry of isotropic radiation. This is a
remarkable result: **radiation pressure on electrons balances gravity
on protons** — the mass ratio $m_p/m_e$ does not appear because the
gravitational force acts on nucleons while the scattering opacity acts
on electrons, and charge neutrality ties the two together.

### 17.2 The Jeans mass

For a self-gravitating gas cloud of temperature $T$ and number
density $n$, dimensional analysis with $G$, $k_B$, $m$, and the sound
speed $c_s$ gives a characteristic mass

$$M_J \sim \frac{c_s^3}{\sqrt{G^3 \rho}} \propto T^{3/2} n^{-1/2}
\quad(\text{for isothermal gas}).$$

Clouds more massive than $M_J$ collapse; less massive ones are
pressure-supported. For molecular gas at $T=10\ \mathrm{K}$,
$n=10^3\ \mathrm{cm^{-3}}$, $\mu=2.3$: $M_J \sim$ a few solar masses
— the characteristic mass of prestellar cores. The numerical
coefficient involves $\pi$ and the isothermal sound speed, but the
scaling is fixed by dimensional analysis alone.

### 17.3 The Chandrasekhar mass again

The degenerate-star limiting mass follows from combining
$\hbar$, $c$, $G$, and the atomic mass scale. Demanding that the
Fermi energy of degenerate electrons balances gravitational
binding gives

$$M_{\rm Ch} \sim \left(\frac{\hbar c}{G}\right)^{3/2}
\frac{1}{m_H^2} \sim M_\odot,$$

where the coincidence $M_{\rm Ch} \sim M_\odot$ (not $10^6 M_\odot$ or
$10^{-6} M_\odot$) is a near-miracle of the constants: it requires
$(\hbar c/G)^{3/2}/m_H^2 \sim M_\odot$, i.e. the Planck mass squared
over the proton mass squared times $M_\odot$ lands within an order of
magnitude. Whether this is anthropically selected or accidental is
**UNKNOWN**; see Section 5.4.

### 17.4 Scaling relations in stellar structure

Homology scaling — assuming stars of different masses have similar
internal structure — gives luminosity–mass–radius relations purely
from dimensional/scaling arguments:

- Virial equilibrium: $GM^2/R \sim M k_BT/\mu m_H$ → $T \propto
  M/R$.
- Radiative diffusion (Kramers opacity $\kappa \propto \rho
  T^{-3.5}$): combining $L \propto R^2 T_e^4$ with interior structure
  yields $L \propto M^{5.5}$ for upper-main-sequence stars — the
  classic result, though real stars deviate because opacity and
  convection break strict homology.

These scalings let astronomers estimate stellar properties from
observables alone and are the basis of the mass–luminosity relation
$L \propto M^{3.5}$ observed across the main sequence.

### 17.5 The role of $\alpha_G$ in structure formation

The gravitational fine-structure constant
$\alpha_G = G m_p^2/(\hbar c) \approx 5.9\times10^{-39}$ controls the
ratio of the Planck length to the proton Compton wavelength:
$\ell_P/\lambda_{p} = \sqrt{\alpha_G} \approx 7.7\times10^{-20}$.
Quantum gravity becomes relevant when curvature radii approach
$\ell_P$, i.e. at energy densities
$\rho \sim c^5/(\hbar G^2) \sim 10^{97}\ \mathrm{kg\,m^{-3}}$ —
the Planck density, reached only in the first $\sim10^{-43}\ \mathrm{s}$
of the Big Bang (within order-unity factors).

## 18. Extended development: a compact reference — constants in
astrophysical formulae

The following identities recur throughout this corpus and are worth
collecting in one place; each is an exact combination of constants or
a well-established astrophysical formula:

- **Schwarzschild radius:** $R_s = 2GM/c^2 = 2.95\ \mathrm{km}\times
  (M/M_\odot)$ — pure $G$, $c$.
- **Eddington luminosity:** $L_{\rm Edd} = 4\pi G M m_p c/\sigma_T
  = 1.26\times10^{31}\ \mathrm{W}\times(M/M_\odot)$ — adds $m_p$ and
  the Thomson cross-section $\sigma_T = 8\pi e^4/(3m_e^2c^4)$ in
  Gaussian units, which itself depends on $\alpha$, $m_e$, and $c$.
- **Bondi accretion rate:** $\dot M_B = 4\pi\lambda (GM)^2\rho_
  \infty/c_s^3$ with $\lambda \approx 0.25$–$1.12$ depending on
  adiabatic index — adds the gas sound speed.
- **Chandrasekhar mass:** $M_{\rm Ch} = 1.456(2/\mu_e)^2 M_\odot$ —
  $\hbar$, $c$, $G$, atomic mass unit.
- **Planck temperature of a black hole:** $T_H = \hbar c^3/(8\pi GM
  k_B) = 6.17\times10^{-8}\ \mathrm{K}\times(M_\odot/M)$ — Hawking
  radiation, combining quantum and gravitational constants; for
  stellar-mass holes $T_H \sim 10^{-8}\ \mathrm{K}$, far below the CMB,
  so astrophysical black holes are net absorbers.
- **Proton–proton chain energy release:** $\sim0.7\%$ of rest mass,
  $Q \approx 26.7\ \mathrm{MeV}$ per $^4$He formed — set by nuclear
  binding energies.
- **Hubble time:** $t_H = 1/H_0 \approx 14.5\ \mathrm{Gyr}$ at
  $H_0 = 67.4\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ — a pure cosmological
  constant, currently in tension between early- and late-universe
  determinations (see department 20).

Each formula illustrates a different mix: some depend only on $G$ and
$c$ (pure gravity), some on $\alpha$ and particle masses (atomic and
nuclear physics), and $H_0$ stands apart as the one constant not yet
fixed by local physics — its tension between CMB and distance-ladder
measurements is one of the most important open problems in cosmology
**[STRONGLY SUPPORTED INCOMPLETE]**.

## 19. Closing note: constants as the shared vocabulary

Every numerical statement in astronomy — a stellar mass, a black-hole
temperature, a nucleosynthetic yield, a cosmological density — is
ultimately a combination of the constants catalogued above with
astrophysical quantities. Precision astronomy (Gaia parallaxes,
exoplanet masses, CMB anisotropies) now demands constants known to
$10^{-10}$ or better, and the 2019 SI redefinition was partly motivated
by exactly this need. When future measurements reveal a discrepancy —
whether in $G$, in $H_0$, or in a dimensionless ratio — the resolution
will almost certainly be new physics, since the measurement
technology for the constants themselves is mature. The constants are
therefore not merely numbers in a table; they are the fixed points
against which all of astrophysics is calibrated, and their stability
is an empirical foundation as load-bearing as any law of physics.

## Bibliography

Books:
- CODATA Task Group on Fundamental Constants, *The NIST Reference
  on Constants, Units, and Uncertainty*, available at physics.nist.gov.
- Duff, Okun & Veneziano, *Traps to avoid when discussing
  fundamental constants*, J. High Energy Phys. 2002, 023 (2002).
- Barrow & Tipler, *The Anthropic Cosmological Principle*, Oxford,
  1986.
- Davies, *The Accidental Universe*, Cambridge, 1982.
- Uzan, *Varying Constants, Gravitation and Cosmology*, Living Rev.
  Relativ. 14, 2 (2011) — definitive review.

Review articles:
- Particle Data Group, *Review of Particle Physics*, Phys. Rev. D
  110, 030001 (2024) — constants tables.
- Uzan (2011) [above].
- Planck Collaboration, *Planck 2018 results. VI. Cosmological
  parameters*, A&A 641, A6 (2020).
- Riess et al., *A comprehensive measurement of the local value of
the Hubble constant*, ApJ 934, L7 (2022).

Original papers:
- Dirac, P.A.M., *The cosmological constants*, Nature 139, 323
  (1937).
- Webb et al., *Further evidence for cosmological evolution of the
  fine structure constant*, Phys. Rev. Lett. 87, 091301 (2001)
  [CONTESTED — subsequent analyses disputed].
- Damour & Dyson, *The Oklo constraint on the time-variation of the
  fine-structure constant*, Nucl. Phys. B 480, 37 (1996).
- Gabrielse et al., *New determination of the fine structure constant
  from the electron g value and QED*, Phys. Rev. Lett. 97, 030802
  (2006).

Web: CODATA/NIST constants database; PDG; Planck Legacy Archive.

## Glossary

- **Fine-structure constant α:** dimensionless EM coupling ~1/137.
- **Gravitational constant G:** Newton's constant, least precisely
  known.
- **Natural units:** ℏ = c = 1 convention.
- **Dimensionless constant:** ratio independent of units.
- **CODATA:** Committee on Data for Science and Technology.
- **SI 2019:** international system with seven defined constants.
- **Varying constants:** hypothesis that some constants change with
  time/space.
- **Dirac large numbers:** coincidences among cosmic dimensionless
  ratios.
- **Anthropic principle:** observer-selection effects on constants.
- **Hierarchy problem:** why gravity is so weak vs other forces.

## Equation and symbol index

| Symbol | Meaning | Units / value |
|---|---|---|
| $c$ | speed of light | 299,792,458 m s⁻¹ (exact) |
| $h$ | Planck constant | 6.62607015×10⁻³⁴ J s (exact) |
| $\hbar$ | reduced Planck constant | 1.054571817×10⁻³⁴ J s |
| $e$ | elementary charge | 1.602176634×10⁻¹⁹ C (exact) |
| $k_B$ | Boltzmann constant | 1.380649×10⁻²³ J K⁻¹ (exact) |
| $G$ | gravitational constant | 6.67430(15)×10⁻¹¹ m³ kg⁻¹ s⁻² |
| $\alpha$ | fine-structure constant | 1/137.035999084(21) |
| $m_e$ | electron mass | 9.1093837015×10⁻³¹ kg |
| $m_p$ | proton mass | 1.67262192369×10⁻²⁷ kg |
| $m_n$ | neutron mass | 1.67492749804×10⁻²⁷ kg |
| $H_0$ | Hubble constant | 67.4–73.0 km s⁻¹ Mpc⁻¹ (tension) |
| $T_{\rm CMB}$ | CMB temperature | 2.72548 K |
| $\Lambda$ | cosmological constant | ~1.1×10⁻⁵² m⁻² |
| $\Omega_\Lambda$ | dark-energy fraction | 0.6847 |
| $\eta_B$ | baryon-to-photon ratio | 6.1×10⁻¹⁰ |
| $\alpha_G$ | gravitational fine-structure constant | ~5.9×10⁻³⁹ |

## Suggested further study

- Uzan (2011) review; CODATA/NIST database; PDG Review; Barrow &
  Tipler (1986); for astronomical tests: Murphy et al. on quasar
  absorption; atomic-clock reviews (Ludlow et al. 2015).

## Extended Application — Constants and Their Measurement

The fundamental constants are the parameters that appear in
the laws of physics, and their measured values constrain
both theory and observation. Three categories are relevant
to astrophysics.

**Dimensionless constants** (α ≈ 1/137.036, the fine-structure
constant) are the most fundamental because they are
independent of the unit system. α determines the strength of
electromagnetic interactions and appears in atomic physics,
stellar opacity, and the stability of matter. Its value is
measured to ~0.2 parts per billion via atom interferometry
and optical clocks.

**Cosmological parameters** (H₀, Ω_m, Ω_Λ, σ_8) are not
fundamental constants in the same sense — they are properties
of our particular universe, measured by cosmological
observations. Their values define the ΛCDM model and are the
subject of the Hubble tension.

**Astrophysical constants** (solar mass, luminosity, radius;
parsec; astronomical unit) are derived quantities that
provide convenient units. The au is now defined exactly
(149,597,870,700 m); the parsec follows from it; the solar
parameters are measured to ~0.01% precision.

The constancy of these parameters is itself a test of
physics: variations in α over cosmic time would signal new
physics, and searches for such variations (via quasar
absorption lines, atomic clocks, Oklo natural reactor) have
placed stringent limits — |Δα/α| < 10^-17 per year.

Constants are thus not merely numbers; they are the
interface between theory and observation, and their
precise measurement is a continuing experimental program.

These constants are the empirical foundation of physics, and
their precise measurement is a continuing program.
