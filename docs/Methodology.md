# Methodology — How We Work

**Companion documents:** this file is PDTP's own condensed, practical checklist.
For the general, citable methodology several sections here draw from, see
`Methodology_Math.md` (Pólya, proof techniques, Lakatos) and
`Methodology_Science.md` (falsifiability, paradigms, model-building). Added
2026-07-11 to ground this checklist's techniques in their real sources rather
than leaving them uncited. See also `Methodology_Human_AI.md` — a different kind
of companion doc, cataloging the human and AI failure modes (bias, institutional
self-interest, AI hallucination/sycophancy) that can distort *evaluation* of a
result independent of whether it's actually correct. Read its caveat before
using it to explain away a rejected result. See also `Methodology_Teaching.md`
(added 2026-08-25) — a fifth companion, different in kind again: a leveled
curriculum (no science background through university research-methods level)
for teaching this project's *process* to students, using PDTP episodes as
worked examples. Built so the methodology stays useful to teach even if
PDTP's physics claims themselves are eventually shown to be wrong.

## What Methodology Are We Using?

### The Sudoku Consistency Check

The core internal tool is the **Sudoku consistency check**: take a new candidate
value or equation, substitute it into 10+ known established equations, and score
each result as a ratio. Ratios within 1% = MATCH; anything else = contradiction.

This is not a custom invention — it is standard scientific practice under several
names:

- **Overdetermined system testing** — more equations than unknowns, so consistency
  across all of them is a strong signal the candidate is right
- **Proof by contradiction** — if the candidate is wrong, contradictions appear;
  find them and they tell you *where* the assumption breaks, not just *that* it does
- **Regression residuals** — how wrong is the model across many independent tests?

The "Sudoku" framing is our label for the methodology. The logic is universal.

**Reference implementation:** `simulations/sudoku_consistency_check.py`

---

### Historical Parallels

These are examples of scientists using the same core strategies we use.
Each one is a template for a class of problem-solving move. For the general
scientific-method framework these examples illustrate (falsifiability, paradigm
shifts, model-building), see `Methodology_Science.md`.

#### Maxwell's Displacement Current — Scaffolding That Became Real

Maxwell noticed Ampere's law violated charge conservation inside a capacitor.
He added a term `∂E/∂t` to *fix the mathematical inconsistency*, not because he
observed it. That term predicted radio waves — confirmed 20 years later by Hertz.

**The move:** Introduce a new term demanded by internal consistency. Treat it as
real and derive its consequences. Let experiment confirm or deny it.

**PDTP parallel:** The `+cos(ψ−φ)` coupling was chosen because it gives stable
phase-locking (the pendulum test), not observed directly. The breathing mode
prediction follows from it — testable later.

---

#### Dirac's Equation — Forced Consequences

Dirac demanded his equation be both relativistic AND quantum mechanical. The math
forced him to accept negative-energy solutions he did not want — which turned out
to be antiparticles, discovered two years later.

**The move:** Apply multiple simultaneous constraints. Accept what the math gives
you, even if it is unexpected. The surprise is the prediction.

**PDTP parallel:** The SU(3) extension was the natural generalisation of U(1).
Z₃ vortices (quarks) and 8 gluons fell out of the algebra automatically — not
assumed, derived from symmetry. *(Caveat, Part 158 / T83e: the Z₃ vortices turned
out NOT to be supported by the Lagrangian as written. Its coupling breaks the Z₃
center, so the target space is SU(3), which has no protected vortices. Accepting
"what the math gives you" still requires checking that the math gives it. See
`research/su3_z3_target_audit.md`. Likewise the "8 gluons" turned out to be 8
spin-0 modes, not spin-1 gluons (Part 160 / T83f, `research/su3_wording_audit.md`).)*

---

#### Einstein's Equivalence Principle — Postulate and Derive

Not derived — *postulated* as a guiding constraint: inertial mass equals
gravitational mass. Used to derive everything else. Chosen because it was the
simplest assumption consistent with known facts.

**The move:** When you cannot derive something from first principles, postulate it
clearly, mark it as a postulate, and see how far it carries you.

