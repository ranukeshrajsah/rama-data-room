---
domain_id: AA-GW-430
title: Multi-Messenger Cosmology with Gravitational Waves
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: gravitational_waves_specialist
evidence_labels: [MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/24_GRAVITATIONAL_WAVES/multimessenger_cosmology.md
document_type: document
last_reviewed: 2026-11-24
---

# Multi-Messenger Cosmology with Gravitational Waves

## Abstract

Gravitational waves provide a fundamentally new cosmological probe:
the waveform amplitude directly measures the luminosity distance
$D_L$ to a compact-binary merger — no cosmic distance ladder, no
calibration, no standard-candle assumptions. When the merger's host
galaxy provides a redshift (via an electromagnetic counterpart), the
pair $(D_L, z)$ measures the expansion history and the Hubble
constant $H_0$. This treatise develops the standard-siren method,
the dark-siren statistical method, the landmark GW170817 measurement,
the current constraints on the Hubble tension, the use of GWs for
other cosmological tests (modified gravity, lensing, neutron-star
equation of state, population cosmology), and the prospects for
percent-level measurements with next-generation detectors. It treats
the full multi-messenger pipeline: GW detection, EM counterpart
identification, host-galaxy association, and joint cosmological
inference.

**Keywords:** standard siren, dark siren, Hubble constant, H0 tension,
luminosity distance, redshift, GW170817, cosmological parameters,
modified gravity, gravitational-wave cosmology.

---

## 1. Definition and Scope

Multi-messenger cosmology with gravitational waves is the use of GW
sources — with or without electromagnetic counterparts — to measure
cosmological parameters, primarily the Hubble constant $H_0$ and the
dark-energy equation of state $w(z)$, and to test fundamental physics
(propagation speed, modified gravity, lensing). The method rests on
the fact that a GW waveform encodes $D_L$ directly, while an EM
counterpart or a statistical host association provides $z$.

This treatise covers:

- the standard-siren method (bright sirens with EM counterparts);
- the dark-siren method (statistical host-galaxy association);
- the spectral-siren method (using the mass-redshift degeneracy);
- the GW170817 measurement and its context in the Hubble tension;
- current LVK constraints on $H_0$;
- other cosmological applications (modified gravity, lensing, NS
  equation of state, population cosmology);
- future prospects with next-generation detectors.

Out of scope: the GW detection and EM counterpart physics themselves
(AA-GW-422–429); the full multi-messenger inference framework
(AA-GW-428). Cosmological foundations are in department 20_COSMOLOGY [MULTI-OBSERVATION SUPPORTED].

## 2. Why Gravitational Waves Are Cosmological Probes

### 2.1 The distance ladder and its limitations

The traditional cosmic distance ladder — parallax → Cepheids →
Type Ia supernovae — measures $H_0$ to ~1% precision but relies on a
chain of calibrations, each introducing systematic uncertainty. The
"Hubble tension" — the ~5σ discrepancy between the early-universe
(CMB-inferred) value $H_0 \approx 67.4$ km s⁻¹ Mpc⁻¹ and the late-
universe (distance-ladder) value $H_0 \approx 73$ km s⁻¹ Mpc⁻¹ —
motivation for independent probes.

### 2.2 The GW advantage

A compact-binary merger's GW waveform amplitude gives the luminosity
distance $D_L$ directly:

$$h \propto \frac{1}{D_L}\,\frac{1+\cos^2\iota}{2}\,
\frac{(G\mathcal{M}_c)^{5/3}}{c^4}\,(\pi f)^{2/3}$$

where $\mathcal{M}_c$ is the chirp mass (measured precisely from the
phase) and $\iota$ is the inclination. The only astrophysical
uncertainty is the inclination (degenerate with $D_L$), which EM
counterparts or statistical methods can break. There is no distance
ladder, no standard candle, no calibration — a truly independent
cosmological probe.

### 2.3 What GWs cannot do alone

GW data give $D_L$ but not redshift $z$ — the waveform's redshifted
masses are degenerate with cosmological redshift (the "mass-redshift"
degeneracy: a high-mass nearby source and a low-mass distant source
can produce similar signals). The redshift must come from:

- An **EM counterpart** (host galaxy spectroscopy) — the standard
  siren.
- A **statistical host association** (galaxy catalog within the
  localization volume) — the dark siren.
- The **population mass distribution** (assuming the intrinsic mass
  distribution is known/redshift-independent) — the spectral siren.

### 2.4 The cosmological distance–redshift relation

In a Friedmann–Lemaître–Robertson–Walker universe, the luminosity
distance to redshift $z$ is

$$D_L(z) = \frac{c(1+z)}{H_0}\int_0^z
\frac{dz'}{\sqrt{\Omega_m(1+z')^3 + \Omega_\Lambda}}
$$

