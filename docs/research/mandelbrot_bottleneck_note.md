# π in the Mandelbrot Set and PDTP Phase Slips — Exploratory Note

**Status:** PRELIMINARY. Recorded for detailed checking (TODO_05 **T89**). NOT a
PDTP Part: no Sudoku scorecard. The two numerical tables below were reproduced
in a scratch script (2026-11-30).
**Date:** 2026-11-30 (from a user question about a "Gauss Watt" YouTube short;
written by CLAUDE OPUS 5.5)
**Related:** Prediction 16 (Leidenfrost exponents, ν = 1/2),
[turing_morphogenesis_note.md](turing_morphogenesis_note.md) (T87),
[concordance_scan.md](concordance_scan.md) (T88), TODO_04 T83i (Adler locking
candidate), TODO_05 T52 (Kuramoto lattice)

---

## 1. Plain English Summary

**The Mandelbrot set** comes from one rule: pick a number c, start at z = 0, and
repeat z → z² + c. If z runs off to infinity, c is outside the set; if z stays
small, c is inside. Using complex numbers (squaring also *rotates*), every point
of a plane gets an answer. Painting them gives a boundary with endless detail.

**The π surprise (Dave Boll, 1991):** approach the "neck" of the set (the pinch at
c = −0.75) from a tiny distance ε above, and count the steps before z escapes.
Steps × ε → **π**: 33, 315, 3143, …, 3141593. The same happens at the right-hand
cusp (c = 0.25), where steps × √ε → π. Klebanoff (2001) proved it rigorously.

**Why π appears:** near those points the iteration crawls through a
**bottleneck**, the "ghost" of a fixed point that has just disappeared. The time
to squeeze through is an arctangent integral, and the arctangent sweeps exactly
π. So π comes from circle geometry hidden in a slow passage, not by magic.

**Why PDTP should care:** the *same* bottleneck controls **phase locking**, PDTP's
core mechanism. Just past the point where a matter phase can no longer lock to
spacetime, it lingers near where the locked state used to be, then slips by a
full turn. The time between slips grows as 1/√(distance past threshold), the same
law, with the same π, as the Mandelbrot neck. That is the square-root behaviour
behind PDTP's Prediction 16 (decoupling exponent ν = 1/2).

---

## 2. Mainstream Mathematics `[EXTERNAL]`

### 2.1 The rule

```
z_{n+1} = z_n^2 + c,   z_0 = 0;   c in M  iff  |z_n| stays bounded (escape test |z| > 2)   (B.1)
```

$$
z_{n+1} = z_n^2 + c,\qquad z_0 = 0,\qquad c\in M \iff \sup_n |z_n| < \infty
$$

History: Gaston Julia (1918) studied such iterations by hand. Benoit Mandelbrot
(1980) computed and drew the set.

### 2.2 Boll's π, reproduced (scratch script, 2026-11-30)

| Neck, c = −0.75 + iε | escape steps N | N·ε |
|---|---|---|
| 10⁻¹ | 33 | 3.3 |
| 10⁻² | 315 | 3.15 |
| 10⁻³ | 3,143 | 3.143 |
| 10⁻⁴ | 31,417 | 3.1417 |
| 10⁻⁵ | 314,160 | 3.14160 |
| 10⁻⁶ | 3,141,593 | 3.141593 |

| Cusp, c = 0.25 + ε | escape steps N | N·√ε |
|---|---|---|
| 10⁻² | 30 | 3.00 |
| 10⁻⁴ | 312 | 3.12 |
| 10⁻⁶ | 3,140 | 3.140 |
| 10⁻⁸ | 31,414 | 3.1414 |
| 10⁻¹⁰ | 314,157 | 3.14157 |

These match the video and MathWorld (ε = 10⁻⁴ at the cusp gives N = 312). It is
a **limit** statement: the counts approach π·(1/ε) or π/√ε. It does not mean
every finite count spells π's digits.

### 2.3 Heuristic derivation at the cusp (the bottleneck) `[DERIVED, heuristic]`

At c = 1/4 the map has a double fixed point z* = 1/2. Set c = 1/4 + ε and
w = z − 1/2:

```
w_{n+1} = w_n + w_n^2 + eps
continuum (w changes slowly):  dw/dn = w^2 + eps
N = integral_{-inf}^{+inf} dw / (w^2 + eps) = (1/sqrt(eps)) [arctan(w/sqrt(eps))]_{-inf}^{+inf}
  = pi / sqrt(eps)                                                         (B.2)
```

$$
N \simeq \int_{-\infty}^{\infty}\frac{dw}{w^2+\varepsilon} = \frac{\pi}{\sqrt\varepsilon}
$$

For ε < 0 the fixed point exists and z stays (inside the set). For ε > 0 it
has vanished (a **saddle-node bifurcation**), but its "ghost" still slows the
passage. The neck case (c = −3/4) is a period-doubling point. The same
slow-passage logic gives N ≈ π/ε (heuristic: Edgar; rigorous: Klebanoff 2001).

