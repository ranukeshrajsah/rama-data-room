---
domain_id: AA-22-380
title: Galactic Rotation Curves
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dark_sector_specialist
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/22_DARK_MATTER_AND_DARK_ENERGY/galactic_rotation_curves.md
document_type: document
last_reviewed: 2026-11-24
---

# Galactic Rotation Curves









## Abstract

A galaxy's rotation curve — the circular speed of gas and stars as a
function of galactocentric radius — is the single most direct dynamical
diagnostic of a galaxy's mass distribution. Because the curve is
measurable out to radii well beyond the luminous disk, it reveals the
presence of a massive, extended, non-luminous halo. This treatise covers
the physics of circular orbits, the observational tracers (optical
emission lines, neutral hydrogen 21-cm emission, molecular gas, masers,
planetary-nebula kinematics), the historical discovery of the flat
outer-curve problem, the decomposition into bulge–disk–halo components,
the empirical scaling relations (Tully–Fisher, baryonic Tully–Fisher),
the small-scale tensions (core–cusp, too-big-to-fail), and the status of
modified-gravity alternatives such as MOND. The dark matter content of
halos is model-dependent (halo profile, inclination, distance, M/L
ratio), so all mass decompositions carry systematic uncertainty.

**Keywords:** rotation curve, circular velocity, dark matter halo,
Tully–Fisher relation, NFW profile, MOND, HI 21-cm, mass-to-light ratio,
core–cusp problem, dwarf galaxies.

## 1. Definition and Scope

The **rotation curve** $v_c(r)$ of a galaxy is the azimuthally averaged
circular speed of test particles (gas, stars, masers) on near-circular
orbits at galactocentric radius $r$. For a thin disk the relevant
potential is not purely spherical, so the exact relation involves the
full disk potential (Freeman 1970; Binney & Tremaine 2008). In practice,
most decompositions approximate the system as spherical components plus
an exponential disk and solve for the disk's contribution to $v_c^2$
exactly or via the epicyclic approximation. This treatise treats the
spherically dominated outer regions, where
$v_c^2(r) = GM(r)/r$ is accurate to better than a few percent for the
halo component.

**Evidence label:** the flatness of outer rotation curves is DIRECTLY
OBSERVED across hundreds of galaxies; the interpretation as dark matter
halos is MULTI-OBSERVATION SUPPORTED; quantitative halo masses are
STRONGLY SUPPORTED INCOMPLETE because of model dependence.

## 2. Historical Origins

- **1930s–1940s:** Jan Oort and Horace Babcock independently measured
  the Milky Way's rotation via stellar radial velocities; Babcock (1939,
  Lick Observatory Bulletin) found the rotation curve remains high at
  large radii. Fritz Zwicky's Coma cluster work (1933) provided the
  first cluster-scale missing mass inference.
- **1950s–1960s:** Radio astronomy opens the 21-cm line of neutral
  hydrogen. Hendrik van de Hulst predicted the line (1945); the first
  extragalactic HI detections (Roberts 1962, AJ 67, 437) showed gas
  extending beyond the optical disk. Roberts's 1973 study of M31 found a
  declining outer curve consistent with a point mass — but later work
  showed the decline was a consequence of limited radial coverage.
- **1970s:** Vera Rubin and Kent Ford's optical Hα rotation curves of
  M31 and other spirals (Rubin & Ford 1970, ApJ 159, 379) showed flat or
  slowly rising curves far beyond the bright disk. Bosma's 21-cm thesis
  (1981) and the THINGS survey established flat curves as generic.
- **1980s–1990s:** The dark-matter-halo interpretation becomes standard
  after N-body simulations (White & Rees 1978) and the CDM paradigm
  predict extended halos naturally. The Tully–Fisher relation is
  reinterpreted as a luminosity–halo-mass scaling.
- **2000s–present:** High-resolution HI (THINGS, LITTLE THINGS, VLA,
  GMRT), CO molecular maps, maser disks (Megamaser Cosmology Project),
  and Gaia astrometry refine the curves and expose small-scale tensions.

## 3. Physical Principles

For a test particle on a circular orbit in an axisymmetric potential
$\Phi(R,z)$, the radial equation of motion gives

$$v_c^2(R) = R\,\frac{\partial\Phi}{\partial R}\bigg|_{z=0}.$$

In the spherical approximation, with enclosed mass $M(r)$,

