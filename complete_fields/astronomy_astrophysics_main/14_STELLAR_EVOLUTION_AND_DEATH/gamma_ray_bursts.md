---
domain_id: AA-14-241
title: Gamma-Ray Bursts
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/14_STELLAR_EVOLUTION_AND_DEATH/gamma_ray_bursts.md
document_type: document
last_reviewed: 2026-11-24
---

# Gamma-Ray Bursts







## Abstract

Gamma-ray bursts (GRBs) are the most luminous electromagnetic events in the
universe — brief flashes of gamma radiation releasing up to ~10⁵⁴ erg
isotropic-equivalent in seconds to minutes. Discovered serendipitously in 1967,
they were mysterious for three decades until their cosmological distances were
established in 1997. GRBs divide into two classes: long-duration bursts
(≳2 s) from the deaths of massive stars (collapsars/hypernovae) and
short-duration bursts (≲2 s) from compact-object mergers (neutron star
mergers). The prompt emission is produced by internal shocks or magnetic
reconnection in relativistic jets, while the afterglow spans the entire
spectrum from X-rays to radio as the jet decelerates in the ambient medium.
GRBs are beamed, so their true event rates are ~100–1000× the observed rates.
This treatise covers the classification, the progenitor models, the prompt and
afterglow physics, the energetics, the host environments, and the role of GRBs
in cosmic chemical enrichment and ultra-high-energy cosmic-ray production.

**Keywords:** gamma-ray burst, collapsar, relativistic jet, afterglow, prompt
emission, short GRB, long GRB, beaming, hypernova, neutron star merger,
internal shock, external shock, host galaxy, ultra-high-energy cosmic rays

## 1. Definition and scope

A gamma-ray burst is a transient event in which a relativistic jet produces a
brief, intense flash of gamma rays — typically lasting ~0.01–100 s — followed
by a longer-lived afterglow at lower energies. The prompt emission is the
initial gamma-ray flash; the afterglow is the subsequent emission from X-rays
to radio as the jet decelerates. GRBs are classified by duration: long GRBs
(≳2 s) and short GRBs (≲2 s), corresponding to different progenitors and
physics. Scope includes the progenitor models (collapsars for long GRBs,
compact-object mergers for short GRBs), the prompt emission mechanism, the
afterglow physics, the energetics and beaming, the host environments, the
connection to supernovae and kilonovae, and the role of GRBs in cosmic
enrichment. It excludes the detailed supernova physics of the collapsar
counterparts (AA-14-236) and the kilonova physics of the merger counterparts
(AA-14-237), though the connections are central.

## 2. Historical origins

GRBs were discovered serendipitously by the Vela satellites in 1967, designed
to monitor nuclear test ban compliance. The bursts were so anomalous that their
existence was initially classified — published only in 1973 (Klebesadel, Strong
& Olson 1973). For two decades, GRBs were thought to be Galactic phenomena;
the cosmological origin was established in 1997 when BeppoSAX localized GRB
970228 and its afterglow was detected at optical wavelengths, allowing a
redshift measurement. The discovery that long GRBs are associated with
hypernovae (SN 1998bw/GRB 980425; SN 2003dh/GRB 030329) came in 1998–2003.
Short GRBs were linked to neutron-star mergers with the detection of
GW170817/GRB 170817A in 2017. The prompt emission mechanism — internal shocks
vs. magnetic reconnection — remains debated. The afterglow physics — external
shocks decelerating in the ambient medium — is well understood.

## 3. Development of scientific understanding

The early models (Paczynski 1986; Goodman 1986) proposed relativistic fireballs
expanding at ~Γ ~ 100–1000. The fireball model explained the non-thermal
spectrum and the rapid variability. The internal-external shock model
(Rees & Mészáros 1994; Paczynski & Xu 1994) proposed that the prompt emission
comes from internal shocks within the jet and the afterglow from external
shocks as the jet decelerates. The collapsar model (Woosley 1993; MacFadyen &
Woosley 1999) provided a progenitor for long GRBs: a rapidly rotating massive
star collapses to a black hole, and the accretion disk powers a relativistic
jet. The merger model for short GRBs was proposed by Eichler et al. (1989)
and confirmed by GW170817. The beaming was inferred from the achromatic
breaks in afterglow light curves (Rhoads 1999) and from the energetics
argument — the isotropic-equivalent energies (~10⁵¹–10⁵⁴ erg) are too large
to be isotropic. Modern work focuses on the prompt emission mechanism
(magnetic reconnection vs. shocks), the jet structure (top-hat vs. structured),
and the connection to supernovae and kilonovae.

## 4. Fundamental physical principles

- **Relativistic jets:** the prompt and afterglow emission come from jets
  moving at Lorentz factors Γ ~ 100–1000; the beaming reduces the true energy
  by a factor ~100–1000.
