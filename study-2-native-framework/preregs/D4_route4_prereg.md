# D4 — Gravity's flow *(route 4: is there contraction toward a concentration, with the selection controlled?)*

> **BANNER (2026-11-28, added after the run; the registration below is unchanged):**
> - **PARTIAL.** Contraction toward the concentration is universal: 100% and 96% of clocks are drawn in.
> - It is **graded by distance** at J = 0.025 (ρ = +0.63) and **nearly even** at J = 0.04 (ρ = +0.27). At J = 0.04
>   the population is already largely in step.
> - Output: `../code/d4_contraction_heat_{025,04,summary}_out.txt`.

*Registered 28 November 2026, before the script was written. Study II, D4 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("Register and run"). One
route, one verdict. It runs alongside the heat test ([`heat_prereg.md`](heat_prereg.md)), on the same runs.*

## Why

Route 2b's readout found that a concentration draws the clocks' syncing separations in, more strongly nearer
it, when the clocks are partly locked. But "near" was judged by where clocks *ended up*, and part of that is
selection: near clocks are the ones that locked onto the concentration. This route groups clocks by something
fixed before the run.

**The grouping.** Each clock's **natural-rate distance** from the concentration:
rᵢ = √((sᵢ − s_c)² + |ω⃗ᵢ|²). Without the concentration, a clock's place in the emergent space is set by its
natural rates (D3's lemma). So rᵢ is how far it would sit from where the concentration sits.

## The arena

Route 2b's:
- the present form's clocks at f = 0.359, a synchronised start, and fixed attractive links J/N;
- N = 120, with s ∈ ±0.02 and ω⃗ in a ball of radius 0.02 (both with means removed), σ = 0.02;
- the same population draws as route 2b;
- a concentration of M = 40 clocks with s_c = 0 and no precession (arm A, a pure concentration);
- **J = 0.025 and 0.04**, both partly locked;
- a control without the concentration, with the population's jitter identical in both runs;
- a burn-in of 20,000 ticks, then 100,000 ticks.

## Measurements

- **The concentration's place in the control.** The 10% of the population nearest it in natural rate (the 12
  smallest rᵢ).
- **Distance from the concentration.**
  - In the control: d⁰ᵢ = √(2 − 2⟨O⟩ᵢ,place), with ⟨O⟩ averaged over that place's clocks (excluding i).
  - With the concentration: dᵢ = √(2 − 2⟨O⟩ᵢ,cluster).
- **Contraction toward the concentration:** κᵢ = dᵢ / d⁰ᵢ, where κ < 1 means the clock has been drawn in.
- **A second readout:** each clock's mean distance to the rest of the population, with the concentration
  against the control, reported by quarters of rᵢ.

## Verdict

- **CONTRACTION TOWARD THE CONCENTRATION** if at **both** values of J:
  - at least 80% of the population has κᵢ < 1;
  - the contraction is stronger for nearer clocks: Spearman ρ(κ, r) ≥ +0.5.
- **PARTIAL** if this holds at one J.
- **FAIL** otherwise.
- **Expectation:** CONTRACTION. Clocks near the concentration's rate lock onto it, and that is the mechanism.
  Whether the contraction falls off smoothly with r or stops at the edge of what locks is reported, not
  assumed.