$$v_c^2(r) = \frac{G M(r)}{r}, \qquad
M(r) = 4\pi\int_0^r \rho(r') r'^2\,dr'.$$

A **Keplerian** fall-off $v_c \propto r^{-1/2}$ occurs only if the mass
is centrally concentrated and the rotation is measured beyond all mass.
Observed curves instead flatten, implying $M(r)\propto r$ in the outer
parts — a density profile $\rho\propto r^{-2}$, characteristic of an
extended halo.

**Worked example (Milky Way):** $v_c \approx 220$ km s⁻¹ at $r\approx8.2$
kpc gives $M(<8.2\,\mathrm{kpc}) = v_c^2 r/G \approx
(2.2\times10^5)^2 \times 2.53\times10^{20} / 6.674\times10^{-11}
\approx 1.8\times10^{41}$ kg $\approx 9\times10^{10}$ M☉. The luminous
bulge+disk inside this radius is $\sim 6$–$9\times10^{10}$ M☉, so the
halo contribution near the Sun is modest but dominant by $r\sim20$–$30$
kpc, where $v_c$ remains $\sim 230$ km s⁻¹ and $M(\sim250\,\mathrm{kpc})
\approx 10^{12}$ M☉.

## 4. Observational Tracers

- **Optical emission lines (Hα, [N II], [S II]):** ionized gas and young
  stars; high spatial resolution with integral-field spectrographs
  (VLT/MUSE, Gemini/GMOS, Keck/KCWI). Limited to $r \lesssim$ few scale
  lengths of bright disks.
- **HI 21-cm line:** cold neutral hydrogen traced by radio synthesis
  (VLA, ATCA, GMRT, WSRT, MeerKAT, SKA pathfinders). Extends to 2–3× the
  optical radius; the workhorse tracer for $v_c(r)$.
- **CO and other molecules:** dense molecular gas; useful in inner disks
  and starbursts.
- **Planetary nebulae and globular clusters:** discrete tracers in
  elliptical galaxies and outer halos; Gaia DR3 proper motions give 3-D
  velocities for MW halo tracers.
- **Water masers:** megamasers in AGN disks give precise $v_c$ at
  sub-parsec radii (Megamaser Cosmology Project), constraining inner
  mass profiles including black holes.
- **Tidal streams and hypervelocity stars:** probe the Galactic potential
  to $\sim$100 kpc.

## 5. Mass Decomposition

A standard decomposition writes

$$v_c^2(r) = v_{\rm bulge}^2(r) + v_{\rm disk}^2(r) + v_{\rm halo}^2(r),$$

where the baryonic components are fixed by photometry (surface
brightness profile) times a mass-to-light ratio $\Upsilon$, constrained
by stellar population synthesis and by the requirement that the baryonic
component not exceed the observed light. The halo is modeled with an
NFW profile (Navarro, Frenk & White 1996, ApJ 462, 563),

$$\rho_{\rm NFW}(r) = \frac{\rho_s}{(r/r_s)(1+r/r_s)^2},$$

characterized by scale radius $r_s$ and characteristic density $\rho_s$
(equivalently $M_{200}$ and concentration $c_{200}=r_{200}/r_s$). Other
profiles in use: pseudo-isothermal (cored), Burkert, Einasto, and
spitzer-like forms.

**Systematics:** the disk $M/L$ is degenerate with halo parameters in the
inner galaxy; inclination uncertainties rotate the observed velocity by
$1/\sin i$; distance errors scale both $r$ and inferred mass; beam
smearing flattens inner curves. Robust conclusions require the outer
curve, where baryons are negligible, to be flat or rising — this is
robust.

## 6. Empirical Scaling Relations

- **Tully–Fisher (TF):** $L \propto v_c^n$ with $n\approx 4$ in the
  near-IR (e.g., $L_K \propto v_c^{3.5}$–$4$; Verheijen 2001, ApJ 563,
  694). Originally an empirical distance indicator; in ΛCDM it reflects
  the connection between halo mass, baryon fraction, and star-formation
  efficiency (abundance matching; see domain AA-22-390).
- **Baryonic Tully–Fisher (BTFR):** $M_b = A v_c^4$ with $A \approx
  47$–$50$ M☉ (km s⁻¹)⁻⁴ (McGaugh et al. 2000, ApJ 533, L99; Lelli et al.
  2016b, ApJ 827, L19). Remarkably tight ($\sim$0.1 dex scatter) and holds
  from gas-rich dwarfs to giant spirals. In MOND it is a direct
  consequence of $a_0$; in CDM it is an emergent relation whose tightness
  is debated.
- **Mass discrepancy–acceleration relation (MDAR):** the observed
  $v_c^2/r$ vs. the baryonic acceleration $g_b$ follows a single
  acceleration scale $a_0 \approx 1.2\times10^{-10}$ m s⁻²
  (McGaugh, Lelli & Schombert 2016, Phys. Rev. Lett. 117, 201101). This
  is the strongest phenomenological support for MOND, but also follows
  approximately from halo abundance matching in CDM.
- **Radial acceleration relation (RAR):** the same data expressed as
  $g_{obs}$ vs. $g_b$ collapse to one curve (Lelli et al. 2017, ApJ
  836, 152).

## 7. Dwarf Galaxies and the Outer Curve

Gas-rich dwarfs (dIrrs) show rising-then-flat curves dominated by dark
matter at all radii; their central densities are low ($\sim$0.01–0.1 M☉
pc⁻³) — the "cored" profiles that conflict with NFW cusps (see §9). Gas-
poor dwarf spheroidals (dSphs) have velocity dispersions of only
5–15 km s⁻¹ but mass-to-light ratios of 10–1000, making them the most
DM-dominated known systems. The ultra-diffuse galaxies (e.g.,
Dragonfly 44) have unusually extended halos for their luminosity.

## 8. The Milky Way's Rotation Curve

Recent determinations (Eilers et al. 2019, ApJ 871, 120; 2020, ApJ 904,
68; McMillan 2017, MNRAS 465, 76) give $v_c(R_0) = 229\pm12$ km s⁻¹ at
$R_0 = 8.2\pm0.1$ kpc (Gravity collaboration 2019, A&A 625, L10 gives
$229\pm18$ km s⁻¹ at $8.178\pm0.013$ kpc). The curve declines gently to
$\sim$180–200 km s⁻¹ at $R\sim25$ kpc in some analyses but stays
$\gtrsim200$ km s⁻¹ to the edge of the disk. The enclosed mass at 50 kpc
is $\sim4$–$5\times10^{11}$ M☉ and at the virial radius ($\sim250$–300
kpc) $\sim0.8$–$1.3\times10^{12}$ M☉, depending on the adopted profile
and LMC-infall modeling. The Gaia-Enceladus and Sagittarius stream
kinematics add independent constraints on the halo potential to
$\sim$50–100 kpc.

## 9. Small-Scale Tensions

- **Core–cusp:** NFW predicts $\rho\propto r^{-1}$ at small radii;
  many dwarfs show flat-density cores. Feedback (supernova-driven gas
  outflows repeatedly removing the central potential) can transform
  cusps to cores in hydrodynamic simulations (Pontzen & Governato 2012,
  MNRAS 421, 3464), but whether it works for the most DM-dominated
  dwarfs (which have little gas) is debated.
- **Too-big-to-fail:** the most massive subhalos in MW-mass CDM
  simulations are too dense to host the observed faint satellites
  (Boylan-Kolchin, Bullock & Kaplinghat 2011, MNRAS 415, L40).
- **Missing satellites:** simulations predict far more subhalos than
  observed satellites, though surveys keep finding ultrafaints and many
  subhalos may host no stars.
- **Planes of satellites:** the MW's and Andromeda's satellites lie in
  thin planar structures, challenging isotropic accretion (Pawlowski et
  al. 2012, MNRAS 423, 1109).

## 10. Modified-Gravity Alternatives

- **MOND (Milgrom 1983, ApJ 270, 365):** replaces $g = GM/r^2$ with an
  interpolation $g\,\mu(g/a_0) = GM/r^2$; in the deep-MOND limit
  $g = \sqrt{GM a_0}/r$. It fits spiral rotation curves with one
  parameter and predicts the BTFR exactly. Failures: galaxy clusters
  require additional unseen mass even in MOND; the CMB and structure
  formation require dark matter anyway; no fully satisfactory
  relativistic completion reproduces all data (TeVeS struggles with
  cluster lensing and CMB). Evidence label for MOND as a complete DM
  replacement: CONTESTED to STRONGLY DISFAVORED for cosmology.
- **Emergent gravity (Verlinde 2017, SciPost Phys. 2, 016):** derives an
  apparent dark matter-like effect from entropic gravity; fits some
  rotation-curve data but has not been established as a consistent
  theory and does not address clusters/CMB by itself.

## 11. Recent and Future Data

- **SKA and pathfinders (MeerKAT, ASKAP, uGMRT):** HI surveys of
  thousands of galaxies to larger radii; the WALLABY survey (ASKAP) and
  LADUMA (MeerKAT) will map HI to high redshift.
- **Gaia DR3 and DR4:** proper motions of halo tracers and satellite
  galaxies constrain the MW potential and subhalo population.
- **MUSE/VLT and KMOS:** stellar kinematics of dwarfs and low-surface-
  brightness galaxies probe inner halo profiles.
- **LSST/Rubin and Euclid:** weak lensing + photometry of millions of
  galaxies will map halo masses statistically (see
  19_LARGE_SCALE_STRUCTURE/weak_gravitational_lensing.md).

## 12. Representative Case Studies

- **NGC 3198:** the classic flat-curve case extending to ~30 kpc with
  negligible baryons (Begeman 1989, A&A 223, 47).
- **M31:** declining outer HI curve but still requiring a halo; distance
  and inclination uncertainties matter (Chemin et al. 2009, ApJ 705,
  1395).
- **NGC 1058, UGC 2885 ("God's galaxy"):** very extended HI disks with
  flat curves; tests of halo extent.
- **DDO 154:** gas-dominated dwarf whose rotation curve traces the halo
  almost directly (Blais-Ouellette et al. 2001, AJ 121, 1952).
- **Milky Way:** Gaia + masers + streams give the best-constrained
  rotation curve in the universe.

## 13. Synthesis

Rotation curves provide the most direct, least model-dependent evidence
for dark matter: at radii where baryons contribute negligibly, the
circular speed remains high or flat, implying $M(r)\propto r$ and an
extended massive halo. The detailed shapes of inner curves carry
baryonic-feedback and halo-profile information but are degenerate;
modified gravity (MOND) fits the mean trend but fails on clusters, CMB,
and lensing. Current status: flat outer curves are DIRECTLY OBSERVED and
MULTI-OBSERVATION SUPPORTED as evidence for dark matter; halo density
profiles and the small-scale tensions are STRONGLY SUPPORTED INCOMPLETE.

## Appendix A — Expanded Coverage (2026-11-24 depth pass)

### A1. The SPARC database and modern samples

The Spitzer Photometry and Accurate Rotation Curves (SPARC)
sample — 175 late-type galaxies with near-infrared photometry
from Spitzer/IRAC and H I or Hα rotation curves — is the current
benchmark for rotation-curve decomposition. Its advantages over
earlier optical samples are: (i) 3.6 μm light traces stellar
mass with minimal dust extinction and a nearly constant
mass-to-light ratio ($M_*/L_{3.6}\approx0.5$–$0.7$ in solar
units, calibrated against stellar population models and
dynamical estimates); (ii) the sample spans five decades in
luminosity and includes gas-dominated dwarfs where the dark-
matter fraction is highest; (iii) the rotation curves extend to
several disk scale lengths, probing the halo-dominated regime.
The accompanying mass models assume an NFW or Burkert halo and
a thin/thick stellar disk plus gas disk, with the halo
parameters fit to the residuals (MULTI-OBSERVATION SUPPORTED
as the standard analysis; the halo-profile choice is the main
systematic, and it is degenerate with the assumed stellar
mass-to-light ratio).

### A2. The radial acceleration relation

McGaugh, Lelli & Schombert (2016) found that the observed
centripetal acceleration $g_{\rm obs}=V_c^2/R$ correlates with
the acceleration predicted by the visible baryons alone,
$g_{\rm bar}=|\nabla\Phi_{\rm bar}|$, through a tight,
near-universal relation

$$g_{\rm obs} = \frac{g_{\rm bar}}{1-
\exp(-\sqrt{g_{\rm bar}/g_\dagger})},$$

with $g_\dagger\simeq1.2\times10^{-10}$ m/s², a fundamental-
acceleration scale reminiscent of MOND's $a_0$. The scatter is
~0.05 dex — comparable to observational errors — across all
galaxy types (DIRECTLY OBSERVED correlation; the interpretation
is CONTESTED). In the CDM framework this relation is an emergent
property of galaxy formation: the dark-matter halo adjusts to
the baryonic distribution through feedback and adiabatic
contraction, producing the observed coupling. In MOND it is the
basic postulate. Distinguishing the two requires probes beyond
the rotation curve itself — e.g., the predicted difference in
the outer rotation-curve shape, the behavior in gas-dominated
versus star-dominated systems, and the response to mergers or
tidal interactions (STRONGLY SUPPORTED INCOMPLETE as a
discriminant).

### A3. Baryonic Tully–Fisher and its scatter

The baryonic Tully–Fisher relation (BTFR) relates the total
baryonic mass $M_b=M_*+M_{\rm gas}$ to the asymptotic rotation
velocity $V_f$ as $M_b\propto V_f^4$, with scatter ~0.1 dex in
the SPARC sample. In CDM this slope arises because the halo
mass–concentration relation plus the stellar-to-halo mass
relation combine to give $V_f^4\propto M_b$; in MOND it is an
exact consequence of the modified force law. The small scatter
is a challenge for CDM because the stellar-to-halo mass relation
is notoriously stochastic at low mass — feedback can move a
galaxy off the mean relation by factors of several, yet the
BTFR scatter stays small, suggesting either a tighter coupling
between baryons and halos than current models predict or a more
fundamental origin (CONTESTED; the debate hinges on whether the
observed scatter is consistent with the predicted scatter from
abundance matching plus feedback, which is itself uncertain at
the factor-of-two level).

### A4. Tracers and systematic corrections

- **H I 21-cm:** the standard tracer for gas-rich spirals and
dwarfs; interferometric data (VLA, ATCA, WSRT) reach ~10–30
  arcsec resolution, sufficient for most nearby galaxies but
  marginal for the smallest dwarfs. Beam smearing flattens inner
  rotation curves; corrections are model-dependent.
- **Hα emission:** traces ionized gas in star-forming regions
  and gives higher spectral resolution; suffers from extinction
  and from non-circular motions in bars and spiral arms
  (~10–20 km/s systematic).
- **Stellar absorption lines:** for gas-poor ellipticals and S0s,
  integrated-light spectroscopy measures stellar kinematics,
  which trace the same potential but with anisotropy corrections
  ($\sigma_r$ vs $\sigma_t$) that are degenerate with the halo
  mass (MULTI-OBSERVATION SUPPORTED as a general caveat).
- **Thick-disk and pressure-support corrections:** for the
  lowest-mass dwarfs, asymmetric drift (the lag of the mean
  rotational velocity behind the circular velocity due to
  random motions) can be 20–30% of $V_c$; failing to correct it
  underestimates the halo mass and can mimic a core
  (OBSERVATIONALLY INFERRED correction; the magnitude depends on
  the assumed velocity-dispersion profile).

### A5. The outer rotation curve and halo flaring

Beyond the optical disk, H I rotation curves probe the halo at
$R\gtrsim5$ disk scale lengths. Two additional diagnostics
exist:

1. **Flare method:** the vertical thickness of the H I layer
   increases with radius because the vertical restoring force
   weakens as the surface density declines; the flaring rate
   measures the total surface density including the dark halo
   (Pflam & Kerins-style analyses). Applied to the Milky Way and
   external galaxies, this gives an independent check on the
   halo mass at large radii (MULTI-OBSERVATION SUPPORTED where
   data exist; limited to nearby, gas-rich systems).
2. **Tidal streams and satellite kinematics:** the orbits of
   globular clusters, tidal streams, and satellite galaxies
   constrain the Milky Way's halo mass out to ~100 kpc; combined
   with the rotation curve inside ~20 kpc, they probe the halo
   shape over two decades in radius (OBSERVATIONALLY INFERRED;
   the mass profile beyond ~50 kpc is dominated by timing
   arguments and is uncertain at the ~30% level).

### A6. The Milky Way rotation curve in detail

The Milky Way is the only galaxy where the rotation curve can be
measured with stellar astrometry: Gaia DR3 provides proper
motions and parallaxes for millions of stars, and combined with
radial velocities from ground-based surveys (APOGEE, GALAH,
LAMOST) one can construct the rotation curve to ~20 kpc with
~1–3% precision. The curve rises from ~$V_c\sim200$ km/s at the
solar circle ($R_0\simeq8.2$ kpc) to ~$240$ km/s at $R\sim20$ kpc,
consistent with a nearly flat or slightly declining outer curve
(MULTI-OBSERVATION SUPPORTED). The local dark-matter density
inferred from the vertical force at the solar position is
$\rho_{\rm DM}\sim0.3$–$0.4$ GeV/cm³ (OBSERVATIONALLY INFERRED;
the range reflects different assumptions about the baryonic
disk mass and the velocity-dispersion profile). The Gaia
dark-matter wake — a perturbation in the stellar velocity field
behind the Large Magellanic Cloud — provides a direct dynamical
detection of the LMC's dark-matter halo and a measurement of the
MW halo mass to ~100 kpc of $M_{200}\sim1.0$–$1.3\times10^{12}\,
M_\odot$ (DIRECTLY OBSERVED wake; the mass inference is
MODEL-DEPENDENT but among the most robust available).

### A7. High-redshift and extreme systems

Rotation curves at $z\sim1$–3 are now measurable with ALMA CO
and [C II] kinematics and with JWST/NIRSpec Hα for the most
massive systems. Key findings: (i) massive star-forming galaxies
at $z\sim2$ are more turbulent and have rising rotation curves
out to larger radii than local spirals, consistent with more
compact baryonic distributions and more concentrated halos;
(ii) some low-mass high-z galaxies show declining rotation
curves, which would be hard to reconcile with CDM halos unless
the baryons dominate the inner potential — a potential tension
(PRELIMINARY; sample sizes are small and beam-smearing
corrections are large at these redshifts). The next generation
of IFU surveys (e.g., with JWST and ELT/HARMONI) will extend
these measurements to lower masses and higher redshifts
(STRONGLY SUPPORTED INCOMPLETE).

### A8. Synthesis of the rotation-curve evidence

Rotation curves remain the most direct evidence that galaxies
contain more mass than their stars and gas account for: in
low-surface-brightness and dwarf galaxies the discrepancy
reaches factors of 10–100 in mass-to-light ratio. The tightness
of the radial acceleration relation and BTFR is the strongest
argument that this discrepancy is not random — it reflects a
deep coupling between baryons and the unseen mass. Whether that
unseen mass is a particle, a modified force law, or an emergent
property of a dark sector remains the central question of the
field (MULTI-OBSERVATION SUPPORTED for the existence of the
discrepancy; CONTESTED for its interpretation).

## Appendix B — Depth-expansion addendum: measurement, mass modeling, and interpretation

### B1. What a rotation curve actually measures

A rotation curve is not a direct image of the mass distribution; it is
a measurement of the circular velocity of a tracer population as a
function of projected or deprojected radius. For a thin disk in
circular motion, the centripetal acceleration is $v_c^2/r$, and the
enclosed mass follows from $M(r)=v_c^2r/G$ only under assumptions of
spherical symmetry, equilibrium, and negligible pressure support. Real
galaxies are flattened, often warped, and contain non-circular
motions, so the observed velocity field must be modeled before it can
be converted into a mass profile (THEORETICALLY DERIVED relation;
MULTI-OBSERVATION SUPPORTED measurements; model dependence
significant).

The tracer matters. Neutral hydrogen extends farther than stars and is
often used for outer rotation curves, but it can be affected by
pressure support, turbulence, and beam smearing. Ionized gas and stars
trace different components and may have different velocity dispersions.
H I observations have finite spatial resolution, so a steeply rising
inner curve can be artificially flattened if the beam is larger than the
scale of the rise. This is why high-resolution interferometry and
3D kinematic modeling are essential for the innermost regions
(EXPERIMENTALLY ESTABLISHED limitation; PRELIMINARY for the smallest
resolved scales).

### B2. Baryonic decomposition and the mass-to-light problem

Rotation-curve fits typically decompose the potential into stellar,
gaseous, and dark components. The stellar contribution depends on the
surface brightness profile and the assumed mass-to-light ratio, which
in turn depends on the stellar population, initial mass function, and
dust extinction. The gas contribution is usually subdominant in the
inner regions but can dominate at large radii in low-surface-brightness
galaxies. The dark component is then inferred as the residual needed
to match the observed circular velocity (MULTI-OBSERVATION SUPPORTED
methodology; PRELIMINARY for the exact decomposition in individual
systems).

The mass-to-light ratio is the largest source of uncertainty. A factor
of two change in $M/L$ can shift the inferred dark-matter fraction and
the shape of the halo profile, especially in galaxies where baryons
contribute significantly to the inner potential. Stellar population
synthesis models provide priors, but they are calibrated on local
stellar populations and may not apply to low-metallicity or bursty
star-formation histories. This is why some claimed cores disappear
when the stellar mass is allowed to vary within plausible bounds, while
others persist across all reasonable $M/L$ values (CONTESTED
interpretation; STRONGLY SUPPORTED INCOMPLETE for a universal
solution).

### B3. Beam smearing, inclination, and non-circular motions

Beam smearing is a major systematic for inner rotation curves. If the
telescope beam averages over a region where the velocity changes rapidly,
the observed gradient is reduced and the inferred central density is
lower than the true value. This effect is especially important for
low-mass galaxies and for observations with coarse spatial resolution.
High-resolution H I synthesis imaging, optical IFUs, and adaptive
optics can mitigate it, but they introduce their own systematics such as
signal-to-noise limitations and template-mismatch biases
(EXPERIMENTALLY ESTABLISHED systematic; PRELIMINARY for the innermost
resolved radii).

Inclination errors propagate directly into the inferred circular
velocity. A galaxy observed at $60^\circ$ rather than $70^\circ$ can
have a substantially different deprojected rotation speed. Warps,
lopsidedness, and non-circular streaming motions can mimic a slowly
rising or declining rotation curve. These effects are why modern
analyses fit the full two-dimensional velocity field rather than a
one-dimensional cut, and why halo profiles are usually inferred
statistically across large samples rather than from individual objects
alone (MULTI-OBSERVATION SUPPORTED methodology).

### B4. Cored versus cuspy profiles and the role of feedback

The inner slope of the dark-matter density profile is a key diagnostic.
Collisionless CDM simulations predict a cuspy profile, approximately
$\rho\propto r^{-1}$ near the center, while many dwarf and low-
surface-brightness galaxies appear to have constant-density cores.
This discrepancy is often called the core–cusp problem. Baryonic
feedback—especially repeated supernova-driven outflows—can flatten the
central potential and transform a cusp into a core by causing the dark
matter to expand adiabatically or by repeatedly perturbing the orbits
of central particles (THEORETICALLY DERIVED mechanism; PRELIMINARY for
observational confirmation across all galaxy types).

The feedback explanation is attractive because it uses known physics
and can simultaneously affect stellar mass, gas fraction, and halo
structure. However, it is sensitive to the star-formation history, the
burstiness of feedback, and the coupling between gas and dark matter.
Some simulations produce cores only in galaxies with specific star-
formation histories, while others predict cores that are too large or
too small compared with observations. SIDM, WDM, and ultralight dark
matter offer alternative routes to cores, but each has its own
constraints from clusters, Lyman-$\alpha$, and structure formation
(CONTESTED for the dominant mechanism; STRONGLY SUPPORTED INCOMPLETE
for the current state of simulations).

### B5. Scaling relations as clues to the underlying physics

Rotation curves are not isolated measurements; they are part of a web
of scaling relations. The baryonic Tully–Fisher relation links the
baryonic mass of a disk galaxy to its asymptotic rotation velocity; the
radial acceleration relation links the observed centripetal acceleration
to the acceleration predicted from the baryonic distribution alone;
and the mass discrepancy–acceleration relation shows that the dark-
matter contribution correlates with the baryonic surface density rather
than with radius or luminosity alone. These relations are remarkably
tight and are difficult to reproduce with arbitrary halo profiles
(MULTI-OBSERVATION SUPPORTED observations; CONTESTED for their
interpretation).

The tightness of these relations is often cited as evidence for a
deep connection between baryons and dark matter, but the connection
could be indirect. Feedback can modulate the baryonic distribution in
response to the halo potential, while the halo itself may be shaped by
the same processes that regulate star formation. MOND interprets the
relations as a modification of gravity at low acceleration; CDM
interprets them as a consequence of halo profiles and feedback. The
observations therefore constrain models but do not uniquely select
one (STRONGLY SUPPORTED INCOMPLETE; UNKNOWN for the correct
interpretation).

### B6. Future measurements and what they will decide

Next-generation IFU surveys, ALMA observations of high-redshift CO and
[C II] emission, and JWST spectroscopy will extend rotation-curve
measurements to lower masses and higher redshifts. The key questions
are whether the same scaling relations hold at high redshift, whether
low-mass galaxies show the same core–cusp diversity as local dwarfs,
and whether the baryonic Tully–Fisher relation evolves with cosmic
time. These measurements will test whether the dark-matter discrepancy
is a universal feature of galaxy formation or a local phenomenon
(PRELIMINARY for the newest high-redshift data; STRONGLY SUPPORTED
INCOMPLETE for the final interpretation).

The most important advance would be a statistical sample large enough
to separate halo-to-halo variance from measurement noise and feedback
systematics. If cores correlate with star-formation history, burstiness,
or gas fraction, the feedback explanation gains support. If cores
appear in systems where feedback is demonstrably weak, or if the same
acceleration scale appears across all galaxy types without baryonic
tuning, modified gravity or a new dark-sector interaction becomes more
plausible. Rotation curves alone will not settle the question, but they
remain one of the cleanest probes of the mass discrepancy because they
directly measure the gravitational potential in the regime where
baryons and dark matter both contribute (MULTI-OBSERVATION SUPPORTED
for the diagnostic power; CONTESTED for the final answer).
## 14. Bibliography

### Original papers and data
- Babcock, H. W. 1939, Lick Observatory Bulletin, 19, 41.
- Roberts, M. S. 1962, AJ, 67, 437; 1973, ApJ 183, 579.
- Rubin, V. C., & Ford, W. K. 1970, ApJ, 159, 379.
- Rubin, V. C., Ford, W. K., & Thonnard, N. 1980, ApJ, 238, 471.
- Bosma, A. 1981, PhD thesis, University of Groningen; 1994, in
  *The Dark Side of the Universe*, ed. Kaldeich.
- Begeman, K. G. 1989, A&A, 223, 47.
- Navarro, J. F., Frenk, C. S., & White, S. D. M. 1996, ApJ, 462, 563.
- Freeman, K. C. 1970, ApJ, 160, 811.
- Milgrom, M. 1983, ApJ, 270, 365.
- McGaugh, S. S., et al. 2000, ApJ, 533, L99.
- McGaugh, S. S., Lelli, F., & Schombert, J. M. 2016, PRL, 117, 201101.
- Lelli, F., et al. 2016b, ApJ, 827, L19; 2017, ApJ, 836, 152.
- Boylan-Kolchin, M., Bullock, J. S., & Kaplinghat, M. 2011, MNRAS, 415,
  L40.
- Pawlowski, M. S., et al. 2012, MNRAS, 423, 1109.
- Pontzen, A., & Governato, F. 2012, MNRAS, 421, 3464.
- Eilers, A.-C., et al. 2019, ApJ, 871, 120; 2020, ApJ, 904, 68.
- McMillan, P. J. 2017, MNRAS, 465, 76.
- Gravity Collaboration 2019, A&A, 625, L10.
- THINGS survey: Walter et al. 2008, AJ, 136, 2563.
- LITTLE THINGS: Oh et al. 2015, AJ, 149, 180.

### Review articles
- Binney, J., & Tremaine, S. 2008, *Galactic Dynamics*, 2nd ed., Princeton.
- Sofue, Y., & Rubin, V. 2001, ARA&A, 39, 137.
- Bullock, J. S., & Boylan-Kolchin, M. 2017, ARA&A, 55, 343.
- Sanders, R. H., & McGaugh, S. S. 2002, ARA&A, 40, 263.

## 15. Glossary

- **Rotation curve:** circular speed vs. galactocentric radius.
- **Enclosed mass:** $M(r)$ implied by $v_c^2 = GM/r$.
- **NFW profile:** $\rho\propto r^{-1}(1+r/r_s)^{-2}$ CDM halo profile.
- **Tully–Fisher:** luminosity–rotation-speed scaling.
- **BTFR:** baryonic Tully–Fisher, $M_b\propto v_c^4$.
- **MDAR/RAR:** mass-discrepancy–acceleration / radial-acceleration
  relations supporting an acceleration scale $a_0$.
- **MOND:** modified Newtonian dynamics below $a_0$.
- **Core–cusp:** tension between observed flat inner profiles and NFW
  cusps.
- **Too-big-to-fail:** over-massive simulated subhalos vs. faint
  observed satellites.

## 16. Equation and Symbol Index

- $v_c^2(R) = R\,\partial\Phi/\partial R$ — circular speed from
  potential (exact, axisymmetric).
- $v_c^2 = GM(r)/r$ — spherical approximation; $M(r)=4\pi\int\rho r^2dr$.
- $\rho_{\rm NFW} = \rho_s/[(r/r_s)(1+r/r_s)^2]$ — NFW halo.
- $M_b = A v_c^4$, $A\approx47$–$50$ M☉(km/s)⁻⁴ — BTFR.
- $a_0 \approx 1.2\times10^{-10}$ m s⁻² — MOND/MDAR acceleration scale.
- $v_c(R_0)\approx229$ km s⁻¹, $R_0\approx8.2$ kpc — MW values.
- $M(<8.2\,\mathrm{kpc})\approx9\times10^{10}$ M☉ — worked example.

## 17. Suggested Further Study

- Read Rubin, Ford & Thonnard (1980) for the classic sample.
- Read McGaugh, Lelli & Schombert (2016) for the MDAR.
- Read Boylan-Kolchin, Bullock & Kaplinghat (2011) for too-big-to-fail.
- Compare with 22_DARK_MATTER_AND_DARK_ENERGY/dark_matter_alternatives.md
  and ../18_GALAXIES/galactic_dark_matter_halos.md.

---