**PDTP parallel:** The phase-locking hypothesis is our equivalence principle.
Gravity is emergent phase coherence between matter-waves and spacetime-waves.
We are deriving consequences, not proving it from scratch.

---

#### Landau's Order Parameter — Symmetry Before Microscopy

Landau said: near a phase transition there must be some field φ that is zero in
one phase and nonzero in another. He did not know what φ was physically. He used
symmetry to constrain its form. Ginzburg-Landau theory came first; the BCS
microscopic explanation came 10 years later.

**The move:** Write down the most general field consistent with the symmetry of
the problem. The microscopic origin can come later. The macroscopic structure
is already predictive.

**PDTP parallel:** Our φ (spacetime condensate phase) is a Landau order parameter
for gravitational phase-locking. We do not yet know the "atoms" of the condensate.

---

#### Wilson's Lattice QCD — Scaffolding as Numerical Tool

Wilson could not solve QCD analytically in the strong-coupling regime. He put
spacetime on a discrete lattice and computed numerically. The lattice is not
physical — it is scaffolding that lets you extract real numbers (string tension,
hadron masses) which then match experiment.

**The move:** When the continuum theory is intractable, discretise it, compute,
and then take the continuum limit. The scaffold comes down; the result remains.

**PDTP parallel:** Exactly what Parts 38–41 are doing with `su3_lattice.py`.
The lattice is the tool, not the theory.

---

### Where PDTP Sits on the Methodology Spectrum

| Stage | Description | PDTP status |
|---|---|---|
| Analogy | Map new phenomenon to known one | Done (wave optics, BEC, QCD) |
| Lagrangian | Write down symmetry-constrained action | Done (U(1), SU(3)) |
| Consistency | Sudoku check — no internal contradictions | Ongoing |
| Prediction | Derive falsifiable, testable numbers | Done (6 predictions) |
| Scaffolding becomes real | Predicted phenomena observed | Not yet — needs experiment |

We are in the middle phase — the same place Maxwell was when he had the equations
but had not yet seen radio waves.

---

### SymPy Symbolic Verification

To prevent analytical errors (wrong signs, missing factors, incorrect EOS results),
all **PDTP Original** analytical results are verified using `simulations/solver/sympy_checks.py`.

**What SymPy can verify (use it for these):**
- Algebraic identities: `check_equal(expr1, expr2)`
- Shift/symmetry claims: `check_shift_symmetry(expr, subs_list)`
- Euler-Lagrange derivations: `euler_lagrange_1d(L, phi, phi_dot)`
- Stress-energy components: `hamiltonian_density(L, phi_dot)`, `pressure_uniform(L)`
- Equation of state: `check_eos(rho, p, w_expected)`
- Sign claims: `check_sign(expr, expected_positive)`
- Trace identities: `verify_trace_identity()`

**What SymPy cannot verify (document why instead):**
- Numerical lattice results (Parts 38–41) — numerical, not symbolic
- Full 4D field theory with gravity — EL in curved space requires manual derivation
- Non-algebraic claims (e.g., "the Landau pole is at 10^431") — use numerical checks

**Rule:** Every PDTP Original equation must have either a `sympy_checks` call verifying
it, or an explicit note in the code/doc explaining why SymPy verification is inapplicable.

**Example usage in a phase module:**
```python
from sympy_checks import check_equal, verify_pdtp_shift_symmetry
import sympy as sp

phi, psi, g, delta = sp.symbols('phi psi g delta', real=True)
ok, msg = verify_pdtp_shift_symmetry()  # checks U(1) shift invariance
ok2, msg2 = check_equal(sp.cos(psi-phi), sp.cos(phi-psi), label="cos is even")
```

**Historical note:** This is the same methodology as Wilson's lattice scaffolding —
using a computational tool (here: SymPy) to verify results that are hard to check by hand.

---

---

## Problem-Solving Checklist

A generic checklist to work through when stuck on a hard problem.
Not every item applies to every problem — treat it as a menu, not a procedure.
Check off what you have tried. Untried items are where the answer may be hiding.

---

### 1. Reframe the Problem

- [ ] **Change the field or lens** — how would a condensed matter physicist see this?
  A topologist? An engineer? An information theorist?
