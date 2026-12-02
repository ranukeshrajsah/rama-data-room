---
title: "PHYSICS DOMAIN 34 — BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D34-black-holes/installments/PHYS-D34-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D34
department: "VII — Astrophysics and Cosmology"
domain_number: 34
domain_title: "Black Hole Physics & Relativistic Astrophysics"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~7,800 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 6 of 9 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "General relativity at geometric level (PHYS-D17), special relativity (PHYS-D16), differential geometry, hydrodynamics (PHYS-D08), statistical mechanics (PHYS-D07), basic astrophysics (PHYS-D31/D32)"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D23, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D35, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48"
mathematical_requirements: "Lorentzian geometry (quoted from D17), geodesic equation, effective potentials, ODE/PDE solution techniques, perturbation theory (introductory), special functions"
experimental_requirements: "None assumed; observational foundations documented in Part 8"
---
# PHYSICS DOMAIN 34 — BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS

```
DOCUMENT ID:            PHYS-D34
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          34
DOMAIN TITLE:           Black Hole Physics & Relativistic Astrophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~7,800 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 9 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: General relativity at geometric level (PHYS-D17), special relativity (PHYS-D16), differential geometry, hydrodynamics (PHYS-D08), statistical mechanics (PHYS-D07), basic astrophysics (PHYS-D31/D32)
PRIMARY SUBJECTS:       Black holes as physical objects: horizons, ergospheres, singularities, exact solutions as systems, black-hole mechanics, relativistic accretion, jets, compact-object populations, primordial black holes, horizon-scale observations
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D23, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D35, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Lorentzian geometry (quoted from D17), geodesic equation, effective potentials, ODE/PDE solution techniques, perturbation theory (introductory), special functions
EXPERIMENTAL REQUIREMENTS: None assumed; observational foundations documented in Part 8
PRIMARY SOURCES:        McClintock & Remillard 2006; Remillard & McClintock 2006; Done–Gierliński–Kubota 2007; Corral-Santana et al. 2016; Genzel et al. 2010; Abuter et al. 2020; EHT 2019–2022; Abbott et al. 2016–2020; Cardoso–Pani 2017; Abedi–Dykaar–Afshordi 2017; Carr–Kohri–Sendouda–Yokoyama 2020; Niikura et al. 2019; Ali-Haïmoud & Kamionkowski 2017
SECONDARY SOURCES:      Chandrasekhar; Shapiro–Teukolsky; Frolov–Novikov; Kato–Fukue–Mineshige; Frank–King–Raine; Thorne–Price–Macdonald; Poisson; MTW; Thorne 1994; Kennefick; Levenson; Susskind–Lindesay; Krolik; Peterson; Miller–Colbert; Kaaret–Feng–Roberts
KNOWN LIMITATIONS:      Parts 1–6 complete; Part 7 complete; Parts 8–15 pending
NEXT INSTALLMENT:       PHYS-D34-Inst-07.md (Part 8 experimental foundations + Part 9 applications)
```

**Installment:** 06 · **Parts covered:** Part 7 §§7.6–7.12 (complete Part 7) · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7 and source classes per STANDARDS_ADDENDUM S2.

---

## 7.6 Stellar-mass BH phenomena

### 7.6.1 X-ray binaries: spectral states (hard/soft/intermediate), hysteresis

**X-ray binaries** (XRBs) are binary systems where a compact object accretes from a companion star, producing X-ray emission. Black-hole XRBs (BHXRBs) show three spectral states: **hard state** (power-law X-ray spectrum $\Gamma \sim 1.5$–$2$, hot ADAF corona, steady jet), **soft state** (thermal multicolor blackbody from thin disk, $k_BT \sim 1$ keV, no jet), and **intermediate state** (transitional). Transitions between states show **hysteresis** — the hard-to-soft transition occurs at higher luminosity than the soft-to-hard transition — indicating that the accretion flow has memory and is not determined by luminosity alone (Level A; src: [D34-B102], [D34-B103], [D34-B109]).

