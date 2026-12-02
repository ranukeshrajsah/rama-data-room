---
domain_id: AA-GW-421
title: Neutron Star–Black Hole Mergers
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: gravitational_waves_specialist
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, SPECULATIVE, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/24_GRAVITATIONAL_WAVES/neutron_star_black_hole_mergers.md
document_type: document
last_reviewed: 2026-11-24
---

# Neutron Star–Black Hole Mergers

## Abstract

Neutron star–black hole (NSBH) mergers are coalescences of a neutron
star with a stellar-mass black hole, occupying the mass-ratio regime
between binary neutron stars and binary black holes. GW200115_042309 —
detected January 15, 2020 — is the first confident NSBH event, with
component masses $\sim1.9+6.3\,M_\odot$ at $\sim300\,$Mpc and no
confirmed electromagnetic counterpart. This treatise covers NSBH
formation channels, the physics of tidal disruption versus direct
capture (determining whether electromagnetic counterparts occur), the
observed population (merger rates, mass distributions, spin
measurements), the connection to short gamma-ray bursts and kilonovae,
and the open questions of NSBH demographics and multi-messenger
signatures. Related treatises: `binary_black_hole_mergers.md`,
`binary_neutron_star_mergers.md`, `electromagnetic_counterparts.md` [OBSERVATIONALLY INFERRED].

**Keywords:** NSBH merger, neutron star–black hole, GW200115,
tidal disruption, direct capture, mass ratio, short GRB, kilonova,
black hole spin, population synthesis.

## 1. Definition and Scope

A neutron star–black hole (NSBH) merger is the coalescence of a neutron
star ($1$–$2.3\,M_\odot$, radius $10$–$13\,$km) with a black hole
($\sim3$–$50\,M_\odot$ for stellar-mass BHs). The defining physics is
the competition between tidal forces (which may disrupt the NS before
contact, producing ejecta and EM counterparts) and direct capture
(the NS is swallowed whole, producing only GWs). This treatise covers
the observational status (one confident detection), formation channels,
the disruption/capture boundary in the parameter space of BH mass,
spin, and mass ratio, population rates, and multi-messenger prospects.
Intermediate-mass BH companions ($>50\,M_\odot$) are treated in the
space-based and IMBH sections.

## 2. Historical Origins

NSBH systems were predicted theoretically before detection: population
synthesis models (e.g., Belczynski et al. 2002; Dominik et al. 2012)
estimated merger rates $\sim1$–$100\,Gpc^{-3}yr^{-1}$. The first
confident detection, GW200115_042309, came from the LIGO–Virgo O3 run
in early 2020, published in 2021. Earlier marginal candidates
(GW190426_152155) were later retracted or downgraded. The discovery
established that NSBH mergers occur in nature and opened a new
multi-messenger search channel.

## 3. Development of Understanding

- **Pre-2020:** theoretical predictions; population synthesis rates;
  searches in O1–O2 found no confident events (upper limits
  $R_{NSBH}\lesssim100$–$1000\,Gpc^{-3}yr^{-1}$).
- **2020:** GW200115_042309 detection; parameter estimation;
  follow-up searches found no confirmed EM counterpart.
- **2021–2023:** population analysis with O3 catalog; rate estimates;
  refined disruption/capture criteria; upper limits on EM counterparts [DIRECTLY OBSERVED].
- **2023–2025:** O4 continued non-detections; improved constraints;
  theoretical work on jet formation and ejecta for NSBH mergers.

## 4. Fundamental Physical Principles

1. **Mass ratio and tidal forces:** the tidal force on the NS scales
   as $F_{tidal}\propto m_{BH}R_{NS}^5/a^6$; for fixed $a$, heavier BHs
   exert stronger tides but also have larger horizons — the competition
   determines disruption vs. capture.
2. **Disruption criterion:** the NS is tidally disrupted if the tidal
   radius $r_{tidal}\approx R_{NS}(m_{BH}/m_{NS})^{1/3}$ exceeds the
   innermost stable circular orbit (ISCO) radius $r_{ISCO}=GM_{BH}/
   c^2\times f(a_{BH})$ (where $f$ depends on BH spin). For non-spinning
   BHs, disruption requires $m_{BH}\lesssim3$–$5\,M_\odot$ (roughly);
   for maximally spinning BHs, disruption extends to $\sim10$–$15\,M_\odot$ [MULTI-OBSERVATION SUPPORTED].
3. **Spin dependence:** prograde BH spin reduces ISCO radius, allowing
   closer approach and stronger tides — increasing disruption
   probability. Retrograde spin has the opposite effect.
4. **Ejecta and EM signatures:** if disruption occurs, tidal tails and
   disk winds eject neutron-rich material producing kilonovae;
   accretion onto the BH may launch a relativistic jet producing a
   short GRB.
5. **GW waveform:** the inspiral is controlled by chirp mass
   $\mathcal{M}$ and mass ratio $q=m_{NS}/m_{BH}$; tidal effects enter
   if disruption occurs before merger; the waveform is sensitive to
   BH spin through spin–orbit coupling.
6. **Direct capture:** for most of the parameter space (heavy BH,
   low spin), the NS is swallowed whole; only GWs are produced — a
   "dark" merger.

## 5. Mathematical Foundations

### 5.1 Tidal disruption criterion

The tidal radius (where tidal forces overcome NS self-gravity) is

$$r_{tidal} = R_{NS}\left(\frac{m_{BH}}{m_{NS}}\right)^{1/3}.$$

