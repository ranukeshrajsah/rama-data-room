---
title: "D086 — Mass Spectrometry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D086_mass_spectrometry.md
document_type: document
last_reviewed: 2026-11-25
---
# D086 — Mass Spectrometry
- Domain ID: D086
- Department: XVIII — Analytical, Instrumental and Research Technologies
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: additional quantitative worked examples and case studies)
- Authoring agent: R
- Status: draft
- Cross-references: D010, D021, D022, D024, D035, D046, D083, D089

## 1. Definition and scope

Mass spectrometry (MS) is the measurement of the mass-to-charge ratio
($m/z$) of gas-phase ions produced from atoms, molecules, or molecular
assemblies, together with the interpretation of the resulting mass
spectra (m/z distribution and isotope patterns) for structural,
compositional, and quantitative analysis. The field subsumes ionization
physics, ion optics and mass analyzers, vacuum engineering, detector
technology, fragmentation chemistry, and the coupling of MS to
separations (GC–MS, LC–MS, CE–MS) and to other techniques such as
X-ray crystallography and NMR.

Mass spectrometry is the analytical backbone of modern chemistry:
structure elucidation of natural products, proteomics and metabolomics,
environmental trace analysis, isotope-ratio metrology (IRMS), and
characterization of batteries, catalysts, and biological macromolecules
all rest on MS measurements. This treatise covers the physics of
ionization, ion transit, mass analyzers, detectors, and fragmentation
logic, with emphasis on the governing equations and on where the
technique's limitations lie.

## 2. History

- **Eugen Goldstein** described anode rays ("kanalstrahlen") in 1886,
  early evidence of positive rays and therefore of ionized atoms.
- **J.J. Thomson** (Cambridge, 1906–1913) built the first mass
  spectrograph, using magnetic and electric fields to separate neon
  isotopes and to measure the charge-to-mass ratio of ions; his
  parabolic spectrograph was decisive evidence for isotopes.
- **Francis Aston** built velocity-focusing mass spectrographs,
  resolving a large fraction of the ~280 nuclides then suspected;
  the "whole number rule" and his demonstration that chemical atomic
  weights are averages of integer nuclear masses followed.
- **Arthur Dempster** developed the electron-impact ionization source
  and the first magnetic-sector instrument used analytically
  (early 1910s–1920s), including the first isotope-ratio measurements
  by the "average mass" method.
- **R. W. Woodward; H. E. Huppert** — the 1930s–40s saw
  electron-impact sources generalized and the first organic mass
  spectra published (e.g., work by **A.O.N. Morrison**, and the
  landmark studies of **D. H. Williams** in the 1950s–60s establishing
  fragmentation mechanisms of carbonyls and aromatics).
- **A. J. McLafferty**, **F. W. McLafferty**, **K. Biemann**, and
  **C. Djerassi** built the interpretive framework for organic mass
  spectra: metastable peaks, McLafferty rearrangement
  (RME — §7), and the "four-peak" aromatic rule.
