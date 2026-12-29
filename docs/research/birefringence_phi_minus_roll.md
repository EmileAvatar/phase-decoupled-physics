# Part 164 — Can PDTP's Rolling φ₋ Twist Light? (Cosmic Birefringence, TODO_04 T98)

**Date:** 2026-12-29 (CLAUDE OPUS 5.5). **Tracks:** TODO_04 T98 (98c). **Plan:**
[t98_birefringence_forced_checklist.md](t98_birefringence_forced_checklist.md) §10 (Steps A–G, user-approved).
**Context:** [cosmic_birefringence_possum_note.md](cosmic_birefringence_possum_note.md).
**Script:** `simulations/solver/t98_birefringence_roll.py`. **Log:**
`simulations/solver/outputs/t98_birefringence_roll_20261229_215956.txt`. **Sudoku:** 13/17 (4 contradictions = findings, §5).

---

## Plain English Summary

The universe seems to twist the polarization of light by about 0.28°. In PDTP, a twist can only
come from a phase field that *moves* while the light travels. PDTP's slowly moving field is φ₋,
its dark-energy candidate. Until now nobody had worked out how far φ₋ has actually moved.

We did that here, using only things PDTP already contains (its stiffness, its two-phase
potential, its φ₋ mass from Part 119) plus the measured make-up of the universe. Findings:

1. **If φ₋ is the dark energy, it must start about 0.86 rad (≈ 50°) away from its resting point,
   not 10⁻⁷⁰ rad.** The tiny number used in older Parts was a placeholder and cannot be right if
   φ₋ is the dark energy. This is the biggest finding.
2. **Since the CMB was released, φ₋ has rolled only about 0.086 rad (≈ 5°).** Most of that roll
   happened in the last ~10 billion years.
3. To turn 0.086 rad of roll into a 0.28° twist, φ₋ must couple to light about **100 times more
   strongly** (C ≈ 99) than the "natural" strength assumed in Part 159 (C = 1). That's allowed by
   every lab and astrophysics limit (it is still 10⁹ times weaker than CAST can see), but PDTP has
   no reason yet for a number that large.
4. **A prediction that does not depend on that coupling:** light from galaxies at z ≈ 0.5 should
   be twisted by about **58% of the CMB twist** (≈ 0.16°). This holds for every φ₋ mass we tried
   (51–59%). The radio galaxies measured 0.48° ± 0.35°, which agrees within 1σ. A sharper radio
   measurement could test it. (Honest caveat: any slowly-thawing dark-energy field gives a similar
   ratio, so this tests the "thawing field" idea, not PDTP specifically.)

**Bottom line:** PDTP *can* produce the observed twist, but only by adding a light coupling about
100× stronger than its natural size. That's a genuine possibility, not a natural prediction.
Prediction 17's "zero twist" was based on the placeholder and should be revised (needs your
approval, §7).

---

## 1. Starting Point and Assumptions

| Tag | Assumption | Source |
|---|---|---|
| A1 [ASSUMED] | Light couples to the φ₋ *angle* through the axion-type term; strength C is free | Part 159 option (c) |
| A2 [ASSUMED] | φ₊ (gravity mode) is locked and static; only φ₋ rolls | Part 159 Eq F.30 |
| A3 [ASSUMED] | **Scenario SA:** φ₋ is *all* of the dark energy (zero energy at its minimum). **Scenario SB:** a constant bare Λ plus a smaller φ₋ | this Part |
| A4 [ASSUMED] | One uniform (homogeneous) field; light travels mostly through voids, so the environment-dependent mass (Part 157) is ignored | this Part |
| A5 [INPUT] | Planck 2018: H₀ = 67.66 km/s/Mpc, Ω_Λ = 0.6889, Ω_r h² = 4.18×10⁻⁵; φ₋ mass m/H₀ = 3√ε₀ = 0.923 with ε₀ = 0.0947 (Part 119 Eq 119.1, DESI-derived) | Planck 2018; Part 119 |
| A6 [INPUT] | β = 0.282° ± 0.056° combined; CMB 0.277° ± 0.057°; radio 0.48° ± 0.35° (z ≈ 0.5) | arXiv:2611.31411, 2608.06480 |

