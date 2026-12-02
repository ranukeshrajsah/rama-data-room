---
title: "D089 — X-Ray Crystallography and Diffraction"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D089_xray_crystallography_diffraction.md
document_type: document
last_reviewed: 2026-11-25
---
# D089 — X-Ray Crystallography and Diffraction
- Domain ID: D089
- Department: XVIII — Analytical, Instrumental and Research Technologies
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: additional quantitative worked examples and case studies)
- Authoring agent: R
- Status: draft
- Cross-references: D010, D008, D015, D022, D046, D083, D090

## 1. Definition and scope

X-ray crystallography is the determination of atomic and molecular
structure by analyzing the diffraction pattern produced when X-rays
interact with a crystalline solid. The technique exploits the fact
that X-ray wavelengths ($\sim 0.01$–$10\,\text{Å}$) are comparable to
interatomic distances in crystals, so the crystal acts as a
diffraction grating for X-rays.

X-ray crystallography is the single most important method for
determining the three-dimensional structures of proteins, nucleic
acids, and small molecules. It has produced the vast majority of
entries in the Protein Data Bank (PDB) and is indispensable for
structure-based drug design, materials characterization, and
fundamental chemistry. This treatise covers the physics of X-ray
scattering, the crystallographic equations, the experimental methods,
and the interpretation of diffraction data.

## 2. History

- **Max von Laue** (1912) hypothesized that X-rays are
  electromagnetic waves and predicted diffraction by crystals; his
  experiment with **Friedrich** and **Knipping** on zinc blende
  confirmed the hypothesis. Laue received the 1914 Nobel Prize.
- **William Henry Bragg** and **William Lawrence Bragg** (father and
  son, Cambridge, 1913) developed the Bragg law and used it to
  determine crystal structures; both received the 1915 Nobel Prize.
- **The Braggs** determined the structures of NaCl, diamond, and
  other simple crystals, establishing the field.
- **Linus Pauling** used X-ray crystallography to determine protein
  secondary structures (α-helix, β-sheet) in the 1930s–50s; he
  received the 1962 Nobel Prize.
- **Dorothy Hodgkin** determined the structures of penicillin,
  vitamin B₁₂, and insulin using X-ray crystallography; she received
  the 1964 Nobel Prize.
- **Robert Huber, Aaron Klug, and others** developed methods for
nucleic acid crystallography; **Ramakrishnan, Steitz, and Yonath**
  determined ribosome structures by X-ray crystallography and
  received the 2009 Nobel Prize.
- **Modern synchrotron sources** (third-generation, 1990s–present)
  have dramatically increased intensity, enabling time-resolved
  crystallography, serial femtosecond crystallography (SFX), and
  crystallography of smaller crystals.

## 3. Physics of X-ray scattering

### 3.1 X-ray production

X-rays are produced by:

- **X-ray tubes**: high-energy electrons strike a metal target
  (Cu, Mo, Ag); bremsstrahlung produces a continuous spectrum and
  characteristic lines from inner-shell transitions (Cu Kα
  $\lambda = 1.5418\,\text{Å}$, Mo Kα $\lambda = 0.7107\,\text{Å}$).
- **Synchrotron radiation**: relativistic electrons in storage
  rings emit intense, tunable X-rays; third-generation sources
  provide brilliance $>10^{20}\,\text{photons s}^{-1}\,
  \text{mm}^{-2}\,\text{mrad}^{-2}\,\text{0.1\% BW}^{-1}$.
- **X-ray free-electron lasers (XFELs)**: produce femtosecond X-ray
  pulses of unprecedented intensity; enable serial femtosecond
  crystallography (SFX) of nanocrystals and radiation-sensitive
  samples.

### 3.2 Scattering from electrons

X-rays interact primarily with electrons (not nuclei). The
scattering factor of an atom is

$$f(s) = \int \rho(r)e^{2\pi i s\cdot r}\,d^3r$$

where $s = \sin\theta/\lambda$ is the scattering vector magnitude
and $\rho(r)$ is the electron density. For small angles, $f(s)$
decreases with increasing $s$; at $s = 0$, $f(0) = Z$ (atomic
number).

The total scattering from a crystal is the sum over all atoms:

$$F(\mathbf h) = \sum_j f_j(s)\,e^{2\pi i \mathbf h\cdot\mathbf r_j}$$

where $\mathbf h = (h,k,l)$ is the Miller index vector and
$\mathbf r_j$ is the position of atom $j$. $F(\mathbf h)$ is the
structure factor — the complex amplitude of the diffracted wave.

### 3.3 Bragg's law

The Bragg law describes diffraction from crystal planes:

$$n\lambda = 2d\sin\theta$$

where $n$ is an integer (order), $\lambda$ the X-ray wavelength,
$d$ the interplanar spacing, and $\theta$ the Bragg angle. In
crystallography, $n$ is absorbed into the Miller indices, so
each reflection $(hkl)$ has its own $d_{hkl}$.

For a cubic crystal with lattice parameter $a$:

$$d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}.$$

For general crystal systems, $d_{hkl}$ is computed from the unit
cell parameters ($a$, $b$, $c$, $\alpha$, $\beta$, $\gamma$) using
the reciprocal lattice.

### 3.4 Worked example — Bragg law and resolution-limit calculations

**Bragg angle for a known reflection.** Take FCC aluminium with
$a = 4.05\,$Å and Cu Kα radiation $\lambda = 1.5418\,$Å. For the
(111) reflection, $d_{111} = a/\sqrt{1^2+1^2+1^2} = 4.05/\sqrt{3}
= 2.338\,$Å. Then

$$\sin\theta = \frac{\lambda}{2d} = \frac{1.5418}{2\times2.338}
  = 0.3297 \;\Rightarrow\; \theta = 19.2^\circ,\quad 2\theta = 38.5^\circ.$$

This matches the well-known Al (111) powder line near
$2\theta \approx 38.5^\circ$ — a useful sanity check for any
powder-diffraction exercise.

**Highest-resolution reflection accessible.** The detector/angular
range limits $\theta_{max}$; the smallest accessible spacing is

$$d_{min} = \frac{\lambda}{2\sin\theta_{max}}.$$

For $\theta_{max} = 60^\circ$ (a typical 2θ range to ~120°),
$d_{min} = 1.5418/(2\times0.866) = 0.89\,$Å for Cu Kα — the
intrinsic resolution limit of the radiation, independent of
instrument. Using Mo Kα ($\lambda = 0.7107\,$Å) at the same angle
gives $d_{min} = 0.41\,$Å — one reason Mo is preferred for
small-molecule work where atomic resolution is needed, while Cu is
preferred for routine protein work where anomalous scattering
from S is exploited.

**Real-space ↔ reciprocal-space conversion.** The scattering
vector magnitude $s = \sin\theta/\lambda = 1/(2d)$; a reflection
at $d = 2.0\,$Å corresponds to $s = 0.25\,$Å⁻¹. Since
$\lambda = 1.5418\,$Å, the corresponding Bragg angle is
$\sin\theta = \lambda s = 0.385$, $\theta = 22.7^\circ$. This
conversion is used constantly when indexing diffraction images.

### 3.5 Worked example — structure factors of rock-salt NaCl

The structure factor
$F(\mathbf h) = \sum_j f_j(s)\,e^{2\pi i\mathbf h\cdot\mathbf r_j}$
is easiest to appreciate by direct evaluation. Take NaCl in the
rock-salt (B1) structure: fcc lattice, Na at
(0,0,0), (0,½,½), (½,0,½), (½,½,0) and Cl at
(½,½,½), (½,0,0), (0,½,0), (0,0,½) — i.e., two interpenetrating
fcc sublattices offset by (½,½,½).

**Reflection (200).** Phases $2\pi i(hx+ky+lz)$ with (h,k,l)=(2,0,0):

