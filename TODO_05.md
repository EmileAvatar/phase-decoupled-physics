# TODO_05 — Lambda-Locking Deep Dive and Multi-Medium Framework

**Type:** Extended investigation — Lambda mechanism + multi-condensate structure
**Date opened:** 2026-07-04
**Source notes:** `docs/fable_notes/` (Fable session notes + DESI update, 2026-07-02/04)
**Previous roadmaps:** [TODO_01.md](TODO_01.md) (Parts 1-41) |
[TODO_02.md](TODO_02.md) (Parts 42-76) | [TODO_03.md](TODO_03.md) (Parts 77-83+) |
[TODO_04.md](TODO_04.md) (Parts 84-120+)

---

## Overview

Two investigation threads opened by Fable session notes (2026-07-02) and DESI
DR2 data analysis (2026-07-04):

**Thread A — Lambda-Locking Deep Dive (T46 extended)**
T46 (Part 119) proved phi_- = pi/2 is the true vacuum and derived the thawing EOS
w = -1+2*eps. The magnitude problem remains: the causal-sync ansatz
phi_minus_vac ~ H/omega_gap predicts (H_0/omega_gap)^2 ~ 1.4e-122, matching the
observed Lambda ratio within factor ~2. DESI DR2 adds empirical targets:
w_0 ~ -0.7, w_a ~ -1 (contested), dark energy peak at z ~ 0.5.

**Thread B — Multi-Medium Framework**
PDTP has at least three interpenetrating condensates (gravitational, EM, QCD).
The stiffness ratios between them are hard predictions, not free parameters.
Key open questions: Dvali-Gomez criticality as an attractor, QCD stiffness
cross-check, cross-medium coupling Sudoku, and weak-force placement.

**Thread C — Relative Entropy as Bridge to Einstein Equations**
External ChatGPT-session proposal (`docs/fable_notes/fable notes to check 02.md`,
2026-07-08): derive a relative-entropy functional directly from the phase mismatch
Delta_theta = psi - phi (candidate S_rel ~ 1 - cos(Delta_theta) = 1 - V/g), rather
than assuming an entropy-area law, then chain phase mismatch -> relative entropy ->
area variation -> Einstein equations (mirroring a recent semiclassical-gravity-from-
relative-entropy paper). NOTE: Part 86 already derived a DIFFERENT entropy-area law
(S_PDTP = k_B*ln(2)*A/a_0^2, lattice cell counting) and used Jacobson's argument to
recover full nonlinear GR at a_0 = 1.665*l_P — the ChatGPT session did not have
access to this. **UPDATE (Parts 126+127, 2026-07-08):** the prerequisite check
(Part 126) found the two are NOT complementary in the way hoped — S_rel cannot derive
an area law without the same postulate Part 86 already made. But pursuing the
rescoped question anyway (Part 127) found something real: phi_-'s own dynamics at
the horizon, combined with CP symmetry already established in Part 125, EXACTLY
reproduce the ln(2)-per-cell entropy Part 86 had to assume. Thread C is now closed
with a net positive (if modest) result. See T60 below for both findings.

