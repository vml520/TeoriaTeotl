# D3 — What the frames are, continued *(routes 31 and 32: the wander test; the native rigid body's robustness)*

> **BANNER (2026-11-24, added after the runs; the only change after registration is the e₄ amendment below,
> made after a smoke test and before any run):**
> - **Route 32: ROBUST.** 18 of 18 runs lock, and every one gives a clean three: four seeds, 240 clocks,
>   stronger rates, more jitter, still and moving. At the strongest rates the fourth direction rises toward
>   the threshold, but stays under it.
> - **Route 31: REFUTED by the registered rule**, but the test's manipulation did not take.
>   - **Untwisted and no-selector clocks:** each population swung its mean axis onto the turning axis during
>     burn-in, so the set wander never happened (measured 0.002–0.005). See
>     [`../code/d3_frames4_diag31.py`](../code/d3_frames4_diag31.py).
>   - **Native rigid body:** its aligned state is unstable under jitter, so it wandered fully at every tilt.
>   - The mechanism was therefore not tested for the untwisted and no-selector clocks.
>   - **Where the wander did take** (the frame with an independent spin, at 90°), the extra direction grew 12×.
>   - The native rigid body gave three with no fourth direction at every tilt.
> - Outputs: `../code/d3_frames4_r{31s,31u,31p,31n,32a,32b,32c,32d}_out.txt`.

*Registered 24 November 2026, before the script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("register and run").
These routes follow from routes 28–30 ([prereg](D3_routes28_30_prereg.md)). Each route has its own verdict.*

## Route 31 — the wander test

**The claim under test.** Routes 28–30 suggested, *after the fact*, a mechanism behind the extra direction.
Some clocks carry an *inert* combination of rates, one that leaves the mean state unchanged. For those clocks,
the extra direction grows with how far the population's mean state wanders during a run. The native rigid body
has no inert combination, so it should show no extra direction at any wander. Here the wander is **set**,
rather than left to chance.

**How the wander is set.**
- Every population **starts synchronised**, in one cloud, with its mean axis along ẑ.
- It then turns together at rate 0.2 about the axis ê = (sin β, 0, cos β), tilted by β from that mean axis.
- The mean axis therefore sweeps a cone of half-angle β, and its time-averaged alignment is cos β.
- **β = 0°, 15°, 45° and 90°**, which gives a set wander 1 − cos β = 0, 0.034, 0.29 and 1.
- Individual rates have their means removed (still), so that only the common turning moves the mean state.
- Settings: J = 0.1, σ = 0.02, N = 120. Each β has its own identical-rate floor, with the same common turning
  and the same start.

**The four clocks.**

| clock | common turning, about ê | individual rate numbers (R) | d |
|---|---|---|---|
| **s** frame with an independent spin | space rotation, plus a common spin 0.2 | ω⃗ (ball), s (±R); R = 0.05 | 3 |
| **u** untwisted clock, f = 0.75 | precession of n̂ (the phase keeps its common rate 0.2) | s (±R), ω⃗ (ball); R = 0.02 | 3 |
| **p** no selector | an SU(2) rotation of u (u = v = (1, 0) at the start) | ω⃗_u, ω⃗_v (balls); R = 0.05 | 5 |
| **n** native rigid body | the common angular momentum L⃗ = 0.2 ê (β is the wobble angle) | δL⃗ (ball); R = 0.05 | 3 |

**Measures** (both already in use):
- the rate-driven dimension k (route 25's);
- ρ = e_{d+1} / mean(e₁ … e_d), with e_{d+1} also reported against the floor (route 30's);
- the measured wander, 1 − alignment of the mean state.

*(Amended before any run, after a smoke test. The native rigid body carries only three rate numbers, so the part
its rates explain cannot contain a fourth direction. For it, e₄ is therefore its **fourth embedding
eigenvalue**: any direction beyond three, whether rate-driven or not. This is the stricter reading. The same
holds in route 32.)*

**Verdict.**
- **WANDER MECHANISM CONFIRMED** if both hold:
  - for each of **s**, **u** and **p**: ρ does not decrease with β, ρ(90°) ≥ 5 ρ(0°), and k(90°) = d + 1;
  - for **n**: k = 3 and e₄ ≤ 2 × floor at every β.
- **REFUTED** if either holds:
  - any of s, u or p has ρ(90°) < 2 ρ(0°);
  - n gives k = 4 at any β.
- **PARTIAL** otherwise, listing the items that failed.

## Route 32 — the native rigid body's robustness

**The route.** Route 28's arm N: the flat-disk top (I = 1:1:2), ω⃗ = L⃗ − ½(L⃗·n̂)n̂, random start. Two arms:
- **still:** δL⃗ with its mean removed, and no common L⃗;
- **moving:** L⃗ = (0, 0, 0.2) + δL⃗.

Each configuration has its own floors.

**Configurations** (J = 0.1 unless stated):
- **32a — seeds:** N = 120, R = 0.05, σ = 0.02, four new seeds.
- **32b — more clocks:** N = 240, R = 0.05, σ = 0.02.
- **32c — stronger rates:** N = 120, σ = 0.02, R = 0.08 and R = 0.1.
- **32d — more jitter:** N = 120, R = 0.05, σ = 0.05, two seeds.

**Locking.** A configuration *locks* if its floor control is one cloud and the rates explain at least 80% of
the signal. A configuration that does not lock is reported as such, and does not count either way.

**Verdict.**
- **ROBUST** if every configuration that locks gives k = 3 with e₄ ≤ 2 × floor, and at least one
  configuration of each kind (a–d) locks.
- **FAILS** if any configuration that locks gives k ≠ 3, or gives e₄ > 2 × floor.
- **INCOMPLETE** if some kind has no configuration that locks.