The ISCO radius for a Kerr BH with dimensionless spin $a_{BH}$ is

$$r_{ISCO} = \frac{GM_{BH}}{c^2}\left[3 + Z_2 - \sqrt{(3-Z_1)(3+Z_1+2Z_2)}\right],$$

where $Z_1=1+(1-a_{BH}^2)^{1/3}[(1+a_{BH})^{1/3}+(1-a_{BH})^{1/3}]$ and
$Z_2=\sqrt{3a_{BH}^2+Z_1^2}$. For $a_{BH}=0$, $r_{ISCO}=6GM/c^2$; for
$a_{BH}=0.998$, $r_{ISCO}\approx1.24GM/c^2$.

Disruption occurs if $r_{tidal}>r_{ISCO}$, giving the critical BH mass

$$m_{BH,crit}\approx m_{NS}\left(\frac{R_{NS}c^2}{GM_{NS}f(a_{BH})}\right)^3,$$

where $f(a_{BH})=r_{ISCO}c^2/(GM_{BH})$. For $m_{NS}=1.4\,M_\odot$,
$R_{NS}=12\,$km, non-spinning BH: $m_{BH,crit}\approx3$–$5\,M_\odot$;
for $a_{BH}=0.9$: $\sim8$–$12\,M_\odot$. These are approximate;
detailed NR simulations give somewhat different boundaries (Foucart
et al. 2018; Dietrich et al. 2017).

### 5.2 Waveform parameters

The NSBH inspiral is characterized by $m_1$ (BH), $m_2$ (NS), spins
$\chi_1,\chi_2$, distance $d_L$, inclination $\iota$, sky position.
Key differences from BBH:
- **Mass ratio:** $q\sim0.1$–$0.5$ typical; asymmetric waveforms with
  higher harmonics.
- **Tidal effects:** present only if disruption occurs; encoded in
  phase at 5PN+ order.
- **BH spin:** strongly affects both dynamics and disruption
  probability; spin measurements are challenging for low-mass-ratio
  systems.
- **Eccentricity:** dynamical channels may produce eccentric NSBH
  mergers.

### 5.3 Merger rate and detection volume

The detection volume for NSBH mergers depends on the chirp mass
$\mathcal{M}$ and mass ratio; asymmetric systems have lower chirp mass
for fixed total mass, reducing horizon distance. For GW200115
($\mathcal{M}\approx2.4\,M_\odot$), horizon $d_{hor}\sim200$–$400\,$Mpc
— smaller than for BBH but larger than for equal-mass BNS.

The merger rate is inferred from the single detection plus non-
detections via Poisson statistics:

$$R_{NSBH} = \frac{N_{det}}{VT_{obs}\langle p_{det}\rangle},$$

where $V$ is the sensitive volume, $T_{obs}$ the observing time, and
$\langle p_{det}\rangle$ the average detection probability. With one
detection in O3, $R_{NSBH}\approx10$–$140\,Gpc^{-3}yr^{-1}$
(MULTI-OBSERVATION SUPPORTED, large uncertainty).

### 5.4 Worked example: GW200115 chirp mass and distance

For GW200115, taking $m_{BH}=6.3\,M_\odot$, $m_{NS}=1.5\,M_\odot$:
$\mathcal{M}=(6.3\times1.5)^{3/5}/(6.3+1.5)^{1/5}=(9.45)^{0.6}/
(7.8)^{0.2}\approx3.85/1.51=2.55\,M_\odot$. At $f=100\,$Hz the
quadrupole amplitude for $d_L=300\,$Mpc:
$(G\mathcal{M}/c^2)^{5/3}=(2.55\times1.477\,km)^{5/3}\approx8.9\times
10^5\,m^{5/3}$; $(\pi f/c)^{2/3}\approx1.03\times10^{-4}\,m^{-2/3}$;
$h_0\approx(4/9.26\times10^{24})\times8.9\times10^5\times1.03\times10^{-4}
\times(\text{orientation}\sim0.3)\approx1.2\times10^{-23}$ per cycle [MULTI-OBSERVATION SUPPORTED].
With $N_{cyc}\sim10^3$–$10^4$ cycles, $h_c\sim4\times10^{-22}$–
$1.2\times10^{-21}$ — consistent with the observed SNR $\sim11$ at
$300\,$Mpc. The lower chirp mass relative to BBH explains the smaller
horizon distance and lower detection rate.

### 5.5 EM counterpart detectability

For disruptive NSBH mergers, the kilonova luminosity depends on ejecta
mass ($10^{-3}$–$10^{-1}\,M_\odot$) and velocity ($0.1$–$0.3\,c$);
peak absolute magnitude $M_{peak}\sim-15$ to $-17$ — fainter than
BNS kilonovae due to smaller ejecta mass and possible disk-wind
dominance. At $300\,$Mpc (GW200115 distance), apparent magnitude
$m\sim22$–$24$ — detectable by deep surveys but challenging for
wide-field searches. Short GRBs from NSBH mergers would have
$E_{iso}\sim10^{46}$–$10^{49}\,$erg — detectable by Fermi-GBM for
nearby events but the jet must be pointed toward us (beaming fraction
$\sim1\%$–$10\%$).

## 6. Physical Mechanisms

### 6.1 Formation channels

