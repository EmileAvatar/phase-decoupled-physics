#!/usr/bin/env python3
"""
t98_birefringence_roll.py -- TODO_04 T98 (Part 164): can PDTP's phi_minus roll
produce the observed isotropic cosmic birefringence beta ~ 0.28 deg?
==================================================================================
Worked by CLAUDE OPUS 5.5 (2026-12-29). Plan: docs/research/
t98_birefringence_forced_checklist.md section 10, Steps A-F (G = literature, in .md).

GOAL:
    Step A: convert phi_minus's late-time roll into radians, by integrating the
            homogeneous canonical scalar in an expanding FRW background, with
            PDTP's stiffness f_minus and potential shape (two-phase cos, vacuum
            at phi_minus = pi/2).
    Step B: tomography ratio R = beta(z=0.5)/beta(z=1090) (independent of C, f).
    Step C: bounds on the photon-coupling number C (compactness floor; roll floor).
    Step D: required initial displacement delta_i vs the 1e-70 rad placeholder.
    Step E: Sudoku scorecard.  Step F: two plots.

EQUATIONS USED:
    Eq 1: beta = (alpha C / 4 pi) * Delta(angle)  [Part 159 Eq 159.10, DERIVED there;
          agrees with Harari & Sikivie 1992] [ASSUMED here]
    Eq 2: f_phi = sqrt(2 K_0) m_P, K_0 = 1/(4 pi)  [Part 159 Eq 159.2] [ASSUMED]
    Eq 3: two-phase kinetic term: 1/2(d phi_b)^2 + 1/2(d phi_s)^2
          = (d phi_+)^2 + (d phi_-)^2  -> inertia 2 -> f_minus = sqrt(2) f_phi
          [Part 157 / Part 159 S14] [re-derived here]
    Eq 4: two-phase coupling g cos(psi-phi_b) - g cos(psi-phi_s)
          = 2 g sin(psi-phi_+) sin(phi_-)  [Part 61] [re-derived here]
    Eq 5: canonical scalar: rho = 1/2 adot^2 + V, p = 1/2 adot^2 - V,
          adot^2 = (1+w) rho  [Wikipedia: Quintessence (physics)] [ASSUMED]
    Eq 6: Friedmann + Klein-Gordon in N = ln(scale factor):
          H^2 = (rho_m + rho_r + 1/2 H^2 y'^2 + V) / (3 Mbar^2)
          y'' + (3 + Hdot/H^2) y' + V_y / H^2 = 0  [Wikipedia: Friedmann equations]
    Eq 7: g_phi_gamma = alpha C / (2 pi f)  [Part 159 Eq 159.6] [ASSUMED]

ASSUMPTIONS:
    [A1] The photon couples to the phi_minus angle via the axion-type term
         (Part 159, option c). Postulate, C free.
    [A2] phi_+ is locked/static (Part 159 Eq F.30): only phi_minus rolls.
    [A3] Scenario SA: phi_minus is ALL of the dark energy (potential minimum
         energy zero). Scenario SB: a bare constant Lambda plus a subdominant
         phi_minus with a chosen initial displacement.
    [A4] Single homogeneous field, void-dominated path (no environment mass).
    [A5] Background parameters [INPUT]: Planck 2018 (H0 = 67.66, Omega_Lambda
         = 0.6889, Omega_r h^2 = 4.18e-5); phi_minus mass m/H0 = 3 sqrt(eps_0),
         eps_0 = 0.0947 (Part 119 Eq 119.1, DESI-derived) [INPUT].
    [A6] Observed beta [INPUT]: 0.282 +- 0.056 deg combined (arXiv:2611.31411);
         CMB 0.277 +- 0.057 (arXiv:2608.06480); radio 0.48 +- 0.35 (2611.31411).

OUTPUT (data only): symbolic residuals, f_minus/Mbar, shooting results,
    Delta(angle) per scenario, R, required C and g_phi_gamma, bounds, scans,
    plots, Sudoku scorecard.
"""

import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from print_utils import ReportWriter  # noqa: E402

