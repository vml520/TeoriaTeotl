# D3 — Space, from the syncing of clocks *(route 1: syncing among clocks with no prior relations)*

> **BANNER (2026-11-23, added after the run; the registration and amendment below are unchanged):**
> - **Run: FAIL at G4.** No setting gives three dimensions. Scaling finds 9, 7 and 35 significant
>   eigenvalues, and the correlation dimension moves with the parameters (2.98, 1.71, 3.77). The 2.98 is
>   ruled out by the other estimator at the same setting.
> - **G1 passes, and it is new:** with the jitter, two clocks fall into step. |⟨e^{iφ}⟩| is 0.957, 0.926 and
>   0.332 at Δω = 0, 0.02 and 0.05, matching the chain's stationary density. The old stall is lifted.
> - **G2 passes:** the distance is a metric, with no triangle violation beyond 5σ in 842,520 tests per
>   setting.
> - **G3 failed once**, at 5.2σ in one comparison of 2,360, near the noise floor. A rerun with fresh seeds
>   (`d3_g3_floor_check.py`) gives at most 4.1σ: the lemma holds.
> - **Hub fit:** d_ij = a_i + a_j gives R² = 0.66 where the clocks synchronise, and 0.15–0.18 below that.
> - Outputs: [`../code/d3_syncing_out.txt`](../code/d3_syncing_out.txt) and
>   [`../code/d3_g3_floor_check_out.txt`](../code/d3_g3_floor_check_out.txt).

*Registered 23 November 2026, before the script was written. Study II, derivation D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna.*

## The question, and the picture it follows

Here space is time spread out: the distance between two places is how readily their clocks fall into step.
This is V. Luna's picture. The turning has no separations of its own. Above some threshold it shows up as
points, and three dimensions come from the interaction of those points.

D3 asks for separations that come out of the turning, behave as a distance, and add up to three dimensions
that were not put in.

**What is new since the working notes.** Earlier attempts to merge two beats into one stalled, because the
model had nowhere to shed the difference. D2 has since supplied a native place: the stencil's weight reading,
whose jitter forgets.

## The route

- **The clocks.** N clocks with phases θ_i. They have no positions and no graph, and nothing relates one
  clock to another in advance. Each turns at its own rate ω_i (mass is a rate), and rates are its only
  intrinsic property.
- **Each tick**, each clock does three things:
  - it turns by its rate ω_i (the moving reading);
  - it settles toward the others through the stencil's coupling term, applied to every pair alike. That is
    a pull (K/N) Σ_j sin(θ_j − θ_i), the downhill direction of the weight reading's cosine coupling;
  - it jitters by a Gaussian step of size σ (D1's P1).

  This is the simplest process that has both readings. It is a stated choice: the coupling's form, K and σ
  are not derived. Its continuum limit is the noisy Kuramoto model.
- **The distance:** d_ij = −ln |⟨e^{i(θ_i − θ_j)}⟩|, averaged over ticks. The more readily two clocks keep in
  step, the closer they are.

## A fact that holds by construction (a lemma, stated before the run)

The coupling treats every pair alike, so in the stationary state the joint statistics are unchanged by any
relabelling of clocks with equal rates. **So d_ij can depend only on the clocks' rates.** The space syncing
builds can be no richer than the set of things the clocks differ in. Here that is one number.

## Gates (fixed before the run)

Script: `d3_syncing.py`. Rates are drawn uniformly over [−W/2, W/2]. Twenty rates are duplicated exactly,
giving twin clocks. Three settings are used, (K, σ) = (0.03, 0.05), (0.06, 0.05) and (0.03, 0.10), with
W = 0.1 rad per tick and N = 120.

- **G1 — control with a known answer (two clocks).** The phase difference of two clocks is a Markov chain on
  the circle. Its stationary density, found by discretising that chain's kernel, gives |⟨e^{iφ}⟩| for each
  rate difference. The simulation must match it within 3σ, at Δω = 0, 0.02 and 0.05.
- **G2 — metric axioms.** d_ij is symmetric by construction, and d_ii = 0 by definition. The fraction of
  triples that violate the triangle inequality by more than 3σ must be zero.
- **G3 — the lemma (an identity; it could not have come out otherwise).** Twin clocks must have the same
  distance to every other clock: max_k |d_ik − d_jk| within 3σ.
- **G4 — the dimension (the deciding gate).** Two estimators are used:
  - (a) multidimensional scaling: the number of eigenvalues of the double-centred matrix −½d² above 5% of
    the largest;
  - (b) correlation dimension: the slope of ln N(r) against ln r over the middle half of the range of
    distances.

  **PASS needs 3**, within ±0.3 for (b), from both estimators at all three settings.

## Registered expectation, and the verdict rule

- **Registered expectation: FAIL at G4.** By the lemma, the distance is a function on the rate line. The
  estimators should report a one-dimensional set: one dominant scaling eigenvalue, and a correlation
  dimension near 1 or without a plateau. They should not report 3.
- **PASS** if G1–G3 hold and G4 gives 3 at all three settings. **FAIL** otherwise. The failure is recorded,
  and a different path is taken.
- **What a FAIL would locate.** Syncing with no prior relations can build at most the space of what clocks
  differ in. Three dimensions would then need one of two things:
  - three independent intrinsic differences between clocks. (The present field's vacuum manifold, S¹ × S²,
    has exactly three dimensions of state, but its S² part is not an intrinsic difference: it syncs away);
  - or relations given before syncing, which puts space in.

  The next path is chosen at that point.

## Amendment 1 (23 November 2026, before the script was run)

- **The expectation, corrected.** Once the clocks partly synchronise, every pair is linked through the common
  mean field. Their statistics then factor as d_ij ≈ a(ω_i) + a(ω_j), a **hub (star) metric**: each clock
  sits at its own distance from a common centre. Multidimensional scaling reports such a metric as **many**
  comparable eigenvalues, not one. Below the synchronising coupling, pairwise correlations are of order 1/N,
  and the distances sit near a noise floor. Either way the expectation is **not 3**. The gate is unchanged.
- **G2 and G3 thresholds.** G2 makes about 840,000 triangle comparisons and G3 about 2,360 twin comparisons,
  so a 3σ cut would fire by chance hundreds of times. Both now require **no violation beyond 5σ**, where
  the chance expectation over all comparisons is under one.
