---
title: "PHYSICS DOMAIN 14 — CLASSICAL OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D14-classical-optics/installments/PHYS-D14-Inst-10.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D14
department: "III — Electromagnetism and Optics"
domain_number: 14
domain_title: Classical Optics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "see wc -w (this installment; cumulative updated in metadata)"
completion_status: "PROSE COMPLETE — Installment 10 of 10 planned (FINAL)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "All of Installments 1–9; particularly the model"
---
# PHYSICS DOMAIN 14 — CLASSICAL OPTICS

```
DOCUMENT ID:            PHYS-D14
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          14
DOMAIN TITLE:           Classical Optics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      see wc -w (this installment; cumulative updated in metadata)
COMPLETION STATUS:      PROSE COMPLETE — Installment 10 of 10 planned (FINAL)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: All of Installments 1–9; particularly the model
                        hierarchy (§6.10), boundary tables (§11.x), unsolved
                        problems and Level A–E classification (§12.8), and
                        the reference archive (§13)
PRIMARY SUBJECTS:       Part 14 — Critical Scientific Synthesis (§§14.1–14.6:
                        intellectual achievements; explanatory power of the
                        geometrical/wave/Fourier regimes; experimental
                        strength and precision limits; conceptual
                        limitations; relationship to quantum optics; future
                        trajectory); Part 15 — Research Bibliography & Source
                        Archive (§§15.1–15.5: Tier-1 through Tier-4 source
                        organization; citation convention)
RELATED DOMAINS:        PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D07, PHYS-D10,
                        PHYS-D11, PHYS-D12, PHYS-D15, PHYS-D20, PHYS-D24,
                        PHYS-D28, PHYS-D31, PHYS-D35, PHYS-D37, PHYS-D40,
                        PHYS-D41, PHYS-D42, PHYS-D43, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Same as Part 12; synthesis-level comparison of
                        approximation regimes and error budgets
EXPERIMENTAL REQUIREMENTS: None; §14.3 summarizes measured precision
                        envelopes already established in Parts 7–9
PRIMARY SOURCES:        plan/BIBLIOGRAPHY.md keys B01–B92 (Tier-1 primaries
                        including B85–B92 gap-fill additions)
SECONDARY SOURCES:      Authoritative textbooks B43–B74; institutional
                        sources B75–B80; historical scholarship B81–B84
KNOWN LIMITATIONS:      Prose complete at installment level; independent
                        audit per STANDARDS_ADDENDUM S4 pending; Wolf
                        coherence primaries remain Level-B gap candidates;
                        condensed glossary flagged for expansion
NEXT INSTALLMENT:       NONE — prose-complete; next stage is audit
                        (standards/AUDIT_PROMPT.md → audit/PHYS-D14_AUDIT.md)
```

**Installment:** 10 (FINAL) · **Parts covered:** Part 14 — Critical Scientific
Synthesis (§§14.1–14.6) · Part 15 — Research Bibliography & Source Archive
(§§15.1–15.5) · **Evidence classification:** Level A–E tags applied inline
per STANDARDS_ADDENDUM S2 · **Prose-complete flag:** all 15 parts of the TOC
allocation are now drafted; this installment closes the prose series.

---

## Contents of this installment

- **Part 14** — §14.1 Intellectual achievements · §14.2 Explanatory power of
  the geometrical, wave, and Fourier regimes · §14.3 Experimental strength and
  precision limits · §14.4 Conceptual limitations · §14.5 Relationship to
  quantum optics · §14.6 Future development trajectory · FIGURE 14.2-1
- **Part 15** — §15.1 Tier-1 primary sources · §15.2 Tier-2 authoritative texts
  · §15.3 Tier-3 reviews, databases, institutional sources · §15.4 Tier-4
  historical sources · §15.5 Usage note on the citation convention

---

# PART 14 — CRITICAL SCIENTIFIC SYNTHESIS

## 14.1 Intellectual achievements

