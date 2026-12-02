---
domain_id: AA-GW-418
title: Gravitational-Wave Sources
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: gravitational_waves_specialist
evidence_labels: [MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, SPECULATIVE, DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/24_GRAVITATIONAL_WAVES/gravitational_wave_sources.md
document_type: document
last_reviewed: 2026-11-24
---

# Gravitational-Wave Sources

## Abstract

Gravitational-wave sources are astrophysical systems whose time-varying
mass quadrupole (and higher multipoles) emit detectable spacetime
ripples. This treatise catalogs the source classes — compact binary
inspirals and mergers (binary black holes, binary neutron stars,
neutron-star–black-hole binaries, and sub-populations including
hierarchical and mass-gap systems), continuous-wave emitters (spinning
neutron stars, low-mass X-ray binaries), burst sources (core-collapse
supernovae, magnetar flares), the unresolved stochastic background from
cosmological and astrophysical populations, and exotic hypothesized
sources (cosmic strings, domain walls, primordial black holes) — with their
formation channels, expected rates, characteristic waveforms, and detection
status. It treats each class with its governing physics, real detected
events, and the observational evidence for or against its existence [DIRECTLY OBSERVED].

**Keywords:** compact binary coalescence, binary black hole, binary
neutron star, NSBH merger, continuous waves, stochastic background,
core-collapse supernova, cosmic strings, source population synthesis.

## 1. Definition and Scope

A gravitational-wave (GW) source is any system whose stress–energy
distribution produces a nonzero time-varying quadrupole moment — or higher
multipole in the strong-field regime — strong enough to be detected at
Earth. The dominant classes accessible to current and planned detectors:

- **Compact binary coalescences (CBCs):** binary black holes (BBH),
  binary neutron stars (BNS), neutron-star–black-hole (NSBH), and
  hypothetical black-hole–neutron-star-like systems with mass-gap
  components.
- **Continuous waves (CW):** persistent, nearly monochromatic emission
  from spinning neutron stars with non-axisymmetric mass distributions,
  or from accreting systems.
- **Bursts:** short-duration transients from core-collapse supernovae,
  magnetar giant flares, pulsar glitches, and unspecified exotic events.
- **Stochastic backgrounds:** the incoherent superposition of unresolved
  sources (astrophysical CBC backgrounds, Galactic binaries for LISA,
  cosmological backgrounds from inflation/phase transitions).
- **Exotic sources:** cosmic strings, domain walls, primordial black
  hole mergers, oscillons, and other beyond-Standard-Model candidates —
  all currently undetected and labeled SPECULATIVE.

This treatise covers sources detectable by ground interferometers
(LIGO/Virgo/KAGRA, $10$–$10^4\,$Hz), space interferometers (LISA, mHz;
DECIGO/BBO concepts, decihertz), and pulsar timing arrays (nanohertz).
Source population synthesis — converting stellar-evolution models into
predicted event rates — is covered where relevant; detailed binary-
evolution channels are treated in the stellar-evolution department
(14_STELLAR_EVOLUTION_AND_DEATH).

## 2. Historical Origins

The idea that compact binaries could be GW sources predates detection.
Hulse and Taylor's 1974 discovery of PSR B1913+16 — a neutron-star binary
with $P_{orb}=7.75\,$h — provided the first evidence that such systems
exist and lose energy at the rate predicted by quadrupole radiation
(Nobel Prize 1993). Theoretical work in the 1980s–90s (Tutukov & Yungelson
1981; Phinney 1991; Kalogera 1996; Belczynski et al. 2002) developed the
first population-synthesis predictions for BBH merger rates in the LIGO
band, and Thorne and others cataloged expected sources for LIGO in the
1990s. The first direct detection GW150914 (2015) confirmed the BBH
channel; GW170817 (2017) confirmed BNS and multi-messenger counterparts;
GW200115_042309 (2021) confirmed NSBH. The nanohertz PTA background
(NANOGrav 2023) opened the supermassive-black-hole-binary channel [MULTI-OBSERVATION SUPPORTED].

## 3. Development of Understanding

- **1974–1990:** binary pulsar decay confirms quadrupole radiation;
  population-synthesis models predict LIGO-detectable rates of
  $\sim1$–$100\,Gpc^{-3}yr^{-1}$ for BBHs — later validated by O1–O4
  observations ($R_{BBH}\sim 10$–$30\,Gpc^{-3}yr^{-1}$ at low redshift;
  LIGO–Virgo–KAGRA collaboration, MULTI-OBSERVATION SUPPORTED).
- **1990s–2010:** detailed binary-evolution channels identified —
  isolated field evolution, dynamical formation in globular clusters and
  nuclear star clusters, and hierarchical mergers in dense environments.
- **2015–2020:** LIGO–Virgo detections establish the observed mass
  distribution (peaks near $10\,M_\odot$ and a high-mass tail;
  the "lower mass gap" and "upper mass gap" features); eccentricity
  constraints; spin measurements; population inference formalism
  (hierarchical Bayesian modeling, e.g., LIGO–Virgo–KAGRA population
  papers).
- **2017–2025:** multi-messenger era; NSBH detections; mass-gap events
  (GW190814 secondary $\sim2.6\,M_\odot$; GW190521 components in the
  pair-instability gap); PTA nanohertz background; third-generation
  detector design studies.

## 4. Fundamental Physical Principles

1. **Quadrupole radiation:** any system with a time-varying mass
   quadrupole emits GWs at leading order; binaries are the most
   efficient sources because of their large, rapidly varying quadrupole.
2. **Chirp mass scaling:** inspiral frequency evolution depends only on
   $\mathcal{M}$, making it the best-measured parameter; amplitude
   depends on $\mathcal{M}^{5/3}/d_L$ and inclination.
3. **Compactness criterion:** the smallest orbital separations — hence
   highest GW frequencies — come from compact objects (NS, BH), which
   have the smallest radii for their mass. Main-sequence binaries cannot
   reach LIGO-band frequencies before merger because stellar radii are
   too large.
4. **Energy–frequency relation:** binaries lose energy at rate
   $P\propto\mathcal{M}^{10/3}f^{10/3}$; the chirp timescale
   $t_{coal}\propto\mathcal{M}^{-5/3}f^{-8/3}$ sets the observable
   duration.
5. **Tidal effects:** for BNS/NSBH systems, tidal deformability
   $\Lambda$ enters the waveform at 5PN order and late inspiral,
   encoding neutron-star radius and equation of state.
6. **Selection effects:** detection volume $\propto d_{hor}^3\propto
   \mathcal{M}^{5}$ for inspiral-dominated signals — more massive systems
   are detectable to much greater distances, biasing catalogs toward
   high masses at high redshift.
7. **Formation-channel physics:** isolated binary evolution, dynamical
   encounters, and primordial scenarios predict different mass,
   spin, eccentricity, and redshift distributions.

## 5. Mathematical Foundations

### 5.0 Worked example: characteristic strain of a fiducial BBH

Take a $30+30\,M_\odot$ BBH at $d_L=1\,$Gpc. Chirp mass
$\mathcal{M}=26.1\,M_\odot$; $G\mathcal{M}/c^2=38.6\,$km. At $f=100\,$Hz:

$$h_0 = \frac{4}{3.086\times10^{25}\,m}\left(3.86\times10^4\,m\right)^{5/3}
\left(\frac{\pi\cdot100}{3\times10^8}\right)^{2/3}
\times(\text{orientation}\sim0.5).$$

$(3.86\times10^4)^{5/3}=e^{(5/3)\ln(3.86\times10^4)}
=e^{(5/3)\times10.56}=e^{17.6}\approx4.4\times10^7\,m^{5/3}$;
$(1.047\times10^{-6})^{2/3}\approx1.03\times10^{-4}\,m^{-2/3}$.
So $h_0\approx(4/3.086\times10^{25})\times4.4\times10^7\times
1.03\times10^{-4}\times0.5\approx2.9\times10^{-22}$ per cycle. The
number of cycles in a $\Delta f$ bin near $100\,$Hz is
$N_{cyc}=f/\dot f$; using $\dot f=(96/5)(G\mathcal{M}/c^3)^{5/3}
(\pi f)^{11/3}$, for $\mathcal{M}=26.1\,M_\odot$,
$G\mathcal{M}/c^3=1.29\times10^{-4}\,$s, giving
$\dot f\approx1.9\times10^{-2}\,$Hz/s at $100\,$Hz; $N_{cyc}\approx
5.3\times10^3$; $h_c=h_0\sqrt{N_{cyc}}\approx2.1\times10^{-20}$. A
detector with $h_{c,sens}\sim10^{-21}$–$10^{-20}$ in band easily detects
this — consistent with BBH horizon distances of several Gpc.

### 5.1 Source amplitude scaling

For a circular binary at distance $d_L$, the characteristic strain in
band scales as

$$h_c \propto \frac{\mathcal{M}^{5/3} f^{-1/6}}{d_L}.$$

The detection horizon scales as $d_{hor}\propto\mathcal{M}^{5/3}$ for a
fixed frequency band and sensitivity (because $h_c\propto\mathcal{M}^{5/3}$
at fixed $f$ and $d$). This steep mass dependence means a $30+30\,M_\odot$
BBH is detectable to several Gpc while a $1.4+1.4\,M_\odot$ BNS is
limited to a few hundred Mpc — explaining the observed mass–distance
correlation in catalogs.

### 5.2 Frequency band and coalescence time

The GW frequency at contact is roughly

$$f_{contact}\approx\frac{1}{\pi}\sqrt{\frac{GM}{a^3}},\quad
a\approx R_1+R_2,$$

which for two $1.4\,M_\odot$ neutron stars ($R\approx12\,$km) gives
$f_{GW}\approx1.5$–$2\,$kHz — at the upper edge of LIGO sensitivity [MULTI-OBSERVATION SUPPORTED].
For black holes there is no surface; the relevant limit is the innermost
stable circular orbit (ISCO), $a_{ISCO}=6GM/c^2$ for a test particle
around a non-spinning BH, giving

$$f_{ISCO} = \frac{c^3}{6^{3/2}\pi GM} \approx 4.4\,kHz\left(\frac{M}{10\,M_\odot}\right)^{-1}.$$

For a $60\,M_\odot$ total-mass BBH, $f_{ISCO}\approx730\,$Hz — well within
the LIGO band. For LISA (mHz band), the relevant sources are SMBHBs
($10^4$–$10^7\,M_\odot$) at $f\sim10^{-4}$–$10^{-1}\,$Hz, EMRIs, and
double white dwarfs.

### 5.3 Eccentricity and spin

Field binaries circularize under GW emission before reaching the LIGO
band (Peters 1964: eccentricity decays as $e\propto f^{-19/18}$ for a
given semimajor axis shrinkage), so most detected inspirals have
$e\lesssim0.01$. Dynamically formed binaries may retain eccentricity;
the LVK searches constrain $e<0.1$ for most events but individual
high-eccentricity candidates exist (e.g., GW190521 has been argued to have
$e\gtrsim0.1$; PRELIMINARY). Spins are measured through spin–orbit and
spin–spin phase corrections; the effective aligned spin $\chi_{eff}$ is
well constrained, while in-plane spins (precession) are constrained only
for loud events.

### 5.4 Population rate equations

The detection rate for a population is

$$R_{det} = \int dz\,\frac{dV_c}{dz}\,\frac{R_{merger}(z)}{1+z}\,
p_{det}(z),$$

where $dV_c/dz$ is the comoving volume element, $R_{merger}(z)$ the
source-frame merger rate density, and $p_{det}(z)$ the detection
probability (function of masses, spins, orientation). Population
inference uses hierarchical Bayesian methods to recover
$R_{merger}(z)$, the mass distribution $p(m_1,m_2)$, spin distribution,
and redshift evolution from the detected catalog with selection effects.

## 6. Physical Mechanisms — Source Classes

### 6.1 Binary black hole mergers

**Formation channels:**
- **Isolated binary evolution:** two massive stars evolve, the first
  collapses to a BH, mass transfer and common-envelope phases tighten
  the orbit, the second collapses, and GW emission drives inspiral. This
  channel predicts low eccentricity, aligned spins (from tidal
  synchronization), and a mass distribution reflecting stellar winds and
  metallicity.
- **Dynamical formation:** in globular clusters, nuclear star clusters,
  and young massive clusters, BHs form binaries through
  three-body encounters and exchanges; predicts higher eccentricity,
  isotropic spins, and hierarchical mergers producing mass-gap BHs.
- **Primordial black holes (PBHs):** hypothetical early-universe
  collapse products; merger rate depends on PBH abundance and clustering;
  currently constrained by non-detection of sub-solar-mass events and by
  microlensing surveys (SPECULATIVE, but not excluded for
  $10$–$100\,M_\odot$ in narrow mass windows).
- **Hierarchical mergers:** remnants of previous BBH mergers retained in
  dense environments merge again, producing BHs in the
  $50$–$150\,M_\odot$ mass gap (relevant to GW190521).

**Observed population (O1–O4):** $\sim90$ confident BBH events; chirp
masses $5$–$40\,M_\odot$; component masses $5$–$90\,M_\odot$; redshifts
$z\lesssim1.1$; merger rate $R\approx17$–$44\,Gpc^{-3}yr^{-1}$ locally
(MULTI-OBSERVATION SUPPORTED). The mass distribution shows a peak near
$10\,M_\odot$, a decline toward higher masses, and evidence for a gap
near $45$–$65\,M_\odot$ (pair-instability supernova prediction) though
GW190521 components at $\sim85$ and $66\,M_\odot$ populate this gap —
possibly via hierarchical mergers.

**Waveform:** inspiral (PN) → merger (NR) → ringdown (QNM); duration in
band $0.1$–$10\,$s depending on total mass; no EM counterpart expected
(absent exotic scenarios like circumbinary disks — PRELIMINARY
non-detections constrain but do not exclude).

### 6.1a Formation-channel diagnostics from observables

The three main channels predict distinguishable signatures:

| Observable | Isolated binary | Dynamical | Primordial |
|------------|----------------|-----------|------------|
| Eccentricity at merger | $e\lesssim0.01$ | up to $e\sim0.1$–$1$ | depends on clustering |
| Spin alignment | $\chi_{eff}$ near 0 or positive | isotropic spins, $\chi_{eff}\sim0$ | unknown |
| Mass distribution | stellar-remnant masses, metallicity-dependent | hierarchical → mass-gap BHs | broad/monochromatic |
| Redshift evolution | follows star formation | follows cluster formation | cosmological |
| Host environment | field galaxies | dense clusters/nuclei | dark matter halos |

Current O1–O4 data show a mass distribution peaked near $10\,M_\odot$
with a high-mass tail; spin measurements are consistent with mostly-low
$\chi_{eff}$ but a sub-population shows positive $\chi_{eff}$ (aligned
spins) and some show precession. No confirmed eccentric mergers yet.
The emerging picture (MULTI-OBSERVATION SUPPORTED, INCOMPLETE) is a
mixture dominated by isolated evolution with a nonzero dynamical
contribution at high masses.

### 6.2 Binary neutron star mergers

**Formation:** isolated binary evolution through a common-envelope phase;
the first-born NS may be recycled by accretion (observed as a millisecond
pulsar in a binary, e.g., the progenitor of GW170817-like systems);
requires fine-tuned mass transfer to avoid premature collapse or tidal
disruption.

**Observed:** GW170817 (2017) is the only confident BNS detection to
date; component masses $1.17$–$1.60\,M_\odot$ each (total
$2.74^{+0.04}_{-0.01}\,M_\odot$); distance $40^{+8}_{-14}\,$Mpc;
inclination $\sim28\deg$. Merger rate inferred $R_{BNS}\sim
10$–$1700\,Gpc^{-3}yr^{-1}$ — consistent with but weakly constrained by
the single detection plus the galactic pulsar population.

**Waveform:** similar to BBH but with tidal deformability entering at
5PN and measurable late-inspiral phase shift; merger produces a
hypermassive NS or prompt collapse depending on total mass and EoS.

### 6.3 Neutron-star–black-hole mergers

**Formation:** isolated evolution where one star leaves a NS and the
other a BH; or dynamical capture. Mass-ratio distribution predicts
$1\,M_\odot$–$10\,M_\odot$ NSs with $3$–$50\,M_\odot$ BHs.

**Observed:** GW200115_042309 (2021) — first confident NSBH: component
masses $\sim1.9+6.3\,M_\odot$ (or $5.7+1.5$ — asymmetric), distance
$300^{+150}_{-110}\,$Mpc, no confirmed EM counterpart. GW190426_152155 is
a marginal candidate. NSBH merger rate $R\sim8$–$140\,Gpc^{-3}yr^{-1}$
(weakly constrained). Disruption of the NS occurs for low BH mass and
high BH spin; otherwise the NS is swallowed whole — determining whether
EM counterparts (kilonovae, GRBs) occur.

### 6.4 Mass-gap and exotic compact objects

**Lower mass gap ($\sim2$–$5\,M_\odot$):** predicted absence from
core-collapse physics (neutron stars max $\sim2.3\,M_\odot$; lightest BHs
from fallback $\sim5\,M_\odot$). GW190814's secondary ($2.59\pm0.08\,
M_\odot$) sits in this gap — could be a heavy NS, a light BH, or an exotic
object (quark star, boson star). GW200210_092254 is a marginal candidate [SPECULATIVE].