**Isolated binary evolution:** a massive star ($\gtrsim20\,M_\odot$)
evolves to a BH while its companion ($8$–$20\,M_\odot$) evolves to a
NS; requires fine-tuned mass transfer to avoid premature collapse or
tidal disruption of the NS progenitor. Common-envelope phase needed to
tighten orbit sufficiently for GW merger within Hubble time.

**Dynamical formation:** in dense clusters, a NS and BH formed
independently can pair through three-body encounters; predicts higher
eccentricity and isotropic spins.

**Hierarchical scenarios:** NS captured by a BH in AGN disk or cluster
center; or NS–BH formed from previous merger remnant + NS.

### 6.2 Merger outcomes

- **Tidal disruption:** NS disrupted before contact; produces ejecta
  ($10^{-3}$–$10^{-1}\,M_\odot$), kilonova, possible short GRB.
- **Direct capture:** NS swallowed whole; only GWs; no EM counterpart.
- **Marginal disruption:** partial disruption; weak EM signatures.

For GW200115 ($m_{BH}\approx6.3\,M_\odot$, $m_{NS}\approx1.9\,M_\odot$,
BH spin poorly constrained), the outcome was likely direct capture or
marginal disruption — consistent with no detected EM counterpart
(MULTI-OBSERVATION SUPPORTED, model-dependent).

### 6.3 Electromagnetic counterparts

If disruption occurs:
- **Kilonova:** thermal emission from r-process decay in ejecta;
  similar to BNS kilonovae but possibly fainter/less massive.
- **Short GRB:** jet launched from accretion disk around BH;
  requires sufficient ejecta/disk mass.
- **Afterglow:** synchrotron emission from jet–ISM interaction.
- **Neutrinos:** MeV neutrinos from disk; difficult to detect.

If direct capture: no EM counterpart ("dark" merger).

## 7. Classification Systems

**By BH mass:**
- Low-mass BH ($3$–$5\,M_\odot$): disruption likely for non-spinning
- Intermediate ($5$–$15\,M_\odot$): disruption depends on spin
- High-mass ($>15\,M_\odot$): direct capture likely

**By mass ratio:**
- Symmetric-ish ($q>0.3$): rare; requires low-mass BH or heavy NS
- Typical ($q\sim0.1$–$0.3$): GW200115 regime
- Extreme ($q<0.1$): heavy BH + light NS

**By spin:**
- Non-spinning ($a_{BH}=0$): disruption only for lowest BH masses
- Moderate spin ($a_{BH}\sim0.5$): extended disruption range
- High spin ($a_{BH}>0.9$): disruption up to $\sim10\,M_\odot$ BHs

**By outcome:**
- Disruptive: EM counterparts possible
- Capturing: GW-only
- Marginal: weak EM signatures

## 8. Observational Evidence

### 8.1 GW200115_042309

- **Detection:** January 15, 2020, 04:23:17 UTC; LIGO Hanford +
  Livingston + Virgo; SNR $\sim11$.
- **Component masses:** $m_{BH}=5.7^{+1.8}_{-2.1}\,M_\odot$ (or
  $m_{BH}=6.3^{+1.5}_{-1.6}$ depending on convention),
  $m_{NS}=1.5^{+0.9}_{-0.4}\,M_\odot$ (or $1.9^{+0.3}_{-0.2}$);
  asymmetric mass ratio $q\sim0.25$.
- **Distance:** $d_L=300^{+150}_{-110}\,$Mpc; redshift $z\sim0.07$.
- **Sky localization:** $774\,deg^2$ (poor, due to low SNR and
  mass-ratio).
- **Spin:** BH spin poorly constrained; $\chi_{eff}$ consistent with 0.
- **EM counterparts:** none confirmed despite extensive follow-up;
  consistent with direct capture or off-axis jet.

### 8.2 GW190426_152155

Marginal NSBH candidate from O3; component masses $\sim1.5+2.6\,M_\odot$
— both in mass-gap range; significance $<3\sigma$; retracted/downgraded
in later catalogs. Illustrates the difficulty of detecting low-SNR,
low-mass-ratio events.

### 8.3 Upper limits and non-detections

- O1–O2: no confident NSBH; upper limits $R_{NSBH}\lesssim100$–
  $1000\,Gpc^{-3}yr^{-1}$.
- O3: one confident detection; rate $R_{NSBH}\approx10$–$140\,
  Gpc^{-3}yr^{-1}$.
- O4: continued non-detections; improved constraints.
- EM follow-up: no confirmed counterparts for GW200115 despite
  deep optical/NIR/X-ray/radio searches.

### 8.4 Galactic NS–BH candidates

No confirmed NS–BH binaries in the Milky Way yet; candidate systems
under study (e.g., some high-mass X-ray binaries). The absence of
Galactic NSBH systems is consistent with short merger timescales —
they merge before we can observe them as binaries.

## 9. Experimental Methods

- **GW detection:** matched filtering with NSBH templates; dedicated
  pipelines for low-mass-ratio systems.
- **Parameter estimation:** Bayesian inference with NSBH waveform
  models (IMRPhenomNSBH, SEOBNRv4_ROM_NSBH, TEOBResumS).
- **EM follow-up:** same as BNS — optical/NIR tiling, X-ray, radio,
  gamma-ray searches.
- **Population inference:** hierarchical Bayesian modeling with
  NSBH-specific selection functions.
- **Disruption studies:** numerical relativity simulations mapping
  the disruption/capture boundary.

## 10. Instrumentation and Measurement

NSBH mergers are detected by the same ground-based network as BBH/BNS:

