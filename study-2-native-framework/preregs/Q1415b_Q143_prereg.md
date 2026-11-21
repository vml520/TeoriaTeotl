# PREREGISTRATION — Q14.15(b) + Q14.3 together: does RP replace A6(iii), and does it constrain `E₄`?
**Date:** 2026-10-12. **Vic:** *"Let's run Q14.15(b) and Q14.3 together."*

## Why they are one question
**Q14.3/G2 (already established):** `t → it` needs `t` CONTINUOUS and `t ∈ τ₀ℤ` admits no such
operation. The lattice replacement is the **transfer matrix**: if `T` is reflection positive then
`H = −ln(T)/τ₀` is self-adjoint and `e^{−iHt}` **follows**. ⇒ A6(iii)'s Wick rotation stops being a
bridge that must be posited and becomes a **checkable condition**.
**Q14.15(a) (delivered):** RP has teeth — the 4th-order time stencil violates it at TFT's own mass
(`μ² = (2π)² = 39.4784`: complex pole pair `z = 0.01587 ± 0.04166i`), the 3-point stencil satisfies it.
**Q14.15(b) (open):** RP on the **actual interacting `M₂(ℂ)` action**, not a free-field toy.
⭐ **The record's own sharp lead: `E₄` is a four-derivative term, the same class that produced the
ghost. If RP discriminates among its candidates, RP CONSTRAINS `E₄` and Q14.10 stops being free.**

## Gates — pre-committed

**G1 — THE OS CHAIN, VERIFIED NOT ASSERTED.** Build the Gaussian transfer matrix for the 3-point
Euclidean time stencil at several `k`. PASS if (i) `T` is symmetric and **all** eigenvalues `> 0`, and
(ii) `−ln(λ_1/λ_0)/τ₀` reproduces the known lattice dispersion `E(k) = (2/τ₀)arcsinh(τ₀√(k²+M²)/2)` to
`< 1e-8`. ⇒ **PASS means the chain `RP ⇒ H self-adjoint ⇒ unitary` is real on TFT's own lattice, not
borrowed.**

**G2 — ⭐ THE LIVE GATE: WHICH FOUR-DERIVATIVE STRUCTURES DOES RP ADMIT?**
Write the inverse propagator with `s ≡ 4sinh²(Eτ₀/2)/τ₀² ≥ 0`:
`D = −s + k² + M² + κ_s k⁴ − κ_m k² s + κ_t s²`
covering the three ways a four-derivative term can distribute its derivatives:
| structure | term | time-coupling range |
|---|---|---|
| purely **spatial** `(∂_i)⁴` | `κ_s k⁴` | **nearest-neighbour** (unchanged) |
| **mixed** `(∂_t)²(∂_i)²` | `−κ_m k² s` | **nearest-neighbour** |
| pure **time** `(∂_t)⁴` | `κ_t s²` | **NEXT-nearest** |
For each, find the poles in `z = e^{−Eτ₀}` inside the unit disc and their residues. **RP requires every
pole REAL, inside the disc, with POSITIVE residue** (a positive Källén–Lehmann weight).
- Pre-committed expectations: **`κ_t ≠ 0` ⇒ two poles ⇒ ghost or complex pair ⇒ EXCLUDED** (the same
  mechanism as (a)'s stencil). **`κ_s > 0` ⇒ one pole, admitted.** **`κ_m` ⇒ one pole but admitted only
  on a RANGE — report the BOUND**, scanning `k` up to TFT's own cutoff `k_max = 2/ℓ₀`.
- ⭐ **If a bound on `κ_m` (or `κ_s`) exists, that is RP CONSTRAINING `E₄` — and `E₄`'s coefficient is
  exactly the free number Q13.10 step 2 found absorbing the generations answer.**
- ⚠ **THIRD OUTCOME ENUMERATED: if RP admits all three structures with no bound, it does NOT constrain
  `E₄`, and the "sharp lead" is dead. Report that plainly.**

**G3 — Q14.15(b) PROPER: RP ON THE *ACTUAL* `M₂(ℂ)` ACTION, POTENTIAL INCLUDED.**
Claim to test: **any term depending on fields at a SINGLE time slice — the whole potential, A3's cosine
included — enters `S_0` as a positive diagonal factor and CANNOT break RP.** *(This is what Q143's
failed attempt was groping at: "a one-sided potential splitting is a similarity transform of an RP
kernel.")*
Test STRUCTURALLY on the real action: build a time chain of `M₂(ℂ)` fields with the **full** potential
(A5 + A3 + BREAK0 cross-term), compute `∂²S/∂Ψ_m∂Ψ_n`, and measure the **time-coupling bandwidth**.
- PASS if the band is **tridiagonal** (nearest-neighbour only) for every potential term, and the
  off-diagonal time coupling comes **solely** from the kinetic stencil.
- ⇒ **PASS means RP for the interacting action reduces to a condition on the TIME-DERIVATIVE structure
  ALONE, which is what G2 settles.**

**G4 — VERDICT ON A6(iii).**
- If G1 and G3 pass and G2 admits TFT's actual `E₄`: **real-time unitarity is DERIVED on the lattice ⇒
  A6(iii) is NO LONGER A POSIT**, and A6 drops from three posits to two.
- ⛔⛔ **SCOPE, FIXED IN ADVANCE SO IT CANNOT BE OVERSOLD: this would eliminate the Wick rotation's
  BRIDGE role ONLY. It does NOT derive A6(ii) (the Lorentzian action) from A6(i) (coherence
  pressure/heat equation). A6's (i)-vs-(ii) DYNAMICAL relation is untouched, and TFTQ1's measured
  `‖ψ‖²: 1.000 → 0.894` is a statement about (i), a different object.**

⚠ **HAZARD CLAUSE.** **Could go either way:** G2's bound (the whole point), G3's bandwidth. **Could
NOT:** G1 (standard OS on a Gaussian chain — a CODE CHECK), and the `κ_t` exclusion (it is (a)'s
mechanism re-run on a new label). ⚠ **(a)'s verdict reversed THREE times and what caught the last
reversal was a number looking too tidy — two residues identical to six digits. Watch for that here:
report residues to full precision and flag any suspicious equality.**
