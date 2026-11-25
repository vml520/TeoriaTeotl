# D2 — Settling and moving: one law? *(route 1: the moving stencil's two regimes)*

> **BANNER (2026-11-23, added after the run; the registration below is unchanged):**
> - **Run: FAIL, as registered, at G4.** Results by gate:
>   - G1 passes.
>   - G3: the Gaussian's norm stays at 0.999999989 under the stencil, against 0.894 under heat flow.
>   - G4: the growing branch dominates generic data at exactly E. The forward-decaying solution grows
>     backward at E, so it is bounded both ways only if it is zero: excluded, not settled.
>   - G5: no Study II result needs long-wavelength settling.
> - **G2 failed in double precision**, because rounding re-excites the growing branch. At 60 digits
>   (`d2_g2_precision_check.py`) all three signatures hold to ~10⁻⁴⁷ over the five registered ticks, and
>   are lost over 40. So the settling branch is **unstable**: it persists only if it is chosen again at every
>   tick.
> - **By-product:** under the two-sided present the one law admits no wavelength shorter than πℓ₀. That is
>   a minimum length (D6), shown for the linear stencil.
> - Outputs: [`../code/d2_one_law_out.txt`](../code/d2_one_law_out.txt) and
>   [`../code/d2_g2_precision_check_out.txt`](../code/d2_g2_precision_check_out.txt).

*Registered 22 November 2026, before any run. **Not yet run.** Study II, derivation D2 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna.*

## The question

The field follows two principles:
- **Settling:** the coherence functional ∫|∇θ|² d³x. It is first order, it behaves like heat spreading
  out, and it loses information. The recorded figure is from `tftq1_derive_q.py`: under heat flow
  (D = ħ/2m, t = 1) a Gaussian of width 2ℓ₀ keeps a norm of 0.894 of its starting 1.000.
- **Moving:** the Lorentzian action on the three-point stencil.

S1 refuted bridge P2, which would have made settling the one law. The surviving bridge, P2′, reads one
stencil two ways. D2 asks whether one law is enough.

## Route 1, and what it claims

The moving law's own stencil treats a mode with spatial symbol X = c²k² + M² in two ways. Units are
τ₀ = c = ℓ₀ = 1, and the edge is at X = 4 (k = 2 for a massless mode). Each mode's per-tick factor z solves
z + 1/z = 2 − X.

- **Below the edge** (X ≤ 4), |z| = 1 and the mode turns at ω = 2 arcsin(√X/2). This is moving.
- **Beyond the edge** (X > 4), z = −e^{±E}, with cosh E = X/2 − 1. The mode is pinned at the ceiling, half
  a turn per tick, and its amplitude decays or grows by e^{E} each tick.

**The claim under test:** settling is the beyond-edge regime on its decaying branch. Settling is then not a
second principle; it is what the one law does to structure finer than the tick allows.

**Not covered:** interactions. The potential couples modes, so only the linear stencil is tested here.

## Gates (fixed before the run)

Script: `d2_one_law.py`. Space is continuous, represented by a periodic grid with dx ≪ ℓ₀.

**G1 — control with a known answer (a check).** Evolve single modes directly with the stencil and measure
the per-tick factor. It must match within 10⁻¹².
- Below the edge: |z| = 1 and ω = 2 arcsin(k/2), giving 0.505361, 1.047198, 1.696124 and 2.506472 at
  k = 0.5, 1, 1.5 and 1.9.
- Beyond the edge: phase π and |z| = e^{±E}, with E = 1.386294, 1.924847 and 2.633916 at k = 2.5, 3 and 4.

**G2 — settling's three signatures beyond the edge, on the decaying branch.** Take a field with structure
on both sides of the edge, with the decaying branch chosen for every beyond-edge mode. All three must hold:
- **(a) Smoothing:** the decay rate rises monotonically with k beyond the edge.
- **(b) Information loss:** two fields that differ only beyond the edge become indistinguishable. Their
  difference must fall as Σ e^{−2E_k n}|δ_k|².
- **(c) Norm:** the beyond-edge part's norm falls, while the below-edge part's norm is conserved to 10⁻¹².

**G3 — the recorded long-wavelength settling.** Evolve tftq1's state, the Gaussian of width 2ℓ₀, under
the stencil.
- **Registered prediction:** its norm is conserved to within the beyond-edge fraction of its spectrum,
  1.5 × 10⁻⁸, for any duration, against heat flow's 0.894.
- **So route 1 does not reproduce the long-wavelength settling.**

**G4 — what chooses the branch.** From generic initial data the growing branch dominates beyond the edge,
at rate E per tick (measured). Two selections are possible, and the registered predictions are:
- **Forward-bounded** (bounded toward the future only): the decaying branch, which is settling. But this
  puts in an arrow by hand, and the turning has none (D10, `q1708_illusion.py`).
- **Two-sided bounded** (D1's present, weighted from both sides of the count): only the zero solution.
  Structure beyond the edge is **excluded**, not settled. That is a minimum length, ℓ₀ ≈ 2/k_edge, coming
  out of the one law (D6).

**G5 — the audit.** List every Study II result that uses the settling principle at wavelengths above ℓ₀.
The registrant's expectation is none: the tftq1 figure only shows that settling alone does not conserve
probability, and D1's jitter uses the settling *reading* of the stencil, not heat flow.

## Verdict rule

- **PASS** requires all of the following:
  - G1 holds;
  - G2 (a), (b) and (c) hold;
  - either G3 reproduces 0.894 to within 1%, or G5 finds no Study II result that needs long-wavelength
    settling;
  - and G4 finds a branch selection that does not insert an arrow.
- **FAIL** otherwise. The failure is recorded in D2, and a different path is taken, with no sub-questions.
- **Registered expectation: FAIL at G4.** Under the framework's own two-sided present, structure beyond
  the edge is excluded rather than settled. The route would then be sharp in two ways:
  - the one law alone has no settling;
  - it yields the minimum length.

  If that happens, the next path for D2 is chosen at that point. One candidate on record is the jitter's
  own relaxation from D1: a jittering clock spreads like heat, with rates ε l²/2I.
- **Any change to the framework is V. Luna's decision.** That includes dropping the long-wavelength
  settling principle.