- **LIGO Hanford/Livingston, Virgo, KAGRA:** NSBH horizon
  $\sim200$–$400\,$Mpc for typical parameters; smaller than BBH
  (lower chirp mass) but larger than equal-mass BNS (higher total mass
  for fixed chirp mass).
- **Gamma-ray:** Fermi-GBM, INTEGRAL, Swift-BAT — search for short
  GRBs coincident with NSBH triggers.
- **Optical/NIR:** wide-field surveys (ZTF, ATLAS, DECam, VISTA) —
  kilonova searches.
- **Radio:** VLA, ATCA, MeerKAT — afterglow searches.
- **Neutrinos:** IceCube, Super-K — MeV neutrino upper limits.

## 10a. Multi-messenger prospects and future detectability

**Next-generation GW detectors:** Einstein Telescope and Cosmic
Explorer will extend the NSBH horizon to $z\sim1$–$2$, increasing the
detection rate by a factor of $\sim30$–$100$. At that rate
($\sim10^3$–$10^4$ events/yr), even rare EM counterparts will be
detected routinely, and the population statistics will constrain
formation channels at percent level.

**Targeted follow-up:** for future NSBH events with sky localization
$\lesssim50\,deg^2$ and parameters suggesting disruption
($m_{BH}\lesssim5\,M_\odot$ or high spin), rapid optical/NIR tiling
could detect kilonovae at $m\sim22$–$24$. The Vera Rubin Observatory
(LSST) will provide the necessary depth and cadence for systematic
kilonova searches.

**Gamma-ray coincidence:** Fermi-GBM's all-sky coverage means any
on-axis short GRB from an NSBH merger within $\sim$Gpc will be
detected; the beaming fraction ($\sim1\%$–$10\%$) means most mergers
will not show GRBs, but off-axis afterglows may still be detectable
in radio/X-ray on timescales of days to months.

**Neutrinos:** MeV neutrinos from the accretion disk or remnant would
be detectable by Hyper-Kamiokande or DUNE for a Galactic NSBH merger
($\sim10\,$kpc), but extragalactic events at $\sim100\,$Mpc–Gpc are
beyond current neutrino detector sensitivity.

**Population synthesis constraints:** the observed NSBH rate
($\sim10$–$140\,Gpc^{-3}yr^{-1}$) is consistent with isolated binary
evolution but also allows a significant dynamical contribution [THEORETICALLY DERIVED].
Future detections with spin measurements will discriminate: isolated
formation predicts low BH spins (from failed supernovae or fallback),
while dynamical formation predicts isotropic spins.

## 11. Theoretical Models

- **Waveform models:** IMRPhenomNSBH, SEOBNRv4_ROM_NSBH,
  TEOBResumS — include tidal effects for disruptive cases.
- **Disruption models:** numerical relativity (Foucart, Kyutoku,
  Shibata groups); semi-analytic criteria.
- **Population synthesis:** COMPAS, COSMIC, StarTrack — predict NSBH
  rates and mass distributions.
- **Jet models:** Blandford–Znajek, neutrino-driven, magnetically
  driven — predict GRB properties for NSBH mergers.
- **Kilonova models:** similar to BNS but with BH accretion disk
  ejecta component.

## 12. Important Discoveries

- **GW200115_042309 (2020):** first confident NSBH; established the
  NSBH channel exists; component masses $\sim1.5$–$1.9\,M_\odot$ NS
  + $\sim5.7$–$6.3\,M_\odot$ BH; no EM counterpart.
- **Disruption boundary:** numerical relativity maps the parameter
  space where tidal disruption occurs vs. direct capture.
- **Rate estimate:** $R_{NSBH}\approx10$–$140\,Gpc^{-3}yr^{-1}$ —
  consistent with population synthesis predictions.
- **No EM counterpart:** first NSBH event had no confirmed EM
  counterpart — consistent with direct capture for its parameters.

## 13. Major Scientific Contributors

- **Theory:** Vicky Kalogera, Ilya Mandel, Krzysztof Belczynski,
  Floor Broekgaarden (population); Francois Foucart, Koutarou Kyutoku,
  Masaru Shibata (disruption/NR); Daniel Holz, Scott Hughes (waveforms) [OBSERVATIONALLY INFERRED].
- **Observations:** LIGO Scientific Collaboration, Virgo Collaboration,
  KAGRA Collaboration.

## 14. Important Objects and Systems

- **GW200115_042309:** the landmark event.
- **GW190426_152155:** marginal candidate.
- **Galactic candidates:** none confirmed; high-mass X-ray binaries
  as possible progenitors.
- **Population synthesis predictions:** COMPAS, COSMIC, StarTrack
  catalogs.

## 15. Representative Case Studies

### GW200115_042309 analysis

Signal: $\sim0.5\,$s sweep from $\sim30\,$Hz to $\sim200\,$Hz; SNR
$\sim11$; parameters $m_{BH}\approx6\,M_\odot$,
$m_{NS}\approx1.5$–$1.9\,M_\odot$, $q\approx0.25$,
$d_L\approx300\,$Mpc, sky localization $774\,deg^2$.
Follow-up: extensive optical/NIR/X-ray/radio searches found no
confirmed counterpart. Interpretation: direct capture or marginal
disruption — consistent with the BH mass being above the disruption
threshold for plausible spins.

### Disruption vs. capture parameter space

