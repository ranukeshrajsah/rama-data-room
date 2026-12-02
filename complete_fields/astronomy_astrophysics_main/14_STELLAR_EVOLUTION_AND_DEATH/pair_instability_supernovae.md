---
domain_id: AA-14-234
title: Pair-Instability Supernovae
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/14_STELLAR_EVOLUTION_AND_DEATH/pair_instability_supernovae.md
document_type: document
last_reviewed: 2026-11-24
---

# Pair-Instability Supernovae

## Abstract

Pair-instability supernovae (PISNe) are the thermonuclear explosions of extremely
massive stars — typically with helium-core masses of ~65–135 M⊙, corresponding to
zero-age main-sequence masses of ~140–260 M⊙ at low metallicity — whose cores become
unstable to electron–positron pair production. When the core temperature reaches
~10⁹ K, photons in the Wien tail of the Planck distribution create electron–positron
pairs, reducing the radiation pressure and triggering a runaway contraction that
overheats the core and ignites explosive oxygen and silicon burning. Unlike
core-collapse supernovae, PISNe leave no compact remnant: the entire star is
disrupted, and the explosion energy (~10⁵²–10⁵³ erg) exceeds the binding energy by
a wide margin. PISNe are predicted to be the dominant source of odd-Z elements
(e.g., P, Cl, K, Sc) and of certain neutron-rich isotopes at low metallicity, and
they may explain the chemical signatures of the most metal-poor stars and the
existence of super-luminous supernovae. Their detection is a major goal of
high-redshift transient surveys, since PISN progenitors should be abundant in the
early Universe where metallicities were low.

**Keywords:** pair-instability supernova, electron–positron pair production,
very massive stars, Population III, super-luminous supernova, odd-Z elements,
low metallicity, thermonuclear explosion, no compact remnant

## 1. Definition and scope

A pair-instability supernova is defined as a thermonuclear explosion triggered by
the loss of pressure support when electron–positron pair production becomes
significant in the core of a very massive star. The instability occurs when the
temperature T ≳ 10⁹ K and density ρ ≈ 10⁴–10⁵ g cm⁻³ such that the pair-production
time becomes shorter than the dynamical time; the resulting contraction heats the
core and ignites explosive burning that unbinds the entire star. Scope includes the
electron–positron pair-instability mechanism, the mass range of PISN progenitors,
the distinction from pulsational pair-instability supernovae (PPISNe, which eject
outer layers but leave a remnant) and from core-collapse supernovae, the
nucleosynthetic yields, and the search for PISNe at high redshift. It excludes the
physics of very massive star formation (AA-17-283..300) and the detailed
nucleosynthesis in core-collapse events (AA-14-246), though PISN yields are a key
contributor.

## 2. Historical origins

The pair-instability mechanism was identified in the 1960s by Fowler and Hoyle
(1964) and later developed by Barkat, Rakavy, and Sack (1967). They showed that
very massive stars with helium-core masses above ~100 M⊙ could become unstable
to pair production, leading to either a complete disruption or a series of pulsations.
The concept was refined by Fraley (1968), Arnett (1969), and later by Heger and
Woosley (2002), who mapped the mass ranges for PISN, PPISN, and core collapse as a
function of metallicity. The first candidate PISNe were identified in the 2000s:
SN 2007bi (a super-luminous SN with a long rise time and no detected compact
remnant) and several super-luminous supernovae (SLSNe) discovered by the
Palomar Transient Factory and other surveys. The connection to Population III
stars — the first stars, which were massive and metal-free — made PISNe a key
prediction for early-Universe chemical enrichment.

## 3. Development of scientific understanding

Early work (Fowler & Hoyle 1964; Barkat et al. 1967) established the basic
mechanism: pair production reduces Γ₁ (the adiabatic index) below 4/3, triggering
contraction. Later work (Heger & Woosley 2002; Heger et al. 2003) showed that
the outcome depends sensitively on the helium-core mass and metallicity: stars
with helium cores ~65–135 M⊙ undergo PISN; those with ~40–65 M⊙ undergo PPISN
(pulsational pair instability, ejecting outer layers but leaving a core that
collapses); and those below ~40 M⊙ undergo normal core collapse. The mass range
shifts to lower ZAMS masses at low metallicity because reduced mass loss preserves
more mass. Modern stellar evolution models (e.g., Yusof et al. 2013; Takahashi et
al. 2018; Marchant et al. 2019) incorporate rotation, magnetic fields, and binary
interactions, which can modify the core mass and hence the outcome. The search for
PISNe has focused on super-luminous supernovae (SLSNe) — events with peak
luminosities ~10⁴³–10⁴⁴ erg s⁻¹, ~10–100× normal SNe — and on high-redshift
transients discovered by HST, JWST, and ground-based surveys.

