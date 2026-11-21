> **BANNER (2026-11-21, added on publication; the record below is unchanged):** The 2026-10-10 'sanctioned wording' quoted here is superseded: the polarisation structure of light is now described as not yet derived in TFT.

> ⚠ **IMPORTED CONSTRUCT, LABELLED — `check_native.py` / `NATV0`, 2026-11-04.** This file names a
> **borrowed construct** (the Skyrme/Faddeev term, or Derrick's scaling identity) as a piece of
> machinery, **NOT as TFT's persistence criterion** — which is `Q1411`: topology + MINIMUM LENGTH.
> ⇒ **no stability verdict here depends on the imported criterion; the label is for traceability.**

# Q14.21 — IS THE RESTORED TRANSITION SUPERCONDUCTIVITY, OR ONLY SUPERFLUIDITY? (pre-registration)

**Date:** 2026-10-24. **Status:** no gate run. INTERNAL. **Vic:** *"Run Q14.21"*.
Predictions committed before any number.

## ⚠⚠ HAZARD: THIS DECIDES WHETHER Q14.19's REGRADE IS A GAIN
Q14.19 restored an **XY-class ordering transition**. Superconductivity needs more: a **charged**
condensate that **screens** — the Meissner effect, i.e. the gauge field acquiring a mass by eating the
Goldstone. Both answers are consequential, so every gate carries a control with a known answer.

⛔ **VOCABULARY GUARD — a registered retired phrase.** *"TFT HAS NO EM AT ALL"* was **retired
2026-10-10 on Vic's ruling** as OVERSTATED. The sanctioned wording is **"TFT has EM's ENERGY structure
and not its POLARISATION structure."** ⇒ **nothing below may be written as "TFT has no EM."** The claim
under test is far narrower: **whether the CONDENSATE PHASE is minimally coupled to the composite
connection.**

## The structure the question actually turns on
Q14.16 measured A3R's vacuum manifold as `Ψ = e^{iα}(c₀𝟙 + c₃ n̂·σ⃗)`, i.e. **`S¹ × S²`**, with
`c₀ = 0.786192`, `c₃ = 0.588838`. ⭐ **And `HELI0` already fixed what the `S²` is: `F = ½sin(a)da∧db`
is the `S²` AREA FORM.** ⇒ **the two factors of A3R's vacuum manifold are the condensate phase (`S¹`)
and the home of the EM field strength (`S²`).** The question is whether they talk to each other.

**Q14.19 already measured that `E₂`'s cross term vanishes identically** —
`Tr(∂Ψ†∂Ψ) = 2(c₀²+c₃²)(∂α)² + 2c₃²(∂n̂)²`, verified to `7.105e-15`, because `n̂·∂n̂ = 0`.
⚠⚠ **BUT `E₂` IS NOT THE WHOLE ACTION, AND THIS IS THE TRAP I AM WALKING INTO DELIBERATELY: `E₄`
(SKY0's Skyrme term) contains `[∂_iΨ, ∂_jΨ]`, and `[M, T_j] = 2i c₃ (n̂ × ∂_j n̂)·σ⃗ ≠ 0`. So `E₄`
MANIFESTLY generates `∂α`–`∂n̂` cross terms that `E₂` does not.** A claim of "no coupling" that rests
only on `E₂` would be **wrong**, and the gate must test the full `E₂ + E₄`.

## The analytic expectation, derived before running
Writing `a_i = ∂_iα`, `M = c₀𝟙 + c₃n̂·σ⃗`, `T_i = ∂_in̂·σ⃗`:
`[∂_iΨ, ∂_jΨ] = e^{2iα}( i c₃(a_i[M,T_j] − a_j[M,T_i]) + c₃²[T_i,T_j] )`.
`|·|²` then has three pieces: `O(a²)(∂n̂)²` · `O(a⁰)(∂n̂)⁴` · and the **cross** piece,
`2Re Tr( (i c₃(a_i[M,T_j] − a_j[M,T_i]))† · c₃²[T_i,T_j] )`.
Since `[M,T_j]† = −[M,T_j]` and the Pauli traces contract real vectors to real numbers, that cross
piece is `2Re(i × real) = 0`.
> ## ⇒ **PREDICTED: the energy is EXACTLY EVEN in `∂α` — there is NO term LINEAR in the phase current, from `E₂` OR `E₄`.** No `A·j`, hence no Anderson–Higgs, hence **no photon mass and no Meissner effect.** What `E₄` *does* supply is `O((∂α)²(∂n̂)²)` — a **stiffness renormalisation by texture**, not screening.
> ## ⇒ **PREDICTED ANSWER: SUPERFLUID, NOT SUPERCONDUCTOR — and SUPR0's CONCLUSION SURVIVES FOR A THIRD REASON, neither of its two stated premises.**
⭐ **And the third reason is STRUCTURAL, not contingent on A3: `ABHM0` — a composite connection cannot
be given independent anything.** ⇒ **stronger than SUPR0's original footing, not weaker.**

## Gates — committed now

- **G1 PARITY IN `∂α` — THE DECIDER.** Compute `u(∂α, n̂) − u(−∂α, n̂)` for the **full `E₂ + E₄`** over
  random configurations on the vacuum manifold. **PREDICTED: 0 to machine precision ⇒ no linear
  coupling.** ⭐ **CONTROL WITH A KNOWN ANSWER: build an explicit Abelian-Higgs density
  `|(∂_μ − iqA_μ)φ|²` and run the SAME parity test — it MUST come out nonzero `O(1)`, or the test
  cannot detect a coupling that is there and G1 proves nothing.**
- **G2 WHICH PIECES ARE PRESENT AT ALL.** Decompose `u` by its order in `a`: fit
  `u(s·∂α) = u₀ + u₁s + u₂s² + …` by scanning `s`. **PREDICTED: `u₁ = 0` exactly, `u₂ ≠ 0`, and `u₂`
  carries BOTH the `E₂` stiffness `2(c₀²+c₃²)` and an `E₄` texture-dependent piece.** ⚠ **A nonzero
  `u₂` is NOT screening — say so explicitly.**
- **G3 THE DIRECT MEISSNER TEST.** Place an `n̂` texture carrying `∫F ≠ 0` inside vs outside a
  phase-winding region and compare energies. **PREDICTED: no preference for expulsion** beyond the
  `u₂` stiffness effect. **PASS (no Meissner) = the energy difference does not scale with `∫F` in the
  way an expulsion would.**
- **G4 ⚠ THE PRICE FOR `CHRG1`.** `CHRG1` identifies `Q_N` as the **electric** charge, and A3R restored
  its conservation (`Q14.20`). **If the condensate's `Q_N` has no coupling to `F`, then "electric
  charge" is a LABEL WITHOUT THE COUPLING THAT DEFINES IT.** ⚠⚠ **Report that plainly if it holds — it
  is a sharp negative for CHRG1's identification, and it must not be softened or omitted because it is
  inconvenient.** ⛔ **And it must NOT be written as "TFT has no EM" (retired phrase).**

## Branches — fixed before running

- **(a)** G1 → 0 and the control → nonzero ⇒ **no linear coupling ⇒ SUPERFLUID, not superconductor.**
  SUPR0's conclusion stands on **ABHM0**, a third and structural reason. ⇒ **Q14.19's regrade is NOT a
  gain in predictive content** — it removed two premises and HEL0's only counterexample while the
  conclusion survived. ⚠ **Report that net as a LOSS.**
- **(b)** G1 → nonzero ⇒ **there IS a linear coupling and my analytic argument is WRONG** ⇒ the
  Anderson–Higgs route is open, a photon mass is possible, and **superconductivity proper is back on
  the table.** ⇒ report the measured coupling and **stop** — the Meissner computation would then be a
  separate study, not something to rush inside this one.
- **(c)** G1 → 0 but the CONTROL also → 0 ⇒ **the test is blind; it proves nothing.** Fix the control
  before reporting any conclusion. ⚠ This is the Q13.8/G2 failure mode (a test that cannot fail).
- ⚠ **(d)** G3 shows expulsion despite `u₁ = 0` ⇒ something is coupling that the order-counting missed
  ⇒ **report the discrepancy, do not average it away.**