- [ ] **What-if scenario** — swap one assumption and re-derive. What changes?
- [ ] **Invert the problem** — solve for what you do *not* want, then negate it
- [ ] **Zoom in** — strip to the simplest non-trivial toy model (1D, 2-particle, etc.)
- [ ] **Zoom out** — does the problem look different at a larger scale or longer time?
- [ ] **Rename everything** — give variables neutral names to remove preconceptions
  about what they "should" be
- [ ] **State the problem in one sentence** — if you cannot, the problem is not
  yet well-defined

---

### 2. Introduce Something New (Maxwell-Style Scaffolding)

- [ ] **Add a new term to the equation** — what term, if added, would make the
  inconsistency disappear? Is it physical? Can it be tested?
- [ ] **Add a new variable** — what hidden quantity, if it exists, would close the gap?
- [ ] **Add a constraint** — demand self-consistency, conservation, or symmetry,
  and see what it forces
- [ ] **Change the symmetry group** — if U(1) is stuck, try SU(2) or SU(3).
  If ℝ is stuck, try a compact space. Generalise the symmetry.
- [ ] **Postulate and derive** — if derivation fails, state it as a postulate,
  mark it clearly, and derive consequences. Let the consequences be tested.
- [ ] **Introduce a scale** — does the problem have a natural length, time, or
  energy scale you have not used? What sets it?
- [ ] **Introduce an order parameter** — is there a field that is zero in one
  regime and nonzero in another? What symmetry does it break?

---

### 3. Consistency Checks

- [ ] **Sudoku check** — substitute the candidate into 10+ known equations.
  Score ratios. Contradictions tell you where the assumption breaks.
- [ ] **Limiting cases** — does the result reduce to known physics in the
  appropriate limits? (weak field, low energy, large N, etc.)
- [ ] **Dimensional analysis** — check every term has the right units.
  If not, a factor is missing.
- [ ] **Sign and direction conventions** — verify signs by checking a known
  stable solution (the pendulum test: does the equilibrium attract or repel?)
- [ ] **Overcounting check** — are you counting the same thing twice under
  different names?
- [ ] **Circular reasoning check** — trace every input back to its source.
  Does G appear on both sides? Does the result depend on what it is trying to prove?
- [ ] **Order-of-magnitude check** — is the number in the right ballpark?
  If off by more than 10×, a fundamental assumption is wrong.
- [ ] **Reverse scan** — instead of guessing the input and checking the output,
  scan all possible inputs in a range and find which ones produce the desired
  output. This inverts the usual forward calculation. Especially useful when:
  (a) the forward path is blocked by circularity or underdetermination,
  (b) there are too many candidate inputs to guess,
  (c) you want to discover which physical field content produces a specific number.
  Example (Part 83): instead of guessing which fields give N_eff = 6π, scan
  N_eff from 10 to 34 and find which values give G_ind/G ≈ 1.
- [ ] **Concordance scan (global fit)** — the multi-output version of the reverse
  scan. Sweep ONE unknown (e.g. a frequency) over its whole plausible range and
  plot every prediction that depends on it as log(predicted/measured). A
  prediction works where its curve crosses zero; **concordance** = several
  *independent* curves crossing at the same value. Rules: (a) **freeze the list
  of predictions before running** (look-elsewhere effect); (b) include a
  **built-in duplicate** as a control (it always "matches", which shows what a
  fake coincidence looks like); (c) compute the **chance** of an accidental
  match (null test). Worked example: T88, `docs/research/concordance_scan.md`
  (PDTP's single knob: G pins Planck, QCD is 19.5 decades away, Hubble 58.9;
  chance 3-way match in 70 decades = 6×10⁻⁴). Textbook analogue: ΛCDM, where
  6 parameters fit CMB + BAO + supernovae together.
- [ ] **Integer vs irrational check** — when a result is non-integer (like 6π
  or √2), ask: is the non-integer value meaningful or a sign of missing structure?
  Physics constants like π, φ (golden ratio), √2, e often appear in wave/phase
  systems and geometric factors. Do not force integer answers when the mathematics
  naturally produces irrational ones. Conversely, if the theory predicts an
  irrational count where physics expects an integer (like particle species),
  that tension is itself a finding.
