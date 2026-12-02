---
title: "Streaming Stress Fixture — \"Everything at Once\""
corpus_id: rich
corpus_path: rich/physics/articles/streaming_stress.md
document_type: document
last_reviewed: 2026-11-30
---
# Streaming Stress Fixture — "Everything at Once"

> **record_id:** PHYS-ART-STRESS-001
> **record_type:** physics.stress_fixture
> **topic:** parser_stress
> **subtopic:** streaming_robustness
> **tags:** stress-test, streaming, mixed-content, delimiter-edge-cases
> **confidence:** n/a (fixture)
> **purpose:** Deliberately packs every rich-rendering feature plus parser edge cases into one document to test jitter-free incremental streaming and unclosed-delimiter recovery. Do not "fix" the irregularities — they are the test.

This document intentionally mixes long prose, deeply nested lists, fenced code, display and inline math, markdown tables, citation anchors, HTML-ish comments, and several *deliberately broken* constructs:

- an inline math span that would be split across a naive 32-token chunk boundary,
- a `$$...$$` display block containing nested `\begin{aligned}`,
- currency dollar signs (`$5`, `$1,200`) that must NOT be parsed as math,
- a `\$` escaped dollar,
- an unclosed inline `$` near the end of the document (recovery test),
- a fenced code block containing what looks like LaTeX and markdown,
- an HTML comment marker mid-sentence,
- a table whose cells contain pipes inside inline code.

## 1. Prose paragraph (long, citation-dense)

The damped harmonic oscillator described by $m\ddot{x} + c\dot{x} + kx = 0$ has characteristic equation $m r^2 + c r + k = 0$ with roots $r = \frac{-c \pm \sqrt{c^2 - 4mk}}{2m}$, giving three regimes — underdamped ($c < 2\sqrt{mk}$) with oscillatory decay $x(t) = A e^{-\gamma t}\cos(\omega_d t + \phi)$ where $\gamma = c/2m$ and $\omega_d = \sqrt{k/m - (c/2m)^2}$; critically damped ($c = 2\sqrt{mk}$) with $x(t) = (A + Bt)e^{-\omega_0 t}$; and overdamped ($c > 2\sqrt{mk}$) with two real exponentials. The quality factor $Q = \omega_0 m / c = \sqrt{mk}/c$ measures oscillation persistence; for the bench fixture [[cite:PHYS-DS-HO-002]] we have $m = 1.0$ kg, $k = 40$ N/m, $c = 2.0$ N·s/m, giving $\omega_0 = \sqrt{40} \approx 6.32$ rad/s, $f_0 \approx 1.007$ Hz, $\zeta \approx 0.158$, and $Q \approx 3.16$. These numbers appear in `datasets/harmonic_oscillator.tsv` row PHYS-DS-HO-002 and should match rendered values exactly — a good end-to-end consistency check between tabular data and prose.

> **[APPROXIMATION]** All of the above assumes linear restoring force and viscous damping $F_d = -c\dot{x}$. Dry friction (Coulomb) gives exponential decay only in envelope, not per-cycle; structural damping is frequency-dependent. Real lab oscillators violate both assumptions at some level.

## 2. Nested list structure (4 levels deep)

1. Classical mechanics
   1. Newtonian formulation
      - Force balance: $\sum \vec{F} = m\vec{a}$
      - Momentum: $\vec{p} = m\vec{v}$, $\vec{F} = d\vec{p}/dt$
   2. Lagrangian formulation
      - Action $S = \int L\,dt$, $L = T - V$
      - Euler–Lagrange: $\frac{d}{dt}\frac{\partial L}{\partial \dot{q}} = \frac{\partial L}{\partial q}$
      1. Constraints handled via Lagrange multipliers
         - Holonomic: $f(q,t) = 0$
         - Non-holonomic: $\sum a_i dq_i + b\,dt = 0$ (not integrable)
2. Thermodynamics
   1. State functions vs path functions
      - $U, S, H, F, G$ are state functions
      - $Q, W$ are path-dependent
   2. Potentials table