**Plain English:** we keep everything PDTP already has. The new ingredient is the *postulated*
coupling to light (A1), whose strength C we do not know. Everything else is either PDTP's own
equations or measured numbers.

---

## 2. Derivations

### 2.1 φ₋ stiffness: f₋ = 2√2 M̄_P [DERIVED, SymPy VERIFIED]

**Step 1 [ASSUMED, Part 159 Eq 159.2].** Each phase field has stiffness (decay constant)

```
f_phi = sqrt(2 K_0) m_P,   K_0 = 1/(4 pi)                              (164.1)
```

$$
f_\phi = \sqrt{2K_0}\,m_P,\qquad K_0 = \frac{1}{4\pi}
$$

**Step 2 [ASSUMED, Part 61].** Kinetic energy of the two phases, with φ_b = φ₊ + φ₋ and
φ_s = φ₊ − φ₋ (the inverse of φ± = (φ_b ± φ_s)/2):

```
(f_phi^2/2) (phidot_b^2 + phidot_s^2)
  = (f_phi^2/2) [ (phidot_+ + phidot_-)^2 + (phidot_+ - phidot_-)^2 ]
  = f_phi^2 (phidot_+^2 + phidot_-^2)                                  (164.2)
```

The cross terms ±2φ̇₊φ̇₋ cancel. So φ₋ has inertia 2 (Part 157) [SymPy: coefficient of
φ̇₋² = f_φ², cross term 0].

**Step 3.** Write the φ₋ term in standard form ½ f₋² φ̇₋²: ½ f₋² = f_φ², so

```
f_- = sqrt(2) f_phi                                                    (164.3)
```

**Step 4.** Use m_P = √(8π) M̄_P (reduced Planck mass M̄_P = 2.435×10¹⁸ GeV):

```
f_phi / Mbar = sqrt(2/(4 pi)) * sqrt(8 pi) = sqrt(4) = 2
f_-  / Mbar = sqrt(2) * 2 = 2 sqrt(2) = 2.828                          (164.4)
f_-        = 6.888e18 GeV
```

$$
f_- = 2\sqrt{2}\,\bar M_P \approx 6.89\times10^{18}\ \mathrm{GeV}
$$

[VERIFIED: SymPy returns exactly 2√2; S4 agrees with √2 × 4.87×10¹⁸ GeV to 0.01%.]

**Plain English:** the "stiffness" tells you how much energy it costs to turn the angle. A stiff
field (large f) needs lots of energy to rotate even a little. PDTP's φ₋ is very stiff, about 2.8
times the (reduced) Planck mass.

### 2.2 φ₋ potential [DERIVED, SymPy VERIFIED]

**Step 1 [Part 61, trig identity cos A − cos B = −2 sin((A+B)/2) sin((A−B)/2)]:**

```
g cos(psi - phi_b) - g cos(psi - phi_s) = 2 g sin(psi - phi_+) sin(phi_-)     (164.5)
```

[S1: residual 0.]

**Step 2.** Locked gravity mode, ψ − φ₊ = π/2, so sin(ψ − φ₊) = 1 and L_int = 2g sin φ₋. The
potential is V = −L_int = −2g sin φ₋. Stationary points: φ₋ = π/2 (V″ = +2g, minimum) and
3π/2 (V″ = −2g, maximum). [SymPy.]

**Step 3.** Measure from the minimum, δ = π/2 − φ₋, so sin φ₋ = cos δ:

```
V(delta) - V_min = 2 g (1 - cos delta)                                 (164.6)
m^2 = V''(0) / I_- = 2g / 2 = g          (Part 157)                    (164.7)
```

$$
V(\delta) - V_{\min} = 2g\,(1-\cos\delta),\qquad m^2 = g
$$

[S2: residual 0; m² = g reproduces Part 157.] In canonical form (y = f₋δ, mass m):

```
V(y) = m^2 f_-^2 (1 - cos(y/f_-))                                      (164.8)
```

**Plain English:** φ₋ sits in a valley shaped like a cosine. Its lowest point is at π/2. If it
starts partway up the slope, it slowly rolls down. The energy stored on the slope is the dark
energy.

### 2.3 How fast the angle turns [DERIVED, SymPy VERIFIED]

**Step 1 [Wikipedia: Quintessence (physics)].** For a canonical scalar y:
ρ = ½ẏ² + V, p = ½ẏ² − V, so w = p/ρ and

