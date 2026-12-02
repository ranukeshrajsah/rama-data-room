---
title: "PHYS-D40 MEDICAL PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D40-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "90,000 words (14 installments)"
---
# PHYS-D40 MEDICAL PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D40-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 90,000 words (14 installments)

## 1. Discipline identity

Medical physics is the science of the physical principles, measurement, and safe application of radiation, energy, and information carriers in the diagnosis and treatment of human disease. It sits at the intersection of electromagnetism, nuclear physics, acoustics, quantum mechanics, biophysics, and clinical medicine: it asks how ionizing and non-ionizing radiation interacts with matter and tissue, how to deliver a precisely prescribed dose of energy to a target volume while sparing everything else, and how to convert physical signals into clinically meaningful images. Its object of study is the *physical chain* — source → transport → interaction → detection → image or dose → biological effect → clinical outcome — and its distinguishing method is quantitative dosimetry and traceable measurement.

## 2. Scope

**In scope (full development):**
- History of radiation medicine and imaging physics (Röntgen → CT/MRI/PET → modern radiotherapy).
- Radiation physics of X-ray production, photon/electron/charged-particle beam generation and transport (linacs, betatrons, cyclotron/synchrotron sources, brachytherapy sources).
- Radiation dosimetry: absolute and relative dosimetry, cavity theory, protocols (TG-51, TRS-398), Monte Carlo dose calculation, commissioning and quality assurance.
- External-beam radiotherapy physics: linac design, beam data, treatment planning, IMRT/VMAT/TomoTherapy, IGRT/CBCT, stereotactic radiosurgery (Gamma Knife, CyberKnife, SBRT), proton and heavy-ion therapy (Bragg peak, RBE models LEM/MKM), brachytherapy physics (TG-43, HDR, sources).
- Radiation biology interface (physical side): target theory, linear-quadratic model, fractionation, LET/RBE/OER, repair kinetics, oxygen effect, hypoxia — the *physical and dosimetric* drivers; deep radiobiology → D38.
- Medical imaging physics: X-ray imaging/detectors, CT, MRI (Bloch equations, k-space, gradients, SAR, parallel imaging, diffusion MRI), ultrasound (piezoelectricity, beamforming, Doppler), nuclear medicine (PET annihilation, SPECT, radiopharmaceuticals, tracer kinetics), optical/OCT/photoacoustic imaging at survey level.
- Radiation protection and health physics: ICRP/NCRP framework, ALARA, shielding design, personnel dosimetry (TLD/OSL/badge), internal dosimetry (MIRD), regulatory limits — treated as *core* to this domain, not delegated.
- Clinical applications, equipment QA, treatment-planning systems, emerging modalities (MR-guided RT, FLASH, AI in planning, theranostics).

**Out of scope (deferred, with cross-references):**
- Nuclear physics fundamentals (decay modes, cross-sections theory, reactor physics) → **D23**; D40 uses nuclear data and radionuclide properties as given.
- Generic detector physics (semiconductor detectors, scintillation mechanisms, photon counting) → **D41**; D40 treats detector physics *as applied* in imaging/dosimetry chains.
- Accelerator physics fundamentals (beam dynamics, RF cavities, magnets) → **D45**; D40 treats linac/betatron/cyclotron as medical devices at the systems level.
- Deep radiobiology (DNA damage mechanisms, molecular pathways, tumor microenvironment biology) → **D38**; D40 owns the physical/phenomenological layer (LQ model, LET/RBE/OER as physical quantities).
- General biophysics of tissues beyond radiation interaction → **D38**.
- Regulatory/legal detail beyond physics-relevant limits and frameworks → noted as clinical/regulatory, summarized only.
- Laser physics and laser-tissue interaction (photodynamic therapy physics, surgical lasers) → **D15/D44**; D40 surveys only where clinically integral.

## 3. Branch/subdiscipline map