- **Prompt emission:** produced by internal shocks or magnetic reconnection
  within the jet; the gamma rays are produced by synchrotron or inverse
  Compton scattering of accelerated electrons.
- **Afterglow:** produced by the external shock as the jet decelerates in the
  ambient medium; the emission spans X-rays to radio and declines as a power
  law.
- **Collapsar model:** long GRBs are produced by the collapse of rapidly
  rotating massive stars; the accretion disk powers the jet via the
  Blandford–Znajek mechanism or neutrino annihilation.
- **Merger model:** short GRBs are produced by neutron-star mergers; the
  accretion disk or magnetar powers the jet.
- **Beaming:** the jet opening angle θ_j ~ 0.05–0.3 rad; the true energy is
  E_true = E_iso f_b where f_b ≈ 1 − cos θ_j.
- **Energetics:** the isotropic-equivalent energy E_iso ~ 10⁵¹–10⁵⁴ erg; the
  true energy E_true ~ 10⁴⁹–10⁵¹ erg.
- **Host environments:** long GRBs occur in star-forming galaxies at low
  metallicity; short GRBs occur in both star-forming and elliptical galaxies.
- **Supernova connection:** long GRBs are associated with hypernovae
  (broad-lined Ic SNe); short GRBs are associated with kilonovae.
- **Cosmic rays:** the relativistic jet may accelerate cosmic rays to ultra-
  high energies.

## 5. Mathematical foundations

- **Lorentz factor:** Γ ~ 100–1000; the beaming reduces the true energy by a
  factor ~Γ².
- **Isotropic-equivalent energy:** E_iso = 4π d_L² S_γ / (1+z) where d_L is
  the luminosity distance, S_γ is the fluence, and z is the redshift.
- **Beaming fraction:** f_b ≈ 1 − cos θ_j ≈ θ_j²/2 for small θ_j.
- **True energy:** E_true = E_iso f_b.
- **Jet opening angle:** θ_j ~ 0.05–0.3 rad; inferred from the achromatic
  break in the afterglow light curve.
- **Afterglow flux:** F_ν ∝ t^{-α} ν^{-β} where α, β are power-law indices
  that depend on the shock dynamics and the electron energy distribution.
- **Sedov–Taylor deceleration:** the jet decelerates as it sweeps up ambient
  material; the deceleration time t_dec ~ (E_true / (n m_p c⁵))^{1/3} Γ^{-8/3}
  where n is the ambient density.
- **Prompt variability:** the variability timescale δt ~ R/Γ²c where R is the
  emission radius; δt ~ 0.01–1 s.
- **Internal shock radius:** R_is ~ Γ² c δt ~ 10¹³–10¹⁵ cm.
- **External shock radius:** R_es ~ (3 E_true / 4π n m_p c²)^{1/3} ~ 10¹⁶–10¹⁸
  cm.
- **Spectral indices:** the afterglow spectrum is a power law F_ν ∝ ν^{-β}
  with β ~ 0.5–1.5 depending on the cooling regime.

**Worked example — true energy.** For a GRB with E_iso = 10⁵³ erg and θ_j =
0.1 rad: f_b ≈ θ_j²/2 = 0.005; E_true = 10⁵³ × 0.005 = 5 × 10⁵⁰ erg. This is
typical of long GRBs; short GRBs have E_true ~ 10⁴⁹–10⁵⁰ erg. [THEORETICALLY
DERIVED; calibrated against afterglow observations.]

## 6. Physical mechanisms

- **Progenitor (long GRBs):** a rapidly rotating massive star (initial mass
  ~25–40 M⊙) collapses to a black hole; the accretion disk powers a
  relativistic jet. The star must be stripped of its hydrogen envelope
  (via winds or binary interaction) to allow the jet to break out.
- **Progenitor (short GRBs):** a neutron-star merger; the accretion disk or
  a stable magnetar powers the jet.
- **Jet formation:** the accretion disk powers the jet via the Blandford–Znajek
  mechanism (black hole spin) or neutrino annihilation; the jet is collimated
  by the disk and the surrounding material.
- **Prompt emission:** internal shocks within the jet or magnetic reconnection
  accelerate electrons that radiate gamma rays via synchrotron or inverse
  Compton.
- **Afterglow:** the jet decelerates in the ambient medium; the external shock
  accelerates electrons that radiate from X-rays to radio.
- **Supernova counterpart:** long GRBs are associated with hypernovae —
  broad-lined Ic SNe with extreme energies.
- **Kilonova counterpart:** short GRBs are associated with kilonovae —
  radioactive transients from r-process ejecta.
- **Host environments:** long GRBs occur in star-forming galaxies at low
  metallicity; short GRBs occur in both star-forming and elliptical galaxies.
- **Cosmic rays:** the relativistic jet may accelerate cosmic rays to ultra-
  high energies.

## 7. Classification systems

GRBs are classified by duration, spectral hardness, and progenitor:

- **Duration:** long GRBs (T_90 ≳ 2 s) and short GRBs (T_90 ≲ 2 s). The
  T_90 is the time over which 90% of the fluence is accumulated.
- **Spectral hardness:** short GRBs are typically harder (higher E_peak)
  than long GRBs; the hardness–duration correlation is bimodal.
- **Progenitor:** long GRBs from collapsars (massive star deaths); short
  GRBs from compact-object mergers.
- **Luminosity:** long GRBs have L_iso ~ 10⁵¹–10⁵³ erg s⁻¹; short GRBs have
  L_iso ~ 10⁴⁹–10⁵¹ erg s⁻¹.
- **Host environment:** long GRBs in star-forming galaxies at low
  metallicity; short GRBs in both star-forming and elliptical galaxies.
- **Supernova association:** long GRBs associated with hypernovae; short
  GRBs associated with kilonovae.
- **X-ray flashes:** some events are X-ray flashes rather than gamma-ray
  bursts; they may be off-axis or low-luminosity GRBs.
- **Ultra-long GRBs:** some events last ≳1000 s; their progenitors are
  uncertain.

## 8. Observational evidence

- **Prompt emission:** gamma-ray light curves with rapid variability; the
  spectra are non-thermal with E_peak ~ 100–1000 keV.
- **Afterglow:** X-ray, optical, and radio emission declining as power laws;
  the achromatic break indicates the jet opening angle.
- **Redshifts:** measured from optical afterglows or host galaxies; long GRBs
  are at z ~ 0.1–9, short GRBs at z ~ 0.1–2.
- **Supernova association:** long GRBs are associated with broad-lined Ic SNe
  (hypernovae); confirmed for SN 1998bw, SN 2003dh, SN 2006aj, SN 2010bh,
  SN 2016jca, SN 2017iuk.
- **Kilonova association:** short GRB 170817A was associated with GW170817
  and AT2017gfo.
- **Host galaxies:** long GRBs in star-forming galaxies at low metallicity;
  short GRBs in both star-forming and elliptical galaxies.
- **Beaming:** the achromatic breaks in afterglow light curves indicate jet
  opening angles ~0.05–0.3 rad.
- **Energetics:** the isotropic-equivalent energies ~10⁵¹–10⁵⁴ erg; the true
  energies ~10⁴⁹–10⁵¹ erg.
- **Rates:** the observed rate is ~1–10 per year per 4π sr; the true rate is
  ~100–1000× higher due to beaming.

## 9. Experimental methods and instrumentation

- **Gamma-ray detection:** Fermi GBM, Swift BAT, CGRO BATSE, INTEGRAL for the
  prompt emission.
- **X-ray:** Swift XRT, Chandra, XMM-Newton, NuSTAR for the afterglow.
- **Optical/NIR:** ground-based telescopes, Swift UVOT for the afterglow and
  host galaxies.
- **Radio:** VLA, ATCA, ALMA for the late-time radio afterglow.
- **Gravitational waves:** LIGO/Virgo/KAGRA for compact-object mergers.
- **Time-domain surveys:** ZTF, ASAS-SN, ATLAS, Rubin/LSST for GRB afterglows.
- **Nuclear astrophysics:** laboratory measurements of nuclear reaction rates.
- **Numerical simulations:** relativistic hydrodynamics for jet propagation
  and afterglow emission.

## 10. Theoretical models

- **Fireball model:** a relativistic fireball expands and produces the prompt
  and afterglow emission.
- **Internal-external shock model:** internal shocks produce the prompt
  emission; external shocks produce the afterglow.
- **Magnetic reconnection model:** magnetic reconnection in the jet produces
  the prompt emission.
- **Collapsar model:** rapidly rotating massive stars collapse to black
  holes; the accretion disk powers the jet.
- **Merger model:** neutron-star mergers produce short GRBs; the accretion
  disk or magnetar powers the jet.
- **Structured jet model:** the jet has a structured angular profile; the
  afterglow depends on the viewing angle.
- **Afterglow models:** synchrotron emission from the external shock;
  the light curve and spectrum depend on the shock dynamics.
- **Nucleosynthesis models:** hypernovae and kilonovae produce heavy elements.

## 11. Important discoveries

- **GRB discovery:** Klebesadel, Strong & Olson (1973); the first GRBs were
  detected by Vela.
- **Cosmological origin:** BeppoSAX localized GRB 970228 in 1997; the
  afterglow was detected at optical wavelengths.
- **Long GRB–hypernova connection:** SN 1998bw/GRB 980425; SN 2003dh/GRB
  030329; SN 2006aj/GRB 060218.
- **Short GRB–kilonova connection:** GW170817/GRB 170817A/AT2017gfo in 2017.
- **Beaming:** the achromatic breaks in afterglow light curves; the true
  energies are ~100–1000× smaller than the isotropic-equivalent energies.
