---
title: "PHYS-D14 CLASSICAL OPTICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D14-classical-optics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D14-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (~10 installments)"
---
# PHYS-D14 CLASSICAL OPTICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D14-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (~10 installments)

## 1. Discipline identity

Classical optics is the study of the propagation, interaction, and detection of light treated as electromagnetic waves (or rays, where wavelength is negligible) without invoking quantum effects beyond what linear wave theory supplies. It is the most mature wave theory in physics: every result is expressible within Maxwell's equations in the visible/near-IR regime, yet it has its own experimental culture, approximations (geometrical vs wave vs Fourier), and 2,300-year research tradition. It answers: how light travels, how it bends and reflects, how it interferes and diffracts, how images form, how light is measured and engineered.

## 2. Scope

**In scope:**

- **Geometrical optics:** rays, Fermat's principle, reflection/refraction laws, Snell's law, total internal reflection, lenses (thin/thick, powers, imaging equations), mirrors, paraxial and first-order optics, aberrations (Seidel/classical aberration theory at introductory level), optical instruments (telescope — refractor/reflector/Cassegrain family, microscope, camera, prism spectrometers, fiber guidance at ray level), pupil/aperture concepts, wavefronts and optical path length.
- **Wave/physical optics:** Huygens–Fresnel principle, superposition and interference (two-source, thin films, Michelson-style interferometers at classical level), coherence (temporal/spatial, intro partial coherence), diffraction (Fraunhofer vs Fresnel, single/double slit, circular aperture, grating equation, Abbe's theory of imaging and diffraction limit), Fourier optics (transfer functions at classical level), polarization (linear/circular/elliptical, Malus's law, Brewster angle, Stokes/Jones/Mueller formalism), birefringence (uniaxial/biaxial, wave plates, retarders), optical activity (rotation of plane of polarization), scattering (classical, intro level), radiometry & photometry (radiant vs luminous quantities, inverse-square law, solid angle, etendue/throughput, blackbody radiation *boundary*: Planck's law stated, its quantum derivation → D15/D06), color science intro (CIE colorimetry concept-level; detailed color physics → D15/D28).
- **Modern classical applications:** adaptive optics (classical wavefront correction), long-baseline interferometry (Michelson stellar interferometer, VLTI-class aperture synthesis at classical level, EHT context as applications), optical metrology (interferometric, phase-shifting, Fizeau/Twyman–Green class), fiber-optic sensing (classical propagation, sensors — quantum aspects → D15/D24), thin-film coatings (classical interference theory), photolithography optics intro, laser *nonlinear* effects excluded (D15), holography classical recording/reconstruction (quantum recording media → D15).

**Out of scope (deferred):**

- **Lasers as devices** (gain media, resonators beyond classical ABCD stability, laser physics) → **D15**. D14 may use a coherent classical source as an idealization and cover interferometric *methods*.
- **Nonlinear optics** (Kerr/Pockels media beyond linear birefringence, SHG, self-focusing, parametric processes) → **D15**. Linear birefringence (refractive index anisotropy) belongs to D14.
- **Quantum optics** (photon statistics, squeezed light, entanglement, quantum metrology limits) → **D15/D25/D24**.
- **Electromagnetic wave foundations** (Maxwell's equations, EM boundary conditions, polarization of EM plane waves in general) → **D11/D12**; D14 uses them as tools.
- **Astronomical applications deep** (telescope science, photometry of stars, EHT data analysis, cosmological distance ladder) → **D31/D32**; D14 owns *instrument physics* (optics of telescopes), astronomy owns science use.
- **AMO experimental techniques** (laser cooling, optical clocks, atom interferometry) → **D44**.
- **Radiative transfer deep theory** ( Chandrasekhar-style RT, atmospheric radiation codes) → **D37/D06**; D14 owns radiometric quantities and measurement.
- **Materials science of optics** (glass chemistry, coating deposition tech detail) → **D28**; D14 covers optical properties phenomenologically.
- **Color science as measurement science** (full CIE system, colorimetry standards) → boundary D14 (intro) / D28; D15 for displays/lasers.
- **Atmospheric turbulence theory** (Kolmogorov spectrum, seeing statistics) → intro in D14 (adaptive optics needs it); deep treatment → **D37**.
- **Medical imaging optics** (endoscopes, OCT) → intro mention; clinical/medical physics → **D40**.
- **Eye/vision optics** → brief mention in instruments chapter; physiological optics → **D38/D40**.

## 3. Branch/subdiscipline map

1. Geometrical optics: rays, Fermat principle, reflection/refraction, total internal reflection, prisms
2. Lens/mirror theory: vergence, powers, matrix optics (ABCD ray-transfer), thick lenses, stops/pupils
3. Aberration theory: Seidel aberrations, wavefront aberrations, Zernike polynomials intro, optical testing
4. Optical instruments: telescope family, microscope family, camera, spectrometers, fiber (ray level)
5. Physical optics foundations: Huygens–Fresnel principle, coherence, superposition, Stokes parameters
6. Interference: two-beam, thin films, interferometry methods (classical)
7. Diffraction: Fraunhofer/Fresnel regimes, apertures, grating theory, Abbe imaging limit
8. Fourier optics: pupil function, transfer function, imaging theory
9. Polarization: states, Jones/Mueller calculus, birefringence, wave plates, optical activity, photoelasticity intro
10. Radiometry & photometry: quantities, solid angle, inverse-square, etendue, blackbody boundary
11. Fiber optics: ray/waveguide regimes, modes intro, dispersion, sensors
12. Modern classical applications: adaptive optics, interferometric arrays, optical metrology, holography (classical)
13. Color science & light sources (intro): blackbody continuum, photopic quantities, CIE intro
14. Historical development: Euclid→Alhazen→Kepler→Snell/Descartes→Newton/Huygens→Young/Fresnel→Fraunhofer→Airy/Rayleigh→Abbe→Michelson→Fabry–Pérot→Zernike→lasers boundary (1960 → D15)
15. Cross-cutting: wave–particle boundary (classical EM → quantum transition preview), correspondence to D11/D12 electromagnetism

## 4. Mathematical prerequisites

Algebra, trigonometry, geometry (Euclidean + paraxial approximations), single-variable and multivariable calculus, vector calculus (needed for EM boundary conditions — used as stated tools from D11), ordinary differential equations (ray equation), complex numbers and phasors (for coherence/polarization), basic Fourier series (gratings, transfer functions), introductory matrix algebra (ABCD ray-transfer matrices, Jones/Mueller matrices). D03 supplies: Fourier transforms and their optical applications, Green's functions, special functions (Bessel functions for circular apertures — Airy pattern), distribution theory (delta functions in coherence theory), asymptotics (stationary phase → geometrical optics limit).

## 5. Notation conventions (fixed for this treatise)

- Wavelength in vacuum λ₀ or λ; refractive index n(λ); wavenumber k = 2π/λ = nω/c.
- Phase of harmonic field: cos(ωt − kz + φ); phasor convention e^{i(kz−ωt)} stated explicitly per chapter.
- Angle conventions: θ_i, θ_t measured from surface normal; positive by convention stated per derivation.
- Ray vectors: paraxial ray (y, θ) or (y, nu); vergence L = n/l; power Φ = (n'−n)/R in diopters (1 m⁻¹).
- Optical path difference OPD; optical path length OPL = ∫n ds.
- Radiometry: Φ radiant flux [W], I radiant intensity [W/sr], E irradiance [W/m²], L radiance [W·m⁻²·sr⁻¹]; photometric analogs in lm/lx/cd with subscript v (visual).
- Jones vectors **J** = (E_x, E_y)ᵀ; Stokes parameters (S₀,S₁,S₂,S₃); Mueller matrices 4×4 real.
- Gaussian beam q-parameter (intro only; laser deep → D15).
- SI units throughout; c = 299 792 458 m/s exact; h = 6.626 070 15×10⁻³⁴ J·s exact; CODATA 2022 for n-dependent quantities.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D10 Acoustics & Wave Mechanics | Shared wave formalism (Huygens principle, interference, diffraction analogies) lives in D10 for general waves; D14 owns the *optical* instantiation plus EM-specific boundary conditions. Cross-reference both ways; no duplicated derivations. |
| D11 Electromagnetism | Maxwell's equations, boundary conditions, wave equation derivation → D11. D14 takes ∇²E = (1/c²)∂²E/∂t² in media as starting point. Fresnel coefficients derived here from D11 boundary conditions (first principles retained for optics). |
| D12 Electrodynamics | EM radiation theory, scattering (general), waveguides general → D12. Optical fiber waveguide modes at introductory level stay in D14 (BLUEPRINT explicitly assigns "fiber optics (classical)" to D14). |
| D15 Modern & Quantum Optics | **Primary boundary.** D14 ends at linear, classical/semiclassical wave optics. Lasers (devices, resonators, gain), nonlinear optics, squeezed/entangled light, quantum metrology, attosecond science → D15. D14 covers what a classical coherent source enables: interferometry, holography recording, adaptive optics. |
| D06/D07 Thermodynamics & StatMech | Blackbody radiation: Planck's law stated and its radiometric use in D14; Planck's quantum derivation, photon gas, detailed-balance theory → D15/D07. Kirchhoff's laws introduced phenomenologically in D14. |
| D20 Quantum Mechanics | Wave–particle duality preview only; photoelectric effect discussion at historical level → D15/D20. |
| D24 Quantum Information | Quantum metrology limits (Heisenberg scaling) → D24/D15; classical Fisher information / Cramér–Rao for optical measurements may appear in D14 Part 10 at classical level. |
| D28 Materials Physics | Refractive index of materials, dispersion relations, glass families, coating materials → D28 references; D14 uses n(λ) phenomenologically and derives dispersion from Sellmeier-type equations. |
| D31 Astrophysics | Astronomical telescope science, photometry, spectroscopy of celestial objects, EHT imaging results → D31. Instrument physics (aberrations, adaptive optics, interferometric baselines, resolution limits) → D14 with cross-refs. |
| D35 Gravitational Waves | Laser interferometer GW detectors (LIGO) = quantum optics + precision metrology → D35/D44; classical interferometry principles already in D14. |
| D37 Geophysics | Atmospheric turbulence (seeing, isoplanatic angle) deep theory → D37; D14 covers its effect on imaging adaptively. |
| D40 Medical Physics | OCT, endoscopy, surgical lasers → D40/D15; D14 covers underlying classical optics only. |
| D44 AMO Experimental | Optical clocks, atom interferometry, laser cooling → D44; D14 covers classical metrology foundations. |
| D42 Computational | Ray-tracing software, physical-optics propagation codes, Zemax/OSLO-class tools, Fourier optics simulation → D42 references; D14 teaches the underlying equations. |
| D03 Mathematical Physics | Fourier transforms, Bessel functions, stationary phase, coherence integrals → D03 authoritative; D14 uses and cites. |
| D04 Measurement | Radiometric calibration chains, uncertainty budgets → D04 framework; D14 applies to optical measurements. |

## 7. Key figures and their canonical contributions (verified)

- **Antiquity:** Euclid (*Catoptrics* — attribution debated; *Optics* on vision); Hero of Alexandria (principle of shortest path / earliest variational statement); Ptolemy (refraction tables, *Optics* Book V); Alhazen/Ibn al-Haytham (*Kitāb al-Manāẓir* ~1021 — intromission theory of vision, first experimental optics, refraction measurements, lunar eclipse works).
- **Medieval/Renaissance:** Witelo (*Perspectiva* ~1270s, Alhazen transmission); Roger Bacon; Renaissance perspective (Alberti); Leonardo's studies; Kepler (*Ad Vitellionem paralipomena* 1604 — retinal image, inverse-square photometry); Scheiner (sunspots, telescope astronomy 1611+); Snell (law of refraction, ms. ~1621); Descartes (*Dioptrique* 1637 — sine-law form, corpuscular justification); Fermat (principle of least time, ~1660s, published posthumously 1896); Grimaldi (diffraction, *Physico-mathesis* 1665); Hooke (*Micrographia* 1665, wave hypothesis).
- **Newtonian era:** Newton (*Opticks* 1704 — corpuscular theory, colors, Newton's rings); Huygens (*Traité de la lumière* 1690 — wave theory, double refraction); Euler (wave theory advocate); Young (interference, wave theory revival); Malus (polarization, 1808); Brewster (Brewster angle, polarization of skylight, 1815); Arago (diffraction experiments, Arago spot, polarization rotation in quartz); Fresnel (wave theory of diffraction, transverse waves, polarization theory, 1815–1827 memoirs); Biot (optical activity, polarization rotation); Ampère (current-loop explanation of magnetism — boundary).
- **19th century quantitative:** Fraunhofer (diffraction gratings, solar spectrum lines, 1821–23); Airy (Airy pattern, circular aperture, 1835); Stokes (Stokes parameters 1852, 1862); Kirchhoff & Bunsen (spectroscopy, Kirchhoff's radiation laws); Foucault (knife-edge test, Foucault pendulum unrelated, mirror silvering, speed of light); Fizeau (Fizeau interferometer 1851, Fizeau effect); Michelson (interferometer 1881/1887, stellar interferometry with Pease 1920s); Rayleigh (resolution criterion 1879, Rayleigh scattering 1871/1896); Abbe (diffraction theory of microscope, Abbe sine condition 1873); Helmholtz (ophthalmoscope, accommodation); Ernst Abbe and Otto Schott (optical glass, Jena); Schott glass; Zeiss company.
- **20th century:** Fabry & Perot (multiple-beam interferometer 1899); Wood (Wood's anomalies, physical optics texts); Zernike (phase contrast, wavefront aberration polynomials, 1934/1935 Nobel 1953); Hopkins (transfer functions, 1939); Condon (Fourier optics synthesis, 1946); Duffieux (*L'intégrale de Fourier et ses applications à l'optique* 1935); Karhunen–Loève/partially coherent theory (Wolf); Jones (Jones calculus 1941/1948); Mueller (Mueller matrices, MIT 1943); Stratton (electromagnetic theory); Noll (Zernike polynomials & turbulence 1976); Hardy (adaptive optics theory 1986); Born & Wolf *Principles of Optics* (1928/1933 onward); Saleh & Teich (photonics bridge).
- **Instrument makers/engineers:** Fraunhofer (gratings), Abbe/Zeiss (microscopes), Foucault/Le Baillif (mirrors), Brashear, Ritchey–Chrétien (optical design 1910s), Paul–Baker, Maksutov (corrector plates), Schott (glass), Wyant (laser interferometry), Wyko Corp. (commercial interferometry), Wyant & Creath textbook.
- **Boundary figures:** Maiman (laser 1960 — D15 territory, but the boundary must be documented); Einstein (photoelectric effect — boundary); Planck (blackbody — boundary D15/D06); Chandrasekhar (radiative transfer — boundary D06/37); EHT collaboration (VLBI + classical interferometry — D31 applications).

## 8. Landmark experiments/evidence

- Alhazen's controlled experiments on refraction/reflection (~1021); camera obscura demonstrations.
- Kepler's retinal-image model and inverse-square brightness law (1604).
- Snell–Descartes sine law verification (1637 onward); Newton's prism spectrum experiments (1666–72).
- Grimaldi's diffraction observations (1665).
- Young's double-slit interference (1801); Fresnel's complementary-screen experiments (1816); Poisson's "spot" → Arago's verification (1818).
- Fresnel–Arago experiment (polarization rotation experiments 1812–1813) — evidence for transverse waves.
- Malus's polarization experiments (1808–1810).
- Foucault's measurement of light speed in water (1850) — decisive for wave theory.
- Fizeau's toothed-wheel speed of light (1849).
- Michelson–Morley interferometer (1887) — null result, EM foundations → D11/D16.
- Fabry–Pérot interferometer fringes (1899); Lummer–Pringsheim blackbody spectra.
- Abbe's diffraction-limit derivation and microscope resolution measurements (1870s).
- Rayleigh's resolution criterion formalization (1879); Sparrow's refinement (1916).
- Michelson–Pease stellar interferometer measurement of Betelgeuse diameter (1921).
- Zernike phase-contrast demonstration (1934); Foucault knife-edge test.
- Modern: VLTI interferometric imaging; EHT 2019/2022 black-hole images (aperture synthesis at classical+relativistic level); GRACE/GRACE-FO laser ranging interferometry; LIGO (classical interferometry + quantum noise — boundary); optical frequency combs (boundary D44); atomic-force/optical metrology; OCT clinical imaging.

## 9. Research literature (primary anchors)

Tier-1 primary (candidate set, verified real): Euclid *Optics*/*Catoptrics*; Alhazen *Kitāb al-Manāẓir*; Ptolemy *Optics* Book V; Witelo *Perspectiva*; Kepler *Ad Vitellionem paralipomena* 1604; Descartes *Dioptrique* 1637; Fermat posthumous papers; Newton *Opticks* 1704; Grimaldi *Physico-mathesis* 1665; Huygens *Traité de la lumière* 1690; Young Phil. Trans. papers 1802/1804; Malus 1809 *Mémoires*; Brewster *A Treatise on Optics* 1833; Fresnel memoirs *Mémoires de l'Académie des Sciences* 1816–1827; Fraunhofer papers 1821–23; Airy 1835 *Phil. Trans.* Cambridge; Stokes 1852/1862 *Phil. Trans.*; Kirchhoff/Bunsen spectroscopy papers 1859–60; Fizeau 1851; Foucault speed-of-light papers 1850–67; Michelson 1881/1887; Rayleigh 1879/1881; Abbe 1873 *Archiv für mikroskopische Anatomie*; Fabry–Pérot 1899 *Ann. Chim. Phys.*; Jones 1941/1948 *JOSA*; Mueller 1943 MIT report; Noll 1976 *JOSA*; Hardy 1986 *JOSA A*; EHT Collaboration ApJL 875 (2019); LIGO detection papers (boundary).
Tier-2 texts (candidate set, verified real): Hecht *Optics*; Pedrotti *Introduction to Optics*; Born & Wolf *Principles of Optics*; Saleh & Teich *Fundamentals of Photonics*; Lipson, Lipson & Tannhauser *Optical Physics*; Jenkins & White *Fundamentals of Optics*; Smith *Modern Optical Engineering*; Geary *Introduction to Lens Design*; Kidger *Fundamental Optical Design*; Greivenkamp *Field Guide to Geometrical Optics*; Goodman *Introduction to Fourier Optics*; Linfoot *Fourier Optics*; Mahajan *Optical Imaging and Aberrations*; Malacara *Optical Shop Testing*; Malacara *Optical Testing*; Wyant & Creath *Basic Wavefront Aberration Theory*; Hariharan *Optical Interferometry*; McCluney *Introduction to Radiometry and Photometry*; Nicodemus et al. *Geometrical Considerations and Nomenclature for Reflectance* NBS Monograph 160; Wyszecki & Stiles *Color Science*; Goldstein *Polarized Light*; Chipman, Lam & Young *Polarized Light and Optical Systems*; Wood *Physical Optics*; Sommerfeld *Optics*; Jackson *Classical Electrodynamics* (ch. 10); Stratton *Electromagnetic Theory*; Minnaert *Light and Colour in the Open Air*; Keiser *Optical Fiber Communications*; Snyder & Love *Optical Waveguide Theory*; Agrawal *Fiber-Optic Communication Systems*; Roddier *Adaptive Optics in Astronomy*; Hardy *Adaptive Optics for Astronomical Telescopes* (review); Chandrasekhar *Radiative Transfer* (boundary); Planck 1901 Ann. Phys. (boundary).
Tier-3 institutional: NIST/CODATA constants; CIE colorimetry standards; SPIE proceedings (optics primary venue); OSA/Optica historical publications; IAU resolutions on astronomical constants; BIPM SI brochure (radiometric units).

## 10. Known pitfalls to avoid

- **Catoptrics attribution:** Euclid's *Catoptrics* authorship is uncertain (possibly later); present with caveat.
- **Snell's law priority:** Snell discovered it (~1621) but did not publish; Descartes published the sine-law form in 1637 without crediting Snell (the "law of sines" form differs from Snell's actual statement). Present both accurately.
- **Newton vs Huygens:** Newton's "corpuscular" theory could explain reflection/refraction but he also performed wave-like experiments (rings); Young/Fresnel established wave theory decisively ~1800–1820s, but polarization remained problematic until Fresnel's transverse-wave theory (1820s).
- **Fresnel vs Arago spot:** Arago confirmed Poisson's prediction — often misattributed.
- **Rayleigh criterion:** empirical criterion, not a law; Sparrow's criterion more accurate for equal brightness — present as convention.
- **Abbe vs Rayleigh limits:** Abbe (incoherent imaging, 2NA/λ) vs Rayleigh (1.22λ/D) — different assumptions, different formulas; do not conflate.
- **Speed of light in water:** Newton predicted faster in water; Foucault 1850 measured slower — decisive evidence for wave theory. Often omitted.
- **Laser boundary:** do not let laser physics leak into D14; but classical interferometry, coherence theory, Gaussian beams *introductory* may be needed as tools — flag each.
- **Stokes parameters vs Jones vectors:** Jones calculus requires fully polarized/coherent light; Stokes/Mueller handle partial polarization — choose correctly.
- **Photometry vs radiometry:** never mix lm and W, cd and W/sr; luminous quantities are human-eye-weighted — flag boundary with color science.
- **Blackbody boundary:** Kirchhoff's law and Planck spectrum belong phenomenologically to D14; Planck's derivation and photon statistics → D15/D06.
- **Fiber optics boundary:** geometric optics of fibers → D14; waveguide mode theory full treatment → borderline D12/D14 (BLUEPRINT assigns classical fiber optics to D14); quantum/ amplifier fibers → D15.
- **Radiative transfer:** do not attempt Chandrasekhar theory; state and cite.
- **Holography:** classical recording/reconstruction in D14; quantum holography → D15.
- **Aberration theory depth:** Seidel/primary aberrations + Zernike intro in D14; full wavefront reconstruction algorithms → D42; advanced freeform/metalens → D15/D28.
- **Airy pattern:** requires Bessel functions (D03); state results and cite.
- **Cassegrain confusion:** Cassegrain (1672), Gregorian (1663), Ritchey–Chrétien (1910), Dall–Kirkham (corrector), Schmidt (corrector plate 1930) — dates and types often garbled.
- **Fourier optics history:** Duffieux 1935, Condon 1946, Hopkins 1939 — often credited only to "Fourier optics" generically.
- **Fiber sensors vs telecom:** sensing (strain/temperature via classical propagation) → D14; telecom systems → D43 boundary.

## 11. Completion criteria for this treatise

All 15 parts developed; ≥50k words (target 75k); audit file `audit/PHYS-D14_AUDIT.md` signed off before COMPLETE status. Cross-reference table (Part 11) must cover D10, D11, D12, D15, D20, D24, D28, D31, D37, D40, D42, D44.
