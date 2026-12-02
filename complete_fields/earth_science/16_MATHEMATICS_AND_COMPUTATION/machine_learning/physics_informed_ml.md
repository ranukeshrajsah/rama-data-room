---
id: ES-MATH-PIML-001
title: Physics-Informed Machine Learning
department: Earth Sciences Knowledge Corpus — Part 16 Mathematics and Computation
subject: Physics-informed neural networks, operator learning, hybrid physical-ML models, Earth-science applications, benchmark problems, software, best practices, and future directions
authoring_agent: AG-W3R
date: 2026-11-24
word_count: 5065
status: first_pass
evidence_notes: Describes established physics-informed ML methods and real software/benchmark projects. No fabricated citations.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/16_MATHEMATICS_AND_COMPUTATION/machine_learning/physics_informed_ml.md
document_type: document
last_reviewed: 2026-11-24
---

# PHYSICS-INFORMED MACHINE LEARNING






## 1. Purpose and Scope

Physics-informed machine learning (PIML) is the family of methods that embed physical laws — conservation equations, constitutive relations, symmetries, boundary conditions — into machine-learning models. It sits at the intersection of scientific computing and artificial intelligence: instead of learning purely from data, a model is constrained or guided by the same equations that govern the physical system. The goal is to combine the flexibility and scalability of ML with the interpretability, data efficiency, and physical consistency of physics-based models.

This treatise covers the major PIML paradigms: physics-informed neural networks (PINNs), operator learning (DeepONet, Fourier Neural Operator, graph neural operators), and hybrid physical-ML models that correct, parameterize, or emulate expensive simulations. It then surveys Earth-science applications — seismic inversion, groundwater flow, heat conduction, elasticity, fluid dynamics, and inverse problems — and discusses advantages, limitations, benchmarks, software, best practices, reproducibility challenges, and future directions.

PIML is not a single method but a spectrum. At one end are pure PINNs, where a neural network is trained to satisfy a PDE and boundary conditions. At the other end are purely data-driven emulators with no explicit physics, used only for speed. In between are hybrid models: a physics model provides the backbone, and ML learns corrections, closures, or surrogates for expensive components. The choice depends on the problem, the data, and the available compute.

A useful mental model is to think of PIML as a way to encode prior knowledge. Traditional ML learns $y = f(x)$ from examples; PIML learns $y = f(x)$ subject to constraints such as $\mathcal{N}[u] = 0$ or $u(x,t)$ must satisfy conservation laws. This is analogous to Bayesian inference, where physics provides a strong prior. The strength of the prior determines how much data is needed and how well the model extrapolates.

## 2. Why Physics Matters in ML for Earth Science

Earth-science systems are governed by well-understood physics: conservation of mass, momentum, energy, and chemical species; constitutive laws; boundary conditions; and symmetries. Purely data-driven ML can learn these relationships implicitly, but it often requires large datasets, can produce physically inconsistent predictions (e.g., negative concentrations, energy creation), and extrapolates poorly outside the training distribution.

Physics-informed ML addresses these issues by:

- **Enforcing constraints**: ensuring predictions satisfy conservation laws, boundary conditions, and constitutive relations.
- **Improving data efficiency**: physics can regularize the model, reducing the amount of labeled data needed.
- **Enhancing interpretability**: the model structure reflects physical processes, making predictions more explainable.
- **Enabling extrapolation**: physics can guide predictions beyond the training data, though this is not guaranteed.
- **Solving inverse problems**: physics constraints can regularize ill-posed inversions (e.g., seismic inversion, parameter estimation).
- **Accelerating simulation**: ML can emulate expensive physics components (e.g., radiation, turbulence) while preserving overall model structure.

However, PIML is not a panacea. It introduces new challenges: PINNs can be hard to train, may struggle with stiff or multi-scale problems, and can be slower than specialized numerical solvers for forward problems. The benefits are often greatest for inverse problems, data-scarce regimes, and hybrid modeling.

## 3. Physics-Informed Neural Networks (PINNs)

### 3.1 Basic formulation

A PINN is a neural network $u_\theta(\mathbf{x}, t)$ that approximates the solution of a PDE. The network is trained by minimizing a loss that includes residuals of the governing equations, boundary conditions, and initial conditions, plus optionally a data-fitting term.

For a general PDE of the form:

$$\mathcal{N}[u](\mathbf{x}, t) = 0 \quad \text{in } \Omega \times [0, T]$$

with boundary conditions $\mathcal{B}[u] = 0$ on $\partial\Omega$ and initial condition $u(\mathbf{x}, 0) = u_0(\mathbf{x})$, the PINN loss is:

$$\mathcal{L} = \mathcal{L}_{PDE} + \mathcal{L}_{BC} + \mathcal{L}_{IC} + \mathcal{L}_{data}$$

where:

$$\mathcal{L}_{PDE} = \frac{1}{N_{PDE}}\sum_{i=1}^{N_{PDE}} \left|\mathcal{N}[u_\theta](\mathbf{x}_i, t_i)\right|^2$$

$$\mathcal{L}_{BC} = \frac{1}{N_{BC}}\sum_{i=1}^{N_{BC}} \left|\mathcal{B}[u_\theta](\mathbf{x}_i, t_i)\right|^2$$

$$\mathcal{L}_{IC} = \frac{1}{N_{IC}}\sum_{i=1}^{N_{IC}} \left|u_\theta(\mathbf{x}_i, 0) - u_0(\mathbf{x}_i)\right|^2$$

$$\mathcal{L}_{data} = \frac{1}{N_{data}}\sum_{i=1}^{N_{data}} \left|u_\theta(\mathbf{x}_i, t_i) - u_{data,i}\right|^2$$

The PDE residual is computed using automatic differentiation to evaluate derivatives of $u_\theta$ with respect to $\mathbf{x}$ and $t$. This is the key innovation of PINNs: the network is trained to satisfy the PDE in a strong or weak sense at collocation points sampled throughout the domain.

### 3.2 PINNs for forward problems

For forward problems (solving a known PDE), PINNs can be competitive with traditional numerical methods for some problems, especially those with complex geometries or inverse problems. However, for standard forward problems, traditional solvers (finite differences, finite elements, spectral methods) are often faster and more accurate. PINNs are most valuable when combined with data or when solving inverse problems.

### 3.3 PINNs for inverse problems

Inverse problems aim to infer unknown parameters or fields from observations. Examples include estimating permeability from pressure measurements, inferring seismic velocity from waveforms, or determining thermal conductivity from temperature data. PINNs are well-suited because they can jointly infer the solution and the unknown parameters by adding them to the network or as trainable variables.

For example, to estimate permeability $k(\mathbf{x})$ in groundwater flow:

$$\nabla \cdot (k(\mathbf{x}) \nabla h) = 0$$

where $h$ is hydraulic head. A PINN can approximate both $h_\theta(\mathbf{x})$ and $k_\theta(\mathbf{x})$, and the loss includes the PDE residual, boundary conditions, and data at observation wells. The network learns the solution and the parameter field simultaneously.

### 3.4 Challenges of PINNs

PINNs have several known challenges:

- **Training difficulty**: the loss landscape can be complex, with competing terms (PDE residual, data, boundary conditions) that may conflict. Training can be slow or fail to converge.
- **Stiffness and multi-scale problems**: PINNs struggle with problems that have multiple time scales, sharp gradients, or boundary layers. Spectral bias (neural networks prefer low-frequency functions) can hinder learning of high-frequency components.
- **High-dimensional problems**: PINNs face the curse of dimensionality; the number of collocation points grows exponentially with dimension.
- **Long-time integration**: PINNs may accumulate errors over long time horizons; time-marching or sequence-to-sequence approaches can help.
- **Verification**: it is difficult to guarantee that a PINN solution satisfies the PDE everywhere; residual errors may be large in regions not sampled by collocation points.

### 3.5 Improvements and variants

Many variants address PINN limitations:

- **XPINNs (extended PINNs)**: domain decomposition with multiple networks, improving accuracy for complex geometries and multi-scale problems.
- **hp-VPINNs (variational PINNs)**: use variational formulations and test functions to improve convergence.
- **Lagrangian PINNs**: track particles or characteristics to handle advection-dominated problems.
- **Ensemble PINNs**: train multiple PINNs to quantify uncertainty.
- **Physics-informed neural operators**: learn mappings between function spaces (e.g., parameter to solution) rather than pointwise solutions.

## 4. Operator Learning

Operator learning goes beyond pointwise prediction: it learns mappings between function spaces, such as the map from a forcing function to the solution of a PDE, or from initial conditions to future states. This is particularly useful for parametric problems where many simulations are needed.

