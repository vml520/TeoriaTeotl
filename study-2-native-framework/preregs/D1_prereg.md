# D1 — Do the quantum rules follow from a turning that jitters at each tick? *(route 1)*

> **BANNER (2026-11-22, added after the run; the registration below is unchanged):**
> - **Run 2: PASS** (G1–G4). D1 is reduced to two posits, P1 and a bridge, with both bridges in play.
>   Output: [`../code/d1_jitter_out.txt`](../code/d1_jitter_out.txt).
> - **Run 1: FAIL** ([`../code/d1_jitter_out_run1.txt`](../code/d1_jitter_out_run1.txt)), from errors of the
>   kind this prereg says are the only way G1–G3 can fail. G4's substring check matched "eigh" inside
>   "weight". At I = 0.5, l = 3 there were too few walkers for the 10σ window. And at I = 2, l = 2 the pull
>   was 3.59, a fluctuation shown by an eight-seed check.
> - Two details were fixed at run time, not here. "Approach ½" was taken as a monotone fall over
>   I = 2, 8, 32, with I = 32 added. And the full read found that R3's square needs the tick to be weighted
>   from both sides of the stretch: a forward-only weighting gives ψ₀ at its latest tick.

*Registered 22 November 2026, before any run. **Not yet run.** Study II, derivation D1 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna. Both forms of the
bridge are in play (V. Luna, 22 November 2026): the run does not choose between them, and measurement decides.*

## What is to be derived

The quantum rules, stated so that a derivation can be checked against them:

| | rule | in the framework's terms |
|---|---|---|
| R1 | **States.** States are vectors with a positive inner product, and they superpose. | Functions of the clock's phase can be added, and there is a positive way to compare them. |
| R2 | **Steps.** A bound or compact system has discrete energies. | A clock on a circle turns only at a discrete set of rates. |
| R3 | **Squares.** The probability of finding a value is the square of the state's amplitude there. | How often the clock is found at a phase is the square of the slowest mode there. |
| R4 | **Turning.** Each energy state turns at its own rate, and evolution keeps the inner product. | Each mode turns at its rate, and the step from one tick to the next loses nothing. |

A rule is *derived* if it is obtained without using any rule before that rule has itself been obtained.
A rule is *posited* if it enters as an assumption, stated as such.

## Why this route, and what it is not

Four earlier routes (working notes) each assumed a rule before deriving it:
- compactness alone, for which a classical clock on a circle turns at any rate;
- the fluid (Madelung) form, with the quantum term drawn from settling;
- the rotation into imaginary time, read as forced by a compact time;
- quantising a wrapping sector.

None of them used the tick, and none let the turning fluctuate. Route 1 does both. It is not a re-run of
any of them.

## The route

**System.** The clock: the field's overall phase at one place, α_n ∈ S¹ at tick n. On the three-point
stencil, a compact phase gives the kinetic term exactly the cosine form: |e^{iα′} − e^{iα}|² = 2(1 − cos(α′ − α)).
G1 and G3 use, in addition, one gapped direction of the field, which is a mode with a restoring force.
Units: τ₀ = 1, with energy measured as a rate of turning, so one unit of action is one radian of turning
(ħ = 1).

**The settling form of one tick.** S(α, α′) = I[1 − cos(α′ − α)] + ½[V(α) + V(α′)]. Here I is the clock's
inertia, set by the field's amplitude over the region, and the potential is split evenly between the two
ticks. This is the arrangement whose reflection positivity is already established (`q1415b_rp.py`,
`q1415c_rp_fix.py`).

**P1 (posit): the turning jitters at each tick.** The clock's history is a random process in the count.
Over any stretch of ticks its statistics are weighted by exp(−ΣS/ε), with ε = one radian of turning. This
is a classical random walk on the circle. Nothing in its definition is a wavefunction, an operator, a
probability-as-square or a second time.

**The bridge (posit P2; both forms in play).** The jitter makes each mode of the clock
relax: its correlations decay by a factor e^{−E} per tick, where E is the mode's *settling rate*. The
bridge says at what rate that mode *turns*. Two forms are natural, and they are not equivalent:

| | P2 — the rate is the settling rate | P2′ — the same stencil, read both ways |
|---|---|---|
| rule | a mode that settles at E turns at E | a mode turns at ω with sin(ωτ₀/2) = sinh(Eτ₀/2) |
| dispersion | (2/τ₀) arcsinh(τ₀ω_k/2) | (2/τ₀) arcsin(τ₀ω_k/2) — the moving law's |
| high energy | slower than light | faster than light, with the ceiling E₀/2 |
| modes beyond k = 2/ℓ₀ | turn | settle but do not turn; R4 holds only if the minimum length excludes them |
| the essay as published | its unitarity argument (H = −ln(T)/τ₀, e^{−iHt}) is P2 | its thresholds (S1, S2) are P2′ |

The two give the same rates at long wavelengths and differ at order (ω_kτ₀)², with equal size and opposite
sign. No stencil that reflection positivity admits removes the difference. The admitted spatial and mixed
four-derivative terms enter the settling and moving forms identically, so the sinh-versus-sin asymmetry
of the time difference survives every one of them.

## What the route is to produce, not assume

- **R1** from P1. The kernel K(α, α′) = e^{−S/ε} is symmetric and positive (reflection positivity), so it
  gives functions of α a positive inner product.
- **R2** from compactness, P1 and the bridge. The settling rates are discrete and labelled by whole
  numbers l, because the phase lives on a circle. As ε → 0 their spacing goes to zero, which restores the
  classical clock that turns at any rate.