**Upper mass gap ($\sim65$–$135\,M_\odot$):** pair-instability supernovae
are predicted to leave no remnants in this range. GW190521's remnant
($\sim142\,M_\odot$) is the first confident detection of an
intermediate-mass BH seed; its progenitors ($\sim85$, $66\,M_\odot$) sit
at the gap's lower edge, consistent with hierarchical merger origin.

**Sub-solar / primordial candidates:** no confirmed detections; O1–O4
searches constrain PBH merger rates; sub-solar events would indicate
exotic physics.

### 6.5 Continuous-wave sources

**Spinning neutron stars:** a triaxial star with ellipticity $\epsilon$
emits at $f_{GW}=2f_{rot}$; amplitude $h_0\sim4\times10^{-25}(\epsilon/
10^{-6})(f/100\,Hz)^2(1\,kpc/d)$. Targeted searches of known pulsars
(e.g., Crab, Vela, nearby millisecond pulsars) set upper limits
$\epsilon\lesssim10^{-8}$–$10^{-9}$; all-sky searches cover unknown
parameters but are sensitivity-limited. No detections yet.

**Low-mass X-ray binaries (LMXBs):** accretion-driven quadrupole
asymmetries; Sco X-1 is a prime target (upper limits
$h_0\lesssim10^{-25}$ at its spin frequency). Accreting millisecond
X-ray pulsars (AMXPs) provide frequency targets.

