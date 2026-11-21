# Q14.16 — DOES `π₃(M) = ℤ⊕ℤ` SURVIVE WHEN THE VACUUM LEAVES `det Ψ = 0`? (pre-registration)

**Date:** 2026-10-24. **Status:** no gate run. INTERNAL. **Vic:** *"run Q14.16."*
Predictions committed before any number.

## ⚠⚠ HAZARD CLAUSE AT FULL FORCE
This question **gates the paper hold AND decides whether Q147B's lepton signature stands.** Both
outcomes are consequential, so *every* gate carries a control with a known answer, and the
pre-registration below commits to a number for each — including the ones I expect to hurt.

## The setup

`A3R` (applied 2026-10-14) lifted the broken vacuum **off** `det Ψ = 0`: at `λ = 0.20`,
`h = (0.197, 1.375)`, `det Ψ = −0.266`, and forcing `det = 0` costs `0.0395`.
**BREAK0's manifold was `M = {Ψ : det Ψ = 0, Tr(Ψ†Ψ) = h*²}`** — rank-1 matrices of fixed norm,
`= (S³ × S³)/S¹`, **`dim 5`**, an **S³-bundle over S²**, giving **Q146's `π₃(M) = ℤ⊕ℤ`** via
`π₃(S³) = ℤ` (the fibre) and `π₃(S²) = ℤ` (Hopf, the base).

## The analytic expectation — committed, with its reasoning exposed

`V_amp` is a function of `T = Tr(ΨΨ†)` and `D = det(ΨΨ†)` **only** ⇒ invariant under the full
`U(2)_L × U(2)_R`. **A3R's `|Tr Ψ|²` breaks that to the DIAGONAL CONJUGATION plus the overall phase:**
> ## `G = {Ψ → e^{iα} U Ψ U† : U ∈ SU(2), α ∈ [0,2π)}`,  `dim G = 3 + 1 = 4`
(`U = ±𝟙` acts trivially in conjugation ⇒ the conjugation factor is `SO(3)`.)

**Stabiliser of a vacuum `Ψ₀ ≃ diag(a,b)`, `a ≠ b`, both `≠ 0`:** conjugation by the diagonal torus
fixes it, and the phase must then be trivial ⇒ `H ≃ U(1) × ℤ₂`, `dim H = 1`.
⇒ **orbit `= G/H = (SU(2)/U(1)) × U(1) = S² × S¹`, `dim 3`.**
> ## ⇒ **PREDICTED: `π₃(S² × S¹) = π₃(S²) ⊕ π₃(S¹) = ℤ ⊕ 0 = ℤ`. ONE INTEGER, NOT TWO.**
⚠⚠ **So the pre-registered expectation is that Q14.16's answer is NO — `ℤ⊕ℤ` does NOT survive, and the
lost generator is the `S³` FIBRE.** ⚠ **This is a PREDICTION, not the result. It is derived from an
orbit identification that the gates must confirm or refute — the manifold could fail to be a single
orbit, the stabiliser could be larger, or the vacuum could fail to be normal.**

## Gates — committed now

- **G1 DIMENSION.** Hessian zero modes at the vacuum. **PREDICTED: A3R at `λ=0.20` → 3 · A3R at
  `λ=0` → 1 · `μ⁴=0` at `λ=0.20` → 5 · A3 at `λ=0.20` → 5** (A3 vanishes identically on that branch —
  measured 2026-10-13, its λ-scan equalled the `μ⁴=0` control to 4 decimals).
  ⭐ **The `μ⁴=0` row IS the control with a known answer: it must reproduce BREAK0's `dim 5`.**
- **G2 THE SYMMETRY GROUP, MEASURED NOT ASSUMED.** For each candidate transformation, `max|ΔV|` over
  random `Ψ`. **PASS = conjugation + overall phase INVARIANT to `≲1e-14`; left-only, right-only, and
  non-diagonal `U_L ≠ U_R` BROKEN by `O(1)`.** ⇒ `dim G = 4`.
- **G3 IS THE VACUUM MANIFOLD A SINGLE `G`-ORBIT?** Minimise from many independent starts; for each
  pair, optimise `(α, U)` to minimise `‖e^{iα}UΨ₁U† − Ψ₂‖`. **PASS = every minimum is `G`-related to
  every other to `≲1e-5`.** ⚠ **If this FAILS the orbit identification collapses and `π₃` cannot be
  read off a homogeneous space — report the failure, do NOT patch.**
- **G4 STABILISER + ORBIT DIMENSION, independently of G1.** Rank of the Lie-algebra action
  `{[T_i, Ψ₀] , iΨ₀}` at the vacuum. **PASS = rank equals G1's zero-mode count** (two independent
  routes to the same dimension; disagreement means one of them is wrong).
- **G5 IS `det Ψ = 0` REALLY EXCLUDED, OVER THE WHOLE MANIFOLD?** `|det Ψ|` sampled across the orbit,
  not just at the representative. **PASS = bounded away from 0.** ⚠ Conjugation preserves `det` and the
  phase scales it, so this is close to analytic — it is here to catch an unexpected orbit component.
- **G6 ⚠ THE CONSEQUENCE FOR Q147B.** `(B,L) = (0,1)` required **two independently adjustable
  integers.** If `π₃ = ℤ`, state plainly that **the lepton signature is NOT available on A3R's
  manifold.** ⚠⚠ **No softening: if the second integer is gone, Q147B's `(0,1)` result does not
  survive the swap Vic applied.**

## Branches — fixed before running

- **(a)** G1 → 3, G2–G5 confirm `S² × S¹` ⇒ **`π₃ = ℤ`. ONE INTEGER. Q146's `ℤ⊕ℤ` does NOT survive and
  Q147B's lepton signature FAILS on the new vacuum.** ⇒ report as **a measured LOSS caused by applying
  A3R**, and hand Vic the fork: keep A3R and lose the signature, or revisit the swap.
- **(b)** G1 → 5 and the manifold still contains `det Ψ = 0` ⇒ **I was wrong about the lift's
  consequence; `ℤ⊕ℤ` survives.** ⇒ Q14.16 answered YES, the papers unblock.
- **(c)** G1 → some other count (e.g. 4) ⇒ the manifold is **neither** BREAK0's nor my predicted orbit
  ⇒ **report the dimension and STOP;** `π₃` of an unidentified 4-manifold is not something to guess.
- **(d)** G3 FAILS (several inequivalent minima) ⇒ the vacuum manifold is **not** a single orbit ⇒
  **`π₃` is not readable this way. Report and stop.**
- ⚠ **(e)** G1 and G4 DISAGREE ⇒ one of the two dimension routes is broken ⇒ **debug before reporting
  any topology.** (This is the Q13.8 failure mode: a rank/tolerance artefact posing as a dimension.)