## 4. Fundamental physical principles

- **Electron–positron pair production:** at T ≳ 10⁹ K, photons in the high-energy
tail of the Planck distribution have E > 2m_e c² ≈ 1.022 MeV and can create
electron–positron pairs in the presence of nuclei. This removes energy from the
radiation field and creates additional particles, reducing the pressure support.
- **Adiabatic index instability:** when pair production becomes significant, the
effective adiabatic index Γ₁ drops below 4/3 (the critical value for dynamical
stability in a relativistic gas). The core contracts on a dynamical timescale.
- **Thermonuclear runaway:** the contraction compresses and heats the core,
raising T to ~2–4 × 10⁹ K and igniting explosive oxygen and silicon burning. The
burning releases enough energy to unbind the entire star.
- **No compact remnant:** unlike core-collapse SNe, the explosion energy exceeds
  the binding energy of the entire star; no neutron star or black hole forms.
- **Nucleosynthesis:** explosive burning produces iron-peak elements (⁵⁶Ni,
  ⁵⁶Fe), intermediate-mass elements (Si, S, Ca), and — critically for PISNe —
  odd-Z elements and neutron-rich isotopes that are underproduced by normal
  CCSNe and SNe Ia.
- **Light curve:** powered by ⁵⁶Ni decay (and possibly ⁵⁶Co, ⁵⁷Co); the large
  ⁵⁶Ni mass (~1–10 M⊙) and large ejecta mass produce very luminous, long-lasting
  light curves.
- **Shock breakout:** for compact PISN progenitors, the shock breakout produces
a brief UV/X-ray flash; for extended progenitors, a longer cooling phase.

## 5. Mathematical foundations

- **Pair-production condition:** the pair-production timescale τ_pair ≈
  (n_ph σ_pair c)^{-1} where n_ph is the photon number density and σ_pair is the
  pair-production cross section. Instability occurs when τ_pair < τ_dyn ~
  (Gρ)^{-1/2}.
- **Critical temperature:** T_crit ≈ 10⁹ K (kT ≈ 86 keV); at this temperature,
  the Wien tail contains sufficient >1 MeV photons.
- **Critical density:** ρ_crit ≈ 10⁴–10⁵ g cm⁻³; lower densities have insufficient
  photon density, higher densities have shorter dynamical times.
- **Adiabatic index:** Γ₁ = d ln P / d ln ρ|_s; for a relativistic gas with pairs,
  Γ₁ can drop below 4/3, triggering collapse.
- **Explosion energy:** E_exp ≈ E_burn − E_bind where E_burn is the energy
  released by explosive burning (~10⁵²–10⁵³ erg for PISN) and E_bind is the
  binding energy of the star (~10⁵¹–10⁵² erg). The net energy unbinds the star.
- **⁵⁶Ni mass:** M_Ni ≈ 1–10 M⊙ for PISN, much larger than for CCSN (~0.1–1 M⊙)
  or SN Ia (~0.5–0.7 M⊙). This produces very luminous light curves.
- **Ejecta mass:** M_ej ≈ M_star ≈ 100–250 M⊙ for PISN; much larger than for
  CCSN (~10–20 M⊙) or SN Ia (~1.4 M⊙).
- **Light-curve timescale:** t_d ≈ (κ M_ej / v_ej c)^{1/2}; for M_ej = 150 M⊙,
  v_ej = 10⁹ cm s⁻¹, κ = 0.1 cm² g⁻¹, t_d ≈ 50–100 days — longer than normal SNe.
- **Nucleosynthetic yields:** PISN produces ~1–10 M⊙ of ⁵⁶Ni, plus O, Ne, Mg,
  Si, S, Ca, and Fe-peak elements; the odd-Z elements (P, Cl, K, Sc) are
  produced in significant quantities because the high temperatures and neutron
  excesses favor their synthesis.

**Worked example — pair-instability condition.** For a star with T = 10⁹ K and
ρ = 10⁴ g cm⁻³: the photon energy density U_ph = a T⁴ ≈ 7.6 × 10¹⁵ erg cm⁻³;
the pair-production rate per unit volume ≈ n_ph σ_pair c where n_ph ≈
U_ph/(3kT) ≈ 3 × 10³¹ cm⁻³ and σ_pair ≈ 10⁻²⁵ cm², giving a timescale
τ_pair ≈ (n_ph σ_pair c)^{-1} ≈ (3 × 10³¹ × 10⁻²⁵ × 3 × 10¹⁰)^{-1} ≈ 10⁻¹⁶ s.
The dynamical timescale τ_dyn ≈ (Gρ)^{-1/2} ≈ (6.7 × 10⁻⁸ × 10⁴)^{-1/2} ≈
4 × 10³ s. Since τ_pair << τ_dyn, pair production is efficient and the core
becomes unstable. [THEORETICALLY DERIVED; simplified estimate.]

