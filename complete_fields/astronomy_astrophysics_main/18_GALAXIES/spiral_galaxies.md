---
domain_id: AA-18-301
title: Spiral Galaxies
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: galaxies-specialist
keywords: [spiral galaxies, Hubble sequence, density wave, pitch angle, disk, bulge, grand-design, flocculent, Milky Way, Andromeda]
evidence_labels: [MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/18_GALAXIES/spiral_galaxies.md
document_type: document
last_reviewed: 2026-11-24
---

# Spiral Galaxies

**Abstract.** Spiral galaxies are rotationally supported disk systems
characterized by spiral arm structure, a central bulge, and a flat
disk of gas and young stars. They dominate the luminous galaxy
population by number and are the class to which both the Milky Way
and Andromeda (M31) belong. This treatise covers the physical
structure of spiral disks, the Hubble classification scheme, the
density-wave theory of spiral arms, scaling relations that link
spiral morphology to dynamics and star formation, and the role of
spirals as laboratories for star formation and galaxy evolution [OBSERVATIONALLY INFERRED].

**Keywords:** spiral galaxies, Hubble sequence, density wave, pitch
angle, disk–bulge decomposition, grand-design vs. flocculent,
stellar mass, star formation rate.

---

## 1. Definition and Scope

A spiral galaxy is a disk galaxy whose projected light distribution
shows two or more logarithmic spiral arms emanating from a central
spheroidal component. Operationally, the spiral class comprises
Hubble types Sa, Sb, Sc and their barred variants SBa, SBb, SBc,
plus the intermediate S0/a and SAB types. The class is defined by
(1) a rotation-dominated disk, (2) organized spiral structure
rather than smooth dust lanes or irregular clumps, and (3) a broad
range of bulge-to-disk ratios decreasing from Sa to Sc.

Spirals occupy the star-forming, gas-rich end of the galaxy
population: their disks contain significant amounts of neutral and
molecular gas (typically 10^9–10^11 M_sun in HI plus H2), and
their young populations dominate the blue/UV luminosity.

## 2. Historical Origins

- **1755:** Immanuel Kant argued, in his *Universal Natural
  History*, that the "nebulae" seen in telescopes could be
  island universes — distant star systems viewed edge-on or
  face-on. DIRECTLY OBSERVED as a philosophical argument; the
  physics was unresolved for two centuries.
- **1845:** Lord Rosse's 72-inch Leviathan telescope at Birr
  Castle resolved spiral structure in M51 (the "Whirlpool") and
  M101, proving that nebulae had internal structure incompatible
  with a uniform gas cloud. DIRECTLY OBSERVED.
- **1920:** Shapley–Curtis debate; **1923–24:** Edwin Hubble's
  Cepheid variables in M31 (published 1925, Hubble 1925) placed
  Andromeda at ~285 kpc (modern value ~780 kpc; Hubble's value was
  later revised after Baade's Population II correction), proving
  spirals are external galaxies. DIRECTLY OBSERVED.
- **1926:** Hubble's classification of extragalactic nebulae
  introduced the tuning-fork diagram including spirals, ellipticals,
  and irregulars. DIRECTLY OBSERVED (classification is a
  phenomenological model).
- **1964–65:** Lin & Shu proposed the quasi-stationary density
  wave theory of spiral arms, explaining how spiral patterns can
  persist despite differential rotation. THEORETICALLY DERIVED;
  MULTI-OBSERVATION SUPPORTED.
- **1973:** Roberts, Roberts & Shu showed that spiral shocks
  trigger star formation along arms; subsequent H-alpha and
  molecular-line mapping confirmed young stars and CO emission
  concentrated in arms. DIRECTLY OBSERVED.

## 3. Development of Scientific Understanding

Key stages:

1. **Structural era (1920s–50s):** photographic atlases (Hubble,
   Sandage), photometric decomposition into bulge + exponential
   disk (Freeman 1970), and recognition that disks have nearly
   constant surface brightness in the inner regions (Freeman
   disks).
2. **Gas and dynamics (1950s–80s):** 21-cm HI mapping (Roberts
   1962 onward), rotation curves revealing flat outer rotation
   (Rubin, Ford & Thonnard 1978; Bosma 1978), and the dark matter
   problem for disks.
3. **Star formation era (1980s–present):** H-alpha surveys
   (Kennicutt et al.), UV imaging with GALEX, IR surveys (IRAS,
   Spitzer, Herschel, JWST) tracing dust-obscured star formation,
   and spatially resolved studies with IFUs (CALIFA, MaNGA, SAMI).
4. **Milky Way as a spiral:** Since the 1950s it has been known the
   Sun lies in a disk with spiral structure; BeSSeL, VLBI parallax,
   and Gaia have mapped the Milky Way's arms in detail, confirming
   a multi-armed (likely four-armed) grand-design pattern with a
   central bar.

## 4. Fundamental Physical Principles

### 4.1 Gravitational equilibrium

A spiral disk is a collisionless stellar system embedded in a dark
matter halo. The disk is not in hydrostatic equilibrium (unlike an
elliptical) but in approximate centrifugal equilibrium: each
star orbits in the combined potential of the disk, bulge, and halo.

### 4.2 Differential rotation

Spiral galaxies rotate differentially: the angular velocity
Ω(R) generally declines with radius R in the inner disk (solid-body
rising, then Keplerian-like decline in the absence of dark matter),
then flattens in the outer disk where the halo dominates
(MULTI-OBSERVATION SUPPORTED). Differential rotation shears any
material pattern on a timescale ~ 2π/|R dΩ/dR|, so fixed spiral
features cannot be material arms — this motivated density waves [THEORETICALLY DERIVED].

### 4.3 The density wave theory

Lin & Shu (1964, 1966) proposed that spiral arms are quasi-stationary
density enhancements — waves in the stellar disk — that rotate at a
fixed pattern speed Ω_p. Stars and gas pass through the wave,
experiencing a periodic enhancement of the gravitational potential.
For the wave to be self-sustained, the disk must support swing
amplification (Toomre's mechanism) near corotation.

**Key equations.**

*Epicyclic frequency* (for near-circular orbits):

  κ² = R dΩ²/dR + 4Ω²          [s⁻²]

Dimensional analysis: Ω has units s⁻¹, so κ² has s⁻². ✓

*Toomre stability parameter* (axisymmetric stability of a cold
disk):

  Q = σ_r κ / (3.36 G Σ_gas-free)   (common form Q = σ κ/(π G Σ)
                                      for a one-component disk)

where σ_r is the radial velocity dispersion (m s⁻¹), κ is the
epicyclic frequency, G = 6.674×10⁻¹¹ m³ kg⁻¹ s⁻², and Σ is the
surface density (kg m⁻²). Stability requires Q ≳ 1 (for the gas-free
stellar disk Q ≳ ~1.5–2 empirically). Spiral structure is favored
in disks with 1 ≲ Q ≲ 2. THEORETICALLY DERIVED; widely used.

*Pitch angle and pattern speed.* For a logarithmic spiral
r = r₀ exp(θ tan i_p), where i_p is the pitch angle, the pattern
speed can be measured by the Tremaine–Weinberg method:

  Ω_p = ∫Σ v_los dA / ∫Σ x dA   (for a tracer population Σ)

where v_los is line-of-sight velocity along the major axis and x is
the position along the major axis. Tremaine & Weinberg (1984)
applied this to measure pattern speeds in real galaxies. DIRECTLY
OBSERVED methodology.

### 4.4 Star formation in spiral arms

The compression of gas in spiral density waves triggers molecular
cloud formation and star formation. Kennicutt's Schmidt-law
relation between gas surface density Σ_gas and star formation rate
surface density Σ_SFR:

  Σ_SFR = A Σ_gas^N,   N ≈ 1.4 ± 0.15 (Kennicutt 1998)

is empirically established on kiloparsec scales across normal
spirals. At sub-kpc scales the relation steepens or breaks — a
key current research area.

## 5. Mathematical Foundations

### 5.1 Exponential disk

Freeman (1970) showed spiral disks have approximately exponential
surface brightness profiles:

  I(R) = I₀ exp(−R/h_R)

where h_R is the disk scale length. Deprojection gives the
three-dimensional density approximately as

  ρ(R,z) = ρ₀ exp(−R/h_R) sech²(z/(2h_z))

for an isothermal sheet of scale height h_z. h_R ranges ~1–8 kpc
for normal spirals; h_z ~ 0.3–1 kpc. MULTI-OBSERVATION SUPPORTED.

### 5.2 Circular velocity and the baryonic Tully–Fisher relation

For an exponential disk plus halo, the circular speed is

  v_c²(R) = R dΦ/dR = v_disk² + v_halo² + v_bulge²

The baryonic Tully–Fisher relation (BTFR) is an empirical power law
between baryonic mass M_b and asymptotic rotation speed v_f:

  M_b ∝ v_f^α,   α ≈ 3.5–4 (McGaugh et al. 2000; Lelli et al. 2016)

with intrinsic scatter ~0.1 dex when using baryonic (not
luminosity-only) mass. This is one of the tightest empirical
relations in galaxy astrophysics and is a key test of galaxy
formation models. OBSERVATIONALLY INFERRED.

### 5.3 Worked example: rotation speed of the Milky Way

The Sun orbits at R₀ ≈ 8.2 kpc with v₀ ≈ 229–233 km s⁻¹
(Grav collaboration 2019/2021). The local circular period:

  T = 2πR₀/v₀ = 2π (8.2×3.086×10¹⁹ m)/(2.3×10⁵ m s⁻¹)
    ≈ 2.19×10¹⁶ s ≈ 2.2×10⁸ yr ≈ 220 Myr

(Galactic year). Consistent with the ~230 Myr often quoted.
DIMENSIONAL CHECK: distance/velocity = time. ✓

## 6. Physical Mechanisms

### 6.1 Spiral arm structure

Two competing (complementary) pictures:

- **Density wave (LIN_SHU):** quasi-stationary spiral pattern;
  arms are regions of enhanced stellar and gas density.
  Predicts sharp dust lanes on the concave (inner) edge of arms in
  trailing spirals, offset star formation, and a measurable
  pattern speed. MULTI-OBSERVATION SUPPORTED.
- **Flocculent / transient spirals:** arms are sheared, recurring
  patterns generated by swing-amplified noise and/or stellar
  bars and interactions; no long-lived pattern speed. Explains
  flocculent galaxies like NGC 2841 vs. grand-design M51.
  STRONGLY SUPPORTED INCOMPLETE — both may operate in different
  galaxies.

Observed correlations: grand-design spirals are more common in
binaries/interacting systems; flocculent spirals are more isolated [MULTI-OBSERVATION SUPPORTED].
(Givens et al. 2021; Elmegreen & Elmegreen studies.)
OBSERVATIONALLY INFERRED.

### 6.2 Bars

Approximately two-thirds of disk galaxies host a bar
(MULTI-OBSERVATION SUPPORTED; e.g., SDSS studies find bar fractions
~50–70% rising to higher values at z~0 when including weak bars).
Bars are non-axisymmetric stellar structures that drive gas inward,
funnel material to the center, and can trigger nuclear starbursts
and feed AGN. Bars and spiral arms often coexist (SB types) and can
be coupled resonances of the same pattern.

### 6.3 Bulge formation

Bulges are classified as classical (hot, dispersion-supported,
formed early by mergers or violent disk instabilities) or
pseudo-bulges (cold, rotation-supported, formed by secular bar
evolution). The Sa→Sc sequence correlates with decreasing bulge
fraction and increasing gas fraction. Pseudo-bulge dominance in
late-type spirals is linked to secular evolution. OBSERVATIONALLY
INFERRED.

## 7. Classification Systems

### 7.1 Hubble sequence (de Vaucouleurs refinement)

  Sa/SBa — tightly wound arms, large bulge, smooth arms
  Sb/SBb — intermediate
  Sc/SBc — loosely wound arms, small bulge, knotty arms
  Sd/SBd — very open arms, dominant disk
  Sm — Magellanic irregular (transition)

Subtypes 0–9 refine the sequence. De Vaucouleurs added rings and
bars. The Hubble type correlates with color (Sa redder), gas
fraction (Sc gas-rich), star formation rate (Sc higher), and bulge
fraction. Phenomenological model; physically motivated by
formation history.

### 7.2 Arm classes

- **Grand-design:** two symmetric, well-defined arms (e.g., M51,
  M81, Milky Way).
- **Flocculent:** patchy, multi-armed, no global pattern (e.g.,
  NGC 2841, many isolated spirals).
- **Multiple-armed / intermediate.**

### 7.3 Other schemes

- van den Bergh luminosity class (I–V)
- DDO system (van den Bergh 1959) based on surface brightness
- Photometric bulge/disk decomposition (Sérsic + exponential)
- Mid-IR classifications tracing star formation

## 8. Observational Evidence

### 8.1 Surface photometry

Exponential disks are established by surface-brightness
profile fitting across thousands of galaxies (SDSS, S4G survey —
Sheth et al. 2010). The S4G 3.6 μm survey provides bulge/disk
decompositions for ~2400 nearby galaxies. DIRECTLY OBSERVED.

### 8.2 Rotation curves

Flat rotation curves out to several disk scale lengths are
directly observed in Hα and HI for hundreds of spirals (e.g.,
THINGS survey — Walter et al. 2008; SPARC — Lelli, McGaugh &
Schombert 2016). The flatness implies dark matter halos
(OBSERVATIONALLY INFERRED; the dark matter interpretation is
STRONGLY SUPPORTED).

### 8.3 Spiral structure in gas and stars

CO maps (e.g., PHANGS-ALMA survey, ~90 galaxies) resolve molecular
arms and measure pattern speeds; JWST NIRCam imaging reveals
stellar arms and dust structure in nearby spirals. DIRECTLY
OBSERVED.

### 8.4 Star formation tracers

Hα (e.g., SINGS, KINGFISH), FUV (GALEX), and IR (Spitzer, Herschel,
WISE) show star formation concentrated along spiral arms in
grand-design spirals, and more diffuse in flocculent disks.
MULTI-OBSERVATION SUPPORTED.

## 9. Instrumentation and Measurement

- Optical imaging: SDSS, DESI Legacy Imaging, HST/JWST for
  resolved stellar populations.
- Hα narrowband surveys (e.g., CALIFA, MaNGA IFU surveys —
  Bundy et al. 2015; Bundy et al. 2014 for SAMI).
- HI 21-cm: ALFALFA (Haynes et al. 2018), WALLABY (ASKAP).
- CO: PHANGS-ALMA, HERACLES.
- IR: Spitzer SINGS, Herschel KINGFISH, WISE, JWST MIRI.
- Astrometry: Gaia for the Milky Way's structure (spiral arms
  traced via OB associations, masers, open clusters).

## 10. Theoretical Models

- **Static density wave (Lin–Shu):** self-consistent modes of the
  disk; swing amplification by Toomre; predicts two-armed patterns
  in massive disks.
- **Dynamic/transient spiral models:** spirals are recurrent
  sheared features from noise, bars, or interactions
  (Sellwood & Carlberg 1984; D'Onghia et al. 2013).
- **Tidal perturbation model:** grand-design patterns excited by
  companions (M51's companion NGC 5195 is the textbook case;
  Toomre & Toomre 1972 N-body simulations).
- **Cosmological simulations:** IllustrisTNG, EAGLE, FIRE, and
  Auriga produce realistic spiral morphologies, bars, and scaling
  relations, linking spirals to hierarchical assembly. MULTI-
  OBSERVATION SUPPORTED where they reproduce BTFR and size–mass
  relations; still limited by resolution and subgrid physics.

## 11. Important Discoveries

1. **Spiral structure resolved (1845, Rosse):** first proof that
   nebulae are structured systems. DIRECTLY OBSERVED.
2. **External nature of spirals (1924, Hubble):** Cepheid distance
   to M31. DIRECTLY OBSERVED.
3. **Flat rotation curves / dark matter (1970s):** Rubin, Ford,
   Thonnard; Bosma; Ostriker & Peebles. OBSERVATIONALLY INFERRED.
4. **Exponential disks (Freeman 1970):** universal profile.
   DIRECTLY OBSERVED.
5. **Density wave theory (Lin & Shu 1964–66):** explained spiral
   persistence. THEORETICALLY DERIVED; MULTI-OBSERVATION
   SUPPORTED.
6. **Bar fraction and secular evolution (1990s–present):** bars
   reshape disks over Gyr. OBSERVATIONALLY INFERRED.
7. **Tully–Fisher relation (1977) and baryonic version
   (McGaugh et al. 2000):** key scaling relation. OBSERVATIONALLY
   INFERRED.

## 12. Major Scientific Contributors

- Edwin P. Hubble — classification, extragalactic distances.
- Ira S. Bowen, Walter Baade — stellar populations, Cepheid
  calibration.
- C. C. Lin & Frank H. Shu — density wave theory.
- Alar Toomre — swing amplification, tidal models.
- Vera Rubin, Kent Ford, Mort Roberts — rotation curves.
- Ken Freeman — exponential disks.
- R. Brent Tully, J. R. Fisher, Stacy McGaugh — Tully–Fisher.
- Kartik Sheth, Lauranne Lanz — S4G survey.
- Adam Leroy — PHANGS-ALMA.
- Jo Bovy, Hans-Walter Rix — Milky Way structure.

## 13. Important Objects and Systems

- **Milky Way:** Sb/Sc barred spiral; ~30 kpc disk diameter;
  four-armed spiral (Perseus, Scutum–Centaurus, Sagittarius–Carina,
  Outer); central bar ~4–5 kpc; Solar circle R₀ ≈ 8.2 kpc.
  MULTI-OBSERVATION SUPPORTED.
- **M31 (Andromeda):** Sa/SAb giant spiral; ~220 kpc diameter;
  most massive Local Group spiral (~10^12 M_sun total incl. halo);
  prominent bulge, ring structure; approaching the Milky Way for a
  future merger (~4–5 Gyr). DIRECTLY OBSERVED.
- **M51 (Whirlpool):** grand-design SABbc interacting with NGC
  5195; archetype of tidal spiral structure.
- **M81:** grand-design SA(s)ab; nearby, well-studied arms.
- **NGC 1232:** grand-design Sc, "Eye of God" nickname.
- **NGC 2841:** flocculent Sa, high inclination.
- **M33 (Triangulum):** flocculent Sd, third-largest Local Group
  galaxy.
- **NGC 4414:** multi-armed Sc used for distance/structure studies.

## 14. Representative Case Studies

### 14.1 The Milky Way

The Sun sits ~26,000 ly from the Galactic center in the Orion
Spur/Local Arm. Gaia DR3 parallaxes of OB stars and masers have
mapped the disk; BeSSeL maser parallaxes trace arms to ~20 kpc.
The Milky Way is a barred grand-design spiral with a bulge, a thin
and thick disk, and a central black hole Sgr A* (~4×10^6 M_sun).
See 37_MILKY_WAY_ARCHIVE for dedicated treatment.

### 14.2 M51

The Whirlpool Galaxy (D ≈ 8.6 Mpc) is interacting with NGC 5195;
the companion's tidal perturbation drives the spectacular two-armed
pattern. Star formation along the arms is traced by Hα, CO, and IR.
JWST images reveal dust-penetrating stellar structure. The system
is a prototype for interaction-driven spiral structure and a target
of hydrodynamic simulations reproducing its arms.

### 14.3 M31

Andromeda's smooth, mostly grand-design spiral structure, large
bulge, and star formation ring make it the closest analog of a
massive spiral. Its halo is enormous and complex; its future
merger with the Milky Way will produce an elliptical or
lenticular remnant — the archetypal spiral fate.

## 15. Current Research

- **Pattern speeds** measured with Gaia (Milky Way) and IFU
  surveys (external galaxies); testing density wave vs. transient
  models. CONTESTED at the level of which mechanism dominates
  per galaxy.
- **Bar–spiral coupling** and whether bars drive spirals.
- **Milky Way's true morphology:** number of arms, pitch angle,
  bar length; Gaia DR3 and future DR4 will refine.
- **Feedback and quenching:** how spirals lose gas and migrate to
  S0s.
- **Dark matter profiles in disks** from rotation curves
  (cusp vs. core problem — see 320_Galactic Dark Matter Halos) [MULTI-OBSERVATION SUPPORTED].
- **JWST-era resolved stellar populations** in external spirals
  for star formation histories.

## 16. Competing Theories

- **Density wave vs. transient spiral:** long-standing debate;
  modern view is a continuum — some spirals have quasi-stationary
  patterns, others are transient/sheared. CONTESTED per object.
- **Bar formation:** external tidal trigger vs. internal disk
  instability vs. cosmological accretion. MULTI-OBSERVATION
  SUPPORTED for both channels.
- **Bulge formation:** classical (merger) vs. pseudo (secular) —
  both established; relative importance per galaxy CONTESTED.

## 17. Uncertainties and Limitations

- Pattern speeds are hard to measure; Tremaine–Weinberg requires
  inclinations and assumptions about tracer populations.
- Inclination corrections and dust extinction complicate
  photometric decompositions.
- The Milky Way's structure is viewed from inside; extinction and
  the far side are challenging.
- Star formation laws have significant scatter and break down at
  small scales.
- Stellar masses and M/L ratios carry systematic uncertainties
  (IMF, dust).

## 18. Unsolved Problems

- What sets the number of spiral arms (2 vs. 4 vs. many)?
- Why do some spirals remain gas-rich while others quench?
- How do spiral arms connect to the circumgalactic medium and
  gas accretion?
- Do density waves survive in the presence of live gas dynamics
  and feedback?
- How did the Milky Way's bar and spiral structure assemble?
- What is the ultimate fate of spiral structure in cluster
  environments (ram pressure, harassment)?

## 19. Interdisciplinary Relationships

- **Star formation** (17_STAR_FORMATION): spirals are the primary
  sites of disk star formation.
- **Galaxy evolution** (316): spirals evolve into S0s and ellipticals.
- **Dark matter halos** (320): disk rotation curves trace halos.
- **Interstellar medium** (16_INTERSTELLAR_MEDIUM): gas dynamics
  and phase structure in disks.
- **Stellar populations** (13_STELLAR_ASTROPHYSICS): bulge vs. disk
  populations.
- **Cosmology** (20_COSMOLOGY): Tully–Fisher as a distance
  indicator and test of galaxy formation.
- **Galaxy mergers** (314): spiral–spiral mergers produce
  ellipticals.

## 20. Future Research Directions

- Large IFU surveys (MUSE, MaNGA, future ELT instruments) mapping
  stellar and gas kinematics to constrain pattern speeds and mass
  models.
- JWST and ALMA resolved studies of dust, gas, and star formation
  in nearby spirals.
- Gaia DR4 and beyond for a complete 3D map of the Milky Way's
  spiral arms and bar.
- High-resolution cosmological simulations (e.g., FIRE-3, TNG50,
  Auriga) resolving disk instabilities and feedback.
- SKA-era HI surveys mapping gas flows, bars, and accretion in
  thousands of spirals.

## 21. Comprehensive Synthesis

Spiral galaxies are the most common type of star-forming galaxy in
the local universe and the class to which our own Milky Way and
Andromeda belong. Their defining features — a flat, rotation-
supported disk, spiral arm structure, a central bulge, and ongoing
star formation — encode their formation and evolutionary history.
The exponential disk profile, flat rotation curves, and the
Tully–Fisher relation are among the most robust empirical
regularities in extragalactic astronomy. Spiral arms are best
understood as a combination of quasi-stationary density waves
(where they exist) and transient, shear-driven patterns; the
relative importance of these modes is a live research question [OBSERVATIONALLY INFERRED].
Bars, interactions, and environment drive secular evolution that
transforms spirals into lenticulars and, ultimately, through
mergers, into ellipticals. The Milky Way and M31 provide nearby
laboratories, while surveys like SDSS, S4G, PHANGS-ALMA, MaNGA, and
Gaia are delivering statistical samples that are tightening our
understanding of disk structure, dark matter, and star formation
across cosmic time.

## Extended Analysis: Spiral Galaxy Populations and Disk Physics

### The spiral population across the Hubble sequence

Spiral galaxies form the most numerous class of massive galaxies in
the local universe, ranging from tightly wound Sa spirals with
large bulges and smooth arms to loosely wound Sd spirals with small
bulges and fragmented arms, and including barred varieties (SBa-SBd)
in which a central bar channels gas toward the nucleus. They are
found preferentially in the field and in small groups rather than
in rich clusters, though they persist in the outskirts of clusters
and in lower-density regions. Their disks are supported by rotation,
with circular velocities of 100-300 km/s, and they contain the cold
gas reservoirs that fuel ongoing star formation.

The Hubble sequence itself is a sequence of decreasing bulge-to-disk
ratio and increasing openness of the spiral arms, but the physical
processes that produce this sequence are still debated. One view
holds that the sequence reflects a continuum of formation histories:
galaxies that assembled early and experienced major mergers have
larger bulges and earlier-type morphologies, while galaxies that
accreted gas later and avoided major mergers retained smaller
bulges and later-type morphologies. Another view emphasizes the
evolutionary connection: Sa spirals may evolve into Sb and Sc as
their gas is consumed and their disks become more dominated by
young stars, while interactions can drive secular evolution along
the sequence. The truth likely involves both primordial differences
and subsequent evolution.

### Star formation in spiral disks

Spiral arms are not merely density waves in the stellar disk; they
are also the sites of enhanced star formation. The compression of
gas in the arms triggers gravitational collapse and star formation,
producing the bright, blue knots of young stars and H II regions
that trace the spiral pattern. The star formation rate in spiral
arms is typically 2-5 times higher than in the interarm regions,
and the arm/interarm contrast decreases toward the outer disk
where the gas surface density is lower. The efficiency of star
formation — the fraction of gas converted to stars per dynamical
time — is roughly constant across the disk in normal spirals,
suggesting that star formation is regulated by the local gas
density and dynamical time rather than by large-scale processes.

The gas in spiral disks is multiphase: cold molecular gas traced by
CO, warm neutral gas traced by H I, and hot ionized gas traced by
H-alpha and X-rays. The molecular gas is concentrated in the spiral
arms and in the central regions, while the atomic gas is more
extended and shows a flatter distribution. The total gas fraction
declines with radius, and the star formation rate surface density
follows the gas surface density with a roughly linear relation in
the inner disk, steepening in the outer disk where the gas is more
diffuse. This radial variation may reflect changes in the gas
phase balance, the dust content, or the efficiency of star formation
with metallicity and gas surface density.

### Bars and secular evolution

A large fraction of spiral galaxies — roughly two-thirds in the
local universe — host a central bar, a linear, elongated structure
of stars and gas that rotates with a pattern speed slower than the
circular velocity. Bars are not static features; they are density
waves that redistribute angular momentum and drive gas toward the
center. The gravitational torque of the bar removes angular momentum
from the gas, causing it to lose energy and fall inward, fueling
star formation in the nucleus and building up the central mass
concentration. This process can also drive gas outward along the
bar, producing the characteristic dust lanes and star-forming
regions offset from the bar major axis.

Bars are transient or long-lived depending on the galaxy's
properties. In gas-rich galaxies, bars may be weakened or destroyed
by the inflow of gas and the resulting central mass concentration;
in gas-poor galaxies, bars can persist for gigayears. The presence
of a bar correlates with galaxy mass, morphology, and environment:
barred spirals are more common in intermediate-mass galaxies and
in the field, and less common in the densest cluster environments
where tidal interactions may disrupt bars. The interaction between
bars and spiral structure is complex: bars can drive spiral arms
through resonances, and spiral arms can feed gas to the bar,
creating a coupled system of secular evolution.

### Rotation curves and dark matter halos

The rotation curves of spiral galaxies — the circular velocity as
a function of radius — are among the most important diagnostics
of galaxy mass distribution. In the inner regions, the rotation
curve rises steeply, reflecting the concentrated mass of the bulge
and the inner disk. In the outer regions, the curve flattens or
declines slowly, remaining roughly constant out to the largest
measured radii. This flat rotation curve is the classic evidence
for dark matter halos: without a dark matter component, the
rotation curve would decline as r^-1/2 beyond the luminous disk.
The shape of the rotation curve constrains the relative
contributions of the bulge, disk, and halo, and the maximum
rotation velocity correlates tightly with the galaxy's luminosity
and stellar mass — the Tully-Fisher relation.

The Tully-Fisher relation — a correlation between rotation
velocity and luminosity — is one of the tightest scaling
relations in extragalactic astronomy, with a scatter of only
~0.1 dex in luminosity at a given rotation velocity. It reflects
the balance between the gravitational potential (traced by the
rotation velocity) and the stellar mass (traced by the luminosity),
and it is a key test of galaxy formation models. The relation
has been used to measure distances to spiral galaxies out to
hundreds of megaparsecs, and its evolution with redshift provides
a probe of the growth of disk galaxies. The scatter in the
relation is larger for low-mass galaxies and for galaxies with
irregular morphologies, suggesting that the relation is tightest
for massive, regular spirals.

### Spiral structure and density waves

The spiral arms of disk galaxies are density waves — propagating
patterns of enhanced density that rotate through the disk at a
pattern speed slower than the orbital velocity of the stars. The
density wave theory, developed by Lin and Shu in the 1960s,
explains how spiral arms can persist for gigayears despite the
differential rotation of the disk, which would otherwise wind them
up and destroy them within a few rotation periods. The spiral
pattern is a wave in the stellar disk, and the gas responds to the
stellar potential by shocking and forming stars in the arms [OBSERVATIONALLY INFERRED].

The nature of spiral structure — whether it is a long-lived
density wave, a transient swing-amplified feature, or a response
to a bar or companion — remains debated. Simulations show that
spiral arms can be generated by multiple mechanisms: by the
gravitational instability of the disk itself, by the tidal
interaction with a companion galaxy, or by the resonance with a
central bar. The observed diversity of spiral morphologies —
from grand-design two-armed spirals to flocculent multi-armed
systems — may reflect the relative importance of these mechanisms
in different galaxies. The lifetime of spiral arms is also
debated: some simulations suggest they are long-lived density
waves, while others suggest they are transient features that
reform continuously.

### Chemical evolution and stellar populations

Spiral disks show strong radial gradients in metallicity, with
the inner regions more metal-rich than the outer regions. This
gradient reflects the inside-out formation of disks: the inner
disk formed earlier and has had more time to enrich, while the
outer disk is still forming stars from relatively unenriched gas.
The gradient steepens with galaxy mass and may flatten with
redshift, suggesting that chemical evolution is faster in
massive galaxies and that the gradients were steeper in the past.

The stellar populations of spiral disks are composite: the bulge
is dominated by old, metal-rich stars, while the disk contains
a mix of old and young populations with ongoing star formation [OBSERVATIONALLY INFERRED].
The disk's stellar population shows an age gradient, with older
stars in the inner regions and younger stars in the outer
regions, consistent with inside-out formation. The presence of
star formation throughout the disk indicates that gas is still
being accreted or that the gas reservoir is large enough to
sustain star formation for several gigayears. The efficiency of
gas-to-star conversion and the role of feedback in regulating
star formation are key questions in understanding the evolution
of spiral disks.
## 22. Bibliography

**Review articles and books:**
- Binney, J. & Tremaine, S. (2008), *Galactic Dynamics*, 2nd ed.,
  Princeton University Press.
- Sparke, L. S. & Gallagher, J. S. (2007), *Galaxies in the
  Universe*, 2nd ed., Cambridge University Press.
- Kormendy, J. & Kennicutt, R. C. (2004), ARA&A 42, 603 —
  secular evolution and bulge formation.
- Dobbs, C. et al. (2014), in *Planets, Stars and Stellar Systems*,
  Vol. 6 — spiral structure review.

**Original papers:**
- Hubble, E. P. (1926), ApJ 64, 321 — classification.
- Freeman, K. C. (1970), ApJ 160, 811 — exponential disks.
- Lin, C. C. & Shu, F. H. (1964), ApJ 140, 646; (1966), Proc. Nat.
  Acad. Sci. 55, 229 — density wave theory.
- Toomre, A. (1981), in *The Structure and Evolution of Normal
  Galaxies* — swing amplification.
- Rubin, V. C., Ford, W. K. & Thonnard, N. (1978), ApJ 225, L107 —
  flat rotation curves.
- Bosma, A. (1978), PhD thesis, Groningen — HI rotation curves.
- Kennicutt, R. C. (1998), ApJ 498, 541 — Schmidt law.
- McGaugh, S. S. et al. (2000), ApJ 533, L99 — baryonic Tully–Fisher.
- Lelli, F., McGaugh, S. S. & Schombert, J. M. (2016), AJ 152, 157 —
  SPARC.
- Tremaine, S. & Weinberg, M. D. (1984), ApJ 282, L5 — pattern
  speed method.
- Walter, F. et al. (2008), AJ 136, 2563 — THINGS.
- Sheth, K. et al. (2010), PASP 122, 1397 — S4G.
- Bundy, K. et al. (2015), ApJ 798, 7 — MaNGA.

**Catalogues/data:**
- SDSS DR17, S4G (Sheth et al. 2010), 2MASS, GALEX AIS, ALFALFA
  (Haynes et al. 2018), PHANGS-ALMA, Gaia DR3.

**Web resources:**
- NASA/IPAC Extragalactic Database (NED); SIMBAD (CDS).

## 23. Glossary

- **Bulge:** central spheroidal stellar component.
- **Density wave:** quasi-stationary spiral pattern in the disk.
- **Disk scale length (h_R):** exponential decline scale of the disk.
- **Epicyclic frequency (κ):** radial oscillation frequency for
  near-circular orbits.
- **Flocculent spiral:** patchy, multi-armed spiral without a global
  pattern.
- **Grand-design spiral:** galaxy with two symmetric, well-defined
  arms.
- **Pattern speed (Ω_p):** angular speed of the spiral pattern.
- **Pitch angle:** angle between the arm tangent and a circle
  centered on the galaxy.
- **Tully–Fisher relation:** correlation between rotation speed and
  luminosity/mass.
- **Toomre Q:** stability parameter for a differentially rotating
  disk.

## 24. Equation and Symbol Index

- I(R) = I₀ exp(−R/h_R): exponential disk surface brightness.
- κ² = R dΩ²/dR + 4Ω²: epicyclic frequency.
- Q = σ κ/(π G Σ): Toomre stability parameter.
- Σ_SFR = A Σ_gas^N: Kennicutt–Schmidt law.
- Ω_p = ∫Σ v_los dA/∫Σ x dA: Tremaine–Weinberg pattern speed.
- v_c² = v_disk² + v_halo² + v_bulge²: circular velocity budget.
- Symbols: R (radius), Ω (angular velocity), κ (epicyclic
  frequency), σ (velocity dispersion), Σ (surface density), G
  (gravitational constant), h_R (disk scale length), i_p (pitch
  angle), M_b (baryonic mass), v_f (asymptotic rotation speed).

## 25. Suggested Further Study

- Binney & Tremaine, *Galactic Dynamics*, Chapters on disk
  dynamics and density waves.
- Sparke & Gallagher, *Galaxies in the Universe*, Chapters 4–5.
- Lin & Shu (1964, 1966) original density wave papers.
- Kennicutt (1998) for the star formation law.
- Lelli et al. (2016) SPARC for the Tully–Fisher relation.
- Dobbs et al. (2014) review for modern spiral structure.
- Gaia DR3 papers on Milky Way spiral arms (e.g., Hunt & Reffert
  2023) for the Galaxy's structure.