Numerical relativity simulations (Foucart et al. 2018; Kyutoku et al.
2021) map the boundary:
- For $a_{BH}=0$: disruption for $m_{BH}\lesssim3$–$5\,M_\odot$
- For $a_{BH}=0.5$: disruption for $m_{BH}\lesssim5$–$8\,M_\odot$
- For $a_{BH}=0.9$: disruption for $m_{BH}\lesssim10$–$15\,M_\odot$
- For $a_{BH}=0.998$ (max): disruption for $m_{BH}\lesssim15$–$20\,M_\odot$
GW200115's $m_{BH}\approx6\,M_\odot$ is in the marginal regime —
disruption possible only for high prograde spin, which is
unconstrained. The non-detection of EM counterparts is consistent
with either direct capture or an off-axis jet.

### Population synthesis predictions

COMPAS and COSMIC predict NSBH merger rates $\sim5$–$50\,Gpc^{-3}
yr^{-1}$, consistent with the observed rate. The predicted mass
distribution peaks at $m_{BH}\sim5$–$10\,M_\odot$ (the low-mass BH
population from failed supernovae or fallback) and $m_{NS}\sim1.3$–
$1.5\,M_\odot$. Spin distribution depends on formation channel —
isolated predicts low spins, dynamical predicts isotropic.

## 16. Current Research

- **O4/O5 NSBH searches:** continued detections expected; improved
  rate constraints; spin measurements.
- **EM counterpart searches:** deeper follow-up for future events;
  target selection based on disruption probability.
- **Disruption physics:** higher-resolution NR simulations; magnetic
  field effects; neutrino transport.
- **Population synthesis:** refinement with observed rate; formation
  channel constraints.
- **Jet physics:** whether NSBH mergers can launch successful jets;
  conditions for GRB production.
- **Multiband:** LISA may detect NSBH inspirals years before merger.

## 17. Competing Theories

- **Formation channel dominance:** isolated vs. dynamical — NSBH
  systems are rarer and may have different channel mix than BBH/BNS.
  CONTESTED.
- **Disruption boundary:** numerical relativity gives somewhat
  different boundaries depending on NS EoS and magnetic fields [OBSERVATIONALLY INFERRED].
  STRONGLY SUPPORTED INCOMPLETE.
- **EM counterpart probability:** depends sensitively on BH spin
  distribution and mass function — uncertain whether most NSBH
  mergers produce EM counterparts. UNKNOWN.
- **Jet launching:** whether NSBH mergers can produce short GRBs
  is theoretically uncertain — depends on disk mass and magnetic
  field configuration. CONTESTED.

## 18. Uncertainties and Observational Limitations

- **Rate uncertainty:** single detection; $R_{NSBH}$ spans an order
  of magnitude.
- **Parameter estimation:** BH spin poorly constrained for low-mass-
  ratio systems; mass ratio degeneracies.
- **Sky localization:** poor ($\sim$hundreds deg$^2$) for low-SNR
  events; limits EM follow-up.
- **EM non-detection:** cannot distinguish direct capture from
  off-axis jet or faint kilonova.
- **Disruption physics:** NR simulations have uncertainties in EoS,
  magnetic fields, neutrino transport.
- **Population synthesis:** common-envelope efficiency, natal kicks,
  metallicity dependence.

## 19. Unsolved Problems

- What is the NSBH merger rate as a function of redshift?
- What fraction of NSBH mergers produce EM counterparts?
- What is the BH spin distribution in NSBH systems?
- Can NSBH mergers produce short GRBs?
- What is the disruption boundary precisely, and how does it depend
  on EoS?
- Do NSBH mergers contribute significantly to r-process production?
- How do NSBH formation channels compare to BBH and BNS?
- Can multiband observations (LISA + ground) constrain NSBH physics?

## 20. Interdisciplinary Relationships

Connects to BBH mergers (`binary_black_hole_mergers.md`) and BNS
mergers (`binary_neutron_star_mergers.md`) as intermediate cases;
nuclear physics (26_ASTROCHEMISTRY) for NS EoS; stellar evolution
(14_STELLAR_EVOLUTION_AND_DEATH) for formation channels; compact
objects (15_COMPACT_OBJECTS) for BH/NS physics; cosmology
(20_COSMOLOGY) for standard sirens; high-energy astrophysics
(23_PARTICLE_ASTROPHYSICS) for GRBs; and transient astronomy
(25_TRANSIENT_ASTRONOMY) for counterparts.

## 21. Future Research Directions

- **More detections:** O4/O5 will provide additional NSBH events;
  improved statistics.
- **Spin measurements:** better waveform models for low-mass-ratio
  systems; precession constraints.
- **EM counterpart searches:** targeted follow-up for high-disruption-
  probability events.
- **NR simulations:** higher resolution; magnetic fields; neutrino
  transport; longer post-merger evolution.
- **Third-generation detectors:** Einstein Telescope, Cosmic Explorer —
  NSBH to $z\sim1$; post-merger signals.
- **LISA:** NSBH inspiral early warnings.
- **Population synthesis:** data-driven refinement.

## 22. Comprehensive Synthesis

NSBH mergers occupy a unique niche in gravitational-wave astronomy:
they bridge the BNS and BBH regimes, with physics determined by the
competition between tidal disruption and direct capture. The single
confident detection (GW200115) established the channel's existence
but left most questions open — the rate is uncertain, the disruption
boundary is model-dependent, and no EM counterpart was found. Future
detections with better sky localization and deeper follow-up will
determine whether NSBH mergers produce observable electromagnetic
signatures and constrain their formation channels. They are a key
target for multi-messenger astronomy in the next decade.

