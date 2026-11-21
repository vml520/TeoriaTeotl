# A3R — REPLACING A3 (pre-registration)

**Date:** 2026-10-13. **Status:** no gate run. INTERNAL.
**Authorisation:** Vic, *"Lets replace A3 and regrade UNC0."* ⇒ this lifts the standing constraint that
A3's replacement was **his alone** (recorded at Q14.14). Predictions committed before any number.

## What A3 is, and what it has to do

`A3` = the potential truncated to the **lowest harmonic**, `V₃ = μ⁴(2 − Re Tr U)` with `U` the unitary
polar factor of `Ψ = H U`. **A CHOICE, not a theorem** (AXIOMS' own label).

`V_amp` is a function of `T = Tr(ΨΨ†)` and `D = det(ΨΨ†)` only — i.e. of the **singular values alone**,
hence **blind to `U`**. So A3's whole job is to pick the `U` direction. It does, and that collapse *is*
STRUCT1's confinement chain. **Any replacement must still select `U`, or confinement goes with it.**

**A3's four measured costs:** (1) leaks `Q_N`, `dQ_N/dt = −∫μ⁴ sin θ`, computed **−21587.9** ·
(2) gaps the literal S¹ direction at `mass² = μ⁴/h*²` (GAP0B, ratio 1.0000) · (3) **undefinable at
`det H = 0`** — the `np.linalg.inv` in its coded form raises *Singular matrix*, observed in FEQ1's G4 ·
(4) sole obstruction to protected massless phase modes (TRAD0: removing it delivers exactly 4).
Plus it destroyed **A1's own mass mechanism** (CYCL0) and **every stable `B = 0` object** (STR0).

## The candidate — A3R

> ## `V₃ᴿ = μ⁴ Tr(Ψ_⊥† Ψ_⊥)`,  `Ψ_⊥ ≡ Ψ − ½(Tr Ψ)𝟙`  ⟺  `μ⁴(Tr(Ψ†Ψ) − ½|Tr Ψ|²)`

**A mass term for the traceless part of `Ψ`.** Three properties are *analytic*, which is why this
candidate and not another:

1. **Quadratic polynomial in `Ψ, Ψ†`** ⇒ defined and smooth **everywhere**, `det Ψ = 0` included.
   No polar decomposition, no inverse, no square root. Addresses cost (3) by construction.
2. **Exactly invariant under `Ψ → e^{iα}Ψ`** (equal powers of `Ψ` and `Ψ†`) ⇒ it cannot source the
   conjugation-`U(1)` Noether current. Addresses cost (1) by construction.
3. **`V₃ᴿ ≥ 0` with equality iff `Ψ = c𝟙`, `c ∈ ℂ`** — Cauchy–Schwarz on `|Tr Ψ| = |⟨𝟙, Ψ⟩| ≤ ‖𝟙‖·‖Ψ‖`,
   equality iff `Ψ ∥ 𝟙`. So it **does select `U = 𝟙`** — confinement survives — and leaves the overall
   phase `c/|c|` **exactly flat**, addressing costs (2) and (4).

⚠ **Properties 1–3 are why it was chosen; they are NOT the result.** They make A3R *admissible*. The
question the gates decide is what it **costs**, and I can already name where the bill should land:

⚠⚠ **A3R's zero set `Ψ = c𝟙` forces `h₁ = h₂`, which A3's did not** (A3 fixes `U` and leaves `H`
free). **BREAK0's vacuum is `diag(0, h*)` — not proportional to `𝟙` — so A3R penalises it directly.**
If A3R forces the symmetric branch, it takes `π₃(M) = ℤ⊕ℤ` and **Q147B's lepton signature** with it.
**This is the hazard-clause case: the gate that resolves the live question is G6, so G6 gets the most
scepticism, whichever way it points.**

## ⚠⚠ AMENDMENT, BEFORE ANY GATE RAN — A CONFOUND IN MY OWN CANDIDATE

Hand-checking the identity direction *before* reading the run, I found what the three "by
construction" properties above conceal: **`V₃ᴿ`'s `U(1)`-invariant piece is `μ⁴Tr(Ψ†Ψ)`, which shifts
the mass term.** `m²_eff = m² + 2μ⁴`. At the published `m² = 1.0, μ⁴ = 0.30` that is a **60% shift**,
and it **collapses the vacuum to `Ψ = 0` outright for `λ ≥ 0.2`** — no symmetry breaking at all.
⇒ **"A3R at the published parameters" measures the `m²` shift, not A3R's selection of `U`.** The first
run was killed unread for exactly this reason.
**FIX: compensate, `m² → m² − 2μ⁴ = 0.4`, so the amplitude sector is pointwise identical to A3's.**
⚠ **This is a reparametrisation of an ALREADY-FREE constant, not a new posit and not tuning to a
result — but it must be stated, because it means A3R is not a drop-in: adopting it re-fixes `m²`.**
⇒ **Both versions are reported: raw (vacuum collapses) and compensated (the fair comparison).**

⚠ **Mode count, pre-committed:** A3R's flat direction is the global phase, **1 real dimension**, so
**1** protected massless mode — *not* TRAD0's 4 (which is A3 removed outright, nothing selecting `U`).
**If the measurement returns 4, that is evidence A3R is not selecting `U` at all** — i.e. a G1 failure
wearing a G3 success. ⚠ And one massless scalar re-exposes **CONS0's fifth-force problem**; A3R does
not escape it, it inherits it.

## Gates — committed now

- **G1 CONFINEMENT.** Zero set of `V₃ᴿ` is `{c𝟙}`; free minimisation lands `∝ 𝟙`; `Tr(Ψ_⊥†Ψ_⊥)/T < 1e-6`.
  **PASS** also requires a **nonzero string tension** (a winding still costs energy ∝ length), since
  that is what A3's collapse actually bought.
- **G2 `Q_N` EXACT.** `|dQ_N/dt|` with A3R vs **−21587.9** with A3, same configuration.
  **PASS = machine precision**, i.e. `|ΔQ_N|/scale < 1e-10`. Anything merely *smaller* is a FAIL —
  property 2 predicts exact, so "small" means an error somewhere.
- **G3 S¹ FLAT + MODE COUNT.** Hessian at the vacuum: eigenvalue along `i·Ψ₀` must be `0` to tolerance
  (A3 gave `μ⁴/h*²`). Count zero modes. **PASS = exactly 1** (see the pre-commitment above).
- **G4 DEFINABLE AT `det Ψ = 0`.** Evaluate `V` and `∂V/∂Ψ†` at `Ψ = diag(0, h)`. **PASS = finite,
  with A3's coded form raising on the same input** — the contrast is the measurement.
- **G5 A1's MASS MECHANISM (CYCL0).** Is a free cycle in the flat direction a solution, and does its
  energy track the rate? Drive `Ψ = h e^{iωt}𝟙` and test (i) it solves the EOM, (ii) `E ∝ ω²` for a
  rotor / the gap tracks `ω`. **PASS = A1's cycle is restored**, which A3 had killed.
- **G6 ⚠ BREAK0's FATE — THE PRICE.** Scan `λ`: with A3R on, does `diag(0, h*)` still win anywhere?
  **This gate has no preferred outcome and is reported whichever way it falls.**

## Branches — fixed before running

- **(a)** G1–G5 PASS **and** G6 shows BREAK0 survives ⇒ **A3R is a strict improvement**; A3 replaced,
  all four costs paid off, no sector lost. *(I do not expect this — see the ⚠⚠ above.)*
- **(b)** G1–G5 PASS **but** G6 shows BREAK0 is destroyed ⇒ **A3R is a TRADE, not a win**: confinement
  + exact `Q_N` + a flat S¹ + A1's cycle, **paid for with `π₃(M) = ℤ⊕ℤ` and Q147B's lepton signature.**
  ⇒ Report as a **fork for Vic**, with both columns priced. **Do not call this "A3 replaced."**
- **(c)** any of G1–G5 FAILS ⇒ **A3R refuted, A3 stands.** Report the failing gate and stop; do not
  patch the candidate into a passing one inside this study.
- ⚠ **(e)** ADDED WITH THE AMENDMENT: A3R's penalty on `diag(0,h*)` is only `μ⁴h²/2`. If that is too
  weak to beat the amplitude sector's preference at large `λ`, **BREAK0 survives and the ⚠⚠ prediction
  above is simply WRONG** — report it as wrong, do not reframe it as a pass.
  ⚠ Note that A3 does not select `U` on that branch either: it is **undefined** there (`det H = 0`), so
  the honest comparison of the two selectors is on the **symmetric branch**, where both are defined.
- **(d)** G1 passes the zero-set test but the **string tension vanishes** ⇒ A3R selects `U` without
  confining ⇒ **TRAD0's "protected phase modes XOR confinement" is REFINED, not broken**, and A3R is
  on TRAD0's phase-mode side. Report separately.