- [ ] **Bounds/invariant check** — test a new formula like a unit-test
  assertion across its *entire* domain, not just at one reference point.
  Does it stay positive where physics demands positivity? Does it respect
  c as a speed limit everywhere, not only at the value you happened to plug
  in? Does a probability stay ≤ 1 across the whole parameter range? The
  Sudoku check (above) verifies point values against known equations; this
  checks the *shape* of the result — its behavior at the edges of its
  domain, not just at one measured point. Borrowed from software testing:
  a Sudoku check is one test case; a bounds check is the boundary-value and
  invariant tests a real test suite would also run.

---

### 4. Use Analogies

- [ ] **Find the analogue in another field** — what well-understood system
  behaves the same way? (superconductor, rip current, optical polariser, etc.)
- [ ] **Map phenomena to a catalog** — list all known phenomena in the analogous
  system and check which ones have PDTP counterparts
- [ ] **Use the analogy to predict** — what does the analogous system predict
  that you have not yet derived? Derive it.
- [ ] **Check where the analogy breaks** — every analogy fails somewhere.
  Finding where it breaks is itself a result.

---

### 5. Handle Negative Results Properly

*See `Methodology_Human_AI.md` for why a documented negative result (exactly
where and how it failed) resists casual dismissal in a way a spoken "that's
wrong" does not — and for the human/AI failure modes that can distort evaluation
of a result independent of whether it's actually correct.*

- [ ] **Document what fails, not just that it fails** — record the exact
  contradiction and what assumption it traces back to
- [ ] **Find the correction factor** — if all tests fail by the same ratio,
  that ratio is the clue (see: hierarchy problem as G correction factor)
- [ ] **Find the sub-group** — which subset of tests fails? What physical
  assumption do they share? That assumption is wrong.
- [ ] **Declare exhaustion explicitly** — state "all perturbative paths tried,
  moving to non-perturbative" rather than circling back
- [ ] **Reframe the negative result as a positive finding** — "we cannot derive
  G algebraically" = "G is to PDTP as Λ is to GR — a free parameter"

---

### 6. Mathematical Strategies

*See `Methodology_Math.md` for the fuller, general-purpose form of these
techniques (Pólya's four-phase framework, the full proof-technique catalog,
Lakatos on how negative results refine a theorem rather than just killing it).*

- [ ] **Work backwards** — assume the desired result and derive what inputs
  it requires. Are those inputs physically reasonable?
- [ ] **Proof by contradiction** — assume the opposite of what you want to prove.
  Derive a contradiction. Conclude the original claim.
- [ ] **Find invariants** — what quantity is conserved or unchanged under the
  relevant transformation? Build around it.
- [ ] **Change coordinates or basis** — the problem may be trivial in a different
  frame (momentum space, eigenbasis, polar coordinates, etc.)
- [ ] **Symmetry argument** — what is the most general expression consistent
  with all the symmetries? Write that down first.
- [ ] **Topological argument** — is the result protected by topology (winding
  number, Chern class, index)? If so, it is exact and perturbation-independent.
- [ ] **Perturbation theory** — if the exact answer is inaccessible, expand in
  a small parameter. Check at each order.
- [ ] **Dimensional transmutation** — can a dimensionless coupling generate
  a mass scale non-perturbatively? (Coleman-Weinberg mechanism)

---

### 7. When Completely Stuck

- [ ] **List every assumption and question each one** — which assumptions have
  you verified? Which are inherited from elsewhere without checking?
- [ ] **Ask: what would have to be true for this to work?** — then check
  whether that thing is true
- [ ] **Ask: what would falsify this?** — if nothing would falsify it, the
  claim is not physics, it is philosophy (Popper's falsifiability criterion —
  see `Methodology_Science.md` Section 2)
- [ ] **Look for the free parameter** — every framework has something it cannot
  fix internally. Identify it explicitly rather than hiding it.
- [ ] **Change the question** — sometimes the question is malformed.
  "What is K?" may be unanswerable; "what does K predict?" may not be.
- [ ] **Find the simplest system that has the same problem** — solve that first.
- [ ] **Sleep on it / return with fresh eyes** — not a joke. Pattern recognition
  works differently after a break.

---

### 8. Free Parameters and Negative Results