## 6. Physical mechanisms

- **Very massive star evolution:** stars with ZAMS masses ~140–260 M⊙ at low
  metallicity (Z ≲ 0.1–0.3 Z⊙) retain enough mass to form helium cores ~65–135 M⊙.
  At higher metallicity, mass loss reduces the core mass below the PISN threshold.
- **Pair instability:** when the core reaches T ~ 10⁹ K and ρ ~ 10⁴–10⁵ g cm⁻³,
  pair production reduces Γ₁ below 4/3; the core contracts and heats.
- **Explosive burning:** the contraction ignites explosive oxygen and silicon
  burning, releasing ~10⁵²–10⁵³ erg; the burning produces ⁵⁶Ni, intermediate-mass
  elements, and odd-Z elements.
- **Complete disruption:** the explosion energy exceeds the binding energy; the
  entire star is unbound. No compact remnant forms.
- **Pulsational pair instability (PPISN):** for slightly less massive cores
  (~40–65 M⊙), the pair instability triggers a pulsation that ejects the outer
  layers but leaves a core that subsequently collapses to a neutron star or black
  hole. PPISNe can produce multiple eruptions and complex circumstellar material.
- **Light curve:** powered by ⁵⁶Ni decay; the large ⁵⁶Ni mass (~1–10 M⊙) and
  large ejecta mass produce very luminous (M ~ −21 to −23), long-lasting
  (months to years) light curves.
- **Nucleosynthesis:** PISNe produce a distinctive pattern: high O, Ne, Mg, Si,
  S, Ca; significant ⁵⁶Ni; and enhanced odd-Z elements (P, Cl, K, Sc) compared to
  CCSNe and SNe Ia.

## 7. Classification systems

PISNe are not a spectroscopic class in the same way as SNe Ia or CCSNe; they are
identified by their extreme luminosities, long rise times, and (where possible)
their host environments and nucleosynthetic signatures:

- **Super-luminous supernovae (SLSNe):** peak luminosities ~10⁴³–10⁴⁴ erg s⁻¹,
  ~10–100× normal SNe. Some SLSNe may be PISNe; others may be powered by
  magnetar spin-down or circumstellar interaction.
- **Long-rise-time SNe:** PISNe have rise times ~50–100 days, much longer than
  normal SNe (~10–20 days), because of the large ejecta mass.
- **Low-metallicity hosts:** PISN progenitors require low metallicity; they are
  expected in low-metallicity galaxies and in the early Universe.
- **No compact remnant:** PISNe leave no neutron star or black hole; this is a
  key distinguishing feature from CCSNe.
- **Nucleosynthetic signatures:** the odd-Z element enhancement and the high
  ⁵⁶Ni mass are predicted; these can be tested in the most metal-poor stars.

The distinction between PISN and PPISN is based on whether the star is completely
disrupted (PISN) or leaves a remnant (PPISN). Some events may be ambiguous.

## 8. Observational evidence

- **SN 2007bi:** a super-luminous SN with a long rise time (~70 days) and no
  detected compact remnant; one of the best PISN candidates. Its spectrum showed
  no narrow features and its luminosity was consistent with ~5–10 M⊙ of ⁵⁶Ni.
- **SN 2213-1745:** a very luminous SN discovered by the Dark Energy Survey;
  consistent with a PISN at z ~ 0.1.
- **SN 1000+0216:** a very luminous SN at z ~ 3.9 discovered by HST; possible
  PISN in the early Universe.
- **Super-luminous supernovae (SLSNe):** a class of ~100+ events with peak
  luminosities ~10⁴³–10⁴⁴ erg s⁻¹; some may be PISNe, others magnetar-powered
  or CSM-interaction-powered.
- **Most metal-poor stars:** the abundance patterns of the most metal-poor stars
  (e.g., HE 1327-2326, HE 0107-5240) show enhancements in odd-Z elements and
  low [C/Fe], [N/Fe] ratios that may require PISN enrichment.
- **High-redshift transients:** HST and JWST are searching for PISNe at z > 6;
  no confirmed detections yet, but upper limits constrain the PISN rate.
- **Nucleosynthetic signatures:** the odd-Z element enhancement is predicted;
  it has not been definitively observed in any SN, but the abundance patterns
  of metal-poor stars are consistent with PISN enrichment.

## 9. Experimental methods and instrumentation

- **Optical/NIR photometry and spectroscopy:** discovery and classification;
  long-term monitoring for light-curve shape.
