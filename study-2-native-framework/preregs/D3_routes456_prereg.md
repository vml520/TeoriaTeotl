# D3 — Space, from the syncing of clocks *(routes 4, 5 and 6, run together)*

> **BANNER (2026-11-23, added after the runs; the registration below is unchanged):** all three routes
> **FAIL**. The causes, as asked:
> - **Route 4.** No p:q locking. A soft amplitude dies under the coupling (mean amplitude 0.10 and 0.20), and
>   a stiff one behaves like a phase (all pairs 1:1). The window between them, λ/K near 1, is untested.
> - **Route 5.** G1 passes: the threshold is real and sharp, at K = 0.06–0.07 against the predicted 0.0647.
>   But the whole population forms **one** point.
> - **Route 6.** Grown links give **13–14 points**, the first many-point result. But the points are bands of
>   similar rate. Identical clocks always share one: 0 of 20 twin pairs split across two fresh seeds
>   (`d3_relational_twin_check.py`). The geometry has 39–46 scaling dimensions and a correlation dimension
>   of 4.06–4.25.
> - **CORRECTION (same day):** route 6's "13–14 points" and "twins never split" are **artefacts** of the
>   cluster criterion (mean rates within 10⁻³). The rates are only about 8 × 10⁻⁴ apart, so with **no coupling**
>   the same rates give 17, 18 and 21 "points". Twins share a rate. Route 9 finds no locked pairs in this
>   population. Withdrawn: "the first many-point route". Route 5's one point rests on its order parameter
>   (r = 0.96), not on the cluster count.
> - Outputs: `../code/d3_amplitude_out.txt`, `../code/d3_threshold_out.txt`, `../code/d3_relational_out.txt`
>   and `../code/d3_relational_twin_check_out.txt`.

*Registered 23 November 2026, before any of the three scripts was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna. His instruction:
"when there is a decision to be made we will let the data decide. I want to know why something fails. Run
both options; also could the third property be relational, not intrinsic." Each route is its own test with
its own gates and verdict. The routes are not sub-questions of one another.*

Shared setting: N clocks with no positions and no graph. Each clock turns at its own rate, settles with D2's
weight reading, and jitters (D1's P1). Twin clocks (equal rates) test the lemma. As in routes 1–3, a pass
needs three dimensions from both estimators: a count of 3 scaling eigenvalues above 5% of the largest, and a
correlation dimension within 3 ± 0.3, at every setting.

---

## Route 4 — resonance from the field's nonlinear potential

**The question.** Route 3 found no p:q locking with the first-harmonic coupling on the vacuum manifold.
Harmonics can enter natively only through the field's amplitude, which sits in its potential's Mexican hat.

**The route.** Each clock is ψ_i = ρ_i e^{iα_i}. Each tick:
- it turns, ψ_i ← ψ_i e^{iω_i};
- it settles, ψ_i ← ψ_i − λ(|ψ_i|² − 1)ψ_i + (K/N) Σ_j (ψ_j − ψ_i). These are the potential's restoring force
  and the stencil term;
- it jitters, by σ on both real and imaginary parts.

Rates are uniform over 0.2–1.2 rad per tick. The settings (λ, K, σ) are (0.05, 0.3, 0.05), (0.5, 0.3, 0.05)
and (0.05, 0.1, 0.05), a soft amplitude and a stiff one. The resonance measure H(p, q) and the distance
d = −ln max H are as in route 3.

**Gates.**
- **G1 (control):** with the amplitude held at 1 every tick (λ → ∞), two clocks must reproduce route 3's
  phase-model coherence, 0.98465 at K = 0.1, Δω = 0.05, σ = 0.05, within 3σ.
- **G2:** pairs locked at p:q ≠ 1:1 above 10σ, reported with their ratios.
- **G3:** metric, with no triangle violation beyond 5σ.
- **G4:** the lemma. Twins must agree within 5σ, using the (1,1) coherence, as route 3 showed is necessary.
- **G5:** the dimension.

**Expectation: uncertain.** A soft amplitude may let some 1:2 locking through. If any appears, it is a
first: resonance from the field itself.

---

## Route 5 — the threshold where turning shows up as points

**The question.** This is V. Luna's picture: "there must be a threshold where S¹ quanta show up as 1D
points". D2's settling lets clocks fall into step. Is there a sharp threshold, and how many points form above
it?

**The route.** Route 1's dynamics, sweeping the coupling K over 0 to 0.15 (16 values) at
N = 50, 100, 200 and 400. Rates are uniform over ±0.05, and σ = 0.05. The order parameter r = |mean_i e^{iθ_i}|
is averaged over time.

**Gates.**
- **G1 — a threshold exists.**
  - Below it, r√N is independent of N: within 20% at K = 0.03.
  - Above it, r is independent of N and above 0.3, within 10% at K = 0.12.
  - The predicted location is the noisy-Kuramoto threshold, **K_c = 0.0647** (continuum, uniform rates);
    the threshold must lie within ±30% of it.
- **G2 — how many points.** At K = 0.12 and K = 0.30, with N = 200, count the frequency clusters: groups of at
  least 3 clocks whose mean rates agree within 10⁻³. Also count the clocks left drifting.
- **G3 — separations.** If there are at least 2 points, measure the syncing distance between them. Space
  needs separations between points.

**Registered expectation.** G1 passes. The threshold is the synchronising transition, which is native and
sharp. In G2 a population with no prior relations condenses into **one** point, leaving no separations and
no space. That is FAIL at G3, and it would say *why*: forming many points needs the turnings to be
partitioned, which is a relation.

---

## Route 6 — a relational third property: relations grown from history

**The question.** Could the third property be relational, not intrinsic? A relation that grows from the
clocks' own history is neither an intrinsic label nor something put in. It can break the lemma's premise,
because identical clocks can acquire different relations.

**The route.** Each pair carries a link w_ij, all starting equal at 1, so there are no prior relations. The
pull becomes (K/N) Σ_j w_ij sin(θ_j − θ_i), and each tick w_ij ← w_ij + ε_w [cos(θ_i − θ_j) − w_ij]. The link
strengthens when the pair is in step: it is a record of past syncing, "the past survives as what the
present remembers". This is a stated choice, the adaptive Kuramoto rule. N = 120 with 20 twin pairs, rates
uniform over ±0.05, K = 0.1, σ = 0.05, and settings ε_w = 0.001, 0.01 and 0.05.

**Gates.**
- **G1 — do relations differentiate, beyond the labels?**
  - The spread of w_ij over pairs exceeds 0.1;
  - twins acquire different link rows, beyond 5σ (batch errors). That is an escape from the lemma.
- **G2:** the number of points (frequency clusters, as in route 5).
- **G3:** metric, for the syncing distance d = −ln|⟨e^{iΔθ}⟩|.
- **G4:** the dimension.

**Expectation: uncertain.** Adaptive coupling is known to form several clusters whose membership depends on
history. If so, G1 shows a relational property and G2 several points. The geometry is expected to be
cluster-like rather than three-dimensional.

---

## Verdict rule (each route separately)

- **PASS:** three dimensions at every setting, from both estimators, with that route's own premise met:
  - route 4, resonance present;
  - route 5, at least 2 points;
  - route 6, relations differentiated.
- **FAIL:** otherwise. **The cause of each failure is reported**, as V. Luna asked.
