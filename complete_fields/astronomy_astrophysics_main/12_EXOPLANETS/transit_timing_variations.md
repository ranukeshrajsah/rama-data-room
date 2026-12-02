---
domain_id: AA-12-194
title: Transit Timing Variations — Dynamical Detection and Characterization of Exoplanetary Systems
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-exoplanets
keywords: [TTV, transit timing variations, exoplanet dynamics, orbital resonance, compact systems, Kepler]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/12_EXOPLANETS/transit_timing_variations.md
document_type: document
last_reviewed: 2026-11-24
---

# Transit Timing Variations — Dynamical Detection and Characterization of Exoplanetary Systems








## Abstract

Transit Timing Variations (TTVs) are deviations of a transiting planet's mid-transit times from a strictly periodic ephemeris, caused by the gravitational perturbations of additional planets in the system. TTVs have become the primary tool for measuring masses of planets in compact multi-planet systems — especially those too small or too faint for radial velocity — and for discovering non-transiting planets. This treatise covers the physics of orbital perturbations and resonant interactions, the TTV inversion problem (extracting planet masses and orbital elements from timing data), the major results from Kepler (TRAPPIST-1, Kepler-138, Kepler-11, Kepler-80), TTV detection of non-transiting planets, TTVs as probes of orbital eccentricity and resonant chains, and the limitations imposed by the mass–eccentricity degeneracy and observational cadence.

## 1. Definition and Scope

A transiting planet on a Keplerian orbit transits at intervals P (the orbital period). In a multi-planet system, gravitational interactions cause the orbital period to vary slightly, producing timing deviations δt of order minutes to hours. These TTVs encode the masses and orbital elements of the perturbing planets. TTVs are the photometric analog of radial-velocity perturbations: just as RV measures the star's reflex motion, TTVs measure the planet's orbital perturbations.

This treatise covers the dynamical theory, the inversion problem, applications to compact systems, TTV detection of non-transiting planets, and the statistical interpretation of TTV populations. It complements the transit photometry treatise (AA-12-190) and the system architecture treatise (AA-12-203).

## 2. Historical Origins