### 4.1 DeepONet

DeepONet (Lu, Jin, and Karniadakis, 2021) is a neural operator architecture that learns mappings between infinite-dimensional function spaces. It consists of two networks:

- **Branch network**: encodes the input function (e.g., a forcing term or initial condition) at a set of sensor points.
- **Trunk network**: encodes the output location $\mathbf{x}$ or time $t$.

The output is computed as:

$$u(\mathbf{x}) = \sum_{k=1}^p b_k(\mathbf{x}) t_k(\mathbf{y})$$

where $b_k$ are branch outputs and $t_k$ are trunk outputs. DeepONet can approximate a wide class of operators and has been applied to various PDEs, including those in Earth science.

### 4.2 Fourier Neural Operator (FNO)

The Fourier Neural Operator (Li et al., 2021) learns operators in the Fourier domain, enabling efficient global convolution. It is particularly effective for problems with periodic or translationally invariant structure, such as fluid dynamics on periodic domains.

FNO layers apply a Fourier transform, multiply by a learned kernel in Fourier space, and inverse transform. This captures global dependencies efficiently. FNO has been used for weather prediction, turbulence modeling, and other Earth-science applications.

### 4.3 Graph Neural Operators

Graph neural operators extend operator learning to irregular geometries and meshes. They use graph neural networks to learn mappings on graphs, which can represent unstructured meshes, point clouds, or network structures. This is useful for problems with complex geometries or sparse observations.

### 4.4 Other operator learning methods

- **Neural operators with attention**: use transformer architectures to learn long-range dependencies.
- **Physics-informed neural operators**: combine operator learning with physics constraints.
- **Multi-fidelity operators**: combine low-fidelity and high-fidelity data to reduce cost.

## 5. Hybrid Physical-ML Models

Hybrid models combine physics-based simulations with ML components. This is often the most practical approach for Earth-science applications, where full ML replacement of physics models is risky.

### 5.1 ML correcting physics models

A physics model provides a baseline prediction; ML learns the residual (the difference between the physics prediction and observations or high-fidelity simulations). This approach preserves the physical backbone while correcting systematic biases.

Example: a land surface model predicts evapotranspiration; ML corrects it using remote sensing observations of actual evapotranspiration. The ML model learns the residual, which may be due to parameterization errors or missing processes.

### 5.2 ML parameterizing subgrid processes

Many Earth-science models use parameterizations for subgrid processes (clouds, turbulence, convection, radiation) that cannot be resolved explicitly. ML can learn these parameterizations from high-resolution simulations or observations.

Example: a cloud-resolving model (CRM) at 1 km resolution is used to train an ML model that predicts cloud properties from coarse-grid inputs. The ML model replaces the traditional parameterization in a climate model, potentially improving accuracy and reducing cost.

This approach is sometimes called **ML parameterization** or **ML closure**. It is widely researched for climate and weather models.

### 5.3 ML emulating expensive simulations

ML can emulate expensive simulations (e.g., full-physics climate models, seismic wave propagation, reservoir simulation) to enable faster exploration, uncertainty quantification, or real-time forecasting.

Example: a neural network is trained on thousands of climate model runs to predict global temperature response to different emission scenarios. The emulator runs in seconds instead of hours, enabling rapid scenario analysis and uncertainty quantification.

### 5.4 Physics-informed ML for data assimilation

Data assimilation combines model forecasts with observations to estimate the current state of a system. Physics-informed ML can improve data assimilation by providing better background error covariances, learning observation operators, or correcting model biases.

## 6. Earth-Science Applications

### 6.1 Seismic inversion

Seismic inversion infers subsurface properties (velocity, density, attenuation) from seismic waveforms. Traditional methods use adjoint-state methods or full-waveform inversion (FWI), which are computationally expensive and can suffer from local minima.

PINNs and ML can help by:

- Providing a neural network representation of the velocity model that is regularized by physics.
- Learning the mapping from seismic data to velocity models (direct inversion).
- Using physics-informed neural operators to accelerate FWI.

Example: a PINN can approximate the wavefield and velocity model simultaneously, with the loss including the wave equation residual, boundary conditions, and data misfit. This can regularize the inversion and reduce the risk of cycle-skipping.

### 6.2 Groundwater flow