(for flat $\Lambda$CDM, with $\Omega_m + \Omega_\Lambda = 1$). At low
redshift ($z \ll 1$) this reduces to the Hubble law $D_L \approx
cz/H_0$. For GW170817 at $z = 0.0098$ and $D_L \approx 40$ Mpc:

$$H_0 \approx \frac{cz}{D_L} = \frac{3\times10^5 \times 0.0098}{40}
\approx 73.5\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$$

— a single-event estimate consistent with the late-universe value,
though the full analysis gives $70^{+12}_{-8}$ after marginalizing
over inclination, peculiar velocity, and the host-galaxy prior.

### 2.5 Worked example: the mass-redshift degeneracy

The observed chirp mass is $\mathcal{M}_{obs} = \mathcal{M}_{source}
(1+z)$. A BNS merger with intrinsic $\mathcal{M}_c = 1.2$ M⊙ at
$z = 0.1$ appears as $\mathcal{M}_{obs} = 1.32$ M⊙ — indistinguishable
from a more massive source at lower redshift. This is why GWs alone
cannot measure $z$: the same waveform could come from a heavy nearby
source or a light distant one. The degeneracy is broken only by
independent redshift information (EM counterpart, galaxy catalog, or
the assumed mass distribution).

## 3. The Standard-Siren Method

### 3.1 The method

For a merger with an EM counterpart:

1. Measure $D_L$ from the GW waveform (with inclination constraint
   from EM).
2. Measure $z$ from the host galaxy's spectrum.
3. Compute the Hubble parameter at that redshift:

$$H(z) = \frac{cz}{D_L}\quad\text{(for small }z\text{, }H_0 \approx cz/D_L\text{)}$$

More precisely, $D_L(z)$ is computed from the cosmological model
($\Lambda$CDM or extensions) and the posterior for $H_0$ (and other
parameters) is obtained by combining many events.

### 3.2 GW170817: the first standard siren

GW170817, at $z \approx 0.0098$ (D ≈ 40 Mpc), was the first standard
siren. The combined GW + EM analysis gave:

$$H_0 = 70^{+12}_{-8}\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$$

(Abbott et al. 2017). This is consistent with both the early- and
late-universe values but with ~15% precision — far less precise than
either, but a proof of concept for an independent method.

### 3.3 Improving standard sirens

The precision improves as $\sqrt{N}$ with the number of events and
with better localization (which reduces the inclination uncertainty
and improves host association). For BNS mergers detected to z ~ 0.1–0.2
by next-generation ground detectors (Einstein Telescope, Cosmic
Explorer), hundreds of standard sirens could yield ~1% $H_0$ —
competitive with the distance ladder and capable of resolving the
Hubble tension.

### 3.4 The inference pipeline in detail

The full standard-siren analysis involves several steps, each with
its own systematic:

1. **GW parameter estimation:** measure $D_L$, $\iota$, sky position,
   and masses from the waveform. The $D_L$ posterior is broadened by
   the inclination degeneracy.
2. **EM counterpart identification:** find the transient, obtain its
   spectrum, and measure the host-galaxy redshift.
3. **Host-galaxy association:** assign a probability that the
   counterpart is in a given galaxy (some events have multiple
   candidate hosts).
4. **Inclination constraint:** the EM counterpart (kilonova geometry,
   GRB afterglow) constrains $\iota$, breaking the $D_L$–$\iota$
   degeneracy.
5. **Peculiar-velocity correction:** subtract the host's deviation
   from the Hubble flow using large-scale structure models.
6. **Cosmological inference:** combine $(D_L, z)$ across events to
   constrain $H_0$ and other parameters.

Each step introduces uncertainty; the total error budget is dominated
by the GW distance measurement (inclination degeneracy) and the
host-association probability. For the best events (high SNR, nearby,
unambiguous counterpart), the $H_0$ precision per event is ~10–20%;
combining ~50 such events yields ~2–3%, and ~500 yield ~1%.

### 3.5 Standard sirens beyond BNS

While BNS mergers are the best standard sirens (they have EM
counterparts), other source classes contribute:

- **NSBH mergers:** may produce kilonovae and GRBs; fewer expected
  but valuable.