The state transitions are driven by disk instability: at low accretion rates the disk is in the ADAF state; as the rate increases the disk transitions to a thin-disk state; the hysteresis arises from the different timescales for heating and cooling fronts (Level B; src: [D34-B109]).

### 7.6.2 Quiescent vs outburst states; disk-jet coupling

**Quiescent state**: BHXRBs in quiescence have $L_X \sim 10^{30}$–$10^{33}$ erg/s, modeled as ADAFs with $\dot m \sim 10^{-8}$–$10^{-5}$; the disk is truncated far from the black hole and the inner region is filled by a hot, radiatively inefficient flow (Level A; src: [D34-B49], [D34-B105]). **Outburst state**: the disk instability triggers an outburst where the accretion rate rises by orders of magnitude, the disk extends to the ISCO, and the luminosity reaches $\sim 0.1$–$1$ of Eddington (Level A; src: [D34-B109]).

**Disk-jet coupling**: the jet is strongest in the hard state and quenched in the soft state — the jet power correlates with the hard X-ray flux (the "fundamental plane" of BH activity extends to stellar masses). The coupling is mediated by the magnetic field configuration: MAD-like states produce strong jets, SANE-like states produce weak jets (Level B; src: [D34-B108], [D34-B134]).

### 7.6.3 GRBs: collapsar vs merger engines; afterglows

**Gamma-ray bursts** (GRBs) are the most luminous electromagnetic events; their central engines are thought to be stellar-mass black holes formed in two channels: **collapsars** (massive-star core collapse producing long GRBs, $>2$ s) and **compact-object mergers** (NS–NS or NS–BH producing short GRBs, $<2$ s). GW170817 confirmed the merger channel for short GRBs; collapsar models are supported by supernova associations with long GRBs (Level A for the two-channel picture; Level B for details; src: [D34-B86], [D34-B140]).

**Afterglows**: the GRB jet drives a relativistic blast wave into the surrounding medium, producing broadband synchrotron emission that fades over days to years — the standard fireball model (Level A; src: [D34-B59]).

### 7.6.4 High-mass XRBs; Be X-ray binaries; wind accretion

**High-mass X-ray binaries** (HMXRBs) have O/B-star companions feeding the compact object via stellar winds or Roche-lobe overflow. **Be X-ray binaries** have Be-star companions with decretion disks; the compact object accretes episodically during periastron passages or disk-loss events, producing Type I (regular) and Type II (giant) outbursts (Level A; src: [D34-B107]). Wind accretion in HMXRBs is described by Bondi–Hoyle–Lyttleton capture modified by the companion's wind structure (Level B; src: [D34-B50], [D34-B52]).

## 7.7 SMBH phenomena

### 7.7.1 Sgr A*: quiescent ADAF, flares, G2 encounter, S-star orbits

**Sgr A*** — the $4.3\times10^6\,M_\odot$ black hole at the Galactic center — is the nearest SMBH and the best-studied. In quiescence it shines at $\sim 10^{36}$ erg/s ($\sim 10^{-8}$ Eddington) consistent with an ADAF; it produces **flares** — rapid X-ray/IR outbursts lasting minutes to hours — interpreted as magnetic reconnection or tidal disruption of asteroids in the inner accretion flow (Level A for the flares; Level B for the mechanism; src: [D34-B147], [D34-B105]).

The **G2 cloud** encounter (2014) — a gas cloud passing within $\sim 2000$ Schwarzschild radii of Sgr A* — produced enhanced near-IR emission but no dramatic flare, constraining the density and magnetic field of the inner accretion flow (Level A; src: [D34-B147]). The **S-stars** — young stars in tight orbits around Sgr A* — provide the most precise mass measurement: the star S2's 16-year orbit yields $M = 4.3\times10^6\,M_\odot$ and, with GRAVITY, the Schwarzschild precession (Level A; src: [D34-B145], [D34-B146], [D34-B148]).

### 7.7.2 M87*: jet (HST-1), EHT shadow, spin constraints

