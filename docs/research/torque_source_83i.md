# Torque-Term Source: a Result for 83i (Part 162)

**TODO:** TODO_04.md **T92** (from the external review,
[pdtp_review_and_suggestions.md](pdtp_review_and_suggestions.md) §3–4). Worked by
**CLAUDE OPUS 5.5**, 2026-12-25.
**Script:** `simulations/solver/t92_torque_source.py` (log in `outputs/`)
**Scorecard:** 9 matches, 2 contradictions out of 11. The contradictions are the
costs of the term.
**Status:** VERIFIED (the review's hand calculation is correct). The simplest
ingredient for 83i gives back Newton's 1/r law, **but only with G and mass put in
by hand**. It also switches on scalar charge, which breaks the double-pulsar
zero-charge result. Recorded as a result for 83i, **not adopted**.

---

## Plain English

Task 83i asks what keeps matter's phase "out of step" with spacetime, since
without that, matter at rest produces no gravity (Part 153).

- **A tempting idea fails immediately:** giving matter its own ticking frequency as
  a simple term ω·ψ̇ does nothing. That term drops out of the equations entirely.
- **What works is a "torque":** a term that steadily pushes matter's phase. It gives
  every body a scalar charge, an exterior field falling as 1/r, and an attraction
  between two bodies with exactly Newton's shape.
- **But the strength is put in by hand.** To match Newton you must set each body's
  charge to √(4πG) × its mass. The phase-locking coupling g drops out of the far
  field completely. So this is ordinary scalar gravity, with phase-locking hidden
  inside matter, not a derivation of gravity.
- **It also costs something elsewhere.** The same symmetry that made Part 153's
  source zero also made every body's scalar charge zero, which is why PDTP passed
  the double-pulsar test (no extra scalar radiation). Turn the charge on for
  apples and it comes back for pulsars, so that result must be redone.
- **It bends no light.** Light has no matter phase and no torque.

---

## 1. The Two Steps [DERIVED, VERIFIED]

**(a) An intrinsic frequency term is inert.** L_freq = ω ψ̇ = d(ωψ)/dt is a total
time derivative. SymPy's Euler–Lagrange equations for it are empty [S1].

**(b) A torque density inside matter.** Candidate Lagrangian [ASSUMED, not adopted]:

```
L = 1/2 (d phi)^2 + 1/2 (d psi)^2 + g(x) cos(psi - phi) + tau(x) psi          (162.1)
```

$$
\mathcal{L} = \tfrac12(\partial\phi)^2 + \tfrac12(\partial\psi)^2 + g(x)\cos(\psi-\phi) + \tau(x)\,\psi
$$

Static equations, metric (+,−,−,−) [VERIFIED: S2, S3, residuals 0]:

```
lap(psi) - g sin(Delta) + tau = 0,      lap(phi) + g sin(Delta) = 0,   Delta = psi - phi   (162.2)
```

$$
\nabla^2\psi - g\sin\Delta + \tau = 0,\qquad \nabla^2\phi + g\sin\Delta = 0
$$

Integrating the ψ equation over a body with no ψ flux through its surface gives
∫g sin Δ d³x = ∫τ d³x ≡ T. The φ source therefore integrates to T, and outside
the body:

```
phi(r) = phi_inf + T / (4 pi r)                                             (162.3)
```

$$
\phi(r) = \phi_\infty + \frac{T}{4\pi r}
$$

[VERIFIED: S4 ∇² = 0 outside; S5 outward flux = T]. Body 2 follows the shift of φ
(shift symmetry), so only its τψ term changes, giving

```
V(r) = - T1 T2 / (4 pi r)      ->   Newton requires   T_i = sqrt(4 pi G) m_i     (162.4)
```

$$
V(r) = -\frac{T_1T_2}{4\pi r},\qquad T_i = \sqrt{4\pi G}\,m_i
$$

[VERIFIED: S6 attractive; S7 matching constant 2√(πG) = √(4πG)]. With τ = 0,
T = 0, which recovers Part 153's Eq 153.12 [S8].

---

## 2. Costs and Features

| Item | Result | Check |
|---|---|---|
| Shape, sign, volume scaling | 1/r, attractive, T ∝ body volume (uniform τ) | S4–S7 |
| **G and mass** | **inserted**: G does not appear in the derived source T | S10 (contradiction) |
| **Scalar charge** | **nonzero** (T ≠ 0), so the double-pulsar zero-charge theorem (`double_pulsar_resolution.md` §3.3) no longer applies | S11 (contradiction) |
| Light bending | none: light has no ψ or τ | (see Part 161) |
| **Lock ceiling** | sin Δ = τ/g needs τ ≤ g; beyond it the lock slips (T92 S9). So \|T\| ≤ ∫g d³x. With Planck-scale g the ceiling is far beyond any test | S9 |
| Equivalence principle | needs τ ∝ mass density with one universal constant, which is another input (review gate G2) | — |

The lock ceiling connects to TODO_05 T89: just past it, the phase slips with
period ∝ 1/√(τ − g).

---

## 3. What This Means for 83i and the Gravity Routes

- **For 83i:** candidate (1) (intrinsic frequency / shift-breaking term) is now
  worked out. Its naive form is inert; its working form (a torque) gives Newton
  only with G inserted. 83i stays open; this narrows it.
- **For the review's Route A** (gravity = the phase field itself): this is the best
  case for Route A, and it is scalar gravity with inputs. Combined with Part 161
  (no light bending from a scalar), it supports the review's advice to close
  Route A with a written no-go once 83i's other candidates are checked.
- **For Route B** (gravity = an emergent metric): Part 153's zero source is then
  *good*: no unwanted scalar fifth force. The hard part moves to deriving the
  metric (TODO_04 T93, Weinberg–Witten; 83k).

---

## Sources

- External review, §3–4: [pdtp_review_and_suggestions.md](pdtp_review_and_suggestions.md)
- Part 153 [newtonian_source_audit.md](newtonian_source_audit.md) (Eq 153.12, Model K)
- [double_pulsar_resolution.md](double_pulsar_resolution.md) §3.3 (zero scalar charge)
- Goldstein, H. et al. (2002), *Classical Mechanics*, 3rd ed. (Euler–Lagrange; total derivatives)
- Damour, T. & Esposito-Farèse, G. (1992), *Class. Quantum Grav.* 9, 2093 (scalar charges and
  scalar radiation in tensor–scalar theories; citation only)