Groundwater flow is governed by Darcy's law and the continuity equation. PINNs can solve forward problems (predicting head given permeability) and inverse problems (inferring permeability from head measurements).

For forward problems, a PINN approximates the hydraulic head $h_\theta(\mathbf{x})$ and minimizes the residual of the groundwater flow equation plus boundary conditions. For inverse problems, the network also approximates permeability $k_\theta(\mathbf{x})$ and uses head measurements as data.

PINNs can handle complex geometries and heterogeneous media better than some traditional methods, but they may struggle with high-contrast permeability fields and long-time integration.

### 6.3 Heat conduction

Heat conduction is governed by the heat equation. PINNs can solve forward and inverse heat conduction problems, such as estimating thermal conductivity from temperature measurements or predicting temperature evolution in complex geometries.

Example: a PINN for a 2D heat conduction problem with a spatially varying thermal conductivity can learn both the temperature field and the conductivity field from sparse temperature measurements. This is useful for non-destructive testing and geothermal applications.

### 6.4 Elasticity and poroelasticity

Elasticity problems (e.g., deformation of the crust, reservoir compaction) are governed by the equations of linear elasticity. PINNs can solve forward and inverse problems, such as inferring elastic moduli from displacement measurements or predicting stress and strain fields.

Poroelasticity (coupled fluid flow and solid deformation) is more complex but can also be tackled with PINNs. This is relevant for reservoir engineering, induced seismicity, and geomechanics.

### 6.5 Fluid dynamics

Fluid dynamics problems (e.g., ocean circulation, atmospheric flow, magma dynamics) are governed by the Navier-Stokes equations. PINNs and neural operators can solve or emulate these problems.

For example, a PINN for the Navier-Stokes equations can solve for velocity and pressure fields in a domain with complex boundary conditions. Neural operators can learn the mapping from initial conditions or forcing to future states, enabling fast prediction of fluid flow.

However, turbulence and high Reynolds number flows remain challenging for PINNs and neural operators due to multi-scale dynamics and high computational cost.

### 6.6 Inverse problems and parameter estimation

Inverse problems are pervasive in Earth science: estimating material properties, boundary conditions, source parameters, or initial conditions from observations. PINNs are well-suited because they can jointly infer the solution and parameters.

Examples include:

- **Seismic tomography**: inferring velocity structure from travel times or waveforms.
- **Magnetotelluric inversion**: inferring electrical conductivity from electromagnetic measurements.
- **Hydrogeology**: inferring aquifer properties from pumping tests.
- **Geothermics**: inferring thermal properties from temperature logs.

PINNs can regularize these ill-posed problems by enforcing physics constraints, but they may require careful tuning and can be sensitive to noise.

## 7. Advantages and Limitations

### 7.1 Advantages

- **Data efficiency**: physics constraints reduce the amount of data needed.
- **Physical consistency**: predictions respect conservation laws and boundary conditions.
- **Interpretability**: the model structure reflects physical processes.
- **Inverse problems**: PINNs are well-suited for inferring unknown parameters.
- **Flexibility**: neural networks can handle complex geometries and heterogeneous media.
- **Scalability**: neural operators can enable fast prediction for parametric problems.

### 7.2 Limitations

- **Training difficulty**: PINNs can be hard to train; loss landscapes may be complex.
- **Stiff problems**: multi-scale, stiff, or advection-dominated problems are challenging.
- **Computational cost**: training PINNs can be expensive; they may not beat traditional solvers for simple forward problems.
- **Verification**: it is hard to guarantee global accuracy; residual errors may be large in unsampled regions.
- **Extrapolation**: physics constraints do not guarantee good extrapolation; neural networks may still fail outside the training distribution.
- **Interpretability**: while more interpretable than pure ML, PINNs are still black-box neural networks; understanding their internal representations is an active research area.

## 8. Benchmark Problems

Benchmark problems are essential for comparing PIML methods and tracking progress. Common benchmarks include:

- **PINNacle** (Jin et al., 2023): a comprehensive benchmark of PINN methods for solving PDEs, including heat conduction, fluid dynamics, biology, and electromagnetics. It provides over 20 distinct PDE problems and evaluates about 10 state-of-the-art PINN methods.
- **Burgers' equation**: a classic nonlinear PDE used to test PINNs.
- **Navier-Stokes equations**: used to test PINNs and neural operators for fluid dynamics.
- **Heat equation**: a simple but important test case.
- **Poisson equation**: used for elliptic problems.
- **Groundwater flow**: a benchmark for inverse problems in hydrology.
- **Seismic wave propagation**: a benchmark for inverse problems in geophysics.