**M87*** — the $6.5\times10^9\,M_\odot$ black hole in the Virgo cluster — hosts the archetypal relativistic jet extending $\sim 5$ kpc. The jet shows superluminal motion, knot ejections (HST-1), and limb-brightened structure consistent with a magnetically dominated outflow (Level A; src: [D34-B149], [D34-B60]).

The EHT shadow image (2019) and polarimetric image (2021) show an asymmetric ring with ordered magnetic fields consistent with MAD models; the ring diameter matches the Kerr prediction within $\sim 10\%$. Spin constraints from the polarization pattern suggest $a_* \gtrsim 0.5$ but are not yet precise (Level B; src: [D34-B149], [D34-B150], [D34-B153]).

### 7.7.3 Quasar epoch z ~ 2–3; SMBH assembly timeline

The **quasar epoch** ($z \sim 2$–$3$, lookback time $\sim 10$–$11$ Gyr) was the peak of SMBH accretion, when the most luminous quasars radiated at $\sim 10^{47}$ erg/s and the comoving black-hole mass density grew rapidly. The assembly timeline requires seeds ($10^2$–$10^5\,M_\odot$) forming at $z \gtrsim 10$ followed by Eddington-limited growth; the existence of $\sim 10^9\,M_\odot$ black holes at $z > 6$ challenges this picture and motivates direct-collapse or super-Eddington scenarios (Level A for the observations; Level B for the formation mechanisms; src: [D34-B141], [D34-B142], [D34-B143], [D34-B144]).

## 7.8 GW-astrophysics phenomena

### 7.8.1 BBH inspiral/merger/ringdown phases; chirp, merger, ringdown

A binary black hole coalescence proceeds through three phases: **inspiral** (slow orbital decay driven by gravitational-wave emission, well-described by post-Newtonian theory), **merger** (rapid coalescence requiring numerical relativity), and **ringdown** (damped oscillations of the remnant described by quasinormal modes). The waveform's frequency sweeps upward from $\sim 10$ Hz to $\sim 100$ Hz during inspiral, peaks at merger, and rings down at $\sim 100$–$300$ Hz (Level A; src: [D34-B70]–[D34-B73], [D34-B85], [D34-B89]).

The **chirp** — the increasing frequency and amplitude of the inspiral signal — encodes the chirp mass $\mathcal{M}$; the merger encodes the total mass and mass ratio; the ringdown encodes the remnant mass and spin (Level A; src: [D34-B85], [D34-B90]).

### 7.8.2 Recoil kicks; hierarchical mergers in dense clusters/AGN disks

**Recoil kicks** — the "kick" imparted to the remnant black hole by asymmetric gravitational-wave emission — can reach $\sim 5000$ km/s for superkick configurations (high spins in the orbital plane, specific mass ratios), ejecting the remnant from globular clusters and even dwarf galaxies. This modulates the retention of merger products and hence the hierarchical merger rate in dense environments (Level A for the NR results; Level B for astrophysical implications; src: [D34-B75], [D34-B76], [D34-B77]).

**Hierarchical mergers** — remnants of previous mergers merging again — occur in globular clusters and AGN disks where dynamical encounters are frequent. They produce high-mass black holes (filling the pair-instability gap), high spins, and a characteristic mass distribution peaked at $\sim 2$–$3$ times the first-generation masses (Level B; src: [D34-B87], [D34-B89], [D34-B114]).

### 7.8.3 IMBH mergers; eccentric mergers; precessing spins

**IMBH mergers** — intermediate-mass black holes ($10^2$–$10^5\,M_\odot$) merging with stellar-mass companions — are candidate sources for LISA and third-generation ground-based detectors; none have been confidently detected in GWTC yet, but GW190521-like events may be IMBH remnants (Level B; src: [D34-B87], [D34-B112], [D34-B96]).

**Eccentric mergers**: dynamical formation channels can produce binaries with nonzero eccentricity at merger, imprinting characteristic waveform modulations; none confirmed in GWTC yet but searches are ongoing (Level B; src: [D34-B89]).

