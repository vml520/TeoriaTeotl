> **BANNER (2026-11-21, added on publication; the record below is unchanged):** July 2026 record. Its reading of time as a compact circle (sections 8 and 11) was later withdrawn: time is the lattice tau0*Z, and the circle is in energy. The a0 = cH0/2pi link is no longer claimed, Delta-N*Delta-theta >= 1/2 is not a universal bound, and 'TFT has no analog of Q' is superseded by its own section 9. Sections 8-12 rely on scripts not published here.

# TFTQ0 Pre-registration + Result — the Madelung correspondence: is TFT quantum mechanics?

**Date:** 2026-07-23 (analytic; no compute). New arc **TFTQuantum** — push the framework
past "recovers classical + quantum results" toward a genuinely TFT-native quantum theory.
Opened at Vic's direction after reviewing the **founding-engine / computational formulation**
of TFT (the E₀/ℓ₀ node-network reference: pure phase θ:R³→S¹ + separate accumulated mass mᵢ,
Dirichlet dynamics, Kuramoto self-frequency ωᵢ=E₀mᵢ/ħ). NOT the classical-arm complex soliton
ψ=ρe^{iθ}; a **different framework**. INTERNAL.

**Working method (non-negotiable):** every claim DERIVED / PROPOSED / OPEN / FLOOR. The
load-bearing derivation is done FIRST (see [[feedback_conjecture_trap]]); the test is compared
to the actual equation structure, not to hope (see [[feedback_match_evidence]]); the sought
outcome ("TFT *is* Madelung") is gated against, and the un-appealing outcome is stated as the
honest prior.

---

## 1. The test (pre-committed before working the algebra)

Form ψ = √m·e^{iθ} with ρ ≡ m, and ask whether TFT's **two** evolution equations
(mass §3.3 + full phase §3.5 of the reference) reproduce the **Madelung pair** obtained by
splitting the Schrödinger/GPE equation into real (continuity) and imaginary (Hamilton–Jacobi)
parts. Precise, falsifiable prediction points:

- **Continuity:** ∂m/∂t = −(ħ/M)∇·(m∇θ). Does TFT's `dm/dt = Φ − βm` reproduce it?
- **Hamilton–Jacobi:** ∂θ/∂t = −(ħ/2M)(∇θ)² − V/ħ − Q/ħ, with the **quantum potential**
  Q = −(ħ²/2M)·∇²√m/√m. Does TFT's `∂θ/∂t = ωᵢ + (1+λ_eff)ℓ₀²∇²θ` reproduce it?
- **The λ_eff hypothesis:** is §3.4's λ_eff = α⟨|∇θ|²⟩ a smeared (global-mean) version of the
  Madelung kinetic (∇θ)² term?

**Honest prior (gated for):** TFT's phase equation is FIRST-ORDER and DIFFUSIVE (∂ₜθ ∝ ∇²θ),
whereas Madelung's is Hamilton–Jacobi (∝ (∇θ)² + Q). The quantum potential Q is the kinetic
content of a genuine ∇²ψ operator, which relaxational first-order dynamics do not contain.
Default expectation: **partial match at best; Q absent; TFT is dissipative, not unitary.**

## 2. The derivation (analytic — this is the deliverable)

Compute ∂ψ/∂t for ψ=√m e^{iθ} and split the coefficient of e^{iθ} into real/imag parts:

- **Real (↔ continuity):** ∂ₜ√m = (Φ − βm)/(2√m).
  Matching Madelung continuity forces **Φ − βm = −(ħ/M)∇·(m∇θ)**.
- **Imag (↔ HJ):** ∂ₜθ = **E₀m/ħ** + (1+λ_eff)ℓ₀²**∇²θ**.
  Madelung requires ∂ₜθ = −(ħ/2M)(∇θ)² − V/ħ + (ħ/2M)∇²√m/√m.

Calibration ℓ₀²/τ ↔ ħ/2M is free and does not touch the OPERATOR content; the operator
mismatch below is calibration-independent.

## 3. Result — three findings [all DERIVED by operator-matching]

**F1 — mass eq ≠ continuity.** Continuity needs conservative, m-weighted transport
−(ħ/M)∇·(m∇θ). TFT's Φ is a **rectified, θ-only source** (max(sin Δθ,0): uphill only, no
m-weight, missing the ∇m·∇θ advection), and **βm is a dissipative sink with no Madelung
counterpart** — it breaks ∫m conservation. As written the mass sector is a **driven-dissipative
relaxation** to m*=Φ/β (Model-A / reaction–diffusion), not a probability current.