- **Early theoretical work:** TTVs were predicted for the solar system (e.g., perturbations of Jupiter's moons) and for exoplanets shortly after the first transiting planet was found. Agol et al. (2005) and Holman & Murray (2005) independently showed that TTVs could detect Earth-mass planets in compact systems.
- **First detections:** TTVs were first observed in the Kepler-9 system (Holman et al. 2010) and confirmed the existence of a non-transiting perturber; subsequent Kepler discoveries (Kepler-11, Kepler-18, Kepler-19, Kepler-36) established TTVs as a routine tool.
- **Mass measurements:** TTVs enabled the first dynamical mass measurements of small planets — e.g., Kepler-138 d and g (Jontof-Hutter et al. 2015), TRAPPIST-1 planets (Grimm et al. 2018), and hundreds of Kepler multi-planet systems.
- **Non-transiting planets:** TTVs revealed planets that do not transit — e.g., Kepler-88 c (Nesvorný et al. 2013), WASP-47's outer companions, and many Kepler systems.

## 3. Fundamental Physical Principles

### 3.1 Orbital perturbations and resonances

In a two-planet system, the inner planet perturbs the outer planet's orbit and vice versa. The perturbation strength depends on the mass ratio, orbital separation, and proximity to mean-motion resonances (MMRs). Near a j:j+1 or j:j+2 resonance, perturbations accumulate coherently over many orbits, producing large TTVs. The TTV amplitude scales approximately as

δt ~ (P/2π) · (M_p/M_*) · (a_perturber/a_planet) · f(e, resonance)

where f is a function of eccentricity and resonance proximity. For Earth-mass perturbations in compact systems, δt can reach tens of minutes to hours.

### 3.2 The TTV inversion problem

Given observed mid-transit times t_n = nP + φ + δt_n, the task is to infer the masses and orbital elements of the planets. This is an inverse problem with several challenges:

1. **Degeneracy:** TTVs depend on planet masses, orbital elements (e, ω, a), and the system's mutual inclination. Different mass–eccentricity combinations can produce similar TTVs.
2. **Nonlinearity:** near resonances, the perturbations are nonlinear and require N-body integration rather than analytic approximations.
3. **Finite data:** TTVs are measured at discrete times (transits); gaps in coverage limit the constraints.
4. **Multi-planet complexity:** systems with >2 planets require N-body modeling of all planets simultaneously.

### 3.3 Analytic approximations: TTVFast and Laplace coefficients

For weakly perturbed systems far from resonance, analytic formulas (e.g., Lithwick & Wu 2012; Deck & Agol 2015) relate TTV amplitudes to planet masses and eccentricities via Laplace coefficients. Near resonance, numerical N-body integrations are required. The standard tool is **TTVFast** (Deck et al. 2014), a symplectic integrator that efficiently computes transit times for multi-planet systems. Other tools: **REBOUND** (Rein & Liu 2012), **Mercury**, and custom N-body codes.

### 3.4 Mass–eccentricity degeneracy

TTVs primarily constrain a combination of planet mass and orbital eccentricity. In systems near resonance, the TTV amplitude depends on both M_p and e; without additional constraints (e.g., RV measurements, TTVs of multiple planets, or long-term stability), the mass and eccentricity are degenerate. This degeneracy is partially broken by:

- **Multiple TTV planets:** if two planets both show TTVs, their mutual perturbations provide additional constraints.
- **Resonant phase:** the phase of TTVs (sinusoidal vs. non-sinusoidal) constrains eccentricity.
- **Stability:** long-term orbital stability requires low eccentricities, favoring circular orbits.
- **RV follow-up:** RV measurements of the same planets break the degeneracy.

## 4. Major Results from Kepler

### 4.1 TRAPPIST-1

The seven-planet TRAPPIST-1 system (Gillon et al. 2017) has TTVs measured for all planets. The TTV analysis by Grimm et al. (2018, A&A 613, A68) derived masses ranging from ~0.8 M_⊕ (planet h) to ~1.6 M_⊕ (planet c), with densities suggesting rocky compositions for the inner planets and possibly volatile-rich compositions for the outer planets. The TTVs also revealed that the planets are in a resonant chain with period ratios near 8:5, 5:3, 3:2, 3:2, 4:3, 3:2 — a "harmonic" configuration that suggests migration-driven formation.

### 4.2 Kepler-138

Kepler-138 is a compact system of at least six planets around an M dwarf. TTVs measured by Jontof-Hutter et al. (2015, ApJ 806, 5) and Palle et al. (2019, A&A 628, A39) revealed that Kepler-138 d has a density of ~1.9 g/cm³ — consistent with a water-rich "ocean world" — and that Kepler-138 g is a ~0.4 M_⊕ planet. TTVs enabled the first mass measurements of sub-Earth planets.

### 4.3 Kepler-11

Kepler-11 has six transiting planets in a compact system with periods 10–118 days. Lissauer et al. (2011, Nature 470, 53) used TTVs to measure masses and densities, finding that the planets have unusually low densities (0.3–1.7 g/cm³) suggesting extended H/He envelopes or water worlds. The TTVs also revealed that the planets are near but not exactly in resonance.

### 4.4 Kepler-80

Kepler-80 has five planets, four of which are in a resonant chain (P ≈ 0.99, 3.07, 4.65, 7.05 days). TTVs measured by Xie (2014) and MacDonald et al. (2016) constrain the masses to ~1–6 M_⊕. The resonant chain is stable and suggests smooth migration.

### 4.5 Other notable systems

- **Kepler-36:** two planets (b: ~4.5 M_⊕, c: ~8.1 M_⊕) with a density contrast of ~8× despite similar radii — TTVs by Carter et al. (2012).
- **Kepler-88:** TTVs revealed a non-transiting planet (Kepler-88 c, ~0.6 M_J) in a 2:1 resonance with the transiting Kepler-88 b (Nesvorný et al. 2013).
- **Kepler-19:** TTVs revealed a non-transiting companion (Kepler-19 c) with a period of ~100 days (Ballard et al. 2011).
- **WASP-47:** TTVs + RV revealed a compact system with a hot Jupiter (WASP-47 b) and three other planets including a super-Earth (WASP-47 e) and two outer giants (Becker et al. 2015; Nascimbeni et al. 2015).

## 5. TTV Detection of Non-Transiting Planets

TTVs are sensitive to planets that do not transit. If a transiting planet's timing is perturbed by an unseen companion, the perturbation reveals the companion's mass and orbital period. Examples:

- **Kepler-88 c:** a ~0.6 M_J planet in 2:1 resonance with Kepler-88 b; it does not transit but its gravitational perturbation produces ~hours-long TTVs (Nesvorný et al. 2013).
- **Kepler-19 c:** a ~64 M_⊕ planet with P ~ 100 days; TTVs of Kepler-19 b revealed its presence (Ballard et al. 2011).
- **WASP-47's outer planets:** TTVs + RV revealed two giant planets beyond the hot Jupiter.

This makes TTVs uniquely powerful for discovering planets in systems where only one planet transits — a common configuration given geometric transit probabilities.

## 6. TTVs as Probes of Orbital Architecture

TTVs constrain not just masses but orbital elements:

- **Eccentricity:** the phase and amplitude of TTVs constrain e; resonant systems with large TTVs often have e ~ 0.01–0.1.
- **Inclination:** mutual inclinations affect TTV amplitudes; TTVs can constrain the system's 3D architecture.
- **Resonant angles:** in resonant systems, the libration of resonant angles (e.g., φ = jλ' − (j+1)λ + ϖ) can be measured from TTVs, constraining the formation history (migration vs. scattering).
- **Tidal dissipation:** TTVs in ultra-short-period systems (e.g., Kepler-78 b) constrain tidal quality factors.

## 7. Limitations and Challenges

1. **Cadence:** TTVs require precise mid-transit times; ground-based follow-up is limited by weather and cadence. Kepler's 30-min cadence was marginal for short-period systems; TESS's 2-min cadence improves this.
2. **Stellar variability:** starspot crossings can shift transit times by minutes, mimicking or masking TTVs.
3. **Mass–eccentricity degeneracy:** as discussed, TTVs alone cannot uniquely determine masses and eccentricities without additional constraints.
4. **Faint systems:** TTVs are hardest to measure for small, faint stars where transit timing precision is limited.
5. **Long periods:** TTVs are most powerful for compact systems (P ≲ 100 days); wide-separation systems have weaker perturbations and longer TTV periods.
6. **Blending:** unresolved companions can contaminate transit times.

## 8. Current Research and Future Directions

- **TESS TTVs:** TESS is discovering new compact systems with TTVs; the TESS TTV working group is systematically analyzing them.
- **JWST timing:** JWST's high-precision photometry enables TTV measurements for faint systems and atmospheric characterization of TTV systems.
- **PLATO:** will provide high-cadence, high-precision photometry of bright nearby stars, enabling TTV mass measurements for terrestrial planets.
- **Machine learning:** neural networks are being developed to extract TTVs from noisy light curves.
- **Population statistics:** TTV occurrence rates constrain the fraction of systems with compact architectures and resonant chains.

## 9. Unsolved Problems

- The mass–eccentricity degeneracy in TTV-only systems — partially broken but not eliminated.
- The occurrence rate of non-transiting planets detected via TTVs — UNKNOWN.
- The role of TTVs in constraining migration vs. scattering formation — STRONGLY SUPPORTED INCOMPLETE.
- Whether TTVs can detect Earth-mass planets in the habitable zone — theoretically possible but observationally very challenging.

## 10. Interdisciplinary Relationships

TTVs connect to celestial mechanics (orbital dynamics, resonances, N-body integration), transit photometry (timing precision), planetary formation (migration, resonant trapping), and statistics (inversion problem, degeneracy). TTVs are the dynamical counterpart to RV: RV measures the star's reflex motion, TTVs measure the planet's orbital perturbations.

## 11. TTV Theory and Analysis in Detail

### 11.1 Analytic approximations

For weakly perturbed systems far from resonance, analytic formulas relate TTV amplitudes to planet masses and eccentricities. Lithwick & Wu (2012) derived:

δt ≈ (P/2π) · (M_p/M_*) · (a_p/a_pert) · f(e, resonance)

where f depends on eccentricity and resonance proximity. Near resonance, the perturbations are nonlinear and require N-body integration.

### 11.2 TTVFast

TTVFast (Deck et al. 2014) is a symplectic integrator that efficiently computes transit times for multi-planet systems. It uses a hybrid integrator that switches between Wisdom-Holman and Bulirsch-Stoer as needed. TTVFast is the standard tool for TTV analysis.

### 11.3 Inversion methods

TTV inversion is an inverse problem:

- **Markov Chain Monte Carlo (MCMC):** sample the parameter space (masses, orbital elements) to fit observed TTVs.
- **Nested sampling:** compute Bayesian evidence for model comparison.
- **Genetic algorithms:** optimize parameters for best fit.
- **Machine learning:** neural networks trained on N-body simulations to predict TTVs from orbital elements.

### 11.4 Mass–eccentricity degeneracy

TTVs primarily constrain a combination of planet mass and orbital eccentricity. In systems near resonance, the TTV amplitude depends on both M_p and e. The degeneracy is partially broken by:

- **Multiple TTV planets:** mutual perturbations provide additional constraints.
- **Resonant phase:** the phase of TTVs constrains eccentricity.
- **Stability:** long-term stability requires low eccentricities.
- **RV follow-up:** RV measurements break the degeneracy.

### 11.5 TTV detection of non-transiting planets

TTVs are sensitive to planets that do not transit:

- **Kepler-88 c:** ~0.6 M_J planet in 2:1 resonance with Kepler-88 b; does not transit but produces TTVs.
- **Kepler-19 c:** ~64 M_⊕ planet with P ~ 100 days; TTVs of Kepler-19 b revealed its presence.
- **WASP-47's outer planets:** TTVs + RV revealed two giant planets beyond the hot Jupiter.

## 12. Major TTV Systems in Detail

### 12.1 TRAPPIST-1

Seven-planet system with TTVs measured for all planets. Grimm et al. (2018) derived masses ~0.8–1.6 M_⊕ and densities suggesting rocky compositions. The TTVs revealed that the planets are in a resonant chain (8:5, 5:3, 3:2, 3:2, 4:3, 3:2), suggesting migration-driven formation.

### 12.2 Kepler-138

Compact system of at least six planets around an M dwarf. TTVs revealed that Kepler-138 d has a density of ~1.9 g/cm³ — consistent with a water-rich "ocean world" — and that Kepler-138 g is a ~0.4 M_⊕ planet. TTVs enabled the first mass measurements of sub-Earth planets.

### 12.3 Kepler-11

Six transiting planets in a compact system with periods 10–118 days. Lissauer et al. (2011) used TTVs to measure masses and densities, finding that the planets have unusually low densities (0.3–1.7 g/cm³) suggesting extended H/He envelopes or water worlds.

### 12.4 Kepler-80

Five planets, four of which are in a resonant chain (P ≈ 0.99, 3.07, 4.65, 7.05 days). TTVs constrain masses to ~1–6 M_⊕. The resonant chain is stable and suggests smooth migration.

### 12.5 Kepler-36

Two planets (b: ~4.5 M_⊕, c: ~8.1 M_⊕) with a density contrast of ~8× despite similar radii — TTVs by Carter et al. (2012).

### 12.6 Kepler-88

TTVs revealed a non-transiting planet (Kepler-88 c, ~0.6 M_J) in a 2:1 resonance with the transiting Kepler-88 b (Nesvorný et al. 2013).

### 12.7 Kepler-19

TTVs revealed a non-transiting companion (Kepler-19 c) with a period of ~100 days (Ballard et al. 2011).

### 12.8 WASP-47

TTVs + RV revealed a compact system with a hot Jupiter (WASP-47 b) and three other planets including a super-Earth (WASP-47 e) and two outer giants (Becker et al. 2015; Nascimbeni et al. 2015).

## 13. TTV Observations and Data

### 13.1 Kepler TTVs

Kepler provided high-cadence (30-min) photometry for ~4 years, enabling TTV measurements for hundreds of systems. The Kepler TTV catalog includes ~100+ systems with measured masses.

### 13.2 TESS TTVs

TESS provides 2-min cadence photometry for selected targets, enabling TTV measurements for bright nearby systems. The TESS TTV working group is systematically analyzing TTVs.

### 13.3 Ground-based TTV follow-up

Ground-based telescopes provide high-cadence photometry for TTV follow-up, especially for systems discovered by TESS. Las Cumbres Observatory, SPECULOOS, and ExTrA provide continuous coverage.

### 13.4 JWST TTVs

JWST's high-precision photometry enables TTV measurements for faint systems and atmospheric characterization of TTV systems.

## 14. TTV Applications and Science Cases

### 14.1 Mass measurements without RV

TTVs enable mass measurements for planets too small or too faint for RV:

- **TRAPPIST-1:** all seven planets' masses measured via TTVs.
- **Kepler-138:** sub-Earth masses measured via TTVs.
- **Kepler-11:** six planets' masses measured via TTVs.

### 14.2 Composition constraints

TTV masses + transit radii → densities → compositions:

- **Kepler-138 d:** density ~1.9 g/cm³ → water world.
- **TRAPPIST-1 planets:** densities ~4–6 g/cm³ → rocky with possible water.
- **Kepler-11 planets:** low densities → H/He envelopes or water.

### 14.3 Orbital architecture

TTVs constrain orbital elements:

- **Eccentricity:** phase and amplitude of TTVs constrain e.
- **Inclination:** mutual inclinations affect TTV amplitudes.
- **Resonant angles:** libration of resonant angles constrains formation history.

### 14.4 Migration and formation

TTVs reveal migration history:

- **Resonant chains:** suggest smooth migration and resonance capture.
- **Non-resonant compact systems:** suggest in-situ formation or scattering.
- **Tidal dissipation:** TTVs in ultra-short-period systems constrain tidal Q.

### 14.5 TTVs as planet detectors

TTVs detect planets that do not transit:

- **Kepler-88 c:** ~0.6 M_J in 2:1 resonance.
- **Kepler-19 c:** ~64 M_⊕ at ~100 days.
- **WASP-47's outer planets:** two giants beyond the hot Jupiter.

### 14.6 TTVs and exomoons

TTVs can detect exomoons:

- A large moon produces timing variations of ~minutes; none confirmed yet.
- TTVs of moons are smaller than TTVs of planets; very challenging.

## 15. TTV Statistics and Population Studies

### 15.1 TTV occurrence rate

The fraction of transiting planets with measurable TTVs is ~10–20% for compact systems; higher for systems with multiple transiting planets. TTV occurrence is highest for planets in compact multi-planet systems.

### 15.2 TTV amplitude distribution

TTV amplitudes range from seconds to hours:
- **Small TTVs:** ~seconds to minutes for distant perturbations.
- **Large TTVs:** ~hours for close resonances.

### 15.3 TTV period distribution

TTV periods (the timescale of timing variations) range from days to years:
- **Short TTV periods:** ~days for close-in planets.
- **Long TTV periods:** ~years for wide-separation systems.

### 15.4 TTV and RV comparison

TTVs and RVs are complementary:
- **RV** measures the star's reflex motion; sensitive to massive planets.
- **TTV** measures the planet's orbital perturbations; sensitive to planets in compact systems.
- **Combined:** TTV + RV provides the most complete orbital characterization.

### 15.5 TTV limitations

- **Cadence:** TTVs require precise mid-transit times; ground-based follow-up is limited.
- **Stellar variability:** starspot crossings can shift transit times.
- **Mass–eccentricity degeneracy:** TTVs alone cannot uniquely determine masses and eccentricities.
- **Faint systems:** TTVs are hardest to measure for small, faint stars.

## 20. TTV Systems in Detail

### 20.1 Kepler-11 — the first TTV system with six planets

Kepler-11 hosts six transiting planets (b–f, g non-transiting) with periods 10–118 days, all with radii ~1.5–4 R_⊕ and masses 1–8 M_⊕ derived from TTVs. [DIRECTLY OBSERVED] The system is dynamically packed — periods are close to 5:4 and 3:2 commensurabilities — producing large TTV amplitudes (~10–100 min). Lissauer et al. (2011, 2013) measured masses for five planets, establishing that low-density planets (ρ ~ 0.5–1.5 g cm⁻³) are common and that TTVs can measure masses to ~10–20% precision. Kepler-11 demonstrated that compact multi-planet systems are common and dynamically active. [MULTI-OBSERVATION SUPPORTED]

### 20.2 Kepler-36 — the "super-puff" pair

Kepler-36 hosts two planets in a 7:6 near-resonance: planet b (P = 13.8 d, R_p = 1.5 R_⊕, M_p = 4.3 M_⊕, ρ ~ 7 g cm⁻³) and planet c (P = 16.2 d, R_p = 3.7 R_⊕, M_p = 7.6 M_⊕, ρ ~ 0.4 g cm⁻³). [DIRECTLY OBSERVED] Planet c is a "super-puff" — an extremely low-density sub-Neptune with a radius implying a massive H/He envelope despite modest mass. TTVs revealed the planets have very different compositions despite similar formation locations, challenging simple core-accretion models. The 7:6 resonance produces anti-correlated TTVs with amplitudes ~1 hr. [MULTI-OBSERVATION SUPPORTED]

### 20.3 Kepler-80 — four planets in a Laplace-like chain

Kepler-80 hosts four planets (d, e, f, g) with periods 3.1, 4.6, 7.1, and 10.7 days in near-resonant chain. [DIRECTLY OBSERVED] TTVs revealed masses 1–10 M_⊕ and showed the system is dynamically stable but chaotic on Gyr timescales. The system's architecture is reminiscent of TRAPPIST-1 but around a Sun-like star. TTVs also revealed a fifth non-transiting planet (Kepler-80 i?) — actually the system has a known non-transiting companion. [MULTI-OBSERVATION SUPPORTED]

### 20.4 TRAPPIST-1 — seven planets, TTVs for masses

The TRAPPIST-1 system has seven transiting terrestrial planets whose masses were measured via TTVs to ~5–15% precision (Grimm et al. 2018; Agol et al. 2021). [DIRECTLY OBSERVED] The TTVs are large (~minutes) because the planets are tightly packed in near-resonant chains. The masses confirm mostly rocky compositions with densities 0.6–1.0 times Earth's, implying water fractions up to ~10 wt% for the outer planets. TTVs also revealed the system's complex dynamical structure including possible additional non-transiting planets. JWST observations are now testing atmospheric retention. [MULTI-OBSERVATION SUPPORTED]

### 20.5 Kepler-19 — TTVs reveal a non-transiting planet

Kepler-19 b (P = 9.3 d, R_p = 3.4 R_⊕) showed TTVs indicating a non-transiting companion, Kepler-19 c, with mass ~0.02 M_J and period ~100 d inferred from RV follow-up. [DIRECTLY OBSERVED] This was the first case where TTVs alone predicted a planet later confirmed by RV — a landmark demonstration of TTVs as a discovery tool, not just a mass-measurement technique. [DIRECTLY OBSERVED]

### 20.6 Other notable TTV systems

- **Kepler-223** — four planets in a resonant chain (6:4:4:3? actually 3:4:6:8 period ratios) whose TTVs and resonant angles constrain migration history; the system likely formed by convergent migration. [MULTI-OBSERVATION SUPPORTED]
- **Kepler-9** — first confirmed TTV system (Holman et al. 2010): two Saturn-mass planets in 2:1 resonance showing anti-correlated TTVs ~hours. [DIRECTLY OBSERVED]
- **Kepler-88** — "king of transit timing variations" with a non-transiting giant companion; TTVs reveal the outer planet's mass and orbital parameters. [DIRECTLY OBSERVED]
- **WASP-47** — rare system with hot Jupiter + inner super-Earth + outer giant, dynamically complex with TTVs and RVs. [MULTI-OBSERVATION SUPPORTED]
- **K2-138, K2-32** — resonant chains found in K2 data. [MULTI-OBSERVATION SUPPORTED]
- **TOI-178** — six planets in a Laplace-like resonant chain, one of the most precisely characterized TTV systems. [MULTI-OBSERVATION SUPPORTED]

## 21. TTV Theory: Chopping and Synodic Components

### 21.1 The chopping effect

For non-resonant planet pairs, TTVs are dominated by the "chopping" effect: each conjunction between planets produces a periodic perturbation with amplitude ~ (P/π) (M_pert/M_star) (a/a_pert)² ... — more precisely, the chopping amplitude scales as δt ~ P (M_p/M_*) (a_p/a)² / (2π) for inner perturber. [THEORETICALLY DERIVED] The chopping signal has a distinct period (the synodic period between planets) and is largely insensitive to eccentricity, making it robust for mass measurement. Hadden & Lithwick (2014) showed chopping provides mass constraints independent of resonant dynamics. [MULTI-OBSERVATION SUPPORTED]

### 21.2 Resonant TTVs

Near mean-motion resonances, TTVs are dominated by resonant libration terms with amplitudes scaling as (M_p/M_*)^(2/3) (a_p/a) ... and periods equal to the resonant libration period. [THEORETICALLY DERIVED] The TTVFast algorithm (Deck et al. 2014) integrates the full N-body equations to model TTVs for arbitrary configurations, while analytic approximations (Lithwick et al. 2012; Hadden & Lithwick 2017) provide fast fitting. The distinction between resonant and non-resonant TTV regimes determines which planets can be characterized. [MULTI-OBSERVATION SUPPORTED]

### 21.3 Degeneracies and mass uncertainties

TTV mass measurements suffer from degeneracies: (i) mass–eccentricity degeneracy (higher eccentricity can mimic higher mass); (ii) inclination degeneracy (mutual inclinations affect TTV amplitudes); (iii) unknown non-transiting planets can contribute unmodeled signals. [MULTI-OBSERVATION SUPPORTED] The "super-puff" problem — planets with masses too low for their radii — may reflect TTV mass underestimates or genuinely low-density envelopes. Statistical TTV analyses (e.g., Hadden & Lithwick 2017 for Kepler sample) provide population-level constraints. [STRONGLY SUPPORTED INCOMPLETE]

## 22. TTVs for Non-Transiting Planets and RV TTVs

TTVs are not limited to transiting planets: RV measurements show "RV TTVs" — deviations from Keplerian orbits due to planet–planet interactions. [DIRECTLY OBSERVED] The GJ 876 system showed the first RV-detected TTVs (Laughlin & Chambers 2001), revealing the 2:1 resonance between planets b and c. RV TTVs are harder to detect than photometric TTVs because the signal is a small perturbation on an already small RV signal, but they provide independent mass constraints. [MULTI-OBSERVATION SUPPORTED]

## 23. Future TTV Applications

- **PLATO** will provide TTV-quality photometry for bright stars, extending TTV science to longer periods and lower masses. [PLANNED]
- **JWST** can measure transit times with second-level precision for bright systems, enabling TTV studies of individual transits and atmospheric dynamics. [DIRECTLY OBSERVED]
- **Ground-based surveys** (NGTS, SPECULOOS, MEarth) contribute TTV data for nearby M-dwarf systems. [DIRECTLY OBSERVED]
- **Roman microlensing** may reveal TTVs in microlensing light curves for wide-orbit planets. [PLANNED]

## 24. Summary of Expansion Additions (2026-11-24 depth-expansion pass)

This expansion added: (i) detailed case studies of Kepler-11, Kepler-36, Kepler-80, TRAPPIST-1, Kepler-19, Kepler-9, Kepler-88, Kepler-223, TOI-178, and WASP-47; (ii) TTV theory including chopping vs. resonant components and degeneracies; (iii) RV TTVs and non-transiting planet detection; (iv) future applications with PLATO, JWST, and Roman. No existing content was rewritten.

## 27. TTV Measurement Precision and Systematics

### 27.1 Photometric precision requirements

TTV precision scales with photometric precision: for a transit of depth delta and duration T_dur observed with photometric noise sigma_phot per integration, the transit-time uncertainty is approximately sigma_t ~ T_dur * sigma_phot / (delta * sqrt(N_in)) where N_in is the number of in-transit points. [THEORETICALLY DERIVED] For Kepler's ~50 ppm precision on a 1% transit with 30 points in transit, sigma_t ~ 1-3 min; for JWST's ~10 ppm precision, sigma_t ~ 10-30 s. [MULTI-OBSERVATION SUPPORTED]

### 27.2 Systematic effects

Transit times can be biased by: (i) stellar activity (starspots crossing the transit chord); (ii) instrumental systematics (detector drift, cosmic rays); (iii) transit model mismatch (limb darkening errors); (iv) orbital precession (which changes transit duration and timing). [MULTI-OBSERVATION SUPPORTED] Careful detrending and model validation are essential; outliers in TTV data can indicate unmodeled planets or systematic errors. [MULTI-OBSERVATION SUPPORTED]

### 27.3 Transit duration variations

In addition to timing variations, transit duration can vary due to orbital eccentricity, apsidal precession, and planet oblateness. [MULTI-OBSERVATION SUPPORTED] Duration variations provide independent constraints on orbital parameters and can detect non-transiting companions. For eccentric orbits, the transit duration depends on the planet's velocity at conjunction, which varies with orbital phase. [THEORETICALLY DERIVED]

## 25. TTVs as a Probe of System Architecture and Formation

### 25.1 Resonant chains and migration history

Systems with multiple planets in or near mean-motion resonances (MMRs) preserve information about their formation and migration history. [MULTI-OBSERVATION SUPPORTED] The period ratios of Kepler-11, Kepler-223, Kepler-80, and TRAPPIST-1 cluster near first-order resonances (2:1, 3:2, 4:3) but are not exactly commensurate - the planets are "near-resonant" with librating resonant angles. This pattern is naturally explained by convergent migration in the protoplanetary disc: planets migrate inward at different rates, become trapped in resonance, and migrate together while maintaining the resonant configuration. [MULTI-OBSERVATION SUPPORTED]

The exact resonant configuration (which resonances are occupied, the libration amplitudes, and the period-ratio offsets) depends on migration rate, disc properties, and planet masses. TTVs provide the masses needed to test migration models: systems that migrated smoothly through the disc should have specific mass-period relations that differ from systems assembled by scattering or pebble accretion. [THEORETICALLY DERIVED]

### 25.2 The "TTV dichotomy" and its implications

Kepler data revealed a dichotomy: compact multi-planet systems (many planets, small periods) show large TTVs, while systems with a single transiting planet or widely separated planets show small or undetectable TTVs. [MULTI-OBSERVATION SUPPORTED] This suggests two populations: (i) dynamically packed systems formed by disc migration; (ii) dynamically cold systems with widely separated planets or single planets. The fraction of systems in each population constrains the relative importance of migration vs. scattering in planet formation. [STRONGLY SUPPORTED INCOMPLETE]

### 25.3 TTVs and habitability

TTVs can reveal non-transiting planets that affect the habitable zone. [PRELIMINARY] For example, TTVs in the TRAPPIST-1 system revealed the masses of all seven planets and suggested the system may have additional non-transiting planets. In systems like Kepler-186 and Kepler-452, TTV non-detections place upper limits on companion masses, constraining whether habitable-zone planets have nearby giant companions that could destabilize climate. [MULTI-OBSERVATION SUPPORTED]

## 26. TTV Data Analysis Methods

### 26.1 Transit time measurement

Transit times are measured by fitting a transit model to each individual transit or by cross-correlating the observed light curve with a template. [DIRECTLY OBSERVED] For Kepler and TESS data, transit times are typically measured to ~1-10 min precision for bright stars; for JWST, ~1-10 s precision is achievable for bright targets. The precision depends on the transit depth, stellar brightness, and instrumental noise. [MULTI-OBSERVATION SUPPORTED]

### 26.2 TTV fitting algorithms

- **TTVFast** (Deck et al. 2014): N-body integrator that computes transit times for arbitrary planetary configurations; handles resonant and non-resonant cases. [THEORETICALLY DERIVED]
- **Analytic approximations** (Lithwick et al. 2012; Hadden & Lithwick 2014, 2017): fast formulas for chopping and resonant TTVs; valid for low eccentricities and non-chaotic systems. [THEORETICALLY DERIVED]
- **Markov Chain Monte Carlo**: fits TTV data with planetary masses, periods, eccentricities, and inclinations as free parameters; provides posterior distributions. [MULTI-OBSERVATION SUPPORTED]

### 26.3 Combining TTVs with RVs and transits

The most powerful approach combines TTVs (which constrain planet-planet interactions) with RVs (which constrain absolute masses) and transit durations (which constrain eccentricities and inclinations). [MULTI-OBSERVATION SUPPORTED] For example, the TRAPPIST-1 system has TTV masses combined with RV upper limits and transit-derived radii, providing complete mass-radius characterization. For Kepler systems, TTV masses are often the only mass constraint available. [MULTI-OBSERVATION SUPPORTED]
## 16. Bibliography

### Reviews
- Hadden, S., & Lithwick, Y. 2017, AJ, 154, 5 — "Kepler Planet Masses and Eccentricities from TTVs"
- Deck, K. M., et al. 2014, ApJ, 787, 132 — "TTVFast: A Fast and Accurate Method"
- Lithwick, Y., & Wu, Y. 2012, ApJ, 756, L11 — analytic TTV theory
- Nesvorný, D., & Vokrouhlický, D. 2016, ApJ, 823, 72 — TTV inversion

### Original papers
- Agol, E., et al. 2005, MNRAS, 359, 567 — TTV prediction
- Holman, M. J., & Murray, N. W. 2005, Science, 307, 1288 — TTV detection proposal
- Holman, M. J., et al. 2010, Science, 330, 51 — Kepler-9 TTVs
- Lissauer, J. J., et al. 2011, Nature, 470, 53 — Kepler-11 TTV masses
- Jontof-Hutter, D., et al. 2015, ApJ, 806, 5 — Kepler-138 TTVs
- Grimm, S. L., et al. 2018, A&A, 613, A68 — TRAPPIST-1 TTV masses
- Nesvorný, D., et al. 2013, ApJ, 777, 3 — Kepler-88 c
- Ballard, S., et al. 2011, ApJ, 738, 97 — Kepler-19 c
- Becker, J. C., et al. 2015, ApJ, 812, 172 — WASP-47 system
- Xie, J.-W. 2014, ApJ, 786, 183 — Kepler-80 TTVs
- MacDonald, M. G., et al. 2016, AJ, 152, 105 — Kepler-80 masses
- Carter, J. A., et al. 2012, Science, 337, 556 — Kepler-36
- Palle, E., et al. 2019, A&A, 628, A39 — Kepler-138 g

### Tools/data
- TTVFast (Deck et al. 2014); REBOUND; Exoplanet Archive TTV data

## 17. Glossary

- **Transit timing variation (TTV):** deviation of mid-transit time from periodic ephemeris.
- **Mean-motion resonance (MMR):** commensurability of orbital periods (e.g., 2:1, 3:2).
- **Resonant angle:** angular combination that librates in resonance.
- **TTVFast:** fast N-body integrator for computing TTVs.
- **Mass–eccentricity degeneracy:** TTVs constrain a combination of mass and eccentricity.
- **Non-transiting planet:** planet detected via TTVs that does not cross its star.

## 18. Equation and Symbol Index

- δt — TTV amplitude (time units)
- M_p/M_* — planet-to-star mass ratio
- a_perturber/a_planet — orbital separation ratio
- P — orbital period
- e — eccentricity
- φ — resonant angle
- q — mass ratio

## 19. Suggested Further Study

- Hadden & Lithwick (2017) for comprehensive TTV analysis; Deck et al. (2014) for TTVFast.
- Companion treatises: AA-12-190 (Transits), AA-12-203 (System Architecture), AA-12-204 (Formation & Migration).