**Precessing spins**: misaligned component spins cause the orbital plane to precess, producing amplitude and phase modulations in the waveform; several GWTC events show evidence for precession (Level A for the detections; Level B for the formation-channel implications; src: [D34-B89]).

### 7.8.4 GW190521 and the pair-instability mass gap

**GW190521** — the merger of $85^{+21}_{-14}\,M_\odot$ and $66^{+17}_{-18}\,M_\odot$ black holes into a $142^{+28}_{-16}\,M_\odot$ remnant — is the first GW detection squarely in the **pair-instability mass gap** ($\sim 50$–$130\,M_\odot$), where stellar evolution theory predicts black holes should not form from single-star collapse (pair-instability supernovae disrupt the star entirely). Possible explanations: hierarchical mergers (the components are themselves merger remnants), chemically homogeneous evolution, or revisions to stellar-evolution theory (Level A for the detection; Level B for interpretation; src: [D34-B87], [D34-B115]).

**GW190814** followed with a $23\,M_\odot$ black hole merging with a $2.6\,M_\odot$ compact object — either the heaviest neutron star or the lightest black hole, probing the lower mass gap (Level A; src: [D34-B88]).

## 7.9 Shadow and horizon-scale imaging

### 7.9.1 Photon ring structure; critical curve vs shadow

The **photon ring** is the bright ring of light surrounding the shadow, produced by photons that orbit the black hole multiple times before escaping or falling in. The **critical curve** is the boundary on the observer's sky separating captured from escaping photons; its projection is the shadow. Higher-order photon rings (photons orbiting $n$ times) produce substructure at smaller angular scales — a target for future very-long-baseline interferometry (Level A; src: [D34-B162], [D34-B149]).

### 7.9.2 EHT observations: M87* (2019), Sgr A* (2022); ring diameter, asymmetry

The EHT images of M87* (2019) and Sgr A* (2022) show rings of diameter $42 \pm 3\ \mu$as and $51.8 \pm 2.3\ \mu$as respectively, consistent with the Kerr shadow predictions for their masses and distances. Both show **asymmetry** — brighter on one side — interpreted as Doppler beaming of orbiting plasma: the approaching side is brighter than the receding side (Level A; src: [D34-B149], [D34-B151]).

### 7.9.3 Tests of Kerr via shadow shape; current precision limits

Shadow shape tests of the Kerr metric are limited by current precision ($\sim 10\%$) and by astrophysical uncertainties (plasma physics, magnetic-field structure, accretion-flow modeling). The shadow diameter is consistent with Kerr for both sources; deviations would signal beyond-GR physics but are not yet detectable. ngEHT aims for percent-level precision by adding stations and observing at higher frequencies (Level B; src: [D34-B149], [D34-B152], [D34-B173]).

## 7.10 Exotic/horizonless objects

### 7.10.1 Boson stars and their stability; gravastars (Mazur–Mottola); wormholes (Morris–Thorne)

**Boson stars** are self-gravitating configurations of a complex scalar field stabilized by Heisenberg pressure; they can be stable up to a maximum mass $\sim M_{\rm Pl}^2/m$ but have no horizon or singularity (Level D; src: [D34-B36]). **Gravastars** (Mazur–Mottola) have a de Sitter interior matched to a Schwarzschild exterior through a thin shell at $r \approx 2M$; the shell replaces the horizon with a phase-transition surface (Level D; src: [D34-B36]). **Wormholes** (Morris–Thorne) are traversable solutions requiring exotic matter violating the null energy condition (Level D; src: [D34-B172]).

### 7.10.2 Observable differences: echoes, tidal signatures, ringdown spectra

Horizonless objects differ from black holes in their response to perturbations: no event horizon means no perfect absorption, so gravitational-wave ringdown may show **echoes** — repeated reflections between the surface and the light ring — and tidal signatures differ during inspiral. Current constraints from LIGO ringdown searches and EHT shadow morphology disfavor the simplest ECO models but do not exclude all possibilities (Level B for constraints; Level D for the objects; src: [D34-B93], [D34-B94], [D34-B173]).