# ---------------------------------------------------------------------
# Constants [INPUT, with sources]
# ---------------------------------------------------------------------
ALPHA = 1.0 / 137.035999084            # CODATA 2018 fine-structure constant
M_P_GEV = 1.220890e19                  # Planck mass [GeV], CODATA 2018
MBAR_GEV = M_P_GEV / np.sqrt(8 * np.pi)  # reduced Planck mass [GeV]
H0_KMS = 67.66                         # Planck 2018 [km/s/Mpc]
OMEGA_L = 0.6889                       # Planck 2018
H_LITTLE = H0_KMS / 100.0
OMEGA_R = 4.18e-5 / H_LITTLE ** 2      # photons + 3 massless nu
OMEGA_M = 1.0 - OMEGA_L - OMEGA_R
EPS0 = 0.0947                          # Part 119 (DESI-derived) [INPUT]
M_HAT_P119 = 3.0 * np.sqrt(EPS0)       # m/H0, Eq 119.1
K0 = 1.0 / (4.0 * np.pi)               # Part 159 Eq 159.2 stiffness
Z_REC = 1090.0
Z_RADIO = 0.5
BETA_COMB, SIG_COMB = 0.282, 0.056     # deg
BETA_CMB, SIG_CMB = 0.277, 0.057       # deg
BETA_RAD, SIG_RAD = 0.48, 0.35         # deg
G_CAST = 0.66e-10                      # GeV^-1 (CAST 2017, as Part 159)
DEG = np.pi / 180.0
N_INIT = -12.0                         # start of integration, z ~ 1.6e5


# =====================================================================
# DERIVE (symbolic)
# =====================================================================

def derive_inertia_and_stiffness():
    """Eq 3: kinetic term in the (phi_+, phi_-) basis -> f_minus / Mbar."""
    t = sp.symbols('t', real=True)
    fphi, mbar = sp.symbols('f_phi Mbar', positive=True)
    pp = sp.Function('phi_p')(t)
    pm = sp.Function('phi_m')(t)
    phi_b = pp + pm                      # inverse of phi_+-=(phi_b +- phi_s)/2
    phi_s = pp - pm
    kin = sp.Rational(1, 2) * fphi ** 2 * (sp.diff(phi_b, t) ** 2 + sp.diff(phi_s, t) ** 2)
    kin = sp.expand(kin)
    coeff_m = kin.coeff(sp.diff(pm, t) ** 2)          # = f_phi^2 (inertia 2)
    coeff_p = kin.coeff(sp.diff(pp, t) ** 2)
    cross = kin.coeff(sp.diff(pm, t) * sp.diff(pp, t))
    f_minus = sp.sqrt(2 * coeff_m)                    # 1/2 f_-^2 phidot^2 form
    k0 = sp.Rational(1, 4) / sp.pi
    f_phi_expr = sp.sqrt(2 * k0) * sp.sqrt(8 * sp.pi) * mbar   # m_P = sqrt(8 pi) Mbar
    f_minus_over_mbar = sp.simplify(f_minus.subs(fphi, f_phi_expr) / mbar)
    f_phi_over_mbar = sp.simplify(f_phi_expr / mbar)
    return {'coeff_m': coeff_m, 'coeff_p': coeff_p, 'cross': cross,
            'inertia_m': sp.simplify(coeff_m / (fphi ** 2 / 2)),
            'f_minus_over_mbar': f_minus_over_mbar,
            'f_phi_over_mbar': f_phi_over_mbar,
            'f_minus_over_mbar_num': float(f_minus_over_mbar),
            'f_phi_over_mbar_num': float(f_phi_over_mbar)}


