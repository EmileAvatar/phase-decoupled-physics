# SU(3) Wording and κ_GL Audit (Part 160)

**TODO:** TODO_04.md T83, sub-task **83f**. Worked by **CLAUDE OPUS 5.5**
(`claude-opus-5-5`), 2026-11-07.
**Script:** `simulations/solver/t83f_su3_wording.py`
**Log:** `simulations/solver/outputs/t83f_su3_wording_<timestamp>.txt`
**Scorecard:** 6 matches, 4 contradictions out of 10. The contradictions are
exactly the withdrawn claims.
**Status:** CORRECTED (user-approved approach, 2026-11-07: correct the claims,
keep "gauge the SU(3)" as an alternative postulate). Three claims corrected:
1. **"8 gluons"** → 8 **spin-0** adjoint modes (count and colour labels of
   gluons, not their spin).
2. **"Re Tr(Ψ†U)/N IS the Wilson loop action"** → it has the Wilson-action
   *trace form*, but it is a **site-field** (principal-chiral / matrix-XY)
   coupling with global symmetry. Wilson's action is a gauge-invariant
   **plaquette of links**.
3. **κ_GL = √2, "Type II, Abrikosov flux tubes form naturally"** →
   **WITHDRAWN**. A London depth needs a charged condensate. PDTP's is neutral,
   so λ_L → ∞. Part 36's Eq 5.3 is also dimensionally inconsistent.
   **Linear confinement and σ = 0.173 GeV² stand as results of the lattice
   gauge model (Parts 38–41)**, a different model from the Part 37 Lagrangian.

The alternative "gauge the SU(3)" (promote the global symmetry to local, with
link fields) is kept open as **TODO_05 T85 option E**.

---

## Plain-English Summary

**What "gluon" means.** Real gluons are spin-1 particles: like photons, they
have a direction-carrying polarization. That comes from a *gauge field*, a
field with a spacetime index (A_μ). PDTP's SU(3) field U is a 3×3 matrix at
each point with no spacetime index. Its 8 small wiggles behave like 8 massless
particles with the same *colour* labels as gluons, but each is spin-0, like a
pion rather than a gluon. T70 (Part 140) already found this. This Part makes
the wording everywhere say so.

**What "Wilson action" means.** Ken Wilson's 1974 lattice action multiplies four
"link" matrices around each little square of a lattice (a plaquette). It stays
the same if you rotate the colour frame differently at every point. That is
what makes it a gauge theory. PDTP's coupling Re Tr(Ψ†U) looks similar
(a trace of matrices, divided by N), but it joins two fields at the *same point*.
The PDTP Lagrangian only allows the *same* rotation everywhere (a global
symmetry). Same family resemblance, different object.

**What happened to κ_GL = √2.** In a superconductor, the electron pairs are
*charged*. That lets the material push magnetic fields out, except along thin
tubes (Abrikosov flux tubes). The ratio κ_GL decides whether tubes form. PDTP's
spacetime condensate has no charge, so there is no field for it to push out,
the "penetration depth" is infinite, and κ_GL simply isn't √2. Without that,
two vortices in the condensate attract with a force that *weakens* with
distance (logarithmic energy). That is not the constant force of a QCD flux tube.

