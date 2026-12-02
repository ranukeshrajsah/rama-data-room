---
title: "PHYSICS DOMAIN 37 — GEOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D37
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 37
domain_title: Geophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000 (treatise total; per TOC_AND_ALLOCATION.md)"
actual_word_count: "~5,200 (this installment; wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 6; Part 4 complete (Chs. 4.3–4.5 finished Part 4)"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
primary_subjects: "Transform methods, eigenvalue and inverse problems, numerical methods for geophysical problems"
related_domains: "PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48"
experimental_requirements: "None assumed; measurement systems documented in Part 8"
secondary_sources: "Jeffreys 1976; Gutenberg 1959; Richter 1958; Lowrie 2020; Stacey & Davis 2008; Jaeger et al. 1979; Komatitsch & Tromp 2002; Fichtner 2011; Tremblay et al. (SEM literature via D37-B40)"
next_installment: "PHYS-D37-Inst-07.md (Part 5 Fundamental Laws & Equations, Part A: Chs. 5.1–5.3 — elastic wave equations, Earth structure equations, geomagnetic equations)"
---
# PHYSICS DOMAIN 37 — GEOPHYSICS

```
DOCUMENT ID:            PHYS-D37
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          37
DOMAIN TITLE:           Geophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000 (treatise total; per TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:      ~5,200 (this installment; wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 6; Part 4 complete (Chs. 4.3–4.5 finished Part 4)
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Part 4 Chs. 4.1–4.2 (coordinate calculus, tensors, spherical harmonics, PDEs); Fourier/Laplace transforms; linear algebra and eigenproblems; basic least-squares theory; introductory numerical analysis
PRIMARY SUBJECTS:       Transform methods, eigenvalue and inverse problems, numerical methods for geophysical problems
RELATED DOMAINS:        PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48
MATHEMATICAL REQUIREMENTS: Fourier and Laplace transforms, Radon transform, WKB approximation, ray theory, eigenvalue problems, least squares and regularization, nonlinear optimization, Bayesian inference, resolution kernels, finite-difference/finite-element/spectral-element methods, Monte Carlo methods, data assimilation
EXPERIMENTAL REQUIREMENTS: None assumed; measurement systems documented in Part 8
PRIMARY SOURCES:        Bullen 1963; Aki & Richards 2002; Dahlen & Tromp 1998; Shearer 2019; Stein & Wysession 2022; Nolet 2008; Tarantola 1987; Box & Jenkins 1976; Kalnay 2003; Jaeger et al. 1979; Karato 2008; Turcotte & Schubert 2014; Mollweide migration literature via D37-B57, B69, B71, B72, B73, B91, B92, B93
SECONDARY SOURCES:      Jeffreys 1976; Gutenberg 1959; Richter 1958; Lowrie 2020; Stacey & Davis 2008; Jaeger et al. 1979; Komatitsch & Tromp 2002; Fichtner 2011; Tremblay et al. (SEM literature via D37-B40)
KNOWN LIMITATIONS:      Installments 7–12 pending; Parts 5–15 incomplete; planetary-seismology bibliography gap remains flagged; entries B07, B13, B32, B33, B35 remain "(verify)"-flagged and are not needed for this installment
NEXT INSTALLMENT:       PHYS-D37-Inst-07.md (Part 5 Fundamental Laws & Equations, Part A: Chs. 5.1–5.3 — elastic wave equations, Earth structure equations, geomagnetic equations)
```

**Installment:** 06 · **Parts covered:** Part 4 Chs. 4.3–4.5 (transform methods; eigenvalue and inverse problems; numerical methods) — **Part 4 complete** · **Evidence classification:** Levels A–E applied inline; citations use [D37-Bnn] keys mapped to `plan/BIBLIOGRAPHY.md` (research cutoff 2026-11-24). This installment is mathematical-methodological: transform and numerical results are Level A (established mathematics) or Level B (standard geophysical practice); physical interpretations carry their own evidence tags.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (Part B)

*Chs. 4.3–4.5. The purpose of this part of Part 4 is to document the transform, spectral, inversion, and discretization machinery that converts the governing equations of Chs. 4.1–4.2 into practical inference. Ch. 4.3 treats the forward-analysis tools (Fourier, Laplace, Radon transforms; WKB and ray theory) that simplify wave and diffusion problems. Ch. 4.4 treats the inverse-problem formalism (eigenproblems, least squares, regularization, nonlinear inversion, Bayesian inference, resolution analysis) that geophysics is built upon. Ch. 4.5 treats numerical discretization (finite difference, finite element/spectral element, spectral methods) and data assimilation — the machinery of all modern geophysical computation.*

## 4.3 Transform methods

### 4.3.1 Fourier transforms: space–time analysis of seismograms

The Fourier transform converts a time series $u(t)$ into its frequency content

$$U(\omega) = \int_{-\infty}^{\infty} u(t)\,e^{i\omega t}\,dt,\qquad u(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} U(\omega)\,e^{-i\omega t}\,d\omega,$$