- **Collapsar model:** MacFadyen & Woosley (1999); the progenitor for long
  GRBs.
- **Merger model:** Eichler et al. (1989); the progenitor for short GRBs.
- **Host environments:** long GRBs in star-forming galaxies at low
  metallicity; short GRBs in both star-forming and elliptical galaxies.
- **Prompt emission mechanism:** internal shocks vs. magnetic reconnection —
  still debated.
- **Ultra-high-energy cosmic rays:** GRBs may accelerate cosmic rays to
  ultra-high energies.

## 12. Major scientific contributors

Paczynski (fireball model); Goodman (relativistic fireball); Rees & Mészáros
(internal-external shock); Paczynski & Xu (fireball); Woosley (collapsar);
MacFadyen & Woosley (collapsar model); Eichler (merger model); Klebesadel,
Strong, Olson (GRB discovery); van Paradijs, Costa, Fruchter (BeppoSAX);
Kulkarni (afterglows); Waxman (afterglow theory); Sari, Piran, Narayan
(afterglow); Rhoads (beaming); Mészáros (GRB theory); Piran (GRB theory);
Bloom, Perley, Cenko (GRB observations); Fong, Berger (short GRBs); Lazzati
(jet structure); Bromberg (jet propagation); Metzger (kilonovae). This list is
illustrative, not exhaustive.

## 13. Important objects and systems

- **GRB 970228:** first GRB with an optical afterglow; established the
  cosmological origin.
- **GRB 980425 / SN 1998bw:** first long GRB–hypernova association.
- **GRB 030329 / SN 2003dh:** spectroscopic confirmation of the
  GRB–hypernova connection.
- **GRB 060218 / SN 2006aj:** low-luminosity long GRB with a hypernova.
- **GRB 170817A / GW170817 / AT2017gfo:** first short GRB–kilonova
  association; confirmed the merger origin.
- **GRB 090423:** highest-redshift GRB (z ~ 8.2).
- **GRB 080916C:** highest-energy GRB; E_iso ~ 10⁵⁵ erg.
- **GRB 130427A:** very bright nearby GRB; extensive multi-wavelength
  coverage.
- **Host galaxies:** star-forming galaxies for long GRBs; elliptical and
  star-forming galaxies for short GRBs.
- **Long GRBs:** the collapsar population.
- **Short GRBs:** the merger population.

## 14. Representative case studies

**GRB 970228 — the first cosmological GRB.** Detected by BeppoSAX in 1997;
the X-ray afterglow was localized, and the optical afterglow was detected at
z = 0.695. This established the cosmological origin of GRBs and opened the
era of afterglow studies.

**SN 1998bw / GRB 980425 — the first GRB–hypernova association.** A
low-luminosity long GRB with an associated broad-lined Ic supernova; the
hypernova model provided the electromagnetic counterpart and established the
collapsar picture.

**SN 2003dh / GRB 030329 — the spectroscopic confirmation.** The afterglow of
GRB 030329 showed a supernova component that evolved into a broad-lined Ic,
providing direct spectroscopic evidence for the GRB–hypernova connection.

**GRB 170817A / GW170817 / AT2017gfo — the first short GRB–kilonova
association.** A short GRB detected by Fermi and INTEGRAL, coincident with
the gravitational-wave event GW170817 and the kilonova AT2017gfo; confirmed
the merger origin of short GRBs.

**GRB 090423 — the highest-redshift GRB.** At z ~ 8.2, it occurred when the
universe was ~600 million years old; the afterglow provided a probe of the
early universe.

**GRB 080916C — the most energetic GRB.** E_iso ~ 10⁵⁵ erg; the brightest
GRB observed; its energetics challenged the beaming models.

**GRB 130427A — the brightest nearby GRB.** At z = 0.34, it was the brightest
GRB observed in decades; extensive multi-wavelength coverage provided
detailed constraints on the jet and the afterglow.

## 15. Current research

- **Prompt emission mechanism:** internal shocks vs. magnetic reconnection;
  the role of photospheric emission.
- **Jet structure:** top-hat vs. structured jets; the role of viewing angle.
- **Progenitor diversity:** the range of progenitor masses, metallicities,
  and rotation rates.
- **Host environments:** the role of metallicity and star formation in
  producing GRBs.
- **Supernova and kilonova counterparts:** the diversity of electromagnetic
  counterparts.
- **Cosmic rays:** whether GRBs accelerate ultra-high-energy cosmic rays.
- **Neutrinos:** whether GRBs produce high-energy neutrinos.
- **Rates:** the true GRB rate and its connection to the supernova and
  merger rates.
- **Early universe:** GRBs as probes of the first stars and galaxies.
- **Rubin/LSST:** the discovery of many more GRB afterglows.

## 16. Competing theories and open questions

- **Prompt emission mechanism:** internal shocks vs. magnetic reconnection vs.
  photospheric emission — still debated.
