#!/usr/bin/env python3
"""
t93_weinberg_witten.py -- TODO_04 T93: does the Weinberg-Witten theorem apply
to PDTP, and which escapes remain? (Part 163)
==============================================================================
Worked by CLAUDE OPUS 5.5 (2026-12-25).

GOAL:
    (1) Check PDTP against the hypotheses of the Weinberg-Witten (WW) theorem:
        a Poincare-covariant, symmetric, conserved stress-energy tensor and a
        Lorentz-invariant vacuum.
    (2) Show, in PDTP's own variables, why a composite "metric" built from two
        field gradients cannot supply a massless helicity-2 one-particle state:
        its transverse-traceless (helicity-2) part vanishes exactly when the
        pair is massless (collinear), and is nonzero only for a massive pair.
    (3) Size the GW170817 constraint on escape (i), Planck-suppressed
        emergent Lorentz symmetry.

EQUATIONS USED:
    Eq 1: L = 1/2 d_mu phi d^mu phi + 1/2 d_mu psi d^mu psi + g cos(psi - phi)
          (CLAUDE.md; metric (+,-,-,-)) [ASSUMED]
    Eq 2: canonical T^{mu nu} = sum_f d^mu f d^nu f - eta^{mu nu} L  (scalars:
          already symmetric) [ASSUMED, standard]
    Eq 3: WW theorem: no massless |h| > 1 particle carries a Lorentz-covariant
          conserved T^{mu nu} (Weinberg & Witten 1980, PLB 96, 59;
          https://en.wikipedia.org/wiki/Weinberg%E2%80%93Witten_theorem) [ASSUMED]
    Eq 4: TT projector Lambda_{ij,kl} = P_ik P_jl - 1/2 P_ij P_kl,
          P_ij = delta_ij - n_i n_j (n = direction of total momentum) [ASSUMED]
    Eq 5: two-particle invariant mass s = (E1+E2)^2 - |k1+k2|^2 for massless
          quanta (E = |k|) [ASSUMED]

ASSUMPTIONS:
    [A1] PDTP as written (Lorentz-covariant Lagrangian, static locked vacuum
         phi = const, Part 161 sec 7).
    [A2] Massless quanta for the helicity check (phi_+ Goldstone direction).

OUTPUT (data only): T^{mu nu} residuals, TT norms, invariant masses, GW170817
    ratio, Sudoku scorecard.
"""

import os
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from print_utils import ReportWriter  # noqa: E402

X = sp.symbols('x0:4', real=True)
ETA = sp.diag(1, -1, -1, -1)
g = sp.symbols('g', real=True)


# =====================================================================
# DERIVATIONS
# =====================================================================

def derive_stress_tensor():
    phi = sp.Function('phi')(*X)
    psi = sp.Function('psi')(*X)
    dlow = lambda f: [sp.diff(f, X[m]) for m in range(4)]
    dup = lambda f: [ETA[m, m] * sp.diff(f, X[m]) for m in range(4)]
    kin = lambda f: sum(dup(f)[m] * dlow(f)[m] for m in range(4)) / 2
    L = kin(phi) + kin(psi) + g * sp.cos(psi - phi)
    T = sp.Matrix(4, 4, lambda m, n: dup(phi)[m] * dup(phi)[n] + dup(psi)[m] * dup(psi)[n]
                  - ETA[m, n] * L)
    sym_res = sp.simplify(T - T.T)
    # EL expressions E_f = box f - dL/df  (box = d_mu d^mu)
    box = lambda f: sum(ETA[m, m] * sp.diff(f, X[m], 2) for m in range(4))
    E_phi = box(phi) - sp.diff(L, phi)
    E_psi = box(psi) - sp.diff(L, psi)
    cons = []
    for n in range(4):
        div = sum(sp.diff(T[m, n], X[m]) for m in range(4))
        onshell = E_phi * dup(phi)[n] + E_psi * dup(psi)[n]
        cons.append(sp.simplify(sp.expand(div - onshell)))
    vac = sp.simplify(T.subs({phi: sp.Integer(0), psi: sp.Integer(0)}).doit() - (-ETA * g))
    return {'sym_residual_zero': sym_res == sp.zeros(4, 4),
            'conservation_residuals': cons,
            'vacuum_T_is_minus_eta_g': vac == sp.zeros(4, 4)}


# =====================================================================
# COMPUTATION (helicity content of a composite metric)
# =====================================================================

def _tt_norm(h, n):
    n = n / np.linalg.norm(n)
    P = np.eye(3) - np.outer(n, n)
    Ltt = np.einsum('ik,jl->ijkl', P, P) - 0.5 * np.einsum('ij,kl->ijkl', P, P)
    return float(np.linalg.norm(np.einsum('ijkl,kl->ij', Ltt, h)))