| Potential | Natural variables | Differential |
|---|---|---|
| $U$ | $S, V$ | $dU = T\,dS - P\,dV$ |
| $H$ | $S, P$ | $dH = T\,dS + V\,dP$ |
| $F$ | $T, V$ | $dF = -S\,dT - P\,dV$ |
| $G$ | $T, P$ | $dG = -S\,dT + V\,dP$ |

3. Electromagnetism
   1. Maxwell equations in vacuum
      $$\nabla\cdot\vec{E} = 0, \quad \nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$
      $$\nabla\cdot\vec{B} = 0, \quad \nabla\times\vec{B} = \mu_0\vec{J} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}$$
   2. Wave equation: $\nabla^2 \vec{E} = \mu_0\varepsilon_0 \partial^2\vec{E}/\partial t^2$, $c = 1/\sqrt{\mu_0\varepsilon_0}$

## 3. Display math with nested alignment (streaming stress)

The coupled oscillator equations

$$
\begin{aligned}
m_1 \ddot{x}_1 &= -k_1 x_1 - k_c (x_1 - x_2) - c_1 \dot{x}_1 \\
m_2 \ddot{x}_2 &= -k_2 x_2 + k_c (x_1 - x_2) - c_2 \dot{x}_2
\end{aligned}
$$

decouple into normal modes via the mass-weighted matrix $\mathbf{M}^{-1/2}\mathbf{K}\mathbf{M}^{-1/2}$, whose eigenvalues $\omega_i^2$ give the mode frequencies. For equal masses and springs this reduces to symmetric ($\omega_s^2 = k_1/m$) and antisymmetric ($\omega_a^2 = (k_1 + 2k_c)/m$) combinations — but ONLY when $k_1 = k_2$; asymmetric systems need the full $2\times2$ eigendecomposition. [[cite:PHYS-DS-HO-003]]

Inline math density test: $\alpha = e^2/(4\pi\varepsilon_0\hbar c) \approx 1/137.036$ [[cite:PHYS-DS-CONST-006]], $\hbar = h/2\pi = 1.054571817\times10^{-34}\ \mathrm{J\,s}$, $k_B = 1.380649\times10^{-23}\ \mathrm{J\,K^{-1}}$, $c = 299792458\ \mathrm{m\,s^{-1}}$ exactly.

## 4. Code fences containing math-looking content

```python
# projectile_sim.py excerpt — note: this is CODE, not LaTeX
import numpy as np

def simulate(v0, theta_deg, k_drag, g=9.81, dt=0.005):
    """$v_0$ = launch speed, theta in degrees; returns t,x,y arrays."""
    th = np.deg2rad(theta_deg)
    x = np.array([0.0]); y = np.array([1.0])
    vx = v0 * np.cos(th); vy = v0 * np.sin(th)
    t = 0.0
    while y[-1] >= 0:
        sp = np.hypot(vx, vy)
        vx += -k_drag * sp * vx * dt
        vy += (-g - k_drag * sp * vy) * dt
        x = np.append(x, x[-1] + vx * dt)
        y = np.append(y, y[-1] + vy * dt)
        t += dt
    return x, y

# LaTeX-looking strings inside code must not trigger math rendering:
label = "$x(t) = v_0 t - \\frac{1}{2} g t^2$"
print("range check:", label)
```

```latex
% this fence is tagged 'latex' — content is illustrative, not compiled
\begin{equation}
  \hat{H}\psi = E\psi \quad \text{(should render as code, not math)}
\end{equation}
```

## 5. Tables with tricky cell content

Markdown table where cells contain inline code with literal pipes `|` (must be escaped or the table breaks — this fixture keeps them inside backticks to test the splitter):

| quantity | symbol | value | unit | record |
|---|---|---|---|---|
| speed of light | $c$ | `299792458` | `m s^-1` | [[cite:PHYS-DS-CONST-001]] |
| planck | $h$ | `6.62607015e-34` | `J s` | [[cite:PHYS-DS-CONST-002]] |
| fine structure | $\alpha$ | `7.2973525693e-3` | dimensionless | [[cite:PHYS-DS-CONST-006]] |
| pipe char test | `a|b` | `x` | `y` | — |
| percent test | `50%` | `0.5` | — | — |
| currency test | `$5` | `5` | USD | — |

