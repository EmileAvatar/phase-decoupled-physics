# The Weinberg–Witten Theorem and PDTP (Part 163)

**TODO:** TODO_04.md **T93** (from the external review,
[pdtp_review_and_suggestions.md](pdtp_review_and_suggestions.md) §5, Route B).
Worked by **CLAUDE OPUS 5.5**, 2026-12-25. Plan: `C:\pdtpProject\instruction_t93.md`.
**Script:** `simulations/solver/t93_weinberg_witten.py` (log in `outputs/`)
**Scorecard:** 9 matches, 1 contradiction out of 10. The contradiction is the finding.
S4 is the conjunction of S1–S3 (a dependent check, review M3).
**Verdict:** **The theorem applies to PDTP as written.** PDTP cannot produce a
massless spin-2 graviton from its condensate fields. Tensor gravitational waves
(LIGO) therefore need one of four escapes, each with a cost (§5). The most
natural for PDTP is **spontaneous Lorentz breaking by the condensate's own frame**,
which is the same ingredient as 83k alternative (b).

---

## Plain-English Summary

**What the theorem says.** In 1980 Weinberg and Witten proved that if a theory
has an ordinary, relativistic way of measuring energy and momentum (a
"Lorentz-covariant, conserved stress-energy tensor"), then it cannot contain a
**massless particle with spin 2** that carries that energy and momentum. A
graviton is exactly such a particle. So in an ordinary relativistic theory you
cannot *build* a graviton out of other fields. Einstein's GR is not affected,
because its graviton is a fundamental field with no such tensor of its own.

**Why it matters for PDTP.** PDTP hopes gravity *emerges* from phase-locking.
Gravitational waves have been seen (LIGO), with two "tensor" polarisations
travelling at light speed. Those are massless spin-2 waves. If PDTP's own fields
had to make them, the theorem would apply.

**What we found.**
- PDTP, as written, meets **every** condition of the theorem: its energy-momentum
  tensor is symmetric and conserved, and its vacuum looks the same to every
  observer. So the theorem applies.
- PDTP's own fields show *how* it applies. A "metric" made from two field
  gradients does get a spin-2 piece, but only when the two quanta move at an
  angle, which makes the pair **massive**. When they move together (the massless
  case), the spin-2 piece vanishes. A scan of 20,000 random pairs found no
  massless pair with spin-2 content. So PDTP's fields cannot make a graviton.
- There are four known ways out (§5). The one that fits PDTP best uses something
  PDTP already has: a condensate picks out its own rest frame, and that can break
  the theorem's assumption of perfect relativity. But that ingredient must then
  pass tight tests for a "preferred frame" (the 83k plan).

---

## 1. The Theorem [ASSUMED, cited]

**Weinberg & Witten (1980), Phys. Lett. B 96, 59.** In a 3+1-dimensional
Poincaré-invariant theory:

1. a massless particle of helicity |h| > ½ cannot carry charge of a
   Lorentz-covariant conserved current;
2. a massless particle of helicity |h| > 1 cannot carry energy-momentum of a
   Lorentz-covariant conserved stress-energy tensor T^μν.

The theorem covers composite and elementary particles alike, and is usually read
as forbidding a composite graviton in a relativistic QFT. Theories without a
conserved, Lorentz-covariant T^μν (GR, supergravity, higher-spin gauge theories)
fall outside it.

