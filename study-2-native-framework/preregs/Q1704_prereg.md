# Q17.4 — CAN THE FULLING–DAVIES–UNRUH EFFECT HELP DEVELOP TFT? (pre-registration)

**Date:** 2026-10-29. **Status:** no gate run. INTERNAL. **Vic:** *"run Q17.4"*.
Predictions committed before any number. Merges with the `Q17.5` arrow question.

## The obstacle registered at §17, now to be tested rather than asserted
**FDU is defined by the BOOST Killing vector** (Rindler wedge / Bisognano–Wichmann), and
**`G_TFT = SO(3) ⋉ (ℝ³ × τ₀ℤ)` has NO BOOSTS** — Q16.1 measured `G_TFT` with **2** invariants against
Poincaré's **1**, i.e. `ω` and `|k|` are separately invariant with nothing to mix them.
⇒ **the first question is FORMULABILITY, not usefulness.**

## What TFT does have, and the route
The dispersion `(4/τ₀²)sin²(ωτ₀/2) = c²k² + M²` is **exactly linearised** by
`P₀ ≡ (2/τ₀)sin(ωτ₀/2)`, giving `P₀² − c²k² = M²`. ⇒ a **DEFORMED boost** acting linearly on
`(P₀, k)` preserves the mass shell, so it maps free solutions to free solutions **even though it is
not in `G_TFT`.**
⚠⚠ **But `|P₀| ≤ 2/τ₀` by construction (`|sin| ≤ 1`), so the deformed boost CANNOT be global** — a
large rapidity takes a mode out of the image of the map. **That bound is where I expect the whole
question to turn.**

## Gates — committed now

- **G1 THE DEFORMED BOOST'S RANGE.** For a massless mode at energy `Ẽ = ħP₀`, a rapidity `η` sends
  `Ẽ → Ẽe^η`. Require `Ẽ ≤ 2ħ/τ₀`. **PREDICTED: `η_max(Ẽ) = ln[(2ħ/τ₀)/Ẽ]`, finite for every mode**
  ⇒ **no global boost, hence no Rindler wedge, hence FDU is NOT exactly formulable.**
  ⭐ Cross-check: `2ħ/τ₀ = E₀/π` and the massless cutoff should be `|k| = 2/ℓ₀` — **which the corpus
  already measured independently (GAP0: "spectrum TERMINATES at k = 2/ℓ₀").** PREDICT agreement.
- **G2 THE SCALE OF THE MODIFICATION.** `T_U = ħa/(2πck_B)`. Compute the `T` and `a` at which the
  thermal spectrum reaches the Brillouin edge. **PREDICTED: Planck scale** ⇒ **NOT a distinctive
  prediction, since every theory with a Planck cutoff says the same.** ⚠ If it lands anywhere else,
  that is a real result and must be reported as one.
- **G3 ⭐ THE KMS ROUTE *WITHOUT* BOOSTS — THE ONE THING THAT COULD BE NATIVE.** A KMS/thermal state
  has period `β = ħ/(k_BT)` in imaginary time. **On a time lattice of spacing `τ₀`, `β` can only be an
  INTEGER multiple of `τ₀`.**
  > ## **PREDICTED: TEMPERATURE IS QUANTISED — `T_n = ħ/(k_B n τ₀)`, `n ∈ ℕ`.**
  Compute `T_1`, and the relative spacing `1/n` at 300 K. **PREDICTED: `T_1` ~ Planck temperature;
  `n ~ 10^29` at room temperature ⇒ spacing `~10^-29`, unobservable.**
- **G4 ⚠⚠ THE HONESTY GATE — IS G3 AN IDENTITY?** `T_n = ħ/(k_B n τ₀)` contains only `ħ`, `k_B`, `τ₀`
  — and `τ₀` is **the only scale**. ⇒ **its VALUE could not have come out otherwise (`SIG0`).**
  **The question is whether the QUANTISATION (the discreteness of the set `{T_n}`) is a separate,
  non-trivial structural claim, or whether it too is just "a lattice has a lattice spacing".**
  **I commit to answering this against myself if it is the latter.**
- **G5 DETECTOR RESPONSE WITHOUT A BOOST.** A DeWitt detector needs only the two-point function along
  a worldline, not a boost symmetry. On `τ₀ℤ` the worldline is a discrete sequence. Build the response
  for a uniformly accelerated discrete worldline and test whether it is **thermal (exponential,
  detailed-balance ratio `e^{-ΔE/k_BT_U}`)** or modified. **No prediction committed** — this is the
  one route that might survive the absence of boosts, and I do not know the answer.

## Branches — fixed before running

- **(a)** G1 confirms no global boost, G2 puts the modification at the Planck scale, G5 shows the
  detector response is still thermal to leading order ⇒ **FDU is formulable only APPROXIMATELY and
  TFT adds nothing distinctive** ⇒ answer Vic's question **NO**, and say so plainly.
- **(b)** G3 survives G4 as a genuine structural claim ⇒ **"discrete time ⇒ quantised temperature" is a
  native TFT consequence** worth recording even though unobservable. ⚠ **Record as STRUCTURE, never as
  a prediction**, per `MATCH0`.
- **(c)** G5's response is NOT thermal ⇒ **a real deviation from FDU**; report the measured
  detailed-balance ratio and stop — that would be a native result and must not be over-read.
- ⚠ **(d)** G1 disagrees with GAP0's independently measured `k = 2/ℓ₀` cutoff ⇒ **my linearising map or
  the corpus's number is wrong**; resolve before reading anything else.