- **Jet structure:** top-hat vs. structured jets; the role of viewing angle.
- **Progenitor diversity:** the range of progenitor properties and the
  conditions for GRB production.
- **Beaming:** the exact jet opening angle and the true energy budget.
- **Host environments:** the role of metallicity and star formation.
- **Cosmic rays:** whether GRBs are sources of ultra-high-energy cosmic rays.
- **Neutrinos:** whether GRBs produce high-energy neutrinos.
- **Ultra-long GRBs:** the progenitors of ultra-long GRBs are uncertain.
- **X-ray flashes:** the relationship between X-ray flashes and GRBs.

## 17. Uncertainties and observational limitations

- **Prompt emission mechanism:** the mechanism is not fully understood; the
  role of magnetic reconnection vs. shocks is debated.
- **Jet structure:** the angular structure of the jet is uncertain; depends
  on the viewing angle.
- **True energy:** the true energy depends on the beaming fraction; uncertain
  by ~factor of 2–3.
- **Progenitor properties:** the progenitor mass, metallicity, and rotation
  are inferred with model dependence.
- **Host environments:** the host galaxy properties are uncertain for
  high-redshift GRBs.
- **Rates:** the true GRB rate depends on the beaming fraction; uncertain.
- **Cosmic rays:** the connection to ultra-high-energy cosmic rays is
  uncertain.
- **Neutrinos:** the neutrino flux is uncertain; only upper limits exist.

## 18. Unsolved problems

- The prompt emission mechanism (internal shocks vs. magnetic reconnection).
- The jet structure and the role of viewing angle.
- The progenitor diversity and the conditions for GRB production.
- The true energy budget and the beaming fraction.
- The role of metallicity and star formation in producing GRBs.
- Whether GRBs are sources of ultra-high-energy cosmic rays.
- Whether GRBs produce high-energy neutrinos.
- The progenitors of ultra-long GRBs.
- The relationship between X-ray flashes and GRBs.
- The use of GRBs as probes of the early universe.

## 19. Interdisciplinary relationships

- **High-energy astrophysics:** gamma-ray emission, relativistic jets,
  cosmic rays, neutrinos.
- **Stellar evolution:** massive star deaths, collapsars, hypernovae.
- **Compact objects:** neutron-star mergers, black holes, magnetars.
- **Nucleosynthesis:** explosive nucleosynthesis in supernovae and kilonovae.
- **Galactic chemical evolution:** contribution of GRB-associated events to
  heavy-element enrichment.
- **Cosmology:** GRBs as probes of the early universe and cosmic star
  formation.
- **Time-domain astronomy:** GRB discovery and afterglow monitoring.
- **Multi-messenger astronomy:** GW–GRB associations.

## 20. Future research directions

- Rubin/LSST and other surveys will discover many more GRB afterglows.
- Improved models for the prompt emission mechanism.
- Searches for neutrinos and ultra-high-energy cosmic rays from GRBs.
- Understanding the jet structure and the role of viewing angle.
- Constraining the progenitor diversity and the conditions for GRB
  production.
- Using GRBs as probes of the early universe and cosmic star formation.
- Multi-messenger studies linking GRBs to GW events and supernovae.
- Understanding the role of metallicity and star formation in producing
  GRBs.

## 21. Comprehensive synthesis

Gamma-ray bursts are the most luminous electromagnetic events in the
universe — brief flashes of gamma radiation releasing up to ~10⁵⁴ erg
isotropic-equivalent in seconds to minutes. They divide into long-duration
bursts (from collapsars/hypernovae) and short-duration bursts (from
compact-object mergers). The prompt emission is produced by internal shocks
or magnetic reconnection in relativistic jets, while the afterglow spans the
entire spectrum from X-rays to radio as the jet decelerates. The jets are
beamed, so the true event rates are ~100–1000× the observed rates. Long GRBs
are associated with hypernovae and occur in star-forming galaxies at low
metallicity; short GRBs are associated with kilonovae and occur in both
star-forming and elliptical galaxies. GRBs are important probes of the early
universe and may be sources of ultra-high-energy cosmic rays and high-energy
neutrinos.

## 26. GRB taxonomy and classification

Gamma-ray bursts are classified by their duration, spectral properties,
and progenitor associations.

**Long versus short GRBs.** The traditional classification divides GRBs
into long (T₉₀ > 2 s) and short (T₉₀ < 2 s) events. Long GRBs are
associated with core-collapse supernovae and have durations of tens of
seconds to minutes; short GRBs are associated with compact-object mergers
and have durations of milliseconds to seconds (DIRECTLY OBSERVED;
MULTI-OBSERVATION SUPPORTED).

**Ultra-long GRBs.** A subset of long GRBs have durations exceeding
1000 s, classified as ultra-long GRBs. They may be produced by different
progenitor channels, including blue supergiants, tidal disruption events,
or magnetar central engines (PRELIMINARY; CONTESTED).

