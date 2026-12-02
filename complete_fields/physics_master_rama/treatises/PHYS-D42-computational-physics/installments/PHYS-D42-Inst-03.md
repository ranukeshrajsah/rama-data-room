---
title: "PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D42
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 42
domain_title: Computational Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "6,923 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 12 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "As Installments 1–2; elementary real analysis, linear algebra"
---
# PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS

```
DOCUMENT ID:            PHYS-D42
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          42
DOMAIN TITLE:           Computational Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      6,923 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 12 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: As Installments 1–2; elementary real analysis, linear algebra
                        at the level of a first-year graduate course for §4.2
PRIMARY SUBJECTS:       IEEE 754 floating-point arithmetic; rounding modes; subnormals;
                        NaN/Inf; machine epsilon; FMA; forward/backward error;
                        condition numbers; componentwise vs. normwise bounds;
                        worst-case vs. statistical error growth; cancellation
RELATED DOMAINS:        PHYS-D03 (mathematical methods), PHYS-D04 (measurement
                        uncertainty — the experimental analogue of §4.2)
MATHEMATICAL REQUIREMENTS: Norms, condition numbers, matrix perturbation bounds,
                        asymptotic notation, basic probability for statistical error models
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        IEEE Std 754-2019; IEEE 754-2008; Goldberg 1991; Kahan 1998;
                        Higham 2002; Handbook of Floating-Point Arithmetic 2018
SECONDARY SOURCES:      Numerical Recipes; Trefethen & Bau; Golub & Van Loan; Demmel;
                        Templates for the Solution of Linear Systems; Knuth TAOCP Vol. 2;
                        Hairer & Wanner; LeVeque; Durran; Ascher & Petzold
KNOWN LIMITATIONS:      Parts 4.3–15 incomplete; error analysis here is algebraic/normwise —
                        rigorous a priori error bounds for specific discretizations are
                        deferred to Parts 5–6
NEXT INSTALLMENT:       PHYS-D42-Inst-04.md (Part 4 §§4.3–4.9: ODE methods through FEM)
```

**Installment:** 03 · **Parts covered:** Part 4 §4.1 (floating-point arithmetic), §4.2 (error analysis) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7; bibliography keys [D42-Bnn] per plan/BIBLIOGRAPHY.md.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (continued)

*Installments 1–2 completed Parts 1–3: scope, the full history of the discipline, and the definitional vocabulary (discretization families, error taxonomy, stability classes, parallel models, Monte Carlo machinery, V&V terminology). Part 4 supplies the mathematical machinery that makes those definitions operational. This installment opens Part 4 with its two foundational sections: §4.1 treats the arithmetic itself — the IEEE 754 floating-point formats on which essentially all scientific computation runs — and §4.2 develops the error-analysis framework (forward vs. backward error, condition numbers, worst-case vs. statistical growth) that every later discretization analysis presupposes. Sections 4.3–4.9 (ODE and PDE discretizations, spectral and finite-element methods) build directly on this foundation.*

## 4.1 Floating-point arithmetic

### 4.1.1 Why binary floating point: the machine's number system

Every numerical result in this corpus is ultimately a sequence of operations on a finite set of representable numbers. The choice of that set is not a detail of implementation; it is a *modeling decision* with consequences that propagate into every error bound derived in §4.2 and every stability argument in Parts 5–6. Three candidate arithmetic systems exist in principle:

1. **Exact real arithmetic** — the idealization of analysis. Uncomputable in general: most reals (including $\sqrt{2}$, $\pi$, and almost every solution of a physical equation) have infinite nonrepeating binary expansions and cannot be stored in finite memory. Exact arithmetic is the *target* of approximation, never the medium.
2. **Fixed-point arithmetic** — a scaled integer: $x = m \cdot 2^{-f}$ with fixed fraction bits $f$. Simple and exactly rounded for addition when exponents align, but the dynamic range is punishingly narrow: with $f = 32$ fraction bits the representable spacing near $1$ is $\sim 2\times10^{-10}$, while numbers larger than $2^{31} \approx 2\times10^9$ overflow. Physics spans scales from $10^{-35}\,\text{m}$ (strong-interaction scale) to $10^{26}\,\text{m}$ (observable universe) — a range of $10^{61}$, utterly unreachable by fixed point.
3. **Floating-point arithmetic** — a sign, a bounded integer exponent, and a fixed-precision significand: $x = (-1)^s \cdot m \cdot 2^{e}$ where $m$ has $p$ bits. The exponent supplies the dynamic range (in binary64, roughly $10^{-308}$ to $10^{308}$); the significand supplies relative precision ($\sim 10^{-16}$). This is the system IEEE 754 standardized (Level A; src: [D42-B53], [D42-B115]).

Floating point is thus a *relative-precision* number system: the spacing between adjacent representable numbers near $x$ is proportional to $|x|$, not absolute — the property physics needs, since calculations at the Bohr radius and at the observable universe can coexist with equal significant digits. The costs: addition and subtraction of nearly equal numbers destroy relative precision (cancellation, §4.2.7), and arithmetic is no longer associative (§4.1.8).

Historically, formats proliferated chaotically before standardization: Zuse's Z3 used a 24-bit mantissa (1941), IBM used hexadecimal floating point, and PDP/CDC machines each invented their own exponent bias. IEEE 754 (1985; revised 2008, 2019) ended the fragmentation; virtually all scientific software runs on binary32 ("single") and binary64 ("double") (Level A; src: [D42-B53], [D42-B130]).

### 4.1.2 Anatomy of an IEEE 754 number

Every finite IEEE 754 binary number is stored as three fields (Level A; src: [D42-B53], [D42-B115]):

$$x = (-1)^{s}\,(1 + f)\,2^{\,e - \text{bias}} \qquad \text{(normal numbers)}$$

where $s \in \{0,1\}$ is the sign bit, $e$ is the biased exponent stored in $E$ bits, $f = 0.f_1 f_2 \cdots f_{p-1}$ is the fraction (stored significand with the implicit leading 1), and the *precision* $p$ counts all significand bits including the implicit one. Table 4.1 collects the standard binary formats.

**Table 4.1 — IEEE 754 binary interchange formats** *(Level A; src: [D42-B53])*

