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

## Study II derivations

| open question | script | pre-registration | output | run time |
|---|---|---|---|---|
| S1: both bridges against Auger's composition data (P2 refuted at stated values; P2′ survives) | `s1_comparison.py` | `S1_comparison_prereg.md` | `s1_comparison_out.txt` | seconds |
| S1 under bridge P2: break-up ceilings of nuclei and the photopion threshold | `s1_p2_thresholds.py` | `S1_P2_thresholds_prereg.md` | `s1_p2_thresholds_out.txt` | seconds |
| D3, routes 33–34: wander test with a moving axis — MECHANISM CONFIRMED (still → vacuum dimension); native body: discreteness effect without jitter, wander with it; three holds at the finest step | `d3_frames5.py` (`33s`, `33u`, `33p`, `34`) | `D3_routes33_34_prereg.md` | `d3_frames5_r{33s,33u,33p,34}_out.txt` | 15–40 min each |
| D4, route 9: temporal inertia (inertia grows with density in step; turning conserved) — FAIL (no profile), but a UNIVERSAL slowing with κ > 0; skater form 1/(1 + κρ) | `d4_inertia.py` (`2e-5`, `2e-4`, `2e-3`) | `D4_route9_prereg.md` | `d4_inertia_J{2e-5,2e-4,2e-3}_out.txt` | 10–20 min each |
| D4, route 10: temporal inertia on a local 32³ lattice — FAIL (no profile): out of step, short-range and κ-dependent sign; locked, one rate (uniform speed-up at intermediate J, uniform ~1% slowing at strong J); heat where clocks slip | `d4_inertia_local.py` (`2e-4`, `2e-3`, `2e-2`) | `D4_route10_prereg.md` | `d4_inertia_local_J{2e-4,2e-3,2e-2}_out.txt` | 10–30 min each |
| D4, route 8: V. Luna's identity as a stated posit — compounding per direction PASSES (light bending, Cassini, Mercury, redshift); linear fails Mercury; per volume fails | `d4_posit.py` | `D4_route8_prereg.md` | `d4_posit_out.txt` (first run, harness NaN: `d4_posit_out_run1_harnessNaN.txt`) | seconds |
| D4, route 8 post hoc: no horizon; photon-ring shadow 4.6% larger than the textbook's | `d4_posit_strong.py` | — | `d4_posit_strong_out.txt` | instant |
| D4, route 6: both sizes of the cell in 3D — registered SQUEEZED, LOCAL; post hoc the time size is UNCHANGED (oscillation snapshot) and the delay is a focus-scattering effect (kR ≈ 0.8) | `d4_cell3d.py` | `D4_route6_prereg.md` | `d4_cell3d_out.txt` | ~15 s |
| D4, route 6 diagnostics (post hoc): pulse shape and centroid delays; the clock's rate over 16,000 ticks | `d4_cell3d_diag.py` | — | `d4_cell3d_diag_out.txt` | ~1 min |
| D4, a check: E₄ is blind to the clock's turning (commutators 3e-15 vs 4.4 for a control) | `d4_e4_check.py` | — | `d4_e4_check_out.txt` | seconds |
| D4, route 5: the cell's size near a concentration — CONTROL C1 FAILED (timing too coarse; 1D background unsettled); not read | `d4_cell.py` | `D4_route5_prereg.md` | `d4_cell_out.txt` | ~5 s |
| D4, route 5b: the cell's size, measured properly — STRETCHED, LOCAL (signals cross a concentration faster); the time size void (C2) | `d4_cell2.py` | `D4_route5b_prereg.md` | `d4_cell2_out.txt` | ~20 s |
| D4, route 4 (contraction toward a concentration, selection controlled — PARTIAL) and the heat test (NOT GENERAL; the concentration always cold) on shared runs | `d4_contraction_heat.py` (`015`, `025`, `04`, `10`, then `summary`) | `D4_route4_prereg.md`, `heat_prereg.md` | `d4_contraction_heat_{015,025,04,10,summary}_out.txt` (+ `.json` per part) | 15–30 min each |
| D4, route 2b: gravity from syncing on clocks that hold their tick — FAIL (UNIFORM locked, PULL partly locked); contraction stronger near when partly locked; heat cold near, hot far | `d4_sync2.py` (`2b10`, `2b025`) | `D4_route2b_prereg.md` | `d4_sync2_2b10_out.txt`, `d4_sync2_2b025_out.txt` | 10–20 min each |
| D4, heat in route 2's disc arena (reproduces route 2 exactly; heat even across distance) | `d4_sync2.py` (`2h10`, `2h05`) | `D4_route2b_prereg.md` | `d4_sync2_2h10_out.txt`, `d4_sync2_2h05_out.txt` | 15–30 min each |
| D4, route 2: gravity from syncing — a cluster in D3's disc arena PULLS ticks toward its own, with no distance profile; FAIL (caveat: the discs barely tick on average) | `d4_sync.py` (`10` or `05`) | `D4_route2_prereg.md` | `d4_sync_J10_out.txt`, `d4_sync_J05_out.txt` | 15–30 min each |
| D4, route 1: does a concentration of turning slow the clocks around it? FAIL — no 1/r rate profile; the amplitude response is short-ranged (9.2 ℓ₀) | `d4_rate.py` | `D4_prereg.md` | `d4_rate_out.txt` | ~5 s |
| D4, route 1 diagnostic (post hoc): the rate differences are a sloshing transient that decays toward locking | `d4_rate_diag.py` | — | `d4_rate_diag_out.txt` | ~15 s |
| The A3 check: each selector's vacuum dimension over (λ, μ⁴) — controls pass; present form S¹ × S² for 0.129–0.351 / 0.174–0.424 / 0.223–0.516; frame variant SO(3) for 0.085–0.293 at any μ⁴ (label gap at Ψ = 0 noted) | `a3_check.py` (`ctl`, `R15`–`R45`, `A15`–`A45`) | `A3_prereg.md` | `a3_check_{ctl,R15,R30,R45,A15,A30,A45}_out.txt` | 10–30 min each |
| The A3 check, post hoc: the upper edges (Ψ = 0 beyond) and the frame variant's closed-form edges (1 − 1/√2; 0.0845) | `a3_check_edges.py` | — | `a3_check_edges_{R15,R30,R45,A30,analytic}_out.txt` | a few min |
| D3, route 36: the present form at its own f = 0.359 — GIVES THREE (no trap 8/8; three at zero wander; three from random starts after settling); G0: f = 0 (circle-only vacuum) at 6 of 12 couplings | `d3_present.py` (`36f`, `36t`, `36w`, `36r`) | `D3_route36_prereg.md` | `d3_present_r{36f,36t,36w,36r}_out.txt` | 5–40 min each |
| D3, route 35: the frame variant under its OWN overlap (Tr(RᵢᵀR_j) − n̂ᵢ·n̂_j)/2 — rigid body 6/6 clean 3, continuum 4/4 clean 3 (SURVIVES); skeleton → two antipodal corners, rank 1, 12/12 | `d3_frames6.py` (`35a`, `35b`, `35c`) | `D3_route35_prereg.md` | `d3_frames6_r{35a,35b,35c}_out.txt` | 15–40 min each |
| D3, routes 31–32: wander test (REFUTED by rule — manipulation failed: populations align with the turning axis); native rigid body ROBUST, 18/18 clean 3 | `d3_frames4.py` (`31s`, `31u`, `31p`, `31n`, `32a`–`32d`) | `D3_routes31_32_prereg.md` | `d3_frames4_r{31s,31u,31p,31n,32a,32b,32c,32d}_out.txt` | 15–40 min each |
| D3, route 31 diagnostics (post hoc): the untwisted mean axis swings onto the turning axis (90° → 5.5° by t = 5,000); the native body's aligned state is unstable under jitter | `d3_frames4_diag31.py` | — | `d3_frames4_diag31_out.txt` | ~2 min |
| D3, routes 28–30: native rigid body 3/3; frame with independent spin moving 4, still 4/3; untwisted still 4; route 30 jitter-driven ×2, undecided ×1 (in-R label mismatch noted); neither rule | `d3_frames3.py` (`28I`, `28N`, `29a`, `29b`, `30p`, `30f`, `30u`) | `D3_routes28_30_prereg.md` | `d3_frames3_r{28I,28N,29a,29b,30p,30f,30u}_out.txt` | 10–30 min each |
| D3, routes 25–27: frame control 3/3; no selector 6 still and moving (hypothesis refuted); untwisted f = 0.4 → 4; double flip TRAP CONFIRMED | `d3_frames2.py` (`25a`, `25b`, `25c`, `26m`, `26s`, `27`) | `D3_routes25_27_prereg.md` | `d3_frames2_r{25a,25b,25c,26m,26s,27}_out.txt` | 10–25 min each |
| D3, routes 22–24: what the frames are — native frame motion (3); the untwisted clock (unresolved: double-flip trap); no selector (unresolved; post hoc > 3) | `d3_frames.py` (`22`, `23` or `24`) | `D3_routes22_24_prereg.md` | `d3_frames_r22_out.txt`, `d3_frames_r23_out.txt`, `d3_frames_r24_out.txt` | ~10 min each |
| D3, route 23 diagnostic (post hoc): the floor control's two groups are the double flip (overlap +0.49) | `d3_frames_diag23.py` | — | `d3_frames_diag23_out.txt` | ~2 min |
| D3, routes 20 and 21: vector rates with the jitter floor removed (PASS, tied: a 3D graded continuum); frames + vector rates + grown links (SKELETON) | `d3_vector_floor.py` (`20` or `21`) | `D3_routes20_21_prereg.md` | `d3_vector_floor_r20_out.txt`, `d3_vector_floor_r21_out.txt` | ~10 min each |
| D3, route 17: frame clocks with vector rates (FAIL by rule; post hoc 3 vs 1 above the jitter floor) | `d3_vector_rates.py` | `D3_routes17_19_prereg.md` | `d3_vector_rates_out.txt` | ~8 min |
| D3, routes 18 and 19: the tetrahedron forms in 6 of 12 random histories; stacked sheets are graded but do not hold | `d3_basin_stack.py` | `D3_routes17_19_prereg.md` | `d3_basin_stack_out.txt` | ~10 min |
| D3, routes 15 and 16: graded relations (a 1D continuum: the rate line) and Klein stability (stable at J = 0.3, rank 3) | `d3_graded_klein.py` | `D3_routes15_16_prereg.md` | `d3_graded_klein_out.txt` | ~5 min |
| D3, route 14: gravitational depth (FAIL: depth is one level per group; no continuum) | `d3_gravity.py`, `d3_gravity_check.py` | `D3_route14_prereg.md` | `d3_gravity_out.txt`, `d3_gravity_check_out.txt` | ~5 min |
| D3, routes 12 and 13: a third polarity — frames (Klein relation forms, rank ≤ 2) and the full matrix | `d3_third_polarity.py` | `D3_routes12_13_prereg.md` | `d3_third_polarity_out.txt` | ~5 min |
| D3, route 10: polarity on phase and orientation (FAIL: one axis; two independent polarities give 2D at f = 0.75) | `d3_handedness.py`, `d3_handedness_check.py` | `D3_routes10_11_prereg.md` | `d3_handedness_out.txt`, `d3_handedness_check_out.txt` | ~3 min, ~2 min |
| D3, route 11: the surviving amplitude window (FAIL: alive as predicted, no resonance) | `d3_window2.py` | `D3_routes10_11_prereg.md` | `d3_window2_out.txt` | ~4 min |
| D3, routes 7 and 9: identical clocks with grown relations; polarity (two groups in anti-step, persistent) | `d3_polarity.py` | `D3_routes789_prereg.md` | `d3_polarity_out.txt` | ~5 min |
| D3, route 8: the amplitude window (FAIL: amplitude death; survival needs λ > K) | `d3_window.py` | `D3_routes789_prereg.md` | `d3_window_out.txt` | ~4 min |
| D3, route 4: resonance from the field's amplitude (FAIL: amplitude death or phase-like) | `d3_amplitude.py` | `D3_routes456_prereg.md` | `d3_amplitude_out.txt` | ~4 min |
| D3, route 5: the threshold where turning shows up as points (threshold real; one point) | `d3_threshold.py` | `D3_routes456_prereg.md` | `d3_threshold_out.txt` | ~3 min |
| D3, route 6: relations grown from history (not 3D; its point count was an artefact, corrected) | `d3_relational.py`, `d3_relational_twin_check.py` | `D3_routes456_prereg.md` | `d3_relational_out.txt`, `d3_relational_twin_check_out.txt` | ~4 min |
| D3, route 2: orientation as a second difference, free and pinned (FAIL) | `d3_orientation.py` | `D3_route2_prereg.md` | `d3_orientation_out.txt` | ~4 min |
| D3, route 3: resonance p:q with the native coupling (FAIL: no resonance) | `d3_resonance.py`, `d3_twin_check.py`, `d3_twin_estimator_check.py` | `D3_route3_prereg.md` | `d3_resonance_out.txt`, `d3_twin_check_out.txt`, `d3_twin_estimator_check_out.txt` | ~4 min each |
| D3, route 1: space from syncing among clocks with no prior relations (FAIL at G4: a hub, not a space) | `d3_syncing.py`, `d3_g3_floor_check.py` | `D3_prereg.md` | `d3_syncing_out.txt`, `d3_g3_floor_check_out.txt` | ~2 min, ~3 min |
| D2, route 2: one stencil, two readings (REDUCED to P2′ and P3, "only what turns is present") | `d2_two_readings.py` | `D2_route2_prereg.md` | `d2_two_readings_out.txt` | ~3 min |
| D2, route 1: settling as the moving stencil's beyond-edge regime (FAIL at G4; yields a minimum length πℓ₀) | `d2_one_law.py`, `d2_g2_precision_check.py` | `D2_prereg.md` | `d2_one_law_out.txt`, `d2_g2_precision_check_out.txt` | seconds |
| D1, route 1: the quantum rules from a turning that jitters at each tick | `d1_jitter.py` | `D1_prereg.md` | `d1_jitter_out.txt` (run 2, PASS); `d1_jitter_out_run1.txt` (run 1, FAIL from script errors, kept) | ~6 min |