- **High-redshift surveys:** HST, JWST, and ground-based surveys (DES, LSST,
  Roman Space Telescope) for high-z PISNe.
- **Stellar archaeology:** high-resolution spectroscopy of the most metal-poor
  stars for nucleosynthetic signatures.
- **Nucleosynthesis models:** post-processing of stellar evolution and explosion
  models with reaction networks.
- **Gravitational waves:** PISNe are not expected to produce significant GW
  signals (no compact remnant).
- **Neutrinos:** PISNe may produce a neutrino burst during the explosion, but
  the signal is weaker than for CCSNe; detection is unlikely except for very
  nearby events.

## 10. Theoretical models

- **Stellar evolution models:** very massive stars with mass loss, rotation,
  and binary interactions; predict the helium-core mass distribution.
- **Pair-instability models:** Heger & Woosley (2002), Takahashi et al. (2018),
  Marchant et al. (2019); predict the mass ranges for PISN, PPISN, and CCSN.
- **Explosive nucleosynthesis:** post-processing of explosion models with
  reaction networks; yields of ⁵⁶Ni, O, Ne, Mg, Si, S, Ca, and odd-Z elements.
- **Light-curve models:** hydrodynamic codes (STELLA, SNEC) and analytic models;
  predict the luminosity, rise time, and decline.
- **Population III star models:** metal-free stars with masses ~100–1000 M⊙;
  predicted to be PISN progenitors.
- **Chemical evolution models:** incorporate PISN yields to explain the
  abundance patterns of metal-poor stars.

## 11. Important discoveries

- **Fowler & Hoyle (1964):** identified the pair-instability mechanism.
- **Barkat, Rakavy & Sack (1967):** developed the pair-instability model.
- **Fraley (1968):** showed that pair instability could lead to complete
  disruption.
- **Heger & Woosley (2002):** mapped the mass ranges for PISN, PPISN, and CCSN.
- **Heger et al. (2003):** showed that PISN progenitors require low metallicity.
- **SN 2007bi:** first strong PISN candidate.
- **SN 2213-1745, SN 1000+0216:** additional PISN candidates.
- **Most metal-poor stars:** abundance patterns consistent with PISN enrichment.
- **SLSN surveys:** discovered ~100+ super-luminous SNe; some may be PISNe.

## 12. Major scientific contributors

Fowler & Hoyle (pair instability); Barkat, Rakavy, Sack (PISN model); Fraley
(disruption); Heger & Woosley (mass ranges); Heger et al. (metallicity dependence);
Yusof et al. (rotating models); Takahashi et al. (modern models); Marchant et al.
(binary models); Woosley (very massive stars); Langer (stellar evolution); Vink
(mass loss); Chieffi & Limongi (yields); Umeda & Nomoto (Population III); Karlsson
(metal-poor stars); Frebel (stellar archaeology); Gal-Yam (SLSNe); Quimby (SLSN
surveys); Cooke (high-z SNe); Oesch (JWST). This list is illustrative, not
exhaustive.

## 13. Important objects and systems

- **SN 2007bi:** best PISN candidate; long rise time; no compact remnant.
- **SN 2213-1745:** very luminous SN at z ~ 0.1; PISN candidate.
- **SN 1000+0216:** very luminous SN at z ~ 3.9; possible early-Universe PISN.
- **SN 2006gy:** super-luminous SN; possibly CSM-interaction-powered rather than
  PISN.
- **SN 2010gx:** super-luminous SN; possibly magnetar-powered.
- **LBV giant eruptions:** luminous blue variable eruptions (e.g., η Carinae's
  Great Eruption, SN 2009ip) may be related to PPISNe.
- **SN 2015bn:** super-luminous SN with a long rise time; possible PISN or
  magnetar-powered.
- **LBV giant eruptions:** η Carinae's Great Eruption (~1840s), SN 2009ip, and
  similar events may be related to PPISNe or very massive star instabilities.
- **SN 2006tf, SN 2006gy:** super-luminous SNe with strong CSM interaction;
  possibly PPISN-related.
- **First stars:** theoretical Population III stars with masses ~100–1000 M⊙;
  predicted to be PISN progenitors.
- **Early Universe:** PISNe expected to be abundant at z > 6 where metallicity
  was low.
- **Most metal-poor stars:** HE 1327-2326, HE 0107-5240, SDSS J102915+172927;
  abundance patterns may require PISN enrichment.
- **Population III stars:** theoretical; predicted PISN progenitors.
- **Early Universe:** PISNe expected to be abundant at z > 6 where metallicity
  was low.

## 14. Representative case studies