- [ ] **Expand** — replace the free parameter with a deeper equation or independent
  Lagrangian that computes it without using PDTP/GR/QED as input. Example: if G
  cannot be derived from PDTP, find a separate theory that predicts m_cond.
- [ ] **Contract** — derive the value from topology or symmetry already present
  in the framework. Example: vortex winding number n = m_cond/m (Part 33).
- [ ] **Reframe** — if both expand and contract fail, document that the parameter
  points to physics deeper than PDTP/GR/QED. The failure IS the finding.
  Example: G is to PDTP as Lambda is to GR — a free parameter (Part 35).
- [ ] **Re-examine negatives with new findings** — when significant new results
  accumulate (new symmetry group, new field, new derivation), revisit all previous
  negative results. The path that failed under U(1) may succeed under SU(3).
  Example: dimensional transmutation was IR-free for U(1) cosine; SU(3) has
  asymptotic freedom — does PDTP's SU(3) Lagrangian inherit it?
- [ ] **Two-phase extension** — if a single-term Lagrangian is stuck, add an
  opposing term (+cos and -cos) to probe boundary/surface physics. The new mode
  (phi_-) may resolve gaps the single-phase model cannot. Example: Parts 61-63.
- [ ] **Emergent quantity** — instead of postulating a higher-level object (metric,
  tetrad), derive it as a composite of lower-level fields. Example: g_mu_nu =
  Tr(dU^dag dU) from SU(3) field (Part 75) — metric emerges, not assumed.
- [ ] **Independent Lagrangian** — write a separate action principle specifically
  to determine the free parameter. This Lagrangian must be self-contained (no
  PDTP/GR/QED coupling constants as input). If it exists, it constrains the
  parameter from outside the framework.
- [ ] **Bound before you constrain** — if Expand, Contract, and Reframe all
  fail to pin an exact value, ask a weaker question first: can the parameter
  at least be *bounded* (an upper and/or lower limit), even if not fixed? A
  proven bound is real progress even when an exact value is not derivable —
  and establishing that *no* internal bound is possible is itself a result
  (a no-go theorem), not a non-result. Distinguish the three outcomes
  explicitly: **unconstrained** (proven — no internal principle can bound it
  at all; Part 115's scale-invariance no-go theorem for m_cond is the worked
  example — every ratio under the bridge G = ħc/m_cond² is m_cond-independent,
  so no extremum principle can select a value), **bounded** (a ceiling or
  floor is derived, but the exact value within that range stays open; Part
  124's m_cond ≤ m_P·O(1) from Hawking-evaporation dynamics, using
  externally-fixed G to legally escape the no-go, is the worked example),
  and **constrained** (an exact value is pinned — the goal, when reachable).
  A bound is not a downgrade from a full derivation; it is frequently the
  most rigorous result actually available, and it narrows what any future
  exact derivation would have to reproduce.

---

### 9. Visualise It — Make a Graph

*Added 2026-11-07 at the user's request, after the T88 concordance graph showed
at a glance what several tables had not. See `Methodology_Science.md` §7 and
`Methodology_Math.md` §3 for the general, citable background.*

A graph is not decoration. It is a check. Two data sets can share the same
averages and correlation yet look completely different when plotted
(Anscombe's quartet, 1973), and a picture shows *shape* (crossings, kinks,
plateaus, bands) that a single number hides.

- [ ] **Plot whenever a result depends on a parameter.** Any scan, any
  "for which value does this work?" question, any dispersion relation, any
  quantity spanning many orders of magnitude (use log axes).
- [ ] **Decide what the graph should show *before* computing it.** State the
  axes, the curves, and what a "success" would look like. This is the visual
  form of freezing the prediction list.
- [ ] **Plot the residual, not just the value.** Plot log(predicted/measured)
  (or predicted − measured), so "correct" is a horizontal zero line and every
  miss is visible at the same scale.
- [ ] **Add controls to the same plot:** a known-correct curve (should cross
  zero where expected), a built-in duplicate (shows a fake match), and any
  experimental exclusion region (shading).
- [ ] **Look at the picture yourself before interpreting it,** and describe what
  is actually visible, not what was expected.

**How to read common graph shapes (meanings):**

