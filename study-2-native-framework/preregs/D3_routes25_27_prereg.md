# D3 — What the frames are, continued *(routes 25, 26 and 27: the twist test done cleanly; the no-selector count; the double flip)*

> **BANNER (2026-11-24, added after the runs; the registration below is unchanged except one pre-run fix: the G3
> prediction was aligned with its verdict line at f = ½, before the script ran):**
> - **Control passes.** Frames give 3 still and 3 moving; the rates explain the whole signal, with no
>   nonlinear residue.
> - **Route 25, arm a: unresolved.** At f = 0.75 and R = 0.05, the untwisted clock does not hold one locked
>   cloud (mean overlap 0.13–0.65).
>   - *Post hoc, not counted:* still gives three strong directions and a weak fourth; moving gives four.
> - **Route 25, arm b: 4.** At f = 0.4, from a random start, one cloud forms; it is moving.
> - **Route 26: moving 6, still 6.** The prediction was 5 still, so the moving mean is *not* the explanation.
>   The still arm's sixth direction is weak, but above the threshold at both settings.
> - **The hypothesis "the continuum's dimension = the vacuum's" is REFUTED** by the registered rule: no
>   selector, still, gives 6 on a five-dimensional vacuum.
>   - *Post hoc, not counted:* every resolved count equals the number of rate numbers each clock carries.
> - **Route 27: TRAP CONFIRMED.**
>   - G1 matches the algebra exactly.
>   - G2: the trap holds at every jitter at which syncing itself holds.
>   - G3: no double flips at f ≤ ½ (16 of 16 runs reach one cloud); at f > ½, 23 of 24 random histories fall in.
> - Outputs: `../code/d3_frames2_r{25a,25b,25c,26m,26s,27}_out.txt`.

*Registered 24 November 2026, before the script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("register and run").
These routes follow from routes 22–24 ([prereg](D3_routes22_24_prereg.md)). Each route has its own verdict.*

## A candidate explanation, registered so it can fail

Route 24 found at least six directions on a five-dimensional vacuum. Here is a candidate reason.

**On some clocks, one combination of rates does nothing at a given instant.**
- **The untwisted clock (S¹ × S²).** Precession about the clock's own direction n̂ leaves n̂ where it is.
- **The no-selector clock (Ψ = u v†).** Turning u about its own axis and v about its own axis by the same
  angle changes only an overall phase, which Ψ does not see.

**Which combination is inert depends on where the population's mean state sits.** If the mean state moves
during the run, the time-averaged distances let the inert combination act, and the count goes up by one.

**A frame has no inert combination.** Every rotation moves a frame (SO(3) acts on itself freely). So its count
should not depend on whether its mean state moves.

**Predictions:**

| clock | vacuum dimension | mean state still | mean state moving |
|---|---|---|---|
| frame (SO(3)) | 3 | 3 | 3 |
| untwisted (S¹ × S²) | 3 | 3 | 4 |
| no selector (u v†) | 5 | 5 | 6 |

**"Still"** means each clock's rates have their population mean subtracted, and there is no common turning in
the direction part. The mean state then moves only by slow jitter diffusion. **"Moving"** uses the rates as
drawn, with their small population mean and any common turning. The mean state's motion is tracked and
reported, as its path length and its time-averaged alignment.

## The measurement: rate-driven dimension (repairs route 24's)

Route 24's calibrated dimension misread uneven spreads, because the reference sets were isotropic balls. From
here on:

1. **The floor.** An identical-rate control with the same start, J and σ. Its largest embedding eigenvalue is
   λ_floor.
   - **Precondition:** the control must be **one cloud**: the largest group (O > 0.9) holds at least 90% of the
     clocks. If it doesn't, the arm is UNRESOLVED.
2. **The signal.** Embedding eigenvalues above 2 λ_floor; their coordinates, scaled by √eigenvalue, give the
   signal coordinates.
3. **The rate-driven dimension k.** Regress the signal coordinates on each clock's own rate numbers (with an
   intercept), then count the eigenvalues of the rate-explained part that lie above 2 λ_floor.
   - k is counted only if the rates explain **at least 80%** of the signal. Otherwise the arm is "driven, not
     linear", which counts as unresolved.
   - Residual eigenvalues above 2 λ_floor are reported as nonlinear directions.
4. **Settings must agree.** An arm's result is k only if both settings give k.
5. The old calibrated correlation dimension is reported alongside, for continuity.

---

## Route 25 — the twist test, done cleanly

Route 23 failed because the untwisted clock fell into the double flip. Here its population starts synchronised,
or uses a weighting where there is no trap.

**Arms.** Settings for a and c: (J, R, σ) = (0.1, 0.05, 0.02) and (0.1, 0.05, 0.05).

- **a. Untwisted clock, f = 0.75, synchronised start.** Route 23's model and rates: a phase rate uniform over
  ±R, plus a precession vector ω⃗ in a ball of radius R. Run twice:
  - **still:** rates with their means removed;
  - **moving:** rates as drawn.
