# D3 — What the frames are, continued *(routes 28, 29 and 30: frames whose spin varies on its own; the untwisted clock's still count; the weak extra direction)*

> **BANNER (2026-11-24, added after the runs; the registration below is unchanged):**
> - **The native rigid body gives 3, still and moving.** Its rates explain the whole signal, with no residue,
>   even when its mean axis wandered completely.
> - **A frame whose spin varies on its own** gives 4 when moving. Held still it is unresolved: 4 at one setting
>   and 3 at the other, with the fourth exactly at the counting threshold.
> - **The untwisted clock gives 4 even when held still**, at both weightings. The linear theory predicted 3.
> - **Route 30.**
>   - No selector and frame-with-spin: JITTER-DRIVEN. The linear theory survives for both.
>   - Untwisted clock: undecided.
>   - ⚠ **A code/prereg mismatch:** the code labels any growth under 1.6× "first order", but the extra
>     direction *shrank* 4.5–20× when the rates doubled. The registered categories don't cover a shrink.
> - **Overall: neither rule is supported.**
> - *Post hoc, not counted:* across 15 arms of three clock types, the extra direction's size tracks how far
>   the mean state wandered during the run (rank correlation 0.93).
> - Outputs: `../code/d3_frames3_r{28I,28N,29a,29b,30p,30f,30u}_out.txt`.

*Registered 24 November 2026, before the script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("register and run").
These routes follow from routes 25–27 ([prereg](D3_routes25_27_prereg.md)). The measurement is route 25's
rate-driven dimension, unchanged. Each route has its own verdict.*

## Two candidate rules, and where they disagree

**The rate-number rule** (post hoc, from routes 25–26). The continuum's dimension is the number of independent
rate numbers a clock carries.

**The linear theory** (derived here, before the run). Locked clocks sit at offsets that are linear in their
rates. A rate combination that leaves the mean state unchanged (an *inert* combination) adds no direction while
the mean state is still. It adds one direction once the mean state moves, because the time average then sees
it from changing angles.
- **Frame with an independent spin** s (a body-frame turning about its own axis n̂), plus a space-frame rate
  ω⃗. A body spin equals a space rotation about n̂: R exp(s ẑ) = exp(s n̂) R. So the effective rate is
  ω⃗ + s n̂, a 3-vector.
  - **Still** (n̂ fixed): **3**.
  - **Moving** (n̂ wanders): the averaged squared distance |Δω⃗|² + Δs² + 2 Δs Δω⃗·⟨n̂⟩ is a 4-dimensional
    form: **4**.
- **Native rigid body** (flat disk, I = 1:1:2). Its spin is not independent: ω⃗ = L⃗ − ½(L⃗·n̂)n̂, which is
  invertible in δL⃗ (eigenvalues 1, 1, ½). So it gives **3**, still or moving.
- **Untwisted clock.** A phase rate, plus precession perpendicular to n̂; precession about n̂ is inert. **3**
  still, **4** moving.
- **No selector.** **5** still and **6** moving. Route 26 found 6 still, with the sixth weak. The linear theory
  therefore needs that sixth to be absent at first order; route 30 tests this.

| arm | rate numbers | rate-number rule | linear theory |
|---|---|---|---|
| frame, independent spin, still | 4 | 4 | **3** |
| frame, independent spin, moving | 4 | 4 | 4 |
| native rigid body, still / moving | 3 | 3 / 3 | 3 / 3 |
| untwisted, still | 4 | 4 | **3** |
| untwisted, moving | 4 | 4 | 4 |

---

## Route 28 — frames whose spin varies on its own, against the native rigid body

**Arm I, independent spin.** Each tick, R ← exp(ω⃗_i) R exp((0.2 + s_i) ẑ). The space-frame rate ω⃗_i lies in a
ball of radius R and the spin offset s_i is uniform over ±R; the rate numbers are (ω⃗_i, s_i). Coupling, jitter
and overlap are as in route 20.
- **Still:** means removed, no common space turning. The common spin of 0.2 stays, since that is the clock
  ticking, and it leaves n̂ fixed.
