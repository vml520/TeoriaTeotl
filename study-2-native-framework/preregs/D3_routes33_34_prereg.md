# D3 — What the frames are, continued *(routes 33 and 34: a wander test whose setting holds; the native body at a finer step)*

> **BANNER (2026-11-25, added after the runs; the registration below is unchanged):**
> - **Route 33: WANDER MECHANISM CONFIRMED.** The setting held for all three clocks. The extra direction grows
>   8–19× with wander, and k = d + 1 at full wander.
>   - At zero wander, the untwisted clock gives 3 and the no-selector clock gives 5: their vacuum dimensions.
> - **Route 34: "an instability of the motion itself" by the registered rule.** The gates split:
>   - without jitter, the growth is a discreteness effect, gone at 16 sub-steps or at a lower rate;
>   - with jitter, the wander stays large at the finest step.
>   - The three holds at the finest step, still and moving.
> - Outputs: `../code/d3_frames5_r{33s,33u,33p,34}_out.txt`.

*Registered 25 November 2026, before the script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("register and run").
These routes follow from routes 31–32 ([prereg](D3_routes31_32_prereg.md)). Each route has its own verdict.*

## Route 33 — a wander test whose setting holds

**Why route 31 failed.** A population turned about a fixed tilted axis swings its own mean axis onto that
axis, where the turning no longer moves it. So the set wander never happened.

**The fix.** The turning axis itself moves:
- it is ê(t) = (sin β cos Ωt, sin β sin Ωt, cos β), with Ω = 2π / 20,000;
- a population that settles onto ê(t) is carried round a cone of half-angle β;
- one that does not settle precesses about it.

Either way its mean axis wanders, with β = 0 the still case. Everything else is route 31's: a synchronised
start, a common turning of 0.2 about ê(t), individual rates with their means removed, J = 0.1, σ = 0.02,
N = 120, β = 0°, 15°, 45° and 90°, and a floor per β. The native rigid body is left out, since its wander cannot
be set (route 31); route 34 takes it up.

**Clocks:** s (frame with an independent spin, R = 0.05, d = 3), u (untwisted, f = 0.75, R = 0.02, d = 3) and
p (no selector, R = 0.05, d = 5).

**Manipulation check — new, and decided first.** For each clock:
- the measured wander must be ≤ 0.05 at β = 0° and ≥ 0.5 at β = 90°;
- it must not decrease with β.

If the check fails, that clock is **UNRESOLVED (the setting did not hold)**, and its ρ is not read.

**Verdict per clock** (only once its manipulation check passes). Compare the point of largest measured wander
with the point of smallest:
- **CONFIRMED** if ρ is at least 5× larger, and k = d + 1 at the largest wander;
- **REFUTED** if ρ is less than 2× larger;
- **PARTIAL** otherwise.

**Overall.**
- **WANDER MECHANISM CONFIRMED** if s, u and p are all CONFIRMED.
- **REFUTED** if any one is REFUTED.
- Otherwise, per clock.

## Route 34 — the native rigid body at a finer step

**Why.** With no jitter, the native body's aligned state (L⃗ ∥ n̂) stays put. With jitter it wanders 0.74
within 2,000 ticks. Is that instability a property of the discrete rule, which turns the clock up to 0.2 rad
in one tick, or of the motion itself?

⚠ In Study II the tick is a primitive (D1), so a finer step is **not** a native option. The sub-stepped runs
ask whether the instability belongs to the discrete rule; the lower-rate runs ask the same question at one
step per tick.

**The rule.** Each tick, the free-top turning is applied as m sub-steps of ω⃗/m, with ω⃗ recomputed at each
sub-step. Coupling and jitter are applied once per tick. m = 1 is route 32's rule.

**Gates.**
- **G1 — stability without jitter.**
  - Setup: a synchronised start, each frame tilted by a random 10⁻³ rotation, L⃗ = 0.2 ẑ, no individual rates,
    σ = 0, 5,000 ticks; m = 1, 4 and 16. Also m = 1 with |L⃗| = 0.05.
  - Readout: the largest tilt of the mean axis from L⃗.
  - **GROWS** if it exceeds 0.05 rad; **STAYS** if it remains below 0.005 rad.
- **G2 — wander under jitter.**
  - Setup: a synchronised start, L⃗ = 0.2 ẑ, no individual rates, σ = 0.02, 20,000 ticks; m = 1, 4 and 16.
    Also m = 1 with |L⃗| = 0.05 and 0.02.
  - Readout: the axis wander.
- **G3 — the count at the finest step.** Route 32a's configuration (N = 120, R = 0.05, σ = 0.02, seed 4501),
  still and moving, at m = 16: k and e₄ (the fourth embedding eigenvalue) against the floor.

**Verdict.**
- **A DISCRETENESS EFFECT** if both hold: G1 GROWS at m = 1 but STAYS at m = 16; and G2's wander at m = 16 is at
  most half its wander at m = 1.
- **AN INSTABILITY OF THE MOTION ITSELF** if either holds: G1 GROWS at m = 16; or G2's wander at m = 16 is
  ≥ 0.5.
- **UNCLEAR** otherwise.
- **And:** THE THREE HOLDS AT THE FINEST STEP if G3 gives k = 3 with e₄ ≤ 2 × floor in both arms.
