# D3 — Space, from the syncing of clocks *(route 3: resonance, p:q)*

> **BANNER (2026-11-23, added after the run; the registration below is unchanged):**
> - **Run: FAIL.** G1 passes (0.98472 ± 0.00015 against the kernel's 0.98465).
> - **G2: no resonance.** With the framework's own first-harmonic coupling, **no** pair of 7,140 locks at any
>   p:q other than 1:1, at any setting. This is the first measurement of resonance between clocks in this
>   programme.
> - G5 is not three: scaling gives 44, 12 and 10, and the correlation dimension 4.8, 3.1 and 3.4.
> - G3: one setting gives 112 triangle violations, because a maximum over p:q need not be a metric.
> - G4's twin outliers are an artefact of the estimator, the maximum over noisy p:q at the noise floor
>   (`d3_twin_estimator_check.py`, `d3_twin_check.py`). The lemma holds.
> - Output: [`../code/d3_resonance_out.txt`](../code/d3_resonance_out.txt).

*Registered 23 November 2026, before the script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna.*

## Why this route

This follows V. Luna's chain:
- *Syncing* is "two beats becoming one", and it reduces the count.
- *Resonance* is "two different beats in harmony", and it preserves the count while binding.
- Points resonate p:q, and resonance binds them.

Route 1 measured syncing (1:1) and got a hub. Resonance was never measured. It might keep distinctions
where syncing collapses them.

**The lemma still applies.** Every pair is treated alike, so a resonance distance is still a function of
the clocks' rates. Any three dimensions would have to come from the *shape* of that function on the rate
line, which would be a metric dimension and not a topological one. This is stated now.

## The route

- **Native coupling only.** It is the stencil's term, first harmonic, all-to-all:
  (K/N) Σ_j sin(θ_j − θ_i). Each clock turns by ω_i and jitters by σ. No p:q coupling is put in by hand.
- **Where resonance could come from.** Rates are spread over 0.2–1.2 rad per tick, so the per-tick map is
  strongly nonlinear. A clock driven by the common field is then a circle map, which locks in Arnold tongues
  at p:q. That is the native way resonance could appear.
- **The resonance measure:** H_ij(p, q) = |⟨e^{i(qθ_i − pθ_j)}⟩|, for coprime p, q ≤ 4: (1,1), (1,2), (2,1),
  (1,3), (3,1), (2,3), (3,2), (1,4), (4,1), (3,4) and (4,3).
- **The distance:** d_ij = −ln max_{p,q} H_ij(p, q).

## Gates (fixed before the run)

Script: `d3_resonance.py`. N = 120, with 20 twin pairs. The settings (K, σ) are (0.1, 0.05), (0.3, 0.05)
and (0.3, 0.10).

- **G1 — control (a check).** At small rates the (1,1) coherence of two clocks must match the
  phase-difference chain's stationary density from D3 route 1, within 3σ. This is done at one rate
  difference.
- **G2 — does resonance occur at all with the native coupling? (measured, not assumed).** Count the pairs
  whose best (p, q) is not (1,1) and whose H is above 10σ. Report which ratios they show and how close the
  pairs' rate ratios are to p/q.
- **G3 — metric:** no triangle violation beyond 5σ.
- **G4 — the lemma:** twins have identical rows, within 5σ.
- **G5 — dimension (the deciding gate):** as in route 1, scaling eigenvalues above 5% must number 3 and
  the correlation dimension must be within 3 ± 0.3, at all settings.

## Verdict rule

- **PASS** if G5 gives three at all settings with G2 showing resonance present. It would be labelled a
  metric dimension on the rate line, not three independent directions.
- **FAIL** otherwise.
- **Registered expectation: FAIL.** The first-harmonic coupling should give at most weak p:q locking,
  through the common field. Distances should be dominated by 1:1 syncing and the noise floor, giving hub-like
  clusters rather than a space.
- Either way, G2 is the first measurement in this programme of whether the framework's own coupling
  produces resonance between clocks.