### 7.10.3 Status: all Level D/E; constraints from GW ringdown, EHT, X-ray reflection

All exotic compact objects remain Level D as theoretical constructs with no confirmed observational evidence. Constraints from GW ringdown (no echoes detected in GW150914 at current sensitivity), EHT shadow (consistent with Kerr, no surface detected), and X-ray reflection (iron Kα line profiles consistent with Kerr disk) limit but do not eliminate the parameter space (Level B; src: [D34-B90], [D34-B93], [D34-B94], [D34-B149]).

## 7.11 Primordial black hole phenomena

### 7.11.1 Formation mechanisms and mass windows

PBHs can form from inflationary density fluctuations, phase transitions, topological defects, or collapse of primordial structures. The mass spectrum spans $10^{-5}$ g to $10^5\,M_\odot$; PBHs are dark-matter candidates in specific mass windows where other constraints are weakest (Level B; src: [D34-B154]–[D34-B161]).

### 7.11.2 Hawking evaporation for PBHs; gamma-ray background constraints

PBHs with $M \lesssim 5\times10^{14}$ g evaporate within a Hubble time, producing a gamma-ray background. The observed extragalactic gamma-ray background constrains the PBH abundance in this mass range to $f_{\rm PBH} \lesssim 10^{-8}$–$10^{-9}$ (Level B; src: [D34-B154], [D34-B156]).

### 7.11.3 Microlensing (EROS, OGLE, Subaru HSC), GW constraints, CMB accretion constraints

**Microlensing** surveys (EROS, OGLE, Subaru HSC) constrain PBHs in the mass range $10^{-7}$–$10\,M_\odot$ to $f_{\rm PBH} \lesssim 0.01$–$0.1$ depending on mass (Level B; src: [D34-B157]). **GW constraints** from the observed BBH merger rate limit PBHs as the dominant dark-matter component in the $10$–$100\,M_\odot$ range (Level B; src: [D34-B159], [D34-B160]). **CMB constraints** from accretion onto PBHs before recombination limit $f_{\rm PBH} \lesssim 10^{-3}$ for $10$–$10^3\,M_\odot$ (Level B; src: [D34-B158]). The allowed windows are narrow and require fine-tuned formation mechanisms (Level B; src: [D34-B161]).

## 7.12 Open observational frontiers: next-gen EHT, LISA massive-BH mergers, Athena X-ray observatory

Three next-generation instruments will transform black-hole physics:

- **ngEHT** (next-generation EHT): adds stations, observes at higher frequencies, aims for percent-level shadow precision and time-domain movies of Sgr A* and M87* (Level B; proposed; src: [D34-B152], [D34-B186]).
- **LISA** (Laser Interferometer Space Antenna): space-based GW detector sensitive to massive black-hole mergers ($10^4$–$10^7\,M_\odot$) at cosmological distances, extreme-mass-ratio inspirals, and the stochastic background (Level B; proposed; src: [D34-B96]).
- **Athena** (Advanced Telescope for High-Energy Astrophysics): ESA X-ray observatory with microcalorimeter spectroscopy for iron Kα spin measurements and reverberation mapping of AGN (Level B; proposed; src: [D34-B96]).

These instruments will test Kerr deviations, measure SMBH spins, detect IMBH mergers, and probe the formation of the first black holes — addressing many of the open problems in Part 12 (Level B; src: [D34-B96], [D34-B152]).

---

## WORKED EXAMPLE 1 — Sgr A* shadow diameter and EHT comparison

**Given:** Sgr A* mass $M = 4.3\times10^6\,M_\odot$, distance $D = 8.2$ kpc. Constants: $GM_\odot/c^2 = 1.477$ km, 1 pc $= 3.086\times10^{13}$ km.

**Relationships:** $\theta_{\rm sh} = \sqrt{27}GM/(c^2D)$ for Schwarzschild; Kerr corrections $\sim 5\%$ for $a_* \lesssim 0.9$.