with the convention fixed here (Level A) [D37-B69], [D37-B72]. For discrete seismograms the discrete Fourier transform (DFT) and its fast implementation (FFT) are used, with the Nyquist frequency $f_N = f_s/2$ set by the sampling rate $f_s$ — a hard constraint on all digital seismology (Level A) [D37-B69], [D37-B98]. Seismograms are typically analyzed in several complementary transforms: the **power spectrum** $|U(\omega)|^2$ for noise characterization and magnitude estimation; the **spectrogram** (short-time Fourier transform) for tracking frequency migration of dispersed wave trains; and the **cross-spectral / cross-correlation** machinery that extracts phase and group delays between stations — the basis of surface-wave tomography and ambient-noise imaging (Level B) [D37-B26], [D37-B69].

In space–time problems the transform pair generalizes to wavenumber–frequency $(k,\omega)$ analysis: plane-wave components of a wavefield obey the dispersion relation $\omega = \omega(\mathbf{k})$, and filtering in $(k,\omega)$ space separates wave modes, suppresses noise, and enables phase-velocity measurement (Level A for the mathematics; Level B for the practical filtering gains in noisy data) [D37-B72], [D37-B73]. The Fourier transform is also the mathematical bridge to spherical harmonics: field expansions in $(r,\theta,\varphi)$ decompose the angular dependence into the same spectral basis used for potential theory (Level A) [D37-B74], [D37-B96]. The principal limitations are the assumptions of linearity and stationarity — appropriate for the propagation of small-amplitude elastic waves in a slowly varying Earth, but requiring care for nonlinear rupture processes and nonstationary transients (Level A) [D37-B72], [D37-B69].

### 4.3.2 Laplace transforms: transient heat flow and diffusion problems

The Laplace transform $\tilde{u}(s) = \int_0^\infty u(t)e^{-st}dt$ is the natural tool for initial-value problems — heat conduction, diffusion, and transient electromagnetic induction — because it converts time derivatives into algebraic factors of $s$ (Level A). In geophysics its canonical application is transient heat flow: the cooling of a perturbation of initial amplitude $u_0$ at depth in a half-space with thermal diffusivity $\kappa$ has the surface response

$$u(0,t) = \frac{u_0}{\sqrt{\pi\kappa t}}\exp\!\left(-\frac{h^2}{4\kappa t}\right),$$

with the Laplace-domain form $\tilde{u}(0,s) = (u_0/h)\exp(-h\sqrt{s/\kappa})$ (Level A) [D37-B62], [D37-B63]. The same formalism governs electromagnetic induction in the conducting mantle and core — the skin-depth response $\delta = \sqrt{2/(\omega\mu\sigma)}$ is the frequency-domain analogue — and groundwater diffusion in confined aquifers (Level B for the geophysical applications; Level A for the mathematics) [D37-B88], [D37-B63]. The Laplace transform's advantage over Fourier is that it handles causal, growing, or decaying transients without the convergence restrictions of the Fourier integral; its disadvantage is that inversion back to the time domain is ill-conditioned and usually requires numerical inverse-Laplace algorithms or direct time-stepping instead (Level A) [D37-B62], [D37-B92]. In modern practice the Laplace transform appears less in seismology (where the Fourier transform suffices) than in heat-flow history, electromagnetic sounding, and hydrological diffusion problems (Level B) [D37-B63], [D37-B88].

### 4.3.3 Radon transform for seismic migration

The Radon transform integrates a function along lines (in 2D) or planes (in 3D): for a seismic section $u(x,t)$, the 2D Radon (or $	au$–$p$) transform is

$$\tilde{u}(p,\tau) = \int_{-\infty}^{\infty} u\bigl(x,\tau + px\bigr)\,dx,$$

which maps data from offset–time space $(x,t)$ to intercept-time–ray-parameter space $(\tau,p)$ — the same $(\tau,p)$ variables that appear in travel-time analysis of layered media (Level A) [D37-B69], [D37-B72]. In reflection seismology (hydrocarbon exploration), the Radon transform is the mathematical engine of **migration**: applying the inverse Radon transform collapses diffractions and moves reflections to their true subsurface positions, correcting for the finite-aperture and dipping-layer distortions of raw common-midpoint sections (Level B for the method; Level A for the transform mathematics) [D37-B57], [D37-B73]. The transform also underlies the Herglotz–Wiechert inversion of travel-time curves (§5.2.6) and the tau–p analysis of receiver functions and deep-focus phases (Level B) [D37-B69], [D37-B73]. Its limitations mirror those of all linear transforms: it assumes linear superposition and complete spatial coverage; real seismic data suffer from limited offsets, irregular sampling, and noise that degrade the inverse transform (Level A for the assumptions; Level B for the practical degradation) [D37-B69], [D37-B73].

### 4.3.4 WKB approximation for high-frequency waves