**Other:** r-mode instabilities in hot young NSs; magnetar deformations.

### 6.6 Burst sources

**Core-collapse supernovae:** Galactic event at $\sim10\,$kpc would
produce $h\sim10^{-21}$–$10^{-20}$ bursts of unknown morphology;
extragalactic events are undetectable by current instruments. Rate
$\sim1$–$3$/century in the Milky Way; none detected yet. Next-generation
detectors may detect Andromeda's rate ($\sim0.01$/yr within range).

**Magnetar flares:** giant flares (e.g., SGR 1806-20, 2004) may emit
GWs via crustal fracture or magnetospheric instability; LIGO placed
upper limits on the 2004 event ($h\lesssim10^{-21}$ for certain
polarizations); future nearby events are the target.

**Pulsar glitches:** sudden spin-ups (e.g., Vela glitches every
$\sim2$–$3\,$yr) may excite oscillations emitting burst GWs;
upper limits from targeted searches exist but no detections.

### 6.7 Stochastic backgrounds

**Compact-binary background:** superposition of unresolved inspirals;
predicted $\Omega_{GW}\propto f^{2/3}$ with amplitude
$\Omega_{GW}(25\,Hz)\sim10^{-9}$–$10^{-10}$ for astrophysical populations;
LIGO–Virgo O1–O3 upper limits approach this prediction; O4 may detect
or tightly constrain it.