A second table mixing record metadata fields exactly as the JSONL schema uses them, to test header alignment under streaming:

record_id	record_type	topic	subtopic	tags	confidence	source_ref — see `datasets/physical_constants.tsv` for the canonical 12-column layout.

## 6. Blockquotes, callouts, and epistemic markers

> **[VERIFIED LAW]** Ohm's law $V = IR$ holds for ohmic materials in steady state; it is an empirical linearization, not a fundamental law — non-ohmic devices (diodes, superconductors below $T_c$) violate it routinely. [[cite:PHYS-DS-CIRC-ROW-000]]

> **[DERIVED]** Thevenin equivalent: any linear one-port network reduces to $V_{th}$ in series with $R_{th}$ — derivable from superposition, verified by measurement.

> **[CONTESTED]** Whether the "arrow of time" in statistical mechanics is fundamental or emergent is unresolved; Boltzmann's $H$-theorem assumes molecular chaos (Stosszahlansatz), whose status is debated. [[cite:PHYS-ART-THERMO-001]]

> **[OPEN QUESTION]** Quantum gravity: no accepted theory unifies GR and QM; candidates (string theory, loop quantum gravity, asymptotic safety) make different, partly conflicting predictions at the Planck scale $E_P = \sqrt{\hbar c^5/G} \approx 1.22\times10^{19}$ GeV.

## 7. HTML comment markers and inline anchors

<!-- epistemic-layer: verified-likely -->
<!-- citation-anchor-check: [[cite:PHYS-DS-CONST-001]] [[cite:PHYS-DS-CONST-002]] [[cite:PHYS-DS-SERIES-DHO-001]] -->

Inline anchors mid-sentence: the fine-structure constant $\alpha = e^2/4\pi\varepsilon_0\hbar c$ [[cite:PHYS-DS-CONST-006]] appears in QED corrections to the hydrogen spectrum at order $\alpha^2$ in energy ($\sim 10^{-4}$ eV for $n=2$), and the Lamb shift itself is an $\alpha^5$ effect — a beautiful example of perturbation theory pushing precision to parts-per-billion [[cite:PHYS-ART-QM-001]].

## 8. Tricky LaTeX edge cases (parser battery)

