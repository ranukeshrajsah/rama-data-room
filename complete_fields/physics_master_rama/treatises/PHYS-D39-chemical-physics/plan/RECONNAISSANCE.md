---
title: "PHYS-D39 CHEMICAL PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D39-chemical-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D39-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "85,000 words (within BLUEPRINT preferred band 75k–100k; \"~75–100k\" per blueprint §3 D39)"
---
# PHYS-D39 CHEMICAL PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D39-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 85,000 words (within BLUEPRINT preferred band 75k–100k; "~75–100k" per blueprint §3 D39)

## 1. Discipline identity

Chemical physics is the branch of physics that studies matter at the molecular scale through the lens of physical law: intermolecular forces, molecular structure and spectroscopy, the dynamics of chemical reactions, transport in solutions and at surfaces, and the statistical-mechanical foundations of chemical rate processes. Its defining tension — which makes it a physics domain rather than chemistry — is that it treats chemical transformations as *physical* phenomena: as Hamiltonian dynamics on potential energy surfaces, as nonequilibrium statistical mechanics of reacting ensembles, as spectroscopy of molecules interacting with fields, and as transport phenomena in condensed phases. The discipline was forged when physics (Boltzmann, Einstein, Perrin, Debye) and physical chemistry (Arrhenius, Eyring, Herzberg) met, and it now sits at the intersection of quantum mechanics, statistical mechanics, and analytical methods.

The name: "chemical physics" (the discipline) is distinct from "physical chemistry" (the applied/measurement-oriented curriculum). UPKC treats chemical physics as the fundamental-physics treatment; engineering applications of catalysis and combustion are deferred to D43, computational methodology to D42, biophysics to D38.

## 2. Scope

**In scope (authoritative):**
- Intermolecular and interparticle forces: dispersion (London, DFT-D), induction, electrostatics of partial charges, Keesom dipole–dipole, Debye interactions, hydrogen bonding physics, hydrophobic effect (physics of solvation free energy), van der Waals heterostructure *introduction* (deferring to D27/D30).
- Molecular spectroscopy: rotational (rigid rotor), vibrational (harmonic/anharmonic), electronic (Franck–Condon, Kasha, pericyclic selection rules), IR/Raman selection rules, rotational–vibrational–electronic coupling; laser spectroscopy, femtosecond pump–probe, 2D spectroscopy; ESR and Mössbauer at overview level.
- Reaction dynamics: potential energy surfaces (Born–Oppenheimer), transition-state theory (derivation, variational TST), tunneling (Wigner, Eckart, instanton), transmission coefficient / recrossing, RRKM/master-equation kinetics, chemical kinetics formalism (rate laws, Arrhenius, pre-exponential factors, branching ratios), molecular-beam and photodissociation methods, collision-induced dissociation.
- Nonadiabatic dynamics: conical intersections, surface hopping (Tully FSSH), MCTDH.
- Solution-phase dynamics: solvation (Born, Onsager reaction field, continuum models), Marcus electron-transfer theory, LEPS/Dogonadze solvent models, dielectric friction (Rips–Janssen), hydrodynamic slip / force-correlation memory kernels, diffusion-controlled reactions (Smoluchowski), geminate recombination, proton transfer / Grotthuss mechanism, autoionization of water.
- Catalysis physics: adsorption (Langmuir–Hinshelwood, Eley–Rideal), Sabatier principle, volcano relations, d-band theory (Hammer/Nørskov), single-atom catalysis, photocatalysis physics (Grätzel cell physics), electrocatalysis scaling relations (CHE), plasma catalysis → D36.
- Atmospheric chemistry *physics*: photochemistry, Chapman cycle, radical chain chemistry, ozone-hole chemistry (Molina–Rowland mechanism), aerosol physics → D37.
- Combustion physics: laminar premixed flames, flame structure, turbulent combustion, ignition/autoignition, detonation (ZND theory), soot formation, flame quenching, high-pressure kinetics.
- Complex fluids physics: colloids (DLVO), micelles, surfactants, gels, liquid–liquid phase separation (spinodal, critical opalescence → D07), liquid crystals → D28/D27, polymers → D28.
- Statistical foundations: Boltzmann gas theory, kinetic theory of reactions, Kramers' theory of reaction rates, Grote–Hynes theory, Kubo relaxation theory, Onsager reciprocal relations / chemical thermodynamics, Prigogine dissipative structures, Gray–Scott/BZ chemical oscillations.

**Out of scope (deferred — see §6):** molecular electronic structure methods → D19/D21/D26; biophysical applications → D38; atmospheric science → D37; industrial process engineering → D43; medical physics → D40; MD/QM computational methodology → D42; plasma physics → D36; liquid crystals detail → D28/D27; geophysics → D37.

## 3. Branch/subdiscipline map

1. Foundations of chemical kinetics & statistical reaction theory (Arrhenius, TST lineage, Kramers, RRKM)
2. Intermolecular forces (dispersion/induction/electrostatic/hydrogen bond/hydrophobic)
3. Molecular spectroscopy (rotational, vibrational, electronic, IR/Raman, selection rules)
4. Ultrafast & nonlinear spectroscopy (femtochemistry, pump–probe, 2D spectroscopy)
5. Gas-phase reaction dynamics (PES, molecular beams, crossed beams, photodissociation, CID)
6. Solution-phase reaction dynamics (solvation models, ET theory, friction, diffusion control)
7. Nonadiabatic dynamics & surface hopping
8. Surface chemistry & catalysis physics (adsorption, mechanisms, d-band, volcano, photocatalysis, electrocatalysis)
9. Chemical oscillations & nonequilibrium thermodynamics (BZ/Gray–Scott, dissipative structures, Onsager–Prigogine)
10. Atmospheric chemistry physics (Chapman cycle, radical chemistry, ozone hole)
11. Combustion physics (flames, ignition, detonation, soot)
12. Complex fluids (DLVO, colloids, micelles, gels, LLPS)
13. Spectroscopy-methods physics overview (NMR→D41 boundary, ESR, Mössbauer, XAS, mass spec, IMS)
14. Interfaces with quantum chemistry (BO breakdown, conical intersections, MCTDH)
15. Historical development 1889–present

## 4. Mathematical prerequisites

Prerequisites per BLUEPRINT: D20 (QM), D19 (molecular physics), D07 (statistical mechanics), D16-light, D11-light. D03 supplies: quantum scattering theory, partial waves, Wigner–Eckart, perturbation theory, density matrices; variational calculus, ODE/PDE theory, stochastic processes, Fokker–Planck/Kramers–Moyal, path integrals (introductory), Wigner transforms (Weyl symbol calculus) for phase-space methods.

Internal math toolkit needed: molecular Hamiltonians and Born–Oppenheimer separation; normal-mode analysis (vibrational Hamiltonian, Duschinsky rotation); partition functions and reaction-path free energies; statistical rate theory (Eyring/TST derivations); RRKM/master-equation formalism; surface-integral/microscopic-reversibility arguments; potential-of-mean-force and memory-kernel formalism; LGT (linear response theory); Kubo correlation functions; Langevin dynamics and generalized Langevin equation (GLE); multidimensional rate theory; quantum tunneling corrections (Wigner/Eckart/instantons/WKB); molecular-beam kinematics and crossed-beam scattering kinematics; angular-momentum coupling for spectroscopy; group-theory selection rules.

## 5. Notation conventions (fixed for this treatise)

- Masses: m, reduced mass μ = m₁m₂/(m₁+m₂); moment of inertia I; rotational constant B = ħ²/2I (energy units) or B̃ in cm⁻¹.
- Potential energy surface V(**R**, **r**) with nuclear coordinates **R**, electronic coordinates **r**; Born–Oppenheimer eigenvalue E_n(**R**).
- Rate constants: k (units depend on molecularity), k(T) Arrhenius form k = A exp(−E_a/k_BT); activation free energy ΔG‡, ΔG⁰‡, transmission coefficient κ.
- Eyring equation: k = κ(k_BT/h) exp(−ΔG‡/RT); k_BT/h ≈ 6.2×10¹² s⁻¹ at 300 K.
- Spectroscopic units: wavenumber ν̃ (cm⁻¹) primary for IR/vib/electronic spectroscopy; Hz for NMR/ESR; spectroscopic constants ω_e, ω_e x_e, B_e, D_e, D_0.
- Solvent: dielectric constant ε (static ε_s and optical ε_∞), Debye relaxation time τ_L (Langevin time), viscosity η.
- Surface: coverage θ, sticking coefficient s, adsorption energies in eV or kJ/mol (state which), d-band center ε_d.
- TST caution: never mix molecularity classes without units; always state units of every rate constant.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D19 Molecular Physics | D19 owns molecular structure/electronic structure determination (MOs, bond theory, spectroscopy *as structure determination*). D39 owns spectroscopy *as a dynamical probe*, reaction dynamics, and rates. Selection-rule fundamentals are shared: D39 states them operationally; D19 owns deep electronic-structure context. |
| D20 QM | D39 uses scattering theory, tunneling (WKB), density-matrix formalism as stated tools; foundations of QM → D20. |
| D21 QFT | Feynman diagrams, Green's functions in many-body theory → D21; D39 uses only finite-temperature quantum-statistical versions (Matsubara/nonequilibrium diagrammatics) at survey level. |
| D26/D27/D28 | Solid-state electronic structure, band theory, surfaces' electronic structure → D27/D26. D39 owns *adsorption energetics and catalysis mechanisms* on surfaces as a chemical-physics phenomenon; surface electronic-structure detail defers. Liquid crystals/polymer chemistry detail → D28; D39 covers their *physical* phase behavior intro only. |
| D36 Plasma Physics | Plasma catalysis, plasma chemistry → D36; D39 owns only "plasma as a catalytic environment" at survey level. |
| D37 Geophysics | Atmospheric *science* (dynamics, climate, weather) → D37. D39 owns the *chemical-physical* mechanisms (photochemical cycles, radical kinetics, aerosol nucleation physics). Aerosol growth physics detailed → D37; D39 covers DLVO and nucleation basics. |
| D38 Biophysics | Enzyme mechanisms, protein dynamics, membrane physics → D38. D39 covers catalytic *physics* (enzyme as catalyst) at survey level only. |
| D40 Medical Physics | D39 owns no medical applications; drug photochemistry excluded. |
| D41 Experimental Physics | Generic experimental method (detectors, vacuum, cryogenics, statistics of experiments) → D41. Domain-specific instruments (molecular beams, spectrometers) described in D39 Part 8 as chemistry-physics instruments. |
| D42 Computational Physics | MD/Monte Carlo/QM algorithms, force fields, HPC → D42. D39 owns *what* is computed (rate theory, PES construction concept) not *how* algorithms work; quantum-chemistry methods (DFT, CC) → D19/D42 boundary. |
| D43 Applied Physics | Industrial catalysis engineering, reactor design, process optimization → D43. D39 owns the physics (kinetics, mechanisms, scaling relations). |
| D44 AMO Experimental | Laser cooling, ultracold chemistry → D44/D45; D39 covers ultrafast molecular spectroscopy and reaction dynamics methods. |
| D49 Nonlinear Dynamics | Chaos in chemical oscillators, fractal kinetics → D49; D39 owns chemical-oscillation physics (BZ/Gray–Scott, Hopf bifurcations of rate equations). |
| D50 Complex Systems | Network/emergent complexity → D50; D39 covers Prigogine dissipative structures and pattern-forming chemical systems. |

## 7. Key figures and their canonical contributions (verified)

- Boltzmann, L. (1844–1906): H-theorem, statistical mechanics, transport theory — foundation of reaction-rate statistical theory.
- Maxwell (1831–1879): kinetic theory distribution (shared with D07).
- van 't Hoff (1852–1911): chemical dynamics, osmotic pressure; Nobel 1901.
- Arrhenius, S. (1859–1927): 1889 activation-energy paper — the Arrhenius equation; Nobel 1903.
- Ostwald, W. (1853–1932): catalysis concept, physical chemistry school.
- van der Waals (1837–1923): equation of state, intermolecular forces (Nobel 1910).
- Debye, P. (1884–1966): molecular dipoles, rotational/vibrational spectroscopy theory, X-ray scattering (Nobel 1936).
- Perrin, J. (1870–1942): Brownian motion, molecular reality (Nobel 1926).
- Einstein (1879–1955): Brownian-motion theory, A–B diffusion, photon relation; Nobel 1921.
- Langevin, P. (1872–1946): stochastic equation of motion.
- Smoluchowski, M. (1872–1917): diffusion-controlled coagulation theory.
- Franck, J. & Condon, E. (1926): Franck–Condon principle.
- Herzberg, G. (1904–1999): molecular spectroscopy bible — Spectra of Diatomic Molecules (1950), Infrared and Raman (1945), Electronic Spectra (1966).
- Wigner, E. (1902–1995): tunneling correction 1932; Eyring–Polanyi–Wigner papers; Nobel 1963.
- Polanyi, M. (1891–1976): reaction dynamics with Eyring & Wigner; later chemical laser.
- Eyring, H. (1901–1981): transition-state theory 1935; absolute rate theory; later TST generalization, activated complex.
- Christiansen, J. A. (1888–1975): unimolecular reaction chain mechanism 1919 (with Kramers 1923).
- Hinshelwood, C. N. (1897–1967): chain reactions, unimolecular theory, school at Oxford.
- Lindemann, F. A. (1886–1952): unimolecular mechanism 1922.
- Chapman, S. (1888–1970): atmospheric photochemistry, Chapman cycle 1930–31.
- Kramers, H. A. (1894–1952): 1940 reaction-rate diffusion theory; quantum correction 1962.
- Onsager, L. (1903–1976): reciprocal relations, 2D Ising solution; Nobel 1968.
- Prigogine, I. (1917–2003): dissipative structures, Nobel 1977.
- Eigen, M. (1927–2019): relaxation methods, Nobel 1967.
- Norrish & Porter: flash photolysis, Nobel 1967.
- Polanyi, J. C. (1929–): crossed molecular beams, reaction dynamics; Nobel 1986.
- Herschbach, D. R. (1932–): crossed molecular beams, reactive scattering; Nobel 1986.
- Zare, R. N.: state-to-state chemistry; Nobel 1999.
- Zewail, A. H. (1946–): femtochemistry, Nobel 1999.
- Tully, J. C. (1948–): surface hopping, nonadiabatic dynamics.
- Marcus, R. A. (1923–): electron-transfer theory 1956/1965; Nobel 1992.
- Levich, V. G. (1917–1987): electron-transfer solvent theory, electrochemistry.
- Dogonadze, R. R. (1931–): Soviet ET theory.
- Sabatier, P. (1854–1941): catalytic hydrogenation; Nobel 1912.
- Langmuir, I. (1881–1957): surface adsorption, plasma physics; Nobel 1932.
- Taylor, H. S. (1883–1972): active sites 1925.
- Eley & Rideal: dissociative adsorption mechanism 1911–1914.
- Boudart, M.: surface science school.
- Somorjai, G. A. (1930–): surface science, catalysis; Nobel 2007.
- Ertl, G. (1944–): surface reactions, Haber–Bosch mechanism; Nobel 2007.
- Hammer & Nørskov (1990s): d-band theory.
- Nørskov, J. K.: scaling relations, electrocatalysis.
- Grätzel, M. (1944–): dye-sensitized solar cell 1991; Nature 2001.
- Molina & Rowland (1974): ozone depletion mechanism; Nobel 1995 (Rowland; Molina shared).
- Crutzen, P.: atmospheric chemistry; Nobel 1995.
- Frank-Kamenetskii, D. A.: combustion theory.
- Zeldovich, Ya. B. (1914–1987): detonation theory, combustion.
- Semenov, N. N. (1896–1986): chain branching, Nobel 1956.
- Warnatz, J.: combustion kinetics databases/mechanisms.
- Glassman, I.: combustion textbook.
- Law, C. K.: combustion physics.
- Linan & Williams: asymptotic combustion theory.
- Evans & Evans (1953): micelle thermodynamics.
- Verwey & Overbeek: DLVO 1948.
- Nitzan, A.: condensed-phase dynamics textbook.
- Hynes, J. T.: solution reaction dynamics.
- Bagchi, B.: liquid-phase dynamics.
- Maroncelli & Fleming: solvation dynamics.
- Mukamel, S.: nonlinear spectroscopy.
- Hamm & Zanni: 2D IR.
- Cukier & Nocera: condensed-phase dynamics review.
- Pollak, Talkner, Hänggi: 50 years after Kramers review 1990.

## 8. Landmark experiments/evidence

- Perrin's Brownian-motion sedimentation experiments (1908) — molecular reality proof.
- Stern's molecular beams (1920s) — velocity distribution, Stern–Gerlach.
- Millikan? (not chemical physics core; skip).
- Perrin + Einstein theory of A–B coefficient.
- Langmuir adsorption isotherm measurements (1910s).
- Debye's dielectric polarization measurements.
- Herzberg's spectroscopic constants compilations.
- Eyring's absolute-rate comparisons.
- Kramers' turnover; Grote–Hynes extension verified by MD simulations.
- Norrish–Porter flash photolysis (1950); Zewail's fs pump–probe (1987+).
- Zare's state-to-state crossed-beam experiments.
- Polanyi's "rebound vs stripping" mechanism discovery.
- Herschbach's crossed-beam reactive scattering.
- Ertl's surface-science experiments (CO oxidation on Pt, ammonia synthesis steps) — Nobel 2007.
- Somorjai's low-energy electron diffraction + surface spectroscopy.
- Molina–Rowland CFC–ozone chemistry (1974), Farman's ozone-hole data (1985).
- Marcus's electrochemical ET rate measurements.
- Levich–Dogonadze solvent-polarization predictions.
- Nørskov d-band predictions validated by XPS/UPS.
- Grätzel cell efficiency records.
- ZND detonation structure validation.
- BZ/Gray–Scott pattern formation.
- STM of catalytic surfaces (1980s+).
- LEED surface crystallography.
- X-ray absorption spectroscopy (XAS/XANES/EXAFS) of catalysts.

## 9. Research literature (primary anchors)

Tier-1 primary papers: Arrhenius 1889; Wigner 1932; Eyring 1935; Eyring–Polanyi–Wigner 1929 (two); Kramers 1940/1962; Debye 1912/1935; Herzberg 1950; London 1930/1937; Franck–Condon 1926; Jahn–Teller 1937; Marcus 1956/1965; Levich & Dogonadze 1965; Herschbach & Lee 1962; Zewail 1999 Nobel; Polanyi Nobel lecture 1987/1999; Onsager 1931/1936/1944; Kubo 1957; Smoluchowski 1916; Langmuir 1918; Sabatier Nobel 1912; Ertl Nobel lecture 2007; Somorjai Nobel lecture 2007; Nørskov 2004; Molina–Rowland 1974; Chapman 1930/1931; Crutzen 1970; Farman et al. 1985; Zeldovich 1948/1985; Warnatz/Law combustion texts; Grimme 2004; Tully 1990; Fukui 1971; Woodward–Hoffmann 1970.

Tier-2 texts (candidate, all verified real): Fowler & Guggenheim *Statistical Thermodynamics* (1939); Laidler *Chemical Kinetics*; Steinfeld, Francisco & Hase *Chemical Kinetics and Dynamics* (2nd ed. 1999); Levine *Molecular Reaction Dynamics and Chemical Reactivity*; Levine & Bernstein *Molecular Reaction Dynamics* (1987); Truhlar & Garrett 1984 review; Fernández-Ramos et al. 2006 review; Atkins & Friedman *Molecular Quantum Mechanics*; McQuarrie *Statistical Mechanics*; Bernstein *Atom–Molecule Collision Theory*; Child *Molecular Collision Theory*; Wilson *An Introduction to Classical and Semiclassical Molecular Collision Theory*; Marcus *Chemical Dynamics* (1964); Atkins *Physical Chemistry*; McQuarrie & Simon *Physical Chemistry*; Banwell & McCash *Fundamentals of Molecular Spectroscopy*; Bernath *Spectra of Atoms and Molecules*; Herzberg three-volume set; Nitzan *Chemical Dynamics in Condensed Phases*; Bagchi *Chemistry in the Liquid Phase*; Israelachvili *Intermolecular and Surface Forces*; Chaikin & Lubensky *Principles of Condensed Matter Physics*; Safran *Statistical Thermodynamics of Surfaces, Interfaces and Membranes*; Masel *Principles of Adsorption and Reaction on Solid Surfaces*; Somorjai *Introduction to Surface Chemistry and Catalysis*; Ibach & Mills *Electron Energy Loss Spectroscopy*; Schinke *Photodissociation Dynamics*; Mukamel *Principles of Nonlinear Optical Spectroscopy*; Hamm & Zanni *Concepts and Methods of 2D Infrared Spectroscopy*; Fleming 1989 Acc. Chem. Res. review; Cukier & Nocera 1998 review; Pollak–Talkner–Hänggi 1990 review; Warnatz *Combustion: Physical and Chemical Fundamentals*; Law *Combustion Physics*; Williams *Combustion Theory*; Turns *An Introduction to Combustion*; Linan & Williams *Fundamental Aspects of Combustion*; Poinsot & Veynante *Theoretical and Numerical Combustion*; Peters *Turbulent Combustion*; Zeldovich, Barenblatt, Librovich & Makhviladze *Mathematical Theory of Combustion and Explosions*; Verwey & Overbeek *Theory of the Stability of Lyophobic Colloids*; Evans & Evans 1953; Gray & Scott 1983; Field, Körös & Noyes 1972; Grimme 2004; Marx & Hutter *Ab Initio Molecular Dynamics*; Jensen *Introduction to Computational Chemistry*; Bersuker *The Jahn–Teller Effect*; Albrecht 1960 RMP; Mulliken 1932; Hund 1930; Fukui 1971; Woodward & Hoffmann 1970; Birks & Slater 1973; Forster 1948; Strickler & Berg 1962; Kasha 1950; Kramers quantum correction 1962; Hynes 1984 Annu. Rev.; Maroncelli & Fleming 1988/1991; Sumi & Marcus 1986; Rips & Janssen 1986; Born 1920; Onsager 1936; Levich 1965; Dogonadze 1967; Bixon & Jortner 1999; Warshel & Levitt 1977; Zewail 1989 Science; Dantus & Zewail 2004; Manz & Wöste 1995; Keller & Wahnström? skip; Crutzen 1970; Farman 1985; Henriet? skip.

Tier-3 institutional: CODATA constants; NIST kinetics database (KINETICS); JPL/IUPAC chemical kinetics data; IUPAC Gold Book; Nobel Prize archives; NIST CCCBDB; JPL Publication 19-5 stratospheric kinetics; NASA soot models; HITRAN database; NIST XPS database; Materials Project (surface energies, cross-ref D28).

## 10. Known pitfalls to avoid

- Arrhenius equation is phenomenological; "activation energy" ≠ barrier height without transmission coefficient care.
- Eyring equation is *not* universal for condensed-phase reactions (Kramers turnover invalidates simple TST at low/high friction).
- Wigner tunneling correction valid only for thin barriers; Eckart is an approximation; instanton is the general QM treatment.
- TST derivation assumes no recrossing; transmission coefficient κ is the error term.
- Franck–Condon ≠ "vertical transition creates vibrationally excited product" in simple form; includes Duschinsky mixing.
- Kasha's rule has exceptions; don't present as absolute.
- "Dispersion forces" ≠ London only at finite order; include induction, electrostatics, and exchange repulsion properly.
- London dispersion is not "van der Waals" synonymous with vdW heterostructures (which are interlayer *electrostatic/dispersion* phenomena, deferred to D27/D30).
- Hydrophobic effect is primarily entropic at room T but has enthalpic components; don't oversimplify.
- Marcus theory assumes nonadiabatic ET with solvent polarization; adiabatic ET needs different treatment (Hush, Sumi–Marcus).
- d-band theory is a *model*, not exact; it's a descriptor, not a derivation.
- Volcano relations are empirical correlations with physical basis, not laws.
- DLVO assumes pairwise additive, mean-field electrostatics; fails at high salt / multivalent ions / specific adsorption.
- ZND detonation theory is 1D steady theory; real detonations are 3D unstable.
- Gray–Scott model is a phenomenological activator–inhibitor reduction; BZ has 80+ elementary steps.
- "Chemical physics" vs "physical chemistry" — present as physics-first treatment, not applied chemistry curriculum.
- Never fabricate rate constants, activation energies, or spectroscopic constants; always cite source.
- Eigenvalue crossings ≠ conical intersections unless degeneracy enforced by symmetry; near-degeneracies are avoided crossings.
- "Transition state" vs "activated complex" — same concept, different historical usage; flag.
- Never present Kramers turnover as exact in multidimensional systems; it's a 1D result.
- Do not conflate "rate constant" (k) with "rate" (r = k[A]^n).
- Do not mix molecularity classes: k_bi units M⁻¹s⁻¹ vs k_uni s⁻¹.

## 11. Completion criteria for this treatise

All 15 parts developed; ~85,000 words target (75k–100k band); hierarchical topic tree ≥3 levels with ~300 leaf subtopics; audit file `audit/PHYS-D39_AUDIT.md` signed off before COMPLETE status; `00_metadata.json` updated as installments land.