## 27. Waveform Models for NSBH Systems

NSBH waveforms interpolate between the two well-developed limits
of BBH and BNS modeling, and the modeling challenge is precisely
that interpolation: the neutron star is tidally deformable and
potentially disruptable, while the black hole contributes only
through its mass and spin (plus its own spin-induced quadrupole for
Kerr BHs). The waveform models used in LVK analyses fall into
several families:

- **Point-particle effective-one-body (EOB) models** — SEOBNRv4
  and its successors describe the inspiral through a resummed
  post-Newtonian Hamiltonian mapped onto a test-particle problem
  in a deformed Schwarzschild metric, then attach numerical-
  relativity-calibrated merger-ringdown. For NSBH, tidal effects
  are added through the neutron star's dimensionless tidal
  deformability $\Lambda$ (or equivalently the Love number $k_2$
  and compactness $C=GM/Rc^2$). The tidal correction enters at
  5PN order in the phase and is most important in the final
  ~10–100 orbits before merger. Models such as
  SEOBNRv4Tidal and the newer SEOBNRv5T incorporate spin-tidal
  couplings.

- **Phenomenological IMR models** — IMRPhenomD_NRTidalv2 and
  IMRPhenomXP_NRTidalv2 extend the frequency-domain phenomenological
  approach (inspiral-merger-ringdown calibrated to NR) with tidal
  phase corrections. These are computationally fast and are the
  workhorse models for population analyses where millions of
  waveform evaluations are required.

- **Numerical relativity** — full 3D GR simulations with a
  microphysical or hybrid equation of state are the ground truth
  for the late inspiral and merger. The SXS collaboration and
  others have published NSBH catalogs spanning mass ratios
  $q=M_{BH}/M_{NS}\sim2$–8, BH spins, and NS EOSs. Because each NR
  simulation costs $10^5$–$10^6$ CPU-hours, surrogate models
  (Gaussian-process or neural-network emulators trained on NR
  waveforms) now provide fast approximations for PE.

- **Matter effects beyond tides** — for high-mass-ratio systems
  where the NS plunges inside the BH horizon before significant
  tidal deformation, the waveform is indistinguishable from a BBH
  to within detector sensitivity. For low-mass-ratio or high-spin
  systems, the NS may be tidally disrupted *outside* the horizon,
  producing a characteristic cutoff in the GW signal at the
  disruption frequency $f_{\rm dis}$, which encodes the NS radius
  and hence the EOS. This "tidal-disruption signature" is the
  primary EOS diagnostic for NSBH, though it requires SNR
  sufficient to measure the phase deviation.

The dimensionless tidal deformability $\Lambda = (2/3)k_2
(C^{-5})$ ranges from $\sim100$–$800$ for canonical 1.4 $M_\odot$
neutron stars depending on the EOS; stiff EOSs give larger
$\Lambda$, softer EOSs smaller. For GW200105 and GW200115, the
measured tidal parameters were consistent with zero within
uncertainties — the signals were too short and the SNR too low
for tidal measurement — yielding only upper limits on
$\tilde\Lambda$ of order a few hundred. This is the expected
outcome for the first-generation NSBH detections; EOS constraints
require either louder events or next-generation detectors.

## 28. Detection Catalogs and Parameter Estimates

The LVK has confirmed two high-confidence NSBH candidates, both
from the third observing run (O3):

- **GW200105_162426** (detected 2020 January 5): primary mass
  $M_1=8.9^{+1.2}_{-1.5}\,M_\odot$, secondary mass
  $M_2=1.9^{+0.3}_{-0.2}\,M_\odot$, chirp mass
  $\mathcal{M}=3.41^{+0.08}_{-0.07}\,M_\odot$, luminosity distance
  $d_L=280^{+110}_{-110}$ Mpc (90% credible intervals; Abbott et
  al. 2021). False-alarm rate $<1$ per century in the combined
  LIGO-Virgo search. The mass ratio $q\sim4.7$ places it firmly
  in the NSBH regime but with a relatively massive BH.

- **GW200115_042309** (detected 2020 January 15): primary mass
  $M_1=5.7^{+1.8}_{-2.1}\,M_\odot$, secondary mass
  $M_2=1.5^{+0.7}_{-0.3}\,M_\odot$, chirp mass
  $\mathcal{M}=2.43^{+0.11}_{-0.07}\,M_\odot$, $d_L=300^{+150}_{-110}$
  Mpc, FAR $<1$ per century. The lower BH mass and higher mass
  ratio ($q\sim3.8$) make this system more favorable for tidal
  disruption, though the detection still lacked the SNR for a
  definitive EOS measurement.

Both events were detected only in the LIGO Hanford and Livingston
interferometers (Virgo was not observing at design sensitivity at
the time); sky localizations were poor — hundreds to thousands of
square degrees — precluding meaningful EM follow-up. Neither
produced a confirmed electromagnetic counterpart, consistent with
population expectations that only a fraction of NSBH mergers
(with favorable mass ratios, spins, and orientations) generate
observable kilonovae or GRBs.

The GWTC-3 catalog lists additional NSBH candidates at lower
confidence, and the population analysis places the NSBH merger
rate density at $\sim10^{+52}_{-10}$ Gpc$^{-3}$ yr$^{-1}$
(90% credible interval), roughly an order of magnitude below the
BNS rate and comparable to or slightly above the BBH rate per
unit mass range. The large uncertainty reflects the small-number
statistics of two events and the selection effects of the
search pipelines, which were optimized for BBH and BNS
respectively.

