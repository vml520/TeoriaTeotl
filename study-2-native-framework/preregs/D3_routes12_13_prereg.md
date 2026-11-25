# D3 — Space, from the syncing of clocks *(routes 12 and 13: a third independent polarity — a frame vacuum; the full matrix)*

> **BANNER (2026-11-23, added after the run; the registration below is unchanged):**
> - **Route 12: FAIL.** Grown links on frames select the **Klein relation natively**: thousands of pairs sit at
>   O = −1/3, the half-turn. But only **two or three** of the four Klein frames formed (ranks 1, 2 and 2), so
>   the tetrahedron, rank 3, never formed. The third setting was not fully persistent (0.46).
> - **Route 13:**
>   - 13a gives two groups, rank 1, as predicted.
>   - 13b's signs hop: the barriers (0.02) are too low against the jitter.
>   - 13c gives eight groups and **rank 3**, against a predicted 4. It is only partly persistent (0.40), comes
>     from a stated potential, and is unexplained, so it is not counted as a result.
> - Output: [`../code/d3_third_polarity_out.txt`](../code/d3_third_polarity_out.txt).

*Registered 23 November 2026, before either script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("Run it"). Route 10
found that **dimension = the number of independent polarities**, and that the S¹ × S² clock carries at most
two. These routes look for a third. Each has its own verdict.*

## The criterion, sharpened before the run

Polarity groups are tight clusters at a few corners. A correlation dimension measures continuum scaling, so it
cannot return 3 for a handful of corners, whatever their arrangement. So two outcomes are separated:

- **SKELETON (three independent relational directions).** The embedding rank of the polarity-aware distance
  d = √(2 − 2⟨O⟩) is **3**: three scaling eigenvalues above 5% of the largest. The relations must persist
  (first half against second half of the run), at every setting of the route. This is an arena skeleton, not
  yet space.
- **SPACE.** A skeleton, plus a correlation dimension within 3 ± 0.3: a continuum, not just corners. This is
  not expected from discrete polarity groups.

Every route uses identical clocks (no labels), links that start at 0 and grow by w_ij ← w_ij + ε_w (O_ij − w_ij),
a coupling −(J/N) Σ w_ij O_ij, a jitter σ = 0.05, and N = 120.

---

## Route 12 — a frame vacuum (SO(3))

**The clock.** Each clock is a frame R_i ∈ SO(3): the vacuum manifold of the trace-penalising variant, with
three axes of its own. It is held as a unit quaternion. The overlap is O_ij = Tr(R_iᵀR_j)/3, which ranges over
[−1/3, 1] and is a Euclidean Gram. For identical clocks a common turning about a body axis leaves O
unchanged, so it drops out.

**The prediction from algebra.** The identity and the three half-turns about one frame's axes form the Klein
four-group. Any two of those four frames have Tr(R_iᵀR_j) = −1, so O = −1/3 for every pair. That makes four
**equidistant** groups, a regular tetrahedron, which has **rank 3**. It is the frame's own three-way polarity.
Whether grown links select it is for the data to decide.

**Settings.** (J, ε_w) = (0.1, 0.05), (0.1, 0.01) and (0.3, 0.05).

**Gates.**
- **G1:** the number of groups, and the distinct overlap values between them (is −1/3 present?).
- **G2:** embedding rank and persistence (the skeleton test).
- **G3:** correlation dimension (the space test).

## Route 13 — the full 2 × 2 matrix

**The clock** is a real 4-vector x_i along (𝟙, iσ_x, iσ_y, iσ_z), the quaternion form of the matrix. The overlap
is O_ij = Re Tr(Ψ_i†Ψ_j)/Tr(Ψ†Ψ) = x_i·x_j/|x|². Three arms, labelled honestly:

- **13a — nothing pinned.** |x| = 1, on S³, isotropic. By route 10's lesson, the expectation is a collapse onto
  one axis: one polarity, rank 1.
- **13b — traceless, magnitudes pinned per axis.** x₀ = 0. Each of x₁, x₂, x₃ sits in a double well
  λ(x_k² − c_k²)², with **unequal** c² = (0.5, 0.3, 0.2) and λ = 0.5, so only the signs are free. This is a stated
  anisotropic potential, **not the present field's.** Predicted: three independent signs, so **rank 3**: the
  corners of a 3D box, eight groups.
- **13c — all four pinned:** c² = (0.4, 0.3, 0.2, 0.1). Predicted **rank 4**, a 4D box. This shows that the count
  can exceed three as well as fall short.

ε_w = 0.05 and J = 0.1 in every arm.

**Gates.** As in route 12: groups and overlap values (G1), embedding rank and persistence (G2), and correlation
dimension (G3).

## Verdict rule

- **Route 12 SKELETON:** rank 3 at all three settings. That would be a native third polarity, from a vacuum
  the framework already has as a variant. **SPACE** adds G3. **FAIL:** neither.
- **Route 13:**
  - 13a reports the native, isotropic case.
  - 13b and 13c test the counting rule. A rank of 3 in 13b would be **TIED to a stated anisotropic potential**:
    it would show the mechanism, not derive it.
- The cause of every failure is reported.
