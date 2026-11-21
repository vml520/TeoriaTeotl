# Code behind *A discrete-time field*

Every number in the appendix of [*A discrete-time field*](../DISCRETE_TIME_FIELD.md) that comes from a
computation is listed below with the script that prints it. Each script is standalone: Python 3 with
NumPy and SciPy (some need only the standard library), no local imports.

```bash
pip install numpy scipy
cd study-2-native-framework/code
mkdir -p outputs          # several scripts write a results file here
python3 paper_numbers_2026_11_15.py
```

**How to read these files.** They are dated research records, run once and kept as they were. Each
script's name carries the study it belongs to, and its pre-registration — what was predicted before the
run, and what would count as failing — is in [`../preregs/`](../preregs/). Where a script prints a
reading that was later corrected, a banner at its top says so; the computation itself is left as it
ran. Comments that cite `RESULTS.md`, `AXIOMS.md` or `OPEN_QUESTIONS.md` refer to the project's working
notes, which are not part of this repository.

**Who wrote them.** The scripts and pre-registrations were written by an AI agent (Claude, working as
Claude Code) under V. Luna's direction, so they speak in the first person of that agent ("I predicted",
"my registration was wrong"). Several pre-registrations are headed *INTERNAL*: they were working notes,
published unedited as records. Codes such as GAP0, SIG0, Q14.16 or A1–A6 are the project's study labels;
each script's docstring says what it tests. Some scripts carry constants typed in from earlier runs, and
some refer to scripts that are not published here; banners mark the cases that affect a reading.

**What these are.** Demonstrations and consistency checks, not proofs. Several numbers *could not have
come out otherwise* — they confirm that a calculation is set up correctly, not that the theory is right —
and the table says which.

## The numbers, by appendix paragraph