**Cosmological backgrounds:** inflation (nearly scale-invariant,
$\Omega_{GW}\sim10^{-15}$–$10^{-16}$ in LIGO band), first-order phase
transitions (peaked spectra), cosmic strings (broadband,
$\Omega_{GW}\propto f^0$ to $f^{-1}$), primordial black hole mergers
(mass-dependent peaks). All undetected; LIGO–Virgo constrain
$\Omega_{GW}\lesssim10^{-9}$ in band.

**Nanohertz PTA background:** NANOGrav/EPTA/PPTA/IPTA detect a
Hellings–Downs-correlated signal consistent with SMBHB binaries;
amplitude $\Omega_{GW}\sim10^{-9}$ at $f\sim$yr$^{-1}$; individual
sources not yet resolved.

**LISA Galactic foreground:** tens of millions of double white dwarfs
produce a guaranteed foreground at mHz frequencies; LISA will resolve
thousands individually and subtract the rest — a guaranteed detection.

### 6.8 Exotic and speculative sources

- **Cosmic strings:** topological defects from early-universe phase
  transitions; cusps and kinks emit bursts; stochastic background from
  string networks; constrained by LIGO–Virgo ($G\mu\lesssim10^{-11}$–
  $10^{-9}$ for standard models; PRELIMINARY, model-dependent) [PRELIMINARY].
- **Domain walls / textures:** collapse emits GWs; similar constraints.
- **Primordial black holes:** if abundant, their mergers contribute to
  the background and individual events; constrained by non-detection of
  sub-solar masses and by microlensing (EROS, OGLE, Subaru-HSC).
- **Axion clouds / superradiance:** rotating BHs can grow bosonic field
  clouds emitting continuous GWs at specific frequencies; constrained
  by LIGO–Virgo non-detections for $10^{-13}$–$10^{-11}\,$eV axions.
- **Wormholes / exotic compact objects:** speculative; no observational
  motivation beyond theoretical curiosity.

### 6.9 Space-band and multi-band sources (LISA, DECIGO, PTA)