Classical optics is among the oldest continuous research programs in the
physical sciences, and its intellectual achievements are best understood as a
sequence of three successive unifications. The first was **geometrical**:
Euclid's reflection theorems and Ptolemy's refraction tables were already
stable quantitative knowledge when Alhazen reconstructed the subject on
mathematical foundations in the *Kitāb al-Manāẓir* (~1021; [D14-B3],
[D14-B86]), and when Snell's law and Fermat's least-time principle were
established in the seventeenth century ([D14-B5]–[D14-B7]). This program
delivered image formation, instrument design, and the conservation of
étendue — a result that is not merely a theorem about lenses but, in modern
language, a symplectic statement about ray phase space ([D14-B45]; Level A).

The second unification was **wave-theoretic**: Huygens' principle (1690,
[D14-B10]), Young's interference experiments (1801–1804, [D14-B11], [D14-B12]),
and Fresnel's diffraction theory (1815–1827, [D14-B15]) resolved phenomena —
Newton's rings, diffraction fringes, polarization by reflection (Malus 1809,
[D14-B13]) — that geometrical optics could not even describe. The decisive
experimental fact was that light interferes with itself: the observed fringes
require a phase-coherent field, which corpuscular models could only mimic
ad hoc. The victory was completed not by declaration but by Maxwell's
electromagnetic theory (boundary: PHYS-D11/D12; [D14-B67]) and by Fizeau's and
Foucault's measurements of the speed of light in water (1849–1850, [D14-B18],
[D14-B19]), which falsified Newton's corpuscular prediction that light moves
faster in denser media — the single most decisive experiment in the history of
optics ([D14-B45]; [D14-B82]; Level A).

The third unification was **analytic**: the recognition, beginning with
Abbe's microscope theory (1873, [D14-B26]) and Duffieux's Fourier-optics
monograph (1935, [D14-B31]), that propagation through any linear optical
system is a filtering problem. The pupil function Fourier-transforms into the
point-spread function; the optical transfer function is the pupil
autocorrelation; image quality is then a statement about which spatial
frequencies survive ([D14-B53]; [D14-B55]; Level A). This unification
converted optical design from art into computation — a transition completed
in practice by the digital computers of the 1960s–1980s and now embodied in
ray-tracing and wavefront-propagation codes (§4.10; Level A).

A fourth, quieter achievement deserves equal weight: **radiometry**. The
distinction between radiometric and photometric quantities, the conservation
of radiance, Lambert's cosine law, Kirchhoff's α = ε universality (1860,
[D14-B89]–[D14-B91]), and the blackbody spectrum gave classical optics a
measurement theory of its own, independent of imaging. Every photometric
standard, detector calibration chain, and illumination engineering practice
rests on these laws (Level A; [D14-B60]–[D14-B62]; [D14-B76], [D14-B79]).
Classical optics thus ended the twentieth century having produced, in
parallel: a predictive theory (Maxwell → Fresnel → Fourier), a metrological
science (interferometry to picometre scale, §8), and an engineering
discipline (instruments, fibers, coatings) whose precision now routinely
exceeds the naive classical limits through active correction (§9.6, §10.7).

## 14.2 Explanatory power: what the three regimes explain

The three computational regimes of classical optics are not competing
theories but controlled approximations of one wave equation, organized by
the Fresnel number and the aperture regime (§4.4.3, §6.10). Their combined
explanatory power can be summarized as follows.

**Geometrical optics** explains everything in which wavelength is
negligible: reflection, refraction, total internal reflection, image
formation, vergence, pupil engineering, aberration budgets, and the
conservation laws of radiometry. Its limits are equally precise: it cannot
predict where light goes at all — diffraction, interference, and the finite
resolution of every aperture are invisible to it — but it locates the caustics
and focal regions within which wave theory must be applied (Level A;
[D14-B10]; [D14-B45]).

**Wave optics (Fresnel regime)** explains diffraction, interference,
coherence, polarization interference, and the near-field structure of
apertures: Airy patterns, grating spectra, thin-film colors, holographic
reconstruction, and the coherence functions measured in §4.9 (Level A;
[D14-B15], [D14-B17], [D14-B53]). **Fourier optics (Fraunhofer regime)**
explains imaging quality itself: the OTF cutoff f_c = 2NA/λ₀ is the
fundamental bandwidth limit of any imaging system (§6.5; [D14-B32], [D14-B53]),
and the Abbe sine condition ties resolution to the acceptance cone of the
instrument (§5.7, §9.1). Between them, the wave regimes account for every
classical limit on imaging, spectroscopy, and interferometry treated in this
treatise — and Part 12 showed that even these limits are themselves
approximations of deeper constraints (étendue, photon statistics).