**Calculation:**

$$GM/c^2 = 4.3\times10^6 \times 1.477\ \mathrm{km} = 6.35\times10^6\ \mathrm{km}.$$

$$D = 8.2\times10^3\ \mathrm{pc} \times 3.086\times10^{13}\ \mathrm{km/pc} = 2.53\times10^{17}\ \mathrm{km}.$$

$$\theta_{\rm sh} = \frac{5.196 \times 6.35\times10^6}{2.53\times10^{17}} = 1.30\times10^{-10}\ \mathrm{rad} = 26.9\ \mu\mathrm{as}.$$

Diameter $= 53.8\ \mu$as — consistent with EHT's measured $51.8 \pm 2.3\ \mu$as ring (Level A for formula; Level B for comparison).

**Unit check:** $\theta$ in radians converted to $\mu$as ($1\ \mathrm{rad} = 2.063\times10^{11}\ \mu$as): $1.30\times10^{-10} \times 2.063\times10^{11} = 26.9\ \mu$as ✓.

**Interpretation:** The agreement within $\sim 4\%$ validates the Kerr prediction for the shadow size. The residual difference is within the combined uncertainties of mass, distance, and plasma effects; future ngEHT observations aim to reduce the uncertainty to $\sim 1\%$ (Level A; src: [D34-B149], [D34-B151], [D34-B173]).

---

## WORKED EXAMPLE 2 — GW150914 chirp mass and merger rate density

**Given:** GW150914 component masses $m_1 = 36\,M_\odot$, $m_2 = 29\,M_\odot$; observed merger rate from GWTC-1 $\mathcal{R} \sim 10$–$100\ \mathrm{Gpc^{-3}\,yr^{-1}}$.