- **J. B. Fenn** (electrospray ionization, 1984–1988) and
  **M. Karas**/**F. Hillenkamp** (matrix-assisted laser desorption/
  ionization, 1985–1987) made large biomolecules and proteins
  accessible to MS; Nobel Prizes in 2002 (Fenn, Tanaka).
- **G. Cooks** and colleagues developed tandem mass spectrometry
  (MS/MS) concepts and the triple-quadrupole and ion-trap geometries
  of the 1970s–90s; **R. Smith** and **J. Coon** later integrated
  ion-mobility separations into proteomics.

## 3. Core physics and governing equations

### 3.1 Ion motion in electromagnetic fields

An ion of mass $m$ and charge $q = ze$ (where $e = 1.602176634\times10^{-19}\,\mathrm{C}$)
in a vacuum, under electric and magnetic fields $\vec E$ and $\vec B$,
obeys the Lorentz equation:

$$\vec F = q\bigl(\vec E + \vec v \times \vec B\bigr).$$

In the standard sector-magnet geometry the ion path lies in the
$x$–$z$ plane, with $\vec E$ along the deflection direction ($x$) and
$\vec B$ perpendicular to the plane of motion ($y$). The equations
of motion are then

$$m\,\ddot x = q\,E_x + q\,v_z B_y, \qquad
  m\,\ddot z = q\,E_z.$$

For a purely magnetic field ($E = 0$) the ion describes a circular
path of radius $r$:

$$r = \frac{mv}{zeB}, \qquad
  \frac{m}{z} = \frac{B r}{v}$$

and the focal length in a homogeneous field spectrograph (Aston's
equation) gives, for ions of the same $m/z$ entering with a common
acceleration potential, the well-known mass resolution relation:

$$\frac{m}{\Delta m} = \frac{1}{2}\frac{r}{\Delta r}.$$

### 3.2 Electric-sector (velocity selector) and the $m/z$ measurement

For ions accelerated through a potential $V$ starting from rest, their
kinetic energy is

$$\frac{1}{2}mv^2 = z e V \quad\Longrightarrow\quad v = \sqrt{\frac{2zeV}{m}}.$$

Substituting into the magnetic equation gives the mass measurement:

$$\frac{m}{z} = \frac{eB^2 r^2}{2V}$$

which is the basis of every sector instrument: sweep $B$ or $V$, hold
$r$ fixed (the radius of curvature of the magnet pole pieces), and
the ion current is recorded versus $m/z$.

A velocity selector (Wien filter) combines crossed $E$ and $B$ fields
so that only ions satisfying

$$v = \frac{E}{B}$$

pass through undeviated, giving a mono-energetic beam for the sector.

### 3.3 Quadrupole and quadrupole–mass-filter (QMF) equations

A quadrupole mass analyzer consists of four parallel rods arranged on a
hyperbolic (or circular, with acceptable approximation) cross-section.
Adjacent rods carry potentials $+U + V\cos(\omega t)$ and
$-(U + V\cos\omega t)$; opposite rods carry equal opposite potentials.
The potential in the inter-rod space is, in the ideal case,

$$\Phi(x,y) = \frac{U + V\cos\omega t}{a^2}\,(x^2 - y^2)$$

where $a$ is the inscribed radius (distance from axis to rod surface).
The equations of motion are Mathieu-type:

$$\frac{d^2 x}{d\xi^2} + (a_x - 2q_x\cos 2\xi)\,x = 0,$$
$$\frac{d^2 y}{d\xi^2} - (a_x - 2q_x\cos 2\xi)\,y = 0,$$

with dimensionless parameters

$$a_x = \frac{4zeU}{m\omega^2 r_0^2}, \qquad
  q_x = \frac{2zeV}{m\omega^2 r_0^2}$$

where $r_0$ is the rod radius and $ze$ the ion charge (the charge
factor is essential; earlier printings of this formula that omit it
are dimensionally inconsistent). For a given RF amplitude $V$ and
dc component $U$, trajectories in $(a,q)$ space are either stable or
unstable. With a fixed $U/V$ ratio and $\omega$ fixed, ions of one
$m/z$ have a stable trajectory while ions of other $m/z$ are
filtered out. Stability boundaries in the $(a,q)$ plane are tabulated;
the "stability diagram" is the operational map of a QMF.

The transmission bandwidth (full width at half maximum, FWHM) of a
quadrupole operated at unit resolution is approximately

$$\Delta(m/z)\approx 1\ \mathrm{Da},\qquad
  \frac{m}{\Delta m}\approx\frac{m/z}{1\ \mathrm{Da}}$$

i.e., at $m/z\approx 500$ unit resolution corresponds to
$m/\Delta m \approx 500$; at low mass the same 1-Da bandwidth gives
a much smaller resolving power. Unit resolution suffices for
low-molecular-mass work but not isotope-pattern resolution at
high mass.

### 3.4 Ion-trap equations

The Paul ion trap uses a hyperbolic electrode geometry: ring electrode
at potential $U - V\cos\omega t$ and two end caps at $-(U - V\cos\omega
t)/2$, producing a quadrupole potential

$$\Phi(\rho,z) = \frac{U - V\cos\omega t}{2z_0^2 + \rho_0^2}
                \Bigl(z^2 - \tfrac{1}{2}\rho^2\Bigr).$$

Stability of trapped ion trajectories is governed by the Mathieu
parameters

$$a_z = -\frac{8eU}{m\omega^2(2z_0^2+\rho_0^2)}, \qquad
  q_z = \frac{4eV}{m\omega^2(2z_0^2+\rho_0^2)}$$

with the constraint $a_z + 2q_z = 0$ for the standard trap geometry.
Mass-selective ejection is achieved by ramping $V$ (and hence $q_z$)
until ions of a given $m/z$ cross the stability boundary; the
mass-to-charge ratio at the ejection boundary is linear in $V$.

The linear ion trap (two-dimensional quadrupole with axial
confinement) and the Orbitrap differ: the Orbitrap uses a purely
electrostatic field that is a superposition of a quadrupole and a
logarithmic potential, giving ions a harmonic axial oscillation
frequency

$$\omega_z = \sqrt{\frac{2zeK}{m r_m}}$$

where $K$ is the field curvature constant and $r_m$ the characteristic
radius; Fourier transform of the image current yields the mass
spectrum (frequency-domain mass spectrometry).

### 3.5 Time-of-flight equations

For ions accelerated through potential $V$ and traveling a drift
length $L$ in field-free space,

$$t = L\sqrt{\frac{m}{2zeV}} \quad\Longrightarrow\quad
  t^2 = \frac{L^2}{2V}\cdot\frac{m}{ze}.$$

The flight time is proportional to $\sqrt{m/z}$, so the mass spectrum
is the square of the time axis. With a reflectron (ion mirror),
the effective flight path is multiplied, improving resolution:

$$\frac{m}{\Delta m} \propto \frac{t}{\Delta t}.$$

In MALDI–TOF and ESI–TOF instruments, mass accuracies of
$\sim 5$–$50\,\mathrm{ppm}$ are routine, and resolution exceeds
$10^4$; time-of-flight is the dominant architecture for high-throughput
proteomics and imaging mass spectrometry (MALDI imaging).

### 3.6 Fourier-transform and cyclotron resonance equations

The Penning trap combines a strong axial magnetic field $B$ and a
quadrupole electric field. Ions orbit at the cyclotron frequency

$$\omega_c = \frac{zeB}{m}$$

giving the fundamental relation of FT-ICR MS: frequency is inversely
proportional to $m/z$, and mass accuracy and resolution are achieved
by Fourier transformation of the time-domain image current. The
unperturbed ICR frequency must be corrected for space-charge shifts
(shift proportional to ion number density $n$ and inversely
proportional to $B^2$):

$$\Delta \omega_c \approx -\frac{q^2 n}{\varepsilon_0 B^2}.$$

At $B = 21\,\mathrm{T}$, resolving powers $>10^6$ and mass accuracies
$<1\,\mathrm{ppm}$ are achievable for ions near $m/z \approx 400$
(exact figures instrument-dependent, unverified for a specific
configuration).

### 3.7 Electron-impact ionization energy

Electron-impact (EI) ionization uses electrons of kinetic energy
$E_e$ (typically $70\,\mathrm{eV}$) produced by a hot filament
(usually tungsten or rhenium). The ionization cross-section $\sigma$
for a molecule rises sharply above the ionization potential $IE$ and
peaks near $E_e \approx 2\text{–}3\times IE$. The excess energy
$E_e - IE$ is partitioned among the departing electron, internal
excitation, and nuclear motion; this is why EI spectra are rich in
fragment ions.

### 3.8 Ion mobility

The drift velocity $v_d$ of an ion through a buffer gas under field
$E$ is described by the Mason equation:

$$v_d = K_0 \frac{E}{N}\,
      \frac{1 + \alpha (E/N)^2}{1 + \beta (E/N)^2}$$

to lowest order, where $K_0$ is the reduced mobility, $N$ the neutral
gas number density, and $\alpha$, $\beta$ are gas-specific constants.
At low $E/N$, $v_d \approx K_0 E/N$, and the collision cross-section
$\Omega$ relates to $K_0$ through

$$\Omega \propto \frac{1}{K_0}\sqrt{\frac{T}{\mu}}$$

with $T$ the gas temperature and $\mu$ the reduced mass of the
ion–gas pair. Collision cross-sections measured this way are
calibrated against polymer standards (e.g., tetraalkylammonium ions)
to infer molecular shape (collision cross-section, CCS).

### 3.9 Orbitrap frequency-domain mass spectrometry — derivation and resolution

The Orbitrap stores ions in a purely electrostatic field produced by
a central spindle electrode and an outer barrel electrode. Near the
equilibrium orbit the field is, to leading order, a quadrupolar
(logarithmic) potential that confines ions radially while the axial
($z$) motion is harmonic. Writing the axial potential energy of an ion
of charge $ze$ as

$$U(z) \approx \frac{zeK}{2r_m}\,z^2$$

(with $K$ the field-curvature constant and $r_m$ the characteristic
orbit radius, as in §3.4), the axial equation of motion is

$$m\,\ddot z = -\frac{zeK}{r_m}\,z \quad\Longrightarrow\quad
  \omega_z = \sqrt{\frac{2zeK}{m\,r_m}},$$

so the axial oscillation frequency depends only on $m/z$, not on the
ion's energy or orbital radius — ions of the same $m/z$ oscillate in
phase indefinitely, which is why the trap is called
"image-current" or "frequency-domain" MS. The recorded quantity is
the time-dependent image current induced on the pickup electrodes as
each ion packet orbits; Fourier transformation converts the time
domain into a frequency spectrum, and the frequency axis is
relabelled as $m/z$ using the calibration $m/z = C/f^2$ (since
$f \propto \sqrt{z/m}$).

Because the measurement is a Fourier transform of a finite
acquisition, the resolution obeys the time–bandwidth product:

$$\frac{m}{\Delta m} \equiv \frac{z}{\Delta z} \approx
  \frac{f}{\Delta f}, \qquad \Delta f \approx \frac{1}{t_{acq}}$$

with $t_{acq}$ the transient length (apodization changes the
proportionality constant by a factor of order unity). Typical Orbitrap
transient lengths of 0.25–1 s at axial frequencies of order
$10^2$–$10^5$ Hz yield resolving powers of $10^4$–$10^5$ and mass
accuracies of a few ppm after internal calibration (e.g., lock-mass
or calibrant ions). A worked estimate: for $f \approx 1.2\times10^5$ Hz
and $t_{acq} = 0.5$ s, $R \approx f\,t_{acq} \approx 6\times10^4$ —
consistent with routine Orbitrap performance at moderate resolution
settings (exact frequencies are instrument- and $m/z$-dependent;
unverified for a specific model). Resolution scales linearly with
acquisition time and with field strength, which is why longer
transients and higher-field magnets (e.g., 7–21 T instruments)
improve performance at fixed $m/z$.

### 3.10 Quadrupole mass filter — Mathieu parameters and a worked example

Returning to the QMF of §3.3, the Mathieu parameters can be written
more conveniently in terms of the *specific* charge $z/m$:

$$a_x = \frac{4zeU}{m\,\omega^2 r_0^2} \propto \frac{1}{m/z},
  \qquad q_x = \frac{2zeV}{m\,\omega^2 r_0^2} \propto \frac{1}{m/z}$$

(for fixed $\omega$, $r_0$, $U$, $V$). Both parameters scale
inversely with $m/z$: an ion of a *different* mass has parameters
displaced along the line $a_x/q_x = 2U/V$ (the scan line).
The QMF is operated by sweeping $U$ and $V$ together at constant
ratio $U/V \approx 0.167$–$0.24$, so that ions of one mass sit near
the apex of the first stability region ($q \approx 0.706$, $a \approx
0.236$ for pure RF with $U=0$) while neighbours fall outside it.

Worked example (order-of-magnitude check): take $\omega = 2\pi\times
1.0\,\mathrm{MHz}$, $r_0 = 4\,\mathrm{mm}$, $U = 150\,\mathrm{V}$,
$V = 900\,\mathrm{V}$, and a singly charged ion of $m/z = 500$
($m = 8.30\times10^{-25}\,$kg). Then

$$a_x = \frac{4(1.602\times10^{-19})(150)}
           {(8.30\times10^{-25})(6.28\times10^6)^2(4\times10^{-3})^2}
     \approx 0.29, \qquad
  q_x = \frac{2(1.602\times10^{-19})(900)}
           {(8.30\times10^{-25})(6.28\times10^6)^2(4\times10^{-3})^2}
     \approx 0.58,$$

which lies inside the first stability triangle — a plausible set of
operating parameters for a unit-resolution quadrupole at $m/z\approx
500$ (real instruments tune $\omega$, $r_0$, and the $U/V$ ratio per
mass range; figures above are illustrative, not a datasheet).

The mass resolution of a QMF is set by the width of the stable
trajectory region in $m/z$: for a scan line of slope $a/q$, the
stability boundary maps to a mass bandwidth $\Delta(m/z)$, and the
instrument is normally operated so that $\Delta(m/z) \approx 1$
Da (unit resolution). Increasing $U/V$ narrows the transmitted band
(higher resolution) at the cost of transmission; RF-only operation
($U=0$) gives the widest band and is used for ion-guide and
collision-cell modes where all $m/z$ must pass.

### 3.11 Resolution and mass-accuracy budgets for the principal analyzers

The practical resolution of each analyzer follows from the timing or
frequency measurement it performs. Representative calculations
(installed-configuration dependent; verify against instrument
specifications before citing):

- **Magnetic/electric sector.** From $m/z = eB^2r^2/(2V)$ and the
  astigmatic focusing condition, the resolving power is limited by
  the beam width at the detector slit: $m/\Delta m \approx
  r/(2\Delta r)$ for a symmetric double-focusing geometry. Example:
  $B = 0.5\,$T, $r = 0.30\,$m, $V = 5.0\,$kV gives
  $m/z = (1.602\times10^{-19})(0.25)(0.09)/(2\times5000)
  \approx 3.6\times10^{-25}\,$kg $= 216\,$Da — the field and radius
  needed to bring $m/z\approx 216$ to the detector plane in a
  low-mass sector. Resolution $\sim 10^4$–$10^5$ requires slit widths
  of order tens of micrometres and careful aberration correction.
- **Time-of-flight.** $t = L\sqrt{m/(2zeV)}$. Example: $L = 1.5\,$m,
  $V = 20\,$kV, $m/z = 1000$ gives
  $t = 1.5\sqrt{1.66\times10^{-21}/(2\times1.602\times10^{-19}\times
  2.0\times10^4)} \approx 7.6\times10^{-4}\,$s. A 1 ns timing
  uncertainty gives $\Delta t/t \approx 1.3\times10^{-6}$, so the
  *instrumental* limit is far better than the $\sim 10^4$–$10^5$
  achieved in practice; the real limits are initial velocity spread
  (minimized by delayed extraction or reflectrons) and detector
  response. Resolution $R \approx t/(2\Delta t)$ for TOF
  (the factor of 2 arises because $m \propto t^2$).
- **FT-ICR.** $\omega_c = zeB/m$; at $B = 21\,$T and $m/z = 400$
  ($m = 6.64\times10^{-25}\,$kg, $z=1$),
  $f_c = \omega_c/2\pi = (1.602\times10^{-19}\times21)/(6.64\times10^{-25}\times
  2\pi) \approx 8.1\times10^5\,$Hz. For $R = 10^6$ one needs
  $\Delta f \approx 1\,$Hz, i.e., a transient of order seconds —
  consistent with typical 1–10 s ICR acquisitions. Space-charge
  shifts (§3.6) and the $1/m$ scaling of frequency mean calibration
  must span the full mass range.
- **Quadrupole trap / linear trap.** Resolution is set by the scan
  rate of the ejecting RF amplitude versus the ejection time
  resolution; unit-to-low-thousands resolution is routine, and
  "high-capacity" modes trade resolution for sensitivity.

These estimates are order-of-magnitude guides; commercial
instruments report model-specific performance that should be
consulted for publication-grade claims.

### 3.12 Ion mobility — drift-time and CCS calibration worked example

Returning to §3.8, the low-field limit $v_d \approx K_0 E/N$ lets us
convert a measured drift time into a reduced mobility and, through
the Mason relation, into a collision cross-section (CCS). For a
drift tube of length $L$ with uniform field $E$:

$$v_d = \frac{L}{t_d}, \qquad K = \frac{v_d}{E}
       = \frac{L}{t_d\,E}, \qquad
  K_0 = K\cdot\frac{N}{N_0}$$

where $N$ is the buffer-gas number density and $N_0$ the reference
density (2.69×10¹⁹ cm⁻³ at 273 K, 1 atm is the conventional
reference; exact constants are instrument- and convention-dependent —
verify against the manufacturer's CCS calculation).

Worked example (illustrative parameters): $L = 0.20\,$m,
$E = 30\,$kV/m (i.e., 30 V/cm), $t_d = 18\,$ms for a singly charged
ion at ambient pressure. Then

$$v_d = \frac{0.20}{0.018} \approx 11.1\,\mathrm{m\,s^{-1}},
  \qquad K = \frac{11.1}{3.0\times10^{4}} \approx
  3.7\times10^{-4}\,\mathrm{m^2\,V^{-1}s^{-1}}
  = 3.7\,\mathrm{cm^2\,V^{-1}s^{-1}},$$

which is a typical value for a small organic ion (typical $K_0$
values span roughly 0.5–3 cm² V⁻¹ s⁻¹ for peptides; extended or
highly charged ions are higher still). The practical use is
*relative*: two isomers of identical mass and formula differ in CCS
because the compact isomer drifts faster. A 5% difference in drift
time at constant $m/z$ is readily measurable and corresponds to a
comparable difference in $\bar\Omega$; calibrating $t_d$ against
polymer standards (e.g., tetraalkylammonium ions of known CCS) gives
absolute CCS values quoted in nm² or Å². CCS is increasingly used
as an orthogonal descriptor in metabolomics feature annotation —
identical accurate masses with different CCS values are almost
certainly different structures (cf. D047 for the informatics side).

## 4. Atomic and molecular basis

### 4.1 Isotopes and isotopic patterns

The mass of an isotope is dominated by nucleons, so $m \approx A$ Da
(1 Da $= 1.66053906660\times10^{-27}\,\mathrm{kg}$; electron mass
$0.00054858\,\mathrm{Da}$ is negligible for nominal mass but matters
for high-resolution work). Natural isotope abundances produce
characteristic patterns:

- **Carbon**: $^{12}$C 98.93%, $^{13}$C 1.07%, $^{14}$C trace →
  $M+1$ peak $\approx 1.1\%$ per C atom.
- **Chlorine**: $^{35}$Cl 75.76%, $^{37}$Cl 24.24% → 3:1 doublet
  separated by 2 Da.
- **Bromine**: $^{79}$Br 50.69%, $^{81}$Br 49.31% → ~1:1 doublet,
  diagnostic for organobromides.
- **Sulfur**: $^{34}$S 4.25%, $^{36}$S 0.01% → small $M+2$.
- **Nitrogen**: $^{14}$N 99.63%, $^{15}$N 0.37% → weak $M+1$.

Exact abundances should be taken from IUPAC/NIST tables; values above
are rounded and intended for order-of-magnitude reasoning only
(unverified to 4 significant figures).

For a molecule with $n_C$ carbons, the $M+1$/$M$ ratio is approximately

$$\frac{I_{M+1}}{I_M} \approx 0.0111\,n_C + \sum_i p_i$$

where the sum runs over minor isotopes of other elements. For chlorine,
the binomial expansion of $(0.7576 + 0.2424)^n$ gives the isotope
cluster for $n$ chlorines.

### 4.2 The "nitrogen rule"

For a molecule containing C, H, N, O, S, P, halogens, the nominal mass
parity is determined by the nitrogen count: an even nominal mass
corresponds to an even number of nitrogen atoms (for organic
molecules with an even number of electrons). This follows from the
integer mass increments of $^{14}$N vs $^{15}$N and the electron
counting rule.

### 4.3 Fragmentation chemistry (dissociation pathways)

Gas-phase ion fragmentation is governed by unimolecular and
bimolecular dissociation:

$$M^{+\bullet} \rightarrow \text{fragment}^{+\bullet} + \text{neutral}$$

$$M^{+\bullet} + N \rightarrow \text{fragment}^{+} + N^\bullet$$

The internal energy $E_{int}$ of the ion controls the fragmentation
rate via RRKM / transition-state theory:

$$k(E) = \frac{\sigma}{h}\frac{Q^{\ddagger}(E - E_0)}{Q(E)}$$

where $Q$ are sums of states. For EI at 70 eV, most organic ions
fragment extensively, giving reproducible "fingerprint" spectra;
the NIST/EPA/NIH Mass Spectral Library contains tens of thousands of
reference EI spectra (exact count varies by release).

Key fragmentation classes (masses and mechanisms well established):

- **Alpha cleavage** (radical cations): loss of an alkyl radical from
  the α-carbon, producing a resonance-stabilized cation.
- **McLafferty rearrangement**: a γ-hydrogen transfers to a carbonyl
  oxygen via a six-membered cyclic transition state, producing an
enol radical cation and an olefin neutral. For butanal
  CH₃CH₂CH₂CHO (nominal mass 72), the McLafferty peak is at $m/z = 44$
  (C₂H₄O⁺•, enol of acetaldehyde) — a classic teaching example.
- **Retro-Diels–Alder**: cyclic dienes lose ethylene or substituted
  olefins, giving characteristic fragment pairs.
- **Inductive/heterolytic cleavages** for heteroatom compounds.
- **Aromatic substitution patterns**: toluene gives $m/z = 91$
  (C₇H₇⁺, tropylium ion) as base peak.

### 4.4 Spectral interpretation — worked structure-elucidation examples

The practical use of §4.1–4.3 is illustrated by three worked examples.
Peak assignments below use standard EI fragmentation chemistry; the
spectra are described qualitatively (as would be seen in the NIST
library) rather than digitized.

**Example 1 — C₅H₁₀O isomers: pentan-2-one vs pentanal.** Both
isomers have nominal mass 86 and DBE = 1, so the molecular ion is at
$m/z = 86$ and one unsaturation (the carbonyl) is required. The
diagnostic difference is the McLafferty rearrangement:

- *Pentan-2-one* (CH₃COCH₂CH₂CH₃): the γ-hydrogen on C5 transfers to
  the carbonyl oxygen through a six-membered transition state,
  cleaving the C2–C3 bond. The enol radical cation contains C₃H₆O
  → fragment at $m/z = 58$; the neutral lost is C₂H₄ (ethylene).
  A strong peak at $m/z = 58$ is characteristic.
- *Pentanal* (CH₃CH₂CH₂CH₂CHO): the same rearrangement transfers a
  γ-hydrogen and cleaves C1–C2, giving the enol of acetaldehyde
  C₂H₄O⁺• at $m/z = 44$ and propene (C₃H₆) as the neutral.

Thus an EI spectrum of an unknown C₅H₁₀O with a dominant $m/z = 58
(McLafferty) peak identifies the methyl ketone; a dominant $m/z = 44$
peak identifies the aldehyde. Both also show $\alpha$-cleavage peaks
($m/z = 43$ for the acetyl CH₃CO⁺ in pentan-2-one; $m/z = 44$
C₃H₇⁺-type ions in pentanal) and weak $M-15$/$M-18$ losses.

**Example 2 — isotope-pattern arithmetic: C₆H₄BrCl (nominal mass
205).** The molecular-ion cluster is built by convolving the two
independent halogen isotope distributions. Using ⁷⁹Br = 50.69%,
⁸¹Br = 49.31%, ³⁵Cl = 75.76%, ³⁷Cl = 24.24%:

- Intensity at M (both light isotopes): $0.5069\times0.7576 = 0.3840$.
- Intensity at M+2 (one heavy isotope):
  $0.4931\times0.7576 + 0.5069\times0.2424 = 0.3736 + 0.1229 = 0.4965$.
- Intensity at M+4 (both heavy): $0.4931\times0.2424 = 0.1195$.

Normalizing to M = 1 gives **M : M+2 : M+4 ≈ 1 : 1.29 : 0.31**.
Note that the Br ~1:1 signature dominates: the M+2 peak is only
~1.3× M rather than the ~3.1 expected for two chlorines, and the
M+4 peak (~0.3) is the fingerprint of *simultaneous* Br+Cl heavy
isotopes. Contrast cases: two Br gives ~1 : 1.95 : 0.95 (M+4 almost
equal to M+2); three Cl gives M : M+2 : M+4 ≈ 10.6 : 5.8 : 1.0;
single Cl alone gives ~3.1 : 1. Carbon contributes M+1 ≈ 6×1.1% ≈
6.6% of M — small but included when fitting high-accuracy data.

**Example 3 — accurate-mass formula assignment.** Suppose a
high-resolution measurement gives a molecular ion at
$m/z = 180.0784$ with $<2$ ppm error, DBE-consistent candidates
narrowed by the nitrogen rule (even mass → even N count, here N=0).
Test C₁₀H₁₂O₃:

$$m = 10(12.000000) + 12(1.007825) + 3(15.994915)
   = 120.000000 + 12.093900 + 47.984745 = 180.078645\ \mathrm{Da}$$

Residual ≈ 0.2 mDa (≈1 ppm) — a consistent assignment. A competing
formula C₉H₁₆O₄ would give 168.1150 — 12 mDa away, excluded at
2 ppm. In practice formula assignment uses the *measured* isotope
pattern (M+1, M+2) as a second constraint, because many formulas
can coincide within a few ppm at low mass; above $m/z\approx 500$
uniqueness is usually achieved with <3 ppm accuracy and isotope
fitting.

### 4.5 Case study — EI spectrum of n-butyl acetate, step by step

**Compound:** n-butyl acetate, CH₃C(=O)OCH₂CH₂CH₂CH₃, formula
C₆H₁₂O₂, nominal mass 116.

*Step 1 — formula check.* DBE = (2·6 + 2 − 12)/2 = 1: one degree of
unsaturation, consistent with a single C=O and no rings. Nitrogen
rule: even nominal mass (116) → even N count (here zero),
consistent.

*Step 2 — molecular ion.* Esters give *weak* M⁺· peaks because the
alkoxy-side α-bonds cleave readily; an M⁺· at $m/z = 116$ at
~10–20% relative intensity is typical (exact intensity
instrument-dependent; verify against the NIST/EPA/NIH spectrum).

*Step 3 — characteristic fragments.* Applying §4.3:

- **$m/z = 43$ (base peak).** CH₃CO⁺, the acetyl cation, from
  α-cleavage on either side of the ester carbonyl. Every acetate
  ester shows this peak; it establishes the acetate unit but does
  not by itself prove an ester (methyl ketones also give m/z 43).
- **$m/z = 61$.** The diagnostic *acetate-ester* rearrangement ion
  [CH₃C(OH)₂]⁺ (C₂H₅O₂⁺, nominal mass 61): a γ-hydrogen from the
  butyl chain transfers through a six-membered transition state
  analogous to the McLafferty rearrangement, producing protonated
  acetic acid as the charged fragment. Check the mass balance:
  116 − 61 = 55, consistent with loss of a C₄H₇-type neutral plus
  minor rearrangement bookkeeping — the exact neutral fragment
  should be verified against the library spectrum. The presence of
  m/z 61 (absent in ketones and in non-acetate esters such as
  benzoates and formates) is the key fingerprint of an acetate
  ester.
- **$m/z = 73$.** The butoxy-side cation CH₃CH₂CH₂CH₂O⁺
  (C₄H₉O⁺ = 73) from charge retention on the alkoxy fragment —
  identifies the *n*-butyl group specifically.
- **$m/z = 56$.** A moderately strong alkene-related ion
  (C₄H₈⁺· or C₃H₄O⁺· assignments appear in library spectra;
  verify — it is consistent with alkene loss or secondary
  rearrangement and does not compete with m/z 61 as the diagnostic
  peak).

*Step 4 — isomer discrimination.* The isomeric ester
**tert-butyl acetate**, (CH₃)₃C–O–C(=O)CH₃, has the same formula
and mass 116 but differs in two ways: (i) it shows a prominent
$m/z = 57$ peak (C₄H₉⁺, tert-butyl cation, very stable) instead of
the $n$-butyl series at 56/73; (ii) its rearrangement chemistry
loses isobutylene rather than n-butene. Separating the two isomers
by EI alone therefore relies on the alkyl-fragment pattern
(m/z 57 vs m/z 73) — in practice, GC–MS retention time resolves
this trivially, illustrating why MS is almost never used without a
separation for volatile isomer mixtures.

*Step 5 — confirmation.* The combined evidence — weak M⁺· at 116,
base peak 43, acetate-diagnostic 61, butoxy fragment 73 — uniquely
identifies n-butyl acetate among C₆H₁₂O₂ isomers. This is the
canonical worked example of how EI "fingerprint" spectra encode
both functional group and alkyl skeleton information.

## 5. Ionization techniques

### 5.1 Electron impact (EI, 70 eV)

The historical standard: reproducible, library-searchable spectra;
routine mass range to ~$\sim 1000$ Da; requires volatile, thermally
stable analytes. Electron multiplier or Faraday cup detectors.

### 5.2 Chemical ionization (CI)

A reagent gas (methane, ammonia, isobutane) is ionized by EI; its
ions (e.g., CH₅⁺•, CH₃CH₂CH₂CH₄⁺) transfer protons or hydride to the
analyte:

$$\mathrm{CH_5^+ + M \rightarrow CH_4 + MH^+}$$

CI spectra are softer (less fragmentation) and give strong
$[M+H]^+$ or $[M-H]^+$ quasi-molecular ions.

### 5.3 Electrospray ionization (ESI)

ESI (Fenn, 1984) produces multiply charged ions directly from
solution. The mechanism (ion evaporation / charged residue models):

1. A high voltage ($\sim 3$–$5\,\mathrm{kV}$) applied to a capillary
   produces a Taylor cone and droplets carrying excess charge of one
   polarity.
2. Coulomb fission shrinks droplets until the Rayleigh limit
   $q_R^2 = 64\pi^2\varepsilon_0\gamma r^3$ is reached, where
   $\varepsilon_0$ is vacuum permittivity, $\gamma$ surface tension,
   $r$ droplet radius.
3. Droplets undergo solvent evaporation and ion ejection;
   ultimately naked or lightly solvated ions enter the mass
   analyzer, often with multiple charges $z > 1$.

For a protein of mass $M$ Da carrying $z$ charges, the measured
$m/z = (M + z m_p)/z$; since $z$ is unknown a priori, the spectrum
contains a series of peaks spaced $1/z$ apart in $m/z$, from which
$z$ is deduced. This is the basis of "deconvolution" to molecular
weight.

ESI is the dominant ionization for LC–MS, native MS of protein
complexes, and quantitative bioanalysis (MRM/SRM).

### 5.4 Matrix-assisted laser desorption/ionization (MALDI)

A UV-absorbing matrix (e.g., α-cyano-4-hydroxycinnamic acid, sinapinic
acid, 2,5-dihydroxybenzoic acid) is co-crystallized with analyte;
a pulsed UV laser ($\sim 337$ or $355\,\mathrm{nm}$) ablates and
ionizes the mixture. Matrix molecules absorb the photon energy and
transfer it to the analyte, producing mostly singly charged ions —
ideal for peptides, polymers, and intact proteins up to
$\sim 100\,\mathrm{kDa}$ (routine upper limit varies by instrument).
MALDI–TOF is the standard for peptide mass fingerprinting and
MALDI imaging mass spectrometry of tissues.

### 5.5 Other ionization methods

- **DESI** (desorption electrospray ionization): spray of charged
  solvent droplets desorbs ions from surfaces at atmospheric
  pressure; used for imaging and ambient analysis.
- **DART** (direct analysis in real time): metastable helium plasma
  ionizes analytes in air; used for explosives, drugs, food
  adulterants.
- **APCI** (atmospheric-pressure chemical ionization): corona
  discharge ionizes solvent vapor which then CI-ionizes analyte;
  suited to less polar, lower-MW compounds than ESI.
- **APPI** (atmospheric-pressure photoionization): UV lamp
  ($\sim 10\,\mathrm{eV}$) ionizes dopant/analyte; complements APCI.
- **FAB/LSIMS** (fast atom/ion bombardment): historically important
  for polar, nonvolatile analytes; largely superseded by ESI/MALDI
  but still used for small organics and organometallics.
- **GC–MS ionization**: EI and CI only (analyte must be volatile
  and thermally stable).

### 5.6 Worked example — ESI charge-state envelope and deconvolution

A protein of mass $M = 17\,000$ Da (17 kDa) ionized by ESI carries
multiple charges, so the measured peak positions are

$$\left(\frac{m}{z}\right)_z = \frac{M + z\,m_p}{z}
  = \frac{M}{z} + m_p$$

with $m_p = 1.0073$ Da the proton mass. Consecutive charge states
$z$ and $z+1$ are separated by

$$\Delta\left(\frac{m}{z}\right) = \frac{M}{z(z+1)}.$$

Suppose the spectrum shows two strong adjacent peaks at
$m/z = 1701.0$ and $m/z = 1546.5$ (difference $D = 154.5$ Da).

- From the higher-mass peak: if $z = 10$, predicted
  $m/z = 17000/10 + 1.0073 = 1701.01$ ✓ (consistent with
  $z = 10$).
- Check with the second peak: $z = 11$ predicts
  $17000/11 + 1.0073 = 1546.46$ ✓.
- Independent determination of $z$ from the spacing alone: since
  $D = M/[z(z+1)]$, solving $z(z+1) = 17000/154.5 \approx 110$
  gives $z \approx 10.0$ — the two peaks are the $z = 10$ and
  $z = 11$ members of the envelope. A third peak at
  $m/z = 1417.7$ would correspond to $z = 12$
  ($17000/12 + 1.01 = 1417.7$) and completes the consistency check.

In practice the full envelope spans $z \approx 8$–$20$ for a
17 kDa protein; the most intense peak corresponds to the charge
state maximizing transmission × ionization efficiency (roughly
$z \approx M^{1/2}/$const for denatured proteins — the "square-root"
rule of thumb, instrument- and condition-dependent). Deconvolution
fits the whole isotope-resolved envelope to obtain $M$ with
~0.01% accuracy, far better than any single-peak estimate, because
errors in $z$ assignment are caught by non-integer mass defects.
This is why intact-protein mass (native MS, §10.2) reports masses
to within a few Da even for 100+ kDa assemblies.

## 6. Mass analyzers — comparative overview

| Analyzer | Principle | $m/z$ range | Resolution (typical) | Mass accuracy |
|---|---|---|---|---|
| Quadrupole (QMF) | Mathieu stability | to ~$\sim 4000$ | ~unit (FWHM) | nominal only |
| Ion trap (3D Paul) | Mathieu stability | to ~$10^6$ | unit–low thousands | nominal |
| Linear ion trap | 2D quadrupole + axial | to ~$10^6$ | low thousands | nominal |
| Orbitrap | Electrostatic harmonic trap | to ~$10^6$ | up to ~$10^5$ | ~1–3 ppm |
| TOF | Flight time ∝ √(m/z) | unlimited | ~$10^3$–$10^5$ | ~5–50 ppm |
| Sector (magnetic/electric) | Lorentz force | to ~$\sim 10^4$ | up to ~$10^5$ | sub-ppm |
| FT-ICR | Cyclotron frequency | to ~$10^6$ | up to ~$10^6$ | <1 ppm |

Resolutions and ranges are instrument-dependent; treat as typical
orders of magnitude rather than universal constants (unverified
for any specific commercial model).

Sector instruments achieve the highest resolution per unit cost for
isotope-ratio work (double-focusing geometry: electric + magnetic
sectors in tandem), and remain the standard for IRMS.

## 7. Tandem mass spectrometry (MS/MS)

Tandem MS isolates a precursor ion $P^{z_1+}$, fragments it, and
analyzes the products $F_i^{z_2+}$:

$$P^{z_1+} \xrightarrow{\text{MS1}} P^{z_1+}_{\text{selected}} \xrightarrow{\text{collision}}
  \sum_i F_i^{z_2+} + \text{neutrals}$$

Collision-induced dissociation (CID/HCD) uses an inert gas (N₂, Ar,
He) at controlled collision energy; the fragment pattern is
reproducible and searchable (e.g., NIST MS/MS libraries, and
peptide fragmentation rules — b/y ions for ESI–CID of peptides).

Common geometries:

- **Triple quadrupole (QqQ)**: Q1 selects precursor, q2 is an RF-only
  collision cell, Q3 selects product. Best for quantitative MRM
  (multiple reaction monitoring): transitions $P \rightarrow F$ are
  monitored with high selectivity.
- **Q-TOF**: quadrupole isolation + TOF analysis; high-resolution
  product spectra.
- **Ion trap MSⁿ**: sequential isolation and fragmentation in the
  trap; powerful for unknowns but lower mass accuracy.
- **FT-ICR/Orbitrap MS/MS**: high-resolution product spectra for
  proteomics and metabolomics.

For peptides, the fragment notation (Roepstorff & Fohlman) defines
b-ions (N-terminal fragments) and y-ions (C-terminal fragments) whose
mass differences allow de novo sequencing:

$$m/z_{b_n} = \sum_{i=1}^{n} M_i + m_H, \qquad
  m/z_{y_n} = \sum_{i=n+1}^{N} M_i + m_H + m_{H_2O}$$

where $M_i$ is the residue mass of amino acid $i$.

### 7.1 Worked example — peptide b/y ion masses and de novo sequencing

For a peptide, the mass of a b-ion containing residues 1…n is

$$m(b_n) = \sum_{i=1}^{n} M_i^{res} + m_H,$$

and a y-ion containing residues n…N is

$$m(y_n) = \sum_{i=n}^{N} M_i^{res} + m_{H_2O} + m_H,$$

where $M_i^{res}$ is the *residue* mass (amino acid minus H₂O),
$m_H = 1.0073\,$Da, $m_{H_2O} = 18.0106\,$Da. Note the asymmetry:
b-ions carry the N-terminus and need only +H; y-ions carry the
C-terminus and need +H₂O+H because they retain the C-terminal OH.

**Worked calculation.** Take the dipeptide **GG** (Gly-Gly). The
monoisotopic mass of glycine is 75.0320 Da, so its *residue* mass
(amino acid − H₂O) is 57.0215 Da. The neutral dipeptide mass is
$M = 2(75.0320) - 18.0106 = 132.0534$ Da, and the singly charged
precursor is $[M+H]^+$ at $m/z = 132.0534 + 1.0073 = 133.0607$.
CID of GG gives:

- $b_1$ (N-terminal residue + H) = 57.0215 + 1.0073 =
  **58.0288**.
- $y_2$ (C-terminal residue + H₂O + H) = 57.0215 + 18.0106 +
  1.0073 = **76.0394**.
- $y_1$ spans the whole peptide and equals the precursor itself:
  $m/z = 133.0607$.

A spectrum showing $m/z = 58.03$ and $76.04$ alongside a precursor
at 133.06 is therefore consistent with GG.

**Consistency checks.** Two useful identities: (i) complementary
b/y pairs partition the chain, so
$m(b_i) + m(y_{N-i+1}) = M + 2m_H$ — here
$58.0288 + 76.0394 = 134.0682 \approx 132.0534 + 2(1.0073) =
134.0680$ ✓; (ii) the mass difference between the precursor and a
b-ion equals the mass of the complementary C-terminal portion:
$133.0607 - 58.0288 = 75.0319 \approx 75.0320$, the mass of the
C-terminal glycine *as a free amino acid*. For longer peptides,
adjacent b-ions differ by exactly one residue mass (e.g., a step
of 71.0371 identifies Ala), and de novo algorithms chain these
differences; database search (SEQUEST, Mascot) does the same
against theoretical spectra. High-resolution product spectra
(<5 ppm) make most single-residue assignments unambiguous because
residue masses are mostly separated by >0.04 Da — but a few pairs
are closer (Gln 128.0586 vs Lys 128.0950, Δ = 0.036 Da) and Leu/Ile
are exactly isobaric, resolved only by chromatography or MS/MS
fragmentation patterns.

### 7.2 Case study — tandem MS experiment design: MRM, neutral-loss, and energy selection

Three routine tandem-MS acquisition modes illustrate how analyzer
geometry maps onto analytical questions:

**(a) MRM/SRM on a triple quadrupole.** For a target analyte with
precursor $[M+H]^+$ at $m/z = 312$ fragmenting to a product at
$m/z = 165$, Q1 is set to pass 312 ± 0.35 Da (unit resolution),
q2 (RF-only) serves as the collision cell filled with N₂ at a
controlled collision energy (typically 10–60 eV in the *lab frame*;
the relevant quantity for fragmentation is the *center-of-mass*
energy, which depends on the mass ratio of collision partner to
precursor — a light N₂ target at fixed lab energy deposits less
COM energy for heavy precursors), and Q3 passes 165 ± 0.35 Da.
Each transition is monitored for a dwell time of 10–100 ms. A
second, structurally unrelated transition (e.g., 312 → 220) is
monitored simultaneously as a qualifier; requiring both transitions
with the correct intensity ratio (~±20%) is the standard for
confirmatory quantitative analysis (cf. D035 bioanalysis). The
power of MRM is *selectivity*: only ions undergoing the specified
two-step transformation are counted, suppressing isobaric
interferences that a single MS1 scan cannot resolve.

**(b) Neutral-loss scan.** For a class of analytes defined by a
common structural feature — e.g., O-glycopeptides bearing a hexose
(162.05 Da) — Q1 scans all precursors while Q3 is offset by
exactly −162 Da ($m/z_3 = m/z_1 - 162.05$). Every precursor that
loses a hexose produces a signal at the corresponding Q3 mass,
regardless of the precursor mass. This "mass-difference" scan
identifies a *class* of compounds in a single experiment and is the
workhorse of glycoproteomics and phosphopeptide analysis (loss of
H₃PO₄, 97.98 Da). The trade-off is lower sensitivity per analyte
than MRM, since the duty cycle is spread over all Q1 masses.

**(c) Product-ion scan on a Q-TOF or Orbitrap.** Q1 selects one
precursor; the high-resolution analyzer records the full product
spectrum. The ppm-accurate product masses allow elemental
composition assignment of each fragment — e.g., distinguishing
C₆H₅N₂O (121.039) from C₇H₉NO (123.068) products that unit
resolution cannot separate — which is essential for de novo
sequencing (§7.1) and for identifying unknown metabolites in
untargeted metabolomics.

**Choosing collision energy.** Too little energy gives only the
precursor (no fragments → no MRM signal); too much gives
over-fragmentation to small, nonspecific ions. The optimum is
found empirically by ramping collision energy and plotting product
ion abundance vs energy (a "collision energy curve"); the chosen
energy typically sits on the plateau where the diagnostic product
is maximized while the precursor is largely consumed (~70–90%
precursor depletion is a common rule of thumb, instrument- and
type-dependent).

## 8. Detectors

- **Faraday cup**: absolute current measurement (charge collection);
  used for accurate isotope ratios; slow but quantitative.
- **Electron multiplier (EM, continuous or discrete dynode)**:
  secondary-electron amplification; gain $\sim 10^5$–$10^7$; the
  standard for scanning instruments; susceptible to saturation at
  high ion currents.
- **Microchannel plate (MCP)**: 2D imaging detector for TOF and
  imaging MS; high spatial and temporal resolution.
- **Cryogenic detectors / transition-edge sensors (TES)**: measure
  the heat deposited by a single ion; approach 100% detection
  efficiency and single-ion resolution; used for fundamental
  mass-metrology experiments.
- **FT detectors**: image current (FT-ICR, Orbitrap) or transient
  image charge (Orbitrap); require image-current amplifiers;
  non-destructive, allowing MSⁿ.

## 9. Analytical methods and quantitative chemistry

### 9.1 Isotope-ratio mass spectrometry (IRMS)

IRMS measures isotope ratios to ~$10^{-4}$–$10^{-5}$ precision.
The delta notation expresses deviations from a standard:

$$\delta = \frac{R_{sample} - R_{standard}}{R_{standard}}\times 1000
          \quad (\text{per mil, ‰})$$

$$\Delta = \delta^{15}N - 0.5(\delta^{13}C + \delta^{15}N)$$

is the "delta-delta" parameter used in paleoclimate and ecology
studies. IRMS requires dual-inlet or continuous-flow interfaces and
ultra-stable magnetic sectors.

### 9.2 Quantitative MS

- **Isotope dilution MS (IDMS)**: a known amount of isotopically
  labeled internal standard (e.g., $^{13}$C-labeled analog) is added;
  the ratio of unlabeled to labeled ion current gives absolute
  concentration, largely independent of matrix effects. This is the
  primary method for certified reference values (metrology).
- **MRM/SRM**: triple-quadrupole selected-reaction monitoring gives
  linear dynamic ranges of $10^3$–$10^4$ and LODs in the
  pg–fg range for clean extracts (instrument-dependent).
- **Standard addition** and calibration curves remain essential for
  complex matrices; ion suppression in ESI can exceed 50–90%
  depending on matrix (matrix-dependent, unverified as a universal
  figure).

### 9.3 High-resolution and accurate-mass measurements

The mass defect $\Delta m = m_{measured} - m_{nominal}$ and the
exact mass allow elemental formula assignment. The nitrogen rule
plus double-bond equivalents

$$\text{DBE} = \frac{2C + 2 + N - H - X}{2}$$

constrain candidate formulas. Mass accuracy $<5\,\mathrm{ppm}$ at
$m/z\approx 500$ corresponds to $<0.0025\,\mathrm{Da}$, sufficient
to distinguish CH₄ vs O at high resolution but not always unique
formula assignment.

### 9.4 Worked example — isotope dilution mass spectrometry (IDMS) calculation

IDMS is the reference method for absolute quantitation because it
corrects for recovery losses, ion suppression, and instrument
drift: the analyte and its isotopically labeled analog experience
identical losses, so only their *ratio* matters.

**Setup.** An environmental water sample is suspected to contain
atrazine (C₈H₁₄ClN₅, MW 215.68 Da). A $^{13}$C₃-labeled atrazine
internal standard (IS) is added at a gravimetrically known amount
of 10.0 ng to 10.0 mL of sample before extraction.

**Measurement.** After LC–ESI–MS/MS, the MRM transitions
(unlabeled 216 → 174; labeled 219 → 177, 3 Da heavier) give an
integrated-area ratio

$$R_{meas} = \frac{A_{unlabeled}}{A_{IS}} = 0.80.$$

Because the labeled and unlabeled species have slightly different
response factors (isotope effects on ionization are small but
nonzero, and the labeled standard may not be 100% isotopically
pure), a *bias factor* $k$ is calibrated beforehand against
gravimetric standards: $k = 1.03$ (i.e., the unlabeled analyte
responds 3% more strongly per mole than the labeled IS — a
representative value; real bias factors must be measured for each
analyte/matrix pair, typically within ±5%).

**Calculation.**

$$n_{analyte} = R_{meas}\cdot k \cdot n_{IS}
  = 0.80 \times 1.03 \times 10.0\,\mathrm{ng}
  = 8.24\,\mathrm{ng}$$

Concentration: $c = 8.24\,\mathrm{ng}/10.0\,\mathrm{mL}
= 0.824\,\mu\mathrm{g\,L^{-1}} = 0.824\,\mathrm{ng\,mL^{-1}}$.

**Quality checks.** (i) The measured $R_{meas}$ must lie within the
calibrated linear range of the ratio response (typically 0.01–100,
verified with a dilution series); (ii) recovery is implicitly
corrected, so a low absolute recovery does not bias the result —
but *differential* recovery between analyte and IS (e.g., the IS
added after extraction instead of before) reintroduces bias, which
is why the IS must be added at the earliest possible stage;
(iii) results are reported with the spike level, since IDMS
precision degrades when $R_{meas}$ approaches the extremes of the
calibration range.

This is the same logic as isotope-ratio work in §9.1, applied to
absolute rather than relative quantitation; IDMS is the basis of
certified reference materials for clinical assays and environmental
monitoring.

### 9.5 Worked example — LC–MRM calibration, LLOQ, and matrix factor

A quantitative bioanalytical assay illustrates the full numerical
chain behind a reported concentration.

**Setup.** Carbamazepine in plasma is measured by LC–ESI–MS/MS in
the MRM mode of §7.2(a): transition 237 → 194 for the analyte and
the corresponding +3 Da transition for a stable-isotope-labeled
internal standard (SIL-IS) spiked at a fixed 50 ng mL⁻¹. Blank
plasma is spiked at 5, 10, 25, 50, 100, and 250 ng mL⁻¹ and
extracted; the measured area ratio $R = A_{analyte}/A_{IS}$ is
plotted against concentration.

**Calibration.** The response is linear through the origin within
experimental error:

$$R = k\,c + b,\qquad k \approx 0.0208\ \mathrm{mL\,ng^{-1}},\quad
  b \approx 0.002,\quad R^2 > 0.999$$

(illustrative values; real calibrations are generated per batch).

**LLOQ determination.** Six blank-plasma extracts (zero analyte,
IS present) give a standard deviation of the response ratio
$\sigma_b = 0.010$. By the usual 10σ criterion,

$$c_{LLOQ} = \frac{10\sigma_b}{k}
  = \frac{10(0.010)}{0.0208} \approx 4.8\ \mathrm{ng\,mL^{-1}},$$

which rounds to the lowest calibrator, 5 ng mL⁻¹. The LLOQ is
then *verified*, not assumed: six quality-control samples at 5 ng
mL⁻¹ must give mean accuracy within 80–120% of nominal and
inter-day CV ≤20% (typical bioanalytical acceptance criteria;
cf. D035 for the full validation framework).

**Unknown sample.** A study sample gives $R = 0.73$, so

$$c = \frac{R - b}{k} = \frac{0.73 - 0.002}{0.0208}
  \approx 35.0\ \mathrm{ng\,mL^{-1}}.$$

**Matrix factor.** To test ion suppression, a *post-extraction
spike* is prepared: neat standard at 50 ng mL⁻¹ is added to the
reconstituted blank extract, giving slope
$k_{pes} = 0.0185$ versus $k_{neat} = 0.0208$. The matrix factor is

$$MF = \frac{k_{pes}}{k_{neat}} = \frac{0.0185}{0.0208}
  \approx 0.89,$$

i.e., ~11% ion suppression — inside the commonly accepted 0.80–1.25
window. Because the SIL-IS is suppressed to the same extent, the
*ratio* $R$ is unaffected; this cancellation is the principal
reason stable-isotope internal standards dominate quantitative
LC–MS/MS, while absolute-response methods fail in dirty extracts.

**Practical checks.** Carryover is tested by injecting a blank
after the top calibrator: a residual ratio ≤20% of the LLOQ
response is acceptable. Samples exceeding the calibration range
are diluted with blank matrix and re-assayed; the diluted result
must agree with the original within ±15% (dilution integrity).

### 9.6 Case study — isotope-ratio precision: anatomy of a δ measurement

IRMS (§9.1) reports isotope ratios to ~10⁻⁴ relative precision;
understanding *why* requires an explicit uncertainty budget.

**Shot noise — negligible.** For a 10 V Faraday cup collecting the
major ion beam for 8 s, a 3 nA signal delivers
$Q = 2.4\times10^{-10}\,$C, i.e., $N = Q/e \approx
1.5\times10^{9}$ ions. Poisson statistics give
$\sigma_{rel} \approx 1/\sqrt{N} \approx 2.6\times10^{-5}$,
corresponding to ~0.026‰ in δ units — a factor of 2–5 below the
best observed precision. Ion-counting statistics are therefore
*not* the limiting factor for routine IRMS; the limit is
instrumental stability and inlet reproducibility.

**Dominant error sources.** In a dual-inlet system the largest
contributors are (i) mismatch of the sample and reference gas
pressures/flows (must be equalized to ≪0.1% — this is what the
changeover valves and bellow systems exist for), (ii) amplifier
and baseline drift over the ~30 s integration, (iii) memory of
the previous aliquot in the capillary/conflorescence, corrected
by peak-cutting algorithms, and (iv) scale contraction, which is
corrected only by two-point normalization.

**Two-point normalization worked example.** Raw measured δ values
are normalized between two bracketing certified standards (here
NBS-19, true δ¹³C = +1.95‰, and IAEA-CH-7, true δ¹³C ≈ −52.47‰;
values from IAEA certificates — verify current certified values):

$$\delta_{norm} = \delta_{true,1}
  + (\delta_{meas} - \delta_{meas,1})\,
    \frac{\delta_{true,2}-\delta_{true,1}}
         {\delta_{meas,2}-\delta_{meas,1}}.$$

Suppose the raw measurements are δ_meas(NBS-19) = +1.80,
δ_meas(CH-7) = −52.10, and the sample reads −25.00. Then

$$\delta_{norm} = 1.95 + (-25.00 - 1.80)\,
  \frac{-52.47 - 1.95}{-52.10 - 1.80}
  = 1.95 + (-26.80)(1.0096) \approx -25.1\,\text{‰}.$$

The correction is small here (~0.1‰) but grows linearly with
distance from the standards: a 1% scale contraction biases a
δ = −50‰ sample by ~0.5‰. This is why samples far outside the
bracketing range must be re-measured against closer standards —
the linear normalization itself introduces error when the true
scale response is nonlinear.

**Reporting practice.** Within-run precision (replicate
integrations of one aliquot) is typically ±0.02–0.05‰; external
reproducibility (separate aliquots, separate days) is ±0.05–0.15‰
for δ¹³C — two to three times worse because inlet equilibration
and memory effects accumulate. Published values are therefore
means of ≥3 independent analyses with stated standard deviation;
these figures are typical laboratory values and vary by
instrument and protocol (unverified for any specific facility).

## 10. Advanced models

### 10.1 Ion-molecule reactions and gas-phase ion chemistry

Gas-phase ions are unusually reactive species; their chemistry
differs fundamentally from solution. Proton affinities
(PAs), gas-phase acidities, and bond dissociation energies measured
by MS/MS threshold experiments provide thermochemical scales:

$$\mathrm{BH^+ + M \rightarrow B + MH^+}$$

$$K_{eq} = \frac{k_f}{k_r}, \qquad
  \Delta G^\circ = -RT\ln K_{eq}$$

Brønsted acidity/basicity scales in the gas phase are cleaner than
in solution because solvation is absent; the gas-phase basicity of
water, for example, anchors many scales (unverified value here;
consult NIST CCCBDB for current numbers).

### 10.2 Native MS and noncovalent complexes

Under native ESI conditions (volatile buffers, low collision
energy), noncovalent complexes — protein–ligand, protein–protein,
multiprotein assemblies — survive into the gas phase. The measured
mass of the complex gives stoichiometry and binding partners;
collision-induced unfolding (CIU) ramps collision energy and the
unfolding transition midpoint reports complex stability.

### 10.3 Imaging mass spectrometry

MALDI imaging raster-scans a tissue section, acquiring a mass
spectrum per pixel ($\sim 20$–$200\,\mu\mathrm{m}$ pitch depending on
instrument); ion images are reconstructed for specific $m/z$ values,
giving spatial distributions of metabolites, lipids, and drugs.
DESI and SIMS imaging offer ambient and sub-100 nm spatial
resolution respectively.

### 10.4 Worked example — gas-phase thermochemistry: proton affinity, entropy, and the kinetic method

**Proton affinity vs gas-phase basicity.** For the reaction

$$B + H^+ \rightarrow BH^+,$$

the proton affinity is $PA(B) = -\Delta H^\circ$ and the
gas-phase basicity is $GB(B) = -\Delta G^\circ = PA(B) + T\Delta
S^\circ_{prot}$. Because association of a bare proton destroys
translational freedom, $\Delta S^\circ_{prot}$ is large and
negative — typically $-80$ to $-130\ \mathrm{J\,mol^{-1}K^{-1}}$
(exact values are molecule-dependent; consult NIST CCCBDB). For
water, the accepted values are approximately $PA = 691\ \mathrm{kJ\,mol^{-1}}$
and $GB = 660.5\ \mathrm{kJ\,mol^{-1}}$, so
$T\Delta S^\circ \approx -30.5\ \mathrm{kJ\,mol^{-1}}$ at 298 K,
i.e., $\Delta S^\circ \approx -102\ \mathrm{J\,mol^{-1}K^{-1}}$ —
right in the expected range. The ~30 kJ mol⁻¹ PA–GB gap is why
the two scales must never be mixed; equilibrium experiments give
$GB$, threshold/kinetic experiments usually report $PA$.

**Equilibrium (bracket) method.** Measuring the equilibrium

$$BH^+ + M \rightleftharpoons B + MH^+,\qquad
  K_{eq} = \frac{k_f}{k_r}$$

at temperature $T$ gives $\Delta G^\circ = -RT\ln K_{eq}$, a
*free-energy* difference between the two bases. For example, if a
proton-bound cluster of unknown base $X$ with water shows
$K_{eq} = 25$ at 298 K favoring $MH^+$ formation ($M = H_2O$):

$$\Delta G^\circ = -RT\ln 25 = -(8.314)(298)(3.22)
  \approx -8.0\ \mathrm{kJ\,mol^{-1}},$$

so $X$ is the stronger base by ~8 kJ mol⁻¹ *in free energy*. To
convert to a $PA$ difference one must assume or measure the
entropy difference between the two protonation reactions —
typically a correction of a few kJ mol⁻¹, which is why equilibrium
basicity scales are quoted in $GB$.

**Kinetic method (Cooks).** For a proton-bound dimer
$[B\cdot H\cdot \mathrm{Ref}]^+$ that dissociates competitively to
$B + H\mathrm{Ref}^+$ versus $\mathrm{Ref} + HB^+$, the branching
ratio obeys

$$\ln\!\left(\frac{I_{HB^+}}{I_{H\mathrm{Ref}^+}}\right)
  = \frac{GB(B) - GB(\mathrm{Ref})}{R\,T_{eff}},$$

where $T_{eff}$ is an *effective* temperature characterizing the
internal energy distribution of the cluster — empirically
calibrated to ~300–700 K against known base pairs, and not equal
to any physical temperature. Worked example: a dimer of unknown
$X$ with water gives $I(XH^+)/I(H_3O^+) = 3.2$, so
$\ln 3.2 = 1.16$; with $GB(H_2O) = 660.5\ \mathrm{kJ\,mol^{-1}}$
and $T_{eff} = 400$ K:

$$GB(X) - GB(H_2O) = (8.314)(400)(1.16) \approx 3.9\
  \mathrm{kJ\,mol^{-1}} \;\Rightarrow\; GB(X) \approx
  664.4\ \mathrm{kJ\,mol^{-1}}.$$

A $\pm 100$ K uncertainty in $T_{eff}$ maps to $\pm 1$ kJ
mol⁻¹ — the kinetic method is therefore semi-quantitative
(typical accuracy ±2–5 kJ mol⁻¹) and must be anchored to a
ladder of known bases spanning the range of interest.

### 10.5 Worked example — appearance energies, thermochemical cycles, and metastable peaks

**Appearance energy from a thermochemical cycle.** The appearance
energy of $CH_3^+$ from neutral methane, measured from the neutral
ground state, is approximately 14.3–14.5 eV (order-of-magnitude;
exact values are tabulated in NIST CCCBDB). The cycle

$$AE = \Delta H_f(CH_3^+) + \Delta H_f(H\cdot)
       - \Delta H_f(CH_4)$$

with approximate heats of formation $\Delta H_f(CH_3^+) \approx
1096$, $\Delta H_f(H\cdot) = 218$, $\Delta H_f(CH_4) \approx
-75\ \mathrm{kJ\,mol^{-1}}$ gives

$$AE \approx 1096 + 218 - (-75) = 1389\ \mathrm{kJ\,mol^{-1}}
  \approx 14.4\ \mathrm{eV},$$

in agreement with experiment. The *useful* quantity for
fragmentation is the energy required above the molecular ion:
$AE - IE(CH_4) = 14.4 - 12.6 \approx 1.8\ \mathrm{eV}
\approx 173\ \mathrm{kJ\,mol^{-1}}$. This is far less than the
neutral C–H bond energy (~439 kJ mol⁻¹) because ionization removes
a bonding electron — the same cycle explains why radical-cation
fragments appear at electron energies far below what neutral
bond energies would suggest.

**Metastable peak position (magnetic sector).** When
$M^+ \rightarrow F^+ + N$ occurs in the field-free region *after*
acceleration, the fragment keeps essentially the parent's
laboratory velocity (recoil is small compared with the beam
energy). A magnetic sector measures $r \propto m v/(ze)$; a normal
ion of mass $m$ accelerated through $V_0$ has $v \propto
\sqrt{1/m}$, but the fragment retains $v_M \propto 1/\sqrt{M}$.
Equating the fragment's measured radius to that of a "normal"
ion of apparent mass $m^*$ gives

$$m^* = \frac{m_F^2}{M}, \qquad M = m_F + m_N.$$

Worked example — the McLafferty rearrangement of butanal
($M = 72$, enol fragment $m_F = 44$, neutral ethylene $m_N = 28$):

$$m^* = \frac{44^2}{72} \approx 26.9,$$

i.e., the metastable peak for this rearrangement appears near
$m/z \approx 27$, displaced far below the fragment ion at 44.
For simple $M - H\cdot$ loss ($m_F = 71$, $m_N = 1$):
$m^* = 71^2/72 \approx 70.0$ — the metastable peak is nearly
coincident with the nominal $M-1$ fragment, which is why
metastable $M-H$ losses are hard to identify in low-resolution
spectra. The same formula explains the classic metastable peak
near $m/z \approx 34$ for the McLafferty rearrangement of
2-hexanone ($M = 100$, $m_F = 58$: $58^2/100 = 33.6$).

**RRKM rate estimate.** The unimolecular rate constant is

$$k(E) = \frac{\sigma}{h}\,
  \frac{Q^\ddagger(E - E_0)}{Q(E)},$$

which rises steeply with internal energy $E$ and is extremely
sensitive to the reverse barrier $E_0$. For butanal at 70 eV EI,
the internal-energy distribution deposited in the molecular ion
peaks near ~0.5–1 eV with a tail to several eV; in this range the
McLafferty rearrangement proceeds at ~10⁵–10⁶ s⁻¹ (order of
magnitude — exact rates are molecule- and model-dependent). A
sector instrument's flight time from source to detector is
~10⁻⁵–10⁻⁴ s, so ions formed with $k \sim 10^5$–$10^6$ s⁻¹ decay
in the field-free region — precisely the condition that produces
metastable peaks. This competition between $k(E)$ and the
instrumental timescale is why metastable peaks are diagnostic of
the *kinetics* of fragmentation, not just its thermochemistry.

### 10.6 Case study — HDX-MS: deuterium uptake as a structural probe

Hydrogen/deuterium exchange mass spectrometry combines the
exchange chemistry of labile protons with the mass resolution of
MS to map protein dynamics and binding interfaces.

**The chemistry.** Backbone amide protons exchange with solvent
D₂O at rates that depend on solvent accessibility and local
structure. The intrinsic (unprotected) exchange rate for a
surface amide is $k_{int} \approx 10$–$60\ \mathrm{s^{-1}}$ at
pH 7, 298 K (base-catalyzed; $k_{int} = k_H[H^+] + k_{OH}[OH^-]
+ k_{H_2O}$, strongly pH-dependent). In a folded protein the
observed rate is reduced by a protection factor

$$PF = \frac{k_{int}}{k_{obs}},$$

ranging from ~10² for flexible surface loops to >10⁶ for buried
core amides. A peptide with $k_{obs} = 0.02\ \mathrm{s^{-1}}$
versus $k_{int} = 20\ \mathrm{s^{-1}}$ has $PF = 10^3$ and an
exchange half-life $\ln 2/k_{obs} \approx 35$ s — comfortably
measurable on a minutes-timescale labeling experiment. When
opening/closing of the structure is fast compared with exchange
(EX2 regime), $PF$ reports the equilibrium opening penalty; slow
opening gives EX1 kinetics where the observed rate reports the
opening rate itself — distinguishing the two regimes is part of
HDX-MS analysis.

**The mass measurement.** After labeling for time $t$, the
reaction is quenched (typically pH ~2.5, 0 °C, which drops
$k_{int}$ by orders of magnitude), the protein is digested
(pepsin works at low pH), and each peptide is analyzed by
high-resolution LC–MS. Each amide H→D substitution adds
1.0063 Da (the neutron–proton mass difference), so a peptide of
monoisotopic mass 1500.74 Da carrying two exchanged sites
appears at 1502.75 Da — a 2.01 Da centroid shift. Since the
isotopic envelope of a ~10-residue peptide spans ~1 Da at its
base, resolving individual deuterons requires mass accuracy and
resolution of order ~1 Da or better — exactly what Orbitrap and
FT-ICR analyzers provide (§3.4, §3.9), and why unit-resolution
quadrupoles are inadequate for HDX work.

**Interpretation.** Differences in fractional deuteration
between apo and ligand-bound states identify the binding
interface: amides protected by the ligand show *lower* uptake
in the bound state. Time courses fitted to $D(t) = D_{max}(1 -
e^{-k_{obs}t})$ give per-peptide rate constants; mapping these
onto the structure yields a dynamics map at peptide (~5–15
residue) resolution — lower resolution than crystallography but
applicable to systems that never crystallize, and sensitive to
conformational dynamics invisible to static structures. The
technique's quantitative limits are set by back-exchange during
quench/digestion (~10–30% depending on protocol), which is why
deuterated (not tritiated) workflows and low-temperature
handling are standard.

## 11. Applications

- **Proteomics**: bottom-up (digest → LC–MS/MS → database search)
  and top-down (intact protein MS/MS) workflows; modern instruments
  identify thousands of proteins per run (exact numbers
  instrument- and sample-dependent).
- **Metabolomics**: untargeted LC–MS profiling with high-resolution
  MS; features are annotated by accurate mass, isotope pattern,
  MS/MS spectra, and retention time.
- **Forensic toxicology**: targeted MRM screens for drugs and
  metabolites; confirmation by accurate mass and isotope ratios.
- **Environmental analysis**: PFAS, pesticides, VOCs by GC–MS or
  LC–MS/MS; isotope dilution for certified quantitation.
- **Petroleum and fuels**: GC×GC–MS for hydrocarbon group-type
  analysis; sulfur speciation by HRMS.
- **Clinical chemistry**: newborn screening by tandem MS/MS
  (e.g., acylcarnitine profiles for fatty-acid oxidation disorders).
- **Space exploration**: in situ MS instruments (e.g., on Mars
  rovers, Rosetta/Philae, Cassini INMS) measure atmospheric and
  surface compositions without sample return.

## 12. Safety

Mass spectrometers use high voltages (up to ~10 kV in ion sources),
high vacuum (rotary and turbomolecular pumps, some cryopumps),
compressed gases (N₂, Ar, He for collision cells and curtain gas),
and lasers (MALDI). Hazards include electrical shock, vacuum
implosion, laser exposure, and chemical exposure from samples.
Standard precautions: interlocked source housings, laser safety
goggles rated for the laser wavelength, adequate ventilation for
exhausted collision gases, and MSDS review for all solvents and
standards. HF-containing mobile phases (e.g., TFA alternatives)
require corrosion-resistant fluidics and dedicated waste streams.

## 13. Frontier research

- **Single-cell and single-molecule MS**: detection of zeptomole
  quantities; approaches include nanoESI, trapped-ion mobility,
  and single-cell proteomics workflows.
- **Native MS of megadalton complexes**: gas-phase preservation of
  virus capsids and ribosomes is being explored; the upper size
  limit of intact gas-phase ions is an open question.
- **Ion mobility–mass spectrometry (IM–MS)**: CCS as a shape
  descriptor; machine-learning predictions of CCS from structure.
- **Photodissociation and action spectroscopy**: IRMPD, UVPD, and
  EED provide structural information complementary to CID.
- **Data-independent acquisition (DIA)**: systematic MS/MS of all
  precursors in a window, enabling retrospective reanalysis.
- **AI-assisted spectral interpretation**: deep-learning models
  predict spectra from structure and vice versa (cf. D046, D099).
- **Miniaturized and ambient MS**: paper-spray, leaf-spray, and
  handheld MS for field analysis.

## 14. Cross-disciplinary links

- **D010 Spectroscopy**: MS is a form of spectroscopy (mass-to-charge
  spectroscopy); MS/MS parallels optical pump–probe methods.
- **D024 Separation Science**: GC–MS and LC–MS are the canonical
  hyphenated techniques; retention time + mass spectrum is the
  identification key.
- **D083 Structural Biology**: native MS, HDX-MS, and cross-linking
  MS probe protein structure and interactions.
- **D045 Nuclear/Radiochemistry**: accelerator mass spectrometry
  (AMS) measures $^{14}$C, $^{10}$Be, etc. at attomole levels for
  dating and tracer studies.
- **D089 Crystallography**: MS complements crystallography for
  heterogeneous or non-crystalline samples.
- **D090 Microscopy/Surface Analysis**: SIMS is a mass-spectrometric
  surface technique; LA-ICP-MS couples laser ablation to MS for
  elemental imaging.

## 15. Synthesis of the domain

Mass spectrometry is the measurement of mass-resolved ions in the
gas phase. Its power derives from the conjunction of (i) ionization
methods that can place molecules of virtually any polarity, size, and
charge state into the gas phase, (ii) mass analyzers spanning six
orders of magnitude in resolution, and (iii) interpretable
fragmentation chemistry. The field's trajectory — from Thomson's
parabola to Fenn's electrospray — has been one of progressively
softening ionization, higher resolution, and higher throughput, with
current frontiers in single-cell analysis, native complexes, and
AI-driven interpretation. The equations of ion motion, Mathieu
stability, and time-of-flight are exact; the fragment-structure
correlations are empirical but extraordinarily well documented in
open libraries (NIST, MassBank, mzCloud). Uncertainties remain in
absolute quantitation in complex matrices, gas-phase structures of
noncovalent complexes, and the interpretation of ultrahigh-resolution
spectra of isomeric mixtures.

## 16. Glossary

- **m/z**: mass-to-charge ratio; the measured quantity in MS.
- **Da (dalton)**: unified atomic mass unit, $1.66053906660\times10^{-27}\,$kg.
- **EI**: electron impact ionization (typically 70 eV).
- **ESI**: electrospray ionization.
- **MALDI**: matrix-assisted laser desorption/ionization.
- **MRM/SRM**: multiple reaction monitoring / selected reaction monitoring.
- **CID**: collision-induced dissociation.
- **MS/MS or MSⁿ**: tandem mass spectrometry / nth-stage MS.
- **CCS**: collision cross-section (from ion mobility).
- **ppm**: parts per million mass accuracy ($10^{-6}$ relative).
- **DBE**: double-bond equivalents.
- **Rayleigh limit**: maximum charge a droplet can hold before Coulomb fission.

## 17. Bibliography (selected, canonical)

- de Hoffmann, E.; Stroobant, V. *Mass Spectrometry: Principles and
  Applications* (Wiley, multiple editions).
- Gross, J. H. *Mass Spectrometry: A Textbook* (Springer, 3rd ed.,
  2017).
- Fenn, J. B.; Mann, M.; Meng, C. K.; Wong, S. F.; Whitehouse,
  C. M. *Science* **1989**, *246*, 64–71 (electrospray ionization).
- Karas, M.; Hillenkamp, F. *Int. J. Mass Spectrom.* **2000**,
  *200*, 71–88 (MALDI review).
- NIST/EPA/NIH Mass Spectral Library (NIST, Gaithersburg).
- IUPAC "Compendium of Analytical Nomenclature" and mass
  spectrometry vocabulary documents.
- March, R. E.; Todd, J. F. J. (eds.) *Practical Aspects of
  Trapped Ion Mass Spectrometry* (CRC Press).

Values for isotope abundances, instrument specifications, and
library sizes should be verified against current IUPAC/NIST sources
before publication.
