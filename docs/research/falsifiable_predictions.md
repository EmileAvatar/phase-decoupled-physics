# PDTP Falsifiable Predictions

## Purpose

This document lists every prediction that PDTP makes which **differs from
standard General Relativity (GR)**. Each prediction includes:

1. What PDTP predicts
2. What GR predicts (for comparison)
3. How to test it
4. What result would **confirm** PDTP
5. What result would **kill** PDTP
6. Current experimental status

A theory that can't be proven wrong isn't science. This is how PDTP can be
proven wrong.

**Conceptual framework — not experimentally validated.**

---

## The Central Claim

**PDTP claims:** Gravity is not the curvature of a smooth spacetime manifold.
Instead, spacetime is a condensate (a wave medium with phase field φ), matter
is a wave (with phase field ψ), and gravity is the phase-locking between them:

```
L_coupling = g cos(ψ − φ)                                      (PDTP Lagrangian)
α = cos(ψ − φ)                                                  (coupling parameter)
```

When α = 1 (phases aligned): normal gravity.
When α = 0 (phases orthogonal): no gravitational interaction.

**Source:** PDTP Lagrangian from mathematical_formalization.md (Part 1).

**GR says:** Spacetime is a smooth manifold with metric g_μν. Matter tells
spacetime how to curve (Einstein equation), curvature tells matter how to
move (geodesic equation). There is no phase, no condensate, no possibility
of "decoupling."

To confirm PDTP over GR, we need to find something PDTP predicts that GR
does not, and observe it. Or find something GR forbids that PDTP allows, and
observe it. Here are the candidates:

---

## Prediction 1: Massive Scalar Breathing Mode

### What PDTP predicts

The spacetime lattice has three wave branches (Part 28):
- Two **transverse** (tensor) modes: massless, propagate at c → these are
  the gravitational waves LIGO detects (h₊ and h×)
- One **longitudinal** (scalar) mode: **massive** — has a frequency gap
  ω_gap from the cos(ψ − φ) coupling