```
ydot^2 = (1 + w) rho                                                   (164.9)
```

**Step 2.** Write ρ = 3M̄²H²Ω and use e-folds N = ln(scale factor), so y′ = dy/dN = ẏ/H:

```
(dy/dN)^2 = 3 (1 + w) Omega Mbar^2                                     (164.10)
d(delta)/dN = sqrt(3 (1+w) Omega) * Mbar / f_-                          (164.11)
```

$$
\frac{d\delta}{dN} = \sqrt{3(1+w)\,\Omega_\phi}\;\frac{\bar M_P}{f_-}
$$

[S5: both residuals 0.] This is used as an **independent check** on the numerical roll (S6).

**Plain English:** how fast the angle turns is fixed by how far the dark energy is from being a
pure constant (1 + w), how much of the universe it makes up (Ω), and how stiff it is (f). You don't
need to know g, which is why this route avoids the unresolved g-definition problem (TODO_05 T72).

### 2.4 Equations solved numerically [ASSUMED, Wikipedia: Friedmann equations]

Units H₀ = 1, M̄_P = 1; ρ_m = 3Ω_m e^(−3N), ρ_r = 3Ω_r e^(−4N):

```
H^2 (1 - y'^2/6) = (rho_m + rho_r + V) / 3                             (164.12)
Hdot / H^2 = -(rho_m + 4 rho_r / 3 + H^2 y'^2) / (2 H^2)               (164.13)
y'' + (3 + Hdot/H^2) y' + V_y / H^2 = 0                                (164.14)
```

Start at N = −12 (z ≈ 1.6×10⁵) with y′ = 0 (field frozen by Hubble friction). **Shooting:**
choose the starting displacement δ_i so that the universe is flat today, H(N = 0) = 1 (scenario
SA). Scenario SB fixes δ_i and solves for the bare Λ instead. Integrator: DOP853, rtol 10⁻¹⁰.

### 2.5 From roll to twist [DERIVED in Part 159; inverted here]

```
beta = (alpha C / 4 pi) Delta,      Delta = delta(z=0) - delta(z_source)   (164.15)
C * Delta = 4 pi beta / alpha = 8.48 +- 1.68 rad                        (164.16)
g_phi_gamma = alpha C / (2 pi f_-)                                     (164.17)
```

[SymPy: inversion exact; the g-form β = g f Δ/2 agrees, residual 0.]

**Tomography ratio** (independent of C *and* f, since both cancel):

```
R = beta(z = 0.5) / beta(z = 1090) = Delta(0 -> 0.5) / Delta(0 -> 1090)   (164.18)
```

$$
R = \frac{\Delta\delta(0\to0.5)}{\Delta\delta(0\to1090)}
$$

---

## 3. Results (Data)

### 3.1 Reference run — scenario SA, Part 119 mass (m/H₀ = 0.923) [COMPUTED]

| Quantity | Value |
|---|---|
| Starting displacement δ_i (z ≈ 1.6×10⁵) | **0.8635 rad** (49.5°) |
| Displacement today δ₀ | 0.7777 rad |
| w₀ (dark energy today, from the same roll) | −0.897 |
| Ω_DE today | 0.68890 (flat, by construction) |
| Ω_φ at recombination | 1.5×10⁻⁹ (no early dark energy) |
| Roll since z = 0.5, Δ(0.5) | −0.0501 rad |
| Roll since recombination, Δ(1090) | **−0.0859 rad** (4.9°) |
| Tomography ratio R | **0.584** |
| Required C (β = 0.282°) | **98.7** (±1σ: 79–118) |
| Required g_φγ | 1.66×10⁻²⁰ GeV⁻¹ |
| β if C = 1 | 0.0029° (≈ 100× too small) |
| Predicted radio twist R × β_CMB | 0.162° |
| Check S6: ∫√(3(1+w)Ω)/f dN vs ∫\|δ′\| dN | ratio 1.000000 |

### 3.2 Scan over the φ₋ mass (scenario SA) [COMPUTED]

Selected rows from 28 (full table in the log):

