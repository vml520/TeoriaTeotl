# The September 2026 paradigm shifts — what changed, and what did not

*13 September 2026. **Read this before any other document in this repository.** Two primitives of
the framework moved this month, and a third was revised. Every other file here predates at least one
of those moves. This note is the single authoritative statement of the current framework; where an
older file conflicts with this one, **this one governs.***

---

## The headline, for a reader in a hurry

**Most results did not change.** The phase-sector results this repo is built on — the CHSH closure,
the Born rule, number–phase uncertainty, charge quantisation, confinement — **transfer intact**,
because the new target contains the old one as a substructure. **What changed is the arena and the
provenance, not the arithmetic.** An audit found **9 phase-sector results transfer unchanged, 6
amplitude-sector results needed rework, and 0 of 4 numerical coefficients moved.**

**What this month cost:** three posits. **What it bought:** a weak-sector group, a baryon number,
and — for the first time — a stable free particle. **What it did not buy: any mass.**

---

## Shift 1 — time is DISCRETE (base manifold)

| | was | is |
|---|---|---|
| base manifold | ℝ³ × ℝ | **ℝ³ × τ₀ℤ**, τ₀ = √(2π)·t_Planck = 1.351×10⁻⁴³ s |
| Lorentz invariance | **exact** | **EMERGENT** — holds to (Eτ₀/ħ)² ≈ 4×10⁻⁴⁴ at 1 MeV |
| energy spectrum | unbounded | **bounded**, period 2πħ/τ₀ = 3.06×10²⁸ eV — no UV divergence |

**⚠ Discrete is NOT periodic.** A discrete time has a *bounded* conjugate; a *periodic* time would
have a discrete one. The two have different Fourier duals and this repo has conflated them before.
**Discrete time does NOT deliver quantisation** — quantisation remains **postulated**. Anyone
reading "quantized time gives quantum mechanics" into this has read it wrong.

**Cost:** the preferred slicing a time lattice needs was **already paid for** — the coherence-pressure
primitive requires the same slice. **No second preferred frame is introduced.**

**⚠ Consequence for the PPN sector, and it is a real weakening.** `DERIVED_SUMMARY.md` states that
the preferred-frame parameters **α₁, α₂, α₃ are "structurally absent."** **That is now too strong.**
They are absent *from the metric construction* at 1PN — which used only source–observer **relative**
velocity, and that argument stands — but the framework as a whole **now contains a preferred slicing**,
so they are **suppressed, not absent as a matter of principle.** The suppression is the lattice scale,
(Eτ₀/ħ)², and it is far below any current bound. **Read that row as "absent at 1PN by construction,
suppressed elsewhere," not as an exact structural statement.**

## Shift 2 — the target is U(2) (field values)

| | was | is |
|---|---|---|
| target | ℂ | **M₂(ℂ)** |
| vacuum manifold | S¹ | **U(2)** |
| field | ψ = ρe^{iθ} | **Ψ = H·U** (H positive Hermitian, U unitary) |
| real degrees of freedom | 2 | **8 (+6)** |

**Why the target and not just the vacuum manifold:** a U(2)-*valued* field has no amplitude, and the
corpus **cannot compute without one** (Q-balls, particle localisation, the charge j⁰). So the target
had to enlarge to M₂(ℂ), not merely the vacuum manifold. **The cost is +6 real dof, not the +2 first
quoted.**

**What it buys, and these are the reasons it was adopted:**
- **π₃(U(2)) = ℤ — a BARYON NUMBER.** The old target had none: π_n(S¹) = 0 for all n ≥ 2.
- **π₄(U(2)) = ℤ₂ — fermion statistics** by the Finkelstein–Rubinstein route.
- **SU(2)** — the weak sector's group, previously simply missing.
- **Confinement SURVIVES** (verified) — it comes from the potential, which is unchanged in kind.

**⚠ The anisotropic branch is a null.** The two amplitude channels give
E₁ = E₂ = 57.43505724, difference **0.000e+00** — a **symmetry-protected degenerate doublet**, "two
of everything," **not a new particle family.** Every U(2)-invariant depends only on Tr H and det H,
which are symmetric in the eigenvalues, so **splitting requires EXPLICIT symmetry breaking** and TFT
has none. **Do not read the doublet as generations.**

## Shift 3 — P5 revised: a four-derivative term is admitted (SKY0)

| | was | is |
|---|---|---|
| P5 | a **two-derivative**, local, canonical Lorentzian action | a **local, canonical, Lorentz-invariant** action with **second-order equations of motion** |

