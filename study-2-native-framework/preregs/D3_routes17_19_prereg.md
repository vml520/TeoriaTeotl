# D3 — Space, from the syncing of clocks *(routes 17, 18 and 19: vector rates; the tetrahedron's basin; stacked sheets)*

> **BANNER (2026-11-24, added after the runs; the registration below is unchanged):**
> - **Route 18: the skeleton forms.** Of 12 random starts at J = 0.3, **6 reach all four Klein corners (rank 3)**
>   and 6 reach three. Nothing was placed by hand.
> - **Route 17: FAIL by the registered rule.** The population synchronises strongly, and the jitter raises an
>   eigenvalue floor above the 5% cut.
>   - *Post hoc, not counted:* at J = 0.1–0.2, vector rates give three eigenvalues above that floor and scalar
>     rates give one.
> - **Route 19: FAIL.** The sheets are graded: within each group, offsets track rates with correlations of
>   0.96–1.00. But the relations between sheets do not persist (persistence 1.3–1.4), so the stack collapses.
> - Outputs: [`../code/d3_vector_rates_out.txt`](../code/d3_vector_rates_out.txt) and
>   [`../code/d3_basin_stack_out.txt`](../code/d3_basin_stack_out.txt).

*Registered 24 November 2026, before any script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna: "Go ahead and run it.
Question: Why wouldn't the 3D gradient be created by the 'stacking' of one dimensional sheets made up of groups
of clocks?" Route 19 is that question, put to the data. Distances are polarity-aware chords, and each route has
its own verdict.*

---

## Route 17 — frame clocks with vector rates

**Why.** By the lemma, a continuum's dimension follows how many numbers the clocks differ by. A frame turns
**about an axis**, so its rate is an angular velocity ω⃗, a vector with three components.

**The route.**
- **The clocks.** Route 12's frames (SO(3), as unit quaternions), with fixed attractive links:
  −(J/N) Σ O_ij, with O = Tr(RᵢᵀR_j)/3. N = 200 and σ = 0.05.
- **Their turning.** Each tick, each frame turns by its own rotation exp(ω⃗_i), applied in the space frame.
  ω⃗_i = (0, 0, 0.2) + δω⃗_i. The common part drops out of every relative orientation.
- **Arm V, vector rates:** δω⃗_i uniform in a ball of radius 0.03.
- **Arm S, scalar control:** δω⃗_i = (0, 0, δω_i), with δω_i uniform over ±0.03. Every clock turns about the same
  axis.
- **Settings:** J = 0.1, 0.2 and 0.4.

**Gates.**
- **G1:** the order parameter (mean O to the mean frame): is the population partly synchronised?
- **G2:** embedding rank, correlation dimension and persistence.

**Verdict.** **SPACE (TIED)** if arm V gives rank 3 and correlation dimension 3 ± 0.3, persistent, at a
synchronised setting, while arm S gives about 1. The three would then follow the rates' three components,
which come from SO(3)'s three generators, the field's form. That is labelled a structural tie, not a
construction from nothing. **FAIL** otherwise.

**Expectation.** Arm V gives about 3 and arm S about 1, if locked offsets map the rates linearly and the jitter
does not dominate.

## Route 18 — the tetrahedron's basin

**Why.** The Klein tetrahedron is stable at J = 0.3 once reached (route 16), but one random start reached only
three corners (route 12). How often does history reach all four?

**The route.** Route 12's model at J = 0.3 and ε_w = 0.05: links start at 0, frames start at random, N = 120.
Twelve seeds, each run for 80,000 ticks after a burn-in of 10,000.

**Gate.** At the end of each run, the number of groups of at least 10 clocks (O > 0.9), and the embedding rank.
Report the share of runs reaching 2, 3 and 4 corners. **Expectation: uncertain.**

## Route 19 — stacked one-dimensional sheets (V. Luna's question)

**Why.** Route 15 gave a one-dimensional continuum (graded rates). Route 10 gave four polarity groups (two
polarities). Stacking graded lines in four polarity groups gives three directions. **But is it a 3D
gradient?**

**The route.** Route 10's clock at f = 0.75 (phase and orientation, grown links starting at 0, J = 0.1,
ε_w = 0.05, N = 120). Its phase rates are now spread over ±0.01 and ±0.02, so that inside each polarity group
the offsets are graded.

**Gates.**
- **G1:** groups by phase sign and orientation sign. Are there four polarity groups?
- **G2:** within each group, the spread of phase offsets and their correlation with rate. Are the sheets
  graded?
- **G3:** embedding rank and correlation dimension.

**Registered prediction.** Rank 3: one graded direction along the sheets, and two discrete directions across
them. Correlation dimension near 1. That is **three directions, but only one graded.** A 3D gradient would also
need the stacking direction graded, with many sheets at continuously varying separations. That requires a graded
relation *between* sheets, and every relation grown so far between groups is all-or-none. **Verdict: SPACE** if
the correlation dimension is 3 ± 0.3 with rank 3; **STACK** if rank 3 with correlation dimension below 2; **FAIL**
otherwise.
