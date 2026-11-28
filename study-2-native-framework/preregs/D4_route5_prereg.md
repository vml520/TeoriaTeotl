# D4 — Gravity's flow *(route 5: the size of the cell near a concentration of turning)*

> **BANNER (2026-11-28, added after the run; the registration below is unchanged):**
> - **CONTROL C1 FAILED, so nothing is read.** The vacuum's segment speeds spread by 4.7%, against the 1%
>   registered.
> - **Two flaws in the measurement:**
>   - peak-picking on a 40 ℓ₀-wide signal across 10 ℓ₀ segments is too coarse;
>   - the one-dimensional background never settled: every detector ran 0.5–0.9% fast, a global transient.
> - **Re-registered as route 5b** ([`D4_route5b_prereg.md`](D4_route5b_prereg.md)).
> - Output: [`../code/d4_cell_out.txt`](../code/d4_cell_out.txt).

*Registered 28 November 2026, before the script was written. Study II, D4 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna: "let's find the cell size
near a concentration". One route, one verdict.*

## Why

**V. Luna's reading** (recorded under D4): length contraction and time dilation are one thing. Near a
concentration of turning, the cell (one minimum length by one tick) is squeezed in space and stretched in time
by the same factor. Seen from far away, then, a signal near the concentration covers less distance per tick.

**This route measures the cell's two sizes near a concentration, in the field itself:**
- **its size in space:** how far the field's signals travel per tick there, against far away. This is an
  effective index n = v_far / v_local, where n > 1 means a squeezed cell;
- **its size in time:** the local clock's rate, the field's phase advance per tick.

⚠ **Light is not yet derived (D8).** The signal used is the field's lightest wave, the phase mode, labelled as
such.

## The field

Route 1's field, in planar geometry so that a signal can cross the concentration:
- **The field.** The frame variant's rank-1 clock direction at λ = 0.20, with ε = 1/20, a vacuum turning at
  ω₀ = 0.02 rad per tick, and the moving law's three-point stencil.
- **The grid.** A line of length 1800 ℓ₀ with dx = 1.5 ℓ₀, and absorbing layers 200 ℓ₀ wide at both ends, held at
  the turning vacuum.
- **The concentration.** A slab well |x − x_c| < 20 (with a tanh edge of width 2), U₀ = 0.5 and 1.0, switched on
  over 500 ticks and settled for 20,000 ticks.
- **The signal.** A small phase bump, ψ → ψ(1 + iη g) with η = 10⁻⁴ and g a Gaussian of width 40, placed
  400 ℓ₀ before the slab. It splits into two movers; the one moving toward the slab is followed.
- **The read-out.** The signal is read as the difference between twin runs, with and without the bump, so the
  settled background, sloshing included, cancels exactly.
- **Arrival times.** These are taken at detectors from x_c − 300 to x_c + 300, as the peak of the signal's phase
  perturbation, with parabolic interpolation. The same is done in a twin set of runs with no slab (the vacuum).

## Measurements

- **The index per segment between detectors:** n = v_vac / v_slab.
- **The total delay** at x_c + 300, against the vacuum. A positive delay means a squeezed cell (Shapiro-like).
  A negative one means a stretched cell.
- **The clock's rate** (the time size) at each detector, in the settled background, against the vacuum.

## Controls

- **C1:** the vacuum's segment speeds must be uniform, with a spread below 1%. They must also equal the phase
  mode's predicted speed c_s = √(M²/(M² + 4ω₀²)) = 0.938 to within 2%, where M² = 2x₀V″(x₀). If C1 fails,
  nothing is read.

## Prediction (algebra, before the run)

Inside the concentration the amplitude is larger, so M is larger and c_s is closer to 1.
- **For U₀ = 0.5:** c_s,in ≈ 0.961 against 0.938 outside, so n ≈ 0.976 inside, and a total delay of about
  −1.0 tick through the slab.
- **For U₀ = 1.0:** c_s,in ≈ 0.965.
- **Shape:** the cell is **stretched, not squeezed**. Only the amplitude's range (about 9 ℓ₀) is affected, so the
  effect is **local**. The clock's rate is locked and therefore unchanged.

## Verdict

- **SQUEEZED near the concentration** if n > 1 in the segments inside the slab, and the total delay exceeds
  5 × the vacuum's timing scatter.
- **STRETCHED** if n < 1 there.
- **NONE** if |n − 1| is within the noise.
- **The range:**
  - **LONG-RANGE** if (n − 1), in the segments more than 48 ℓ₀ from the centre (over three amplitude ranges
    beyond the edge), is at least 10% of its value inside;
  - **LOCAL** otherwise.
- **V. Luna's identity:** **HOLDS** if the cell is squeezed in space and the clock slowed by the same factor,
  to within 20%; **FAILS** otherwise.
- **Expectation:** STRETCHED, LOCAL, with the identity failing. The field's own dynamics would then not squeeze
  the cell.