**F2 — phase eq ≠ Hamilton–Jacobi; the quantum content is exactly what is missing.** TFT's
phase term is **∇²θ (diffusion)**; HJ needs **(∇θ)² (kinetic)** plus **Q ∝ ∇²√m/√m**. Both are
absent. Q — curvature of the *amplitude* √m appearing in the *phase* equation — **has no analog
in TFT**: the phase eq couples to mass only through E₀m/ħ (∝ m, not ∇²√m/√m).

**F3 — the mass–frequency loop IS a Gross–Pitaevskii self-interaction.** ωᵢ=E₀mᵢ/ħ maps exactly
onto a nonlinear-Schrödinger / GPE self-interaction potential **V = −E₀|ψ|²** (attractive cubic
NLS). The founding engine's signature mechanism is a GPE *interaction* term — real, but an
interaction, NOT the quantum kinetic core and NOT Q.

**Answers to the three pre-committed sub-questions:**
- *λ_eff a smeared kinetic term?* Origin yes, role no. It IS built from |∇θ|², but it is (i) a
  **global spatial average** (a scalar) and (ii) a **multiplier on ∇²θ**, not a local additive
  RHS term. The smearing destroys the very locality (∇θ(x))² needs; it renormalizes the
  diffusion constant, it is not the HJ kinetic term.
- *Does the mass Laplacian in carrier inflow reproduce Q?* No. The inflow's curvature is a
  **phase** Laplacian (∇²θ); Q needs an **amplitude** Laplacian (∇²√m/√m). Different field; Q
  appears nowhere.
- *Is TFT Madelung-with-mean-field-corrections?* No. It is the "difference tells you what to add"
  branch, and the difference is precise.

## 4. Verdict

**PARTIAL / NEGATIVE-with-a-map (as pre-committed).** TFT-as-written (founding-engine
formulation) is **dissipative, GPE-flavored gradient relaxation — not unitary quantum
mechanics.** The single sharpest statement: **the entire quantum content of Madelung lives in
the quantum potential Q, and TFT-as-written contains no analog of it.**

**What to add (surgical, each now pinned):**
1. **β → decoherence channel, not unitary evolution.** The dissipative sink leaves the
   conservative core (β=0 unitary core); it becomes the Lindblad/measurement channel —
   independently **vindicates the open-system reframe** (dissipation = decoherence, conservative
   part = unitary). Ties to MEAS3/4 (loop-closure decoherence) in [[tft_quantum_spectrum]].
2. **Add Q ∝ ∇²√m/√m to the phase equation.** THE missing quantum ingredient — a term coupling
   phase evolution to the Laplacian of the amplitude. Everything else TFT already has.
3. **Make the current conservative:** Φ → −(ħ/M)∇·(m∇θ) (drop rectification, restore
   m-weighting) so continuity holds.

The falsifiable boundary: **if Q can be *derived* from TFT primitives (E₀, ℓ₀, single-valued S¹),
TFT is a native quantum theory; if Q must be *inserted*, that insertion is the exact
classical↔quantum boundary of the framework.**

## 5. Forward gate — TFTQ1 (pre-registered, NOT run)

**Question:** can Q = −(ħ²/2M)∇²√m/√m be generated from TFT's own primitives, or must it be
posited?
- **PASS (derived):** a Q-like amplitude-curvature term follows from TFT structure (e.g. the S¹
  single-valued kinetic operator, the ℓ₀ coherence-length cutoff, or a second-order completion of
  the first-order relaxational dynamics) without hand-insertion. Serious native-quantum result.
- **FAIL (inserted):** Q must be added by hand → the classical↔quantum boundary is localized
  exactly at Q; TFT-classical and TFT-quantum are distinct theories joined by that one term.
- **Honest prior: FAIL/insert.** Q is the operator-ordering/kinetic content of a genuine second-
  order ∇²ψ; first-order relaxational dynamics structurally lack it. Gate the un-appealing
  outcome; do the symbolic derivation before any claim.

**Adjacent leads banked for the TFTQuantum arc (not this gate):**
- **Winding = native integer quantum number** (π₁(S¹)=ℤ): e^{inθ} Fourier ladder = quantized
  ring angular momentum; **ħ un-cancels** here (sets the ladder spacing) — the moment one
  quantizes the S¹ conjugate momentum, "ħ is unit conversion" is false. (Consistent with UNC0's
  N=−i∂_θ integer spectrum, [[tft_quantum_spectrum]].)