- Na atoms: all four give $hx+ky+lz$ = integer → each phase = 1;
  sum = $4f_{Na}$.
- Cl atoms: each has x or equivalent contributing $2\times\tfrac12
  = 1$ → phase $e^{2\pi i} = 1$; sum = $4f_{Cl}$.

So $F(200) = 4(f_{Na} + f_{Cl})$ — large, allowed.

**Reflection (111).** Na atoms: phases sum to $4f_{Na}$ as above;
Cl atoms each have $h x + k y + l z$ = 1.5 or 0.5 → $e^{2\pi i\cdot
1.5} = e^{3\pi i} = -1$ and $e^{2\pi i\cdot 0.5} = e^{\pi i} = -1$;
every Cl contribution is −1, sum = $-4f_{Cl}$. Thus

$$F(111) = 4f_{Na} - 4f_{Cl} = 4(f_{Na} - f_{Cl}).$$

This is *allowed* but weaker than F(200) — and since Na (Z=11) and
Cl (Z=17) have similar scattering factors, $f_{Na} - f_{Cl}$ is
small: the (111) reflection of NaCl is weak. This is why rock-salt
structures show strong even-indexed reflections and weak/odd
intensity ratios — the classic signature used to identify the
structure type from a powder pattern.

**Reflection (110).** Mixed parity: Na contributions give
phases of +1 and −1 that cancel pairwise (two atoms at phase 0,
two at phase π → sum = 0); same for Cl. $F(110) = 0$ — *systematically absent*. The rule that emerges: **NaCl-type reflections are present only when h,k,l are all even or all odd** — the same selection rule as fcc, but the (111) intensity is modulated by the *basis* (the Cl offset), which is how the structure factor encodes atomic positions, not just lattice symmetry.

This calculation is the conceptual heart of crystallography: the
measured intensities $I_{hkl} \propto |F_{hkl}|^2$ are the squared
magnitudes of exactly these sums, and every structure-solution
method is ultimately an attempt to recover the phases of $F_{hkl}$
from these magnitudes.

### 3.6 Worked example — the Debye–Waller factor and why high-resolution data die

Real atoms are not point scatterers at fixed positions; they
vibrate thermally, and the diffraction from a vibrating atom is
reduced relative to a stationary one. The effect is parameterized
by the Debye–Waller factor $B$ (related to mean-square displacement
$\langle u^2\rangle$ by $B = 8\pi^2\langle u^2\rangle$, §4.3), which
multiplies the scattering factor:

$$f_j(s) \rightarrow f_j(s)\,e^{-B(\sin\theta/\lambda)^2}.$$

For a protein atom with typical $B \approx 30\,\text{Å}^2$:

- At low resolution ($\sin\theta/\lambda = 0.1\,\text{Å}^{-1}$,
  $d \approx 5\,$Å): attenuation $= e^{-30\times0.01} = e^{-0.3}
  \approx 0.74$ — barely matters.
- At medium resolution ($\sin\theta/\lambda = 0.25\,\text{Å}^{-1}$,
  $d \approx 2\,$Å): $e^{-30\times0.0625} = e^{-1.875} \approx 0.15$
  — the reflection is ~7× weaker than a static atom would give.
- At high resolution ($\sin\theta/\lambda = 0.4\,\text{Å}^{-1}$,
  $d \approx 1.25\,$Å): $e^{-30\times0.16} = e^{-4.8} \approx
  0.008$ — essentially gone.

This is the quantitative reason protein data "fade out" at high
resolution: thermal motion attenuates the high-angle reflections
exponentially. It also explains why cryo-cooling (100 K) improves
diffraction — it reduces $\langle u^2\rangle$ and hence $B$,
shifting the falloff to higher resolution. Flexible loops and
side chains have $B > 60\,\text{Å}^2$ and their density is
invariably the first to disappear — which is why "disordered"
regions of proteins are rarely seen even in good maps.

## 4. Crystallography — symmetry and lattices

### 4.1 The 14 Bravais lattices

Crystals are classified into 7 crystal systems (triclinic,
monoclinic, orthorhombic, tetragonal, trigonal, hexagonal,
cubic), which subdivide into 14 Bravais lattices based on lattice
centering (primitive, body-centered, face-centered, base-centered).

### 4.2 The 230 space groups

Combining point-group symmetry (32 point groups) with lattice
translations gives 230 space groups. Each space group specifies
the symmetry operations (rotations, reflections, screw axes, glide
planes) that relate equivalent atoms in the crystal. The space
group is essential for structure solution and refinement.

### 4.3 The unit cell

The smallest repeating unit of the crystal is the unit cell,
containing $Z$ molecules (or asymmetric units). The asymmetric
unit is the smallest part of the molecule not related by symmetry
to other parts; applying the space-group symmetry operations to
the asymmetric unit generates the full unit cell.

Unit cell contents are described by:
- **Fractional coordinates** $(x,y,z)$ for each atom.
- **Occupancy**: fraction of unit cells containing the atom at
  that position (typically 1.0 for ordered atoms, <1.0 for
  disordered sites).
- **Temperature factor (B-factor)**: measures thermal vibration;
  $B = 8\pi^2\langle u^2\rangle$ where $\langle u^2\rangle$ is the
  mean-square displacement.

## 5. Diffraction experiment

### 5.1 Crystal mounting and data collection

A single crystal (typically $0.05$–$0.5\,\text{mm}$) is mounted
on a goniometer and rotated while exposed to the X-ray beam.
Modern instruments use area detectors (CCD, CMOS, or pixel
array) to record diffraction images.

Data collection strategies:
- **Rotation method**: crystal rotated about one or more axes;
  each image covers a small angular range ($0.5$–$2^\circ$).
- **Oscillation method**: similar to rotation but with finer
  angular steps.
- **Multi-wavelength anomalous diffraction (MAD)**: data collected
  at several wavelengths near an absorption edge for phasing.
- **Serial femtosecond crystallography (SFX)**: thousands of
  nanocrystals are injected through an XFEL beam; each crystal
  is destroyed by the pulse but diffraction is recorded before
  destruction ("diffraction before destruction").

### 5.2 The Ewald sphere

The Ewald sphere construction relates reciprocal-space points
$(hkl)$ to the diffraction condition. The sphere has radius
$1/\lambda$ and is centered at the origin of reciprocal space;
diffraction occurs when a reciprocal lattice point lies on the
sphere surface.

### 5.3 Systematic absences

Certain reflections are systematically absent due to symmetry:
- **Glide planes**: reflections with certain indices are absent
  (e.g., $h0l$ absent when $h+l$ odd for an $n$-glide).
- **Screw axes**: reflections with certain indices are absent
  (e.g., $00l$ absent when $l$ not divisible by 4 for a $4_1$
  screw axis).

These absences help determine the space group.

### 5.4 Data-quality metrics — worked example

A complete data set is more than a list of intensities; the
metrics below define whether it supports a reliable structure.

**Multiplicity and completeness.** Multiplicity is the average
number of times each unique reflection is measured (redundancy);
completeness is the fraction of possible reflections in the
resolution range actually observed. For a typical protein data set,
multiplicity ~4–8 and completeness >95% in the outer shell are
desirable; lower multiplicity is acceptable for strong reflections
but degrades the weakest high-resolution data.

**Rmerge (or Rsym).** For $n_i$ measurements of reflection $i$
with mean $\langle I_i\rangle$:

$$R_{merge} = \frac{\sum_h\sum_i |I_{h,i} - \langle I_h\rangle|}
  {\sum_h\sum_i I_{h,i}}.$$

Worked example: two measurements of the same reflection give
$I = 100$ and $I = 110$ (mean 105): contribution to numerator is
$|100-105|+|110-105| = 10$, denominator $210$. Summed over all
reflections, typical good data sets give $R_{merge} < 10\%$ in the
low-resolution shells rising to 30–60% in the highest shell;
values above ~60% in the outer shell usually mean the resolution
cutoff should be lowered.