| Format | Total bits | Sign | Exp. bits $E$ | Fraction bits | Precision $p$ | Bias | Unit roundoff $u = 2^{1-p}$ | Machine epsilon $\varepsilon = 2^{2-p}$ | Largest finite | Smallest normal | Smallest subnormal |
|---|---|---|---|---|---|---|---|---|---|---|---|
| binary16 (half) | 16 | 1 | 5 | 10 | 11 | 15 | $4.88\times10^{-4}$ | $9.77\times10^{-4}$ | $6.55\times10^{4}$ | $6.10\times10^{-5}$ | $5.96\times10^{-8}$ |
| binary32 (single) | 32 | 1 | 8 | 23 | 24 | 127 | $5.96\times10^{-8}$ | $1.19\times10^{-7}$ | $3.40\times10^{38}$ | $1.18\times10^{-38}$ | $1.40\times10^{-45}$ |
| binary64 (double) | 64 | 1 | 11 | 52 | 53 | 1023 | $1.11\times10^{-16}$ | $2.22\times10^{-16}$ | $1.80\times10^{308}$ | $2.23\times10^{-308}$ | $4.94\times10^{-324}$ |
| binary128 (quad) | 128 | 1 | 15 | 112 | 113 | 16383 | $9.63\times10^{-35}$ | $1.93\times10^{-34}$ | $1.19\times10^{4932}$ | $3.36\times10^{-4932}$ | $6.48\times10^{-4966}$ |

Two distinct "epsilon" quantities appear throughout the literature and must not be conflated: the **machine epsilon** $\varepsilon = 2^{2-p}$ is the gap between $1$ and the next representable number above it; the **unit roundoff** $u = 2^{1-p} = \varepsilon/2$ is half that gap, and is the quantity that enters error bounds because round-to-nearest rounds to within $u$ of the exact result. Higham's *Accuracy and Stability of Numerical Algorithms* — the standard reference for this material — uses $u$ throughout (Level A; src: [D42-B114]). For binary64: $\varepsilon = 2^{-52} \approx 2.2204\times10^{-16}$, $u = 2^{-53} \approx 1.1102\times10^{-16}$. The oft-quoted "16 decimal digits" of double precision is the corollary $\log_{10}(1/u) \approx 15.95$.

**Figure 4.1 — Anatomy of a binary64 number (schematic description).** *Description for the print edition:* a 64-cell bit strip divided into three labeled regions — bit 63 (sign, shaded); bits 62–52 (exponent field, 11 bits, shaded differently); bits 51–0 (fraction field, 52 bits). Beneath it, an annotated decoding: for the example value $x = -1.5$, show $s=1$, biased exponent field $e = 1023$ (encoding $2^{0}$), and fraction bits representing $f = 0.5$ (i.e., $1.f = 1.1_2$), yielding $(-1)\cdot 1.1_2 \cdot 2^{0} = -1.5$. A second callout shows the denormal encoding: exponent field all zeros switches the value formula to $x = (-1)^s \cdot 0.f \cdot 2^{-1022}$ (no implicit leading 1). The figure is conceptual; exact bit patterns are verifiable in any IEEE 754-conformant environment. Its point: the same 64 bits encode vastly different relative spacings depending on exponent — the mechanism behind §4.2's error analysis.

The *bias* centers the exponent range: binary64's unbiased exponent runs over $-1022 \le e \le 1023$ for normals, giving $2^{-1022} \approx 2.225\times10^{-308}$ to $(2-2^{-52})\cdot2^{1023} \approx 1.798\times10^{308}$. The *implicit leading 1* — present for every normal number because the significand is normalized to $1 \le 1.f < 2$ — buys one extra bit of precision for free; it is absent only for subnormals (§4.1.6) and the special encodings (§4.1.7).

### 4.1.3 Rounding modes and correct rounding

Since almost every arithmetic result is not representable, it must be rounded to the nearest representable number. IEEE 754 specifies five rounding modes (Level A; src: [D42-B53], [D42-B115]):

- **roundTiesToEven** (the default, "round to nearest, ties to even"): round to the nearest representable value; exact ties go to the value whose least significant significand bit is 0. This is the mode of virtually all scientific computation. It is * unbiased in a weak statistical sense* and avoids the systematic drift that round-half-up produces.
- **roundTowardZero**: truncate magnitude.
- **roundTowardPositive** and **roundTowardNegative**: directed rounding toward $+\infty$ or $-\infty$.

The directed modes exist for rigorous computation — interval arithmetic uses them to compute guaranteed enclosures of a result (Level B; src: [D42-B115]).

The decisive feature of IEEE 754 is the **correct-rounding requirement**: each basic operation ($+, -, \times, \div$, square root, fused multiply-add, conversions) returns the representable number nearest the infinitely precise result, as if computed exactly and rounded once. Two conformant machines produce bitwise identical results for the same operation sequence. This is *not* guaranteed for transcendental functions ($\sin$, $\exp$, $\log$): IEEE 754-2008 recommends correct rounding but does not require it, and libraries differ in the last bit or two (Level A for the recommendation; Level C for practical non-uniqueness; src: [D42-B115], [D42-B116]).

A subtler hazard is **double rounding**: computing in wider intermediate precision and rounding again can differ from a single rounding of the exact result. The historical case is x87 80-bit extended precision on 32-bit x86 before SSE2; the same hazard reappears whenever a GPU or vector unit computes at reduced precision internally (tensor cores in TF32/BF16, reciprocal approximations) under permissive contraction (§4.1.8) (Level B; src: [D42-B53], [D42-B115]).

### 4.1.4 The floating-point model

Every error analysis in §4.2 rests on the following idealized model (Level A; src: [D42-B114]): for a floating-point operation $\circ \in \{+, -, \times, \div\}$ computed with round-to-nearest,

$$\operatorname{fl}(x \circ y) = (x \circ y)(1 + \delta), \qquad |\delta| \le u, \quad u = 2^{1-p}.$$

That is, each elementary operation returns the exact result perturbed by a *relative* error of at most one unit roundoff. For addition and subtraction this can equivalently be written in absolute form, $\operatorname{fl}(x+y) = x + y + \Delta$ with $|\Delta| \le u\,|x+y|$, but the multiplicative form is the one that composes through algorithms. Three caveats keep the model honest:

- The bound $|\delta| \le u$ holds for *normal* results; subnormal results have larger relative error (up to 100% at the smallest subnormal), which is why §4.2's bounds are stated for normal-range computation and why denormal flushing (§4.1.6) is a real hazard, not a curiosity.
- The model assumes no overflow and no underflow into the subnormal range; overflow produces $\pm\infty$ (§4.1.7), underflow produces gradual degradation rather than a clean bound.
- It models *rounding* only. It says nothing about modeling error (the difference between the equations solved and the physics intended) or discretization error (the difference between the continuous equations and their discrete approximation) — the other two terms of the error budget (§4.2.1).