**SN 2007bi — the best PISN candidate.** Discovered by the Palomar Transient
Factory in 2007, SN 2007bi was a super-luminous SN with a peak absolute magnitude
M ~ −21 and a long rise time ~70 days. Its spectrum showed no narrow features and
no evidence of a surviving compact remnant. The inferred ⁵⁶Ni mass (~5–10 M⊙) and
ejecta mass (~100–200 M⊙) are consistent with a PISN from a ~200–250 M⊙
progenitor at low metallicity. SN 2007bi remains the strongest PISN candidate,
though alternative explanations (e.g., a magnetar-powered SN or a very massive
CCSN) have not been fully ruled out.

**SN 2213-1745 — a high-luminosity event.** Discovered by the Dark Energy Survey,
SN 2213-1745 was a very luminous SN at z ~ 0.1 with a peak luminosity ~10⁴⁴ erg
s⁻¹. Its properties are consistent with a PISN, though the evidence is less
detailed than for SN 2007bi.

**SN 1000+0216 — an early-Universe event.** Discovered by HST at z ~ 3.9,
SN 1000+0216 was a very luminous SN in the early Universe. If confirmed as a
PISN, it would demonstrate that PISNe occurred at high redshift, as predicted
for low-metallicity environments.

**SN 2015bn — a long-duration super-luminous SN.** SN 2015bn showed an
exceptionally long rise time (~100 days) and a slow decline, consistent
with a very large ejecta mass. Its properties are consistent with a PISN
or a very massive CCSN; the distinction requires detailed modeling.

**Most metal-poor stars — chemical fingerprints.** The most metal-poor stars
(e.g., HE 1327-2326 with [Fe/H] ~ −5.4) show abundance patterns that may require
PISN enrichment: enhanced odd-Z elements (P, Cl, K, Sc), low [C/Fe] and [N/Fe]
ratios, and high [O/Fe]. These patterns are consistent with the nucleosynthetic
yields predicted for PISNe, though alternative explanations (e.g., faint CCSNe,
spinstars) have also been proposed.

**Population III stars — the first PISNe.** Population III stars — the first
stars, formed from metal-free gas — are predicted to be massive (100–1000 M⊙)
and to undergo PISN or PPISN explosions. Their nucleosynthetic yields would
have seeded the first heavy elements in the Universe, and their light curves
would have been extremely luminous. JWST is searching for these events at
z > 10, though none has been confirmed yet.

## 15. Current research

- **PISN searches:** high-redshift transient surveys (HST, JWST, LSST, Roman)
  searching for PISNe at z > 6.
- **SLSN classification:** distinguishing PISNe from magnetar-powered and
  CSM-interaction-powered SLSNe.
- **Nucleosynthetic yields:** improving PISN yield calculations; testing against
  metal-poor star abundances.
- **Population III stars:** connecting PISNe to the first stars and early
  chemical enrichment.
- **Metallicity dependence:** the critical metallicity below which PISNe occur.
- **Binary effects:** how binarity and rotation modify the PISN mass range.
- **PISN vs. PPISN:** the boundary between complete disruption and pulsational
  ejection; the observable signatures of each.
- **Nucleosynthetic yields:** the production of odd-Z elements and neutron-rich
  isotopes; comparison with metal-poor star abundances.
- **Population III connection:** whether PISNe are the dominant explosion
  channel for the first stars.
- **Super-luminous SN connection:** whether PISNe explain all or some
  super-luminous SNe, or whether magnetar-powered and CSM-interaction models
  are required.

A related but distinct phenomenon is the pulsational pair-instability supernova
(PPISN). For helium-core masses roughly 40–65 M⊙, the pair instability does not
release enough energy to disrupt the star completely. Instead, the core contracts,
ignites explosive burning, and ejects the outer layers in one or more pulses; the
remaining core then continues to evolve and may ultimately undergo core collapse
or a subsequent pair instability. PPISNe are predicted to produce eruptive
transients, luminous blue variables (LBVs)-like outbursts, and complex
circumstellar shells. Candidate PPISNe include SN 2006gy (a super-luminous SN with
strong CSM interaction) and some LBV giant eruptions. The distinction between
PISN and PPISN is crucial for interpreting super-luminous transients: a PISN
leaves no remnant, while a PPISN leaves a compact object that may power
subsequent activity.

## 16. Competing theories and open questions

- **PISN vs. SLSN:** are all super-luminous SNe PISNe, or are some powered by
  magnetars or CSM interaction?
- **PISN vs. very massive CCSN:** can a very massive core-collapse SN produce
  similar luminosities without complete disruption?
- **Metallicity threshold:** what is the critical metallicity below which PISNe
  occur? Is it Z ~ 0.1–0.3 Z⊙ or lower?
- **Mass range:** what is the exact helium-core mass range for PISN vs. PPISN
  vs. CCSN?
