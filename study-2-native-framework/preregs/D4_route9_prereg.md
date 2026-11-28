# D4 — Gravity's flow *(route 9: temporal inertia — does a concentration slow the clocks near it when inertia grows with density?)*

> **BANNER (2026-11-28, added after the runs; the registration below is unchanged):**
> - **FAIL:** there is no near/far profile.
> - **But with κ > 0 the concentration slows the clocks universally:** 97–100% of near clocks slow, and the
>   population's ticks drop by 1.3–3.5 × 10⁻². That is gravity's sign, whatever each clock's own rate.
> - **The slowing is even** (near/far 0.97–1.22). The all-to-all arena raises everyone's density in step
>   alike, so it has no locality.
> - **κ = 0 shows none of this.**
> - **The form is the skater's, 1/(1 + κρ), not compounding.**
> - **Heat:** weak syncing, everyone heats about 10×; strong syncing, even.
> - Outputs: `../code/d4_inertia_J{2e-5,2e-4,2e-3}_out.txt`.

*Registered 28 November 2026, before the script was written. Study II, D4 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna: "isnt there any change
caused by density or temporal version of inertia? … register and run the inertia route". One route, one
verdict, with heat read out.*

## Why

In the field, the turning a place holds is its density × its rate (Q = |ψ|²ω), so **density is the turning's
inertia**. But in routes 1–6 the turning flowed freely between neighbouring places. The field stored extra
turning as extra density, at the same rate. The syncing arenas (routes 2–4) had no inertia at all.

This route gives each clock a temporal inertia that grows with the density of turning it is in step with, and
conserves each clock's turning: the skater. Coupling then passes turning between clocks while conserving the
total, so syncing can let the turning flow out and undo the slowing. It asks whether the skater wins.

If it does, this would be a native mechanism for the factor that route 8's posit assumes.

## The arena

- **Clocks.** Phase clocks θᵢ, each carrying turning Lᵢ, ticking at Lᵢ/Iᵢ per tick.
- **Inertia.** Iᵢ = 1 + κ ρᵢ. The density in step is ρᵢ = (1/N) Σ_{j≠i} max(cos(θ_j − θᵢ), 0), the turning that
  clock i is currently in step with, with N = 120 (the population).
- **Turning.**
  - The population starts with Lᵢ = 0.2 + sᵢ (sᵢ uniform over ±0.02, means removed). This is each clock's
    turning in isolation, as if it were placed into the arena.
  - The **concentration** is M = 40 clocks with L = 0.2, the population's own rate.
- **Syncing.** A torque ΔLᵢ = (J/N) Σ_j sin(θ_j − θᵢ) per tick. It is antisymmetric, so the total turning is
  conserved.
- **Each tick.** Torque, then turn: θᵢ ← θᵢ + Lᵢ/Iᵢ + σξ, with phase jitter σ = 0.005.
- **Start.** Synchronised.
- **Run.** A burn-in of 20,000 ticks, then 100,000 ticks.
- **Settings.** κ = 0 (inertia not tied to density: the control mechanism), 0.5 and 2.0. J = 2 × 10⁻⁵,
  2 × 10⁻⁴ and 2 × 10⁻³ (from mostly free to mostly locked).
- **The control run** at each (κ, J) is the same population without the concentration. The population's jitter
  comes from the same random stream.

## Measurements

- **The tick.** sᵢ, the mean phase advance per tick, and δsᵢ = sᵢ (with the concentration) − sᵢ (control).
- **Near and far.** By **natural-rate distance** from the concentration, |sᵢ|, fixed before the run: the
  nearest and farthest quarters. The syncing distance is also reported.
- **Heat (readout).** T_slow, the variance of 100-tick window means, for the near and far quarters and the
  concentration.
- **The form of the slowing (readout).** For κ > 0, each clock's rate per unit turning, qᵢ = sᵢ / Lᵢ, against its
  mean density in step ρ̄ᵢ. This is compared with the skater's 1/(1 + κρ̄) and with compounding, e^(−κρ̄), and
  the RMS residual of each is reported. Route 8's posit needs compounding.

## Verdict (route 2's rule, grouped by natural rate)

- **GRAVITY-LIKE** if, at some κ > 0 and some J, both hold:
  - the near quarter ticks slower than in the control: mean δs below −3 standard errors, and at least 80% of
    them negative;
  - |near| / |far| ≥ 3.
- **FAIL** otherwise, classified as UNIFORM, PULL or NONE.
- **κ = 0 is reported as the control mechanism.**
- **Expectation, uncertain.**
  - At strong J, UNIFORM: in-step clocks share one rate.
  - At intermediate J, possibly GRAVITY-LIKE: the dense concentration slows itself, and the clocks locked to it
    share its slowing, while the far clocks do not.
  - At weak J, mostly the skater's own slowing, which the concentration hardly changes.
