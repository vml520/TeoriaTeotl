# The TFT metric — definition

**Date:** 2026-09-07. **Status: DRAFT specification — published for reference, not yet author-approved.**
*The spec is the author's to revise; this file records what the gates settled, in one place.*

> **⚠ PARADIGM UPDATE, 13 September 2026.** This document predates the September 2026 shifts:
> **time is now DISCRETE** (base ℝ³ × τ₀ℤ, so Lorentz invariance is **emergent**, not exact), **the
> target is now U(2)** (was ℂ/S¹), and **P5 now admits a four-derivative Skyrme term**. **Most
> results below are unaffected** — the phase-sector results transfer intact, because the old target
> survives inside the new one as the determinant. **Where this file conflicts with
> [`PARADIGM_2026-09.md`](PARADIGM_2026-09.md), that file governs.**


Consolidates GIJ0, GOI0, P6R0, MDYN0, CONT0, RAD2 and the 2026-09-07 correction. **No new physics is
claimed here; this states what the metric *is*, given what those gates settled.**

---

## 1. The arena

**The metric g is a Lorentzian metric ON the posited base manifold M = ℝ³ × ℝ.**

TFT posits space (TGT0/EMG0: *"the target is space"* — the one isolated posit). **A metric is that
posit's own structure, not a further substance.** Giving it dynamics adds **degrees of freedom to
something already posited**; it does not add a second substance, and **monism — a claim about
substance — is not charged by it.** *(This corrects RAD2's P7, withdrawn 2026-09-07 on Vic's
challenge.)*

**S¹ and ℝ³ are not two fields.** ℝ³×ℝ is the **base** (where θ is defined); S¹ is the **target**
(where θ takes values). The field content is **two scalars, ρ and θ — both helicity 0.**

## 2. What the metric is NOT

**g is not a functional of ψ.** Two independent reasons, both established:

- **Weinberg–Witten:** a theory with a Lorentz-covariant conserved T_μν (LOR0: TFT's action *is*
  Lorentz invariant) admits **no massless spin-2 composite**. No local combination of helicity-0
  fields carries helicity ±2.
- **Binary pulsars:** a metric built from ψ radiates at **dipole/scalar** order, enhanced over
  quadrupole by (c/v)² ≈ 10⁶. PSR B1913+16 matches GR's pure quadrupole to 0.9983 ± 0.0016,
  requiring any scalar channel to be suppressed by **4.8×10⁻⁹** — i.e. absent.

**⇒ *"Gravity is emergent geometry"* — the metric built from ψ — does not survive.** What survives is
stated in §3.

## 3. The dynamics

**G_μν = (8πG/c⁴) T_μν[ψ]**, with the **Einstein–Hilbert term INDUCED, not fundamental** (Sakharov;
located by EGC0, 18 Jul 2026, coupling factor (1/6 − ξ) = 1/6 for the minimally-coupled phase).

**This is TFT's actual claim about gravity: it supplies the metric's DYNAMICS, not the metric.**

Consequences, all inherited rather than added:
- γ = 1, β = 1 — from varying an action, **not** from a condition imposed on components;
- **two tensor polarisations** (helicity ±2), as observed;
- higher-curvature corrections suppressed by **R·ℓ₀² ≤ 1.8×10⁻⁷⁶** even at a stellar-mass horizon
  (CONT0) — the induced R term dominates everywhere.

## 4. The source

**T_μν from the covariantised matter action**, minimal coupling:

**S_m = ∫ d⁴x √−g [ g^{μν} ∂_μψ* ∂_νψ − V(|ψ|) ]**

Covariantising *this* is mechanical. The obstruction NATIVE3 identified was never covariantisation —
**it was the absence of a gravitational action**, which §3 supplies.

## 5. The TFT-specific content — what g₀₀ *means*

**√(−g₀₀) = ω_local / ω_reference** — the ratio of the local phase-cycling rate to a reference rate.

This is not an interpretation laid over GR; it is what TFT's primitives already say. **Time is phase
cycling and mass is cycle rate**, so the 00 component *is* the cycling rate. **Clocks run slow near
mass because the field cycles slow.**

*Verified:* at the solar surface r_s/r = 4.246×10⁻⁶ gives √(−g₀₀) = 0.999997877 and
**z = 2.12×10⁻⁶**, against the measured 2.1×10⁻⁶.

## 5a. Gravity is a RATE, not a force — and how far that holds

**Not a force: unambiguous.** Test bodies follow **geodesics** of g. No force term appears anywhere
in this definition; what Newton called the force of gravity is the Christoffel connection of a metric
whose 00 part is a cycling-rate ratio.

**A rate: exact, and stronger than §5 alone says.** In the contraction (Gullstrand–Painlevé) form the
**entire static metric is fixed by one rate**, v(r) = √(2GM/r):