The synthesis is captured in FIGURE 14.2-1: a single decision chain from
system parameters (λ₀, aperture, coherence length, index contrasts) to the
appropriate regime, with the error incurred by each approximation estimated
by the Fresnel number and the Debye integral. The practical lesson is that
"optics" has no single correct level of description; correctness is
conditional on the regime map (§3.3).

**FIGURE 14.2-1 — Regime map of classical optics.** Axes: Fresnel number
F = a²/(λ₀z) (vertical) and partial-coherence parameter |γ₁₂| (horizontal).
Regions: geometrical optics (F ≫ 1, |γ| arbitrary); Fresnel diffraction
(F ~ 1); Fraunhofer/Fourier optics (F ≪ 1); scalar-validity boundary at
aperture–feature spacing ~λ₀/20 (vector corrections required for
metalenses, §10.11); classical-validity boundary at single-photon
occupation (→ D15). Each boundary carries its governing parameter and the
treatise section where the criterion is derived; the diagram is a
synthesis of §3.3, §4.4.3, and §6.10.

## 14.3 Experimental strength and precision limits

Classical optics' experimental record is unmatched in physics for the
breadth of phenomena measured to extreme precision. The canonical examples
from Parts 7–9: stellar interferometry resolved angular separations of
order milliarcseconds (Michelson–Pease on Betelgeuse, 1921, [D14-B39];
modern VLTI/EHT at microarcseconds, [D14-B41] boundary D31); the
Fizeau–Foucault light-speed measurements fixed c to parts per million in
the nineteenth century and define it exactly today ([D14-B18], [D14-B19];
[D14-B75], [D14-B79]); grating spectrometers reached R ~ 10⁵–10⁶
([D14-B73]; §9.4); Fabry–Pérot instruments exceed 10⁶ (§5.10→§9.4, [D14-B27]);
and modern laser-interferometric metrology operates at picometre
sensitivity (§8.3). The precision limits are set by three classical
mechanisms, none of which requires quantum mechanics: photon shot noise
(the √N fluctuation of detected flux — a classical Poisson statistics of
the detected signal, §4.9), thermal and mechanical noise of the
instrument, and partial coherence of the source itself ([D14-B45];
[D14-B37]; [D14-B72]; Level A).

The honest statement, developed in §12, is that classical optics achieves
its precision *within* its approximations, and every precision claim is
conditional on the error budget: wavefront error budget → Strehl loss
(§10.4), coherence budget → visibility loss (§4.9), radiometric budget →
uncertainty in the measured quantity (§10.10). The treatise's worked
examples (7.1-1, 7.2-1, 7.3-1, 7.9-1, 8.5-1, 10.2-1, 10.6-1, 12.1-1, 12.2-1)
demonstrate that this budgeting is quantitative, not qualitative.

## 14.4 Conceptual limitations

Four limitations define the intellectual boundary of classical optics.

*(i) The scalar approximation.* Classical optics is predominantly scalar:
it treats the field as one transverse component obeying the Helmholtz
equation. This fails for high-NA systems, metallic/dielectric interfaces at
grazing incidence, and subwavelength structures — exactly where modern
applications live (metalenses, plasmonics boundary D44/D13). The vector
corrections are known (TE/TM boundary conditions, §10.1; [D14-B45];
[D14-B66]) but are rarely part of the working classical toolkit (Level A;
[D14-B45]).

*(ii) The paraxial approximation.* Most of the design formalism — ray
matrices, q-parameters, lensmaker formulas — assumes small angles. It is
spectacularly accurate near the axis (the approximation error is second
order) but systematically wrong for wide-field systems, where Seidel
aberrations and the distinction between tangential and sagittal foci become
the design problem itself (§7.2, §10.4; [D14-B20], [D14-B55]; Level A).

*(iii) The linear approximation.* Classical optics assumes linear media:
no intensity-dependent index, no harmonic generation. The ultrafast and
high-intensity boundaries are real but belong to PHYS-D15 (§12.3–12.4);
classical nonlinear optics is treated only as a boundary marker here
(Level A; boundary per §11.3).