**Low-luminosity GRBs.** Some GRBs have isotropic-equivalent energies
orders of magnitude below typical bursts, including the "low-luminosity"
GRBs associated with nearby supernovae (e.g., GRB 060218/SN 2006aj).
These may represent a distinct population with different beaming or
engine properties (OBSERVATIONALLY INFERRED; CONTESTED).

**X-ray flashes (XRFs).** XRFs are GRB-like events with peak energies
below the gamma-ray band, peaking in X-rays. They may represent GRBs
viewed off-axis or with softer spectra, and may be produced by the same
progenitors as classical GRBs (OBSERVATIONALLY INFERRED; CONTESTED).

**Orphan afterglows.** Afterglows detected without a detected prompt
gamma-ray burst may be produced by GRBs viewed off-axis or with failed
jets. They provide information about the jet structure and the viewing
angle distribution (OBSERVATIONALLY INFERRED; PRELIMINARY).

## 27. GRB emission mechanisms

**Prompt emission.** The prompt gamma-ray emission is produced by
relativistic particles in the jet, through synchrotron radiation,
inverse-Compton scattering, or hadronic processes. The dominant mechanism
is uncertain: synchrotron emission from electrons accelerated in
internal shocks is widely favored, but photospheric emission and
hadronic processes may contribute (CONTESTED; multiple mechanisms may
operate simultaneously).

**Internal shocks.** Variability in the central engine produces shells of
material with different Lorentz factors that collide, producing internal
shocks and the prompt emission. The internal shock model naturally
explains the rapid variability and the non-thermal spectra of GRBs
(THEORETICALLY DERIVED; STRONGLY SUPPORTED INCOMPLETE).

**External shocks and afterglows.** The jet interacts with the ambient
medium, producing external shocks that generate the afterglow emission
from radio to gamma-rays. The afterglow evolves through forward and
reverse shocks, with the forward shock dominating at late times
(THEORETICALLY DERIVED; DIRECTLY OBSERVED).

**Jet structure and viewing angle.** GRB jets are not uniform: they may
have a narrow, energetic core surrounded by a wider, less energetic
wing (a "structured jet"). The observed properties depend on the viewing
angle relative to the jet axis, with on-axis observers seeing the full
prompt emission and off-axis observers seeing only the afterglow or a
sub-luminous event (THEORETICALLY DERIVED; OBSERVATIONALLY INFERRED
from GW170817 and orphan afterglows).

**Baryon loading.** The baryon content of the jet affects its Lorentz
factor and the efficiency of prompt emission. Low baryon loading is
required for high Lorentz factors (Γ > 100), which are inferred from
the compactness argument (OBSERVATIONALLY INFERRED; THEORETICALLY
DERIVED).

## 28. GRB central engines

**Black hole engines.** The collapsar model produces a black hole
surrounded by an accretion disk; magnetic fields extract rotational
energy and launch a relativistic jet. This is the leading model for
long GRBs (THEORETICALLY DERIVED; STRONGLY SUPPORTED INCOMPLETE).

**Neutron star engines.** Short GRBs may be powered by the merger of two
neutron stars, producing either a black hole or a hypermassive neutron
star. The remnant's lifetime and magnetic-field strength determine the
duration and luminosity of the GRB (THEORETICALLY DERIVED; DIRECTLY
OBSERVED for GW170817/GRB 170817A).

**Magnetar engines.** Some GRBs may be powered by rapidly rotating,
highly magnetized neutron stars (magnetars) that lose rotational energy
through magnetic braking. Magnetar engines can produce extended emission
and X-ray plateaus in the afterglow (THEORETICALLY DERIVED;
OBSERVATIONALLY INFERRED).

**Jet launching mechanisms.** Jets may be launched through Blandford–Znajek
extraction of black hole rotational energy, Blandford–Payne extraction
from the accretion disk, or magnetic pressure from the proto-neutron star.
The relative importance of these mechanisms is uncertain (CONTESTED).

## 29. GRB environments and host galaxies

**Long GRB hosts.** Long GRBs occur in star-forming galaxies, often in
their outskirts or in dwarf galaxies with low metallicity. The preference
for low-metallicity environments may reflect the progenitor requirements
(massive, rapidly rotating stars) or the beaming and selection effects
(OBSERVATIONALLY INFERRED).

**Short GRB hosts.** Short GRBs occur in a wider range of galaxy types,
including ellipticals and old stellar populations. This reflects their
origin in compact-object mergers, which can occur in old stellar
populations (DIRECTLY OBSERVED; MULTI-OBSERVATION SUPPORTED).

**Redshift distribution.** Long GRBs are observed out to redshifts
z > 9, making them probes of the early Universe. Short GRBs are observed
out to z ~ 2–3, limited by their lower luminosities and the detection
thresholds of current instruments (OBSERVATIONALLY INFERRED).

