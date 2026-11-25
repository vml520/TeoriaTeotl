# D3 — Space, from the syncing of clocks *(routes 7, 8 and 9: no labels; the amplitude window; polarity)*

> **BANNER (2026-11-23, added after the runs; the registration below is unchanged):**
> - **Route 7: polarity forms, and it persists.** Identical clocks split into **two groups locked in
>   anti-step** at every setting. Links are +0.987 within each group and −0.987 between them, and every
>   relation holds in all 20 batches. So it is not just a correlation. It is a relational difference that no
>   label supplies. The geometry is two points (one dimension), so the route FAILS for three.
> - **Route 8: amplitude death at every setting.** The cause is |ψ|² ≈ 1 − K/λ, so survival needs λ > K.
> - **Route 9: no polarity without grown links.** With fixed links, 0 of 3,911 locked pairs are in anti-step.
>   With spread rates at this coupling, nothing locks.
> - Outputs: [`../code/d3_polarity_out.txt`](../code/d3_polarity_out.txt) and
>   [`../code/d3_window_out.txt`](../code/d3_window_out.txt).

*Registered 23 November 2026, before any of the scripts was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna. His words: "Run
both, but also I'm sensing that it is a polarity or handedness issue (or it may just be a correlation). If
one clock points at π at the same rate as another that points at 2π they are different even though they
are in sync." Each route has its own gates and verdict.*

## A correction to the method, adopted for every route from here on

Routes 1–6 measured distance as d = −ln|⟨e^{i(θ_i−θ_j)}⟩|. That is **blind to polarity**: two clocks locked at
an offset of π have |⟨e^{iπ}⟩| = 1, so they sit at distance zero, the same as clocks in step. V. Luna's two
clocks would have been called identical.

From here on the distance is the **polarity-aware chord**:

  d_ij = ‖z_i − z_j‖ = √(2 − 2 Re⟨e^{i(θ_i − θ_j)}⟩),  where z_i(t) = e^{iθ_i(t)} is clock i's time series.

It is 0 for clocks in step, 2 for clocks in anti-step, and √2 for clocks with no relation. It is the distance
between the clocks' time series, so it is **always a Euclidean metric** and no triangle test is needed. Its
dimension is the number of significant eigenvalues of the doubly centred coherence matrix Re⟨z zᴴ⟩.

The three-dimension criterion is unchanged: a count of 3 scaling eigenvalues above 5% of the largest, and a
correlation dimension within 3 ± 0.3, at every setting.

---

## Route 7 — identical clocks, grown relations (no labels at all)

All N = 120 clocks have the **same rate**, so no intrinsic label exists. Any persistent structure must be
relational, and beyond the lemma. The dynamics are route 6's: links w_ij adapt as
w_ij ← w_ij + ε_w [cos(θ_i − θ_j) − w_ij], with K = 0.1 and σ = 0.05.

Four settings, because "no prior relations" can mean links that start equal at 1 or at 0. The data decide:
(ε_w, w₀) = (0.01, 1), (0.05, 1), (0.01, 0) and (0.05, 0).

**Gates.**
- **G1 — points.** Groups of clocks locked in step, meaning |c_ij| > 0.5 and |arg c_ij| < π/4 with
  c_ij = ⟨e^{i(θ_i − θ_j)}⟩. Count groups of at least 3 clocks.
- **G2 — polarity.** Pairs of groups locked in anti-step: an offset within π/6 of π and |c| > 0.5. Report
  the sign of the links between them.
- **G3 — persistent, or just a correlation?** The fraction of in-step relations, and of anti-step relations,
  that hold in all 20 time batches. A relation that holds throughout is persistent; one that comes and goes
  is a correlation.
- **G4 — dimension**, of the polarity-aware distance.

**Expectation: uncertain.** Self-consistent states include full synchrony (all links → 1) and two groups in
anti-step, with links positive within each group and negative between them. Which forms is for the data
to decide. If polarity forms between identical clocks, it is a relational difference that no label gives.

## Route 8 — the amplitude window (λ/K ≈ 1)

This is route 4's model in the window it left untested: (λ, K) = (0.3, 0.3), (0.1, 0.1) and (0.2, 0.3),
with σ = 0.05 and rates over 0.2–1.2 rad per tick.

**Gates.**
- **G0 — do the clocks survive?** Mean amplitude above 0.5. If not, amplitude death is the cause again,
  and that is reported.
- **G1 — resonance:** p:q ≠ 1:1 above 10σ, as in route 3.
- **G2 — dimension**, of the polarity-aware distance.

**Expectation: uncertain.**

## Route 9 — polarity in populations with different rates

- **9a.** Route 6's population (rates over ±0.05, ε_w = 0.01, links starting at 1), rerun keeping the complex
  coherence.
- **9b, a check.** Route 1's population with fixed links (K = 0.06).

**Gates.**
- **G1:** the fraction of locked pairs (|c| > 0.5) at an offset within π/6 of π (anti-step). In 9a, also the
  links of those pairs.
- **G2:** persistence across 20 batches, as in route 7.
- **G3:** dimension of the polarity-aware distance.

**Expectation.** 9b: none, because with attractive fixed links anti-step is unstable. 9a: some, wherever
links have gone negative.

---

## Verdict rule (each route separately)

- **PASS:** three dimensions at every setting, from both estimators.
- **FAIL:** otherwise, with the cause stated.
- **Polarity (route 9, and G2–G3 of route 7) is reported on its own terms,** whatever the dimension:
  whether it forms, and whether it persists or is only a correlation.