## 29. Merger Outcomes and Electromagnetic Counterpart Probabilities

Whether an NSBH merger produces an observable EM counterpart
depends on the competition between three processes at the moment
of merger:

1. **Tidal disruption vs. prompt swallowing.** If the NS is
tidally disrupted outside the BH horizon — favored by low BH
mass ($M_{BH}\lesssim5$–$7\,M_\odot$), high BH spin aligned with
the orbit, and high NS compactness — a fraction of the NS
material forms an accretion disk and unbound ejecta. If the NS
plunges inside the horizon before disruption (high BH mass, low
spin, retrograde orbit), the merger is "dark" — no significant
EM emission, only GWs.

2. **Accretion-disk formation and jet launching.** Even when
disruption occurs, a relativistic jet (the engine of a short GRB)
requires sufficient disk mass ($\gtrsim0.01$–$0.1\,M_\odot$) and
favorable magnetic-field geometry. Numerical simulations
(Foucart et al. 2018; Kyutoku et al. 2021) find that disk masses
range from essentially zero (prompt collapse) to
$\sim0.05$–$0.3\,M_\odot$ for favorable parameters, with strong
sensitivity to the NS EOS and BH spin.

3. **Kilonova emission.** Unbound ejecta ($\sim10^{-3}$–$0.1\,
M_\odot$) heated by radioactive decay of r-process nuclei produce
a kilonova peaking on timescales of hours to days, redder and
dimmer than the BNS case because the ejecta mass is typically
lower and the lanthanide fraction depends sensitively on the
electron fraction $Y_e$ set by neutrino irradiation during the
merger.

The joint probability of a detectable counterpart is therefore
the product of (disruption probability) × (disk formation
probability) × (jet-launching probability for GRBs) ×
(kilonova detectability given distance and cadence). Population
models (e.g., Broekgaarden et al. 2021) predict that only
$\sim10$–$30\%$ of NSBH mergers produce observable kilonovae and
$\lesssim10\%$ produce detectable sGRBs, with strong dependence
on the assumed BH spin distribution and NS EOS. The two
confirmed NSBH events are consistent with this picture: both
had large distances ($\sim300$ Mpc) and poor localizations, and
neither produced a confirmed counterpart despite extensive
follow-up.

## 30. Formation Channels and Population Implications

NSBH systems are rarer than BNS because they require a formation
channel that produces one neutron star and one black hole in a
bound binary that survives both supernovae. The main channels:

- **Isolated binary evolution** — a massive primary collapses to
a BH, the secondary to a NS, with mass transfer and common-
envelope phases tuning the final separation. The predicted rate
is sensitive to uncertain physics: common-envelope efficiency,
kicks from the second supernova, and the neutron-star mass
distribution.

- **Dynamical formation** — in dense star clusters or galactic
nuclei, BH-NS binaries form through three-body encounters and
exchange interactions. This channel can produce higher mass
ratios and more eccentric orbits than isolated evolution,
though the overall rate is likely subdominant.

- **Hierarchical triples** — a tertiary companion drives
Kozai-Lidov oscillations that shrink the inner binary's orbit,
enabling merger within a Hubble time. This channel predicts
characteristic eccentricity and spin-orbit misalignment
signatures.

The observed NSBH mass distribution — BH masses of
$5$–$9\,M_\odot$ — sits squarely in the "lower mass gap" region
between the heaviest neutron stars ($\sim2\,M_\odot$) and the
lightest confidently identified black holes ($\sim5\,M_\odot$),
making NSBH systems a key probe of the uncertain physics of
compact-object formation at the boundary. If future detections
reveal BHs below $\sim5\,M_\odot$ in NSBH systems, it would
challenge the standard core-collapse picture and support either
high-mass neutron-star formation or low-mass black-hole
formation through alternative channels (e.g., failed supernovae,
accretion-induced collapse).

## 31. Fisher-Matrix Forecasts and Next-Generation Prospects

Fisher-matrix calculations for NSBH signals show that the key
parameters — chirp mass, mass ratio, distance, and effective spin
— are measured to fractional precisions of $\sim1$–$10\%$ for
typical O3/O4 SNRs of $8$–$15$, while tidal parameters require
SNR $\gtrsim30$–$50$ for meaningful constraints. The effective
spin $\chi_{\rm eff}$ is typically constrained to
$\pm0.1$–$0.3$, insufficient to distinguish aligned from
misaligned spin distributions with only a handful of events.
Next-generation detectors — Cosmic Explorer and Einstein
Telescope — will improve NSBH detection rates by factors of
$10$–$100$ and enable routine tidal-deformability measurements,
turning NSBH mergers into precision probes of the nuclear EOS
at densities above nuclear saturation.

The multi-band prospect is particularly exciting: a NSBH system
detected by LISA years before merger (in the millihertz band)
and later by LIGO/Virgo/KAGRA (in the hectohertz band) would
provide an early-warning alert, precise sky localization, and a
multi-band test of general relativity. The same system observed
by PTA (if the SMBHB analog) would complete a three-band
measurement spanning nine orders of magnitude in frequency —
the ultimate multi-messenger, multi-band gravitational-wave
astronomy program.

## 32. Open Questions and Current Research Frontiers

Several questions remain genuinely open as of 2025:

- **What is the true NSBH merger rate?** With only two confident
  detections, the rate is uncertain by an order of magnitude.
  O4 and O5 data will improve this, but selection-function
  systematics (the pipelines were tuned for BBH/BNS) remain a
  concern until dedicated NSBH-optimized searches are validated [OBSERVATIONALLY INFERRED].

- **What fraction of NSBH mergers produce observable
  counterparts?** The theoretical predictions span an order of
  magnitude; the first confirmed NSBH kilonova or sGRB association
  would calibrate the models. Current non-detections are
  consistent with low counterpart fractions but do not yet
  discriminate between models.

- **Do NSBH systems probe new compact-object physics?** The BH
  masses in GW200105 and GW200115 occupy the lower mass gap.
  If the population reveals a deficit of $3$–$5\,M_\odot$ BHs,
  it would support the "lower mass gap" predicted by some
  supernova models; if it reveals a population, it would demand
  revision. The NS masses ($1.5$–$1.9\,M_\odot$) are consistent
  with the known pulsar mass distribution but do not yet extend
  it.

- **Can tidal disruption be detected routinely?** For the
  loudest future events, the phase cutoff from tidal disruption
  may be measurable, providing a direct probe of the NS radius
  and EOS. This requires waveform models accurate to better than
  $\sim0.1$ rad in the late inspiral — a target that NR
  surrogates are approaching but have not yet achieved
  universally.

These questions define the NSBH research program for the
coming decade: more events, better waveforms, deeper EM
follow-up, and the first next-generation detectors that will
transform NSBH mergers from rare curiosities into routine
precision probes of fundamental physics.

## 33. Summary

NSBH mergers sit at the intersection of stellar evolution,
nuclear physics, and gravitational-wave astronomy: they probe
the boundary between neutron stars and black holes, test the
limits of tidal disruption and jet launching, and — when
loud enough — constrain the nuclear equation of state through
the same tidal-deformability physics that makes BNS mergers
valuable. The two confirmed events (GW200105, GW200115) have
established the class observationally; the coming decade of
O4/O5 data and next-generation detectors will determine whether
NSBH mergers are routine probes of compact-object physics or
rare events whose counterparts remain elusive.
## 23. Bibliography

**Books**
- Foucart, F. "The role of neutron star–black hole mergers in
  multi-messenger astronomy," *Universe* 6, 34 (2020).
- Mandel, I., & Broekgaarden, F. S. "Binary black hole formation
  channels," *Living Rev. Relativ.* 25, 1 (2022).

**Review articles**
- The LIGO Scientific Collaboration, the Virgo Collaboration, and the
  KAGRA Collaboration. "GW200115: Observation of gravitational waves
  from a binary neutron star–black hole coalescence," *ApJ Lett.* 915,
  L5 (2021).
- Foucart, F., et al. "Binary neutron star mergers and short GRBs,"
  *Living Rev. Comput. Astrophys.* 8, 1 (2022).
- Kyutoku, K., et al. "Neutron star–black hole mergers: a review,"
  *Rep. Prog. Phys.* 84, 114901 (2021).

**Original papers**
- Abbott, R., et al. "GW200115: Observation of gravitational waves
  from a binary neutron star–black hole coalescence," *ApJ Lett.* 915,
  L5 (2021).
- Foucart, F., et al. "Ejecta and disk properties of neutron star–black
  hole merger candidates," *Phys. Rev. D* 99, 044028 (2019).
- Kyutoku, K., et al. "Dynamical mass ejection by black hole–neutron
  star mergers," *Phys. Rev. D* 97, 123014 (2018).
- The LIGO Scientific Collaboration, the Virgo Collaboration, and the
  KAGRA Collaboration. "GWTC-3: Population properties of compact
  binaries," *Phys. Rev. X* 13, 011048 (2023).

**Web resources**
- GWTC catalogs: https://www.gw-openscience.org/

## 24. Glossary

- **NSBH:** neutron star–black hole.
- **Chirp mass $\mathcal{M}$:** $(m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$.
- **Mass ratio $q$:** $m_{NS}/m_{BH}$.
- **Tidal disruption:** NS torn apart by BH tides before contact.
- **Direct capture:** NS swallowed whole; only GWs produced.
- **ISCO:** innermost stable circular orbit.
- **Kilonova:** thermal transient from r-process decay.
- **Standard siren:** GW source with EM counterpart used as distance
  indicator.

## 25. Equation and Symbol Index

| Symbol | Meaning | Units |
|--------|---------|-------|
| $m_{NS}$ | neutron star mass | $M_\odot$ |
| $m_{BH}$ | black hole mass | $M_\odot$ |
| $q$ | mass ratio | dimensionless |
| $a_{BH}$ | BH dimensionless spin | dimensionless |
| $r_{tidal}$ | tidal radius | km |
| $r_{ISCO}$ | innermost stable circular orbit radius | km |
| $d_L$ | luminosity distance | Mpc |
| $\tilde\Lambda$ | effective tidal deformability | dimensionless |
| $R_{NS}$ | NS radius | km |
| $R_{NSBH}$ | merger rate density | Gpc$^{-3}$yr$^{-1}$ |

## 26. Suggested Further Study

Begin with the GW200115 discovery paper (Abbott et al. 2021) and the
NSBH review by Kyutoku et al. (2021); Foucart (2020) for disruption
physics; the LVK population papers for rate constraints. Prerequisites:
compact-object physics, stellar evolution, and gravitational-wave
theory.