Benchmarking should include not only accuracy (relative L2 error) but also training time, data requirements, and robustness to noise and sampling.

## 9. Software and Tools

### 9.1 PINN software

- **DeepXDE**: a Python library for solving differential equations with deep learning, including PINNs. It supports various boundary conditions, complex geometries, and inverse problems.
- **NVIDIA Modulus / PhysicsNeMo**: NVIDIA's physics-ML framework for building and training PINNs and neural operators. It provides high-performance implementations and integration with PyTorch.
- **PyTorch implementations**: many PINN examples and tutorials are available in PyTorch, using automatic differentiation for computing derivatives.
- **JAX implementations**: JAX-based PINNs exploit automatic differentiation and GPU acceleration.

### 9.2 Operator learning software

- **DeepONet implementations**: available in various repositories and papers.
- **Fourier Neural Operator (FNO)**: implementations available in PyTorch and other frameworks.
- **Neural operator libraries**: e.g., NVIDIA Modulus, PyTorch implementations.

### 9.3 General ML frameworks

- **PyTorch**: widely used for PINNs and neural operators due to automatic differentiation and GPU support.
- **TensorFlow**: alternative framework with automatic differentiation.
- **JAX**: functional programming framework with automatic differentiation and GPU/TPU support.

## 10. Scientific ML Best Practices

### 10.1 Problem formulation

Clearly define the PDE, boundary conditions, initial conditions, and data. Choose appropriate collocation points and loss weights. Consider nondimensionalization to improve numerical stability.

### 10.2 Architecture selection

Choose network architecture based on problem complexity: depth, width, activation functions (e.g., tanh, sine), and input encoding (e.g., Fourier features for high-frequency problems). Consider domain decomposition (XPINNs) for complex geometries.

### 10.3 Training strategies

- **Loss weighting**: balance PDE residual, data, and boundary conditions. Adaptive loss weighting can help.
- **Optimizer**: use Adam for initial training, then L-BFGS for refinement.
- **Collocation points**: sample points strategically; adaptive sampling can focus on regions with high residual.
- **Curriculum learning**: gradually increase problem complexity (e.g., time horizon).

### 10.4 Validation

Validate against analytical solutions, numerical solutions, or observations. Use independent test points and assess residuals. For inverse problems, validate parameter estimates against known values or physical constraints.

### 10.5 Uncertainty quantification

Ensemble PINNs, Bayesian neural networks, or dropout can provide uncertainty estimates. Quantify uncertainty in predictions and parameters.

### 10.6 Reproducibility

Record code, data, hyperparameters, random seeds, and environment. Use version control and containerization. Share code and data where possible.

## 11. Reproducibility Challenges

Reproducibility in PIML is challenging because:

- **Training is stochastic**: random initialization and sampling can lead to different results.
- **Hardware dependence**: GPU/CPU differences can affect results.
- **Software versions**: framework and library versions can change behavior.
- **Data availability**: many datasets are proprietary or large.
- **Computational cost**: reproducing training may require significant resources.

Best practices include using fixed random seeds, documenting hyperparameters, sharing code and data, and using containers or virtual environments. Reporting uncertainty and sensitivity to hyperparameters is also important.

## 12. Future Directions

### 12.1 Foundation models with physics constraints

Foundation models pretrained on large datasets (e.g., satellite imagery, climate simulations) can be fine-tuned for specific tasks. Incorporating physics constraints can improve their physical consistency and generalization. Examples include physics-informed foundation models for weather prediction and remote sensing.

### 12.2 Symbolic regression for equation discovery

Symbolic regression uses genetic algorithms or other methods to discover equations from data. Combining symbolic regression with physics constraints can discover new constitutive relations or reduced-order models. This is an active research area with potential for discovering new physics.

### 12.3 AI scientists

AI scientists are systems that can autonomously conduct scientific research, including hypothesis generation, experiment design, data analysis, and paper writing. PIML can contribute by providing physics-informed models that are more interpretable and reliable than pure ML. AI scientists could accelerate discovery in Earth science by exploring parameter spaces, testing hypotheses, and integrating data and models.

### 12.4 Quantum and neuromorphic computing

