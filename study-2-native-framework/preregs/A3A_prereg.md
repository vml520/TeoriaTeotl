# A3A — PENALISE THE TRACE INSTEAD OF THE TRACELESS PART (pre-registration)

**Date:** 2026-10-24. **Status:** no gate run. INTERNAL.
**Authorisation:** Vic, *"I will have to defer to you on our next move, as long as you keep to our
overall goals."* ⇒ **the choice of move is mine; APPLYING anything to the spec remains his.**
Predictions committed before any number.

> ## **`V₃ᴬ = ½μ⁴ |Tr Ψ|²`** — penalise the TRACE ⇒ select **TRACELESS** `Ψ`.
> A3R was `μ⁴ Tr(Ψ_⊥†Ψ_⊥)` — penalise the traceless part ⇒ select `Ψ ∝ 𝟙`. **A3A is the other sign.**

## Why this candidate, and why now
The session's five A3R results collapse to one fact: **A3R's vacuum manifold is a PRODUCT `S¹ × S²`,
and products do not talk.** Scoping (`scope_a3a.py`) then gave a trichotomy:
| selector | manifold | dim | `π₃` | integer kept |
|---|---|---|---|---|
| none (`μ⁴=0`) | S³-bundle over S² | 5 | ℤ⊕ℤ | both |
| A3R | `S¹ × S²` | 3 | ℤ (Hopf) | lepton-like |
| **A3A** | **SO(3)?** | 3 | ℤ (**degree**) | **BARYON** |

**MEASURED in scoping:** A3A's vacuum is `|Tr Ψ| = 0`, `|det Ψ| = 0`, singular values `(0, 1.324025)`,
`V = −0.235161`, **3 zero modes — identical to Q14.16's `μ⁴=0` control** ⇒ **A3A costs nothing at its
own vacuum and leaves BREAK0's `det = 0` locus intact.**
**ALGEBRA (asserted, not measured):** `{Tr Ψ = 0, det Ψ = 0, |z⃗| fixed}` = null complex 3-vectors =
orthonormal 2-frames in `ℝ³` = **SO(3)**, dim 3, `π₃ = ℤ` with a **degree** generator.

## ⚠⚠ HAZARD — THIS WOULD RESTORE THE SECTOR Q14.16 TOOK AWAY
A result that hands the baryon back is **exactly** what I would most like to be true, which is why
every gate below carries a control, and why the two gates most likely to kill it (**G5 confinement**,
**G3 the degree**) are the ones I commit hardest to reporting straight.
⚠ **And one label in the scoping run was already wrong this way:** it printed *"UNTWISTED"* for A3A off
a `2.73e-03` residual against a `1e-5` threshold — **inconclusive, not negative.** Settled in G2.

## Gates — committed now

- **G1 THE VACUUM AND ITS DIMENSION.** Minimise `V_amp + V₃ᴬ`; Hessian zero modes.
  **PREDICTED: `Tr Ψ = 0` to `≲1e-6`, `det Ψ = 0`, `dim = 3`.** ⭐ **CONTROLS: `μ⁴=0` must give
  `dim 5`, and A3R must give `dim 3` with `Tr Ψ ≠ 0` — both already measured, so they must reproduce.**
- **G2 IS THE MANIFOLD SO(3) — AND IS IT TWISTED?** (i) Verify every orbit point is traceless, null,
  of fixed norm, and reconstructible as `z⃗ = x⃗ + iy⃗` with `x⃗·x⃗ = y⃗·y⃗`, `x⃗·y⃗ = 0`, so the frame
  `(x̂, ŷ, x̂×ŷ)` **is** an element of SO(3). (ii) **The twist test redone with a REPORTED residual and
  NO hardcoded threshold** — the number is printed and read, not labelled.
  **PREDICTED: a frame-valued parametrisation closes to `≲1e-8`, and the SWAP conjugation requires
  `α = π`** (that is the `ℤ₂` of `SO(3) = S³/ℤ₂`, i.e. the twist A3R lacks).