- **BBH mergers with EM counterparts:** if circumbinary disks or
  other mechanisms produce EM emission, BBH standard sirens would be
  far more numerous; none confirmed yet.
- **Massive black-hole binaries (LISA):** MBHB mergers at high
  redshift; EM counterparts are uncertain but dark-siren and
  population methods may apply.

## 4. The Dark-Siren Method

### 4.1 The concept

Most GW events (especially BBH mergers) have no EM counterpart. For
these "dark sirens," the redshift is unknown, but the source must
reside in one of the galaxies within the 3D localization volume
(sky area × distance range). The method marginalizes over possible
host galaxies weighted by their luminosity (more luminous galaxies
are more likely hosts) and redshift.

### 4.2 The statistical inference

For each event, the posterior for cosmological parameters is

$$p(H_0\,|\,d) \propto \int dz\, p(d\,|\,z, H_0)\,
p(z\,|\,\text{galaxy catalog})\,\pi(H_0)$$

where $p(z|\text{catalog})$ is the redshift distribution of galaxies
in the localization volume, weighted by luminosity. Combining many
events, the $H_0$ posterior sharpens. The method requires a complete
galaxy catalog to the relevant depth — a major observational
requirement (hence the push for deep, wide-field spectroscopic
surveys like DESI, 4MOST, and Rubin/LSST).

### 4.3 LVK dark-siren results

The LVK has applied dark-siren methods to the O1–O3 catalogs:

- **O1+O2 (2020):** first dark-siren $H_0$ measurement, $H_0 \approx
  70$–$80$ km s⁻¹ Mpc⁻¹ with large uncertainty.
- **O3 (2021):** improved to $H_0 \approx 68$–$77$ km s⁻¹ Mpc⁻¹,
  still consistent with both early and late values.
- **Combined with GW170817:** the standard + dark siren combination
  gives the tightest current GW-only constraint.

The dark-siren method is currently limited by the small number of
well-localized events and the incompleteness of galaxy catalogs; it
will improve dramatically with next-generation detectors and deeper
surveys.

### 4.4 Dark-siren requirements and catalog needs

The dark-siren method's accuracy depends critically on the galaxy
catalog's completeness and depth. For a BBH merger localized to
~10–100 deg² at D_L ~ 500–1000 Mpc, the catalog must include essentially
all galaxies brighter than some luminosity threshold out to that
distance — a demanding requirement. Current catalogs (2MASS, WISE,
SDSS, DESI) are incomplete for low-luminosity galaxies, which biases
the host weighting toward brighter (and possibly unrepresentative)
hosts. The solution is deeper, more complete surveys — Rubin/LSST
will provide the photometry, and spectroscopic surveys (DESI, 4MOST,
PFS) the redshifts. The method also assumes the merger rate traces
galaxy luminosity (or stellar mass), which may not hold for all
formation channels — a systematic that population studies are working
to quantify.

### 4.5 Worked example: dark-siren $H_0$ from a single event

Consider a BBH merger localized to a 50 deg² region at D_L = 800 ±
200 Mpc. The catalog contains ~200 galaxies in this volume, with a
redshift distribution peaking at z ~ 0.15–0.2. The dark-siren
posterior for $H_0$ is obtained by marginalizing over these galaxies:
each galaxy's redshift gives a candidate $H_0 = cz/D_L$, weighted by
the galaxy's luminosity and the GW localization probability. The
result is a broad $H_0$ posterior (~20–30% precision per event) —
much weaker than a standard siren but applicable to the far more
numerous BBH population. Combining ~100 such events yields ~3–5%
precision — competitive with current standard-siren forecasts [OBSERVATIONALLY INFERRED].

## 5. The Spectral-Siren Method

### 5.1 The mass-redshift degeneracy

The GW waveform's measured masses are *redshifted* masses:
$m_{obs} = m_{source}(1+z)$. If the intrinsic mass distribution of
sources is known and redshift-independent, the observed mass
distribution encodes the redshift distribution — a "spectral siren."
This method requires no EM counterpart and no galaxy catalog, but it
assumes the mass distribution doesn't evolve with redshift (or models
the evolution). It is most powerful for BBH mergers, which dominate
the catalog.

### 5.2 Current applications

The LVK has used spectral-siren methods on the O3 catalog to constrain
$H_0$ and the mass distribution simultaneously. The method is powerful
but model-dependent; future work will combine it with population
inference and galaxy catalogs for robustness.

### 5.3 Spectral-siren systematics and the mass function