**I/σ(I) and CC1/2.** $I/\sigma(I)$ is the signal-to-noise of each
reflection; shells where mean $I/\sigma(I) < 2$ contribute mostly
noise. The correlation coefficient between two half-datasets
(CC1/2) is the modern resolution criterion: the cutoff is placed
where CC1/2 falls to ~0.5–0.6 (the exact threshold varies with
field and is debated; commonly ~0.5 is used). A data set with
CC1/2 = 0.9 at 2.5 Å and 0.4 at 2.0 Å should be truncated at
~2.3–2.5 Å despite nominally "measuring" to 2.0 Å.

**Absorption and radiation damage.** Metrics like $R_{int}$ after
scaling and the decay of $I/\sigma(I)$ across wedges indicate
radiation damage; for cryo-cooled crystals damage is slowed but
not eliminated, motivating dose budgeting and serial methods.

### 5.5 Worked example — indexing and systematic absences

**Indexing.** Given a diffraction spot at $2\theta = 38.5°$ from
Cu Kα radiation ($\lambda = 1.5418\,$Å):
$\sin\theta = \sin(19.25°) = 0.3297$, so
$d = \lambda/(2\sin\theta) = 1.5418/0.6594 = 2.338\,$Å. If the
crystal is FCC with $a = 4.05\,$Å, the reflection satisfying
$d_{hkl} = a/\sqrt{h^2+k^2+l^2} = 2.338$ is $(111)$ —
$\sqrt{3} = 1.732$, $4.05/1.732 = 2.338$ ✓. A second spot at
$2\theta = 44.7°$ gives $d = 2.024\,$Å $= a/2$ → $(200)$. The
ratio $d_{111}/d_{200} = \sqrt{4/3} = 1.155$ confirms the cubic
cell and allows the lattice to be indexed unambiguously.

**Systematic absences.** In a $P2_1/c$ space group, the $2_1$ screw
axis along $b$ makes $0k0$ reflections absent for odd $k$, and the
$c$-glide makes $h0l$ absent for odd $l$. A data set showing
systematically weak/absent $0k0$ (k odd) and $h0l$ (l odd) peaks
thus points to $P2_1/c$ rather than $P2/c$ or $C2/c$ — the
space-group determination step that precedes phasing.

### 5.6 Case study — from raw images to a usable data set: scaling, merging, and the resolution decision

A diffraction experiment produces thousands of images containing
millions of pixel measurements; the "data set" used for structure
solution is a much smaller table of unique structure-factor
amplitudes. The reduction pipeline is where most data-quality
information lives.

**Step 1 — spot finding and integration.** Each Bragg spot on each
image is fit to a 2D profile; its summed intensity and centroid
position are recorded along with the crystal orientation at that
wedge. Reflections are assigned Miller indices by the indexing
procedure of §5.5 — a process that fails or gives multiple
solutions when the crystal is twinned, the cell is wrong, or the
spot pattern is too sparse (typical for very small or weakly
diffracting crystals).

**Step 2 — scaling.** The same reflection is measured on many
images at different crystal orientations, doses, and absorption
paths. A scaling model (typically an exponential decay in dose plus
a smooth function of resolution and rotation angle) brings all
measurements of reflection $hkl$ onto a common scale. Partial
specific absorption is corrected using the crystal face indices
and the linear absorption coefficient of the crystal.

**Step 3 — merging and quality metrics.** Symmetry-equivalent
measurements are merged; $R_{merge}$, $I/\sigma(I)$, and CC1/2 (§5.4)
are computed in resolution shells. The resolution cutoff is chosen
where CC1/2 falls below ~0.5–0.6 — *not* at the nominal detector
limit. A data set "to 1.9 Å" with CC1/2 = 0.3 in the outer shell
contains mostly noise there; truncating to 2.2 Å where CC1/2 = 0.7
gives a more honest, more useful data set.

**Step 4 — the decision tree.** If $R_{merge}$ is high but CC1/2 is
acceptable, the problem is usually non-isomorphism between wedges
(radiation damage) rather than weak data; if completeness is low in
a particular resolution shell, the rotation range or strategy was
insufficient and more wedges should be collected. If both are fine
but the Wilson plot (§6.5) shows anomalous statistics, suspect
twinning — a different problem requiring different software, not
more data.

This pipeline is why "we collected data to X Å" is meaningless
without the accompanying $R_{merge}$, completeness, and CC1/2
values; the metrics, not the nominal resolution, determine whether
a structure determination is reliable.

### 5.7 Case study — recognizing and handling twinning

Twinning occurs when a crystal is an intergrowth of two or more
individuals related by a symmetry operation that is *not* part of
the crystal's true space group — the diffraction pattern then
contains contributions from both domains and the data cannot be
indexed as a single lattice.

