# PDTP Equation Reference — Central Registry

**Purpose:** Single source of truth for all PDTP equations. Copy-pasteable for external review.
Update this file whenever a new equation is derived or status changes.

**Status tags:** `[ASSUMED]` `[DERIVED]` `[VERIFIED]` `[PDTP Original]` `[CONSISTENCY RELATION]` `[ANSATZ]` `[CANDIDATE]` `[REJECTED]` `[SPECULATIVE]` `[NEGATIVE]`

---

## 1. Core Lagrangians

### 1a. U(1) Single-Phase Lagrangian [ASSUMED]
```
L = (1/2)(d_mu phi)(d^mu phi) + Sum_i (1/2)(d_mu psi_i)(d^mu psi_i) + Sum_i g_i cos(psi_i - phi)
```
- Field equation: Box(phi) = Sum_i g_i sin(psi_i - phi) [DERIVED]
- Matter equation: Box(psi_j) = -g_j sin(psi_j - phi) [DERIVED]
- Coupling: alpha = cos(psi - phi), alpha=1 normal gravity, alpha->0 decoupled
- Sign: +cos required for stability (verified Part 1)
- **Source:** Parts 1-11

### 1b. Two-Phase Lagrangian [PDTP Original, DERIVED] (Part 61)
```
L = +g cos(psi - phi_b) - g cos(psi - phi_s)
```
- phi_b = bulk phase (+cos, gravity); phi_s = surface phase (-cos, surface tension)
- Change of variables: phi_+ = (phi_b + phi_s)/2; phi_- = (phi_b - phi_s)/2
- Product coupling: cos(psi-phi_b) - cos(psi-phi_s) = 2 sin(psi-phi_+) sin(phi_-)
- **STATUS:** 16/16 re-derivation tests PASS (Part 63)
- **Source:** Part 61, verified Part 63

### 1c. SU(3) Extension [PDTP Original] (Part 37)
```
L = K Tr[(d_mu U^dag)(d^mu U)] + Sum_i K_i Tr[(d_mu Psi_i^dag)(d^mu Psi_i)] + Sum_i g_i Re[Tr(Psi_i^dag U)] / 3
```
- U(x) in SU(3) -- spacetime condensate; Psi_i(x) in SU(3) -- matter fields
- U(1) limit: Re[Tr(Psi^dag U)]/1 = cos(psi-phi) [EXACT recovery]
- Wilson loop action (Wilson 1974) [Part 160 (T83f): same trace form only; site-field coupling, global symmetry]
- **Source:** Part 37, `su3_condensate_extension.md`

---

## 2. Gravitational Equations

### 2a. Newton's Constant [PDTP Original, DERIVED] (Part 33)
```
G = hbar * c / m_cond^2
```
- G-free given m_cond; topological, coupling-independent
- m_cond = m_P gives G_known exactly (but m_P not derived)
- **Source:** Part 33, vortex winding derivation

### 2b. Lattice Spacing [PDTP Original, DERIVED]
```
a_0 = hbar / (m_cond * c)
```
- = Compton wavelength of condensate particle
- For m_cond = m_P: a_0 = l_P (Planck length)
- **Source:** Parts 29, 33

### 2c. G from Lattice [DERIVED]
```
G_pred = c^3 * a_0^2 / hbar
```
- Equivalent to 2a via substitution of a_0
- **Source:** Part 29, solver Phase 1-6

### 2d. Newton's 3rd Law [PDTP Original, DERIVED] (Part 61)
```
psi_ddot = -2 * phi_+_ddot
```
- Factor 2 exact (not 1) in the phi_+ = (phi_b+phi_s)/2 basis; it is 1 in the Sigma = phi_b+phi_s basis (convention). NOT the origin of G_eff = 2*G_bare (Part 156)
- From two-phase Lagrangian symmetry
- **Source:** Part 61, verified Part 63

### 2e. Biharmonic Gravity [PDTP Original, DERIVED] (Part 61)
> **CORRECTED 2026-09-28 (Part 155, TODO_04 T83c — CLAUDE OPUS 5.5):** the
> two-phase static equation is **∇⁴φ₊ − g²φ₊ = −g²ψ**, not ∇⁴Φ + 4g²Φ = source
> (three slips: inertia 1 instead of 2 for φ₊/φ₋, static sign, and an algebra
> sign error in the final rearrangement). Its Green's function
> (cos(κr) − e^{−κr})/(8πκ²r), κ = √g = 1/a₀, has **no 1/r term at any range**
> (constant − r/8π inside a₀; cos(r/a₀)/r ripple outside). It does not reduce to
> Poisson/Newton at short range. Scale a₀/√2 → a₀. Full derivation:
> [biharmonic_rederivation.md](biharmonic_rederivation.md).

```
nabla^4 phi_+ - g^2 phi_+ = -g^2 psi        [corrected, Eq 155.3]
```
- 4th order (not Poisson); from eliminating phi_- in two-phase system
- |coefficient| g^2 = 1.376e+87/4 = 3.44e+86 (old 4g^2 value 1.376e+87, same units as before)
- **Source:** Part 61

### 2f. Jeans Instability Eigenvalue [PDTP Original, DERIVED]

> **CORRECTED 2026-09-28 (Part 154, TODO_04 T83b — CLAUDE OPUS 5.5):** the Jeans
> eigenvalue is **±√3·g**, not ±2√2·g. The old value used forces as
> accelerations for φ₊/φ₋, whose inertia is 2 (kinetic term φ̇₊² + φ̇₋²);
> consistent inertias give M = [[0, 3g], [g, 0]]. Sign (instability) unchanged;
> magnitude × √6/4 ≈ 0.612, k_J × 0.7825. Values below are the corrected ones.
> Full derivation: [jeans_eigenvalue_correction.md](jeans_eigenvalue_correction.md).
```
Coupled ODE system [A1: spatially uniform, k=0 limit]:
  d^2/dt^2 [Phi, phi_-] = M [Phi, phi_-]
Matrix: M = [[0, 3g], [g, 0]]
Characteristic equation: lambda^2 - 3g^2 = 0
Eigenvalues: lambda = +/- sqrt(3)*g
```
- **lambda is a growth-rate parameter, NOT a frequency (omega^2).**
- The trial solution is x ~ exp(sigma*t) where sigma^2 = lambda:
  - lambda > 0: sigma real => exponential growth (UNSTABLE = Jeans instability)
  - lambda < 0: sigma imaginary => oscillation with omega = sqrt(|lambda|)
- lambda_1 = +sqrt(3)*g > 0: gravitational collapse from Lagrangian (not assumed)
- lambda_2 = -sqrt(3)*g < 0: oscillation (breathing mode) with omega = (sqrt(3)*g)^(1/2)
- **Note:** The PDE version (Section 6b) gives omega^2 = c^2*k^2 +/- sqrt(3)*g.
  The ODE eigenvalue is the k=0 limit of that dispersion relation.
- **Source:** Part 61; see `two_phase_lagrangian.py` Step 3 for full derivation

---

## 3. Vortex & Topological Equations

### 3a. Winding Number [PDTP Original, DERIVED] (Part 33)
```
n = m_cond / m_particle
```
- From core condition: v_s(r_core) = c
- Particle = vortex line; phi(r,theta) = n*theta
- G-free chain: m_cond -> n -> a_0 -> G
- **Source:** Part 33, `vortex_winding_derivation.md`

### 3b. Healing Length [DERIVED]
```
xi = a_0 / sqrt(2) = l_P / sqrt(2) ~ 1.143e-35 m
```
- Vortex core size; replaces r=0 singularity in BH
- **Source:** Parts 33-34, Part 45

### 3c. GL Parameter [WITHDRAWN, Part 160 (T83f)]
```
kappa_GL = sqrt(2)
```
- Type II superconductor -> Abrikosov flux tubes form
- **WITHDRAWN Part 160 (T83f):** a London depth needs a charged condensate; PDTP's is
  neutral (lambda_L -> infinity), and Part 36 Eq 5.3 has units kg/s, not m^2.
  Linear confinement is a lattice-gauge (Parts 38-41) result.
- Universal for any m_cond
- **Source:** Part 36

### 3d. Y-Junction Geometry [PDTP Original, EXACT]
```
e_1 + e_2 + e_3 = 0 (120 degree angles)
```
- Three Z_3 vortices at Steiner point
- Baryon = Y-junction of three quarks
- **Source:** Part 37
- Part 158 (T83e): 120 deg force balance STANDS; the Z_3 vortices themselves are
  CONDITIONAL (the Part 37 Lagrangian has target SU(3), pi_1 = 0); Z_3 charges
  fuse to 0 mod 3, which permits the junction

---

## 4. Condensate & BEC Equations

### 4a. GP Interaction Constant [PDTP Original, DERIVED] (Part 34)
```
g_GP = hbar^3 / (m_cond^2 * c)
```
- Units: J*m^3; from mu = g_GP * n = m_cond * c^2
- **Source:** Part 34, `condensate_selfconsist.py`

### 4b. Speed of Sound [PDTP Original, DERIVED] (Part 34)
```
c_s = sqrt(g_GP * n / m_cond) = c   (EXACTLY, any m_cond)
```
- PDTP condensate always at sonic limit
- Key result: cubic equation reduces to c_s = c tautology
- Does NOT fix m_cond
- **Source:** Part 34

### 4c. Chemical Potential [DERIVED]
```
mu = g_GP * n = m_cond * c^2
```
- **Source:** Part 34

### 4d. Number Density [DERIVED]
```
n = (m_cond * c / hbar)^3
```
- Units: m^-3, G-free
- **Source:** Part 34

### 4e. Lagrangian Coupling [PDTP Original]
```
g_PDTP = m_cond * c^2 / hbar
```
- Units: rad/s (angular frequency, NOT GP interaction constant)
- **Source:** Part 34

---

## 5. QCD / String Tension

### 5a. U(1) String Tension [PDTP Original]
```
sigma_U1 = hbar / (8*pi*c)
```
- sigma ~ m_cond^2; value ~0.04 GeV^2 (factor 4.5 from QCD 0.18)
- **Source:** Part 36

### 5b. SU(3) Casimir Enhancement [PDTP Original, DERIVED]
```
sigma_SU3 = (4/3) * sigma_U1
```
- C_2(fund) = 4/3; result ~0.053 GeV^2 (factor 3.4 from QCD)
- **Source:** Part 37

### 5c. Strong Coupling Formula [DERIVED] (Part 38)
```
sigma_lat = ln(2*N/beta) * (hbar*c/a_0)^2
```
- At K_NAT = 1/(4*pi): sigma = 0.1729 GeV^2 (4% off QCD 0.18)
- Source: Creutz (1980) Phys.Rev.D 21
- Confirmed in 4D (Part 39): identical at leading order
- **Source:** Parts 38-39

### 5d. Dimensionless Coupling [PDTP Original]
```
K_NAT = 1/(4*pi) ~ 0.0796
```
- K = hbar/(4*pi*c) in SI; K_0 = 1/(4*pi) in natural units
- **Source:** Part 35

### 5e. Inferred QCD Condensate Mass [PDTP Original]
```
m_cond_QCD ~ 367 MeV (from sigma fit)
```
- Factor 1.8 from Lambda_QCD = 200 MeV
- **Source:** Part 37

---

## 6. Dispersion Relations

### 6a. Breathing Mode [DERIVED]
```
omega^2 = c^2 * k^2 + omega_gap^2
```
- omega_gap = m_cond * c^2 / hbar (Planck frequency for m_cond = m_P)
- Massive scalar GW with threshold
- **Source:** Parts 7, 33

### 6b. Two-Phase Branches [PDTP Original, DERIVED] (Part 61)
```
omega^2 = c^2 * k^2 +/- sqrt(3)*g
```
- Branch A (+): gapped breathing mode (always stable)
- Branch B (-): Jeans unstable mode at k < k_J (gravitational collapse)
- These are omega^2 (frequency squared), NOT eigenvalues of the ODE matrix M.
  The ODE eigenvalue lambda = +/- sqrt(3)*g (Section 2f) is the k=0 limit.
- **Source:** Part 61

### 6c. phi_- Reversed Higgs Mass [PDTP Original, DERIVED] (Part 62)
```
m_phi_minus^2 = g*Phi   (near matter)
m_phi_minus^2 = 0          (in vacuum)
```
- Opposite of Higgs: massless in vacuum, massive near sources
- **Source:** Part 62, `reversed_higgs.py`

---

## 7. Cosmological Constant

### 7a. Dark Energy Fraction [CONSISTENCY RELATION] (Part 68)
```
Omega_beat = 2/3
```
- rho_beat = c^2 / (4*pi*G*L_H^2) = (2/3)*rho_crit
- Uses G and H_0 as inputs; NOT a prediction
- Observed Omega_Lambda = 0.685 (2.6% discrepancy)
- **Source:** Part 68, `cosmo_constant_v2.py`