- **b. Untwisted clock, f = 0.4, random start.** At f < ½ the double flip is not a trap. Rates as drawn.
  - Settings use **R = 0.02**: at f = 0.4 the direction's coupling (fJ = 0.04) cannot hold precession rates up
    to 0.05.
- **c. Control with a known answer: frames.** Route 20's model, with vector rates in a ball of radius R. Run
  twice:
  - **still:** means removed, no common turning;
  - **moving:** rates as drawn, common turning (0, 0, 0.2).

**Verdict.**
- **Control first.** Arm c must give 3 still and 3 moving. If it doesn't, the measurement is at fault and
  nothing else in routes 25–26 is read.
- **Readings for arm a:**
  - **TWIST NOT NEEDED** if still = 3 and moving = 3.
  - **THE TWIST FIXES THE COUNT** if still = 3 and moving = 4. The untwisted clock's count would then depend on
    whether its mean state moves; the frame's would not.
  - **TWIST ESSENTIAL** if still = 2.
  - Any other outcome is reported as it is.
- **Arm b:** reports whether the random start reaches one cloud, and its k (predicted 4, since it is moving).

## Route 26 — the no-selector count, measured for uneven spreads

Route 24's model.
- **moving:** the same seeds and rates as route 24, so its runs reproduce route 24's. This is checked: the floors
  and top eigenvalues must match route 24's printed values.
- **still:** the same draws with their means removed, and no common turning.

**Predictions:** moving 6, still 5.

**Verdict.**
- **EXPLAINED** if moving = 6 and still = 5. The sixth direction would come from the moving mean state.
- **MORE THAN THREE** if both are ≥ 4, whatever the split.
- **REFUTED** if either is ≤ 3.

## The hypothesis, decided here

**"The continuum's dimension = the vacuum's dimension"** is:
- **SUPPORTED** if the *still* counts equal the vacuum dimensions: 3 for frames, 3 for the untwisted clock and
  5 for no selector.
- **REFUTED** if any still count differs from its vacuum dimension.

The moving counts are a separate reading: they measure how many rate combinations act over a run.

## Route 27 — the double flip

**The algebra, stated before the run.**
- With the overlap O = cos Δα ((1 − f) + f n̂·n̂), the double flip (Δα = π, n̂ → −n̂) has O = 2f − 1.
- For a population split into the double-flip pair, the total overlap is at a **local maximum, under every
  single-clock move and every rigid move of one group, if and only if f > ½**:
  - a rigid phase shift δ of one group gives (2f − 1) cos δ;
  - the mixed path is stable for f > ⅓.
- The double flip is the one pair of *different* clocks that would be the *same* clock if the clock were the
  single complex direction e^{iα} n̂, since e^{i(α+π)}(−n̂) = e^{iα} n̂.

**Positions cannot be tested here.** A wall between regions needs positions, which is what D3 is trying to
build. So this route measures what can be measured without them.

**Gates.**
- **G1 — stability.** Start exactly in a 60/60 double flip with a 10⁻³ perturbation, no jitter, 20,000 ticks,
  at f = 0.4, 0.6, 0.75 and 0.9.
  - **Stayed** if the mutual overlap ends within 0.01 of 2f − 1 and each group stays above 0.99.
  - **Predicted:** f = 0.4 leaves; 0.6, 0.75 and 0.9 stay.
- **G2 — persistence under jitter.** f = 0.75, σ = 0.02, 0.05, 0.1 and 0.2, 60,000 ticks, starting from the
  double flip and, as a control, from one cloud.
  - **Flipped fraction φ:** the smaller of the two sheets, judged by each clock's direction against the
    population's axis.
  - **Phase consistency:** |⟨sheet sign · e^{iα}⟩|.
  - **Held** if φ stays ≥ 0.3 with consistency ≥ 0.5. **Escaped** if φ falls below 0.05. **Melted** if the
    one-cloud control's mean overlap falls below 0.5.
  - **Predicted:** held at σ ≤ 0.1; unknown at 0.2.
- **G3 — how often history falls in.** f = 0.3, 0.5, 0.6, 0.75 and 0.9, eight random starts each, σ = 0.02,
  40,000 ticks; classified on the time-averaged overlap of the last 10,000 ticks.
  - **One cloud:** the largest group holds at least 90% of clocks.
  - **Double flip:** two groups each hold at least 10%, together at least 90%; their mutual overlap is within
    0.1 of 2f − 1; and phase consistency is ≥ 0.5.
  - **Other:** anything else.
  - **Predicted:** no double flips at f ≤ ½ (at f = ½ the pair's overlap is 0, a marginal case); at f > ½ some,
    at an unknown rate.

**Verdict.**
- **TRAP CONFIRMED** if G1 matches the algebra, G2 holds at σ ≤ 0.1, and G3 finds double flips only at f > ½.
- Otherwise, the first gate that differs, with its numbers.