**Thread D — Millennium Prize Problem Connections**
Opened 2026-07-11 after reviewing an external paper that misappropriated the
Yang-Mills Millennium Problem's name (see `docs/technical/The Seven Millennium Prize
Problems.md` for the full reference doc). Of the seven problems, three (P vs NP, Hodge
Conjecture, Birch-Swinnerton-Dyer) have no plausible PDTP connection and are not filed
as TODO items. Four have at least an indirect link worth a scoping look: Riemann
Hypothesis (dormant TODO_03 Category H), Yang-Mills mass gap (PDTP's own internal
"mass gap" language vs. the actual axiomatic QFT problem — needs an explicit
non-overclaiming statement), Navier-Stokes (superfluid condensate analogy, likely
negative), and the Poincaré Conjecture's solution METHOD (Ricci flow with surgery) as
a possible tool, not the theorem itself, for PDTP's topological-defect stability
questions.

---

## Open Items — Quick Reference

New additions go on top. One line per item. Full details below.

> **PAUSED 2026-12-25 (user-approved, external review docs/research/pdtp_review_and_suggestions.md §9):** T85–T90 build on
> parts that may change. Do not work them until TODO_04 T91–T94 are answered.

- [ ] T99 — Slow giant waves: dark energy vs dark matter (user question 2026-12-29). The same kind of scalar wave acts as dark energy if it swings slower than the cosmic expansion (m < H) and as dark matter if faster (m ≫ H, oscillation averages to w = 0). PDTP's φ₋ sits at the boundary: m/H₀ = 3√ε₀ ≈ 0.92 (Eq 119.1), wavelength c/m ≈ 1.5×10²⁶ m (~16 Gly), energy ħm ≈ 10⁻³³ eV. Check: (a) does φ₋ cross into oscillation (m > H) in the future, i.e. does PDTP dark energy decay into a dark-matter-like component; (b) could a second, faster PDTP wave (another condensate mode, ultralight/fuzzy DM, m ~ 10⁻²² eV) be the dark matter instead of or alongside Part 116's Planck vortex relics; (c) an oscillating field coupled to light gives an OSCILLATING birefringence (days–years), a different signature from T98's steady late-time twist [PENDING, SPEC, LOW-MEDIUM, filed 2026-12-29; links TODO_04 T98, Parts 116/119/157, docs/research/cosmic_birefringence_possum_note.md]
- [ ] T90 — Multiple fields, not just spacetime: roadmap mapping the SM's "one field per particle" onto PDTP (user question 2026-11-30). PDTP has φ, ψᵢ per particle, φ_b/φ_s, SU(3) U; LACKS photon, W/Z, neutrinos; gluons are spin-0 (Part 160). Check in detail: T57 S1–S4 (derive condensate–condensate suppression), T58 (does m_P/m_cond_EM reproduce the 10³⁶ ratio as output?), T88 2-D scan with an EM knob, photon placement (T58 vs T85 option E), neutrinos (untracked until now) [PENDING, SPEC, MEDIUM, filed 2026-11-30; see docs/research/multi_field_roadmap_note.md]
- [ ] T89 — π in the Mandelbrot set ↔ PDTP phase slips: Boll's π (steps×ε → π at the neck, steps×√ε → π at the cusp; Klebanoff 2001) comes from a saddle-node "ghost" bottleneck, an arctan integral. The Adler locking equation dΔ/dt = Δω − g sin Δ has the same bottleneck: slip period 2π/√(Δω²−g²) → π√2/√(gε) (numerically verified). Check in detail: overdamped vs PDTP's second-order dynamics; whether Prediction 16's ν = 1/2 is this same saddle-node; derive Adler from a PDTP Lagrangian (needs T83i); Josephson/JPD link; log–log graph [PENDING, SPEC, LOW-MEDIUM, filed 2026-11-30; see docs/research/mandelbrot_bottleneck_note.md]
- [ ] T88 — Concordance scan (brute-force parameter scan / global fit) tool. FIRST RUN DONE 2026-11-07 (CLAUDE OPUS 5.5, 10/12): PDTP's single knob ω = m_cond c²/ℏ swept over 70 decades against a frozen list (G, dark-energy scale, Λ, QCD σ, Hubble shift, Turing/Eöt-Wash). G pins Planck; the dark-energy line is a built-in copy of G; the Λ line is flat (Part 115); QCD crosses 19.5 decades lower (two-condensate); Hubble 58.9 decades lower. No single-knob concordance. Chance 3-way concordance = 6×10⁻⁴, so a future real one would be significant. Visual by-product: Eöt-Wash edge 0.3 decades from Planck (27 μm target if T87 finds a band). OPEN: rerun with a second, genuinely free frequency (T83i / T87), as a 2-D map; candidate second knob from T90/T58: the EM condensate scale m_cond_EM [IN PROGRESS, SPEC, MEDIUM; see docs/research/concordance_scan.md, plot assets/images/t88_concordance_scan.png]
- [ ] T87 — Turing morphogenesis (reaction–diffusion) in PDTP: spacetime φ and matter ψ as Turing's two "substances" (user's framing). Self cos-coupling between neighbouring cells = the spreading/stiffness term; cross cos(ψ−φ) = the reaction term. First pass: plain PDTP CANNOT make Turing patterns, because one Lagrangian gives a symmetric coupling (b = c = g), and Turing's finite-wavelength case needs bc < 0 (his eq. 9.4). PDTP sits exactly on his boundary bc = ad (the Goldstone mode). Two-phase Jeans is long-wave, not a finite-k band. To investigate: add matter's intrinsic frequency (T83i/T52, Kuramoto), expansion overdamping D = c²/3H, and the two-phase sign structure; look for a finite-k band and a preferred cosmic spacing. Ticking-frequency scan (t87_turing_scales.py, 12/12): E_Λ = ℏ√(ω_P·H_Λ)(3/8π)^¼ = 2.25 meV; a Planck-rate reaction with Hubble damping would give spacing √(ℓ_P R_H/3) = 27 μm, ~3× below the 88 μm dark-energy length, at the Eöt-Wash 52 μm frontier (dimensional only) [PENDING, SPEC, LOW-MEDIUM, filed 2026-11-07; see docs/research/turing_morphogenesis_note.md]
- [ ] T86 — B-meson b → sμμ anomaly (LHCb, PRL 137, 021802, 2026: decay rate too low, P5′/A_FB angles off; ~4σ, global fits ~4–5σ; "4.8σ" quoted in a Sabine Hossenfelder video, source unverified). Initial note says PDTP cannot explain it now: gravity is ~10³⁷ too weak, there is no flavour change, and the weak/QCD sectors are undeveloped. CONSISTENT with Part 51 lepton universality (R(K) resolved to SM in 2022; the surviving anomaly looks lepton-universal). Revisit after T59 + T85; watch item if it reaches 5σ [PENDING, SPEC, LOW PRIORITY, filed 2026-11-07; see docs/research/b_meson_anomaly_note.md; related speculative note on quark↔lepton conversion: docs/research/quark_lepton_twist_note.md]
- [ ] T85 — SU(3) Z₃ target: alternative postulates B/C/D (kept open by user instruction after T83e/Part 158 downgraded Part 37's Z₃ vortices). B: adjoint coupling |Tr(Ψ†U)|² (Z₃-invariant; loses the U(1) limit; 3 degenerate vacua → domain walls). C: co-rotating matter, (U,Ψ)~(ωU,ωΨ) as a discrete gauge redundancy (keeps every CLAUDE.md equation; quark = joint matter+condensate twist). D: U(3) target (semi-superfluid strings, Balachandran–Digal–Matsuura 2006; extra massless U(1) = SM tension). E (added 2026-11-07, Part 160/T83f): GAUGE the SU(3) (D_μU = ∂_μU − ig_sA_μU + Yang–Mills term) → genuine spin-1 gluons, meaningful κ_GL, Part 37 = lattice model; cost: new field + coupling g_s. Each is structural: plan + approval before adopting [PENDING, SPEC, MEDIUM, filed 2026-10-17; see docs/research/su3_z3_target_audit.md §3. Also prerequisite for the speculative "quark/lepton = twist type" idea, docs/research/quark_lepton_twist_note.md]
- [x] T84 — Primordial magnetic fields from a PDTP phase transition? **DONE — NO-GO (Part 159, 2026-11-07, CLAUDE OPUS 5.5, 11/16 Sudoku).** (a) charged φ → photon mass ×10⁴¹ over bound; (b) f(φ)F² breaks the shift symmetry, (b′) f(ψ−φ)F² bounded; (c) axion-type φ·E·B allowed (g ~ 2×10⁻²² GeV⁻¹) but amplification N = θ_CB = αΔφ/4π, independent of f_φ; KZ Δφ≈2π → N≈0.004 (needs ≥1722 rad coherent). By-product: static PDTP vacuum → zero cosmic birefringence (vs 0.34° 3.6σ hint); spinning vacuum excluded (θ~10⁵⁷ rad). Added as falsifiable_predictions.md Prediction 17 (user-approved 2026-11-07). See docs/research/pmf_pdtp_scoping.md. Original filing: Jedamzik, Pogosian & Abel (Nature Astronomy 2025, arXiv:2503.09599) find a 1.8–3σ preference for ~5–10 pG primordial fields that partly ease the Hubble tension (H₀ 67.88 → 69.93), but the fields' origin is open. Scope whether PDTP's Kibble–Zurek vortex transition (Part 116) could seed them, Vachaspati-style. BLOCKER: φ is the gravitational phase with no electromagnetic coupling, so this needs a new term (overlaps T57). Also wait for T83i, which re-establishes how matter sources gravity [PENDING, SPEC, LOW PRIORITY, filed 2026-10-17; mainstream summary in hubble_tension_analysis.md §1.3]
- [ ] T72 — Reconcile Part 94's g=omega_gap (linear, from Part 34's
  condensate self-consistency) against Part 99's pendulum equation, which
  implies g=omega_gap^2/2 (quadratic, from linearizing d^2Delta/dt^2=
  -2g*sin(Delta) near Delta=0 and calling the result "omega_gap", Part
  113 lines 46/228/234/237). These cannot both hold generally for the
  same g and omega_gap -- surfaced while auditing Part 113 for T68, but
  a SEPARATE question from T68's own SI-dimension scope (this is about
  whether two same-named quantities are the same NUMBER, not about units).
  Needs Part 34 (`condensate_selfconsist.py`) read directly to see if its
  self-consistency argument independently forces the two frequencies
  equal, or whether they are actually different physical frequencies that
  happen to share a name [PENDING, filed 2026-09-06; see docs/research/
  g_units_audit_scoping.md Sec 7e]
- [x] T68 — Resolve g's units project-wide (1/s vs 1/s^2): Parts 33/94 use g as
  a frequency (t_P=1/g, E_P=hbar*g); T51/Part128 independently derived [g]=1/s^2
  from the field equation's own structure. Part 62's phi_- mass formula uses the
  frequency convention directly; applying T51's fix moves its Earth-surface
  prediction by ~42 orders of magnitude (105 eV -> ~1e14 GeV) -- THIS SPECIFIC
  NUMBER FLAGGED, does not reproduce on a first-pass hand check (~21-22 OoM
  found instead; see scoping doc Sec 5). Two "correct" candidates (omega_gap^2
  vs Part 119's g_dyn) already differ by ~60 OoM for a neutron-star context.
  Touches Parts 33/61/62/94/96/113/117-119/128 -- bigger than any single
  T-item, needs its own dedicated pass [IN PROGRESS, HIGH -- blocks any
  numerical phi_- local-mass prediction; filed 2026-08-09 from TODO_04 T18;
  Step 1 (enumeration) done 2026-09-06, found a 3rd candidate hypothesis
  (natural-units-vs-SI conversion slip, not necessarily two distinct physical
  couplings) plus a Sudoku blind-spot (internal-consistency checks can PASS
  even with the wrong absolute units). CONFIRMED same day: SymPy re-derivation
  of the field equation's dimension (full SI, both terms of box(phi) verified
  independently) shows [g] = 1/length^2, NOT 1/time^2 as Part 128 stated --
  g = omega_gap^2/c^2, not omega_gap^2 alone. Part 128's own Lambda_obs match
  (1.000000, 12/12 Sudoku) is UNAFFECTED -- its working formula already
  carries the missing /c^2 elsewhere in its structure. Parts 33/94/95/128
  checked off. SAME bug found+fixed in Part 61/62 (reversed_higgs.py):
  corrected phi_- local mass E_rest=hbar*omega_gap*sqrt(2*Phi), exactly
  sqrt(omega_gap)~4.3e21 above the code's original ~105 eV, giving
  ~4.5e14 GeV at Earth's surface -- BOTH endpoint numbers already on
  record were right, only the "~42 orders" swing label was wrong (actual:
  21.6 orders). Downstream consequence flagged: falsifiable_predictions.md
  Eq F.12 (hollow-shell test) needs updating once the checklist closes
  (own plan-first pass required, not done yet). Part 117 CLEAR (no bug,
  independently confirms [g]=1/length^2). Part 119/128's g_dyn RESOLVED:
  traces to the SAME missing-c^2 bug at its root in Part 99's Eq 99.1
  (SymPy-verified); g_dyn = c^2 x bare coupling; its own number and Part
  119's results UNCHANGED; T51's g_Lambda != g_dyn finding UNAFFECTED
  (shared mislabeling cancels in the ratio). **CENTRAL AUDIT QUESTION
  RESOLVED: one global units bug (Hypothesis 1), not two distinct
  physical couplings, confirmed across 3 independent chains (Part 62
  local mass, Part 128 Lambda, Part 99/119 g_dyn).** Parts 96/113/131
  closed (confirmatory, as expected -- Part 131's "~42 orders" corrected
  to 21.6 at the source). CHECKLIST COMPLETE 9/9. One new, narrower,
  separate question surfaced (Part 94's g=omega_gap vs Part 99's implied
  g=omega_gap^2/2) -- filed separately as T72. See docs/research/
  g_units_audit_scoping.md Sec 7a-7e]
- [ ] T67 — Galactic disk "flapping" as DM-wake phenomenology: Milky Way warp actively driven by Magellanic Cloud dark-matter wake (Weinberg & Blitz 2006); initial findings written up with a tiered, honestly-scoped PDTP connection (structural compatibility / open question re: Part 116 topological DM / speculative variable-c wake idea stacked on T57) [PENDING, LOW PRIORITY, filed 2026-08-05; see docs/research/galactic_disk_dynamics_note.md]
- [ ] T64 — Poincaré/geometrization method scoping: could Ricci-flow-with-surgery-style geometric relaxation inform PDTP's own condensate-defect stability analysis (e.g. Hopf-link vs Y-junction energy comparison, Part 106)? Tool, not theorem -- Poincaré itself has no direct PDTP content [PENDING, SPEC, LOW PRIORITY]
- [ ] T63 — Navier-Stokes / superfluid condensate scoping: does PDTP's Gross-Pitaevskii-style condensate description have any bearing on classical NS existence/smoothness, or is this purely a loose analogy? Expected NEGATIVE (different equations/regime) but must be stated explicitly, not just assumed. UPDATE 2026-09-10: user flagged a Sabine Hossenfelder video on OpenAI's claimed Navier-Stokes progress reportedly using "a value 0 or a vortex" to address the singularity issue -- when picked up, check this specific claim (source video/paper TBD) against both standard NS math and PDTP's vortex-core treatment (Part 33 winding, healing length xi) as a concrete first test case [PENDING, SPEC, LOW PRIORITY]
- [ ] T62 — Yang-Mills mass gap non-overclaiming statement: PDTP has internal "mass gap" results (m^2=2g for phi_-, omega_gap) and runs actual lattice SU(3) gauge theory (Parts 37-41) -- write an explicit scoping note distinguishing these from the axiomatic Clay Millennium Problem (rigorous QFT construction + gap proof), so PDTP never overclaims here the way the external paper reviewed 2026-07-11 did [PENDING, MEDIUM -- integrity/scoping task, not new physics]
- [ ] T61 — Riemann Hypothesis connection revisit: TODO_03 Category H (H1-H4) is dormant SPECULATION with no calculation started; consolidate references with the new Millennium Problems doc; scope whether any PDTP structure (condensate mode density, phase spectrum) could relate to zeta zero statistics (Hilbert-Polya style) -- low priority, no concrete starting point identified yet [PENDING, SPEC, LOW PRIORITY]
- [x] T60 — Relative entropy from phase mismatch: **DONE (Part 126 + Part 127, Phase 94-95, 2026-07-08).** Task 3 (prereq check): S_rel=1-alpha is NOT the same object as Part 86's S_PDTP; the external proposal cannot derive an area law without Part 86's same postulate (9/10 Sudoku). Task 2 (rescoped): phi_-'s OWN dynamics DO reproduce Part 86's ln(2)-per-cell entropy EXACTLY -- two CP-conjugate horizon branches of D+ (Part 98) source exactly-degenerate phi_- vacua (Part 61 coupling), giving S_cell=k_B*ln(2) matching Part 86 Eq 86.7 to ratio 1.000000 (12/12 Sudoku). Tasks 1/4/5 closed (not needed / not recommended). Net: external proposal literally fails, but the question it raised upgraded one Part 86 input from ASSUMED to DERIVED. [DONE]
- [ ] T59 — Weak force placement: SU(2) extension vs riding existing condensate; even deferred answer must be tracked per Open Problem Tracking Rule [PENDING, SPEC, LOW PRIORITY]
- [ ] T58 — EM condensate quantum mass: locate or derive m_cond_EM giving the 1e36 grav/EM ratio; add to term_glossary.md if missing [PENDING, LOW PRIORITY, one-row addition]
- [ ] T57 — Cross-medium coupling Sudoku: verify PDTP reproduces "EM energy gravitates" (GR requirement); explain what suppresses condensate-condensate direct locking [PENDING, MEDIUM; 5+ Sudoku tests]
- [ ] T56 — QCD/gravitational stiffness ratio: compute ratio from same formula structure as m_cond_QCD = 367 MeV (Part 37); investigate M_0 ~ m_p/3 ~ m_cond_QCD coincidence; link to hierarchy problem [PENDING, HIGH]
- [x] T55 — Dvali-Gomez criticality as attractor: **PARTIAL (Part 124, Phase 92, 2026-07-07)** — energy route NEGATIVE (barrier not minimum, Eq 124.1); entropy route NEGATIVE (minimum at criticality, Eq 124.2); dissipative flow POSITIVE one-sided: alpha_gr=1 is a stability boundary/evaporation endpoint (Eq 124.3), cascade terminates at E_final = m_P*c^2 EXACTLY (Eq 124.4); m_cond <= m_P*O(1) DERIVED (ceiling); equality step (maximal packing) OPEN as 124-O1; no-go 115.4 intact; 12/12 Sudoku [PARTIAL]
- [ ] T54 — Prior art section: cite Zel'dovich, running vacuum, holographic DE; state what PDTP adds (mechanism + freeze-out); needed to survive peer review [PENDING, MEDIUM; research doc section]
- [ ] T53 — Phantom crossing derivation: derive effective w(z) of partially-locked phi_minus INCLUDING energy exchange with matter sector; check w < -1 without ghost instability; SymPy + Sudoku [PENDING, HIGH; Task 4b from DESI update]
- [ ] T52 — Kuramoto expanding-lattice simulation: 2D Kuramoto grid with shrinking coupling range mimicking H(t); measure <phi_minus^2> vs H/K; extract beta(z); triple Sudoku chain (EDE + Lambda + w_0/w_a) [PENDING, HIGH; jackpot sim]
- [x] T51 — Dimensional audit: **DONE (2026-08-05)** — dimensionally-complete formula Lambda = g_Lambda*phi_minus_vac^2/c^2, g_Lambda = 3*Omega_Lambda*omega_gap^2 = 7.067e+86 s^-2 (reproduces Lambda_obs to 1.000000, no hbar needed beyond what's already inside omega_gap); KEY FINDING: g_Lambda != g_dyn (Part 119's dynamical coupling) by 122 orders of magnitude -- two different quantities were sharing the bare symbol "g"; substituting g_dyn directly gives an inconsistent phi_vac > pi/2 (negative-but-useful cross-check); O4 in lambda_locking_fossil.md RESOLVED; Sudoku 12/12 PASS [DONE]
- [x] T50 — Lambda causal-sync numerical check: **DONE (Part 123, Phase 91, 2026-07-07)** — O(1) coefficient derived in CLOSED FORM: C = 3*Omega_Lambda = 2.054 +- 0.022 (SymPy identity, residual 0); closest candidate = 2 (Part 61 G_eff = 2*G_bare) at 2.7%; C = 2 exactly <=> Omega_Lambda = 2/3 <=> z_lock ~ 0.03; two-phase bare-G gives C_bare = 6*Omega_Lambda = 4.11 ~ 4; Sudoku 11/11 PASS [DONE]

**Natural next picks:** T51 (dimensional audit, prerequisite for T52); T56 (QCD stiffness ratio, highest-priority PENDING item in Thread B, now that T55 is PARTIAL); T60 Task 2 (phi_- dynamics vs Part 86 entropy, if you want to continue Thread C).

---

### [x] T68 — Resolve g's Units Project-Wide (1/s vs 1/s^2) — DONE [HIGH]

**Status:** DONE (2026-09-06). Full per-Part audit (`docs/research/
g_units_audit_scoping.md`, Sections 7a-7e) resolved the central question:
neither "1/s" nor "1/s^2" was exactly right -- the correct SI dimension of
the bare Lagrangian coupling g is **1/length^2**, and one single
project-wide units-conversion slip (dropping the 1/c^2 when reducing the
covariant field equation to a pure-time equation) explains every instance
found, confirmed independently across three separate derivation chains
(Part 62's local phi_- mass, Part 128's Lambda, Part 99/119's g_dyn) --
not two genuinely distinct physical couplings as originally framed. One
numerical result corrected (phi_- local mass swing: 21.6 orders of
magnitude, not the ~42 originally stated; both endpoint numbers, 105 eV
and 4.5e14 GeV, were already right and are unchanged). No other numerical
result in the project changes -- g_Lambda and g_dyn's own established
uses are unaffected because the shared mislabeling cancels in any ratio
between quantities built the same way. One downstream consequence
flagged but deliberately not fixed here: `falsifiable_predictions.md`
Eq F.12 (hollow-shell test) needs its own plan-first update, since its
predicted force range collapses once the corrected mass is used. One new,
narrower, separate question surfaced during the audit (Part 94's
g=omega_gap vs Part 99's implied g=omega_gap^2/2) and is filed separately
as **T72**, not folded into T68.
**Estimated effort:** unknown -- likely a multi-Part audit, not a single calculation
**Source:** discovered while scoping TODO_04 T18, 2026-08-09; see
`docs/research/phi_minus_local_mass_and_crossover.md` Sec 7.

**Step 1 findings (2026-09-06, `g_units_audit_scoping.md`) -- read before
continuing:**
1. A blind repo-wide grep for "g" returns 73 files, almost all noise
   (gravitational acceleration, Gell-Mann index g_i, metric g_mu_nu). Do
   NOT repeat this -- work through the per-Part checklist below instead.
2. **Third candidate hypothesis found**, not in the original framing:
   `emergent_c.md` Result 7 already flags that its formula "uses g in the
   natural-unit sense (units [mass]^2)" vs Part 94's SI value (1/s). This
   raises the possibility that Convention A and B are not two distinct
   physical couplings at all, but one coupling inconsistently converted
   between natural units and SI -- which would change the fix from "split
   the symbol" to "apply one consistent conversion everywhere." Not yet
   verified either way.
3. **Sudoku blind spot found:** Part 131's S9 (`m^2=2g*sin(Delta_+)`,
   PASS) checks internal algebraic consistency (does the formula match an
   independently re-derived series expansion?), not absolute dimensional
   correctness -- it would PASS even with the wrong units for g. Every
   existing "PASS" cited for a g-dependent formula needs re-reading to
   check which kind of consistency it actually verifies before being used
   as evidence.
4. **The "~42 orders of magnitude" figure itself doesn't reproduce** on a
   first-pass hand check (a ~21-22 order swing was found instead, from
   `sqrt(omega_gap^2/omega_gap) = sqrt(omega_gap)`). Flagged, not resolved
   -- redo this calculation from scratch, with every substitution shown,
   once the per-Part checklist below has settled what g should actually be.

**Per-Part checklist (work through IN ORDER, one at a time; for each:
write the exact equation with every symbol's units, solve for what [g] it
requires, note whether the Part declares SI or natural units explicitly,
and classify against the 3 hypotheses in the scoping doc Sec 6):**

- [x] Part 33 (`vortex_winding_derivation.md`) -- CLEAR: no bare g used;
  G = hbar*c/m_cond^2 has zero dependence on g
- [x] Part 94 (`coupling_constant_g.md`) -- internally consistent given its
  own premise (g=omega_gap); premise superseded by Part 95/128 finding
- [x] Part 95/128 (`emergent_c.md` Result 7; `lambda_locking_fossil.md` Sec
  11) -- **CORRECTED**: [g] = 1/length^2 (SI), not 1/time^2; g =
  omega_gap^2/c^2, not omega_gap^2 alone. Lambda_obs match UNAFFECTED
  (already had a compensating /c^2 elsewhere). SymPy: `t68_g_units_field_
  equation.py`. Full writeup: g_units_audit_scoping.md Sec 7a.
- [x] Part 61/62 (`reversed_higgs.py`) -- **RESOLVED, same bug as Part
  128**: corrected E_rest = hbar*omega_gap*sqrt(2*Phi), exactly
  sqrt(omega_gap)~4.3e21 above the code's original, giving ~4.5e14 GeV at
  Earth's surface (matches the number already on record; swing corrected
  from "~42 orders" to 21.6). SymPy: `t68_g_units_phi_minus_mass.py`.
  Downstream consequence flagged, NOT fixed: falsifiable_predictions.md
  Eq F.12 (hollow-shell test) needs its own plan-first update once the
  full checklist closes. Full writeup: g_units_audit_scoping.md Sec 7b.
- [x] Part 117 (`phi_minus_quartic.md`) -- **CLEAR**: stays symbolic
  throughout, never plugs in numeric g; independently confirms
  [g]=1/length^2 via kbar^2=2g (kbar a genuine wavenumber). No fix needed.
- [x] Part 119/128 (`lambda_locking_fossil.md` Sec 11, T51) -- g_dyn.
  **RESOLVED**: traces to the SAME field equation and the SAME missing-c^2
  reduction bug, found at its root in Part 99's Eq 99.1
  (`d^2Delta/dt^2=-2g*sin(Delta)` drops the c^2 that box(Delta)'s (1/c^2)
  d^2/dt^2 term requires -- SymPy-verified). g_dyn = c^2 x (bare coupling
  for phi_-'s present-epoch dynamics). g_dyn's own number and Part 119's
  EOS/freeze results UNCHANGED (self-consistently calibrated against real
  DESI data). T51's g_Lambda != g_dyn finding UNAFFECTED (shared
  mislabeling cancels in the ratio). **Central audit question now
  RESOLVED: one global bug (Hypothesis 1), not two distinct couplings.**
  See g_units_audit_scoping.md Sec 7d.
- [x] Part 96 (`condensate_layer_optics.md`) -- **CLEAR**: standard Part 94
  dispersion identity; speculative local-mass formula reuses Part 62's,
  same fix, no new mechanism
- [x] Part 113 (`two_phase_tan.md`) -- **CLEAR for T68's own question**
  (reuses Part 99's g, already-resolved bug); surfaced the separate T72
  question (g=omega_gap vs g=omega_gap^2/2), not part of T68's scope
- [x] Part 131 (`phi_minus_local_mass_and_crossover.md` Sec 6-9) --
  **DONE**: "~42 orders" corrected to 21.6 at the source; endpoint
  numbers unchanged

**CHECKLIST COMPLETE: 9/9.**

**What:**
Two incompatible conventions for the bare Lagrangian coupling "g" (as in
L = g cos(psi-phi)) are both live in the project, apparently never reconciled:

1. **Frequency convention** (Parts 33, 94, and by extension 61/62/96/113):
   g is identified directly with omega_gap = m_cond*c^2/hbar (units 1/s).
   Part 94 Eq 94.6-94.7 builds t_P=1/g, E_P=hbar*g, and "omega_gap=g" on this.
2. **1/s^2 convention** (Part 128/T51): derived independently from the field
   equation's own structure -- box(phi) = g sin(psi-phi) with phi dimensionless
   forces [g] = 1/s^2, one power more than a frequency. T51's own stated fix
   ("omega_gap^2, not omega_gap, plays g's role") was applied to the Part 87
   cosmological-constant schematic (giving g_Lambda) but not audited against
   every other formula using bare "g".

**Concrete impact found so far:** applying convention 2's fix to Part 62's
phi_- local mass formula (m^2=2g*Phi) moves its Earth-surface prediction from
~105 eV (as literally coded, convention 1) to ~4.5e14 GeV (convention 2) --
a ~42 order-of-magnitude swing. Separately, Part 119's own g_dyn (already
established specifically for phi_-'s present-day cosmological mass,
correctly dimensioned at 1/s^2) differs from the T51 placeholder omega_gap^2
by another ~60+ orders of magnitude for a neutron-star-scale comparison
(T18/Part 131, Sec 6) -- these are not obviously the same "g" either.

**Key questions:**
- Is "g" in Parts 33/94's derivation (giving G=hbar*c/m_cond^2, l_P=c/g,
  t_P=1/g) actually a DIFFERENT physical object from the Lagrangian coupling
  in box(phi)=g*sin(...) -- e.g. is Parts 33/94's "g" really E/hbar for some
  energy E, with a hidden extra hbar or c factor separating it from the
  literal Lagrangian-coupling g? Or is one of the two conventions simply
  wrong and needs correcting throughout?
- Does G=hbar*c/m_cond^2 (Part 33, THE central circularity-tested result)
  survive unchanged if g is redefined? (It doesn't explicitly use "g" as an
  input in its final form, but was originally derived via the frequency
  convention -- check for hidden dependence.)
- Which convention (if either, unmodified) is the physically correct one for
  LOCAL/static formulas (Part 62's phi_- mass, Part 82's Yukawa length) as
  opposed to the cosmological g_Lambda (Part 128) and g_dyn (Part 119)?
- Sudoku re-check: does EITHER convention, substituted consistently
  everywhere "g" appears project-wide, pass 10+ established equations, or do
  they split into a "these equations need convention 1" / "these need
  convention 2" pattern that itself points at two genuinely different
  physical couplings hiding under one symbol?

**Cross-check with:** Part 33 (G derivation), Part 94 (A6 FCC, g identification),
Part 61-62 (two-phase Lagrangian, phi_- mass), Part 96.7a, Part 113.5 (horizon
mass formula, also uses "2g"), Part 117 (induced quartic, uses g),
Part 119 (g_dyn), Part 128/T51 (the 1/s^2 derivation and g_Lambda).
**Effort:** Unknown, likely HIGH -- this is a project-wide bookkeeping audit,
not a single new derivation. Recommend starting with a **plan** (per
CLAUDE.md's Problem-Solving Protocol) before any code: list every Part/formula
that uses bare "g", classify each by which convention it actually needs
dimensionally, and only then decide whether this is a uniform fix, a
"these are two different objects" reframe, or something else.

---

### [ ] T72 — Reconcile Part 94's g=omega_gap vs Part 99's Implied g=omega_gap^2/2

**Status:** PENDING. Filed 2026-09-06, surfaced while auditing Part 113
for T68 (`docs/research/g_units_audit_scoping.md` Sec 7e).

**What:** Two claimed relationships between the same symbols cannot both
be generally true:

1. **Part 94** (`coupling_constant_g.md`, Eq 94.1, citing Part 34's
   condensate self-consistency): `g = omega_gap = m_cond*c^2/hbar` --
   LINEAR relationship, derived independently of the pendulum equation.
2. **Part 99** (`tan_critical_point.md`, Eq 99.1): the pendulum equation
   `d^2Delta/dt^2 = -2g*sin(Delta)`, linearized near Delta=0, gives small-
   oscillation angular frequency `omega = sqrt(2g)`, i.e. `omega^2 = 2g`
   -- QUADRATIC. Part 113 (`two_phase_tan.md`, lines 46, 228, 234, 237)
   explicitly calls this pendulum frequency "omega_gap" and states
   `2g = omega_gap^2`.

If both `g = omega_gap` and `g = omega_gap^2/2` held for the same g and
omega_gap, it would force `omega_gap = 2` in whatever units -- not
generically true. Either Part 94's omega_gap (a quasiparticle energy-gap
frequency) and Part 99/113's "omega_gap" (the pendulum's own natural
oscillation frequency) are two DIFFERENT physical frequencies that happen
to share a name, or Part 34's original self-consistency argument
independently forces them equal for a reason not yet checked.

**This is explicitly NOT the same question as T68** (which was about SI
dimensions, 1/s vs 1/length^2, and is now resolved) -- this is about
whether two same-named, same-dimensioned quantities are actually the same
NUMBER.

**Proposed step:** read Part 34 (`condensate_selfconsist.py` and its
underlying derivation) directly to see whether it derives g=omega_gap
from the SAME field equation Part 99 uses (in which case the two claims
should already be reconcilable and the discrepancy is a real error to
fix) or from an independent physical argument (in which case they may
simply be two different, correctly-coexisting frequencies that should be
renamed to avoid the collision).

**Effort:** Low-Medium -- reading one Part's original derivation and
checking one algebraic consistency condition.
**Priority:** Medium -- doesn't block anything currently active, but is
exactly the kind of unresolved symbol collision T68 was filed to catch,
now found one level deeper.

---

## Rules

Same as TODO_04:
- One Part at a time
- Every new equation: Sudoku consistency check (10+ tests)
- Every PDTP Original result: SymPy verification
- Every research .md: complete derivation (show your work)
- Python: no Unicode, save output to `simulations/solver/outputs/`
- Plain English explanations for every key result
- Commit after user approval

---

## Group A — Lambda-Locking Deep Dive (T46 Extended)

**Context:** T46 (Part 119, Phase 87) established the Lambda-locking mechanism:
phi_- = pi/2 is the true vacuum; freeze condition eps < 1/9 [Eq 119.2]; thawing
EOS w = -1+2*eps [Eq 119.3]; mechanism consistent; magnitude of phi_minus_vac
remains open. The causal-sync ansatz from the Fable session proposes the resolution.

### [x] T50 — Lambda Causal-Sync Numerical Check — DONE (Part 123, Phase 91)

**Status:** DONE (2026-07-07). Sudoku 11/11 PASS.
**Result:** The O(1) coefficient is EXACT: Lambda_obs/Lambda_naive =
3*Omega_Lambda * (H_0/omega_gap)^2 — algebraic identity (SymPy residual 0),
so C = 3*Omega_Lambda = 2.054 +- 0.022. Closest candidate: the DERIVED Part 61
factor 2, at 2.7% (2.5 sigma). C = 2 exactly <=> Omega_Lambda = 2/3 <=>
freeze-out at z_lock ~ 0.03 (Eq 123.2). Bare-G convention: C_bare = 6*Omega_Lambda
= 4.11 ~ candidate 4 (same 2.7%). New question O5: is the 2.7% gap epoch
dependence (T52 D1 decides)?
**Script:** `simulations/solver/t50_lambda_causal_sync.py`
**Log:** `simulations/solver/outputs/t50_lambda_causal_sync_20260707_191216.txt`
**Doc:** `docs/research/lambda_locking_fossil.md` Section 10
**Source:** `docs/fable_notes/instruction_lambda_locking.md` Section 3

**What:**
Reproduce the order-of-magnitude check from the Fable session using only known
constants. No fitting. Script must be compute-only with no hardcoded return values.

**Core ansatz [SPECULATIVE]:**
phi_minus_vac ~ H / omega_gap
Lambda ~ (H_0 / omega_gap)^2

**Compute targets:**
- Lambda_obs = 3 * Omega_Lambda * (H_0/c)^2 ~ 1.1e-52 m^-2  [Planck 2018]
- Lambda_naive = 1/l_P^2 ~ 3.8e69 m^-2
- Ratio: Lambda_obs / Lambda_naive ~ 2.9e-122
- omega_gap = m_P*c^2/hbar ~ 1.86e43 rad/s  [G-free: uses m_P from calibration]
- Ansatz: (H_0 / omega_gap)^2 ~ 1.4e-122

**Key Sudoku check:**
Is the O(1) coefficient exactly 2 (from G_eff = 2*G_bare, Part 61)?
Or 4*pi? Or 4? Any of these is a Sudoku MATCH of high value. An arbitrary
large number is a problem.

**No-go compatibility note (must be stated in the doc):**
H_0 is an external cosmological input, not an internal PDTP quantity. Using it
does NOT violate the Part 115 no-go theorem (which blocks internal circular
derivations only). The ansatz ties Lambda to expansion history -- genuinely external.

**Sudoku (5 minimum for a cheap check):**
- S1: Lambda_obs / Lambda_naive matches (H_0/omega_gap)^2 within 1 OoM
- S2: omega_gap formula is G-free (verify: omega_gap = m_P*c^2/hbar uses only hbar, c, m_P)
- S3: ratio is dimensionless (dimensional check)
- S4: O(1) coefficient identified and checked against 2, 4, 4*pi
- S5: two-phase check -- G_eff = 2*G_bare shifts prediction by factor sqrt(2); still within OoM

**Deliverables:**
- Script: `simulations/solver/t50_lambda_causal_sync.py`
- Result added as a section to `docs/research/lambda_locking_fossil.md` (extend T46 doc, not new file)

---

### [x] T51 — Dimensional Audit: Lambda = g * phi_minus_vac^2 — DONE [2026-08-05]

**Status:** DONE
**Source:** `docs/fable_notes/instruction_lambda_locking.md` Section 6 kill tests
**Prerequisite:** T50 (re-checked independently, not just imported -- RECHECK rule)
**Script:** `simulations/solver/t51_dimensional_audit.py`
**Log:** `simulations/solver/outputs/t51_dimensional_audit_20260809_193749.txt`
**Doc:** `docs/research/lambda_locking_fossil.md` Section 11 (new)
**Sudoku:** 12/12 PASS

**Result:**
Field equation box(phi) = g*sin(psi-phi) with phi dimensionless forces
[g] = 1/s^2 (frequency squared) -- confirming the "g in the natural-unit sense,
units [mass]^2" flag already present in emergent_c.md Result 7. omega_gap =
m_P*c^2/hbar (Part 33/94) carries dimension 1/s -- ONE POWER SHORT of what g
needs, meaning "g = omega_gap" (CLAUDE.md Eq 4e) and "g" in cos(psi-phi) are
NOT literally the same statement (omega_gap^2, not omega_gap, plays g's role
wherever it appears squared elsewhere, e.g. Part 95 Eq 95.7 -- no existing
numerical result is affected).

**Dimensionally-complete formula [DERIVED]:**
```
Lambda = g_Lambda * phi_minus_vac^2 / c^2
g_Lambda = 3*Omega_Lambda*omega_gap^2 = 7.067e+86 s^-2
```
Reproduces Lambda_obs to 1.000000 using phi_vac_ansatz = H0/omega_gap (the T50
causal-sync ansatz) -- no separate hbar term needed (already inside omega_gap).
Answers T51's own posed question: YES to c^2 in the denominator, NO extra hbar.

**KEY FINDING [NEGATIVE-BUT-USEFUL]:** g_Lambda != g_dyn (Part 119's dynamical
coupling, tied to m^2 = 2*g_dyn) -- they differ by 122 orders of magnitude.
Substituting g_dyn directly into the schematic instead requires phi_vac =
2.196 rad, EXCEEDING pi/2 itself -- inconsistent with the "small displacement
from the true vacuum" picture (Part 119/T46). These are two genuinely distinct
PDTP quantities that were sharing the bare symbol "g" across Parts 87/94 vs 119;
both remain valid for their own purposes, but must not be substituted for each
other. lambda_locking_fossil.md's Open Question O4 (unit reconciliation) is
RESOLVED.

**T52 dependency:** T52's triple-Sudoku chain must use g_Lambda explicitly
(not the bare Part 87 schematic) when feeding measured phi_vac into the Lambda
prediction step.

---

### [ ] T52 — Kuramoto Expanding-Lattice Simulation — PENDING [HIGH, large task]

**Status:** PENDING
**Estimated effort:** several days (build + run + analysis)
**Source:** `docs/fable_notes/instruction_lambda_locking.md` Section 7

**What:**
The decisive numerical experiment for the lambda-locking mechanism. Turns the
ansatz phi_minus_vac ~ H/omega_gap into measured data instead of guesswork.

**Setup:**
- 2D Kuramoto oscillator grid (extend to 3D if 2D shows clear signal)
- Mimic expansion: dilute coupling strength K(t) per an H(t) schedule
  (matter + Lambda + radiation phases)
- Sweep H/K over several decades (H/omega_gap from 1e-60 to 1e-40)

**Measurements:**
- D1: residual phase variance <phi_minus^2> vs H/K
  -- confirm or refute phi_minus_vac ~ H/g; extract O(1) coefficient
- D2: order parameter r(t) -- compute beta(z) = arccos(r) directly from data
- D3: freeze-out verdict -- sharp (laser-threshold like) or gradual?

**Triple Sudoku chain (jackpot structure -- 3 observables, 1 simulation):**
- Feed measured beta(z) into lambda_4 = 2g^2 sin^2(beta)/(3 kbar^2) [Part 117]
  -- predict EDE amplitude; check <= 10% bound
- Feed phi_minus_vac into Lambda = g*phi_minus_vac^2 [Part 87]
  -- predict Lambda today; compare to 1.1e-52 m^-2
- Feed beta(z) into Part 102 loss tangent
  -- predict w_0/w_a; compare to DESI targets (CONTESTED; see T53)

**Candidate B preference:**
Kuramoto critical dynamics gives sharp recent lock -- matches freeze-out story and
Part 110 laser-threshold critical exponents (beta=1, nu=1/2). Start with Candidate B.

**LCDM branch requirement (from DESI update):**
Report which H/K regions give sharp freeze-out (DESI branch) vs early gradual lock
(pure LCDM branch). Do NOT assume the DESI w_a hint is real.

**Script:** `simulations/solver/t52_kuramoto_expansion.py`
**Doc:** new `docs/research/kuramoto_expansion.md`

---

### [ ] T53 — Phantom Crossing Derivation — PENDING [HIGH, new from DESI update]

**Status:** PENDING
**Estimated effort:** half-day to 1 day
**Source:** `docs/fable_notes/desi_update_lambda_locking_amendments.md` Section 4

**What:**
DESI best-fit: w ~ -1.7 at high z, crossing to w > -1 today. Ordinary scalar
fields cannot cross w = -1 without ghost instabilities. PDTP candidate (Task 4b):
the dark energy sector is NOT closed during active locking (alpha = cos(Delta)
evolving means energy flows between matter and condensate), so effective w < -1
may be possible without real ghosts.

**Required derivation:**
1. Derive effective w(z) of partially-locked phi_minus INCLUDING energy exchange
   with matter sector (Part 61 two-phase equations as starting point)
2. Determine if phantom-to-quintessence crossing at lock completion is generic
   or requires tuning
3. Verify ghost-freedom (kinetic term positive definite in the two-phase Lagrangian)

**Sudoku:**
- S1: w(z_lock) = -1 exactly (phi_minus frozen -> pure cosmological constant)
- S2: w at z >> z_lock -- compatible with matter domination (dark energy subdominant)
- S3: ghost check -- kinetic term positive definite throughout
- S4: two-phase check -- consistent with Part 61 equations
- S5: DESI target -- can w_0 ~ -0.7, w_a ~ -1 be reproduced without tuning?

**If ghost-free crossing derived:** major result; full Sudoku suite + SymPy.
**If it fails:** document as NEGATIVE (ghost instability, requires new mechanism);
the failure tells us where DESI signal cannot come from.

**Script:** `simulations/solver/t53_phantom_crossing.py`
**Doc:** section appended to `docs/research/lambda_locking_fossil.md`

---

### [ ] T54 — Prior Art Section — PENDING [MEDIUM, research doc]

**Status:** PENDING
**Estimated effort:** ~2 hours (literature review + writing)
**Source:** `docs/fable_notes/instruction_lambda_locking.md` Section 6

**What:**
Lambda ~ H_0^2 proposals have a long history. The PDTP doc must cite prior art
and state precisely what PDTP adds (mechanism + freeze-out), not just the number.

**Prior art to cite:**
- Zel'dovich (1968): Lambda ~ (G*m_p^2/hbar*c)^6 * m_p^2*c/hbar^3 -- numerology
- Running vacuum models: Shapiro & Sola -- Lambda running as H^2
- Holographic dark energy: Li (2004) -- L = c^2/L_H^2 from causal horizon
- Cohen-Kaplan-Nelson (CKN) bound (already in T46 doc)

**What PDTP adds (explicit statement required):**
1. MECHANISM: causal sync limit from cos(psi-phi) coupling -- not numerology
2. FREEZE-OUT history: explains structure formation, coincidence problem, DESI hint
3. Falsifiable output: beta(z) shape from T52 simulation

**Deliverables:**
- Section "Prior Art and Comparison" appended to `docs/research/lambda_locking_fossil.md`
- All URLs verified (run check_urls.py)

---

## Group B — Multi-Medium Framework

**Context:** PDTP has (at minimum) three interpenetrating condensates: gravitational
(m_P), EM (m_cond_EM unknown), QCD (~367 MeV, Part 37). Same Lagrangian structure;
only stiffness differs. Stiffness ratios are hard predictions (not free parameters).
Session source: `docs/fable_notes/session_summary_dm_mcond_unification.md`

### [x] T55 — Dvali-Gomez Criticality as Attractor — PARTIAL (Part 124, Phase 92)

**Status:** PARTIAL (2026-07-07). Sudoku 12/12 PASS.
**Result:** alpha_gr = 1 is NOT an equilibrium attractor — energy landscape has a
BARRIER at criticality (d2E/dm2 < 0, Eq 124.1) and entropy has a MINIMUM there
(Eq 124.2); both extremum routes NEGATIVE, as required by no-go 115.4. But the
dissipative flow works one-sided: horizon grains evaporate in finite time
t = 5120*pi*G^2*m^3/(hbar*c^4) while subcritical grains are stable, and the
cascade terminates at E_final = m_P*c^2 exactly (Part 47 re-verified, Eq 124.4).
So alpha_gr = 1 is a stability boundary / evaporation endpoint: m_cond <= m_P*O(1)
DERIVED (dynamical ceiling). Equality step (why AT the ceiling: maximal packing /
KZ formation bias) remains OPEN (124-O1) — the hierarchy problem reduces to
"why does the condensate saturate its own stability bound?" Character = driven
criticality (laser-threshold pattern, Part 110, qualitative; exponents OPEN 124-O2).
**Script:** `simulations/solver/t55_dvali_gomez_attractor.py`
**Log:** `simulations/solver/outputs/t55_dvali_gomez_attractor_20260707_193711.txt`
**Doc:** `docs/research/dvali_gomez_attractor.md`; C4 update in
`docs/research/hierarchy_problem_reframe.md`
**Source:** `docs/fable_notes/session_summary_dm_mcond_unification.md` TC1

**What:**
Part 115 proved the no-go theorem: m_cond is externally underdetermined. But Part 115
also found Dvali-Gomez criticality (alpha_gr = 1, every condensate grain is marginally
its own black hole) is satisfied at EXACTLY m_cond = m_P with ALL bounds simultaneously
saturated. The question: is alpha_gr = 1 an ATTRACTOR of condensate dynamics (not
an assumed input)?

If yes, m_cond = m_P is the stable fixed point of the self-organization dynamics --
the only no-go-compatible route to "derive" m_cond.

**Derivation strategy:**
1. Write condensate self-energy as a function of m_cond (Lagrangian structure fixed,
   grain mass varied)
2. Compute d(alpha_gr)/d(m_cond); find fixed points
3. Check stability: d^2E/d(m_cond)^2 > 0 at alpha_gr = 1? (energy minimum = attractor)
4. Link to Part 110 laser-threshold universality class (beta=1, nu=1/2) -- same class?

**No-go compatibility (must be stated explicitly):**
The no-go theorem blocks internal ALGEBRAIC ratios pinning m_cond. An attractor
argument derives m_cond from DYNAMICS (energy minimization), not from algebra. These
are different: one is circular substitution, the other is a stability condition.

**Sudoku (if attractor confirmed):**
- S1: alpha_gr computed FROM m_cond = m_P (not assumed); verify = 1.000
- S2: r_S = 2*a_0 (Schwarzschild = 2*Compton) at the fixed point
- S3: G = hbar*c/m_cond^2 gives G_pred = G_known at the fixed point
- S4: all Part 115 bounds saturated simultaneously at the fixed point

**Script:** `simulations/solver/t55_dvali_gomez_attractor.py`
**Doc:** `docs/research/dvali_gomez_attractor.md`

---

### [ ] T56 — QCD/Gravitational Stiffness Ratio — PENDING [HIGH]

**Status:** PENDING
**Estimated effort:** 1 day (analytical + Sudoku)
**Source:** `docs/fable_notes/session_summary_dm_mcond_unification.md` TC2

**What:**
m_cond_QCD ~ 367 MeV (Part 37) and M_0 ~ 313.84 MeV ~ m_p/3 (Part 32, 0.3%)
arise from the same Lagrangian structure. If the formula giving m_cond_QCD extends
to the gravitational condensate, the stiffness ratio m_P / m_cond_QCD might be
computable from QCD running couplings -- giving m_cond_grav from measured QCD data.

**Key quantities:**
- m_cond_QCD ~ Lambda_QCD ~ 200 MeV (Part 37: 367 MeV from sigma fit)
- m_P = sqrt(hbar*c/G) ~ 2.176e-8 kg
- Ratio: m_P / m_cond_QCD ~ 3.6e19
- Candidate derivation: does this ratio = exp(8*pi^2/g_s^2) or similar from
  the QCD running coupling? (SU(3) beta function is negative -- asymptotically
  free; U(1) PDTP beta function is positive -- IR free. Different structure.)

**Sudoku:**
- S1: m_cond_QCD from formula within 10% of Part 37 value (367 MeV)
- S2: stiffness ratio dimensionless (dimensional check)
- S3: ratio from QCD running coupling -- does it match 3.6e19?
- S4: if ratio derivable, compute m_P prediction; verify vs known value

**Script:** `simulations/solver/t56_stiffness_ratio.py`
**Doc:** `docs/research/stiffness_ratio.md`

---

### [ ] T57 — Cross-Medium Coupling Sudoku — PENDING [MEDIUM]

**Status:** PENDING
**Estimated effort:** half-day (Sudoku checks; no new derivation required)
**Source:** `docs/fable_notes/session_summary_dm_mcond_unification.md` TC3

**What:**
GR requires: EM field energy gravitates. PDTP must reproduce this. In PDTP, psi_EM
locks to phi_grav (like any matter), so photon energy does gravitate. But: what
prevents phi_grav from directly phase-locking to A_mu (the EM condensate field)?

**Sudoku tests:**
- S1: photon gravitational lensing -- psi_photon locking gives 1.75" deflection
  (Part 112 GR recovery); verify it comes from psi-phi coupling, not condensate-condensate
- S2: Shapiro delay for light -- consistent with GR gamma=1 (Part 112)?
- S3: EM stress-energy source -- does PDTP's picture produce the GR T_mu_nu^EM source term?
- S4: condensate-condensate coupling amplitude -- what suppresses phi_grav locking to A_mu?
  (Expected suppression: the coupling constant ratio m_cond_grav/m_cond_EM ~ sqrt(1e36))
- S5: Lorentz invariance -- EM condensate must not introduce a preferred frame;
  c_s = c must hold independently (Part 34) -- **DONE (conversational check,
  2026-08-01), PASS but TAUTOLOGICAL.** SymPy re-derivation of Part 95 Result 1
  (Eqs 4a/4d closure ansatz) confirms c_s^2 = c^2 is an exact algebraic identity
  for ANY m_cond -- residual = 0 even for an independent m_cond_EM. Numeric check
  using T58's own candidate m_cond_EM = sqrt(4*pi*eps0*hbar*c) ~= 1.876e-18 kg
  (11.6 billion times lighter than m_P) still gives c_s_EM/c = 1 to machine
  precision (deviation ~2e-16). Cross-check via standard EM (c = 1/sqrt(mu0*eps0))
  also exact by 2019 SI definition. GW170817's real bound (Abbott et al. 2017,
  ApJL 848, L13: -3e-15 <= delta <= +7e-16) was translated into a fractional
  stiffness-ratio window eps_EM = (Xi_EM/Xi_grav - 1) in [-1.4e-15, +6e-15] --
  a genuine, sharp number, but ONLY relevant if a future refinement gives the EM
  condensate an independently-motivated stiffness parameter not cloned from
  gravity's closure ansatz. As currently formulated, the multi-medium framework
  has no free parameter GW170817 could have falsified -- same tautological
  flavor as Result 2's "circular in isolation" note in emergent_c.md. S5 PASSES;
  S1-S4 remain PENDING (T57 overall status unchanged).

**Doc:** section in new `docs/research/multi_medium_framework.md`

**Cross-link (2026-11-30):** T90 multi-field roadmap (`docs/research/multi_field_roadmap_note.md`) lists S1–S4 as
item 1 of its detailed-check plan; S4 (derived suppression of φ_grav ↔ A_μ) is the
test that lifts the multi-medium framework out of tautology.

---

### [ ] T58 — EM Condensate Quantum Mass — PENDING [LOW PRIORITY]

**Status:** PENDING
**Estimated effort:** ~1 hour (one glossary row or short scoping note)
**Source:** `docs/fable_notes/session_summary_dm_mcond_unification.md` TC4

**What:**
The 1e36 grav/EM ratio is stated in PDTP but no explicit m_cond_EM appears in
the current docs. Either locate it in the repo (Parts 22, 28b, 36) or compute it:

If G_EM analogue = k_e = 1/(4*pi*eps_0), then by G = hbar*c/m_cond^2:
m_cond_EM = sqrt(hbar*c*4*pi*eps_0) -- compute and add to term_glossary.md.

**Cross-check:**
- m_P / m_cond_EM should equal sqrt(k_e/G) = sqrt(alpha * m_P^2/m_e^2) -- verify
- Is m_cond_EM related to m_e (electron mass) or the fine structure constant?

**Deliverable:** one row in term_glossary.md + one sentence in multi_medium_framework.md

**Cross-link (2026-11-30):** T90 item 2: check whether m_P/m_cond_EM reproduces the
10³⁶ gravity/EM ratio as an OUTPUT (not an input). T90 item 3 would use m_cond_EM
as the second knob of a 2-D T88 concordance scan.

---

### [ ] T67 — Galactic Disk "Flapping" as DM-Wake Phenomenology — PENDING [LOW PRIORITY]

**Status:** PENDING (initial findings only, filed 2026-08-05; deeper pass deferred)
**Estimated effort:** unknown -- no calculation attempted yet, scoping note only
**Source:** conversational review, 2026-08-05; see `docs/research/galactic_disk_dynamics_note.md`

**What:**
The Milky Way's disk is warped and actively driven, not static -- the Large/Small
Magellanic Clouds orbiting through the dark matter halo excite a gravitational
wake (Weinberg & Blitz 2006, "A Magellanic Origin for the Warp of the Galaxy",
ApJ 641, L33) that resonantly couples to and drives the disk's vertical bending
modes; press coverage at the time called this "flapping." Initial findings
(mainstream mechanism + a tiered, honestly-scoped PDTP connection) are written
up in the new doc above. Three tiers, in order of how derived they are:
1. Structural compatibility only (PDTP's condensate already supports waves and
   has its own natural modes -- same ontology as any dark-matter-as-medium
   picture, nothing new)
2. Genuinely open question: does Part 116's Planck-vortex DM (topological, not
   collisionless-particle) change the wake's propagation/dissipation compared
   to standard LCDM? Not computed anywhere.
3. Speculative, unquantified idea: a wake-driven local condensate density dip
   could leave a trailing variable-c signature (Part 95 Result 5), IF gravity
   and EM condensates are coupled -- stacks on T57's still-open, still-
   tautological multi-medium question, so flagged as an idea, not a prediction.

**Deliverable so far:** `docs/research/galactic_disk_dynamics_note.md` (initial
findings, explicitly marked preliminary/exploratory, not Sudoku-checked).

**Next steps (not started):** quantify tier 2 (does topological vortex DM wake
differently than collisionless DM?); quantify tier 3 only after T57 gets an
actual free stiffness parameter to hang it on.

---

### [ ] T59 — Weak Force Placement Note — PENDING [LOW PRIORITY]

**Status:** PENDING
**Estimated effort:** ~1 hour (scoping doc; deferred answer acceptable)
**Source:** `docs/fable_notes/session_summary_dm_mcond_unification.md` TC5

**What:**
No SU(2) extension or fourth condensate appears in current PDTP docs. The weak
force must go somewhere. Two candidate routes:
(a) SU(2) condensate with its own m_cond_weak (analogous to the SU(3) extension, Part 37)
(b) Weak force rides an existing condensate with Higgs-like symmetry breaking from
    phi_minus (phi_minus is a "reversed Higgs", Part 62)

Per the Open Problem Tracking Rule, even "not yet investigated" must be recorded.

**Deliverables:**
- `docs/research/weak_force_placement.md` (< 1 page; scoping only)
- Add as OPEN question to equation_reference.md

---

### [ ] T99 — Slow Giant Waves: Dark Energy vs Dark Matter — PENDING [SPEC, LOW-MEDIUM]

**Filed:** 2026-12-29 (CLAUDE OPUS 5.5), from the user's question during TODO_04 T98: "could [dark matter] be a very very slow
large wave?" Recorded OPEN; not started (TODO_05 is deprioritized behind TODO_04).

**Background [ASSUMED, textbook]:** a scalar field with mass m in an expanding universe is frozen (w ≈ −1, dark-energy-like)
while m < H, and oscillates with time-averaged w = 0 (dark-matter-like) once m ≫ H. Ultralight ("fuzzy") dark matter uses
m ~ 10⁻²² eV (galaxy-sized wavelengths).

**PDTP numbers on record:** m_φ₋ = 2.02×10⁻¹⁸ s⁻¹ (Part 119/157), m/H₀ ≈ 0.92 → φ₋ is at the boundary between the two
behaviours; free swing period 2π/m ≈ 3×10¹⁸ s (~100 Gyr); wavelength c/m ≈ 1.5×10²⁶ m; ħm ≈ 1.3×10⁻³³ eV.

**Questions:**
- (a) Future of φ₋: H falls toward H_Λ while m is fixed (in voids) → does m/H exceed 1 and φ₋ start oscillating, turning part
  of dark energy into a dark-matter-like fluid? Also: m² = gΦ is environment-dependent (Part 157) — inside galaxies φ₋ is
  heavier, so does it already behave like matter there?
- (b) Is there a second, faster PDTP mode that could be fuzzy dark matter? Compare with Part 116 (Planck vortex relic) — the
  two pictures (particles vs a wave) are different and should be kept as alternatives.
- (c) Light coupling: an oscillating field with the Part 159 axion-type term would make the polarization twist oscillate
  (period 2π/m) — a distinct, searchable signature vs T98's steady twist.

**Deliverable:** scoping note (`docs/research/slow_wave_dm_de_note.md`), plain English, numbers with units.

---

### [ ] T90 — Multiple Fields, Not Just Spacetime (Roadmap) — PENDING [SPEC, MEDIUM]

**Status:** PENDING (roadmap note only, filed 2026-11-30 by CLAUDE OPUS 5.5 at the user's request)
**Source:** user question (YouTube short, "one field for every particle"); note `docs/research/multi_field_roadmap_note.md`

**Field map:** quarks → SU(3) Ψ (Z₃ vortices conditional, Part 158); gluons → 8 spin-0
modes (Part 160; spin-1 needs T85 option E); electrons/leptons → ψᵢ (generations =
radial modes, Part 51; spin-½ via Berry phase, Part 93); photon → ABSENT (T84); W/Z →
ABSENT (T59); Higgs → φ₋ analogue only; neutrinos → ABSENT, not tracked before.

**Check in detail:**
1. T57 S1–S4: derive (not insert) what suppresses φ_grav ↔ A_μ locking (~√10³⁶).
2. T58: does m_P/m_cond_EM = √(k_e/G) give the 10³⁶ force ratio as an OUTPUT?
3. T88: second knob (EM scale) → 2-D concordance scan.
4. Photon placement: own condensate (T58) vs gauge field (T85 option E).
5. Neutrinos: open, now tracked here.
6. Graph: a "field ladder" of log(m_cond) per field (Methodology §9).

**Key criterion:** the multi-field picture is physics only if inter-field couplings are
derived; otherwise it stays tautological (T57 S5 finding).

---

### [ ] T89 — π in the Mandelbrot Set ↔ PDTP Phase Slips — PENDING [SPEC, LOW-MEDIUM]

**Status:** PENDING (exploratory note only, filed 2026-11-30 by CLAUDE OPUS 5.5 at the user's request)
**Source:** user question ("Gauss Watt" YouTube short); note `docs/research/mandelbrot_bottleneck_note.md`

**Verified so far (scratch):** Boll's counts 33, 315, 3143, …, 3141593 at the neck and
30, 312, …, 314157 at the cusp; heuristic N = ∫dw/(w²+ε) = π/√ε; Adler slip period
T = 2π/√(Δω²−g²) equals direct integration, and T√(gε)/(π√2) → 1.000000.

**Check in detail:**
1. PDTP is second order (φ̈); Adler is the overdamped limit. Is it justified (Hubble
   friction, T87 §6)? What does the underdamped version give?
2. Is Prediction 16's ν = 1/2 (Part 110) this same saddle-node bottleneck?
3. Derive Adler from a PDTP Lagrangian with intrinsic matter frequency (needs T83i plan).
4. Observable: gravity slipping on/off with period ∝ 1/√ε near decoupling (Goal 2);
   Josephson junctions obey exactly the Adler equation (JPD testbed link).
5. Graph: log T vs log ε for PDTP and the Mandelbrot counts (both slope −½).
6. Arnold tongues (locking regions of driven oscillators): scope only.

---

### [ ] T87 — Turing Morphogenesis (Reaction–Diffusion) in PDTP — PENDING [SPEC, LOW-MEDIUM]

**Status:** PENDING (exploratory note only, filed 2026-11-07 by CLAUDE OPUS 5.5 at the user's request)
**Source:** user question after a Jim Al-Khalili video on Turing (1952); note:
`docs/research/turing_morphogenesis_note.md`; primary source read from `assets/pdfs/rstb.1952.0012.pdf`.

**User's framing:** spacetime (φ) and matter (ψ) are the two "substances"; each is
cos-coupled to itself (neighbouring cells) and to the other. Their interplay gives
the structure of the universe.

**First-pass findings (SymPy-checked in scratch, not a Part):**
1. PDTP has Turing's reaction + spreading structure: the self cos-coupling of
   neighbouring cells IS the gradient term; g cos(ψ−φ) is the reaction.
2. Linearised PDTP: symmetric matrix, tr < 0, det = k²[c²c_ψ²k² + g(c²+c_ψ²)] ≥ 0,
   so there is no growing mode at any k. Theorem: a Lagrangian (gradient) system
   gives a symmetric coupling, and Turing's finite-wavelength case (d) needs bc < 0
   (Turing eq. 9.4). PDTP has b = c = g and bc = ad exactly, i.e. it sits on
   Turing's case-(a) boundary (Goldstone mode).
3. Two-phase Jeans (Part 154, √3·g) grows fastest at k → 0: a long-wave instability
   with no preferred spacing, so not a Turing pattern.

**To investigate (each breaks the single-potential condition):**
(a) matter's intrinsic frequency (Adler/Kuramoto drive; overlaps T83i candidate 1
and T52); (b) expansion overdamping 3Hφ̇ ≈ c²∇²φ/a² + ..., which gives diffusion
form D = c²/(3Ha²), with different damping for φ and ψ; (c) two-phase +cos/−cos
signs. Goal: a finite-k unstable band, its k_c, and whether any unexplained
preferred cosmic spacing exists (BAO is already acoustic). An honest negative is
acceptable.

**Ticking-frequency scan (2026-11-07, user suggestion: Planck + cosmological
constant):** `simulations/solver/t87_turing_scales.py`, 12/12. The dark-energy scale is
the geometric mean of the Planck and Λ ticking rates (E_Λ = 2.25 meV, ℓ_Λ = 88 μm).
IF a band exists with Planck-rate reaction and Hubble damping, its spacing is
√(ℓ_P R_H/3) = 27 μm, the sub-mm gravity frontier (Eöt-Wash, 52 μm). Matter Compton
rates give ~100–4000 km. Dimensional only; it gives T87 a target number, not evidence.
See note §6b.

---

### [ ] T86 — B-Meson b → sμμ Anomaly: PDTP Scoping — PENDING [SPEC, LOW PRIORITY]

**Status:** PENDING (initial note only, filed 2026-11-07 by CLAUDE OPUS 5.5 at the user's request)
**Estimated effort:** none until T59 and T85 progress; then ~1 session for a scoping Part
**Source:** user question (2026-11-07) about the recently reported B-meson anomaly;
initial findings in `docs/research/b_meson_anomaly_note.md`

**Mainstream summary ([EXTERNAL]):** In B⁰ → K*⁰μ⁺μ⁻ (quark level b → sμμ,
a loop-only "penguin" decay, ~1 in 10⁶ B decays), LHCb (*Phys. Rev. Lett.* 137,
021802, 2026; ~17,000 events, 8.4 fb⁻¹) finds the rate consistently below
the SM, with the angular observable P5′ deviating where it has since 2013 and
A_FB starting to deviate. CP asymmetries agree with the SM. Significance ~4σ
(LHCb), ~4–5σ in global fits. A "4.8σ" figure was quoted in a Sabine
Hossenfelder YouTube video, but no primary source was found. Main SM caveat: charm-loop ("charming penguin")
contributions. New-physics candidates: Z′ boson, leptoquark (shift in the
coupling C₉). The related R(K)/R(K*) lepton-universality hint was resolved to
the SM by LHCb in 2022 (arXiv:2212.09152).

**PDTP status (initial note, tiered):**
1. Gravity-strength coupling (m_b/m_P)² ≈ 1.2×10⁻³⁷ vs a ~10–20% effect: NO.
2. No flavour-changing mechanism in any PDTP Lagrangian (weak force = T59): NO.
3. Part 51 lepton universality matches the now lepton-universal anomaly: CONSISTENT.
4. Speculative hook: b → s as a radial-mode transition (n_r = 2 → 1) of a quark
   vortex (Part 51). Never computed, and needs T59 + T85 first: IDEA ONLY.

**Next steps (when picked up):** close T59 and T85; derive a radial-mode
transition amplitude; estimate its C₉ contribution against the global fit.
Watch item: if the anomaly reaches 5σ and survives the charm-loop question,
record it as a constraint any PDTP weak/QCD extension must not contradict.

**Attached idea (SPECULATIVE, 2026-11-07):** quark↔lepton conversion in the
PDTP "twist type" picture, and the leptoquark link to this anomaly: `docs/research/quark_lepton_twist_note.md`.

---

### [x] T84 — Primordial Magnetic Fields from a PDTP Phase Transition? — DONE: NO-GO (Part 159)

**Status:** DONE 2026-11-07 (CLAUDE OPUS 5.5): scoping NO-GO, 11/16 Sudoku. See `docs/research/pmf_pdtp_scoping.md` and `simulations/solver/t84_pmf_scoping.py`.
**Result:** of three couplings, only the axion-type φ·E·B keeps PDTP's shift symmetry; its amplification exponent N = (αC/4π)Δφ equals the CMB birefringence angle and is independent of the coupling scale. Kibble–Zurek winding (Δφ ≈ 2π) gives N ≈ 0.004, while N ≥ 1 needs ≥ 1722 rad of coherent winding. Blockers 1–3 below all confirmed. By-product: birefringence prediction θ_CB = 0 (static vacuum) added as falsifiable_predictions.md Prediction 17 (user-approved 2026-11-07).
**Original status:** PENDING (scoping only, filed 2026-10-17; nothing calculated)
**Estimated effort:** ~1–2 hours for the scoping note; any real calculation is much larger
**Source:** user question, 2026-10-17 (Sabine Hossenfelder video) → Jedamzik,
Pogosian & Abel (2025), *Nature Astronomy*, doi:10.1038/s41550-025-02737-x,
[arXiv:2503.09599](https://arxiv.org/abs/2503.09599); PDF in `assets/pdfs/2503.09599v2.pdf`

**Background (mainstream, [EXTERNAL]):** full 3D MHD simulations of
recombination show that primordial magnetic fields (PMFs) of ~5–10 pG
(today) clump baryons, recombination happens earlier, the sound horizon
shrinks, and the inferred H₀ rises (67.88 → 69.93 km/s/Mpc in the best
case). Preference is 1.8σ (Planck+DESI) to 3σ (+SH0ES-calibrated SN).
The paper does NOT explain where the fields come from. Its candidate
origins are inflation (needs conformal-invariance breaking of EM) or
early-universe phase transitions (Vachaspati 1991). Summary recorded in
`docs/research/hubble_tension_analysis.md` §1.3.

**Question for PDTP:** Part 116 already has a Kibble–Zurek phase
transition that leaves a vortex network. In standard physics, phase
gradients across such a transition can seed magnetic fields
(Vachaspati mechanism). Could PDTP's transition seed ~5–10 pG fields?

**Known blockers (state these up front, do not paper over them):**
1. φ is the *gravitational* condensate phase. The PDTP Lagrangian has no
   coupling between φ (or ψ) and the EM gauge field A_μ, so as written
   PDTP produces **zero** magnetic field. Any mechanism needs a new term
   (e.g. an axion-like φ F F̃ or a charged condensate). That is a
   structural extension: plan + user approval first, and it overlaps
   T57 (cross-medium coupling) and T58 (EM condensate).
2. Part 116 found the KZ vortex abundance NEGATIVE by ~50 orders and
   inflation dilutes pre-inflation relics (P110). A seeding mechanism
   would have to survive the same dilution argument.
3. T83a (Part 153) found locked static sources give zero net 1/r
   strength. Cosmological claims should wait for T83i.

**Deliverable (scoping only):** short note answering (a) what minimal
φ–A_μ coupling would be needed and whether it conflicts with known EM
(gauge invariance, photon masslessness, axion bounds); (b) an order-of-
magnitude field strength, if any, versus the 5–10 pG target; (c)
GO / NO-GO for a full Part. An honest NO-GO is an acceptable outcome.

---

### [ ] T85 — SU(3) Z₃ Target: Alternative Postulates B, C, D — PENDING [SPEC, MEDIUM]

**Status:** PENDING (filed 2026-10-17 by CLAUDE OPUS 5.5 from TODO_04 T83e / Part 158)
**Source:** `docs/research/su3_z3_target_audit.md` §3, with SymPy/numeric checks
in `simulations/solver/t83e_z3_target.py` (S2, S3, S5, S15–S17, S20)

**Why this exists:** T83e found that Part 37's SU(3) Lagrangian has
target SU(3) (π₁ = 0), because Re Tr(Ψ†U) breaks the Z₃ center, so Z₃
"quark" vortices are not protected. The user chose to downgrade (option
A) **and to keep the three ways of restoring them as live alternative
postulates**, since a cost in one place may be a feature elsewhere.

| | Postulate | Keeps U(1) limit | Gains | Costs |
|---|---|---|---|---|
| B | coupling (g/9)\|Tr(Ψ†U)\|² | **no** | genuine Z₃ vortices | U(1) limit lost; 3 degenerate vacua → Z₃ domain walls |
| C | (U,Ψ) ~ (ωU, ωΨ), discrete gauge | yes | no equation changes | new postulate; quark = joint matter+condensate twist, energy 2π(K+K_i)(2/3)ln |
| D | U ∈ U(3) (drop det = 1) | yes | precedent: CFL dense-QCD semi-superfluid strings | extra massless U(1) mode (SM particle-content tension) |
| E | gauge the SU(3): D_μU = ∂_μU − ig_sA_μU, + −½Tr F² (Part 160) | yes | spin-1 gluons; κ_GL meaningful; continuum = lattice model (Parts 38–41); pure gauge sector has Z₃ center symmetry | new gauge field + coupling g_s; possible Higgs-phase gluon mass must not contradict QCD |

**Suggested first pass (per alternative, ~1 session each):**
1. Re-run the Part 37 10-item scorecard under the alternative.
2. Standard Model check (particle content, gauge invariance). Decisive for D.
3. Check interaction with existing "three" threads: B's three vacua vs
   Koide Z₃ partition (Part 53) and N_c = 3 (Part 105); D's extra U(1)
   vs baryon number.
4. Write up as a Part; adopting any alternative requires user approval
   plus a `mathematical_formalization_extensions.md` and CLAUDE.md update.

**Attached idea (SPECULATIVE, 2026-11-07):** `docs/research/quark_lepton_twist_note.md`. If quarks are Z₃
(⅓) twists and leptons whole twists, a single quark can never become a lepton,
but three quarks (Z₃ charge 1+1+1 ≡ 0) may topologically unwind into lepton-type
twists, mirroring GUT proton decay and sphalerons. Needs a T85 alternative that
protects Z₃ vortices; D (U(3)) is structurally closest. Must give
τ_p > 2.4×10³⁴ yr. No rate computed.

---

## Group C — Relative Entropy as Bridge to Einstein Equations

**Context:** External proposal, not a Fable session — a ChatGPT session reviewing a
paper that derives semiclassical Einstein equations from quantum relative entropy
(chain: quantum state difference -> relative entropy -> horizon area variation ->
Raychaudhuri equation -> Einstein equations) rather than assuming them. The session
noticed this chain is structurally close to PDTP's own phase-locking -> gravity
chain and proposed replacing "quantum state difference" with the PDTP phase mismatch
Delta_theta = psi - phi. Per the External AI Reviews rule (CLAUDE.md): this session
only had `term_glossary.md`, `CLAUDE.md`, and general knowledge — it did NOT have
access to Part 86, which already built a (different) entropy-area law inside PDTP.
Source: `docs/fable_notes/fable notes to check 02.md`.

**IMPORTANT PRIOR ART WITHIN PDTP (the proposal did not know this):**
Part 86 (`docs/research/nonlinear_einstein.md`) already derived an entropy-area law
by counting condensate lattice cells inside a horizon:
```
   S_PDTP = k_B * ln(2) * A / a_0^2                    [Part 86, Eq 86.7, DERIVED]
