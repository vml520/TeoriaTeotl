# D3 — The present form with its own coupling *(route 36: the untwisted clock at the present form's own weight f)*

> **BANNER (2026-11-25, added after the runs; the registration below is unchanged):**
> - **THE PRESENT FORM GIVES THREE** at its own f = 0.359:
>   - **G1:** one cloud in 8 of 8 runs, so there is no trap;
>   - **G2:** three at zero wander (its mechanism readout is partial: 4.6×, against the 5× registered);
>   - **G3:** from random starts, settling onto a common turning axis makes the population still, and it gives
>     three at both jitter levels.
> - **G0.** Where the vacuum has a direction, f stays between 0.32 and 0.44, below ½. But at 6 of the 12
>   coupling points scanned, f = 0 exactly. There Ψ ∝ 𝟙: the vacuum is the circle alone, with no direction.
> - Outputs: `../code/d3_present_r{36f,36t,36w,36r}_out.txt`.

*Registered 25 November 2026, before the script was written; it runs alongside route 35. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("register and run
alongside"). Route 35 tests the frame variant (A3A) under its own coupling. This route is its counterpart for
the present form (A3R).*

## Why

- **The untwisted clock's overlap is the present form's own.** On A3R's vacuum, Ψ = e^{iα}(c₀𝟙 + c₃ n̂·σ⃗), and
  Re Tr(Ψᵢ†Ψ_j)/Tr(Ψ†Ψ) = cos Δα ((1 − f) + f n̂ᵢ·n̂_j). This was checked to 4.4 × 10⁻¹⁶ on 25 November 2026.
- **Its weight f was treated as a setting.** Every D3 untwisted run chose f between 0.4 and 1.0. But the
  vacuum fixes it: f = c₃²/(c₀² + c₃²) = 1 − |Tr Ψ|²/(2 Tr Ψ†Ψ).
- **The recorded vacuum gives f = 0.359**, at λ = 0.20 and μ⁴ = 0.30 (`A3A_prereg.md`, G1's A3R control).
- **What that implies, if it holds.** f is below ½, so the double flip cannot trap (route 27), and route 33's
  rule predicts three for a still population. If that holds, the present form gives three as well.

## Gates

- **G0 — does f depend on the couplings?** Minimise A3R's potential (`a3a_run.py`'s V_amp + V₃ᴿ, with b = 1.0,
  σ_A = 0.25 and m² = 1 − 2μ⁴) at λ = 0, 0.1, 0.2 and 0.3 and μ⁴ = 0.15, 0.30 and 0.45. Report f at each point.
  - **Control:** at (λ, μ⁴) = (0.20, 0.30), f must come out 0.359 ± 0.002, or the harness is wrong and nothing
    below is read.
  - **Readout:** f's range, and whether f < ½ everywhere scanned.
- **G1 — the trap.** f = 0.359, eight random starts, identical rates, J = 0.1, σ = 0.02, 40,000 ticks, classified
  as in route 27's G3 (one cloud, double flip, or other).
  - **Predicted:** one cloud in 8 of 8.
- **G2 — count against wander.** Route 33u's protocol at f = 0.359: a synchronised start, a common turning 0.2
  about a moving axis, β = 0°, 15°, 45° and 90°, rates with R = 0.02 (means removed), σ = 0.02, and route 33's
  manipulation check.
  - **Predicted:** the manipulation holds, k = 3 at zero wander and k = 4 at full wander.
- **G3 — from a random start.** f = 0.359, a random start, rates with R = 0.02 (means removed), a common
  precession 0.2 about the fixed axis ẑ, at σ = 0.02 and 0.05, each with its floor.
  - **Why:** route 31 found that a population turned about an axis settles onto it. This gate asks whether that
    settling, from a random start, makes the population still enough to show its vacuum's dimension.
  - **Predicted:** one cloud, wander ≤ 0.05, and k = 3.

## Verdict

- **THE PRESENT FORM GIVES THREE (at its own f)** if all three hold:
  - G1 reaches one cloud in at least 7 of 8 runs;
  - G2's manipulation passes, with k = 3 at zero wander;
  - G3 gives k = 3 at both σ, with wander ≤ 0.05 and a floor that is one cloud.
- **IT FAILS TO GIVE THREE** if either holds:
  - G2 gives k ≠ 3 at zero wander, with its manipulation passing;
  - G3 gives k ≠ 3 at a setting that locks and is still (wander ≤ 0.05).
- **PARTIAL** otherwise, listing the gates that failed.

G0's f range and G2's mechanism readout (as in route 33) are reported alongside.
