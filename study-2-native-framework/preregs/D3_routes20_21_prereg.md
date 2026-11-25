# D3 — Space, from the syncing of clocks *(routes 20 and 21: a floor-aware test of vector rates; frames with vector rates and grown links)*

> **BANNER (2026-11-24, added after the runs; the registration below is unchanged):**
> - **Route 20: PASS (TIED to SO(3)'s generators) at all three settings.**
>   - Vector rates give signal rank 3, and a signal-subspace dimension of 1.92, 1.98 and 1.99 against the
>     calibrated ball's 1.96 (disk 1.45).
>   - Scalar rates give rank 1, and 0.83–0.88 against the segment's 0.87.
>   - This is the first **three-dimensional graded continuum** built from syncing.
> - **Caveats:**
>   - The calibration is what makes the three count: the estimator reads a true ball as 1.96.
>   - The three come from the frame's rotation directions and from rates spread over every axis.
>   - SO(3) is the trace-penalising variant's vacuum, not the present form's.
>   - Persistence was not measured in this route.
> - **Route 21: SKELETON.** Four Klein corners form in 3 of 4 runs. The clouds inside them are graded by rate,
>   but below the registered floor threshold; that grading is post hoc.
> - Outputs: [`../code/d3_vector_floor_r20_out.txt`](../code/d3_vector_floor_r20_out.txt) and
>   [`../code/d3_vector_floor_r21_out.txt`](../code/d3_vector_floor_r21_out.txt).

*Registered 24 November 2026, before either script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("run them").
Distances are polarity-aware chords on frames, d = √(2 − 2⟨O⟩) with O = Tr(RᵢᵀR_j)/3.*

## The measurement, fixed before the run (it repairs route 17's)

Route 17's rank counted the jitter floor, because strong synchronisation plus jitter gives every clock its own
small independent direction. From here on:

1. **The jitter floor is measured.** A control run with the same J and σ but **identical rates** gives the
   floor's eigenvalue spectrum. Its largest eigenvalue is λ_floor.
2. **The signal rank** is the number of embedding eigenvalues above **2 λ_floor**.
3. **The continuum is measured in the signal subspace.** The clocks' coordinates on the signal eigenvectors,
   each scaled by √eigenvalue, are fed to the same correlation-dimension estimator: the slope of ln N(r)
   against ln r over the middle half of the pair distances.
4. **The estimator is calibrated on known dimensions.** Point sets of the same size N, uniform in a segment,
   a disk and a ball, give reference values c₁, c₂ and c₃. A measured value **counts as 3** if it lies within
   0.3 of c₃ *and* more than 0.3 from c₂.

---

## Route 20 — vector rates, re-tested with the floor removed

**The route.** Route 17's model (frames, fixed attractive links, space-frame turning), with N = 120 and better
signal-to-noise. Settings (J, rate radius R, σ) = (0.1, 0.05, 0.05), (0.15, 0.06, 0.05) and (0.1, 0.05, 0.02).
Two arms per setting: **V**, rates as vectors in a ball of radius R; **S**, scalar rates about one axis over
±R. Each setting has its own identical-rate floor control.

**Verdict.**
- **PASS (TIED to SO(3)'s generators)** if, at every setting, arm V gives signal rank 3 and a signal-subspace
  dimension that counts as 3, while arm S gives signal rank 1.
- **FAIL** otherwise, with the cause stated.
- **Expectation:** V gives 3 and S gives 1, if the offsets stand clear of the jitter.

## Route 21 — frames with vector rates and grown links: graded clouds on the Klein skeleton

**The route.** Route 18's model (frames, grown links starting at 0, random start, J = 0.3, ε_w = 0.05,
N = 120), now with vector rates of radius **R = 0.01 and 0.02**, two seeds each. An identical-rate run
(R = 0) at each seed gives the floor.

**Gates.**
- **G1 — skeleton.** The number of corners (groups of at least 10 clocks with O > 0.9) and the global rank.
- **G2 — clouds.** Within the largest corner: the signal rank of its clocks' own embedding, with the floor
  taken from the same corner of the R = 0 run, and its signal-subspace dimension.
- **G3 — grading.** Within that corner, the correlation between each clock's offset (its displacement from the
  corner's centre) and its rate vector.

**Verdict.**
- **SPACE (TIED)** if, in some run, four corners form *and* the largest corner's cloud has signal rank 3 with
  a dimension that counts as 3, graded by rate (G3 correlation above 0.5). The arena would then be a
  three-direction skeleton whose corners are three-dimensional graded clouds.
- **SKELETON** if the corners form but the clouds do not count as 3.
- **FAIL** otherwise.
- **Expectation: uncertain.** Rate spread may break the corners before it grades them.
