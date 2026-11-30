#!/usr/bin/env python3
"""
t83f_su3_wording.py -- T83 sub-task 83f: "8 gluons", "Wilson loop action"
and kappa_GL claims for the PDTP SU(3) / condensate sector (Part 160)
=========================================================================
Worked by CLAUDE OPUS 5.5 (2026-11-07).

GOAL:
    Test the three claims flagged by T83 finding 8:
      (a) kappa_GL = lambda_L/xi = sqrt(2) ("Type II, Abrikosov flux tubes
          form naturally"), Parts 34/36/37;
      (b) linear confinement from those flux tubes in the PDTP condensate;
      (c) "8 gluons" (spin-1) and "Re Tr(Psi^dag U)/N IS the Wilson loop
          action" for the Part 37 site-field Lagrangian.

EQUATIONS USED:
    Eq 1: Part 36 Eq 5.3: lambda_L^2 = m_cond^2 c / (4 pi K), K = hbar/(4 pi c)
          (rip_square_emergent_phenomena.md) [ASSUMED, as written]
    Eq 2: London depth of a charged condensate: lambda_L^2 = m/(mu0 n q^2)
          https://en.wikipedia.org/wiki/London_penetration_depth [ASSUMED]
    Eq 3: kappa_GL = lambda_L / xi (Ginzburg & Landau 1950) [ASSUMED]
    Eq 4: global vortex-antivortex energy E(d) = 2 * 2 pi K ln(d/xi)
          (neutral superfluid; Kosterlitz-Thouless 1973) [ASSUMED]
    Eq 5: Wilson plaquette Re Tr(U_mu(x) U_nu(x+mu) U_mu^dag(x+nu) U_nu^dag(x))/N
          (Wilson 1974, PRD 10, 2445) [ASSUMED]
    Eq 6: Part 37: L = K Tr[(dU^dag)(dU)] + g Re Tr(Psi^dag U)/3 (CLAUDE.md) [ASSUMED]

ASSUMPTIONS:
    [A1] PDTP's condensate phases (phi, U) carry no gauge charge: no A_mu
         appears in L (CLAUDE.md; T84/Part 159 showed charging phi gives a
         photon mass ~1e27 eV).
    [A2] Numerical SU(3) checks use random matrices (fixed seed 160).

OUTPUT (data only): unit check, limits, invariance residuals, mode count,
    Sudoku scorecard.
"""

import os
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm
from sympy.physics import units as u

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from print_utils import ReportWriter  # noqa: E402

Q_PDTP = 0.0          # gauge charge of the PDTP condensate [A1]


# =====================================================================
# DERIVATIONS
# =====================================================================

def derive_eq53_units():
    """Units of m_cond^2 c / K with K = hbar/(4 pi c) [K: J s / (m/s)]."""
    rhs = (u.kilogram**2 * u.meter / u.second) / (u.joule * u.second / (u.meter / u.second))
    rhs_si = u.convert_to(rhs, [u.kilogram, u.meter, u.second])
    target = u.meter**2
    ok = sp.simplify(rhs_si / target) == 1
    return {'rhs_units': rhs_si, 'is_length_squared': ok}


def derive_london_limit():
    m, mu0, n, q = sp.symbols('m mu0 n q', positive=True)
    lam2 = m / (mu0 * n * q**2)
    return {'lambda2': lam2, 'limit_q0': sp.limit(lam2, q, 0)}


def derive_global_vortex_force():
    K, d, xi = sp.symbols('K d xi', positive=True)
    E = 2 * 2 * sp.pi * K * sp.log(d / xi)
    F = sp.diff(E, d)
    return {'E': E, 'F': F, 'F_far': sp.limit(F, d, sp.oo)}


def derive_local_phase_kinetic():
    """|d(e^{i(alpha(x)+u(x))})/dx|^2 - |d(e^{i u(x)})/dx|^2 for real alpha, u."""
    x = sp.symbols('x', real=True)
    a = sp.Function('alpha', real=True)(x)
    uu = sp.Function('u', real=True)(x)
    def kin(f):
        df = sp.diff(f, x)
        return sp.simplify(df * sp.conjugate(df))
    res = sp.simplify(sp.expand(kin(sp.exp(sp.I * (a + uu))) - kin(sp.exp(sp.I * uu))))
    return {'residual': res}


# =====================================================================
# COMPUTATION (numerical SU(3))
# =====================================================================

def _rand_su3(rng):
    A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    H = (A + A.conj().T) / 2
    H -= np.trace(H) / 3 * np.eye(3)
    return expm(1j * H)


def compute_invariances(seed=160):
    rng = np.random.default_rng(seed)
    # site coupling under a joint LOCAL left rotation V(x) of Psi and U at the same site
    U, P, V = _rand_su3(rng), _rand_su3(rng), _rand_su3(rng)
    site_res = abs(np.trace(P.conj().T @ U) - np.trace((V @ P).conj().T @ (V @ U)))
    # plaquette under link gauge transforms U_l(a->b) -> V_a U V_b^dag
    U1, U2, U3, U4 = (_rand_su3(rng) for _ in range(4))
    Vs = [_rand_su3(rng) for _ in range(4)]
    g = lambda Uab, a, b: Vs[a] @ Uab @ Vs[b].conj().T
    P0 = np.trace(U1 @ U2 @ U3.conj().T @ U4.conj().T)
    P1 = np.trace(g(U1, 0, 1) @ g(U2, 1, 2) @ g(U3, 3, 2).conj().T @ g(U4, 0, 3).conj().T)
    return {'site_joint_local_residual': site_res, 'plaquette_gauge_residual': abs(P0 - P1)}