| component | expression | fixed by v alone |
|---|---|---|
| g₀₀ | −(1 − v²/c²) | yes |
| g₀ᵣ | v/c | **yes — it IS the rate** |
| g_rr | 1 | yes (flat — no content) |
| g_θθ | r² | yes (kinematic) |

**And the source is a rate too.** Mass = cycle rate, so T_μν is built from ψ's cycling. **Both sides
of G_μν = (8πG/c⁴)T_μν are rate-structures:** the source is the field's cycling rate, the field is
the local clock rate. The corpus already carries the coefficient in the same language —
**G = ω₀²/ρ₀**, *"G as squared rate of time"* (RESULTS:129–130, labelled PROPOSED/INFERENCE).

**⚠ WHERE IT STOPS — radiation.**

| sector | reducible to a rate |
|---|---|
| static spherical | **yes** — v(r) |
| stationary rotating | **yes** — v plus a rotation rate |
| **radiative (2 tensor dof)** | **NO** — helicity ±2 is tensor structure |

A gravitational wave's polarisations transform as **e^{±2iφ}** under rotation about the propagation
axis; **a rate is a scalar, helicity 0.** **This is the same fact that killed the "metric built from
ψ" route in §2** — and it is not a defect in the rate reading so much as its boundary.

**⇒ SCOPE, stated exactly: "gravity is a rate, not a force" is EXACT wherever the field is static or
stationary — which is every classical test (dilation, deflection, Mercury, Shapiro, dragging). It
fails only for radiation, where the two tensor polarisations are irreducibly tensor.**

## 6. Scale, and the one free number

Closure relations fix the scale: **ℓ₀ = cτ₀**, **E₀/ℓ₀ = c⁴/G**, **ħ = E₀τ₀/2π**, cutoff
**Λ = 1/ℓ₀**.

| element | fixed by | status |
|---|---|---|
| field equations | induced Einstein–Hilbert | fixed |
| source | T_μν from ψ | fixed |
| meaning of g₀₀ | local cycling-rate ratio | fixed |
| cutoff scale | Λ = 1/ℓ₀, ℓ₀ = cτ₀ | fixed |
| **G's O(1) coefficient** | regularisation scheme + species count | **FREE** |
| radiative content | 2 tensor dof | fixed |

**Exactly one free number remains in the metric sector: the O(1) coefficient of G.** That is EGC0's
floor, unchanged since 18 July 2026 — **not** a new cost. ⚠ A numerical check with Λ = 1/ℓ₀ returns
G's order **by construction**, since ℓ₀ is *defined* through G: an identity, **not** evidence.

## 7. Solutions, and a warning about coordinates

**The definition fixes the GEOMETRY, not a coordinate form.** For a static spherical source the same
geometry appears as:

- **Gullstrand–Painlevé / contraction form** — v = √(2GM/r), **g_rr = 1 exactly**, flat spatial
  slices, all geometry in the shift. **This is the form matching TFT's ontology** (*spacetime
  contracts rather than curves*), and **(v/c)² = r_s/r is exactly the post-Newtonian parameter.**
- **Isotropic form** — g_rr = (1 − r_s/r)⁻¹, e.g. **2.000000 at r = 2r_s** where PG gives **1.0000**.

**Same curvature invariants, same observables, different slicing.** Do not treat either coordinate
form as the definition; **f·h = 1 in particular is a consistency check on the induced route, not the
mechanism** (demoted 2026-09-05, `466b2e0`).

## 8. What this definition does and does not buy

**Buys:** all four classic tests (dilation; deflection 1.7512″; Mercury 42.98″/cy; Shapiro 1.0000;
dragging 39.2 mas/yr), the correct radiative content, and a native reading of g₀₀.

**Does not buy:** any *empirical* difference from GR at accessible precision. The 1PN metric **is**
GR's — which is the stated aim (*reinterpret GR so it can meet the quantum sector, not refute it*) —
but it means **clearing these tests is a consistency floor, not evidence for the framework.** The
first genuine difference would be at 2PN: **~10⁻¹⁶ at Mercury.** Real, unmeasurable.

**Open:** the O(1) coefficient of G; whether one-loop induction is more than a heuristic.

---

*Sources: TGT0/EMG0 (base as posit), LOR0 (Lorentz invariance), NATIVE3/GEOD0 (the obstruction),
EGC0 (Sakharov coefficient), PPN0 (the four tests), GIJ0/GOI0/P6R0 (components), MDYN0 (dynamics),
CONT0 (contraction form, higher-curvature), RAD2 (Weinberg–Witten, pulsars), and the 2026-09-07
correction to RAD2's monism claim.*
