# D3 — Space, from the syncing of clocks *(route 2: the clock's orientation as a second difference)*

> **BANNER (2026-11-23, added after the run; the registration below is unchanged):**
> - **Run: FAIL.**
> - **Arm (a), free orientation.** It neither aligns (population alignment ≈ 0.09) nor persists
>   (time-averaged |⟨n̂_i⟩| median 0.02–0.04). It wanders under the jitter, so it is never a lasting
>   difference. Route 1's statement that it "syncs away" was unmeasured and is **corrected**. The result
>   is a hub again: scaling gives 30, 8 and 52, and the correlation dimension 4.2, 3.3 and 5.2.
> - **Arm (b), pinned orientation.** −ln|overlap| is **not a metric**, because clocks pointing in opposite
>   directions have zero overlap (439, 5,822 and 72 triangle violations beyond 5σ). The correlation
>   dimension comes out at 3.09, 2.68 and 3.32, close to the labels' 1 + 2, but scaling gives 33, 23 and 43.
>   That is a hint, not a space.
> - G3 (the lemma) holds in every run.
> - Output: [`../code/d3_orientation_out.txt`](../code/d3_orientation_out.txt).

*Registered 23 November 2026, before the script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna, who asked for
both remaining options to be run, "to learn from any failures".*

## Why this route

Route 1 found a lemma. With no prior relations, syncing measures only what clocks differ in, and rate is a
single number. So the result was a hub, not a space.

The field's present vacuum manifold is S¹ × S²: a phase, plus an orientation n̂. That makes three
dimensions of state. Route 1 *claimed*, without measuring, that the orientation syncs away. **Nothing is
taken for granted here, so that claim is tested.**

## The route

- **The clocks.** N clocks, each a point on the vacuum manifold: Ψ_i = e^{iα_i}(c₀𝟙 + c₃ n̂_i·σ⃗), with
  c₀² = c₃² = ½ as a stated choice. Each phase turns at its own rate ω_i. There are no positions and no graph.
- **The coupling** is the stencil's term |Ψ_i − Ψ_j|² applied to every pair alike. It equals
  4[1 − cos(α_i − α_j)(c₀² + c₃² n̂_i·n̂_j)] (normalised), scaled by J/N.
- **Each tick:**
  - the phase turns by ω_i;
  - the phase and the orientation each move downhill on the coupling;
  - the phase and the orientation each jitter by σ (the orientation isotropically on S²).
- **The distance:** d_ij = −ln |⟨Tr(Ψ_i†Ψ_j)⟩| / Tr(Ψ†Ψ), averaged over ticks.

**Two arms, one test:**
- **(a) Free orientation.** n̂_i is dynamical. This arm asks whether the orientation stays a distinct,
  persistent difference.
- **(b) Pinned orientation.** n̂_i is fixed for each clock, drawn uniformly on S². It is an intrinsic
  difference, given.

## Gates (fixed before the run)

Script: `d3_orientation.py`. N = 120, with 20 twin pairs. Rates are uniform over ±0.05 rad per tick. In
arm (b), twins share both rate and orientation. The settings (J, σ) are (0.03, 0.05), (0.06, 0.05) and
(0.03, 0.10).

- **G1 — does the orientation persist? (arm (a), measured, not assumed).** Two quantities are reported:
  - each clock's time-averaged orientation, |⟨n̂_i⟩|. It is 1 if the orientation is held, and → 0 if it
    wanders;
  - the population's alignment, |mean_i n̂_i|, which is 1 if it has synced into one orientation.

  The orientation **persists as a difference** if |⟨n̂_i⟩| > 0.5 for most clocks while the alignment stays
  below 0.5.
- **G2 — metric:** no triangle violation beyond 5σ.
- **G3 — the lemma (an identity):** twins have identical rows, within 5σ.
- **G4 — dimension (the deciding gate):** the count of scaling eigenvalues above 5% of the largest, and
  the correlation dimension over the middle half of the distances. **Three** needs both estimators: a
  count of 3, and a correlation dimension within 3 ± 0.3, at all three settings.

## Verdict rule, and what each outcome would mean

- **PASS, three derived:** arm (a) gives three at all settings. The orientation would then persist and
  carry the extra dimensions with nothing put in.
- **TIED:** only arm (b) gives three. The three dimensions would then come from the labels, one rate plus
  two orientation angles, inherited from the field's three-dimensional state space. That is a structural
  link between the dimension of space and the form of the field, and it is labelled as such. It is not a
  construction from nothing.
- **FAIL:** neither arm gives three.
- **Registered expectations:**
  - Arm (a): the orientation wanders where the phases do not sync, and aligns where they do, so in neither
    case is it a persistent difference. The result is a hub again.
  - Arm (b): uncertain. A sphere of orientations would give three scaling eigenvalues (S² sits in ℝ³) but a
    correlation dimension near 2, and the rate could add or obscure a third.