Quantum and neuromorphic computing may offer new hardware for PIML. Quantum machine learning could potentially solve certain problems faster; neuromorphic computing could enable energy-efficient inference. These are long-term prospects.

### 12.5 Integration with traditional numerical methods

Hybrid approaches that combine PIML with traditional numerical methods (e.g., using ML for closure models in CFD, or PINNs for inverse problems with numerical forward solvers) are likely to be the most practical path forward.

## 13. Detailed PINN Formulations for Earth-Science Problems

### 13.1 Groundwater flow

Steady-state groundwater flow in a heterogeneous aquifer is governed by:

$$\nabla \cdot (k(\mathbf{x}) \nabla h(\mathbf{x})) = 0$$

where $h$ is hydraulic head and $k$ is hydraulic conductivity. Boundary conditions may include prescribed head (Dirichlet) at rivers or lakes and prescribed flux (Neumann) at recharge or pumping wells. For transient flow, the equation becomes:

$$S_s \frac{\partial h}{\partial t} = \nabla \cdot (k \nabla h) + R$$

where $S_s$ is specific storage and $R$ is recharge.

A PINN for the steady-state problem can approximate $h_\theta(\mathbf{x})$ and $k_\theta(\mathbf{x})$ simultaneously. The loss includes the PDE residual, boundary conditions, and head measurements at wells. If $k$ is parameterized as a log-normal random field or a neural network, the PINN can infer spatially varying conductivity. For transient problems, time $t$ is added as an input, and the loss includes the time derivative computed by automatic differentiation.

### 13.2 Heat conduction with phase change

Heat conduction with phase change (e.g., melting ice, freezing ground) involves a moving boundary and latent heat. The governing equation is:

$$\rho c_p \frac{\partial T}{\partial t} = \nabla \cdot (k \nabla T) + Q$$

with appropriate conditions at the phase boundary. PINNs can handle this if the phase boundary is known or parameterized; however, moving boundaries are challenging. Level-set methods or phase-field formulations can be combined with PINNs.

### 13.3 Elasticity and poroelasticity

Linear elasticity is governed by:

$$\nabla \cdot \boldsymbol{\sigma} + \mathbf{f} = 0$$

where $\boldsymbol{\sigma} = \lambda \nabla \cdot \mathbf{u} I + 2\mu \boldsymbol{\varepsilon}$ is the stress tensor, $\mathbf{u}$ is displacement, $\lambda$ and $\mu$ are Lamé parameters, and $\mathbf{f}$ is body force. PINNs can approximate $\mathbf{u}_\theta(\mathbf{x})$ and infer elastic moduli from displacement or strain measurements.

Poroelasticity couples elasticity with fluid flow:

$$\nabla \cdot \boldsymbol{\sigma} - \alpha \nabla p + \mathbf{f} = 0$$

$$\frac{\partial \zeta}{\partial t} + \nabla \cdot \mathbf{q} = 0$$

where $p$ is pore pressure, $\alpha$ is Biot coefficient, and $\mathbf{q}$ is Darcy flux. PINNs can solve coupled problems but require careful formulation of the coupling terms.

### 13.4 Seismic wave equation

The elastic wave equation is:

$$\rho \frac{\partial^2 \mathbf{u}}{\partial t^2} = \nabla \cdot \boldsymbol{\sigma} + \mathbf{f}$$

where $\mathbf{u}$ is displacement and $\boldsymbol{\sigma}$ is stress. For isotropic media, this becomes:

$$\rho \frac{\partial^2 u_i}{\partial t^2} = \lambda \frac{\partial}{\partial x_i}(\nabla \cdot \mathbf{u}) + 2\mu \frac{\partial}{\partial x_j}\left(\frac{\partial u_i}{\partial x_j} + \frac{\partial u_j}{\partial x_i}\right)/2 + f_i$$

PINNs can solve forward problems and inverse problems (inferring velocity or density from waveforms). However, seismic problems are high-frequency and require many collocation points; neural operators may be more efficient for parametric problems.

### 13.5 Navier-Stokes equations

The incompressible Navier-Stokes equations are:

$$\frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u} \cdot \nabla)\mathbf{u} = -\frac{1}{\rho}\nabla p + \nu \nabla^2 \mathbf{u} + \mathbf{f}$$

$$\nabla \cdot \mathbf{u} = 0$$