| appendix paragraph | number(s) | script | pre-registration | run time |
|---|---|---|---|---|
| The setting | τ₀, E₀ = 3.060 × 10¹⁹ GeV, E₀/M_Pl = √(2π) | `paper_numbers_2026_11_15.py` | in its docstring | < 1 s |
| The setting | flow form of gravity = Schwarzschild metric, to 12 decimals | `flow1_phi_determines.py` | `FLOW1_prereg.md` | < 1 s |
| The setting | Mercury 42.992″ per century (Schwarzschild formula, *a check*) | `verify_companion_math.py` (claim 6) | — | 5 s |
| The count | phase measure resolves the identity, ≤ 6 × 10⁻¹⁵ (*an identity*) | `povm_identity_check.py` | — | < 1 s |
| The count | ΔN·Δθ ≥ ½ not universal (30 000 states, product → 0) | `verify_companion_math.py` (claim 2) | — | 5 s |
| The count | arg det Ψ winds 2.000000, \|det Ψ\| = 0.271 | `q1419_supr.py` (gate G1) | `Q1419_prereg.md` | G1 in seconds |
| The ceiling | ceiling = ħπ/τ₀ at k = 2/ℓ₀, ratio 1 to 12 digits | `q1704_unruh.py` | `Q1704_prereg.md` | < 1 s |
| Mass as a cycling rate | 0.0055% · overlap 1.000000 · 1.6 × 10⁻⁴ · 0.0037% · control 0.0049% (*small-oscillation check*) | `gap0b_a3r.py` (recorded output `gap0b_a3r_out.txt`) | in its docstring | ~4 min |
| Mass as a cycling rate | Q drift 1.5 × 10⁻¹¹ → 2.5 × 10⁻¹² | `a3r_fix.py` | `A3R_prereg.md` | > 15 min |
| Mass as a cycling rate | dE/dQ = ω to 2.5 × 10⁻⁴; m² → m² − 2μ⁴ | `a3r_run.py` | `A3R_prereg.md` | ~10 min |
| One present | a tick one light-tick away → 0.999000500 τ₀ | `q136_little_group.py`, `q161_lorentz.py` | `Q161_Q162_prereg.md` | ~1 s |
| One present | Lorentz violation ~4 × 10⁻⁴⁴ at 1 MeV | `disct0_discrete_time.py` | `DISCT0_prereg.md` | < 1 s |
| One present | ten qubits: S(+t) = S(−t) exactly; P₀ odd in E | `q1708_illusion.py` | `Q1708_prereg.md` | 1 s |
| One present | the flip: L constant to 1.3 × 10⁻¹³; middle axis +1 → −1; tanh to 6 × 10⁻¹⁰ (*textbook mechanics, a control*) | `flip_at_zero.py` | in its docstring | seconds |
| The age | N = 3.22 × 10⁶⁰; Hubble time 3.37 × 10⁶⁰ τ₀; Λℓ_P² = 2.89 × 10⁻¹²² = 0.30/N² (*arithmetic*) | `age_count.py` | in its docstring | < 1 s |
| No retro | E(a, b) = cos(a − b), zero marginals | `chsh_closure.py` in [Study I](../../study-1-modified-theories/) | Study I `preregs/CHSH0_prereg_compact.md` | ~1.5 min |
| Reflection positivity | gap = arcsinh form to 4.4 × 10⁻¹⁶; κ_m −0.249 vs −0.250; pole pair / ghost; κ_s admitted; potential local in time | `q1415b_rp.py`, `q1415c_rp_fix.py` | `Q1415b_Q143_prereg.md` | ~1 s each |
| Reflection positivity | settling principle: norm 1.000 → 0.894 | `tftq1_derive_q.py` | `TFTQ0_madelung_prereg.md` | < 1 s |
| Radiation and coupling | parity 4.3 × 10⁻¹⁶ vs gauged control 30.3 | `q1421_gauge.py` | `Q1421_prereg.md` | 2 s |
| Persistence, wrapping, and the trade | S¹ × S² vacuum; Hopf degree zero | `q1416_pi3.py` | `Q1416_prereg.md` | > 3 min |
| Persistence, wrapping, and the trade | baryon density ~h² vs control 5.14 | `q1416c_degree.py` | `Q1416_prereg.md` | < 1 s |
| Persistence, wrapping, and the trade | barrier +1.200 vs ~10⁻¹⁵ | `a3a_theorem.py` | `A3A_prereg.md` | ~15 min |
| Persistence, wrapping, and the trade | logarithmic E(R), slope 2πρ_s to ~1% | `q1419_supr.py`, `q1419b_sigma.py` | `Q1419_prereg.md` | > 3 min (rows print early) |
| Persistence, wrapping, and the trade | trace-penalising variant: baryon density 294 vs 10⁻⁷ | `a3a_run.py` | `A3A_prereg.md` | ~10 min |
| The thresholds | η = π/6; 7.06 × 10¹⁶, 3.02 × 10¹⁸, 1.41 × 10¹⁷, 1.31 × 10¹⁷ eV (60 digits); published-bound rows; κ^{1/4}, s^{−1/4} ranges | `paper_numbers_2026_11_15.py` (recorded output `paper_numbers_2026_11_15_out.txt`) | in its docstring | < 1 s |
| Gravitational decoherence | 1.1 × 10¹¹ · 1.1 × 10¹³ · 9.8 × 10¹¹ atoms · 1.04 ms | `paper_numbers_2026_11_15.py` | in its docstring | < 1 s |

## Numbers with no script

These are analytic or arithmetic, and are stated in the appendix with their derivation: the violation
of [θ̂, N̂] = i, exactly 1 in every dimension (`q1703_time.py` states it; the number it prints is typed,
see its banner); the dispersion
expansion ω² − c²k² = (τ₀²/12)c⁴k⁴ and the group velocity c/cos(πE/E₀); S = 2√2 exactly and its
independence of N, once E(a, b) = cos(a − b) (the script's random search over settings reaches 2.8277);
unitarity of the one-tick transfer operator (it follows from reflection positivity); the fermion
first-order stencil's factor of four; the absence of a deep-MOND term f ~ X^{3/2}; and the packet rates
10¹⁹–10²³ below the tick.

The two recorded outputs (`gap0b_a3r_out.txt`, `paper_numbers_2026_11_15_out.txt`) were re-run on
21 November 2026 and match byte for byte.