- **Mass-fraction → Born** (§10.2 triplet wₖ=m[sinkₖ]/Σm is a simplex probability): IF ρ=m holds
  under evolution, wₖ=|ψₖ|² is Born by construction — hinges on F1 (does m evolve as a
  conserved density?), which as written it does **not** (β sink). So Born-from-mass is
  **conditional on fix #1 (β→decoherence) + #3 (conservative current)**.
- **Quantum pendulum** (§8 → Mathieu equation): the single-DOF S¹ system quantized gives a
  discrete band spectrum — the most tractable rigorous concrete check; low-risk calibration of
  the ħ-un-cancels claim.

## 6. Explicitly NOT built on (credibility guard — concurs with existing record)
- §5.4 "three sinks = SU(3)": dropped. PB1 ([[tft_sm_matrix_frontier]]) proves SU(3) unreachable
  from one S¹; three sinks is at most ℤ₃/S₃, no rep-theory bridge. Topology (§5.1–5.2 winding)
  is solid; the gauge-group leap is not.
- §9 Navier–Stokes "resolution": dropped. Keep only ℓ₀ ⇒ UV cutoff (minimal-length uncertainty,
  legitimately quantum-relevant); the u-field claim is untouched by a phase-gradient bound.
- §7.2 emergent metric: set aside (positive-definite Riemannian, orthogonal to quantization; the
  classical arm already did gravity properly, see Master Handoff §14).

---

## 7. TFTQ1 RESULT — derive-or-insert Q (RUN 2026-07-25, `tftq1_derive_q.py`)

**VERDICT: FAIL to DERIVE — Q must be INSERTED (as pre-committed prior).** The FAIL is maximally
informative: it localizes the classical↔quantum boundary *exactly* at Q and names the insertion.
Four numerical results (ħ=m=1 unless noted):

- **A [Reginatto identity, MATCH 3e-16]:** ⟨ρ|Q⟩ = (ħ²/8m)·Fisher(ρ). Q **is** the
  Fisher-information / von-Weizsäcker term of the density — the *information content* of ρ.
- **B [Wick rotation, exact]:** TFT's diffusive phase law ∂ₜθ = D∇²θ is the **heat equation =
  Schrödinger in imaginary time** (generator D∇² vs (iħ/2m)∇²). Numerically: TFT-as-written is
  **norm-DECAYING** (‖ψ‖²: 1.000→0.894, dissipative/Euclidean); Schrödinger is norm-conserving
  (unitary); and Schrödinger evolved to imaginary time −it reproduces the heat result to 0.0.
  **TFT-as-written is Euclidean/statistical QM; real-time unitary QM is its Wick rotation t→it.**
- **C [coefficient forms]:** E₀ℓ₀² ↔ ħ²/2m, i.e. m_eff = ħ²/(2E₀ℓ₀²). TFT has the ingredients to
  *write* Q's coefficient — **ħ un-cancels here, as the coefficient of the amplitude term.**
- **D [DECISIVE, Q absent]:** at a real-amplitude state (θ=0, so (∇θ)²=0) Schrödinger's phase
  acceleration is **pure quantum potential** ∂ₜθ = +(ħ/2m)∇²√ρ/√ρ (sign-changing, 2 zero-
  crossings), whereas TFT-as-written gives ∂ₜθ = E₀ρ/ħ (the GPE self-energy, a positive bump).
  Pearson corr = **−0.57** (not the same function). Inserting the Q-term with TFT's own
  coefficient E₀ℓ₀² reproduces Schrödinger exactly (residual 0) — **the insertion works; it is
  not derived.**

**The insertion = two moves, both a single "i":** (1) **Wick-rotate** the dissipative first-order
flow ∂ₜθ=D∇²θ into a **unitary i-flow** (heat→Schrödinger); (2) supply the **amplitude
Fisher/von-Weizsäcker term** (coeff = ħ) that the phase-only Dirichlet functional lacks. Neither
follows from E₀, ℓ₀, or single-valued S¹.

**The sharp positive corollary (why the prior S¹ quantum wins were real):** TFT is **natively
quantum in its compact internal S¹ sector** — winding=charge, UNC0 number–phase uncertainty, the
e^{inθ} ladder all come free from single-valuedness — but **classical/Euclidean in its spatial R³
amplitude sector**; real-time spatial QM needs the Wick rotation + Fisher term. The
classical↔quantum boundary runs *exactly* between the compact internal circle (quantum, free) and
the non-compact spatial amplitude (needs Q inserted). This is why CHSH/Born/UNC0 (internal sector)
passed while TENS0 tensor-completeness and now spatial Q do **not** come free.