- **Rotation and binarity:** how do rotation and binary interactions modify the
  PISN progenitor mass range?
- **Nucleosynthetic signatures:** are the predicted odd-Z element enhancements
  observed in metal-poor stars?
- **PISN rate:** what is the PISN rate in the local and early Universe?

## 17. Uncertainties and observational limitations

- **PISN candidates:** only a handful of candidates exist; none is definitively
  confirmed.
- **Progenitor masses:** inferred from light curves and yields with model
  dependence.
- **Metallicity:** the host galaxy metallicity is often poorly constrained.
- **Explosion mechanism:** the exact burning sequence and energy release are
  uncertain.
- **Nucleosynthetic yields:** the odd-Z element yields are uncertain by factors
  of ~2–10.
- **High-redshift searches:** PISNe are expected to be rare; large survey volumes
  are needed.
- **Remnant search:** the absence of a compact remnant is inferred from the
  light curve; direct confirmation is difficult.

## 18. Unsolved problems

- A definitive PISN detection with confirmed nucleosynthetic signatures.
- The critical metallicity threshold for PISNe.
- The exact mass range for PISN vs. PPISN vs. CCSN.
- The role of rotation and binarity in modifying the PISN progenitor population.
- The connection between PISNe and Population III stars.
- The PISN rate in the early Universe.
- Whether PISNe are the dominant source of odd-Z elements at low metallicity.
- The relationship between PISNe and the first stars (Population III), and
  whether PISNe can be detected at z > 10 with JWST.
- The role of magnetic fields in very massive stars and their effect on the
  PISN outcome.
- The connection between PISNe and gamma-ray bursts or other relativistic
  transients (unlikely, since no compact remnant forms, but worth checking).
- Whether PISN nucleosynthetic yields can explain the most extreme abundance
  anomalies in metal-poor stars, or whether additional sources (spinstars,
  faint CCSNe) are required.

## 19. Interdisciplinary relationships

- **Stellar evolution:** very massive star evolution, mass loss, rotation, and
  binary interactions.
- **Nuclear physics:** pair production, nuclear reaction rates in explosive
  burning, NSE.
- **Chemical evolution:** PISN yields and their role in early-Universe enrichment.
- **Cosmology:** PISNe as probes of the early Universe; their connection to
  Population III stars.
- **High-energy astrophysics:** super-luminous SNe and their power sources.
- **Stellar archaeology:** abundance patterns of metal-poor stars.

## 20. Future research directions

- JWST and Roman Space Telescope will search for PISNe at z > 6.
- LSST will discover many super-luminous SNe; follow-up will classify them.
- Improved stellar evolution models with rotation and binarity.
- Nucleosynthetic yield calculations with larger reaction networks.
- Stellar archaeology of metal-poor stars for PISN signatures.
- Theoretical studies of Population III stars and their explosions.
- Machine-learning classification of super-luminous SNe to identify PISN
  candidates in large surveys.
- Nucleosynthetic yield libraries for PISNe and their incorporation into
  chemical-evolution models.
- Multi-messenger searches for neutrinos and gravitational waves from nearby
  PISNe (though expected to be weak).

## 21. Comprehensive synthesis

Pair-instability supernovae are thermonuclear explosions of extremely massive
stars whose cores become unstable to electron–positron pair production. The
mechanism is distinct from core collapse: the loss of pressure support triggers
a contraction that ignites explosive burning, releasing enough energy to unbind
the entire star. PISNe leave no compact remnant and produce distinctive
nucleosynthetic yields — high ⁵⁶Ni masses, intermediate-mass elements, and
enhanced odd-Z elements. They are predicted to be most abundant at low metallicity
and in the early Universe, and they may explain the chemical signatures of the
most metal-poor stars. The search for PISNe is a major goal of high-redshift
transient surveys, though definitive detections remain elusive. The distinction
between PISNe, pulsational pair-instability SNe, and very massive core-collapse
SNe is an active area of research.

## 26. PISN progenitor evolution

Pair-instability supernovae require extremely massive stars with
specific evolutionary paths.

**Mass range.** PISNe are produced by stars with initial masses of
~140–260 M⊙ (metallicity-dependent), which develop helium cores of
~60–130 M⊙. The exact mass range depends on metallicity, rotation,
and binary interactions (THEORETICALLY DERIVED; CONTESTED).

**Pair production.** At the high temperatures and densities in the
helium core, gamma-rays produce electron-positron pairs, reducing the
pressure support and triggering a runaway thermonuclear explosion.
The pair-production instability is triggered when the core temperature
reaches ~10⁹ K and the density is ~10⁴–10⁵ g cm⁻³ (THEORETICALLY
DERIVED; DIRECTLY OBSERVED for SN 2007bi).

