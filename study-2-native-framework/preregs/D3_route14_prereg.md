# D3 — Space, from the syncing of clocks *(route 14: gravitational depth — separations between synced and unsynced clocks)*

> **BANNER (2026-11-23, added after the run; the registration below is unchanged):**
> - **FAIL, both arms.** Depth computed from in-step links is **one level per group**: those links are
>   all-or-none, so depth labels groups instead of grading separations.
> - **Arm A** keeps the two-group polarity. At the strongest depth the groups come out exactly equal: unequal
>   groups sit at different depths, drift apart, and regroup until they balance.
> - **Arm B at κ = 0.3** persists, with a correlation dimension of 0.66. But `d3_gravity_check.py` shows depth
>   uniform within each group (±10⁻⁴), within-group offsets of about 0.002 rad, and no correlation between
>   depth and offset. The 0.66 comes from a few **graded between-group distances**, not a continuum.
> - Strong depth (κ = 1) destabilises the relations.
> - Outputs: [`../code/d3_gravity_out.txt`](../code/d3_gravity_out.txt) and
>   [`../code/d3_gravity_check_out.txt`](../code/d3_gravity_check_out.txt).

*Registered 23 November 2026, before the script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna, whose idea this is:
"we could use the gravitational potential to create separations between synced and unsynced clocks."*

## Why

Two things have blocked D3:
- **Rates are fixed labels.** That is the lemma: a syncing distance is no richer than what the clocks differ
  in.
- **Grown relations are discrete.** Polarities give corners only: one, two, or part of a tetrahedron.

In this framework gravity is a rate: clocks run slower deeper in, toward a concentration of turning (D4). If
the clocks' own syncing generates that slowing, **rates become relational**, and depth can vary
**continuously**.

## The route (a stated choice of form)

**The depth, with no positions.** A clock's depth is how much turning it is synced with:
Φ_i = κ · (1/N) Σ_j max(w_ij, 0). Its turning rate is dilated to ω₀ (1 − Φ_i). The dynamics feed back on
themselves: syncing sets the depth, depth sets the rate, and rate changes the syncing.

Shared settings: identical clocks, ω₀ = 0.2 rad per tick, links that start at 0 and grow with ε_w = 0.05, and
σ = 0.05, N = 120. The depth strength is **κ = 0.1, 0.3 and 1.0**.

- **Arm A — depth alone.** Route 7's clock: a phase, coupling K = 0.1. The distance is d = √(2 − 2 Re⟨e^{iΔθ}⟩).
- **Arm B — depth plus two polarities.** Route 10's clock at f = 0.75: phase and orientation, coupling J = 0.1,
  which gave two independent polarities. The distance is d = √(2 − 2⟨O⟩). Only the phase's rate is dilated.

## Gates (fixed before the run)

- **G1 — depth.** The spread of time-averaged depths Φ_i, and whether they take a few discrete levels (one per
  group) or a continuous range: the number of distinct values at a resolution of 0.005.
- **G2 — separations.** The embedding rank (scaling eigenvalues above 5% of the largest), the correlation
  dimension over the middle half of the distances, and persistence (the largest change in the averaged
  overlaps between the first and second halves of the run).
- **G3 — arm B only.** Rank 3, and a correlation dimension within 3 ± 0.3.

## Verdict rule

- **Arm A, CONTINUUM:** a correlation dimension of at least 0.5 (not just corners) that persists (change
  < 0.1), at some setting. FAIL otherwise. A continuum here would be the first in the programme.
- **Arm B, SPACE:** rank 3 and correlation dimension 3 ± 0.3, persistent, at every setting. **SKELETON:**
  rank 3 only. FAIL otherwise.
- **Expectation: uncertain.**
  - At weak κ the groups may stay locked, with phase offsets that grade with their depth difference
    (sin φ ≈ Δω/K), which would be a candidate continuum.
  - At strong κ, groups of different sizes drift apart and lose their relation.
- The cause of every outcome is reported.
