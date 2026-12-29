# T98 — Forced Checklist Check: Can PDTP's φ₋ Produce Cosmic Birefringence β ≈ 0.28°?

**Filed:** 2026-12-29 (CLAUDE OPUS 5.5). **Tracks:** TODO_04 T98 sub-step 98a.
**Status:** checklist written; plan approved 2026-12-29 (98b); derivation in progress (98c).
**Context note:** [cosmic_birefringence_possum_note.md](cosmic_birefringence_possum_note.md).

Per CLAUDE.md (Problem-Solving Protocol → Forced Checklist Check): every item of
`docs/Methodology.md` §1–§9 is answered below — "Have we tried this? What was the result?" —
before any plan is formed. Items marked **→ PLAN** feed the plan in §10.

## 0. The problem in one sentence

Observed: an isotropic polarization rotation β = 0.282° ± 0.056° (4.92×10⁻³ rad), seen both in the
CMB (z ≈ 1100) and, with the same sign and size, in radio galaxies at z ≈ 0.5. PDTP's only
photon coupling studied so far (Part 159, axion-type) gives β = (αC/4π)·Δφ, so PDTP needs
**C·Δφ ≈ 8.5 ± 1.7 rad** of phase change along the light path, much of it after z ≈ 0.5 — and the
repo has **no derived value of the φ₋ roll in radians**.

### Plain English
The universe seems to twist light by about a quarter of a degree. In PDTP, a twist like that
happens only if some phase field changes while the light travels. PDTP has a slowly moving field
(φ₋, its dark-energy candidate), but nobody has yet worked out *how many radians* it has moved.
That number decides whether PDTP predicts the twist or not.

---

## §1 Reframe the Problem

| Item | Tried before? | Answer / result |
|---|---|---|
| Change the field or lens | Partly (Part 159 used the particle-physics lens: axion–photon coupling) | **New lens: cosmology of thawing quintessence.** In that literature β is computed from the field's excursion Δϕ/f, set by w(z) and Ω_DE. Our Part 119 already supplies w and ε for φ₋, so the cosmology lens turns β into a calculable number. → PLAN A |
| What-if scenario | No | What if the *gravity* mode φ₊ (not φ₋) couples? φ₊ is shift-symmetric and locked/static → Δφ₊ = 0 (Part 159 F.30). What if the coupling is to φ_b or φ_s separately? Both contain φ₋, so the result is φ₋'s roll times ½. → PLAN A (basis bookkeeping) |
| Invert the problem | No | Solve for what we *don't* want (β = 0): that requires either C = 0 or Δφ₋ = 0. Δφ₋ = 0 only if φ₋ is exactly frozen — but Part 119 says it thaws (w₀ ≠ −1). So **if PDTP's w₀ ≠ −1 claim stands and C ≠ 0, β ≠ 0 is forced.** Prediction 17's "static vacuum" assumption conflicts with Part 119 for φ₋. → PLAN A, PLAN D |
| Zoom in | No | Toy model: one homogeneous field, cos potential, Hubble friction, photon on a straight path. This is just the ODE ϕ̈ + 3Hϕ̇ + V′ = 0 integrated in z. → PLAN A |
| Zoom out | No | Over all time, φ₋ starts frozen (overdamped, m < H) and thaws late. So almost all rotation is late-time — automatically matching the radio hint. → PLAN B (tomography ratio) |
| Rename everything | No | Neutral names: θ(z) = field angle, f = stiffness scale, C = photon coupling number. Removes the "φ₋ is surface tension" picture, which has no bearing on the photon term. Used in §10. |
| State in one sentence | Yes | §0 above. |

## §2 Introduce Something New