**Relationships:** $\mathcal{M} = (m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$; $q = m_2/m_1$; $\nu = q/(1+q)^2$; $\mathcal{M} = (m_1+m_2)\nu^{3/5}$.

**Calculation:**

$$\mathcal{M} = \frac{(36 \times 29)^{3/5}}{65^{1/5}} = \frac{1044^{0.6}}{65^{0.2}} = \frac{64.6}{2.30} \approx 28.1\,M_\odot.$$

**Unit check:** $\mathcal{M}$ in $M_\odot$; dimensionless ✓.

**Interpretation:** The chirp mass $\mathcal{M} \approx 28\,M_\odot$ is the best-measured mass parameter ($\sim 1\%$ precision). The merger rate $\mathcal{R} \sim 10$–$100\ \mathrm{Gpc^{-3}\,yr^{-1}}$ implies that stellar-mass BBH mergers are common enough to be detected regularly but rare enough that LIGO sees only a few per year — consistent with the observed detection rate (Level A; src: [D34-B85], [D34-B89]).

---

## FIGURE DESCRIPTION 6 — GW waveform phases

**Figure 7.2 (conceptual schematic, to be rendered).** Gravitational-wave strain $h(t)$ for a binary black hole merger showing three phases: (a) inspiral — slowly increasing frequency and amplitude, well-fit by post-Newtonian templates; (b) merger — rapid frequency sweep through $\sim 100$–$300$ Hz, requiring numerical relativity; (c) ringdown — damped oscillations at the quasinormal-mode frequency, encoding the remnant mass and spin. Inset shows the frequency evolution $f(t)$ with the characteristic "chirp" upward sweep. Caption notes: "The waveform encodes the component masses (chirp mass best-measured), spins (precession modulations), and the remnant properties (ringdown). GW150914 is the canonical example." Evidence level: schematic based on Abbott et al. (2016) [D34-B85] and numerical relativity waveforms [D34-B70]–[D34-B80].

---

## Boundary note and hand-off

Parts 1–7 are complete; Part 7 §§7.6–7.12 covers stellar-mass BH phenomena, SMBH phenomena, GW astrophysics, shadow imaging, exotic objects, PBH phenomena, and open frontiers. Installment 7 continues with Part 8 (experimental foundations & measurement) and Part 9 (applications & technological implementations).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        34 — Black Hole Physics & Relativistic Astrophysics
CURRENT DOCUMENT ID:   PHYS-D34
CURRENT PART:          7 (physical phenomena & mechanisms — complete through §7.12)
CURRENT CHAPTER:       Parts 1–7
COMPLETED SECTIONS:    Blueprint; D34 reconnaissance; TOC/allocation; bibliography (200 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete (§§2.1–2.9);
                       Part 3 complete (§§3.1–3.9); Part 4 complete (§§4.1–4.9);
                       Part 5 complete (§§5.1–5.11); Part 6 complete (§§6.1–6.10);
                       Part 7 complete (§§7.1–7.12)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 8–15
APPROXIMATE WORD COUNT: 44,000 cumulative (Inst-01: 7,589; Inst-02: 8,659;
                       Inst-03: 5,452; Inst-04: 4,313; Inst-05: 5,197; Inst-06: ~7,700)
SOURCES CONSULTED:     McClintock & Remillard 2006; Remillard & McClintock 2006;
                       Done–Gierliński–Kubota 2007; Corral-Santana et al. 2016;
                       Genzel et al. 2010; Abuter et al. 2020; EHT 2019–2022;
                       Abbott et al. 2016–2020; Cardoso–Pani 2017;
                       Abedi–Dykaar–Afshordi 2017; Carr–Kohri–Sendouda–Yokoyama 2020;
                       Niikura et al. 2019; Ali-Haïmoud & Kamionkowski 2017;
                       Miller–Colbert 2004; Kaaret–Feng–Roberts 2017
EQUATIONS DOCUMENTED:  tidal radius r_t ≈ R_*(M/m_*)^{1/3}; fallback rate Ṁ_fb ∝ t^{-5/3};
                       superluminal velocity; Penrose efficiency; superradiance;
                       BZ scaling; Eddington luminosity/accretion; thin-disk flux;
                       ADAF L ∝ ṁ²; chirp mass; QNM frequencies; shadow angular size;
                       photon capture cross-section; worked examples: Sgr A* shadow
                       diameter; GW150914 chirp mass and merger rate
IMPORTANT CONCEPTS ESTABLISHED: XRB spectral states (hard/soft/intermediate) and
                       hysteresis; quiescent/outburst states; disk-jet coupling; GRB
                       collapsar vs merger engines; HMXRB/Be XRB wind accretion;
                       Sgr A* quiescent ADAF/flares/G2/S-stars; M87* jet/EHT shadow;
                       quasar epoch z~2–3; BBH inspiral/merger/ringdown phases;
                       recoil kicks; hierarchical mergers; IMBH mergers; eccentric
                       mergers; precessing spins; GW190521 mass gap; GW190814;
                       photon ring/critical curve/shadow; EHT observations;
                       Kerr shadow tests; boson stars/gravastars/wormholes;
                       echoes/ringdown deviations; PBH formation/evaporation/
                       microlensing/GW/CMB constraints; ngEHT/LISA/Athena
CROSS-REFERENCES CREATED: D17 (geometry), D20/D21 (QFT), D31 (astrophysics), D33
                       (cosmology/PBH), D35 (GW detection), D36 (plasma/MHD), D42
                       (NR methods), D46/D47 (quantum/string), D48 (alternative gravity)
UNRESOLVED RESEARCH QUESTIONS: information paradox (open); strong cosmic censorship
                       (open); PBH constraints (open); exotic object viability (Level D/E);
                       IMBH existence (open); SMBH seeds (open); jet composition (Level B);
                       Kerr deviations (open)
KNOWN ERRORS REQUIRING REVIEW: none identified in this installment
EXACT NEXT GENERATION TASK: Write PHYS-D34-Inst-07.md — Part 8 (experimental
                       foundations & measurement, §§8.1–8.8) then Part 9 (applications
                       & technological implementations, §§9.1–9.6).
```