| m/H₀ | δ_i [rad] | w₀ | Δ(1090) [rad] | R | C needed | g_φγ [GeV⁻¹] |
|---|---|---|---|---|---|---|
| 0.370 | 2.668 | −0.999 | −0.0087 | 0.593 | 971 | 1.6×10⁻¹⁹ |
| 0.565 | 1.412 | −0.973 | −0.0435 | 0.590 | 195 | 3.3×10⁻²⁰ |
| 0.857 | 0.924 | −0.913 | −0.0784 | 0.585 | 108 | 1.8×10⁻²⁰ |
| 1.052 | 0.772 | −0.861 | −0.1004 | 0.581 | 84 | 1.4×10⁻²⁰ |
| 1.441 | 0.612 | −0.724 | −0.1446 | 0.570 | 59 | 9.9×10⁻²¹ |
| 2.026 | 0.517 | −0.451 | −0.2134 | 0.549 | 40 | 6.7×10⁻²¹ |
| 3.000 | 0.490 | +0.122 | −0.3314 | 0.511 | 26 | 4.3×10⁻²¹ |

- Below m/H₀ ≈ 0.37 there is no solution: even sitting at the top of the cosine (δ = π), the field
  cannot hold enough energy, since 2m²f₋² < 3Ω_Λ. **So if φ₋ is all of the dark energy,
  m/H₀ ≥ 0.37** [COMPUTED].
- Rows with w₀ > −1/3 don't accelerate the universe and are excluded by data; they are shown
  only to give the shape of the curve.
- **R stays between 0.51 and 0.59 over the whole scan.**

### 3.3 Scenario SB: bare Λ plus a smaller φ₋ (m/H₀ = 0.923) [COMPUTED]

| δ_i [rad] | bare Λ share | w₀ | Δ(1090) [rad] | R | C needed |
|---|---|---|---|---|---|
| 10⁻⁴ | 100% | −1.000000 | −1.1×10⁻⁵ | 0.582 | 7.4×10⁵ |
| 10⁻² | 99.98% | −0.999983 | −1.1×10⁻³ | 0.582 | 7.4×10³ |
| 0.1 | 98.6% | −0.99827 | −0.0114 | 0.582 | 743 |
| 0.3 | 87.6% | −0.98479 | −0.0337 | 0.582 | 252 |
| 0.6 | 50.9% | −0.94388 | −0.0641 | 0.583 | 132 |

As δ_i → 0, the twist → 0 and w → −1 (limit check S15). **R = 0.582 does not change.** The
required C grows as 1/δ_i: a nearly-static φ₋ (like the 10⁻⁷⁰ placeholder) would need C ~ 10⁷⁴.

### 3.4 Bounds on C [COMPUTED]

```
C * Delta = 8.48 +- 1.68 rad                                           (164.16)
Compactness floor (Delta <= pi/2):        C >= 5.40   (4.32 - 6.47 at +-1 sigma)   (164.19)
Floor from the actual delta_i = 0.8635:   C >= 9.82                    (164.20)
Full PDTP roll (SA, Part 119 mass):       C  = 98.7                    (164.21)
```

**Plain English:** whatever happens, PDTP's φ₋ can't produce the twist with C below about 5,
because an angle that only goes from 50° to 0° can't turn far enough. With the actual roll PDTP
gives, C has to be about 100.

### 3.5 Graphs

**What graph 1 should show (decided before plotting):** whether a thawing φ₋ puts a good share of
the twist after z ≈ 0.5, and whether the shape depends on the mass.

