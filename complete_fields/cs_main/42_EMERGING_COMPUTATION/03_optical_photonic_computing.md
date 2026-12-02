---
id: em-003
title: "Optical and Photonic Computing"
domain: "Emerging Computation"
subdomain: "Optics-Based Computing"
abstract: "Optical and photonic computing: computing with light for ultra-fast, low-power information processing, optical neural networks, photonic integrated circuits, and quantum-classical hybrid photonic systems."
keywords: ["optical computing", "photonic computing", "optical neural network", "photonic integrated circuit", "silicon photonics", "optical interconnect", "quantum photonics"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.3"
sources:
  - "Shen et al., 'Deep learning with coherent nanophotonic circuits' (2017)."
  - "Harris et al., 'Linear programmable nanophotonic processors' (2018)."
  - "Bogaerts et al., 'Programmable photonic circuits' (2020)."
  - "Feldmann et al., 'Parallel convolutional processing using an integrated photonic tensor core' (2021)."
verification_status: "unverified_draft"
evidence_class: "experimentally_demonstrated"
related: ["em-002", "em-004", "em-010"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/42_EMERGING_COMPUTATION/03_optical_photonic_computing.md
document_type: document
last_reviewed: 2026-11-25
---

# Optical and Photonic Computing

## 1. Why Compute with Light?

Optical computing uses photons — light — as the information carrier and the physical substrate of computation. The motivation is quantitative, not aesthetic:

- **Bandwidth**: a single optical fiber carries terabits per second across the telecom C-band; the entire RF spectrum accessible to electronics is a tiny fraction of optical bandwidth.
- **Speed**: light propagates at ~3×10^8 m/s in vacuum and ~2×10^8 m/s in silicon waveguides; propagation delays are picoseconds per millimeter, orders of magnitude below electronic gate delays at scale.
- **Parallelism**: wavelength-division multiplexing (WDM) lets thousands of independent channels coexist in one waveguide; spatial multiplexing lets many modes or waveguides compute simultaneously.
- **Energy**: a photon in a low-loss waveguide travels meters with negligible loss; optical interconnects already move data between chips at lower energy than copper at high bandwidth.
- **No RC delay**: photons do not charge capacitances; the fundamental speed limit of electronic interconnects does not apply.

The catch: photons do not interact with each other in linear media, and optical nonlinearities are weak. Linear operations (matrix multiplication, convolution, Fourier transforms) map beautifully onto optics; nonlinear operations (activation functions, comparisons, logic) are the hard part — which is why practical photonic computers are overwhelmingly *hybrid*: optical linear algebra, electronic nonlinearities.

## 2. Photonic Integrated Circuits (PICs)

A photonic integrated circuit fabricates optical components — waveguides, modulators, detectors, couplers — on a chip, analogous to how an electronic IC fabricates transistors. The platform determines the trade-offs:

### 2.1 Material platforms

| Platform | Wavelength | Loss (dB/cm) | Modulation | CMOS-compatible | Strengths |
|---|---|---|---|---|---|
| Silicon photonics (Si) | 1.55 µm | ~1–3 | Plasma dispersion (weak) | Yes | Dense integration, foundry access |
| Silicon nitride (SiN) | Visible–IR | ~0.1–1 | Weak ( Kerr ) | Partial | Ultra-low loss, nonlinear optics |
| Indium phosphide (InP) | 1.55 µm | ~1–3 | Strong (QCSE) | No | On-chip lasers, modulators |
| Thin-film lithium niobate (TFLN) | 1.55 µm | ~0.2–1 | Very strong (Pockels) | Emerging | Best electro-optic efficiency |
| Silicon-germanium (SiGe) | 1.55 µm | — | Detectors only | Yes | Integrated photodetectors |

### 2.2 Core components

- **Waveguides**: confine light by total internal reflection or photonic bandgap; ridge and strip waveguides in Si, SiN.
- **Modulators**: encode electrical information onto light via phase or amplitude modulation. Mach-Zehnder interferometer (MZI) modulators, microring resonators, and electro-absorption modulators (EAMs) are the main types.
- **Photodetectors**: convert optical power to photocurrent; germanium-on-silicon photodiodes are standard.
- **Beam splitters and couplers**: directional couplers and multimode interferometers split and combine light; essential for interferometric computation.
- **Phase shifters**: thermo-optic (slow, µs) or electro-optic (fast, GHz) elements that tune the optical path length — the programmable element in most photonic processors.

### 2.3 The Mach-Zehnder interferometer as a 2×2 unitary

The workhorse of programmable photonics is the MZI. Two waveguides coupled by directional couplers form a 2×2 interferometer:

$$U_{MZI} = \begin{pmatrix} \cos\theta & -i\sin\theta \\ -i\sin\theta & \cos\theta \end{pmatrix} \begin{pmatrix} e^{i\phi_1} & 0 \\ 0 & e^{i\phi_2} \end{pmatrix}$$

where $\theta$ is set by the coupler and $\phi_1, \phi_2$ by phase shifters. By tuning $\phi_1 - \phi_2$, the MZI implements any 2×2 unitary operation — a beam splitter of arbitrary ratio and phase. A mesh of $O(N^2)$ MZIs can implement any $N \times N$ unitary matrix, which is the foundation of programmable photonic processors.

## 3. Optical Neural Networks: Matrix Multiplication in Light

The dominant application of photonic computing is accelerating the linear algebra at the heart of neural networks — matrix-vector multiplication, convolution, and Fourier transforms.

### 3.1 Why optics is good at matrix multiplication

A matrix-vector product $y = Wx$ is a set of $M$ dot products, each a sum of products. Optics provides both operations natively:

- **Multiplication** = attenuation or phase modulation of light by a weight.
- **Addition** = coherent superposition of light at a beamsplitter or detector.
- **Parallelism** = all $M$ outputs computed simultaneously across $M$ waveguides.

The result: a photonic tensor core computes $y = Wx$ in the time light takes to traverse the chip — picoseconds — with energy set by the laser power and detector sensitivity, not by transistor switching.

### 3.2 Implementation approaches

**MZI mesh (Reck decomposition)**: A triangular or rectangular mesh of MZIs implements an arbitrary unitary matrix via the Reck decomposition — any $N \times N$ unitary can be factored into $N(N-1)/2$ two-mode interferometers. This is the approach of Harris et al. (2018) "linear programmable nanophotonic processors" and underlies most programmable photonic chips. The matrix elements are set by phase-shifter voltages; once programmed, the chip performs the matrix product passively at the speed of light.

**Wavelength-division multiplexing (WDM)**: different wavelengths carry different input neurons; a single waveguide processes many values in parallel. Combined with microring weight banks, WDM enables dense weight storage — each ring resonates at a specific wavelength and encodes one weight via its resonance shift.

**Coherent detection**: homodyne or heterodyne detection measures the optical field amplitude and phase, enabling signed (positive and negative) matrix elements — essential for neural networks where weights can be negative.

**Broadcast-and-weight**: a simpler architecture where input light is broadcast to all outputs and each output applies a weighted sum via microring filters; less flexible than MZI meshes but simpler to program.

### 3.3 Convolution and Fourier transforms

Convolution — the core of CNNs — is multiplication in the Fourier domain. Photonic Fourier transform units (arrayed waveguide gratings, AWGs; or free-space optics) perform the transform at light speed; multiplication by a kernel is element-wise phase/amplitude modulation; an inverse transform reconstructs the result. This "Fourier optics" approach has demonstrated high-speed image convolution.

## 4. Photonic Computing Paradigms

### 4.1 Analog photonic computing

The optical neural network approach: light performs the linear algebra; the result is detected and digitized. Precision is limited by shot noise, laser noise, and ADC resolution — typically 4–8 bits effective, similar to analog electronic CIM.

### 4.2 Digital photonic computing

All-optical digital logic: NOT, AND, OR gates using interferometers and nonlinear elements. Historically demonstrated (e.g., optical bistability in nonlinear cavities) but impractical — optical nonlinearity is weak, requiring high power or long interaction lengths. Digital photonics remains niche except for specialized functions.

### 4.3 Quantum photonics

Photons are natural qubits: polarization, path, or time-bin encode quantum states; linear optics implements quantum gates probabilistically; single-photon detectors measure outcomes. Photonic quantum computing (see `em-004` on molecular/DNA computing for related unconventional paradigms) is a distinct field — boson sampling, linear optical quantum computing (KLM protocol), and photonic quantum processors from Xanadu, PsiQuantum, and others. The key advantage of photonics for quantum computing is room-temperature operation and natural flying-qubit interconnects; the disadvantage is probabilistic two-qubit gates requiring massive resource overhead for error correction. Photonic quantum computing is experimentally demonstrated at small scale and commercially emerging for specialized applications (quantum communication, simulation), but fault-tolerant universal quantum computing remains a long-term goal.

### 4.4 Neuromorphic photonics

Spiking photonic neural networks: integrate-and-fire neurons implemented by optical cavities with saturable absorbers; spikes are optical pulses. Ultra-low latency and energy; research-stage.

## 5. Photonic Interconnects: The Commercial Reality

The most commercially mature photonic technology is not computing but *interconnect*: moving data between chips and racks with light.

- **Silicon photonics transceivers**: 400G/800G pluggable modules and co-packaged optics (CPO) for datacenter scale-up and scale-out.
- **Optical I/O for accelerators**: companies like Ayar Labs, Lightmatter, and others integrate photonic I/O directly onto AI accelerator chips, replacing copper SerDes with optical links to eliminate the power and reach limits of electrical interconnect.
- **Optical circuit switching**: reconfigurable photonic switches route light without OEO conversion; used in datacenter fabrics and high-performance computing.
- **Photonic neural network chips**: Lightmatter's Passage, Lightelligence's PIXL, and Celestial AI's optical processors target AI inference with photonic matrix cores.
- **Diffractive optical neural networks**: free-space optics with 3D-printed phase masks implement deep neural networks passively; research-stage but promising for inference at the speed of light.
- **Photonic reservoir computing**: delay-line photonic reservoirs implement recurrent neural networks for temporal processing; see `em-009` for reservoir computing.

## 6. Photonic Computing Hardware: State of the Art

| System | Approach | Scale | Precision | Status |
|---|---|---|---|---|
| Harris et al. (2018) | MZI mesh | 56×56 | ~4 bits | Research |
| Shen et al. (2017) | MZI + WDM | ~100×100 | ~5 bits | Research |
| Lightmatter Passage | MZI + WDM | ~large | ~4–6 bits | Commercial sampling |
| Lightelligence PIXL | Diffractive + MZI | Large | ~4 bits | Commercial sampling |
| Celestial AI | Photonic tensor core | TBD | ~6 bits | Commercial sampling |
| Ayar Labs TeraPHY | Photonic I/O | N/A (interconnect) | N/A | Commercial |

## 7. Applications

- **AI inference**: matrix multiplication acceleration for transformers and CNNs at low latency; the main commercial driver.
- **Signal processing**: FFT, convolution, and filtering in optics; historical strength, modern resurgence with PICs.
- **Communications**: optical interconnects, switches, and routers — the mature application.
- **Sensing**: optical coherence tomography, LiDAR, spectrometers — photonics-native applications.
- **Scientific computing**: optical Fourier transforms for image processing, holography, and beam shaping.

## 8. Challenges and Open Problems

1. **Optical nonlinearity**: weak in most materials; activation functions require either electronic conversion or specialized nonlinear devices (saturable absorbers, phase-change materials).
2. **Loss accumulation**: every component adds loss; large meshes require optical amplification or limit scale.
3. **Precision**: shot noise and laser noise limit effective precision to ~4–8 bits.
4. **Programming**: programming photonic meshes requires solving inverse problems to set phase shifters for a target matrix; automated calibration is an active research area.
5. **Integration**: on-chip lasers, detectors, and modulators must be co-integrated; heterogeneous integration (InP lasers on Si) is maturing but complex.
6. **Scalability**: large matrices need many waveguides and phase shifters; chip area and power for tuning are limits.
7. **Calibration drift**: thermo-optic phase shifters drift with temperature; maintaining matrix accuracy requires active calibration.
8. **Laser integration**: on-chip lasers (InP) are not CMOS-compatible; heterogeneous integration adds cost and complexity.

## 9. Detailed Worked Example: Programming an MZI Mesh

Consider a 4×4 unitary matrix $U$ to be implemented on a rectangular MZI mesh. The Reck decomposition factors $U$ into a product of 2×2 unitaries: $U = D \cdot U_{12} U_{13} U_{14} U_{23} U_{24} U_{34}$, where each $U_{ij}$ acts on modes $i$ and $j$ and $D$ is a diagonal phase matrix. Each $U_{ij}$ is implemented by one MZI with two phase shifters.

The programming procedure: (1) compute the target matrix elements $U_{ij}$; (2) apply the decomposition algorithm to get the sequence of 2×2 unitaries; (3) for each 2×2 unitary $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$, set the MZI's internal phase shifter to $\theta = \arccos(|a|)$ and external phase shifter to $\phi = \arg(a) - \arg(b)$ (up to the coupler convention); (4) apply voltages to the thermo-optic or electro-optic phase shifters; (5) calibrate by sweeping phase shifters and measuring output powers to correct for fabrication errors.

The total number of MZIs for $N$ modes is $N(N-1)/2$; for $N = 64$, that's 2016 MZIs — feasible on a single chip but challenging for calibration. Phase-shifter tuning power is a key constraint: thermo-optic shifters consume ~mW each, so a large mesh can dissipate watts just for programming.

## 10. Photonic Neural Network Training

Training photonic neural networks is an active research area. Two approaches:

- **In-situ training**: the photonic chip itself is part of the training loop; gradients are computed by finite differences or adjoint methods using optical measurements. Slower but accounts for device nonidealities.
- **Offline training + deployment**: train a digital neural network, then map weights to photonic components (phase shifters, microring detunings). Simpler but ignores device variation and noise.

The nonlinearity problem is central: photonic meshes implement linear operations; activation functions (ReLU, sigmoid) require either electronic conversion or specialized nonlinear photonic devices (saturable absorbers, semiconductor optical amplifiers operating in saturation, phase-change materials). Hybrid architectures — optical linear layers, electronic nonlinearities — are the practical compromise.

## 11. Case Study: Lightmatter's Photonic AI Chips

Lightmatter's Passage and Enchant chips integrate photonic tensor cores with electronic control logic. The photonic core performs matrix multiplication at the speed of light; electronic circuits handle data movement, activation functions, and I/O. Reported performance: ~160 TOPS for inference at ~10 W — competitive with GPUs for specific workloads but not yet general-purpose. The company's strategy is to target inference for large models where matrix multiplication dominates and energy efficiency is critical.

## 12. Optical Interconnect Economics: Why Photonics Won the Datacenter

The commercial success of photonics is in interconnect, not computing — and the reasons are instructive. Copper interconnects face a fundamental limit: at high frequencies, the skin effect and dielectric loss attenuate signals, limiting reach to ~1 m at 100 Gbps per lane. Optical fibers have loss of ~0.2 dB/km — four orders of magnitude better — and carry THz of bandwidth in a fiber thinner than a human hair.

The economics: a 400G optical transceiver costs ~$400–800 and consumes ~15–20 W; an equivalent copper solution (active electrical cables) costs similar but consumes more power and has shorter reach. At datacenter scale — millions of links — the power savings of optics are billions of dollars annually. Co-packaged optics (CPO), which integrates photonic engines directly onto switch or accelerator packages, eliminates the pluggable module entirely and reduces power further by removing electrical SerDes between chip and module.

This economic success creates a virtuous cycle for photonic computing: the same fabrication infrastructure (silicon photonics foundries, InP lasers, fiber attach) that builds transceivers can build photonic compute cores. The marginal cost of adding a photonic tensor core to an AI accelerator is primarily the photonic IC itself, not a new supply chain.

## 13. Honest Maturity Assessment

Optical computing is **experimentally demonstrated for linear algebra and in early commercialization for AI inference and interconnects**. The physics is proven; MZI meshes implement arbitrary matrices; photonic tensor cores deliver real matrix multiplication. However:

- It is workload-specific: linear algebra yes, general-purpose computing no.
- Nonlinearities are the bottleneck — most practical systems are hybrid optical-electronic.
- Precision (~4–8 bits) limits applicability to noise-tolerant ML workloads.
- Photonic interconnects are commercially mature; photonic *computing* is not.

The realistic role is as **co-processors for matrix-heavy inference** and **optical interconnects**, complementing rather than replacing electronic processors.

## 14. Exercises

1. Derive the Reck decomposition for a 4×4 unitary matrix: show how it factors into 6 MZIs and compute the phase-shifter settings for a target matrix.
2. Implement a photonic matrix multiplication simulation: model MZI mesh transfer matrices and verify $y = Wx$ for a random complex matrix.
3. Analyze the precision limit of an optical neural network: model shot noise and ADC quantization for a 64×64 matrix core and estimate effective bits.
4. Design a WDM weight bank: specify microring resonances for 32 wavelength channels and compute crosstalk between adjacent rings.
5. Compare photonic vs. electronic matrix multiplication for a transformer layer: estimate latency, energy, and throughput for each approach.
6. Derive the transfer matrix of a directional coupler: model two coupled waveguides and compute the power splitting ratio vs. coupling length.
7. Design a microring weight bank for WDM matrix multiplication: specify ring radii for 16 wavelength channels and compute the weight encoding via resonance shift.
8. Analyze the impact of optical loss on neural network accuracy: model 0.1 dB/cm waveguide loss and 1 dB/component loss for a 64×64 MZI mesh and estimate signal-to-noise ratio.
9. Implement a photonic convolution using Fourier optics: specify the optical setup (lenses, masks) for a 3×3 kernel and compute the output field.
10. Evaluate the scalability of photonic computing: estimate the maximum matrix size achievable on a 1 cm² chip given waveguide pitch and phase-shifter density.

## 14. Summary

Optical and photonic computing use light for information processing, exploiting photons' speed, bandwidth, and parallelism for ultra-fast, low-power computation. Photonic integrated circuits fabricate optical components on chips; Mach-Zehnder interferometer meshes implement arbitrary unitary matrices via the Reck decomposition, enabling optical matrix multiplication for neural networks. Wavelength-division multiplexing adds dense parallelism. The approach is experimentally demonstrated and commercially emerging for AI inference and optical interconnects, but optical nonlinearity, loss, precision limits, and programming complexity constrain it to hybrid photonic-electronic systems for matrix-heavy workloads. The field's most mature application — optical interconnects — demonstrates the technology's viability at scale, while photonic computing proper remains in early commercialization for specialized AI inference accelerators and continues to mature through hybrid photonic-electronic integration and improved nonlinear photonic devices.

## 15. Noise Budget: Where Photonic Precision Goes

Understanding the ~4–8 bit precision ceiling requires a worked noise budget for a representative system: a coherent photonic matrix core with $N = 64$ inputs, detected by balanced photodiodes feeding 8-bit ADCs.

**Shot noise.** For coherent detection, the photocurrent $I = \eta q P / (h\nu)$ where $\eta$ is quantum efficiency, $q$ the electron charge, $P$ optical power, $h\nu$ photon energy. Shot noise variance is $\sigma_I^2 = 2qI$ (A²/Hz). For $P = 1$ mW at 1550 nm, $I \approx 6$ mA, giving $\sigma_I \approx 4.4$ pA/√Hz. With a 1 GHz detection bandwidth, current noise is ~$\sqrt{1.4} \times 4.4\text{ pA} \times \sqrt{10^9}$ ≈ 165 nA — about 0.003% of signal, seemingly negligible.

**Laser relative intensity noise (RIN).** Real lasers have RIN of ~−130 to −150 dB/Hz, far above shot noise at high power. For a 1 mW signal with RIN = −140 dB/Hz and 1 GHz bandwidth, relative intensity noise is ~$10^{-14} \times 10^9 = 10^{-5}$ — still small, but RIN grows at low frequencies and in multimode lasers.

**Phase noise and interferometric stability.** MZI meshes are coherent: output phase must be stable to a fraction of a wavelength (~1 nm path stability). Thermal fluctuations of $\sim 1$ K change silicon's refractive index by $dn/dT \approx 1.8 \times 10^{-4}$/K; over a 1 cm path that is ~1.8 µm of optical path drift — hundreds of wavelengths. Active thermal stabilization or athermal design is mandatory; residual phase error directly becomes matrix-element error.

**ADC quantization.** An 8-bit ADC contributes quantization noise at $-48$ dB relative to full scale. Combined with the analog noise floor, the effective precision is set by whichever is worse — typically the analog noise budget lands at 5–7 effective bits for well-designed systems, matching the empirical range.

The takeaway: precision is not set by one bottleneck but by the *sum* of independent noise sources, each addressable but collectively capping effective bits. This is why photonic accelerators target quantized neural networks (INT8 and below) rather than FP32.

## 16. Calibration and Programming in Practice

Programming an MZI mesh is an inverse problem: given target matrix $U$, find phase-shifter settings $(\theta_k, \phi_k)$ such that the implemented transfer matrix $\hat{U} \approx U$. The Reck decomposition gives the *nominal* settings; fabrication errors (waveguide width variation $\pm$1 nm, coupling-ratio errors, phase-shifter nonlinearity) make the actual $\hat{U}$ deviate.

Standard calibration pipeline:

1. **Component characterization**: sweep each MZI's phase shifters and measure its actual 2×2 transfer matrix using on-chip or off-chip photodetectors. This builds a device-specific model.
2. **Matrix extraction**: apply a sequence of input vectors (often unitary basis states) and measure outputs to reconstruct $\hat{U}$ directly.
3. **Inverse solving**: optimize phase-shifter voltages to minimize $\|\hat{U} - U\|_F$; gradient-free methods (coordinate descent, simulated annealing) or measured-gradient adjoint methods are used because the mapping from settings to matrix is nonlinear.
4. **Thermal drift tracking**: periodically re-measure and re-tune; commercial systems do this on timescales of seconds to minutes.

This calibration overhead is why photonic processors behave like *analog accelerators*: fast inference, slow reprogramming. For static weights (a trained model deployed for months), amortized calibration cost is acceptable; for rapidly changing matrices, the programming latency dominates.

## 17. Comparison Table: Photonic vs. Electronic vs. Analog CIM

| Property | Photonic (MZI mesh) | Digital electronic (GPU/TPU) | Analog CIM (ReRAM) |
|---|---|---|---|
| Matrix-mult latency | Picoseconds (propagation) | Microseconds–milliseconds | Nanoseconds (single step) |
| Energy per MAC | ~fJ–pJ (optical) | ~pJ (INT8 digital) | ~fJ (analog) |
| Precision | 4–8 bits | 8–32 bits | 4–8 bits |
| Reprogrammability | Slow (calibration) | Fast (software) | Moderate (write cycles) |
| Nonlinearity | Electronic/hybrid | Native | Limited |
| Scalability | Chip area, loss | Proven | Crossbar size |
| Maturity | Early commercial | Dominant | Research |

## 18. Further Reading

- Shen et al., "Deep learning with coherent nanophotonic circuits," *Nature Photonics* 11, 441–446 (2017).
- Harris et al., "Linear programmable nanophotonic processors," *Optica* 5, 1623–1631 (2018).
- Bogaerts et al., "Programmable photonics: a tutorial," *Journal of Applied Physics* (2020).
- Feldmann et al., "Parallel convolutional processing using an integrated photonic tensor core," *Nature* 589, 52–58 (2021).
- Miscuglio & Sorger, "Photonic tensor cores for machine learning," *Applied Physics Reviews* 7, 031404 (2020).