**Pulsational pair instability.** In the lower-mass range (~100–140 M⊙),
stars experience pulsational pair instability (PPI), where the pair
instability triggers explosive burning but does not completely disrupt
the star. The star undergoes multiple pulsations, ejecting shells of
material before eventually collapsing to a black hole or exploding as
a supernova (THEORETICALLY DERIVED; OBSERVATIONALLY INFERRED for some
superluminous supernovae).

**Metallicity and rotation effects.** Low metallicity favors PISNe by
reducing mass loss and allowing stars to retain more mass. Rotation can
also affect the outcome by mixing nuclear products and changing the
core structure (THEORETICALLY DERIVED; OBSERVATIONALLY INFERRED).

**Binary evolution.** Binary interactions can produce PISN progenitors
through mass transfer or mergers, potentially expanding the mass range
and producing PISNe in environments where single stars would not reach
the required mass (CONTESTED; PRELIMINARY).

## 27. PISN nucleosynthesis and yields

Pair-instability supernovae produce distinctive nucleosynthetic yields
that differ markedly from core-collapse supernovae.

**Complete oxygen burning.** The thermonuclear explosion drives
complete oxygen and silicon burning, producing large amounts of
alpha-nuclei: ^16O, ^20Ne, ^24Mg, ^28Si, ^32S, ^36Ar, ^40Ca, and
iron-peak elements. The yields are dominated by intermediate-mass
elements rather than iron (THEORETICALLY DERIVED; OBSERVATIONALLY
INFERRED for SN 2007bi).

**High ^56Ni production.** PISNe produce very large amounts of
^56Ni (several M⊙), which power extremely luminous light curves. The
high ^56Ni mass is a consequence of the complete burning of the
oxygen core and the large mass of the progenitor (OBSERVATIONALLY
INFERRED; THEORETICALLY DERIVED).

**No neutron-capture elements.** PISNe do not produce significant
amounts of neutron-capture elements because the explosion is
thermonuclear, not neutrino-driven. The absence of r-process elements
in PISN yields is a key diagnostic for distinguishing them from
core-collapse supernovae and neutron-star mergers (THEORETICALLY
DERIVED).

**Elemental ratios.** The elemental abundance ratios produced by
PISNe are distinct from those of core-collapse supernovae: higher
O/Fe, Si/Fe, and Ca/Fe ratios, and lower iron-peak element
production relative to alpha elements. These ratios can be used to
identify PISN contributions in metal-poor stars and in the early
Universe (THEORETICALLY DERIVED; OBSERVATIONALLY INFERRED from
metal-poor star abundances).

**Galactic chemical evolution.** If PISNe were common in the early
Universe, they would have contributed significantly to the chemical
enrichment of the first galaxies and to the metallicity evolution of
dwarf galaxies. The detection of PISN-like abundance patterns in
metal-poor stars would provide evidence for this contribution
(OBSERVATIONALLY INFERRED; CONTESTED).
## 22. Bibliography

**Books and reviews:**
- Heger, A. & Woosley, S. E. (2002), "The Nucleosynthetic Signature of
  Population III," *ApJ*, 567, 532.
- Woosley, S. E. (2017), "Pulsational Pair Instability as an Explanation for
  the Most Luminous Supernovae," *ApJ*, 836, 244.
- Takahashi, K., Umeda, H., & Yoshida, T. (2018), "Presupernova Evolution
  of Very Massive Stars with Pair-instability," *ApJ*, 857, 111.
- Marchant, P. et al. (2019), "The Role of Rotation and Metallicity in Pair-
  Instability Supernovae," *ApJ*, 882, 36.
- Yusof, N. et al. (2013), "Evolution and Explosion of Very Massive Stars," *MNRAS*,
  433, 1114.
- Chieffi, A. & Limongi, M. (2013), "The Nucleosynthesis of Pair-Instability
  Supernovae," *ApJ*, 764, 21.
- Umeda, H. & Nomoto, K. (2002), "Nucleosynthesis of Extremely Metal-poor
  Stars and Black Hole Formation," *ApJ*, 565, 385.
- Karlsson, T. et al. (2003), "First Stars: Chemical Abundances of Four
  Metal-poor Halo Stars," *ApJ*, 586, 1065.
- Frebel, A. et al. (2005), "Nucleosynthetic Signatures of the First
  Stars," *Nature*, 434, 871.
- Gal-Yam, A. (2012), "Luminous Supernovae," *Science*, 337, 927.
- Quimby, R. M. et al. (2011), "Hydrogen-poor Superluminous Supernovae and
  Long-duration Gamma-Ray Bursts Have Similar Host Galaxies," *Nature*, 474,
  487.