- **R3** from P1. In the jitter's stationary state, the frequency of a phase at any tick is ψ₀², where ψ₀ is
  the slowest settling mode. It is not ψ₀.
- **R4** from the bridge. It is posited, not derived.

## Gates (fixed before the run)

Script: `d1_jitter.py` (not yet written). G1–G4 do not depend on the bridge. Every gate prints its comparison
column next to its measured one.

**G1 — control with a known answer.** A gapped direction of the field, treated as a harmonic mode with
M = 1 and ε = 1. The kernel's settling rate must equal (2/τ₀) arcsinh(Ωτ₀/2) to a relative error of
10⁻¹⁰ or better, at Ω = 0.5, 1.0 and 1.9. Predicted: 0.494933 at Ω = 0.5 and 0.962424 at Ω = 1.0. The
moving-law value (2/τ₀) arcsin(Ωτ₀/2) is printed alongside: 0.505361 and 1.047198. **If G1 fails, the
code is wrong; stop.**

**G2 — steps, from a simulated jitter (a check).** The free clock (V = 0), at I = 0.5, 2 and 8. The jitter
process is simulated directly: a forward random walk with von Mises steps of concentration I/ε. The
quantity measured is C_l(n) = ⟨cos l(α_n − α_0)⟩ for l = 1, 2, 3, and the rate E_l is fitted where C_l is
above ten times its error. The registered predictions are E_l = −ln[I_l(I/ε)/I_0(I/ε)]:

| I | E₁ | E₂ | E₃ | ε l²/2I |
|---|---|---|---|---|
| 0.5 | 1.416755 | 3.506506 | 5.996592 | 1, 4, 9 |
| 2 | 0.359859 | 1.196582 | 2.371678 | 0.25, 1, 2.25 |
| 8 | 0.066957 | 0.266324 | 0.593954 | 0.0625, 0.25, 0.5625 |

**Pass:** every measured E_l lies within 3σ of its prediction. In addition, E₁·(I/ε) must approach ½ as
I/ε grows: the rates go as l², with spacing ε/2I, the rotor's, and the spacing vanishes in the classical
limit.

**G3 — squares, from a simulated jitter (a check).** A harmonic gapped mode, M = 1, ε = 1, at Ω = 0.5 and
1.0. The jitter's histories are simulated with a sampler that uses S and nothing else, and the displacement is histogrammed at a middle tick. The registered predictions are the variance of ψ₀², which is
ε/(2MΩ√(1 + Ω²τ₀²/4)) = 0.970143 at Ω = 0.5 and 0.447214 at Ω = 1.0, against twice those values for ψ₀.
**Pass:** a Kolmogorov–Smirnov test is consistent with ψ₀² (p > 0.01) and rejects ψ₀ (p < 10⁻⁶), with at
least 10⁵ effectively independent samples. Measurement sides with ψ₀²: a trapped particle's ground state
has the spread √(ħ/2mω).

**G4 — the audit (the deciding gate).** The script is read in full, and every input of every gate is
listed. It **fails** if any of R1–R4 is used before it has been obtained. That includes a wavefunction or
an operator spectrum in a sampler, a squared amplitude anywhere upstream of G3's histogram, or a
second time. Kernel diagonalisation may appear only as a comparison column.

**G5 — the bridges' consequences (printed, not a pass/fail).** The dispersion under P2 and under P2′, side by
side, for ω_kτ₀ from 0.1 to 2.

## What the gates can and cannot decide

**G1–G3 cannot fail except through an error.** Their results follow from known mathematics: the transfer
matrix of a positive kernel, and the stationary measure of a one-dimensional chain. They show that the
mechanics is set up correctly, not that the framework is right. What route 1 decides is whether the
quantum rules can rest on P1 and one bridge, with no rule assumed (G4). Its consequence (G5) is not a
check at all: the two bridges give the framework's sky predictions opposite signs, and which one holds is for
measurement to decide.

**What this route cannot show:**
- R3 beyond one tick in the slowest mode. Probabilities for other states and other measurements are not
  covered.
- The size of the jitter. One radian is set, not derived.
- R4 derived. The bridge carries it.

## Verdict rule

- **PASS** if G1–G4 pass. D1 is recorded as *reduced to two posits*: P1, and a bridge (P2 or P2′, left for
  measurement to decide). R1, R2 and R3 (at one tick, in the slowest mode) are obtained from P1, and R4
  enters through the bridge. It is not recorded as *derived*.
- **FAIL** if any gate fails, or if the audit finds a rule used before it was obtained. The failure is
  recorded in D1 and a different path is taken. No sub-questions are opened from this prereg.

## What each bridge predicts (registered now; measurement decides)

- **Under P2:** the step per tick is the settling step, and the moving law is derived from settling,
  which answers D2 in settling's favour. The leading correction is slower than light, so the thresholds
  of S1 (vacuum Cherenkov) and S2 (light splitting) do not arise. What the sky says about this sign has
  not yet been worked out.
- **Under P2′:** the essay's thresholds stand. Unitarity is carried by H_L = (2/τ₀) arcsin(sinh(Hτ₀/2)),
  not by e^{−iHt} with H = −ln(T)/τ₀. It needs the minimum length to exclude the modes beyond k = 2/ℓ₀,
  and that exclusion becomes part of D6's minimum-length clause.

The published essay stays as it is until its predictions are verified or falsified (V. Luna, 22 November
2026). These consequences are registered now so that neither can be chosen after the fact.