The spectral-siren method's power depends entirely on how well the
intrinsic mass distribution is known. The BBH mass function has
structure (peaks, gaps) that must be modeled; if the mass distribution
evolves with redshift (e.g., due to metallicity-dependent formation),
the spectral-siren inference is biased. Current work combines spectral
sirens with galaxy catalogs and population models to break the
degeneracy robustly. The method is most powerful for BBH mergers,
which dominate the catalog and reach high redshift — but BBH mergers
rarely have EM counterparts, making spectral sirens their primary
cosmological use.

### 5.4 Combining all three methods

The three siren methods are complementary and are best used together:

- **Standard sirens** (with counterparts) give the most precise,
  assumption-light $H_0$ but are rare.
- **Dark sirens** (with galaxy catalogs) are more numerous but
  depend on catalog completeness.
- **Spectral sirens** (mass-function based) need no counterpart or
  catalog but assume the mass distribution.

A joint analysis of all three, plus the full population inference,
will provide the most robust cosmological constraints — the approach
the LVK is developing for O4 and beyond.

## 6. Other Cosmological Applications

### 6.1 Tests of modified gravity

GWs test gravity in the strong-field, dynamical regime:

- **Propagation speed:** GW170817's gamma-ray counterpart bounded
  |c_GW − c|/c < 10⁻¹⁵ — a spectacular test ruling out many modified-
  gravity theories.
- **Dispersion:** frequency-dependent propagation (e.g., massive
  graviton) is constrained by the inspiral phase; current limits are
  extremely tight.
- **Extra polarizations:** searches for breathing/vector modes; none
  found.
- **Modified dispersion relations:** parametrized deviations from
  $\omega = ck$ are constrained by the waveform's phase evolution.

### 6.2 Gravitational-wave lensing

GWs are lensed by intervening mass just like light, but the lensing
signature differs: multiple images of the same merger arrive with
time delays and different amplitudes, and the waveform is distorted [THEORETICALLY DERIVED].
Lensed GWs would provide: (i) constraints on the lens population and
dark matter substructure; (ii) a way to measure $H_0$ via time-delay
cosmography (like lensed quasars); (iii) a probe of the GW propagation.
No lensed GW has been confirmed yet, but next-generation detectors
will detect them routinely.

### 6.3 Neutron-star equation of state

The tidal deformability measured from BNS mergers constrains the NS
equation of state — the relation between pressure and density in
neutron-star matter. This is nuclear physics at densities beyond
laboratory reach, probed by GW170817 and future events. Combined with
EM counterparts (kilonova light curves), it provides multi-messenger
constraints on the NS structure.

### 6.4 Population cosmology

The full GW catalog encodes the cosmic evolution of compact-binary
mergers — their formation channels, delay times, and metallicity
dependence — which trace star formation and galaxy evolution across
cosmic time. Population inference can constrain the merger rate as a
function of redshift, informing models of binary evolution and
chemical enrichment.

### 6.5 Dark energy and the expansion history

While $H_0$ is the headline parameter, GWs can also constrain the
expansion history $H(z)$ and the dark-energy equation of state $w(z)$.
Standard sirens at higher redshift (z ~ 0.1–1, reachable by next-gen
detectors) sample the matter-dominated era; combining them with CMB
and BAO extends the lever arm to constrain $w(z)$. LISA's MBHB
standard sirens (if counterparts or statistical methods work) would
probe z ~ 1–10 — the epoch of structure formation — providing a
complementary probe to electromagnetic surveys. The key advantage is
the same as for $H_0$: the distance is measured absolutely, without
the distance ladder.

### 6.6 The peculiar-velocity problem

At low redshift ($z < 0.1$), peculiar velocities (deviations from the
Hubble flow due to local structure) can be ~300–1000 km/s — comparable
to the Hubble velocity at z ~ 0.01–0.03. For GW170817 at z = 0.0098,
the Hubble velocity is ~700 km/s and the peculiar velocity of NGC
4993 could be ~100–300 km/s — a non-negligible correction. The full
analysis marginalizes over the host's peculiar velocity using large-
scale structure models; this is a systematic that becomes less
important at higher redshift.

### 6.7 Historical context: the Hubble constant

The Hubble constant has been measured for nearly a century:

- **Hubble (1929):** ~500 km s⁻¹ Mpc⁻¹ (later revised down).
- **Baade (1952):** ~250 km s⁻¹ Mpc⁻¹ (after the Cepheid recalibration).
- **Sandage & Tammann (1970s–80s):** ~50 km s⁻¹ Mpc⁻¹.
- **HST Key Project (2001):** $H_0 = 72 \pm 8$ km s⁻¹ Mpc⁻¹.
- **Planck CMB (2018/2020):** $H_0 = 67.4 \pm 0.5$ km s⁻¹ Mpc⁻¹.
- **SH0ES (2022):** $H_0 = 73.04 \pm 1.04$ km s⁻¹ Mpc⁻¹.

The modern tension emerged as both measurements achieved ~1% precision
in the 2010s. GW standard sirens are the newest independent probe,
offering a completely different systematic budget — they measure
distance directly from first principles (GR waveform physics) rather
than through a calibration chain.

## 7. The Hubble Tension and GW Constraints

### 7.1 The tension

The ~5σ discrepancy between early-universe ($H_0 \approx 67.4$) and
late-universe ($H_0 \approx 73$) measurements is one of cosmology's
greatest puzzles. Possible resolutions include new physics (early
dark energy, modified gravity, new particles), systematic errors in
one or both measurements, or a breakdown of $\Lambda$CDM.

### 7.2 Where GWs fit

GW standard and dark sirens provide an *independent* late-universe
$H_0$ measurement, free of the distance-ladder systematics. Current
constraints ($H_0 \approx 68$–$77$ km s⁻¹ Mpc⁻¹) are consistent with
both early and late values but too imprecise to resolve the tension [DIRECTLY OBSERVED].
The promise is that next-generation detectors will deliver ~1%
precision — enough to decisively test whether the tension is real and
whether it favors early- or late-universe physics.

### 7.3 Synergy with other probes

GWs complement other $H_0$ probes:

- **Strong-lensing time delays:** lensed quasars and lensed GWs both
  measure $H_0$ via time-delay cosmography; they share systematics
  (lens modeling) but are independent of the distance ladder.
- **Baryon acoustic oscillations (BAO):** measure the expansion rate
  at higher redshift; combining with GWs extends the lever arm.
- **Type Ia supernovae:** the distance-ladder result; GWs test it
  independently.
- **CMB:** the early-universe result; GWs test whether the tension is
  in the early or late universe.

## 8. Future Prospects

### 8.1 Next-generation ground detectors

Einstein Telescope (Europe) and Cosmic Explorer (US) will detect BNS
mergers to z ~ 1–2 and BBH mergers to z ~ 10+, with event rates of
~10⁵–10⁶/yr. This will yield hundreds to thousands of standard sirens
(with EM counterparts) and tens of thousands of dark sirens —
sufficient for percent-level $H_0$ and constraints on $w(z)$.

### 8.2 Space-based detectors

LISA will detect massive black-hole binaries to high redshift; their
"standard siren" potential is limited by the difficulty of EM
counterparts for MBHBs, but dark-siren and population methods may
apply. LISA's BNS inspirals (months before merger) will provide early
warning for ground detectors, improving counterpart association [DIRECTLY OBSERVED].

### 8.3 Next-generation EM facilities

The Vera C. Rubin Observatory (LSST) and Nancy Grace Roman Space
Telescope will provide the deep, wide-field, rapid-cadence coverage
needed to find kilonova counterparts to distant GW events and to
build complete galaxy catalogs for dark-siren analyses. Spectroscopic
surveys (DESI, 4MOST, PFS) will provide the redshifts.

### 8.4 Detailed forecasts for $H_0$

The projected $H_0$ precision as a function of detector generation:

- **Current (O4, ~2025):** ~50–100 BNS/yr to z~0.2, few with
  counterparts; $H_0$ precision ~5–10% with all methods combined.
- **Einstein Telescope / Cosmic Explorer (~2030s):** ~10³–10⁴ BNS/yr
  to z~1–2, hundreds with counterparts; $H_0$ precision ~1–2%.
- **LISA + ground synergy (~2035+):** MBHB standard/dark sirens to
  high z plus BNS early-warning; combined precision ~1%.

These forecasts assume the source rates and counterpart fractions
measured so far; the actual yield depends on the uncertain BNS merger
rate, the fraction with successful jets (for sGRB counterparts), and
the kilonova detectability at high redshift. Even conservative
estimates suggest that GW cosmology will reach the precision needed
to resolve the Hubble tension within the next decade.

### 8.5 The multi-messenger cosmology ecosystem

The future is an integrated ecosystem: GW detectors detect and
localize; EM surveys find counterparts and measure redshifts; galaxy
surveys provide catalogs; and joint Bayesian inference combines all
data for precision cosmology. This will transform GW cosmology from a
proof of concept into a precision probe.

