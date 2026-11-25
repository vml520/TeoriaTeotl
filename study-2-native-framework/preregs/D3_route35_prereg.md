# D3 — The frame variant with its own coupling *(route 35: the rigid body's three, the graded continuum and the skeleton, under A3A's own overlap)*

> **BANNER (2026-11-25, added after the runs; the registration below is unchanged):**
> - **G0 passes.**
> - **35a SURVIVES (6 of 6) and 35b SURVIVES (4 of 4)**, both clean threes. ⇒ **The frame variant's three
>   survives its own coupling.**
> - **35c: the skeleton changes.** All 12 histories end in two antipodal corners, half a spin apart, at rank 1.
>   No square and no octahedron formed.
>   - Route 18's tetrahedron belonged to the symmetric overlap.
>   - Under the field's own overlap, the only polarity grown is the clock half a cycle apart.
> - Outputs: `../code/d3_frames6_r{35a,35b,35c}_out.txt`.

*Registered 25 November 2026, before the script was written, to run after routes 33–34 report. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("register it for after
33 and 34 report").*

## Why

**The D3 frame runs used a different coupling.** Every D3 frame run so far measured distance with, and coupled
through, the *symmetric* overlap Tr(RᵢᵀR_j)/3. But the field's own overlap on A3A's vacuum is different.
- **The vacuum.** On A3A's vacuum, Ψ = z⃗·σ⃗ with z⃗ = x⃗ + iy⃗, where x⃗ and y⃗ are the frame's first two
  columns.
- **The field's own overlap.** Re Tr(Ψᵢ†Ψ_j) / Tr(Ψ†Ψ) = (Tr(RᵢᵀR_j) − n̂ᵢ·n̂_j) / 2, where n̂ is the disk
  normal. This was checked numerically on 25 November 2026: it holds to 1.3 × 10⁻¹⁵ over 2,000 random pairs.
- **How the two differ.** Under the field's overlap, a half-turn of spin about n̂ scores −1, fully opposite, so
  the spin behaves like the clock's phase. Under the symmetric overlap it scored −1/3.
- **The small-angle form.** O_A ≈ 1 − δθ_spin²/2 − δθ_tilt²/4. The spin is twice as stiff as the tilt, which is
  the disk's 1:1:2.

**What this means for the earlier results.** The rigid body's moments (1:1:2) came from A3A, but its coupling
did not. So route 18's skeleton, route 20's continuum and routes 28N/32's rigid-body three are results about
*symmetric* frames. This route reruns them with **A3A's own overlap**, in both the coupling and the distance.

## G0 — harness check (decided first; if it fails, nothing is read)

1. The overlap computed from quaternions must equal Re Tr(Ψᵢ†Ψ_j)/Tr(Ψ†Ψ), with Ψ built from each frame, to
   within 10⁻¹² over 200 random pairs.
2. The analytic coupling force, ∂/∂qᵢ Σ_j W_ij O_A(qᵢ, q_j), must match central finite differences to a relative
   error of 10⁻⁶.

## 35a — the native rigid body's three

**Model.** Route 32's: the flat-disk top (I = 1:1:2), ω⃗ = L⃗ − ½(L⃗·n̂)n̂, random start, fixed attractive links.
The coupling and the distance now use O_A.

**Configurations.** Each has its own floors.
- Seeds 4901 and 4902 at (N, R, σ) = (120, 0.05, 0.02), still and moving.
- Seed 4903 at σ = 0.05, still and moving.

**Prediction: 3.** The small-angle overlap is nondegenerate in all three directions, so the map from rates to
offsets keeps rank 3.

**Verdict.**
- **SURVIVES** if every run that locks gives k = 3 with e₄ (the fourth embedding eigenvalue) ≤ 2 × floor.
- **FAILS** if any locked run does not.
- **UNRESOLVED** if no run locks.

## 35b — the graded continuum (route 25c's frame control, under O_A)

**Model.** Frames with space-frame vector rates (a ball of radius R), fixed links, coupling and distance by O_A.
- **still:** means removed, no common turning;
- **moving:** rates as drawn, with a common turning (0, 0, 0.2).

**Settings.** (J, R, σ) = (0.1, 0.05, 0.02) and (0.1, 0.05, 0.05), with one floor per setting.

**Prediction: 3, still and moving.**

**Verdict.**
- **SURVIVES** if all four runs give k = 3 with e₄ ≤ 2 × floor, and their floors are one cloud.
- **FAILS** otherwise, with the cause.

## 35c — the skeleton (route 18, under O_A)

**Model.** Route 18's: grown links w ← w + 0.05 (O_A − w) starting at 0, a random start, J = 0.3, σ = 0.05,
N = 120, a burn-in of 10,000 ticks, then 80,000 ticks; O_A is averaged over the last 20,000. Seeds 4950–4961.

**Readout.**
- **Corners:** groups of at least 10 clocks with O_A > 0.9.
- **Rank:** by route 18's estimator, eigenvalues above 5% of the largest.
- **Corner overlaps:** the mean overlap between each pair of corners.

**Prediction (algebra, before the run).**
- Under O_A, the Klein corners are a **square**: rank 2, with overlaps of −1 for two pairs and 0 for the other
  four.
- More generally, corners should come in **antipodal pairs** (overlap −1, a half-spin apart), and the rank
  should equal the number of mutually orthogonal pairs.
- **Three such pairs (an octahedron, rank 3)** are algebraically possible, e.g. {I, R_z(π)}, {R_z(π/2), R_z(3π/2)}
  and {R_x(π), R_y(π)}. Whether history reaches it is unknown.

**Verdict.**
- **SKELETON SURVIVES (rank 3)** if any run reaches rank 3 with at least four corners.
- **SKELETON CHANGES** if the best rank reached is 2 or less.
- The share of runs at each rank is reported.

## Overall

- **The frame variant's three survives its own coupling** if 35a and 35b both SURVIVE.
- **It fails** if either FAILS.
- 35c is reported on its own: the skeleton is the polarity structure, not the continuum.
