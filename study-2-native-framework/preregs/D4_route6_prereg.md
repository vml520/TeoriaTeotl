# D4 — Gravity's flow *(route 6: both sizes of the cell near a concentration, in three dimensions)*

> **BANNER (2026-11-28, added after the run; the registration below is unchanged):**
> - **As registered:** SQUEEZED, LOCAL at both strengths. V. Luna's identity FAILS at U₀ = 0.5; at U₀ = 1.0
>   C2 fails, so it is untestable there.
> - **Post hoc** ([`../code/d4_cell3d_diag.py`](../code/d4_cell3d_diag.py)):
>   - **The time readings were snapshots of a background oscillation.** Over 16,000 ticks the clock's mean
>     rate change is −1 × 10⁻⁸: **unchanged**.
>   - **The "squeeze" is a delay picked up at the centre** (+0.66 ticks, then carried outward unchanged). The
>     signal is longer than the concentration (kR ≈ 0.8), so this is a scattering delay, **not a resolved cell
>     size**. Route 5b's planar crossing went the other way.
> - Outputs: [`../code/d4_cell3d_out.txt`](../code/d4_cell3d_out.txt) and
>   [`../code/d4_cell3d_diag_out.txt`](../code/d4_cell3d_diag_out.txt).

*Registered 28 November 2026, before the script was written. Study II, D4 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("Register and run both").
One route, one verdict.*

## Why

Route 5b read the cell's size in space (stretched, local), but not its size in time: in one dimension the
concentration shifted the whole line's common rate. In three dimensions the background settles (route 1), so
both sizes can be read at once. That allows V. Luna's identity to be tested directly: does the cell squeeze in
space by the same factor that its clock slows?

**Route 7 (E₄) was not registered**, for an algebraic reason:
- E₄ is built from commutators, ∫|[Lᵢ, L_j]|².
- The clock's turning lives in the field's central phase, and the centre commutes with everything.
- So the turning drops out of E₄ identically, and a concentration of turning cannot change it.

This is verified numerically in [`../code/d4_e4_check.py`](../code/d4_e4_check.py), a check and not a route.

## The field and the signal

- **The field.** Route 1's, in spherical symmetry: the frame variant's rank-1 clock direction at λ = 0.20,
  ε = 1/20, ω₀ = 0.02 rad per tick, and the moving law's three-point stencil.
  - The grid uses u = rψ with dr = 1.5 ℓ₀ out to r = 1500, with an absorbing layer beyond r = 1200.
  - The concentration is a well of radius 20, at U₀ = 0.5 and 1.0, switched on over 500 ticks and **settled for
    80,000 ticks**.
- **The signal.** A small spherical phase shell at r = 400, ψ → ψ(1 + iη g) with η = 10⁻⁴ and g a Gaussian of
  width 25.
  - Its inward half passes through the centre and comes back out. It is read as the difference between twin
    runs, with and without the shell, so the background cancels exactly.
  - The same is done in vacuum twins.
- **Detectors** at r = 300, 200, 100 and 60. Each is read twice: inbound, and outbound after the centre, in
  windows that do not overlap.

## Measurements

- **The delays.** Each detector's delay against the vacuum is found by cross-correlation within its window,
  refined by a parabolic fit.
- **The cell's size in space.**
  - **Inbound shells:** n − 1 = (Δt at the inner detector − Δt at the outer detector) × c_vac / (shell width),
    for [200, 300], [100, 200] and [60, 100].
  - **The core:** n_core − 1 = (Δt outbound at 60 − Δt inbound at 60) × c_vac / 120, over the path 60 → 0 → 60.
- **The cell's size in time.** The clock's rate (phase advance per tick) at r = 5, 30, 60, 100 and 300, in the
  settled background, against the vacuum.

## Controls

- **C1:** the vacuum's inbound segment speeds (300 → 200 → 100 → 60) must agree to within 1%, and must match the
  phase mode's predicted speed, 0.938, to within 2%. If C1 fails, nothing is read.
- **C2:** at r = 300 the clock's rate must be within 10⁻⁵ of the vacuum. If C2 fails, the time size is void.

## Prediction (algebra, before the run)

- **Space:** STRETCHED, LOCAL. Inside r < 20, c_s ≈ 0.961, so with 40 of the core's 120 ℓ₀ inside,
  n_core − 1 ≈ −0.008 for U₀ = 0.5. The shells beyond 60 should show |n − 1| < 10⁻³.
- **Time:** the rates lock, so the clock is **unchanged** (|δω/ω| ≲ 10⁻⁶).
- **V. Luna's identity therefore FAILS:** the space size changes, slightly and the wrong way, while the time size
  does not.

## Verdict

- **The space size of the core:** SQUEEZED (n_core > 1, with the two-way delay above 0.02 ticks), STRETCHED
  (n_core < 1), or NONE.
- **The range:** LONG-RANGE if the [100, 200] shell's |n − 1| is at least 10% of the core's; LOCAL otherwise.
- **The time size:** the clock's rate change at r = 5.
- **V. Luna's identity:** **HOLDS** if C2 passes, n_core > 1, and the clock at r = 5 is slowed by
  (n_core − 1) to within 20%. **FAILS** otherwise.