Under the two-derivative action the Skyrmion **collapses** (Derrick: E(λ) = λE_grad + λ³E_V has
dE/dλ > 0 at every scale), and winding lines — the only other protected object — are **confined**.
**As axiomatised, TFT had no stable free particle at all.**

Admitting the **Skyrme term (1/32e²)Tr[L_μ,L_ν]²** repairs this: a genuine minimum at **λ = 0.659**.

- **The cost is narrower than "four-derivative" suggests:** the term is **quartic in FIRST
  derivatives**, so the equations of motion stay second-order — **no Ostrogradsky ghost** — and
  locality and Lorentz invariance are untouched. Only the word *two-derivative* was dropped.
- **Confinement was the reject-gate and survived:** the confinement chain runs entirely on the
  **potential**; the Skyrme term is **kinetic**. It moves the vortex core size (λ⁴ = E₄/E_V) and
  nothing else.
- **⚠ It costs a new posit and a free coupling e, and it buys NO mass.** The Skyrmion's mass is set
  by f and e, both free. The historical check: the Skyrme model reaches **~30% on baryon masses with
  BOTH fitted.** **"TFT has a stable proton-like particle" is a SECTOR result, not a spectrum result.**

---

## The vocabulary correction that matters most: S¹ as CLOCK vs S¹ as DIMENSION

Several files here carry a note saying S¹ is *"the target space of the phase, not a dimension of
spacetime."* **That is half the settled position, and the missing half has caused repeated confusion.**

| statement | status |
|---|---|
| ℝ³ is space | ✅ |
| linear time belongs to the **base** (now τ₀ℤ), not the target | ✅ |
| **S¹ is a time DIMENSION** | ❌ — would bring ghosts (energy unbounded below) and closed timelike curves |
| **S¹ is a circular TIME-READING — a Page–Wootters clock**, θ = ωt mod 2π | ✅ **YES** |

> **In one line: what is circular is the READING, not the time.** A clock hand returning to 12 does
> not make time circular, and nothing in the construction closes a worldline. **"Temporal S¹" is
> right as a CLOCK and wrong as a DIMENSION.** Both halves are part of the position; older files
> state only the second.

This survives both September shifts: the base's time factor is now τ₀ℤ (discrete, unbounded, **not** a
circle), and the clock is now the **determinant phase of U(2)** rather than the phase of ℂ.

## Other standing corrections carried into the current framework

- **Gravity is a RATE, not a force.** In Painlevé–Gullstrand form **one rate v(r) fixes every metric
  component**, and the *source* is a rate too (mass = cycle rate). **Exact for static and stationary
  fields — every classical test. Fails for radiation**, because helicity ±2 is not a scalar.
- **"Gravity is emergent geometry" is WITHDRAWN.** The metric **cannot** be a functional of ψ —
  Weinberg–Witten forbids a helicity-±2 composite from a helicity-0 field, and the scalar radiation
  channel is suppressed by 4.8×10⁻⁹ against pulsar data. The metric is a metric **on** the base;
  its dynamics are **Sakharov-induced**.
- **Electromagnetism is WITHDRAWN (CHRG1).** Confinement and a long-range Coulomb field are
  **incompatible** in this framework — a confining potential cannot also support the unscreened U(1)
  the electromagnetic results assumed.
- **Charge quantisation is a WINDING statement, not a Noether-charge statement.** The two had been
  run together; winding is **confined** and carries only a local sector label.
- **σ is CONVENTION-DEPENDENT.** It is not a number to be quoted. **The invariant is b²/(σm²).**
- **Only TOPOLOGY protects.** The Noether-charge row of the particle model is **gone** — the phase
  potential explicitly breaks the U(1), so no conserved Q exists. Isospin is conserved but does **not**
  protect: its carriers are pseudo-Goldstones at ~3.3×10⁻¹⁸ MeV and can always be radiated away.
  **⇒ There is no electron-like sector** — no stable, free, B = 0 protected object.
- **a₀'s coefficient is WITHDRAWN.** See `A0_STATUS.md`. The proportionality a₀ ∝ cH₀ stands; the
  2π does not.

---

## What is still NOT derived

**Masses. The spectrum. G's O(1) coefficient. Λ. Quantisation.**

These are not accidental gaps. The standing pattern across this program — **0 counterexamples across
every study that has tested it** — is that **what a topology or a symmetry protects derives
parameter-free, and what depends on the SHAPE of a potential or on loop details does not.** The four
open items above all sit on the unprotected side. **The forward prediction, recorded in advance, is
that they will not close inside the present framework.**