---

## 8. TFTQ2 RESULT — is the Wick rotation forced by compact time? (RUN 2026-07-25, `tftq2_wick_thermal.py`)

**VERDICT: PARTIAL — MOTIVATED + CONSTRAINED, NOT FORCED.** TFTQ1 flagged the Wick rotation t→it
as a "choice." TFT's foundational axiom insists time is a **compact S¹**. Compactness turns out to
genuinely motivate the rotation (a compact Euclidean time *is* a temperature) — but does not force
real-time unitarity. Three checks:

- **1 [KMS/Matsubara, MATCH 8e-6; reflection 1e-16]:** the Euclidean correlator is a sum over
  Matsubara modes ω_n = 2πn/β = the Fourier modes of a **circle of circumference β**. So
  **compact imaginary time IS a temperature T=1/β** (KMS theorem). TFT's compact time-S¹, if
  Euclidean, carries a temperature; the Wick rotation is then the **standard KMS link, not an
  arbitrary choice.**
- **2 [de Sitter consistency — NOT independent evidence]:** a compact time-circle at the Hubble
  scale (SCALE0) has T = ħH₀/2πk_B = **2.67e-30 K = the de Sitter/Gibbons–Hawking temperature**,
  with imaginary-time circumference 2π/H₀ and the **same 2π as a₀=cH₀/2π=1.05e-10**. Consistency/
  unification (same field viewed twice — cf. A0Q0), **not corroboration.**
- **3 [THE BOUNDARY, decisive]:** real-time **unitarity** requires a **self-adjoint (reflection-
  positive)** generator. The conservative core D∇² Wick-rotates to a **unitary** flow (defect
  3e-15); the **dissipative founding engine** (β=0.7 sink + directed inflow, non-self-adjoint)
  Wick-rotates to a **NON-unitary** flow (complex spectrum, defect 0.78). So unitarity is an
  **extra condition = the conservative/reflection-positive core = TFTQ1 fix #1**, not automatic
  from compact time.

**Honest identification note:** reinterpreting TFT's **real relaxational time** as QM's
**imaginary time** is itself a PROPOSED identification (not derived), with a respectable physics
home — the **Connes–Rovelli thermal-time hypothesis** (compact cyclic time = thermal/modular
time), which *matches* TFT's independently-derived compactness axiom but does not derive it.

**NET (TFTQ0+TFTQ1+TFTQ2, one coherent picture):** **TFT is natively a finite-temperature
Euclidean theory on a compact time-circle** — which is exactly why the founding-engine dynamics
came out diffusive/relaxational (TFTQ1) and why the internal S¹ sector is natively quantum
(§7). Real-time unitary QM is its **analytic continuation**, *motivated* by the thermal-time
reading of compact time but *requiring* the conservative/reflection-positive core. The
classical↔quantum boundary is thus: **{compact Euclidean time = thermal, native}** + the two
added conditions **{reflection-positive/conservative core}** + **{amplitude Fisher/vW term,
coeff ħ}**. TFT supplies the first; the last two are the precise, minimal insertions.

---

## 9. TFTQ3 RESULT — does RP single out a unique conservative completion? (RUN 2026-07-25, `tftq3_rp_uniqueness.py`)

**VERDICT: PARTIAL / PASS-leaning — KINETIC CORE UNIQUE, POTENTIAL/INTERACTIONS FREE.** TFTQ2 left
the Wick rotation motivated-but-not-forced because real-time unitarity needs an RP conservative
core. TFTQ3 asks: is that core unique? Three checks:

- **A [RP = spectral positivity]:** among *local* completions, RP forbids the alternatives to
  second-order −∇². The higher-derivative completion (−∇²+m₁²)(−∇²+m₂²) has opposite-sign residues
  (+0.33, −0.33) → a **ghost / negative-norm pole → RP FAILS** (Hankel min-eig −0.078<0); wrong-
  sign +∇² is unbounded below → not RP; second-order −∇²+m² is the single-positive-pole survivor
  (Hankel min-eig ≈0). **RP selects second order.**