| What you see | What it means | PDTP example |
|---|---|---|
| A **straight line on a log–log plot** | A **power law**, prediction ∝ xⁿ; the **slope is the exponent n** | T88: G ∝ ω⁻² (slope −2), QCD σ ∝ ω² (slope +2) |
| A curve **crossing the zero line** (residual plot) | The prediction **matches** at that parameter value | T88: G crosses at the Planck frequency |
| Several *independent* curves crossing at **one point** | **Concordance**: one value explains several things (strong evidence if the chance is small) | none yet in PDTP |
| Two curves crossing at **exactly** the same point | Check whether one is **built from the other**: a disguised duplicate is not new evidence | T88: dark-energy scale = copy of G |
| A **flat line** | The output **does not depend** on the parameter, so it cannot test it (it matches everywhere or nowhere) | T88: Λ (Part 115 scale-invariance no-go) |
| **Parallel lines** | Same dependence, different offsets; they never agree at any single value | — |
| A **kink, turnover or plateau** | A **change of regime** (new physics takes over, an approximation fails, saturation) | — |
| **Shaded band** | **Excluded region** from an experiment, or an uncertainty range | T88: Eöt-Wash sub-mm gravity limit |
| Growth rate vs wavenumber **peaking at a finite k** | A **preferred pattern size** (Turing-type instability) | T87: none in plain PDTP |
| Growth rate **largest at k → 0** | **Long-wave** instability (clumping at the biggest scales, no regular spacing) | Part 154 two-phase Jeans |
| **Scatter of residuals with a trend** | A **systematic** error or missing term, not random noise | — |

**PDTP production rules for graphs:**
- [ ] Generated by the script (`compute_plot()`-style function, data only, no
  interpretation in code); saved as PNG in `assets/images/`.
- [ ] Embedded in the `.md` with the **raw GitHub URL** (CLAUDE.md Image Rules),
  verified to return HTTP 200 *after* the push.
- [ ] Interpretation, including what the visual revealed, goes in the `.md`
  doc, in plain English, as with every other result.
- [ ] Axis labels carry units, and log axes are stated as log₁₀.

---

## Quick Reference Summary

| Strategy | One-line description | Historical example |
|---|---|---|
| Scaffolding term | Add a term to fix inconsistency; test it | Maxwell displacement current |
| Forced consequence | Apply constraints; accept surprising outputs | Dirac antiparticles |
| Postulate + derive | State clearly; derive all consequences | Einstein equivalence principle |
| Order parameter | Write general field from symmetry; fill in microscopy later | Landau GL theory |
| Numerical scaffold | Discretise; compute; take continuum limit | Wilson lattice QCD |
| Sudoku check | Substitute into 10+ equations; score ratios | PDTP internal tool |
| Analogy catalog | Map all phenomena from analogous field | PDTP wave catalog (Part 28c) |
| Negative = finding | Failure pinpoints the broken assumption | Part 29 circularity |
| Symmetry generalise | U(1) → SU(3); allow the algebra to speak | Part 37 SU(3) extension |
| Topological derivation | Winding number fixes what algebra cannot | Part 33 vortex winding |
| Expand free param | Find independent equation/Lagrangian for the value | Lambda problem in GR |
| Contract free param | Derive from topology/symmetry within framework | Part 33 n = m_cond/m |
| Reframe free param | Document as deeper physics; failure IS the finding | Part 35 m_cond = free |
| Re-examine negatives | Revisit old failures after new symmetry/fields found | D1-D4 in TODO_03 |
| Two-phase extension | Add opposing +cos/-cos term; probe boundary physics | Parts 61-63 phi_- |
| Emergent quantity | Derive metric/tetrad as composite of lower fields | Part 75 g_mu_nu from SU(3) |
| Bounds/invariant check | Test a result across its whole domain, not one point | Software test-suite boundary testing |
| Bound before constrain | Derive upper/lower limits when an exact value resists derivation | Part 115 no-go + Part 124 ceiling (m_cond) |
| Concordance scan | Sweep one knob; look for independent predictions agreeing at one value | ΛCDM global fit; T88 |
| Visualise it | Plot residuals vs parameter; read slopes, crossings, flat lines, bands | Anscombe's quartet; T88 graph |
