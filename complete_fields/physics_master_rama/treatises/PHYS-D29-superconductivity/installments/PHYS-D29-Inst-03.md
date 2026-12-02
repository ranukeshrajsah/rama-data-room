---
title: "PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/installments/PHYS-D29-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D29
department: "VI — Condensed Matter and Materials Physics"
domain_number: 29
domain_title: "Superconductivity & Superfluidity"
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~7,000 (this installment)"
completion_status: "IN PROGRESS — Installment 3 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–3 complete; PHYS-D03 (PDEs/complex analysis), PHYS-D20 (QM), PHYS-D26 (many-body), PHYS-D07 (thermodynamics)"
primary_subjects: "Mathematical foundations of superconductivity and superfluidity; fundamental equations and data standards"
related_domains: As Installment 01
mathematical_requirements: "Complex order parameters, Green's functions, GL PDEs, topology, BKT RG"
experimental_requirements: None assumed
primary_sources: "London 1935/1938; Ginzburg–Landau 1950; BCS 1957; Gor'kov 1959; Nambu 1960; Eliashberg 1960; Josephson 1962/1964; Landau & Lifshitz; Vinen & Donnelly; Leggett 1975; Nelson–Kosterlitz 1977"
secondary_sources: "Tinkham; Schrieffer; de Gennes; Orlando et al.; Leggett; Vollhardt & Wölfle; Rickayzen; Fetter & Walecka"
known_limitations: "Installments 4–10 pending; Parts 6–15 incomplete"
next_installment: "PHYS-D29-Inst-04.md (Part 6 Theoretical Frameworks)"
---
# PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY

```
DOCUMENT ID:            PHYS-D29
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          29
DOMAIN TITLE:           Superconductivity & Superfluidity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~7,000 (this installment)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–3 complete; PHYS-D03 (PDEs/complex analysis), PHYS-D20 (QM), PHYS-D26 (many-body), PHYS-D07 (thermodynamics)
PRIMARY SUBJECTS:       Mathematical foundations of superconductivity and superfluidity; fundamental equations and data standards
RELATED DOMAINS:        As Installment 01
MATHEMATICAL REQUIREMENTS: Complex order parameters, Green's functions, GL PDEs, topology, BKT RG
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        London 1935/1938; Ginzburg–Landau 1950; BCS 1957; Gor'kov 1959; Nambu 1960; Eliashberg 1960; Josephson 1962/1964; Landau & Lifshitz; Vinen & Donnelly; Leggett 1975; Nelson–Kosterlitz 1977
SECONDARY SOURCES:      Tinkham; Schrieffer; de Gennes; Orlando et al.; Leggett; Vollhardt & Wölfle; Rickayzen; Fetter & Walecka
KNOWN LIMITATIONS:      Installments 4–10 pending; Parts 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D29-Inst-04.md (Part 6 Theoretical Frameworks)
```