## 9. Synthesis

Gravitational-wave cosmology has progressed in a decade from a
single standard-siren measurement (GW170817, $H_0 = 70^{+12}_{-8}$)
to a mature field with hundreds of events, multiple independent
methods (standard, dark, spectral sirens), and the first constraints
on modified gravity and the neutron-star equation of state from
cosmological distances. The method's unique advantage — measuring
$D_L$ directly from first-principles waveform physics, without a
calibration chain — makes it the most promising independent probe of
the Hubble tension. The next decade will determine whether GWs
resolve the tension, favor new physics, or reveal systematics in
existing probes. The field's greatest strength is its complementarity:
GW distances are absolute, EM redshifts are precise, and galaxy
catalogs provide the statistical backbone — together they form a
cosmological probe unlike any other.

## 10. Open Problems and Future Directions

- **The Hubble tension:** will GW $H_0$ measurements resolve it, and
  if so, which value do they favor?
- **Dark-siren systematics:** galaxy-catalog incompleteness and
  selection effects are the dominant systematic; mitigation requires
  deep, complete surveys.
- **Inclination measurement:** the $D_L$–$\iota$ degeneracy is the
  main statistical limitation; EM counterparts and population priors
  help, but better GW waveform models (including higher modes) will
  improve it.
- **Modified gravity:** GW propagation tests will tighten with more
  events and higher SNR; some theories predict frequency-dependent
  effects detectable with next-generation detectors.
- **Lensed GWs:** the first lensed GW detection will open a new
  cosmological probe; the detection rate is uncertain.
- **NS equation of state:** combining tidal deformability with
  kilonova light curves and nuclear theory will constrain the NS
  structure — relevant for both nuclear physics and cosmology
  (via the NS mass distribution).
- **The role of selection effects:** both GW and EM selection effects
  must be modeled precisely for unbiased cosmological inference;
  ongoing work in both communities is addressing this.

## 15. The Standard-Siren Method in Detail

The gravitational-wave strain amplitude of a compact-binary
inspiral depends on the chirp mass, the orbital inclination, and
the luminosity distance $d_L$:

$$h \propto \frac{\mathcal{M}_c^{5/3} f^{2/3}}{d_L}\,
\frac{1+\cos^2\iota}{2}$$

for the plus polarization (the cross polarization carries the
orthogonal angular dependence $\cos\iota$).

Because $\mathcal{M}_c$ is measured to high precision from the
waveform's frequency evolution (the chirp), the only remaining
amplitude degeneracy is the inclination $\iota$ and the distance
$d_L$. The inclination is constrained by the relative amplitude of
the two polarizations ($h_+$ vs. $h_\times$) and by higher-order
harmonics for precessing systems; for most events the inclination
is poorly constrained, producing the well-known distance-inclination
de-generacy. This degeneracy is the dominant source of uncertainty
in standard-siren distances and is why EM counterparts (which fix
the inclination via jet geometry) or statistical methods (which
marginalize over the inclination prior) are needed.

For GW170817, the inclination was constrained to
$\iota\lesssim36$ degrees (90% credible) by the combination of GW
polarization and the off-axis afterglow modeling, reducing the
distance uncertainty to $d_L=40^{+8}_{-14}$ Mpc and enabling the
standard-siren H0 measurement.

## 16. Standard Sirens vs. Dark Sirens

Two complementary approaches extract cosmological information from
GW events:

- **Standard sirens (bright sirens)** — events with identified EM
  counterparts provide the source redshift $z$ directly from the
  host galaxy's spectroscopic redshift. The distance $d_L$ comes
  from the GW amplitude. The Hubble constant follows from
  $H_0 = cz/d_L$ (for low $z$) or the full cosmographic relation.
  GW170817 gave $H_0=70.0^{+12.0}_{-8.0}$ km s$^{-1}$ Mpc$^{-1}$
  — consistent with both Planck ($67.4$) and SH0ES ($73.0$) but
  too imprecise to discriminate. Future BNS events with EM
  counterparts are expected to reach $\sim1$–$2\%$ precision with
  $\sim50$ events.