| Item | Tried before? | Answer / result |
|---|---|---|
| Add a new term | Yes (Part 159 added (αC/8π)(φ/…)F F̃) | The term exists as a *postulate*. No new term needed; what is missing is a number (Δφ₋), not a term. |
| Add a new variable | No | The hidden variable is the **stiffness / decay constant f** that converts the canonical field to an angle (θ = ϕ/f). PDTP writes ½(∂φ)² with φ an angle, which silently sets a scale. → PLAN A step 1 (find f from the repo's K / m_cond) |
| Add a constraint | No | **Compactness:** φ₋ is an angle with true vacuum at π/2; a thawing roll ends at the minimum, so the excursion since any epoch is at most the initial displacement, **|Δφ₋| ≤ π/2 (or ≤ π)**. This gives a hard lower bound on C: C ≥ 8.5/(π/2) ≈ 5.4. → PLAN C |
| Change the symmetry group | No | SU(3) version: matter–U coupling Re Tr(Ψ†U) has no photon. U(1)_EM is not in PDTP (T90 multi-field roadmap: PDTP lacks the photon). The coupling remains an external postulate. Recorded, not pursued. |
| Postulate and derive | Yes (Part 159) | Keep the axion-type coupling as a postulate [ASSUMED], derive β(z). That is the plan. |
| Introduce a scale | No | The scales already present: H₀ (roll rate), m_φ₋ = 2.02×10⁻¹⁸ s⁻¹ (Part 119/157), f (unknown). Using H₀ and ε sets the roll speed in units of f. → PLAN A |
| Introduce an order parameter | Partly | β itself acts as an order parameter for "φ₋ moving vs frozen": β = 0 ⇔ frozen. Measured β ≠ 0 ⇒ (if the coupling exists) φ₋ is moving now — the same statement as w₀ ≠ −1. → PLAN D (link β to w₀) |

## §3 Consistency Checks

| Item | Tried before? | Answer / result |
|---|---|---|
| Sudoku check | Not for β | Planned for the derived β: CMB β, radio β, w₀ (Part 119), Ω_Λ, m_φ₋/H₀ (Eq 119.1), f_φ (Eq 159.2), CAST/astrophysical g_φγ limits, Prediction 17, Part 117 EDE, two-phase inertia I₋ = 2. → PLAN E |
| Limiting cases | Partly | w₀ → −1 (frozen) must give β → 0 (Part 159 F.30 recovered); C → 0 gives β → 0; f → ∞ with fixed canonical roll gives β → 0. → PLAN E |
| Dimensional analysis | Partly (Part 159) | The angle Δφ₋ = Δϕ_can/f_eff is dimensionless only if f_eff has the field's units. **Two-phase inertia I₋ = 2** (Part 157) changes f for φ₋: kinetic ½·2·φ̇₋² ⇒ f₋ = √2·f_φ. Must be carried through. → PLAN A |
| Sign and direction conventions | Partly | Paper flags IAU (−0.48°) vs CMB (+0.48°) sign. PDTP sign of β depends on the sign of C·Δφ₋ (roll direction toward π/2). Sign of C is free, so the sign is **not** a PDTP prediction; only |β| and its z-dependence are. Record. |
| Overcounting check | No | Risk: counting both φ_b and φ_s couplings *and* φ₋. Pick one basis (φ₊, φ₋) and one coupling. → PLAN A |
| Circular reasoning check | — | **Danger:** if we pick C to match 0.28°, β is a fit, not a prediction. Rule: C is reported as the *required* value, and only C-independent outputs (tomography ratio, PLAN B; link to w₀, PLAN D) count as predictions. Also: using DESI's w₀ as input makes the roll an input, not PDTP-derived — tag [INPUT] (review M4). |
| Order-of-magnitude check | Rough (this checklist) | Thawing quintessence moves ~√(3(1+w)Ω_DE)·M̄_P per e-fold. With 1+w ≈ 0.08, Ω ≈ 0.69, f_φ ≈ 2 M̄_P, the late-time roll is ~0.1 rad ⇒ C ~ 10²? **Rough only — the plan computes it.** If C ≫ 1 is required, that is itself a finding (needs a large anomaly-like coefficient). → PLAN A |
| Reverse scan | No | Scan (w₀, w_a, f) and find which values give β = 0.28° for C = 1, 10, 100; plot. → PLAN F (graph) |
| Concordance scan | T88 (single knob) | Not the right tool here (β is one output). Use the reverse scan instead. Recorded. |
| Integer vs irrational | No | 4π in β = αCΔφ/4π: Δφ = π/2 (full roll to vacuum) gives β = αC/8 — a clean number. With C = 1, αC/8 = 9.1×10⁻⁴ rad = 0.052°. Noted for PLAN C. |
| Bounds/invariant check | No | β(z) must be monotonic in z for a monotonic thawing roll; |β| ≤ αC/8·(compactness) for all z; β(z → 0) = 0. → PLAN C, E |

## §4 Use Analogies

| Item | Tried before? | Answer / result |
|---|---|---|
| Analogue in another field | Yes (Part 159: Harari & Sikivie 1992 Nambu–Goldstone birefringence) | Closest analogue: **axion-like quintessence birefringence** (Carroll 1998, "Quintessence and the rest of the world"); thawing-ALP-dark-energy fits to the Minami–Komatsu hint (Fujita et al. 2021). Sources to be verified before citing. → PLAN A (check our formula against theirs) |
| Map phenomena to a catalog | No | Catalog from the analogue: (1) isotropic β; (2) β tomography (β vs z: CMB reionization bump vs recombination — Sherwin & Namikawa); (3) anisotropic birefringence; (4) correlation with w(z). PDTP counterparts: (1) yes, (2) yes via PLAN B, (3) φ₋ fluctuations — needs φ₋ perturbations (later), (4) yes via PLAN D. |
| Use the analogy to predict | No | The analogue predicts β(z_radio)/β(CMB) and a w₀–β relation. Those are PDTP's candidate predictions. → PLAN B, D |
| Where the analogy breaks | No | (a) PDTP's φ₋ has an inertia-2 kinetic term and a *cos* potential with vacuum at π/2 (compact field, bounded excursion) — standard quintessence is usually non-compact. (b) φ₋'s mass is environment-dependent (m² = gΦ): near matter the coupling could differ — but the photon path is mostly through voids. Record (b) as a correction to estimate, not compute. → PLAN C |

## §5 Handle Negative Results Properly

| Item | Tried before? | Answer / result |
|---|---|---|
| Document what fails | Yes (Prediction 17, updated 2026-12-29) | What fails is the *static-vacuum* assumption, not the coupling. Prediction 17 used φ₋_vac ~ 10⁻⁷⁰ rad, a placeholder "explicitly flagged as open, not derived" (Part 117 O2). **The negative result rests on an underived input.** |
| Find the correction factor | No | Required C·Δφ₋ ≈ 8.5 rad vs Prediction 17's implicit Δφ₋ ~ 10⁻⁷⁰: the "correction factor" is ~10⁷⁰, the same size as the gap between the placeholder and any real roll. Points to the placeholder, not to the physics. |
| Find the sub-group | Partly | Results that assume "φ₋ static": Prediction 17, Part 87 refractive index n₋ = 1 (pdtp_refractive_index.md), Part 117 O2. Results that assume "φ₋ rolling": Part 119 (w₀ ≈ −0.92), Prediction 5. **These two sub-groups contradict each other.** The shared assumption to test is "φ₋_vac ~ 10⁻⁷⁰". → PLAN D |
| Declare exhaustion | — | Not exhausted; the roll was simply never computed. |
| Reframe negative as positive | — | If the roll is computed and gives β ≈ 0.28° with C = O(1–10), Prediction 17 is replaced by a positive prediction. If it requires C ≫ 100, the reframe is "PDTP's φ₋ is too stiff to twist light" — still a sharp, testable statement. |

## §6 Mathematical Strategies

| Item | Tried before? | Answer / result |
|---|---|---|
| Work backwards | Yes (this note: C·Δφ ≈ 8.5 rad) | Next level back: Δφ₋ needs ϕ̇_can ⇒ needs (1+w)ρ_DE. Inputs are observed (DESI w₀, w_a; Planck Ω_Λ) or Part 119's ε₀ — **no g needed**. This side-steps T72 for the roll *speed*; only f₋ remains. → PLAN A |
| Proof by contradiction | No | Assume PDTP's φ₋ thaws (Part 119) AND β = 0 exactly. Then C = 0. So "β = 0" ⇔ "φ₋ is photon-blind" given w₀ ≠ −1. Clean statement for the write-up. → PLAN D |
| Find invariants | Partly (Part 159: f cancels for fixed Δφ) | Invariant of interest: **R = β(z = 0.5)/β(z = 1100) = Δφ₋(0→0.5)/Δφ₋(0→1100)** — independent of C *and* f. A pure PDTP-dynamics number. → PLAN B |
| Change coordinates/basis | Partly | Use N = ln a (e-folds) instead of t: dϕ/dN = √(3(1+w)Ω_DE)·M̄_P exactly for a single field. Avoids solving the ODE in t. → PLAN A |
| Symmetry argument | Yes (Part 159: only axion-type keeps the shift symmetry) | For φ₋, the shift symmetry is already broken by its potential (m² = g), so a φ₋FF̃ term is not *forced* by symmetry — but also not forbidden (axions have potentials). Record as [ASSUMED]. |
| Topological argument | Partly (Part 159: N = αCΔφ/4π, winding-like) | If φ₋ unwound by a full 2π somewhere, β would be αC/2 — "quantised". A thawing roll covers a fraction of π, so β is not topological here. Record. |
| Perturbation theory | — | Slow roll is already first order in ε (Part 119). Use Eq 119.3 w = −1 + 2ε to leading order; check O(ε²). → PLAN A |
| Dimensional transmutation | — | Not applicable (no running coupling in the photon term at this order). |

## §7 When Completely Stuck

| Item | Tried before? | Answer / result |
|---|---|---|
| List every assumption | — | A1 photon couples via (αC/8π)·θ F F̃ [ASSUMED, Part 159]; A2 the coupled angle is φ₋ (not φ₊) [ASSUMED]; A3 f₋ = √2·f_φ, f_φ = 0.399 m_P (Eq 159.2 + inertia 2) [to check]; A4 φ₋ dominates DE and thaws (Part 119) [DERIVED in PDTP, w₀ input]; A5 single homogeneous field [ASSUMED]; A6 void path, no environment-dependent mass [ASSUMED]. |
| What would have to be true | — | C·Δφ₋ ≈ 8.5: with Δφ₋ ≤ π/2 ⇒ C ≥ 5.4. With f₋ ≈ 2.8 M̄_P and a w₀ ≈ −0.9 roll, Δφ₋ is likely ≪ 1 ⇒ C ≫ 10. Whether that is "reasonable" depends on what sets C (anomaly coefficient — for QCD axions E/N ~ O(1)). |
| What would falsify this | — | (i) Tomography R measured ≠ PDTP's R; (ii) w₀ → −1 with β fixed; (iii) β anisotropy pattern inconsistent with a void-dominated φ₋; (iv) calibration offset explains β (then nothing to explain). |
| Look for the free parameter | Yes | **C** (photon coupling number) is free and unexplained — the same status as m_cond for G. Possibly a second: f₋ if A3 fails. |
| Change the question | — | From "does PDTP predict β?" to **"what does PDTP predict for the β(z) shape and for β given w₀, whatever C is?"** — C-independent outputs. → PLAN B, D |
| Simplest system with same problem | — | Single canonical scalar, cos potential, thawing in ΛCDM-like background: textbook. Our job reduces to the PDTP-specific f₋ and potential shape. |
| Sleep on it | — | Not needed; route is clear. |

## §8 Free Parameters and Negative Results

| Item | Tried before? | Answer / result |
|---|---|---|
| Expand | No | C from a deeper theory: an anomaly coefficient needs charged fermions running in a loop — PDTP has none yet (T90). Out of scope; note only. |
| Contract | No | Could C follow from Z₃ / SU(3) structure (e.g. C = N_c Σ Q² = 8/3 for one quark generation)? Speculative; tag [SPECULATIVE], list C = 8/3 as one test value in the scan, not a claim. → PLAN F |
| Reframe | — | If no internal C: "C is PDTP's photon-coupling free parameter; β measures C·Δφ₋." |
| Re-examine negatives with new findings | **This is the core of T98** | The negative (Prediction 17, θ = 0) used a static placeholder; the new finding (Part 119 thaws; radio favours late-time) reopens it. |
| Two-phase extension | Yes — φ₋ *is* the two-phase mode | Must use I₋ = 2 and the cos-potential with vacuum π/2 (Parts 61, 119, 157). |
| Emergent quantity | No | β as emergent from φ₋ gradient along the line of sight — it already is. Nothing more. |
| Independent Lagrangian | No | Not needed for the first pass. |
| Bound before you constrain | No | **Two bounds are cheap:** (1) compactness Δφ₋ ≤ π/2 ⇒ C ≥ 5.4 (±1σ: 4.3–6.5); (2) given f₋ and observed w(z), Δφ₋ is *bounded above* by the kinetic-energy budget ⇒ C_min(w₀). → PLAN C |

## §9 Visualise It

| Item | Answer |
|---|---|
| Plot | (1) β(z) curve for PDTP thawing φ₋ vs data points (CMB at z ≈ 1100, radio at z ≈ 0.5); (2) required C vs w₀ (with C = 1, 8/3, 10 marked, and the compactness floor C = 5.4). → PLAN F |
| Decide the graph's message first | Graph 1: "does PDTP's late roll put most of β below z ≈ 0.5?" Graph 2: "how large must C be for each w₀?" |
| Residual | Plot log₁₀(β_PDTP/β_obs) for C = 1. |
| Controls | ΛCDM (w = −1 ⇒ β = 0) as a built-in null curve; a fully-rolled field (Δφ = π/2) as the upper envelope. |

---

## §10 Plan (built from the untried items) — APPROVED 2026-12-29

Script: `simulations/solver/t98_birefringence_roll.py` (derive_/verify_/compute_, SymPy, ASCII, log
to `outputs/`). Doc: `docs/research/birefringence_phi_minus_roll.md` (new Part 164 if approved).

| Step | What | Checklist source | Output |
|---|---|---|---|
| **A** | Convert φ₋'s slow roll into radians. Derive dθ/dN = √(3(1+w)Ω_DE)·(M̄_P/f₋) [SymPy from the Friedmann + scalar equations]; fix f₋ = √2·f_φ from the inertia-2 kinetic term (check against Part 157/159). Integrate with two w(z) inputs, tagged [INPUT]: (i) PDTP Part 119 (ε₀, w = −1 + 2ε), (ii) DESI w₀w_a. Also integrate the PDTP field ODE directly as an independent check. | §1 lens, §2 variable/scale, §3 dims, §6 work-backwards/basis | Δφ₋(0→0.5), Δφ₋(0→1100), in rad |
| **B** | Tomography ratio R = β(z_radio)/β(CMB) — independent of C and f. Compare with data (radio/CMB = 1.7 ± 1.3, i.e. consistent with ≈ 1). | §1 zoom out, §6 invariants, §7 change question | R (PDTP prediction, C-free) |
| **C** | Bounds: compactness floor C ≥ 4πβ/(α·π/2) ≈ 5.4; kinetic-budget floor C_min(w₀). Check β monotonic, β(0) = 0. | §2 constraint, §3 bounds, §8 bound-first | two bounds on C |
| **D** | Consistency of sub-groups: show "φ₋ thaws (Part 119)" and "φ₋_vac ~ 10⁻⁷⁰ static (Part 87/117 O2)" cannot both hold; state β = 0 ⇔ C = 0 given w₀ ≠ −1. | §5 sub-group, §6 contradiction, §2 order parameter | statement + what to correct |
| **E** | Sudoku (10+): limiting cases (w → −1, C → 0, f → ∞), CMB β, radio β, Part 119 m/H = 3√ε, Ω_Λ, Eq 159.2 f_φ, g_φγ vs CAST and astrophysical limits, Part 117 EDE switch-off, inertia I₋ = 2, Prediction 17. SM check (gauge invariance of θFF̃; no new particle). | §3 | scorecard |
| **F** | Graphs: β(z) with data points + ΛCDM null + full-roll envelope; required C vs w₀ with C = 1, 8/3 [SPECULATIVE test value], 10 and the floor. Raw-GitHub-URL embed after push. | §9, §3 reverse scan | 2 PNGs |
| **G** | Literature cross-check of the formula (Carroll 1998; Fujita et al. 2021; Sherwin & Namikawa tomography) — links verified before citing. | §4 analogue | agreement / factor check |

**What would count as a prediction (frozen now, before computing — look-elsewhere rule):** only
C-independent outputs: (1) R, the late/early ratio; (2) the w₀ ↔ β relation for fixed C; (3) the
compactness floor C ≥ 5.4. The value of C needed to hit 0.28° is a *fit*, reported as such.

**What is out of scope:** deriving C (needs charged matter, T90); anisotropic birefringence (needs φ₋
perturbations); resolving T72 (the roll *speed* route in Step A avoids g; if f₋ also turns out to
depend on the T72 g-definition, that is recorded as the blocker, not forced).

**Decision points for the user:** (1) approve Steps A–G; (2) whether Prediction 17 gets rewritten after
the result (separate approval, per falsifiable_predictions.md rules).

## Status
- 98a (this checklist): DONE 2026-12-29.
- 98b (plan approval): APPROVED by user 2026-12-29.
- 98c (Steps A–G): DONE 2026-12-29 — Part 164, [birefringence_phi_minus_roll.md](birefringence_phi_minus_roll.md), 13/17.
- Correction to §2 'What-if' row: φ_b = φ₊ + φ₋ and φ_s = φ₊ − φ₋, so a coupling to φ_b or φ_s gives the *same* |Δ| as φ₋ (not ½).
- Order-of-magnitude row (§3): the rough '~0.1 rad' estimate was confirmed: 0.050 rad since z = 0.5, 0.086 rad since recombination; C ≈ 99.
