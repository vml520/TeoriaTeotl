# D4 — Gravity's flow *(route 2b: gravity from syncing, on clocks that hold their tick — with heat tracked in every system)*

> **BANNER (2026-11-28, added after the runs; the registration below is unchanged):**
> - **FAIL, as predicted.**
>   - **J = 0.10: UNIFORM.** The locked group's tick moves to the weighted mean of everyone's.
>   - **J = 0.025: PULL** (correlation +0.92 to +0.98). There is no slowing near a concentration at the
>     population's own rate.
> - **Contraction.** The concentration draws separations in: uniformly (× 0.73) when locked, and more strongly
>   near it (× 0.60–0.65 near, against × 0.87–0.90 far) when partly locked.
> - **Heat.**
>   - **Partly locked:** cold near the concentration and in it, and hot far out, where clocks slip. **Locked:**
>     cold and even.
>   - **Route 2's disc arena** reproduces exactly, and its heat is even, at a level that follows the cluster's
>     turning.
> - Outputs: `../code/d4_sync2_{2b10,2b025,2h10,2h05}_out.txt`.

*Registered 28 November 2026, before the script was written. Study II, D4 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna: "Register and run. Can we
also track temperature of each system? … This is not an EM study, only a heat study." One route, one verdict.
Temperature is a readout and decides nothing.*

## Why this route

Route 2 found **pull**: a concentration drags ticks toward its own, the same at every syncing distance. But its
disc clocks barely ticked, because their axes wandered relative to their spin. This route repeats route 2 on
the present form's clocks at their own weight f = 0.359. There the tick is the clock's phase, and it is
protected: each clock turns at 0.2 + sᵢ rad per tick.

**Route 3 is not registered.** It was to be "coupling through settling", but on registering it the idea did
not hold up:
- the arena's coupling already *is* a settling step, a relaxation toward agreement each tick, so route 2
  already coupled through settling;
- the asymmetry it was meant to add would need a lag, a clock feeling its neighbours as they were a tick
  earlier, and "one present" rules that out within a tick.

## The arena

Route 36's clocks:
- **State and overlap.** Each clock is a phase and a direction, with overlap O = cos Δα ((1 − f) + f n̂ᵢ·n̂_j)
  at f = 0.359.
- **Coupling.** Fixed attractive links, J/N per pair.
- **Start.** A synchronised start, along ẑ.
- **The population.** N = 120. Phase rates are 0.2 + sᵢ (sᵢ uniform over ±0.02) and precessions ω⃗ᵢ lie in a
  ball of radius 0.02; both have their means removed. σ = 0.02.
- **The concentration.** M = 40 clocks with identical s_c and no precession. The arms:
  - **A:** s_c = 0;
  - **B:** s_c = +0.01, faster;
  - **C:** s_c = −0.01, slower.
- **Coupling strengths.** J = 0.10 (locked) and J = 0.025 (partly locked).
- **The control.** The same population without the cluster. Separate random streams keep the population's
  jitter identical in both runs.
- **Run.** A burn-in of 20,000 ticks, then 100,000 ticks.

## Measurements

- **The tick and the distance.** As in route 2: sᵢ is the mean phase advance per tick; δsᵢ = sᵢ (with the
  cluster) − sᵢ (control); dᵢ is the syncing distance from the cluster; and the near and far quarters are taken
  by dᵢ.
- **Contraction (a readout).** For each clock, its mean syncing distance to the rest of the population, with
  the cluster against the control. This is reported for the near and far quarters.
- **Heat (a readout, not a verdict, and not an EM reading).**
  - **Kinetic temperature T:** the variance of a clock's per-tick phase advance about its own mean. This is its
    jitter heat.
  - **Slow heat T_slow:** the variance of its 100-tick window means. This holds the beats and slips, with the
    jitter filtered out.
  - **The direction's temperature:** ½⟨|Δn̂|²⟩ per tick.
  - Each is reported for the control population, the population with the cluster, the near and far quarters,
    and the cluster itself.

## Verdict (route 2's rule, unchanged)

- **GRAVITY-LIKE** if, in arm A at some J, both hold:
  - the near quarter ticks slower than in the control: mean δs below −3 standard errors, and at least 80% of
    the near clocks negative;
  - the near quarter's mean |δs| is at least 3 × the far quarter's.
- **FAIL** otherwise, classified as UNIFORM, PULL or NONE.
- **Expectation:** UNIFORM at J = 0.10, where locked clocks share one tick, and PULL at J = 0.025.

## Heat in route 2's disc arena (the same readout, no new verdict)

Route 2's runs are repeated with heat tracked, at both J. The code is unchanged, and so are the random streams.
- **Reproduction check.** The near quarter's mean δs must equal route 2's printed values. If it does not, the
  heat numbers are not read.
- **The disc's kinetic temperature:** (1/3) Σ_k I_k Var(ω_k), using the body-frame angular velocity per tick,
  with I = (1, 1, 2).
- **The slow heat of its tick**, as above.
