# PREREGISTRATION — Q16.1 + Q16.2: absent boosts, deformed boosts, and a regular lattice
**Date 2026-10-13. Vic:** *"run Q16.1 + Q16.2 together."*

## The apparent conflict, and why I think it dissolves
**Q13.6** found boosts **ABSENT** from `G_TFT = SO(3) ⋉ (ℝ³ × τ₀ℤ)` — they move lattice times off the
lattice. **The QCA/quantum-walk literature** finds, for Weyl/Dirac dynamics on a discrete lattice, a
**DEFORMED** (nonlinear) realisation of the Lorentz group with the lattice scale invariant.
⚠ **I think both are right about different objects, and the test can decide:** the QCA boost acts on
**momentum-space labels**, not on the lattice. So the question is whether **TFT's DISPERSION** admits a
deformed boost even though **TFT's BASE** admits none.

**Stated before running — the construction I expect to work.** TFT's dispersion is
`(4/τ₀²)sin²(ωτ₀/2) = c²k² + M²`. Define
> **`P₀ ≡ (2/τ₀) sin(ωτ₀/2)`**
and the relation becomes **`P₀² − c²k² = M²` exactly** — ordinary Minkowski form. A deformed boost is
then the ordinary boost conjugated by that map: `(ω,k) → (P₀,k) → Λ(η) → (P₀',k') → (ω',k')` with
`ω' = (2/τ₀) arcsin(τ₀P₀'/2)`.
⚠ **And the catch I expect to be decisive: `|P₀| ≤ 2/τ₀`** because `|sin| ≤ 1`. A boost can push `P₀'`
outside that range, where `arcsin` is undefined. **⇒ the deformed boost should exist but be only
PARTIALLY DEFINED — a bounded rapidity domain, hence NOT a group.**

## Gates — pre-committed

**G1 — does the linearising map hold exactly?** Verify `P₀² − c²k² = M²` to machine precision over a
grid of `(ω, k)` on the dispersion. ⚠ **DERIVED-NOT-SURPRISING: this is algebra. A CODE CHECK.**

**G2 — does the deformed boost preserve the dispersion, and reduce to Lorentz as `τ₀ → 0`?**
PASS if the boosted state satisfies the dispersion to `< 1e-12`, and the deviation from an ordinary
boost scales as `O(τ₀²)` with a measured exponent `2.00 ± 0.05`.

**G3 — ⭐ THE LIVE GATE: IS THE RAPIDITY DOMAIN BOUNDED, AND BY HOW MUCH?**
For a state at rest, `P₀ = M` and `P₀' = M cosh η`, so the domain should end at
`cosh η_max = 2/(Mτ₀)`. Measure `η_max` numerically and against that formula; report it for
**(i) TFT's own mass `μ = 2π`** and **(ii) an electron.**
- **"BOUNDED"** ⇒ a partially-defined action, **not a group** ⇒ Q13.6 and the QCA result are
  *both* right, about different objects.
- **"UNBOUNDED"** ⇒ TFT has a genuine deformed Lorentz group and Q13.6 understated it.
⚠ **THIRD OUTCOME ENUMERATED: if `M > 2/τ₀` the state has NO real `ω` at all** — not a bounded domain
but an empty one. **Report separately; do not fold into either branch.**

**G4 — does it compose where defined?** Two deformed boosts should equal one, since conjugation
preserves composition. PASS if `B(η₂)∘B(η₁) = B(η₁+η₂)` to `< 1e-12` inside the domain. ⇒ with G3 that
makes it a **groupoid**, not a group.

**G5 — Q16.2's half: does any of this act on the BASE?** Re-verify Q13.6's finding independently: a
boost maps a lattice tick off `τ₀ℤ`. PASS if off-lattice at every rapidity tested.
⇒ **If G2 passes and G5 confirms, TFT's Lorentz invariance is a symmetry of the DISPERSION ONLY, with
no action on spacetime** — which is *not* what the causal-set argument targets.

**G6 — ⭐⭐ THE PRICE: DOES TFT INHERIT THE SOCCER-BALL PROBLEM?**
Lattice energy conservation is additive in **`ω`** (the Noether charge of discrete time translation),
while the boost is linear in **`P₀`**. Those are different variables, so additivity and boost-linearity
cannot both hold. Measure: boost the sum of two states vs sum the boosted states.
- PASS "INHERITED" if the discrepancy is nonzero and grows with `τ₀` and with the number of
  constituents. ⇒ **a derived cost, and DSR's central open problem, which the corpus has never engaged
  (0 files on "soccer-ball").**
- If the discrepancy vanishes, TFT escapes it and that is a genuine advantage — report as such.

**G7 — VERDICT.** Q16.1: are "absent" and "deformed" compatible? Q16.2: does the causal-set objection
reach TFT?
⚠ **HAZARD.** **Could go either way:** G3's bound (and the third outcome), G6's additivity. **Could
NOT:** G1 (algebra), G4 (conjugation preserves composition), G5 (Q13.6 re-run). ⚠ **I have written the
expected answer above, so the risk is CONFIRMATION — the guard is that G3 and G6 are quantitative with
absolute scales, and the third outcome is enumerated.**