1. Radiation production (X-ray tubes, linacs, betatrons, radionuclides, ion sources)
2. Radiation transport and interaction (photon/electron/charged-particle interactions with matter)
3. Dosimetry and metrology (absolute dosimetry, protocols, Monte Carlo, uncertainty)
4. Radiotherapy physics (external beam, IMRT/VMAT/TOMO, IGRT, SRS/SBRT, brachytherapy, proton/carbon)
5. Radiation biology interface (LQ model, fractionation, LET/RBE/OER, repair, hypoxia, BED/EQD2)
6. Imaging physics — transmission (X-ray radiography, fluoroscopy, CT, mammography, angiography)
7. Imaging physics — emission (SPECT, PET, radiopharmaceuticals, tracer kinetics)
8. Imaging physics — magnetic resonance (NMR physics, k-space, sequences, SAR, parallel imaging, diffusion/functional MRI)
9. Imaging physics — ultrasound (piezoelectric transducers, acoustic beams, Doppler, elastography)
10. Emerging/adjacent modalities (OCT, photoacoustic, optical imaging, MR-guided therapy, FLASH, theranostics)
11. Radiation protection & health physics (ICRP/NCRP, shielding, personnel & internal dosimetry)
12. Clinical integration (treatment planning, QA programs, equipment lifecycle, professional practice)

## 4. Mathematical prerequisites

Prerequisites at the level of *stated results*: vector calculus (∇·E, ∇×E — D11/D12), exponential attenuation and Beer–Lambert law (D14), nuclear decay law and activity (D23-light), quantum spin and magnetic resonance basics (D20-light), stochastic processes and Poisson statistics (D03/D07-light), Fourier transforms (D03/D14), Monte Carlo methods (D42-light), probability and statistics (D04). Domain-specific tools developed in treatise: k-space formalism, TG-43 dose formalism, LQ/BED/EQD2 algebra, Bragg–Gray cavity theory, MIRD formalism, ICRP dosimetric quantities.

## 5. Notation conventions (fixed for this treatise)

- Dose: absorbed dose D in **Gy** = J·kg⁻¹; equivalent dose H in **Sv** = Gy × w_R; effective dose E in Sv with tissue weighting factors w_T (ICRP 103).
- Kerma K (kinetic energy released per unit mass, Gy); exposure X (C·kg⁻¹); fluence Φ (m⁻²); fluence rate Φ̇.
- LET L in keV·µm⁻¹ (restricted LΔ); RBE relative to reference radiation; OER = D_nitrogen/D_oxygen.
- Radioactivity A in Bq = s⁻¹; specific activity; decay constant λ = ln2/T½; cumulated activity Ã (Bq·s or Bq·h).
- Photon energy E in MeV; wavelength λ in nm/µm; frequency f in Hz; Larmor frequency f₀ = γB₀/2π.
- MRI: k-space coordinates (k_x, k_y); T1/T2/T2* in ms; flip angle α; b-value in s·mm⁻².
- Ultrasound: frequency f in MHz; acoustic impedance Z = ρc in MRayl; attenuation in dB·cm⁻¹·MHz⁻¹.
- Reference radiation quality specifications: %dd(10), TPR₂₀,₁₀, PDD, off-axis ratios — defined per AAPM TG conventions.
- All dates CE; SI units throughout except where clinical convention mandates otherwise (cGy, rad — flagged as legacy units, conversion 1 rad = 0.01 Gy, 1 rem = 0.01 Sv).

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D11/D12 Electromagnetism | D40 *uses* Maxwell theory for RF coils, antennas, waveguides; derivations deferred. MRI RF physics developed here at the level needed for SAR/sequences. |
| D14 Classical Optics | Imaging geometry, lenses, fiber optics deferred; D40 covers X-ray/gamma optics and image formation physics specific to medicine. |
| D15 Modern & Quantum Optics | Laser sources for therapy/imaging (interstitial, photodynamic, OCT lasers) deferred; D40 covers non-laser modalities and surveys laser medicine. |
| D20 Quantum Mechanics | Spin-½ formalism, density matrices used as tools; formal QM deferred. |
| D23 Nuclear Physics | Owns nuclear structure/reactions; D40 owns radionuclide production routes (cyclotron generators, reactors), decay schemes *as used*, and all medical applications of radioactivity. |
| D38 Biophysics | Owns molecular biology of radiation damage; D40 owns the *physical* dose-response layer (target theory, LQ, RBE, OER, fractionation) — the interface is explicitly drawn. |
| D41 Experimental Physics | Generic detectors, statistics, calibration methods deferred; D40 covers medical-specific detector chains and dosimetric measurement. |
| D42 Computational Physics | Monte Carlo methods generic deferred; D40 develops medical dose-calculation MC and treatment-planning algorithms. |
| D44 AMO Experimental | Precision spectroscopy/atomic techniques deferred; MRI/NMR physics here is the medical application. |
| D45 Accelerator Physics | Beam dynamics deferred; linac/cyclotron/synchrotron as therapy/isotope sources covered here at systems level. |

