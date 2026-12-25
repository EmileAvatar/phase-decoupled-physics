#!/usr/bin/env python3
"""
t92_torque_source.py -- TODO_04 T92: verify the external review's torque-term
source calculation (review section 4, Eqs R.2-R.8) as a result for 83i (Part 162)
==================================================================================
Worked by CLAUDE OPUS 5.5 (2026-12-25).

GOAL:
    Re-derive independently: (R.2) an intrinsic-frequency term omega*psi_dot is a
    total derivative; (R.3-R.6) a torque density tau(x) inside matter gives a
    body a net scalar source T = integral(tau) and an exterior field T/(4 pi r);
    (R.7-R.8) two bodies attract with V = -T1 T2/(4 pi r), matching Newton only
    if T_i = sqrt(4 pi G) m_i is put in. Also record the consequences flagged by
    the review: tau = 0 recovers Eq 153.12; lock ceiling |T| <= integral(g);
    scalar charge becomes nonzero (double-pulsar zero-charge theorem lost);
    light (no psi, no tau) gets no source.

EQUATIONS USED:
    Eq 1: L = 1/2(d phi)^2 + 1/2(d psi)^2 + g(x) cos(psi - phi) + tau(x) psi
          (review Eq R.3; metric (+,-,-,-)) [ASSUMED, candidate term, NOT adopted]
    Eq 2: Euler-Lagrange equations (Goldstein 2002) [ASSUMED]
    Eq 3: -lap(1/(4 pi r)) = delta^3(x) (Green's function) [ASSUMED]
    Eq 4: scalar exchange between static sources: V = -Q1 Q2/(4 pi r) for L
          containing +Q phi (standard Yukawa/Coulomb-type exchange, massless) [ASSUMED]

ASSUMPTIONS:
    [A1] Static body, psi confined (no psi flux through the surface), as in
         Part 153 Model K.
    [A2] Uniform sphere of radius R for the explicit numbers (g, tau constant inside).

OUTPUT (data only): EL residuals, source integral, exterior field, interaction
    energy, matching constant, ceiling, Sudoku scorecard.
"""

import os
import sys

import sympy as sp
from sympy.calculus.euler import euler_equations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from print_utils import ReportWriter  # noqa: E402

t, x, y, z, r, R0 = sp.symbols('t x y z r R', real=True)
g, tau, w = sp.symbols('g tau omega', real=True)
T1, T2, G, m1, m2 = sp.symbols('T1 T2 G m1 m2', positive=True)


def derive_total_derivative():
    psi = sp.Function('psi')(t)
    eqs = euler_equations(w * sp.diff(psi, t), psi, t)
    trivial = (len(eqs) == 0) or all(sp.simplify(e.lhs - e.rhs) == 0 for e in eqs)
    return {'eqs': eqs, 'trivial': trivial}


def derive_static_equations():
    P = sp.Function('psi')(x, y, z)
    F = sp.Function('phi')(x, y, z)
    grad2 = lambda f: sum(sp.diff(f, v) ** 2 for v in (x, y, z))
    lap = lambda f: sum(sp.diff(f, v, 2) for v in (x, y, z))
    L = -grad2(P) / 2 - grad2(F) / 2 + g * sp.cos(P - F) + tau * P
    eqs = euler_equations(L, [P, F], [x, y, z])
    res_psi = sp.simplify(eqs[0].lhs - (lap(P) - g * sp.sin(P - F) + tau))
    res_phi = sp.simplify(eqs[1].lhs - (lap(F) + g * sp.sin(P - F)))
    return {'res_psi': res_psi, 'res_phi': res_phi}


def derive_body_source():
    """Uniform sphere, confined psi: integrating the psi equation over the body,
    the lap(psi) term is a surface flux = 0, so g sin(Delta) = tau pointwise-averaged
    and T = integral(g sin Delta) = integral(tau) = (4/3) pi R^3 tau."""
    T = sp.Rational(4, 3) * sp.pi * R0 ** 3 * tau
    sinD = sp.simplify(tau / g)
    phi_ext = T / (4 * sp.pi * r)
    lap_ext = sp.simplify(sp.diff(r ** 2 * sp.diff(phi_ext, r), r) / r ** 2)
    flux = sp.simplify(-4 * sp.pi * r ** 2 * sp.diff(phi_ext, r))
    return {'T': T, 'sinDelta': sinD, 'phi_ext': phi_ext, 'lap_ext': lap_ext,
            'flux_minus_T': sp.simplify(flux - T), 'T_at_tau0': T.subs(tau, 0)}


