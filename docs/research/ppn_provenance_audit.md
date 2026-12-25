# PPN γ = 1 Provenance Audit (Part 161)

**TODO:** TODO_04.md T83, sub-task **83g**. Worked by **CLAUDE OPUS 5.5**
(`claude-opus-5-5`), 2026-11-30.
**Script:** `simulations/solver/t83g_ppn_provenance.py`
**Log:** `simulations/solver/outputs/t83g_ppn_provenance_<timestamp>.txt`
**Scorecard:** 7 matches, 4 contradictions out of 11. The contradictions are
the three failed routes plus the gap.
**Status:** **γ = 1 is ASSUMED in PDTP, not derived** (user-approved plan,
2026-11-30). Three routes were audited:
1. **Part 3** (one density factor, κ = −2): actually gives **γ = −1** (sign
   error; conformally flat = Nordström gravity, no light bending). Its §2.11
   "derivation" of κ = −2 is circular.
2. **Part 73** (river model = Painlevé–Gullstrand Schwarzschild): a correct
   GR identity, but the inflow v = √(2GM/r) is **imported**. It is not a
   solution of PDTP's own vacuum equation, whose flow falls as 1/r².
3. **Part 112** (optical metric): γ is fixed by the **choice** of spatial
   metric (flat → 0, acoustic → ½, optical → 1). The Lagrangian does not choose.

The correct statement is T24's: **scalar PDTP does not give γ = 1.** So the full
1.75″ light bending and the Shapiro delay are not yet derived. That is a
**Goal-1 gap**. Three ways to supply the missing ingredient are kept open as
**TODO_04 83k**.

---

## Plain-English Summary

**What γ is.** Gravity curves both *time* (clocks run slower near a mass) and
*space* (rulers stretch). γ is the ratio. Light feels both, so γ sets how much
light bends: γ = 1 gives Einstein's 1.75″ at the Sun's edge (confirmed 1919, and
to 1 part in 40,000 by Cassini in 2003). A theory that curves only time gets
γ = 0, half the bending. One that changes both by the same factor in the
"wrong" way gets γ = −1, no bending at all.

**What the audit found.** PDTP's documents claimed γ = 1 three times, by three
different routes. None of them derives it from PDTP's own equations:

- **Part 3** scaled time and space by the *same* factor. That always gives
  γ = −1, so this route was a sign mistake.
- **Part 73** used a beautiful real fact: a black hole looks like space flowing
  inward like a river at escape speed. But it *borrowed* that flow speed from
  general relativity. PDTP's own equation makes a flow that dies off much
  faster, too weak to matter at this order.
- **Part 112** picked the spatial geometry that gives γ = 1. Equally reasonable
  picks give ½ or 0. The theory doesn't decide.

**Why it matters.** Light bending is one of the three classic tests of gravity.
PDTP was counting it as reproduced. Honestly, it is *assumed*: PDTP is
consistent with γ = 1 only if something not yet in the theory provides the
spatial curvature. That something might be a tensor field (Part 12's tetrad,
done properly), a vector field (as TeVeS needed, T75), or matter "absorbing"
condensate (what the river picture literally requires). All three stay open.

---

## 1. Setup [ASSUMED]

PPN weak-field metric (Will 2014):

```
g00 = -(1 - 2U),   g_ij = (1 + 2 gamma U) delta_ij,   U = GM/(r c^2)         (161.1)
```

$$
g_{00} = -(1-2U),\qquad g_{ij} = (1+2\gamma U)\,\delta_{ij}
$$

Light deflection at impact parameter b: θ = (1 + γ)/2 · 4GM/(bc²);
γ = 1 → 1.7505″ at the solar limb. Cassini: |γ − 1| < 2.3 × 10⁻⁵.