This single inequality, $|\delta| \le u$, is the seed from which every a priori error bound in numerical analysis grows: an algorithm performing $n$ operations accumulates up to $n$ such perturbations, and the art of error analysis is bounding how they compound — linearly (worst case), as a random walk ($\sqrt{n}$), or benignly (compensated algorithms) (§4.2.6).

### 4.1.5 Subnormals and gradual underflow

Below the smallest normal number ($2^{-1022}$ in binary64), IEEE 754 defines **subnormal** (denormal) numbers: the exponent field is zero and the value is $x = (-1)^s \cdot 0.f \cdot 2^{\,1-\text{bias}}$, with *no* implicit leading 1. The spacing is fixed at the smallest normal's ulp ($2^{-1074} \approx 4.94\times10^{-324}$ for binary64) all the way down to the smallest positive subnormal — about $4.9\times10^{-324}$, sometimes called `denormal_min` or `min_subnormal` (Level A; src: [D42-B53], [D42-B115]).

The design is called **gradual underflow**, and it is one of IEEE 754's most consequential choices. Its alternative — flushing any result below the normal range to zero ("flush to zero," FTZ) — would make the underflow boundary discontinuous: a result of $10^{-320}$ would behave identically to $10^{-300}$, both flushing to zero or both surviving, depending on magnitude relative to the cutoff rather than physical meaning. Gradual underflow instead gives a smooth degradation: relative precision erodes as the result approaches the bottom of the range, but the result never jumps discontinuously to zero until it is genuinely below the smallest representable positive number. This matters for physics: a Boltzmann factor $e^{-E/kT}$ or a tunneling probability can legitimately be $10^{-300}$; gradual underflow preserves its ordering and its approximate magnitude, while FTZ would silently destroy it (Level B; src: [D42-B53], [D42-B115]).

The practical hazards are performance and correctness:

- **Performance:** on some hardware — historically x87, currently some GPUs — subnormal operations run at drastically reduced speed (microcode assists), producing "denormal slowdown" pathologies (Level B; src: [D42-B53], [D42-B115], [D42-B116]).
- **Correctness by flushing:** libraries and GPU kernels often set FTZ/DAZ flags for speed, legitimate *only* if no subnormal-range result carries information — a proof almost never made explicitly (Level C; deferred to Part 10 GPU discussion).
- **Loss of the model:** subnormal results violate the $|\delta| \le u$ bound in relative terms, so error bounds assuming it must be checked against the subnormal boundary (Level A; src: [D42-B114]).

### 4.1.6 Infinities, NaNs, and exception flags

The exponent field's reserved encodings produce the non-finite values (Level A; src: [D42-B53], [D42-B115]):

- **$\pm\infty$:** produced by overflow (a finite result exceeding the largest finite magnitude rounds to $\pm\infty$ under round-to-nearest) and by directed operations such as $1/0$. Arithmetic with an infinity follows the usual extended-real rules: $\infty + x = \infty$, $\infty \cdot 0 = \text{NaN}$, $\infty - \infty = \text{NaN}$.
- **NaN (Not a Number):** produced by $0/0$, $\infty - \infty$, $\infty/\infty$, $0 \times \infty$, $\sqrt{-1}$, $\log(0)$, and invalid operations. NaNs come in *quiet* and *signaling* varieties; the standard requires that operations on NaNs propagate a NaN (quieting a signaling NaN if necessary) rather than trapping, and that the result be *some* NaN — implementations may choose payloads. The crucial property for software engineering is **propagation**: once a NaN enters a computation, it contaminates every downstream result that depends on it, which is precisely what makes NaN a useful diagnostic — a NaN in the output signals an invalid intermediate operation somewhere upstream (Level A; src: [D42-B53]).

IEEE 754 also defines five *exception flags* — invalid operation, divide-by-zero, overflow, underflow, inexact — that hardware sets when the condition occurs. By default flags are *recorded but non-trapping*: the operation completes with its defined result and execution continues. Two consequences: **a computation can produce $\infty$ or NaN silently**, so production codes should periodically assert `isfinite` on critical state; and the **inexact flag is set on essentially every operation**, so flag policies must distinguish informative flags (invalid, overflow) from routine ones (inexact, underflow) (Level B; src: [D42-B115], [D42-B116]).

### 4.1.7 Fused multiply-add and contraction

The **fused multiply-add** (FMA) computes $a \times b + c$ with *one* rounding: the exact product $ab$ is added to $c$ in infinite precision and only the final sum is rounded (Level A; src: [D42-B53], [D42-B115]). Compared with separate multiply-then-add, which rounds twice, FMA halves accumulated rounding and eliminates the intermediate product rounding. It is a single hardware instruction on essentially all scientific processors and a required operation in IEEE 754 (Level A).

The related hazard is **contraction**: language standards (Fortran since 2008, C99 `FP_CONTRACT`) permit the compiler to fuse multiply-then-add into an FMA without source-level indication. The two forms differ by up to one ulp, and which you get depends on optimization level, target, and compiler. For cross-platform reproducibility — Part 10 §10.14's concern — contraction must be controlled explicitly (`-ffp-contract=off`, pragma STDC FP_CONTRACT) or embraced deliberately (Level B; src: [D42-B115], [D42-B116]). The general lesson: **bitwise reproducibility is an opt-in property of the toolchain, not a default**.

### 4.1.8 Non-associativity, non-distributivity, and ordering effects

The identities of real arithmetic fail in floating point (Level A; src: [D42-B116], [D42-B114]):

- **Non-associativity:** $(a + b) + c \neq a + (b + c)$ in general. Differences are at most a few ulps per operation but accumulate through long summations (§4.2.8) and iterative solvers, where they can alter convergence paths chaotically (Part 7 §7.7).
- **Non-distributivity:** $a(b + c) \neq ab + ac$; error change is unpredictable either way.
- **Exact identities that survive:** $x + x = 2x$ and $x \cdot 1.0 = x$ are exact (power-of-two scaling only touches the exponent); $(x + y) - y \neq x$ when $x \ll y$ (cancellation). Which identities hold must be checked case by case — the `sqrt(x²)=|x|` identity, for instance, *does* hold because `sqrt` is correctly rounded.
- **Decimal pathology:** $0.1$ has no finite binary expansion, so `0.1 + 0.2` evaluates to `0.30000000000000004` in binary64 — floating point is *binary*, and decimal literals are themselves rounded on input (Level A; src: [D42-B116]).