Below ω_gap: the breathing mode is evanescent (exponentially decaying,
doesn't propagate). Above ω_gap: the breathing mode propagates freely.

```
Dispersion relation (breathing mode):

ω² = c²k² + ω²_gap                                            (Eq. F.1)

where ω_gap = √(g/I)  (from Part 21, Eq. 21.4.12)

> **Note (T91, 2026-12-25, review P6, user-approved):** the gap comes from the coupling g. In
> Part 153's model g is nonzero only inside matter, so in empty space this breathing mode
> would be **gapless** unless g has a nonzero vacuum value. Where g is nonzero (everywhere,
> or only in matter) is not yet fixed by the framework; this prediction assumes a vacuum g.
```

**Source:** Part 28, tensor_gw_lattice.md §5.5; Part 21, efv_microphysics.md §4.

### What GR predicts

GR has **only** two tensor modes (h₊, h×). No scalar breathing mode at
any frequency. Period.

**Source:** [Gravitational wave — Wikipedia](https://en.wikipedia.org/wiki/Gravitational_wave)

### How to test

**Detector requirements:**
- Must be sensitive to **scalar** (breathing) GW polarization — LIGO's
  differential arms are nearly blind to isotropic modes (Part 28b)
- Must operate at frequencies **above** ω_gap

**Suitable experiments:**

| Experiment | Frequency range | Scalar sensitivity | Status |
|-----------|----------------|-------------------|--------|
| LIGO/Virgo/KAGRA network | 10–10⁴ Hz | Partial (null stream method with 3+ detectors) | Running — no scalar signal in O1-O4 |
| LISA (space interferometer) | 10⁻⁴–10⁻¹ Hz | Better (triangular geometry) | Launch ~2035 |
| Einstein Telescope | 2–10⁴ Hz | Better (triangular, underground) | Construction ~2030s |
| Superconducting magnet detectors | 10³–10⁷ Hz | Yes (resonant) | R&D phase |
| Resonant bar detectors | ~10³ Hz | Yes (responds to all modes) | Some operational |

**Source:** [LIGO — Wikipedia](https://en.wikipedia.org/wiki/LIGO);
Isi & Weinstein (2017), [LIGO-P1700276](https://dcc.ligo.org/public/0145/P1700276/005/maxisi_cbcpols.pdf);
[Phys.org — superconducting magnet GW detectors](https://phys.org/news/2025-06-powerful-magnets-high-frequency-gravitational.html)

### What confirms PDTP

Detection of a scalar GW mode that:
- Appears only above a threshold frequency (the gap)
- Has isotropic strain pattern (breathing, not quadrupole)
- Is consistent with the dispersion relation ω² = c²k² + ω²_gap

### What kills PDTP

If high-frequency detectors (well above any reasonable ω_gap) find
**zero** scalar modes with sufficient sensitivity to rule out the PDTP
coupling strength, the massive breathing mode doesn't exist.

**Current status:** LIGO O1-O4 null stream analysis finds no evidence
for scalar or vector GW modes. But LIGO is nearly blind to breathing
modes (geometric suppression), and the gap frequency ω_gap is not yet
determined — it could be above LIGO's band.

**Source:** Abbott et al. (2018), "A Search for Tensor, Vector, and Scalar
Polarizations in the Stochastic Gravitational-Wave Background,"
[arXiv:1802.10194](https://arxiv.org/abs/1802.10194)

### PDTP gap: what we still need

The gap frequency ω_gap = √(g/I) depends on the coupling constant g
and the lattice inertia I — neither is determined from first principles
yet. **Part 29 (substitution chain analysis) aims to fix these constants.**
Without knowing ω_gap, we can't tell experimentalists where to look.

---

## Prediction 2: Gravitational Birefringence

### What PDTP predicts

Different GW polarizations travel at different speeds through the
spacetime lattice:

```
c²_T = μ/ρ                     (transverse/tensor mode speed)
c²_L = (λ + 2μ)/ρ              (longitudinal/breathing mode speed)
```

If λ ≠ 0 (which is generally the case), then c_L ≠ c_T. The spacetime
condensate is **birefringent** for gravitational waves — just as calcite
is birefringent for light.

**Source:** Part 28, tensor_gw_lattice.md §4.7; Part 28b,
polarization_analogy.md §5.3.

### What GR predicts

All gravitational radiation travels at exactly c. GR has no scalar mode,
so there's nothing to have a different speed. No birefringence.

### How to test

**Multi-messenger astronomy:** if a source emits both tensor GWs and
(hypothetical) scalar GWs simultaneously, the arrival time difference is:

```
ΔT = d × |1/c_L − 1/c_T|                                     (Eq. F.2)

where d = distance to source
```

For GW170817 (d ≈ 40 Mpc ≈ 1.3 × 10²⁶ m):

```
ΔT = 1.3 × 10²⁶ × |1/c_L − 1/c_T|                            (Eq. F.3)
```

Even a tiny speed difference (10⁻¹⁵) would give ΔT ~ 0.1 seconds —
detectable.

### What confirms PDTP

Detection of a time delay between different GW polarization modes from
the same astrophysical event.

### What kills PDTP

If tensor and scalar GW modes from the same event arrive simultaneously
(ΔT < detector resolution), then c_L = c_T and the Cauchy relation
holds exactly (λ = 0), which constrains the lattice structure.

**Note:** This test requires first detecting scalar modes (Prediction 1).

### Current status

GW170817 constrains |c_tensor − c_light|/c < 10⁻¹⁵. No scalar mode
detected yet, so birefringence between tensor and scalar not testable yet.

**Source:** Abbott et al. (2017), "Gravitational Waves and Gamma-Rays
from a Binary Neutron Star Merger," *ApJL* 848(2), L13.

---

## Prediction 3: Phase-Dependent Gravitational Coupling

### What PDTP predicts

Gravity depends on the phase relationship between matter and spacetime:
α = cos(ψ − φ). If the matter phase ψ can be controlled (e.g., in a
coherent quantum system like a Bose-Einstein condensate), the
gravitational coupling should vary.

Specifically: a BEC in a definite quantum phase state should have a
**slightly different** gravitational response than thermal (incoherent)
matter of the same mass.

```
Coherent matter (BEC):    all atoms in same phase ψ₀
                          → coupling: α = cos(ψ₀ − φ)
                          → single definite value

Thermal matter:           atoms in random phases ψᵢ
                          → coupling: ⟨α⟩ = ⟨cos(ψᵢ − φ)⟩ = 0
                          ... but wait, this would mean zero gravity!
```

### The subtlety

The naive prediction (thermal matter has zero average coupling) is clearly
wrong — hot objects still fall. This means either:

**(a)** The phase ψ in PDTP is NOT the quantum mechanical phase, but
something else (a deeper, always-locked condensate phase), or

**(b)** The averaging works differently: each atom individually locks to
spacetime (α_i = 1 for each), and the "phase" is always driven to
alignment by the coupling itself (like a compass needle always points
north regardless of where you start it).

**PDTP Original:** Option (b) is more consistent with the framework.
The cos(ψ − φ) coupling acts as a **restoring force** that pulls ψ
toward φ. Individual atoms phase-lock independently. The relevant
question is not "does thermal matter decouple?" (it doesn't) but
"can you prevent phase-locking by actively driving ψ away from φ?"

### What GR predicts

Gravitational coupling depends only on mass-energy (equivalence principle).
The quantum phase of matter is irrelevant to gravity. A BEC and thermal gas
of equal mass fall identically.

**Source:** [Equivalence principle — Wikipedia](https://en.wikipedia.org/wiki/Equivalence_principle)

### How to test

**Atom interferometry with BECs:**

Existing experiments already measure gravitational acceleration of cold atoms
and BECs with extreme precision:

| Experiment | Precision | What it measures |
|-----------|-----------|-----------------|
| Stanford atom interferometer | Δg/g ~ 10⁻⁹ | Free-fall of cesium atoms |
| MICROSCOPE satellite | Δη ~ 10⁻¹⁵ | Equivalence principle violation |
| AION/MAGIS | Planned Δg/g ~ 10⁻¹³ | Atom interferometry over 100m baseline |

**Source:** [Atom-interferometry constraints on dark energy — Science](https://www.science.org/doi/abs/10.1126/science.aaa8883);
[Testing sub-gravitational forces — Nature Physics](https://www.nature.com/articles/nphys4189)

The specific PDTP test: compare gravitational response of:
- Same atoms, same mass, same temperature
- One sample in a coherent BEC state, one in a thermal state
- Look for any difference in free-fall acceleration

### What confirms PDTP

Any measurable difference in gravitational acceleration between coherent
(BEC) and incoherent (thermal) matter of the same species and mass.

### What kills PDTP

If BEC and thermal matter fall identically to the precision of the
experiment, PDTP's phase-coupling picture must be modified. Specifically,
it means the "phase" in α = cos(ψ − φ) cannot be the quantum mechanical
phase of the matter wave.

**Important caveat:** option (b) above (automatic phase-locking) predicts
that both BEC and thermal matter phase-lock independently, giving α ≈ 1
for both. In this case, the test would show **no difference** — which
doesn't kill PDTP, it just confirms automatic locking. This makes
Prediction 3 harder to falsify than Predictions 1 and 2.

### Current status

No experiment has specifically compared BEC vs thermal gravitational
response. Equivalence principle tests (MICROSCOPE) find no violation
at 10⁻¹⁵ level, but these compare different materials, not different
quantum states of the same material.

---

## Prediction 4: Screened Fifth Force from Phase Coupling

### What PDTP predicts

If spacetime is a condensate with phase stiffness κ, there should be a
**scalar force** mediated by the phase field φ — in addition to the
tensor gravitational force from the metric.

This scalar force has a characteristic range determined by the mass of
the breathing mode:

```
Range: λ_scalar = ℏ / (m_breathing × c)                        (Eq. F.4)
       = 2πc / ω_gap

Force: F_scalar ∝ (1/r²) × exp(−r/λ_scalar)                   (Eq. F.5)
```

**Source:** [Fifth force — Wikipedia](https://en.wikipedia.org/wiki/Fifth_force);
Yukawa potential for massive mediator.

At distances r ≪ λ_scalar: the scalar force adds to gravity (effective
G is larger). At distances r ≫ λ_scalar: the scalar force is screened
(exponentially suppressed), and only tensor gravity remains.

### What GR predicts

No fifth force. Gravity is purely tensor (spin-2). Newton's G is the same
at all distances (no distance-dependent correction).

### How to test

**Short-range gravity experiments:**

| Experiment | Range tested | Current limit on extra force |
|-----------|-------------|----------------------------|
| Eöt-Wash torsion balance | > 50 μm | |α_5th| < 10⁻² at 100 μm |
| Casimir force experiments | 0.1–10 μm | Constraints on Yukawa coupling |
| Atom interferometry | Atomic scale | Best constraints on chameleon/symmetron |
| Neutron interferometry | Nuclear scale | Constraints on short-range forces |

**Source:** [Searching for screened scalar forces with atom interferometers](https://arxiv.org/html/2511.09750);
[Testing screened scalar-tensor theories with atomic clocks](https://arxiv.org/html/2410.17292)

### What confirms PDTP

Detection of a distance-dependent deviation from 1/r² gravity at short
range, consistent with a Yukawa profile (exponential cutoff at range
λ_scalar).

### What kills PDTP

If gravity is exactly 1/r² down to arbitrarily short distances (with no
Yukawa correction), the breathing mode either has zero coupling to matter
or infinite mass (no propagation range). This doesn't kill all of PDTP
but severely constrains the scalar sector.

### Current status

No fifth force detected. Current experiments constrain any Yukawa-type
force to be weaker than ~1% of gravity at distances > 50 μm. This is
consistent with PDTP if λ_scalar < 50 μm (which means the breathing
mode mass is > ~4 meV).

---

## Prediction 5: Dark Energy Equation of State w(z)

### What PDTP predicts

Dark energy arises from slow phase drift between matter and spacetime
condensate (Part 25). The equation of state parameter follows the CPL
parametrization:

```
w(z) = w₀ + w_a × z/(1+z)                                     (Eq. F.6)

where:
w₀ = (ε₀ − 1)/(ε₀ + 1)
w_a = −(1 − w₀²)/2 × (m + 3Ω_m)
ε₀ = g_eff(today) / (9H₀²)
```

**Source:** Part 25, dark_energy_phase_drift.md

The self-consistency condition (Part 26) gives m = 6ε ≈ 0.57, predicting:

```
w₀ ≈ −0.92    (with ε₀ ≈ 0.05)

> **Note (T91, 2026-12-25, review P7, user-approved):** this w₀ comes from φ₋'s slow roll (Part 119:
> w = −1 + 2ε ≈ −0.9). It does not contradict Part 117's "w = −1 today", which refers only to
> the early-dark-energy quartic term switching off. PDTP's φ₋ cannot cross below w = −1,
> while DESI-based fits tend to prefer w₀ > −1 with w crossing −1 in the past (phantom side);
> that tension is real and is tracked as TODO_05 T53 (phantom crossing).
w_a ≈ −0.02
```

And a **consistency line** (falsifiable relation between w₀ and w_a):

```
w_a = −(1 − w₀²)/2 × R        where R = m + 3Ω_m              (Eq. F.7)
```

### What GR + Λ predicts

Cosmological constant: w = −1 exactly, at all redshifts. w_a = 0.

### How to test

**Current and upcoming surveys:**

| Survey | Measures | Status |
|--------|---------|--------|
| DESI (Dark Energy Spectroscopic Instrument) | w₀, w_a from BAO | DR2 released — hints w₀ > −1 |
| Euclid | w(z) from weak lensing + BAO | Operating, first results 2025 |
| Rubin Observatory (LSST) | w(z) from Type Ia supernovae | First light 2025 |
| Roman Space Telescope | w(z) from multiple probes | Launched 2026-08-30; first images/data expected early 2027 |

### What confirms PDTP

If w₀ > −1 (as DESI DR2 hints) and w_a follows the PDTP consistency line
R = m + 3Ω_m with the predicted m ≈ 0.57.

### What kills PDTP

If w = −1.000 exactly (cosmological constant), with w_a = 0 to high
precision. This would mean dark energy has no dynamics — inconsistent
with PDTP's phase-drift picture.

Also killed if: w < −1 (phantom dark energy). PDTP's canonical scalar
field gives a **hard bound** w ≥ −1.

### Current status

DESI DR2 data show mild preference for w₀ > −1 (about 2-3σ), consistent
with PDTP. Not yet conclusive. More data from DESI, Euclid, and Rubin
will tighten constraints over the next 2-5 years.

---

## Prediction 6: Lattice Spacing at Planck Scale

### What PDTP predicts

If spacetime is a lattice with spacing a, then:
- Below the Planck length (a ~ ℓ_P ≈ 1.6 × 10⁻³⁵ m), the concept of
  "continuous space" breaks down
- There should be a maximum energy for gravitons/GWs (the lattice cutoff):
  E_max = ℏc/a ~ E_Planck ≈ 1.2 × 10¹⁹ GeV

```
Maximum GW frequency: f_max = c/a ~ c/ℓ_P ≈ 1.9 × 10⁴³ Hz    (Eq. F.8)
```

More practically: the GW dispersion relation should deviate from ω = ck
at very high frequencies (near the lattice cutoff), showing the sinusoidal
dispersion of a lattice:

```
ω = (2c/a) sin(ka/2)                                           (Eq. F.9)
```

instead of the linear ω = ck expected from GR.

**Source:** [Dispersion relation — Wikipedia](https://en.wikipedia.org/wiki/Dispersion_relation)
(lattice dispersion); Part 28, tensor_gw_lattice.md §6.1.

### What GR predicts

Spacetime is continuous down to arbitrarily small scales. No lattice
cutoff, no modified dispersion relation.

### How to test

**Gamma-ray burst dispersion:** if photons (or gravitons) at different
energies travel at slightly different speeds due to lattice dispersion,
high-energy photons from distant gamma-ray bursts should arrive at
slightly different times than low-energy photons.

**Source:** Fermi-LAT observations of GRB 090510 already constrain
Planck-scale dispersion: |ΔE/E| × (E/E_Planck) < 1 for first-order
corrections.

### What confirms PDTP

Energy-dependent arrival times consistent with lattice dispersion
relation ω = (2c/a)sin(ka/2).

### What kills PDTP

If spacetime is provably continuous below the Planck scale (no energy-
dependent dispersion seen to arbitrary precision). However, the lattice
spacing could be smaller than ℓ_P, pushing the signal below current
sensitivity.

### Current status

No Planck-scale dispersion detected. Current constraints are consistent
with a lattice spacing a ≤ ℓ_P but don't rule it out.

---

## Prediction 7: Environment-Dependent Scalar Mass (phi_-)

### What PDTP predicts

The two-phase Lagrangian (Part 61) produces a scalar field φ_- = (φ_b − φ_s)/2
that is **massless in empty space** but **gains mass near gravitational sources**.

```
[ASSUMED] Two-phase Lagrangian:
  L = +g cos(ψ − φ_b) − g cos(ψ − φ_s)

[DERIVED] Potential for φ_-:
  V(φ_-) = −2g Φ sin(φ_-)
  where Φ = GM/(rc²) is the local gravitational potential

[DERIVED] Equilibrium at φ_- = π/2 (not 0):
  V'(π/2) = 0, V''(π/2) = 2gΦ > 0 (stable)

[DERIVED] Mass of φ_- at equilibrium:
  m²(φ_-) = g Φ                                             (Eq. F.10; corrected Part 157, was 2gΦ)
```

**Source:** Part 61, two_phase_lagrangian.py; Part 62, reversed_higgs.py

| Environment | Φ = GM/(rc²) | m(φ_-) |
|------------|-------------|--------|
| Vacuum | 0 | 0 (massless, Goldstone-like) |
| Earth surface | ~7 × 10⁻¹⁰ | **unresolved** — see note |
| Neutron star | ~0.2 | **unresolved** — see note |

> **Table corrected (T91, 2026-12-25, review P8, user-approved).** The old rows (2 × 10⁻⁶ eV laboratory,
> 106 eV Earth, 5.8 keV Sun, 1.8 MeV neutron star, 2.0 MeV horizon) are **withdrawn**: they used
> m² = 2gΦ and a coupling with the wrong units (TODO_05 T68), and two rows gave different masses
> for the same Φ. Two "corrected" absolute values are now on record and they **disagree by about
> 13 orders of magnitude**:
>
> - ω_φ = √(gΦ) with Part 94's g (Eq 94.10, ×1/√2 per Part 157): **≈ 22.4 GeV** at Earth;
> - E = ℏω_gap√Φ (T68 units audit, ×1/√2 per Part 157): **≈ 3 × 10¹⁴ GeV** at Earth.
>
> They use different definitions of g, which is exactly the open TODO_05 T72 question
> (g = ω_gap vs g = ω_gap²/2). Until T72 is settled, only the **form** m² ∝ Φ (massless in
> vacuum, heavier near matter) is a prediction; the absolute mass is not.

### What GR predicts

No such field exists. GR has no environment-dependent scalar.

### What chameleon theories predict

Chameleon fields (Khoury & Weltman 2004) are the closest existing analogue,
but they couple to **local matter density ρ**, not gravitational potential Φ.
This is a crucial difference — see Prediction 8.

**Source:** Khoury & Weltman (2004), Phys.Rev.Lett. 93, 171104

### How to test

Sub-millimeter gravity experiments near massive objects. The φ_- field
modifies the force law at distances comparable to its Compton wavelength
λ = ℏc/m(φ_-).

On Earth: λ ~ 2 nm (below current torsion balance sensitivity at ~50 μm).
In space (low Φ): λ grows — could become detectable for low-orbit experiments.

### What confirms PDTP

Detection of a scalar force whose range **increases with distance from massive
objects** (opposite to what chameleon models predict).

### What kills PDTP

If precise sub-mm experiments show no scalar force at ANY scale, and if
sensitivity reaches below the PDTP-predicted coupling strength. Note: the
coupling is proportional to Φ, so detection is easier near massive objects.

### Current status

No experiment has specifically tested for a potential-dependent (rather than
density-dependent) scalar mass. Existing fifth-force experiments constrain
density-coupled scalars but not potential-coupled ones.

### SM compatibility

φ_- is a gauge singlet (does not carry SU(3)×SU(2)×U(1) charges). It couples
to gravity only through the gravitational potential Φ. It does not modify
electroweak symmetry breaking, QCD confinement, or any SM particle masses.
Compatible with SM.

---

## Prediction 8: Hollow Shell Distinguishing Test

### What PDTP predicts

Inside a hollow massive shell (e.g., thick lead sphere):
- Local matter density: ρ = 0 (vacuum inside)
- Gravitational potential: Φ = GM/(Rc²) > 0 (shell theorem: constant, nonzero)

Therefore:
- **Chameleon field:** massless inside (ρ = 0 → no screening → long-range force)
- **PDTP φ_-:** massive inside (Φ > 0 → m² = gΦ → short-range, screened) [corrected Part 157; was 2gΦ]

```
[DERIVED] Shell interior:
  Chameleon: m_cham(inside) = 0     → long-range fifth force    (Eq. F.11)
  PDTP φ_-: m_phi(inside) = √(gΦ) → short-range, Yukawa-type  (Eq. F.12; corrected Part 157, was √(2gΦ))
```

**Source:** Part 62, reversed_higgs.py; chameleon comparison section

### How to test

Place a torsion balance or atom interferometer inside a massive hollow shell.

- If a **long-range** fifth force is detected: consistent with chameleon,
  inconsistent with PDTP φ_-
- If the fifth force is **short-range/absent**: consistent with PDTP φ_-,
  inconsistent with chameleon

**Source:** Adelberger et al. (2003), Ann.Rev.Nucl.Part.Sci. 53, 77
(sub-mm gravity experiments)

### What this test establishes

*(Reworded T91, 2026-12-25, review P9, user-approved: a null result inside a shell does NOT
confirm PDTP, because General Relativity also predicts no long-range force there, and the
external potentials of Earth, Sun and galaxy exceed the shell's own. What the test can do is
**exclude a chameleon**. Only the short-range Yukawa force below is PDTP-specific, and its
range depends on the unresolved φ₋ mass, Prediction 7.)*

No long-range fifth force inside the shell, but a short-range Yukawa-type
force detectable at distances < ℏc/√(gΦ) (corrected Part 157; √2 longer than the former ℏc/√(2gΦ)).

### What kills PDTP

Long-range fifth force detected inside the shell (chameleon behavior, not
PDTP φ_- behavior).

### Current status

No experiment has been performed specifically inside a hollow shell to
distinguish potential-coupled from density-coupled scalars. This is a
**clean, decisive test** that could be done with existing technology.

### SM compatibility

Test is purely gravitational — no SM interactions involved. Compatible.

---

## Prediction 9: Effective G Doubling (G_eff = 2 G_bare)

### What PDTP predicts

At the φ_- = π/2 equilibrium, the effective gravitational coupling includes
contributions from both the bulk (+cos) and surface (-cos) channels:

```
[DERIVED] At equilibrium φ_- = π/2:
  g_eff = 2g sin(φ_-) = 2g                                  (Eq. F.13)

[DERIVED] Therefore:
  G_measured = 2 × G_bare                                    (Eq. F.14)
```

The measured value of Newton's constant (G = 6.674 × 10⁻¹¹ m³ kg⁻¹ s⁻²)
already includes this factor of 2. The "bare" gravitational coupling is
half of what we measure.

**Source:** Part 62, reversed_higgs.py

### How to test

If φ_- can be driven away from its π/2 equilibrium (e.g., by rapid
oscillation or in a low-Φ environment where the potential is nearly flat),
G_eff should change.

Roll time on Earth: ~10⁻¹⁸ s — φ_- returns to equilibrium almost
instantaneously. Driving it away requires oscillation faster than this.

In deep space (Φ → 0): the potential becomes flat, φ_- is free, and
G_eff could differ from the terrestrial value. This predicts a
**location-dependent Newton's constant**.

### What GR predicts

G is a universal constant, the same everywhere.

### What confirms PDTP

Any measurement showing G varies with gravitational environment (not just
systematic error). Specifically: G measured in low-Φ environment differs
from G measured on Earth.

### What kills PDTP

If G is constant to arbitrary precision across all environments. Current
measurements already constrain ΔG/G < 10⁻⁵ (but all are performed in
similar-Φ environments).

### Current status

Laboratory measurements of G vary by ~10⁻⁴ across experiments (the
"G measurement discrepancy"). This is usually attributed to systematic
errors, but PDTP offers an alternative explanation: different experiments
have slightly different effective Φ at the test mass location.

**Caveat:** This is a [SPECULATIVE] interpretation of the G discrepancy.
The systematic-error explanation is more likely.

### SM compatibility

G doubling affects only gravitational coupling. SM interactions are
unmodified. Compatible.

---

## Prediction 10: phi_- Resonant Frequency Depends on Local Potential

### What PDTP predicts

The oscillation frequency of φ_- around its equilibrium depends on the
local gravitational potential:

```
[DERIVED] Resonant frequency:
  ω(φ_-) = √(2g Φ)                                          (Eq. F.15)

  where Φ = GM/(rc²) is the local gravitational potential
```

This means a resonant cavity tuned to detect φ_- oscillations would need
to be retuned depending on its distance from a massive object.

**Source:** Part 62, reversed_higgs.py

| Location | Φ | ω(φ_-) | Frequency |
|---------|---|--------|-----------|
| Earth surface | 7 × 10⁻¹⁰ | ~10¹⁶ rad/s | ~10¹⁶ Hz |
| Solar orbit | 10⁻⁸ | ~10¹⁷ rad/s | ~10¹⁷ Hz |
| Neutron star | 0.2 | ~10²² rad/s | ~10²² Hz |
| Black hole horizon (exact, not weak-field) | -- | ω_gap = √(2g) | see below |

**Horizon special case [Part 113, Eq 113.7b, PDTP Original]:** the weak-field
formula ω = √(gΦ) (corrected Part 157; was √(2gΦ)) breaks down at the horizon (Φ is not small there). The
exact strong-field result is m²(φ_-)|_{r_S} = ω_gap² = 2g — **φ_- and the
tensor breathing mode become the same excitation at the horizon.** This
sharpens the test: a resonant detector tuned to ω_gap near a black hole
horizon would be probing φ_- and the breathing mode simultaneously, not two
independent signals.

> **CORRECTED 2026-09-28 (Part 157, TODO_04 T83j — CLAUDE OPUS 5.5; user-approved
> fixes session):** with φ₋'s inertia 2, the horizon value is m²(φ₋)|_{r_S} = g,
> not 2g, so it does **not** equal ω_gap² = 2g. Eq 113.7b is withdrawn and the
> "same excitation at the horizon" sharpening above is **not supported** as
> stated (frequencies differ by √2). See
> [phi_minus_mass_correction.md](phi_minus_mass_correction.md).

### How to test

A resonant detector (analogous to resonant bar GW detectors) placed at
different distances from a massive object should show a shift in the
resonant frequency of any detected scalar signal.

### What GR predicts

No scalar field, no resonance, no potential-dependent frequency.

### What confirms PDTP

Detection of a resonant scalar signal whose frequency shifts with
gravitational potential as ω ∝ √Φ.

### What kills PDTP

No scalar resonance at any frequency, with sensitivity sufficient to
rule out the PDTP coupling strength.

### Current status

No experiment designed for this test. Frequencies are extremely high
(10¹⁶ Hz on Earth), making direct detection very challenging.

### SM compatibility

φ_- is a gravitational-sector field. Does not couple to SM gauge bosons
or fermions directly. Compatible.

---

## Prediction 11: Biharmonic Gravity at Long Range

### What PDTP predicts

The two-phase system (Part 61) produces a modified gravitational field
equation that is **fourth-order** (biharmonic), not second-order (Poisson):

> **CORRECTED 2026-09-28 (Part 155, TODO_04 T83c — CLAUDE OPUS 5.5; user-approved
> edit).** Eq. F.16 as originally stated (∇⁴Φ + 4g²Φ = 4g²ψ) does not follow from
> the two-phase Lagrangian (inertia slip + algebra sign slip). Eq. F.17 is
> withdrawn: the corrected equation has no 1/r (Poisson) regime at any range.
> See [biharmonic_rederivation.md](biharmonic_rederivation.md).

```
[DERIVED, corrected Part 155] Two-phase static equation (fixed ψ):
  ∇⁴φ₊ − g² φ₊ = −g² ψ                                     (Eq. F.16)

  where φ₊ = gravity-mode phase, ψ = matter phase (prescribed source),
  g = bare coupling = 1/a₀² (m⁻²)

[NEGATIVE, Part 155] Short range (r << L_bih):             (Eq. F.17, WITHDRAWN)
  Point-source field = 1/(8πκ) − r/(8π) + … (constant + linear), NOT 1/r;
  does not reduce to Poisson.

[DERIVED, Part 155] Long range (r >> L_bih):
  Field ~ cos(r/a₀)/(8π g r) — undamped ripple of wavelength 2π a₀
  L_bih = a₀ (= ℓ_P for m_cond = m_P)
```

**Source:** Part 61, two_phase_lagrangian.py (weak_field_limit section);
corrected in Part 155, t83c_biharmonic.py

### What GR predicts

Poisson equation ∇²Φ = −4πGρ. No fourth-derivative corrections.

### How to test

Long-range precision gravity measurements: galaxy rotation curves,
gravitational lensing, large-scale structure. If L_heal is very small
(~ℓ_P), the correction is undetectable at all practical scales.

If L_heal is larger (galactic scales), biharmonic corrections could
explain flat rotation curves without dark matter.

### What confirms PDTP

Gravitational deviations from 1/r² at large scales that follow a
biharmonic (not MOND-like) profile.

### What kills PDTP

If gravity is exactly 1/r² at all scales where the biharmonic correction
should be detectable. Note: if L_heal ~ ℓ_P, this prediction is
unfalsifiable at current precision.

### Current status

**NOT CURRENTLY A VIABLE TEST (Part 155, 2026-09-28).** The corrected
equation has no Newtonian regime to deviate from, and for m_cond = m_P its
only long-range feature is a Planck-wavelength ripple that averages to zero
over any measurable distance. It could become a test again only if (a) T83
sub-task 83i supplies a mass-proportional source for the 1/r field, and (b)
m_cond is far below the Planck mass, making L_bih = a₀ macroscopic — in
which case the signature would be a spatially *oscillating* force
correction, not a MOND-like one. (Historical text above: "rotation curves"
reading already failed by ~54 orders, T77/Part 145.)

### SM compatibility

Modifies gravitational sector only. SM particle physics unaffected.
Compatible.

---

## Prediction 12: QCD String Tension from PDTP Condensate

### What PDTP predicts

PDTP's lattice gauge model (Parts 38–41: standard Wilson plaquette action with
coupling K_NAT = 1/(4π)) predicts the QCD string tension:

*(Reworded 2026-11-30 with user approval, Part 160 / T83f: this is a lattice
gauge theory, distinct from the Part 37 site-field Lagrangian, whose coupling
Re[Tr(Ψ†U)]/3 only shares the Wilson action's trace form. Numbers and test
unchanged.)*

```
[DERIVED] Strong-coupling formula (Part 38):
  σ_SC = ln(2N/β) × (ℏc/a₀)²                               (Eq. F.18)

  where N=3 (SU(3)), β = K_NAT = 1/(4π), a₀ = ℏ/(m_cond c)

[DERIVED] Result:
  σ_PDTP = 0.173 GeV²                                       (Eq. F.19)
  σ_QCD = 0.18 GeV² (measured)
  Ratio: 0.96 (4% off)
```

> **Note (T91, 2026-12-25, review P10, user-approved):** σ scales as the square of the chosen
> condensate scale (a₀ = ℏ/(m_cond c)). m_cond is *chosen* near the QCD scale, not predicted.
> Across a plausible range: 180 MeV → σ ≈ 0.14 GeV²; 200 MeV → 0.173; 220 MeV → 0.21;
> 250 MeV → 0.27 GeV². The 4% agreement therefore depends on that choice.

**Source:** Part 38, su3_lattice.py; Creutz (1980) Phys.Rev.D 21 for SC formula

### What standard QCD predicts

σ_QCD ≈ 0.18 GeV² (from quenched lattice QCD at physical beta).
This is a well-established result.

### How to test

This is already testable — compare PDTP's strong-coupling prediction to
established lattice QCD results. The 4% gap should close with GPU
simulations at physical beta (β=6.0, N≥16) — Part 42.

### What confirms PDTP

GPU lattice at physical beta reproduces σ ≈ 0.18 GeV² from the PDTP
Wilson action with K_NAT = 1/(4π).

### What kills PDTP

If the PDTP Wilson action at K_NAT = 1/(4π) gives a string tension
significantly different from QCD at physical beta (after proper
continuum extrapolation).

### Current status

Strong-coupling result: 4% off (encouraging). Physical beta (CPU, N=4):
insufficient box size. GPU N≥16 needed (Part 42, next task).

### SM compatibility

Uses standard Wilson action (same as lattice QCD). The only PDTP input
is K_NAT = 1/(4π) as the coupling constant. If this reproduces QCD, it
is fully compatible with SM.

---

## Prediction 13: Planck-Vortex Dark Matter Requires Detectable CMB Tensor Modes

### What PDTP predicts

Part 116 selected the dark matter winding number: n = 1, so

```
[DERIVED, given the bare-vortex premise of Part 96 D3]
  m_DM = m_P = 1.22 × 10^19 GeV   ("Planck vortex relic")     (Eq. F.20)

[DERIVED, NEGATIVE] Kibble-Zurek formation at the Planck epoch +
  ≥ 60 e-folds of inflation under-produces relics by ~50 orders
  of magnitude (monopole-problem logic).                       (Eq. F.21)
```

Therefore the observed abundance (Ω_DM ≈ 0.27) must be produced AFTER
inflation, at reheating. Super-heavy gravitational-only DM production at
reheating (PIDM class; Garny, Sandora & Sloth 2016, PRL 116 101302)
requires high-scale inflation — which implies a primordial
tensor-to-scalar ratio r large enough for next-generation CMB experiments.

**Assumptions:** DM = bare U(1)-only condensate vortex (Part 96 D3);
production at preheating via defect formation [SPECULATIVE — the
gravitational particle channel alone already excludes m > 0.01 m_P].

**Source:** Part 116, `dm_winding_selection.py` (12/12 Sudoku);
`dm_winding_selection.md`; Part 118 corrected σ/m = 4πG²m_DM/v⁴.

### What standard cosmology predicts

No specific link between the DM mass and r. WIMP/axion models are
compatible with unobservably small r.

### How to test

LiteBIRD and CMB-S4 will reach σ_r ~ 0.001 (2030s). Measure r.

### What confirms PDTP

Detection of primordial tensor modes (r ≳ 0.001-0.01) is CONSISTENT
with (not proof of) the Planck-vortex scenario. Additional consistency:
continued null results in all direct-detection experiments (σ/m =
5.2 × 10^-49 m²/kg is undetectable by design).

### What kills PDTP (this mechanism)

A robust null result for tensor modes (r below ~10^-3) removes
high-scale inflation and with it the only viable production channel —
Planck-vortex dark matter would be dead. (The vortex picture of DM
could survive only with a new, non-inflationary production mechanism.)

### Current status

BICEP/Keck 2021: r < 0.036 (95% CL) — still allows the scenario.
Open: preheating defect yield (Part 116 O2) not yet computed.

### SM compatibility

The n = 1 vortex is a gauge singlet (no SU(3)×SU(2)×U(1) charges) —
that is precisely WHY it is dark. No SM modification involved.

---

## Prediction 14: Transient Early Dark Energy from Incomplete Phase Locking

### What PDTP predicts

Part 117: while phase locking is incomplete (ψ − φ_+ = π/2 − β with
β ≠ 0, the generic early-universe state), integrating out the gravity
mode φ_+ generates an effective positive quartic for φ_-:

```
[DERIVED, SymPy-verified]
  λ₄ = g² sin²(β) / (3 k̄²)  >  0                            (Eq. F.22)
     = (g/3) sin²(β)   at the gap scale k̄² = g
  [corrected Part 157: prefactor was 2g², gap k̄² = 2g; value at gap unchanged]

[VERIFIED] λ₄ → 0 identically as β → 0 (full lock, today)    (Eq. F.23)
```

This is exactly the stiffening term Early Dark Energy needs (Part 88),
and it switches itself off as locking completes. PDTP therefore predicts:

- IF the Hubble tension is real physics: w(z) deviates from −1 around
  matter-radiation equality (z ~ 3000), with amplitude ∝ sin²β(z),
  and returns to w = −1 today WITHOUT tuning.
- IF the tension is systematics: β(z) was already negligible by z ~ 3000
  and no deviation will be seen.

**Assumptions:** gradient-dominated stiffness (k̄² >> potential part);
locking history β(z) not yet derived — amplitude is OPEN, shape is fixed.

**Source:** Part 117, `phi_minus_quartic.py` (10/10 Sudoku);
`phi_minus_quartic.md`; sharpens Part 88 Eq 88.14 fork.

### What ΛCDM predicts

w = −1 at all redshifts; no EDE component; Hubble tension unexplained
(or attributed to systematics).

### How to test

DESI DR2 + CMB-S4 joint w(z) constraints; EDE searches in CMB damping
tail (already constrained by ACT/SPT). The PDTP-specific signature:
the EDE component must DECAY to zero by low redshift on its own
(self-switching), unlike axion-EDE models that require a tuned
oscillation onset.

### What confirms PDTP

An EDE detection whose redshift profile tracks a monotonically
decreasing β(z) (locking completing over time), with w → −1 at z = 0.

### What kills PDTP (this mechanism)

(a) Hubble tension confirmed real AND EDE excluded as its resolution;
or (b) an EDE detection whose profile cannot be matched by any
monotonic β(z) (e.g., late-time EDE recurrence).

### Current status

DESI 2024: 4.2σ hint of evolving w (consistent). Hubble tension ~5σ.
Open: derive β(z) from the two-phase cosmological equations (Part 117 O1).

### SM compatibility

φ_- is a gauge-singlet gravitational-sector scalar; the induced term is
an EFFECTIVE potential from the existing two-phase Lagrangian — no new
fundamental field or SM coupling is introduced.

---

## Prediction 15: Gravitational Brewster Angle (Polarization-Dependent Reflection)

### What PDTP predicts

At a density interface (e.g. a neutron star surface, or an accretion disk
boundary), an incident GW's breathing-mode ("x", TM-equivalent) polarization
has a specific angle of **total transmission, zero reflection**:

```
[DERIVED, SymPy VERIFIED]
  tan(theta_B) = n2/n1 = alpha1/alpha2                       (Eq. F.24)
```

The tensor ("+", TE-equivalent) polarization has **no such angle** — it always
partially reflects at a real interface (r_+ = 0 would require n1 = n2, i.e.
no interface at all). This creates a **polarization-dependent split**:

```
[PDTP Original]
  delta_theta_B = theta_B,tensor - theta_B,breathing          (Eq. F.25)
```

**Numerical results** (Part 108):
- Galaxy cluster (Φ/c² ~ 10⁻⁵): θ_B = 45.0003°, deviation ~1 arcsec
- Neutron star surface (α = √0.75): θ_B = 49.1°, **deviation 4.1°** — large
  and in principle resolvable
- Near ω_gap (hypothetical, mode-splitting maximal): deviation ~12.4°

**Source:** Part 108, `t4_brewster_gw.py` (5/5 SymPy, 12/12 Sudoku);
`brewster_gw.md`.

### What GR predicts

No scalar/breathing mode exists in GR, so there is no polarization-selective
transmission angle at all — any GW crossing a density interface reflects by
the same (generally nonzero) amount regardless of incidence angle.

### How to test

Multi-detector GW polarization analysis for a source whose wave path is known
to cross a density interface (e.g. a signal grazing a neutron star, or exiting
through a stellar surface during core collapse) — look for an angle-dependent,
polarization-selective transmission/reflection asymmetry matching Eq. F.24.

### What confirms PDTP

Detection of a polarization-selective transmission angle matching
tan(θ_B) = α1/α2 for the relevant density contrast.

### What kills PDTP

GW polarizations transmit/reflect identically at all interface angles (no
discriminating angle found) — would indicate no breathing mode exists, or
the acoustic-metric refractive-index picture (Part 98) is wrong.

### Current status

Requires first detecting the breathing/scalar mode (Prediction 1) and a
suitable natural interface. No dedicated experiment yet; the theory is
complete (5/5 SymPy, 12/12 Sudoku, Part 108).

### SM compatibility

Purely gravitational-sector wave-optics result (Fresnel equations applied to
the PDTP acoustic metric); no SM coupling.

---

## Prediction 16: Leidenfrost Critical Exponents for Phase Decoupling

### What PDTP predicts

As the phase mismatch Δ = ψ − φ approaches π/2 — the point where the phase
stiffness V''(Δ) = g·cos(Δ) vanishes (the "Leidenfrost point" of decoupling,
Part 99/110) — the system shows power-law critical behavior with specific,
computed exponents (ε = distance from the critical point):

```
[DERIVED, SymPy VERIFIED]
  order parameter:  alpha = cos(Delta) ~ eps^beta,   beta = 1        (Eq. F.26)
  correlation length: xi_phi ~ eps^(-nu),             nu = 1/2        (Eq. F.27)
  susceptibility (GW noise): S ~ eps^(-gamma),         gamma = 1      (Eq. F.28)
```

**(β, ν, γ) = (1, 1/2, 1)** — a NON-equilibrium, laser-threshold-like
universality class, not standard equilibrium Ising/XY (there is no
spontaneous symmetry breaking here; it is a driven-system crossover).

**Source:** Part 110, `t6_leidenfrost_tan.py` (6/6 SymPy, 12/12 Sudoku);
`leidenfrost_tan.md`.

### What GR predicts

No decoupling transition exists in GR — gravity has no "off" state, so there
is no critical point and no exponents to compare.

### How to test

This specific exponent triple is the PDTP-distinctive signature. A lab analog
system engineered to approach a phase-locking/decoupling critical point (BEC,
superfluid, or Josephson-junction-array phase-locking experiment) could
measure (β, ν, γ) directly and compare against PDTP's predicted values versus
alternative universality classes (e.g. mean-field Ising gives different
exponents).

### What confirms PDTP

Measured critical exponents matching (1, 1/2, 1) in an analog decoupling
experiment.

### What kills PDTP

Measured exponents matching a different known universality class (e.g.
mean-field Ising) — would indicate the decoupling transition is not the
laser-threshold-like driven crossover PDTP predicts, undermining the Part
29/71 decoupling-energy mechanism as currently modeled.

### Current status

No experiment yet; theoretical result only (6/6 SymPy, 12/12 Sudoku, Part
110). Connects directly to Goal 2 (decoupling engineering) — these exponents
describe HOW the decoupling transition behaves as ΔV = g is approached.

### SM compatibility

Purely gravitational-sector critical phenomenon (the "condensate" being
probed is the spacetime phase field itself); no direct SM coupling.

---

## Prediction 17: Cosmic Birefringence from φ₋ — Size Set by C, Shape by Thawing (conditional; revised Part 164)

**Added 2026-11-07 with user approval** (Part 159, TODO_05 T84). **Revised 2026-12-29 with user
approval** (Part 164, TODO_04 T98, CLAUDE OPUS 5.5). The original "θ_CB = 0 from a static vacuum"
assumed the φ₋ displacement ~10⁻⁷⁰ rad, an underived placeholder. Part 164 shows that this
placeholder is incompatible with φ₋ being the dark energy, so the prediction is restated for
both possibilities.

**Conditional:** this applies only *if* a PDTP phase couples to photons through the axion-type
term (Part 159, option c; the only option of three that keeps PDTP's shift symmetry). PDTP as
written has no photon coupling (C = 0), and then β = 0.

### What PDTP predicts

The rotation of the polarization plane for light from a source at redshift z is

```
[DERIVED, SymPy VERIFIED, Part 159 Eq 159.10]
  beta(z) = (alpha C / 4 pi) * [phi_-(today) - phi_-(z)]            (Eq. F.29)
```

$$
\beta(z) = \frac{\alpha C}{4\pi}\,\Delta\phi_-(0\to z)
$$

φ₊ (gravity) is locked and static (Eq. F.30), so only φ₋ can contribute. Part 164 computed the
φ₋ roll by integrating its field equation in an expanding universe, using PDTP's stiffness
f₋ = 2√2 M̄_P (inertia 2), its cosine potential 2g(1 − cos δ) and the Part 119 mass
m = 0.923 H₀. There are two cases, and which one PDTP is in is **an open decision** (TODO_04 T98
follow-up i):

**Case SA: φ₋ is the dark energy.** [COMPUTED, Part 164, 13/17 Sudoku]

```
  initial displacement           delta_i = 0.86 rad
  roll since recombination       Delta phi_- = 0.086 rad
  beta_CMB = 0.0029 deg * C                                         (Eq. F.30a)
  beta(z = 0.5) / beta_CMB = 0.58   (0.51 - 0.59 for every phi_- mass)   (Eq. F.30b)
  floors: C >= 5.4 (angle can roll at most pi/2); m_phi_- >= 0.37 H_0   (Eq. F.30c)
```

$$
\beta_{\rm CMB} \approx 0.0029^\circ \times C,\qquad \frac{\beta(z=0.5)}{\beta_{\rm CMB}} \approx 0.58
$$

**Case SB: a constant Λ is the dark energy and φ₋ is nearly static.** β → 0 as the
displacement → 0 (θ_CB = 0 for the old 10⁻⁷⁰ rad value). The ratio 0.58 is unchanged if any
twist is seen.

**Plain English:** if φ₋ is the dark energy, it has rolled about 5° since the CMB was emitted,
and most of that roll happened recently. How much that twists light depends on a coupling
strength C that PDTP cannot yet calculate. The *timing* doesn't depend on C: galaxies about
5 billion light-years away should show roughly 58% of the CMB's twist.

**Source:** Part 159 (`t84_pmf_scoping.py`, formula); Part 164 (`t98_birefringence_roll.py`,
roll, ratio, floors); `birefringence_phi_minus_roll.md`. Agrees in scaling with Fujita et al.
(2021), arXiv:2011.11894 (a constant factor ~1.85 is unresolved).

### What GR predicts

GR plus the Standard Model: β = 0 at all redshifts. Generic thawing axion-like dark energy (e.g.
Fujita et al. 2021) gives the same ratio of about 0.58. **So the ratio tests "thawing dark
energy", not PDTP specifically.** The PDTP-specific parts are the stiffness f₋ = 2√2 M̄_P, which
fixes the roll at 0.086 rad for the Part 119 mass, and the floors in Eq. F.30c.

### How to test

1. **Size:** the isotropic CMB EB rotation (ACT, Planck, SPT now; Simons Observatory, LiteBIRD
   and CMB-S4 next), with better polarization-angle calibration.
2. **Timing:** radio-galaxy jet-alignment rotation versus redshift (POSSUM full survey, SKA),
   compared with the CMB value.

### What confirms PDTP

**Weak:** β ≠ 0 with β(z ≈ 0.5)/β_CMB ≈ 0.5–0.6. This favours a thawing field like φ₋ (case
SA) but doesn't single out PDTP. Measuring C ≈ 99 would also require an explanation PDTP
doesn't yet have.

### What kills it

- **Case SA:** β(z ≈ 0.5)/β_CMB measured clearly outside about 0.45–0.70 (e.g. ≈ 1, meaning the
  twist is all early or all very late), while the CMB β ≠ 0 is confirmed. A thawing φ₋ could
  not then be the source.
- **Case SA:** dark energy measured to be exactly constant (w = −1 to high precision) while β ≠ 0
  is confirmed. φ₋ would then not be moving.
- **Not a kill of PDTP itself:** if the twist is confirmed, case SB ("φ₋ static, couples to
  light") is ruled out.
- A PDTP vacuum phase *spinning* at ω_gap would give θ ~ 10⁵⁷ rad, so it is excluded if the
  coupling exists (unchanged from Part 159).

### Current status

**β = 0.282° ± 0.056° (5.0σ combined; updated 2026-12-29).** ACT×Planck give 0.277° ± 0.057°
(about 4.9σ; Eskilt et al. 2026, arXiv:2608.06480). An independent POSSUM radio-galaxy
measurement gives 0.48° ± 0.35° (1.4σ alone, z ≈ 0.5); combined, 0.282° ± 0.056° (5.0σ; Brüggen
et al. 2026, arXiv:2611.31411; PDF in `assets/pdfs/2611.31411v1.pdf`). The radio data carry
about 4% of the combined weight. A common polarization-angle calibration offset remains
degenerate with β. Earlier value: Planck + WMAP 0.342° ± 0.09° (3.6σ; Eskilt & Komatsu 2022,
arXiv:2205.13962).

- **Case SA:** consistent if C ≈ 99 (79–118). The predicted radio twist 0.58 × 0.277° = 0.16°
  agrees with 0.48° ± 0.35° at 0.9σ.
- **Case SB:** in tension at about 5σ.
- **Old form (θ = 0, static vacuum):** in tension at about 5σ; superseded.

### SM compatibility

The axion-type coupling is gauge-invariant (F F̃ is a total derivative, Part 159 S5). It adds
no new particle (φ₋ already exists in PDTP), and it is CP-odd like the QCD θ-term. The required
g_φγ ≈ 1.7×10⁻²⁰ GeV⁻¹ (case SA) is about 4×10⁹ below the CAST limit. Compatible. Open: PDTP
has no charged fields to *generate* C (TODO_05 T90), so C is a free parameter, like m_cond for G.

---

## Summary: Predictions Ranked by Testability

| # | Prediction | Differs from GR? | Testable now? | Strongest test |
|---|-----------|-------------------|---------------|---------------|
| 5 | w(z) ≠ −1 (dark energy dynamics) | Yes | **Yes** | DESI, Euclid, Rubin (2025-2030) |
| 4 | Screened fifth force | Yes | **Yes** | Atom interferometry, torsion balances |
| 12 | QCD string tension from K_NAT=1/(4π) | Yes (specific coupling) | **Yes** | Lattice QCD comparison (Part 42) |
| 8 | Hollow shell: φ_- massive inside | Yes (differs from chameleon) | **Yes** | Torsion balance inside lead shell |
| 1 | Massive breathing mode GW | Yes | **Partially** | LIGO null stream; future: ET, LISA |
| 3 | Phase-dependent gravity (BEC test) | Yes | **In principle** | BEC vs thermal free-fall comparison |
| 7 | φ_- environment-dependent mass | Yes | **In principle** | Sub-mm gravity near massive objects |
| 9 | G_eff = 2 G_bare | Yes (G location-dependent) | **Difficult** | G measurements in different Φ environments |
| 11 | Biharmonic gravity at long range (corrected Part 155: ∇⁴ − g², no 1/r regime) | Yes (4th-order, not 2nd) | **Not viable as stated**; needs 83i + light m_cond | Galaxy rotation curves, lensing |
| 2 | GW birefringence | Yes | **Not yet** | Requires scalar mode detection first |
| 14 | Transient EDE from incomplete locking (self-switching w(z)) | Yes | **Yes** | DESI DR2 + CMB-S4 w(z) and EDE searches |
| 13 | Planck-vortex DM ⇒ detectable CMB tensor modes | Yes (links DM to r) | **Yes (2030s)** | LiteBIRD / CMB-S4 (σ_r ~ 0.001) |
| 10 | φ_- resonant frequency ∝ √Φ | Yes | **Very difficult** | Resonant detector near massive object |
| 6 | Planck-scale dispersion | Yes | **Barely** | Gamma-ray burst timing |
| 15 | Gravitational Brewster angle (polarization split at interface) | Yes | **Partially** | Requires scalar mode + natural density interface |
| 16 | Leidenfrost critical exponents (β,ν,γ)=(1,1/2,1) | Yes | **In principle** | Lab BEC/superfluid/Josephson analog experiment |
| 17 | Cosmic birefringence from φ₋ (conditional; revised Part 164): β_CMB ≈ 0.0029°×C if φ₋ is the dark energy; β(z≈0.5)/β_CMB ≈ 0.58 | **Yes** (GR gives 0); ratio shared with thawing axion DE | **Yes** | ACT×Planck + POSSUM 0.282° ± 0.056° (5.0σ): fits case SA with C ≈ 99; radio tomography (POSSUM/SKA); SO, LiteBIRD, CMB-S4 |

### The critical path

The most important near-term results for PDTP:

```
1. DESI/Euclid confirm w₀ > −1          → PDTP's dark energy picture survives
2. GPU lattice at β=6.0 matches σ_QCD   → PDTP Wilson action validated (Prediction 12)
3. Hollow shell experiment performed     → distinguishes φ_- from chameleon (Prediction 8)
4. Determine ω_gap (Part 29)            → tells experimentalists WHERE to look
5. High-frequency GW detector finds      → smoking gun for condensate spacetime
   scalar breathing mode above ω_gap
```

If steps 1-3 succeed, PDTP goes from "speculative framework" to "viable
candidate theory." If any of the "kills PDTP" results occur instead,
specific parts of the framework must be abandoned or revised.

### Standard Model compatibility

All 17 predictions have been checked for compatibility with the Standard
Model Lagrangian (SU(3)×SU(2)×U(1) gauge symmetry, Higgs mechanism,
particle content, conservation laws). None of the predictions contradict
established particle physics. Predictions 7-11 and 14 involve a new
gravitational-sector scalar (φ_-) that is a gauge singlet and does not
couple to SM fields directly. Prediction 12 uses the standard Wilson
action with a specific coupling constant K_NAT = 1/(4π). Prediction 13
involves a gauge-singlet topological defect (no SM charges). Predictions
15-16 are pure gravitational-sector wave-optics/critical-phenomena results
(Fresnel equations and critical exponents applied to the PDTP acoustic
metric); neither introduces any new SM coupling. Prediction 17 is conditional
on a hypothetical axion-type φ·E·B term (gauge-invariant, CP-odd, no new
particle), not part of PDTP as written; its coupling number C is a free
parameter (revised Part 164: C ≈ 99 needed if φ₋ is the dark energy).

---

## What PDTP Still Needs to Calculate

Before experimentalists can fully test these predictions, PDTP must
provide **specific numbers:**

| Quantity | Symbol | Needed for | Status |
|---------|--------|-----------|--------|
| Breathing mode mass | m_b = ℏω_gap/c² | Predictions 1, 2, 4 | Unknown — depends on coupling g and lattice inertia I |
| Lattice coupling constant | K | All predictions | Part 29 exhausted; K = 1/(4π) in natural units (Part 35) |
| Phase stiffness | κ = c²/(4πG) | Known: ≈ 1.07 × 10²⁶ Pa | Determined |
| Scalar-tensor coupling | g_scalar/g_tensor | Prediction 4 (fifth force range) | Not yet determined |
| Dark energy parameters | w₀, w_a | Prediction 5 | Depends on ε₀ (currently free parameter) |
| Condensate mass | m_cond | Predictions 7-11 | FREE PARAMETER (= m_P; all perturbative paths exhausted) |
| φ_- coupling to Φ | 2gΦ | Predictions 7-10 | g known once m_cond known |
| Biharmonic scale | L_bih = a₀ (was "L_heal ~ ℓ_P") | Prediction 11 | = ℓ_P if m_cond = m_P (Part 155) |
| GPU lattice σ at β=6.0 | σ_phys | Prediction 12 | Next task (Part 42, N≥16 GPU) |
| Topological binding correction | δB_topo(Z, N) | Future Prediction 13 (Z=115 stability) | T28/T40 (Part 137) tested this and found NEGATIVE -- no PDTP formula available; stub `pdtp_topology_correction(Z, N) -> 0.0` stays as-is (not filled); SEMF baseline (Part 107) shows ~10 MeV still needed at (Z=115, N≈184), gap remains open via standard shell-correction theory only |

**Two most important near-term calculations:**
1. **Part 42 (GPU lattice):** determines whether σ_PDTP matches σ_QCD at
   physical beta — directly testable against established QCD.
2. **m_cond determination:** remains the central open problem. All perturbative
   paths exhausted (Parts 29-35). Non-perturbative or measurement needed.

**Pending Prediction 13 (proposed, status update 2026-08-30):** The
longest-lived isotope of Z=115 (moscovium). Standard SEMF baseline
(Part 107) predicts no Z=115 isotope longer than ~11 seconds. Closing the
gap to Lazar's "stable Z=115" claim requires +9 to +15 MeV of topological
binding at (Z=115, N≈184). **T28/T40 (Part 137, 2026-08-30) tested the
specific PDTP Y-junction/Z_3-vortex-network closure mechanism and found
it NEGATIVE** (`docs/research/magic_number_topology.md`) — no closed-
network counting rule reproduces the nuclear magic-number sequence, and
PDTP's established vortex-baryon energy scale overshoots the target by
1800-11000x with no derived suppression mechanism. **This prediction
therefore remains open with no PDTP-derived formula available** — closing
the gap, if possible at all, would need standard shell-correction theory
(Strutinsky, FRDM, Moller-Nix) rather than the PDTP topological route.
No sharp falsifiable prediction can be stated from PDTP for this gap at
this time.

---

*This document is a living document — updated whenever new testable predictions
are found. Always plan before updating (see CODING_STANDARDS.md section 5).*

*Last updated: 2026-12-29 (T98, Part 164, user-approved: Prediction 17 revised -- φ₋ roll
computed; β_CMB ≈ 0.0029°×C if φ₋ is the dark energy, tomography ratio ≈ 0.58; status
updated to the 5.0σ ACT×Planck + POSSUM value. Previous: 2026-08-30 (T28/T40, Part 137: pending Prediction 13 status
updated -- PDTP Y-junction/Z_3-vortex topology mechanism tested and found
NEGATIVE, no formula available; gap remains open via standard shell-
correction theory only. Previous: 2026-08-09, T13: Predictions 15-16 added
from the tan investigation -- Gravitational Brewster angle, Part 108;
Leidenfrost critical exponents, Part 110; Prediction 10 refined with the
exact horizon result, Part 113 Eq 113.7b. Previous: 2026-04-29, Part 107
SEMF baseline added; Z=115 gap quantified at ~10 MeV)*

**Conceptual framework — not experimentally validated.**