- Currency vs math: "The apparatus costs $5 and the resistor is $1k" — neither `$` opens math.
- Escaped: a literal dollar sign is written `\$5.00`.
- Percent: `50\%` vs `\%` in LaTeX mode.
- Underscore in text: `record_id` must not italicize; `snake_case_names` likewise.
- Subscript/superscript without braces: `$x_i$`, `$E=mc^2$`, `$10^{-34}$`.
- Nested braces: `\frac{\partial}{\partial t}\left(\frac{\partial \mathcal{L}}{\partial \dot{q}}\right) = \frac{\partial \mathcal{L}}{\partial q}` — Euler–Lagrange in full.
- Greek: $\alpha\beta\gamma\delta\epsilon\varepsilon\zeta\eta\theta\vartheta\iota\kappa\lambda\mu\nu\xi\pi\varpi\rho\varrho\sigma\varsigma\tau\upsilon\phi\varphi\chi\psi\omega\Gamma\Delta\Theta\Lambda\Xi\Pi\Sigma\Upsilon\Phi\Psi\Omega$.
- Vectors vs scalars: $\vec{E}$, $\mathbf{B}$, $\hat{H}$, $\nabla\times\vec{E}$, $\partial^2 \psi/\partial x^2$.
- Bra-ket: $\langle \psi | \hat{H} | \psi \rangle = E$, $\langle x | p \rangle = (\hbar/i)\,\partial_x \delta(x - x')$.
- Units inline: $1.054571817\times10^{-34}\ \mathrm{J\,s}$, $8.314\ \mathrm{J\,mol^{-1}K^{-1}}$, $9.81\ \mathrm{m\,s^{-2}}$.
- Piecewise: $f(x) = \begin{cases} x^2 & x \geq 0 \\ -x & x < 0 \end{cases}$
- Matrices: $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$, determinant $ad - bc$.
- Tricky delimiters: `$x \in [0,1]$` and `$\{a,b\}$` — braces inside inline math.
- Empty-ish: `$\,$` thin space, `$\;$` medium space, `$\quad$`, `$\qquad$`.
- Long inline that a chunker might bisect mid-token: $\frac{d}{dt}\left[m(t)\vec{v}(t)\right] = \vec{F}_{\mathrm{ext}} + \vec{u}\,\dot{m}$ where $\vec{u}$ is exhaust velocity — the Tsiolkovsky rocket equation precursor.

## 9. Image, chart, and transcript references

Assets referenced from this document (all under `assets/`):

- `assets/plots/damped_oscillator.png` — matches the ODE in §1.
- `assets/plots/projectile_drag.png` — drag trajectory for $v_0=50$, $\theta=45^\circ$, $k=0.001$.
- `assets/plots/blackbody_spectrum.png` — Planck curves T=3000/4000/6000 K.
- `assets/plots/rc_step_response.png` — RC step, $\tau=47$ ms.
- `assets/plots/qho_levels.png` — QHO levels $E_n = \hbar\omega(n+\tfrac12)$.
- `assets/plots/free_body_diagram.png` — 2 kg block on 30° incline.
- `assets/plots/lab_readout_scope.png` — synthetic scope trace (OCR ground truth in `assets/images.jsonl`).
- `assets/diagrams/rc_circuit.svg`, `energy_levels.svg`, `wave_superposition.svg`, `apparatus_flow.svg`.

Transcript fixture cross-ref: `transcripts/lab_session_2026-11-20.jsonl` contains the spoken version of this material with deliberate ASR confusions (`"h-bar"` vs `"h bar"`, `"RC"` vs `"are see"`, `"4 pi epsilon naught"`).

## 10. Citation anchor battery

Every record_id used in this corpus should resolve: [[cite:PHYS-DS-CONST-001]] [[cite:PHYS-DS-CONST-002]] [[cite:PHYS-DS-CONST-003]] [[cite:PHYS-DS-CONST-004]] [[cite:PHYS-DS-CONST-005]] [[cite:PHYS-DS-CONST-006]] [[cite:PHYS-DS-CONST-007]] [[cite:PHYS-DS-CONST-008]] [[cite:PHYS-DS-CONST-009]] [[cite:PHYS-DS-CONST-010]] [[cite:PHYS-DS-MAT-001]] [[cite:PHYS-DS-PROJ-001]] [[cite:PHYS-DS-PROJ-005]] [[cite:PHYS-DS-HO-001]] [[cite:PHYS-DS-HO-002]] [[cite:PHYS-DS-HO-003]] [[cite:PHYS-DS-HO-004]] [[cite:PHYS-DS-CIRC-ROW-000]] [[cite:PHYS-DS-CIRC-ROW-199]] [[cite:PHYS-DS-SERIES-DHO-001]] [[cite:PHYS-DS-SERIES-PROJ-001]] [[cite:PHYS-DS-SERIES-BB-001]] [[cite:PHYS-DS-SERIES-RC-001]] [[cite:PHYS-DS-SERIES-QHO-001]] [[cite:PHYS-DS-GRAPH-LEVELS-001]] [[cite:PHYS-DS-GRAPH-FBD-001]] [[cite:PHYS-ART-MECH-001]] [[cite:PHYS-ART-THERMO-001]] [[cite:PHYS-ART-EM-001]] [[cite:PHYS-ART-QM-001]].

## 11. Final paragraph — unclosed delimiter recovery test

This paragraph ends mid-sentence on purpose. The following inline math span is deliberately left UNCLOSED to test recovery: the energy eigenvalue condition is $E_n = \hbar\omega(n + \tfrac{1}{2}$ — and the stream simply stops here. Parsers should treat the trailing `$...` as either literal text or an auto-closed math span, never crash, never swallow subsequent content (there is none), and should render the partial expression $E_n = \hbar\omega(n + \frac{1}{2}$ with a visible warning rather than silently dropping it. A second stressor: the next "sentence" never arrives, so any pending code fence, table, or HTML comment state must also be flushed cleanly at end-of-stream. This is the last line.