The engineering consequences are concrete. Summation order matters — smallest-to-largest is a cheap mitigation, pairwise better still (§4.2.8). Parallel reductions produce bitwise-different results across thread counts even with identical physics, which is why reproducibility standards distinguish *bitwise* from *statistical* reproducibility (Level B; src: [D42-B116], [D42-B45]).

### 4.1.9 Extended precision and mixed-precision reality

Between binary64 and hardware double precision sits a spectrum of formats modern software exploits deliberately:

- **binary128 / IEEE quad** ($p = 113$, $u \approx 9.6\times10^{-35}$): verification studies (computing a "reference" answer to check a double-precision code) and genuinely ill-conditioned problems (Level B; src: [D42-B115]).
- **x87 80-bit extended** ($p = 64$): legacy, largely superseded by SSE/AVX binary64 (Level B).
- **binary32** ($u \approx 6\times10^{-8}$): half the memory, roughly twice the speed on bandwidth-bound kernels; used where error budgets permit (Level B).
- **Reduced precision** — bfloat16 ($p = 8$), binary16 ($p = 11$), TF32 ($p \approx 11$ effective): $u \sim 10^{-3}$–$10^{-2}$; transformative for AI and increasingly for mixed-precision Krylov methods, where a low-precision residual is refined by a high-precision correction — now standard in PETSc/hypre-class libraries (§4.14) (Level B; src: [D42-B115], [D42-B53]).

The treatise's position, developed in Part 7 §7.1: precision is a *resource* allocated against the error budget. binary32 vs. binary64 vs. quad is an engineering decision with accuracy, bandwidth, and energy consequences — "more digits = better" fails because discretization error usually dwarfs roundoff until very fine meshes (§4.2.6, Figure 4.2).

## 4.2 Error analysis

### 4.2.1 The error budget, revisited

Part 3 §3.2 established the taxonomy; §4.2 makes it quantitative. Any computed approximation $\tilde{u}$ to a physical quantity $u$ decomposes as (Level A; src: [D42-B114], [D42-B123]):

$$u - \tilde{u} = \underbrace{(u - u_{\text{model}})}_{\text{modeling error}} + \underbrace{(u_{\text{model}} - u_{\text{exact-disc}})}_{\text{discretization error}} + \underbrace{(u_{\text{exact-disc}} - \tilde{u})}_{\text{roundoff + iteration error}}.$$

The three terms differ in kind, not just size. Modeling error reflects the *physics* approximations (neglected terms, closures, idealized geometry) — a property of the model, addressed by validation (Part 6 §6.7). Discretization error is the truncation of continuous equations onto a finite representation — the subject of Parts 5–6. Roundoff and iteration error are intrinsic to *doing arithmetic on a finite machine*; §4.2 treats them, plus the conditioning machinery that determines how input uncertainties — roundoff or measurement — propagate to outputs.

A crucial framing, due essentially to Wilkinson's backward-error philosophy (Level A; src: [D42-B114], [D42-B117]): **roundoff error is not fundamentally different from input uncertainty**. A computed $\hat{x}$ for $Ax = b$ can be read as the *exact* solution of a nearby problem $(A + \Delta A)\hat{x} = b + \Delta b$. If the perturbations are at roundoff level the algorithm is *backward stable*; whether the *forward* error is small is then a property of the *problem's conditioning*, not the algorithm. This separation — algorithm quality measured backward, answer quality measured forward — organizes §4.2.3–4.2.5.

### 4.2.2 Sources of roundoff: a finer decomposition

Within the roundoff/iteration term, distinct mechanisms deserve separate names because their mitigations differ (Level B; synthesis of [D42-B114], [D42-B116]):

- **Representation error:** inputs that are not representable (e.g., $0.1$, $\pi$, measured data in decimal) are rounded on entry. This is irreducible — it is part of the problem's input uncertainty — and is often the *dominant* error in validated simulations, since experimental inputs rarely carry 16 digits.
- **Arithmetic rounding:** the per-operation $\delta \le u$ of §4.1.4, accumulating through the algorithm.
- **Cancellation amplification:** subtraction of nearly equal quantities — the absolute error is unchanged but the relative error of the result explodes (§4.2.7).
- **Growth amplification:** error components aligned with unstable modes of the algorithm or problem are amplified by the condition number or by the dynamics themselves — the numerical analogue of chaos's sensitive dependence (Part 7 §7.7).
- **Iterative truncation:** stopping criteria that leave residuals larger than roundoff — often *deliberate*, since iterating to roundoff is wasted effort when discretization error dominates (§4.2.6).

### 4.2.3 Forward error and backward error

Let $f$ be a computed function and $\hat{y} = \operatorname{fl}(f(x))$ the computed result for input $x$. Two distinct error notions (Level A; src: [D42-B114], [D42-B117]):

- **Forward error:** $\hat{y} - f(x)$ — how far the answer is from the exact answer to the stated problem.
- **Backward error:** the smallest perturbation $\Delta x$ such that $\hat{y} = f(x + \Delta x)$ exactly — equivalently, how much the *problem* must be perturbed for the computed answer to be exact.

Wilkinson's insight was that backward error is the natural measure of *algorithm quality*: a backward-stable algorithm produces answers that are exact solutions of nearby problems, and the size of "nearby" is computable without knowing $f$'s exact values. Forward error, by contrast, depends on the problem's sensitivity — two algorithms with identical backward stability can have wildly different forward errors on ill-conditioned problems, and no algorithm can do better than the conditioning allows.

For linear systems $Ax = b$ solved by LU with partial pivoting, the classical Wilkinson result is that the computed $\hat{x}$ satisfies $(A + \Delta A)\hat{x} = b + \Delta b$ with $\|\Delta A\| \le c_n u \|A\|$, $\|\Delta b\| \le c_n u \|b\|$ for modest $c_n$ — LU with partial pivoting is *backward stable* in the normwise sense (Level A; src: [D42-B97], [D42-B98], [D42-B114]). Componentwise analysis (Demmel, Higham) gives sharper bounds $|\Delta A| \le c_n u |L||U|$ — important for graded matrices where normwise bounds are pessimistic (Level B; src: [D42-B100]). QR (Householder/Givens) is similarly backward stable; Cholesky is backward stable for SPD matrices *provided* the matrix is numerically SPD — forming $A^T A$ explicitly squares the condition number and is the canonical anti-pattern (Level A; src: [D42-B97], [D42-B98]).