**Supermassive black hole binaries (SMBHBs):** binaries of
$10^6$–$10^9\,M_\odot$ SMBHs at $z\lesssim10$ emit in the LISA band
($10^{-4}$–$10^{-1}\,$Hz) months to years before merger; LISA will detect
$\sim10$–$100$ mergers and thousands of earlier-inspiral systems.
PTAs probe the same population at earlier inspiral ($f\sim$nHz,
$10^{-9}$–$10^{-7}\,$Hz) — the NANOGrav/EPTA/PPTA background is the
incoherent sum of many such binaries. Individual PTA sources may be
resolved in the late 2020s–2030s.

**Extreme-mass-ratio inspirals (EMRIs):** stellar-mass compact objects
($1$–$10\,M_\odot$) inspiraling into $10^5$–$10^7\,M_\odot$ SMBHs emit
$\sim10^5$–$10^6$ cycles in the LISA band, encoding the SMBH's mass,
spin, and multipole structure with exquisite precision — a direct test
of the Kerr hypothesis and a probe of galactic nuclei. Expected LISA
detection rate $\sim10$–$10^3$/yr depending on astrophysical assumptions
(MULTI-OBSERVATION SUPPORTED rate uncertainty; no detections yet).

**Galactic binaries for LISA:** tens of millions of double white dwarfs
(DWDs) in the Milky Way produce a guaranteed mHz foreground;
$\sim10^4$–$10^5$ will be individually resolvable; LISA will subtract
the foreground to reveal extragalactic sources. Also double neutron
stars and NS–WD binaries in the Galaxy.

**Stellar-mass BBH multiband:** a $30+30\,M_\odot$ BBH enters the LISA
band $\sim$years before merger at $f\sim$mHz; LISA can detect it years
in advance, providing early warning for ground-based follow-up and
precise localization — a new observational window opening in the 2030s [DIRECTLY OBSERVED].

**DECIGO/BBO decihertz band:** $0.1$–$10\,$Hz fills the gap between LISA
and ground; would detect stellar-mass BBH inspirals months before
merger, IMBH mergers, and provide precision cosmology via standard
sirens out to high redshift. No approved mission yet (concept stage).

## 7. Classification Systems

| Class | Frequency band | Duration | Current status |
|-------|---------------|----------|----------------|
| BBH merger | 10–1000 Hz | 0.1–10 s | Detected (O1–O4, ~90 events) |
| BNS merger | 10–1500 Hz | 0.5–30 s | 1 confident (GW170817) |
| NSBH merger | 10–800 Hz | 0.5–10 s | 1 confident (GW200115) |
| Mass-gap event | 30–500 Hz | <1 s | Candidates (GW190814) |
| Continuous wave | 10–2000 Hz | years | None detected; upper limits |
| Burst | 30–2000 Hz | ms–s | None detected; upper limits |
| CBC background | 10–1000 Hz | continuous | O4 pending; predicted |
| Cosmological BG | all bands | continuous | None detected; constrained |
| PTA background | nHz | years-decades | Detected (NANOGrav 2023+) |
| LISA foreground | mHz | years | Predicted guaranteed |

## 8. Observational Evidence

- **Direct detections:** GW150914 (BBH), GW170817 (BNS+EM),
  GW200115_042309 (NSBH), GW190521 (high-mass BBH), GW190814
  (mass-gap secondary). DIRECTLY OBSERVED.
- **Population statistics:** mass, spin, redshift distributions from
  O1–O4 catalogs; merger rates with uncertainties. MULTI-OBSERVATION
  SUPPORTED.
- **PTA background:** Hellings–Downs correlation in NANOGrav 15-yr,
  EPTA DR2, PPTA DR3, IPTA DR2. STRONGLY SUPPORTED INCOMPLETE.
- **Non-detections:** continuous waves, bursts, sub-solar masses,
  eccentricity population, electromagnetic counterparts to most BBH
  events. DIRECTLY OBSERVED null results.
- **Indirect evidence:** binary pulsar orbital decay (PSR B1913+16)
  confirms quadrupole radiation and BNS-like systems exist.
  MULTI-OBSERVATION SUPPORTED.

## 9. Experimental Methods

- **Matched filtering** for CBCs (template banks over mass, spin,
  eccentricity).
- **Excess-power / coherent WaveBurst** methods for unmodeled bursts.
- **Targeted CW searches** for known pulsars (ephemeris-based).
- **All-sky CW searches** (SkyHough, FrequencyHough, Weave).
- **Cross-correlation** for stochastic backgrounds (two-detector
  overlap reduction function).
- **PTA timing** for nanohertz GWs (correlated timing residuals).
- **Multi-messenger follow-up:** GW triggers → EM (optical, X-ray,
  gamma-ray, radio, neutrino) counterpart searches.

## 10. Instrumentation and Measurement

Detector sensitivity determines which sources are accessible:

- **Advanced LIGO/Virgo/KAGRA:** $h_{rms}\sim10^{-23}/\sqrt{Hz}$ near
  $100\,$Hz; BNS horizon $\sim150$–$200\,$Mpc; BBH horizon
  $\sim1$–$5\,$Gpc depending on mass; no sensitivity below $10\,$Hz
  (seismic wall) or above $\sim10\,$kHz.
- **LISA (planned ~2034):** mHz band; SMBHBs to $z\sim10$; EMRIs;
  Galactic double white dwarfs (guaranteed foreground); stellar-mass
  BBH inspirals hours–days before merger (multiband with ground).
- **DECIGO/BBO (concepts):** decihertz band; intermediate-mass and
  stellar-mass BBH at high redshift; cosmological sirens.