- Cooke, R. et al. (2012), "Superluminous Supernovae at Redshifts of 2.05 and
  3.90," *Nature*, 491, 228.
- Oesch, P. A. et al. (2015), "A Remarkably Luminous Galaxy at z = 11.1," *ApJ*,
  804, L30.

**Original papers (selected):**
- Fowler, W. A. & Hoyle, F. (1964), "Neutrino Processes and Pair Formation in
  Massive Stars and Supernovae," *ApJS*, 9, 201.
- Barkat, Z., Rakavy, G., & Sack, N. (1967), " instabilities in Highly
  Evolved Stellar Models," *ApJ*, 155, 345.
- Fraley, G. S. (1968), "Instabilities in Massive Stars and Presupernova
  Evolution," *ApJ*, 153, 123.
- Heger, A. et al. (2003), "How Massive Single Stars End Their Life," *ApJ*,
  591, 288.
- Gal-Yam, A. et al. (2009), "Supernova 2007bi as a Pair-Instability
  Explosion," *Nature*, 462, 624.
- Young, D. R. et al. (2010), "A SN Ia-like Event at z ~ 3.9," *ApJ*, 722,
  745.
- Moriya, T. J. et al. (2018), "Pulsational Pair-instability Supernovae," *ApJ*,
  869, 156.
- Takahashi, K. et al. (2019), "Fate of Very Massive Stars: Hydrodynamic
  Simulations of General Relativistic Instabilities," *ApJ*, 871, 153.
- Renzo, M. et al. (2020), "Pair-instability Supernovae in Binaries," *A&A*,
  640, A56.

**Data/catalogues:**
- Open Supernova Catalog; CfA Supernova Archive; DES SN survey.
- MOST metal-poor star catalogues (SAGA, SAGA database).
- HST/JWST high-redshift SN surveys.

## 23. Glossary

- **Pair-instability supernova (PISN):** thermonuclear explosion triggered by
  electron–positron pair production in the core of a very massive star.
- **Pulsational pair-instability supernova (PPISN):** pair instability triggers
  a pulsation that ejects outer layers but leaves a remnant.
- **Electron–positron pair production:** creation of e⁺e⁻ pairs from photons
  with E > 2m_e c²; reduces radiation pressure.
- **Adiabatic index Γ₁:** d ln P / d ln ρ|_s; drops below 4/3 when pairs form.
- **Helium-core mass:** the mass of the helium core at the end of main-sequence
  evolution; determines the PISN outcome.
- **Population III:** the first stars; metal-free, massive, predicted PISN
  progenitors.
- **Super-luminous supernova (SLSN):** SN with peak luminosity ~10⁴³–10⁴⁴ erg
  s⁻¹.
- **Odd-Z elements:** elements with odd atomic numbers (P, Cl, K, Sc); produced
  in significant quantities by PISNe.
- **NSE:** nuclear statistical equilibrium.
- **No compact remnant:** PISNe completely disrupt the star; no neutron star
  or black hole forms.

## 24. Equation and symbol index

- T_crit ≈ 10⁹ K — pair-production temperature.
- ρ_crit ≈ 10⁴–10⁵ g cm⁻³ — pair-instability density.
- Γ₁ = d ln P / d ln ρ|_s — adiabatic index; < 4/3 triggers instability.
- E_exp ≈ E_burn − E_bind — explosion energy.
- M_Ni ≈ 1–10 M⊙ — ⁵⁶Ni mass for PISN.
- M_ej ≈ 100–250 M⊙ — ejecta mass for PISN.
- t_d ≈ (κ M_ej / v_ej c)^{1/2} — photon diffusion time.
- τ_pair ≈ (n_ph σ_pair c)^{-1} — pair-production timescale.
- τ_dyn ≈ (Gρ)^{-1/2} — dynamical timescale.
- Z_crit ≈ 0.1–0.3 Z⊙ — critical metallicity for PISN (uncertain).
- M_He ≈ 65–135 M⊙ — helium-core mass range for PISN.
- M_ZAMS ≈ 140–260 M⊙ — ZAMS mass range for PISN at low Z.

## 25. Suggested further study

- Heger & Woosley (2002) ApJ for mass ranges.
- Takahashi et al. (2018) ApJ for modern models.
- Marchant et al. (2019) ApJ for rotation and binarity.
- Chieffi & Limongi (2013) ApJ for nucleosynthesis.
- Woosley (2017) ApJ for pulsational pair instability.
- Gal-Yam et al. (2009) Nature for SN 2007bi.
- Quimby et al. (2011) Nature for SLSN hosts.
- Cooke et al. (2012) Nature for high-z SNe.
- Frebel et al. (2005) Nature for metal-poor star abundances.
- For surveys: JWST, Roman, LSST papers.