The *forward* bound then follows (§4.2.5): $\|\hat{x} - x\|/\|x\| \le \kappa(A)\,(\text{relative backward error})$. A backward error of $\sim 10^{-16}$ on a problem with $\kappa(A) = 10^{8}$ yields forward error $\sim 10^{-8}$ — the algorithm did its job; the *problem* amplified the uncertainty. Condition-number estimation (LAPACK's `xCON` estimators) is therefore part of responsible computation (Level B; src: [D42-B98], [D42-B101]).

### 4.2.4 Condition numbers

The **condition number** quantifies a problem's sensitivity to input perturbations, independent of any algorithm (Level A; src: [D42-B97], [D42-B114]):

$$\kappa(A) = \|A\|\,\|A^{-1}\|,$$

for a matrix $A$ (normwise), or more generally $\kappa_f(x) = \lim_{\varepsilon \to 0} \sup_{|\Delta x| \le \varepsilon |x|} |f(x + \Delta x) - f(x)| / |f(x)| \cdot |x|/\varepsilon$ for a scalar or vector function $f$ — for differentiable scalar $f$, $\kappa_f(x) = |x f'(x)/f(x)|$. Key properties:

- $\kappa \ge 1$ always; $\kappa = 1$ means the problem is perfectly conditioned.
- Condition number is *norm-dependent*: $\kappa_2$ (spectral), $\kappa_\infty$, $\kappa_1$, and the componentwise version can differ by orders of magnitude; choose to match the error measure of interest (Level B; src: [D42-B114]).
- For linear solves, $\|\Delta x\|/\|x\| \le \kappa(A)\,(\|\Delta A\|/\|A\| + \|\Delta b\|/\|b\|) + O(\varepsilon^2)$ — the fundamental a priori bound (Level A; src: [D42-B98]).
- Eigenproblems are subtler: eigenvalues of *symmetric* matrices have condition number 1 (perfectly conditioned — a famous result), while eigenvalues/eigenvectors of *nonsymmetric* matrices can be arbitrarily ill-conditioned even for modest norms; backward-stable eigensolvers (LAPACK QR/divide-and-conquer) are essential because forward-stable nonsymmetric eigensolvers essentially do not exist (Level B; src: [D42-B97], [D42-B100]).

Scalar examples discipline intuition. For $f(x) = 1 - \cos x$ near $x = 0$: $\kappa_f(x) = |x \cot(x/2)| \to 0$ — the *problem* is perfectly conditioned. Yet naive evaluation suffers catastrophic cancellation: at $x = 10^{-8}$, $\cos x \approx 1 - 5\times10^{-17}$ rounds to exactly $1.0$ in binary64, so the computed result is $0$ — a $100\%$ error on a well-conditioned problem. The fix is the stable reformulation $1 - \cos x = 2\sin^2(x/2)$. The moral, recurring throughout this treatise: **condition number bounds the problem's sensitivity; algorithm design determines whether the computation realizes that bound** — cancellation is an *algorithmic* failure, not a *conditioning* failure (Level A; src: [D42-B114], [D42-B116]). `expm1`, `log1p`, and `hypot` exist in every serious math library precisely because they implement such stable reformulations (Level A; src: [D42-B53], [D42-B116]).

### 4.2.5 Componentwise versus normwise analysis

Normwise bounds — everything above — measure errors in a single norm ($\|\cdot\|_2$, $\|\cdot\|_\infty$) and correspondingly lose information when errors are *graded*: some components of $x$ may be large and well-determined while others are small and poorly determined. The **componentwise** perturbation theory of linear systems replaces normwise inequalities by componentwise ones (Level B; src: [D42-B114], [D42-B100]):

$$|\Delta x| \;\le\; |A^{-1}|\bigl(|\Delta A|\,|x| + |\Delta b|\bigr) + O(\varepsilon^2),$$

where $|\cdot|$ denotes componentwise absolute value and the products are componentwise. This bound can be arbitrarily tighter than the normwise one — for diagonal or graded matrices the normwise condition number may be huge while every component is accurately determined. Demmel's work on componentwise condition numbers and the LAPACK adoption of componentwise backward-error estimators (e.g., in linear solves and eigensolvers) reflect the practical importance: a code that reports only $\kappa(A)$ can declare a problem hopeless that a componentwise analysis shows is fine in the components that matter (Level B; src: [D42-B100], [D42-B98]).

The practical rule: **report the error measure that matches the physics**. If the quantity of interest is a single force component, a componentwise or goal-oriented estimate (Part 6 §6.5) is appropriate; if it is an integrated energy or solution norm, normwise bounds suffice. The grid-convergence-index machinery of Part 3 §3.4.5 is itself a normwise, solution-averaged measure — an instance of choosing the measure to match the observable.

### 4.2.6 Worst-case versus statistical error growth

The per-operation bound $|\delta| \le u$ composes pessimistically. For $n$ sequential operations on data of total magnitude $\Sigma = \sum_i |x_i|$, the *worst-case* bound is linear:

$$|\text{computed} - \text{exact}| \;\le\; n\,u\,\Sigma \;+\; O(u^2).$$

But worst case assumes every rounding aligns adversarially — essentially never realized. Under a **random-rounding model** (independent zero-mean $\delta_i$, $|\delta_i| \le u$), errors accumulate as a random walk and RMS error grows like $\sqrt{n}$ — a factor $\sqrt{n}$ smaller; for $n = 10^6$, $10^3$ between bound and expectation (Level B; src: [D42-B114], [D42-B100], [D42-B116]). Demmel's experiments confirm the model empirically, with caveats: rounding is deterministic, correlations exist, and it fails where errors align systematically — stiff problems, chaotic dynamics, long recurrences (Level B).

Three practical consequences:

1. **A priori bounds are conservative by design** — a guarantee, not a prediction; observed errors are typically $\sqrt{n}u$ or better. Reporting worst-case bounds as "expected error" overstates uncertainty by orders of magnitude.
2. **Statistical models justify but do not prove** — one cannot rely on $\sqrt{n}$ growth for correctness-critical results; it suffices for prioritization, e.g., deciding roundoff is negligible against discretization error.
3. **Algorithm design can beat both** — compensated summation (§4.2.8), pairwise summation, and mixed-precision refinement achieve logarithmic or $n$-independent growth: worst-case bounds are properties of *algorithms*, not of floating point (Level A; src: [D42-B114], [D42-B113]).

**Figure 4.2 — The error budget versus mesh spacing (schematic description).** *Description for the print edition:* log–log plot of total error versus mesh spacing $h$ (decreasing to the right). Two straight lines: discretization/truncation error falling with slope $p$ (the formal order, e.g., $p=2$) as $h$ decreases; roundoff error rising as $h$ decreases because operation count $n \propto h^{-d}$ grows (draw 1D slope $-1$; annotate "steepens with dimension"). Their sum forms a U-shaped curve with optimum $h^*$ where the two balance. Three regimes annotated: coarse mesh — discretization-dominated; fine mesh — roundoff-dominated; optimum — balanced. A dashed curve shows quadruple precision: the roundoff branch drops ~$10^{19}$, moving $h^*$ smaller — higher precision buys resolution only until modeling/iteration errors intervene. Standard textbook construction (Level A; src: [D42-B114], [D42-B69], [D42-B65]); schematic, not data. Lesson for Parts 5–6: refinement has an optimal stopping point set by roundoff — refining past it *increases* total error, and every convergence study must respect this.

### 4.2.7 Cancellation

**Catastrophic cancellation** is the amplification of relative error by subtraction of nearly equal quantities (Level A; src: [D42-B114], [D42-B116]). If $a$ and $b$ agree to $k$ leading digits, $a - b$ retains only trailing digits: the absolute error passes through unchanged while the result shrinks by the cancellation factor $|a|/|a-b|$, amplifying relative error by that factor:

$$\frac{|\operatorname{fl}(a-b) - (a-b)|}{|a-b|} \;\lesssim\; u\,\frac{|a| + |b|}{|a-b|} \;\gg\; u.$$

Cancellation is not itself an error — it is an *error amplifier*. The mitigations are algorithmic: $1 - \cos x = 2\sin^2(x/2)$; $e^x - 1 \to \operatorname{expm1}(x)$; $\log(1+x) \to \operatorname{log1p}(x)$; $\sqrt{a} - \sqrt{b} = (a-b)/(\sqrt{a}+\sqrt{b})$. Each stable reformulation is a small theorem about floating-point error (Level A; src: [D42-B116], [D42-B53]).

One exactness result delimits where cancellation *cannot* hurt. The **Sterbenz lemma** (Level B; src: [D42-B114]): if $y/2 \le x \le 2y$, then $x - y$ is computed *exactly* in binary floating point (barring underflow) — nearby operands share an exponent, so their difference needs no rounding. Sterbenz explains why the worst pathologies involve operands straddling exponent boundaries, and underlies correctness proofs of the compensated algorithms below.

### 4.2.8 Summation: the canonical error-growth problem

Nothing illustrates §4.2.6 better than summation — universal (every simulation sums something) and with sharp mitigations. For $S = \sum_{i=1}^{n} x_i$ summed naively left-to-right in binary64, the standard bound is (Level A; src: [D42-B114], [D42-B113]):

$$|\hat{S} - S| \;\le\; \sum_{i=1}^{n} |x_i| \cdot \bigl[(1+u)^n - 1\bigr] \;\approx\; n\,u \sum_{i=1}^{n} |x_i| \quad (\text{worst case}),$$

with the $\sqrt{n}$ statistical improvement of §4.2.6. Three classical improvements (Level A; src: [D42-B114]):

- **Pairwise summation:** sum pairs, then pairs of pairs — a binary tree of depth $\log_2 n$. Bound $\approx u \log_2(n) \sum |x_i|$: logarithmic, not linear, in $n$. This is what NumPy's `np.sum` and most performance libraries implement (Level B; src: [D42-B206], [D42-B208]).
- **Compensated (Kahan) summation:** carry a compensation term capturing each rounding error; bound $\approx 2u \sum |x_i| + O(n u^2)$ — independent of $n$ to first order, at ~4 operations per term instead of 1 (Level A; src: [D42-B114], [D42-B117]). Neumaier's variant fixes Kahan's weakness for mixed-sign data.
- **Dot-product / FMA accumulation:** for $\sum x_i y_i$, FMA per product-add halves rounding and avoids intermediate product rounding (Level B; src: [D42-B114]).

The choice is a genuine trade-off: pairwise is nearly free (just reorder), Kahan costs 4× flops for ~$2u$ accuracy regardless of $n$, and in parallel reductions the reduction-tree order is itself a design parameter (Level B).

**Worked Example 4.1 — Forward versus backward error in a 2×2 solve.**

*Setup.* Solve $Ax = b$ for a two-degree-of-freedom stiffness problem:

$$A = \begin{pmatrix} 1.0 & 1.0 \\ 1.0 & 1.0001 \end{pmatrix}\ \text{N/m}, \qquad b = \begin{pmatrix} 2.0 \\ 2.0001 \end{pmatrix}\ \text{N}.$$

*Exact solution.* $\det A = 1.0 \times 1.0001 - 1.0 = 10^{-4}\ \text{N}^2/\text{m}^2$ (units of the determinant are (N/m)²; we track them only to check consistency). By Cramer's rule, $x_1 = (b_1 a_{22} - a_{12} b_2)/\det A = (2.0 \times 1.0001 - 1.0 \times 2.0001)/10^{-4} = 10^{-4}/10^{-4} = 1.0\ \text{m}$; similarly $x_2 = (a_{11} b_2 - b_1 a_{21})/\det A = (1.0 \times 2.0001 - 2.0 \times 1.0)/10^{-4} = 1.0\ \text{m}$. So $x = (1.0, 1.0)\ \text{m}$ exactly — the inputs were chosen to be exactly representable, so there is no input representation error.

*Condition number.* For this nearly-singular matrix, $\det A = 10^{-4}$ while $\|A\| \approx 3$; the spectral condition number is $\kappa_2(A) = \sigma_{\max}/\sigma_{\min} \approx 4.0\times10^{4}$ (computed from the singular values of $A$; $\kappa_\infty \approx 2.0/5.0\times10^{-5} \approx 4.0\times10^{4}$ agrees to the quoted precision). *Unit check:* $\kappa$ is dimensionless — it is a ratio of norms of the same matrix. A relative perturbation $\varepsilon$ in $b$ produces up to $\kappa\,\varepsilon$ relative error in $x$: the problem amplifies input uncertainty by $4\times10^4$.

*Backward error of a binary64 solve.* LU with partial pivoting on this system produces $\hat{x}$ satisfying $(A + \Delta A)\hat{x} = b + \Delta b$ with $\|\Delta A\|, \|\Delta b\| \lesssim n u \|A\|, n u \|b\|$, $n = 2$, $u = 1.11\times10^{-16}$. So the *backward* relative error is $\sim 10^{-16}$ — the computed answer is the exact solution of a problem perturbed at the $10^{-16}$ level. *Unit check:* the perturbations carry units of A (N/m) and b (N) respectively; their *relative* sizes are dimensionless.

*Forward error.* The a priori bound gives $\|\hat{x} - x\|/\|x\| \lesssim \kappa \cdot (\text{backward error}) \approx 4\times10^{4} \times 2\times10^{-16} \approx 10^{-11}$ — i.e., the computed displacement is accurate to about $10^{-11}$ relative, or $10^{-11}\ \text{m} = 10\ \text{pm}$ absolute. *Unit check:* relative error dimensionless × $x$ in meters → meters; $10^{-11}$ m is ten picometers, far below any physical significance but enormously larger than the $10^{-16}$ backward error.

*The decisive comparison.* Now suppose $b$ is *measured*, not exact, with an absolute uncertainty of $10^{-9}\ \text{N}$ (a generous but plausible force-transducer specification). Then $\|\Delta b\|/\|b\| \approx 10^{-9}/2.83 \approx 3.5\times10^{-10}$, and the induced displacement uncertainty is $\|\Delta x\|/\|x\| \le \kappa \cdot 3.5\times10^{-10} \approx 1.4\times10^{-5}$ — about $14\ \mu\text{m}$ on a $1\ \text{m}$ displacement. *Unit check:* $\Delta x$ in meters; $1.4\times10^{-5} \times 1.0\ \text{m} = 1.4\times10^{-5}\ \text{m}$. The *data* uncertainty ($10^{-5}$ relative) exceeds the *roundoff* forward error ($10^{-11}$ relative) by six orders of magnitude. Computing $\Delta x = A^{-1}\Delta b$ exactly confirms the bound is saturated: $A^{-1} = 10^{4}\begin{pmatrix}1.0001 & -1\\ -1 & 1\end{pmatrix}$ (units m/N), so $\Delta b = (10^{-9}, 0)\ \text{N}$ gives $\Delta x \approx (1.0\times10^{-5}, -1.0\times10^{-5})\ \text{m}$.

*Conclusion.* The binary64 solve is essentially perfect — backward error at machine level, forward error $10^{-11}$ set by conditioning. The dominant uncertainty is the *input data*, amplified by $\kappa = 4\times10^4$. This is the general lesson of §4.2: for ill-conditioned problems, improving the arithmetic (quad precision, Kahan, exact solvers) is wasted effort once roundoff falls below data uncertainty; the correct response is better data, problem reformulation (e.g., solving for the well-conditioned combination $x_1 + x_2$ directly), or accepting the uncertainty honestly. Worked Example 4.1 is the algebraic heart of this treatise's approach to every ill-conditioned computation in Parts 5–15.

**Worked Example 4.2 — Summation error growth with real numbers and units.**

*Setup.* A molecular-dynamics-style energy tally sums $N = 10^{6}$ per-particle contributions $x_k$, each a nonnegative energy in electronvolts drawn uniformly from $[0, 1]\ \text{eV}$, so $S = \sum x_k \approx N \langle x \rangle = 5.0\times10^{5}\ \text{eV}$ (expected value; the realized sum differs by $O(\sqrt{N})$ sampling fluctuations, immaterial here). Convert to SI: $S \approx 5.0\times10^{5}\ \text{eV} \times 1.602\times10^{-19}\ \text{J/eV} \approx 8.0\times10^{-14}\ \text{J}$.

*Worst-case bound (naive left-to-right).* $|\hat{S} - S| \le (N-1)\,u\,\sum |x_k| \approx 10^{6} \times 1.11\times10^{-16} \times 5.0\times10^{5}\ \text{eV} = 5.6\times10^{-5}\ \text{eV}$. Relative to $S$: $5.6\times10^{-5}/5.0\times10^{5} \approx 1.1\times10^{-10} = (N-1)u$ — the bound is exactly the linear-in-$n$ growth of §4.2.6. In joules: $5.6\times10^{-5}\ \text{eV} \times 1.602\times10^{-19} = 9.0\times10^{-24}\ \text{J}$.

*Statistical estimate (random-rounding model).* RMS error $\approx u\sqrt{N}\,S \approx 1.11\times10^{-16} \times 10^{3} \times 5.0\times10^{5}\ \text{eV} = 5.6\times10^{-8}\ \text{eV}$ — three orders of magnitude below the worst case, relative $\approx 1.1\times10^{-13}$. Flag: the random model is Level C here — it is empirically excellent for this data but unprovable; observed errors in practice scatter around it (Level B; src: [D42-B114]).

*Pairwise summation.* Bound $\approx u \log_2(N) \sum |x_k| = 1.11\times10^{-16} \times 20 \times 5.0\times10^{5}\ \text{eV} = 1.1\times10^{-9}\ \text{eV}$, relative $\approx 2.2\times10^{-15}$ — approaching the $\sim 2$–$4\,u$ floor set by the final additions. This is why `np.sum` uses pairwise summation (Level B; src: [D42-B206]).

*Kahan compensated summation.* Bound $\approx 2u \sum |x_k| = 2 \times 1.11\times10^{-16} \times 5.0\times10^{5}\ \text{eV} = 1.1\times10^{-10}\ \text{eV}$, relative $\approx 2.2\times10^{-16} \approx 2u$ — essentially exact to within a few ulps of the total, independent of $N$ (Level A; src: [D42-B114]).

*Unit check.* Every bound above is an *absolute* energy in eV (converted once to joules at the end); relative errors are dimensionless ratios of energies. The eV→J conversion ($1\ \text{eV} = 1.602176634\times10^{-19}\ \text{J}$, exact by SI definition since 2019) applies identically to $S$ and to every error term, so it cancels in relative-error comparisons — a consistency check confirming the bounds are dimensionally coherent.

*Interpretation.* For $N = 10^6$, naive summation's *guaranteed* error ($1.1\times10^{-10}$ relative) already sits far below typical discretization errors ($10^{-2}$–$10^{-6}$) — which is why most codes sum naively without harm. But the *gap* between the guarantee ($10^{-10}$) and the compensated guarantee ($10^{-16}$) is six orders of magnitude, and in precision-critical contexts — long-time energy conservation in MD (Part 5 §5.10), free-energy perturbation sums in Monte Carlo (§5.9), spectral coefficient accumulation — that gap is the difference between a conserved quantity and a drifting one. The summation problem is the smallest instance of the general principle: **roundoff error is algorithm-dependent, and the algorithm is a choice**.

### 4.2.9 Toward algorithmic stability

§4.2 has established the framework: floating-point operations carry bounded relative error (§4.1.4); algorithms inherit a *backward* error at roundoff level if designed stably (§4.2.3); the *forward* error is then set by the problem's condition number (§4.2.4–4.2.5); and the growth of error with problem size ranges from linear (worst case) through $\sqrt{n}$ (statistical) to logarithmic or constant (good algorithms) (§4.2.6, §4.2.8). Cancellation (§4.2.7) is the sharpest local amplifier.

Two directions remain for Part 4's later sections. First, §4.3–4.9 apply this framework to *time-stepping and spatial discretization*: consistency, stability (von Neumann, Lax equivalence), and order of accuracy are precisely the statements that a discretization's truncation error — not its roundoff — dominates and converges at a designed rate, with roundoff entering only as the floor of Figure 4.2. Second, §4.14 treats iterative linear solvers, where backward stability, condition numbers, and preconditioning determine whether the $\kappa$-amplification of Worked Example 4.1 is tamed or exploited. The error-analysis vocabulary is now complete enough to state every convergence theorem Parts 5–6 will prove.

*Part 4 §4.1–4.2 complete.* The arithmetic is fixed (IEEE 754, rounding modes, subnormals, NaN/Inf, FMA, non-associativity), and the error framework is fixed (forward vs. backward error, condition numbers, componentwise vs. normwise, worst-case vs. statistical growth, cancellation, summation algorithms). Part 4 continues with §4.3 — ordinary differential equation methods: explicit and implicit schemes, Runge–Kutta families, multistep methods, stiff solvers, and differential-algebraic equations.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        42 — Computational Physics
CURRENT DOCUMENT ID:   PHYS-D42
CURRENT PART:          4 (in progress — §§4.1–4.2 complete)
CURRENT CHAPTER:       Ch. 4 (Part 4 begun)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.15 complete); Part 3 (§§3.1–3.14 complete);
                       Part 4 §§4.1–4.2 (complete)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.3–4.15; Parts 5–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 25,428 cumulative of 80,000 target (~32%)
                       [Inst-01: 6,953 + Inst-02: 11,552 + Inst-03: 6,923 per wc -w]