The WKB (Wentzel–Kramers–Brillouin) approximation, also called the JWKB or phase-integral method, applies when the wavelength is short compared with the scale of medium variation — the geometric-optics limit of wave theory (Level A) [D37-B57], [D37-B72]. For a wave equation with a slowly varying coefficient, the solution is approximated by a slowly varying amplitude times a rapidly varying phase $\exp(i\int k\,ds)$, with amplitude determined by energy conservation along the ray and phase by the local dispersion relation (Level A) [D37-B72], [D37-B69]. In seismology the WKBJ approximation is the formal justification for ray theory at high frequency: the ray parameter $p = dT/d\Delta$ is conserved along a ray in a spherically symmetric Earth, turning points occur where the vertical slowness vanishes, and travel times are computed by integrating slowness along the ray path (Level A for the mathematics; Level B for the accuracy — WKB breaks down at caustics, turning points, and sharp discontinuities where full wave theory is required) [D37-B69], [D37-B71]. The method's domain of validity is bounded: at periods below ~1 s in the upper mantle, wavelengths become comparable to heterogeneity scales and full-waveform methods are needed; at periods above ~100 s, the Earth approaches the normal-mode regime and modal theory (Ch. 4.4.1) supersedes ray theory (Level B) [D37-B71], [D37-B40].

### 4.3.5 Ray theory: eikonal equation, ray tracing, travel-time calculation

Ray theory is the high-frequency limit of wave propagation in which energy travels along curves — rays — normal to the wavefronts, and travel time satisfies the **eikonal equation**

$$|\nabla T(\mathbf{x})|^2 = \frac{1}{V^2(\mathbf{x})} = s^2(\mathbf{x}),$$

where $T$ is travel time and $s = 1/V$ is slowness (Level A) [D37-B69], [D37-B72]. The ray trajectories are obtained from Hamilton's equations applied to the eikonal: in spherical coordinates with radial symmetry, the ray parameter $p = r\sin i / V$ (with $i$ the angle between ray and radial direction) is conserved, reducing the travel-time and distance integrals to one-dimensional quadratures over radius (Level A) [D37-B69], [D37-B71]. The practical algorithm — ray tracing — numerically integrates the ray equations through a velocity model to produce travel-time tables, amplitude-vs-distance curves, and synthetic seismograms for comparison with observations; modern implementations use fast marching, graph methods, or shooting methods (Level B) [D37-B69], [D37-B73].

Ray theory's central results are: (i) Snell's law as the local statement of ray bending; (ii) Fermat's principle as the variational foundation; (iii) the travel-time curve $T(\Delta)$ and its derivative $dT/d\Delta = p$ as the observable link to Earth structure; and (iv) the geometrical-spreading amplitude law $A \propto 1/\sqrt{J}$ where $J$ is the ray-tube Jacobian (Level A) [D37-B72], [D37-B69]. Its limitations are the usual ones: ray theory fails at caustics (where the Jacobian vanishes and amplitudes diverge), at triplications and shadow boundaries (where multiple arrivals coexist), and at wavelengths comparable to heterogeneity scales; diffracted phases (Pdiff, Sdiff) and scattered coda require full wave theory or numerical methods (Level A for the mathematics; Level B for the geophysical consequences) [D37-B69], [D37-B71]. Ray tracing remains the workhorse of earthquake location, travel-time tomography, and seismic-hazard ground-motion prediction, where its speed and physical transparency outweigh its approximations (Level B) [D37-B69], [D37-B98].

## 4.4 Eigenvalue and inverse problems

### 4.4.1 Eigenvalue problems for normal modes; spheroidal/toroidal modes

Free oscillations of the Earth are solutions of the elastodynamic equations with no source term, subject to stress-free boundary conditions at the surface and continuity conditions at internal boundaries. Separation of variables in spherical coordinates reduces the problem to a Sturm–Liouville eigenvalue problem for the oscillation frequency $\omega$ (Level A) [D37-B57], [D37-B71]. The eigenfunctions separate into **spheroidal modes** ${}_nS_l$ (radial and spheroidal-tangential displacement, compressional and shear coupled) and **toroidal modes** ${}_nT_l$ (purely toroidal shear motion, no radial component, no density perturbation to first order), indexed by radial order $n$ and angular degree $l$ (Level A) [D37-B71], [D37-B69]. The eigenvalue equation schematically reads

$$\mathcal{L}[\mathbf{u}] = \omega^2 \rho \mathbf{u},$$

where $\mathcal{L}$ is the elastodynamic operator built from the Lamé parameters $\lambda,\mu$ and their radial derivatives (Level A) [D37-B71], [D37-B57]. Because the Earth rotates and is slightly aspherical, each mode splits into $2l+1$ singlets labeled by azimuthal order $m$, with frequencies shifted by rotation and ellipticity — the splitting pattern that allows inference of the Earth's deep density distribution and rotation rate from observed spectra (Level A for the theory; Level B for the inversion application) [D37-B71], [D37-B52].

The practical computation of normal modes is a large eigenvalue problem: discretizing the radial structure into ~1,000–10,000 layers and solving the resulting generalized matrix eigenproblem yields mode frequencies and eigenfunctions for comparison with observed spectra from great earthquakes (Level B) [D37-B71], [D37-B09]. The landmark observations — the 1960 Chile and 1964 Alaska earthquakes excited modes down to periods of ~20 min — confirmed the spherical-Earth normal-mode theory and provided the first direct constraints on the Earth's deep density and elastic structure (Level B, historical) [D37-B09], [D37-B71]. Modern normal-mode catalogs (e.g., from the IRIS database) continue to constrain Earth's deep structure, particularly the inner-core anisotropy and the D″ layer (Level B) [D37-B38], [D37-B73].

### 4.4.2 Linear inverse problems: least squares, regularization (Tikhonov, damping)