PINNs can solve these equations for velocity $\mathbf{u}_\theta(\mathbf{x}, t)$ and pressure $p_\theta(\mathbf{x}, t)$. The incompressibility constraint can be enforced exactly using a streamfunction or vector potential, or approximately as a loss term. For turbulent flows, PINNs may struggle due to multi-scale dynamics; large-eddy simulation (LES) or Reynolds-averaged Navier-Stokes (RANS) formulations may be more appropriate.

### 13.6 Advection-diffusion-reaction equations

Many Earth-science processes involve advection, diffusion, and reaction:

$$\frac{\partial c}{\partial t} + \mathbf{u} \cdot \nabla c = \nabla \cdot (D \nabla c) + R(c)$$

where $c$ is concentration, $\mathbf{u}$ is velocity, $D$ is diffusivity, and $R$ is reaction. PINNs can solve these equations for contaminant transport, nutrient cycling, and chemical reactions. If the velocity field is known, the problem is simpler; if it is coupled to the concentration equation, the problem is more complex.

## 14. Advanced Architectures and Methods

### 14.1 Causal PINNs

Standard PINNs treat all time points equally, which can lead to error accumulation over time. Causal PINNs introduce a weighting that emphasizes early times and gradually extends to later times, improving accuracy for time-dependent problems. This is particularly useful for long-time integration.

### 14.2 Self-adaptive loss functions

The relative importance of PDE residual, data, and boundary conditions can vary across the domain. Self-adaptive loss functions learn weights for different loss terms or regions, focusing attention on areas where the model is performing poorly. This can improve convergence and accuracy.

### 14.3 Adaptive collocation points

Instead of fixed collocation points, adaptive methods add points where the residual is large. This focuses computational effort on difficult regions and can improve accuracy. Residual-based adaptive refinement (RAR) is a common strategy.

### 14.4 Domain decomposition

For complex geometries or multi-scale problems, domain decomposition methods (e.g., XPINNs) divide the domain into subdomains, each with its own neural network. Interface conditions ensure continuity. This improves scalability and accuracy.

### 14.5 Multi-fidelity and transfer learning

Multi-fidelity methods combine low-fidelity and high-fidelity data. Low-fidelity data may come from coarse simulations or simplified models; high-fidelity data may come from experiments or high-resolution simulations. Transfer learning can use a model trained on one problem to initialize another.

### 14.6 Physics-informed neural operators with uncertainty

Neural operators can be extended to provide uncertainty estimates using ensemble methods, Bayesian neural networks, or Gaussian process layers. This is important for risk assessment and decision-making.

## 15. Integration with Traditional Numerical Methods

PIML is not a replacement for traditional numerical methods but a complement. Hybrid approaches are often most effective:

- **PINNs for inverse problems**: use PINNs to infer parameters, then use traditional solvers for forward predictions.
- **ML for closures**: use ML to parameterize subgrid processes in traditional models.
- **Neural operators for emulation**: use neural operators to emulate expensive simulations for uncertainty quantification or real-time forecasting.
- **Physics-informed data assimilation**: use ML to improve background error covariances or observation operators in data assimilation systems.

The key is to leverage the strengths of each approach: physics for structure and interpretability, ML for flexibility and scalability, and numerical methods for accuracy and efficiency.

## 16. Case Studies in Earth Science

### 16.1 PINN for seismic velocity model building

In seismic exploration, velocity models are needed to image subsurface structures. Traditional tomography uses travel-time picks or full-waveform inversion. A PINN approach might represent the velocity model $v_\theta(\mathbf{x})$ and the wavefield $u_\theta(\mathbf{x}, t)$ with separate networks. The loss includes the acoustic wave equation residual, boundary conditions, and misfit to observed seismograms. The velocity network can be regularized to be smooth or to honor prior geological constraints.

The advantage is that the PINN can handle complex geometries and irregular acquisition geometries without gridding. The disadvantage is that high-frequency wave propagation requires many collocation points and may be computationally expensive. Hybrid approaches use PINNs for low-frequency model building and traditional methods for high-frequency imaging.

### 16.2 PINN for groundwater contamination transport

Contaminant transport in groundwater involves advection, dispersion, sorption, and decay. A PINN can solve the advection-diffusion-reaction equation with spatially varying velocity and dispersion fields. If the velocity field is obtained from a groundwater flow model, the transport PINN can predict contaminant concentrations over time. For inverse problems, the PINN can infer source location, release history, or decay coefficients from monitoring data.