```
and fed it into Jacobson's (1995) thermodynamic argument (Clausius relation across
local Rindler horizons) to recover the FULL nonlinear Einstein equation, exactly
matching Bekenstein-Hawking at lattice spacing a_0 = 1.665*l_P (Eq 86.10-86.15,
Sudoku 12/12 PASS, Part 86 Section 5.3). So the BOTTOM half of the proposed chain
(area variation -> Einstein equations) is already done in PDTP via Jacobson + cell
counting. What is NEW in the ChatGPT proposal is the TOP half: deriving entropy
directly from the phase-mismatch/coupling-energy V = g*cos(psi-phi), rather than
from counting cells. T60 is scoped to check whether the two entropy formulas are
consistent (same physics, two derivations) before treating this as a new area-law
derivation.

### [x] T60 — Relative Entropy From Phase Mismatch — DONE (Parts 126 + 127)

**Status:** DONE (2026-07-08). Task 3 (Part 126): Sudoku 9/10. Task 2 (Part 127): Sudoku 12/12.
**Result (Task 3):** S_rel := 1-alpha (the proposal's candidate) is NOT the same object
as Part 86's S_PDTP = k_B*ln(2)*A/a_0^2 -- S_rel is a local continuum scalar (a renaming
of the existing V=g*cos(psi-phi) coupling, [ASSUMED] not derived); S_PDTP is a discrete,
horizon-area-extensive counted entropy. No limit of one reduces to the other (ratio
1.4427, Eq 126.2). S_rel CANNOT derive an area law by itself -- doing so requires
postulating an area integral (Eq 126.3) that is structurally the SAME TYPE of assumption
Part 86 already made via cell counting; it is not a free derivation. Using the
independently-established alpha_horizon=0 result (Part 98/T1, TIR), the postulated area
integral gives a THIRD candidate lattice spacing a_0 = 2*l_P (Eq 126.4) -- within 20% of
Part 86's 1.665*l_P pairwise, but the FULL three-way spread (adding Sakharov N_eff,
Part 83) is 30.3%, WIDER than the existing two-way 18% spread (Part 86 Sec 5.5). Honest
finding, not hidden (Sudoku T10 recorded miss).
**Recommendation:** Tasks 1 and 4 (derive S_rel from the Lagrangian; attempt the full
area-law chain) NOT RECOMMENDED as literally proposed -- would restate existing content.
**Task 2 DONE (Part 127, Phase 95):** phi_-'s own dynamics DO reproduce Part 86's
ln(2)-per-cell factor EXACTLY -- see Task 2 checklist item below for the full result.
T60 net verdict: the external proposal as literally stated does not work, but the
question it raised, pursued seriously, upgraded one Part 86 input from ASSUMED to
DERIVED. No further T60 work planned (Task 5 not needed -- Task 2's result reproduces
an EXISTING number rather than introducing a new one requiring the full Sudoku suite).
**Scripts:** `simulations/solver/t60_relative_entropy_prereq.py` (Task 3, Part 126);
`simulations/solver/t60_task2_horizon_degeneracy.py` (Task 2, Part 127)
**Logs:** `simulations/solver/outputs/t60_relative_entropy_prereq_20260708_171626.txt`;
`simulations/solver/outputs/t60_task2_horizon_degeneracy_20260708_181131.txt`
**Docs:** `docs/research/nonlinear_einstein.md` Sections 10 (Part 126) and 11 (Part 127)
**Source:** `docs/fable_notes/fable notes to check 02.md` (external ChatGPT session, 2026-07-08)

**Candidate hypothesis [SPECULATIVE, from the notes]:**
```
   S_rel ~ 1 - cos(Delta_theta) = 1 - V/g   ,   Delta_theta = psi - phi   (candidate)