**Sources:** [Weinberg–Witten theorem — Wikipedia](https://en.wikipedia.org/wiki/Weinberg%E2%80%93Witten_theorem);
Loebbert, F. (2008), "The Weinberg–Witten theorem on massless particles: an
essay", *Ann. Phys. (Berlin)* 17, 803; Jenkins, A. (2009), "Constraints on
emergent gravity", *Int. J. Mod. Phys. D* 18, 2249,
[arXiv:0904.0453](https://arxiv.org/abs/0904.0453): an emergent graviton in a theory
with a conserved gauge-invariant T^μν must have Lorentz non-covariant
energy-momentum. He discusses Hořava-type and Goldstone (spontaneous Lorentz
violation) scenarios. Porrati, M. (2008), [arXiv:0804.4672](https://arxiv.org/abs/0804.4672):
generalisation to theories without a gauge-invariant T^μν.

---

## 2. PDTP Against Each Hypothesis [DERIVED, VERIFIED]

PDTP Lagrangian (CLAUDE.md), metric (+,−,−,−):

```
L = 1/2 d_mu phi d^mu phi + 1/2 d_mu psi d^mu psi + g cos(psi - phi)      (163.1)
T^{mu nu} = d^mu phi d^nu phi + d^mu psi d^nu psi - eta^{mu nu} L            (163.2)
```

$$
T^{\mu\nu} = \partial^\mu\phi\,\partial^\nu\phi + \partial^\mu\psi\,\partial^\nu\psi - \eta^{\mu\nu}\mathcal{L}
$$

| Hypothesis | PDTP as written | Check |
|---|---|---|
| Poincaré-covariant Lagrangian | yes (built from η, ∂_μ, scalars) | by construction |
| T^μν symmetric | yes | S1 (residual 0) |
| T^μν conserved | ∂_μT^μν = (field equations)·∂^νf, so it vanishes on shell | S2 (residuals 0, all four ν) |
| Lorentz-invariant vacuum | static locked vacuum φ = ψ = const (Part 161 §7) gives T^μν = −g η^μν | S3 |

**All hypotheses hold**, so the theorem applies [S4; dependent on S1–S3].
The same holds for the two-phase Lagrangian (more scalars, same structure) and for
the Part 37 SU(3) site field (sigma-model scalars, global symmetry; Part 160).

---

## 3. How It Shows Up: Helicity of a Composite Metric [DERIVED, VERIFIED]

Part 75 builds an emergent metric from field gradients, g_μν ∝ Tr(∂_μU†∂_νU). Its
fluctuations contain h_ij ∝ ∂_iθ ∂_jθ. The helicity-2 content is the
**transverse-traceless (TT)** part with respect to the total momentum direction n:

```
Lambda_{ij,kl} = P_ik P_jl - 1/2 P_ij P_kl,     P_ij = delta_ij - n_i n_j        (163.3)
```

$$
\Lambda_{ij,kl} = P_{ik}P_{jl} - \tfrac12 P_{ij}P_{kl},\qquad P_{ij} = \delta_{ij} - n_in_j
$$

| Configuration | TT (helicity-2) part | Invariant mass s | Check |
|---|---|---|---|
| one plane wave, h ∝ k_ik_j | 4.5 × 10⁻¹⁷ (zero) | — | S5 |
| two waves at 90° | 0.707 (nonzero) | 2.0 (massive) | S6, S7 |
| two collinear waves | ~10⁻¹⁵ (zero) | ~10⁻¹⁵ (massless) | S8 |
| random scan, 20,000 pairs | **no** massless pair with TT > 10⁻⁴ | smallest s/K² with TT > 10⁻⁴: 7 × 10⁻⁵ | S9 |

**Reading:** a single quantum's h_ij ∝ k_ik_j is purely longitudinal (helicity 0).
A pair carries helicity-2 content only when its momenta are not parallel, and
then s = 2|k₁||k₂|(1 − cos θ) > 0: a **massive two-particle continuum**, not a
massless one-particle graviton. The helicity-2 content shrinks to zero exactly
as s → 0. That is the Weinberg–Witten obstruction written in PDTP's own fields.
It also confirms the review's obstacle 2 (Part 76: the physical part of the
emergent metric is quadratic, i.e. pairs of spin-0 quanta).

**S9 is the finding:** LIGO requires massless helicity-2 waves; PDTP as written
supplies none. [NEGATIVE for an emergent graviton without an escape]

---

## 4. Consequence for the Gravity Routes

- **Route B (gravity = an emergent metric)** cannot work as an ordinary covariant
  scalar theory. It needs one of the escapes below.
- **83k alternative (a)** ("induce a tensor sector") is **WW-blocked** unless it
  uses escape (iii), where the metric is a fundamental field and only its
  dynamics are induced.
- **Route A (gravity = the phase itself)** is not affected by WW, which concerns
  spin-2. But Route A already fails on light bending (Part 161) and inserts G
  (Part 162).

---

## 5. The Four Escapes and Their Costs [SPECULATIVE — options, none adopted]

| Escape | How it evades WW | Cost for PDTP | Status |
|---|---|---|---|
| **(i) Emergent Lorentz symmetry** (He-3A-like; a fundamental lattice/frame at the Planck scale) | no fundamental Lorentz-covariant T^μν | needs a preferred frame at high energy; Lorentz violation must stay below bounds. GW170817: Planck-suppressed violation at 100 Hz is ~3 × 10⁻⁴¹ (n = 1), far below 10⁻¹⁵ [S10]. Links to Prediction 6 (Planck-scale dispersion) | **open, not excluded** |
| **(ii) Spontaneous Lorentz breaking by the condensate** (its own rest frame / flow; gravitons as Goldstone-like modes) | vacuum not Lorentz invariant, so WW's one-particle assumptions fail | the vacuum is no longer the static locked state; preferred-frame PPN bounds (α₁, α₂) apply; T84/Part 159: a vacuum phase rotating at ω_gap is excluded *if* a photon axion coupling exists | **open — same ingredient as 83k (b)** |
| **(iii) Fundamental metric, induced dynamics** (Sakharov) | the graviton is not composite | the metric is no longer emergent, only its action is. PDTP's induced-gravity results (Parts 83, 114; T70) apply here | open, but gives up compositeness |
| **(iv) Add GR outright** (Part 12 Palatini) | GR has no covariant T^μν for gravitons | gravity is put in, not emergent ("PDTP + GR") | allowed, not emergent |

Two further routes are recorded in the literature but less natural for PDTP:
emergent spacetime with extra structure (e.g. holographic constructions), and
lattice models whose energy-momentum tensor is not invariant under linearised
diffeomorphisms (Gu & Wen, [arXiv:gr-qc/0606100](https://arxiv.org/abs/gr-qc/0606100)).

---

## 6. Standard Model and Two-Phase Checks

- **Two-phase:** same structure (additional scalars), so the same verdict. φ₋ is
  spin-0 and cannot help.
- **Standard Model:** not affected. The theorem's companion statement (|h| > ½
  with a conserved current) is consistent with the SM, whose gluons and photon
  are fundamental gauge fields.

---

## 7. Status and Next Steps

- **T93 DONE:** WW applies to PDTP as written; an emergent graviton needs an escape.
- **83k plan update:** alternative (a) is WW-blocked except via escape (iii).
  Alternative (b), the condensate frame, is **reinforced**: it is simultaneously
  the TeVeS-like route to γ = 1 (Part 161) **and** escape (ii) from WW. That makes
  it the single most informative next calculation, with the preferred-frame
  bounds as its pass/fail gate (review gates G3/G4).
- Review stop rule (gates G1–G6): two failed Route B attempts at G1–G3 → record a
  no-go for gravity and continue with Route C (T95).

---

## Sources

- Weinberg, S. & Witten, E. (1980), "Limits on massless particles", *Phys. Lett. B* 96, 59
- [Weinberg–Witten theorem — Wikipedia](https://en.wikipedia.org/wiki/Weinberg%E2%80%93Witten_theorem)
- Loebbert, F. (2008), *Ann. Phys. (Berlin)* 17, 803 (journal details confirmed by search; the DOI
  found in search redirects to a different identifier, so it is omitted until verified)
- Jenkins, A. (2009), *Int. J. Mod. Phys. D* 18, 2249, [arXiv:0904.0453](https://arxiv.org/abs/0904.0453)
- Porrati, M. (2008), "Universal limits on massless high-spin particles", [arXiv:0804.4672](https://arxiv.org/abs/0804.4672)
- Gu, Z.-C. & Wen, X.-G. (2006), "A lattice bosonic model as a quantum theory of gravity",
  [arXiv:gr-qc/0606100](https://arxiv.org/abs/gr-qc/0606100)
- Abbott, B.P. et al. (2017), *ApJL* 848, L13 (GW170817 speed bound)
- PDTP Parts 12, 37, 75, 76, 83, 114, 159–162; TODO_04 83k, T95