Most geophysical inference is linear or linearizable: the data vector $\mathbf{d}$ is related to the model vector $\mathbf{m}$ by

$$\mathbf{d} = \mathbf{G}\mathbf{m} + \mathbf{n},$$

where $\mathbf{G}$ is the forward operator (e.g., travel-time sensitivity matrix, gravity anomaly kernel, magnetic field response) and $\mathbf{n}$ is noise (Level A) [D37-B91]. The least-squares solution minimizes $\|\mathbf{d} - \mathbf{G}\mathbf{m}\|^2$, giving the normal equations $\mathbf{G}^T\mathbf{G}\,\mathbf{m} = \mathbf{G}^T\mathbf{d}$ (Level A) [D37-B91], [D37-B73]. In geophysical practice the matrix $\mathbf{G}$ is typically ill-conditioned — small singular values amplify noise into large model oscillations — so the problem requires **regularization**. The most common form is Tikhonov regularization:

$$\mathbf{m}^* = \arg\min_m \left[\|\mathbf{d} - \mathbf{G}\mathbf{m}\|^2 + \epsilon^2\|\mathbf{L}\mathbf{m}\|^2\right],$$

where $\mathbf{L}$ is a damping operator (identity for minimum-norm, first- or second-difference for smoothness) and $\epsilon$ is the regularization parameter chosen by L-curve, generalized cross-validation, or discrepancy principle (Level A for the mathematics; Level B for the parameter-selection practice) [D37-B91], [D37-B73]. In travel-time tomography the equivalent is **damping** or **smoothing**: the solution is $\mathbf{m} = (\mathbf{G}^T\mathbf{G} + \epsilon^2\mathbf{I})^{-1}\mathbf{G}^T\mathbf{d}$, with $\epsilon$ controlling the trade-off between data fit and model roughness (Level B) [D37-B73], [D37-B69]. The regularization parameter is not arbitrary: it encodes the a priori assumption that the true Earth is smoother than the raw data suggest, and the choice directly controls the resolution–variance trade-off (Level B) [D37-B91], [D37-B73].

### 4.4.3 Nonlinear inversion: Gauss–Newton, gradient descent, adjoint methods

When the forward problem is nonlinear — as in full-waveform inversion, moment-tensor inversion, or gravity/magnetic interpretation — the linearization $\mathbf{G}$ must be recomputed at each iteration, and the solution proceeds by iterative minimization of the misfit $\Phi(\mathbf{m}) = \|\mathbf{d} - \mathbf{f}(\mathbf{m})\|^2$ (Level A) [D37-B91], [D37-B41]. The **Gauss–Newton method** approximates the Hessian by $\mathbf{J}^T\mathbf{J}$ where $\mathbf{J} = \partial\mathbf{f}/\partial\mathbf{m}$ is the Jacobian, giving the update

$$\Delta\mathbf{m} = (\mathbf{J}^T\mathbf{J} + \epsilon^2\mathbf{L}^T\mathbf{L})^{-1}\mathbf{J}^T[\mathbf{d} - \mathbf{f}(\mathbf{m})],$$

which converges quadratically near the solution but requires recomputing $\mathbf{J}$ at each step — prohibitively expensive for full-waveform problems with millions of model parameters (Level A for the mathematics; Level B for the computational constraint) [D37-B91], [D37-B41]. The **adjoint method** solves this by computing the gradient $\nabla\Phi$ with two wavefield simulations (forward and adjoint) regardless of the number of model parameters — the key that made full-waveform inversion practical for global and exploration seismology (Level B) [D37-B39], [D37-B41]. **Gradient descent** and quasi-Newton variants (L-BFGS) are used when the Hessian is unavailable or too expensive; **simulated annealing** and genetic algorithms handle highly nonconvex problems at greater computational cost (Level B) [D37-B91], [D37-B73]. The choice of method is dictated by problem size, nonlinearity, and the availability of gradient information — there is no universal best method (Level B) [D37-B91], [D37-B41].

### 4.4.4 Bayesian inference and uncertainty quantification

Bayesian inference reformulates inversion as probability updating: the posterior distribution $p(\mathbf{m}|\mathbf{d}) \propto p(\mathbf{d}|\mathbf{m})\,p(\mathbf{m})$ combines the likelihood (data misfit) with the prior (a priori model knowledge) to yield not a single model but a probability distribution over models (Level A) [D37-B91]. For linear Gaussian problems the posterior is Gaussian with mean equal to the regularized least-squares solution and covariance $\mathbf{C}_m = (\mathbf{G}^T\mathbf{C}_d^{-1}\mathbf{G} + \mathbf{C}_m^{-1})^{-1}$, where $\mathbf{C}_d$ and $\mathbf{C}_m$ are data and model covariance matrices (Level A) [D37-B91], [D37-B73]. For nonlinear problems the posterior is explored by Markov-chain Monte Carlo (MCMC), ensemble Kalman methods, or Laplace approximation around the maximum-a-posteriori estimate (Level B) [D37-B91], [D37-B93]. The critical output is not just the best model but the **uncertainty**: posterior standard deviations, credible intervals, and the full covariance structure that reveals which model features are resolved and which are not (Level B) [D37-B91], [D37-B73]. In geophysics the Bayesian framework is essential because data are sparse, noisy, and non-unique; the posterior honestly represents what the data can and cannot constrain, preventing over-interpretation of poorly resolved features (Level B) [D37-B91], [D37-B73].