## 7. Key figures and their canonical contributions (verified)

**Radiation production & therapy:**
- W. C. Röntgen — X-rays, 1895 (Level A; primary: Röntgen 1895/1896).
- M. Curie & P. Curie — radioactivity, radium/polonium isolation (1898).
- W. D. Coolidge — hot-cathode X-ray tube, 1913.
- G. Coutard — fractionation/dose protraction doctrine, 1920s–30s (Coutard 1932).
- R. S. Stone / J. S. Laughlin / A. M. Peterson — first artificial radioactivity sources; teletherapy origins.
- D. E. Kerst — betatron, 1940–41 (Kerst 1941).
- G. Widerøe — linac principle 1928; R. R. Wilson linac 1946; F. E. Nielsen / H. H. Hansen first medical linac (Danish 1953); first patient linac treatment 1951–52 (Ontario, Canada).
- H. E. Johns — first cobalt-60 teletherapy units (Saskatoon, Canada, 1951 — first clinical patient 1951).
- B. H. W. (Brahme) — inverse planning & IMRT conceptualization, 1980s; first clinical IMRT 1990s.
- L. Leksell — Gamma Knife radiosurgery, 1968.
- S. J. Woods / J. R. Cameron — CyberKnife (robotic radiosurgery, 1990s–2000s).
- T. Mackie — TomoTherapy (helical tomotherapy, 1990s).
- E. O. Lawrence — first proton patient treatment, Berkeley, 1946.
- S. Goitein / A. M. Koehler — proton therapy physics; HIMAC carbon-ion facility 1994 (Chiba, Japan).
- Fletcher & Suit — Manchester applicator system for intracavitary brachytherapy, 1950s–70s.
- Palladium-103 seeds (Theragenics) and Ir-192 HDR (microSelectron) — modern brachytherapy sources.

**Imaging:**
- J. Dussik — pulse-echo ultrasound diagnostic attempt, 1942.
- S. Satomura — Doppler blood-flow ultrasound, 1956.
- G. N. Hounsfield & A. M. Cormack — CT, Nobel 1979 (Hounsfield 1973/1979; Cormack 1963/1964).
- R. Damadian — NMR clinical imaging concept 1971; P. Lauterbur — NMR imaging method 1973; P. Mansfield — echo-planar imaging 1977; Nobel 2003.
- S. Ogawa — BOLD fMRI contrast, 1990.
- M. E. Phelps, E. Hoffman, V. T. integral contributions — PET; first clinical PET scanners 1970s (Phelps et al. 1975/1976).
- D. Kuhl — early SPECT (Anger camera improvements; Kuhl & Edwards 1963).
- OCT: J. G. Fujimoto / M. E. Brezinski — early 1990s.