SOURCES CONSULTED:     IEEE Std 754-2019; Goldberg 1991; Kahan 1998; Higham 2002;
                       Handbook of Floating-Point Arithmetic 2018; Knuth TAOCP Vol. 2;
                       Trefethen & Bau; Golub & Van Loan; Demmel 1997; Templates for the
                       Solution of Linear Systems; Numerical Recipes; LeVeque; Durran;
                       Hairer & Wanner; Ascher & Petzold; Wilkinson backward-error tradition
EQUATIONS DOCUMENTED:  IEEE 754 value formula x = (-1)^s (1+f) 2^(e-bias);
                       unit roundoff u = 2^(1-p) vs machine epsilon eps = 2^(2-p);
                       FP model fl(x op y) = (x op y)(1+delta), |delta| <= u;
                       condition number kappa(A) = ||A|| ||A^{-1}||;
                       scalar condition number kappa_f = |x f'/f|;
                       componentwise bound |dx| <= |A^{-1}|(|dA||x| + |db|);
                       linear solve forward bound ||dx||/||x|| <= kappa(A)(||dA||/||A|| + ||db||/||b||);
                       naive summation bound ~ n u sum|x_i|; pairwise ~ u log2(n) sum|x_i|;
                       Kahan ~ 2u sum|x_i|; Sterbenz lemma (exact subtraction for y/2 <= x <= 2y)