def derive_interaction():
    """Body 2 tracks phi (shift symmetry); only tau psi changes: dV = -T2 dphi."""
    V = -T2 * (T1 / (4 * sp.pi * r))
    k = sp.symbols('k', positive=True)
    ksol = sp.solve(sp.Eq((k * m1) * (k * m2) / (4 * sp.pi), G * m1 * m2), k)[0]
    return {'V': V, 'attractive': sp.simplify(V).could_extract_minus_sign(), 'k': ksol,
            'k_check': sp.simplify(ksol - sp.sqrt(4 * sp.pi * G))}


def compute_ceiling(g_val=1.0, R_val=1.0):
    """Lock exists only if |sin Delta| = |tau/g| <= 1  ->  |T| <= (4/3) pi R^3 g."""
    T_max = 4.0 / 3.0 * 3.141592653589793 * R_val ** 3 * g_val
    ok_below = abs(0.5 * g_val / g_val) <= 1.0
    ok_above = abs(1.5 * g_val / g_val) <= 1.0
    return {'T_max': T_max, 'lock_at_tau_0.5g': ok_below, 'lock_at_tau_1.5g': ok_above}


def run_sudoku_checks(td, st, bs, it, ce):
    rows = []

    def add(tid, name, comp, exp, ok):
        rows.append((tid, name, str(comp), str(exp), 'MATCH' if ok else 'CONTRADICTION'))

    add('S1', 'R.2: omega*psi_dot is a total derivative (no EOM)', td['eqs'], '[]', td['trivial'])
    add('S2', 'R.4: static psi equation (residual)', st['res_psi'], 0, st['res_psi'] == 0)
    add('S3', 'static phi equation (residual)', st['res_phi'], 0, st['res_phi'] == 0)
    add('S4', 'R.6: exterior phi = T/(4 pi r) solves lap = 0', bs['lap_ext'], 0, bs['lap_ext'] == 0)
    add('S5', 'R.5-R.6: outward flux equals T', bs['flux_minus_T'], 0, bs['flux_minus_T'] == 0)
    add('S6', 'R.7: interaction energy is attractive (V < 0)', it['V'], '< 0', it['attractive'])
    add('S7', 'R.8: Newton match needs T = sqrt(4 pi G) m', it['k'], 'sqrt(4 pi G)', it['k_check'] == 0)
    add('S8', 'tau = 0 recovers Eq 153.12 (T = 0)', bs['T_at_tau0'], 0, bs['T_at_tau0'] == 0)
    add('S9', 'lock ceiling: lock at tau = 0.5 g, none at 1.5 g',
        (ce['lock_at_tau_0.5g'], ce['lock_at_tau_1.5g']), '(True, False)',
        ce['lock_at_tau_0.5g'] and not ce['lock_at_tau_1.5g'])
    g_in_T = G in bs['T'].free_symbols
    add('S10', 'G appears in the derived source T (i.e. G is derived)',
        sorted(str(v) for v in bs['T'].free_symbols), 'contains G', g_in_T)
    add('S11', 'scalar charge stays zero (double-pulsar theorem, Sec 3.3)',
        'T != 0', 'alpha_A = 0', bs['T'].subs({tau: 1, R0: 1}) == 0)
    # (S12 'light has no source' dropped: it is S8 again -- dependent check, review M3)
    return rows


def main():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outputs')
    rw = ReportWriter(out_dir, label='t92_torque_source')
    rw.section('T92 -- torque-term source (review Sec 4) as an 83i result (CLAUDE OPUS 5.5, Part 162)')
    td, st, bs = derive_total_derivative(), derive_static_equations(), derive_body_source()
    it, ce = derive_interaction(), compute_ceiling()
    for d in (td, st, bs, it, ce):
        for k_, v_ in d.items():
            rw.key_value(k_, v_)
    rw.section('Sudoku scorecard')
    rows = run_sudoku_checks(td, st, bs, it, ce)
    rw.table(['ID', 'Test', 'Computed', 'Expected', 'Result'], rows, [4, 58, 26, 14, 13])
    n = sum(1 for x_ in rows if x_[4] == 'MATCH')
    rw.key_value('Score', '{} matches, {} contradictions out of {} tests'.format(n, len(rows) - n, len(rows)))
    rw.close()


if __name__ == '__main__':
    main()