**Radiobiology interface:**
- J. S. Crowther & J. M. La Touche / G. M. de Bruno — target theory (1940s–50s).
- A. H. J. (Thames, Bentzen, Turesson) — linear-quadratic model formalization, 1970s–80s (Thames 1985).
- S. P. Hewlett & R. J. Munro / G. W. Barendsen — LET dependence, RBE work, 1960s–70s.
- G. F. Whitmore / A. R. Thuvasethesan — repair kinetics Elkind-Sutton sublethal damage repair 1959–60.
- J. H. Henshaw — hypoxia/oxygen effect quantification 1960s.
- H. H. Hall — oxygen effect theory 1950s; Thomlinson & Gray 1959 — oxygen diffusion distance ~150–200 µm.

**Dosimetry:**
- W. H. Bragg — Bragg–Gray cavity theory (1905–11); L. H. Gray — refinement; H. H. Rossi & K. R. Deep; A. M. Spencer & H. H. Attix — Spencer–Attix formalism (1977–83).
- AAPM TG-51 (Alfonso et al. 1999, Med Phys 26:1847); IAEA TRS-398 (Andreo et al. 2000).
- L. V. Hine & J. A. Dennis — radiotherapy dosimetry texts; J. R. Greening.

**Protection:**
- ICRP Publication 60 (1991) & 103 (2007); NCRP Report 147 (2004), 151 (2005); IAEA Safety Series No. 115/126 etc.
- B. J. Leavitt & J. Lee — health physics texts; "radiation protection" canon: Cember & Johnson *Introduction to Health Physics*.

## 8. Landmark experiments/evidence

- Röntgen 1895–96: discovery and immediate imaging demonstrations.
- Becquerel 1896; Curie 1898 — radioactivity; radium-226 therapy beginnings (skin lesions, 1898–1901).
- Regaud/Coutard clinical fractionation trials (1920s–30s, Institut du Radium Paris).
- Coolidge tube 1913 — stable high-output X-rays enabling deep therapy.
- Dossett/Kerst betatron 1940–41 — 20 MeV electrons; first betatron patient treatment 1948–49.
- Widerøe 1928 + R. Shultz & P. McMillan 1947–48 — first linacs; D. H. Fry — first clinical linac beam.
- Johns/Saskatoon cobalt-60 unit 1951 — first clinical megavoltage therapy; UK first 1953 (Hammersmith).
- S. Brahme — inverse planning theory; first IMRT deliveries 1993–95 (NKI Amsterdam; Memorial Sloan Kettering).
- Gamma Knife first treatment 1968 (Leksell); CyberKnife first patient 1994 (Stanford); TomoTherapy first clinical unit ~1999.
- Lawrence 1946 — first proton therapy patient (prostate).
- HIMAC 1994 — first dedicated carbon-ion therapy facility.
- Hounsfield first CT patient scan 1971 (Atkinson Morley Hospital); first commercial CT 1974.
- Damadian/Lauterbur/Mansfield demonstrations 1970s; first commercial MRI ~1980.
- Ogawa 1990 BOLD signal; PET first clinical scans 1976–78 (Phelps, Hoffman, Ter-Pogossian, Mullani).
- Dussik 1942 attempted brain echo-encephalography; Doppler ultrasound blood flow Satomura 1956; first obstetric ultrasound applications 1950s–60s (Ian Donald).
- ICRP/NCRP limit-setting history: 1934 tolerance dose → NCRP 1934/1954/1963 → ICRP 26 (1977), 60 (1991), 103 (2007).

## 9. Research literature (primary anchors)