- **G3 ⚠ THE DEGREE — DOES `B` COME BACK?** Build a configuration whose image is the SO(3) frame field
  and integrate the topological density, exactly as `q1416c_degree.py` did. **PREDICTED: NONZERO,
  against A3R's pointwise `0`.** ⭐ **CONTROL: the same code must return `0` on A3R's manifold and
  `O(1)` on an `S³` target — both already established, so they must reproduce.**
  ⚠⚠ **`det Ψ = 0` on this manifold means `Ψ⁻¹` does NOT exist, so `L_i = Ψ⁻¹∂_iΨ` is UNAVAILABLE and
  the density must be built from the FRAME, not from `L_i`. If I cannot construct it without an
  inverse, I report that the gate could not be run — I do NOT substitute a different quantity and call
  it `B`.**
- **G4 A3's FOUR COSTS, same ledger as A3R.** (i) `|dQ_N/dt|` with τ-halving. (ii) curvature along
  `i·Ψ₀`. (iii) `V` and `∂V/∂Ψ†` finite at `det Ψ = 0`. (iv) zero-mode count and the **phase content**
  of each. **PREDICTED: (i) machine precision — `|Tr Ψ|²` is exactly phase-invariant · (ii) `0` —
  `|Tr(e^{iα}Ψ₀)|² = |Tr Ψ₀|²` · (iii) finite — polynomial · (iv) 3 modes, and ⚠ I do NOT predict how
  many are phase; A3R's were 1-of-1 on the symmetric branch, and SO(3) has no obvious phase factor.**
- **G5 ⚠⚠ CONFINEMENT — THE GATE MOST LIKELY TO KILL IT.** A3's one benefit is STRUCT1's chain, which
  needs the vacuum manifold COLLAPSED so winding costs energy. **A3A's vacuum is `det = 0`, i.e. ON
  BREAK0's locus — the very locus whose UNCOLLAPSED state TRAD0 ties to protected massless modes.**
  ⇒ **A3A may fail to confine for the same reason `μ⁴=0` does.** Rim-geometry `E(R)` as in Q14.19
  (converged, topologically protected), log vs non-log. **NO PREDICTION COMMITTED — I do not know, and
  guessing here is what `feedback_conjecture_trap` warns against.** ⭐ Controls: A3 and A3R rows.
- **G6 WHICH INTEGER IS LOST.** If A3A keeps the degree, **the Hopf integer should be GONE** (dim 3
  carries one). **PREDICTED: `π₂`/Hopf unavailable or trivial on SO(3)** — `π₂(SO(3)) = 0`, so the
  `S²` textures SUPR0B relied on **disappear**. ⚠ **Consequence to state if it holds: A3A would
  RE-CLOSE superconductivity by removing the `S¹` factor, undoing Q14.19.**

## Branches — fixed before running

- **(a)** G1–G4 pass, **G3 nonzero**, **G5 confines** ⇒ **A3A dominates A3R: same four costs paid, the
  BARYON instead of the Hopf integer, and confinement.** ⇒ a genuine fork upgrade for Vic. *(I do not
  expect this clean an outcome — see G5.)*
- **(b)** G1–G4 pass, **G3 nonzero**, **G5 does NOT confine** ⇒ **A3A is a MIRROR of A3R, not a
  winner:** it trades the Hopf integer for the baryon at the same price. ⇒ **report as a symmetric
  choice, and the trichotomy becomes the deliverable, not A3A.**
- **(c)** **G3 is zero or cannot be built without `Ψ⁻¹`** ⇒ **the baryon does NOT come back** and
  A3A's attraction is void. ⇒ report plainly; **do not reach for a substitute invariant.**
- **(d)** G1 fails to reproduce the two known controls (`μ⁴=0 → 5`, `A3R → 3`) ⇒ **the harness is
  wrong, not the physics.** Fix before reading anything else.
- ⚠ **(e)** G2's frame reconstruction fails ⇒ the manifold is **not** SO(3) and the `π₃` claim has no
  basis ⇒ **report the measured dimension and STOP**; `π₃` of an unidentified 3-manifold is not
  something to assert (the Q14.16 lesson: `S²×S¹` and `S³` share dim and `π₃` yet differ in degree).