IMPORTANT CONCEPTS ESTABLISHED: correct rounding; rounding modes (ties-to-even default);
                       gradual underflow vs FTZ; NaN propagation & exception flags;
                       FMA & contraction/FP_CONTRACT; double rounding; non-associativity;
                       binary32/64/128 & reduced precision; backward vs forward error;
                       Wilkinson backward stability (LU partial pivoting, QR, Cholesky);
                       condition number (normwise vs componentwise); eigenproblem conditioning
                       (symmetric eigenvalues κ=1, nonsymmetric can be arbitrary);
                       worst-case nu vs statistical sqrt(n)u vs algorithmic log(n)/constant;
                       catastrophic cancellation & stable reformulations (expm1/log1p/2sin^2);
                       Sterbenz lemma; pairwise & Kahan summation; error-budget U-curve (Fig 4.2)
WORKED EXAMPLES:        4.1 — forward vs backward error, 2x2 stiffness solve, kappa ~ 4e4,
                       data-vs-roundoff uncertainty comparison (units N/m, N, m);
                       4.2 — summation error growth, N=1e6 energies in eV -> J,
                       worst/statistical/pairwise/Kahan bounds with unit checks
FIGURES:                4.1 — IEEE 754 binary64 bit anatomy (schematic description);
                       4.2 — error budget vs mesh spacing U-curve (schematic description)