*(iv) The classical field assumption.* Most fundamentally, classical
optics treats the field as a deterministic wave or ray. It cannot describe
single-photon states, photon antibunching, or the quantum statistics of
light — and, per §12.7, it cannot reach the quantum-limited precision of
phase estimation in principle. These are not failures of the theory within
its domain; they are the declared boundary of the domain (§11.3; [D14-B42]
boundary D35; Level A).

## 14.5 Relationship to quantum optics

The classical–quantum relationship in optics is best stated as a
*correspondence plus a boundary*: every classical prediction is recovered
from quantum electrodynamics in the limit of large photon occupation
number, and every quantum optical phenomenon reduces to classical optics
when averaged over the quantum fluctuations ([D14-B45]; [D14-B46] boundary
D15; [D14-B42] boundary; Level A). The practical seam is measurement:
classical detectors measure intensity I = ⟨E*E⟩; quantum optics measures
the same quantity plus the normally-ordered moments ⟨E*E*EE⟩ that expose
photon statistics (§12.7). Shot noise — classical optics' ultimate
precision floor — is precisely the quantum noise of the coherent state
that classical optics happens to describe exactly ([D14-B45]; Level B —
the clean identification is textbook-level but the treatise cites only
classical sources).

The boundary table of §11.3 remains the authoritative summary: coherence
(classical γ vs quantum g⁽¹⁾, g⁽²⁾), polarization (Jones/Mueller vs photon
spin), radiometry (intensity vs photon flux), and detection (linear vs
photon-resolving) are the four axes along which the two descriptions
diverge. Nothing in Parts 1–13 of this treatise requires quantum mechanics;
nothing in PHYS-D15's scope is foreclosed by it.

## 14.6 Future development trajectory

Classical optics is not a closed discipline; its open problems (§12.6) are
classical problems. Three trajectories are discernible, all with evidence
levels stated honestly:

*(i) Computational extension.* Ray tracing, physical-optics propagation,
and inverse design are extending classical optics into regimes where
analytical methods fail — freeform surfaces (§9.11), metalenses with
subwavelength features (Level B; §12.6; [D14-B77]), and computational
imaging where the OTF is deliberately engineered rather than optimized
([D14-B53]; Level B). Whether classical inverse design can reach the
fundamental bounds set by étendue and information theory is an open
question (Level C).

*(ii) Extreme-regime probing.* Ultrafast few-cycle pulses (§12.3) and
high-intensity interactions (§12.4) push the *classical* description to its
limits before quantum effects dominate; the boundary between classical
nonlinearity and quantum nonlinear optics is actively being mapped (Level
B; boundary D15).

*(iii) Precision metrology.* Shot-noise-limited interferometry (§12.7),
holographic and phase-retrieval methods (§10.9, [D14-B57]), and
long-baseline arrays (§10.8) continue to improve classical measurement —
with the caveat that the quantum limit is the true floor, already visible
in gravitational-wave interferometry ([D14-B42] boundary D35; Level A).

The synthesis of Part 14 can be compressed to one sentence: classical
optics is a *complete and exact* theory of wave propagation in linear
media at wavelengths large compared with the structures it describes, and
its future lies not in new fundamental laws but in pushing its
approximations — scalar, paraxial, linear, classical-field — to their
quantified limits.

---

# PART 15 — RESEARCH BIBLIOGRAPHY & SOURCE ARCHIVE

## 15.1 Tier-1 primary sources

The primary sources of classical optics span twenty-three centuries and
are cited in this treatise as `[D14-Bnn]` keys resolving to
`plan/BIBLIOGRAPHY.md`. The following is the consolidated Tier-1 register
with the bibliographic detail recorded at research cutoff 2026-11-24
(Level A for existence and citation; historical interpretation per the
scholarly histories of Tier 4).

**Antiquity–medieval.** Euclid, *Optics* (Heiberg ed., Teubner 1895) [B1];
Ptolemy, *Optics* Book V (refraction tables; Latin trans. 1572) [B2];
Hero of Alexandria, *Catoptrics* (attribution debated; Schmidt–Nix ed.,
Teubner 1900) [B86]; Alhazen, *Kitāb al-Manāẓir* (~1021; Risner Latin
trans. 1572) [B3].