```
Small-mismatch limit: 1 - cos(x) ~ x^2/2, so S_rel ~ (Delta_theta)^2 -- a standard
quadratic information-geometry form. At Delta_theta = 0 (full lock): S_rel = 0. At
Delta_theta = pi/2 (alpha = 0, full decoupling): S_rel maximal.

**Task checklist (from the notes, triaged against Part 86 by Task 3):**
1. [ ] CLOSED / NOT RECOMMENDED — derive an entropy functional directly from the
   existing U(1) Lagrangian. Part 126 found S_rel=1-alpha is [ASSUMED] (a renaming),
   not derivable from the Lagrangian's variational structure; no further work planned.
2. [x] DONE (Part 127, Phase 95) — repeat for the two-phase Lagrangian; investigate
   whether phi_- (surface mode) corresponds to boundary/horizon information. RESCOPED
   by Part 126: can phi_-'s OWN dynamics reproduce/refine Part 86's ln(2)-per-cell
   factor, rather than assuming 2-state counting? ANSWER: YES, EXACTLY. cos(D+)=0 at
   the horizon (Part 98) has exactly 2 roots (D+=+-pi/2); each sources a phi_- vacuum
   (+pi/2 or -pi/2) via the Part 61 coupling, both at V_min=-2g EXACTLY (degenerate);
   the two branches are CP-conjugate (Part 125's already-proved CP-evenness); ground-
   state degeneracy=2 gives S_cell=k_B*ln(2) EXACTLY matching Part 86 Eq 86.7's
   ASSUMED value (ratio=1.000000). Mass m^2=2g branch-independent (consistent w/
   Part 113). CP-violation (Part 125) splits degeneracy by ~1e-13 (negligible,
   [SPECULATIVE] magnitude only). Does NOT determine a_0 (Part 86 Sec 8.3 still OPEN).
   12/12 Sudoku (1 representation bug found+fixed during work, not a physics error).
3. [x] DONE (Part 126) — **PREREQUISITE CHECK:** does S_rel reduce to, or relate
   to, S_PDTP = k_B*ln(2)*A/a_0^2 (Part 86) in any limit? Answer: NO, they are
   different kinds of object (local continuum scalar vs discrete horizon-counted
   entropy); no limit connects them. See Result summary above.
4. [ ] CLOSED / NOT RECOMMENDED — attempt the chain phase mismatch -> relative
   entropy -> area variation -> Einstein equations. Part 126 found this requires
   the same postulate Part 86 already made (Eq 126.3) and does not tighten the
   existing O(1) uncertainty (Section 10.6); would restate existing content.
5. [ ] PENDING, contingent on Task 2 — full Sudoku suite: two-phase compatibility
   (Part 61/63), Newton's laws, GR recovery (Part 112), Hawking derivation
   (Part 24/111), PPN (Part 112), massive breathing mode (Part 62/119). Only
   relevant if Task 2 produces a new result to test.

**Deliverables (once scoped):**
- Script: `simulations/solver/t60_relative_entropy.py` (if the prerequisite check
  in task 3 finds new content beyond Part 86)
- Doc: section in `docs/research/nonlinear_einstein.md` (extend Part 86, do not
  duplicate) OR new `docs/research/relative_entropy_bridge.md` if genuinely distinct

---

## Group D — Millennium Prize Problem Connections

**Context:** Opened 2026-07-11 while reviewing an external paper (Klingman, "The Origin
of Quarks in Quantum Gravity," JMP 2024) that invoked the Yang-Mills Millennium Problem's
NAME to lend credibility to an unrelated, self-contained derivation. That review prompted
a full pass over all seven Millennium Prize Problems to check honestly which (if any)
PDTP actually touches. Reference doc:
`docs/technical/The Seven Millennium Prize Problems.md` (all seven, with type,
plain-English description, and an explicit relevance verdict for each).

**Screened out, not filed as TODO items (no plausible PDTP connection):**
P vs NP, Hodge Conjecture, Birch and Swinnerton-Dyer Conjecture. Filing these anyway
would be exactly the kind of unearned-connection padding this project's rigor rules
exist to prevent.

**Filed below (all indirect; none claim to solve or contribute to the actual problem):**

### [ ] T61 — Riemann Hypothesis Connection Revisit — PENDING [SPEC, LOW PRIORITY]

**Status:** PENDING
**Source:** `docs/technical/The Seven Millennium Prize Problems.md` #3; cross-ref
TODO_03.md Category H (H1-H4, all SPECULATION, no calculation started)

**What:** TODO_03's Riemann-zeta thread has sat dormant with no concrete starting point.
Consolidate its references with the new Millennium Problems doc, and scope (not
attempt) whether any PDTP structure -- condensate mode density, the phase spectrum of
psi/phi excitations, or the biharmonic dispersion relation -- could plausibly relate to
zeta zero statistics in a Hilbert-Polya sense (zeros as eigenvalues of a physical
Hermitian operator). This is a genuinely hard, unsolved problem in pure mathematics;
the honest expectation is that this stays speculative indefinitely unless a concrete
operator candidate emerges from PDTP's own equations, not the reverse.

**Deliverable:** short scoping note only (no script) -- either a candidate operator
worth writing up, or an explicit NEGATIVE ("no candidate identified") filed back to
TODO_03 Category H.

---

### [ ] T62 — Yang-Mills Mass Gap Non-Overclaiming Statement — PENDING [MEDIUM, integrity/scoping]

**Status:** PENDING
**Source:** `docs/technical/The Seven Millennium Prize Problems.md` #4; direct trigger
for opening Thread D

**What:** PDTP already uses "mass gap" language internally (m^2 = 2g for phi_- at full
lock, Part 62/119; omega_gap = m_P*c^2/hbar throughout) and runs real lattice SU(3)
gauge theory calculations (Parts 37-41: Wilson action, Metropolis Monte Carlo, string
tension). Both are genuinely useful PDTP results. Neither is a contribution to the
axiomatic Clay Millennium Problem (rigorous constructive QFT existence + proof of a
mass gap satisfying the Wightman/Osterwalder-Schrader axioms). The risk: future
sessions (or external readers) could conflate the two, exactly as the external paper
reviewed 2026-07-11 conflated its own private "mass-gap existence theorem" with the
real, unsolved problem.

**Deliverable:** a short, explicit scoping paragraph -- added to
`docs/research/equation_reference.md` or a new short note -- stating plainly what
PDTP's mass-gap results are (effective-theory results internal to the PDTP Lagrangian)
and are NOT (no claim on the Clay problem). No new derivation required; this is a
documentation/integrity task.

---

### [ ] T63 — Navier-Stokes / Superfluid Condensate Scoping — PENDING [SPEC, LOW PRIORITY]

**Status:** PENDING
**Source:** `docs/technical/The Seven Millennium Prize Problems.md` #5

**What:** PDTP's spacetime condensate is described in Gross-Pitaevskii/superfluid terms
(Part 34: c_s = c exactly; general wave-effects catalog, Part 28c). Classical
Navier-Stokes governs viscous fluid flow -- a different regime (classical, dissipative,
3D PDE) from PDTP's quantum phase-field equations (dispersive, non-dissipative at the
level considered so far). Scope whether there is ANY legitimate bridge, or whether this
is purely a loose surface-level analogy (superfluid vs. viscous fluid) not worth
pursuing further.

**Expected outcome:** NEGATIVE -- but must be stated explicitly with reasoning, not
silently assumed, per the Open Problem Tracking Rule.

**Deliverable:** short scoping note only (no script).

**UPDATE 2026-09-10 (user note, `docs/misc/notes 2026-09-10.txt`):** Sabine
Hossenfelder YouTube video discussing OpenAI's claimed progress on the NS
Millennium Problem, reportedly using "a value 0 or a vortex" to handle the
singularity/blow-up issue. Source video/underlying paper not yet identified
or verified -- when this item is picked up, first locate and verify the
actual claim (per URL Rules -- do not cite unverified), then check it two
ways: (a) against standard NS mathematics as usually stated, and (b) against
PDTP's own vortex-core treatment (Part 33 winding number, healing length
xi = a_0/sqrt(2), Part 34) to see whether either bears on PDTP's existing
GP-condensate description. Treat as a concrete entry point for this item
rather than a reason to change its LOW priority.

---

### [ ] T64 — Poincaré/Geometrization Method Scoping — PENDING [SPEC, LOW PRIORITY]

**Status:** PENDING
**Source:** `docs/technical/The Seven Millennium Prize Problems.md` #7

**What:** The Poincaré Conjecture itself is solved and has no direct PDTP content. But
Perelman's SOLUTION METHOD -- Ricci flow (∂g/∂t = -2*Ric(g), a geometric relaxation
equation) combined with "surgery" to handle singularities -- is a general mathematical
TOOL, independent of the specific theorem it was used to prove. PDTP already compares
competing topological defect configurations by energy (Part 106: Hopf-link vs.
Y-junction baryon, E_H/E_Y = 2*pi). Scope whether a Ricci-flow-like relaxation dynamic
could offer a more systematic (rather than case-by-case) way to identify PDTP's
topological ground states, or whether the existing energy-comparison approach is
already sufficient and this would add complexity without new results.

**Deliverable:** short scoping note only (no script) -- proceed to a full investigation
only if a concrete, tractable formulation emerges.

---

## Previously Open — Now Resolved

| Item | Resolution | Part | Key result |
|------|-----------|------|-----------|
| T50 — Lambda causal-sync check | DONE, 11/11 Sudoku | Part 123 (Phase 91) | C = 3*Omega_Lambda = 2.054 (closed form); 2.7% from derived factor 2; z_lock ~ 0.03 if C = 2 |
| T55 — Dvali-Gomez attractor | PARTIAL, 12/12 Sudoku | Part 124 (Phase 92) | alpha_gr=1 = stability boundary (one-sided attractor); m_cond <= m_P*O(1) DERIVED; equality step OPEN (124-O1) |
| T60 Task 3 — Relative entropy prerequisite check | DONE, 9/10 Sudoku | Part 126 (Phase 94) | S_rel != S_PDTP (different object types); cannot derive area law without Part 86's same postulate; Tasks 1/4 closed |
| T60 Task 2 — phi_- horizon degeneracy | DONE, 12/12 Sudoku | Part 127 (Phase 95) | Two CP-conjugate horizon branches source exactly-degenerate phi_- vacua; S_cell=k_B*ln(2) EXACTLY matches Part 86 Eq 86.7 (ASSUMED -> DERIVED); a_0 still open |

---

## Assets

**HTML Visualizations (Gemini, 2026-07-04):**
- `assets/visualizations/gemini-code-1783012329313.html` -- Planck Vortex Relic (n=1) animation
- `assets/visualizations/pdtp_spacetime_and_matter.html` -- Spacetime phase-locking animation
Open in any browser.

**Source notes (Fable sessions):**
- `docs/fable_notes/session_summary_dm_mcond_unification.md` -- DM/m_cond session (2026-07-02)
- `docs/fable_notes/instruction_lambda_locking.md` -- T46 attack plan (2026-07-02)
- `docs/fable_notes/desi_update_lambda_locking_amendments.md` -- DESI DR2 update (2026-07-04)