CROSS-REFERENCES CREATED: PHYS-D03 (math), PHYS-D04 (measurement uncertainty analogy),
                       Part 5/6 (discretization error analysis), Part 7 §7.1/§7.7
                       (floating-point & chaos phenomena), Part 10 §10.14 (reproducibility,
                       FP_CONTRACT, mixed precision), Part 14 (synthesis)
UNRESOLVED RESEARCH QUESTIONS: (carried from Inst-02) FERMI code scope §2.10.4 (Level D);
                       FPU recurrence-time characterization (Level C); NEW: precise
                       constants in statistical rounding-error models are Level C —
                       problem-dependent, flagged inline
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-04.md — Part 4 §§4.3–4.9 per
                       TOC_AND_ALLOCATION.md (~5,250-word allocation): §4.3 ODE methods
                       (explicit/implicit, RK families, multistep Adams/BDF,
                       predictor-corrector, stiff solvers Radau/SDIRK/BDF, DAE methods);
                       §4.4 ODE advanced (symplectic/leapfrog/Verlet/Yoshida, geometric,
                       exponential integrators, spectral deferred corrections);
                       §4.5 PDE finite differences (stencils, consistency, von Neumann
                       stability, Lax equivalence, dispersion/dissipation, compact & ENO);
                       §4.6 finite volumes (Godunov, Roe/HLL/HLLC/HLLE/Rusanov, flux
                       limiters, MUSCL, WENO); §4.7 DG; §4.8 spectral methods;
                       §4.9 FEM (weak form, Galerkin, isoparametric, mixed/hybrid, IGA,
                       mortar). NOTE: 7 sections in ~5,250 words is tight — if coverage
                       suffers, flag for plan reallocation at next session rather than
                       compressing derivations.
```