def derive_potential():
    """Eq 4: product coupling, potential for phi_minus at psi - phi_+ = pi/2."""
    psi, pp, pm, g, d = sp.symbols('psi phi_p phi_m g delta', real=True)
    lhs = g * sp.cos(psi - (pp + pm)) - g * sp.cos(psi - (pp - pm))
    rhs = 2 * g * sp.sin(psi - pp) * sp.sin(pm)
    resid_product = sp.simplify(sp.expand_trig(lhs - rhs))
    L_int = rhs.subs(psi, pp + sp.pi / 2)            # locked: psi - phi_+ = pi/2
    V = -sp.simplify(L_int)                           # V = -L_int
    V_shift = sp.simplify(V.subs(pm, sp.pi / 2 - d) - V.subs(pm, sp.pi / 2))
    resid_shape = sp.simplify(V_shift - 2 * g * (1 - sp.cos(d)))
    Vpp0 = sp.diff(V_shift, d, 2).subs(d, 0)          # curvature at vacuum
    mass2_inertia2 = sp.simplify(Vpp0 / 2)            # m^2 = V''/I_-, I_- = 2
    stat = sp.solve(sp.diff(V, pm), pm)
    second = [sp.simplify(sp.diff(V, pm, 2).subs(pm, s)) for s in stat]
    return {'resid_product': resid_product, 'V': V, 'V_shift': V_shift,
            'resid_shape': resid_shape, 'Vpp0': Vpp0,
            'mass2': mass2_inertia2, 'stationary': stat, 'second_deriv': second}


def derive_angle_rate():
    """Eq 5-6: (dy/dN)^2 = 3 (1+w) Omega Mbar^2 for a canonical scalar."""
    yd, V, H, mbar = sp.symbols('ydot V H Mbar', positive=True)
    rho = yd ** 2 / 2 + V
    p = yd ** 2 / 2 - V
    w = p / rho
    resid1 = sp.simplify(yd ** 2 - (1 + w) * rho)
    Om = rho / (3 * mbar ** 2 * H ** 2)               # density parameter
    yprime2 = (yd / H) ** 2                            # y' = dy/dN = ydot/H
    resid2 = sp.simplify(yprime2 - 3 * (1 + w) * Om * mbar ** 2)
    return {'resid1': resid1, 'resid2': resid2}


def derive_beta_relation():
    """Eq 1 inverted: C * Delta = 4 pi beta / alpha; g = alpha C/(2 pi f)."""
    a, C, D, beta, f = sp.symbols('alpha C Delta beta f', positive=True)
    CD = sp.solve(sp.Eq(beta, a * C * D / (4 * sp.pi)), C)[0] * D
    gpg = a * C / (2 * sp.pi * f)
    # identity check: beta = (g f / 2) Delta  (Part 159 Eq 159.9)
    resid = sp.simplify(a * C * D / (4 * sp.pi) - gpg * f * D / 2)
    return {'C_times_Delta': sp.simplify(CD), 'resid_g_form': resid}


# =====================================================================
# COMPUTE (numerical; units H0 = 1, Mbar = 1, rho in units of Mbar^2 H0^2)
# =====================================================================

def _potential(y, m_hat, f_hat, v_bare):
    return v_bare + m_hat ** 2 * f_hat ** 2 * (1.0 - np.cos(y / f_hat))


def _potential_y(y, m_hat, f_hat):
    return m_hat ** 2 * f_hat * np.sin(y / f_hat)


def _hubble2(N, y, yp, m_hat, f_hat, v_bare):
    rho_m = 3.0 * OMEGA_M * np.exp(-3.0 * N)
    rho_r = 3.0 * OMEGA_R * np.exp(-4.0 * N)
    V = _potential(y, m_hat, f_hat, v_bare)
    return (rho_m + rho_r + V) / (3.0 - 0.5 * yp ** 2), rho_m, rho_r, V


def _rhs(N, s, m_hat, f_hat, v_bare):
    y, yp = s
    H2, rho_m, rho_r, _ = _hubble2(N, y, yp, m_hat, f_hat, v_bare)
    hdot_over_h2 = -(rho_m + 4.0 * rho_r / 3.0 + H2 * yp ** 2) / (2.0 * H2)
    ypp = -(3.0 + hdot_over_h2) * yp - _potential_y(y, m_hat, f_hat) / H2
    return [yp, ypp]