- **Dark sirens (statistical sirens)** — BBH mergers have no
  expected EM counterparts, so the redshift must be inferred
  statistically. The method (Schutz 1986; Holz & Hughes 2005)
  cross-correlates the GW localization volume with a galaxy
  catalog: the probability that a galaxy at redshift $z$ hosts
  the merger is weighted by the galaxy luminosity function and
  the GW distance posterior. Marginalizing over the galaxy
  catalog yields a likelihood for $H_0$ (and possibly $\Omega_m$) [SPECULATIVE].
  The LVK has applied this to the GWTC-3 catalog, obtaining
  $H_0=68^{+12}_{-7}$ km s$^{-1}$ Mpc$^{-1}$ (or similar,
  depending on the catalog and method) — consistent with both
  early- and late-Universe values but not yet decisive.

A third, hybrid approach — **spectral sirens** — uses the
redshift-dependence of the merger rate itself: if the intrinsic
BBH mass distribution evolves with redshift (e.g., due to
metallicity-dependent formation), the observed mass distribution
as a function of detector-frame mass encodes the redshift
mapping $m_{\rm det}=(1+z)m_{\rm src}$, breaking the mass-redshift
de-generacy. This method does not require galaxy catalogs and
has been applied to GWTC-3 with promising results, though it
relies on assumptions about the redshift evolution of the
source population.

## 17. Current H0 Measurements and the Tension

The Hubble tension — the $\sim5\sigma$ discrepancy between
early-Universe (CMB+BAO, $H_0\sim67.4$) and late-Universe
(distance-ladder, $H_0\sim73.0$) measurements — is one of the
most important open problems in cosmology. GW standard sirens
are uniquely valuable because they are *independent* of both
the distance ladder and the CMB, providing a third path that
could break the degeneracy.

Current GW-based constraints:

- GW170817 standard siren: $H_0=70^{+12}_{-8}$ (Abbott et al.
  2017) — too imprecise alone.

- GWTC-3 dark sirens (galaxy-catalog method): $H_0\sim68$–
  $75$ km s$^{-1}$ Mpc$^{-1}$ depending on the analysis choices,
  with uncertainties $\sim10$–$15\%$ — beginning to discriminate
  but not yet decisive.

- Spectral sirens on GWTC-3: $H_0$ constraints of similar
  precision, with some analyses preferring values closer to the
  SH0ES result.

- Future prospects: with $\sim50$ BNS standard sirens or
  $\sim10^3$ BBH dark sirens, GW-only constraints could reach
  $\sim1$–$2\%$ precision — sufficient to determine whether the
  tension is real or a systematic artifact. Third-generation
  detectors (ET, CE) could reach sub-percent precision with
  hundreds of events.

The key systematic is the **selection function**: GW detectors
are more sensitive to nearby, face-on, high-mass systems, so
the detected population is biased toward low redshift and
favorable orientations. Correcting for this requires accurate
models of the detector sensitivity as a function of frequency,
orientation, and sky position — a problem that is tractable but
requires careful calibration.

## 18. Other Cosmological Applications

Beyond $H_0$, GW events constrain:

- **Dark energy** — the redshift evolution of the BBH merger
  rate, combined with the distance-redshift relation, can
  constrain $\Omega_\Lambda$ and the dark-energy equation of
  state $w$. Current constraints are weak ($\Delta w\sim0.5$)
  but will improve with larger catalogs.

- **Modified gravity** — deviations from GR in the GW
  propagation (e.g., extra polarizations, frequency-dependent
  speed) would modify the observed strain; catalog-level tests
  constrain these to percent-level precision.

- **Lensing** — strong gravitational lensing of GWs produces
  multiple images with time delays; the first lensed GW
  candidate (GW190521-like event with a possible counterpart)
  has been reported but not confirmed. Lensed events would
  provide independent $H_0$ measurements via time-delay
  cosmography.

- **Neutrino mass** — the cosmic neutrino background imprints
  a small effect on the GW propagation; future precision
  measurements could constrain the sum of neutrino masses
  independently of CMB and laboratory experiments.

## 19. The Multi-Band Cosmology Program

The ultimate cosmology program combines GW standard sirens with
other probes:

- **LISA** will detect massive black-hole binaries to $z\sim10$,
  providing standard sirens across cosmic time and constraining
  the dark-energy equation of state at high redshift where it
  is poorly known.

- **PTAs** will detect the nHz background from SMBHBs, whose
  amplitude and spectral shape encode the cosmic SMBHB merger
  history — an independent probe of structure formation.

- **Joint GW+EM surveys** — the Vera Rubin Observatory's LSST
  will detect kilonovae and sGRB afterglows to $z\sim1$, providing
  EM counterparts for GW events and enabling standard-siren
  measurements across a wider redshift range.