- **PTAs (NANOGrav/EPTA/PPTA/IPTA):** nanohertz band; SMBHB binaries
  $10^8$–$10^{10}\,M_\odot$ at $z\lesssim2$; stochastic background;
  continuous waves from individual nearby SMBHBs.
- **Third-generation ground (Einstein Telescope, Cosmic Explorer):**
  $10\times$ strain improvement; BNS to $z\sim2$; IMBH mergers;
  high-redshift cosmology.

## 11. Theoretical Models

- **Population synthesis codes:** COMPAS, COSMIC, MOBSE, StarTrack —
  evolve binary populations through stellar evolution, mass transfer,
  supernova kicks, and GW inspiral to predict merger rates and
  distributions.
- **Dynamical models:** CMC (cluster Monte Carlo), direct N-body —
  predict dynamical BBH formation, hierarchical mergers, eccentricity.
- **Waveform models:** IMRPhenomX, SEOBNRv5, TEOBResumS, NRSurrogate —
  interpolate PN+NR results for parameter estimation.
- **Tidal models:** parameterized EOS-insensitive relations (e.g.,
  $\Lambda(m)$ fits) connecting GW observables to neutron-star radii.

## 12. Important Discoveries

- **GW150914 (2015):** first BBH; masses $35+29\,M_\odot$; confirmed
  stellar-mass BH binaries exist and merge within Hubble time [OBSERVATIONALLY INFERRED].
- **GW170817 (2017):** first BNS; EM counterpart AT2017gfo; kilonova;
  r-process nucleosynthesis; $H_0$ measurement; confirmed BNS mergers
  produce heavy elements.
- **GW200115_042309 (2021):** first confident NSBH; established the
  NSBH channel exists; no confirmed EM counterpart (consistent with
  direct capture or low ejecta).
- **GW190521 (2019):** most massive BBH; remnant $\sim142\,M_\odot$ in
  the IMBH range; possible hierarchical origin.
- **GW190814 (2019):** mass-gap secondary $2.59\,M_\odot$; challenges
  formation models.
- **NANOGrav 15-year (2023):** nanohertz stochastic background; first
  evidence for SMBHB mergers as a GW source class.
- **GW190425 (2020):** second BNS candidate; total mass $3.4\,M_\odot$
  — heavier than GW170817; no EM counterpart detected.

## 13. Major Scientific Contributors

- **Theoretical:** Kip Thorne, Sterl Phinney, Vicky Kalogera, Krzysztof
  Belczynski, Ilya Mandel, Scott Gaudi, Fred Rasio (dynamics),
 reuven O. — population synthesis community.
- **Observational:** LIGO Scientific Collaboration, Virgo Collaboration,
  KAGRA Collaboration — detection, parameter estimation, population
  inference.
- **Multi-messenger:** Fermi-GBM, INTEGRAL, Swope/DLT40, DECam, HST,
  VLA — EM counterpart searches.
- **PTA:** NANOGrav, EPTA, PPTA, IPTA — nanohertz background.

## 14. Important Objects and Systems

- **PSR B1913+16:** Hulse–Taylor binary; progenitor template for BNS.
- **GW150914, GW170817, GW190521, GW190814, GW200115_042309:** landmark
  events.
- **SMBHB candidates:** individual sources in PTA data (e.g., candidates
  in NANOGrav/EPTA catalogs; PRELIMINARY).
- **Progenitor systems:** galactic BNS systems (B1913+16, B1534+12,
  J0737-3039); NS–BH candidates (none confirmed in galaxy yet);
  high-mass X-ray binaries as BBH progenitor analogs.
- **Host galaxies:** NGC 4993 (GW170817); identified hosts for several
  O3 events via galaxy catalogs.

## 15. Representative Case Studies

**GW170817 end-to-end:** inspiral signal $\sim100$ s in band → chirp
mass $1.186\,M_\odot$ → total mass $2.74\,M_\odot$ → tidal deformability
constrains NS radius $R\lesssim13\,$km → merger → kilonova AT2017gfo
(optical/NIR, $r$-process) → short GRB 170817A → jet afterglow →
$H_0=70^{+12}_{-8}\,km/s/Mpc$ → confirms BNS as r-process site and
standard siren.

**GW190521 hierarchical interpretation:** components $85^{+21}_{-14}$ and
$66^{+17}_{-18}\,M_\odot$ — both in/near pair-instability gap; remnant
$142^{+28}_{-16}\,M_\odot$; spin $\chi_f\approx0.72$ (high, consistent
with merger origin); proposed channel: previous BBH merger in dense
cluster → second-generation BH → this merger. Status: STRONGLY SUPPORTED
INCOMPLETE — alternative channels ( Population III stars, stellar
collisions) not excluded.

**NANOGrav 15-year analysis:** 67 pulsars with $>3\,$yr timing baselines;
common-spectrum process with Hellings–Downs angular correlation;
amplitude $A_{GW}\approx(2$–$6)\times10^{-15}$ at $f=1/yr$; consistent
with SMBHB population synthesis; individual sources not yet resolved.

## 16. Current Research

- **O4/O5 catalogs:** hundreds of events; population inference at
  percent-level precision; redshift evolution; spin–mass correlations.
- **Multiband GW astronomy:** LISA detection of stellar-mass BBH
  inspirals years before ground-merger enables early-warning and
  multimessenger campaigns.
- **Third-generation detectors:** Einstein Telescope (Europe), Cosmic
  Explorer (US), NEMO (Australia) — science cases for IMBH, high-z
  cosmology, continuous waves, bursts.
- **PTA individual-source resolution:** IPTA DR3+ aims to resolve
  individual SMBHBs; multi-wavelength searches for host galaxies.