def compute_history(delta_i, m_hat, f_hat, v_bare=0.0, n_pts=4000):
    """Integrate from N_INIT (frozen, y'=0) to N = 0. Returns arrays."""
    N_eval = np.unique(np.concatenate([
        np.linspace(N_INIT, 0.0, n_pts),
        [-np.log(1.0 + Z_REC), -np.log(1.0 + Z_RADIO), 0.0]]))
    sol = solve_ivp(_rhs, (N_INIT, 0.0), [f_hat * delta_i, 0.0],
                    args=(m_hat, f_hat, v_bare), t_eval=N_eval,
                    method='DOP853', rtol=1e-10, atol=1e-13)
    N = sol.t
    y, yp = sol.y
    H2, rho_m, rho_r, V = _hubble2(N, y, yp, m_hat, f_hat, v_bare)
    kin = 0.5 * H2 * yp ** 2
    rho_phi = kin + V - v_bare            # field part only
    p_phi = kin - (V - v_bare)
    w_phi = np.where(rho_phi > 0, p_phi / np.where(rho_phi > 0, rho_phi, 1.0), -1.0)
    rho_de = kin + V                       # all dark energy (field + bare)
    p_de = kin - V
    w_de = p_de / rho_de
    Om_phi = rho_phi / (3.0 * H2)
    Om_de = rho_de / (3.0 * H2)
    return {'N': N, 'z': np.exp(-N) - 1.0, 'delta': y / f_hat, 'dprime': yp / f_hat,
            'H2': H2, 'w_phi': w_phi, 'w_de': w_de, 'Om_phi': Om_phi, 'Om_de': Om_de,
            'success': sol.success}


def compute_shoot_SA(m_hat, f_hat, n_grid=120):
    """Scenario SA (v_bare = 0): find delta_i so that H(N=0) = 1 (flat today)."""
    def F(d):
        h = compute_history(d, m_hat, f_hat, 0.0, n_pts=50)
        return h['H2'][-1] - 1.0
    grid = np.linspace(1e-3, np.pi - 1e-3, n_grid)
    vals = [F(d) for d in grid]
    for i in range(len(grid) - 1):
        if vals[i] < 0 <= vals[i + 1]:
            return brentq(F, grid[i], grid[i + 1], xtol=1e-12)
    return None


def compute_shoot_SB(delta_i, m_hat, f_hat):
    """Scenario SB: given delta_i, find v_bare >= 0 so that H(N=0) = 1."""
    def F(vb):
        h = compute_history(delta_i, m_hat, f_hat, vb, n_pts=50)
        return h['H2'][-1] - 1.0
    if F(0.0) > 0:
        return None                       # field alone already over-closes
    return brentq(F, 0.0, 3.0 * OMEGA_L + 1.0, xtol=1e-13)


def compute_observables(h, f_hat):
    """Signed angle changes since z_radio and z_rec; tomography; C; g."""
    N, d = h['N'], h['delta']
    i0 = len(N) - 1
    i_rad = int(np.argmin(np.abs(N + np.log(1.0 + Z_RADIO))))
    i_rec = int(np.argmin(np.abs(N + np.log(1.0 + Z_REC))))
    d_rad = d[i0] - d[i_rad]
    d_rec = d[i0] - d[i_rec]
    # independent route: integral of sqrt(3(1+w)Omega)/f over N (Eq 5-6)
    integrand = np.sqrt(np.clip(3.0 * (1.0 + h['w_phi']) * h['Om_phi'], 0, None)) / f_hat
    path_rad = np.trapezoid(integrand[i_rad:], N[i_rad:])
    path_rec = np.trapezoid(integrand[i_rec:], N[i_rec:])
    direct_rad = np.trapezoid(np.abs(h['dprime'][i_rad:]), N[i_rad:])
    direct_rec = np.trapezoid(np.abs(h['dprime'][i_rec:]), N[i_rec:])
    beta_rad = BETA_COMB * DEG
    C_req = 4.0 * np.pi * beta_rad / (ALPHA * abs(d_rec)) if d_rec != 0 else np.inf
    f_gev = f_hat * MBAR_GEV
    g_req = ALPHA * C_req / (2.0 * np.pi * f_gev)
    return {'d_rad': d_rad, 'd_rec': d_rec, 'R': d_rad / d_rec if d_rec else np.nan,
            'path_rad': path_rad, 'path_rec': path_rec,
            'direct_rad': direct_rad, 'direct_rec': direct_rec,
            'C_req': C_req, 'g_req': g_req, 'f_gev': f_gev,
            'w0': h['w_de'][-1], 'w0_phi': h['w_phi'][-1], 'Om_de0': h['Om_de'][-1],
            'Om_phi_rec': h['Om_phi'][i_rec], 'delta_i': d[0], 'delta_0': d[i0]}


