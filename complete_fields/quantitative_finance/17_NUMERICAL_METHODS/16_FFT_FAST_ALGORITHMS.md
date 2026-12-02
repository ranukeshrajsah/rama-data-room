---
title: "16 — FFT and Fast Algorithms"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/17_NUMERICAL_METHODS/16_FFT_FAST_ALGORITHMS.md
document_type: document
last_reviewed: 2026-11-30
mixed_radix_fft: "for composite $N = p_1^{a_1} p_2^{a_2} \\cdots$, use Cooley–Tukey with different radices — efficient for non-power-of-2 sizes."
bluestein_s_algorithm: "computes DFT of any length $N$ via convolution — useful for prime $N$."
---
# 16 — FFT and Fast Algorithms

## 16.1 The Fast Fourier Transform

The DFT computes $X_k = \sum_{n=0}^{N-1} x_n e^{-2\pi i kn/N}$ for $k = 0..N-1$ — $O(N^2)$ operations. The FFT reduces this to $O(N \log N)$ by exploiting the symmetry and periodicity of the twiddle factors $W_N^{kn} = e^{-2\pi i kn/N}$:

1. **Decimation in time (DIT):** split the input into even and odd indices, compute two $N/2$-point DFTs, combine.
2. **Decimation in frequency (DIF):** split the output into even and odd frequencies, compute two $N/2$-point DFTs, combine.

For $N = 2^{20} \approx 10^6$, FFT is ~50,000x faster than naive DFT — transformative for signal processing, option pricing, and large-scale linear algebra.

**Mixed-radix FFT:** for composite $N = p_1^{a_1} p_2^{a_2} \cdots$, use Cooley–Tukey with different radices — efficient for non-power-of-2 sizes.

**Bluestein's algorithm:** computes DFT of any length $N$ via convolution — useful for prime $N$.


## 16.2 FFT in finance

### 16.2.1 Carr–Madan FFT option pricing

The Carr–Madan (1999) method prices options via Fourier inversion:

$$
C(k) = \frac{e^{-\alpha k}}{\pi} \int_0^\infty e^{-ivk} \psi(v) dv,
$$

where $k = \log K$, $\alpha > 0$ is a damping parameter, and $\psi(v)$ is the characteristic function of the log-price. Discretizing the integral and applying FFT prices **all strikes simultaneously** — $N$ strikes in $O(N \log N)$ time vs. $O(N)$ individual inversions.

**Key insight:** the FFT computes the integral at equally-spaced $k$ values — a single FFT gives prices for a whole grid of strikes. For a volatility surface (many strikes × many maturities), FFT pricing is orders of magnitude faster than individual inversions.

### 16.2.2 COS method

The COS method (Fang & Oosterlee 2008) expands the density in a Fourier-cosine series on a truncated domain $[a,b]$:

$$
f(x) \approx \sum_{k=0}^{N-1} {}' A_k \cos\left(k\pi \frac{x-a}{b-a}\right),
$$

where $A_k$ are Fourier-cosine coefficients computed from the characteristic function. Option prices are then linear combinations of the coefficients — spectral accuracy for smooth densities. The COS method is the state-of-the-art for European option pricing under affine models (Heston, VG, CGMY).

### 16.2.3 Fast convolution for pricing

For path-dependent options or American options, FFT-based convolution computes the transition density efficiently: $p(x_{t+\Delta t}) = \int p(x_t) K(x_t, x_{t+\Delta t}) dx_t$ — a convolution solvable by FFT in $O(N \log N)$.

### 16.2.4 Signal processing for high-frequency data