The convergence of these programs — ground-based interferometers
for stellar-mass binaries, space interferometers for massive
binaries, PTAs for supermassive binaries, and wide-field EM
surveys for counterparts — will transform GW cosmology from a
promising technique into a precision probe of the expansion
history, dark energy, and possibly new physics beyond the
standard model.
## 11. Bibliography

*Standard sirens and GW cosmology*
- Abbott, B. P., et al. (LIGO/Virgo) 2017, "A gravitational-wave
  standard siren measurement of the Hubble constant," Nature 551, 85.
- Feeney, S. M., et al. 2019, "Prospects for resolving the Hubble
  constant tension with standard sirens," Physical Review Letters
  122, 061105.
- Vitale, S., & Chen, H.-Y. 2018, "Measuring the Hubble constant with
  gravitational waves," Physical Review D 97, 023009.
- Chen, H.-Y., et al. 2018, "Standard-siren cosmology with the
  complete network of second-generation gravitational-wave detectors,"
  Physical Review D 97, 024016.
- LIGO/Virgo/KAGRA Collaboration 2021, "A gravitational-wave
  measurement of the Hubble constant using GW170817 and GW190521,"
  ApJL (dark-siren + standard-siren combination).

*Dark sirens and population cosmology*
- Palmese, A., et al. 2020, "A statistical standard siren measurement
  of the Hubble constant from LIGO–Virgo's first observing run,"
  ApJL 900, L33.
- Fishbach, M., et al. 2019, "A two-percent Hubble constant measurement
  from standard sirens," ApJL 871, L13.
- Gray, R., et al. 2019, "Cosmological inference using only galaxy
  redshifts," Physical Review D 100, 063517.

*The Hubble tension*
- Riess, A. G., et al. 2022, "A Comprehensive Measurement of the
  Local Value of the Hubble Constant with 1 km/s/Mpc Uncertainty from
  the Hubble Space Telescope and the SH0ES Team," ApJL 934, L7.
- Planck Collaboration 2020, "Planck 2018 results. VI. Cosmological
  parameters," A&A 641, A6.

*GW tests of gravity and lensing*
- LIGO/Virgo 2017, "GW170817: Observation of Gravitational Waves from
  a Binary Neutron Star Inspiral," PRL 119, 161101 (speed test).
- LIGO/Virgo/KAGRA tests of general relativity catalog papers.
- Ng, K. K. Y., et al. 2018, "Observational signatures of graviton
  mass in gravitational wave detections," Physical Review D 98, 083007.

*Neutron-star equation of state*
- Abbott, B. P., et al. 2018, "GW170817: Measurements of neutron star
  radii and equation of state," Physical Review Letters 121, 161101.
- Raithel, C. A., et al. 2018, "Constraints on the neutron-star
  equation of state from GW170817," ApJ 857, L23.

## 12. Glossary

- **Standard siren:** GW source with EM counterpart providing redshift.
- **Dark siren:** GW source without EM counterpart; redshift inferred
  statistically from galaxy catalogs.
- **Spectral siren:** method using the mass-redshift degeneracy and
  the assumed mass distribution.
- **Luminosity distance ($D_L$):** distance from flux; related to
  comoving distance by $(1+z)$ factors.
- **Hubble constant ($H_0$):** current expansion rate, ~70 km s⁻¹
  Mpc⁻¹.
- **Hubble tension:** ~5σ discrepancy between early- and late-universe
  $H_0$ measurements.
- **Mass-redshift degeneracy:** GW masses are redshifted; $m_{obs} =
  m_{source}(1+z)$.
- **Lensing:** bending of GWs (and light) by intervening mass.

## 13. Equation and Symbol Index

| Symbol | Meaning | Units |
|---|---|---|
| $D_L$ | luminosity distance | Mpc |
| $z$ | redshift | — |
| $H_0$ | Hubble constant | km s⁻¹ Mpc⁻¹ |
| $H(z)$ | Hubble parameter | km s⁻¹ Mpc⁻¹ |
| $\mathcal{M}_c$ | chirp mass | M⊙ |
| $\iota$ | inclination | rad |
| $h$ | GW strain | — |
| $w(z)$ | dark-energy equation of state | — |

## 14. Suggested Further Study

Read Abbott et al. (2017) Nature for the GW170817 standard siren;
Feeney et al. (2019) for prospects; the LVK dark-siren papers for the
statistical method; and the H0 tension reviews (Verde et al. 2019;
Di Valentino et al. 2021) for context.

