# Cosmic Birefringence — POSSUM Radio Galaxies + ACT×Planck (Note)

**Filed:** 2026-12-29 (CLAUDE OPUS 5.5). **Tracks:** TODO_04 T98. **Status:** note only — no new
PDTP derivation here; the PDTP analysis is the open question T98.

**Source paper:** Brüggen, M. et al. (2026), "Parallel and perpendicular: a two-population test
with POSSUM radio galaxies confirms hint of CMB birefringence",
[arXiv:2611.31411](https://arxiv.org/abs/2611.31411). PDF committed at `assets/pdfs/2611.31411v1.pdf`.
**CMB input:** Eskilt, J.R. et al. (2026), ACT×Planck, [arXiv:2608.06480](https://arxiv.org/abs/2608.06480).
**Video that prompted the note:** Sabine Hossenfelder, "Physicists Are Closing In on Dark Energy",
[YouTube](https://www.youtube.com/watch?v=dEVUis_uG-Y). (The video transcript is not reproduced here;
summary and link only.)

---

## 1. Plain English summary

Light is a wave that wiggles in a particular direction (its *polarization*). "Cosmic birefringence"
means the universe slightly twists that direction as light travels. Standard physics (GR plus the
Standard Model) says the twist is exactly zero. Several CMB analyses now see a small twist of about
**0.28°**, at roughly 5σ when combined — a strong hint, not yet beyond doubt, because a tiny error in
how telescopes' polarization angles are calibrated looks exactly the same.

This paper adds a completely different light source: radio galaxies. Their jets give a built-in
"ruler": polarization lines up either perpendicular or parallel to the jet. If space twists the light,
both groups shift by the same angle. The radio galaxies alone give 0.48° ± 0.35° — weak by itself
(1.4σ) but the **same sign and size** as the CMB, from an independent instrument.

The radio galaxies are much closer (redshift z ≈ 0.5, light that left ~5 billion years ago) than the
CMB (z ≈ 1100). Seeing a twist in *both* means whatever causes it was still acting recently — pointing
to a field that is **still changing today**, like a slowly rolling dark-energy field.

## 2. Numbers (from the paper)

| Measurement | β (CMB convention) | Significance | Source |
|---|---|---|---|
| POSSUM radio galaxies alone | 0.48° ± 0.35° (± 0.46° incl. calibration) | 1.4σ | arXiv:2611.31411 |
| ACT × Planck | 0.277° ± 0.057° | ~4.9σ | arXiv:2608.06480 |
| Combined | 0.282° ± 0.056° | 5.0σ | arXiv:2611.31411 |
| (earlier) Planck + WMAP | 0.342° ± 0.09° | 3.6σ | arXiv:2205.13962 |

- Sample: 33,298 polarized components in 16,649 double radio sources (POSSUM, ASKAP).
- Radio sign convention: IAU, −0.48°; converted to the CMB convention above.
- Radio weight in the combination: ~4%. The 5σ is CMB-dominated.
- Systematic: a common polarization-angle calibration offset is degenerate with β (handled with a
  0.3° prior). Robustness: perpendicular and parallel groups agree; sky-region splits consistent;
  injected rotations recovered to 0.001°.

## 3. What it means for PDTP

### 3.1 Prediction 17 is in tension at ~5σ [ASSUMED inputs: data above]

Prediction 17 (Part 159, `falsifiable_predictions.md`) says: *if* PDTP's phase couples to photons
through the axion-type term, the static locked vacuum gives θ_CB = 0. With the axion-type formula
(Part 159, Eq F.29, [DERIVED, SymPy VERIFIED]):

```
beta = (alpha * C / (4 pi)) * Delta_phi
```

$$
\beta = \frac{\alpha C}{4\pi}\,\Delta\phi
$$

Setting β = 0.282° = 4.92×10⁻³ rad and α = 1/137.036:

```
C * Delta_phi = 4 pi beta / alpha
              = 12.566 * 4.922e-3 * 137.036
              = 8.48 rad          (1-sigma range +/- 1.68 rad)
```

$$
C\,\Delta\phi = \frac{4\pi\beta}{\alpha} \approx 8.5\ \text{rad}
$$

(Arithmetic checked numerically in Python, 2026-12-29: 8.476 ± 1.683 rad.)

So the field coupled to light must change by about 8.5/C radians along the light path. The radio
result says a good part of that change happened since z ≈ 0.5.

**Plain English:** PDTP's "frozen" vacuum predicts no twist. The data say there is one, and that it
built up recently. So *either* PDTP's phase does not couple to light at all (then PDTP is silent, like
GR), *or* some PDTP field must be slowly moving today. This is not a kill of PDTP — GR is in the same
position — but it rules out "PDTP phase couples to light + static vacuum".

### 3.2 Open question (T98): could φ₋ do it? [SPECULATIVE]

φ₋ is PDTP's slowly rolling dark-energy field (Part 119, w₀ ≈ −0.92). A rolling field is exactly the
late-time type the radio data favour. But the repository has **no derived value** for how far φ₋
has rolled along a light path:

| Record | What it is | Usable as Δφ₋? |
|---|---|---|
| Part 87 / Part 117 O2 / Part 159 | φ₋_vac ~ 10⁻⁷⁰ rad — a *static displacement*, placeholder guess "explicitly flagged as open, not derived" | No (static, not a roll; not derived) |
| T51 (Eq T51.5, corrected Part 157) | 1.5525 rad — the value *required* if g_dyn were (wrongly) put in the Λ formula; T51 **rejected** it | No (rejected consistency probe) |
| Part 119 slow roll | w₀ ≈ −0.92, ε, m/H = 3√ε — a rolling field, but its excursion in radians was never computed | **Not yet computed** — this is the gap |

*(Correction 2026-12-29: an earlier draft of this note and of the 2026-12-29 review listed T51's
1.55 rad as an "O(1) excursion on record". That was wrong — it is a rejected probe value.)*

So PDTP currently cannot say whether φ₋ predicts 0° or ~0.3°. The missing piece is the size of the
roll Δφ₋ since z ≈ 0.5 and since recombination, in radians, which needs Part 119's slow roll plus the
field's stiffness normalisation (tied to the g-definition problem, TODO_05 T72). T98 investigates this
as a Forced Checklist Check.

## 4. Status

- Prediction 17 status updated (user-approved 2026-12-29).
- T98 recorded OPEN in TODO_04 (Phase 10); worked 2026-12-29 as Part 164
  ([birefringence_phi_minus_roll.md](birefringence_phi_minus_roll.md)): φ₋ roll since recombination
  0.086 rad → needs C ≈ 99; tomography ratio β(0.5)/β(CMB) ≈ 0.58.
- Sources added to `docs/technical/glossary_sources.md` (P141, P142, video).