### 7b. CKN Bound [DERIVED]
```
rho_CKN = c^2 / (G * L_H^2) = 7.1466e-26 kg/m^3
```
- Factor 12.2354 above rho_Lambda (refined 2026-09-27, T71/Part 152 --
  was previously cited only as unrefined "~12"; this formula (mass
  density) was always correct, independently confirmed via
  sympy.physics.units against a dimensionally-different "hbar*c/
  (l_P^2*L_H^2)" (energy density) form that appeared, mislabeled,
  in Part 54's own prose -- see `ckn_factor12_audit.md`); consistent
  with geometric mean
- L_H is NOT a PDTP parameter (cosmological input)
- **Source:** Part 54, verified Part 152

### 7c. Planck Energy Density [VERIFIED]
```
rho_Planck = c^5 / (hbar * G^2) ~ 10^96 kg/m^3
```
- Note: c^5 not c^7 (corrected Part 54)
- **Source:** Standard

### 7d. phi_- ZPE [DERIVED] (Part 68)
```
rho_phi_minus_ZPE ~ rho_Planck ~ 10^122 * rho_Lambda
```
- CC problem NOT solved by two-phase structure alone
- phi_- is correct DOF but mechanism unproven
- **Source:** Part 68

### 7e. phi_- as Dark Energy [CANDIDATE]
```
phi_- field: NOT shift-protected, Goldstone-like, massless in vacuum
```
- Correct DOF for dark energy; occupation mechanism unproven
- "One quantum per Hubble mode" is [ANSATZ] (not derived)
- **Source:** Part 68

---

## 8. Koide Formula

### 8a. Q Parameter [VERIFIED, DERIVED from Z_3] (Part 53)
```
Q = (m_e + m_mu + m_tau) / (sqrt(m_e) + sqrt(m_mu) + sqrt(m_tau))^2 = 2/3
```
- Z_3 center structure of SU(3) -> Q = 2/3
- **Source:** Part 4, Part 53

### 8b. Delta Parameter [PDTP Original, DERIVED]
```
delta = sqrt(2)
```
- From equal partition (45 deg, |v_par|^2 = |v_perp|^2)
- Reduces free params: 3 lepton masses -> 2 (M_0, theta_0)
- **Source:** Part 53

### 8c. Mass Scale [DERIVED]
```
M_0 = 313.84 MeV ~ m_p/3 (0.3%) ~ m_cond_QCD/0.86
```
- theta_0 = 2/9 underdetermined (no SU(3) derivation)
- **Source:** Part 53

---

## 9. Hawking & Black Holes

### 9a. Hawking Temperature [DERIVED]
```
T_H = hbar * c^3 / (8*pi*G*M*k_B)
```
- From acoustic horizon in PDTP condensate
- Exact match with standard result
- Preserved in two-phase framework
- **Source:** Part 24

### 9b. BH Core (Vortex) [PDTP Original, DERIVED] (Part 45)
```
r_core = xi = l_P / sqrt(2)
```
- Replaces r=0 singularity; Penrose theorem evaded by lattice
- **Source:** Part 45

### 9c. Evaporation Endpoint [PDTP Original, DERIVED] (Part 47)
```
r_s_final = l_P / (4*pi)
S_BH/k_B = 1/(16*pi) < 1 bit
t_evap ~ (10/pi^2) * T_Planck ~ 1 Planck time
E_final / (M_evap * c^2) = 8*pi
```
- Complete evaporation; information preserved by winding topology
- **Source:** Part 47

---

## 10. Chirality & Generations

### 10a. Effective Mass (Chirality) [DERIVED] (Part 65)
```
m_eff = v * Delta_w
```
- Co-winding (+1/2): m_eff = 0 (massless, propagates freely)
- Counter-winding (-1/2): m_eff = v = 246 GeV (confined)
- **Source:** Part 65, `chirality_refractive_index.md`

### 10b. Refractive Index [DERIVED] (Part 65)
```
n_eff = E / sqrt(E^2 - m_eff^2)
```
- Confinement range: lambda = 1/v ~ 0.0008 fm
- High E: n_eff -> 1 (parity restoration)
- **Source:** Part 65

### 10c. Three Generations [PDTP Original, DERIVED] (Part 51)
```
Radial vortex modes: n_r = 0, 1, 2
```
- Three generations from radial excitations of vortex
- Lepton universality derived (same coupling to all n_r)
- **Source:** Part 51

### 10d. Z_2 Chirality [PDTP Original, DERIVED] (Part 50)
```
Chirality = Z_2 vortex winding (+1/2 or -1/2)
```
- Maximal parity violation A = -1 automatic
- Vacuum choice selects handedness
- **Source:** Part 50

---

## 11. Coupling Constants & Running

### 11a. Beta Function (PDTP) [DERIVED, NEGATIVE] (Part 35)
```
beta(K) = +K^2 / (8*pi^2)
```
- Positive sign = IR free (NOT asymptotically free like QCD)
- K changes only 5.5% over 22 decades (m_e to m_P)
- **Source:** Part 35

### 11b. Landau Pole [DERIVED]
```
E_Landau = E_ref * exp(32*pi^3) ~ 10^431 * E_ref
```
- Far above Planck scale; irrelevant
- **Source:** Part 35

### 11c. Hierarchy Ratio [PDTP Original]
```
R = alpha_G / alpha_EM = 1 / (n^2 * alpha_EM)
```
- n = m_P/m (winding number)
- **Source:** Part 44

### 11d. Gravitational Fine Structure [VERIFIED]
```
alpha_G = G * m_p^2 / (hbar * c) ~ 5.9e-39
```
- **Source:** Standard; Part 44

---

## 12. Temperature & Statistical (Part 64)

### 12a. Exchange Energy [DERIVED]
```
J = E_Planck / (4*pi)
```
- **Source:** Part 64

### 12b. Critical Temperature [DERIVED]
```
T_c^MF = 3*J/k_B = 3*T_Planck/(4*pi)    (mean field)
T_c^MC = 2.202*J/k_B                      (Monte Carlo, Gottlob & Hasenbusch 1993)
T_KT  = pi*J/(2*k_B) = T_Planck/8        (Kosterlitz-Thouless)
```
- **Source:** Part 64

### 12c. Temperature-Dependent Coupling [DERIVED]
```
alpha(T) = exp(-k_B*T / (6*J))
```
- From spin-wave theory
- **Source:** Part 64

---

## 12b. Scale Selection (Part 69) [NEGATIVE]

### 12b-a. phi_- EOM (cosine-Gordon) [PDTP Original, DERIVED]
```
phi_-_tt - c^2*nabla^2(phi_-) = 2*g*sin(delta)*cos(phi_-)
```
- delta = psi - phi_+ (matter-gravity mismatch)
- Shift chi = phi_- - pi/2 maps to standard sine-Gordon [SymPy verified]
- In vacuum (delta=0): free wave, NO scale selection
- **Source:** Part 69

### 12b-b. Coupled delta-phi_- System [PDTP Original, DERIVED]
```
delta_tt - c^2*nabla^2(delta) = -2g*sin(delta - phi_-)
```
- delta = psi - phi_+ is a derived variable (not Lagrangian coordinate)
- SymPy verified
- **Source:** Part 69

### 12b-c. Kink Width [DERIVED]
```
L_kink = c / sqrt(2g) = 2^(1/4) * l_P ~ 1.19 * l_P
```
- All internal PDTP scales within factor 10 of l_P
- L_H / l_P = 8.49e60 (the hierarchy)
- sin(delta) for L_kink = L_H: ~10^-122 (= CC problem)
- **Source:** Part 69

### 12b-d. Dark Energy Mass Scale [DERIVED]
```
m_DE = hbar * H_0 / c^2 ~ 1.44e-33 eV
```
- What PDTP would need as a 2nd mass scale (not derived from m_cond)
- **Source:** Part 69

---

## 13. Symmetries

### 13a. U(1) Shift Symmetry [VERIFIED]
```
phi -> phi + c,  psi -> psi + c   (global constant c)
```
- phi_+ IS shift-protected; phi_- is NOT
- Consequence: phi_+ vacuum T_00 = 0; phi_- CAN contribute
- **Source:** Part 43, Part 68

### 13b. CPT Invariance [VERIFIED]
```
L is C, P, T invariant
```
- CP violation absent -> Sakharov baryogenesis blocked (gap)
- **Source:** Part 22

---

## 14. Numerical Parameters

| Parameter | Value | Source |
|-----------|-------|--------|
| m_P (Planck mass) | 2.176e-8 kg | Standard |
| l_P (Planck length) | 1.616e-35 m | Standard |
| omega_P (Planck freq) | 1.85e43 Hz | Standard |
| K_NAT (dimensionless coupling) | 1/(4*pi) ~ 0.0796 | Part 35 |
| xi (healing length) | l_P/sqrt(2) ~ 1.14e-35 m | Part 33 |
| sigma_SC (string tension) | 0.1729 GeV^2 | Part 38 |
| sigma_QCD (measured) | 0.18 GeV^2 | Lattice QCD |
| m_cond_QCD (inferred) | ~367 MeV | Part 37 |
| M_0 (Koide scale) | 313.84 MeV | Part 53 |
| Omega_beat | 2/3 ~ 0.667 | Part 68 |
| Omega_Lambda (observed) | 0.685 | Planck 2018 |
| L_kink (sine-Gordon) | 2^(1/4)*l_P ~ 1.92e-35 m | Part 69 |
| m_DE (dark energy scale) | ~1.44e-33 eV | Part 69 |

---

## 15. Xi_cc+ Baryon Benchmark (Part 70)

| Equation | Formula | Status | Source |
|----------|---------|--------|--------|
| Current mass sum | 2*m_c + m_d = 2554.7 MeV | [KNOWN] | PDG 2024 |
| Constituent mass sum | 2*m_c(const) + m_d(const) = 3430 MeV | [KNOWN] | EFG 2002 |
| Diquark separation | r_cc = hbar*c/(2*m_c) ~ 0.064 fm | [DERIVED] | Part 70 |
| String energy (PDTP) | E_str = sigma_PDTP * L_total = 494 MeV | [DERIVED] | Part 70 |
| String energy (QCD) | E_str = sigma_QCD * L_total = 514 MeV | [DERIVED] | Part 70 |
| PDTP combined mass | M = 3430 + 494 - 25 = 3899 MeV (+7.7%) | [DERIVED] | Part 70 |
| Mass difference (sigma gap) | Delta_M = 20 MeV (from 4% sigma gap) | [DERIVED] | Part 70 |
| Measured Xi_cc+ | 3619.97 +/- 0.40 MeV | [KNOWN] | LHCb 2026 |
| Color factor (diquark-quark) | C_F = 2/3 | [KNOWN] | Textbook |

---

## 16. Leidenfrost Decoupling Analogue (Part 71)

| Equation | Formula | Status | Source |
|----------|---------|--------|--------|
| Decoupling energy per oscillator | Delta_E = m_P*c^2/(2*sqrt(2)) | [DERIVED] | Part 71 |
| Bulk decoupling energy | E_dec = M*c^2/(2*sqrt(2)) | [DERIVED] | Part 71 |
| phi_- screening | <sin(A*sin(omega*t))> = 0 (all A) | [DERIVED] | Part 71 |
| Z3 phase cancellation | psi_1+psi_2+psi_3 = 0 (120 deg spacing) | [DERIVED] | Part 71 |
| Z3 coupling at centre | <alpha> = 0 (exact, any phi) | [DERIVED] | Part 71 |
| phi_- resonant frequency | omega = sqrt(g*Phi), f = 4.63e37 Hz at Earth (corrected Part 157; was 6.55e37) | [DERIVED] | Part 71 |
| Metastability condition | g2/g1 >= 0.25 for V = -g1*cos + g2*cos(2*theta) | [DERIVED] | Part 71 |
| Metastable angle | cos(theta*) = g1/(4*g2) | [DERIVED] | Part 71 |

---

## 17. Full Stress-Energy Tensor T_mu_nu (Part 72)

**Single-phase** (phi condensate, psi matter):

| # | Equation | Status |
|---|----------|--------|
| 72.1 | T_00 = 1/2 phi_dot^2 + 1/2 \|grad phi\|^2 + 1/2 psi_dot^2 + 1/2 \|grad psi\|^2 - g cos(psi-phi) | [DERIVED] |
| 72.2 | T_0i = phi_dot d_i phi + psi_dot d_i psi | [DERIVED] |
| 72.3 | T_ij = d_i phi d_j phi + d_i psi d_j psi + delta_ij L | [DERIVED] |

**Two-phase** (phi_b bulk, phi_s surface, psi matter):

| # | Equation | Status |
|---|----------|--------|
| 72.4 | T_00 = 1/2 \|d phi_b\|^2 + 1/2 \|d phi_s\|^2 + 1/2 \|d psi\|^2 - g cos(psi-phi_b) + g cos(psi-phi_s) | [DERIVED] |
| 72.5 | T_0i = phi_b_dot d_i phi_b + phi_s_dot d_i phi_s + psi_dot d_i psi | [DERIVED] |
| 72.6 | T_ij = d_i phi_b d_j phi_b + d_i phi_s d_j phi_s + d_i psi d_j psi + delta_ij L_2 | [DERIVED] |

**Mode basis and identities:**

| # | Equation | Status |
|---|----------|--------|
| 72.7 | 1/2(d phi_b)^2 + 1/2(d phi_s)^2 = (d phi_+)^2 + (d phi_-)^2 | [DERIVED] |
| 72.8 | nabla^mu T_mu_nu = 0 (from Euler-Lagrange / Noether) | [DERIVED] |
| 72.9 | T_xx(grad=0) = L (pressure = Lagrangian for uniform field) | [DERIVED] |

**Source:** Peskin & Schroeder (1995) sec 2.2; Noether (1918). Script: `stress_energy_full.py` (Phase 41).
**SymPy verification:** 6/6 identities pass. **Sudoku:** 10/10 pass.

---

## 18. Emergent Metric g_mu_nu in Closed Form (Part 73)

**PDTP emergent metric** (Painleve-Gullstrand form, from acoustic metric):
```
ds^2 = -(c^2 - v^2) dt^2 - 2 v_i dx^i dt + delta_ij dx^i dx^j
```
where v_i = (hbar/m_cond) d_i phi (single-phase) or d_i phi_+ (two-phase).

- **73.1** g_00 = -(c^2 - v^2) [DERIVED, from Unruh 1981 acoustic metric]
- **73.2** g_0i = -v_i [DERIVED]
- **73.3** g_ij = delta_ij [DERIVED]
- **73.4** v_r = -sqrt(2GM/r) [radial free-fall] [ESTABLISHED, Visser 1998]
- **73.5** g_00 = -(c^2 - 2GM/r) = Schwarzschild in PG coords [DERIVED]
- **73.6** g_0r = sqrt(2GM/r) [DERIVED]
- **73.7** r_H = 2GM/c^2 (sonic horizon = Schwarzschild) [DERIVED]
- **73.8** v_i = (hbar/m_cond) d_i phi_+ (two-phase: only gravity mode) [PDTP Original]
- **73.9** gamma_PPN = 1 [CONDITIONAL, Part 161 (T83g): needs the imported river profile 73.4; Part 3's route gives -1; Lagrangian alone gives 0]
- **73.10** beta_PPN = 1 [CONDITIONAL on the same assumed metric, Part 161 (T83g)]
- **73.11** v_r = -sqrt(2GM/r) (Kerr radial) [DERIVED]
- **73.12** v_phi = a_J c sin(theta)/r (frame-dragging) [DERIVED, Doran 2000]
- **73.13** r_H = GM/c^2 + sqrt(G^2M^2/c^4 - a_J^2) (Kerr horizon) [DERIVED]

**Limitations:** Acoustic metric = propagation metric (not from action principle);
Einstein equations NOT derived; tensor modes need tetrad extension (Part 12).

**Sudoku:** 10/10 pass. Doc: `emergent_metric.md`. Script: `emergent_metric.py`.

---

## 19. Einstein Equations from PDTP Lagrangian (Part 74)

### 74a. Linearized Gravity DOF Count [DERIVED]
```
PDTP acoustic metric: 1 propagating scalar DOF (phase phi)
GR metric: 2 propagating tensor DOF (h_+, h_x)
Level 4: FAIL -- scalar theory cannot reproduce tensor modes
```
- Known limitation of ALL analogue gravity models (Barcelo, Liberati, Visser 2005)
- Tetrad extension (Part 12) required for tensor modes

### 74b. Sakharov Induced Gravity [DERIVED]
```
S_eff = integral d^4x sqrt(-g) * [N*Lambda^2/(96*pi^2)] * R + ...    ... (74b.1)
G_ind = 6*pi*hbar*c / (N * Lambda_mass^2)                             ... (74b.4)
Lambda_mass = m_cond  (physical UV cutoff)                             ... (74b.5)
N_eff = 6*pi ~ 18.85  (for G_Sakharov = G_PDTP)                       ... (74b.8)
```
- **Source:** Sakharov (1968), Visser (2002)
- **PDTP Original:** Lambda = m_cond is physical (healing length), not arbitrary regulator
- Achieves Levels 1, 3, 4; Level 2 partial (N_eff undetermined)

### 74c. Phase Frustration Density [PDTP Original]
```
F(x) = g * [1 - cos(psi(x) - phi(x))]                                ... (74c.1)
F ~ g/2 * (psi - phi)^2  [weak field]                                 ... (74c.2)
R ~ (gradient of phase frustration)                                    ... (74c.3)
```
- PDTP field equation nabla^2 phi = g*sin(psi-phi) IS the Poisson equation
- Phase frustration = mass density; curvature = gradient of frustration
- Josephson junction analogy: sin(delta_phi) drives response

### 74d. Jacobson Thermodynamic Route [DERIVED]
```
delta_Q = T_Unruh * delta_S_BH                                        ... (74d.1)
-> G_mu_nu = (8*pi*G/c^4) * T_mu_nu                                   ... (74d.2)
S = A/(4*a_0^2)  [lattice interpretation]                              ... (74d.3)
```
- **Source:** Jacobson (1995)
- Achieves all 4 levels; cost: S = A/(4*l_P^2) [ASSUMED]

### 74e. Direct Variational [NEGATIVE]
```
delta_S/delta_g_mu_nu is NOT well-defined (g_mu_nu composite)          ... (74e.1)
delta_S/delta_phi gives SCALAR equation only (Box phi = g*sin(psi-phi))
```
- g_mu_nu depends on phi -> variation gives 1 scalar eq, not 10 tensor eqs

### Overall Classification
**Case B (Partial):** Einstein equations motivated (Sakharov, Jacobson) but not
derived from cos(psi-phi) alone. DOF mismatch (1 scalar vs 2 tensor) is fundamental.
Same status as He-3A (Volovik 2003).

---

## 20. SU(3) Tensor Metric Construction (Part 75)

### 20a. Emergent Metric from SU(3) Linearization

```
g_mu_nu = Tr(d_mu U_dag * d_nu U)                               ... (75.0)

Linearized: U = I + i*eps*sum_a chi^a T^a
h_mu_nu = (eps^2/2) * sum_{a=1}^{8} (d_mu chi^a)(d_nu chi^a)   ... (75.1) [DERIVED]
```

**Source:** Non-linear sigma model pullback metric; Weinberg (1996) QFT Vol II Ch. 19
**SymPy verified:** Tr(M_mu * M_nu) = (1/2)*sum_a dchi_mu^a dchi_nu^a, residual = 0

### 20b. Pure Gauge Escape

phi^a tetrad (Part 74): h = d_mu chi_nu + d_nu chi_mu -> pure gauge, rank <= 2
SU(3) metric (Part 75): h = sum_a V^a (V^a)^T -> NOT pure gauge, rank 4 generically

Key: quadratic in chi (product of gradients) cannot equal linear (symmetrized gradient). [DERIVED]

### 20c. TT Mode Count

Transverse-traceless components for wave in z-direction:

```
h_+ = (1/2) sum_a [(d_1 chi^a)^2 - (d_2 chi^a)^2]
h_x = sum_a (d_1 chi^a)(d_2 chi^a)
```

Both can be independently excited -> 2 TT modes (matches GR). [DERIVED]

### 20d. Wave Equation

```
Box h_mu_nu = 2 * sum_a (d^rho d_mu chi^a)(d_rho d_nu chi^a)   ... (75.4) [DERIVED]
```

For on-shell plane waves (k^2 = 0): RHS = 0 -> Box h_mu_nu = 0  ... (75.5) [DERIVED]
Matches linearized Einstein equation in vacuum.

### 20e. PSD Constraint (New Prediction)

```
h_+^2 + h_x^2 <= h_trace^2 / 4                                 ... (75.6) [PDTP Original, SPECULATIVE]
```

Tensor GW amplitude bounded by scalar (breathing) mode. Absent from GR. Falsifiable.

### 20f. Part 75b: Full Einstein Recovery

**Induced gravitational constant (Sakharov, N_s = 8 SU(3) scalars):**
```
G_ind = (6*pi / N_s) * hbar * c / m_cond^2 = (3*pi/4) * G    ... (75b.1) [DERIVED]
```
With N_eff = 6*pi: G_ind = G exactly. N_eff identification remains open.

**Automatic Lorenz gauge (from EOM Box chi^a = 0):**
```
d^mu h_mu_nu = (1/2) d_nu h                                    ... (75b.2) [DERIVED, PDTP Original]
```
In GR this is IMPOSED; here it is AUTOMATIC from the SU(3) structure.
Consequence: vector modes constrained, only 2 TT modes propagate.

**Matter coupling (from propagation on emergent background):**
```
L_int = -(1/2) h^{mu nu} T_mu_nu^(psi)                        ... (75b.3) [DERIVED]
```
Standard graviton-matter coupling emerges from g_mu_nu = eta + h.

**Breathing mode Yukawa range:**
```
lambda_B = hbar/(m_B * c) = l_P ~ 1.6e-35 m                   ... (75b.4) [DERIVED]
```
Breathing mode massive (m_B ~ m_P), invisible at astro distances.
PSD constraint Eq. 75.6 applies at source, not at detector.

**Simulation:** su3_einstein_recovery.py Phase 45. Sudoku: 12/12 PASS.

---

## 20g. Part 76 — SU(3) Graviton Validation

**Fierz-Pauli from Sakharov** (76a):
```
L_EH^(2) = (1/64*pi*G) * [(d h)^2 - 2*(d.h)^2 + 2*(d.h)(dh) - (dh)^2]
                                                          ... (76a.1) [DERIVED]
```
Unique ghost-free massless spin-2 structure. Emerges via Sakharov 1-loop.

**Isaacson GW stress-energy** (76b):
```
T^GW_mu_nu = (1/32*pi*G) * <d_mu h_ab * d_nu h^ab>      ... (76b.1) [DERIVED]
```
Source: Isaacson (1968), MTW (1973). Non-zero for any non-trivial chi^a.

**O(eps^4) SU(3) correction** (76g):
```
h^(4)_mu_nu ~ f^{abc} f^{ade} chi^b chi^d (d chi^c)(d chi^e)
                                                          ... (76g.1) [DERIVED]
```
Structure constants introduce self-interaction at GR-nonlinear order.

**Key results:**
- O(chi) IS pure gauge (expected); O(chi^2) is NOT (rank 4 > 2). [DERIVED]
- Bianchi identity automatic (3 arguments). [DERIVED]
- 2-DOF deficit: 8 fields < 10 metric components. [LIMITATION]
- Spin connection: SU(3) != SO(3,1); omega emerges from Sakharov metric. [NEGATIVE]

**Simulation:** su3_graviton_validation.py Phase 46. Sudoku: 12/12 PASS.

---

## 21. Central Open Problem

**m_cond is underdetermined** -- G = hbar*c/m_cond^2 is exact but m_cond = m_P is not derived.
This is analogous to Lambda in GR. All perturbative AND SU(3) paths exhausted (Parts 29-35, 77-78).

**UPDATE (Part 115, 2026-06-10):** A1 is now CLOSED-INTERNAL by the scale-invariance
no-go theorem (Eq. 115.4): every PDTP-internal observable is a pure number times
m_cond^d (monotonic or constant), so NO internal variational principle can select a
finite m_cond. The analogy to Lambda in GR is now a PROOF, not an analogy. Only
external routes remain — primarily: measure omega_gap (breathing mode).

**Free parameters:** m_cond (or equivalently G), and L_H (or equivalently Lambda)

### Part 77 additions (SU(3) dimensional transmutation FCC):

| # | Equation | Status | Source |
|---|----------|--------|--------|
| 77.4 | beta_lat = N_c * K_NAT = 3/(4*pi) = 0.2387 | [DERIVED] | Lattice coupling identification |
| 77.6 | alpha_s(PDTP) = 2/K_NAT = 2.0 (strong coupling) | [DERIVED] | PDTP = strong SU(3) |
| 77.10 | Lambda/mu = exp(-pi/11) = 0.752 (mild suppression) | [DERIVED] | No hierarchy from SU(3) AF |
| 77.19 | m_cond_QCD = hbar/(c*sqrt(ln(6/beta_lat)/sigma_QCD)) = 0.236 GeV | [PDTP Original] | Reverse chain |
| 77.24 | m_cond <= m_P/sqrt(2) (BH consistency bound) | [DERIVED] | Compton >= Schwarzschild; fixed-G reading only — under bridge it is identically marginal (Part 115, Eq. 115.2) |
| 77.25 | m_cond = m_P saturates BH bound | [CLOSED, Part 115] | superseded: m_P exceeds literal bound by sqrt(2) (115.1); saturation automatic for ANY m_cond under bridge (115.2) — cannot select scale |

### Part 78 additions (Extremal Condensate — 4 remaining A1 paths):

| # | Equation | Status | Source |
|---|----------|--------|--------|
| 78.1 | S_Bek = 2*pi*k_B per cell (m_cond cancels) | [DERIVED] | Bekenstein (1981); R=a_0, E=m_cond*c^2 |
| 78.2 | S_holo = pi per cell (l_P = a_0 tautology) | [DERIVED] | 't Hooft/Susskind; holographic limit by construction |
| 78.3 | N_modes = V*(m_cond*c/hbar)^3/(6*pi^2) | [ESTABLISHED] | Mode counting; monotonic in m_cond |
| 78.4 | eta = 1/(4*a_0^2) = m_cond^2*c^2/(4*hbar^2) | [DERIVED] | Jacobson entropy density |
| 78.5 | M_P^2 = N*Lambda_grav^2; N=1 for PDTP | [ESTABLISHED] | Dvali (2007); one condensate field |
| 78.7 | rho_0 = 12*K_NAT = 3/pi = 0.955 (VEV) | [PDTP Original] | Mexican hat from cosine expansion |
| 78.9 | S_inst = 8*pi^2/g^2 = pi exactly | [PDTP Original] | BPST instanton with g^2=8*pi |
| 78.10 | exp(-S_inst) = exp(-pi) = 0.0432 (10^15x QCD) | [PDTP Original] | Instanton weight; not suppressed |

**Conclusion (Parts 29-35, 77-78):** PDTP determines dimensionless structure (S_Bek, S_holo,
rho_0, S_inst) but not dimensional scale (m_cond). Confirmed after 11 independent paths.

### Part 79 additions (alpha_EM FCC — fine-structure constant):

| # | Equation | Status | Source |
|---|----------|--------|--------|
| 79.1 | alpha_EM(M_P) = 1/64.1 needed for 1/137 at m_e | [DERIVED] | 1-loop QED RG backward solve |
| 79.2 | K_NAT^2 = 1/(4*pi)^2 = 1/157.9 (PDTP coupling^2) | [DERIVED] | Part 55; 13.2% off alpha_EM |
| 79.3 | alpha = Z_0/(2*R_K) = e^2/(4*pi*eps_0*hbar*c) | [EXACT] | Established impedance identity |
| 79.4 | e*g_m = 2*pi*n*hbar (Dirac quantization) | [ESTABLISHED] | Dirac (1931) |
| 79.5 | g_m/e = 1/(2*alpha) = R_K/Z_0 = 68.5 | [DERIVED] | Impedance duality |
| 79.6 | Wyler: alpha_W^{-1} = 137.03608 (0.6 ppm) | [ESTABLISHED] | Wyler (1969); O(4,2) geometry |
| 79.7 | sin^2(theta_W) = 3/8 at GUT scale | [DERIVED] | SU(5) group theory |

**Conclusion (Parts 52, 55-57, 79):** alpha_EM = 1/137.036 is a free parameter of PDTP,
analogous to m_cond for gravity. Same barrier: structure derived, values not.
8 independent approaches, all negative. Confirmed after Part 79 FCC.

### Part 80 additions (dispersion two-phase re-examination):

| # | Equation | Status | Source |
|---|----------|--------|--------|
| 80.1 | E_gap(phi_-) = hbar*sqrt(g*Phi) | [DERIVED] | Part 62 + Part 80 Check 1 |
| 80.2 | phi_- does not couple to A_mu or A_mu^a | [DERIVED] | Part 80 Check 2 (spin-0 vs spin-1) |
| 80.3 | b0_QCD = 7 unchanged by phi_- | [DERIVED] | Part 80 Check 3 (quantum loops) |
| 80.4 | E_gap(BH) = hbar*sqrt(g) ~ 2.83 MeV << E_GUT | [DERIVED] | Part 80 Check 4 |

**Conclusion (Part 80):** Dispersion model re-examined with two-phase phi_-. All 4 fatal
problems persist (2 improved, 2 unchanged). Root cause: coupling running is quantum
(vacuum polarization), not classical dispersion. D3 closed as NEGATIVE CONFIRMED.

### Part 81 additions (wave effects audit — G as combination effect):

| Eq. | Formula | Status | Source |
|-----|---------|--------|--------|
| 81.1 | 1/(16*pi*G) = N_eff * Lambda^2 / (192*pi^2) | [ASSUMED] | Sakharov (1967), Visser (2002) |
| 81.2 | N_eff = 12*pi ~ 37.7 (PDTP-Sakharov consistency) | [DERIVED] | PDTP Original |
| 81.3 | G = hbar*c * m_cond^(-2); all ingredients scale same way | [DERIVED] | PDTP Original |
| 81.4 | Box(phi_+) = -g*cos(psi-phi_+)*sin(phi_-) | [VERIFIED] | Part 61 + Part 81 |

**Conclusion (Part 81):** SOFAR hypothesis REJECTED — all G ingredients scale as m_cond^(-2),
no cross-constraint. 55 wave effects audited: 30 YES, 12 NO. 9 candidate terms tested; none
pin m_cond. DeepSeek derivation has 6 errors (factors, dimensions, wrong mechanism).
Sakharov one-loop with PDTP layer confinement remains open (N_eff = 12*pi needed, 23-29 available).
10/10 Sudoku PASS.

### Part 82 additions (Koide circularity re-examination — D4):

| Eq. | Formula | Status | Source |
|-----|---------|--------|--------|
| 82.1 | r_Yukawa = sqrt(hbar * Phi / (4 * m_P)) | [DERIVED] | PDTP Original (reversed Higgs + screened Poisson) |
| 82.2 | M_0 = mu^2 = 313.84 MeV ~ m_p/3 | [CONFIRMED, 0.3%] | Brannen parametrization |
| 82.3 | theta_0 ~ theta_C = arcsin(V_us) | [SPECULATIVE, 2.2%] | Near-miss; excluded by m_e precision |
| 82.4 | G(M_0)/G = (m_P/M_0)^2 ~ 3.6e38 | [CONFIRMED] | Hierarchy wall |

**Conclusion (Part 82):** D4 remains NEGATIVE — Koide is structure theorem, not scale theorem.
New findings (Parts 37-81) do not change this. phi_- reversed Higgs = chameleon mechanism
(environment-dependent mass, PDTP Original). Yukawa screening at Earth surface ~10^-18 m
(too short for fifth-force tests, consistent with non-observation). theta_0 ~ theta_C at
2.2% but excluded by electron mass sensitivity. M_0 ~ m_p/3 at 0.3% is structural.
7/10 Sudoku PASS (3 expected failures: ratio mismatch, hierarchy, Yukawa range).

### Part 83 additions (N_eff = 6pi gap in Sakharov formula — B1 FCC):

| Eq. | Formula | Status |
|-----|---------|--------|
| 83.1 | G_ind = (6pi/N_eff) * hbar*c / m_cond^2 | [VERIFIED] |
| 83.2 | N_eff = sum_i epsilon_i * nu_i (signed helicity sum) | [STANDARD] |
| 83.3 | N_eff(PDTP, minimal) = 8 (gluon scalars) | [DERIVED] |
| 83.4 | N_eff(PDTP, two-phase) = 10 (+ phi_+, phi_-) | [DERIVED] |
| 83.5 | N_eff(PDTP, +matter) = 34 (+ 24 vortex phases) | [ESTIMATED] |
| 83.6 | G_ind/G = 6pi/N_eff (scheme-independent ratio) | [DERIVED] |

**Conclusion (Part 83):** B1 = PARTIAL — gap characterized, not closed. G_ind = 2.356*G
with 8 gluons confirmed. PDTP N_eff range: 10 (two-phase) to 34 (with matter); target
6pi ~ 18.85 lies between them — physically reasonable. Near-miss: 8 + (4/3)*8 = 18.67
(Casimir enhancement, 1% off). SM signed sum = -62 (fermion-dominated, known issue).
The gap is UNIVERSAL — shared by all induced gravity approaches. 10/10 Sudoku PASS.

### Part 84 additions (Tetrad from SU(3) — B3 FCC Resolution):

| Eq | Expression | Status |
|----|-----------|--------|
| 84.1 | Phi_extended = sqrt(rho_0) * exp(i*phi) * e^a_mu | [ASSUMED] |
| 84.2 | g_mu_nu = eta_ab * e^a_mu * e^b_nu | [ESTABLISHED] |
| 84.4 | g_mu_nu = Tr(d_mu U_dag * d_nu U) | [PDTP Original] |
| 84.5 | h_mu_nu = (eps^2/2) * sum_a (d_mu chi^a)(d_nu chi^a) | [DERIVED] |
| 84.6 | DOF deficit = 10 - 8 = 2 (metric components - SU(3) fields) | [DERIVED] |
| 84.9 | G_ind = (6*pi / N_eff) * hbar*c / m_cond^2 | [DERIVED] |
| 84.10 | G_ind(N_s=8) = (3*pi/4) * G = 2.356 * G | [DERIVED] |

**Conclusion (Part 84):** B3 = PARTIALLY RESOLVED. SU(3) emergent metric (Part 75)
replaces explicit tetrad (Part 12) for linearized gravity: 2 TT modes derived (not
postulated), auto-Lorenz gauge, Fierz-Pauli emergent, pure gauge escaped. Head-to-head:
Part 75 wins 6, Part 12 wins 4, ties 7. Two-phase compatible (4/4 checks pass).
Remaining: 2-DOF deficit for strong-field, N_eff gap (B1). 12/12 Sudoku PASS.

---

## 22. Three Lagrangians — Multiple Mathematical Forms

Each Lagrangian can be expressed in equivalent forms. Different forms expose
different structure — use all forms when testing and deriving.

### 21a. Lagrangian Density (the defining form)

```
U(1):       L = (1/2)(d_mu phi)(d^mu phi) + Sum_i g_i cos(psi_i - phi)
Two-Phase:  L = +g cos(psi - phi_b) - g cos(psi - phi_s)
SU(3):      L = K Tr[(d_mu U^dag)(d^mu U)] + Sum_i g_i Re[Tr(Psi_i^dag U)] / 3
```

### 21b. Action Integral (variational principle)

```
U(1):       S = int d^4x [ (1/2)(d phi)^2 + Sum g_i cos(psi_i - phi) ]
Two-Phase:  S = int d^4x  g [ cos(psi - phi_b) - cos(psi - phi_s) ]
SU(3):      S = int d^4x { K Tr(dU^dag dU) + Sum g_i Re[Tr(Psi_i^dag U)] / 3 }
```

### 21c. Field Equations (Euler-Lagrange) [DERIVED]

```
U(1):       Box(phi) = Sum g_i sin(psi_i - phi)
Two-Phase:  Box(phi_+) = g sin(psi - phi_+) cos(phi_-)
            Box(phi_-) = -g cos(psi - phi_+) sin(phi_-)
SU(3):      K d_mu(U^dag d^mu U) = Sum g_i Psi_i^dag / (6i) + h.c.
```

### 21d. Quadratic (Small Oscillation) Expansion [DERIVED]

cos(x) ~ 1 - x^2/2 for small x:

```
U(1):       L ~ (1/2)(d phi)^2 - (1/2) g (psi - phi)^2     [harmonic oscillator]
Two-Phase:  L ~ 2g (psi - phi_+) phi_-                       [bilinear coupling]
SU(3):      L ~ K Tr(d chi)^2 + Sum g_i (1 - Tr(chi^2)/6)   [U = exp(i chi^a T^a)]
```

### 21e. Product / Lattice Form [DERIVED]

```
U(1):       cos(psi - phi)   [single coupling]
Two-Phase:  2 sin(psi - phi_+) sin(phi_-)   [product of two modes]
SU(3):      -K Re[Tr(U_plaquette)] / 3      [Wilson action on lattice]
```

### 21f. Emergent Metric [DERIVED where noted]

```
U(1):       g_mu_nu from acoustic analogy (Part 12, postulated)
Two-Phase:  g_mu_nu from phi_+ sector (inherits U(1) form)
SU(3):      g_mu_nu = Tr(d_mu U^dag d_nu U)   [DERIVED, Part 75; 2 TT modes]
```

### 21g. Newtonian Limit [DERIVED]

```
U(1):       nabla^2 Phi = 4 pi G rho                        [Poisson equation]
Two-Phase:  nabla^4 phi_+ - g^2 phi_+ = -g^2 psi            [biharmonic; corrected Part 155; no 1/r]
SU(3):      nabla^2 Phi = 4 pi G rho + O(chi^2) corrections [Poisson + SU(3)]
```

### 21h. Summary Table

| Property | U(1) | Two-Phase | SU(3) |
|----------|------|-----------|-------|
| Symmetry | U(1) shift | U(1) x U(1) | SU(3) gauge |
| DOF | 1 scalar | 2 scalars (phi_+, phi_-) | 8 (N^2 - 1) |
| Gravity | +cos phase-lock | phi_+ sector | Tr coupling |
| Novel mode | breathing (massive) | phi_- reversed Higgs | 8 spin-0 adjoint modes (Part 160 (T83f)), Z_3 quarks (conditional) |
| Newton limit | Poisson | biharmonic | Poisson + corrections |
| GW modes | 2 TT + 1 breathing | same + phi_- mode | 2 TT (Fierz-Pauli) |
| Status | 76 parts tested | 16/16 PASS (Part 63) | Einstein recovery (Part 75b) |

**Source:** Parts 1, 37, 61, 75. Cross-reference: Sections 1a-1c above.

---

### Part 86 additions (Nonlinear Einstein — B2 FCC Resolution):

| Eq | Expression | Status |
|----|-----------|--------|
| 86.0 | S_PDTP = K * int d^4x Tr(d_mu U_dag d^mu U)  [principal chiral model] | [ASSUMED] |
| 86.1 | U = I + i*eps*(chi^a T^a) - (eps^2/2)*(chi^a T^a)^2 + ... | [DERIVED] |
| 86.2 | Tr(dU_dag dU)|_{O(eps^2)} = eps^2 * (d_mu chi^a)^2  [linearized] | [DERIVED] |
| 86.3 | Tr(dU_dag dU)|_{O(eps^4)} ~ f^{abc}f^{ade} chi^b chi^d (d chi^c)(d chi^e)  [chi^2*(d chi)^2] | [DERIVED, PDTP Original] |
| 86.4 | R^(2)_EH ~ (d_mu h_nu_rho)^2 - (1/2)(d_mu h)^2  [GR O(h^2)] | [KNOWN] |
| 86.5 | d_mu(U_dag d^mu U) = 0  [sigma model field eq; NOT Einstein] | [DERIVED] |
| 86.6 | N_boundary = A / a_0^2  [horizon boundary cells] | [DERIVED, PDTP Original] |
| 86.7 | S_PDTP = k_B * ln(2) * A / a_0^2  [microscopic entropy] | [DERIVED, PDTP Original] |
| 86.8 | S_BH = k_B * A / (4*l_P^2)  [Bekenstein-Hawking] | [KNOWN] |
| 86.9 | S_PDTP/S_BH|_{a_0=l_P} = 4*ln(2) = 2.773  [entropy gap at baseline] | [DERIVED, PDTP Original] |
| 86.10 | a_0 = 2*sqrt(ln(2))*l_P ~ 1.665*l_P  [entropy matching condition] | [DERIVED, PDTP Original] |
| 86.11 | delta_Q = hbar*a*ln(2)/(2*pi*c*a_0^2) * dA  [PDTP Clausius] | [DERIVED, PDTP Original] |
| 86.12 | G_mu_nu = 8*pi*G_eff T_mu_nu  [Jacobson + S_PDTP; exact at a_0=1.665*l_P] | [DERIVED, PARTIAL] |
| 86.13 | nabla^4 phi_+ - g^2 phi_+ = -g^2 psi  [corrected Part 155; was nabla^4 Phi + 4g^2 Phi] | [DERIVED, corrected] |
| 86.14 | Phi(r) ~ source/(8*pi*r)  [biharmonic Green's fn at r << r* = l_P] | [DERIVED] |

**Conclusion (Part 86):** B2 = PARTIALLY RESOLVED. Three strategies explored:
(1) O(eps^4) sigma model: NEGATIVE — generates chi^2*(d chi)^2 but GR needs (d h)^2; field equations structurally different.
(2) PDTP microscopic entropy: S = k_B*ln(2)*A/a_0^2 [PDTP Original]; entropy-area law holds at a_0 = 1.665*l_P.
(3) Jacobson + S_PDTP: full GR derived at corrected a_0 [PARTIAL].
Gap convergence: entropy gap 4*ln(2)=2.773 and Sakharov gap 3*pi/4=2.356 both ~2-3 independently. 12/12 PASS.

---

### Part 87 additions (Cosmological Constant — A3 FCC):

| Eq | Expression | Status |
|----|-----------|--------|
| 87.1 | rho_vac ~ N_eff * hbar*c / (16*pi^2 * a_0^4)  [Sakharov vacuum sum] | [DERIVED] |
| 87.2 | rho_vac_PDTP = hbar/(c*a_0^4) = rho_Planck/(4*ln(2))^2 = rho_P/7.68  [entropy-corrected] | [DERIVED, PDTP Original] |
| 87.3 | V(phi_-) = -2*g*cos(phi_-)  [two-phase vacuum potential] | [DERIVED, Part 61] |
| 87.4 | rho_Lambda_PDTP = g_phys * phi_-_vac^2  [Lambda = phi_- VEV] | [DERIVED, PDTP Original] |
| 87.5 | phi_-_vac = sqrt(rho_Lambda/g_phys) ~ 10^-70 rad  [cosmological phase offset] | [DERIVED, PDTP Original] |
| 87.6 | Lambda(t) = g * phi_-_vac(t)^2  [dynamical cosmological constant] | [SPECULATIVE, PDTP Original] |

**Conclusion (Part 87):** A3 = CONFIRMED FREE PARAMETER -- CLOSED. Seven approaches all fail to
derive Lambda. Reframe succeeds: Lambda = g*phi_-_vac^2 (VEV of phi_- field). Lambda is
dynamical in PDTP: w(z) != -1 [SPECULATIVE, consistent with DESI 2024]. rho_Planck_PDTP =
rho_Planck/7.68 [PDTP Original from entropy correction]. 12/12 Sudoku PASS.

---

### Part 88 additions (Hubble Tension — C1 FCC):

| Eq | Expression | Status |
|----|-----------|--------|
| 88.0a | H_0^CMB = 67.4 km/s/Mpc [Planck 2020] | [ASSUMED] |
| 88.0b | H_0^SH0ES = 73.04 km/s/Mpc [Riess+2022] | [ASSUMED] |
| 88.1 | phi_-_ddot + 3*H(z)*phi_-_dot + m_phi_-^2*phi_- = 0  [phi_- EOM in FRW] | [DERIVED] |
| 88.2 | m_phi_-^2 = 0 in vacuum (reversed Higgs, Part 62)  -> phi_-_dot = 0 -> w = -1 | [DERIVED] |
| 88.3 | rho_phi_-(z=3000)/rho_EDE_req = 4.4e-10  (9.4 orders deficit) | [COMPUTED, PDTP Original] |
| 88.4 | phi_-_vac_EDE = sqrt(rho_EDE/g_phys) ~ 5.41e-66 rad  (4.7 orders above today) | [COMPUTED, PDTP Original] |
| 88.5 | delta_H_0/H_0 ~ (l_P/r_s)^2 = 1.27e-119  (biharmonic; 118 orders too small) | [COMPUTED] |
| 88.6 | V_EDE(phi_-) = g*phi_-^2 + lambda*phi_-^4  [tracking attractor; NOT in PDTP] | [SPECULATIVE, PDTP Original] |

### Part 89 additions (Condensate Layer Optics):

| Eq | Expression | Status |
|----|-----------|--------|
| 89.1 | omega^2 = c^2*k^2 + omega_gap^2  [condensate phonon dispersion] | [ASSUMED] |
| 89.2 | omega_gap = m_cond * c^2 / hbar  [gap from condensate mass] | [DERIVED] |
| 89.3 | n_eff(omega) = sqrt(1 - (omega_gap/omega)^2)  [plasma-type index] | [DERIVED] |
| 89.4 | sin(theta_c) = n_C2/n_C1  [Snell's law critical angle at B1] | [DERIVED] |
| 89.5 | lambda_evan(B1,E=0) = hbar/(Lambda_QCD*c) = 0.987 fm  [QCD scale] | [DERIVED, PDTP Original] |
| 89.6 | lambda_evan(B2,E=0) = hbar/(m_W*c) = 0.00245 fm  [weak force range] | [DERIVED, PDTP Original] |
| 89.7 | lambda_evan(B1)/lambda_evan(B2) = m_W/Lambda_QCD = 402  [force range ratio] | [DERIVED, PDTP Original] |
| 89.8 | sigma_DM/m = 4 pi G^2 m_DM/v^4 = 5.2e-49 m^2/kg << Bullet Cluster bound  [DM self-interaction; CORRECTED Part 118 — original G/c^4 form was dimensionally inconsistent] | [DERIVED, corrected 118] |

**Conclusion (Part 89):** B7 first investigation complete. Force ranges of QCD (~1 fm) and
weak interaction (~0.002 fm) derived as evanescent penetration depths at C1/C2 and C2/C3
boundaries. n_eff hierarchy confirmed: n_C1=1 > n_C2(E) > n_C3(E). Dark matter as
mode-mismatch U(1)-only C1 vortex: gravity-only coupling, Bullet Cluster safe. Full FCC +
wave effects check pending (TODO_03 B7, Priority 12). 12/12 Sudoku PASS.

---

### Part 91 additions (Koide theta_0 -- A4 FCC):

| Eq.   | Expression | Status | Source |
|-------|------------|--------|--------|
| 91.1  | sqrt(m_i) = mu*(1+sqrt(2)*cos(theta_0+2*pi*i/3)) | [DERIVED, Part 53] | Brannen |
| 91.2  | m_e=0.511, m_mu=105.66, m_tau=1776.86 MeV; m_u=2.16, m_c=1273, m_t=172690 MeV | [EMPIRICAL] | PDG 2023 |
| 91.3  | theta_0(lep)=2/9, theta_0(up)~2/27 (+0.6%), theta_0(dn)~1/9 (+0.9%) | [SPECULATIVE] | PDTP Original |
| 91.4  | theta_0(sector) ~ 2/3^n pattern (n=2 lep, n=3 up) | [SPECULATIVE] | PDTP Original |
| 91.5  | Q_lep=2/3 (Z3-neutral); Q_quark != 2/3 (Z3-charged) | [DERIVED] | PDTP Original |
| 91.6  | Q_nu = 2/3, delta_nu = sqrt(2) [ASSUMED for neutrinos] | [ASSUMED] | PDTP Original |
| 91.7  | Dm2_21=7.53e-5 eV^2, Dm2_31=2.453e-3 eV^2 (NO) | [EMPIRICAL] | NuFIT 5.3 2023 |
| 91.8  | theta_nu = 0.4834 rad (NO, from ratio R=32.57) | [DERIVED] | PDTP Original |
| 91.9  | m_nu1=0.37 meV, m_nu2=8.69 meV, m_nu3=49.5 meV, Sum=58.6 meV (NO) | [DERIVED] | PDTP Original |
| 91.10 | Q_nu = 0.52 (signed Brannen; f_1 < 0 for lightest nu) | [DERIVED] | PDTP Original |
| 91.11 | Sum(m_nu) = 58.6 meV [FALSIFIABLE: CMB-S4/Euclid ~2030] | [FALSIFIABLE] | PDTP Original |
| 91.12 | SU(5) Z5 angles all >20% off theta_0 [NEGATIVE] | [NEGATIVE] | PDTP Original |
| 91.13 | Best PDTP scan angle: C2_fund/(2*pi)=4.5% off [NEGATIVE] | [NEGATIVE] | PDTP Original |

**Conclusion (Part 91):** A4 CONFIRMED FREE PARAMETER (12/12 PASS). theta_0 = 2/9 not
generated by SU(5) center, Casimir angles, or any PDTP-derived angle. Cross-sector pattern
theta_0 ~ 2/3^n is suggestive but unconfirmed (quark mass uncertainty). New PDTP Original
result: neutrino masses predicted as Sum=58.6 meV (NO) from Koide + oscillation data,
testable by CMB-S4/Euclid. Finding: lightest neutrino in signed Brannen regime (f_1 < 0),
giving Q_nu = 0.52, distinct from charged lepton Q = 2/3.

---

### Part 93 additions (Three generations B5 + Spin-statistics B6):

| Eq.   | Expression | Status | Source |
|---|---|---|---|
| 93.1  | N_gen = \|Z(SU(3))\| = \|Z_3\| = 3 [EXACT] | [DERIVED] | PDTP Original |
| 93.2  | N_nu = Gamma_inv/Gamma_nu_SM = 2.999 [LEP] | [EMPIRICAL] | ALEPH+DELPHI+L3+OPAL (2006) |
| 93.3  | Koide Q = 2/3 [Z_3 3-body identity; k=0,1,2 only] | [DERIVED] | Part 53 + PDTP Original |
| 93.4  | Fermi: Gamma(lepton) = G_F^2 m^5/(192*pi^3) per leptonic channel | [DERIVED] | Fermi (1934) |
| 93.5  | Finkelstein-Rubinstein: exchange phase = e^{i*pi*n} in 3+1D condensate | [ASSUMED] | Finkelstein & Rubinstein (1969) |
| 93.6  | Berry phase for vortex winding n: (-1)^n [DERIVED] | [DERIVED] | PDTP Original |
| 93.7  | Pauli exclusion: A + (-1)*A = 0 for n=1 vortices [DERIVED] | [DERIVED] | PDTP Original |
| 93.8  | Z_2 vortex 2pi rotation -> phase (-1); 4pi -> (+1) [spin-1/2] | [DERIVED] | PDTP Original |

**Conclusion (Part 93):** B5 KEY DERIVATION + B6 FULL DERIVATION (12/12 PASS).
B5: N_gen = |Z_3| = 3 from SU(3) center [PDTP Original] -- not dynamical, group theory.
Supporting: LEP N_nu = 2.999, Koide Q = 2/3 (3-body only), Fermi Gamma ~ m^5 verified.
Weak decay cutoff 2572 GeV >> LEP exclusion 102 GeV: Z_3 group structure, not Fermi, limits N_gen.
B6: Berry phase (-1)^n -> Fermi-Dirac for n=1; Pauli exclusion derived; spin-1/2 from Z_2 winding.
All from Finkelstein-Rubinstein theorem -- no extra postulate for statistics.
Remaining: why SU(3) specifically (not SU(2) or SU(4))? -> C3 open problem.

---

### Part 92 additions (EW condensate -- A5 FCC: sin^2(theta_W) and v_EW):

| Eq.   | Expression | Status | Source |
|---|---|---|---|
| 92.0  | SU(5) embedding: Y = (1/sqrt(60))*diag(-2,-2,-2,+3,+3) | [ASSUMED] | Georgi & Glashow (1974) |
| 92.1  | SU(5) normalization: g_1 = sqrt(5/3) * g_Y | [ASSUMED] | Georgi & Glashow (1974) |
| 92.2  | GUT unification: g_1 = g_2 = g_3 = g_GUT at M_GUT | [ASSUMED] | Standard GUT |
| 92.3  | From 92.1+92.2: g_Y = sqrt(3/5) * g_GUT | [DERIVED] | PDTP Original |
| 92.4  | Weinberg angle: sin^2(theta_W) = g_Y^2/(g_Y^2+g_2^2) | [DERIVED] | Weinberg (1967) |
| 92.5  | sin^2(theta_W)(M_GUT) = (3/5)/(8/5) = 3/8 [EXACT] | [DERIVED] | PDTP Original |
| 92.6  | One-loop RGE: d(1/alpha_i)/d(ln mu) = b0_i/(2*pi) | [DERIVED] | Jones (1981) |
| 92.7  | M_GUT from alpha_2=alpha_3: t = Delta(1/alpha)*2pi/(b0_3-b0_2) | [DERIVED] | PDTP Original |
| 92.8  | 1-loop prediction: sin^2(theta_W)(m_Z) ~ 0.210 (9% off 0.231) | [PARTIAL] | PDTP Original |
| 92.9  | v from G_F: v = 1/sqrt(sqrt(2)*G_F) = 246.22 GeV | [DERIVED] | Fermi (1934)/PDG |
| 92.10 | EW hierarchy: v/m_P = 2.02e-17 [FREE PARAM] | [OBSERVED] | PDTP Original |
| 92.11 | Higgs self-coupling: lambda = m_H^2/(2*v^2) = 0.1294 [free] | [OBSERVED] | ATLAS+CMS (2012) |
| 92.12 | Top Yukawa: y_t = sqrt(2)*m_top/v ~ 0.994 [free] | [OBSERVED] | PDG |

**Conclusion (Part 92):** A5 PARTIAL + FREE PARAM (12/12 PASS). sin^2(theta_W)(M_GUT) = 3/8
DERIVED from SU(5) group normalization -- unique in A-series (A1-A4 fully free).
One-loop running gives sin^2(theta_W)(m_Z) ~ 0.210 (9% gap; SUSY-SU(5) closes to <1%).
v = 246 GeV CONFIRMED FREE PARAMETER (C3 condensate density; same status as A1, A2, A3).
SM non-unification: alpha_1/alpha_GUT ~ 1.30 at M_GUT (non-SUSY SM fails to unify).

---

### Part 94 additions (A6 FCC: Coupling constant g):

| Eq.   | Expression | Status | Source |
|---|---|---|---|
| 94.0  | G = hbar*c/m_cond^2 [reference Eq 2a] | [DERIVED] | Part 33 |
| 94.1  | g = m_cond*c^2/hbar [units: rad/s] | [PDTP Original] | Part 34 |
| 94.2  | m_cond = hbar*g/c^2 [from 94.1] | [DERIVED] | Part 94 |
| 94.3  | G = c^5/(hbar*g^2) [sub 94.2 into 94.0] | [DERIVED] | PDTP Original |
| 94.4  | G * g^2 = c^5 / hbar [EXACT constraint] | [PDTP Original, DERIVED] | Part 94 |
| 94.5  | g = sqrt(c^5/(hbar*G)) = omega_Planck ~ 1.855e43 rad/s | [DERIVED] | PDTP Original |
| 94.6  | l_P = c/g; t_P = 1/g; m_P = hbar*g/c^2; E_P = hbar*g | [DERIVED] | Part 94 |
| 94.7  | omega_gap = g [breathing mode gap = PDTP coupling] | [DERIVED] | Eq 6a + Part 94 |
| 94.8  | g^2 = biharmonic coefficient in nabla^4 phi_+ - g^2 phi_+ (corrected Part 155; was 4g^2) | [DERIVED, corrected] | Eq 2e + Part 94 |
| 94.9  | n = (g/c)^3 = 1/l_P^3 [condensate number density] | [DERIVED] | Eq 4d + Part 94 |
| 94.10 | omega_phi(Earth) = sqrt(g*Phi_E) ~ 3.41e25 rad/s ~ 22.4 GeV (corrected Part 157; was 31.7) | [DERIVED] | Eq 6c + Part 94 |
| 94.11 | G, g, m_cond: THREE NAMES for the same free parameter | [NEGATIVE] | PDTP Original |

**Conclusion (Part 94):** A6 PARTIAL + FREE (12/12 PASS).
NEW RESULT: G*g^2 = c^5/hbar [PDTP Original, DERIVED]. g = omega_Planck ~ 1.855e43 rad/s.
All Planck units (l_P, t_P, m_P, E_P) follow from g alone.
NEGATIVE: g is NOT independently determined. G, g, m_cond are equivalent encodings of one free parameter.
A6 reduces to A1: until m_cond = m_P is derived from topology, g = omega_P remains a consequence of G.
Note: Jeans eigenvalue (Eq 2f) uses g in natural units [mass^2]; Eq 4e uses SI [rad/s]. Different normalizations.
Observational path: measure omega_gap (breathing mode GW) => independent g => test G*g^2=c^5/hbar.

---

### Part 95 additions (A7 FCC: Is c emergent?):

| Eq.   | Expression | Status | Source |
|---|---|---|---|
| 95.0  | c_s = sqrt(g_GP * n / m_cond) [reference Eq 4b] | [DERIVED] | Part 34 |
| 95.1  | c_s^2 = c^2 exactly for any m_cond [algebraic] | [DERIVED] | Part 95 |
| 95.2  | omega_0 = g = m_cond*c^2/hbar [condensate natural freq] | [DERIVED] | Eq 4e |
| 95.3  | l_0 = l_P = c/g [lattice spacing] | [DERIVED] | Eq 2b |
| 95.4  | c = omega_0 * l_0 = g * l_P [lattice identity] | [DERIVED] | Part 95 |
| 95.5  | Photon (phonon): omega = c*k, v_g = c [massless] | [PDTP Original] | Part 95 |
| 95.6  | Vortex (matter): v_g = c^2*k/omega < c [massive] | [PDTP Original] | Part 95 |
| 95.7  | g_eff = g * J_0(phi_0) [Bessel/Floquet renorm] | [PDTP Original] | Part 95 |
| 95.8  | c_eff = c * sqrt(J_0(phi_0)) [variable c from osc.] | [PDTP Original] | Part 95 |
| 95.9  | Light stop: J_0(phi_0)=0 => phi_0=2.4048 => c_eff=0 | [PDTP Original, SPECULATIVE] | Part 95 |
| 95.10 | c_local = c * sqrt(n_local/n_0) [variable c from density] | [PDTP Original] | Part 95 |
| 95.11 | k_J << k_Planck: k_J/k_P = 3.9e-22 [Jeans nuclear scale] | [DERIVED] | Eq 6b + Part 95 |

**Conclusion (Part 95):** A7 PARTIAL + FREE (12/12 PASS).
c = c_s(C1) = sqrt(g_GP*n/m_cond) DERIVED from condensate parameters; holds for any m_cond [STRUCTURAL].
Photons travel at c because they ARE massless phonons; matter (vortices) travels at v<c [PDTP Original].
NEW: c_eff = c*sqrt(J_0(phi_0)) -- Bessel renorm under condensate oscillation [PDTP Original].
NEW: "Light stop" at phi_0=2.4048: spacetime analog of Hau (1999) experiment [SPECULATIVE].
NEW: c_local = c*sqrt(n_local/n_0) -- variable c from density variation [PDTP Original].
NEGATIVE: numerical value of c reduces to A1 (m_cond free).
Hau analogy: same formula as PDTP, different condensate; spacetime n ~ 10^86 times denser.
k_J << k_Planck: Jeans instability scale is nuclear (~0.26 pm), not Planck.

---

### Part 96 additions (B7 FCC: Condensate Layer Optics):

| Eq.   | Expression | Status | Source |
|---|---|---|---|
| 96.1  | E_Bragg(C2) = pi * hbar*c / a_C2 = pi * Lambda_QCD ~ 628 MeV | [DERIVED, PDTP Original] | Part 96 |
| 96.2  | E_Bragg(C3) = pi * hbar*c / a_C3 = pi * m_W*c^2 ~ 252 GeV | [DERIVED, PDTP Original] | Part 96 |
| 96.3  | E_Bragg_C1 / E_Bragg_C2 = E_Planck / Lambda_QCD ~ 6.1e22 | [DERIVED] | Part 96 |
| 96.4  | W = k_B*T_QCD / Lambda_QCD = 150/200 = 0.75 [Anderson disorder] | [DERIVED] | Part 96 |
| 96.5  | xi_loc = a_C2 / W^2 ~ 1.75 fm ~ 2 proton radii [1D Anderson] | [DERIVED, PDTP Original] | Part 96 |
| 96.6  | NA = sqrt(n_C1^2 - n_C2^2) = 1 [C1 fiber, sub-gap modes] | [DERIVED] | Part 96 |
| 96.7a | m_phi-^2 = 2*g_SI*Phi_Newton [phi_- mass from gravity; Part 62] | [PDTP Original] | Part 62, 96 |
| 96.7b | lambda_B2 < lambda_phi-(Earth) < lambda_B1 [ordering near Earth] | [DERIVED] | Part 96 |
| 96.8  | omega_phi(Earth) ~ 3.41e25 rad/s ~ 22.4 GeV (corrected Part 157; was 31.7); lambda ~ 0.0085 fm (was 0.006) | [DERIVED] | Part 94+96 |
| 96.9  | m_DM = m_P / n for U(1)-only vortex, winding n = 1,2,3,... | [DERIVED, PDTP Original] | Part 33+96 |

**Conclusion (Part 96):** B7 FULL FCC COMPLETE (24/24 PASS).
Three condensate layers (C1/C2/C3) and boundaries (B1/B2) fully analyzed with wave effects.
NEW: Bragg resonances E_Bragg(C2)~628 MeV, E_Bragg(C3)~252 GeV [PDTP Original, testable].
NEW: Anderson localization xi_loc~1.8 fm at B1 (QCD thermal disorder W=0.75) [PDTP Original].
C1 acts as optical fiber (NA=1) for all sub-gap excitations; gluon fiber NEGATIVE.
phi_- creates PDTP-specific evanescent scale: 0.0085 fm near Earth (corrected Part 157; was 0.006) (between B1 and B2) [PDTP Original].
DM mass spectrum m_P/n (wimpzilla to Lambda_QCD); all Bullet Cluster safe.
phi_- is NOT a 4th boundary -- C1 mode, smooth variation with gravitational potential.
Status change: OPEN (HIGH) --> FULL FCC COMPLETE -- CLOSED.

---

### Part 98 additions (T1: PDTP Refractive Index):

**Source:** Part 98, `simulations/solver/pdtp_refractive_index.py` (Phase 66); `docs/research/pdtp_refractive_index.md`

| Eq | Formula | Tag | Source |
|----|---------|-----|--------|
| 98.1  | n_PDTP = 1/cos(Delta) = 1/alpha [from acoustic metric g_tt = -alpha^2*c^2] | [DERIVED, PDTP Original] | Part 98 |
| 98.2  | alpha = sqrt(-g_tt/c^2) = sqrt(1 - 2GM/(rc^2)) [PDTP-Schwarzschild identification] | [DERIVED] | Part 98 |
| 98.3  | n_PDTP ~ 1 + GM/(rc^2) [weak-field first order] | [DERIVED] | Part 98 |
| 98.4  | n_GR ~ 1 + 2GM/(rc^2) [GR isotropic Schwarzschild benchmark] | [ESTABLISHED] | GR / Part 31 |
| 98.5  | (n_GR - 1)/(n_PDTP - 1) = 2 [scalar vs tensor factor-of-2] | [DERIVED, PDTP Original] | Part 98 |
| 98.6  | theta_scalar = 2GM/(bc^2) = 0.875" at Sun [PDTP U(1) scalar deflection] | [DERIVED] | Part 98 |
| 98.7  | theta_GR = 4GM/(bc^2) = 1.75" at Sun [PDTP SU(3) / GR tensor deflection] | [ESTABLISHED] | Part 98 |
| 98.8  | n -> inf as r -> r_S = 2GM/c^2 [TIR at event horizon] | [DERIVED, PDTP Original] | Part 98 |
| 98.9  | n_1 sin(theta_1) = n_2 sin(theta_2) [Snell's law at condensate boundaries] | [STANDARD] | Part 98 |
| 98.10 | n_+/n_- = 1/cos(Delta_+/Delta_-) [two-phase refractive indices] | [DERIVED, PDTP Original] | Part 98 |

**Conclusion (Part 98):** T1 COMPLETE (10/10 Sudoku PASS).
n_PDTP = 1/alpha derived from acoustic metric (g_tt = -alpha^2 c^2, Part 73).
PDTP scalar (U(1)) gives n ~ 1+GM/(rc^2) = HALF of GR isotropic; PDTP SU(3) recovers GR.
Factor-of-2 is the scalar-vs-tensor gravity discriminator (Eddington 1919 test).
TIR at Schwarzschild radius derived: n -> inf as r -> r_S.
Two-phase: n_- ~ 1 (negligible), n_+ = single-phase. G_eff = 2*G_bare (at equal g; Part 156).
Speculative: two-phase factor-2 may close lensing gap without SU(3).

---

### Part 99 additions (T2: Critical Point tan(Delta)=1):

**Source:** Part 99, `simulations/solver/tan_critical_point.py` (Phase 67); `docs/research/tan_critical_point.md`

| Eq | Formula | Tag | Source |
|----|---------|-----|--------|
| 99.1 | ddot(Delta) = -2g sin(Delta) [pendulum equation for Delta=psi-phi] | [DERIVED] | Part 99 |
| 99.2 | V(Delta) = -2g cos(Delta) [effective potential] | [DERIVED] | Part 99 |
| 99.3 | tan(Delta_c) = 1, Delta_c = pi/4 [force-coupling crossover] | [PDTP Original, DERIVED] | Part 99 |
| 99.4 | tan<1: coupling dominates; tan=1: crossover; tan>1: force dominates | [PDTP Original, DERIVED] | Part 99 |
| 99.5 | n_c = 1/cos(pi/4) = sqrt(2) [refractive index at crossover] | [PDTP Original, DERIVED] | Part 99 |
| 99.5a | alpha_c = cos(pi/4) = 1/sqrt(2) [coupling at crossover] | [DERIVED] | Part 99 |
| 99.6 | f_c = 1 - 1/sqrt(2) approx 0.293 [energy fraction at crossover] | [PDTP Original, DERIVED] | Part 99 |
| 99.7 | omega_0^2 = 2g [breathing mode, linearised at Delta=0] | [DERIVED] | Part 99 |
| 99.8 | eigenvalue at Delta=pi: +2g (unstable) | [DERIVED] | Part 99 |

**Conclusion (Part 99):** T2 COMPLETE (10/10 Sudoku PASS).
tan(Delta)=1 is a force-coupling crossover, NOT a bifurcation. Fixed points: Delta=0 (stable), Delta=pi (unstable).
n_c = sqrt(2) at crossover is a universal PDTP prediction (independent of g and m_cond).
Energy fraction 1-1/sqrt(2) approx 29.3% is the "sizzling onset" threshold.
Two-phase: n_+ = sqrt(2) at Delta_+=pi/4 (same as single-phase, negligible phi_- correction in vacuum).

---

### Part 100 additions (T16: Two-Phase G_eff Lensing Check):

**Source:** Part 100, `simulations/solver/two_phase_lensing.py` (Phase 68); `docs/research/two_phase_lensing.md`
**Verdict:** NEGATIVE — G_eff = 2*G_bare does NOT close the factor-of-2 lensing gap.

| Eq | Formula | Tag | Source |
|----|---------|-----|--------|
| 100.1 | Two independent factor-of-2s: Factor A (G_eff/force law, Part 61) != Factor B (lensing/geodesic, g_ij) | [DERIVED, PDTP Original] | Part 100 |
| 100.2 | theta_GR/theta_PDTP = 2, invariant under G -> f*G for any scalar f | [DERIVED, VERIFIED by SymPy] | Part 100 |
| 100.3 | theta = (1+gamma)*G*M/(b*c^2), PPN lensing formula [scalar gamma=0, GR gamma=1] | [ESTABLISHED] | Will (2014) |

**Conclusion (Part 100):** T16 COMPLETE (9/10 Sudoku PASS).
NEGATIVE: G_eff=2*G_bare (Part 61) is already absorbed into measured G_N; cannot reuse.
Ratio theta_GR/theta_PDTP = 2 is algebraically invariant under any G rescaling (SymPy verified).
Bergmann-Wagoner theorem: ANY scalar field (including phi_+) gives PPN gamma=0 => lensing factor=1, not 2.
GR requires gamma=1 (Cassini 2003: gamma = 1 +/- 2e-5).
Fix requires SU(3) spatial metric (Part 75): g_ij = Tr(dU_dag dU) gives gamma=1 [SPECULATIVE, not yet derived].
Changelog: 2026-04-06.

### Part 101 additions (T21: Condensate Compression as Spatial Curvature):

**Source:** Part 101, `simulations/solver/condensate_compression.py` (Phase 69); `docs/research/condensate_compression.md`
**Verdict:** MIXED — compression confirmed, but static condensate gives zero lensing.

| Eq | Formula | Tag | Source |
|----|---------|-----|--------|
| 101.1 | omega_eff^2 = g * alpha = g * cos(Delta) [oscillation slowing near matter] | [DERIVED, PDTP Original] | Part 101 |
| 101.2 | n(r)/n_0 = 1 + u, u = GM/(rc^2) [Thomas-Fermi condensate compression] | [DERIVED] | Part 101 |
| 101.3 | n_eff = 1 for static condensate (conformally flat: g_00 ~ g_ij ~ (1+u)) | [DERIVED, NEGATIVE] | Part 101 |
| 101.4 | v_PDTP = GM/(c*r^2) [linearized PDTP phase gradient velocity] | [DERIVED] | Part 101 |
| 101.5 | BH unification: alpha->0, omega_eff->0, n->inf are equivalent at r=r_S | [DERIVED, PDTP Original] | Part 101 |

**Conclusion (Part 101):** T21 COMPLETE (9/10 Sudoku PASS).
MIXED: Compression confirmed (n/n_0 = 1+u), oscillation slowing confirmed (omega^2 = g*alpha),
black hole unification (TIR = frozen condensate = density divergence) confirmed.
NEGATIVE: Static condensate -> conformally flat metric -> n_eff = 1 -> zero lensing.
KEY INSIGHT: Lensing requires FLOW (v = sqrt(2GM/r)), not just compression.
PG flow breaks conformal symmetry; static compression does not.
OPEN: Linearized v_PDTP = GM/(cr^2) is 12 orders too small vs v_PG = sqrt(2GM/r).
Changelog: 2026-04-06.

### Part 102 additions (T3: Loss Tangent and Dark Energy Crossover):

**Source:** Part 102, `simulations/solver/t3_loss_tangent.py` (Phase 70); `docs/research/loss_tangent_dark_energy.md`
**Verdict:** PARTIAL — structural mapping works; no new z-scale; w_a under-predicted.

| Eq | Formula | Tag | Source |
|----|---------|-----|--------|
| 102.0 | ddot(Delta) + 3H dot(Delta) = -2g sin(Delta) [full pendulum with Hubble friction] | [DERIVED, PDTP Original] | Part 102 |
| 102.1 | epsilon(Delta, H) = g (1 + cos Delta) / (9 H^2) [full-pendulum slow-roll] | [DERIVED, PDTP Original] | Part 102 |
| 102.2 | g_eff = 2g [harmonic limit Delta->0 matches Part 25 exactly] | [DERIVED] | Part 102 |
| 102.3 | V(Delta) / V(pi/2) = 1 - cos Delta [normalised potential] | [DERIVED] | Part 102 |
| 102.4 | f_c = V(pi/4)/V(pi/2) = 1 - 1/sqrt(2) ~ 0.293 [sizzling energy fraction] | [DERIVED] | Part 102 |
| 102.5 | w_a = -6 eps_0 Omega_m / (eps_0 + 1)^2 [Case A, constant g] | [DERIVED, PDTP Original] | Part 102 |
| 102.6 | w(Delta, H) = (eps - 1)/(eps + 1) via Eq 102.1 [full-pendulum EOS] | [DERIVED, via Part 25] | Part 102 |
| 102.7 | eps_0 = (1 + w_0)/(1 - w_0) = 0.0947 [DESI DR2 w_0 = -0.827 inversion] | [DERIVED, OBSERVATIONAL] | Part 102 |

**Conclusion (Part 102):** T3 PARTIAL (10/10 Sudoku PASS; 6/6 SymPy residuals = 0).
POSITIVE: Full-pendulum slow-roll derived from Part 99 EOM; harmonic limit reproduces
Part 25 with g_eff = 2g exactly; Case A (Delta_0 = pi/4) gives g ~ 2.4e-36 s^-2 within
10% of Part 25's independent inference; f_c ~ Omega_m,0 coincidence within 7% [SPECULATIVE].
NEGATIVE: Slow-roll attractor damps Delta -> 0 (rising drift picture is WRONG); w_a = -0.149
vs DESI -0.75 (factor 5 too small, same as Part 25 m=0); NO new z-scale (Delta=pi/4 is
a phase-space threshold, not a redshift threshold); T3 is algebraically identical to
Part 25 m=0 via the identity (1-w_0^2)/2 = 2*eps/(eps+1)^2 [SymPy verified].
Changelog: 2026-04-07.

---

**Conclusion (Part 88):** C1 = NEGATIVE (confirmed) -- CLOSED. All 5 mechanisms fail:
(1) phi_- EDE: frozen (m=0 -> w=-1) AND 9.4 orders too weak.
(2) phi_- -> G variation: G constant; phi_- not coupled to m_cond.
(3) Biharmonic: 118 orders too small (sub-Planck only).
Missing physics: positive phi_-^4 quartic term in condensate potential.
Falsifiable: DESI w(z) distinguishes systematics vs real physics. 12/12 Sudoku PASS.

---

### Part 103 additions (T24: Backward GR -> PDTP Lagrangian):

**Source:** Part 103, `simulations/solver/t24_gr_reverse.py` (Phase 71); `docs/research/gr_reverse_pdtp.md`

Changelog: 2026-04-11.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 103.1 | phi_PG(r) = -(4/3)(m_cond/hbar)sqrt(2GMr) | [DERIVED] | PG reverse map; phi ~ r^(1/2) |
| 103.2 | Lap(phi_PG) = (3A)/(4r^(3/2)) != 0 | [DERIVED] | Vacuum not field-free; SymPy SV2 |
| 103.3 | Delta_gamma = gamma_GR - gamma_scalar = 1 | [DERIVED] | PPN formalism |
| 103.4 | theta_GR/theta_scalar = 2 | [DERIVED] | (1+gamma) ratio; SymPy SV6 |
| 103.5 | R_acoustic ~ (d_i d_j phi)^2 + ... | [DERIVED] | Higher-derivative; cannot fix g_ij |
| 103.6 | g_ij needs >= 6 DOF; SU(3) = 8 (minimal) | [DERIVED] | DOF counting; SymPy SV7-SV8 |
| 103.7 | g_mu_nu = (1/3)Tr(dU^dag dU) [minimum fix] | [DERIVED] | Part 75; chiral model metric |

Verdict: CONSTRUCTIVE NEGATIVE. Scalar PDTP gives gamma=0 (no spatial curvature).
Three alternative fixes tested and rejected: (A) Brans-Dicke (circular),
(B) higher-derivative scalar (DOF counting), (C) Nordstrom (gamma=-1).
SU(3) (Part 75) is the minimal fix. ADM orphan: g_ij requires tensor field.
Architecture: L_full = L_U1(time sector) + L_SU3(space sector).
Sudoku 10/10 PASS. SymPy 8/8 VERIFIED.

### Part 104 additions (T23: Hilbert Space sin^2 Term):

**Source:** Part 104, `simulations/solver/t23_sin2_term.py` (Phase 72); `docs/research/sin2_hilbert_term.md`

Changelog: 2026-04-12.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 104.1 | V_eff(D) = -2g cos(D) + 2 lambda cos^2(D) | [PDTP Original, DERIVED, SymPy VERIFIED] | Extended potential with sin^2 |
| 104.2 | Box(phi) = g sin(D) - lambda sin(2D); Box(psi) = -g sin(D) + lambda sin(2D) | [PDTP Original, DERIVED, SymPy VERIFIED] | Momentum conserved |
| 104.3 | omega^2(D=0) = 2g - 4*lambda | [PDTP Original, DERIVED, SymPy VERIFIED] | Stability; critical at lambda=g/2 |
| 104.4 | D* = arccos(g/(2*lambda)), lambda >= g/2 | [PDTP Original, DERIVED, SymPy VERIFIED] | New fixed point; pitchfork |
| 104.5 | eps = (g/(9H^2))(1-2r cos D)^2(1+cos D)/(1-r(1+cos D)), r=lambda/g | [PDTP Original, DERIVED] | Extended slow-roll |
| 104.6 | V(D) = sum_n a_n cos(nD) [most general] | [DERIVED] | Fourier completeness |

Verdict: PRODUCTIVE. sin^2 is allowed (n=2 harmonic), generates pitchfork
bifurcation at lambda=g/2 (permanent partial decoupling), BUT cannot resolve
w_a tension (best w_a=-0.075, factor 10 off DESI). Physical meaning:
sin^2(D) = |Im<psi|phi>|^2 = cross-polarization intensity. Arises from
phi_- fluctuations in the two-phase system.
SymPy 9/9 PASS. Sudoku 10/10 PASS.

---

### Part 105 additions (T22: Platonic Solids Lens):

**Source:** Part 105, `simulations/solver/t22_platonic_lens.py` (Phase 73); `docs/research/platonic_solids_lens.md`

Changelog: 2026-04-15.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 105.1 | V - E + F = 2 (Euler formula) | [DERIVED, SymPy VERIFIED] | All 5 Platonic solids; Coxeter (1973) |
| 105.2 | SU(2) finite subgroups <-> ADE Dynkin (McKay) | [CATALOG] | 3 exceptional E <-> 3 non-A/D Platonic |
| 105.3 | N_c = 3 from Z_3 center of SU(3) | [DERIVED, textbook] | Baryon psi1*psi2*psi3 is Z_3-invariant |
| 105.4 | Y-junction E(n) = 1/n; Z_N selects n=N | [PDTP Original, DERIVED] | NOT planar force balance or energy |
| 105.5 | K_0 = 1/(4 pi) NOT = Z/integer | [PDTP Original, NEGATIVE] | 4 pi irrational; FCC best gap 4.5% |
| 105.6 | log(Lambda/M_P^4)/log(phi) non-integer | [PDTP Original, NEGATIVE] | No natural n; best 19 decades off |
| 105.7 | N_c derivable; N_gen NOT derivable | [PDTP Original, REFRAME] | Different questions, different answers |

Verdict: PARTIAL. 1 DERIVED (textbook), 3 NEGATIVE, 1 CATALOG. No new free
parameter fixed. Key reframe: N_c = 3 (Z_3 structural) and N_gen = 3 (empirical)
are DIFFERENT questions. Confirms Part 37 (N_c from Z_3) and Part 54 (Lambda
free). Expected going in (most speculative of T22-T24).
SymPy 8/8 PASS. Sudoku 10/10 PASS.

---

### Part 106 additions (T36: Three-Component Hopf Link as Baryon Structure):

**Source:** Part 106 (Phase 74), `simulations/solver/t36_hopf_link_baryon.py`;
`docs/research/hopf_link_baryon.md`.

Changelog: 2026-04-18.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 106.1 | 3 Hopf fibers at 120 deg on S^2 base -> pairwise \|lk\| = 1 | [PDTP Original, DERIVED] | Z_3 symmetry inherited from base points; Hopf (1931) |
| 106.2 | Gauss linking integral |lk| = 1 per pair numerically | [VERIFIED, 200x200 grid] | residual 0.0%; Ricca-Nipoti (2011) |
| 106.3 | B = sum(o_i)/3 reproduces QCD baryon number for 4/4 configs | [PDTP Original, DERIVED] | baryon +1, antibaryon -1, meson 0, tetraquark 0 |
| 106.4 | E_Hopf / E_Y = 2 pi EXACTLY at same scale | [PDTP Original, DERIVED] | Y-junction (Part 37) is lower-energy; Hopf topologically protected |
| 106.5 | Loop circulation alone -> J = integer; J=1/2 needs WZ phase | [DERIVED + known fix] | exp(i N_c pi B) = -1 at N_c=3, B=1; Witten (1983) |
| 106.6 | Z_3 color x SU(3)_flavor x U(1)_EM factorises | [PDTP Original, DERIVED] | proton +1, neutron 0, Delta++ +2 all computed |
| 106.7 | R_i = m_i c^2 / (2 pi sigma) | [PDTP Original, DERIVED] | u,d ~ 0.058 fm; s ~ 0.087 fm; fits inside 1 fm baryon |

Verdict: PARTIAL -- structurally consistent alternative topology to Y-junction,
but energetically disfavored by factor 2 pi as ground state. Hopf-link remains
a candidate for (a) excited baryons, (b) exotic hadrons, (c) T30 device-scale
topologically protected coherence states.
SymPy 9/9 PASS. Sudoku 20/20 PASS (all tests read COMPUTED values from step
return dicts -- enforced by new CLAUDE.md "RECHECK functions" rule added same day).

---

### Part 107 additions (T37: Isotope Stability Mini-Project, SEMF Baseline):

**Source:** Part 107 (Phase 75), `simulations/solver/t37_isotope_stability.py`;
`docs/research/isotope_stability.md`.

Changelog: 2026-04-29. **No PDTP Original results in this Part** -- all
equations are textbook nuclear physics. PDTP enters via the empty stub
`pdtp_topology_correction(Z, N) -> 0.0` reserved for T40.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 107.1 | B(Z,N) = a_V*A - a_S*A^(2/3) - a_C*Z(Z-1)/A^(1/3) - a_A*(N-Z)^2/A + delta | [ESTABLISHED] | Bethe-Weizsacker SEMF; Wapstra/Cohen-Swiatecki coefficients (a_V=15.8, a_S=18.3, a_C=0.714, a_A=23.2, a_P=12/sqrt(A)); better for heavy nuclei than Krane |
| 107.2 | Delta(Z,N) = Z*Delta(H1) + N*Delta(n) - B(Z,N) | [ESTABLISHED] | atomic mass excess; Krane eq. 3.30 |
| 107.3a | Q_alpha = Delta(Z,N) - Delta(Z-2,N-2) - Delta(He4) | [ESTABLISHED] | Krane eq. 8.1 |
| 107.3b | Q_(beta-) = Delta(Z,N) - Delta(Z+1,N-1) | [ESTABLISHED] | atomic-mass bookkeeping cancels e- mass |
| 107.3c | Q_(beta+) = Delta(Z,N) - Delta(Z-1,N+1) - 2*m_e | [ESTABLISHED] | Krane eq. 9.3 |
| 107.3d | Q_EC = Delta(Z,N) - Delta(Z-1,N+1) | [ESTABLISHED] | Krane eq. 9.4 |
| 107.3e | S_p = Delta(Z-1,N) + Delta(H1) - Delta(Z,N); Q_p = -S_p | [ESTABLISHED] | proton separation energy |
| 107.4 | log10(T_alpha [s]) = (a*Z+b)/sqrt(Q_alpha) + (c*Z+d) | [ESTABLISHED] | Viola-Seaborg (1966) constants a=1.66175, b=-8.5166, c=-0.20228, d=-33.9069 |
| 107.5 | log10(T_beta [s]) = log_ft - log10(f); f ~ (Q+m_e)^5/(30 m_e^5); log_ft ~ 5 | [ESTABLISHED] | Sargent rule; allowed transitions; Krane eq. 9.18-9.21 |
| 107.6 | log10(T_SF [s]) = -21 + (2*pi/ln10) * B_f / (hbar*omega_0); B_f ~ 0.34*a_S*A^(2/3)*(1-x)^2; x = (Z^2/A)/50.88 | [ESTABLISHED] | Bohr-Wheeler (1939) liquid-drop barrier + WKB |
| 107.7 | log10(T_p [s]) = -21 + 2*pi*0.62*(Z-1)/(sqrt(Q_p)*ln10) | [ESTABLISHED] | s-wave Sommerfeld; Wong eq. 7-31 |
| 107.8 | log10(T_n [s]) = -22 - 0.5*log10(Q_n) | [ESTABLISHED] | no Coulomb barrier; Wong section 7.3 |
| 107.9 | nucleon_stats(Z,N) Sudoku score: 10/19 PASS at 1.0 OoM tolerance (Wapstra coefficients + 4 extra isotopes) | [VERIFIED, baseline floor] | failures cluster at shell-stabilised nuclei (Ca-40, Ca-48, Bi-209, Be-8) and heavy alpha emitters |
| 107.10 | Z=115 longest-lived (SEMF baseline): A=315 (N=200), T_1/2~1067 s; Mc-299 (N=184, Lazar target): T~9 ns | [VERIFIED, prediction] | Mc-299 flagged M1 (single-magic) but SEMF gives SF-dominated 9 ns; shell corrections needed |
| 107.11 | Lazar gap: ~27 OoM in log10(T_1/2) -> ~8-14 MeV extra binding required | [DERIVED quantitative target] | from longest-lived SEMF isotope to "stable"; T40 or standard Strutinsky corrections must supply this |

Verdict: PARTIAL -- empirical baseline established. 6/15 Sudoku reflects
known textbook SEMF limitations (shell corrections absent), not coding
errors. The script is ready as the floor on top of which T40 topological
binding corrections will be tested. Quantitative target for T40 / shell
corrections at (Z=115, N=184): +9 to +15 MeV extra binding.

---

### Part 127 additions (T60 Task 2: horizon CP-degeneracy derives Part 86 ln(2)):

**Source:** Part 127 (Phase 95, 2026-07-08), `simulations/solver/t60_task2_horizon_degeneracy.py`;
`docs/research/nonlinear_einstein.md` Section 11 (extends Part 86). Sudoku 12/12 PASS.
Rescoped from Part 126's recommendation; upgrades Part 86 Eq 86.7 from [ASSUMED] to
[DERIVED].

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 127.0 | cos(D+)=0 at horizon (Part 98/T1) has exactly 2 roots per period: D+ = +pi/2, -pi/2 | [DERIVED, SymPy solveset] | both give alpha_+=0 (macroscopically identical); sin(D+)=+-1 (microscopically distinct) |
| 127.1 | V_A(phi_-) = -2g*sin(phi_-); minimum at phi_-=+pi/2, V_min=-2g | [DERIVED, SymPy] | branch A (D+=+pi/2) effective potential from Part 61 coupling |
| 127.2 | V_B(phi_-) = +2g*sin(phi_-); minimum at phi_-=-pi/2, V_min=-2g | [DERIVED, SymPy] | branch B (D+=-pi/2) effective potential |
| 127.3 | V_A,min = V_B,min = -2g EXACTLY | [DERIVED, SymPy residual 0] | two field-theoretically distinct, exactly degenerate horizon ground states; degeneracy CP-protected (Part 125 S1 CP-evenness, re-verified in D+/phi_- variables) |
| 127.4 | S_cell = k_B*ln(2) (degeneracy=2), EXACTLY matches Part 86 Eq 86.7 (ratio=1.000000) | [DERIVED] | upgrades Part 86's ASSUMED 2-state locked/anti-locked input to DERIVED; does NOT determine a_0 (Part 86 Sec 8.3 still open); CP-violation (Part 125) splits degeneracy by ~(eps/g)^2 ~ 1e-13, negligible [SPECULATIVE magnitude only] |

---

### Part 126 additions (T60 Task 3: relative entropy prerequisite check):

**Source:** Part 126 (Phase 94, 2026-07-08), `simulations/solver/t60_relative_entropy_prereq.py`;
`docs/research/nonlinear_einstein.md` Section 10 (extends Part 86). Sudoku 9/10 PASS
(1 honest recorded miss, T10). Checks an external proposal (`docs/fable_notes/fable
notes to check 02.md`) against the existing S_PDTP entropy (Part 86).

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 126.0 | S_rel := 1 - V/g = 1 - alpha | [ASSUMED] | renaming of existing coupling, not derived from the Lagrangian; monotonic decreasing in alpha (SymPy) |
| 126.1 | S_rel(horizon) = 1 - alpha_horizon = 1 (using alpha_horizon=0, Part 98/T1) | [COMPUTED from existing result] | S_rel(horizon) != s_cell(Part86)=ln(2); ratio 1.4427, different objects |
| 126.2 | S_rel(horizon)/s_cell(Part86 Eq 86.7) = 1/ln(2) = 1.4427 | [FINDING] | S_rel is a local continuum scalar; s_cell is a discrete counted quantity; no limit of one reduces to the other |
| 126.3 | S_rel_area := (k_B/a_0^2) integral_horizon S_rel dA | [NEW ASSUMPTION] | S_rel alone does not derive an area law; this postulate is the same TYPE as Part 86 Eq 86.6-86.7 |
| 126.4 | a_0 = 2*l_P (matching S_rel_area = S_BH) | [DERIVED given Eq 126.3, SymPy solve] | 20% from Part 86's a_0=1.665*l_P pairwise; 3-way spread (+ Sakharov, Part 83) = 30.3%, WIDER than existing 2-way 18% spread -- honest miss, not a new precision result |

---

### Part 125 additions (B4: quantitative CP violation at the true vacuum):

**Source:** Part 125 (Phase 93, 2026-07-07), `simulations/solver/cp_violation_quantitative.py`;
`docs/research/cp_violation.md` Section 11. Sudoku 14/14 PASS. Corrects/extends Part 85
by re-deriving at the TRUE vacuum phi_- = pi/2 (Parts 62/119) instead of the superseded
phi_- = 0 vacuum.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 125.1 | delta = 2*eps/A (leading order); A = 2g gives delta = eps/g | [DERIVED, SymPy] | true-vacuum shift phi_-* = pi/2 - delta; Part 85 magnitude (Eq 85.7) preserved |
| 125.2 | m^2 = A + O(eps^2) | [DERIVED] | Part 119 Eq 119.0 (m^2 = 2g) preserved at shifted vacuum |
| 125.3 | V(pi - x; eps) = V(x; -eps) [reflection identity]; CP-conjugate vacua EXACTLY degenerate | [DERIVED, SymPy residual 0; CORRECTS Part 85 Eq 85.9] | Part 85's energy-splitting argument does not hold at the true vacuum |
| 125.4 | V(x;eps) - V(pi-x;eps) = -2 eps sin(2x) | [DERIVED, SymPy] | Sakharov condition 2 acts via O(eps) RATE asymmetry, not vacuum energetics |
| 125.5 | E(theta) = K(1 - cos theta), minimum at theta=0 | [DERIVED given premise; Vafa-Witten 1984] | strong-CP relaxation via dynamical condensate orientation; premise (theta dynamical) SPECULATIVE (125-O2) |
| 125.6 | dL_eps/dpsi = 0, dL_eps/dphi_+ = 0 exactly; dL_eps/dphi_- = 2 eps cos(2 phi_-) | [DERIVED, SymPy] | two-phase psi/phi_+ sector EXACTLY unchanged (upgrades Part 85 O(eps^2) statement) |
| 125.7 | required eps/g band [1.1e-8, 6.1e-6], central 3.05e-7 (g_*=100, s=0.1) | [COMPUTED/ESTIMATED] | between theta_QCD < 1e-10 and Jarlskog J = 3.08e-5; parametric, g_* and s not derived from PDTP |

---

### Part 124 additions (T55: Dvali-Gomez criticality as attractor):

**Source:** Part 124 (Phase 92, 2026-07-07), `simulations/solver/t55_dvali_gomez_attractor.py`;
`docs/research/dvali_gomez_attractor.md`. Sudoku 12/12 PASS. Fixed-G frame (ambient G
external, no-go-compatible). C4 update in `docs/research/hierarchy_problem_reframe.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 124.1 | E(m) = m c^2 (1 - xi alpha_gr(m)); extremum at alpha* = 1/(3 xi); d2E/dm2 < 0 | [DERIVED, NEGATIVE] | criticality is an energy BARRIER, not a minimum — energy-minimization attractor dead; consistent with no-go 115.4 |
| 124.2 | S_tot(m) at fixed M_tot: dS/dm < 0 (quantum branch), > 0 (BH branch) — MINIMUM at alpha ~ 1 | [DERIVED, NEGATIVE] | entropy-maximization attractor dead; max entropy at extremes (all radiation / one BH) |
| 124.3 | t_evap(m) = 5120 pi G^2 m^3/(hbar c^4) finite iff horizon exists; sup(stable m) = m_P O(1) | [DERIVED given PDTP Hawking] | alpha_gr = 1 = stability boundary / one-sided attractor (ceiling); m_cond <= m_P O(1) derived |
| 124.4 | E_final = k_B T_H(m_P/(8 pi)) = m_P c^2 exactly | [DERIVED, Part 47 re-verified] | evaporation cascade terminates at exactly the critical mass |
| 124-O1 | m_cond = ceiling (equality step) — maximal packing / KZ formation bias | [SPECULATIVE, OPEN] | hierarchy problem reduced to "why does the condensate saturate its own stability bound?" |

---

### Part 133 additions (T20: L_4 Goldstone mode identification):

**Source:** Part 133 (2026-08-09), `simulations/solver/t20_goldstone_identification.py`;
`docs/research/pdtp_lagrangian4.md` Sec "Physical meaning of the Goldstone mode". Sudoku 11/11 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 133.1 | chi = (phi_1+phi_2+phi_3+psi)/2, canonical kinetic term, no mixing with the 3 independent shape d.o.f. | [DERIVED, PDTP Original] | extends T19/Part132's Eq 132.2 (FE1+FE2+FE3+FE4=0) to the exact field identity |
| 133.2 | dV/dchi = 0 identically for ANY field configuration (not just linearized) | [DERIVED, PDTP Original] | non-perturbative: every L_4 potential term is a cos(DIFFERENCE), so the chi shift cancels algebraically before any expansion |
| 133-O1 | Goldstone is NOT the graviton (spin-0 vs spin-2, Goldstone theorem representation content) | [NEGATIVE, established physics applied] | representation-theoretic, not dynamical -- cites Weinberg 1996 Sec 19.2 |
| 133-O2 | Goldstone is NOT Part 61's phi_- (different field content: 4 fields across 3 layers+matter vs 2 fields within C1) | [NEGATIVE, PDTP Original] | same underlying MECHANISM (cos-difference Lagrangians always have a center-of-mass zero mode) recurs at two different levels of the theory, but are different physical d.o.f. |
| 133-O3 | Higgs mechanism not applicable to L_4 as written (no gauge field; symmetry is global not local) | [N/A, established physics applied] | would require a distinct future gauging extension |

---

### Part 164 additions (T98: phi_minus roll vs cosmic birefringence -- CLAUDE OPUS 5.5):

**Source:** Part 164 (2026-12-29), `simulations/solver/t98_birefringence_roll.py`,
`docs/research/birefringence_phi_minus_roll.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 164.4 | f_- = sqrt(2) f_phi = 2 sqrt(2) Mbar_P = 6.89e18 GeV | [DERIVED, VERIFIED] | inertia 2 (Part 157) + Eq 159.2 |
| 164.6 | V(delta) - V_min = 2g(1 - cos delta), delta = pi/2 - phi_- ; m^2 = g | [DERIVED, VERIFIED] | locked psi - phi_+ = pi/2 |
| 164.11 | d delta/dN = sqrt(3(1+w) Omega_phi) Mbar/f_- | [DERIVED, VERIFIED] | canonical scalar identity; avoids g |
| 164.16 | C * Delta = 4 pi beta/alpha = 8.48 +- 1.68 rad | [DERIVED] | from Eq 159.10, beta = 0.282 deg |
| 164.18 | R = beta(z=0.5)/beta(z=1090) = 0.58 (0.51-0.59) | [COMPUTED] | C- and f-independent; generic to thawing fields |
| 164.19 | C >= 5.40 (compactness, Delta <= pi/2) | [DERIVED] | +-1 sigma 4.32-6.47 |
| 164.21 | SA, m/H0 = 0.923: delta_i = 0.8635 rad, Delta(1090) = 0.0859 rad, C = 98.7, g = 1.66e-20 GeV^-1, w0 = -0.897 | [COMPUTED] | conditional on phi_- = all DE |
| 164.B | phi_- = all DE requires m_phi_- >= 0.37 H0 | [COMPUTED] | 2 m^2 f_-^2 >= 3 Omega_L |

**Conclusion (Part 164):** 13/17 Sudoku (S8 Part 119 w0 approx; S11 1e-70 placeholder incompatible
with phi_- = DE; S12 C ~ 100 vs natural 1; S17 cosine nonlinearity). T98 PARTIAL/CONDITIONAL.

---

### Part 163 additions (T93: Weinberg-Witten theorem vs PDTP -- CLAUDE OPUS 5.5):

**Source:** Part 163 (2026-12-25), `simulations/solver/t93_weinberg_witten.py`,
`docs/research/weinberg_witten_pdtp.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 163.2 | T^{mu nu} = sum d^mu f d^nu f - eta^{mu nu} L: symmetric, conserved on shell | [DERIVED, VERIFIED] | WW hypotheses hold for PDTP as written |
| 163.3 | TT part of d_i th d_j th: 0 for one wave / massless pairs; nonzero only for s > 0 | [DERIVED, VERIFIED] | no massless helicity-2 from composite metric |
| 163.R | WW APPLIES: no emergent graviton without an escape (i)-(iv) | [DERIVED] | (ii) condensate frame = 83k(b); (iii) fundamental metric |

**Conclusion (Part 163):** 9/10 Sudoku. Closes TODO_04 T93.

---

### Part 162 additions (T92: torque-term source, external review Sec 4 -- CLAUDE OPUS 5.5):

**Source:** Part 162 (2026-12-25), `simulations/solver/t92_torque_source.py`,
`docs/research/torque_source_83i.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 162.0 | omega*psi_dot = d(omega psi)/dt -> no EOM | [DERIVED, VERIFIED] | naive intrinsic-frequency term is inert |
| 162.1 | L + tau(x) psi (torque density inside matter) | [ASSUMED, NOT adopted] | candidate for 83i |
| 162.3 | phi(r) = phi_inf + T/(4 pi r), T = integral(tau) | [DERIVED, VERIFIED] | confined psi |
| 162.4 | V = -T1 T2/(4 pi r); Newton needs T_i = sqrt(4 pi G) m_i | [DERIVED, VERIFIED] | G and mass INSERTED |
| 162.C | scalar charge != 0 -> double-pulsar zero-charge (Sec 3.3) lost; ceiling T <= integral(g) | [DERIVED] | costs |

**Conclusion (Part 162):** 9/11 Sudoku. External review Sec 4 verified. Closes TODO_04 T92.

---

### Part 161 additions (T83g: PPN gamma = 1 provenance audit -- CLAUDE OPUS 5.5):

**Source:** Part 161 (2026-11-30), `simulations/solver/t83g_ppn_provenance.py`,
`docs/research/ppn_provenance_audit.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 161.2 | one density factor (1+kappa U), kappa = -2 -> g_ij = 1-2U -> gamma = -1 | [NEGATIVE] | Part 3 route: conformally flat (Nordstrom), no light bending |
| 161.3 | isotropic Schwarzschild g00 = -1+2U, g_ij = 1+2U: no single kappa | [DERIVED] | Part 3 2.11 'kappa = -2' derivation circular |
| 161.4 | lap(1/r) = 0; lap(r^(1/2)) = 3/(4 r^(3/2)) != 0 | [DERIVED, VERIFIED] | PDTP vacuum flow ~1/r^2; river profile (Part 73) imported |
| 161.5 | gamma = 0 / 1/2 / 1 for g_ij = delta, delta/alpha, delta/alpha^2 | [DERIVED] | gamma set by the g_ij prescription; Part 112 = ASSUMED choice |
| 161.R | PPN gamma = 1 in PDTP | [ASSUMED] | not derived; Lagrangian alone gives 0 (T24); alternatives -> TODO_04 83k |

**Conclusion (Part 161):** 7/11 Sudoku (4 contradictions = failed routes + the gap).
Hardcoded gamma/beta passes replaced in emergent_metric, einstein_from_pdtp.
Closes TODO_04 T83 sub-task 83g; opens 83k.

---

### Part 160 additions (T83f: SU(3) wording + kappa_GL audit -- CLAUDE OPUS 5.5):

**Source:** Part 160 (2026-11-07), `simulations/solver/t83f_su3_wording.py`,
`docs/research/su3_wording_audit.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 160.2 | K Tr[(dU^dag)(dU)] = (K/2) sum_a (d theta^a)^2 + ... | [DERIVED, VERIFIED] | 8 modes are spin-0 (no spacetime index), not gluons |
| 160.3 | local phase changes the kinetic term (alpha'^2 + 2 alpha' u') | [DERIVED, VERIFIED] | global symmetry only; Wilson plaquette is gauge-invariant (lattice) |
| 160.4 | Part 36 Eq 5.3 RHS units = kg/s, not m^2 | [NEGATIVE] | lambda_L = a0 was an assertion |
| 160.5 | lambda_L^2 = m/(mu0 n q^2) -> infinity (q = 0) => kappa_GL not sqrt(2) | [NEGATIVE] | Part 36/37 kappa_GL = sqrt(2), Type II WITHDRAWN |
| 160.6 | neutral vortex pair E = 4 pi K ln(d/xi), F -> 0 | [DERIVED] | no linear confinement in the site model; sigma is a lattice-gauge result |
| 160.7 | ALT E: D_mu U = d_mu U - i g_s A_mu U + Yang-Mills term | [SPECULATIVE, OPEN] | gauge the SU(3); TODO_05 T85 |

**Conclusion (Part 160):** 6/10 Sudoku (4 contradictions = withdrawn claims). Circular
kappa_GL checks replaced in 4 scripts. Closes TODO_04 T83 sub-task 83f.

---

### Part 159 additions (TODO_05 T84: primordial magnetic fields scoping -- CLAUDE OPUS 5.5):

**Source:** Part 159 (2026-11-07), `simulations/solver/t84_pmf_scoping.py`,
`docs/research/pmf_pdtp_scoping.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 159.2 | f_phi = sqrt(2 K_0) m_P = 4.87e18 GeV | [ASSUMED] | from K_0 = 1/(4 pi); drops out of 159.9 |
| 159.3 | charged phi: m_A = e v = 1.47e27 eV | [DERIVED, VERIFIED] [NEGATIVE] | x6.7e40 over lenient photon-mass bound |
| 159.4 | L_c = 1/2(E^2-B^2) + g_pg a E.B, a = f_phi phi | [ASSUMED, not adopted] | only shift-symmetric coupling (eps F F total derivative, 159.5) |
| 159.6 | g_pg = alpha C/(2 pi f_phi) = 2.4e-22 GeV^-1 | [ASSUMED] | 3.6e-12 of CAST limit |
| 159.7 | u'' + (k^2 -/+ s k) u = 0, s = g_pg da/dt | [DERIVED, VERIFIED] | helical photon modes |
| 159.9-10 | N = theta_CB = (alpha C/4 pi) Delta_phi | [DERIVED, VERIFIED] | independent of f_phi; KZ: N = 0.0036 |
| 159.11 | N >= 1 needs Delta_phi >= 4 pi/alpha = 1722 rad | [DERIVED] | 274 coherent turns |

**Conclusion (Part 159):** 11/16 Sudoku; NO-GO for PDTP magnetogenesis with current
fields. Static locked vacuum -> theta_CB = 0 (if 159.4 exists); spinning vacuum
(omega_gap) excluded. Closes TODO_05 T84.

---

### Part 158 additions (T83e: SU(3) Z_3 target-space audit -- CLAUDE OPUS 5.5):

**Source:** Part 158 (2026-10-17), `simulations/solver/t83e_z3_target.py`,
`docs/research/su3_z3_target_audit.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 158.3 | pi_1(SU(3)) = 0; pi_1(SU(3)/Z_3) = Z_3; pi_1(U(3)) = Z | [ASSUMED, cited math] | Wikipedia: Projective unitary group, Unitary group |
| 158.4 | Re Tr(Psi^dag w U) - Re Tr(Psi^dag U) = -3x/2 - sqrt(3) y/2 != 0 | [DERIVED, VERIFIED] | coupling breaks Z_3 center -> target SU(3) -> NO protected Z_3 vortices in Part 37 L |
| 158.5 | E/L = 2 pi K Tr(X^2) ln(R/xi) for U = exp(i theta X) | [DERIVED, VERIFIED] | matrix generalisation of 2 pi K n^2 ln(R/xi) |
| 158.6 | X_min = diag(1/3,1/3,-2/3), Tr(X_min^2) = 2/3 | [DERIVED, VERIFIED] | cheapest SU(3) path 1 -> w*1 |
| 158.7 | E_Z3/E_ref = 2/9 (ref Tr = 3) | [DERIVED, CONDITIONAL] | REPLACES Eq 150.2-150.3 (1/9); needs a Z_3-invariant target |
| 158.8 | det(e^{i theta/3} 1_3) = e^{i theta} != 1 | [NEGATIVE] | why Part 37 got 1/9: its path leaves SU(3) |
| 158.9 | 1+1+1 = 0 mod 3 | [DERIVED] | three Z_3 units fuse to the trivial class -> permits Y-junction (not "winding 1") |
| 158.10 | ALT B: (g/9)\|Tr(Psi^dag U)\|^2 | [SPECULATIVE, OPEN] | Z_3-invariant; loses U(1) limit; 3 degenerate vacua |
| 158.11 | ALT C: (U,Psi) ~ (wU, wPsi) discrete gauge | [SPECULATIVE, OPEN] | keeps U(1) limit; quark = joint matter+condensate twist |
| 158.12 | ALT D: U in U(3), minimal loop diag(e^{i theta},1,1) | [SPECULATIVE, OPEN] | semi-superfluid strings (Balachandran-Digal-Matsuura 2006); extra massless U(1) |

**Conclusion (Part 158):** 15/20 Sudoku (5 contradictions = the four withdrawn
Part 37 claims + the stated cost of ALT B). Option A (downgrade) adopted;
B/C/D kept as alternative postulates (TODO_05 T85). RECHECK: circular 1/9
checks fixed in su3_condensate.py S7 and homotopy_classification.py S6.
Closes TODO_04.md T83 sub-task 83e.

---

### Part 157 additions (T83j: phi_- reversed-Higgs mass correction -- CLAUDE OPUS 5.5):

**Source:** Part 157 (2026-09-28), `simulations/solver/t83j_phi_minus_mass.py`,
`docs/research/phi_minus_mass_correction.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 157.1 | V(phi_-) = -2 g Phi sin(phi_-) | [ASSUMED, Part 62] | unchanged |
| 157.2 | m^2(phi_-) = V''/I_- = g Phi (I_- = 2) | [DERIVED, VERIFIED] | REPLACES Part 62's 2 g Phi; masses/gaps x 1/sqrt(2): Earth 22.4 GeV, NS 400 TeV |
| 157.3 | eps = K/V = m^2/(9 H^2), inertia-independent -> m/H = 3 sqrt(eps) | [VERIFIED] | Part 119 Eq 119.1-119.3 unchanged; g_dyn = 9 H0^2 eps0 = 4.07e-36 s^-2 (was 2.03e-36) |
| 157.4 | lambda_4 = g^2 sin^2(beta)/(3 kbar^2); gap kbar^2 = g | [DERIVED, VERIFIED] | REPLACES Eq 117.16 prefactor; lambda_4/g = sin^2(beta)/3 at gap unchanged |
| 157.N | Eq 113.7b "m^2(phi_-) at horizon = omega_gap^2" | [NEGATIVE] | g vs 2g -- coincidence withdrawn |
| 157.T | T51: phi_vac,req = 1.5525 rad (was 2.1956) | [VERIFIED] | no longer > pi/2; still O(1); T51 conclusion stands |

**Conclusion (Part 157):** 10/11 Sudoku. Same inertia slip as Parts 154/155.
Also fixed 83b leftovers (g = omega_gap^2/(2 sqrt 2) calibrations) in
scale_selection, leidenfrost_decoupling, t26_lazar_truth_table.
Closes TODO_04.md T83 sub-task 83j.

---

### Part 156 additions (T83d: G_eff = 2 G_bare audit -- CLAUDE OPUS 5.5):

**Source:** Part 156 (2026-09-28), `simulations/solver/t83d_geff.py`,
`docs/research/geff_factor_audit.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 156.3 | L_int(phi_- = pi/2) = 2 g cos(psi - phi_+ - pi/2) | [VERIFIED] | coherent addition of bulk + surface couplings |
| 156.4 | G_eff/G_single(g) = (source->field 1) x (field->test 2) = 2 | [DERIVED, VERIFIED] | CONFIRMS Part 62's value at equal g; unobservable (absorbed into G_N) |
| 156.N | psi_tt = -(I_X/w_X) X_tt: k = 2 for phi_+ = avg, k = 1 for Sigma = sum | [VERIFIED] | Newton factor is a naming convention; NOT linked to G_eff |
| 156.W | relative-mode omega^2 ratio two/single = 3/2 | [VERIFIED] | two-phase != single-phase with g -> 2g |
| 156.5 | G_eff(phi_-)/G_single(g) = 2 sin^2(phi_-) | [DERIVED, VERIFIED] | corrects Part 62's implied linear 2 sin(phi_-) |

**Conclusion (Part 156):** factor 2 confirmed, its stated origin and
"consistency with Newton's 3rd law" withdrawn. 8/11 Sudoku (3
contradictions = rejected readings). reversed_higgs.py S8 hardcoded True
replaced by computation. Closes TODO_04.md T83 sub-task 83d.

---

### Part 155 additions (T83c: biharmonic re-derivation -- CLAUDE OPUS 5.5):

**Source:** Part 155 (2026-09-28), `simulations/solver/t83c_biharmonic.py`,
`docs/research/biharmonic_rederivation.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 155.2 | static: nabla^2 q = -F_q / I_q, inertias (1, 2, 2) | [ASSUMED, E-L] | Part 61 used nabla^2 q = +F_q with inertia 1 |
| 155.3 | nabla^4 phi_+ - g^2 phi_+ = -g^2 psi (fixed psi) | [DERIVED, VERIFIED] | REPLACES Eq 2e / 86.13 / 150.17 "nabla^4 Phi + 4g^2 Phi = source"; no convention reproduces "+4g^2" (algebra slip) |
| 155.4 | G(r) = (cos(kappa r) - exp(-kappa r))/(8 pi kappa^2 r), kappa = sqrt(g) = 1/a_0 | [DERIVED, VERIFIED] | (nabla^4 - kappa^4) G = delta |
| 155.5 | G = 1/(8 pi kappa) - r/(8 pi) + O(r^2): no 1/r term | [VERIFIED] | withdraws Part 86's "source/(8 pi r) at r << 1/sqrt(g)" and Part 61's "Poisson at short range" |
| 155.S | dynamical psi: eigenvalues of nabla^2 = {0, +/- sqrt(3) g} | [VERIFIED] | static twin of Part 154 |
| 155.L | L_bih = 1/kappa = a_0 (was a_0/sqrt(2); T47 had a_0/2) | [DERIVED] | x sqrt(2); all OoM verdicts unchanged |

**Conclusion (Part 155):** Part 61's biharmonic equation corrected
(inertia, static sign, algebra sign); corrected equation has no 1/r regime
at any range. 9/12 Sudoku (3 contradictions = the corrected claims).
Prediction 11 (Eq F.16/F.17) in falsifiable_predictions.md updated with
user approval, 2026-09-28. Closes TODO_04.md T83 sub-task 83c.

---

### Part 154 additions (T83b: two-phase Jeans eigenvalue correction -- CLAUDE OPUS 5.5):

**Source:** Part 154 (2026-09-28), `simulations/solver/t83b_jeans_correction.py`,
`docs/research/jeans_eigenvalue_correction.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 154.2-3 | Original fields (psi, phi_b, phi_s), unit inertia: M = -Hess V, eigenvalues {0, +/- sqrt(3) g} | [VERIFIED] | basis-independent; zero mode = joint-shift Goldstone |
| 154.4 | (Theta, phi_-) with inertias (1,2,2): M = [[0, 3g], [g, 0]], lambda = +/- sqrt(3) g | [DERIVED, VERIFIED] | REPLACES Eq 2f's [[0,4g],[2g,0]], +/- 2 sqrt(2) g (inertia-1 slip) |
| 154.5 | lambda_new/lambda_old = sqrt(6)/4 = 0.612 | [VERIFIED] | old matrix reproduced exactly by setting all inertias to 1 |
| 154.6 | omega^2 = c^2 k^2 -/+ sqrt(3) g | [DERIVED] | REPLACES Eq 6b coefficient |
| 154.7 | k_J = (sqrt(3) g)^(1/2)/c; k_J,new/k_J,old = 0.7825 | [VERIFIED] | observables written via omega_gap (cosmo_constant_v2) unchanged |
| 154.V | Part 119 vacuum (Theta = phi_- = pi/2): M = diag(-3g, -g), stable | [VERIFIED] | Jeans instability belongs to the unlocked point phi_- = 0 |

**Conclusion (Part 154):** Part 61's Jeans eigenvalue corrected from
+/- 2 sqrt(2) g to +/- sqrt(3) g; instability survives. Same slip found in
Part 62's m^2 = 2g*Phi (true g*Phi) -- filed as T83 sub-task 83j; biharmonic
coefficient -- sub-task 83c. 10/12 Sudoku (2 contradictions = the old value
and its hidden inertia-1 assumption). Closes TODO_04.md T83 sub-task 83b.

---

### Part 153 additions (T83a: Newtonian source audit -- CLAUDE OPUS 5.5):

**Source:** Part 153 (2026-09-28), `simulations/solver/t83a_newtonian_source.py`,
`docs/research/newtonian_source_audit.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 153.6 | dL_int/dpsi + dL_int/dphi = 0 -> box(phi + psi) = 0 exactly | [VERIFIED] | joint-shift Noether current; same zero mode as Part 133's 133.2; two-phase: box(psi + 2 phi_+) = 0 |
| 153.7 | nabla^2 Delta = k_Delta^2 Delta, k_Delta^2 = 2g (static, linear) | [VERIFIED] | the gap mode is screened; only phi+psi is free |
| 153.S4 | Part 63 S4 "nabla^2 Phi ~ Phi -> 1/r" | [NEGATIVE, VERIFIED] | nabla^2 f = +/- m^2 f gives e^(-mr)/r or cos(mr)/r, never 1/r; 1/r comes from the exterior region where g = 0 |
| 153.10 | C = Delta_inf (R - tanh(k_Delta R)/k_Delta) (psi extended, g localised) | [DERIVED, VERIFIED] | weak: C ~ (2g/3) Delta_inf R^3 (volume); strong: C -> Delta_inf R (radius); C = 0 if Delta_inf = 0 |
| 153.12 | C = 0 for any static configuration with psi confined (Neumann) | [DERIVED, exact nonlinear] | net source integral g sin(Delta) = 0 by divergence theorem on the psi equation |
| 153.13 | Q(t) = integral g sin(Delta) d^3x = -d^2/dt^2 integral psi d^3x | [DERIVED] | steady source requires ever-accelerating total matter phase |
| 153.14 | two-phase vacuum Theta = phi_- = pi/2: grad V = 0, Hessian eig {2g, 2g} | [VERIFIED] | sourceless static solution; phi_- is the only channel not protected by the joint shift |

**Conclusion (Part 153):** the 1/r SHAPE of Newtonian gravity is
correctly recovered from the exterior (g = 0) region, but Part 63 S4's
derivation of it is invalid. The STRENGTH of the 1/r field is not
produced by the Lagrangians as written: matter in its locked ground state
carries zero net gravitational charge (Noether/Goldstone argument, cf.
Moody & Wilczek 1984). mathematical_formalization.md Sec 7.5's source
rho_phase requires psi - phi held fixed by assumption. 9/14 Sudoku (5
contradictions = the finding, in two sub-groups: screening; no source at
rest). CONSTRUCTIVE NEGATIVE. TODO_04.md T83 sub-task 83a; follow-up 83i.

---

### Part 149 additions (T79 Phase 2: ToE master equation -- PDTP additions audit):

**Source:** Part 149 (2026-09-16), `simulations/solver/t79_toe_pdtp_audit.py`,
`docs/research/theory_of_everything_pdtp_audit.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 149.1 | Q(c*y_e,c*y_mu,c*y_tau) = Q(y_e,y_mu,y_tau) -- the Koide ratio is exactly scale-invariant under a common rescaling m_i=c*y_i | [VERIFIED] | licenses translating Part 53's mass-space Q=2/3 result into a statement about Yukawa eigenvalues, with no reinterpretation |
| 149.2 | Q(V_ee,V_mumu,V_tautau) = (V_ee+V_mumu+V_tautau)/(sqrt(V_ee)+sqrt(V_mumu)+sqrt(V_tautau))^2 = 2/3 | [DERIVED, PDTP Original in this notation] | Part 53's Z_3-center-derived Koide relation, restated for the first time as a constraint on the master equation's own Yukawa matrix; charged leptons ONLY, reduces 3 free params to 2; quark sector explicitly out of scope (Part 122) |

**Conclusion (Part 149):** term-by-term audit of the combined GR+SM
"theory of everything" equation (Part 148) for whether PDTP changes or
adds to it. Five of six terms have nothing to add (gravity: Sakharov
provenance note only; gauge fields: already closed negative via
T80/Part 147; matter/Dirac: genuine gap, Part 40's Wilson fermions
confirmed borrowed scaffold; Higgs: no addition, and phi_- "reversed
Higgs" explicitly must not be conflated with the equation's actual
Higgs field -- different sector; quantum mechanics: no addition, Part 66
and T23/Part 104's Hilbert-space-flavored results cited precisely, not
overclaimed). ONE genuine, narrowly-scoped addition found: Eq 149.2,
reusing Part 53/122's already-derived Koide physics, translated for the
first time into the master equation's own V_ij notation. 9/9 Sudoku
PASS (1 bug caught by RECHECK -- a fresh-vs-assumed SymPy symbol
mismatch -- fixed and documented, not hidden). Closes TODO_04.md T79
(both phases).

---

### Part 147 additions (T80: electromagnetism-from-geometry gauging attempt):

**Source:** Part 147 (2026-09-14), `simulations/solver/t80_em_gauging.py`,
`docs/research/em_from_geometry_gauging.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 147.1 | The exact (and only) global symmetry of L0=(1/2)phi_dot^2+(1/2)psi_dot^2+g*cos(psi-phi) is the COMBINED shift phi->phi+alpha, psi->psi+alpha -- corrects T80's filed wording ("psi alone shifts"), which is NOT a symmetry (SymPy-confirmed nonzero residual) | [DERIVED, correction] | RECHECK caught before any gauging was attempted |
| 147.2 | Noether current j=phi_dot+psi_dot exactly conserved on-shell (both EOMs independently re-derived) | [DERIVED] | standard Noether's theorem, concretely confirmed for this Lagrangian |
| 147.3 | Gauging the combined shift (charge 1, both fields): D(field)=d(field)/dx-A, A->A+d(alpha)/dx makes the FULL Lagrangian exactly locally invariant; the coupling term needs NO modification (already depends only on the gauge-invariant psi-phi) | [DERIVED, PDTP Original] | Key Question 1 (corrected): YES |
| 147.4 | Center/relative diagonalization: (1/2)phi_dot^2+(1/2)psi_dot^2 = Sigma_dot^2+(1/4)theta_dot^2, Sigma=(phi+psi)/2, theta=psi-phi; A appears in L_gauged only via Sigma_dot-A, never touching theta | [DERIVED, PDTP Original] | direct structural parallel to Part 61's phi_+/phi_- split |
| 147.5-147.6 | A has no independent kinetic term under minimal coupling (no A_dot in L_gauged) -- its EOM degenerates to the constraint A=Sigma_dot; substituting this constraint into phi's gauged EOM reproduces the ORIGINAL ungauged theta_ddot=-2*g*sin(theta) exactly (two independent derivation routes agree, residual 0) | [DERIVED, PDTP Original, the central finding] | minimal coupling alone is physically vacuous for PDTP -- Key Question 2 answered precisely NO, for a specific, quantitative reason |
| 147.7 | IF a Maxwell-like -1/4*F^2 term is separately postulated: F01 gauge invariant, kinetic term has the healthy (non-ghost) positive sign under standard (+,-) signature | [VERIFIED, standard physics] | postulate, not a forced consequence -- same footing as Maxwell's own displacement-current scaffolding |
| 147.8 | N=2-matter-phase generalization: A-dependent kinetic piece = (3/2)*A^2-3*A*Sigma3_dot, Sigma3=(phi+psi1+psi2)/3, with NO dependence on either relative mode theta1_dot, theta2_dot | [DERIVED, PDTP Original] | confirms N=1 result is not a special case; independence argument given for general N |

**Conclusion (Part 147):** the gauging construction WORKS exactly -- a
real field A is forced into existence with the correct QED-like
transformation law, and the full Lagrangian is exactly locally invariant
(Eq 147.1-147.3) -- but under minimal coupling alone, A is proven
non-dynamical and carries ZERO net physical effect on any PDTP prediction:
solving out its constraint exactly reproduces PDTP's original, ungauged
theory (Eq 147.5-147.6). A genuine EM-like sector would require an
independently-postulated kinetic term PDTP's own structure does not
currently supply or force (Eq 147.7); the Kaluza-Klein reading does not
escape this (Section 3.9, `em_from_geometry_gauging.md`) since it would
need the same missing ingredient from a different (5D curvature) source.
13/13 Sudoku PASS, no bugs found (RECHECK ran clean on first execution).
Sharpens (does not overturn) T79 Item 2's "entirely UNBUILT" verdict and
`polarization_analogy.md` Section 3.5's open item -- see
`docs/research/em_from_geometry_gauging.md` Section 5 for the full
recommended-edit trace.

---

### Part 146 additions (T81: kinematic phase-coherence decomposition, TFG-inspired MOND retry):

**Source:** Part 146 (2026-09-14), `simulations/solver/t81_kinematic_coherence.py`,
`docs/research/kinematic_coherence_mond_retry.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 146.1-146.2 | <sum_i sin(psi_i-phi)> = N*R(kappa)*sin(psi_bar-phi), R(kappa)=I_1(kappa)/I_0(kappa) (von Mises mean resultant length) -- exact analog of TFG's cos(theta) | [DERIVED, PDTP Original application of standard circular statistics] | bounded [0,1]; R(0)=0, R(infinity)->1; numerically verified via scipy Bessel functions |
| 146.3 | G_eff = G*R(kappa) -- coherence-dependent effective Newton's constant from PDTP's own weak-field reduction | [DERIVED, PDTP Original] | new structural result; reduces exactly to G at R=1 (Sudoku rule 4/5, Newton's laws untouched) |
| 146.4 | Constant-coefficient G_eff gives inverse-square force law for a point mass REGARDLESS of the constant's value -- SymPy-verified; cannot reproduce MOND's inverse-linear transition, which needs mu to depend self-referentially on a=\|grad(Phi)\| (TFG's actual mechanism, Eq 79, already verified T77) | [DERIVED, NEGATIVE for the MOND-reproduction goal] | precisely diagnoses the missing ingredient rather than a wrong scale (contrast Prediction 9's biharmonic failure) |

**Conclusion (Part 146):** CONSTRUCTIVE PARTIAL. A real, exact PDTP
analog of TFG's coherence mechanism exists (Eq 146.1-146.2) and produces
a genuine new PDTP-Original result (Eq 146.3, G_eff=G*R(kappa)) -- but
this specific, naive construction cannot reproduce MOND (Eq 146.4)
because it lacks the acceleration self-reference that makes TFG's own
mechanism work. 10/10 Sudoku PASS after RECHECK caught and fixed two
real bugs (a Bessel-function numerical overflow; an N/coherence
conflation in the original G_eff derivation) -- both documented, not
hidden. A structural caveat (PDTP's psi is a phase VALUE, not a phase
GRADIENT, unlike TFG's construction) is flagged as open, not resolved.
See `docs/research/kinematic_coherence_mond_retry.md` for the full trace.

---

### Part 145 additions (T77: Timeflow Gravity comparison):

**Source:** Part 145 (2026-09-14), `simulations/solver/t77_timeflow_gravity_check.py`,
`docs/research/timeflow_gravity_comparison.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 145.1 | TFG's own MOND-limit reduction (their Eq 86-90: mu(a,a0,theta) -> Milgrom's a/(a+a0) in the coherent limit, then a=sqrt(gN*a0) deep-MOND scaling) independently re-derived, residual 0 at every step | [VERIFIED, external paper's own claim, re-checked not re-derived] | confirms TFG's math holds up; NOT a PDTP result |
| 145.2 | TFG's own dark-energy w(a) derivation (their Eq 133-138) independently re-derived from the continuity equation through to w(1)=-0.8444, residual 0 at every step | [VERIFIED, external paper's own claim, re-checked not re-derived] | matches DESI w0=-0.838+-0.055 to 0.12sigma |
| 145.3 | PDTP's own biharmonic MOND attempt (dark_matter_energy.md Sec 2.5) vs TFG's verified MOND derivation: PDTP fails by ~54 OoM (L_heal~l_Planck vs ~1 kpc; corrects a stale "20 OoM" figure caught during this comparison), TFG succeeds cleanly | [NEGATIVE for PDTP's own attempt, comparison] | corroborates T74/Part 142's independent screening-length finding, ~50 OoM short |
| 145.4 | PDTP's canonical w0~=-0.92 (falsifiable_predictions.md Prediction 5) vs DESI: ~1.5sigma away, vs TFG's 0.12sigma | [comparison, computed] | honest asymmetry -- TFG's number currently sits closer to the data |

**Conclusion (Part 145):** MIXED verdict -- modest convergent-validation
signal (shared U(1) phase field, shared Jacobson anchor via different
routes, shared Newtonian-limit bootstrapping methodology) + a genuine,
concrete gap where TFG's (independently verified) MOND and w0 results
currently outperform PDTP's own attempts + real structural differences
(TFG: one field, no Lagrangian yet, a new global entropy-conservation
postulate PDTP lacks) meaning this is not "PDTP in different words."
Bullet Cluster explanations on both sides are complementary, not
competing. See `docs/research/timeflow_gravity_comparison.md` for the
full trace.

---

### Part 142 additions (T74: GW170817 constraint on PDTP's GW structure):

**Source:** Part 142 (2026-09-10), `simulations/solver/t74_gw170817_dispersion.py`,
`docs/research/gw170817_dispersion_check.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 142.1-142.4 | GW170817 speed bound \|dv\|/c ~ dt/(d/c) = 4.13e-16, computed from the downloaded paper's own d=40 Mpc, dt=1.7s (not quoted from memory); PDTP tensor-sector (c_s=c) deviation = 0 exactly | [PDTP Original, numeric; established c_s=c identity reused] | c_s=c was a PPN-gamma=1 design requirement (Constraint 3, condensate_microphysics.md), predating GW170817 -- trivial PASS by construction |
| 142.5-142.8 | omega_local(Phi) = omega_gap_Planck*sqrt(2*Phi) (two independent SymPy-verified routes, residual 0); at Earth's Phi, omega_local=6.92e38 rad/s, E_local=4.555e14 GeV (matches T68's published figure <1%); decay length = 2.68e4 x l_Planck | [DERIVED, PDTP Original; SymPy residual 0, dimensional check verified] | reapplies T68's corrected g_bare=omega_gap^2/c^2 inside Part 63's own dispersion relation (Eq S7.5-S7.6) |
| 142.9-142.10 | Propagation threshold Phi/c^2 = 3.3e-83 to 1.4e-80 (24-500 Hz) vs Sachs-Wolfe LSS scale ~1e-5 -- 77 orders of magnitude short; phi_- evanescent at LIGO frequencies for every physically realized potential | [DERIVED, NEGATIVE] | no possible phi_- signal existed for GW170817 to constrain -- question dissolved, not merely answered |

**Conclusion (Part 142):** PDTP's two GW-carrying modes pass this real,
historically theory-killing constraint on both fronts, neither requiring
a new assumption. Byproduct: found and fixed a ~22-orders-of-magnitude
numerical erratum in `two_phase_rederivation.md` (Part 63) Section S7
(its "g_coupling ~ G*m_P^2/hbar" formula reduces identically to c, not a
frequency at all -- SymPy-confirmed) -- a distinct erratum from T68's bug,
not previously caught since Part 63 S7 was outside T68's audited checklist;
no PASS/FAIL verdict changes. See
`docs/research/gw170817_dispersion_check.md` for the full trace.

---

### Part 141 additions (T73: glueball mass test vs X(2370)):

**Source:** Part 141 (2026-09-10), `simulations/solver/t73_glueball_x2370.py`,
`docs/research/glueball_x2370_test.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 141.1-141.2 | M_loop(R) = sigma * 2*pi*R / (hbar*c) — closed flux-tube-loop mass, using only already-published sigma_SU3/sigma_measured (Part 37) and xi_QCD | [DERIVED, PDTP Original application; SymPy dimensional residual 0] | Mechanism A; reuses Part 33/37's flux-tube energy machinery for a closed loop instead of an open quark-ending line |
| 141.3 | At R=xi_QCD, M_loop brackets X(2370)'s 2376 MeV (1.18-4.01 GeV across the two sigma inputs); all R=1-3*xi_QCD combinations land within a factor of 5 except one corner | [PDTP Original, numeric; 10/12 Sudoku] | R itself is an OPEN parameter, not independently derived -- bracketing at minimal R is the robust reading, not the closer R=2*xi_QCD match |
| 141.4-141.6 | E_break_QCD = sqrt(6/pi)*m_cond_QCD = 507 MeV (Part 114 Eq 114.10's formula reapplied at the QCD condensate layer); X(2370)/E_break_QCD = 4.69 | [DERIVED, PDTP Original] | Mechanism B; clean negative -- the chi^a contact-vertex EFT cannot reach X(2370)'s mass, unlike Mechanism A |
| 141.7 | PDTP's SU(3) sector has no field content able to predict/accommodate X(2370)'s measured J^PC=0-+ (chi^a are NLSM scalars per T70/Part 140, no vector-gluon content) | [DERIVED, NEGATIVE] | decisive limitation on the whole result: mass-scale plausibility only, no quantum-number derivation |

**Conclusion (Part 141):** a genuinely non-hand-waved mass-scale
consistency result — PDTP's own confinement machinery (built for quark
binding, Parts 36-37) lands within a factor of ~5 of a real measured
hadron (X(2370)) it was never built to predict, using only already-
published PDTP numbers and no new free parameters. The alternative
chi^a contact-vertex mechanism (Part 114, reapplied at the QCD layer)
falls 4.7x short and cannot reach X(2370) at all. Neither mechanism can
account for X(2370)'s measured J^PC=0-+ quantum numbers, since PDTP's
"gluon" fields (chi^a) are already established (T70/Part 140) as scalars,
not vectors. Reported as a mass-scale coincidence worth noting, not a
derivation of the particle. See `docs/research/glueball_x2370_test.md`
for the full trace.

---

### Part 140 additions (T70: N_eff Seeley-DeWitt applicability check):

**Source:** Part 140 (2026-09-06), `simulations/solver/t70_neff_seeley_dewitt.py`,
`docs/research/neff_seeley_dewitt_applicability.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 140.1 | N_eff = N_v + (11/2)*N_f + (1/6)*N_s (externally suggested spin-weighted heat-kernel DOF formula) | [UNVERIFIED — no source located after 2 targeted literature searches] | shown for reference only; not adopted as an established formula per CODING_STANDARDS' citation requirement |
| 140.2 | N_v = 0, N_f = 0 identically across every version of PDTP's own Lagrangian (U(1), SU(3), two-phase) | [DERIVED, inspection + cross-confirmed via Part 114] | PDTP's "gluons"/"quarks" are nonlinear-sigma-model scalar fields (Tr[(dU-dag)(dU)] kinetic term), not gauge bosons/spinors; decisive independent of Eq 140.1's sourcing |

**Conclusion (Part 140):** external suggestion to replace Part 83's
scalar-only N_eff tool with a spin-weighted one fails on two independent
grounds — the formula itself is unsourced, and PDTP's own field content has
no vector or fermion fields for its extra terms to act on regardless. Part
83's N_eff = 6π gap characterization (range [8,34], target 18.85, 1%-off
Casimir near-miss) is unchanged. See
`docs/research/neff_seeley_dewitt_applicability.md` for the full trace.

---

### Part 138 additions (T69: Bullet Cluster bound unit-conversion erratum):

**Source:** Part 138 (2026-09-02), `simulations/solver/sigma_m_erratum.py`
(BULLET_BOUND_M2KG constant), `docs/research/dm_bullet_bound_erratum.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 138.1 | 1 cm^2/g = 1e-1 m^2/kg (SymPy-verified via sympy.physics.units.convert_to), NOT 1e-4 m^2/kg as coded in sigma_m_erratum.py since Part 118 and in condensate_layer_optics.py/condensate_layer_fcc.py since Part 89/96 | [ESTABLISHED, unit conversion; erratum] | 1000x error, found during T69's consistency audit; corrected margin 47.3 orders (was 44.3) for the Part 118 sigma/m result; no PASS/FAIL verdict anywhere changes (all affected Sudoku suites rerun, still 100% PASS) since PDTP's predicted sigma/m is tens of orders below either the wrong or the correct bound |
| 138.2 | KM3-230213A E/m_W = 220 PeV/80.4 GeV = 2.7e6, NOT 2737 as stated in condensate_layer_optics.py's Eq 89.21/energy-ladder table; same bug affects the Glashow-resonance (78 -> 7.8e4) and previous-record (75 -> 7.5e4) rows | [VERIFIED, computed; erratum] | separate 1000x PeV-to-GeV conversion error (peta confused with tera), found in the same T69 audit pass; no backing script existed (doc-only table); "propagating"/"resonance" verdicts unaffected -- all ratios remain enormously >>1 either way |

**Conclusion (Part 138):** two genuine, previously-uncaught bugs, both
found while auditing Part 89/96/118's dark-matter and neutrino material --
one via an independent SymPy units check (Eq 138.1), one via direct
recomputation of a cited table (Eq 138.2) -- during T69's routine
consistency audit of `dark_matter_energy.md`, not from any new physics
investigation. All three affected scripts fixed and rerun
(`sigma_m_erratum.py` 7/7, `condensate_layer_fcc.py` 12/12 combined 24/24,
`condensate_layer_optics.py` 12/12); every citing .md doc updated. See
`docs/research/dm_bullet_bound_erratum.md` for the full trace.

---

### Part 137 additions (T28+T40: magic numbers vs Z_3 topology):

**Source:** Part 137 (2026-08-30), `simulations/solver/t28_magic_number_topology.py`;
`docs/research/magic_number_topology.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 137.1 | Real magic numbers (2,8,20,28,50,82,126) vs 3D-HO/cuboctahedral-FCC/tetrahedral candidate sequences: 3/7, 0/7, 1/7 matches respectively | [NEGATIVE, computed] | no closed-network counting rule reproduces the sequence beyond the first 2-3 terms (already explained by standard pre-spin-orbit shell model, not Z_3 structure) |
| 137.2 | Consecutive magic-number differences (6,12,8,22,32,44): divisible by 3 for first 2 gaps only, fails from 3rd gap onward | [NEGATIVE, computed] | direct disproof of "Z_3-generated sequence" hypothesis (T28 KQ3) |
| 137-O1 | E_Y=2.74 GeV, E_H=17.2 GeV (Part 37/106 formulas) vs ~1-2 MeV shell gap / ~11 MeV T40 target: overshoot by 1800-11000x / 249-1566x | [NEGATIVE, PDTP Original -- scale-mismatch analysis] | PDTP's only established vortex-baryon energy scale cannot supply nuclear shell binding even hypothetically; no suppression mechanism exists (contrast Part 118's derived v^4 DM suppression) |

**Conclusion (Part 137):** T28 and T40 close together as a coordinated
NEGATIVE (both TODO items' own "Likely outcome" fields anticipated this
as informative). Nuclear shell structure is independent of PDTP's Z_3/
SU(3) condensate topology by all three tests run. T40's implementation
steps 4-8 not executed -- no formula survived to implement. The
underlying T37 gap (~9-15 MeV to Lazar's stable-Z=115 claim) remains open,
unaddressed by standard shell-correction theory (Strutinsky/FRDM/Moller-
Nix), which is a separate, unexamined path.

---

### Part 136 additions (T66: rotation-field gate check):

**Source:** Part 136 (2026-08-30), `simulations/solver/t66_rotation_field_tetrad.py`;
`docs/research/rotation_field_gate_check.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 136.1 | R(a)*R(b)=R(a+b), R^T*R=I, det(R)=1, trace(R)=2*cos(theta) -> eigenvalues=exp(+-i*theta) via Vieta | [DERIVED, VERIFIED] | SO(2) is a faithful representation of U(1); all four properties SymPy-exact |
| 136.2 | dim(so(n)) = n(n-1)/2, re-derived from antisymmetry constraint (not quoted): dim(so(2))=1, dim(so(3))=3 | [DERIVED, standard Lie theory applied] | SO(2) carries exactly 1 DOF -- same as the scalar phi(x) it was proposed to replace |
| 136-O1 | phi(x) <-> R(phi(x)) is a lossless bijection (round-trip verified, 200 samples, max error 1.11e-16); Lagrangian g*cos(psi-phi) symbolically IDENTICAL under the substitution (residual=0) | [DERIVED, PDTP Original] | the literal "promote phi to R(x)" proposal is an information-free relabeling -- answers T66 Key Question 1 directly |
| 136-O2 | R(x) sits at U(1)'s 1-DOF level, strictly below Part 84's 8-DOF SU(3) tetrad; NOT a re-derivation of Part 84, NOT incompatible with it | [DERIVED, PDTP Original] | answers T66 Key Question 2 |
| 136-O3 | Cosserat/micropolar independence requirement (microrotation independent of translation field) is violated by construction, since theta(x):=phi(x) | [NEGATIVE, informative, PDTP Original] | answers T66 Key Question 3; also explains T27's independent "Cosserat Charge" negative finding from the opposite direction |

---

### Part 135 additions (T26: Bob Lazar truth table / decoupling phenomenology):

**Source:** Part 135 (2026-08-30), `simulations/solver/t26_lazar_truth_table.py`;
`docs/research/lazar_truth_table.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 135.1 | alpha=cos(psi-phi) is bounded, -1<=alpha<=1; no theta gives alpha>1 | [NEGATIVE, elementary] | literal "gravity amplification" (Lazar claim C3) has no mechanism in the single-phase Lagrangian; closest fit is gradient-steering + decoupling, not amplification |
| 135.2 | Three 120-deg-spaced sources: <alpha>=0 exactly, for ALL phi (re-verified numerically, 12 phi values, max residual 1.0e-16) | [DERIVED, re-verification of Part 71 Eq 18-19] | exact structural match to Lazar's "three emitters" claim (C4); flagged as topological coincidence, not evidence |
| 135-O1 | E_layer (1 kg boundary-layer decoupling, Part 71 mechanism) = 9.04e76 J | [DERIVED, PDTP Original -- first explicit numeric evaluation of Part 71's own formula chain] | ~7 orders of magnitude beyond observable universe's total mass-energy (~1e70 J); energy-budget check on Lazar's implied compact power source is NEGATIVE, decisively |
| 135-O2 | f_gap = omega_gap/(2*pi) = 2.95e42 Hz (re-derived from c,hbar,G independently); ratio to current tech (1e15 Hz) = 2.95e27 | [DERIVED] | confirms Phase 7 motivation text's rounded "~10^27" frequency-gap figure with an exact value |

---

### Part 134 additions (T25: string theory / PDTP structural comparison):

**Source:** Part 134 (2026-08-30), `simulations/solver/t25_string_theory_comparison.py`;
`docs/research/string_theory_comparison.md`.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 134.1 | alpha'=1/(2*pi*sigma_SU3)=0.920 GeV^-2, ell_s=0.189 fm from Part 38's sigma_SU(3)=0.173 GeV^2 | [DERIVED] (standard string-theory relation, cited) | applied to PDTP's own already-established QCD-layer number; not new physics content |
| 134-O1 | Regge slope relation CANNOT constrain m_cond=m_Planck (gravity layer); ratio m_cond/m_cond_QCD=3.3e19 | [NEGATIVE, structural, PDTP Original] | sigma_SU(3)/alpha' belong entirely to the QCD condensate layer (m_cond_QCD=367 MeV, Part 37); no established relationship anywhere in the framework to the gravity layer's m_cond -- the relation was never wired to the quantity in question |
| 134-O2 | T-duality/S-duality vs phi_+/phi_- (Part 61): superficial resemblance only | [NEGATIVE] | dualities are equivalences BETWEEN distinct theories; phi_+/phi_- is a change of variables WITHIN one Lagrangian |

---

### Part 132 additions (T19: L_4 SymPy verification and b-quark re-examination):

**Source:** Part 132 (2026-08-09), `simulations/solver/lagrangian4.py`;
`docs/research/pdtp_lagrangian4.md` Sec "SymPy Verification Results". Sudoku
15/18 PASS (3 expected fails documenting a genuine, corrected sign error).

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 132.1 | FE1-FE3 sign correction: Box phi_a = g_a sin(psi-phi_a) MINUS (not plus) the J-coupling terms | [CORRECTED] | direct SymPy differentiation of L_4 disagreed with the original doc; validated first against FE4 (psi's eqn), which the original doc got right and SymPy reproduces exactly |
| 132.2 | FE1+FE2+FE3+FE4 = 0 identically (full 4-field conservation) | [DERIVED, PDTP Original] | stronger than the doc's original "Newton's 3rd law" claim (which was a tautology as literally stated); the real content -- equation of motion for the exact overall Goldstone direction |
| 132.3 | Mass matrix M^2_aa=sum J_ab, M^2_ab=-J_ab is a weighted graph Laplacian | [DERIVED, PDTP Original identification] | proves "one exact zero eigenvalue, rest positive for J>0" in GENERAL (any n condensates), not just n=3; standard graph-theory result (Wikipedia, Laplacian matrix) |
| 132.4 | Full-3x3 eigenvalues recomputed: lambda_1~1.831e18, lambda_2~9.819e20 GeV^2 | [CORRECTED] | original doc's stated 1.16e9/3.17e10 GeV^2 failed a basic trace(M^2) sanity check by 10 orders of magnitude -- a computational error independent of the sign issue |
| 132-O1 | Product rule J_ab=g_a*g_b/2 vs geometric mean sqrt(g_a*g_b)/2: doc's own cited Lorentz-Berthelot analogy supports the LATTER, not the rule it adopted | [NEGATIVE, re-examination] | geometric-mean rule gives m_23=2.00 GeV (52% off b quark) vs product rule's 4.01 GeV (4% off); substantially weakens the "4% match" as independent evidence -- looks reverse-engineered from the desired answer |

---

### Part 131 additions (T18: Delta_- crossover and phi_- true minimum):

**Source:** Part 131 (2026-08-09), `simulations/solver/t18_delta_minus_crossover.py`;
`docs/research/phi_minus_local_mass_and_crossover.md`. Sudoku 13/13 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 131.1 | V_eff(phi_-;Delta_+) = -2g*sin(Delta_+)*sin(phi_-) | [DERIVED] (from established Part 61 identity) | re-derived directly from the product-form coupling, not hand-typed |
| 131.3 | phi_-_vac = pi/2, for any Delta_+ > 0 | [DERIVED, PDTP Original] | independently reproduces Part 119's true-vacuum result via direct static extremization, no cosmological beta or Part 117 quartic needed |
| 131.4 | m^2(Delta_+) = 2g*sin(Delta_+) at the TRUE minimum (phi_-=pi/2) | [DERIVED, PDTP Original] | corrects Part 62's V''(0)-at-wrong-point formula; phi_-=0 is not even a stationary point for Delta_+>0 (residual check vs Part 62's claim is nonzero) |
| 131-O1 | Delta_- = pi/2-phi_- has NO analogous pi/4 crossover (structurally different potential from Delta_+'s) | [NEGATIVE, PDTP Original] | answers T18 Key Questions (a) and (c); Delta_+'s pi/4 (Part 99, tan=1) is a regime boundary in a monotonic dial, Delta_- is a displacement from a single stable minimum |
| 131-O2 | NS mode-frequency comparison: two candidate g values ~60 orders of magnitude apart | [OPEN, flagged] | discovered a units inconsistency (Part 62's g=omega_gap vs T51/Part128's forced [g]=1/s^2) not resolved here; filed as TODO_05 T68 |

---

### Part 130 additions (T17: n=sqrt(2)/photon-sphere signature near compact objects):

**Source:** Part 130 (2026-08-09), `simulations/solver/t17_photon_sphere_signature.py`;
`docs/research/pdtp_refractive_index.md` Section 12. Sudoku 16/16 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 130.1 | r(Delta_+=pi/4) = 2*r_S | [DERIVED, PDTP Original] | corrects TODO_04 T17's own note, which used u=1-alpha (wrong) and got r=0.293*r_S "inside the horizon"; correct relation is u=(1-alpha^2)/2, giving r=2*r_S, well outside |
| 130.2-130.3 | b(r0) = r0/sqrt(A(r0)), independent of B(r), for any static spherical metric | [ESTABLISHED, Wald 1984 Sec 6.3] | photon turning-point-vs-impact-parameter relation depends only on g_tt; g_rr term vanishes identically at the turning point (rdot=0) for any B(r) |
| 130.4 | n_PDTP(r)*r == b_GR(r) identically (SymPy residual 0) | [DERIVED, PDTP Original] | PDTP's scalar acoustic-metric n(r)=1/alpha(r), built from g_tt alone, is algebraically the SAME function as the true GR turning-point formula |
| 130.6-130.7 | r_photon_sphere = 1.5*r_S, b_crit = 3*sqrt(3)*GM/c^2, from extremizing PDTP's own n(r) | [DERIVED] | matches established GR photon-sphere/shadow-radius result exactly; EHT shadow-boundary prediction unaffected by the scalar-vs-tensor gap |
| 130.8-130.10 | delta_Schw=2*r_S/b, delta_PDTP-optical=r_S/b, ratio=2 (orbit-equation perturbation theory) | [DERIVED, PDTP Original method; GR result ESTABLISHED] | independent re-derivation of Part 98's factor-of-2 (Eq 98.5-98.7) via a different method (u=1/r orbit equation instead of the acoustic-metric argument); confirms it, does not change it |
| 130-O1 | n=sqrt(2) locus (r=2*r_S) has no EHT-isolable observable signature | [NEGATIVE, T17 verdict] | original T17 premise not confirmed; positive byproduct: shadow-size prediction survives exactly in the unmodified scalar theory, sharpening where the known factor-of-2 problem does (weak lensing) and does not (EHT shadow) bite |

---

### Part 129 additions (T12: Does n_PDTP modify the Sakharov N_eff factor?):

**Source:** Part 129 (2026-08-09), `simulations/solver/t12_neff_refractive_index.py`;
`docs/research/neff_sakharov.md` Section 10. Sudoku 12/12 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 129.1 | alpha(M=0) = sqrt(1-0) = 1 | [DERIVED, SymPy residual 0] | n_PDTP = 1/alpha is sourced by a gravitating mass M (Part 98) and is identically 1 in flat vacuum |
| 129.2 | d(Lambda)/dM = 0, Lambda = m_cond*c/hbar | [DERIVED, SymPy] | Sakharov cutoff (Part 74b/83) has no M dependence at all |
| 129.3 | N_eff gap (Part 83, range [8,34], target 6*pi) UNCHANGED by n_PDTP | [DERIVED, NEGATIVE-BUT-INFORMATIVE] | the calculation fixing N_eff never leaves the M=0 domain where n_PDTP is trivial; structurally distinct from T7/Part 111's group-vs-phase-velocity negative result -- do not conflate |

---

### Part 128 additions (T51: Dimensional audit, Lambda = g*phi_minus_vac^2):

**Source:** Part 128 (2026-08-05), `simulations/solver/t51_dimensional_audit.py`;
`docs/research/lambda_locking_fossil.md` Section 11. Sudoku 12/12 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 128.1 | [g] = 1/s^2 from box(phi) = g*sin(psi-phi), phi dimensionless | [DERIVED, SymPy] | resolves the "[mass]^2 units" flag in emergent_c.md Result 7; omega_gap = m_P*c^2/hbar carries [T]^-1, one power short -- omega_gap^2, not omega_gap, plays g's role wherever squared elsewhere (no existing result affected) |
| 128.2 | Lambda = g_Lambda*phi_minus_vac^2/c^2, g_Lambda = 3*Omega_Lambda*omega_gap^2 = 7.067e+86 s^-2 | [DERIVED, PDTP Original] | dimensionally-complete form of the Part 87 schematic; reproduces Lambda_obs to 1.000000 with phi_vac = H0/omega_gap (T50 ansatz); no separate hbar term needed |
| 128.3 | g_Lambda / g_dyn = 1.74e+122 (corrected Part 157: g_dyn doubled, m^2 = g_dyn; was 3.48e+122) | [DERIVED, NEGATIVE-BUT-USEFUL] | g_Lambda and g_dyn are NOT the same object despite sharing the bare symbol "g" across Parts 87/94 vs 119; substituting g_dyn into Eq 128.2 requires phi_vac = 2.196 rad > pi/2, inconsistent with the true-vacuum picture -- confirms they must not be substituted for each other |

---

### Part 123 additions (T50: Lambda causal-sync numerical check):

**Source:** Part 123 (Phase 91, 2026-07-07), `simulations/solver/t50_lambda_causal_sync.py`;
`docs/research/lambda_locking_fossil.md` Section 10. Sudoku 11/11 PASS.
Note: Parts 119-122 equations still pending (TODO_04 T14 integration task).

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 123.1 | Lambda_obs/Lambda_naive = 3 Omega_Lambda (H_0/omega_gap)^2, i.e. C = 3 Omega_Lambda = 2.054 +- 0.022 | [DERIVED, SymPy residual 0] | algebraic identity given omega_gap = 1/t_P; closest candidate = derived Part 61 factor 2 (2.7% off); ansatz phi_-_vac ~ H/omega_gap remains [SPECULATIVE] |
| 123.2 | C = 2 exactly <=> Omega_Lambda = 2/3 <=> (1+z_lock)^3 = Omega_Lambda/(2 Omega_m), z_lock = 0.028 | [SPECULATIVE] | freeze-out epoch if the coefficient is the derived two-phase factor 2; T52 Kuramoto sim decides |

---

### Part 122 additions (T11: Koide Angle and Tan):

**Source:** Part 122 (Phase 90, 2026-07-06), `simulations/solver/t11_koide_tan.py`;
`docs/research/koide_tan.md`. SymPy 6/6 PASS. Sudoku 10/10 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 122.1 | delta = sqrt(2)*tan(theta_v) [master formula] | [PDTP Original, DERIVED, SymPy VERIFIED] | flavor-vector partition angle theta_v sets the Koide delta parameter |
| 122.2 | theta_v(leptons) = 45.000 deg, exact match to U(1) critical angle (T2/Part 99) | [EXACT, VERIFIED] | connects Koide delta=sqrt(2) geometrically to the tan critical-point series |
| 122.3 | delta_up ~ sqrt(3) (1.54% off pole mass, 1.15% off MS-bar) | [NUMERICAL OBSERVATION] | near-miss, not exact |
| 122.4 | T10's 60 deg SU(3) partition gives delta=sqrt(6), NOT sqrt(3) | [NEGATIVE, SymPy VERIFIED] | rules out a naive SU(3)-angle explanation for the up-quark delta |
| 122.5 | theta_0 = 2/9: no T10 angle within 4% | [NEGATIVE] | confirms Part 91 -- theta_0 remains an independent free parameter |

**Conclusion (Part 122):** Master formula delta=sqrt(2)*tan(theta_v) is PDTP Original
and SymPy verified; the lepton sector's theta_v is EXACTLY the U(1) critical angle
(45 deg, T2/Part 99) -- a genuine, unexpected geometric connection. Quark-sector and
theta_0 attempts to match T10's SU(3) angles are NEGATIVE (near-misses only). 10/10 Sudoku.

---

### Part 121 additions (T10: SU(3) Group Manifold Tan):

**Source:** Part 121 (Phase 89, 2026-07-06), `simulations/solver/t10_su3_tan.py`;
`docs/research/su3_tan_geometry.md`. Sudoku 10/10 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 121.1 | SU(3) Z_3 critical angle = 60 deg, tan = sqrt(3) | [DERIVED, SymPy VERIFIED] | analog of U(1)'s 45 deg critical angle (T2), shifted by Z_3 three-fold symmetry |
| 121.2 | C_2(fund) = 4/3 = 1/sin^2(60 deg) | [VERIFIED numerically] | exact coincidence -- SU(3) Casimir factor reproduced geometrically |
| 121.3 | sigma_SU3/sigma_U1 = 1/sin^2(theta_crit) | [VERIFIED, matches Part 37] | reproduces the Part 37 (4/3) string-tension Casimir factor |
| 121.4 | Generator arctan catalog: {30, 45, ~49} deg from Gell-Mann entries | [VERIFIED] | 64/64 diagonal + off-diagonal checks pass, residual < 1e-10 |
| 121.5 | Root vectors at 60 deg intervals (hexagonal) | [EXACT, standard result] | textbook SU(3) root-lattice geometry |
| 121.6 | SU(2) Z_2 critical angle = 90 deg, tan -> infinity | [DERIVED] | pattern check; U(1) 45 deg recovered as the N=1 special case |

**Conclusion (Part 121):** In U(1) PDTP the critical phase offset is 45 deg (T2); in
SU(3) PDTP (QCD condensate) the equivalent offset is 60 deg -- the angle at which a
quark sits exactly halfway between two adjacent color vacua, forced by Z_3 symmetry.
The same 60 deg exactly reproduces the SU(3) Casimir factor 4/3 = 1/sin^2(60 deg).
10/10 Sudoku.

---

### Part 118 additions (T45: Cleanup — Eq 89.17 erratum + check_urls.py fix):

**Source:** Part 118 (Phase 86, 2026-06-11), `simulations/solver/sigma_m_erratum.py`;
erratum block in `docs/research/condensate_layer_optics.md`. Sudoku 7/7 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 118.1 | dim(G/c^4) = L^3 M^-1 T^2 / L^4 != L^2 M^-1 | [VERIFIED, SymPy units] | Eq 89.17 as originally written was dimensionally inconsistent |
| 118.2 | b_90 = 2 G m / v^2; sigma = pi b_90^2 | [TEXTBOOK, Binney & Tremaine S3.1] | gravitational Rutherford 90-deg deflection |
| 118.3 | sigma/m_DM = 4 pi G^2 m_DM / v^4 = 5.2e-49 m^2/kg (m_P, 220 km/s) | [DERIVED, replaces 89.17] | Bullet margin 47.3 orders (corrected T69, 2026-09-02; was misstated 44.3, see Eq 138.1); verdicts of Parts 89/116 unchanged |

Also fixed: `check_urls.py` REPO_DIR path (script moved to "github-repo misc/")
and non-ASCII print characters (cp1252 crash).

---

### Part 117 additions (T44: Positive phi_-^4 Quartic Origin):

**Source:** Part 117 (Phase 85, 2026-06-11), `simulations/solver/phi_minus_quartic.py`;
`docs/research/phi_minus_quartic.md`. Sudoku 10/10 PASS. Closes Part 88 "missing phi_-^4" diagnosis.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 117.5 | V(0,chi) = -2g cos(chi): quartic = -g/12 | [VERIFIED] | tree channel wrong sign — confirms Part 88 Eq 88.13 exactly |
| 117.8 | V_zp = (1/2)sqrt(2g cos chi): quartic = -sqrt(2)sqrt(g)/192 | [DERIVED, NEGATIVE] | zero-point channel also wrong sign (single-mode approx) |
| 117.13 | V_min = V_0 - J^2/(2M) with J = 2g sin(beta) sin(phi_-) | [VERIFIED, textbook Gaussian matching] | integrating out phi_+ fluctuation at partial lock psi - phi_+ = pi/2 - beta |
| 117.14 | V_ind = -(g^2 sin^2(beta)/kbar^2) sin^2(phi_-) [corrected Part 157; was 2g^2] | [PDTP Original, DERIVED] | gradient-dominated regime kbar^2 >> M_pot |
| 117.16 | lambda_4 = +g^2 sin^2(beta)/(3 kbar^2) > 0 [corrected Part 157; was 2g^2]; = (g/3) sin^2(beta) at kbar^2 = g (unchanged) | [PDTP Original, DERIVED] | REQUIRED positive EDE quartic; Part 88 needs ~g (factor 3-6); sign SymPy-verified |
| 117.18 | J = V_ind = lambda_4 = 0 identically at beta = 0 | [VERIFIED] | self-switching: EDE transient by construction; w = -1 today automatic; Parts 61/63/87 untouched |

Key results: the EDE-enabling positive quartic EXISTS in PDTP — generated by phi_+
back-reaction while phase locking is incomplete, vanishing automatically at full lock.
Shape and order of magnitude derived; amplitude needs the locking history beta(z) [OPEN].

---

### Part 116 additions (T43: DM Winding Number Selection):

**Source:** Part 116 (Phase 84, 2026-06-11), `simulations/solver/dm_winding_selection.py`;
`docs/research/dm_winding_selection.md`. Sudoku 12/12 PASS. Closes "DM mass free parameter" (Part 96 D3).

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 116.5 | E/L = pi rho_s (hbar/m_cond)^2 n^2 ln(R/r_c) | [DERIVED, SymPy residual 0] | vortex line energy; n^2 scaling is output of integration |
| 116.8 | Delta E = A[n^2 ln(Lambda/n) - n ln(Lambda)] > 0 for n >= 2 | [DERIVED] | splitting instability WITH PDTP core condition r_c = n*lambda_cond; only n = 1 stable |
| 116.9 | KZ Monte Carlo: P(\|n\|>=2)/P(\|n\|=1) = 0.038 | [DERIVED, numerical, 2M loops] | defect formation makes (almost) only \|n\| = 1 |
| 116.10 | n = 1 -> m_DM = m_P = 1.22e19 GeV ("Planck vortex relic") | [PDTP Original, DERIVED] | DM mass no longer free, given bare-vortex premise; r_core = l_P |
| 116.15 | Y_req = n_DM/s = 3.6e-29 | [DERIVED] | required relic abundance per entropy quantum |
| 116.16 | KZ-before-inflation: Y/Y_req = 1.9e-50 | [DERIVED, NEGATIVE] | monopole-problem logic; abundance needs post-inflation production (PIDM; defect channel at preheating OPEN) |

Key results: winding selected (n = 1) by stability + Kibble-Zurek; all observational
tests pass with huge margins; abundance NOT from KZ — kill test: CMB tensor modes
(LiteBIRD/CMB-S4 null result kills Planck-vortex DM).

---

### Part 115 additions (T42: Extremal Condensate Closure — A1 no-go theorem):

**Source:** Part 115 (Phase 83, 2026-06-10), `simulations/solver/extremal_condensate_closure.py`;
`docs/research/extremal_condensate_closure.md`. Sudoku 12/12 PASS. Closes Eq. 77.25; A1 -> CLOSED-INTERNAL.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 115.1 | m_P/m_max = sqrt(2) — m_cond = m_P EXCEEDS Eq. 77.24, does not saturate it | [DERIVED] | corrects Part 77 bookkeeping; 'saturation' was order-of-magnitude only |
| 115.2 | Bridge reading: r_S = 2*lambda_C, l_P = a_0, m_cond = m_P — IDENTICALLY, any m_cond | [DERIVED] | all bound ratios are pure numbers; m_cond cancels (SymPy); bound selects nothing |
| 115.3 | alpha_gr = G*m_cond^2/(hbar*c) = 1 — bridge IS the Dvali-Gomez criticality alpha*N=1 (N=1) | [PDTP Original] | each condensate quantum = marginally self-bound critical system (minimal BH); explains why ALL Part 77/78 bounds saturate |
| 115.4 | No-go theorem: every internal observable X = C*m_cond^d -> monotonic (d!=0) or constant (d=0); no finite extremum | [DERIVED, NEGATIVE] | NO internal variational principle can select m_cond; catalogue 6 monotonic + 4 constant, 0 extrema; m_cond PROVABLY free |
| 115.5 | Quantum loophole closed: U(1) beta>0 (Part 35), exp(-pi/11)=0.752 (Part 77), lattice needs a_0 (Parts 38-41) | [VERIFIED] | transmutation escape from 115.4 fails at perturbative + lattice level |

Key results: extremal condensate hypothesis (77.25) CLOSED — saturation is automatic for every m_cond,
selecting none. A1 status: OPEN -> CLOSED-INTERNAL. kappa = c^2/(4*pi*G) is PROVABLY external input
(like Lambda in GR — now proven, not analogized). Live route: MEASURE omega_gap (breathing mode).

---

### Part 114 additions (T41: O(eps^4) Nonlinear Vertex vs Einstein-Hilbert):

**Source:** Part 114 (Phase 82, 2026-06-10), `simulations/solver/su3_nonlinear_vertex.py`;
`docs/research/su3_nonlinear_vertex.md`. Sudoku 14/14 PASS. Closes Part 76g OPEN item.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 114.1 | g^(2)_mu_nu = (eps^2/2) sum_a (d_mu chi^a)(d_nu chi^a) | [VERIFIED] | recovers Eq 75.1; SymPy residual 0 |
| 114.2 | g^(3)_mu_nu = 0 identically | [DERIVED] | metric expansion is EVEN in eps; Tr([A,B]C) = -Tr(B[A,C]) |
| 114.3 | g^(4)_mu_nu = (eps^4/12) Tr([chi,d_mu chi][chi,d_nu chi]) | [DERIVED] | exact commutator form; SymPy residual 0 (232 monomials) |
| 114.4 | g^(4)_mu_nu = -(eps^4/24) f^(abe) f^(cde) chi^a (d_mu chi^b) chi^c (d_nu chi^d) | [DERIVED] | upgrades 76g.1 from '~' to exact; coefficient -1/24 group-independent (SU(2)=SU(3)); 0 for U(1) |
| 114.6 | L_tree = K eta^(mu nu) g_mu_nu (trace theorem) | [DERIVED] | tree action = eta-trace of emergent metric; NO (dh)^2 at tree level; Sakharov 1-loop is the UNIQUE source of graviton dynamics (forced, not chosen) |
| 114.7 | SU(2) reduction = 1/(6F^2)[(pi.dpi)^2 - pi^2(dpi.dpi)] | [VERIFIED] | EXACT match to Weinberg (1966) pi-pi ChPT vertex; external anchor; SymPy residual 0 |
| 114.8 | g_mu_nu^U(1) = eps^2 (d_mu phi)(d_nu phi) exactly | [DERIVED] | vertex is genuinely non-Abelian; two-phase results (Parts 61-63) provably unaffected |
| 114.9 | No-go: NLSM vertex (D=2) != EH vertex (D=4,6) | [DERIVED, NEGATIVE] | derivative grading preserved by IBP and Box chi=0; 76g observation -> proof |
| 114.10 | lambda_4/(8 pi G) = 1/48; E_break = sqrt(6/pi) m_P = 1.382 m_P | [PDTP Original] | non-GR contact term is Planck-suppressed; GR recovery at first nonlinear order SURVIVES below m_P; ~3.5e-31 at 10 TeV |

Key results: exact quartic vertex (114.4); trace theorem (114.6) makes Sakharov route unique;
ChPT anchor (114.7) validates the computation against 60 years of pion physics;
no-go (114.9) + Planck suppression (114.10) resolve 76g as CONSTRUCTIVE NEGATIVE + PRODUCTIVE.
Unchanged: N_eff = 6*pi gap, 2-DOF deficit, m_cond underdetermined.

---

### Part 113 additions (T9: Two-Phase Tan: Delta_+ and Delta_- Diagnostics):

**Source:** Part 113 (Phase 81, 2026-05-24), `simulations/solver/t9_two_phase_tan.py`;
`docs/research/two_phase_tan.md`. SymPy 5/5 PASS. Sudoku 12/12 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 113.1 | D+ = psi - phi_+  (gravity gap); D- = phi_- (surface mode phase) | [DEFINED] | alpha_+ = cos(D+); alpha_- = cos(D-); D- = 0 in vacuum, pi/2 near matter |
| 113.2 | L_coupling = 2g*sin(D+)*sin(D-) | [DERIVED, SymPy S1] | from trig id cos(D+-D-)-cos(D++D-)=2sin(D+)sin(D-); recovers Part 61 product coupling |
| 113.3 | L_coupling = 2g*alpha_+*alpha_-*tan(D+)*tan(D-) | [DERIVED, SymPy S2] | tan form of product coupling; both alphas appear; limit D-=pi/2: alpha_-*tan(D-)=sin(D-)=1 |
| 113.4 | tan(D-)/tan(D+) = sin(D-)cos(D+)/(cos(D-)sin(D+)) | [DERIVED, SymPy S3] | ratio diagnostic; 0 in vacuum, inf at equilibrium, 1 for D+=D- |
| 113.5 | m^2(phi_-) = 2g*sin(D+) = 2g*alpha_+*tan(D+) | [DERIVED, SymPy S4] | reversed Higgs mass (Part 62) in tan language; 0 in vacuum, 2g at horizon |
| 113.6 | S_two-phase ~ 1/(g*alpha_+) (T6 noise unchanged) | [VERIFIED] | phi_- mass saturates at 2g; does NOT cutoff phi_+ noise divergence; separate sectors |
| 113.7 | kappa unchanged (T7); m^2(phi_-) = g at horizon [corrected Part 157; was 2g] | [VERIFIED, corrected] | phi_- at equilibrium -> zero gradient on phi_+ -> same kappa; horizon: phi_- = breathing mode |
| 113.7b | m^2(phi_-)\|_{r_S} = omega_gap^2 = 2g -- WITHDRAWN (Part 157): m^2 = g vs omega_gap^2 = 2g | [NEGATIVE] | phi_- and breathing mode are the SAME excitation at event horizon |
| 113.8 | Full decoupling: BOTH D+->pi/2 AND D-->0 required | [PDTP Original] | two-switch picture; D-->0 needs Phi=0 (no gravity) -- impossible near any mass |
| 113.9 | L_residual = 2g at D+=pi/2, D-=pi/2 | [PDTP Original] | closing gravity channel OPENS surface channel maximally; NOT decoupled at single-phase Leidenfrost |
| 113.10 | D-=pi/2 -> L = 2g*cos(D_chi), chi = phi_+ + pi/2 | [VERIFIED, SymPy S5] | single-phase recovery; same as Part 63 chi mapping; g -> 2g absorbed into G_eff |

Key results: product coupling in tan language (Eq 113.3); ratio diagnostic (Eq 113.4); m^2(phi_-)=2g*sin(D+) (Eq 113.5).
T6/T7 open questions resolved (Eqs 113.6, 113.7). Two PDTP Originals: horizon coincidence and two-switch Leidenfrost.
Two-phase Leidenfrost is MAXIMUM coupling, not decoupled.

---

### Part 112 additions (T8: PPN Parameters with Tan Corrections):

**Source:** Part 112 (Phase 80, 2026-05-17), `simulations/solver/t8_ppn_tan.py`;
`docs/research/ppn_tan.md`. SymPy 5/5 PASS. Sudoku 12/12 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 112.1 | PPN metric: g_00=-(1-2u), g_ij=(1+2*gamma*u)delta_ij | [TEXTBOOK] | u = U/c^2 = GM/(rc^2); constraints: Cassini gamma=1+-2.3e-5, LLR beta=1+-3e-4 |
| 112.2 | gamma_scalar = 0  (g_ij = delta_ij) | [Part 103, ESTABLISHED] | Bergmann-Wagoner; fails Cassini; rules out plain U(1) PDTP |
| 112.3 | gamma_acoustic = 1/2  (g_ij = n*delta_ij, Part 101) | [ESTABLISHED] | condensate compression gives g_ij ~ rho delta_ij ~ (1/alpha)delta_ij; fails Cassini |
| 112.4 | gamma_optical = 1  (g_ij = n^2*delta_ij = (1/alpha^2)*delta_ij) | [DERIVED, SymPy S1] | n^2 = 1/(1-2u) ~ 1+2u -> gamma=1; optical metric is the PDTP-natural spatial metric; PASSES Cassini |
| 112.5 | tan correction: Delta_gamma_2PN = 4*(U/c^2) ~ 1e-7 | [DERIVED] | 2PN correction to gamma=1 from n^2 expansion; 0.4% of Cassini bound -- negligible |
| 112.6 | beta = 1 from isotropic Schwarzschild coordinates | [DERIVED, SymPy S4] | areal coords beta=0 is gauge artefact; isotropic: g_00=-(1-u/2)^2/(1+u/2)^2 ~ -1+2u-2u^2 -> beta=1 |
| 112.7 | Cassini constraint: |gamma-1| < 2.3e-5 -> only gamma_optical=1 passes | [CONSTRAINT] | rules out scalar (gamma=0) and acoustic (gamma=0.5) PDTP |
| 112.8 | LLR constraint: |beta-1| < 3e-4 -> beta=1 passes | [CONSTRAINT] | all prescriptions give beta=1 in isotropic gauge |
| 112.9 | n^2 = 1/(1-2u) = 1+2u+4u^2+... (geometric series) | [DERIVED, SymPy S1] | exact n^2 expansion; gamma=1 from 2u term; 2PN correction = 4u^2 |

Key result: optical metric g_ij=n^2 delta_ij gives gamma=1 (Cassini PASS). n=1/alpha is the PDTP refractive index -- the optical metric is PDTP-natural.
beta=1 from Schwarzschild isotropic coordinates (Part 73 GR recovery).
Tan corrections sub-leading (Delta_gamma_2PN ~ 4e-8 << Cassini 2.3e-5).

---

### Part 111 additions (T7: Hawking Temperature with n_PDTP):

**Source:** Part 111 (Phase 79, 2026-05-17), `simulations/solver/t7_hawking_n_pdtp.py`;
`docs/research/hawking_n_pdtp.md`. SymPy 5/5 PASS. Sudoku 12/12 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 111.1 | T_H = hbar c^3/(8 pi G M k_B) | [Part 24, ESTABLISHED] | confirmed unchanged in PDTP |
| 111.2 | alpha(r) = sqrt(1-r_S/r), r_S = 2GM/c^2 | [Part 98, ESTABLISHED] | PDTP Schwarzschild identification |
| 111.3 | kappa = (c^2/2)|d(alpha^2)/dr|_{r_S} = c^2/(2r_S) | [DERIVED, SymPy S1-S2] | surface gravity from lapse; d(alpha^2)/dr=r_S/r^2; finite at r_S despite alpha->0 |
| 111.4 | kappa = (c^2/2)|d(1/n^2)/dr|_{r_S} | [PDTP Original, SymPy S3] | surface gravity as gradient of n^{-2}; 1/n^2=alpha^2; same numerical result as 111.3 |
| 111.5 | T_H^PDTP = T_H^GR | [DERIVED] | n_PDTP does NOT modify T_H; kappa is unchanged |
| 111.6 | c_phase = c*alpha = c/n -> 0 at r_S | [Part 98, ESTABLISHED] | phase velocity slows; Hawking T does NOT depend on c_phase |
| 111.7 | c_group = c_s = c (always) | [Part 34, ESTABLISHED] | group velocity = c; acoustic kappa depends on c_group, not c_phase |
| 111.8 | Breathing mode: T_H unchanged; spectrum cut off at omega < omega_gap = sqrt(2g) | [DERIVED] | omega_gap ~ 2.2e-18 rad/s (cosmo); T_cutoff/T_H ~ 1e-22 for stellar BH -- negligible |
| 111.9 | Two-phase: G_eff=2G_bare (Part 61); G_N=G_eff -> T_H unchanged | [VERIFIED] | birefringence (T4): T_H(+)=T_H(x) -- same alpha(r) profile |

Key result: T_H^PDTP = T_H^GR (constructive negative). New PDTP Original: Eq 111.4.
Physical reason: n=1/alpha slows phase velocity; Hawking T set by group velocity c_s=c.
kappa = c^2/(2r_S) from three independent routes: lapse gradient, n^{-2} gradient, acoustic.

---

### Part 110 additions (T6: Leidenfrost + Tan Phase Transition):

**Source:** Part 110 (Phase 78, 2026-05-09), `simulations/solver/t6_leidenfrost_tan.py`;
`docs/research/leidenfrost_tan.md`. SymPy 6/6 PASS. Sudoku 12/12 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 110.1 | V(Delta) = -g cos(Delta) | [Part 99] | PDTP coupling potential; ground state Delta=0 |
| 110.2 | V'(Delta) = g sin(Delta); V''(Delta) = g cos(Delta) | [DERIVED] | first and second derivatives; V'' = phase stiffness |
| 110.3 | Delta=0: stable min (V''=+g); Delta=pi: unstable max (V''=-g) | [DERIVED, SymPy VERIFIED] | fixed points; stable gravity at Delta=0 |
| 110.4 | V''(pi/2) = 0 (phase stiffness vanishes at Leidenfrost point) | [DERIVED, SymPy VERIFIED] | critical soft-mode condition; condensate maximally soft |
| 110.5 | alpha = cos(Delta) ~ eps near pi/2; beta = 1 | [DERIVED, SymPy VERIFIED] | order parameter exponent; cos(pi/2-eps) = sin(eps) ~ eps |
| 110.6 | xi_phi = 1/sqrt(g cos(Delta)) ~ (g*eps)^{-1/2}; nu = 1/2 | [DERIVED, SymPy VERIFIED] | phase correlation length; diverges at critical point |
| 110.7 | tan(Delta) = sin(Delta)/alpha ~ 1/eps -> inf | [DERIVED, T2 connection] | loss tangent diverges; T2 tan=1 crossover is midpoint of this divergence |
| 110.8 | S ~ 1/V'' = 1/(g*alpha) ~ eps^{-1}; gamma = 1 | [DERIVED] | GW noise susceptibility; diverging phase noise near decoupling |
| 110.9 | Delta_V = V(pi/2) - V(0) = g | [DERIVED, SymPy VERIFIED] | energy per oscillator to reach critical point; matches Part 29 / Part 71 |
| 110.10 | (beta, nu, gamma) = (1, 1/2, 1): non-equilibrium crossover, laser-threshold universality | [PDTP Original] | NOT equilibrium Ising/XY; NO spontaneous symmetry breaking; driven system analogy |

Key results:
- Critical point V''(pi/2) = 0: condensate phase stiffness vanishes at Leidenfrost angle [Eq 110.4, DERIVED]
- (beta, nu, gamma) = (1, 1/2, 1): mean-field non-equilibrium exponents [Eq 110.10, PDTP Original]
- Laser-threshold universality, NOT Ising/XY equilibrium transition
- GW noise diverges as alpha^{-1} near decoupling [Eq 110.8, testable in principle]
- Energy to decouple: Delta_V = g per oscillator exactly [Eq 110.9, Part 29 consistent]

---

### Part 109 additions (T5: Multi-Layer Phase Stacks, air/water/oil model):

**Source:** Part 109 (Phase 77, 2026-05-09), `simulations/solver/t5_phase_stack.py`;
`docs/research/phase_stack.md`. SymPy 3/3 PASS. Sudoku 12/12 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 109.1 | Layer transfer matrix M_j = [[cos(d), -i sin(d)/p], [-i p sin(d), cos(d)]] | [TEXTBOOK, Born & Wolf S1.6] | 2x2 complex matrix per layer; d = delta_j (phase thickness) |
| 109.2 | delta_j = (2pi/lam) n_j d_j cos(theta_j) | [TEXTBOOK] | phase thickness; n_j = 1/alpha_j; lam = c/f |
| 109.3 | p_j = n_j cos(theta_j) (TE), n_j/cos(theta_j) (TM) | [TEXTBOOK] | optical admittance; determines TE vs TM response |
| 109.4 | r = (p0 B - C)/(p0 B + C), [B,C]^T = M.[1,p_out]^T | [TEXTBOOK, Born & Wolf S1.6] | total system reflection; N=0 recovers Fresnel exactly (S01 verified) |
| 109.5 | alpha->0 (n->inf) => R->1 | [DERIVED] | decoupled layer is perfect GW mirror; r -> -1; Meissner analogy (Part 36) |
| 109.6 | d_QW = lam*alpha/(4) = c*alpha/(4*f); alpha_AR = sqrt(alpha_in*alpha_out) | [DERIVED] | quarter-wave anti-reflection thickness; R=0 at ideal QW (SymPy S2 verified) |
| 109.7 | r_FP = (r01 + r12 exp(2i*delta))/(1 + r01*r12 exp(2i*delta)) | [TEXTBOOK, SymPy VERIFIED] | N=1 Fabry-Perot; identical to TMM (3 numeric pts, residual<1e-12) |
| 109.8 | f_gap = c*alpha_oil/(2*d_layer) | [PDTP Original] | photonic bandgap centre for periodic oil-water stack; observed within 2x in 5-period demo |
| 109.9 | n_j d_j = d_j/alpha_j << lam/4 => R ~ 0 | [DERIVED] | sub-wavelength criterion; determines when a layer has negligible reflection |
| 109.10 | alpha_crit = 4*xi/(sqrt(2)*lam_GW) = 4*lP/(sqrt(2)*lam_GW) | [PDTP Original] | Leidenfrost critical coupling; at LIGO (100Hz): alpha_crit = 1.52e-41; layer is R=0 for any physical alpha |

Key results:
- Decoupled layer (alpha=0): perfect gravitational mirror (R->1 DERIVED, Eq 109.5)
- Quarter-wave anti-reflection: d_QW = c*alpha/(4f), alpha_AR = sqrt(alpha_out) (DERIVED, Eq 109.6)
- Photonic bandgap: f_gap = c*alpha_oil/(2d) (PDTP Original, Eq 109.8)
- NEGATIVE: Leidenfrost layer (d~lP) has R~0 at LIGO; alpha_crit~1e-41 (Eq 109.10)
  Resonant GW shielding requires km-scale structures, not Planck-scale boundaries.

---

### Part 108 additions (T4: Gravitational Brewster Angle for GWs):

**Source:** Part 108 (Phase 76, 2026-05-09), `simulations/solver/t4_brewster_gw.py`;
`docs/research/brewster_gw.md`. SymPy 5/5 PASS. Sudoku 12/12 PASS.

| Eq # | Equation / result | Tag | Notes |
|------|-------------------|-----|-------|
| 108.1 | n = 1/alpha = 1/cos(Delta) | [ESTABLISHED, Part 98] | PDTP refractive index for GWs; from acoustic metric g_tt = -alpha^2 c^2 |
| 108.2 | n1 sin(theta_i) = n2 sin(theta_t) | [TEXTBOOK] | Snell's law applied to PDTP density boundary |
| 108.3 | r_+ = (n1 cos_i - n2 cos_t)/(n1 cos_i + n2 cos_t) | [TEXTBOOK Fresnel TE] | + polarization (TE-equivalent); t_+ = 2 n1 cos_i / denom_TE |
| 108.4 | r_x = (n2 cos_i - n1 cos_t)/(n2 cos_i + n1 cos_t) | [TEXTBOOK Fresnel TM] | x polarization (TM-equivalent); t_x = 2 n1 cos_i / denom_TM; note sign convention: r_x(0) = (n2-n1)/(n1+n2) |
| 108.5 | tan(theta_B) = n2/n1 = alpha1/alpha2 | [DERIVED, SymPy VERIFIED] | Brewster angle for x (TM) GW polarization; r_x = 0 at this angle; PDTP Original application |
| 108.6 | r_+ = 0 requires n1 = n2 (no TE Brewster angle) | [DERIVED] | + polarization always partially reflects; algebraic proof: n1^2(cos^2+sin^2) = n2^2 => n1=n2 |
| 108.7 | n_b(omega) = sqrt(1 - omega_gap^2/omega^2), omega_gap = sqrt(2 g_eff) | [DERIVED, Part 99] | breathing mode (massive scalar); n_b < 1 in dense regions (contrast to n_tensor > 1) |
| 108.8 | theta_c = arcsin(n_b2/n_b1) for n_b1 > n_b2 | [TEXTBOOK] | TIR angle for breathing mode; occurs vacuum->dense (opposite direction to tensor TIR) |
| 108.9 | R + T = 1 for TE and TM | [TEXTBOOK, SymPy VERIFIED, numerical VERIFIED] | energy conservation; max numerical error 3.3e-16 across 9 angles |
| 108.10 | delta_theta_B = theta_B_tensor - theta_B_breath = arctan(alpha1/alpha2) - arctan(n_b2/n_b1) | [PDTP Original] | mode splitting at density boundary; = 0 in GR (no breathing mode); = 12.4 deg hypothetically near omega_gap |

Numerical results:
- Galaxy cluster (phi/c^2 ~ 1e-5): theta_B = 45.0003 deg, deviation 5.0 urad = 1 arcsec
- Neutron star surface (r = 4 r_S, alpha = sqrt(0.75)): theta_B = 49.1 deg, deviation 4.1 deg
- Mode splitting near omega_gap (hypothetical): 12.4 deg

New prediction: At theta_B, the x (cross) GW polarization has R = 0 (zero reflection);
+ polarization always reflects. Reflected beam at theta_B is pure + polarization.
GR prediction: no such angle exists. Absent in any single-mode GW theory.

---

## Changelog
- 2026-12-29: Added Part 164 (T98, CLAUDE OPUS 5.5: phi_- roll in radians; beta = 0.28 deg needs
  C ~ 99; tomography ratio R ~ 0.58; 1e-70 rad placeholder incompatible with phi_- = dark energy).
- 2026-12-25: Added Part 163 (T93, CLAUDE OPUS 5.5: Weinberg-Witten applies to PDTP as written;
  composite-metric helicity-2 content only for massive pairs; escapes (i)-(iv); 83k(a) blocked
  except via a fundamental metric, 83k(b) reinforced). See `docs/research/weinberg_witten_pdtp.md`.
- 2026-12-25: Added Part 162 (T92, CLAUDE OPUS 5.5: external review's torque-term source
  verified -- Newton returns only with G and mass inserted; scalar charge turns on).
  See `docs/research/torque_source_83i.md`.
- 2026-11-30: Added Part 161 (T83g, CLAUDE OPUS 5.5: PPN gamma = 1 is ASSUMED, not
  derived -- Part 3 route gives gamma = -1 (sign slip, circular 2.11); Part 73 imports the
  river profile (not a solution of lap phi = 0); Part 112 picks the optical prescription.
  Light bending is a Goal-1 gap; alternatives in TODO_04 83k). See
  `docs/research/ppn_provenance_audit.md`.
- 2026-11-07: Added Part 160 (T83f, CLAUDE OPUS 5.5: "8 gluons" -> 8 spin-0
  adjoint modes; "Wilson loop action" -> Wilson trace form, site coupling, global
  symmetry; kappa_GL = sqrt(2) / Type II WITHDRAWN (neutral condensate; Part 36 Eq 5.3
  dimensionally inconsistent); confinement = lattice gauge result; ALT E gauge SU(3)).
  See `docs/research/su3_wording_audit.md`.
- 2026-11-07: Added Part 159 (TODO_05 T84, CLAUDE OPUS 5.5: primordial magnetic
  fields from PDTP: NO-GO; only axion-type phi E.B is shift-symmetric; N = theta_CB =
  alpha Delta_phi/(4 pi); KZ gives 0.004). See `docs/research/pmf_pdtp_scoping.md`.
- 2026-10-17: Added Part 158 (T83e, CLAUDE OPUS 5.5: Part 37 SU(3) Lagrangian has target
  SU(3) (pi_1 = 0) because Re Tr(Psi^dag U) breaks the Z_3 center -> no protected Z_3
  vortices; Eq 150.2-150.3 (1/9) withdrawn, conditional value 2/9; three Z_3 units fuse
  to 0 mod 3; alternatives B/C/D kept open). See `docs/research/su3_z3_target_audit.md`.
- 2026-09-28: Added Part 157 (T83j, CLAUDE OPUS 5.5: phi_- mass m^2 = g*Phi, was 2g*Phi;
  Part 119 observables unchanged, g_dyn doubles; lambda_4 prefactor halves; Eq 113.7b
  withdrawn). See `docs/research/phi_minus_mass_correction.md`.
- 2026-09-28: Added Part 156 (T83d, CLAUDE OPUS 5.5: G_eff = 2 G_bare confirmed
  at equal g via coupling/stiffness; link to the Newton's-3rd-law factor withdrawn
  (basis convention); G_eff(phi_-) = 2 sin^2 phi_-). See `docs/research/geff_factor_audit.md`.
- 2026-09-28: Added Part 155 (T83c, CLAUDE OPUS 5.5: biharmonic corrected to
  nabla^4 phi_+ - g^2 phi_+ = -g^2 psi; Green's function has no 1/r term;
  Eq 2e, 21g, 86.13, 94.8 updated). See `docs/research/biharmonic_rederivation.md`.
- 2026-09-28: Added Part 154 (T83b, CLAUDE OPUS 5.5: Jeans eigenvalue
  corrected +/- 2 sqrt(2) g -> +/- sqrt(3) g in Eq 2f and Eq 6b; root cause
  = forces used as accelerations for inertia-2 fields phi_+/phi_-). See
  `docs/research/jeans_eigenvalue_correction.md`.
- 2026-09-28: Added Part 153 (T83a, CLAUDE OPUS 5.5: Newtonian source
  audit). Part 63 S4 "Poisson -> 1/r" step shown invalid (screened
  equation); 1/r shape re-derived from the g = 0 exterior; source
  strength shown to vanish for locked/confined matter (Eqs 153.10,
  153.12-153.14). 9/14 Sudoku. See `docs/research/newtonian_source_audit.md`.
- 2026-09-27: Added Part 152 (T71: CKN "factor 12" formula discrepancy
  audit, Part 54). Two cited rho_CKN formulas (`hbar*c/(l_P^2*L_H^2)`
  vs `c^2/(G*L_H^2)`) traced, via an independent `sympy.physics.units`
  dimensional check, to being genuinely different physical quantities
  -- ENERGY density vs MASS density respectively, differing by exactly
  a factor of c^2 (confirmed both dimensionally and algebraically,
  residual 0 both ways). The code (`cosmo_constant.py`,
  `cosmo_constant_a3.py`, `cosmo_constant_v2.py`) and this file's own
  prior citation were already correct throughout; the bug was isolated
  to `cosmological_constant_fcc.md`'s own prose (Eq 54.1), which chained
  the two forms together with "~" as if interchangeable, omitting the
  energy-to-mass conversion. Fixed there, with the missing step made
  explicit rather than silently patched. "Factor 12" survives, refined
  from an unrefined "~12" citation to precisely 12.2354, cross-checked
  two independent ways to 1 part in 10^16. Closes TODO_04.md T71. See
  `docs/research/ckn_factor12_audit.md`.
- 2026-09-27: Added Part 151 (T78: De Broglie double-solution pilot-wave
  comparison, Darrow & Bush 2024, *Symmetry* 16, 149 -- real,
  peer-reviewed, read directly in full, not from the notes file's AI
  summary). No new equation table -- pure structural comparison, per
  this item's own scope. Confirmed a real shared feature (both reject
  one-way Bohmian coupling for genuine two-way particle-field
  backreaction) and found two honest gaps: PDTP currently IMPORTS the
  matter-wave oscillation as a prerequisite (`mathematical_formalization.md`
  Sec 1.5) rather than deriving it dynamically the way D&B's coupling
  does; and PDTP's matter sector has not been shown to stay correctly
  on-shell under a full relativistic treatment the way D&B's mass-
  modifying coupling does by construction. Also distinguished the two
  couplings' functional forms precisely (D&B: linear-in-field, constant
  source strength, Yukawa-like; PDTP: periodic in the phase difference,
  self-quenching at lock, Josephson-like) so they are not conflated
  despite both being genuinely two-way. Closes TODO_04.md T78. See
  `docs/research/de_broglie_pilot_wave_comparison.md`.
- 2026-09-26: Added Part 150 (T65: backfill `mathematical_formalization.md`
  with the SU(3) extension (Part 37) and two-phase Lagrangian (Part 61)
  structural sections, at the same step-by-step narrative depth as that
  document's existing single-phase sections). No new equation TABLE here
  -- this is a documentation-compilation task reusing already-registered
  equations (this file's own SS1b/1c, 2d/2e, 6b/6c entries), not new
  physics; equations 150.1-150.19 are the new companion document's own
  internal numbering for its step-by-step presentation, not a duplicate
  registry. Per the user's new standing rule (large additions get a
  companion file, not inline bloat of an existing doc), the new material
  lives in `docs/research/mathematical_formalization_extensions.md`, with
  `mathematical_formalization.md` itself updated with a real pointer (a
  "Companion documents" note + TOC entry, mirroring `Methodology.md`'s
  own companion-doc pattern) rather than left untouched. Scoped to Parts
  37/61-63 only, per the item's own filing -- Parts 75-76 (SU(3) emergent
  metric) and later derivative work (DM winding, Lambda-locking, Koide-
  Z3/tan, T80, T23) cross-referenced, not re-derived. Closes TODO_04.md T65.
- 2026-09-16: Added Part 149 (T79 Phase 2: does PDTP change or add to
  the combined GR+SM "theory of everything" equation from Part 148?).
  Audited all 6 labeled terms; classified each as (a) genuine derivable
  addition, (b) provenance/interpretive note only, or (c) no addition.
  Five terms are (c) or (b) -- gravity gets a Sakharov-induced-gravity
  provenance note (Part 114's Trace Theorem) but no equation change;
  gauge fields were already closed negative two days prior (T80/Part 147);
  matter/Dirac is a genuine gap (Part 40's Wilson fermions re-confirmed
  as borrowed lattice-QCD scaffold, not PDTP's own field); Higgs gets an
  explicit caveat that phi_- ("reversed Higgs", Part 62) is a gravity-
  sector mode tied to the Newtonian potential, NOT a competing claim
  about the equation's actual electroweak Higgs field, despite the name;
  quantum mechanics gets no addition, with Part 66's quantum-metric
  identification and T23/Part 104's shelved sin^2 Hilbert term cited
  precisely rather than overclaimed. ONE genuine addition found: Part
  53's already-derived Koide relation (Q=2/3 for charged leptons, from
  SU(3)'s Z_3 center) translates exactly, via a proven scale-invariance
  [Eq 149.1], into a constraint on the master equation's own V_ij matrix
  [Eq 149.2] -- reducing the charged-lepton Yukawa sector's free
  parameters from 3 to 2. Explicitly NOT extended to quarks (Part 122's
  own negative result re-confirmed: the SU(3) 60-degree angle predicts
  delta=sqrt(6) for the analogous quark quantity, not the observed
  delta_up~sqrt(3) coincidence, which has no identified PDTP origin).
  9/9 Sudoku PASS after RECHECK caught and fixed a real bug (comparing
  SymPy symbols built with different assumption sets, which are not
  equal even when same-named) -- documented in the script, not hidden.
  Closes TODO_04.md T79 (both phases). See
  `docs/research/theory_of_everything_pdtp_audit.md`.
- 2026-09-14: Added Part 148 (T79 Phase 1: "Theory of Everything" master
  equation term-by-term explainer -- pure exposition, no PDTP comparison,
  no new equations, per user request to review the equation itself
  before any PDTP audit). Corrected the commonly-dropped Wilsonian
  cutoff subscript (Int_{k<Lambda}) back into the transcription; every
  term (path integral measure, Einstein-Hilbert R, Yang-Mills F^2, Dirac
  kinetic term, Yukawa coupling incl. why a bare SM fermion mass term is
  gauge-forbidden, Higgs kinetic+potential) explained with a verified
  Wikipedia citation each (16 new sources logged in glossary_sources.md
  #319-334; noted that file had gone unmaintained since Part 116). See
  `docs/research/theory_of_everything_master_equation.md`. T79 Phase 2
  (the actual PDTP audit) awaits user review of this document first.
- 2026-09-14: Added Part 147 (T80: electromagnetism-from-geometry gauging
  attempt -- testing whether demanding LOCAL invariance of PDTP's own
  coupling forces a connection field A into existence, the way local
  U(1) phase invariance forces QED's A_mu). First corrected T80's own
  filed wording: "psi alone shifts" is NOT a symmetry [Eq 147.1] -- the
  real (and only) global symmetry is the COMBINED shift of phi and psi
  together. Gauging THAT symmetry works exactly: a real field A is
  forced into existence with the correct transformation law, and the
  full Lagrangian is exactly locally invariant [Eq 147.2-147.3] -- Key
  Question 1 (corrected) answered YES. But minimal coupling alone gives
  A no kinetic term [Eq 147.5]; solving out its resulting non-dynamical
  constraint reproduces PDTP's ORIGINAL ungauged theta equation of
  motion exactly, via two independent routes [Eq 147.6] -- minimal
  coupling is physically vacuous for PDTP, a precise quantitative answer
  to Key Question 2. A postulated Maxwell kinetic term is well-formed if
  added [Eq 147.7, VERIFIED] but not forced by anything in PDTP's own
  structure; the Kaluza-Klein reading does not escape this either
  (Section 3.9). Generalizes cleanly to N=2 matter phases [Eq 147.8] and
  is compatible with the two-phase Lagrangian. 13/13 Sudoku PASS, no
  bugs found. Sharpens T79 Item 2 and polarization_analogy.md Section
  3.5's open item -- see `docs/research/em_from_geometry_gauging.md`.
- 2026-09-14: Added Part 146 (T81: kinematic phase-coherence decomposition
  of PDTP's own coupling -- direct follow-up from T77, testing whether
  Timeflow Gravity's verified MOND mechanism transplants onto PDTP's
  existing alpha=cos(psi-phi) coupling with no new postulate). CONSTRUCTIVE
  PARTIAL: derived an exact circular-statistics analog of TFG's cos(theta)
  [Eq 146.1-146.2, von Mises mean resultant length R(kappa)], substituted
  into PDTP's own weak-field reduction to get a genuine new result
  [Eq 146.3, G_eff=G*R(kappa)] -- but SymPy-verified that a constant-
  coefficient rescaling of Poisson's equation always gives an inverse-
  square force law and CANNOT reproduce MOND [Eq 146.4, NEGATIVE], because
  it lacks the acceleration self-reference (mu depending on a=|grad(Phi)|)
  that makes TFG's own mechanism work. 10/10 Sudoku PASS after RECHECK
  caught and fixed two real bugs (Bessel-function overflow at large
  kappa; an N-vs-coherence conflation in the first G_eff attempt) --
  both documented, not hidden. A structural caveat (PDTP's psi is a
  phase VALUE, not TFG's phase GRADIENT) flagged as open.
- 2026-09-14: Added Part 145 (T77: Timeflow Gravity comparison, Trofimov
  2026, Class. Quantum Grav. 43 135020 -- real, peer-reviewed; full text
  read directly, not just an earlier WebSearch abstract-level summary).
  Every TFG equation used as a comparison point independently SymPy-
  re-derived first [Eq 145.1-145.2], not accepted on the paper's
  authority alone -- all confirmed, residual 0. MIXED verdict: (1)
  convergent validation -- shared U(1) phase field, shared Jacobson
  entropic-gravity anchor (via different technical routes), shared
  Newtonian-limit-recovery bootstrapping methodology; (2) a GENUINE GAP
  [Eq 145.3-145.4] -- TFG's verified MOND-limit derivation lands exactly
  on Milgrom's function where PDTP's own biharmonic MOND attempt
  (dark_matter_energy.md Sec 2.5) is an already-documented, twice-
  confirmed ~54-orders-of-magnitude failure (corrects a stale "20 orders"
  figure caught during this comparison, `dark_matter_energy.md` updated
  2026-09-14; corroborating T74/Part 142, ~50 orders short by the same
  comparison);
  TFG's w0=-0.844 sits 0.12sigma from DESI vs PDTP's own canonical
  Prediction 5 (w0~=-0.92, ~1.5sigma away); (3) real structural
  differences -- TFG has ONE field (order/chaos decomposition of itself,
  no separate matter field), NO Lagrangian yet (authors' own stated
  future work), and a NEW global entropy-conservation postulate PDTP
  lacks -- NOT "PDTP in different words." Bullet Cluster explanations
  complementary, not competing (spatial offset vs self-interaction
  bound).
- 2026-09-10: Part 144 (T76: topological dark-matter candidate,
  ring-on-chain linking [SPECULATIVE, user-original idea]) -- structural/
  physical-mechanism analysis, NO new PDTP Original equations (same
  reason as Part 143: no numeric claim to SymPy-verify). NEGATIVE: the
  "linking is free" mechanical intuition relies on idealized, infinitely
  thin, non-interacting curves; real (and PDTP-modeled) vortices have
  finite cores and real energy, so they can RECONNECT -- cited directly
  against Kleckner & Irvine (2013, Nature Physics 9, 253, "Creation and
  dynamics of knotted vortices") plus quantum-turbulence numerics: linked
  vortex configurations actively self-unlink via reconnection cascades,
  releasing energy rather than storing it "for free." Forming the linked
  state costs MORE than Part 116/T43's simplest n=1 vortex and is LESS
  stable -- not a restatement of T43 (this item's own pre-registered
  hypothesis when filed), fails for its own, more decisive reason.
  Rubik's-cube/Cayley-graph idea correctly left unexplored (conditional
  trigger not met). Productive side effect: flags vortex reconnection as
  a real caution T30 (Hopf-link decoherence protection, still PENDING)
  needs to address before assuming "vastly longer" coherence lifetimes.
  See docs/research/ring_on_chain_topology.md.
- 2026-09-10: Part 143 (T75: TeVeS structural comparison [scoping]) --
  literature/structural comparison only, NO new PDTP Original equations
  (matches this item's own "Low effort, not new math" scope; no table
  entry added here for that reason). TeVeS's vector field (Bekenstein
  2004) fixes lensing (disformal transformation) and enhances structure
  growth (Lorentz-breaking preferred frame) -- jobs PDTP's all-scalar
  content structurally cannot do, a 3rd independent confirmation
  alongside T70 and polarization_analogy.md. PDTP's own MOND-analogue
  (Prediction 9, dark_matter_energy.md Sec 2.5) already fails by ~54 OoM
  (corrected 2026-09-14 by T77 from a stale "20 OoM" figure), now
  corroborated by T74's independent re-derivation of the same
  Planck-scale screening length via a different route. TeVeS's post-
  GW170817 status corrected from this item's own filing text --
  "generalized" variants are not a clean survival (arXiv:1801.03382),
  making PDTP's parameter-free tensor-sector pass (T74) structurally
  stronger than TeVeS's position ever was. See
  docs/research/teves_structural_comparison.md.
- 2026-09-10: Added Part 142 (T74: GW170817 constraint on PDTP's GW
  structure, arXiv:1710.06168 -- real 2018 paper). Two structurally
  distinct PDTP modes tested separately: tensor sector (phi_+/SU(3), the
  actual LIGO signal) [Eq 142.1-142.4] has c_s=c EXACT (a pre-existing
  PPN-gamma=1 design requirement) -- trivially inside the GW170817 speed
  bound (4.13e-16, computed here from the paper's own source numbers, not
  quoted from memory). Scalar/breathing sector (phi_-) [Eq 142.5-142.10]
  is NOT what GW170817's timing measures at all -- shown EVANESCENT at
  LIGO-band frequencies for every physically realized gravitational
  potential (77 orders of margin vs. the Sachs-Wolfe large-scale-structure
  potential scale) -- no possible phi_- signal existed to constrain.
  PASS (tensor) + CONSTRUCTIVE NEGATIVE (scalar); 11/12 Sudoku. Byproduct:
  found and fixed a ~22-orders-of-magnitude numerical erratum in
  two_phase_rederivation.md (Part 63) Section S7 (unrelated to but same
  genre as T68's bug) -- its stated "g_coupling ~ G*m_P^2/hbar" reduces
  identically to c, not a frequency at all (SymPy-confirmed); no verdict
  changes.
- 2026-09-10: Added Part 141 (T73: glueball mass test vs X(2370), BESIII
  arXiv:2607.20366 -- real hep-ex measurement, mass 2376.3+-8.7 MeV, width
  83+-17 MeV, J^PC=0-+, flavor-singlet. Two independent PDTP mechanisms
  tested with no new free parameters: Mechanism A (closed flux-tube loop,
  Parts 36-37's own sigma/xi_QCD) [Eq 141.1-141.3] brackets X(2370) at
  minimal radius and stays within a factor of 5 across R=1-3*xi_QCD;
  Mechanism B (Part 114's chi^a contact vertex reapplied at the QCD
  condensate layer) [Eq 141.4-141.6] is 4.7x too weak, E_break_QCD=507
  MeV -- clean negative. Neither mechanism can account for the measured
  J^PC=0-+ [Eq 141.7, NEGATIVE] -- chi^a are NLSM scalars (T70/Part 140),
  no vector-gluon content to build it from. CONSTRUCTIVE (mass scale) +
  NEGATIVE (quantum numbers); 10/12 Sudoku; framed per user correction as
  a pure math/QCD-structure validation, explicitly NOT a dark-matter
  claim.
- 2026-09-06: Added Part 140 (T70: external AI (qwen3.7) suggested closing
  Part 83's N_eff = 6*pi gap with a spin-weighted Seeley-DeWitt formula,
  N_eff = N_v + (11/2)*N_f + (1/6)*N_s [Eq 140.1]. Killed on two independent
  grounds: (1) the formula could not be attributed to any source after 2
  targeted literature searches; (2) decisive regardless -- re-read every
  version of PDTP's own Lagrangian (U(1), SU(3), two-phase) and confirmed
  N_v = 0, N_f = 0 identically [Eq 140.2]: PDTP's "8 gluons"/"quarks" are
  nonlinear-sigma-model scalar fields (Tr[(dU-dag)(dU)] kinetic term, no
  gauge connection, no field-strength tensor), independently confirmed by
  Part 114's own "8 real massless scalars" classification and its exact
  match to Weinberg's (scalar/pseudoscalar) pion vertex. Part 40's Wilson
  fermions are a borrowed lattice-QCD numerical scaffold, not a redefinition
  of PDTP's own matter field. Computed anyway for completeness: neither the
  QCD-analogy reading (G_ind/G = 0.13-0.18) nor the structurally-honest
  scalar-only reading (G_ind/G = 3.3-14.1) improves on Part 83's existing
  [0.554, 2.356] range. Part 83's gap characterization is UNCHANGED. 10/10
  Sudoku. See `neff_seeley_dewitt_applicability.md`.
- 2026-09-02: Added Part 138 (T69: two unit-conversion erratums found
  during T69's routine consistency audit of dark_matter_energy.md. (1)
  1 cm^2/g = 1e-1 m^2/kg exactly (SymPy-verified), NOT 1e-4 m^2/kg as coded
  since Part 89/96/118 [Eq 138.1] -- a 1000x error baked into the actual
  Python constant (BULLET_BOUND_M2KG), not just prose. Corrected Bullet
  margin for Part 118's DM self-interaction result: 47.3 orders, was
  misstated 44.3 orders everywhere it was cited (Eq 118.3, TODO_04.md T45,
  dark_matter_energy.md, condensate_layer_optics.md, dm_winding_selection.md,
  notes_mcond_lambda.md -- all updated). (2) KM3-230213A E/m_W = 2.7e6, NOT
  2737 as stated in condensate_layer_optics.py's energy-ladder table [Eq
  138.2] -- a separate 1000x PeV-to-GeV conversion error, also affecting
  the Glashow-resonance and previous-record rows in the same table. No
  PASS/FAIL verdict anywhere changes for either finding; PDTP's own
  predicted values were always correct and unaffected -- only the
  comparison constants were wrong. All three affected scripts fixed and
  rerun, all Sudoku suites still 100% PASS.)
- 2026-08-30: Added Part 137 (T28+T40: magic numbers vs Z_3 topology.
  Tested whether nuclear magic numbers 2,8,20,28,50,82,126(,184) derive
  from PDTP closed Z_3 vortex-network counting, resolving T28 and T40
  together since both test the identical hypothesis. Three candidate
  counting sequences (3D harmonic oscillator, cuboctahedral/FCC shells --
  Part 54's own lattice type, tetrahedral numbers) tested against the real
  sequence: 3/7, 0/7, 1/7 matches respectively, none reproducing beyond
  the first 2-3 terms already explained by the standard pre-spin-orbit
  shell model (Mayer 1949; Haxel/Jensen/Suess 1949) [Eq 137.1, NEGATIVE].
  Consecutive differences fail divisibility by 3 from the 3rd gap onward
  [Eq 137.2, NEGATIVE] -- direct answer to T28 KQ3. Energy-scale check:
  PDTP's established E_Y=2.74 GeV / E_H=17.2 GeV vortex-baryon energies
  (Part 37/106) overshoot the nuclear shell-gap target by 1800-11000x
  [Eq 137-O1], with no suppression mechanism derived anywhere in the
  framework. Closes T28 fully; resolves T40's conceptual Key Questions
  1/2/4 -- T40's implementation steps 4-8 explicitly NOT executed, no
  surviving formula to wire into t37_isotope_stability.py. T37's own gap
  (~9-15 MeV to Lazar's stable-Z=115 claim) remains open and unaddressed
  by this result -- standard shell-correction theory is the unexamined
  path forward, not PDTP topology.)
- 2026-08-30: Added Part 136 (T66: rotation-field gate check. Tested
  whether promoting phi(x) to R(x) in SO(2), as literally proposed by an
  external note, adds new structure. Found NO -- dim(SO(2))=1 [Eq 136.2,
  re-derived from the antisymmetry constraint, not quoted], exactly the
  same DOF as the scalar phi(x) it replaces. Since the note's own
  construction sets theta(x):=phi(x), the map is a SymPy-verified
  information-free bijection [Eq 136-O1]: the Lagrangian is symbolically
  IDENTICAL after substitution, so every downstream single-phase result
  carries over unchanged. R(x) sits at U(1)'s 1-DOF level, strictly below
  Part 84's 8-DOF SU(3) tetrad -- not a re-derivation, not incompatible,
  just weaker by construction [Eq 136-O2]. Cosserat theory's independence
  requirement is violated by construction [Eq 136-O3, informative
  contradiction] -- explains, from the opposite direction, why T27's
  independent "Cosserat Charge" code also failed to implement real
  Cosserat theory. 11/12 Sudoku PASS. Closes T66 as filed; a genuinely
  independent SO(3)/decoupled-field extension is flagged but NOT adopted.)
- 2026-08-30: Added Part 135 (T26: Bob Lazar truth table / decoupling
  phenomenology. "Gravity amplification" (Lazar claim C3) has no mechanism
  in the single-phase Lagrangian -- alpha=cos(psi-phi) is bounded to <=1
  [Eq 135.1, NEGATIVE, elementary]; closest fit is gradient-steering +
  decoupling, matching Lazar's own "not propulsion, geometry" description.
  "Three emitters" (claim C4) has an EXACT structural match to Part 71's
  Z3 three-source cancellation, re-verified numerically across 12 phi
  values [Eq 135.2, DERIVED] -- flagged as topological coincidence, not
  evidence. Energy budget (Key Q3) NEGATIVE, decisively: E_layer = 9.04e76 J
  for 1 kg boundary-layer decoupling [Eq 135-O1, first explicit numeric
  evaluation of Part 71's own formula chain] -- ~7 orders of magnitude
  beyond the observable universe's total mass-energy. Frequency gap
  re-derived independently, f_gap=2.95e42 Hz, ratio to current tech
  2.95e27 [Eq 135-O2], confirming Phase 7's rounded figure. Element 115
  gap (29 OoM / 9-15 MeV, Part 107) cited, not re-derived, remains open
  under T28/T40. Closes T26 as scoped, Low priority; payoff is T35
  (Hawking analog test) and Goal 1's falsifiable predictions, both
  independent of Lazar entirely, per the doc's own Key Question 6.)
- 2026-08-30: Added Part 134 (T25: string theory/PDTP structural comparison.
  Graviton and landscape comparisons are structurally analogous only, not
  mechanistically transferable. Regge slope relation checked quantitatively
  against PDTP's own sigma_SU(3)=0.173 GeV^2 [Eq 134.1] -- CANNOT constrain
  m_cond=m_Planck because sigma_SU(3)/alpha' belong entirely to the separate
  QCD condensate layer (m_cond_QCD=367 MeV, Part 37), with no established
  bridge to the gravity layer anywhere in the framework [Eq 134-O1, NEGATIVE,
  structural not numerical]. T/S-duality vs phi_+/phi_- also NEGATIVE --
  superficial resemblance only [Eq 134-O2]. No new equation_reference gap;
  closes T25 as scoped, Low priority, no follow-on proposed.)
- 2026-08-09: Added Part 133 (T20: what physically IS L_4's Goldstone mode?
  Extended T19's exact conservation law to the field identity chi=(phi1+phi2+phi3+psi)/2
  [Eq 133.1], with dV/dchi=0 proven non-perturbatively (all orders, not just linearized)
  [Eq 133.2]. NOT the graviton (spin-0 vs spin-2, representation theory) [Eq 133-O1].
  NOT Part 61's phi_- (different field content -- 4 fields across 3 layers+matter vs 2
  fields within C1 -- though the SAME underlying mechanism, a cos-difference Lagrangian's
  automatic center-of-mass zero mode, recurs at both levels) [Eq 133-O2]. Higgs mechanism
  not applicable to L_4 as written (no gauge field) [Eq 133-O3]. 11/11 Sudoku.)
- 2026-08-09: Added Part 132 (T19: first SymPy verification of L_4, self-flagged
  since 2026-04-06 as "not yet SymPy verified." Found and corrected a genuine sign
  error in FE1-FE3 [Eq 132.1] (FE4 and the mass matrix were already correct,
  validating the derivation method); found the doc's real "conservation law" is
  the stronger, previously-unstated FE1+FE2+FE3+FE4=0 [Eq 132.2]; identified the
  mass matrix as a weighted graph Laplacian, proving the Goldstone/positivity
  claims in general [Eq 132.3]; found and corrected a second, independent error
  -- the original full-3x3 eigenvalues failed a basic trace sanity check by 10
  orders of magnitude [Eq 132.4]. Re-examined the product coupling rule behind
  the headline b-quark "4% match": the doc's own cited analogy actually supports
  a geometric mean, not the product rule adopted, and using the geometric mean
  instead gives a much worse match -- downgrades the match from "finding" to
  "open question, reverse-engineering suspected" [Eq 132-O1, NEGATIVE]. Doc
  status upgraded to PARTIALLY VERIFIED. 15/18 Sudoku, 3 expected fails.)
- 2026-08-09: Added Part 131 (T18: does Delta_- have a pi/4 crossover analogous to
  T17's Delta_+? Re-deriving Part 61's own product potential directly shows phi_-'s
  TRUE minimum is at pi/2 for any Delta_+>0 [Eq 131.3], independently reproducing
  Part 119's cosmological result via a simpler static argument; corrects Part 62's
  V''(0) mass formula, which evaluated curvature at phi_-=0, not even a stationary
  point once Delta_+>0 [Eq 131.4]. Delta_-=pi/4 has NO crossover -- structurally a
  different kind of variable from Delta_+ [Eq 131-O1, NEGATIVE]. While scoping the
  NS mode-frequency sub-question, found Part 62's g=omega_gap uses the same units
  shortcut T51/Part128 already flagged elsewhere; two candidate fixes differ by
  ~60 orders of magnitude, reported OPEN rather than guessed at, filed as new
  TODO_05 T68 [Eq 131-O2]. 13/13 Sudoku.)
- 2026-08-09: Added Part 130 (T17: n=sqrt(2)/photon-sphere signature near compact
  objects. Corrects TODO_04 T17's own algebra error -- Delta_+=pi/4 is at r=2*r_S,
  not 0.293*r_S "inside the horizon" [Eq 130.1]. General GR fact: turning-point
  b(r0)=r0/sqrt(A(r0)) is B(r)-independent [Eq 130.2-130.3], so PDTP's scalar
  n_PDTP(r)*r is algebraically IDENTICAL to the true GR formula [Eq 130.4] --
  photon sphere (1.5 r_S) and EHT shadow radius (b_crit=3*sqrt(3)GM/c^2) match GR
  EXACTLY even in the unmodified scalar theory [Eq 130.6-130.7], while the
  already-known weak-field factor-of-2 (Part 98) is independently re-derived via
  orbit-equation perturbation theory [Eq 130.8-130.10]. Verdict: no new EHT
  signature at n=sqrt(2) itself [Eq 130-O1, NEGATIVE], but the shadow-size result
  is a genuine new positive finding. 16/16 Sudoku.)
- 2026-08-09: T14 audit (tan investigation, TODO_04.md) found Parts 121 (T10, SU(3)
  group manifold tan) and 122 (T11, Koide angle and tan) were missing from this file
  entirely -- added both (Eqs 121.1-121.6, 122.1-122.5). Note: Parts 119 (T46, Lambda
  locking fossil) and 120 (T47, m_cond scanner) are ALSO missing but are outside T14's
  scope (TODO_05/Lambda thread, not the T1-T14 tan series) -- flagged for a future pass,
  not fixed here.
- 2026-08-09: Added Part 129 (T12: does n_PDTP modify the Sakharov N_eff factor?
  NEGATIVE -- n_PDTP is M-sourced (Part 98) and identically 1 at M=0 [Eq 129.1];
  the Sakharov cutoff has no M dependence [Eq 129.2]; N_eff gap (Part 83) is
  UNCHANGED, structurally distinct from T7/Part 111's negative result [Eq 129.3];
  12/12 Sudoku)
- 2026-08-05: Added Part 128 (T51: dimensional audit of Lambda = g*phi_minus_vac^2;
  field eq forces [g]=1/s^2, one power more than omega_gap's [T]^-1 -- resolves the
  emergent_c.md Result 7 units flag [Eq 128.1]; dimensionally-complete formula
  Lambda = g_Lambda*phi_minus_vac^2/c^2, g_Lambda=3*Omega_Lambda*omega_gap^2, matches
  Lambda_obs to 1.000000 [Eq 128.2, DERIVED]; g_Lambda != g_dyn by 122 orders of
  magnitude -- two quantities were sharing the bare symbol "g" [Eq 128.3, NEGATIVE-
  BUT-USEFUL]; O4 in lambda_locking_fossil.md RESOLVED; 12/12 Sudoku)
- 2026-07-08: Added Part 127 (T60 Task 2: horizon CP-degeneracy of phi_- EXACTLY reproduces Part 86's ASSUMED s_cell=ln(2) [Eq 127.4, DERIVED]; two branches of cos(D+)=0 at horizon source CP-conjugate, exactly degenerate phi_- vacua at +-pi/2 [Eqs 127.0-127.3]; mass m^2=2g branch-independent, consistent with Part 113; a_0 still open; 12/12 Sudoku)
- 2026-07-08: Added Part 126 (T60 Task 3: relative-entropy prerequisite check; S_rel = 1-alpha is NOT the same object as Part 86's S_PDTP, cannot derive area law without the same postulate Part 86 already made Eq 126.3; third a_0=2*l_P candidate Eq 126.4 widens rather than tightens the existing O(1) cluster; RECOMMENDATION: T60 Tasks 1/4 not pursued as literally proposed, Task 2 (phi_- dynamics) remains open; 9/10 Sudoku, 1 honest recorded miss)
- 2026-07-07: Added Part 125 (B4: quantitative CP violation at TRUE vacuum phi_-=pi/2; delta=eps/g preserved Eq 125.1; CORRECTION — CP-conjugate vacua EXACTLY degenerate Eq 125.3, Sakharov cond.2 is rate-based Eq 125.4 not energy-based (corrects Part 85 Eq 85.9); eps/g band [1.1e-8,6.1e-6] Eq 125.7; strong-CP relaxation Eq 125.5; two-phase psi/phi_+ sector EXACTLY unchanged Eq 125.6; 14/14 Sudoku; B4 upgraded PARTIALLY -> LARGELY RESOLVED)
- 2026-07-07: Added Part 124 (T55: Dvali-Gomez attractor; energy barrier Eq 124.1 + entropy minimum Eq 124.2 both NEGATIVE for extremum routes; stability-boundary/evaporation-endpoint attractor Eq 124.3; E_final = m_P c^2 exact Eq 124.4; m_cond <= m_P O(1) DERIVED, equality OPEN 124-O1; 12/12 Sudoku)
- 2026-07-07: Added Part 123 (T50: Lambda causal-sync check; C = 3*Omega_Lambda = 2.054 closed-form coefficient [Eq 123.1, SymPy residual 0]; 2.7% from derived Part 61 factor 2; z_lock = 0.028 if C = 2 [Eq 123.2]; 11/11 Sudoku)
- 2026-06-11: Added Part 118 (T45 cleanup: Eq 89.17 erratum — sigma/m = 4 pi G^2 m_DM/v^4 = 5.2e-49 m^2/kg replaces dimensionally inconsistent G/c^4 form; Bullet margin 44.3 orders, verdicts unchanged; check_urls.py path + Unicode fixes; 7/7 Sudoku)
- 2026-06-11: Added Part 117 (T44: positive phi_-^4 quartic; tree -g/12 + zero-point channels NEGATIVE (confirm 88.13); induced channel lambda_4 = 2g^2 sin^2(beta)/(3 kbar^2) > 0 PDTP Original DERIVED; self-switching at beta=0 VERIFIED — transient EDE, w=-1 today automatic; beta(z) amplitude OPEN; 10/10 Sudoku)
- 2026-06-11: Added Part 116 (T43: DM winding selection; E(n)~n^2 ln(R/r_c) SymPy DERIVED; splitting instability n>=2 DERIVED; KZ MC P(|n|>=2)/P(|n|=1)=0.038; n=1 -> m_DM = m_P PDTP Original; KZ relic abundance NEGATIVE 50 OoM; kill test = CMB tensor modes; 12/12 Sudoku)
- 2026-06-10: Added Part 115 (T42: extremal condensate closure; 77.25 CLOSED — m_P exceeds literal bound by sqrt(2) DERIVED; bridge makes BH bound identically marginal for any m_cond DERIVED; alpha_gr=1 — bridge = Dvali-Gomez criticality PDTP Original; scale-invariance no-go theorem DERIVED NEGATIVE — A1 CLOSED-INTERNAL, kappa provably external input; 12/12 Sudoku)
- 2026-06-10: Added Part 114 (T41: O(eps^4) nonlinear vertex; exact g^(4)=-(eps^4/24)ff chi dchi chi dchi DERIVED upgrading 76g.1; trace theorem L_tree=K eta:g DERIVED -- Sakharov 1-loop forced; SU(2) reduction = Weinberg 1966 ChPT vertex VERIFIED (external anchor); no-go vs EH vertex by derivative grading DERIVED NEGATIVE; lambda_4/(8 pi G)=1/48 Planck suppression PDTP Original; 14/14 Sudoku; closes 76g OPEN item)
- 2026-05-24: Added Part 113 (T9: two-phase tan; product coupling L=2g*alpha_+*alpha_-*tan(D+)*tan(D-) DERIVED; ratio tan(D-)/tan(D+) DERIVED; m^2(phi_-)=2g*sin(D+) DERIVED; T6 noise unchanged VERIFIED; T7 kappa unchanged VERIFIED; phi_-=breathing mode at horizon PDTP Original; two-switch Leidenfrost PDTP Original; L_res=2g at Leidenfrost PDTP Original; 12/12 Sudoku, 5/5 SymPy)
- 2026-05-17: Added Part 112 (T8: PPN gamma/beta; gamma=1 from optical metric g_ij=n^2 delta_ij DERIVED; beta=1 from Schwarzschild isotropic DERIVED; tan correction Delta_gamma_2PN=4u negligible vs Cassini; 12/12 Sudoku, 5/5 SymPy)
- 2026-05-17: Added Part 111 (T7: T_H unchanged by n_PDTP; kappa=c^2/(2r_S) DERIVED; Eq 111.4 kappa=(c^2/2)|d(1/n^2)/dr| PDTP Original; phase vs group velocity argument; breathing mode cutoff negligible; 12/12 Sudoku, 5/5 SymPy)
- 2026-05-09: Added Part 110 (T6: Leidenfrost critical point; V''(pi/2)=0 DERIVED; (beta,nu,gamma)=(1,1/2,1) DERIVED; classified non-equilibrium crossover = laser-threshold universality; GW noise S~alpha^{-1} diverges near decoupling; Delta_V=g DERIVED; 12/12 Sudoku, 6/6 SymPy)
- 2026-05-09: Added Part 109 (T5: multi-layer TMM; decoupled layer R->1 DERIVED; bandgap f_gap=c*alpha/(2d) PDTP Original; Leidenfrost layer alpha_crit~1e-41 at LIGO -- zero effect at Planck thickness; QW AR condition DERIVED; 12/12 Sudoku, 3/3 SymPy)
- 2026-05-09: Added Part 108 (T4: Gravitational Brewster angle for GWs; PRODUCTIVE; tan(theta_B)=n2/n1=alpha1/alpha2 DERIVED; x-mode has Brewster angle, +-mode does not; breathing mode no Brewster angle but has TIR; mode splitting delta_theta_B PDTP Original; 12/12 Sudoku, 5/5 SymPy)
- 2026-04-29: Added Part 107 (T37: SEMF + decay-rate isotope-stability baseline; PARTIAL; 6/15 Sudoku at 1.0 OoM; failure modes cluster at shell-stabilised magic nuclei; Z=115 longest-lived predicted at A=315 with T~11s; Lazar gap quantified at ~29 OoM ~ 10 MeV; pdtp_topology_correction stub reserved for T40)
- 2026-04-18: Added Part 106 (T36: 3-component Hopf-link baryon; PARTIAL; |lk|=1 verified numerically; E_H/E_Y=2pi; charges all correct; WZ phase = -1 for fermion; Y-junction remains ground state; 20/20 Sudoku, 9/9 SymPy; all step returns are COMPUTED per new RECHECK rule)
- 2026-04-15: Added Part 105 (T22: Platonic solids lens; PARTIAL; 1 DERIVED + 3 NEGATIVE; N_c from Z_3 confirmed; N_gen/K_0/Lambda not fixed by Platonic arithmetic; 10/10 PASS; 8/8 SymPy)
- 2026-04-12: Added Part 104 (T23: sin^2 Hilbert term; PRODUCTIVE; pitchfork at lambda=g/2; w_a cannot reach -0.75; cross-polarization interpretation; 10/10 PASS; 9/9 SymPy)
- 2026-04-11: Added Part 103 (T24: backward GR -> PDTP; CONSTRUCTIVE NEGATIVE; gamma=0 for scalar; DOF counting -> SU(3) minimal; ADM orphan g_ij; 10/10 PASS; 8/8 SymPy)
- 2026-04-07: Added Part 102 (T3: loss tangent dark energy; PARTIAL; eps(Delta,H)=g(1+cos Delta)/(9H^2); g_eff=2g; f_c~Omega_m within 7% [SPECULATIVE]; w_a=-0.149 vs DESI -0.75 [factor 5 off, same as Part 25 m=0]; no new z-scale; 10/10 PASS)
- 2026-04-06: Added Part 101 (T21: compression confirmed n/n_0=1+u; omega^2=g*alpha; static=conformal flat=ZERO lensing; flow required; BH unification; 9/10 PASS)
- 2026-04-06: Added Part 100 (T16: two-phase G_eff NEGATIVE; ratio=2 invariant; Bergmann-Wagoner; 9/10 PASS)
- 2026-04-06: Added Part 99 (T2: tan=1 crossover DERIVED; n_c=sqrt(2); f_c=29.3%; sizzling onset; 10/10 PASS)
- 2026-04-04: Added Part 98 (T1: n_PDTP=1/alpha DERIVED; factor-2 scalar vs GR; TIR at horizon; 10/10 PASS)
- 2026-04-04: Added Part 96 (B7 FCC: E_Bragg C2=628 MeV/C3=252 GeV; Anderson xi_loc=1.8 fm; C1 fiber NA=1; phi_-(Earth)=22.4 GeV (corrected Part 157; was 31.7); DM m_P/n; 24/24 PASS)
- 2026-04-04: Added Part 95 (A7 FCC: c=c_s DERIVED; photon=phonon; c_eff=c*sqrt(J_0); light-stop phi_0=2.4048; variable c from n; 12/12 PASS)
- 2026-04-04: Added Part 94 (A6 FCC: G*g^2=c^5/hbar DERIVED; g=omega_P~1.855e43 rad/s; A6 PARTIAL+FREE; reduces to A1; 12/12 PASS)
- 2026-04-03: Added Part 93 (B5: N_gen=|Z_3|=3 DERIVED from SU(3) center; B6: Fermi-Dirac+Pauli+spin-1/2 from Berry phase; 12/12 PASS)
- 2026-04-03: Added Part 92 (EW condensate A5 FCC; sin2w=3/8 DERIVED at GUT (SU(5)); 1-loop 9% gap; v FREE PARAM; 12/12 PASS)
- 2026-04-03: Added Part 91 (Koide theta_0 A4 FCC; CONFIRMED FREE PARAM; cross-sector pattern 2/3^n; nu masses Sum=58.6 meV NO; signed Brannen Q_nu=0.52; SU(5) NEGATIVE; 12/12 PASS)
- 2026-03-29: Added Part 89 (condensate layer optics; n_eff, TIR, evanescent depths; lambda_evan(B1)=0.987 fm, lambda_evan(B2)=0.00245 fm; force ranges derived; DM mode-mismatch; 12/12 PASS)
- 2026-03-29: Added Part 88 (Hubble tension C1 FCC; NEGATIVE confirmed; phi_- frozen w=-1; 9.4 orders deficit; phi_-^4 missing; biharmonic 118 orders off; 12/12 PASS)
- 2026-03-29: Added Part 87 (Lambda A3 FCC; CONFIRMED FREE PARAM; Lambda=g*phi_-_vac^2; rho_vac=rho_P/7.68; phi_-_vac~10^-70 rad; DESI w(z) consistent; 12/12 PASS)
- 2026-03-29: Added Part 86 (Nonlinear Einstein B2 FCC; PARTIALLY RESOLVED; sigma model NEGATIVE; S_PDTP=k_B*ln(2)*A/a_0^2; a_0=1.665*l_P for area law; Jacobson full GR; entropy gap 4*ln(2)~Sakharov 3*pi/4; 12/12 PASS)
- 2026-03-29: Added Part 85 (CP violation B4 FCC; PARTIALLY RESOLVED; L5 sin(2phi_-)=real CP; delta=-eps/g; eps/g~3e-7 gives eta~6e-10; L6=theta-term; 12/12 PASS)
- 2026-03-28: Added Part 84 (Tetrad B3 FCC; PARTIALLY RESOLVED; SU(3) replaces tetrad for linearized gravity; 6 replaced, 2 partial, 1 not; 12/12 PASS)
- 2026-03-28: Added Part 83 (N_eff=6pi gap B1 FCC; PARTIAL; G_ind=2.356G confirmed; N_eff range 10-34; 6pi between; Casimir near-miss 1%; 10/10 PASS)
- 2026-03-27: Added Part 82 (Koide D4 re-exam; STILL NEGATIVE; chameleon=reversed Higgs; r_Yukawa~10^-18 m; theta_0~theta_C 2.2%; 7/10 PASS)
- 2026-03-25: Added Part 81 (wave effects audit; SOFAR rejected; 55 effects audited, 12 missing; N_eff=12pi; DeepSeek 6 errors; 10/10 PASS)
- 2026-03-24: Added Part 80 (dispersion two-phase; 4 checks, 2 improved, 2 unchanged; E_gap=hbar*sqrt(g*Phi); 10/10 PASS)
- 2026-03-22: Added Part 79 (alpha_EM FCC; 5 paths NEGATIVE; impedance duality; Wyler 0.6 ppm; backward-solve 1/64; 9/10 PASS)
- 2026-03-22: Added Part 78 (extremal condensate; 4 paths NEGATIVE; S_Bek=2pi, S_holo=pi, VEV=3/pi, S_inst=pi; 9/9 PASS)
- 2026-03-22: Added Section 21 (three Lagrangians in multiple mathematical forms)
- 2026-03-22: Added Part 77 (SU(3) dim transmutation FCC; alpha_s=2.0; BH bound; m_cond_QCD reverse chain; 8/8 PASS)
- 2026-03-22: Renumbered: Section 21=Open Problem, Section 22=Three Lagrangians (was duplicate 21)
- 2026-03-22: Added Part 76 (SU(3) graviton validation; gauge exclusion; FP; Isaacson; Bianchi; 12/12 PASS)
- 2026-03-22: Added Part 75b (SU(3) Einstein recovery; auto-Lorenz; massive breathing; 12/12 PASS)
- 2026-03-21: Added Part 75 (SU(3) tensor metric; NOT pure gauge; 2 TT modes; PSD constraint)
- 2026-03-21: Clarified eigenvalue vs frequency in Sections 2f and 6b (lambda is growth rate, not omega^2); added [A1] ODE tag
- 2026-03-21: Added Part 74 (Einstein from PDTP; Sakharov, Jacobson, frustration; Case B partial)
- 2026-03-21: Added Part 73 (emergent metric g_mu_nu, PG form, PPN, Kerr)
- 2026-03-21: Added Part 72 (full T_mu_nu, all components, conservation law, two-phase)
- 2026-03-20: Added Part 71 (Leidenfrost decoupling analogue, phi_- screening, Z3 cancellation)
- 2026-03-20: Added Part 70 (Xi_cc+ baryon benchmark, string energy, mass prediction)
- 2026-03-20: Added Part 69 (scale selection, cosine-Gordon, kink width, m_DE)
- 2026-03-20: Initial creation from Parts 1-68