---

## 3. The PDTP Connection: Phase Slips Near Decoupling `[DERIVED for the Adler model; SPECULATIVE as PDTP physics]`

If a matter phase has its own intrinsic frequency (the T83i candidate) and is
strongly damped, the offset Δ = ψ − φ obeys the **Adler equation**:

```
dDelta/dt = d_omega - g sin(Delta)                                        (B.3)
```

$$
\dot\Delta = \Delta\omega - g\sin\Delta
$$

- |Δω| ≤ g: Δ locks at sin Δ* = Δω/g (phase-locked; gravity "on").
- Δω > g: no fixed point; Δ slips by 2π each period

```
T = integral_0^{2pi} dDelta / (d_omega - g sin Delta) = 2 pi / sqrt(d_omega^2 - g^2)
near threshold, d_omega = g + eps:   T ~ pi sqrt(2) / sqrt(g eps)                     (B.4)
```

$$
T = \frac{2\pi}{\sqrt{\Delta\omega^2-g^2}} \;\xrightarrow{\;\Delta\omega = g+\varepsilon\;}\; \frac{\pi\sqrt2}{\sqrt{g\,\varepsilon}}
$$

Numerical check (scratch, g = 1): T√(gε)/(π√2) = 0.9759, 0.9975, 0.99975,
0.999975, 0.999998, 1.000000 for ε = 10⁻¹ … 10⁻⁶; the direct integral equals
the exact formula to all printed digits.

**Same mathematics as §2.3:** the slip spends almost all its time near
Δ = π/2, the ghost of the lost locked state, and the arctan integral again
supplies π. So:

- **Mandelbrot cusp:** steps ≈ π/√ε (discrete map, saddle-node ghost)
- **PDTP decoupling:** slip time ≈ π√2/√(gε) (continuous phase, saddle-node ghost)

---

## 4. To Check in Detail (T89)

1. **Second-order vs first-order.** PDTP's φ, ψ equations are second order
   (φ̈ …). (B.3) is the overdamped limit. Check whether Hubble friction (T87 §6)
   or another damping justifies it, and what the underdamped version gives
   (in the underdamped pendulum the bottleneck law can change, e.g. hysteresis
   or a different exponent).
2. **Is Prediction 16's ν = 1/2 the same saddle-node?** Prediction 16 derives
   ξ_φ ~ ε^(−1/2) near Δ → π/2 (Part 110). Check explicitly whether that
   exponent *is* this bottleneck (as it appears) or a separate mechanism.
3. **Derive (B.3) from a PDTP Lagrangian** with an intrinsic matter frequency
   (T83i candidate 1), rather than assuming it. That needs T83i's plan and
   approval first.
4. **Observable:** near decoupling, gravity would switch on and off in slips of
   period ∝ 1/√ε. Is this relevant to Goal 2 (decoupling engineering) or to the
   JPD Josephson testbed (a Josephson junction obeys exactly (B.3))?
5. **Graph** (Methodology §9): plot log T vs log ε (slope −1/2) for the PDTP
   model alongside the Mandelbrot counts. Two straight lines of the same slope
   would make the shared bottleneck visible.
6. **Arnold tongues:** locking regions of driven phase oscillators form
   tongue-shaped regions in parameter space, a known link between
   phase-locking and the Mandelbrot-type maps. Scope only.

---

## 5. References

- Klebanoff, A. (2001), "π in the Mandelbrot Set", *Fractals* 9(4), 393–402,
  [doi:10.1142/S0218348X01000828](https://doi.org/10.1142/S0218348X01000828)
  (DOI redirects to World Scientific, which blocks automated checks; verified
  2026-11-30). PDF copy: [Imperial College](https://www.doc.ic.ac.uk/~jb/teaching/jmc/pi-in-mandelbrot.pdf)
- Boll, D. (1991), sci.math Usenet post (cited by Klebanoff); Edgar, G.,
  heuristic explanation, [Ohio State](https://people.math.osu.edu/edgar.2/piand.html)
- "Pi in the Mandelbrot set everywhere" (2025), [arXiv:2505.07138](https://arxiv.org/abs/2505.07138)
- [Mandelbrot Set — MathWorld](https://mathworld.wolfram.com/MandelbrotSet.html)
- Adler, R. (1946), "A study of locking phenomena in oscillators", *Proc. IRE* 34, 351
  (already in glossary_sources, Part 153)
- Strogatz, S.H. (1994), *Nonlinear Dynamics and Chaos* (saddle-node ghosts,
  bottleneck time ~ π/√(rε))
- Wikipedia: [Mandelbrot set](https://en.wikipedia.org/wiki/Mandelbrot_set) ·
  [Julia set](https://en.wikipedia.org/wiki/Julia_set) ·
  [Saddle-node bifurcation](https://en.wikipedia.org/wiki/Saddle-node_bifurcation) ·
  [Arnold tongue](https://en.wikipedia.org/wiki/Arnold_tongue)