def compute_scan_SA(f_hat, m_grid):
    rows = []
    for mh in m_grid:
        di = compute_shoot_SA(mh, f_hat)
        if di is None:
            continue
        h = compute_history(di, mh, f_hat)
        o = compute_observables(h, f_hat)
        o['m_hat'] = mh
        o['hist'] = h
        rows.append(o)
    return rows


def compute_SB_limit(f_hat, m_hat, deltas):
    out = []
    for d in deltas:
        vb = compute_shoot_SB(d, m_hat, f_hat)
        if vb is None:
            continue
        h = compute_history(d, m_hat, f_hat, vb)
        o = compute_observables(h, f_hat)
        o['v_bare'] = vb
        o['delta_in'] = d
        out.append(o)
    return out


def compute_bounds(delta_i_ref):
    beta = BETA_COMB * DEG
    c_floor_compact = 4 * np.pi * beta / (ALPHA * (np.pi / 2))
    c_floor_lo = 4 * np.pi * (BETA_COMB - SIG_COMB) * DEG / (ALPHA * (np.pi / 2))
    c_floor_hi = 4 * np.pi * (BETA_COMB + SIG_COMB) * DEG / (ALPHA * (np.pi / 2))
    c_floor_delta_i = 4 * np.pi * beta / (ALPHA * delta_i_ref)
    return {'C_floor_compact': c_floor_compact, 'C_floor_lo': c_floor_lo,
            'C_floor_hi': c_floor_hi, 'C_floor_delta_i': c_floor_delta_i,
            'CxDelta': 4 * np.pi * beta / ALPHA,
            'CxDelta_sig': 4 * np.pi * SIG_COMB * DEG / ALPHA}


def compute_plots(scan, ref, bounds, path1, path2):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    # Plot 1: beta(z) shape, normalised to the combined beta at z_rec
    fig, ax = plt.subplots(figsize=(8, 5))
    pick = [s for s in scan if abs(s['m_hat'] - 0.6) < 0.06 or abs(s['m_hat'] - 1.5) < 0.06]
    for s, ls in [(ref, '-')] + [(p, '--') for p in pick]:
        h = s['hist']
        frac = (h['delta'][-1] - h['delta']) / s['d_rec']
        lab = 'PDTP phi_- roll, m/H0 = {:.2f} (w0 = {:.2f})'.format(s['m_hat'], s['w0'])
        ax.plot(h['z'] + 1e-3, BETA_COMB * frac, ls, lw=2 if ls == '-' else 1.2, label=lab)
    ax.axhline(0, color='grey', lw=1, ls=':', label='LCDM / static vacuum (beta = 0)')
    ax.errorbar([Z_REC], [BETA_CMB], yerr=[SIG_CMB], fmt='s', color='k', capsize=4,
                label='CMB, ACT x Planck (z ~ 1090)')
    ax.errorbar([Z_RADIO], [BETA_RAD], yerr=[SIG_RAD], fmt='o', color='C3', capsize=4,
                label='POSSUM radio galaxies (z ~ 0.5)')
    ax.set_xscale('log')
    ax.set_xlim(1e-2, 3e3)
    ax.set_xlabel('source redshift z (log10 axis)')
    ax.set_ylabel('rotation beta accumulated since z [deg]')
    ax.set_title('T98: shape of beta(z) from a thawing phi_- (C fixed by the CMB point)')
    ax.legend(fontsize=8, loc='upper left')
    fig.tight_layout()
    fig.savefig(path1, dpi=150)
    plt.close(fig)
    # Plot 2: required C vs w0
    fig, ax = plt.subplots(figsize=(8, 5))
    w0 = np.array([s['w0'] for s in scan])
    C = np.array([s['C_req'] for s in scan])
    lo = C * (BETA_COMB - SIG_COMB) / BETA_COMB
    hi = C * (BETA_COMB + SIG_COMB) / BETA_COMB
    ax.fill_between(w0, lo, hi, color='C0', alpha=0.25, label='+-1 sigma in beta')
    ax.plot(w0, C, 'C0-', lw=2, label='required C (phi_- = all dark energy, f_- = 2 sqrt2 Mbar)')
    ax.plot([ref['w0']], [ref['C_req']], 'k*', ms=12, label='Part 119 mass, m/H0 = 0.92')
    for val, lab, col in [(1.0, 'C = 1 (Part 159 natural)', 'C2'),
                          (8.0 / 3.0, 'C = 8/3 [SPECULATIVE test value]', 'C4'),
                          (10.0, 'C = 10', 'C5'),
                          (bounds['C_floor_compact'], 'compactness floor (Delta <= pi/2)', 'C3')]:
        ax.axhline(val, color=col, ls='--', lw=1, label=lab)
    ax.set_yscale('log')
    ax.set_xlabel('w0 of dark energy today (from the same roll)')
    ax.set_ylabel('photon coupling number C needed (log10 axis)')
    ax.set_title('T98: how strong must phi_- couple to light to give beta = 0.28 deg?')
    ax.legend(fontsize=7.5, loc='upper right')
    fig.tight_layout()
    fig.savefig(path2, dpi=150)
    plt.close(fig)