- **Moving:** rates as drawn, plus a common space turning (0, 0, 0.2).
- One floor per setting: identical rates, no common turning.

**Arm N, native rigid body** (route 22's model). The rate numbers are δL⃗.
- **Moving:** L⃗ = (0, 0, 0.2) + δL⃗; floor δL⃗ = 0.
- **Still:** δL⃗ with its mean removed, no common L⃗; floor L⃗ = 0.

**Settings:** (J, R, σ) = (0.1, 0.05, 0.02) and (0.1, 0.05, 0.05), with N = 120.

**Verdict.**
- **THE THREE SURVIVES AN INDEPENDENT SPIN** if I-still gives 3, or gives 4 with the fourth direction judged
  second order or jitter-driven by route 30.
- **THE THREE NEEDS THE SPIN TIED** if I-still gives 4 with a fourth direction that is first order and not
  jitter-driven, while N gives 3.
- Each arm's count is reported against both rules.

## Route 29 — the untwisted clock's still count

Route 25's arm a failed to lock at R = 0.05, so the rate size drops.
- **Arm a:** f = 0.75, synchronised start, **R = 0.02**; still and moving.
- **Arm b-still:** f = 0.4, random start, R = 0.02, still (means removed).
- **Settings:** (J, σ) = (0.1, 0.02) and (0.1, 0.05), with a floor per arm and setting.

**Verdict.** Each count is reported against both rules. The linear theory predicts a-still 3, a-moving 4 and
b-still 3; the rate-number rule predicts 4, 4 and 4.

## Route 30 — the weak extra direction: second order, jitter, or first order?

**Subjects.** Each still arm is measured at three points: (R, σ) = (R₁, 0.01), (2R₁, 0.01) and (2R₁, 0.02). The
rate draws are fixed and scaled by R, and the dynamics use the same seed at every point. Each σ has its own
identical-rate floor.
- **p:** the no-selector clock (route 26's model, still), with R₁ = 0.03. Vacuum dimension d = 5.
- **f:** a frame with an independent spin (route 28's arm I, still), with R₁ = 0.03. d = 3.
- **u:** the untwisted clock (f = 0.75, synchronised start, still), with R₁ = 0.015. d = 3.

**Measure.**
- Take the top (p + 2) embedding coordinates, where p is the number of rate numbers. Regress them on the
  rates.
- From the rate-explained eigenvalues e₁ ≥ e₂ ≥ …, form ρ = e_{d+1} / mean(e₁ … e_d), the size of the first
  direction beyond the vacuum's, relative to the vacuum's directions.

**Classification.**
- **In R** (from R₁ to 2R₁ at σ = 0.01):
  - **SECOND ORDER** if ρ grows by at least 2.5×. A second-order direction should grow 4×, a first-order one
    1×.
  - **FIRST ORDER** if ρ changes by less than 1.6×.
  - **UNCLEAR** in between.
  - If e_{d+1} is at or below 2 × floor at R₁, the growth is a lower bound. If it is at or below 2 × floor at
    2R₁ as well: **NO EXTRA DIRECTION**.
- **In σ** (from 0.01 to 0.02 at 2R₁):
  - **JITTER-DRIVEN** if ρ grows by at least 2.5×.
  - **NOT JITTER-DRIVEN** if it grows by less than 1.6×.
  - **UNCLEAR** in between.

**Verdict per subject.** The linear theory **survives** for a subject if its extra direction is absent, second
order, or jitter-driven. It **fails** if the extra direction is FIRST ORDER and NOT JITTER-DRIVEN.

## Overall

- **LINEAR THEORY SUPPORTED** if:
  - every resolved still count equals the vacuum's dimension, after removing extra directions that route 30
    classifies as second order or jitter-driven;
  - every resolved moving count equals that, plus one for each inert combination (frame with spin 4,
    untwisted 4, no selector 6);
  - the native rigid body gives 3 and 3.
- **RATE-NUMBER RULE SUPPORTED** if every resolved count equals the number of rate numbers, and route 30 finds
  the extra directions first order and not jitter-driven.
- **Neither:** the arms that disagree are listed.