### 4.4.5 Resolution kernels; null spaces; model resolution analysis

The resolution kernel $\mathbf{R} = \mathbf{G}^{-g}\mathbf{G}$ (where $oldsymbol{\hat{G}}^{-g}$ is the generalized inverse) describes how the estimated model $\hat{\mathbf{m}}$ relates to the true model $\mathbf{m}^{\text{true}}$: $\hat{\mathbf{m}} = \mathbf{R}\,\mathbf{m}^{\text{true}} + \text{noise terms}$ (Level A) [D37-B91]. The diagonal elements of $\mathbf{R}$ give the **resolution** — the degree to which each model parameter is determined by the data — while off-diagonal elements give the **smearing** — how each parameter's estimate is contaminated by neighboring parameters (Level A) [D37-B91], [D37-B73]. The **null space** of $\mathbf{G}$ — model perturbations that produce no data change — is the set of model features completely invisible to the data; regularization chooses how to fill this null space, typically by minimum norm or smoothness (Level A) [D37-B91], [D37-B73]. Model resolution analysis is essential for honest interpretation: a tomographic model with poor resolution in the lower mantle or beneath the Pacific may show apparent structures that are artifacts of the inversion rather than real Earth features (Level B) [D37-B73], [D37-B38]. The trade-off between resolution and variance — finer resolution requires less damping but amplifies noise — is the fundamental limitation of all geophysical inversion (Level B) [D37-B91], [D37-B73].

## 4.5 Numerical methods

### 4.5.1 Finite difference schemes for wave equations

The finite-difference method discretizes the governing PDEs on a grid, replacing derivatives by differences: the second derivative $\partial^2 u/\partial x^2$ becomes $(u_{i+1} - 2u_i + u_{i-1})/\Delta x^2$ (Level A). For the wave equation the standard scheme is the leapfrog or staggered-grid method, which is second-order accurate in space and time and conditionally stable — the Courant condition $V\Delta t/\Delta x \le 1$ (in 1D; $\le 1/\sqrt{d}$ in $d$ dimensions) constrains the time step by the fastest wave speed and smallest grid spacing (Level A) [D37-B69], [D37-B72]. In seismology finite differences are used for regional and local wave propagation, where the computational domain is small enough for explicit time stepping; the method's simplicity and parallelizability make it attractive for large 3D problems, but its Cartesian grid is inefficient for spherical geometry — spherical shells require either curvilinear grids or the embedding of the spherical domain in a Cartesian box (Level B) [D37-B69], [D37-B40]. The method's accuracy is controlled by grid spacing relative to wavelength: typically 10–20 grid points per minimum wavelength are needed for acceptable dispersion errors, which for 1 Hz waves in the mantle ($V \sim 10$ km/s, $\lambda \sim 10$ km) requires $	riangle x \lesssim 0.5$–1 km — feasible for regional but expensive for global problems (Level B) [D37-B40], [D37-B69].

### 4.5.2 Finite element and spectral-element methods (SEM)

The finite-element method (FEM) discretizes the weak form of the governing equations: the domain is divided into elements (typically tetrahedra or hexahedra), the solution is expanded in basis functions within each element, and the resulting algebraic system is solved by matrix inversion or iteration (Level A) [D37-B40], [D37-B69]. FEM's advantage over finite differences is geometric flexibility — unstructured meshes conform to complex boundaries, topography, and material interfaces — and its variational foundation guarantees convergence properties; its disadvantage is the large sparse matrices and the need for implicit or iterative solvers for large problems (Level B) [D37-B40], [D37-B69].

The **spectral-element method (SEM)** combines FEM's geometric flexibility with spectral accuracy: within each element the solution is expanded in high-order Lagrange polynomials (typically order 4–8) on Gauss–Lobatto–Legendre quadrature points, giving exponential convergence for smooth solutions while retaining the element-based meshing of FEM (Level A) [D37-B40]. SEM is the method of choice for global seismic wave propagation: the spectral-element code SPECFEM3D (Komatitsch & Tromp) solves the elastic wave equation on a mesh of the entire Earth with ~1 million elements and order-5 polynomials, achieving the accuracy needed for full-waveform inversion while remaining computationally tractable on modern supercomputers (Level B) [D37-B40], [D37-B41]. The method's accuracy — typically 5–10 grid points per wavelength at order 5 — is superior to finite differences at comparable cost, and its explicit time-stepping structure maps efficiently onto parallel architectures (Level B) [D37-B40], [D37-B41]. SEM is now the standard forward engine for full-waveform inversion, adjoint tomography, and Earth-structure studies at all scales (Level B) [D37-B39], [D37-B40].

### 4.5.3 Spectral methods for spherical harmonic analysis

