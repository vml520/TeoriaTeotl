# D3 — Space, from the syncing of clocks *(routes 10 and 11: three polarities on the orientation; the surviving amplitude window)*

> **BANNER (2026-11-23, added after the runs; the registration below is unchanged):**
> - **Route 10: FAIL (not three), with a structural finding.** Polarity forms and persists at every setting.
>   The orientations always collapse onto **one axis**.
> - **At f = 0.75 the geometry is two-dimensional.** `d3_handedness_check.py` finds four groups, one for each
>   combination of phase sign and orientation sign, and overlaps at ±1 and ±0.5 only. The overlap separates
>   into **two independent polarities**, O = (1 − f) s_i s_j + f (s_i t_i)(s_j t_j). So **the dimension
>   equals the number of independent polarities**.
> - At f = 0.5 an orientation flip gives zero overlap, so no link holds it. At f = 1 the two flips are the
>   same state. Both give one dimension.
> - The check's first version had an estimator bug (it lost the orientation sign). It was fixed before its
>   final run, and the fix is noted in the file.
> - **Route 11: FAIL.** The clocks are alive at exactly the predicted amplitudes (0.42, 0.54, 0.57 against
>   0.41, 0.54, 0.58), but **no p:q locking** occurs. Resonance from the native coupling is closed in every
>   form tested.
> - Outputs: `../code/d3_handedness_out.txt`, `../code/d3_handedness_check_out.txt` and
>   `../code/d3_window2_out.txt`.

*Registered 23 November 2026, before either script was written. Study II, D3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna, who asked for the
next paths to be run. Each route has its own gates and verdict. Distances are polarity-aware chords, as
fixed in route 7.*

---

## Route 10 — three polarities on the orientation (handedness)

**Why.** Route 7 showed that grown links between identical clocks create one persistent polarity: two groups
in anti-step, which is two points on a line. The clock's S² orientation has three directions. If grown
relations can also anti-align orientations, polarities along three axes could give three dimensions that
come from relations, not labels.

**The route.**
- **Clocks.** N = 120 identical clocks (the same rate) on the vacuum manifold,
  Ψ_i = e^{iα_i}(c₀𝟙 + c₃ n̂_i·σ⃗).
- **Links.** Each pair has a link w_ij, starting at 0, which grows from the pair's full overlap:
  O_ij = cos(α_i − α_j)(c₀² + c₃² n̂_i·n̂_j)/(c₀² + c₃²), via w_ij ← w_ij + ε_w (O_ij − w_ij).
- **Each tick.** Phase and orientation move downhill on the link-weighted coupling, −(J/N) Σ w_ij O_ij, and
  both jitter by σ.
- **Constants.** J = 0.1 and σ = 0.05.
- **Settings.** The orientation share of the vacuum, f = c₃²/(c₀² + c₃²), and the link rate ε_w:
  (f, ε_w) = (0.5, 0.05), (0.75, 0.05), (1.0, 0.05) and (1.0, 0.01). At f = 1 a phase flip and an orientation
  flip give the same state, the field's own ℤ₂.

**Gates.**
- **G1 — polarity.** Persistent anti relations, ⟨O⟩ < −0.5, holding in all 20 batches.
- **G2 — how many axes (the new measurement).** The time-averaged relative-orientation matrix
  G_ij = ⟨n̂_i·n̂_j⟩: count its eigenvalues above 5% of the largest (rank 1 is one axis, rank 3 is three), and
  report whether relative orientations persist across batches.
- **G3 — dimension** of the polarity-aware distance d = √(2 − 2⟨O⟩), counted by scaling eigenvalues and by
  correlation dimension.

**PASS:** three dimensions at every setting. **Expectation: uncertain.** One axis, a single polarity, is the
simplest self-consistent state. Three orthogonal axes would need links near 0 between orthogonal groups,
which leaves them with no restoring force against the jitter.

## Route 11 — the surviving amplitude window

**Why.** Route 8 showed that a clock survives only if λ > K, because |ψ|² ≈ 1 − K/λ when the common field is
weak. Route 4's stiff case (λ/K = 1.67) survived but locked only 1:1. That leaves 1 < λ/K < 1.67.

**The route.** Route 4's model at (λ, K) = (0.36, 0.3), (0.42, 0.3) and (0.15, 0.1), which is λ/K = 1.2, 1.4
and 1.5. Here σ = 0.05, and rates run over 0.2–1.2 rad per tick.

**Gates.**
- **G0 — alive.** The mean amplitude must be within 20% of the predicted √(1 − K/λ): **0.41, 0.53 and
  0.58**. This replaces route 8's fixed 0.5 cut, which would have counted a live clock at 0.41 as dead.
- **G1 — resonance.** p:q ≠ 1:1 above 10σ.
- **G2 — dimension** of the polarity-aware distance.

**PASS:** resonance present and three dimensions at every setting. **Expectation: uncertain.** The amplitude
is softest just above the death line.