**What survives.** The lattice simulations of Parts 38–41 *are* a genuine gauge
theory (real Wilson plaquettes, checked here to be gauge-invariant to 10⁻¹⁵).
In that model confinement and the string tension σ = 0.173 GeV² are legitimate.
The honest statement is: **PDTP's QCD results come from its lattice gauge model,
not from the Part 37 condensate Lagrangian.** Making those one model ("gauge
the SU(3)") is the open alternative.

---

## 1. Setup [ASSUMED]

```
L_37 = K Tr[(d_mu U^dag)(d^mu U)] + sum_i K_i Tr[(d_mu Psi_i^dag)(d^mu Psi_i)]
       + sum_i (g_i/3) Re Tr(Psi_i^dag U),        U, Psi_i in SU(3)        (160.1)
```

$$
\mathcal{L}_{37} = K\,\mathrm{Tr}\!\left[(\partial_\mu U^\dagger)(\partial^\mu U)\right] + \sum_i K_i\,\mathrm{Tr}\!\left[(\partial_\mu\Psi_i^\dagger)(\partial^\mu\Psi_i)\right] + \sum_i\frac{g_i}{3}\,\mathrm{Re}\,\mathrm{Tr}(\Psi_i^\dagger U)
$$

No gauge field appears, so the condensate carries no gauge charge (q = 0).
T84/Part 159 showed that giving it charge would give the photon a ~10²⁷ eV mass.

---

## 2. Derivations [DERIVED, VERIFIED]

### 2.1 Spin of the 8 modes

Expanding U = exp(iθᵃTᵃ) around U = 1 (Part 140):

```
K Tr[(d U^dag)(d U)] = (K/2) sum_a (d_mu theta^a)(d^mu theta^a) + O(theta^3)   (160.2)
```

$$
K\,\mathrm{Tr}\!\left[(\partial U^\dagger)(\partial U)\right] = \frac{K}{2}\sum_{a=1}^{8}\partial_\mu\theta^a\,\partial^\mu\theta^a + \mathcal{O}(\theta^3)
$$

using Tr(TᵃTᵇ) = δᵃᵇ/2 [VERIFIED: S10, Gell-Mann matrices, error 1×10⁻¹⁶; S9,
count = 8]. Each θᵃ(x) carries **no spacetime index**, so it is a Lorentz
scalar (**spin 0**). A spin-1 gluon is a field A^a_μ with one spacetime index.
"Directional in colour space" (Part 37 §6.2) is the internal index a, not spin.
[DERIVED]

### 2.2 Global, not gauge, symmetry

A position-dependent phase u → u + α(x) changes the kinetic term:

```
|d(e^{i(alpha+u)})|^2 - |d(e^{iu})|^2 = alpha'^2 + 2 alpha' u'  != 0        (160.3)
```

$$
\left|\partial e^{i(\alpha+u)}\right|^2 - \left|\partial e^{iu}\right|^2 = \alpha'^2 + 2\alpha'u' \neq 0
$$

[VERIFIED: S6, SymPy]. So (160.1) has only a **global** symmetry. The site
coupling itself *is* invariant under a joint local rotation V(x) of Ψ and U
[S7, residual 4.6×10⁻¹⁶], but the kinetic term is not. By contrast, Wilson's
plaquette Re Tr(U_μ(x)U_ν(x+μ)U_μ†(x+ν)U_ν†(x)) is invariant under the full
link gauge transformation U_μ(x) → V(x)U_μ(x)V†(x+μ) [S8, residual 7.9×10⁻¹⁶].
**Same trace form, different object.** [DERIVED]

### 2.3 Part 36 Eq 5.3 is dimensionally inconsistent

```
lambda_L^2 = m_cond^2 c / (4 pi K),   K = hbar/(4 pi c)  [kg m]
units:  kg^2 (m/s) / (kg m) = kg/s      (need m^2)                           (160.4)
```

$$
\left[\frac{m_{\rm cond}^2\,c}{K}\right] = \frac{\mathrm{kg^2\,m\,s^{-1}}}{\mathrm{kg\,m}} = \mathrm{kg\,s^{-1}} \neq \mathrm{m^2}
$$

[VERIFIED: S1, SymPy units]. The subsequent "λ_L = 1/m_cond in natural units"
is therefore an assertion. [NEGATIVE]

### 2.4 No London depth for a neutral condensate

London theory: λ_L² = m/(μ₀ n_s q²) [Wikipedia: London penetration depth].

```
lim_{q -> 0} lambda_L^2 = infinity   =>   kappa_GL = lambda_L / xi = infinity   (160.5)
```

$$
\lim_{q\to0}\lambda_L^2 = \infty \quad\Rightarrow\quad \kappa_{\rm GL} = \lambda_L/\xi \to \infty
$$

[VERIFIED: S2, S3]. With no gauge field there is no field to expel and no flux
to quantise into a tube. The Type I/II classification (κ_GL vs 1/√2) does not
apply. [NEGATIVE: κ_GL = √2 withdrawn]

### 2.5 Neutral vortex pairs are logarithmic, not linear

```
E(d) = 2 * 2 pi K ln(d / xi),    F = dE/dd = 4 pi K / d  ->  0                (160.6)
```

$$
E(d) = 4\pi K\ln\frac{d}{\xi},\qquad F = \frac{4\pi K}{d}\to 0
$$

[VERIFIED: S4, S5]. Linear confinement needs a constant force, which (160.6)
does not give. Part 36 §6.1 itself derived the logarithm, then used
κ_GL = √2 to reach a linear law. With κ_GL withdrawn, that bridge is gone.
[NEGATIVE for the site model]

---

## 3. Sudoku Scorecard

| ID | Test | Computed | Expected | Result |
|---|---|---|---|---|
| S1 | Eq 5.3 RHS has units of length² | kg/s | m² | CONTRADICTION |
| S2 | London depth → ∞ as q → 0 | ∞ | ∞ | MATCH |
| S3 | κ_GL of the neutral condensate = √2 | ∞ | 1.414 | CONTRADICTION |
| S4 | neutral vortex-pair force → 0 (log) | 0 | 0 | MATCH |
| S5 | site model gives a constant (linear) force | 4πK/d | const | CONTRADICTION |
| S6 | kinetic term invariant under local phase | α′² + 2α′u′ | 0 | CONTRADICTION |
| S7 | site coupling invariant under joint local V(x) | 4.6×10⁻¹⁶ | < 10⁻¹² | MATCH |
| S8 | Wilson plaquette gauge-invariant | 7.9×10⁻¹⁶ | < 10⁻¹² | MATCH |
| S9 | number of adjoint modes = 8 | 8 | 8 | MATCH |
| S10 | Tr(TᵃTᵇ) = δ/2, traceless | 1.1×10⁻¹⁶ | < 10⁻¹² | MATCH |

**6 matches, 4 contradictions out of 10.** All four contradictions share one
assumption: that the PDTP condensate behaves like a *charged* superconductor
with a gauge field. It does not.

**RECHECK fixes (circular checks found and replaced):**

| Script | Old check | Now |
|---|---|---|
| `su3_condensate.py` S9 | κ = a₀/(a₀/√2) vs √2 (premise assumed) | computed from q = 0 → ∞ → FAIL; also 23 non-ASCII daggers → `^dag` |
| `su3_gauge_structure.py` S6 | `kappa_GL_calc = sqrt(2)` vs threshold | computed → FAIL (11/12); "link field → spin-1" print annotated |
| `su3_dim_transmutation.py` S5 | `np.sqrt(2)` vs `np.sqrt(2)` | computed → FAIL (7/8) |
| `t47_mcond_scanner.py` T11 | `GLParameter()` returned √2 | returns computed value → FAIL (11/12) |

Print-only notes were added in `bh_evaporation_endpoint.py`,
`bh_topological_defect.py`, `homotopy_classification.py`,
`dm_winding_selection.py` and `neff_sakharov.py`.

---

## 4. Two-Phase and Standard Model Checks

**Two-phase:** not affected. The two-phase sector (Part 61) is U(1) and neutral.
Nothing in it used κ_GL. The analogy-only references in the black-hole docs are
tagged.

**Standard Model:** the corrections make PDTP *more* consistent with the SM, not
less. The SM's gluons are spin-1 gauge bosons. PDTP no longer claims to produce
them from a global-symmetry scalar, which would have been a particle-content
mismatch. QCD confinement in the SM is a gauge-theory phenomenon, matching the
lattice model where PDTP's σ comes from.

---

## 5. Alternative Postulate E: Gauge the SU(3) `[SPECULATIVE — OPEN, TODO_05 T85]`

Promote the global SU(3) symmetry of (160.1) to a local one by adding link
(gauge) fields, i.e. adopt in the continuum what Parts 38–41 already simulate
on the lattice:

```
d_mu U  ->  D_mu U = d_mu U - i g_s A_mu U,   plus  -(1/2) Tr F_mu,nu F^mu,nu     (160.7)
```

$$
\partial_\mu U \;\to\; D_\mu U = \partial_\mu U - i g_s A_\mu U,\qquad + \;-\tfrac12\,\mathrm{Tr}\,F_{\mu\nu}F^{\mu\nu}
$$

- **Gains:** genuine spin-1 gluons A^a_μ; κ_GL becomes meaningful (a charged
  condensate); the Part 37 Lagrangian and the lattice model become one model;
  combined with T85's options it could also restore Z₃ structure (a pure gauge
  theory has center symmetry).
