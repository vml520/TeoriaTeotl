# D4 — Gravity's flow *(route 5b: the size of the cell near a concentration, measured properly)*

> **BANNER (2026-11-28, added after the run; the registration below is unchanged):**
> - **C1 passes.**
> - **The cell's size in space: STRETCHED, LOCAL.**
>   - Signals cross the concentration *faster* than empty vacuum, arriving 1.1 and 1.8 ticks early.
>   - The slab's index is 0.953 and 0.918. Reflection at its edges makes those magnitudes uncertain.
>   - Beyond 100 ℓ₀ the effect is under 5% of its value inside.
> - **C2 fails, so the clock's rate (the time size) is void.** The one-dimensional line's common rate stays
>   shifted by +0.5 to +0.9% everywhere. **V. Luna's identity is not testable here.**
> - Output: [`../code/d4_cell2_out.txt`](../code/d4_cell2_out.txt).

*Registered 28 November 2026, before the script was written. Study II, D4 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("let's find the cell size
near a concentration"). This repeats route 5 ([prereg](D4_route5_prereg.md)), whose control C1 failed because
of two flaws in its measurement. The question, the field, the signal and the prediction are route 5's. Only the
measurement changes.*

## What changes from route 5

1. **The delay is measured by cross-correlation.** At each detector, the signal in the slab runs is
   cross-correlated with the same detector's signal in the vacuum runs. The lag of the best match, refined by a
   parabolic fit, is that detector's delay Δtᵢ. It is precise well below one tick.
2. **Only long segments are read.**
   - The near-field index comes from delay differences: n − 1 = (Δt_b − Δt_a) · c_vac / (x_b − x_a).
   - It is taken over the slab, [−20, +20]; the near shells, [+20, +50] and [+50, +100]; and the far shell,
     [+100, +300].
3. **The background must be settled.** The settling time is 100,000 ticks.
   - **New control C2:** the clock's rate at the farthest detectors (±300 ℓ₀) must be within 10⁻⁵ of the vacuum
     rate.
   - If C2 fails, the clock-rate (time size) reading is void and is reported as such. The signal timing is still
     read, because the twin runs cancel the background exactly.

## Controls

- **C1:** the vacuum's arrival times, by the centroid of each detector's signal energy, give segment speeds over
  [−300, −100], [−100, +100] and [+100, +300]. These must agree to within 1%, and must equal the phase mode's
  predicted speed 0.938 to within 2%. If C1 fails, nothing is read.
- **C2:** as above, for the time size only.

## Prediction and verdict

Route 5's, unchanged:
- **Prediction:** STRETCHED (n ≈ 0.976 inside for U₀ = 0.5, and about 0.967 for U₀ = 1.0), LOCAL, with the
  clock's rate unchanged and V. Luna's identity failing.
- **Verdict on the space size:** SQUEEZED (n > 1 inside the slab, with the total delay above 5 × the vacuum's
  delay scatter), STRETCHED (n < 1), or NONE.
- **The range:** LONG-RANGE if (n − 1) in the far shell, [+100, +300], is at least 10% of its value inside;
  LOCAL otherwise.
- **The identity:** HOLDS if the space squeeze and the clock's slowing agree to within 20%.