**Seventeenth century.** Kepler, *Ad Vitellionem paralipomena* (Prague
1604) [B4]; Descartes, *Dioptrique* (1637) [B5]; Snell's manuscript law
(~1621, publ. in Descartes 1637) [B6]; Fermat, *Oeuvres* ed. Tannery–Henry
(1891) [B7]; Grimaldi, *Physico-mathesis* (Bologna 1665) [B8]; Newton,
*Opticks* (London 1704) [B9]; Huygens, *Traité de la lumière* (Leiden
1690) [B10].

**Eighteenth–nineteenth centuries.** Euler, *Nova theoria lucis et
colorum* (1746) [B85]; Young, *Phil. Trans.* 92 (1802) and 93 (1804) [B11],
[B12]; Malus, *Mémoires de la Société d'Arcueil* 2 (1809) [B13]; Brewster,
*A Treatise on Optics* (1833) [B14]; Fresnel memoirs, *Mémoires de
l'Académie des Sciences* 1816–1827 [B15]; Fraunhofer papers,
*Denkschriften der Bayerischen Akademie* 1821–1823 [B16]; Airy,
*Trans. Cambridge Phil. Soc.* 5 (1835) [B17]; Fizeau, *Comptes Rendus*
29 (1849) [B18]; Foucault, *Ann. Chim. Phys.* 35 (1850) [B19]; Kirchhoff,
Fraunhofer-lines paper (Berlin Academy 1860) [B89]; Kirchhoff, α = ε
papers (*Sitzungsberichte* 1860; *Ann. Phys.* 109, 1860) [B90], [B91];
Kirchhoff–Bunsen spectral analysis (*Ann. Phys.* 110, 1860) [B92];
Abbe, *Arch. Mikrosk. Anat.* 9 (1873) [B26]; Michelson, *Amer. J. Sci.*
22 (1881) and 34 (1887) [B22], [B23]; Rayleigh, *Phil. Mag.* 8 (1879) and
12 (1881) [B24], [B25]; Fabry–Pérot, *Ann. Chim. Phys.* 16 (1899) [B27];
Stokes papers, *Phil. Trans.* 102 (1852) and 152 (1862) [B28], [B29];
Biot, *Mémoires de l'Institut de France* t.1 (1812–14) and t.2 (1817–18)
[B87], [B88]; Zernike, *Physica* 1 (1934) [B30]; Duffieux (1935) [B31];
Hopkins, *JOSA* 29 (1939) [B32]; Jones, *JOSA* 31 (1941) and 38 (1948)
[B33], [B34]; Mueller report (MIT 1943) [B35]; Condon, *JOSA* 36 (1946)
[B36]; Noll, *JOSA* 66 (1976) [B37]; Hardy, *JOSA A* 3 (1986) [B38];
Michelson–Pease, *Astrophys. J.* 53 (1921) [B39]; Schwarzschild,
*Untersuchungen zur geometrischen Optik* (Berlin 1905) [B20]; Sparrow,
*Astrophys. J.* 44 (1916) [B21].

**Boundary primaries.** Planck, *Ann. Phys.* 4 (1901) [B40] (→ D15/D06);
EHT Collaboration, *ApJ Lett.* 875 (2019) [B41] (→ D31); LIGO/Virgo,
*PRL* 116 (2016) [B42] (→ D35/D44).

**Gap-fill note.** Keys B85–B92 were added 2026-11-24 in response to
Session-Continuity audit flags (`audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`):
named-but-uncited primaries (Euler, Hero, Biot ×2, Kirchhoff ×3,
Kirchhoff–Bunsen) now carry full citations. One Kirchhoff item —
"Über die Gesetze der Wärmestrahlung" (1862) — remains **uncited on
purpose**: bibliographic details could not be verified, and B89–B91
already carry the α = ε law (§5.10). This is the only deliberate Tier-1
omission in the archive (Level A; audit trail preserved).

## 15.2 Tier-2 authoritative texts