def compute_adjoint_modes():
    """Gell-Mann matrices T^a = lambda^a/2: count and Tr(T^a T^b) = delta/2."""
    l = np.zeros((8, 3, 3), dtype=complex)
    l[0][0, 1] = l[0][1, 0] = 1
    l[1][0, 1], l[1][1, 0] = -1j, 1j
    l[2][0, 0], l[2][1, 1] = 1, -1
    l[3][0, 2] = l[3][2, 0] = 1
    l[4][0, 2], l[4][2, 0] = -1j, 1j
    l[5][1, 2] = l[5][2, 1] = 1
    l[6][1, 2], l[6][2, 1] = -1j, 1j
    l[7] = np.diag([1, 1, -2]) / np.sqrt(3)
    T = l / 2
    gram = np.array([[np.trace(T[a] @ T[b]).real for b in range(8)] for a in range(8)])
    return {'n_modes': len(T), 'gram_err': float(np.max(np.abs(gram - 0.5 * np.eye(8)))),
            'traceless_err': float(max(abs(np.trace(t)) for t in T))}


def compute_kappa_neutral():
    """kappa_GL = lambda_L/xi with lambda_L from Eq 2 at the PDTP charge q = 0."""
    lam = float('inf') if Q_PDTP == 0 else 1.0 / Q_PDTP
    return {'kappa_GL': lam}


# =====================================================================
# SUDOKU
# =====================================================================

def run_sudoku_checks(e53, lon, gv, loc, inv, adj, kap):
    rows = []

    def add(tid, name, comp, exp, ok):
        rows.append((tid, name, str(comp), str(exp), 'MATCH' if ok else 'CONTRADICTION'))

    add('S1', 'Part 36 Eq 5.3 RHS has units of length^2', e53['rhs_units'], 'm**2',
        e53['is_length_squared'])
    add('S2', 'London depth -> infinity as gauge charge q -> 0', lon['limit_q0'], 'oo',
        lon['limit_q0'] == sp.oo)
    add('S3', 'kappa_GL of the neutral PDTP condensate = sqrt(2)', kap['kappa_GL'],
        '1.414', abs(kap['kappa_GL'] - np.sqrt(2)) < 1e-9)
    add('S4', 'neutral vortex-pair force -> 0 at large d (log potential)', gv['F_far'], 0,
        gv['F_far'] == 0)
    add('S5', 'site model gives linear confinement (constant force)', gv['F'], 'const',
        sp.diff(gv['F'], sp.Symbol('d', positive=True)) == 0)
    add('S6', 'kinetic term invariant under LOCAL phase (gauge symmetry)',
        loc['residual'], 0, loc['residual'] == 0)
    add('S7', 'site coupling Re Tr(Psi^dag U) invariant under joint local V(x)',
        '{:.1e}'.format(inv['site_joint_local_residual']), '< 1e-12',
        inv['site_joint_local_residual'] < 1e-12)
    add('S8', 'Wilson plaquette gauge invariant (lattice Parts 38-41)',
        '{:.1e}'.format(inv['plaquette_gauge_residual']), '< 1e-12',
        inv['plaquette_gauge_residual'] < 1e-12)
    add('S9', 'number of adjoint (NLSM) modes = N^2 - 1 = 8', adj['n_modes'], 8,
        adj['n_modes'] == 8)
    add('S10', 'Tr(T^a T^b) = delta/2, traceless (canonical scalar modes)',
        '{:.1e}, {:.1e}'.format(adj['gram_err'], adj['traceless_err']), '< 1e-12',
        adj['gram_err'] < 1e-12 and adj['traceless_err'] < 1e-12)
    return rows


def main():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outputs')
    rw = ReportWriter(out_dir, label='t83f_su3_wording')
    rw.section('T83f -- SU(3) wording / kappa_GL audit (CLAUDE OPUS 5.5, Part 160)')
    e53, lon, gv = derive_eq53_units(), derive_london_limit(), derive_global_vortex_force()
    loc, inv, adj, kap = (derive_local_phase_kinetic(), compute_invariances(),
                          compute_adjoint_modes(), compute_kappa_neutral())
    rw.key_value('Eq 5.3 RHS units', e53['rhs_units'])
    rw.key_value('London lambda^2', lon['lambda2'])
    rw.key_value('lambda^2 as q -> 0', lon['limit_q0'])
    rw.key_value('neutral vortex pair E(d)', gv['E'])
    rw.key_value('force dE/dd', gv['F'])
    rw.key_value('local-phase kinetic change', loc['residual'])
    for k_, v_ in inv.items():
        rw.key_value(k_, '{:.3e}'.format(v_))
    for k_, v_ in adj.items():
        rw.key_value(k_, v_)
    rw.key_value('kappa_GL (q = 0)', kap['kappa_GL'])
    rw.section('Sudoku scorecard')
    rows = run_sudoku_checks(e53, lon, gv, loc, inv, adj, kap)
    rw.table(['ID', 'Test', 'Computed', 'Expected', 'Result'], rows, [4, 58, 26, 10, 13])
    n = sum(1 for r in rows if r[4] == 'MATCH')
    rw.key_value('Score', '{} matches, {} contradictions out of {} tests'.format(
        n, len(rows) - n, len(rows)))
    rw.close()


if __name__ == '__main__':
    main()