**Local environments.** GRBs occur in dense molecular clouds and H II
regions, where their progenitors formed. The surrounding medium affects
the afterglow evolution and the detectability of the event
(OBSERVATIONALLY INFERRED).

## 30. Outstanding questions

- What is the dominant emission mechanism for prompt GRBs: synchrotron,
  photospheric, or hadronic?
- What fraction of GRBs have structured jets, and how does the jet
  structure affect the observed population?
- What is the relative contribution of black hole and neutron star
  central engines to long and short GRBs?
- What is the connection between GRBs and ultra-long GRBs, and do they
  share progenitor channels?
- What is the contribution of GRBs to Galactic and extragalactic
  chemical enrichment, and can they be distinguished from supernovae
  in abundance patterns?
- Can future gravitational-wave observations and time-domain surveys
  resolve the GRB progenitor population and the jet launching mechanism?

## 31. GRB afterglows and jet structure

Afterglow observations provide unique constraints on the jet structure,
the ambient medium, and the energy budget of GRBs.

**Forward and reverse shocks.** The afterglow is produced by external
shocks as the jet interacts with the ambient medium. The forward shock
propagates into the ambient medium, while the reverse shock propagates
back into the jet. The forward shock dominates at late times, while
the reverse shock may produce early-time optical and radio emission
(THEORETICALLY DERIVED; DIRECTLY OBSERVED).

**Jet breaks.** As the jet decelerates, the beaming cone widens and
the observed flux declines more steeply, producing a "jet break" in
the light curve. The jet break time and the post-break decline rate
provide constraints on the jet opening angle and the ambient density
(OBSERVATIONALLY INFERRED; THEORETICALLY DERIVED).

**Structured jets.** Many GRB jets are not uniform but have a narrow,
energetic core surrounded by a wider, less energetic wing. The observed
properties depend on the viewing angle relative to the jet axis, with
on-axis observers seeing the full prompt emission and off-axis
observers seeing only the afterglow or a sub-luminous event
(THEORETICALLY DERIVED; OBSERVATIONALLY INFERRED from GW170817 and
orphan afterglows).

**Ambient medium.** The afterglow evolution depends on the density
profile of the ambient medium, which may be a uniform ISM or a
wind-like profile from the progenitor star. The density profile affects
the afterglow light curve and the radio-to-X-ray spectral energy
distribution (OBSERVATIONALLY INFERRED; CONTESTED).
## 22. Bibliography

**Books and reviews:**
- Piran, T. (2004), "The Physics of Gamma-Ray Bursts," *Rev. Mod. Phys.*,
  76, 1143.
- Mészáros, P. (2006), *Gamma-Ray Bursts* (Cambridge University Press).
- Zhang, B. (2018), "The Physics of Gamma-Ray Bursts," *HSSDA*, 4, 103.
- Woosley, S. E. & Bloom, J. S. (2006), "The Supernova Gamma-Ray Burst
  Connection," *ARA&A*, 44, 507.
- MacFadyen, A. I. & Woosley, S. E. (1999), "Collapsars: Gamma-Ray Bursts
  and Explosions in 'Failed Supernovae','" *ApJ*, 524, 262.
- Eichler, D., Livio, M., Piran, T., & Schramm, D. N. (1989), "Nucleosynthesis
  in Neutron-Star Mergers," *Nature*, 340, 126.
- Klebesadel, R. W., Strong, I. B., & Olson, R. A. (1973), "Observations of
  Gamma-Ray Bursts of Cosmic Origin," *ApJ Lett.*, 182, L85.
- Rees, M. J. & Mészáros, P. (1994), "Unsteady Outflow Models for Cosmological
  Gamma-Ray Bursts," *ApJ*, 430, L93.
- Paczynski, B. & Xu, G. (1994), "Beaming in Gamma-Ray Bursts: Evidence for
  Jets from Starved Disks," *ApJ*, 427, 708.
- Rhoads, J. E. (1999), "The Dynamics and Light Curves of Beamed Gamma-Ray
  Burst Afterglows," *ApJ*, 525, 737.
- Sari, R., Piran, T., & Narayan, R. (1998), "Spectra and Light Curves of
  Gamma-Ray Burst Afterglows," *ApJ Lett.*, 497, L17.
- Waxman, E. (1997), "Gamma-Ray Burst Afterglows from External Shocks," *ApJ
  Lett.*, 491, L51.

**Original papers (selected):**
- van Paradijs, J., Costa, E., Frontera, F., et al. (1997), "Transient optical
  emission from the error box of the gamma-ray burst of 28 February 1997,"
  *Nature*, 386, 686.
- Paczynski, B. (1998), "Are Gamma-Ray Bursts in Star-forming Regions?,"
  *ApJ*, 494, L45.
- Iwamoto, K. et al. (1998), "A Hypernova Model for the Supernova Associated
  with GRB 980425," *Nature*, 395, 672.