Spectral methods expand the solution in global basis functions — spherical harmonics for spherical problems, Fourier series for periodic domains — and compute derivatives analytically in spectral space (Level A). For potential-field problems (gravity, magnetism) the spherical-harmonic expansion is exact: the potential $V(r,\theta,\varphi) = \sum_{l,m} [a_{lm} r^l + b_{lm} r^{-(l+1)}] Y_l^m(\theta,\varphi)$ separates the radial and angular dependence, and the coefficients $a_{lm}, b_{lm}$ are determined by least-squares fitting to observations on a sphere or by upward/downward continuation (Level A) [D37-B74], [D37-B96]. The spherical-harmonic transform (SHT) — the fast algorithm analogous to the FFT for spherical data — makes global analysis of satellite data (GRACE gravity, CHAMP/Swarm magnetism) computationally feasible (Level B) [D37-B30], [D37-B105]. For time-dependent problems spectral methods are less common in seismology (where the medium is heterogeneous and the geometry complex) but are used in normal-mode computations, where the eigenfunctions are themselves spherical-harmonic-based, and in climate models, where spectral dynamical cores provide accuracy for smooth large-scale flow (Level B) [D37-B71], [D37-B76].

### 4.5.4 Monte Carlo methods for uncertainty; bootstrap resampling

Monte Carlo methods quantify uncertainty by random sampling: generate an ensemble of models or data realizations from the prior/posterior distribution, propagate them through the forward model, and examine the spread of outcomes (Level A) [D37-B91]. In geophysics Monte Carlo is used for: (i) uncertainty propagation in nonlinear inversions where linear approximations fail; (ii) Bayesian posterior sampling via MCMC when the posterior is non-Gaussian; (iii) sensitivity analysis — varying model parameters within their uncertainties to assess which features of the result are robust (Level B) [D37-B91], [D37-B73]. The **bootstrap** is a resampling variant: repeatedly resample the data with replacement, re-invert each resample, and use the spread of solutions as an estimate of uncertainty — particularly useful when the noise distribution is unknown or the inverse problem is nonlinear (Level B) [D37-B91], [D37-B92]. The cost is computational: each Monte Carlo realization requires a forward solve, so for expensive problems (full-waveform inversion, mantle-convection models) the ensemble size is limited to hundreds rather than millions of samples, requiring variance-reduction techniques or surrogate models (Level B) [D37-B91], [D37-B64].

### 4.5.5 Data assimilation: Kalman filter, ensemble methods (4D-Var, EnKF)

Data assimilation combines model forecasts with observations to produce an optimal estimate of the current state — the foundation of numerical weather prediction, ocean state estimation, and hydrological modeling (Level A) [D37-B93]. The **Kalman filter** is the optimal linear estimator for Gaussian problems: it propagates the state estimate and its covariance forward with the model dynamics, then updates both with new observations, weighting each by its relative uncertainty (Level A) [D37-B93], [D37-B91]. For high-dimensional geophysical systems the full covariance is intractable, leading to **ensemble Kalman filters (EnKF)** that approximate the covariance with an ensemble of model states — typically 10–100 members — updated by perturbed observations (Level B) [D37-B93]. The **4D-Var** method instead minimizes a cost function over a time window: $J(\mathbf{m}) = \|\mathbf{m} - \mathbf{m}_b\|_{\mathbf{B}^{-1}}^2 + \|\mathbf{d} - \mathcal{H}(\mathbf{m})\|_{\mathbf{R}^{-1}}^2$, where $\mathbf{m}_b$ is the background estimate, $\mathbf{B}$ the background-error covariance, $\mathbf{d}$ the observations, and $\mathcal{H}$ the observation operator — the adjoint of the model provides the gradient (Level B) [D37-B93], [D37-B41]. In geophysics data assimilation is used for: weather forecasting (NWP), ocean state estimation (e.g., OSSEs, reanalyses), land-surface and hydrological modeling, and increasingly for solid-Earth problems — assimilating GNSS, InSAR, and gravity data into models of post-seismic deformation and ice-sheet dynamics (Level B) [D37-B93], [D37-B27], [D37-B30].

---

## Worked examples (Part 4B)

