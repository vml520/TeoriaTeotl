# D4 — Gravity's flow *(route 8: V. Luna's identity as a stated posit, and what it predicts)*

> **BANNER (2026-11-28, added after the run; the registration below is unchanged):**
> - **The harness.** It failed on the first run, where V1's perihelion integral gave NaN at the turning points.
>   That was fixed before any result was read, and the harness passed on rerun.
> - **The results.**
>   - **V1, compounding per direction, PASSES all four tests:** light bending 1.7505″, Cassini, Mercury 42.98″,
>     and the redshift.
>   - **V2, linear, FAILS Mercury** (50.14″).
>   - **V3, per volume, FAILS** light bending and Cassini (γ = ⅓).
>   - The textbook control passes.
> - **What this settles.** V1's pass is an identity of its form, so the test settles which reading of the
>   identity survives measurement: **compounding, per direction**. The strength is matched.
> - **Post hoc.** V1 has no horizon, and its photon ring casts a shadow **4.6% larger** than the textbook one
>   ([`../code/d4_posit_strong.py`](../code/d4_posit_strong.py)).
> - Output: [`../code/d4_posit_out.txt`](../code/d4_posit_out.txt).

*Registered 28 November 2026, before the script was written. Study II, D4 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("let's do option 2").*

## Why

Routes 1–6 found that the field as it stands does not produce V. Luna's single squeeze of the cell near a
concentration of turning. The clocks keep their rate. So, as D1 allowed for the quantum rules, D4's identity
is **stated as a posit, labelled ASSUMED**, and its consequences are tested against measurement. This does not
derive the posit: D4's derivation stays open.

## The posit (ASSUMED)

> **Near a concentration of turning, each cell is squeezed in space and stretched in time by one factor,
> separately in each direction.** The factor's profile is the turning's Newtonian potential, U = GE/(rc⁴)
> (= GM/(rc²)) for a concentration of total turning E = Mc². Its strength G is **matched**, not derived (it is
> D9's κ).

In the cell's terms:
- a clock's tick there is stretched by f, giving g₀₀ = −f²;
- each spatial direction is squeezed by 1/h, with h = 1/f, giving g_ij = h² δ_ij;
- so the cell keeps its spacetime extent, f · h = 1.

## The readings tested (all run, as V. Luna's rule requires)

"One factor" fixes the first order. The second order depends on how the squeeze composes:

| reading | f | h | expected |
|---|---|---|---|
| **V1 — compounding, per direction** | e^(−U) | e^(U) | each bit of nearby turning squeezes by the same fraction |
| **V2 — linear, per direction** | 1 − U | 1/(1 − U) | the simplest form of "one factor" |
| **V3 — per volume** (a known-wrong control) | e^(−U) | e^(U/3) | the factor shared across the three directions |
| **C — the textbook geometry** (a known-right control) | Schwarzschild, isotropic | | must reproduce the textbook numbers |

## Method

- **The parameters γ and β.** Expand each metric's A = f² and B = h² in U, and read γ and β from
  A = 1 − 2U + 2βU² + … and B = 1 + 2γU + ….
- **The tests.**
  - **T1 — light bending at the Sun's limb:** (1 + γ)/2 × 1.7505″.
  - **T2 — the radar echo delay (Shapiro):** γ − 1, against Cassini's (2.1 ± 2.3) × 10⁻⁵ (Bertotti, Iess and
    Tortora 2003).
  - **T3 — Mercury's perihelion:** (2 + 2γ − β)/3 × the textbook 1PN value for Mercury's orbit, against the
    observed anomalous advance of about 43″ per century (42.98 ± 0.04).
  - **T0 — clock redshift:** the first-order coefficient of f, which must be 1. This is the redshift tested
    by, for example, Gravity Probe A.
- **A numerical check** that the parameter reading is right: geodesics integrated directly in each metric.
  - **Perihelion:** the shift per orbit, by quadrature, at m/a = 10⁻⁴ to 10⁻³, extrapolated to small m/a.
  - **Deflection:** of light, by the same method.
  - **Requirement:** these must agree with the parameter formulas to within 1%, and control C must give 1.000
    for both coefficients. If not, the harness is wrong and nothing is read.

## Verdict

- **THE POSIT PASSES (in a reading)** if, for that reading, all of the following hold:
  - T0 gives 1;
  - T1 lies within 0.1% of 1.7505″;
  - T2 lies within 2σ of Cassini;
  - T3 lies within 1″ of 42.98″.
- **Each reading is reported.**
- **Expectation:**
  - V1 passes;
  - V2 fails T3 (β = ½, about 50″ per century);
  - V3 fails T1 and T2 (γ = 1/3);
  - C passes.
- **If V1 passes,** the posit stands as ASSUMED, in its compounding, per-direction reading. What it still
  needs is a derivation of the factor from the turning.