The working textbook canon is B43–B74 of the bibliography file: the
introductory tier (Hecht [B43], Pedrotti [B44], Lipson [B47], Jenkins &
White [B48], Smith [B49]), the advanced/synthesis tier (Born & Wolf [B45],
Saleh & Teich [B46], Sommerfeld [B66], Jackson ch. 10 [B67]), the
specialized monographs (Geary [B50], Kidger [B51], Greivenkamp [B52],
Linfoot [B54], Mahajan [B55], Malacara [B56], [B57], Wyant & Creath [B58],
Goodman [B53], Snyder & Love [B70]), the measurement tier (Hariharan
[B59], McCluney [B60], Nicodemus et al. [B61], Wyszecki & Stiles [B62],
Goldstein [B63], Chipman et al. [B64], Wood [B65]), the applications tier
(Keiser [B69], Agrawal [B71], Roddier [B72], Loewen & Popov [B73],
Minnaert [B68]), and the boundary texts (Chandrasekhar [B74] → D06/D37;
Wyszecki [B62] → D28; Jackson [B67] → D11).

Selection guidance for readers: for a first course use B43–B44; for the
mathematical backbone use B45 and B66; for Fourier methods use B53–B54;
for design use B50–B52 and B55; for testing and metrology use B56–B59;
for radiometry use B60–B62; for fibers use B69–B71; for polarization use
B63–B64; for atmospheric/phenomenological optics use B68; for the
Maxwellian foundation use B66–B67.

## 15.3 Tier-3 reviews, databases, and institutional sources

- **Metrology:** NIST/CODATA 2022 recommended constants [B75] — all
  numerical constants in §13.2 are tagged to this source; c exact by SI
  definition, others with stated uncertainties.
- **Photometric standards:** CIE S 017 *International Lighting
  Vocabulary* and CIE 15 *Colorimetry* [B76] (boundary D28).
- **Venues:** SPIE Proceedings and Optica/OSA publications and archives
  [B77] — the primary literature channels for classical optics from 1950
  to present.
- **Astronomical constants:** IAU resolutions and the *Astronomical
  Almanac* photometric zero points [B78] (boundary D31).
- **Units:** BIPM SI Brochure (2019) [B79] — radiometric units (W, lm, cd,
  lx, sr) and their post-2019 SI definitions.
- **Recent literature:** arXiv:physics.optics [B80] — cutoff at this
  treatise's research date; Level C/D claims drawn from it are flagged
  inline.

## 15.4 Tier-4 historical sources

Four scholarly histories anchor the historical narrative of Part 2
(Level A for the historiography; Level B for interpretive claims):
Dijksterhuis, *The Mechanization of the World Picture* (1961) [B81];
Sabra, *Theories of Light from Descartes to Newton* (1967) [B82] — the
standard account of the corpuscular–wave contest; Ronchi, *The Nature of
Light: An Historical Survey* (1970) [B83]; Cantor, *Optics after Newton*
(1983) [B84]. These are cited in-text at the points where historical
interpretation (not just fact) is required, e.g., §2.11 controversies.

## 15.5 Usage note: citation convention

All in-text citations use the compact form `[D14-Bnn]` where `nn` is the
key of `plan/BIBLIOGRAPHY.md`. This convention was adopted for
installment-length economy; Part 15 converts the archive into formal
bibliographic form. Usage rules:

1. **Every claim carries two tags** (STANDARDS_ADDENDUM S2): a Level A–E
   epistemic tag and a source class (primary / textbook / review /
   institutional / historical).
2. **Boundary citations are marked** *(boundary)* in the bibliography
   file and in §11.x tables; they are cited only at interface points and
   their deeper content belongs to the named neighboring domain.
