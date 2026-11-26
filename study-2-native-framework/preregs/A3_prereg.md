# A3 — The selector: for which couplings is its vacuum three-dimensional? *(the A3 check)*

> **BANNER (2026-11-26, added after the run; the registration below is unchanged):**
> - **Controls: all pass.**
> - **P1, the present form.** It is the circle below λ_R = 0.129, 0.174 and 0.223 (for μ⁴ = 0.15, 0.30 and 0.45)
>   and S¹ × S² above. λ_R rises with μ⁴, as predicted.
> - **P3, the frame variant: passes.** It changes shape at λ_A = 0.085 for every μ⁴. The analytic value is 0.0845.
> - **P2: holds only up to λ = 0.25.**
> - **A case the prediction did not foresee.** Past an upper edge, the lowest-energy state is Ψ = 0: no broken
>   phase, and no vacuum clock. Its zero-mode count is 0, but the shape labels missed it.
>   - P2 fails at 6 of 24 points for this reason, and P1 at one.
>   - The edges were located post hoc in [`../code/a3_check_edges.py`](../code/a3_check_edges.py):
>     - the frame variant, λ = 0.293 for every μ⁴ (the analytic value is 1 − 1/√2 = 0.2929);
>     - the present form, λ = 0.351, 0.424 and 0.516.
> - **Answer.**
>   - The present form is three-dimensional for λ_R(μ⁴) < λ < λ_up(μ⁴).
>   - The frame variant is three-dimensional for λ < 0.293, and is the disc frame, SO(3), for
>     0.085 < λ < 0.293, at any μ⁴.
> - Outputs: `../code/a3_check_{ctl,R15,R30,R45,A15,A30,A45}_out.txt` and
>   `../code/a3_check_edges_{R15,R30,R45,A30,analytic}_out.txt`.

*Registered 25 November 2026, before the script was written. Study II, item A3 in
[`OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md). Drafted by Claude (Claude Code) for V. Luna ("Ok lets run the next
study"). One route: map each selector's vacuum over the couplings, and locate where it changes.*

## Why

D3 closed on this answer: space's three dimensions are the vacuum's dimension, and the selector cuts the
field's five-dimensional vacuum to three. The spec leaves λ free. Route 36 found that the present form's
direction exists only above a λ threshold.

## The potential

`a3a_run.py`'s potential:
- **The amplitude part:** V_amp = ½m²T − b(T² − 2D) + σ_A(T³ − 3TD) + λT², with T = Tr Ψ†Ψ and D = |det Ψ|²,
  b = 1.0 and σ_A = 0.25.
- **The selectors:**
  - the present form, A3R: μ⁴ Tr(Ψ_⊥†Ψ_⊥), with the record's mass m² = 1 − 2μ⁴;
  - the frame variant, A3A: ½μ⁴|Tr Ψ|², with m² = 1.
- **What is held fixed.** b and σ_A are held at the record's values. This route scans λ and μ⁴ only.

## Method

- **Vacuum.** The best of 20 random starts (L-BFGS-B, then Nelder–Mead to 10⁻¹⁵).
- **Dimension.** The number of zero modes of the Hessian: central differences with step 2 × 10⁻⁴, and
  eigenvalues below 10⁻⁵ of the largest. This is the counting of the record's study of the present selector.
- **Shape.**
  - A3R: S¹ × S² if f = 1 − |Tr Ψ|²/(2 Tr Ψ†Ψ) > 10⁻⁴, and the circle otherwise.
  - A3A: SO(3) if |det Ψ| < 10⁻⁶; {e^{iα} n̂·σ⃗} if the singular values are equal (to within 10⁻⁶); "other"
    otherwise.
- **Grid.** λ = 0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30 and 0.40, by μ⁴ = 0.15, 0.30 and 0.45, for both selectors.
- **Boundary.** For each selector and μ⁴, the λ at which the shape changes, found by bisection on [0, 0.4] to
  within ±0.003.

## Controls — decided first; if any fails, nothing is read

- **C1:** no selector (μ⁴ = 0) at λ = 0.20 gives **5** zero modes.
- **C2:** A3R at (λ, μ⁴) = (0, 0.30) gives **1** zero mode.
- **C3:** A3R at (0.20, 0.30) gives **3** zero modes, with f = 0.359 ± 0.002.
- **C4:** A3A at (0.20, 0.30) gives **3** zero modes, with |Tr Ψ| and |det Ψ| < 10⁻⁶.

## Predictions (algebra, before the run)

The amplitude part depends on D only through D(2b − 3σ_A T). At fixed T it therefore prefers rank 1 (D = 0)
when T < 2b/(3σ_A) = 8/3, and equal singular values when T > 8/3.

- **P1 — A3R.** One zero mode (the circle) below a threshold λ_R(μ⁴), and three (S¹ × S²) above it. λ_R
  rises with μ⁴: route 36 put it between 0.1 and 0.2 for μ⁴ = 0.15 and 0.30, and between 0.2 and 0.3 for 0.45.
- **P2 — A3A.** **Three zero modes at every point scanned.** Both traceless families (the rank-1 null family,
  and e^{iα} n̂·σ⃗ with equal singular values) pay no penalty, and they have the same T and D as the untraced
  candidates.
- **P3 — A3A changes shape.** SO(3) above a threshold λ_A, and {e^{iα} n̂·σ⃗} (a direction with a phase, in which
  the double flip is the same state) below it. **λ_A is the same for every μ⁴** to within ±0.01: neither family
  pays the penalty, and A3A's mass term carries no μ⁴.

## Verdict

- **The map.** Each prediction is scored separately (P1, P2, P3), and the map and boundaries are reported as
  measured.
- **What is stated as the answer.**
  - For A3R, the region in which the vacuum is three-dimensional.
  - For A3A, the region in which its three-dimensional vacuum is the frame, SO(3). That is the shape on which
    D3's three held at any wander.
  - Both are stated as ranges, not fitted values.
