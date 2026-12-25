#!/usr/bin/env python3
"""
t83g_ppn_provenance.py -- T83 sub-task 83g: where does PDTP's PPN gamma = 1
come from? (Part 161)
==========================================================================
Worked by CLAUDE OPUS 5.5 (2026-11-30).

GOAL:
    Audit the three routes by which PDTP docs claim PPN gamma = 1:
      Route 1 (Part 3, hard_problems.md 2.6-2.7, 2.11): one density factor
              rho0(1 + kappa U) multiplying both g00 and g_ij, kappa = -2.
      Route 2 (Part 73, emergent_metric.md 3.2): acoustic metric with the
              "river model" inflow v = sqrt(2GM/r) = Painleve-Gullstrand
              Schwarzschild.
      Route 3 (Part 112, ppn_tan.md 2.3): g00 = -alpha^2 with the optical
              prescription g_ij = delta/alpha^2.
    and compare with T24 (gr_reverse_pdtp.md: scalar PDTP gives gamma != 1).

EQUATIONS USED:
    Eq 1: PPN weak field g00 = -(1 - 2U), g_ij = (1 + 2 gamma U) delta_ij
          https://en.wikipedia.org/wiki/Parameterized_post-Newtonian_formalism [ASSUMED]
    Eq 2: isotropic Schwarzschild g00 = -((1-U/2)/(1+U/2))^2, g_ij = (1+U/2)^4
          (Weinberg 1972; Will 2014) [ASSUMED]
    Eq 3: PDTP static vacuum field equation lap(phi) = 0 (CLAUDE.md, g = 0
          exterior, Part 153) [ASSUMED]
    Eq 4: Part 73 river profile v = sqrt(2GM/r), v = (hbar/m_cond) d phi/dr
          (Hamilton & Lisle 2008; Visser 1998) [ASSUMED, as imported]
    Eq 5: light speed in a static isotropic metric v_light = sqrt(-g00/g_ii);
          effective index n = 1/v_light = 1 + (1 + gamma) U  [ASSUMED, standard]
    Eq 6: deflection theta = (1 + gamma)/2 * 4GM/(b c^2) (Will 2014) [ASSUMED]

ASSUMPTIONS:
    [A1] First post-Newtonian order (linear in U) unless stated.
    [A2] alpha^2 = 1 - 2U is the g00 identification used by Part 112.

OUTPUT (data only): gamma per route, Laplacian residuals, deflections,
    Sudoku scorecard.
"""

import os
import sys

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from print_utils import ReportWriter  # noqa: E402

U, r = sp.symbols('U r', positive=True)
kappa = sp.symbols('kappa', real=True)
THETA_GR_ARCSEC = 1.7505          # GR solar-limb deflection (Will 2014)
CASSINI = 2.3e-5                  # |gamma - 1| bound (Bertotti et al. 2003)


# =====================================================================
# DERIVATIONS
# =====================================================================

def derive_route1_conformal():
    """One factor (1 + kappa U) on both g00 and g_ij; kappa fixed by g00."""
    k = sp.solve(sp.Eq(-(1 + kappa * U), -(1 - 2 * U)), kappa)[0]
    gij = sp.expand(1 + k * U)
    gamma = sp.simplify((gij - 1) / (2 * U))
    return {'kappa': k, 'g_ij': gij, 'gamma': gamma}


def derive_isotropic_schwarzschild():
    g00 = sp.series(-((1 - U / 2) / (1 + U / 2)) ** 2, U, 0, 2).removeO()
    gij = sp.series((1 + U / 2) ** 4, U, 0, 2).removeO()
    c00 = sp.expand(g00 + 1).coeff(U, 1)       # +2  (g00 = -1 + 2U)
    cij = sp.expand(gij - 1).coeff(U, 1)       # +2  (g_ij = 1 + 2U)
    # a single density factor (1 + kU) multiplies BOTH as +k (g00 -> -(1+kU))
    # so it needs -k = c00 and k = cij simultaneously:
    consistent = sp.solve([sp.Eq(-kappa, c00), sp.Eq(kappa, cij)], kappa)
    return {'g00': g00, 'g_ij': gij, 'single_factor_solution': consistent}


def derive_route2_profiles():
    lap = lambda f: sp.simplify(sp.diff(r ** 2 * sp.diff(f, r), r) / r ** 2)
    phi_pdtp = 1 / r                        # vacuum solution
    phi_river = sp.sqrt(r)                  # v ~ dphi/dr ~ r^(-1/2)
    v_pdtp = sp.diff(phi_pdtp, r)
    v_river = sp.diff(phi_river, r)
    exp_pdtp = sp.simplify(r * sp.diff(sp.log(v_pdtp ** 2), r))     # power of r in v^2
    exp_river = sp.simplify(r * sp.diff(sp.log(v_river ** 2), r))
    return {'lap_pdtp': lap(phi_pdtp), 'lap_river': lap(phi_river),
            'v2_power_pdtp': exp_pdtp, 'v2_power_river': exp_river}