def compute_helicity(seed=163, trials=20000):
    rng = np.random.default_rng(seed)
    k = np.array([0.3, -0.5, 0.8])
    single = _tt_norm(np.outer(k, k), k)                    # one plane wave
    k1, k2 = np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0])
    h12 = np.outer(k1, k2) + np.outer(k2, k1)
    K = k1 + k2
    tt_pair = _tt_norm(h12, K)
    s_pair = (np.linalg.norm(k1) + np.linalg.norm(k2)) ** 2 - np.linalg.norm(K) ** 2
    # scan: is there ANY massless pair (s ~ 0) with nonzero helicity-2 content?
    found_massless_h2 = 0
    min_s_with_h2 = np.inf
    for _ in range(trials):
        a = rng.normal(size=3)
        b = a * rng.uniform(0.1, 3) + rng.normal(size=3) * 10 ** rng.uniform(-8, 0)
        S = a + b
        s = (np.linalg.norm(a) + np.linalg.norm(b)) ** 2 - np.linalg.norm(S) ** 2
        tt = _tt_norm(np.outer(a, b) + np.outer(b, a), S) / (np.linalg.norm(a) * np.linalg.norm(b))
        if s < 1e-12 * np.linalg.norm(S) ** 2 and tt > 1e-4:
            found_massless_h2 += 1
        if tt > 1e-4:
            min_s_with_h2 = min(min_s_with_h2, s / np.linalg.norm(S) ** 2)
    # collinear exact case
    tt_col = _tt_norm(np.outer(k, 2 * k) + np.outer(2 * k, k), 3 * k)
    s_col = (np.linalg.norm(k) + np.linalg.norm(2 * k)) ** 2 - np.linalg.norm(3 * k) ** 2
    return {'tt_single_wave': single, 'tt_pair_orthogonal': tt_pair, 's_pair_orthogonal': s_pair,
            'tt_collinear': tt_col, 's_collinear': s_col,
            'massless_pairs_with_h2': found_massless_h2,
            'min_relative_s_with_h2': float(min_s_with_h2)}


def compute_gw170817(f_hz=100.0):
    """Escape (i): Lorentz violation suppressed by (E/E_P)^n. GW170817 bounds
    |c_gw - c|/c to ~1e-15 (Abbott et al. 2017, ApJL 848, L13)."""
    hbar_eV_s = 6.582119569e-16
    E_gw = hbar_eV_s * 2 * np.pi * f_hz
    E_P = 1.220890e28
    return {'E_gw_eV': E_gw, 'ratio_n1': E_gw / E_P, 'ratio_n2': (E_gw / E_P) ** 2,
            'bound': 1e-15}


# =====================================================================
# SUDOKU
# =====================================================================

def run_sudoku_checks(st, hel, gw):
    rows = []

    def add(tid, name, comp, exp, ok):
        rows.append((tid, name, str(comp), str(exp), 'MATCH' if ok else 'CONTRADICTION'))

    add('S1', 'PDTP T^{mu nu} symmetric', st['sym_residual_zero'], True, st['sym_residual_zero'])
    cz = all(c == 0 for c in st['conservation_residuals'])
    add('S2', 'd_mu T^{mu nu} = (EOM) * d^nu f  -> conserved on shell', st['conservation_residuals'], '[0,0,0,0]', cz)
    add('S3', 'vacuum T^{mu nu} = -g eta^{mu nu} (Lorentz-invariant vacuum)',
        st['vacuum_T_is_minus_eta_g'], True, st['vacuum_T_is_minus_eta_g'])
    hyp = [st['sym_residual_zero'], cz, st['vacuum_T_is_minus_eta_g']]
    add('S4', 'all WW hypotheses hold for PDTP as written', '{}/3'.format(sum(hyp)), '3/3', all(hyp))
    add('S5', 'single wave: helicity-2 (TT) part of d_i th d_j th = 0',
        '{:.1e}'.format(hel['tt_single_wave']), '0', hel['tt_single_wave'] < 1e-12)
    add('S6', 'two non-collinear waves: TT part nonzero',
        '{:.3f}'.format(hel['tt_pair_orthogonal']), '> 0', hel['tt_pair_orthogonal'] > 1e-6)
    add('S7', 'that pair is massive (s > 0): a continuum, not a graviton',
        '{:.3f}'.format(hel['s_pair_orthogonal']), '> 0', hel['s_pair_orthogonal'] > 1e-9)
    add('S8', 'collinear (massless) pair: s = 0 and TT = 0',
        '{:.1e}, {:.1e}'.format(hel['s_collinear'], hel['tt_collinear']), '0, 0',
        abs(hel['s_collinear']) < 1e-9 and hel['tt_collinear'] < 1e-9)
    add('S9', 'PDTP as written supplies a massless helicity-2 state (LIGO needs one)',
        '{} found in scan'.format(hel['massless_pairs_with_h2']), '>= 1',
        hel['massless_pairs_with_h2'] >= 1)
    add('S10', 'escape (i): Planck-suppressed LV (n = 1) passes GW170817',
        '{:.1e}'.format(gw['ratio_n1']), '< 1e-15', gw['ratio_n1'] < gw['bound'])
    return rows


def main():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outputs')
    rw = ReportWriter(out_dir, label='t93_weinberg_witten')
    rw.section('T93 -- Weinberg-Witten vs PDTP (CLAUDE OPUS 5.5, Part 163)')
    st, hel, gw = derive_stress_tensor(), compute_helicity(), compute_gw170817()
    for d in (st, hel, gw):
        for k_, v_ in d.items():
            rw.key_value(k_, v_)
    rw.section('Sudoku scorecard')
    rows = run_sudoku_checks(st, hel, gw)
    rw.table(['ID', 'Test', 'Computed', 'Expected', 'Result'], rows, [4, 62, 22, 12, 13])
    n = sum(1 for x_ in rows if x_[4] == 'MATCH')
    rw.key_value('Score', '{} matches, {} contradictions out of {} tests'.format(n, len(rows) - n, len(rows)))
    rw.close()


if __name__ == '__main__':
    main()