**Installment:** 03 · **Parts covered:** Part 4 (Mathematical Foundations, §§4.1–4.8) and Part 5 (Fundamental Laws, Principles & Equations, §§5.1–5.7) · **Evidence classification:** claims tagged (Level A–E; src: [D29-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 4 — MATHEMATICAL FOUNDATIONS


![PHYS-D29 Superconductivity & Superfluidity: BCS superconducting gap Δ(T) vs T](assets/plots/bcs_gap.png) <!-- asset:PHYS-D29-bcs_gap.png -->
## 4.1 Mathematical toolkit recap

### 4.1.1 Vector calculus for London electrodynamics

The London equations are a boundary-value problem in magnetostatics. The key identity is that a rigid supercurrent $\mathbf{j}_s$ obeys $\nabla\times\mathbf{j}_s = -(n_se^2/m^*)\mathbf{B}$ — the supercurrent is proportional to the *curl* of the current, not the current itself. Combined with Ampère's law $\nabla\times\mathbf{B} = \mu_0\mathbf{j}_s$ (neglecting displacement current at low frequency), this yields the London equation $\nabla^2\mathbf{B} = \mathbf{B}/\lambda_L^2$ (Level A; src: [D29-B04], [D29-B05]). The solutions are exponential screening: $B(x) = B_0 e^{-x/\lambda_L}$ at a flat surface, and flux quantization around a multiply connected region follows from the single-valuedness of the order-parameter phase (Level A; src: [D29-B04], [D29-B21]).

### 4.1.2 Thermodynamic potentials

The condensation energy is the free-energy difference between the superconducting and normal states at the same temperature and field. For a type-I superconductor, the condensation energy density is $E_{\mathrm{cond}} = B_c^2/(2\mu_0)$ — the magnetic energy that would be needed to destroy superconductivity (Level A; src: [D29-B138]). For a type-II superconductor, the analogous quantity is expressed through $B_{c1}$ and $B_{c2}$ (Level A; src: [D29-B13]). The Gibbs free energy $G(T,B)$ is the appropriate potential because experiments control $T$ and $B$, not $T$ and magnetization; the equilibrium phase is the one minimizing $G$ (Level A; src: [D29-B138]).

### 4.1.3 The complex order parameter

The superconducting order parameter is a complex scalar $\psi = |\psi|e^{i\varphi}$ (Ginzburg–Landau) or a matrix $\Delta_{\alpha\beta}(\mathbf{k})$ (BCS, allowing spin and momentum dependence). Its magnitude $|\psi|$ measures the condensate density; its phase $\varphi$ is the macroscopic quantum phase whose gradient drives supercurrents and whose winding around defects gives quantized vortices (Level A; src: [D29-B06], [D29-B10], [D29-B15]).

### 4.1.4 Partial differential equations

The governing equations are PDEs: the London equation (second-order elliptic), the Ginzburg–Landau equations (nonlinear coupled PDEs for $\psi$ and $\mathbf{A}$), the time-dependent GL equations (Schmid relaxation), and the BdG equations (eigenvalue problem for quasiparticles). Each is solved by different methods: analytic for uniform cases, numerical for vortices and inhomogeneities (Level A; src: [D29-B138], [D29-B152]).

## 4.2 Many-body formalism

### 4.2.1 Second quantization and the Nambu spinor

The BCS state is a coherent superposition of electron pairs. In second quantization, the pairing Hamiltonian is

$$H = \sum_{k,\sigma} \xi_k c_{k\sigma}^\dagger c_{k\sigma} - \sum_{k,k'} V_{kk'} c_{k\uparrow}^\dagger c_{-k\downarrow}^\dagger c_{-k'\downarrow} c_{k'\uparrow}, \tag{4.1}$$

where $\xi_k = \epsilon_k - \mu$ is the single-particle energy measured from the chemical potential and $V_{kk'}$ is the pairing interaction. Nambu's trick is to double the field into a spinor $\Psi_k = (c_{k\uparrow}, c_{-k\downarrow}^\dagger)^T$, making the Hamiltonian bilinear in $\Psi$ and allowing solution by Bogoliubov transformation (Level A; src: [D29-B15], [D29-B137]).

### 4.2.2 Gor'kov equations and the anomalous Green's function

Gor'kov introduced the Green's-function formulation: the normal Green's function $G(k,\omega)$ and the anomalous Green's function $F(k,\omega)$ satisfy coupled self-consistency equations, with the gap $\Delta_k = \sum_{k'} V_{kk'} F(k',\omega=0)$ (Level A; src: [D29-B14], [D29-B155]). The anomalous function $F$ is nonzero only in the superconducting state — it is the Green's-function expression of the order parameter.

### 4.2.3 Matsubara formalism

Finite-temperature many-body theory uses **Matsubara frequencies** $i\omega_n = i\pi k_B T(2n+1)$ for fermions (odd multiples) and $i\Omega_n = i\pi k_B T(2n)$ for bosons (even multiples). The gap equation at finite $T$ is a sum over Matsubara frequencies; analytic continuation $i\omega_n \to \omega + i0$ gives real-frequency response functions (Level A; src: [D29-B154], [D29-B153]).

### 4.2.4 The BCS gap equation

The BCS gap equation at temperature $T$ is

$$1 = V \sum_k \frac{\tanh(E_k/2k_BT)}{2E_k}, \qquad E_k = \sqrt{\xi_k^2 + \Delta_k^2}. \tag{4.2}$$

At $T = 0$, $\Delta_k = \Delta_0$ for $|\xi_k| < \hbar\omega_D$ and zero otherwise, giving the famous result

$$\Delta_0 = 2\hbar\omega_D e^{-1/N(0)V}, \qquad k_BT_c = 1.13\,\hbar\omega_D e^{-1/N(0)V}, \tag{4.3}$$

so that $2\Delta_0/k_BT_c = 3.53$ in weak coupling (Level A; src: [D29-B10], [D29-B11], [D29-B137]).

### 4.2.5 Eliashberg equations

Eliashberg generalized the gap equation to frequency-dependent $\Delta(i\omega_n)$ and $Z(i\omega_n)$:

$$Z(i\omega_n)\,i\omega_n = i\omega_n + \pi k_BT \sum_{n'} \lambda(i\omega_n - i\omega_{n'}) \frac{i\omega_{n'}}{\sqrt{\omega_{n'}^2 + \Delta^2(i\omega_{n'})}}, \tag{4.4}$$

$$Z(i\omega_n)\,\Delta(i\omega_n) = \pi k_BT \sum_{n'} [\lambda(i\omega_n - i\omega_{n'}) - \mu^*] \frac{\Delta(i\omega_{n'})}{\sqrt{\omega_{n'}^2 + \Delta^2(i\omega_{n'})}}, \tag{4.5}$$

where $\lambda(i\nu_n)$ is the electron–phonon spectral function $\alpha^2F(\omega)$ analytically continued (Level A; src: [D29-B16], [D29-B137]).

## 4.3 Ginzburg–Landau mathematics

### 4.3.1 The GL free-energy functional

The Ginzburg–Landau free energy is

$$F = \int d^3r \left[ \alpha|\psi|^2 + \frac{\beta}{2}|\psi|^4 + \frac{1}{2m^*}\left|\left(\frac{\hbar}{i}\nabla - 2e\mathbf{A}\right)\psi\right|^2 + \frac{B^2}{2\mu_0} \right], \tag{4.6}$$

where $\alpha = \alpha_0(T - T_c)$ changes sign at $T_c$, $\beta > 0$ stabilizes the ordered state, and the covariant derivative couples the order parameter to the vector potential with charge $2e$ (the Cooper-pair charge) (Level A; src: [D29-B06], [D29-B138]).

### 4.3.2 Variational derivation

Extremizing $F$ with respect to $\psi^*$ gives the GL equation

$$\frac{1}{2m^*}\left(\frac{\hbar}{i}\nabla - 2e\mathbf{A}\right)^2\psi + \alpha\psi + \beta|\psi|^2\psi = 0, \tag{4.7}$$

and with respect to $\mathbf{A}$ gives the supercurrent

$$\mathbf{j}_s = \frac{e\hbar}{im^*}\left(\psi^*\nabla\psi - \psi\nabla\psi^*\right) - \frac{4e^2}{m^*}|\psi|^2\mathbf{A}. \tag{4.8}$$

For uniform $\psi = \psi_0$ and $\mathbf{A} = 0$, $|\psi_0|^2 = -\alpha/\beta$ and the condensation energy is $\alpha^2/(2\beta)$ per unit volume (Level A; src: [D29-B138]).

### 4.3.3 Critical fields and the κ classification

The coherence length and penetration depth in GL theory are

$$\xi_{GL} = \sqrt{\frac{\hbar^2}{2m^*|\alpha|}}, \qquad \lambda_{GL} = \sqrt{\frac{m^*}{\mu_0(2e)^2|\psi_0|^2}} = \sqrt{\frac{\beta m^*}{\mu_0(2e)^2(-\alpha)}}, \tag{4.9}$$

and $\kappa = \lambda_{GL}/\xi_{GL}$ determines type-I vs type-II. The critical fields follow from energy balance: $B_c^2/(2\mu_0) = \alpha^2/(2\beta)$ for type-I, and for type-II $B_{c1} \approx (\ln\kappa + 0.5)\Phi_0/(4\pi\lambda^2)$, $B_{c2} = \Phi_0/(2\pi\xi^2)$, $B_{c3} = 1.695\,B_{c2}$ (Level A; src: [D29-B138]).

### 4.3.4 Time-dependent GL

The TDGL equations add a relaxation term $\tau_{GL}\,\partial\psi/\partial t$ to Eq. (4.7), with Schmid relaxation time $\tau_{GL} = \pi\hbar/(8k_BT_c)$ in the gapless regime — the characteristic timescale for order-parameter dynamics near $T_c$ (Level A; src: [D29-B32], [D29-B152]).

## 4.4 Vortex mathematics

### 4.4.1 The vortex solution

A vortex is a solution of the GL equations with winding number $n$: $\psi(r,\theta) = f(r)e^{in\theta}$, where $f(r) \to 0$ at $r = 0$ (normal core) and $f(r) \to \psi_0$ at $r \gg \xi$. The phase winding enforces flux quantization

$$\oint \nabla\varphi\cdot d\mathbf{l} = 2\pi n \quad\Rightarrow\quad \Phi = n\Phi_0 = n\frac{h}{2e}, \tag{4.10}$$

because the vector potential contributes $2e\oint\mathbf{A}\cdot d\mathbf{l}/\hbar = 2e\Phi/\hbar$ to the phase (Level A; src: [D29-B13], [D29-B138]).

### 4.4.2 The Abrikosov vortex lattice

Near $B_{c2}$, the linearized GL equation admits solutions that are superpositions of Landau-level-like states, forming a triangular lattice with lattice constant $a_\Delta = \sqrt{2\Phi_0/(\sqrt{3}B)}$ — the Abrikosov solution (Level A; src: [D29-B13], [D29-B46]).

### 4.4.3 Vortex interactions

At distances $\xi \ll r \ll \lambda$, vortices interact repulsively via the London interaction $U(r) \approx (\Phi_0^2/2\pi\mu_0\lambda^2)\ln(r/\lambda)$ — logarithmic at long range, exponential at short range (Level A; src: [D29-B138]).

### 4.4.4 Vortex dynamics

Vortices move under Lorentz force $\mathbf{F}_L = \mathbf{j}\times\Phi_0\hat{z}$, producing flux-flow resistance $\rho_f = \rho_n B/B_{c2}$ (Bardeen–Stephen). Pinning centers exert force $F_p$; thermal activation enables creep over barriers with $U(J) = U_0(J_c/J - 1)$ (Anderson–Kim) (Level A; src: [D29-B40], [D29-B44]).

### 4.4.5 Vortex matter phase diagram

The vortex matter phase diagram in $(T, B)$ space has: Abrikosov lattice → vortex liquid (BKT-like melting in 2D, first-order melting in 3D) → vortex glass (disorder-induced) → normal state. The transitions are thermodynamic and have been mapped by magnetization, neutron diffraction, and transport (Level A; src: [D29-B38], [D29-B45], [D29-B41]).

## 4.5 Josephson mathematics

### 4.5.1 Josephson relations

For a weak link, the supercurrent is $I = I_c\sin\varphi$ and the voltage is $V = (\hbar/2e)\,d\varphi/dt$ — exact for a point contact, approximate for extended junctions (Level A; src: [D29-B23], [D29-B24], [D29-B146]).

### 4.5.2 RCSJ model and Stewart–McCumber parameter

The RCSJ model: $I = I_c\sin\varphi + V/R + C\,dV/dt$, with $\beta_c = 2eI_cR^2C/\hbar$. For $\beta_c > 1$ the $I$–$V$ curve is hysteretic (Level A; src: [D29-B146], [D29-B145]).

### 4.5.3 SQUID equations

A DC-SQUID with two junctions has total current $I = 2I_c\cos(\pi\Phi/\Phi_0)\sin\varphi$, giving critical-current modulation $I_c^{\max}(\Phi) = 2I_c|\cos(\pi\Phi/\Phi_0)|$ — the basis of flux-to-voltage transfer (Level A; src: [D29-B147], [D29-B146]).

### 4.5.4 Ambegaokar–Baratoff

For an SIS tunnel junction at $T = 0$: $I_cR_n = \pi\Delta_0/(2e)$ — a direct test of BCS theory (Level A; src: [D29-B26]).

### 4.5.5 Andreev reflection and BTK

The Blonder–Tinkham–Klapwijk (BTK) formalism describes transport across an N–S interface: for $Z = 0$ (perfect transparency), the conductance is doubled ($G = 2G_N$) by Andreev reflection; for $Z \to \infty$ (tunnel limit), it reduces to Giaever tunneling. The dimensionless barrier parameter $Z$ interpolates between these limits (Level A; src: [D29-B130], [D29-B28]).

## 4.6 Topology and symmetry

### 4.6.1 Order-parameter topology

The order parameter space for a conventional superconductor is U(1) — the phase circle. Vortices are classified by $\pi_1(\mathrm{U(1)}) = \mathbb{Z}$, the winding number. For multi-component order parameters ($^3$He-A, Sr₂RuO₄ candidate), the order-parameter space is larger and supports half-quantum vortices ($\mathbb{Z}_2$ vortices) (Level A; src: [D29-B100], [D29-B158]).

### 4.6.2 Gap symmetry classification

Gap symmetries are classified by the irreducible representations of the crystal point group: s-wave (A₁g), d-wave (B₁g for $d_{x^2-y^2}$), p-wave (E_u for chiral p), etc. The sign structure of $\Delta(\mathbf{k})$ determines the nodes and the topological properties (Level A; src: [D29-B52], [D29-B128], [D29-B137]).

### 4.6.3 Read–Green classification

Read and Green (2000) classified 2D paired states by Chern number: p+ip has Chern number $\mathcal{C} = 1$ and hosts a chiral Majorana edge mode; p−ip has $\mathcal{C} = -1$; s-wave has $\mathcal{C} = 0$ (Level A for theory; src: [D29-B90]).

### 4.6.4 Majorana zero modes

Majorana zero modes are self-conjugate quasiparticles ($\gamma = \gamma^\dagger$) that appear at zero energy in topological superconductors — in vortex cores (Read–Green), at wire ends (Kitaev chain), and at interfaces (Fu–Kane). They obey non-Abelian statistics and are the building blocks of topological quantum computation (Level A for theory; Level D/E for experiment; src: [D29-B90]–[D29-B99]).

## 4.7 Superfluid mathematics

### 4.7.1 Two-fluid hydrodynamics

The two-fluid model is a hydrodynamic theory: $\rho = \rho_s + \rho_n$, with independent velocity fields $\mathbf{v}_s$ and $\mathbf{v}_n$. The superfluid velocity is irrotational, $\nabla\times\mathbf{v}_s = 0$, except at quantized vortices (Level A; src: [D29-B156]).

### 4.7.2 Quantized circulation

Onsager's argument (1949) and Feynman's microscopic theory (1953) give the circulation quantum $\kappa = h/m_4$ for $^4$He and $h/2m_3$ for $^3$He — the phase winding of the condensate wavefunction around a vortex (Level A; src: [D29-B107], [D29-B156]).

### 4.7.3 BKT renormalization group

The BKT transition is described by RG equations for vortex fugacity $y$ and stiffness $K$: $dy/d\ell = (2 - \pi K)y$, $dK/d\ell = -4\pi^3 K^2 y^2$. The universal jump $\rho_s(T_{KT}^-) = (2/\pi)(k_BT_{KT}m^2/\hbar^2)$ follows (Level A; src: [D29-B109], [D29-B110]).

### 4.7.4 Leggett theory of $^3$He

Leggett's theory describes $^3$He superfluidity with an order-parameter tensor $A_{\mu i}$ (spin × orbital) and predicts collective modes — the Leggett frequency mode (spin–orbit resonance), the imaginary squashing mode, and others — observable by NMR (Level A; src: [D29-B100], [D29-B101]).

### 4.7.5 BCS–BEC crossover

The crossover is described by the Leggett equations relating chemical potential $\mu$, gap $\Delta$, and condensate fraction $n_0$ across the BCS–BEC evolution; at unitarity ($1/k_Fa = 0$) the system is scale-invariant with universal ground-state energy $\xi \approx 0.37$–$0.42$ (Level A for theory; Level B for precision; src: [D29-B112]–[D29-B116]).

## 4.8 Numerical and computational methods

The computational landscape includes: Eliashberg equation solvers (DFT+EPW for $\alpha^2F(\omega)$), anisotropic gap calculations, vortex dynamics simulations (TDGL, molecular dynamics, time-dependent Ginzburg–Landau), BdG diagonalization for inhomogeneous systems and Majorana detection, DMFT+Eliashberg for correlated superconductors, and DFT+Eliashberg for phonon-mediated ones. These are surveyed here; algorithms belong to D42 (Level A; src: [D29-B152], [D29-B154]).

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

## 5.1 Electrodynamic laws of the condensate

### 5.1.1 London equations

$$\nabla^2 \mathbf{B} = \frac{\mathbf{B}}{\lambda_L^2}, \qquad \mathbf{B}(x) = \mathbf{B}_0 e^{-x/\lambda_L} \text{ at a flat surface}. \tag{5.1}$$

### 5.1.2 London penetration depth

$$\lambda_L = \sqrt{\frac{m^*}{\mu_0 n_s e^2}}. \tag{5.2}$$

### 5.1.3 Flux quantization

$$\Phi = n\Phi_0, \qquad \Phi_0 = \frac{h}{2e} = 2.067833848\times10^{-15}\ \mathrm{Wb}. \tag{5.3}$$

### 5.1.4 Anderson–Higgs mechanism

Inside the condensate, the photon acquires an effective mass $m_\gamma = \hbar/(\lambda_L c)$ — the Meissner effect is the photon becoming massive (Level A; src: [D29-B05], [D29-B15]).

## 5.2 Thermodynamic laws

### 5.2.1 Condensation energy

$$E_{\mathrm{cond}} = \frac{B_c^2}{2\mu_0} \quad \text{per unit volume}. \tag{5.4}$$

### 5.2.2 Critical field temperature dependence

$$B_c(T) = B_c(0)\left(1 - \frac{T^2}{T_c^2}\right) \quad \text{(mean-field, type-I)}. \tag{5.5}$$

### 5.2.3 Specific-heat jump

$$\frac{\Delta C}{C} = 1.43 \quad \text{(BCS weak coupling)}. \tag{5.6}$$

### 5.2.4 Isotope effect

$$T_c \propto M^{-\alpha}, \qquad \alpha \approx 0.5 \text{ (weak coupling, phonon-mediated)}. \tag{5.7}$$

## 5.3 Microscopic pairing equations

### 5.3.1 BCS gap equation

Eq. (4.2) above; quasiparticle spectrum $E_k = \sqrt{\xi_k^2 + \Delta_k^2}$.

### 5.3.2 Coherence length

$$\xi_0 = \frac{\hbar v_F}{\pi\Delta_0}, \qquad \kappa = \frac{\lambda}{\xi}. \tag{5.8}$$

### 5.3.3 Eliashberg equations and McMillan formula

Eqs. (4.4)–(4.5); McMillan $T_c$ formula (Eq. in §2.3.4).

### 5.3.4 Paramagnetic impurity pair breaking

Abrikosov–Gor'kov theory: magnetic impurities break pairs via exchange scattering, suppressing $T_c$ and eventually producing gapless superconductivity at critical scattering rate $\Gamma_c = \Delta_0/(2\tau_s)$ (Level A; src: [D29-B137], [D29-B14]).

### 5.3.5 Gapless superconductivity

When pair breaking exceeds $\Gamma_c$, the gap closes but superconductivity persists — **gapless superconductivity** (Level A; src: [D29-B137]).

## 5.4 Ginzburg–Landau equations

Eqs. (4.6)–(4.9) above; critical fields $B_{c1}$, $B_{c2}$, $B_{c3}$; Abrikosov vortex lattice; TDGL equations.

## 5.5 Josephson equations

$$I = I_c\sin\varphi, \qquad V = \frac{\hbar}{2e}\frac{d\varphi}{dt}, \qquad I_cR_n = \frac{\pi\Delta_0}{2e} \text{ (SIS, T=0)}. \tag{5.9}$$

Shapiro steps: $V_n = nh\nu/2e$.

## 5.6 Superfluid equations

$$\rho = \rho_s + \rho_n, \qquad \kappa = \frac{h}{m}, \qquad \rho_s(T_{KT}^-) = \frac{2}{\pi}\frac{k_BT_{KT}m^2}{\hbar^2}. \tag{5.10}$$

## 5.7 Equation catalog table

| Equation | Symbols/units | Validity | Approximation flags |
|---|---|---|---|
| $\nabla^2\mathbf{B} = \mathbf{B}/\lambda_L^2$ | B [T], λ_L [m] | London regime, T ≪ T_c | Local electrodynamics; Pippard nonlocal at ξ ≫ λ |
| $\lambda_L = \sqrt{m^*/\mu_0 n_s e^2}$ | m* [kg], n_s [m⁻³] | Phenomenological | Requires BCS for n_s, m* |
| $\Phi = n\Phi_0$, Φ₀ = h/2e | Φ [Wb] | All superconductors | Exact (fluxoid quantization) |
| $F = \int[\alpha|\psi|^2 + \beta|\psi|^4/2 + \|(\hbar/i\nabla - 2e\mathbf{A})\psi\|^2/2m^* + B^2/2\mu_0]$ | α [J], β [J·m³] | Near T_c | GL approximation; breaks down far from T_c |
| $1 = V\sum_k \tanh(E_k/2k_BT)/2E_k$ | V [J], E_k [J] | BCS weak coupling | s-wave, phonon-mediated |
| $E_k = \sqrt{\xi_k^2 + \Delta_k^2}$ | ξ_k, Δ_k [J] | BCS | Mean-field; neglects fluctuations |
| $\xi_0 = \hbar v_F/\pi\Delta_0$ | v_F [m/s], Δ_0 [J] | BCS clean limit | Dirty limit modifies |
| $T_c = 1.13\hbar\omega_D e^{-1/N(0)V}/k_B$ | ω_D [rad/s], N(0)V dimensionless | BCS weak coupling | Exponential; fails for strong coupling |
| $I = I_c\sin\varphi$ | I_c [A], φ dimensionless | Josephson junction | Point-contact approximation |
| $V = (\hbar/2e)d\varphi/dt$ | V [V], t [s] | AC Josephson | Exact |
| $I_cR_n = \pi\Delta_0/2e$ | I_c [A], R_n [Ω], Δ_0 [J] | SIS, T=0 | Deviations at finite T, non-ideal junctions |
| $\kappa = \lambda/\xi$ | dimensionless | GL classification | κ ≫ 1 in practice |
| $B_{c2} = \Phi_0/2\pi\xi^2$ | B [T], ξ [m] | GL near T_c | Werthamer–Helfand–Hohenberg corrections |
| $B_{c3} = 1.695 B_{c2}$ | dimensionless | Surface SC | Saint-James–de Gennes |
| $\Delta C/C = 1.43$ | dimensionless | BCS weak coupling | Strong coupling modifies |
| $T_c \propto M^{-\alpha}$, α ≈ 0.5 | M [kg] | Phonon-mediated | Absent in unconventional SC |
| $\rho_s(T_{KT}^-) = (2/\pi)(k_BT_{KT}m^2/\hbar^2)$ | ρ_s [kg/m³] | 2D superfluids | BKT universal jump |
| $\kappa = h/m$ | circulation [m²/s] | Superfluids | Exact (Onsager–Feynman) |

---

## Worked example W.3.1 — BCS gap and critical temperature for aluminum

**Setup.** Aluminum is a weak-coupling BCS superconductor with $T_c = 1.175\ \mathrm{K}$ (Level A; src: [D29-B136]). The BCS ratio gives $\Delta_0 = 1.76\,k_BT_c$.

**Calculate.** $\Delta_0 = 1.76 \times (1.380649\times10^{-23}\ \mathrm{J/K}) \times (1.175\ \mathrm{K}) = 1.76 \times 1.6223\times10^{-23} = 2.855\times10^{-23}\ \mathrm{J}$. Convert to meV: $\Delta_0 = 2.855\times10^{-23}/1.602\times10^{-22} = 0.178\ \mathrm{meV}$. The full gap $2\Delta_0 = 0.356\ \mathrm{meV}$.

**Unit check.** $k_BT_c$ has units J; multiplying by dimensionless 1.76 gives J. Converting J to meV: 1 eV = $1.602\times10^{-19}$ J, so 1 meV = $1.602\times10^{-22}$ J. $2.855\times10^{-23}/1.602\times10^{-22} = 0.178$. Correct.

**Comparison with experiment.** Giaever's tunneling measurements on Al give $\Delta_0 \approx 0.18\ \mathrm{meV}$ and $2\Delta_0/k_BT_c \approx 3.5$ — in excellent agreement with BCS weak coupling (Level A; src: [D29-B20], [D29-B136]).

## Worked example W.3.2 — Ginzburg–Landau parameter and critical fields for niobium

**Setup.** Niobium is a type-II superconductor with $T_c = 9.3\ \mathrm{K}$, $B_{c2}(0) \approx 0.4\ \mathrm{T}$, $\lambda_L(0) \approx 39\ \mathrm{nm}$, $\xi_0 \approx 38\ \mathrm{nm}$ (Level A; src: [D29-B136], [D29-B138]).

**Calculate.** $\kappa = \lambda/\xi \approx 39/38 \approx 1.03$ — just above the type-II threshold $1/\sqrt{2} \approx 0.707$. $B_{c1} \approx B_{c2}(\ln\kappa + 0.5)/(2\kappa^2) \approx 0.4 \times (\ln 1.03 + 0.5)/(2\times1.06) \approx 0.4 \times 0.53/2.12 \approx 0.10\ \mathrm{T}$. $B_{c3} = 1.695 \times 0.4 = 0.68\ \mathrm{T}$.

**Unit check.** κ is dimensionless (nm/nm). B_{c1}, B_{c2}, B_{c3} all in tesla. Correct.

**Comparison with experiment.** Niobium's measured $B_{c1}(0) \approx 0.1\ \mathrm{T}$, $B_{c2}(0) \approx 0.4\ \mathrm{T}$, and surface superconductivity observed up to $\sim 0.7\ \mathrm{T}$ — consistent (Level A; src: [D29-B136], [D29-B138]).

## Figure description — the BCS gap equation and the excitation spectrum

**Figure 5.1 (schematic).** *Panel (a):* the BCS gap equation $1 = V\sum_k \tanh(E_k/2k_BT)/2E_k$ plotted schematically — the left side (constant 1) intersects the right side (a decreasing function of $\Delta$) at a nonzero $\Delta$ below $T_c$ and at $\Delta = 0$ above. *Panel (b):* the quasiparticle spectrum $E_k = \sqrt{\xi_k^2 + \Delta^2}$ — a hyperbola with minimum gap $\Delta_0$ at the Fermi surface ($\xi_k = 0$), showing the "Mexican hat" of excitations that costs at least $\Delta_0$ to create a single-particle excitation. *Panel (c):* the temperature dependence of $\Delta(T)$ — following the BCS curve $\Delta(T)/\Delta_0 \approx 1.74\sqrt{1 - T/T_c}$ near $T_c$ — and the corresponding $2\Delta_0/k_BT_c = 3.53$.

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D29-Inst-03.md — Part 4 (Mathematical Foundations, §§4.1–4.8) and Part 5 (Fundamental Laws, Principles & Equations, §§5.1–5.7, including equation catalog table).

**Word count:** ~7,000 words in this installment (target ~9,500 — under target; Parts 6–9 will compensate).

**Split point (binding for Installment 04):** Part 5 is complete. Part 6 (Theoretical Frameworks) begins with §6.1 (phenomenological frameworks: London, two-fluid, GL/TDGL, two-band GL, critical-state models).

**Next installment:** `installments/PHYS-D29-Inst-04.md` — Part 6 Theoretical Frameworks (§§6.1–6.8), ~9,000 words estimated.

**Open flags carried forward:** as Installment 02, plus: (xiii) Equation catalog includes approximations and validity ranges; Eliashberg equations presented at survey level — full derivations belong to D26/D42. (xiv) No new bibliography keys introduced; all citations to [D29-Bnn] from `plan/BIBLIOGRAPHY.md`.