def derive_route3_prescriptions():
    out = {}
    for name, gii in (('scalar', sp.Integer(1)),
                      ('acoustic', 1 / sp.sqrt(1 - 2 * U)),
                      ('optical', 1 / (1 - 2 * U))):
        n = sp.series(1 / sp.sqrt((1 - 2 * U) / gii), U, 0, 2).removeO()
        out[name] = {'n': n, 'gamma': sp.simplify(sp.expand(n - 1).coeff(U, 1) - 1)}
    return out


# =====================================================================
# COMPUTATION
# =====================================================================

def compute_deflections(pres):
    return {k: float((1 + v['gamma']) / 2 * THETA_GR_ARCSEC) for k, v in pres.items()}


# =====================================================================
# SUDOKU
# =====================================================================

def run_sudoku_checks(r1, iso, r2, pres, defl):
    rows = []

    def add(tid, name, comp, exp, ok):
        rows.append((tid, name, str(comp), str(exp), 'MATCH' if ok else 'CONTRADICTION'))

    add('S1', 'Route 1 (Part 3): single density factor gives gamma = 1',
        r1['gamma'], 1, r1['gamma'] == 1)
    add('S2', 'Route 1 2.11: isotropic Schwarzschild = one density factor',
        iso['single_factor_solution'], 'a kappa', iso['single_factor_solution'] != [])
    add('S3', 'PDTP static vacuum profile phi ~ 1/r solves lap(phi) = 0',
        r2['lap_pdtp'], 0, r2['lap_pdtp'] == 0)
    add('S4', 'Route 2 (Part 73): river profile phi ~ sqrt(r) solves lap = 0',
        r2['lap_river'], 0, r2['lap_river'] == 0)
    add('S5', 'PDTP vacuum flow v^2 ~ r^-4 (second order in U, no 1PN)',
        r2['v2_power_pdtp'], -4, r2['v2_power_pdtp'] == -4)
    add('S6', 'Route 3: g_ij = delta -> gamma = 0 (T24 / Part 103)',
        pres['scalar']['gamma'], 0, pres['scalar']['gamma'] == 0)
    add('S7', 'Route 3: g_ij = delta/alpha -> gamma = 1/2 (Part 101)',
        pres['acoustic']['gamma'], '1/2', pres['acoustic']['gamma'] == sp.Rational(1, 2))
    add('S8', 'Route 3: g_ij = delta/alpha^2 -> gamma = 1 (Part 112 arithmetic)',
        pres['optical']['gamma'], 1, pres['optical']['gamma'] == 1)
    gammas = {pres[k]['gamma'] for k in pres}
    add('S9', 'gamma set by the g_ij prescription (3 choices -> 3 values)',
        sorted(gammas), '3 distinct', len(gammas) == 3)
    add('S10', 'scalar deflection = half GR (0.875 arcsec)',
        '{:.4f}'.format(defl['scalar']), '0.8753',
        abs(defl['scalar'] / (THETA_GR_ARCSEC / 2) - 1) < 1e-9)
    derived = [pres['scalar']['gamma']]          # only the Lagrangian-fixed case (T24)
    add('S11', 'a Lagrangian-DERIVED gamma passes Cassini |gamma-1| < 2.3e-5',
        derived, '1', any(abs(float(g) - 1) < CASSINI for g in derived))
    return rows


def main():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outputs')
    rw = ReportWriter(out_dir, label='t83g_ppn_provenance')
    rw.section('T83g -- PPN gamma = 1 provenance audit (CLAUDE OPUS 5.5, Part 161)')
    r1, iso = derive_route1_conformal(), derive_isotropic_schwarzschild()
    r2, pres = derive_route2_profiles(), derive_route3_prescriptions()
    defl = compute_deflections(pres)
    for k_, v_ in r1.items():
        rw.key_value('Route 1 ' + k_, v_)
    for k_, v_ in iso.items():
        rw.key_value('isotropic Schwarzschild ' + k_, v_)
    for k_, v_ in r2.items():
        rw.key_value('Route 2 ' + k_, v_)
    for k_, v_ in pres.items():
        rw.key_value('Route 3 {} n_light'.format(k_), v_['n'])
        rw.key_value('Route 3 {} gamma'.format(k_), v_['gamma'])
        rw.key_value('Route 3 {} deflection [arcsec]'.format(k_), defl[k_])
    rw.section('Sudoku scorecard')
    rows = run_sudoku_checks(r1, iso, r2, pres, defl)
    rw.table(['ID', 'Test', 'Computed', 'Expected', 'Result'], rows, [4, 60, 22, 12, 13])
    n = sum(1 for x in rows if x[4] == 'MATCH')
    rw.key_value('Score', '{} matches, {} contradictions out of {} tests'.format(
        n, len(rows) - n, len(rows)))
    rw.close()


if __name__ == '__main__':
    main()
