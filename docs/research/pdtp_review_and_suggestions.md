# PDTP - Review and Suggestions

**Reviewer:** Claude Opus 5.6 (model ID `claude-opus-5-6`), in a chat with the user
**Date:** 2026-12-25
**Reviewed at commit:** `f79d8b9`
**Suggested place in the repo:** `docs/research/pdtp_review_and_suggestions.md`

**Status: input, not decisions.** Nothing here is approved. No new term should be added to a Lagrangian without the
plan and user approval that `CLAUDE.md` requires.

Contents:

- [1. For Claude Code - how to use this file](#1-for-claude-code---how-to-use-this-file)
- [2. Verdict in plain English](#2-verdict-in-plain-english)
- [3. The main finding - one symmetry, two results](#3-the-main-finding---one-symmetry-two-results)
- [4. Calculation - what the simplest fix really gives](#4-calculation---what-the-simplest-fix-really-gives)
- [5. The three routes forward](#5-the-three-routes-forward)
- [6. Specific points to check](#6-specific-points-to-check)
- [7. Pass or fail gates](#7-pass-or-fail-gates)
- [8. Making the checks stronger](#8-making-the-checks-stronger)
- [9. Proposed tasks](#9-proposed-tasks)
- [10. Documents to correct now](#10-documents-to-correct-now)
- [11. Limits of this review](#11-limits-of-this-review)
- [12. References](#12-references)

---

## 1. For Claude Code - how to use this file

Description: This review read selected Markdown files only. Check every point before acting on it.

* **The calculations here were done by hand.** They are tagged `[DERIVED, NOT VERIFIED]`. Re-derive each one
  independently in SymPy before using it.
* **Try to prove this review wrong first.** Earlier derivations and audits were also written by Claude models, so a
  shared blind spot is possible.
* **Start with section 10,** then the cheap checks in section 6. Leave new physics until those are settled.
* **`falsifiable_predictions.md` needs user approval** before any edit.

---

## 2. Verdict in plain English

Description: Where the project stands, without the maths.

* **What works:** the method. Honest status tags, recorded failures and the T83 audit are better than most
  independent physics projects.
* **What does not work yet:** the Lagrangian does not make matter produce gravity. The equations that match Einstein's
  results mostly put those results in at the start.
* **The most useful step now** is not another prediction. It is choosing **which part of PDTP is supposed to be
  gravity**: the phase itself, or a metric built from it. The current documents use both, and they pull in opposite
  directions.
* **A good outcome is still possible if gravity fails.** The same mathematics describes real laboratory systems
  (section 5, Route C).

---

## 3. The main finding - one symmetry, two results

Description: Two PDTP results come from the same rule. One is counted as a success and the other as a problem.

The rule: shifting every phase by the same constant changes nothing.

```
phi -> phi + c,    psi_i -> psi_i + c                                        (R.1)
```

$$
\phi \to \phi + c, \qquad \psi_i \to \psi_i + c
$$

| Document | What it takes from the rule | Counted as |
|---|---|---|
| `double_pulsar_resolution.md`, section 3.3 | Every body has zero scalar charge, so there is no extra radiation | A success: matches the pulsar |
| `newtonian_source_audit.md`, Eq 153.12 | A body at rest has zero source, so there is no 1/r field from phi | A problem: no Newtonian gravity |

* **These are the same statement.** Zero scalar charge means no scalar radiation **and** no scalar 1/r force.
* **Why it matters:** any fix for 83i that gives bodies a scalar charge also brings back scalar radiation. The double
  pulsar result would have to be calculated again.
* **In plain words:** you cannot switch the charge on for falling apples and off for pulsars.

---

## 4. Calculation - what the simplest fix really gives

Description: Task 83i asks which ingredient keeps matter's clock out of step. This works out the simplest one, so the
project can see its cost before adopting it. Tag for the whole section: `[DERIVED, NOT VERIFIED]`.

**Conventions:** metric (+,-,-,-); L = T - V; natural units (hbar = c = 1); Delta = psi - phi.
**Assumptions:** static body; psi confined to the body (no flux of psi through its surface), as in Part 153 Model K.

#### 4.1 A trap to avoid

An intrinsic matter frequency written as a term linear in psi-dot does nothing:

```
L_freq = omega * d(psi)/dt,   omega constant                                 (R.2)
```

$$
\mathcal{L}_{\text{freq}} = \omega\,\dot\psi, \qquad \omega = \text{const}
$$

* It is a total time derivative, so it drops out of the equations of motion.
* An Adler-type offset needs a real torque, not only a natural frequency.

#### 4.2 The simplest term that works

Add a torque density tau(x) that is nonzero only inside matter `[ASSUMED]`:

```
L = 1/2 (d phi)^2 + 1/2 (d psi)^2 + g(x) cos(psi - phi) + tau(x) psi         (R.3)
```

$$
\mathcal{L} = \tfrac12(\partial\phi)^2 + \tfrac12(\partial\psi)^2 + g(x)\cos(\psi-\phi) + \tau(x)\,\psi
$$

**Step 1.** Static psi equation, from -nabla^2 psi = dL_int/dpsi:

```
-nabla^2 psi = -g sin(Delta) + tau                                           (R.4)
```

$$
-\nabla^2\psi = -g\sin\Delta + \tau
$$

**Step 2.** Integrate over the body. The left side is a surface flux, which is zero for confined psi:

```
integral g sin(Delta) d^3x = integral tau d^3x = T                           (R.5)
```

$$
\int g\sin\Delta\,d^3x = \int \tau\,d^3x \equiv T
$$

**Step 3.** The phi equation is -nabla^2 phi = g sin(Delta). Integrate it over a sphere outside the body, using
(R.5):

```
phi(r) = phi_inf + T / (4 pi r)                                              (R.6)
```

$$
\phi(r) = \phi_\infty + \frac{T}{4\pi r}
$$

**Step 4.** Move body 2 into the field of body 1. By (R.1), body 2 follows the shift of phi, and only the tau term
changes. So V = -T_2 * (phi - phi_inf):

```
V(r) = - T_1 T_2 / (4 pi r)                                                  (R.7)
```

$$
V(r) = -\frac{T_1 T_2}{4\pi r}
$$

**Step 5.** Compare with Newton, V = -G m_1 m_2 / r:

```
T_i = sqrt(4 pi G) * m_i                                                     (R.8)
```

$$
T_i = \sqrt{4\pi G}\;m_i
$$

**Check with tau = 0:** T = 0, which recovers Eq 153.12.

#### 4.3 What this means

* **Good news:** the shape, the sign (attraction) and the volume scaling all come out right.
* **The cost:** both mass and G are put in by hand through (R.8). The cosine coupling cancels out of the far field.
  This is ordinary scalar gravity, with phase-locking as a detail inside matter.
* **It breaks the protection in section 3.** Bodies now have scalar charge, so scalar radiation returns.
* **It does not bend light.** Light has no psi and no tau.
* **One distinctive feature:** since sin(Delta) cannot exceed 1, the source has a ceiling, |T| <= integral of g over
  the body. Beyond it the lock slips. If g is at the Planck scale, the ceiling is far beyond any test.

**Plain English:** the simplest repair gives back Newton, but only because Newton was put in. It should not be recorded
as deriving gravity.

---

## 5. The three routes forward

Description: The project needs to choose one of these as its main line. They need different work.

#### Route A - gravity is the phase field itself

* **Idea:** the 1/r field of phi is Newtonian gravity.
* **Needs:** a broken shift symmetry, as in section 4.
* **Obstacles:** light bending, scalar radiation, and mass put in by hand.
* **My assessment:** very unlikely to work as the whole of gravity. Scalar-only gravity is the case that light bending
  ruled out historically.

#### Route B - gravity is a metric built from the phases

* **Idea:** phi's zero charge is **good**, because it means no unwanted fifth force. Gravity comes from an emergent
  metric, and energy is the source, as in Einstein's theory.
* **Needs:** a derivation of the metric's own equations and its coupling to matter, without assuming Einstein's
  equations. Eq 3.1 of `double_pulsar_resolution.md` includes L_gravity(e, omega) as a separate term, so there gravity
  is added, not emergent.
* **Obstacle 1, the Weinberg-Witten theorem.** It is usually read as saying that a massless spin-2 particle cannot be
  a composite in an ordinary relativistic theory with a Lorentz-covariant stress-energy tensor. The Part 37 Lagrangian
  looks like such a theory. I found no mention of the theorem in the project's Markdown files.
* **Obstacle 2, order counting.** Part 76 says the part linear in chi is pure gauge, and the physical part is quadratic.
  A quadratic field describes pairs of spin-0 quanta. That is not the same as one massless spin-2 particle.
* **Known ways around the theorem** include a theory with no covariant stress tensor, Lorentz symmetry that is itself
  only emergent, or spacetime that is emergent as well. PDTP would have to say which one applies.
* **Cost to the original idea:** if gravity is the metric, then setting alpha = cos(psi - phi) to zero does not switch
  gravity off. Goal 2 would lose its present basis.
* **My assessment:** the only route here that could become a real theory of gravity. It is hard, and the theorem should
  be faced first.

#### Route C - the same mathematics in a real laboratory system

* **Idea:** two superfluids that can swap atoms have two phases locked by a cosine of their difference. The relative
  phase has a gap and the common phase does not, exactly as in Eq 153.7.
* **Why it helps:** Son and Stephanov (2002) studied this system. PDTP's mathematics could be tested against
  published theory and experiments on two-component Bose-Einstein condensates.
* **Limit:** success would confirm the mathematics of phase-locking. It would say nothing about gravity.
* **My assessment:** the best chance of a confirmed result, and a good first contact with working physicists.

**Suggested choice:** Route C to check the mathematics, and one bounded attempt at Route B. Close Route A with a
written no-go.

---

## 6. Specific points to check

Description: Possible errors and gaps, cheapest first.

| # | Where | Point | How to settle it |
|---|---|---|---|
| P1 | `emergent_metric.md`, Eq 73.0f | (GM/c^2)(m_cond c/hbar)(1/r) has units of 1/m, but a phase has no units | Unit check |
| P2 | `emergent_metric.md`, Eqs 73.0c, 73.0f, 73.4 | v is the gradient of phi, so phi ~ 1/r gives v ~ 1/r^2. The metric uses v ~ 1/sqrt(r). Both cannot hold | One derivative |
| P3 | Same, Eq 73.4 | Constant density with v ~ 1/sqrt(r) does not conserve fluid: div v = -(3/2) sqrt(2GM) r^(-3/2) | One divergence |
| P4 | `ppn_tan.md`, section 2.3 | Three metric choices are listed and the one that gives gamma = 1 is kept. That is a selection, not a derivation | Task 83g |
| P5 | Same | Light with index n = 1/alpha = 1 + U bends by 0.875 arcsec, half the measured value. Using n^2 in space and alpha^2 in time gives light an index of n^2, not n | Compute light speed dr/dt from the full metric |
| P6 | `falsifiable_predictions.md`, 1 | The gap comes from g, but Part 153 has g = 0 outside matter. A scalar wave in empty space would then have no gap | State where g is nonzero |
| P7 | Same, 5 | The file says about -0.92 today, while Part 117 says w = -1 today. PDTP also forbids w below -1, which DESI-based fits tend to prefer | Choose one value; describe the tension |
| P8 | Same, 7 | The table gives about 2e-6 eV (laboratory) and 106 eV (Earth) for the same potential. T83 lists 22.4 GeV | Recompute with one formula |
| P9 | Same, 8 | Seeing no long-range force in the shell would "confirm" PDTP, but General Relativity predicts that too. The potentials of the Earth, Sun and galaxy also exceed the shell's own | Rewrite as "excludes a chameleon", not "confirms PDTP" |
| P10 | Same, 12 | sigma depends on the square of the chosen QCD scale. A scale near 200 MeV gives 0.173; 250 MeV would give about 0.27 | Show the result for the allowed range of the scale |

P2 in full `[DERIVED, NOT VERIFIED]`:

```
phi ~ 1/r            ->  v = (hbar/m) dphi/dr  ~  1/r^2
v = -sqrt(2GM/r)     ->  phi = -(2m/hbar) sqrt(2GM r) + const                (R.9)
```

$$
v = \frac{\hbar}{m}\frac{d\phi}{dr} = -\sqrt{\frac{2GM}{r}}
\quad\Longrightarrow\quad
\phi = -\frac{2m}{\hbar}\sqrt{2GMr} + \text{const}
$$

* This phi grows as the square root of r. It does not solve the empty-space equation nabla^2 phi = 0.
* **Consequence:** the Schwarzschild match in Part 73 would not come from the PDTP field equation. Its own section 11.2
  already lists the velocity as assumed.

---

## 7. Pass or fail gates

Description: Write these down before the next attempt. A candidate must pass each one **without** the answer being put
in. Stop at the first failure.

| Gate | Requirement | Why it comes here |
|---|---|---|
| G1 | A body at rest has a far field proportional to its mass | Without it there is no gravity |
| G2 | All materials fall alike, to about 1 part in 10^15 (MICROSCOPE) | Rules out charge that depends on particle type |
| G3 | Light bends by the full amount: gamma = 1 within about 2e-5 (Cassini) | Rules out scalar-only gravity |
| G4 | Two tensor wave polarisations at the speed of light, no large scalar wave | LIGO and pulsars |
| G5 | Orbital decay of the double pulsar within its measured error | Section 3 |
| G6 | At least one number that was not an input and differs from General Relativity | Only this can support PDTP |

* **Stop rule:** if two planned attempts at Route B fail at G1 to G3, record a no-go for gravity and continue with
  Route C.
* **Score for G6:** count the independent inputs and the independent outputs. A result supports PDTP only if there are
  more outputs than inputs.

---

## 8. Making the checks stronger

Description: The two-phase system scored 16/16, and later audits still found errors in its results. The checks need to
be harder to pass.

* **M1. Test the tests.** Put a known error into a derivation on purpose (a sign, a factor of 2, a wrong inertia) and
  run the Sudoku check. Record how many errors it catches. Software testers call this mutation testing.
    * The old Jeans slip (2 sqrt(2) g instead of sqrt(3) g) is a ready-made first case.
* **M2. Derive blind.** Give a fresh session only the Lagrangian and the question, never the expected answer. Compare
  afterwards. Use a different AI or a person where possible.
* **M3. Mark dependent checks.** Ten equations that are the same relation rearranged count as one check. Add an
  "independent of" column to every scorecard.
* **M4. Tag inputs.** Add `[INPUT]` for any General Relativity or measured result placed into a derivation. "Matches
  Schwarzschild" and "derives Schwarzschild" should never look alike.
* **M5. Ask a physicist one narrow question at a time.** The best first one is: "Is the zero-source result in Eq 153.12
  correct?" The second is: "Does the Weinberg-Witten theorem apply to this Lagrangian?"
* **M6. Borrow from Fusion:** one script that searches the documents for withdrawn equations and fails if any appear
  without a correction note.

---

## 9. Proposed tasks

Description: Suggested numbers follow T90. Each needs its own plan and approval.

| Task | What | Route | Size |
|---|---|---|---|
| T91 | Check P1, P2, P3 and P5 in SymPy | B | Small |
| T92 | Verify section 4, then use it to close 83i or show it is wrong | A | Small |
| T93 | Weinberg-Witten: does it apply to Part 37? If yes, which way around it? | B | Medium |
| T94 | Finish 83g as a yes/no answer: is gamma = 1 derived anywhere without being chosen? | B | Medium |
| T95 | Map PDTP to two-component condensates and compare with Son and Stephanov | C | Medium |
| T96 | Mutation test of the Sudoku checks (M1) | Method | Medium |

* **Order:** T91, T92, T94, T93, then T95. T96 can run at any time.
* **Pause T85 to T90** until T91 to T94 are answered. They build on parts that may change.

---

## 10. Documents to correct now

Description: These do not need new physics.

* **`CLAUDE.md`** is loaded in every session and still shows withdrawn results. Do not wait for 83h. At least add a note
  at the top:
    * Jeans eigenvalue is sqrt(3) g, not 2 sqrt(2) g.
    * The biharmonic equation is nabla^4 phi_+ - g^2 phi_+ = -g^2 psi, with no 1/r regime.
    * The phi_- mass is m^2 = g Phi, not 2 g Phi.
    * The 8 modes are spin 0, not gluons. kappa_GL = sqrt(2) is withdrawn. The Z_3 vortices are conditional.
    * Newton's 3rd law reads psi_ddot = -2 phi_+_ddot everywhere.
* **`SUMMARY.md` and `README.md`** stop at Part 76. The summary still claims 16/16, flux tubes and gluons.
* **`pdtp_findings_summary.md`** lists Newton's 1/r potential and gamma = 1 as "EXACT" and "mathematically proven".
  Part 153 and task 83g say otherwise.
* **Separate the vehicle and UAP material** from the physics, in its own folder or repository. A physicist who opens the
  README meets it before any equation.

---

## 11. Limits of this review

Description: What was and was not done.

* **Read:** the methodology files, `CLAUDE.md`, the coding standards, the predictions, the Newtonian audit, and parts of
  the metric, PPN, pulsar and SU(3) documents.
* **Not read in full:** most research documents, the old TODO files and all scripts.
* **Not run:** any script or SymPy check.
* **Not found does not mean absent.** Searches covered Markdown files only.
* **This is not peer review.** An AI's agreement or disagreement is not evidence, as `Methodology_Human_AI.md` says.

---

## 12. References

* Weinberg-Witten theorem:
  [Wikipedia](https://en.wikipedia.org/wiki/Weinberg%E2%80%93Witten_theorem)
* Jenkins, A. (2009), "Constraints on emergent gravity":
  [arXiv:0904.0453](https://arxiv.org/abs/0904.0453)
* Son, D. T. and Stephanov, M. A. (2002), "Domain walls of relative phase in two-component Bose-Einstein condensates",
  Phys. Rev. A 65, 063621: [arXiv:cond-mat/0103451](https://arxiv.org/abs/cond-mat/0103451)
* Touboul, P. et al. (2022), "MICROSCOPE mission: final results of the test of the Equivalence Principle",
  Phys. Rev. Lett. 129, 121102: [arXiv:2209.15487](https://arxiv.org/abs/2209.15487)
* Lodha, K. et al. (2025), "Extended Dark Energy analysis using DESI DR2 BAO measurements":
  [arXiv:2503.14743](https://arxiv.org/abs/2503.14743)
* The Cassini value is the one already cited in `ppn_tan.md`.

---

## Appendix — Verification by Claude Code (CLAUDE OPUS 5.5, 2026-12-25)

Added when this file was saved into the repo. The review above is unchanged. Each point was checked independently
(SymPy and text checks), following the review's own instruction to try to prove it wrong first. The review was
written at commit `f79d8b9`, before Part 161 (T83g, commit `6bab12b`), so some points were already settled there.

| Point | Check | Result |
|---|---|---|
| §3 one symmetry, two results | `double_pulsar_resolution.md` §3.3 uses the same shift symmetry as Eq 153.12; its Eq 3.1 adds L_gravity(e, ω) separately | **Confirmed.** New finding, not in the T83 docs |
| §4 torque term (R.2–R.8) | SymPy: ω·ψ̇ drops out of the equations; static field equations match (residual 0); far field T/(4πr), flux T; T = 2√(πG)·m = √(4πG)·m | **Confirmed.** Newton returns with G and mass inserted by hand |
| Weinberg–Witten not considered | repo-wide search: no mention | **Confirmed** |
| P1 phase with units (Eq 73.0f) | (GM/c²)(m c/ℏ)(1/r) has units 1/m | **Confirmed** |
| P2–P5 river profile, divergence, selection, light index | SymPy | **Confirmed; already settled in Part 161** |
| P6 breathing-mode gap needs g ≠ 0 | Prediction 1 takes ω_gap from g; Part 153 has g = 0 outside matter | **Confirmed** |
| P7 w₀ ≈ −0.92 vs "w = −1 today" | Part 117's "w = −1 today" refers to the early-dark-energy quartic term only. Part 119's w = −1 + 2ε ≈ −0.9 is consistent with w₀ ≈ −0.92. The DESI phantom-side tension is real (TODO_05 T53) | **Partly wrong:** a clarifying note, not a contradiction |
| P8 Prediction 7 table | still lists 106 eV (Earth) and inconsistent rows; Part 157 gives 22.4 GeV | **Confirmed** |
| P9 hollow shell "confirms PDTP" | GR also predicts no long-range force inside a shell | **Confirmed** |
| P10 σ vs QCD scale | 0.173 × (250/200)² = 0.27 GeV² | **Confirmed** |
| §10 stale documents | SUMMARY.md last updated March (Parts ≤ 76), claims 16/16; `pdtp_findings_summary.md` lists "Newtonian 1/r: EXACT" and "PPN γ = 1: EXACT/VERIFIED"; README leads with vehicle/UAP material | **Confirmed.** Also showed that Part 161's tagging pass missed the findings summary |
| §9 T94 (finish 83g) | Part 161 answers it: γ = 1 is not derived anywhere | **Already done** |

Tasks filed from this review: TODO_04 **T91–T96** (with the adjustments above). Actions taken are recorded in each task's
entry.

