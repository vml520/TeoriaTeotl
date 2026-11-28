# D4 — Gravity's flow *(route 10: temporal inertia in a local arena — does the slowing fall off with distance, and does it compound?)*

> **BANNER (2026-11-28, added after the runs; the registration below is unchanged):**
> - **FAIL:** no GRAVITY-LIKE PROFILE at any (J, κ).
> - **Weak syncing (J = 2 × 10⁻⁴): the lattice is out of step.** Its density in step, about 0.34, is the value for
>   random phases. The concentration's effect is short-ranged, and its sign depends on κ:
>   - at κ = 0.5 the shells next to it **speed up** (+2.2 × 10⁻² at r = 4, gone by r = 9);
>   - at κ = 2 they **slow** (−7.1 × 10⁻³ at r = 4 to −1.7 × 10⁻³ at r = 10). This is the nearest miss.
>     Criteria 1 and 2 pass (2 by 15%). Criterion 3 fails: r = 6 is slower than r = 5, by 2.6 standard errors.
>     Beyond r = 11 the sign reverses (+2.4 × 10⁻³ at r = 13). An exponential (decay length 3.3) fits better than a
>     power law.
> - **Intermediate syncing (J = 2 × 10⁻³): the lattice locks** (density in step 0.90). The concentration slips
>   against it, and the whole lattice **speeds up uniformly** (+1.7 × 10⁻³ at κ = 0.5, +3.7 × 10⁻³ at κ = 2), with
>   a bump at contact. That is the opposite of gravity's sign.
> - **Strong syncing (J = 2 × 10⁻²): one rate.** The whole lattice **slows uniformly** by about 1%:
>   −1.48 × 10⁻³ at κ = 0.5 (varying by 1.3% from r = 4 to r = 14) and −6.9 × 10⁻⁴ at κ = 2. That is route 9's
>   universal slowing, now on a local lattice.
> - **κ = 0:** no effect above noise.
> - **Labels.** The script printed "slowed near, profile fails the rule" for the nearest miss and for
>   J = 2 × 10⁻². That label is not in the registered list. At J = 2 × 10⁻² the registered UNIFORM test (3 standard
>   errors) fails only because the standard errors are about 10⁻⁷. The verdict is unaffected.
> - **Form.** Where the readout can tell the two apart (J = 2 × 10⁻⁴; J = 2 × 10⁻³ at κ = 0.5), the skater's
>   1/(1 + κρ) fits better than compounding. Elsewhere neither fits (residuals 0.25–1.3). This is a weakness of
>   the readout: it divides by the final turning rather than its time average, and in a locked lattice the
>   turning sloshes between sites.
> - **Heat (readout).** Heat sits where clocks slip.
>   - Out of step, the heat is even and the concentration is cold.
>   - Locked, the concentration slips against its surroundings and is hot. The contact shell is 5–62× hotter than
>     in the control, and the excess falls with distance but is still 2–3× at r = 12, although the tick does not
>     change with r.
> - **Reading (an inference, not a measurement).** A locked lattice shares one rate. A slowing that falls with
>   distance therefore means neighbouring clocks that are never in step, by a graded amount, and syncing erases
>   exactly that. So the profile cannot come from syncing. It has to come from what sets each clock's inertia,
>   and to give the observed 1/r, that has to be a 1/r sum of the turning around it, which is what route 8 posits.
> - Outputs: `../code/d4_inertia_local_J{2e-4,2e-3,2e-2}_out.txt`.

*Registered 28 November 2026, before the script was written. Study II, D4 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("register and run it").
One route, one verdict, with readouts.*

## Why

Route 9 (temporal inertia) gave the first universal slowing near a concentration, with gravity's sign and
regardless of each clock's own rate. It was even near and far, because in that arena every clock was coupled
to every other. Space's three dimensions are now drawn (D3). This route puts the same mechanism on a local
arena, a lattice where each clock is in step only with its neighbours, and asks whether the slowing gains a
profile.

## The arena

- **The lattice.** A cubic lattice of 32³ clock sites, with open boundaries. Each site has six neighbours.
- **Each site** holds a phase θ, a turning L and a mass μ (the amount of turning there).
  - Ordinary sites: μ = 1.
  - **The concentration:** a central ball of radius 3, where μ = 4. That is four times the turning per site at
    the same rate, so it is denser, not faster.
- **Inertia:** Iᵢ = μᵢ (1 + κ ρᵢ), where ρᵢ = (1/6) Σ_{neighbours j} μ_j max(cos(θ_j − θᵢ), 0) is the density of
  turning among the neighbours a site is in step with.
- **Turning:** Lᵢ starts at μᵢ × 0.2, each site's turning in isolation, so every site would tick at 0.2 alone.
- **Syncing:** a torque between neighbours, ΔLᵢ = J Σ_{neighbours} sin(θ_j − θᵢ) per tick. It is antisymmetric, so
  the total turning is conserved.
- **Each tick:** torque, then θᵢ ← θᵢ + Lᵢ/Iᵢ + σξ, with σ = 0.005.
- **Start:** synchronised.
- **Run:** a burn-in of 10,000 ticks, then 50,000 ticks.
- **Settings:** κ = 0 (the control mechanism), 0.5 and 2.0; J = 2 × 10⁻⁴, 2 × 10⁻³ and 2 × 10⁻².
- **The control run** at each (κ, J) has no concentration (μ = 1 everywhere), so it removes the boundary's own
  effects.

## Measurements

- **The tick.** sᵢ, each site's mean phase advance per tick. δs(r) is the shell average (shells of unit width
  about the centre) of s (with the concentration) − s (control).
- **Readout — the shape:** the log–log slope of |δs| against r over r = 4–12, against an exponential fit's
  residual. Which fits better is reported.
- **Readout — the form:** the shell-averaged rate per unit turning against the density in step, compared with
  the skater's 1/(1 + κρ) and with compounding, e^(−κρ). Route 8's posit needs compounding.
- **Readout — heat:** T_slow (the variance of 100-tick window means), by shell.

## Verdict

- **GRAVITY-LIKE PROFILE** if, at some κ > 0 and some J, all three hold:
  1. the shells next to the concentration (r = 4–5) tick slower than in the control: mean δs below −3 standard
     errors (across their sites);
  2. the slowing falls with distance: |δs| at r = 4–5 is at least 3 × |δs| at r = 12–14;
  3. it falls smoothly: |δs| does not rise by more than its standard error from one shell to the next over
     r = 4–12.
- **Otherwise:**
  - **UNIFORM** if the slowing is the same at all r, to within 3 standard errors;
  - **CONTACT ONLY** if only r ≤ 4 is slowed;
  - **NONE.**
- **Expectation, uncertain.** A strongly locked lattice should be UNIFORM. A weak one should be CONTACT ONLY.
  An intermediate one may give a profile, and its shape is unknown.