![T98 beta vs redshift](https://raw.githubusercontent.com/EmileAvatar/phase-decoupled-physics/main/assets/images/t98_beta_vs_z.png)

*What the picture shows:* all four mass curves lie almost on top of each other, so **the shape is
a property of thawing, not of the mass**. The twist builds up between z ≈ 3 and today. About 58% of
the CMB twist is collected after z = 0.5. The radio point (0.48 ± 0.35) sits 0.9σ above the curve.
The ΛCDM/static-vacuum line is flat at zero.

**What graph 2 should show:** how strong the light coupling must be, for each w₀.

![T98 C required vs w0](https://raw.githubusercontent.com/EmileAvatar/phase-decoupled-physics/main/assets/images/t98_C_required_vs_w0.png)

*What the picture shows:* the required C never comes down to the natural values (1, 8/3, 10),
anywhere with w₀ < −0.5. It falls from ~1000 near w₀ = −1 to ~40 at w₀ = −0.5. The closer dark
energy is to a pure constant, the stronger the coupling has to be.

*(The images display once this commit is pushed to `main`.)*

---

## 4. Literature Cross-Check (Step G)

**Fujita, Murai, Nakatsuka & Tsujikawa (2021)**, *Phys. Rev. D* 103, 043509,
[arXiv:2011.11894](https://arxiv.org/abs/2011.11894). They use the same physics: an axion-like
dark-energy field with the coupling +(g/4)φFF̃, f = M̄_P, and the rotation β = (g/2)Δφ (their
Eq. 14, which matches our Eq 164.15 with g = αC/(2πf)). For the dark-energy case they report
(their Eq. 38, read from a summary of the full text, **not checked verbatim**):

```
g ~ 1.6e-20 GeV^-1 * (beta / 0.35 deg) * (0.05 / (1 + w))^(1/2)
```

Comparison at β = 0.282°:

| 1 + w₀ | Ours g [GeV⁻¹] | Theirs g [GeV⁻¹] | Ratio |
|---|---|---|---|
| 0.0128 | 4.81×10⁻²⁰ | 2.55×10⁻²⁰ | 1.89 |
| 0.0443 | 2.57×10⁻²⁰ | 1.37×10⁻²⁰ | 1.88 |
| 0.1034 | 1.66×10⁻²⁰ | 0.90×10⁻²⁰ | 1.85 |
| 0.2758 | 0.99×10⁻²⁰ | 0.55×10⁻²⁰ | 1.80 |

**Same scaling, g ∝ (1+w)^(−1/2)** (our ratio changes by only 5% over a factor 20 in 1+w), and the
same order of magnitude. A constant factor of ~1.85 remains. Possible sources: different f (ours
2√2 M̄_P vs their M̄_P); their (1+w) evaluated at a different epoch; their approximate w ≃ −1 + φ̇²/V.
**Recorded as order-of-magnitude agreement; the factor is not resolved** (it needs the verbatim
equation). Our number is the more conservative one: it needs a *stronger* coupling.

**Carroll (1998)**, "Quintessence and the Rest of the World", *Phys. Rev. Lett.* 81, 3067,
[arXiv:astro-ph/9806099](https://arxiv.org/abs/astro-ph/9806099). This is the original proposal
that a slowly rolling dark-energy field coupled through φFF̃ would rotate polarization. It is the
template that PDTP's φ₋ falls into.

**Plain English:** other physicists have done this calculation for generic "axion dark energy" and
get a coupling of about 10⁻²⁰ GeV⁻¹, the same ballpark as ours. So the PDTP version behaves like a
standard example of a known class of models. That's reassuring for the math, but it also means
the twist alone can't single out PDTP.

---

## 5. Sudoku Scorecard (13/17)

| ID | Test | Computed | Expected | Result |
|---|---|---|---|---|
| S1 | Part 61 product identity | 0 | 0 | MATCH |
| S2 | potential 2g(1−cos δ); m² = g (Part 157) | 0 / g | 0 / g | MATCH |
| S3 | inertia(φ₋) = 2, no cross term | 2 / 0 | 2 / 0 | MATCH |
| S4 | f₋ = √2 × 4.87×10¹⁸ GeV | 6.8881e18 | 6.8872e18 | MATCH |
| S5 | (dy/dN)² = 3(1+w)Ω M̄² | 0 / 0 | 0 / 0 | MATCH |
| S6 | rate integral = direct roll | 1.000000 | 1 | MATCH |
| S7 | Ω_DE0 = Planck Ω_Λ | 0.68890 | 0.6889 | MATCH |
| S8 | Part 119 Eq 119.3: 1+w₀ = 2ε₀ | 0.1034 | 0.1894 | **CONTRADICTION** |
| S9 | Ω_φ(z = 1090) < 10⁻⁶ | 1.5e-9 | < 1e-6 | MATCH |
| S10 | δ_i < π/2 | 0.8635 | < 1.5708 | MATCH |
| S11 | δ_i vs placeholder 10⁻⁷⁰ rad | 0.8635 | 1e-70 | **CONTRADICTION** |
| S12 | required C vs natural C = 1 | 98.70 | 1 | **CONTRADICTION** |
| S13 | g_φγ below CAST 6.6×10⁻¹¹ GeV⁻¹ | 1.66e-20 | < 6.6e-11 | MATCH |
| S14 | R × β_CMB vs radio 0.48 ± 0.35° | 0.162° (0.91σ) | 0.48 | MATCH |
| S15 | δ_i → 0: β → 0, w → −1 | 1.3e-4 / 1.7e-9 | < 1e-3 | MATCH |
| S16 | C above compactness floor | 98.7 ≥ 5.40 | true | MATCH |
| S17 | C scales as f (f_φ/f₋ = 1/√2) | 0.7889 | 0.7071 | **CONTRADICTION** |

**The contradictions explained (they are the findings):**

- **S8 — Part 119's w₀ formula is only approximate.** Eq 119.3 (w = −1 + 2ε) assumes a pure
  quadratic potential and a universe made only of dark energy. With the real cosine potential and
  31% matter, the same mass gives 1 + w₀ = 0.103, not 0.189: w₀ = −0.897 instead of −0.811. This
  is close to the w₀ ≈ −0.92 quoted elsewhere for Part 119 (T91 P7). **Correction factor 0.55 on
  (1+w₀)**, recorded for Part 119.
- **S11 — the 10⁻⁷⁰ rad placeholder is incompatible with "φ₋ is the dark energy".** With PDTP's
  own stiffness and the Part 119 mass, the dark-energy density requires δ_i = 0.86 rad. A 10⁻⁷⁰
  displacement would store ~10⁻¹⁴⁰ of the observed dark energy. Part 117 O2 already flagged the
  placeholder as "open, not derived"; this result replaces it (in scenario SA).
- **S12 — the coupling must be ~100× natural.** This is the honest cost of the explanation (§6).
- **S17 — C doesn't scale exactly with f.** With the weaker inertia-1 stiffness (f_φ = 2M̄_P),
  the field must start further up the cosine (1.25 rad instead of 0.86), where the potential is
  flatter, so it rolls a bit differently. C = 77.9 instead of 98.7 (×0.79, not ×0.71). This
  is not an error, just the cosine's nonlinearity. Either way C stays ~80–100.

**Two-phase checks (CLAUDE.md step 4):** the result *uses* the two-phase system: inertia 2 (S3),
the product coupling (S1), and m² = g (S2). φ₊ stays locked (A2), so Newton's 3rd law
ψ̈ = −2φ̈₊, the √3·g Jeans eigenvalue (Part 154) and the corrected field equation (Part 155)
are untouched: none of them involve the homogeneous φ₋ roll.

**Standard Model check:** the φFF̃ coupling is gauge-invariant (Part 159 S5: FF̃ is a total
derivative), adds no new particle beyond φ₋, conserves charge, and is CP-odd like the QCD θ-term.
g_φγ ≈ 1.7×10⁻²⁰ GeV⁻¹ is ~4×10⁹ below CAST. Bounds from stars and from ultralight-axion
searches are also far above this. Compatible.

---

## 6. Analysis [SPECULATIVE]

**6.1 What PDTP can and cannot say.** PDTP gives a *definite* φ₋ roll once you accept that φ₋ is the
dark energy: Δ ≈ 0.086 rad since recombination for the Part 119 mass. The size of the twist then
depends only on C, which PDTP cannot compute: a photon coupling needs charged matter running in a
loop, and PDTP has no photon or charged fields of its own yet (TODO_05 T90). **So C joins m_cond
(for G) as a free parameter**, and β measures C·Δ.

**6.2 Is C ≈ 100 plausible?** For QCD axions the analogous number (E/N) is O(1–10). C ≈ 100 needs
many charged species in the loop or an enhancement mechanism. It's not forbidden, but it isn't
natural either. The honest reading is: **"PDTP can explain the twist only with an unnaturally
strong light coupling."** If the twist turns out to be a calibration effect, PDTP with C = O(1)
predicts β ≈ 0.003°, far below current reach.

**6.3 The bigger finding: the placeholder.** Before this Part, the repo had two incompatible
pictures of φ₋:
- *rolling* (Part 119, Prediction 5: w₀ ≠ −1);
- *static at 10⁻⁷⁰ rad* (Part 87 refractive index, Part 117 O2, Prediction 17).

Step A shows that if φ₋ supplies the dark energy, with PDTP's own stiffness, it must sit
**0.86 rad** from its minimum early on and roll ~0.09 rad by today. The static picture only
survives in scenario SB, where a separate bare Λ does the work and φ₋ is nearly irrelevant. **The
repo must choose: φ₋ is the dark energy (SA) or it isn't (SB).** That's a decision for the user,
not something the math decides.

**6.4 Knock-on for T51 / Part 128 [to re-examine, not claimed].** T51 rejected g_dyn as the
Λ-coupling partly because it needed an "O(1)" φ₋ displacement, which contradicted the 10⁻⁷⁰
placeholder. Scenario SA needs exactly such an O(1) displacement (0.86 rad). T51's own
Λ = g φ²/c² normalisation differs from Eq 164.8, so the numbers aren't directly comparable, but
the *reason* for the rejection is weakened. Filed as a re-examination item, not a conclusion.

**6.5 Why the radio galaxies matter.** R ≈ 0.58 means a thawing field puts ~42% of the twist
between z ≈ 1090 and z ≈ 0.5 and ~58% after z ≈ 0.5. A frozen early field (e.g. early dark energy
that died at z ~ 3000) would give R ≈ 1. A field still rolling fast today would give R closer to 1
too. **Thawing dark energy specifically predicts R ≈ 0.5–0.6.** The present radio error (±0.35°)
can't distinguish these; the full POSSUM survey might.

---

## 7. Predictions — PROPOSED, not yet in falsifiable_predictions.md (needs user approval)

1. **Revise Prediction 17:** "θ = 0 for a static vacuum" → "if φ₋ is the dark energy (SA) and
   couples to light with strength C: β_CMB = (αC/4π) × 0.086 rad = 0.0029° × C (Part 119 mass);
   0.28° requires C ≈ 99 (79–118)."
2. **New (C-independent) tomography prediction:** β(z ≈ 0.5)/β(CMB) = 0.58 (range 0.51–0.59 over
   all allowed φ₋ masses and both scenarios). Test: full POSSUM / SKA radio-galaxy sample.
   *Does not distinguish PDTP from generic thawing quintessence.*
3. **New bound:** if φ₋ is all of the dark energy, m_φ₋ ≥ 0.37 H₀ (compactness of the angle).

---

## 8. Status

- **Step A–F done; G done with an unresolved factor ~1.85** (needs the verbatim Fujita Eq. 38).
- T98 result: **PARTIAL / CONDITIONAL.** PDTP's φ₋ *can* produce β ≈ 0.28° only with C ≈ 100.
  The C-independent prediction R ≈ 0.58 agrees with the radio data at 0.9σ.
- New open items: (i) SA vs SB decision (is φ₋ the dark energy?); (ii) update Part 119's w₀ for
  the cosine + matter correction (S8); (iii) re-examine the T51 rejection reason (§6.4);
  (iv) anisotropic birefringence from φ₋ fluctuations (not done); (v) the radio-source redshift
  distribution (a single z = 0.5 was used).

## Sources

- Brüggen, M. et al. (2026), [arXiv:2611.31411](https://arxiv.org/abs/2611.31411) — POSSUM radio galaxies, combined 5.0σ.
- Eskilt, J.R. et al. (2026), [arXiv:2608.06480](https://arxiv.org/abs/2608.06480) — ACT×Planck β.
- Fujita, T., Murai, K., Nakatsuka, H. & Tsujikawa, S. (2021), *Phys. Rev. D* 103, 043509, [arXiv:2011.11894](https://arxiv.org/abs/2011.11894).
- Carroll, S.M. (1998), *Phys. Rev. Lett.* 81, 3067, [arXiv:astro-ph/9806099](https://arxiv.org/abs/astro-ph/9806099).
- Harari, D. & Sikivie, P. (1992), *Phys. Lett. B* 289, 67 (via Part 159).
- Planck Collaboration (2020), *A&A* 641, A6, [arXiv:1807.06209](https://arxiv.org/abs/1807.06209).
- [Quintessence (physics) — Wikipedia](https://en.wikipedia.org/wiki/Quintessence_(physics)); [Friedmann equations — Wikipedia](https://en.wikipedia.org/wiki/Friedmann_equations).