**Detection.** The classic signs: (i) indexing fails or gives an
implausibly large cell (a twinned orthorhombic crystal may index
as monoclinic with $a' \approx a + c$); (ii) systematic absences
appear "violated" — reflections that should be absent have
significant intensity; (iii) the Wilson statistics are anomalous
(too many weak reflections — the cumulative $\langle|E^2-1|\rangle$
disagrees with the space group's expectation); (iv) $R_{merge}$
is high despite good $I/\sigma(I)$.

**Types.** *Merohedral twinning* — the twin operator is a symmetry
operation of the lattice but not of the point group (e.g., a
P3 crystal twinned by a 2-fold axis); all reflections overlap.
*Pseudo-merohedral twinning* — the twin operator is only
approximate (e.g., monoclinic β ≈ 90° mimicking orthorhombic);
reflections partially overlap. *Non-merohedral* — different
lattice; spots split visibly on the detector.

**Quantitation.** The twin fraction $\alpha$ is the fraction of
the crystal in the major domain; intensities are modeled as
$I_{obs} = (1-\alpha)I_{domain1} + \alpha I_{domain2}$. For a
perfectly twinned crystal ($\alpha = 0.5$), phasing becomes much
harder because the anomalous signal is diluted and the
reciprocal-space overlap destroys phase information for many
reflections.

**Handling.** If $\alpha$ is small (<0.2), detwinning software
(e.g., using the twin law) can recover usable data. If $\alpha \approx
0.5$, the crystal is essentially useless for phasing — the only
remedy is to grow different crystals or use methods less sensitive
to twinning (e.g., molecular replacement with a good model, or
SFX where each nanocrystal is a single domain). Twinning is
particularly common in protein crystallography of membrane
proteins and in small-molecule polymorph screening — a "failed"
crystallization is sometimes actually a twinning problem that a
different cryoprotectant or temperature would solve.

### 5.8 Friedel's law, anomalous scattering, and why they matter

**Friedel's law.** In the absence of anomalous scattering,
$F_{-h-k-l} = F_{hkl}^*$ (the complex conjugate), so
$|F_{-h-k-l}| = |F_{hkl}|$ — the two reflections related by
inversion through the origin (a "Friedel pair") have identical
intensities. This is why a diffraction pattern is always
centrosymmetric in intensity, even for a non-centrosymmetric
crystal, and why the *handedness* of a structure cannot be
determined from intensities alone in the absence of anomalous
scattering.

**Breaking Friedel's law.** When atoms absorb X-rays (anomalous
scattering, §6.6), the scattering factor becomes complex,
$f_j = f_j^0 + f_j' + if_j''$, and the equality fails:
$|F_{-h-k-l}| \neq |F_{hkl}|$ by an amount proportional to $f''$.
The Bijvoet pairs (the Friedel mates) now differ in intensity by
~3–5% — small, but measurable and, crucially, *systematic*: the
sign of the difference encodes the hand of the structure.

**Why this enables phasing.** The anomalous differences provide
phase information directly: $|F_{hkl}| - |F_{-h-k-l}|$ is
proportional to $\sin(\phi_{hkl} - \phi_{-h-k-l})$ times the
anomalous scattering contribution. For a crystal with known heavy-
atom positions (SeMet, halides), this gives approximate phases for
all reflections — the basis of SAD phasing (§6.6–6.7). It also
explains why *all* phasing methods ultimately exploit either this
anomalous breakdown (SAD/MAD), molecular replacement (a known
model supplies phases), or statistical phase relationships
(direct methods).

**Practical consequence.** Friedel's law is why merging equivalents
in data reduction treats $I_{hkl}$ and $I_{-h-k-l}$ as the same
measurement — they are, to within the tiny anomalous difference.
When anomalous data are needed, Friedel pairs must be kept
*separate* during scaling (an "anomalous" or "Bijvoet" dataset),
which is why synchrotron beamlines and careful data-collection
strategies exist specifically for phasing experiments.

## 6. Structure solution and refinement

### 6.1 The phase problem

Diffraction experiments measure only the intensities $I_{hkl}$,
which are proportional to $|F_{hkl}|^2$. The phases of $F_{hkl}$
are lost. Recovering the phases is the "phase problem" — the
central challenge of crystallography.

### 6.2 Phasing methods

- **Molecular replacement**: use a known structure (homologous
  protein, fragment) as a search model; rotate and translate it
  to fit the observed intensities. Most common for proteins with
  known folds.
- **Isomorphous replacement**: introduce heavy atoms (e.g., Hg,
  Pt, lanthanides) and measure intensity changes; the differences
  reveal phases. Historically important but requires isomorphous
  crystals.
- **Anomalous scattering (MAD/SAD)**: exploit wavelength-dependent
  changes in scattering factors near an absorption edge; the
  anomalous differences provide phase information. Standard for
  proteins containing Se (selenomethionine) or heavy atoms.
- **Direct methods**: use statistical relationships among
  structure factors to deduce phases directly; works for small
  molecules (<~1000 atoms) with atomic resolution.
- **Charge flipping / dual-space methods**: iterative algorithms
  that alternate between real and reciprocal space.

### 6.3 Refinement

Once phases are estimated, the structure is refined by minimizing
the difference between observed and calculated structure factors:

$$R = \frac{\sum |F_{obs} - F_{calc}|}{\sum |F_{obs}|}$$

where $F_{calc}$ is computed from the atomic model. The refinement
adjusts atomic positions, occupancies, and temperature factors to
minimize $R$ (typically $R < 20\%$ for good structures).

The free $R$-factor ($R_{free}$) uses a subset of reflections
excluded from refinement to validate the model; $R_{free}$ should
be within ~5% of $R$ for a correct structure.

### 6.4 Electron density maps

The refined phases and amplitudes give the electron density map:

$$\rho(x,y,z) = \frac{1}{V}\sum_{hkl} F_{hkl}e^{-2\pi i(hx+ky+lz)}$$

where $V$ is the unit cell volume. The map shows where electrons
are concentrated; atoms are placed at density peaks. Resolution
is reported as the minimum $d_{hkl}$ included; atomic resolution
is ~$1.5$–$2.0\,\text{Å}$, near-atomic is $2.0$–$3.0\,\text{Å}$.

### 6.5 Worked example — R-factor arithmetic and validation metrics

**Computing R.** Suppose five reflections have observed and
calculated structure-factor amplitudes:

| hkl | $F_{obs}$ | $F_{calc}$ | $|F_{obs}-F_{calc}|$ |
|-----|-----------|------------|----------------------|
| 100 | 10.0 | 9.5 | 0.5 |
| 110 | 20.0 | 21.0 | 1.0 |
| 111 | 15.0 | 14.0 | 1.0 |
| 200 | 30.0 | 29.0 | 1.0 |
| 210 | 25.0 | 24.0 | 1.0 |

Then $R = \sum|F_{obs}-F_{calc}|/\sum|F_{obs}| = 4.5/100 = 4.5\%$
— far below the typical $R < 20\%$ acceptance threshold for a good
protein structure, illustrating that R measures *average* agreement
and that a handful of well-fit reflections can dominate the sum.

**R_free validation.** Because refinement minimizes R, an
independent check is essential: ~5–10% of reflections are flagged
*free* before refinement and excluded from the least-squares
minimization. For a correct model, $R_{free}$ tracks $R$ within
~5 percentage points (e.g., $R = 18\%$, $R_{free} = 22\%$); a
large gap ($R_{free} - R \gtrsim 5\%$) signals overfitting —
excess parameters fitting noise — and the model should be
simplified (fewer waters, restrained B-factors, lower resolution
cutoff).

**Wilson statistics.** The Wilson plot — $\langle I_{hkl}\rangle$
binned by resolution shell versus $\sin\theta/\lambda$ — tests data
quality and scaling. The expected falloff is
$\langle I\rangle \propto \sum_j f_j^2 \exp(-2B(\sin\theta/\lambda)^2)$;
the fitted slope gives the overall isotropic temperature factor B
and the intercept the scale factor. Deviations from Wilson
statistics (e.g., an excess of weak reflections at low resolution)
indicate twinning or pseudo-symmetry; the cumulative distribution
of normalized structure factors $\langle|E^2-1|\rangle$ (expected
0.736 for acentric, 0.968 for centric) and the L-test are standard
diagnostics (thresholds instrument- and space-group-dependent).

**Completeness effect.** Missing reflections (low completeness in
the highest-resolution shell) inflate R-factors and degrade map
quality; a structure refined to 2.0 Å with 95% completeness is
far more reliable than one "at" 1.8 Å with 60% completeness. This
is why data-collection strategies prioritize redundancy in the
weak high-resolution shells.

### 6.6 Worked example — anomalous scattering and phasing arithmetic

The anomalous scattering factor $f_j = f_j^0 + f_j' + i f_j''$ has
a dispersive ($f'$) and absorptive ($f''$) part that vary sharply
near an absorption edge. For phasing by SAD/MAD, the anomalous
differences between Bijvoet pairs $(F_{hkl}, F_{-h-k-l})$ carry
phase information proportional to $f''$.

**Worked estimate.** For selenomethionine (Se edge, $\lambda
\approx 0.979\,$Å): $f''_{Se} \approx 3.8$ electrons at the peak
(approximate literature value, unverified), versus the Se total
scattering $f^0 \approx 34$ electrons at $s=0$. The anomalous
signal is thus ~10% of the Se scattering — small per atom, but a
protein with ~10 SeMet residues gives measurable Bijvoet
differences on thousands of reflections, enough for SAD phasing.
This is why selenomethionine labeling (biosynthetic incorporation
of Se in place of S) is the workhorse of de novo protein
crystallography: it places a strong anomalous scatterer at
definable sites without heavy-atom derivatization.

**Why phases cannot be recovered directly.** The measured
intensity is $I_{hkl} = |F_{hkl}|^2$ — a real, non-negative
number. The phase $\phi_{hkl}$ is lost because the detector
measures energy flux, not the electromagnetic field amplitude
including phase. Any reconstruction must therefore supply phases
by other means (molecular replacement, anomalous differences,
direct methods, or iterative density modification such as solvent
flattening and histogram matching).

**Solvent flattening / density modification.** Once approximate
phases exist, iterative improvement exploits prior knowledge:
the solvent region should be flat (~0.33 e/Å³ for water), protein
regions should be protein-like, and histograms of electron density
should match expected atomic distributions. These constraints
(implemented in programs like RESOLVE, PHENIX Autosol/Phaser)
can extend phases to higher resolution than the anomalous signal
alone supports — the basis of experimental phasing pipelines.

### 6.7 Case study — SAD phasing of a selenomethionine protein, step by step

The standard de novo protein-structure pipeline, illustrated for a
30 kDa enzyme expressed with selenomethionine (SeMet) labeling:

**Step 1 — data collection at the Se edge.** Se K-edge absorption
is at λ ≈ 0.9794 Å (12.66 keV). Data are collected at the peak
wavelength where $f''_{Se}$ is maximal (~3.8 e⁻; §6.6). A single
wavelength suffices for SAD because the anomalous differences
between Bijvoet pairs $F_{hkl}$ and $F_{-h-k-l}$ encode phase
information directly; MAD (two or more wavelengths) was historically
needed before robust single-wavelength algorithms existed and is
still used when the anomalous signal is weak.

**Step 2 — anomalous signal assessment.** For each reflection, the
anomalous difference $|F_{hkl}| - |F_{-h-k-l}|$ is computed. With
~10 Se atoms per asymmetric unit, the mean anomalous difference is
~3–5% of the mean intensity — small, but measurable because it is
systematic (always the same sign pattern related to the Se
positions) rather than random noise. High multiplicity (≥4) is
essential to average out the noise.

**Step 3 — substructure solution.** The anomalous-difference
 Patterson map (the Fourier transform of the anomalous
differences squared) is computed; peaks in this map correspond to
vectors between Se atoms. With 10 Se sites, the Patterson has
~45 unique inter-site vectors — solvable by direct methods or
charge flipping because the substructure is small (~10 atoms).
The Se positions are found to ~1 Å accuracy.

**Step 4 — phase calculation and density modification.** With Se
positions known, anomalous scattering factors give approximate
phases for all reflections. Solvent flattening (the protein region
should have protein-like density, the solvent ~0.33 e/Å³ flat) and
histogram matching iterate the phases to higher resolution.

**Step 5 — model building and refinement.** The improved electron
density map (typically contoured at 1σ) is interpreted by fitting
amino-acid chains; the model is refined (§6.3) against the
observed amplitudes. Success is judged by R/R_free (~18–25%/22–28%
for a good 2–3 Å structure) and by the interpretability of the
density — secondary structure elements should be obvious in the
map.

**Why this pipeline dominates.** Before SeMet SAD (mid-1990s),
phasing required heavy-atom derivatization or molecular
replacement — both limiting. SAD made de novo structure
determination routine for any protein that can be expressed with
SeMet and crystallized; it underlies the explosive growth of the
PDB in the 2000s and remains the first-choice method when no
homologous model exists.

### 6.8 Case study — molecular replacement: finding a model in the data

When a protein has a known fold but no selenomethionine derivative,
molecular replacement (MR) is the phasing method of choice — it
uses a structurally similar protein as a search model.

**The problem.** MR must determine six rigid-body parameters: three
rotation angles and three translation components that place the
search model correctly in the unit cell. A brute-force search over
all rotations and translations is computationally impossible.

**The solution — rotation then translation.** The problem is split
into two stages using the Patterson function (the Fourier
transform of $|F|^2$, which contains only interatomic vectors and
is therefore independent of the lost phases):

1. **Rotation function.** The observed Patterson is compared to
   the Patterson calculated from the search model at all possible
   orientations; the orientation giving the highest correlation
   coefficient is the correct rotation. This works because
   rotation preserves the *internal* vectors of the model — only
   the orientation of those vectors relative to the crystal axes
   is unknown.

2. **Translation function.** With rotation fixed, the model is
   translated through the unit cell; the position giving the best
   agreement between observed and calculated structure-factor
   amplitudes (typically via a phased translation function using
   low-resolution phases) is the correct placement.

**Worked logic.** For a 25 kDa protein with a search model sharing
~40% sequence identity: the rotation function gives a clear peak
(RF = 4.2 vs noise ~3.0) at the correct orientation; the
translation function then places it. The initial phases from MR
are good enough for solvent flattening and model rebuilding;
refinement converges to R ~ 20%.

**When MR fails.** If the search model is too different (<20%
identity, or different fold), the rotation function gives no clear
peak and MR fails — the fallback is SeMet SAD (§6.7), heavy-atom
methods, or *ab initio* phasing (rare for proteins >1000 Da).
Partial structures (e.g., from NMR or homology modeling) can serve
as search models even when sequence identity is low, which is why
integrating computational structure prediction (AlphaFold,
cf. D046/D099) with crystallography has become a powerful hybrid
workflow.

### 6.9 Worked example — estimating twin fraction from "forbidden" intensities

For a merohedral twin, the observed intensity is the incoherent
sum over domains:

$$I_{obs} = (1-\alpha)\,I_{dom1} + \alpha\,I_{dom2},$$

where $\alpha$ is the fraction in domain 2. For reflections that
are *systematically absent or weak in domain 1* but strong in
domain 2 (e.g., reflections violating domain-1 screw/glide
conditions but allowed in the twin-related orientation), the
observed intensity is approximately $\alpha\,I_{dom2}$.

**Worked estimate.** A crystal refines poorly; inspection shows
weak but significant intensity on reflections that should be
absent for the assigned space group. For an untwinned isomorph
of the same compound, the "forbidden" reflection has expected
intensity $I_{expected} = 500$ (on the merged scale). The twinned
crystal shows $I_{obs} = 225$ for that reflection, so

$$\alpha \approx \frac{I_{obs}}{I_{expected}} = \frac{225}{500}
  \approx 0.45.$$

A twin fraction of ~0.45 is severe: nearly half the crystal is
the second domain, intensities are strongly corrupted, and
phasing by anomalous methods fails because the anomalous signal
from the two domains partially cancels (the twin-related
Bijvoet differences have opposite signs). Even $\alpha \approx
0.1$–$0.2$ measurably inflates $R$ factors and distorts
electron density.

**Refinement approach.** Rather than estimating $\alpha$ from
single reflections, the twin law is included in refinement:
$F_{calc}$ is computed as the intensity-weighted sum of the two
domain contributions, and $\alpha$ is refined as a parameter
constrained to 0–1 (typically reported with standard uncertainty,
e.g., $\alpha = 0.32(4)$). *Detwinning* — computationally
separating the two domain contributions using the twin law —
recovers usable intensities when $\alpha$ is small or moderate,
but at $\alpha \approx 0.5$ the information is irretrievably
mixed and new crystals are required. The practical lesson: a
"bad" dataset with violated systematic absences is often a
twinning problem solvable by re-refinement with the correct twin
law — a far cheaper fix than re-growing crystals.

### 6.10 Worked example — R_free gap, model bias, and the validation checklist

The refinement target $R = \sum|F_{obs}-F_{calc}|/\sum|F_{obs}|$
is minimized by adding parameters, so a low $R$ alone proves
nothing. The diagnostic that matters is the **R_free gap**:

$$\Delta R = R_{free} - R.$$

**Worked numbers.** A 2.3 Å structure refines to $R = 17.8\%$,
$R_{free} = 21.9\%$ → $\Delta R = 4.1\%$. This is acceptable:
$R_{free}$ should sit within ~2–5 percentage points of $R$ for a
well-behaved model, and both values are typical for a good
protein structure at this resolution. A model showing $R = 16\%$
but $R_{free} = 28\%$ ($\Delta R = 12\%$) is overfit — the
refinement is modeling noise, usually via too many waters,
unrestrained B-factors, or incorrect alternate conformations.

**Systematic bias checks.** Beyond R-factors, validation uses:

- **Ramachandran plot**: >95% of residues in favored regions for
  a good model; outliers flag modeling errors.
- **Rotamer/side-chain outliers and clashscore**: steric
  impossibilities indicate wrong conformation or sequence
  register shift.
- **Real-space correlation (RSRZ)**: per-residue agreement
  between model and density; RSRZ > 2 flags residues whose
  model does not match the map — often disordered regions
  modeled anyway.
- **Geometry vs dictionary**: bond lengths/angles within ~4σ of
  ideal values; deviations signal overfitting to noisy density.

**Resolution-dependent expectations.** At 3.5 Å, side chains are
often placed by geometry rather than density and $R_{free}$
~25–30% is normal; at 1.5 Å, $R$ ~15% and clear water networks
are expected. Reporting "R/R_free" without resolution, completeness,
and twinning status is meaningless — the numbers only have
meaning inside the full data-quality context of §5.4.

## 7. Applications

### 7.1 Protein crystallography

X-ray crystallography has determined the structures of tens of
thousands of proteins, nucleic acids, and protein–ligand
complexes. Key applications:

- **Structure-based drug design**: rational design of inhibitors
  by fitting molecules into binding sites.
- **Enzyme mechanism**: visualization of catalytic residues and
  reaction intermediates.
- **Protein–protein interactions**: understanding signaling,
  immune response, and disease mechanisms.
- **Membrane proteins**: structures of GPCRs, ion channels, and
  transporters (though crystallization is difficult).

### 7.2 Small-molecule crystallography

X-ray crystallography is the definitive method for determining the
structures of small organic and inorganic molecules, including:

- **Absolute configuration**: determination of stereochemistry
  (R/S) using anomalous scattering.
- **Polymorphism**: identification of different crystal forms of
the same compound (important for pharmaceuticals).
- **Supramolecular chemistry**: structures of host–guest complexes,
  coordination polymers, and molecular crystals.

### 7.3 Materials science

- **Inorganic crystals**: structures of minerals, ceramics,
  semiconductors, and catalysts.
- **Thin films and surfaces**: grazing-incidence diffraction
  (GIXRD) for surface and thin-film structures.
- **Time-resolved crystallography**: observation of structural
  changes during reactions (e.g., photosynthesis, enzyme catalysis)
  using pump–probe techniques.

### 7.4 Powder diffraction

When single crystals are unavailable, powder diffraction is used.
The powder pattern is a superposition of all possible Bragg
reflections; the positions and intensities are analyzed by
Rietveld refinement to determine crystal structure, phase
composition, and crystallite size.

The Scherrer equation relates peak broadening to crystallite size:

$$D = \frac{K\lambda}{\beta\cos\theta}$$

where $D$ is crystallite size, $K$ a shape factor (~0.9), $\beta$ the
peak width in radians, and $\theta$ the Bragg angle.

### 7.5 Worked example — Scherrer size and Rietveld refinement

**Scherrer crystallite size.** Suppose a powder sample shows the
(111) reflection of FCC metal at $2\theta = 38.5°$ ($\theta =
19.25°$) with a FWHM of $\beta = 0.50° = 8.7\times10^{-3}\,$rad,
using Cu Kα ($\lambda = 1.5418\,$Å):

$$D = \frac{0.9\times1.5418}{8.7\times10^{-3}\times\cos(19.25°)}
  = \frac{1.3876}{8.7\times10^{-3}\times0.9440}
  = \frac{1.3876}{8.21\times10^{-3}} \approx 169\,\text{Å}
  \approx 17\,\text{nm}.$$

Interpretation caveats: the Scherrer formula assumes size-only
broadening; microstrain, instrument broadening, and stacking faults
also broaden peaks, so the result is an *upper bound*-ish estimate
that should be corrected by measuring a line-profile standard
(e.g., LaB₆ or Si) to deconvolute instrumental width. Peaks below
~20 nm broaden beyond easy measurement — consistent with the fact
that nanocrystalline materials give characteristically broad,
low-intensity powder patterns.

**Rietveld refinement worked logic.** For a two-phase mixture, the
observed profile is a weighted sum:

$$y_i^{calc} = \sum_p w_p\sum_h I_{h,p}\,G(2\theta_i - 2\theta_{h,p})
  + \text{background},$$

where $w_p$ is the weight fraction of phase $p$ and $G$ a peak-shape
function (pseudo-Voigt: Lorentzian size + Gaussian strain
broadening). Refinement minimizes
$\chi^2 = \sum_i w_i(y_i^{obs} - y_i^{calc})^2$ over cell
parameters, atomic positions, occupancies, B-factors, and peak
profiles simultaneously. A good fit gives $R_{wp} < 10\%$ and a
flat difference curve; systematic misfits at specific $2\theta$
values indicate wrong space group, preferred orientation, or a
missing phase. Quantitative phase analysis (Rietveld QPA) reports
weight fractions with ~1–2 wt% accuracy for major phases —
instrument- and sample-dependent.

### 7.6 Case study — absolute configuration and polymorph screening in small-molecule crystallography

Two of the most common small-molecule questions are "which
enantiomer is this?" and "which polymorph is this?" — both
answered directly by single-crystal XRD.

**Absolute configuration (Flack parameter).** For a chiral
molecule crystallizing in a non-centrosymmetric space group, the
two enantiomorphic structures give *different* calculated
intensities only through anomalous scattering. The Flack parameter
$x$ is refined alongside the model: $x = 0$ means the model has
the correct absolute hand, $x = 1$ means it is inverted, and
intermediate values indicate racemic twinning or disorder.

Worked logic: a chiral alcohol (e.g., a menthol derivative) is
crystallized; the structure refines to $R = 4.2\%$ with Flack
$x = 0.08(12)$ — i.e., $x$ is statistically indistinguishable
from 0 (the standard uncertainty in parentheses), confirming the
(R)-configuration.

**The honest caveat.** Flack determination is only as good as the
anomalous signal. For a molecule containing only C, H, O, N, the
anomalous scattering at Cu Kα (8.05 keV) is very weak because the
relevant absorption edges (O K-edge ≈ 0.54 keV, N K-edge ≈ 0.40
keV) lie far *below* the X-ray energy — $f''$ is small and the
Bijvoet differences approach the noise floor. Reliable Flack
parameters therefore require either (i) a heavier atom in the
molecule (S, Cl, Br, I give measurable anomalous scattering at
Cu or Mo Kα), (ii) a heavy-atom derivative or co-crystallized
counterion, or (iii) data collected at a synchrotron wavelength
tuned near an absorption edge. For purely light-atom molecules,
absolute configuration is better established by chemical
correlation, by VCD/ORD spectroscopy, or by anomalous-dispersion
crystallography of a derivative — the method exists precisely
because the anomalous signal must come from somewhere.

**Polymorph identification.** The same molecule can crystallize in
multiple forms (polymorphs) with different unit cells, packing, and
properties — critical for pharmaceuticals where bioavailability
depends on the solid form. PXRD patterns of two polymorphs of the
same compound are *completely different* even though the molecular
structure is identical: the differences are in the lattice and
packing, not the molecule. A single-crystal structure of each
polymorph gives the definitive answer; PXRD is the rapid screen
(see §7.7).

### 7.7 Case study — powder phase identification and quantitative phase analysis

**Phase identification.** Given a PXRD pattern of an unknown
mixture, the first step is matching the strongest peaks to
reference patterns (ICDD PDF database). Example: a mineral sample
shows its three strongest lines at 2θ = 28.4°, 47.3°, 56.1°
(Cu Kα). Converting to d-spacings:

$$d = \frac{\lambda}{2\sin\theta}: \quad
d_{111} = 3.14\,\text{Å},\quad d_{220} = 1.92\,\text{Å},\quad
d_{311} = 1.64\,\text{Å}.$$

These match silicon (a = 5.431 Å, diamond cubic):
$d_{111} = a/\sqrt{3} = 3.136$ Å ✓, $d_{220} = a/\sqrt{8} = 1.920$
Å ✓, $d_{311} = a/\sqrt{11} = 1.637$ Å ✓. The pattern is
identified as Si — and the *absence* of additional strong lines at
other positions rules out SiO₂ (quartz), which would show a much
more complex pattern.

**Quantitative phase analysis (Rietveld QPA).** For a two-phase
mixture, the Rietveld refinement (§7.5) fits both phases
simultaneously and reports weight fractions. A cement sample
containing alite (Ca₃SiO₄), belite (Ca₂SiO₄), and gypsum
(CaSO₄·2H₂O) gives three sets of overlapping peaks; the refined
weight fractions might be reported as 55% alite, 20% belite,
15% gypsum, 10% other — the basis of cement quality control. The
accuracy (~1–2 wt% for major phases) depends on the quality of the
structural models used; using generic "default" structures for
complex solid solutions degrades the quantitation.

**Limitations.** Amorphous phases give no Bragg peaks — a
completely amorphous sample produces only a broad hump and cannot
be quantified by Rietveld (it is "invisible" to PXRD). Preferred
orientation in plate-like or needle-like crystals distorts
intensities and biases QPA. And phases below ~2–5 wt% are often
undetectable — below the detection limit of the method.

### 7.8 Case study — time-resolved Laue crystallography: watching a reaction happen

**Goal:** observe the structural change in a protein as it
catalyzes a reaction — e.g., the photochemical isomerization of a
chromophore or the first step of an enzyme mechanism.

**The problem with conventional crystallography.** A standard
diffraction experiment takes seconds to hours per dataset; the
reaction of interest happens in picoseconds to milliseconds.

**Laue method.** Instead of monochromatic radiation, a *broadband*
(wavelength range ~0.5–2.5 Å) X-ray beam is used. Each reflection
then diffracts at whatever wavelength satisfies Bragg's law for
its $d$-spacing — a single still image records *all* reflections
simultaneously, giving a complete dataset in one shot (~10–100 fs
with an XFEL, or ~10–100 ms with a synchrotron).

**Pump–probe.** A laser pulse "pumps" the reaction (e.g., photo-
dissociates a ligand or triggers a conformational change); after a
controlled delay, the Laue image "probes" the structure at that
time point. Repeating at many delays gives a time series of
electron-density maps.

**Analysis.** Difference maps ($F_{pump} - F_{probe}$, computed as
$F_{obs,pump} - F_{obs,probe}$) reveal which atoms moved. For a
photodissociation experiment, negative density appears where the
ligand was and positive density where it went — directly visualizing
the reaction coordinate.

**Why it matters.** Time-resolved crystallography has captured
intermediates in photosynthesis (the S-state transitions of the
oxygen-evolving complex), in rhodopsin photoactivation, and in
enzyme catalysis — structures that cannot be trapped by
cryogenic methods because they exist only transiently. Combined
with serial femtosecond crystallography (SFX, §10), it extends
crystallography from static structures to molecular movies — the
frontier of structural biology.

### 7.9 Worked example — data-collection strategy: images, wedges, and dose budget

**Rotation coverage.** In the rotation method each image covers a
small oscillation range $\Delta\phi$ (typically 0.5–1°). Because
the Ewald sphere rotates through reciprocal space, a total wedge
of ~180° records essentially all reflections in the unique
reciprocal-space region for most space groups; higher-symmetry
crystals need less, anomalous phasing needs both Friedel mates
(see §5.8), and low-symmetry or twinned cases need 360° or
multiple crystals.

**Worked estimate.** For $\Delta\phi = 0.5°$ per image, a 180°
wedge needs $N_{img} = 180/0.5 = 360$ images; at 0.5 s exposure
that is 180 s of beam time per wedge — cheap in beam time, but
each wedge deposits dose.

**Dose budget.** The absorbed dose is the critical constraint for
radiation-sensitive protein crystals. A crude estimate: a
synchrotron beam of $10^{12}$ photons s⁻¹ mm⁻² at 12 keV
($E_{ph} \approx 1.9\times10^{-15}$ J) delivers ~2×10⁻³ J s⁻¹
mm⁻². For a 0.1 mm³ crystal (mass ~1×10⁻⁴ g, density ~1), a
100 s wedge at full flux absorbs ~0.2 J → dose
$D \approx 0.2\ \mathrm{J}/10^{-7}\ \mathrm{kg} \approx
2\times10^{6}\ \mathrm{Gy} = 2\ \mathrm{MGy}$. The often-quoted
Henderson limit for cryo-cooled protein crystals is of order
$2\times10^{7}$ Gy for ~half the diffraction intensity to
survive (values vary by sample and are convention-dependent —
verify against current literature). Two consequences follow:
(i) ~10 wedges of full-flux data approach the damage limit, so
strategies attenuate the beam or use smaller wedges; (ii) the
*useful* dose is what matters, which is why serial methods
(SFX, §10) distribute the same total dose over thousands of
fresh nanocrystals and why dose-fractionation (splitting each
wedge into sub-wedges for radiation-damage correction) is
standard.

**Multiplicity trade-off.** Completeness requires coverage;
redundancy (multiplicity ~4–8) buys $R_{merge}$ statistics and
outlier rejection but costs dose. The optimal strategy collects
the minimum wedge set giving completeness >95% in the outer
shell at the target CC1/2 (§5.4), then adds wedges only if
$I/\sigma(I)$ in the highest shell is inadequate — because extra
multiplicity on noise does not create signal.

### 7.10 Case study — powder indexing ambiguity resolved by whole-pattern fitting

**Problem.** A microcrystalline sample gives a powder pattern
whose first peaks are at 2θ = 29.3°, 33.9°, 47.5°, 56.1° (Cu
Kα). Two candidate unit cells index the peaks within experimental
error: a cubic cell with $a = 3.16$ Å and a slightly distorted
tetragonal cell with $a = 3.15$, $c = 3.18$ Å.

**Why peak positions cannot decide.** The maximum difference in
$d$-spacing between the two cells is <0.5%, below the
instrumental peak-width and zero-shift uncertainty (~0.02° in
2θ). Both cells produce the same *positions* for the strong
reflections.

**How intensities decide.** The two cells predict different
relative intensities: the cubic cell gives a fixed
$I_{200}/I_{111}$ ratio set by the structure factor, while the
tetragonal distortion splits some cubic reflections into
near-degenerate pairs with different multiplicities — producing
measurable intensity differences and, crucially, weak
superstructure reflections (e.g., 00l with odd l) that are
absent in the cubic cell. A whole-pattern fit (Le Bail or
Rietveld) compares the *entire* observed profile — positions,
intensities, and peak shapes — against each model:

- Cubic model: $R_{wp} \approx 7\%$, flat difference curve.
- Tetragonal model: $R_{wp} \approx 16\%$, systematic misfits at
  the superstructure positions.

The refinement, not the indexing, is what assigns the cell —
which is why database matching (ICDD PDF) uses d-spacings *and*
intensities, and why "indexing" a powder pattern is only the
first of several discriminating steps. The same logic applies to
solid solutions and modulated structures, where superspace-group
models win only by fitting weak satellite reflections that no
conventional cell can produce.

### 7.11 Case study — modeling static disorder: split conformations and occupancy refinement

**Problem.** A protein side chain shows electron density split
between two lobes — a classic sign of static disorder (two
conformations) rather than thermal motion (which would give one
smeared lobe).

*Model.* The side chain is modeled as two alternate conformations
A and B with occupancies $g$ and $1-g$, each with its own atomic
positions and (usually restrained) B-factors. The calculated
structure factor is the occupancy-weighted sum:

$$F_{calc} = g\,F_A + (1-g)\,F_B.$$

*Worked refinement logic.* Initial single-conformer model:
$R = 22.4\%$, $R_{free} = 26.1\%$, and a strong positive
difference-density peak (+3.2σ) at the missing lobe — the model
is incomplete, not wrong. After splitting the side chain:
$g$ refines to 0.65(3), $R = 20.9\%$, $R_{free} = 24.3\%$. The
$R_{free}$ gap *narrows* from 3.7 to 3.4 percentage points —
the improvement is real, not overfitting, because the added
parameters are few (~6 atoms × 2 positions) and chemically
sensible.

*Cautions.* (i) Adding split atoms indiscriminately lowers $R$
while *raising* $R_{free}$ — the signature of overfitting; the
rule of thumb is that $R_{free}$ must improve along with $R$.
(ii) Occupancies should be restrained toward 0.5 when the two
conformations are chemically equivalent (e.g., alternate
rotamers of a symmetric group). (iii) Disordered solvent and
alternative conformations should be modeled last, after the
ordered structure is complete, and their occupancies reported
honestly — a structure with 20% of atoms disordered is not a
"2.0 Å structure" in the same sense as a fully ordered one;
validation reports (MolProbity, RSRZ outliers) specifically flag
disordered regions for scrutiny.

### 7.12 Worked example — Matthews coefficient: predicting solvent content from the unit cell

Before data collection, the Matthews coefficient gives a quick
sanity check on crystal contents:

$$V_m = \frac{V_{cell}}{M_{protein}\times Z},$$

where $V_{cell}$ is the unit-cell volume, $M_{protein}$ the
molecular mass of the protein in the asymmetric unit (Da), and
$Z$ the number of protein molecules (or complexes) per
asymmetric unit.

**Worked example.** A crystal of a 45 kDa enzyme has unit cell
$a = 60$, $b = 70$, $c = 80$ Å, $\beta = 90°$ →
$V_{cell} = 60\times70\times80 = 336{,}000\ \mathrm{\AA^3}$.
Assume one molecule per asymmetric unit in space group P2₁
($Z = 1$ in the asymmetric unit):

$$V_m = \frac{336{,}000}{45{,}000 \times 1}
  \approx 7.5\ \mathrm{\AA^3\,Da^{-1}}.$$

The accepted range for protein crystals is $V_m \approx
1.7$–$3.6\ \mathrm{\AA^3\,Da^{-1}}$ (values outside suggest wrong
$Z$, a different oligomeric state, or heavy contamination).
$V_m = 7.5$ is implausibly high → the asymmetric unit likely
contains *two* molecules (a dimer): then
$V_m = 336{,}000/(45{,}000\times2) = 3.73\ \mathrm{\AA^3\,Da^{-1}}$,
near the upper limit — consistent with a dimer plus ~65%
solvent content. The corresponding solvent fraction is
approximately

$$\text{solvent} \approx 1 - \frac{1.23\ \mathrm{\AA^3\,Da^{-1}}}
  {V_m} \approx 1 - \frac{1.23}{3.73} \approx 67\%,$$

using the rule of thumb that protein partial specific volume is
~0.74 cm³/g (1.23 Å³/Da). This calculation is run *before*
structure solution precisely to catch wrong molecular-replacement
models and to estimate whether the asymmetric unit contains
unexpected oligomers or ligands — a five-minute check that has
saved countless hours of failed phasing.

## 8. Limitations and challenges

- **Crystallization**: obtaining diffraction-quality crystals is
  often the bottleneck; some proteins refuse to crystallize.
- **Radiation damage**: X-rays damage crystals; cryo-cooling
  (100 K) and serial methods (SFX) mitigate this.
- **Disorder**: flexible regions give poor density; alternative
  conformations may be modeled.
- **Phase problem**: still requires phasing methods; direct methods
  fail for large structures.
- **Resolution**: typical protein structures are $1.5$–$3.0\,\text{Å}$;
  atomic resolution ($<1.2\,\text{Å}$) is rare and requires
  exceptional crystals.

## 9. Safety

X-ray sources produce ionizing radiation; proper shielding
(lead, concrete), interlocks, and radiation monitoring are
mandatory. Synchrotron and XFEL facilities have strict safety
protocols. Cryogens (liquid N₂) are used for crystal cooling;
standard cryogen handling applies. High-voltage X-ray tubes
require electrical safety precautions.

## 10. Frontier research

- **Serial femtosecond crystallography (SFX)**: XFEL pulses
  ($\sim 10$–$100\,\text{fs}$) destroy crystals but record
  diffraction before destruction; enables structures of
  radiation-sensitive proteins, membrane proteins, and
  time-resolved studies.
- **Electron crystallography**: microED and 3D electron
  diffraction for nanocrystals too small for X-ray diffraction.
- **Time-resolved crystallography**: pump–probe experiments observe
  structural changes on femtosecond to millisecond timescales.
- **Machine learning**: AI models predict phases from intensities
  (e.g., DeepMind's AlphaFold for structure prediction; ML for
  phasing).
- **In situ crystallography**: crystallization and data collection
  under non-cryogenic conditions, preserving native states.
- **Microcrystal electron diffraction (MicroED)**: electron
  diffraction of nanocrystals for structure determination of
  proteins that won't grow large crystals.

## 11. Cross-disciplinary links

- **D010 Spectroscopy**: X-ray diffraction is a form of
  spectroscopy (scattering spectroscopy).
- **D008 Molecular Structure**: crystallography provides definitive
  3D structures.
- **D083 Structural Biology**: X-ray crystallography is one of the
  three major methods for protein structure determination.
- **D046 Computational Chemistry**: crystallographic data validates
  computational models; ML uses PDB structures for training.
- **D090 Microscopy/Surface Analysis**: electron diffraction and
  cryo-EM are related techniques.
- **D022 Instrumental Analytical Chemistry**: X-ray diffraction is
  a core analytical technique for materials and crystals.

## 12. Synthesis of the domain

X-ray crystallography determines atomic positions in crystals by
measuring the diffraction pattern produced when X-rays scatter from
the periodic electron density. The Bragg law relates diffraction
angles to interplanar spacings; the structure factor encodes the
atomic positions. The phase problem is solved by molecular
replacement, anomalous scattering, or direct methods. The technique
has revolutionized structural biology, providing atomic-resolution
structures of proteins, nucleic acids, and drug complexes. Modern
synchrotron and XFEL sources have expanded the technique to
smaller crystals, time-resolved studies, and radiation-sensitive
samples. The physics is exact; the interpretation requires
sophisticated computational methods but is well established.

## 13. Glossary

- **Bragg law**: $n\lambda = 2d\sin\theta$; relates wavelength,
  interplanar spacing, and diffraction angle.
- **Miller indices**: $(hkl)$ notation for crystal planes.
- **Unit cell**: smallest repeating unit of the crystal.
- **Space group**: symmetry classification of crystal structures.
- **Structure factor**: $F_{hkl}$; complex amplitude of diffracted wave.
- **Phase problem**: loss of phase information in diffraction data.
- **Electron density map**: $\rho(x,y,z)$; shows atomic positions.
- **Resolution**: minimum $d_{hkl}$ included in refinement;
  $1.5$–$3.0\,\text{Å}$ typical for proteins.
- **R-factor**: agreement between observed and calculated
  structure factors.
- **MAD/SAD**: multi-wavelength/single-wavelength anomalous
  diffraction for phasing.
- **SFX**: serial femtosecond crystallography.
- **Powder diffraction**: diffraction from polycrystalline samples.
- **Rietveld refinement**: fitting of powder diffraction patterns.

## 14. Bibliography (selected, canonical)

- Glusker, J. P.; Lewis, M.; Rossi, M. *Crystal Structure Analysis
  for Chemists and Biologists* (Wiley, 1994).
- Rhodes, G. *Crystallography Made Crystal Clear* (Academic Press,
  3rd ed., 2010).
- Drenth, J. *Principles of Protein X-Ray Crystallography* (Springer,
  3rd ed., 2007).
- International Tables for Crystallography (Wiley, multiple volumes).
- Stout, G. H.; Jensen, L. H. *X-Ray Structure Determination: A
  Practical Guide* (Wiley, 1989).
- Protein Data Bank (PDB) — www.rcsb.org.
- Cambridge Structural Database (CSD) — www.ccdc.cam.ac.uk.

Space-group assignments, cell parameters, and resolution values are
compound-specific; consult PDB/CSD entries for authoritative data.