# =====================================================================
# SUDOKU
# =====================================================================

def run_sudoku_checks(rk, rp, ra, rb, ref, ref_f2, sb, bounds):
    rows = []

    def add(tid, name, comp, exp, ok):
        rows.append((tid, name, str(comp), str(exp), 'MATCH' if ok else 'CONTRADICTION'))

    add('S1', 'Part 61 product identity cos-cos = 2 sin sin (residual)',
        rp['resid_product'], 0, rp['resid_product'] == 0)
    g = sp.symbols('g', real=True)
    add('S2', 'phi_- potential 2g(1-cos delta); m^2 = V\'\'/2 = g (Part 157)',
        '{} / m2={}'.format(rp['resid_shape'], rp['mass2']), '0 / g',
        rp['resid_shape'] == 0 and sp.simplify(rp['mass2'] - g) == 0)
    add('S3', 'kinetic: inertia(phi_-) = 2, no phi_+ phi_- cross term',
        '{} / {}'.format(rk['inertia_m'], rk['cross']), '2 / 0',
        rk['inertia_m'] == 2 and rk['cross'] == 0)
    f_gev = rk['f_minus_over_mbar_num'] * MBAR_GEV
    f159 = np.sqrt(2.0) * 4.87e18
    add('S4', 'f_- = sqrt2 * f_phi(Eq 159.2 = 4.87e18 GeV), 1%',
        '{:.4e}'.format(f_gev), '{:.4e}'.format(f159), abs(f_gev / f159 - 1) < 0.01)
    add('S5', 'canonical scalar: (dy/dN)^2 = 3(1+w)Omega Mbar^2 (residual)',
        '{} / {}'.format(ra['resid1'], ra['resid2']), '0 / 0',
        ra['resid1'] == 0 and ra['resid2'] == 0)
    r1 = ref['path_rec'] / ref['direct_rec']
    add('S6', 'roll: integral sqrt(3(1+w)Om)/f = integral |delta\'| (1%)',
        '{:.6f}'.format(r1), 1.0, abs(r1 - 1) < 0.01)
    add('S7', 'flat today: Omega_DE0 = Planck Omega_Lambda (1%)',
        '{:.5f}'.format(ref['Om_de0']), OMEGA_L, abs(ref['Om_de0'] / OMEGA_L - 1) < 0.01)
    w119 = -1 + 2 * EPS0
    add('S8', 'Part 119 Eq 119.3: (1+w0) = 2 eps0 (1%)',
        '{:.4f}'.format(1 + ref['w0']), '{:.4f}'.format(1 + w119),
        abs((1 + ref['w0']) / (1 + w119) - 1) < 0.01)
    add('S9', 'no early dark energy: Omega_phi(z=1090) < 1e-6 (CMB-safe)',
        '{:.2e}'.format(ref['Om_phi_rec']), '< 1e-6', ref['Om_phi_rec'] < 1e-6)
    add('S10', 'initial displacement within range: delta_i < pi/2 (T51 picture)',
        '{:.4f} rad'.format(ref['delta_i']), '< 1.5708', ref['delta_i'] < np.pi / 2)
    add('S11', 'delta_i vs Part 87/117-O2 placeholder 1e-70 rad (1%)',
        '{:.4f} rad'.format(ref['delta_i']), '1e-70',
        abs(ref['delta_i'] / 1e-70 - 1) < 0.01)
    add('S12', 'required C vs Part 159 natural C = 1 (1%)',
        '{:.2f}'.format(ref['C_req']), 1.0, abs(ref['C_req'] - 1) < 0.01)
    add('S13', 'required g_phi_gamma below CAST 0.66e-10 GeV^-1',
        '{:.2e}'.format(ref['g_req']), '< 6.6e-11', ref['g_req'] < G_CAST)
    b_rad_pred = ref['R'] * BETA_CMB
    pull = abs(b_rad_pred - BETA_RAD) / SIG_RAD
    add('S14', 'tomography: R*beta_CMB vs radio 0.48 +- 0.35 deg (within 1 sigma)',
        '{:.3f} deg ({:.2f} sig)'.format(b_rad_pred, pull), '0.48', pull < 1.0)
    small = min(sb, key=lambda s: s['delta_in'])
    rat = abs(small['d_rec']) / abs(ref['d_rec'])
    add('S15', 'limit delta_i -> 0 (SB): beta -> 0 and w0 -> -1 (1e-3)',
        '{:.1e} / {:.2e}'.format(rat, 1 + small['w0']), '< 1e-3',
        rat < 1e-3 and abs(1 + small['w0']) < 1e-3)
    add('S16', 'required C above the compactness floor (consistency)',
        '{:.1f} >= {:.2f}'.format(ref['C_req'], bounds['C_floor_compact']), 'true',
        ref['C_req'] >= bounds['C_floor_compact'])
    rf = ref_f2['C_req'] / ref['C_req']
    add('S17', 'f-scaling: C_req(f_phi)/C_req(f_-) vs f_phi/f_- = 1/sqrt2 (1%)',
        '{:.4f}'.format(rf), '{:.4f}'.format(1 / np.sqrt(2)),
        abs(rf * np.sqrt(2) - 1) < 0.01)
    return rows


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    rw = ReportWriter(os.path.join(here, 'outputs'), label='t98_birefringence_roll')
    rw.section('T98 / Part 164 -- phi_minus roll vs cosmic birefringence (CLAUDE OPUS 5.5)')

    rw.subsection('Step A1: symbolic derivations')
    rk = derive_inertia_and_stiffness()
    rp = derive_potential()
    ra = derive_angle_rate()
    rb = derive_beta_relation()
    for k in ('coeff_m', 'coeff_p', 'cross', 'inertia_m', 'f_phi_over_mbar', 'f_minus_over_mbar'):
        rw.key_value(k, rk[k])
    for k in ('resid_product', 'V', 'V_shift', 'resid_shape', 'Vpp0', 'mass2',
              'stationary', 'second_deriv'):
        rw.key_value(k, rp[k])
    rw.key_value('angle-rate residuals', (ra['resid1'], ra['resid2']))
    rw.key_value('C * Delta', rb['C_times_Delta'])
    rw.key_value('g-form residual', rb['resid_g_form'])

    f_hat = rk['f_minus_over_mbar_num']
    rw.subsection('Step A2: background inputs')
    for k, v in (('Omega_m', OMEGA_M), ('Omega_r', OMEGA_R), ('Omega_L', OMEGA_L),
                 ('m/H0 (Part 119)', M_HAT_P119), ('f_-/Mbar', f_hat),
                 ('f_- [GeV]', f_hat * MBAR_GEV), ('N_init', N_INIT)):
        rw.key_value(k, v)

    rw.subsection('Step A3: reference run (scenario SA, Part 119 mass)')
    di = compute_shoot_SA(M_HAT_P119, f_hat)
    h_ref = compute_history(di, M_HAT_P119, f_hat)
    ref = compute_observables(h_ref, f_hat)
    ref['m_hat'] = M_HAT_P119
    ref['hist'] = h_ref
    for k in ('delta_i', 'delta_0', 'w0', 'Om_de0', 'Om_phi_rec', 'd_rad', 'd_rec', 'R',
              'path_rad', 'direct_rad', 'path_rec', 'direct_rec', 'C_req', 'g_req'):
        rw.key_value(k, ref[k])
    rw.key_value('C_req (beta - 1 sigma)', ref['C_req'] * (BETA_COMB - SIG_COMB) / BETA_COMB)
    rw.key_value('C_req (beta + 1 sigma)', ref['C_req'] * (BETA_COMB + SIG_COMB) / BETA_COMB)
    rw.key_value('beta for C = 1 [deg]', ALPHA * abs(ref['d_rec']) / (4 * np.pi) / DEG)
    rw.key_value('predicted beta_radio = R * beta_CMB [deg]', ref['R'] * BETA_CMB)

    rw.subsection('Sensitivity: f = f_phi (inertia-1 normalisation) instead of f_-')
    di2 = compute_shoot_SA(M_HAT_P119, rk['f_phi_over_mbar_num'])
    h2 = compute_history(di2, M_HAT_P119, rk['f_phi_over_mbar_num'])
    ref_f2 = compute_observables(h2, rk['f_phi_over_mbar_num'])
    for k in ('delta_i', 'w0', 'd_rec', 'R', 'C_req'):
        rw.key_value(k, ref_f2[k])

    rw.subsection('Step A4/C: scan of phi_- mass (scenario SA)')
    scan = compute_scan_SA(f_hat, np.linspace(0.37, 3.0, 28))
    rw.table(['m/H0', 'delta_i', 'w0', 'Delta(0.5)', 'Delta(1090)', 'R', 'C_req', 'g_req'],
             [('{:.3f}'.format(s['m_hat']), '{:.4f}'.format(s['delta_i']),
               '{:.4f}'.format(s['w0']), '{:.4e}'.format(s['d_rad']),
               '{:.4e}'.format(s['d_rec']), '{:.4f}'.format(s['R']),
               '{:.2f}'.format(s['C_req']), '{:.2e}'.format(s['g_req'])) for s in scan],
             [7, 8, 8, 11, 11, 7, 8, 9])
    Rs = np.array([s['R'] for s in scan])
    rw.key_value('R range over scan', (float(Rs.min()), float(Rs.max())))

    rw.subsection('Step D: scenario SB (bare Lambda + subdominant phi_-), limit delta_i -> 0')
    sb = compute_SB_limit(f_hat, M_HAT_P119, [1e-4, 1e-3, 1e-2, 0.1, 0.3, 0.6])
    rw.table(['delta_i', 'v_bare', 'w0', 'Delta(1090)', 'R', 'C_req'],
             [('{:.0e}'.format(s['delta_in']), '{:.4f}'.format(s['v_bare']),
               '{:.6f}'.format(s['w0']), '{:.3e}'.format(s['d_rec']),
               '{:.4f}'.format(s['R']), '{:.3e}'.format(s['C_req'])) for s in sb],
             [8, 8, 10, 11, 8, 11])

    rw.subsection('Step C: bounds on C')
    bounds = compute_bounds(ref['delta_i'])
    for k, v in bounds.items():
        rw.key_value(k, v)

    img = os.path.normpath(os.path.join(here, '..', '..', 'assets', 'images'))
    p1 = os.path.join(img, 't98_beta_vs_z.png')
    p2 = os.path.join(img, 't98_C_required_vs_w0.png')
    compute_plots(scan, ref, bounds, p1, p2)
    rw.key_value('plot 1', p1)
    rw.key_value('plot 2', p2)

    rw.section('Sudoku scorecard')
    rows = run_sudoku_checks(rk, rp, ra, rb, ref, ref_f2, sb, bounds)
    rw.table(['ID', 'Test', 'Computed', 'Expected', 'Result'], rows, [4, 62, 22, 12, 13])
    n = sum(1 for r in rows if r[4] == 'MATCH')
    rw.key_value('Score', '{} matches, {} contradictions out of {} tests'.format(
        n, len(rows) - n, len(rows)))
    rw.close()


if __name__ == '__main__':
    main()