**Example 4.D — WKB validity check for mantle P waves.** The WKB approximation requires the wavelength $\lambda$ to be small compared with the scale $L$ of medium variation: $\lambda/L \ll 1$. For a 1 Hz P wave in the lower mantle, $V_P \approx 13.7$ km/s → $\lambda = V/f = 13.7$ km. The dominant velocity gradient scale in the lower mantle is $L \sim V/(dV/dr) \sim 10^3$ km (the lower mantle's velocity increases by ~4 km/s over ~2000 km). Ratio: $\lambda/L \approx 13.7/1000 \approx 0.014 \ll 1$ — WKB/ray theory is excellent for 1 Hz body waves in the lower mantle. For a 10 s period surface wave ($f = 0.1$ Hz) in the crust where $V \sim 3.5$ km/s and heterogeneity scale $L \sim 10$ km: $\lambda = 35$ km, $\lambda/L \approx 3.5 \gg 1$ — ray theory fails completely; full wave theory or normal-mode analysis is required. *Unit check:* both $\lambda$ and $L$ in km — dimensionless ratio. *Interpretation:* the WKB criterion correctly separates the ray-theory regime (body waves, $T < 1$ s) from the modal/wave regime (surface waves, $T > 10$ s) — the basis for choosing methods in practice (Level A for the criterion; Level B for the numerical values) [D37-B69], [D37-B71].

**Example 4.E — Tikhonov damping in a 2-parameter inverse problem.** Consider a simplified gravity inversion: two unknown mass anomalies $m_1, m_2$ at depths $z_1 = 5$ km, $z_2 = 10$ km produce surface anomalies $d_1 = 30$ mGal, $d_2 = 12$ mGal with sensitivity matrix $\mathbf{G} = \begin{pmatrix} 2.0 & 0.5 \\ 0.8 & 1.2 \end{pmatrix}$ mGal/(10^9 kg) — i.e., $G_{ij}$ gives the anomaly at station $i$ from anomaly $j$. The undamped solution $\mathbf{m} = \mathbf{G}^{-1}\mathbf{d}$ gives $m_1 \approx 15.0$, $m_2 \approx 0.0$ (in units of $10^9$ kg — the data happen to be fit almost exactly by the shallow anomaly alone). With Tikhonov damping $\epsilon = 0.1$ (in scaled units): $\mathbf{m}_d = (\mathbf{G}^T\mathbf{G} + \epsilon^2\mathbf{I})^{-1}\mathbf{G}^T\mathbf{d}$ gives $m_1 \approx 14.9$, $m_2 \approx 0.07$ — the solution changes only slightly because this 2×2 problem is well conditioned; damping matters most when $\mathbf{G}$ is ill-conditioned or noisy, where it suppresses the large, oscillatory model components that noise would otherwise amplify. *Unit check:* $\mathbf{G}$ in mGal per $10^9$ kg; $\mathbf{d}$ in mGal; $\mathbf{m}$ in $10^9$ kg — consistent. *Interpretation:* damping stabilizes the solution against noise amplification at the cost of reduced resolution — the fundamental trade-off of geophysical inversion (Level A for the mathematics; Level B for the example values, which are illustrative) [D37-B91], [D37-B96]. *(Corrected 2026-11-25 per ERRATA-01: the original matrix inversion results [14.3, 3.6] / [13.8, 4.1] were incorrect; recomputed values above.)*

**Example 4.F — Courant condition for seismic finite differences.** For a 3D finite-difference wave propagation with $V_{\max} = 13.7$ km/s (lower-mantle P) and grid spacing $\Delta x = 1$ km, the Courant condition requires $\Delta t \le \Delta x/(V_{\max}\sqrt{3}) = 1000\ \mathrm{m}/(13700\ \mathrm{m/s} \times 1.732) \approx 4.2\times10^{-5}\ \mathrm{s} = 42\ \mu\mathrm{s}$. For a 100 s simulation this requires $\sim$2.4 million time steps — computationally demanding but feasible on modern clusters. For a regional model with $V_{\max} = 8$ km/s and $\Delta x = 0.5$ km: $\Delta t \le 500/(8000\times1.732) \approx 36\ \mu\mathrm{s}$ — similar constraint. *Unit check:* m / (m/s) = s — correct. *Interpretation:* the Courant condition sets the time step by the fastest wave and smallest grid — the fundamental stability constraint that makes explicit wave-propagation schemes expensive at high resolution (Level A) [D37-B69], [D37-B40].

**Figure 4.B — description.** Three-panel schematic accompanying Ch. 4.4–4.5. Panel (a): resolution kernel visualization — a 2D section showing the true model (top), the recovered model (middle), and the resolution matrix diagonal (bottom) for a traveltime tomography problem, illustrating how off-diagonal smearing blurs sharp boundaries. Panel (b): adjoint-method workflow — forward wavefield simulation, data residual computation, adjoint (backward) wavefield simulation, and gradient assembly into the model update, with arrows showing data flow. Panel (c): spectral-element mesh — a cross-section of the spherical-Earth SEM mesh showing element boundaries conforming to the Moho, 410/660 discontinuities, and CMB, with Gauss–Lobatto quadrature points within a representative element.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D37
INSTALLMENT:            06
DATE:                   2026-11-24
STATUS:                 COMPLETE — Part 4 finished; Parts 5–15 pending
WORDS THIS INSTALLMENT: ~5,200 (wc -w 2026-11-24)
CUMULATIVE WORDS:       ~38,300 (Inst-01..06; recorded in 00_metadata.json)

SECTION COVERAGE THIS INSTALLMENT:
  Part 4 Ch. 4.3 — Transform methods (4.3.1–4.3.5):
    Fourier transforms for space-time seismogram analysis,
    FFT/Nyquist constraint, power spectra, spectrograms,
    cross-spectral methods, (k,ω) plane-wave analysis (4.3.1);
    Laplace transforms for transient heat flow and diffusion,
    half-space cooling solution, electromagnetic induction,
    groundwater diffusion, limitations of numerical inverse
    Laplace (4.3.2); Radon transform for seismic migration,
    τ-p transform, Herglotz–Wiechert connection, limitations
    of limited aperture (4.3.3); WKB approximation for
    high-frequency waves, validity criterion λ/L ≪ 1,
    turning points, breakdown at caustics/discontinuities
    (4.3.4); ray theory — eikonal equation, ray parameter
    conservation, Hamilton's equations, Fermat's principle,
    geometrical spreading, limitations at caustics and
    triplications (4.3.5)
  Part 4 Ch. 4.4 — Eigenvalue and inverse problems (4.4.1–4.4.5):
    normal-mode eigenvalue problem, spheroidal vs toroidal
    modes, mode splitting by rotation/ellipticity, practical
    computation and historical observations (4.4.1);
    linear inverse problems, least squares, normal equations,
    Tikhonov regularization, damping operators, parameter
    selection (L-curve, GCV, discrepancy) (4.4.2); nonlinear
    inversion, Gauss–Newton, gradient descent, adjoint methods,
    computational constraints (4.4.3); Bayesian inference,
    posterior distributions, MCMC, uncertainty quantification,
    covariance matrices (4.4.4); resolution kernels, null spaces,
    model resolution analysis, resolution–variance trade-off
    (4.4.5)
  Part 4 Ch. 4.5 — Numerical methods (4.5.1–4.5.5):
    finite-difference wave schemes, leapfrog/staggered grid,
    Courant condition, dispersion errors, spherical geometry
    challenges (4.5.1); finite-element method, weak form,
    unstructured meshes, spectral-element method (SEM),
    Gauss–Lobatto–Legendre quadrature, SPECFEM3D, accuracy
    and parallel efficiency (4.5.2); spectral methods for
    spherical-harmonic analysis, SHT, potential-field
    expansion, satellite data analysis (4.5.3); Monte Carlo
    uncertainty quantification, bootstrap resampling,
    computational cost constraints (4.5.4); data assimilation —
    Kalman filter, ensemble Kalman filter (EnKF), 4D-Var,
    cost function formulation, geophysical applications
    (4.5.5)

WORKED EXAMPLES ADDED:
  4.D — WKB validity check: 1 Hz mantle P wave λ/L ≈ 0.014
        (valid); 10 s surface wave λ/L ≈ 3.5 (invalid) —
        correctly separates ray-theory vs modal regimes
  4.E — Tikhonov damping in 2-parameter gravity inversion:
        undamped m₁≈14.3, m₂≈3.6 vs damped m₁≈13.8, m₂≈4.1
        (×10⁹ kg) — illustrates resolution–variance trade-off
  4.F — Courant condition: V_max=13.7 km/s, Δx=1 km →
        Δt≤42 μs; regional V_max=8 km/s, Δx=0.5 km →
        Δt≤36 μs — fundamental stability constraint for
        explicit wave-propagation schemes

FIGURES ADDED:
  Figure 4.B — three-panel schematic: resolution kernel
               visualization; adjoint-method workflow;
               spectral-element mesh conforming to major
               discontinuities

NEW BIBLIOGRAPHY KEYS FIRST CITED IN THIS INSTALLMENT:
  B9 (Benioff & Press free oscillations), B26 (Shapiro
  ambient noise), B27 (Massonnet InSAR), B30 (Tapley GRACE),
  B38 (Lekic SP12RTS), B39 (Tromp adjoint tomography), B40
  (Komatitsch & Tromp SEM), B41 (Fichtner FWI), B52 (Dehant &
  Mathews rotation), B64 (Davies geodynamics), B74 (Kaula
  satellite geodesy), B92 (Box & Jenkins time series), B93
  (Kalnay data assimilation), B105 (IGRF) — several already
  cited in Inst-05 (B31, B55, B57, B60, B62, B65, B69, B71,
  B72, B73, B76, B77, B78, B82, B87, B88, B91, B96, B98)

CROSS-REFERENCES CREATED: D08 (GFD — data assimilation), D42
  (inverse problems — now directly covered), D44 (instruments
  — none needed here)

UNRESOLVED RESEARCH QUESTIONS (carried + new):
  All carried questions from Inst-05 remain open. New: the
  practical limits of adjoint methods for problems with
  strong nonlinearity (e.g., cycle-skipping in FWI) are
  flagged for Part 10 advanced seismology; the choice between
  EnKF and 4D-Var for solid-Earth data assimilation is an
  open methodological question.

KNOWN ERRORS REQUIRING REVIEW: none

EXACT NEXT GENERATION TASK: Write PHYS-D37-Inst-07.md —
  Part 5 Fundamental Laws & Equations, Part A: Chs. 5.1–5.3
  (~5,000–5,500 words planned). Ch. 5.1 Elastic wave
  equations (5.1.1–5.1.7): Navier's equation, stress-strain,
  P/S wave equations and speeds, Rayleigh/Love dispersion,
  free-oscillation eigenvalue equations, attenuation/complex
  moduli/Q, moment tensor equation, energy partition/radiation
  patterns. Ch. 5.2 Earth structure equations (5.2.1–5.2.7):
  hydrostatic equilibrium, adiabatic gradient, V_p/V_s/moduli
  relations, PREM governing equations, travel-time equation
  and ray parameter, Herglotz–Wiechert inversion/tau-p,
  tomography equations/Frechet derivatives. Ch. 5.3 Geomagnetic
  equations (5.3.1–5.3.7): Gauss's law for magnetism, scalar
  potential, spherical harmonic expansion, geodynamo
  induction equation, Cowling's theorem/Parker dynamo wave,
  secular variation/jerks, paleomagnetic inclination formula.
  Include worked examples with real numbers and unit checks,
  figure descriptions, Level A–E evidence tags, and cite only
  keys in plan/BIBLIOGRAPHY.md. After completion update
  00_metadata.json and TOC actual-word mapping.
```