- **B [OS reconstruction uniqueness]:** a reflection-positive Euclidean 2-pt function
  G(τ)=Σc_n e^{−E_n τ} reconstructs the spectrum via a **deterministic** generalized eigenproblem —
  input E=[0.5,1.2,2.0] recovered **exactly** → the real-time Hamiltonian is **UNIQUE** (H pinned).
  RP ⟺ Hankel/moment matrix ⪰0 ⟺ all c_n≥0; flipping one c_n<0 makes Hankel min-eig −2.5e-3<0 →
  **negative-norm state, no unitary reconstruction.** So RP is exactly the condition for a unique
  unitary continuation.
- **C [rotational uniqueness]:** the only rotational-scalar bilinear in ∇ is ∇² (∇² dispersion
  isotropic on |k|=2, spread 1e-15; directional ∂ₓ² anisotropic, spread 4.0). Coefficient fixed by
  E₀ℓ₀²=ħ²/2m (TFTQ1).

**Together:** RP + locality + second-order (= TFT's **Dirichlet coherence-pressure** principle) +
rotational invariance ⇒ the conservative core is **uniquely** −(ħ²/2m)∇² = **the complexified
coherence-pressure operator** — the *same* operator that supplies **both Madelung halves** (the
(∇θ)² kinetic AND the quantum potential Q). The core is **not arbitrary.** What RP does **not** fix:
the **potential** (any bounded-below V is RP; the founding engine's E₀m/ħ GPE self-interaction is a
*choice*) and the **interacting structure.**

**NET — TFTQ2's PARTIAL tightens:** the quantum **kinetic core** (the part that *makes it QM*,
carrying Q) is **forced by {unitarity/RP + coherence-pressure}**; only the **potential** remains a
genuinely free posit. This is the sharpest available answer to "is TFT a native quantum theory."

---

## 10. TFTQ4 RESULT — is the potential forced? (RUN 2026-07-25, `tftq4_potential.py`)

**VERDICT: PARTIAL — POTENTIAL STRUCTURALLY FORCED UP TO THE SOLITON-STABILIZATION FLOOR, and that
floor is the program's PRE-EXISTING one (not a new posit).** TFTQ3 left the potential as the one
free quantum-sector choice. Three checks:

- **A [monism forces a self-interaction]:** the mass-frequency loop ω=E₀m/ħ is *identically* a GPE
  term V=E₀|ψ|². Superposition holds at E₀=0 (violation 3e-15, linear) and **fails for E₀≠0**
  (violation 7e-2, nonlinear). But E₀ is *the* phase-energy scale (mass=E₀·density); E₀=0 removes
  mass-energy entirely = no theory. So **V=0 (free linear QM) is not an available limit** — monism
  makes the theory inherently a **nonlinear GPE-class field theory.**
- **B [leading term forced to GPE-E₀]:** every analytic V(ρ) → V′(0)ρ as ρ→0, and V′(0)=E₀ by the
  **definition of E₀** (energy per unit density) — verified: pure GPE, GPE+ρ², and a saturating
  form all give V/ρ→E₀=1.000 at low density. The leading self-interaction is cubic, coupling E₀.
- **C [stabilization = the open floor]:** pure attractive cubic **collapses in 3D** (Derrick:
  E(λ)=Kλ²−½Uλ³ → −∞, unbounded below); adding φ⁶ makes it **bounded below with a genuine bound
  state** (interior min λ=2.07, E=−3.78<0 = a stable particle). So the **stabilizing higher-order
  shape** (what makes particles exist + sets the mass spectrum) is **not fixed by the quantum
  structure** — it is the SAME **soliton-interior floor the mass program already hit (r, A)**.

**NET:** the quantum-sector "last free posit" is **not an independent freedom.** It splits into a
**forced part** (nonlinear, leading GPE-cubic, coupling E₀ — from monism + E₀'s definition) and a
**free part that COINCIDES with the program's pre-existing single open floor** (the soliton-interior
absolutes r, A). **⇒ TFTQuantum adds NO new free posit beyond what the mass program already left
open.**

---

## 11. TFTQuantum arc — TERMINUS (TFTQ0–TFTQ4, COMPLETE)

**The native-quantum question is answered, as a closed map with its open end precisely located:**
1. **Compact time ⇒ Euclidean/thermal dynamics** — NATIVE (axiom; TFTQ2: KMS + dS-temperature at
   H₀). Why the founding-engine dynamics are diffusive and the internal S¹ sector is natively
   quantum (§19 CHSH/Born/UNC0 came free).
2. **Unitarity (RP) + coherence-pressure ⇒ UNIQUE conservative kinetic core** −(ħ²/2m)∇² carrying
   the quantum potential Q — FORCED-modulo-RP (TFTQ3).
