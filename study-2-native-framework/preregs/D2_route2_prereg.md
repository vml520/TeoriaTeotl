# D2 — Settling and moving: one law? *(route 2: one stencil, two readings)*

> **BANNER (2026-11-23, added after the run; the registration below is unchanged):**
> - **Run: REDUCED, as registered.**
> - G1: the settling rates match 2 asinh(k/2) to about 10⁻¹⁵, on both sides of the edge.
> - G2: finer structure settles faster everywhere. Information loss is measured at 0.9626 ± 0.0001 (k = 1)
>   and 2.3897 ± 0.0001 (k = 3) against E_w = 0.9624 and 2.3895.
> - G3: the identity holds to 10⁻¹⁶.
> - G4: beyond the edge the weight reading has a mode present (variance sampled from S alone 0.0924 ± 0.0001,
>   against 0.0925), and its 3D point fluctuation grows linearly with the cutoff. The moving reading gives 0.
>   So the readings disagree.
> - P3 ("only what turns is present") reconciles them. Its consistency was judged from the listed checks: the
>   script states it rather than computing it, so it is a logical check, not a measurement.
> - Under P3, D1's clock keeps only |l| ≲ √(3.5 I) (|l| ≤ 1 at I = 0.5), and the weight reading's 3D point
>   fluctuation becomes finite (0.042).
> - Output: [`../code/d2_two_readings_out.txt`](../code/d2_two_readings_out.txt).

*Registered 23 November 2026, before any run. **Not yet run.** Study II, derivation D2 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna. Route 1 failed:
the moving stencil has no settling of its own, and under a two-sided present it excludes structure finer
than πℓ₀ ([`D2_prereg.md`](D2_prereg.md), banner).*

## The route

The three-point stencil is one law, read two ways:

- **The weight reading**, the stencil's settling form. Over any stretch of ticks it weights histories by
  e^{−ΣS/ε}, and with D1's jitter (P1) it is a random process in the count. A mode settles at
  E_w = 2 asinh(√X/2).
- **The moving reading**, the stencil's Lorentzian form. A mode turns at ω = 2 arcsin(√X/2) below the edge.
  Beyond the edge, under a two-sided present, it is absent (D2 route 1).
- **The bridge P2′**, the one that survived S1, links them: sin(ω/2) = sinh(E_w/2).

**The claim under test:** settling is the weight reading, so settling and moving are one stencil read two
ways, with P2′ as the only link. If so, the published settling principle (heat flow, ∫|∇θ|² d³x) is not a
second law. It is replaced by the weight reading, whose rates go as |k| at long wavelengths rather than as
k². D2 route 1 found that no Study II result needs the k² form.

Units: τ₀ = c = ℓ₀ = ε = 1, massless modes, X = k², the edge at k = 2. Only the linear stencil is tested.

## Gates (fixed before the run)

Script: `d2_two_readings.py`.

**G1 — the weight reading's settling rates (a check).** The kernel of the settling form, mode by mode, must
give E_w = 2 asinh(k/2) to a relative error of 10⁻¹⁰. Predicted values:

| k | 0.5 | 1 | 1.9 | 2.5 | 3 | 4 |
|---|---|---|---|---|---|---|
| E_w | 0.494933 | 0.962424 | 1.691145 | 2.095186 | 2.389526 | 2.887271 |

**G2 — settling's signatures from the jitter, at every wavelength (a check).**
- **(a) Smoothing:** E_w rises monotonically with k on both sides of the edge.
- **(b) Information loss:** for one mode below the edge (k = 1) and one beyond (k = 3), simulate the forward
  jitter chain from two different starting states. The gap between their means must close as e^{−E_w n},
  with the measured rate within 3σ.

**G3 — the readings agree below the edge (an identity; it could not have come out otherwise).** For every
mode with k ≤ 2, applying P2′ to E_w must give the moving rate 2 arcsin(k/2), to 10⁻¹². The predicted
values are 0.505361, 1.047198 and 2.506472 at k = 0.5, 1 and 1.9.

**G4 — do the readings agree beyond the edge? (the deciding gate)**
- The weight reading by itself gives a mode beyond the edge a stationary variance v(k) = 1/(2k√(1 + k²/4)):
  0.124939, 0.092450 and 0.055902 at k = 2.5, 3 and 4. It is positive and finite.
- The moving reading gives zero (route 1, G4).
- In three dimensions, the weight reading's fluctuation at a point from these modes grows without bound as
  finer modes are included: 0.373, 4.92 and 50.5 at momentum cutoffs of 10, 100 and 1000. The moving reading's
  stays finite.
- **Registered prediction: the readings disagree beyond the edge.** Nothing in the weight reading removes
  those modes.
- The only reconciliation on the table is a further posit, **P3: only what turns is present.** A mode with
  no turning rate is absent from both readings. That matches the ontology (time is the count of a field's
  turning). It is checked for consistency with what is already established:
  - D1's results, restricted to modes that turn. On the clock, only |l| ≲ √(3.5 I) survive: |l| ≤ 1 at
    I = 0.5, and |l| ≤ 5 at I = 8.
  - S1 and S2, which use only modes far below the edge.

## Verdict rule

- **PASS, one law derived:** G1–G3 hold, and G4's readings agree with no new posit.
- **REDUCED:** G1–G3 hold, G4 disagrees, and P3 reconciles the readings without contradicting a D1, S1 or
  S2 result. D2 is then recorded as reduced to P2′ and P3, and the published heat-flow settling principle
  as replaced by the weight reading. That replacement is V. Luna's decision.
- **FAIL** otherwise. That includes the case where P3 contradicts an established result. It is recorded,
  and a different path is taken.
- **Registered expectation: REDUCED.**

## Label, so this cannot pass as a renaming

Route 2 uses no posit that is not already in play (P1 and P2′), except possibly P3. Whatever the verdict, the
record lists what is derived and what is posited. Settling's signatures (G2) and the agreement below the
edge (G3) are consequences of the stencil and P2′, not new evidence. The only result that could not have
come out otherwise is G4.
