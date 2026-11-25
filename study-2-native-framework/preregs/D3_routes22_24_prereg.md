# D3 — What the frames are *(routes 22, 23 and 24: native frame dynamics; the twist test; no selector)*

> **BANNER (2026-11-24, added after the runs; the registration below is unchanged; a harmless leftover term
> multiplied by zero was removed from route 24's code before the first run):**
> - **Route 22: three, at both settings.** The frame's three dimensions survive its own native motion as
>   precessing flat-disk tops (signal rank 3; continuum 1.91 and 1.96 against the calibrated ball's 1.98).
> - **Route 23: unresolved.** The untwisted clock never formed one cloud. Its identical-rate control froze into
>   two groups, the second being the **double flip**: phase turned by π *and* direction reversed. The product's
>   overlap scores that 2f − 1 = +0.5 and holds it in place
>   ([`../code/d3_frames_diag23.py`](../code/d3_frames_diag23.py)). The floor is therefore not a jitter floor,
>   and the twist was not tested as registered.
> - **Route 24: unresolved by the rule.** Signal rank (9, 6) and calibrated dimension (nearest 4D) disagree.
>   *Post hoc, not counted:* at least six directions stand above the floor, and both measures exceed three.
> - **Hypothesis:** not decided by the registered rule; nothing refutes it.
> - Outputs: [`../code/d3_frames_r22_out.txt`](../code/d3_frames_r22_out.txt),
>   [`../code/d3_frames_r23_out.txt`](../code/d3_frames_r23_out.txt) and
>   [`../code/d3_frames_r24_out.txt`](../code/d3_frames_r24_out.txt).

*Registered 24 November 2026, before the script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("Let's find out what
we can about these frames"). Each route has its own verdict.*

## What the record already says (read before registering)

The frames are the vacuum of the selector with the opposite sign, ½μ⁴|Tr Ψ|². That is the trace-penalising
variant, A3A (`A3A_prereg.md`). The three selectors:

| selector | penalises | vacuum | dimension | integer kept |
|---|---|---|---|---|
| none | — | an S³-bundle over S² (rank-1 matrices, Ψ = u v†) | 5 | both |
| A3R (present form) | traceless part | S¹ × S², **a product** | 3 | Hopf |
| A3A (frame variant) | trace | **SO(3)**, the frame (x̂, ŷ, x̂×ŷ) of z = x + iy | 3 | degree (the baryon) |

From the working notes:
- A3A's vacuum is a rigid body, a **flat disk with moments 1:1:2**, and the S¹ clock **is the disk's spin**.
- In A3R the clock and the direction are an exact product, and do not talk to each other.
- A3A restores the baryon integer. Its phase is flat. Its baryon unwinds under Skyrme-type relaxation, but
  persists under the native criterion.

## The hypothesis under test

Route 20 gives the rule: **the continuum's dimension = the number of independent directions a clock can turn
in = the dimension of its vacuum manifold.** If that holds:
- A3A gives 3;
- A3R gives 3 if its phase rate counts as a third direction, and 2 if the twist is needed;
- no selector gives up to 5.

## The measurement (route 20's, extended)

The floor-aware signal rank: eigenvalues above 2 × the largest eigenvalue of an identical-rate floor control. The
signal-subspace correlation dimension, **calibrated** on uniform balls of dimension 1 to 6, with the same N.
**The continuum's dimension is k** if the signal rank is k *and* the calibrated value nearest to the measured
dimension is k's. Settings: (J, R, σ) = (0.1, 0.05, 0.02) and (0.1, 0.05, 0.05), with N = 120, each with its own
floor control.

## Route 22 — native frame dynamics (flat-disk tops)

Frames as A3A says they are: tops with I₁ = I₂ = 1 and I₃ = 2, the symmetry axis n̂ being the disk normal, which is
the clock's spin axis. Each clock carries an intrinsic angular momentum L⃗_i = (0, 0, 0.2) + δL⃗_i, with δL⃗_i
uniform in a ball of radius R. It turns with its own free-top angular velocity, ω⃗_i = L⃗_i − ½(L⃗_i·n̂_i)n̂_i, which
depends on its orientation, so it precesses. Settling coupling, jitter, the overlap and the distance are as in
route 20 (fixed attractive links).

**Expectation:** 3, unless precession averages out components.

## Route 23 — the twist test (the present form's untwisted S¹ × S²)

Route 10's clock at f = 0.75, with fixed attractive links. It has **three rate numbers**: a phase rate s_i uniform
over ±R, and a direction precession ω⃗_i uniform in a ball of radius R. Only the part of ω⃗_i perpendicular to n̂
moves n̂. The overlap is O = cos Δα (c₀² + c₃² n̂·n̂).

**What each outcome means.** 3: the twist is not needed; what counts is the number of independent turning
directions. 2: the frame's twist is essential.

## Route 24 — no selector (the five-dimensional vacuum)

Rank-1 clocks Ψ_i = u_i v_i†, with u, v ∈ ℂ² unit vectors. The overlap is O = Re[(u_i†u_j)(v_j†v_i)], with fixed
attractive links. The rates are two SU(2) rotation vectors (on u and on v), each uniform in a ball of radius R,
making 6 numbers, of which 5 can act.

**Expectation:** up to 5. That would be too many, and it would make the selector, the field's stated choice,
what sets space at three.

## Verdict rule

Each route reports its dimension k at both settings, or "unresolved" if the two settings disagree. No route
passes or fails D3 by itself. Together they test the hypothesis, which is **SUPPORTED** if:
- A3A (route 22) gives 3;
- no selector (route 24) gives more than 3;
- A3R (route 23) gives 2 or 3, and whichever it gives says whether the twist matters.

The hypothesis is **REFUTED** if route 22 gives fewer than 3, or route 24 gives 3 or fewer.