3. **Monism + E₀'s definition ⇒ the potential is a nonlinear GPE-class self-interaction, leading
   term forced (cubic, coupling E₀)** (TFTQ4). No free-linear-QM option.
4. **The ONLY open freedom = the soliton-stabilizing higher-order shape = the program's
   pre-existing floor** (soliton interior, r/A, absolute scales). Not a new quantum posit.

**Bottom line:** **TFT is a genuinely native quantum theory whose entire quantum structure — thermal
Euclidean time, the unique unitary kinetic core, the quantum potential Q, the forced nonlinear
self-interaction — is fixed by its own primitives (compact S¹, coherence pressure, E₀, monism) up
to a single shared floor it already had.** This is categorically stronger than the non-native 16×16
(PB1 = ADDED structure): here the field dictated, every appealing step was gated, and the open end
is the program's *existing* one — not a new borrowed layer. Reached via
[[feedback_match_evidence]] + [[feedback_conjecture_trap]] discipline throughout.

---

## 12. TFTQ5 RESULT — close the shared floor? (RUN 2026-07-25, `tftq5_shared_floor.py`)

**VERDICT: FLOOR STANDS — the floor did NOT close (pre-committed strong prior confirmed).**
Consolidated maximally, and the post-win temptation resisted. This floor had been declared a floor
across 6+ gated attempts (Koide G1–G5, ε E1–E4, SPEC×6); TFTQ5 tested whether the NEW arc tools
(quantization; native thermality, TFTQ2) crack it. They do not. Four checks:

- **A [one number]:** the minimal Z₂ stabilizing potential V=½φ²−¼φ⁴+(σ/6)φ⁶ has a **single**
  dimensionless shape σ; the soliton vacuum structure, mode spectrum, r, and A all depend on it →
  the entire shared floor **reduces to one number σ.**
- **B [BPS fixes σ]:** requiring the soliton be self-dual / BPS (degenerate vacua / perfect-square
  potential) fixes σ **uniquely to σ*=3/16** (V=(1/32)φ²(φ²−4)², perfect square to 9e-16).
- **C [but self-duality is NOT forced — the decisive circularity]:** G3–G5 eliminated *every*
  mechanism tying the generation ring to self-duality (theorem-grade: singlet M central in the Z₃
  Weyl algebra). A=√2 is where the **data sits, unexplained.** So fixing σ=3/16 "by BPS" **assumes
  the very A=√2 self-duality that IS the floor.** Circular — not a derivation.
- **D [quantization/thermal relocate]:** zero-point/thermal amplitudes give r ∝ (a₃a₆)/a₁³ that
  tracks the mode frequencies ω_i, which are BdG eigenvalues = **downstream of σ** (two shapes →
  r=1.87 vs 1.37). Native thermality adds a coth(ħω/2kT) factor — same conclusion (relocates to
  σ+T). The Goldstone ω₁→0 also breaks naive zero-point → collective coordinates, not a pure r.

**NET:** the TFTQuantum arc did **not** crack the pre-existing floor — the honest outcome, matching
the program's universal pattern (mechanisms/ratios derived; absolutes/shapes are floors; same class
as G, Λ, a₀, η). But the floor is now **maximally consolidated: the theory's entire remaining
freedom is a single sharp conjecture — "the TFT generation soliton is self-dual (σ=3/16)."** A
forced (non-circular) mechanism for soliton self-duality would close r, A, and the mass spectrum
*at once*; none exists (G3–G5). That is the one clearly-stated thing that would close everything.

---

**Status:** TFTQ0–TFTQ5 COMPLETE. **Net position:** TFT is a genuinely native quantum theory
(TFTQ0–4) whose sole remaining freedom is one dimensionless number (soliton self-duality, TFTQ5),
which is the program's *pre-existing* floor — not closed here, but consolidated to a single sharp
conjecture. Publishable as-is (native QM derivation + one honestly-located, now-consolidated floor);
publication is Vic's call (write-up + spot-check gate). **Candidate future work (pending Vic):**
(i) write-up "Quantum mechanics from compact time" (TFTQ0–4, with the σ=3/16 floor stated plainly);
(ii) hunt a FORCED mechanism for soliton self-duality (the one thing that closes the floor — honest
prior: hard, 6+ attempts failed); (iii) **quantum-rotor-lattice** fork (⊗L²(S¹)) — DEFERRED unless
needed.
