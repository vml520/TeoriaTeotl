# D4 — Gravity's flow *(route 2: gravity from syncing — does a concentration of turning slow the clocks near it?)*

> **BANNER (2026-11-28, added after the runs; the registration below is unchanged):**
> - **FAIL at both coupling strengths, in every arm.** The outcome is **PULL**.
>   - The change in each clock's tick follows the cluster's tick minus its own (correlation +0.76 to +0.85).
>   - It does not depend on the syncing distance (−0.10 to +0.08).
>   - A concentration at the population's own rate does not slow the clocks near it.
> - ⚠ **Caveat: the clocks barely tick on average** (about 10⁻⁴ rad per tick, against ½|L⃗| = 0.1). Under jitter
>   a disc's axis wanders relative to its angular momentum, so ½ L⃗·n̂ averages toward zero. The "faster" and
>   "slower" clusters therefore did not tick faster or slower.
> - Outputs: [`../code/d4_sync_J10_out.txt`](../code/d4_sync_J10_out.txt) and
>   [`../code/d4_sync_J05_out.txt`](../code/d4_sync_J05_out.txt).

*Registered 26 November 2026, before the script was written. Study II, D4 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna: "My concept of gravity is
not quantum. I think we need to see D4 rt 2." One route, one verdict.*

## Why this route

Route 1 asked the field equation directly, and its rates locked. Gravity, here, is not quantum: it is a rate,
the rate of dilation toward a concentration of turning. This route asks for it where D3 found space, in the
**syncing of clocks**. Separations come from how readily clocks fall into step.

> Does a concentration of turning make the clocks near it, in the syncing distance, tick more slowly?

## The arena

D3's three-dimensional arena under the frame variant's own coupling (route 35a), which gave a clean three:
- **The clocks.** Native rigid bodies (flat discs, I = 1:1:2). Each turns with ω⃗ = L⃗ − ½(L⃗·n̂)n̂, and its
  **tick is its spin**, s = ½ L⃗·n̂.
- **The coupling.** A3A's own overlap, O_A = (Tr(RᵢᵀR_j) − n̂ᵢ·n̂_j)/2, with fixed attractive links. Every pair
  is coupled with strength J/N, where N is the population size.
- **The population.** N = 120 clocks, with L⃗ = (0, 0, 0.2) + δL⃗ (δL⃗ in a ball of radius 0.05, means removed),
  and σ = 0.02.
- **The concentration of turning.** M = 40 extra clocks with identical L⃗_c. They lock into one cluster:
  turning concentrated at one place in the emergent space.
- **Arms.**
  - **A:** L⃗_c = (0, 0, 0.2), the population's own mean (a pure concentration);
  - **B:** (0, 0, 0.3), faster;
  - **C:** (0, 0, 0.1), slower.
- **Coupling strengths.** J = 0.1 (the locked arena of route 35a) and J = 0.05 (partly locked).
- **The control.** The same population without the cluster. The population's own jitter comes from a separate
  random stream, so it is identical with and without the cluster.
- **Run.** 20,000 ticks of burn-in, then 100,000 ticks.

## Measurements

- **The tick.** sᵢ, the mean spin rate: the body-frame z component of the rotation from one tick to the next,
  averaged. δsᵢ = sᵢ (with the cluster) − sᵢ (control).
- **The distance from the concentration.** dᵢ = √(2 − 2⟨O_A⟩ᵢ,cluster), clock i's syncing distance from the
  cluster, in the run with the cluster.
- **Near and far.** The nearest and farthest quarters of the population by dᵢ.

## Possible outcomes, stated before the run

1. **UNIFORM.** Locked clocks rotate as one body, so every δsᵢ is the same and there is no profile. Expected at
   J = 0.1.
2. **PULL.** Coupling drags rates toward the cluster's. δsᵢ then has the sign of (cluster rate − own rate):
   faster near a fast cluster, slower near a slow one.
3. **TILT.** A disc ticks at ½ L⃗·n̂. A coupling that tilts n̂ away from L⃗ slows the tick, whatever the clock's
   own rate, which would be a universal slowing near the concentration.

**Expectation:** UNIFORM at J = 0.1 and PULL at J = 0.05. Whether TILT appears is unknown.

## Verdict

- **GRAVITY-LIKE — a rate dilation drawn from syncing** — if, in arm A at some J, both hold:
  - the near quarter ticks slower than in the control: mean δs below −3 standard errors, and at least 80% of
    the near clocks negative;
  - the effect falls with distance: the near quarter's mean |δs| is at least 3 × the far quarter's.
- **FAIL** otherwise, classified as UNIFORM, PULL or NONE (below the noise), using all three arms.