- **Costs:** a new field and a new coupling g_s, i.e. structural; it needs a
  plan and approval plus a `mathematical_formalization_extensions.md` update.
  In a Higgs-like phase the gluons could become massive, which must not
  contradict QCD.
- **Why keep it:** it is the smallest change that makes the "QCD from PDTP"
  story self-consistent, and it may be overturned or supported by future work
  (user's standing instruction).

---

## 6. CLAUDE.md Changes Queued for 83h (not applied now)

Per the CLAUDE.md rule, CLAUDE.md is edited only when T83 is complete. These
exact changes are recorded in TODO_04 83h:

1. "8 gluons from N²−1 = 8 SU(3) generators" → "8 massless spin-0 adjoint modes
   from N²−1 = 8 generators (gluon count and colour labels; not spin-1, T70/Part 160)"
2. "The coupling Re[Tr(Ψ†U)]/N is the Wilson loop action (Wilson 1974)" → "The
   coupling has the trace form of Wilson's plaquette action (Wilson 1974), but
   couples site fields (global symmetry), not links (Part 160)"
3. "κ_GL = √2 (Type II) for any m_cond — Abrikosov flux tubes form in both
   condensates" → remove; replace with "Linear confinement / σ come from the
   lattice gauge model (Parts 38–41); κ_GL = √2 withdrawn (neutral condensate,
   Part 160)"
4. "8 gluons and Z₃ vortices (quarks)" in the SU(3) intro → per items 1 and
   Part 158 (conditional)

---

## Sources

- Wilson, K.G. (1974), "Confinement of quarks", *Phys. Rev. D* 10, 2445
- London, F. & London, H. (1935), *Proc. R. Soc. A* 149, 71;
  [London penetration depth — Wikipedia](https://en.wikipedia.org/wiki/London_penetration_depth)
- Ginzburg, V.L. & Landau, L.D. (1950), *Zh. Eksp. Teor. Fiz.* 20, 1064
- Kosterlitz, J.M. & Thouless, D.J. (1973), *J. Phys. C* 6, 1181 (log vortex interaction)
- PDTP Parts 34, 36, 37, 38–41, 140 (T70), 158, 159