- Woosley, S. E., Eastman, R. G., & Schmidt, B. P. (1999), "Gamma-Ray Bursts
  and Type Ic Supernovae," *ApJ*, 516, 788.
- MacFadyen, A. I. & Woosley, S. E. (1999), "Collapsars: Gamma-Ray Bursts
  and Explosions in 'Failed Supernovae','" *ApJ*, 524, 262.
- Eichler, D. et al. (1989), "Nucleosynthesis in Neutron-Star Mergers,"
  *Nature*, 340, 126.
- Rhoads, J. E. (1999), "The Dynamics and Light Curves of Beamed Gamma-Ray
  Burst Afterglows," *ApJ*, 525, 737.
- Sari, R., Piran, T., & Narayan, R. (1998), "Spectra and Light Curves of
  Gamma-Ray Burst Afterglows," *ApJ Lett.*, 497, L17.
- Abbott, B. P. et al. (2017), "GW170817: Observation of Gravitational Waves
  from a Binary Neutron Star Inspiral," *PRL*, 119, 161101.
- Goldstein, A. et al. (2017), "An Ordinary Short Gamma-Ray Burst with
  Extraordinary Implications: Fermi-GBM Detection of GRB 170817A," *ApJ
  Lett.*, 848, L14.
- Savchenko, V. et al. (2017), "INTEGRAL Detection of the First Prompt
  Gamma-Ray Signal Coincident with the Gravitational-wave Event GW170817,"
  *ApJ Lett.*, 848, L15.

**Data/catalogues:**
- Fermi GBM GRB catalogue; Swift BAT GRB catalogue; GCN circulars; Open
  GRB Catalog; GWTC (for merger associations).

## 23. Glossary

- **Gamma-ray burst (GRB):** brief, intense flash of gamma rays from a
  relativistic jet.
- **Prompt emission:** the initial gamma-ray flash.
- **Afterglow:** the subsequent X-ray to radio emission.
- **Long GRB:** T_90 ≳ 2 s; from collapsars/hypernovae.
- **Short GRB:** T_90 ≲ 2 s; from compact-object mergers.
- **Collapsar:** rapidly rotating massive star collapses to a black hole.
- **Relativistic jet:** jet moving at Γ ~ 100–1000.
- **Beaming:** the jet is collimated; the true energy is ~100–1000× smaller
  than the isotropic-equivalent energy.
- **Isotropic-equivalent energy:** E_iso = 4π d_L² S_γ / (1+z).
- **True energy:** E_true = E_iso f_b.
- **T_90:** time over which 90% of the fluence is accumulated.
- **Internal shock:** shock within the jet; produces the prompt emission.
- **External shock:** shock as the jet decelerates; produces the afterglow.
- **Hypernova:** broad-lined Ic SN associated with long GRBs.
- **Kilonova:** radioactive transient associated with short GRBs.
- **X-ray flash:** GRB-like event with peak energy in X-rays.
- **Ultra-long GRB:** GRB lasting ≳1000 s; progenitor uncertain.

## 24. Equation and symbol index

- E_iso = 4π d_L² S_γ / (1+z) — isotropic-equivalent energy.
- f_b ≈ 1 − cos θ_j ≈ θ_j²/2 — beaming fraction.
- E_true = E_iso f_b — true energy.
- Γ ~ 100–1000 — Lorentz factor.
- T_90 — duration; ~90% of fluence.
- θ_j ~ 0.05–0.3 rad — jet opening angle.
- δt ~ R/Γ²c ~ 0.01–1 s — variability timescale.
- R_is ~ Γ² c δt ~ 10¹³–10¹⁵ cm — internal shock radius.
- R_es ~ (3 E_true / 4π n m_p c²)^{1/3} ~ 10¹⁶–10¹⁸ cm — external shock
  radius.
- F_ν ∝ t^{-α} ν^{-β} — afterglow flux.
- t_dec ~ (E_true / (n m_p c⁵))^{1/3} Γ^{-8/3} — deceleration time.
- E_true ~ 10⁴⁹–10⁵¹ erg — true GRB energy.
- E_iso ~ 10⁵¹–10⁵⁴ erg — isotropic-equivalent energy.

## 25. Suggested further study

- Piran (2004) Rev. Mod. Phys. for the GRB review.
- Mészáros (2006) for the GRB book.
- Zhang (2018) for the GRB physics review.
- Woosley & Bloom (2006) ARA&A for the SN-GRB connection.
- MacFadyen & Woosley (1999) ApJ for collapsars.
- Eichler et al. (1989) Nature for the merger model.
- Rhoads (1999) ApJ for beaming.
- Sari et al. (1998) ApJ Lett. for afterglow theory.
- Abbott et al. (2017) PRL for GW170817.
- For data: Fermi GBM, Swift BAT, GCN circulars.