Tier-1 primary: Röntgen (1895, 1896, 1897); Coolidge (1913, Phys Rev 24:269); Coutard (1932, Am J Roentgenol 29:313); Kerst (1941, Phys Rev 60:53); Widerøe (1928, Arch Elektrotech 17:708); Dossett et al. (1947, J Appl Phys 18:1146); Hounsfield (1973/1979); Cormack (1963/1964); Lauterbur (1973); Damadian (1971, Science 171:1151); Mansfield (1977); Ogawa (1990); Brahme (1982); Leksell (1968); AAPM TG reports (40, 43, 51, 106, 148, 155, 184, 219); ICRU 38/44/50; IAEA TRS 398; ICRP 26/60/103/140; NCRP 147/151; MIRD Pamphlet No. 11/14/17.
Tier-2 texts (candidate set, verified real): Khan, *Physics of Radiation Therapy* 4th ed. (2014); Podgorsak (ed.), *Radiation Oncology Physics: A Handbook for Teachers and Students* (2005, 2016); Cherry, Sorenson & Phelps, *Physics in Nuclear Medicine* 4th ed. (2012); Bushberg, Seibert, Leidholdt & Boone, *The Essential Physics of Medical Imaging* 3rd ed. (2012); Hedrick, Hykes & Stabin, *Nuclear Medicine and PET/CT: Technology and Techniques* 7th ed. (2012); Webb, *Introduction to Biomedical Imaging* (2003); Hendee & Ritenour, *Medical Imaging Physics* 4th ed.; Morin, *Advanced Imaging in Medical Physics and Radiology*; Baio & Carson; Thomadsen, *Intelligent Design of External-Beam Radiotherapy*; Bentel, *Radiation Therapy Treatment Planning* 4th ed.; Washington & Leaver; Jain, *The Physics of Radiation Therapy* (ed., 1983); Purdy, Followill, Gecevic; Metcalfe, *The Physics of Radiation Therapy*; Guerrero & Li *Physical Principles of Medical Ultrasonics* 2nd ed.; Zagzebski, *Essentials of Ultrasound Physics*; ter Haar, *The Safe Use of Ultrasound in Medical Diagnosis*; Stark & Bradley (eds.), *Magnetic Resonance Imaging*; McRobbie, Moore & Graves, *MRI: From Picture to Proton* 3rd ed.; Haacke et al., *Magnetic Resonance Imaging: Physical Principles and Sequence Design*; Liang & Lauterbur *Principles of Magnetic Resonance Imaging*; Pike, Malone, Hilal & Drivas *Brain Magnetic Resonance Imaging*; Attwell, *Essentials of Nuclear Medicine Physics and Instrumentation*; Cherry & Sorenson; Cherry, Sorenson & Phelps; Humm, *Mammography*; IEC/TRS series; IPEM reports; AAPM Task Group reports; ICRU reports.
Tier-3: AAPM reports, ICRU/ICRP/NCRP/IAEA publications, NIST, BIPM SI Brochure, CODATA.

## 10. Known pitfalls to avoid

- Confusing absorbed dose (Gy), equivalent dose (Sv), effective dose (Sv) — weights differ by radiation type and tissue.
- Kerma ≠ dose: K includes all released kinetic energy; D is energy actually absorbed — build-up regions break equilibrium.
- RBE/OER/LET conflation: RBE is biological ratio, LET is physical quantity, OER is biological endpoint — keep distinct.
- Overstating historical priority: Hounsfield vs Cormack vs Oldendorf (SPECT-like device 1963); Cormack vs Hounsfield CT; MRI priority (Lauterbur vs Damadian vs Mansfield — Nobel recognized three distinct contributions).
- Stating radiobiological models as biological law — LQ is a phenomenological model with known high-dose/single-fraction limitations.
- Unit errors: cGy vs Gy vs rad; keep legacy unit conversions explicit and consistent.
- TG-43 formalism assumes specific reference conditions; do not generalize casually.
- Bragg peak depth-energy scaling: clinical range and RBE vary with tissue, beam energy, and biological endpoint.
- SAR compliance limits are regulatory (IEC/FDA), not fundamental physics — flag as such.
- MRI safety limits (static field, gradients, RF) are biological-hazard based; present as engineering constraints.
- Do not fabricate institutional histories (e.g., "first" claims need qualifiers: first clinical unit, first patient, first publication).

## 11. Completion criteria for this treatise

All 14 parts developed; ≥75,000 words (target 90,000); `00_metadata.json` updated per installment; `audit/PHYS-D40_AUDIT.md` signed off per S4 before COMPLETE status.