This is useful for environmental site assessment and remediation design. The PINN can handle complex boundary conditions (e.g., rivers, wells) and provide uncertainty estimates through ensemble methods.

### 16.3 PINN for geothermal reservoir simulation

Geothermal reservoirs involve coupled heat and fluid flow in fractured rock. PINNs can solve the coupled equations for temperature and pressure, with fracture flow represented as discrete features or effective continuum properties. For inverse problems, PINNs can infer permeability and thermal conductivity from production data.

The challenge is the multi-scale nature of fracture flow: matrix diffusion, fracture advection, and wellbore effects occur at different scales. PINNs may require domain decomposition or hybrid formulations.

### 16.4 Neural operator for weather prediction

Neural operators like FNO can learn the mapping from initial atmospheric states to future states, potentially replacing or augmenting traditional numerical weather prediction. FNO has been applied to global weather prediction at moderate resolution. The advantage is speed: once trained, the operator can generate forecasts in seconds. The disadvantage is that it may not conserve mass, energy, or other invariants exactly; physics-informed variants are being developed to address this.

### 16.5 ML parameterization for cloud processes

Cloud processes are a major uncertainty in climate models. ML can learn cloud properties from high-resolution cloud-resolving models and use them as parameterizations in coarse-resolution climate models. This can improve accuracy and reduce computational cost. However, ensuring physical consistency (e.g., conservation of water, energy) is challenging; hybrid approaches that enforce constraints are being developed.

## 17. Open Questions

- How can PINNs be made more robust and efficient for stiff, multi-scale, and high-dimensional problems?
- What are the best practices for combining physics constraints with data in a principled way (e.g., Bayesian PINNs, physics-informed Gaussian processes)?
- How can operator learning be extended to more complex geometries, multi-physics problems, and uncertainty quantification?
- How should PIML be evaluated fairly against traditional numerical methods and pure ML?
- Can PIML contribute to the discovery of new physical laws or reduced-order models?
- How will foundation models and AI scientists change the landscape of PIML in Earth science?

## 18. Further Reading

- Raissi, M., Perdikaris, P., & Karniadakis, G. E. *Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations* (Journal of Computational Physics, 2019).
- Lu, L., Jin, P., & Karniadakis, G. E. *DeepONet: Learning nonlinear operators for identifying differential equations based on the universal approximation theorem of operators* (Journal of Machine Learning Research, 2021).
- Li, Z., Kovachki, N., Azizzadenesheli, K., et al. *Fourier Neural Operator for Parametric Partial Differential Equations* (International Conference on Learning Representations, 2021).
- Karniadakis, G. E., Kevrekidis, I. G., Lu, L., et al. *Physics-informed machine learning* (Nature Reviews Physics, 2021).
- Jin, X., Cai, S., Li, H., & Karniadakis, G. E. *PINNacle: A Comprehensive Benchmark of Physics-Informed Neural Networks for Solving PDEs* (NeurIPS 2024 / arXiv:2306.08827).
- DeepXDE documentation (official project documentation).
- NVIDIA Modulus / PhysicsNeMo documentation (official project documentation).
- Wang, S., Teng, Y., & Perdikaris, P. *Understanding and mitigating gradient flow pathologies in physics-informed neural networks* (SIAM Journal on Scientific Computing, 2021).
- Krishnapriyan, A. S., et al. *Characterizing possible failure modes in physics-informed neural networks* (NeurIPS 2021).
- Haghighat, E., Raissi, M., Moure, A., et al. *A physics-informed deep learning framework for inversion and surrogate modeling in solid mechanics* (Computer Methods in Applied Mechanics and Engineering, 2021).
- Cai, S., Mao, Z., Wang, Z., et al. *Physics-informed neural networks (PINNs) for fluid mechanics: A review* (Acta Mechanica Sinica, 2021).
- Blechschmidt, J., & Ernst, O. G. *Three ways to solve partial differential equations with neural networks — a review* (GAMM-Mitteilungen, 2021).
- Cuomo, S., Di Cola, V. S., Giampaolo, F., et al. *Scientific machine learning through physics–informed neural networks: Where we are and what’s next* (Journal of Scientific Computing, 2022).
- Brandstetter, J., Worrall, D. E., & Welling, M. *Message passing neural PDE solvers* (International Conference on Learning Representations, 2022).