FFT is used for: spectral analysis of returns (periodogram, Welch's method), filtering tick data, wavelet decomposition (via FFT-based filter banks), and denoising.

## 16.3 Fast matrix algorithms

### 16.3.1 Fast multipole method (FMM)

FMM accelerates matrix-vector products for kernel matrices $K_{ij} = \phi(x_i - x_j)$ from $O(N^2)$ to $O(N)$ or $O(N \log N)$ by approximating far-field interactions via multipole expansions. Used in: N-body problems (computational physics), Gaussian process regression (kernel matrix), boundary integral equations, and RBF interpolation.

### 16.3.2 Hierarchical matrices ($\mathcal{H}$-matrices)

$\mathcal{H}$-matrices exploit low-rank structure in off-diagonal blocks of kernel matrices — storage and matvec cost $O(N \log N)$ instead of $O(N^2)$. Used for large-scale Gaussian processes, integral equations, and covariance matrices with smooth kernels.

### 16.3.3 Butterfly factorization

For matrices with complementary low-rank structure (e.g., Fourier matrices, Vandermonde), butterfly factorization achieves $O(N \log N)$ matvec — the theoretical foundation of FFT and FMM.

## 16.4 Fast algorithms in optimization

### 16.4.1 Fast gradient methods

Nesterov acceleration (file 04) achieves $O(1/k^2)$ convergence — the optimal first-order rate. **Coordinate descent** updates one variable at a time — efficient for sparse problems. **Proximal methods** (file 05) handle nonsmooth terms.

### 16.4.2 Fast multipole for kernel methods

Gaussian process regression with $N$ observations requires $O(N^3)$ for the kernel matrix inverse — FMM reduces this to $O(N \log N)$ for smooth kernels, enabling GP regression on $N \sim 10^5$–$10^6$ points.

## 16.5 FFT libraries and implementations

- **FFTW:** the gold standard — auto-tuning, SIMD optimization, multi-threading.
- **cuFFT:** NVIDIA's GPU FFT — 10–100x speedup over CPU.
- **NumPy/SciPy:** `np.fft`, `scipy.fft` — wraps FFTW/pocketfft.
- **Julia:** `FFTW.jl` — direct FFTW bindings.
- **MKL:** Intel's FFT — optimized for Intel CPUs.

## 16.6 Worked example: Carr–Madan pricing

Price European calls for strikes $K \in [80, 120]$ under Heston model with $S_0 = 100$, $r = 0.05$, $T = 1$, $\kappa = 2$, $\theta = 0.04$, $\sigma = 0.3$, $\rho = -0.7$, $v_0 = 0.04$.

1. Compute the Heston characteristic function $\phi(u)$ analytically.
2. Choose damping $\alpha = 1.5$, grid size $N = 2^{12} = 4096$, $\Delta k = 0.01$.
3. Evaluate $\psi(v_j) = \phi(v_j - i(\alpha+1)) / (\alpha^2 + \alpha - v_j^2 + i(2\alpha+1)v_j)$ at $v_j = j\Delta v$.
4. Apply FFT to get call prices at $k_j = -b + j\Delta k$.
5. Interpolate to desired strikes.

Result: prices for 4096 strikes in ~milliseconds — vs. ~seconds for individual Fourier inversions. The FFT approach is essential for real-time volatility surface construction.

## 16.7 References

- Cooley, J. W. & Tukey, J. W. (1965). "An algorithm for the machine calculation of complex Fourier series." *Math. Comput.* 19(90). — the original FFT.
- Press, W. H. et al. (2007). *Numerical Recipes*, 3rd ed. — FFT implementation.
- Carr, P. & Madan, D. (1999). "Option valuation using the fast Fourier transform." *J. Comput. Finance* 2(4). — Carr–Madan method.
- Fang, F. & Oosterlee, C. W. (2008). "A novel pricing method for European options based on Fourier-cosine series expansions." *SIAM J. Sci. Comput.* 31(2). — COS method.
- Greengard, L. & Rokhlin, V. (1987). "A fast algorithm for particle simulations." *J. Comput. Phys.* 73(2). — FMM.
- Hackbusch, W. (1999). *Sparse Matrix Arithmetic: Volume 1 — Introduction to H-matrices*. Springer.
- Trefethen, L. N. (2000). *Spectral Methods in MATLAB*. SIAM.
- FFTW: http://www.fftw.org — the definitive FFT library.
- cuFFT: NVIDIA CUDA documentation.
- Briggs, W. L. & Henson, V. E. (1995). *The DFT: An Owner's Manual for the Discrete Fourier Transform*. SIAM.