- **Population synthesis refinement:** metallicity-dependent rates;
  common-envelope efficiency; natal-kick distributions; dynamical
  channel contributions.

## 17. Competing Theories

- **BBH formation dominance:** isolated vs. dynamical — current data
  mildly favor isolated for low-spin events but cannot exclude dynamical
  for high-mass/high-spin subsets. CONTESTED.
- **Mass-gap origin:** hierarchical merger vs. exotic stellar physics
  (e.g., pulsational pair-instability with partial fallback) vs.
  primordial. CONTESTED.
- **NANOGrav signal:** SMBHB background vs. cosmological (cosmic strings,
  phase transitions, primordial BHs). The HD correlation is agnostic to
  source; spectral shape mildly favors SMBHB. STRONGLY SUPPORTED
  INCOMPLETE.
- **NSBH EM counterparts:** direct-capture (no EM) vs. tidal disruption
  (kilonova) depends on BH mass/spin — current single detection
  consistent with either. UNKNOWN.

## 18. Uncertainties and Observational Limitations

- **Rate uncertainties:** BNS rate spans an order of magnitude due to
  single detection; NSBH poorly constrained.
- **Selection effects:** catalogs are flux-limited; low-mass, high-
  redshift, edge-on systems are underrepresented.
- **Spin measurements:** precession poorly constrained for most events;
  $\chi_{eff}$ only.
- **Sky localization:** tens–hundreds deg$^2$ for most events; limits
  EM follow-up and host identification.
- **Distance–inclination degeneracy:** standard sirens without EM
  counterparts have large distance uncertainties.
- **Waveform systematics:** PN/NR/EOB mismatches at high mass/spin.
- **PTA confusion noise:** unresolved SMBHB confusion limits individual
  source extraction.

## 19. Unsolved Problems

- What fraction of BBHs form dynamically vs. in isolation?
- Do NSBH mergers produce EM counterparts, and under what conditions?
- What is the origin of the mass-gap events (GW190814, GW190521)?
- What is the nanohertz background composed of — SMBHBs, cosmological,
  or both?
- Do continuous-wave sources exist at detectable amplitudes?
- What is the cosmological stochastic background level?
- Do intermediate-mass black holes ($10^2$–$10^5\,M_\odot$) exist and
  merge?
- Can multiband (LISA + ground) observations constrain formation
  channels?

## 20. Interdisciplinary Relationships

Connects to stellar evolution (14_STELLAR_EVOLUTION_AND_DEATH) for
progenitor channels; compact objects (15_COMPACT_OBJECTS) for NS/BH
physics; nuclear physics (26_ASTROCHEMISTRY) for EoS and r-process;
cosmology (20_COSMOLOGY) for standard sirens and $H_0$; high-energy
astrophysics (23_PARTICLE_ASTROPHYSICS) for GRBs and neutrinos;
transient astronomy (25_TRANSIENT_ASTRONOMY) for counterpart searches;
and instrumentation (08_TELESCOPES_AND_INSTRUMENTATION) for detector
design.

## 21. Future Research Directions

- **O5 and beyond:** LIGO A+ sensitivity (~1.7× design), Virgo O5,
  KAGRA upgrades — hundreds of events/year.
- **Third-generation:** Einstein Telescope (2030s), Cosmic Explorer —
  orders-of-magnitude improvement; IMBH and high-z cosmology.
- **LISA (2034):** guaranteed Galactic foreground; SMBHB mergers to
  $z\sim10$; EMRIs; stellar-mass BBH early warnings.
- **PTA next generation:** SKA-era pulsar timing; individual SMBHB
  resolution; multi-wavelength counterpart searches.
- **Multiband campaigns:** LISA early-warning triggers for ground
  detectors; space-based precursor observations.
- **Population synthesis:** data-driven refinement with O4/O5 catalogs;
  metallicity and environment dependence.

## 22. Comprehensive Synthesis

Gravitational-wave sources span an enormous dynamic range — from
stellar-mass binaries chirping in seconds to supermassive binaries
shaping nanohertz backgrounds over gigayears. The field has progressed
from theoretical prediction (1960s–80s) to indirect confirmation
(binary pulsars, 1970s–90s) to direct detection (2015–present). The
current catalog of ~90+ confident events across BBH, BNS, NSBH, and
mass-gap classes demonstrates that compact-object mergers are common
cosmic events, not exotic rarities. The frontier is population
inference — understanding formation channels, mass gaps, spin
alignments, and redshift evolution — and multi-messenger follow-up to
connect GW sources to their astrophysical environments.

## 23. Bibliography

**Books**
- Sathyaprakash, B. S., & Schutz, B. F. "Physics, astrophysics and
  cosmology with gravitational waves," *Living Rev. Relativ.* 12, 2 (2009).
- Mandel, I., & Farmer, A. "Complications in compact binary population
  synthesis," *Publ. Astron. Soc. Aust.* 37, e014 (2020).
- Belczynski, K., et al. "The origin of black holes," *ApJ* 594, 370 (2003).

**Review articles**
- LIGO Scientific Collaboration & Virgo Collaboration. "GWTC-3: Compact
  binary coalescences," *Phys. Rev. X* 13, 041039 (2023).
- Mandel, I., & Broekgaarden, F. S. "Binary black hole formation
  channels," *Living Rev. Relativ.* 25, 1 (2022).
- Mapelli, M. "Formation channels of single and binary black holes,"
  *PNAS* 117, 9704 (2020).
- NANOGrav Collaboration. "The NANOGrav 15-year data set: Evidence for a
  gravitational-wave background," *ApJ Lett.* 951, L8 (2023).