3. **Level C/D items** — representative values, scaling estimates,
   contested historical attributions (e.g., Euclid's *Catoptrics*
   authorship, Hero's transmission) — are flagged inline wherever they
   appear; none should be quoted outside their flagged status without
   audit verification.
4. **The skipped Kirchhoff 1862 item** (§15.1) must not be cited; it is
   recorded for completeness of the research trail only.
5. **Post-cutoff literature** (after 2026-11-24) is out of scope for this
   edition; corrections enter via the S4 audit and errata mechanism, not
   silent revision.

This completes the prose of PHYS-D14. The document is prose-complete at
75-part allocation; the audit stage (standards/AUDIT_PROMPT.md) is the
next and final gate before status may advance beyond
`installments_complete_audit_pending`.

---

# SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:       III — Electromagnetism and Optics
CURRENT DOMAIN:           14 — Classical Optics
CURRENT DOCUMENT ID:      PHYS-D14
CURRENT PART:             15 (Parts 14–15 complete; ALL 15 PARTS COMPLETE)
CURRENT CHAPTER:          Part 15 Research Bibliography & Source Archive
COMPLETION STATUS:        PROSE COMPLETE — all installments written;
                          audit stage pending per STANDARDS_ADDENDUM S4
COMPLETED SECTIONS:       Part 14 §§14.1–14.6 (intellectual achievements:
                          geometrical/wave/analytic/radiometric
                          unifications; explanatory power of the three
                          regimes with FIGURE 14.2-1 regime map;
                          experimental strength and precision limits;
                          four conceptual limitations — scalar,
                          paraxial, linear, classical-field; classical–
                          quantum correspondence and boundary axes;
                          future trajectory: computational, extreme-
                          regime, metrology) — COMPLETE; Part 15
                          §§15.1–15.5 (Tier-1 register with full
                          citations incl. B85–B92 gap-fill; Tier-2
                          canonical selection guidance; Tier-3
                          metrology/standards/venues; Tier-4
                          historical anchor set; five-rule usage note
                          for the [D14-Bnn] convention) — COMPLETE
SECTIONS IN PROGRESS:     none — prose series complete
REMAINING SECTIONS:       none (prose); audit per AUDIT_PROMPT.md next
APPROXIMATE WORD COUNT:   see wc -w; cumulative tracked in 00_metadata.json
SOURCES CONSULTED:        plan/BIBLIOGRAPHY.md keys B01–B92; all citations
                          resolve to bibliography entries; boundary keys
                          B40/B41/B42/B62/B67/B74 flagged as adjacent-domain
EQUATIONS DOCUMENTED:     no new equations; Part 14–15 synthesize existing
                          index E-01–E-80; Fresnel number, OTF cutoff,
                          Strehl, shot-noise floor referenced at archive level
IMPORTANT CONCEPTS ESTABLISHED: three unifications (geometrical, wave,
                          analytic) + radiometry as fourth achievement;
                          regime map as decision chain; four conceptual
                          limitations (scalar/paraxial/linear/classical-
                          field); classical–quantum correspondence axes
                          (coherence/polarization/radiometry/detection);
                          future trajectory = approximation engineering
                          not new laws; deliberate Tier-1 omission of
                          unverifiable Kirchhoff 1862 item documented
CROSS-REFERENCES CREATED: D06/D15 (Planck boundary), D11/D12 (Maxwell
                          foundation), D13/D28 (colorimetry/materials),
                          D31 (astronomy), D35/D44 (LIGO/plasmonics),
                          D37/D06 (radiative transfer), D41/D42
                          (metrology/computational design), D43
                          (fiber telecom)
UNRESOLVED RESEARCH QUESTIONS: unchanged from Inst-09 — Wolf coherence
                          primaries absent (Level B, flagged for audit);
                          glass-index catalog values Level C; glossary
                          ~150 terms flagged for expansion to ~250;
                          inverse-design vs étendue bound is Level C open
KNOWN ERRORS REQUIRING REVIEW: none introduced; two wrong-key errors
                          corrected during Inst-09 drafting (B10→B47,
                          B28→B45) remain noted; Inst-10 introduces no new
                          citations beyond BIBLIOGRAPHY.md keys
EXACT NEXT GENERATION TASK: Run independent audit per
                          standards/STANDARDS_ADDENDUM.md S4 —
                          standards/AUDIT_PROMPT.md — output to
                          audit/PHYS-D14_AUDIT.md with severity
                          classifications CRITICAL/MAJOR/MODERATE/MINOR
                          and sections A–G; corrections as new
                          installments or dated errata, never silent
                          edits. Then update 00_metadata.json status
                          per audit outcome.
```

---

*End of Installment 10 — PHYS-D14 prose series complete. All 15 parts
drafted; audit stage pending.*
