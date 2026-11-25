# D3 — Space, from the syncing of clocks *(routes 15 and 16: graded depth from graded relations; is the Klein tetrahedron stable?)*

> **BANNER (2026-11-24, added after the run; the registration below is unchanged):**
> - **Route 15: CONTINUUM, but one-dimensional.** At κ = 0 the locked offsets trace an arc, with a persistent
>   correlation dimension of 1.04 and 1.10. That arc is the rate line again: each offset is set by the
>   clock's own rate.
> - **Gravity compresses rather than adds.** It makes depth uniform and narrows the rates, and the rank drops
>   from 2 to 1. Its correlation dimension of 1.6–1.7 is measured over a tiny range of distances, where
>   jitter inflates it, so it is not counted.
> - **Route 16: UNSTABLE by the registered rule, but stable at J = 0.3 in both arms.** Four groups of 30 hold
>   in both halves, rank 3 with **three equal eigenvalues**, persistence 0.001, even when the links regrow from
>   0. At J = 0.1 it melts.
> - Taken with route 12, the tetrahedron is a stable attractor at J = 0.3 that random histories did not reach.
>   The start here was put in by hand.
> - Output: [`../code/d3_graded_klein_out.txt`](../code/d3_graded_klein_out.txt).

*Registered 24 November 2026, before either script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("run it").
Distances are polarity-aware chords. Each route has its own verdict.*

---

## Route 15 — graded depth from graded relations

**Why.** Route 14's depth took one value per group, because grown links are all-or-none. Just above the
threshold (route 5), a partly synchronised population has **graded** relations instead: each clock's locking
strength to the common field, a_i = |⟨e^{i(θ_i − ψ)}⟩|, varies continuously with its rate.

**The route.**
- **The population.** Route 5's mean-field dynamics with fixed links. N = 200, a carrier rate ω₀ = 0.2 rad per
  tick, rate deviations uniform over ±0.05, and σ = 0.05.
- **Depth.** Φ_i = κ · a_i, using a running estimate of a_i (an exponential average over 2000 ticks, which
  is native: the present remembers). Each clock's turning is dilated to (ω₀ + δω_i)(1 − Φ_i).
- **Settings.** (K, κ) = (0.07, 0), (0.07, 0.5), (0.10, 0) and (0.10, 0.5). The κ = 0 rows are the controls,
  with no gravity.

**Gates.**
- **G1:** the spread and the number of distinct levels of a_i and Φ_i. Are they graded?
- **G2:** the geometry of d = √(2 − 2 Re⟨e^{iΔθ}⟩): embedding rank, correlation dimension, and persistence
  (first half against second half).
- **G3:** does gravity add anything? Compare κ = 0.5 with κ = 0: the change in rank and in correlation
  dimension.

**Verdict.**
- **CONTINUUM** if some setting gives a persistent correlation dimension of at least 0.5. That would be the
  first in the programme.
- **SPACE** if rank 3 and correlation dimension 3 ± 0.3.
- **FAIL** otherwise.
- **Expectation.** At κ = 0, the locked clocks' phase offsets are graded (sin φ_i ≈ δω_i/(Kr)), so they trace
  a one-dimensional arc. That should give a continuum, but of one dimension. Whether gravity adds a direction
  is uncertain.

---

## Route 16 — is the Klein tetrahedron stable once reached?

**Why.** Route 12 found that frames select the Klein relation (overlap −1/3), but only 2–3 of its 4 corners
formed. Is the four-corner state unstable, or just not reached? **The starting state is put in by hand**, so
this tests stability, not formation.

**The route.**
- **The start.** Route 12's model: frames, grown links, jitter σ = 0.05, and N = 120 identical clocks. They
  begin at the four Klein frames {I, R_x(π), R_y(π), R_z(π)}, 30 clocks each, perturbed by 0.05.
- **Arm (i):** links start at the state's own overlaps (+1 within a corner, −1/3 between corners).
- **Arm (ii):** links start at 0, so the relations must re-form around the prepared frames.
- **Settings.** (J, ε_w) = (0.1, 0.05) and (0.3, 0.05), in both arms.

**Gates.**
- **G1:** the number of groups of at least 10 clocks (O > 0.9), in the first and second halves of the run.
- **G2:** embedding rank, and persistence.

**Verdict.**
- **STABLE** if four groups and rank 3 hold at every setting, in both halves. The frame vacuum's three
  directions would then be a real attractor, and history decides whether it is reached.
- **UNSTABLE** if it falls back to 2–3 corners. The cause is reported.
- **Expectation: uncertain.**