**Original papers**
- Abbott, B. P., et al. "GW170817: Observation of gravitational waves
  from a binary neutron star inspiral," *Phys. Rev. Lett.* 119, 161101
  (2017).
- Abbott, R., et al. "GW190521: A binary black hole merger with a total
  mass of $150\,M_\odot$," *Phys. Rev. Lett.* 125, 101102 (2020).
- Abbott, R., et al. "GW190814: Gravitational waves from the coalescence
  of a $23\,M_\odot$ black hole with a $2.6\,M_\odot$ compact object,"
  *ApJ Lett.* 896, L44 (2020).
- The LIGO Scientific Collaboration, the Virgo Collaboration, and the
  KAGRA Collaboration. "GW200115: Observation of gravitational waves
  from a binary neutron star–black hole coalescence," *ApJ Lett.* 915,
  L5 (2021).

**Web resources**
- GWTC catalogs: https://www.gw-openscience.org/
- LIGO–Virgo–KAGRA public alerts: https://gracedb.ligo.org/
- NANOGrav data: https://nanograv.org/

## 24. Glossary

- **CBC:** compact binary coalescence.
- **BBH/BNS/NSBH:** binary black hole / binary neutron star /
  neutron-star–black-hole.
- **Chirp mass $\mathcal{M}$:** $(m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$.
- **IMBH:** intermediate-mass black hole ($10^2$–$10^5\,M_\odot$).
- **Mass gap:** predicted absence of compact objects in
  $2$–$5\,M_\odot$ and $65$–$135\,M_\odot$ ranges.
- **SGWB:** stochastic gravitational-wave background.
- **Standard siren:** GW source used as distance indicator.
- **Tidal deformability $\Lambda$:** NS response to companion's tidal
  field, encoding EoS.

## 25. Equation and Symbol Index

| Symbol | Meaning | Units |
|--------|---------|-------|
| $\mathcal{M}$ | chirp mass | $M_\odot$ |
| $\eta$ | symmetric mass ratio | dimensionless |
| $d_L$ | luminosity distance | Mpc/Gpc |
| $f_{GW}$ | GW frequency | Hz |
| $f_{ISCO}$ | innermost stable circular orbit frequency | Hz |
| $R_{merger}$ | merger rate density | Gpc$^{-3}$yr$^{-1}$ |
| $p_{det}$ | detection probability | dimensionless |
| $\Omega_{GW}$ | GW energy density fraction | dimensionless |
| $h_0$ | strain amplitude | dimensionless |
| $\epsilon$ | NS ellipticity | dimensionless |

## 26. Suggested Further Study

Begin with the LVK population papers (GWTC-3) for the observational
catalog; Mandel & Farmer (2020) for population-synthesis methodology;
Mapelli (2020) for formation channels; NANOGrav 15-year papers for the
PTA background. Prerequisites: binary stellar evolution, compact-object
physics, and gravitational-wave theory.

## 27. Population inference and the astrophysical merger rate

The rapidly growing catalog of gravitational-wave detections — over
a hundred confident events in the GWTC-3 catalog alone, with O4
adding dozens more — has transformed gravitational-wave astronomy
from discovery science into precision population astrophysics.
Population inference fits the observed distribution of source
parameters — masses, spins, redshifts, and orbital eccentricities —
to models of the underlying astrophysical population, accounting for
the detector's selection effects (heavier, closer, and higher-spin
systems are easier to detect). The inferred merger-rate density at
redshift zero is approximately tens of events per cubic gigaparsec
per year for binary black holes, with substantial uncertainty
dominated by the small-number statistics of the most massive systems
and the uncertain redshift evolution of the rate [MULTI-OBSERVATION
SUPPORTED].

The mass distribution of merging black holes exhibits several
features that constrain formation channels. The primary-mass
spectrum rises steeply toward lower masses, peaks around ~10 M⊙,
and declines at higher masses; a notable feature is the apparent
dearth of systems with primary masses between ~45 and ~50 M⊙,
interpreted as the pair-instability supernova mass gap, though the
sharpness and exact location of the gap remain debated [CONTESTED].
The secondary-mass distribution shows evidence for a feature near
~10 M⊙ and a possible excess of systems with mass ratios near unity,
both of which may reflect the physics of mass transfer and common-
envelope evolution in the progenitor binaries. The spin distribution
is broad, with effective spins clustered near zero (suggesting
negligible natal spin or efficient spin-down during isolated
binary evolution) but with a tail toward positive values (suggesting
accretion-induced spin-up or preferential alignment of natal spins
in some channels).

The redshift evolution of the merger rate provides constraints on
the delay-time distribution — the time between star formation and
merger — and on the relative contributions of different formation
channels. The rate appears to increase with redshift, roughly
tracking the star-formation rate but with a shallower slope,
suggesting a mix of short-delay (prompt) and long-delay (delayed)
mergers. Field binaries are expected to have delay times of
hundreds of megayears to the age of the universe, while dynamical
formation in dense stellar environments (globular clusters, nuclear
star clusters) produces shorter delays and a different mass and
spin signature. The detection of eccentric mergers, precessing
systems, or mergers in globular clusters would provide direct
evidence for the dynamical channel; current data are consistent with
a predominantly field population but cannot yet exclude a
significant dynamical contribution [STRONGLY SUPPORTED INCOMPLETE].
Future observing runs and next-generation detectors will expand the
catalog by orders of magnitude, enabling precision measurements of
the mass function, spin distribution, and redshift evolution that
will distinguish between competing formation scenarios and
constrain the contribution of exotic channels such as primordial
black holes and hierarchical triples.