**Source:** [Parameterized post-Newtonian formalism — Wikipedia](https://en.wikipedia.org/wiki/Parameterized_post-Newtonian_formalism);
Bertotti, Iess & Tortora (2003), *Nature* 425, 374.

---

## 2. Route 1 — Part 3 (one density factor) [NEGATIVE]

Part 3 §2.6 multiplies both components by ρ/ρ₀ = 1 + κU and fixes κ from g₀₀:

```
Step 1: g00 = -(1 + kappa U) = -(1 - 2U)   =>   kappa = -2
Step 2: g_ij = (1 + kappa U) delta_ij = (1 - 2U) delta_ij
Step 3: compare (1 + 2 gamma U):  2 gamma = -2   =>   gamma = -1            (161.2)
```

$$
g_{ij} = (1-2U)\,\delta_{ij} \;\Rightarrow\; \gamma = -1
$$

[VERIFIED: S1]. A single factor on both components is a **conformally flat**
metric g = A(x)η. That is Nordström's 1913 scalar gravity: γ = −1, and since
null geodesics are conformally invariant, **no light deflection**. Part 3
wrote "spatial perturbation is also −2U, giving γ = 1": the sign was dropped.

**§2.11 is circular.** It "derives" κ = −2 by starting from Schwarzschild in PG
form (γ = 1 already built in) and re-expressing it as a density factor. But
isotropic Schwarzschild has

```
g00 = -1 + 2U,   g_ij = 1 + 2U        (to O(U))                             (161.3)
```

so g₀₀ + 1 and g_ij − 1 have the **same** sign coefficient (+2), while one
density factor forces them **opposite** (−κ and +κ). No κ works [VERIFIED: S2,
SymPy finds no solution]. [NEGATIVE]

---

## 3. Route 2 — Part 73 (river model) [CONDITIONAL]

The acoustic metric with constant density, c_s = c and inflow
v = √(2GM/r) is exactly Schwarzschild in Painlevé–Gullstrand coordinates
(Hamilton & Lisle 2008; Visser 1998). That identity is correct. The question
is whether PDTP *produces* that inflow.

PDTP's flow is v = (ℏ/m_cond)∇φ. In vacuum (g = 0 exterior, Part 153), the
static field equation is ∇²φ = 0:

```
lap(1/r) = 0                      -> phi ~ 1/r,  v ~ 1/r^2,  v^2 ~ r^-4     (161.4)
lap(r^(1/2)) = 3/(4 r^(3/2)) != 0 -> river profile phi ~ sqrt(r) is NOT a vacuum solution
```

$$
\nabla^2\frac1r = 0,\qquad \nabla^2\sqrt r = \frac{3}{4r^{3/2}}\neq 0
$$

[VERIFIED: S3, S4, S5]. PDTP's own flow gives v²/c² ∝ U² (second order), so it
contributes nothing at the 1PN order where γ lives. Part 3 §2.6 item 1 had
already noted this. The river flow (v² ∝ 1/r, first order) is imported from GR.
Part 73's own §11.2 marked a related step [ASSUMED]; this Part promotes that to
the headline: **Eqs 73.9–73.10 are CONDITIONAL on Eq 73.4.**

---

## 4. Route 3 — Part 112 (optical metric) [ASSUMED prescription]

Fix g₀₀ = −α², α² = 1 − 2U. The light speed is √(−g₀₀/g_ii), so the
effective index is n = 1 + (1 + γ)U. Three spatial choices:

| g_ij | n_light | γ | deflection |
|---|---|---|---|
| δ_ij (flat, scalar) | 1 + U | **0** | 0.875″ |
| δ_ij/α (acoustic, Part 101) | 1 + 3U/2 | **½** | 1.313″ |
| δ_ij/α² (optical, Part 112) | 1 + 2U | **1** | 1.750″ |

[VERIFIED: S6–S10]. Each row is correct arithmetic. But **which row applies is
an input**, not an output of the Lagrangian. Part 112 chose the optical row
because it is "the standard choice for a medium with refractive index n". That
is a reasonable choice, and the one that reproduces GR, but it is not a
derivation. The only γ the Lagrangian fixes by itself is the flat-g_ij value,
**γ = 0** (T24, Bergmann–Wagoner) [S11: no derived γ passes Cassini].

---

## 5. Sudoku Scorecard

| ID | Test | Computed | Expected | Result |
|---|---|---|---|---|
| S1 | Part 3 one-factor route gives γ = 1 | −1 | 1 | CONTRADICTION |
| S2 | isotropic Schwarzschild = one density factor | no κ | a κ | CONTRADICTION |
| S3 | φ ∝ 1/r solves ∇²φ = 0 | 0 | 0 | MATCH |
| S4 | river profile φ ∝ √r solves ∇²φ = 0 | 3/(4r^(3/2)) | 0 | CONTRADICTION |
| S5 | PDTP vacuum flow v² ∝ r⁻⁴ | −4 | −4 | MATCH |
| S6 | flat g_ij → γ = 0 | 0 | 0 | MATCH |
| S7 | acoustic g_ij → γ = ½ | ½ | ½ | MATCH |
| S8 | optical g_ij → γ = 1 | 1 | 1 | MATCH |
| S9 | three prescriptions → three γ | {0, ½, 1} | 3 distinct | MATCH |
| S10 | flat-g_ij deflection = half GR | 0.8752″ | 0.8753″ | MATCH |
| S11 | a Lagrangian-derived γ passes Cassini | {0} | 1 | CONTRADICTION |

**7 matches, 4 contradictions out of 11.** Common assumption of S1, S2, S4 and
S11: that PDTP's scalar sector by itself supplies spatial curvature equal to its
temporal curvature. It does not.

**RECHECK fixes:**

| Script | Old | Now |
|---|---|---|
| `emergent_metric.py` EM-S5 | `gamma_pdtp = 1.0`, `True` | computed from the Lagrangian alone (flat g_ij) → 0 → FAIL (9/10) |
| `emergent_metric.py` EM-S6 | `beta_pdtp = 1.0`, `True` | computed exactly from the isotropic series of the assumed metric → 1 (PASS, labelled conditional) |
| `einstein_from_pdtp.py` ES-S4/S5 | hardcoded `True` | same computed values (γ FAIL, β conditional PASS; 9/10). **ES-S3 (conservation) is also hardcoded `True`, flagged, not changed** (outside 83g scope) |
| `two_phase_rederivation.py` S9 | "[VERIFIED] γ = 1 (Part 3)" | relabelled: verifies the two-phase → single-phase mapping only |
| `t8_ppn_tan.py` | Eq 112.4 "[DERIVED]" (×6), S03/S04 labels | "[ASSUMED prescription]" |
| `condensate_compression.py` | "PG → γ = 1" print | annotated (imported profile) |

---

## 6. Two-Phase and Standard Model Checks

**Two-phase:** the χ = φ₊ + π/2 mapping (Part 63 S9) is valid, so two-phase
PDTP inherits whatever single-phase gives, which is γ = 0 from the Lagrangian
alone. φ₋ is Yukawa-suppressed and does not help at 1PN. No two-phase result
changes.

**Standard Model:** not affected. γ is a gravitational-sector parameter.

**falsifiable_predictions.md:** checked; no prediction relies on PPN γ = 1. The
only "γ = 1" there is the unrelated critical exponent of Prediction 16. No edit
was needed.

---

## 7. Alternatives That Could Supply γ = 1 `[SPECULATIVE — OPEN, TODO_04 83k]`

Each must *derive* g_ij = δ_ij/(−g₀₀) at 1PN from a Lagrangian, not choose it:

1. **Tensor sector (Part 12 tetrad, done properly).** A spin-2 field whose
   linearised equation sources h_ij = h₀₀ δ_ij, as in GR. Part 12 currently
   *inherits* Part 3's γ instead of deriving it.
2. **Vector field (TeVeS route, T75).** Bekenstein's TeVeS needed a vector
   field precisely to fix lensing (disformal coupling). T75 found PDTP's
   all-scalar content structurally cannot do this job.
3. **Condensate sink (river route made real).** The river profile needs the
   condensate to flow *into* matter at escape speed, i.e. matter absorbs
   condensate (∇·v ≠ 0). This may connect to **83i**, the open question of what
   maintains matter's phase offset, and to T89 (Adler drift).

User's standing preference: keep these as live alternatives, not discard them.

---

## 8. CLAUDE.md Changes Queued for 83h

None of the CLAUDE.md key equations state γ = 1 explicitly. The Goal-1 milestone
"Reproduce all standard GR predictions" should note that **light bending
(γ = 1) is currently assumed, not derived (Part 161)**. Queued in TODO_04 83h.

---

## Sources

- Will, C.M. (2014), "The Confrontation between General Relativity and
  Experiment", *Living Rev. Relativ.* 17, 4 (PPN, deflection formula)
- Bertotti, B., Iess, L. & Tortora, P. (2003), *Nature* 425, 374 (Cassini)
- Nordström, G. (1913), *Ann. Phys.* 42, 533 (conformally flat scalar gravity);
  [Nordström's theory of gravitation — Wikipedia](https://en.wikipedia.org/wiki/Nordstr%C3%B6m%27s_theory_of_gravitation)
- Hamilton, A.J.S. & Lisle, J.P. (2008), *Am. J. Phys.* 76, 519 (river model)
- Visser, M. (1998), *Class. Quantum Grav.* 15, 1767, [arXiv:gr-qc/9712010](https://arxiv.org/abs/gr-qc/9712010)
- [Gullstrand–Painlevé coordinates — Wikipedia](https://en.wikipedia.org/wiki/Gullstrand%E2%80%93Painlev%C3%A9_coordinates)
- [Parameterized post-Newtonian formalism — Wikipedia](https://en.wikipedia.org/wiki/Parameterized_post-Newtonian_formalism)
- PDTP Parts 3, 12, 63, 73, 101, 103, 112, 153; T24, T75
