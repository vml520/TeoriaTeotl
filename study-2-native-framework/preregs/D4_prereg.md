# D4 — The shape and strength of gravity's flow *(route 1: does a concentration of turning slow the clocks around it?)*

> **BANNER (2026-11-26, added after the run; the registration below is unchanged):**
> - **FAIL.** There is no 1/r rate profile: the slopes are −0.74 and −0.77.
> - **Controls pass.** The harness reads 1/r exactly, and the amplitude's range is 9.2 ℓ₀, as predicted.
> - ⚠ **The registered reason was not shown in the run of record.** The rates were not uniform in the
>   measurement window. A post hoc diagnostic ([`../code/d4_rate_diag.py`](../code/d4_rate_diag.py)) shows the
>   differences are a **sloshing transient**:
>   - their sign alternates between windows;
>   - inside the concentration they decay toward locking, to 1.2 × 10⁻⁷ by 80,000 ticks.
>   - 20,000 ticks was too short.
>   - At r = 400 a residue of about 7 × 10⁻⁷ keeps one sign; it is unexplained.
> - Outputs: [`../code/d4_rate_out.txt`](../code/d4_rate_out.txt) and
>   [`../code/d4_rate_diag_out.txt`](../code/d4_rate_diag_out.txt).

*Registered 26 November 2026, before the script was written. Study II, D4 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("run D4"). One route,
one verdict.*

## Why this route

Gravity, here, is a rate: clocks run slower further in, toward a concentration of turning. The clock *is* the
field's local phase ("the field has, at every point, a phase that turns"). So the native form of D4's question
is direct:

> **Does a concentration of turning make the field's local phase turn more slowly near it, with a profile
> that falls as 1/r, from the field's own equation, with no profile inserted?**

**What the record already rules out.**
- The flow as a velocity is gauge (`LEG2`, working notes).
- The field's massless phase mode gives 1/r² with like charges repelling, which is electrostatic behaviour, not
  gravity (the conservative-field arc, working notes).

So this route asks about the **rate itself**, the time-dilation part, which is physical: identical clocks
deeper in run slower.

## The field

- **What is kept.** The clock direction of the field: the phase and amplitude of the frame variant's rank-1
  family, Ψ = ψ u v†. Its potential is A3A's rank-1 branch at the working point λ = 0.20, from the A3 check:
  V(x) = ε² [½x − (1 − λ)x² + ¼x³], with x = |ψ|².
  - A source that couples only to |Ψ|² does not move the vacuum's angles.
  - So a spherically symmetric source leaves only the radial phase-and-amplitude problem.
- **Units.** Ticks and ℓ₀ = cτ₀ are both 1. ε = 1/20 sets the field's own length scale at about 10 ℓ₀, so that
  it is resolved; packets are far larger than ℓ₀.
- **The equation.** The moving law (D2): the three-point stencil in time with one step per tick, and the 3D
  radial Laplacian, using u = rψ, on a grid with dr = 1.5 ℓ₀ out to r = 1500.
  - An absorbing layer beyond r = 1200 holds the far field at the turning vacuum, ψ = √x₀ e^{iω₀t}.
  - The vacuum turns at ω₀ = 0.02 rad per tick, with x₀ from the exact discrete relation
    4 sin²(ω₀/2) = ε² V′(x₀).
- **The concentration of turning.** A well U(r) = −U₀ε² inside R = 20 (with a tanh edge of width 2), switched
  on over 500 ticks. It raises the turning density ω|ψ|² inside. U₀ = 0.5 and 1.0. This is a concentration of
  turning, not a lasting packet, as D4 allows.
- **Run.** 20,000 ticks. The local rate ω(r) is the mean phase advance per tick over the last 4,000.

## Controls — decided first; if either fails, nothing is read

- **C1 — the harness can see 1/r.** The same radial Laplacian, solving a static Poisson problem with a
  localized source, must give a log–log slope of −1 ± 0.02 over r ∈ [40, 400].
- **C2 — the amplitude's range.** The amplitude's decay outside the well must match the static linear decay
  rate of the discrete equation, k = arccosh(1 + m_s²dr²/2)/dr with m_s² = ε² · 2x₀V″(x₀), to within 5%.
- **The floor.** A run with U₀ = 0 gives the numerical floor of |ω(r)/ω₀ − 1|.

## Prediction (algebra, before the run) — FAIL, for a stated reason

1. **Rates lock.** Two places turning at different rates wind their phase difference up without limit, so no
   steady state has a position-dependent rate. ω(r) should equal ω₀ everywhere, inside the concentration
   included, to within 10 × the floor.
2. **The vacuum's massless modes are angles.** A static profile along the vacuum manifold changes no rate.
3. **The only response is the amplitude's.** The amplitude is massive, so its profile decays as e^{−kr}/r, with
   k from C2, not as 1/r.

## Verdict

- **PASS — a rate profile drawn from the turning** — if ω(r) is slower toward the source, by more than
  10 × the floor, with a log–log slope of −1 ± 0.15 over r ∈ [40, 400].
- **FAIL** otherwise, with the cause stated.
- **The expectation is FAIL.** The rates should lock, and the response should be short-ranged.
